import pickle
import numpy as np
import sys
import types
from typing import TypedDict


class DiseaseData(TypedDict):
    name: str
    medicines: list[str]
    foods_to_eat: list[str]
    foods_to_avoid: list[str]
    precautions: list[str]


def _setup_mock_surprise():
    import types
    import sys
    
    if "surprise" not in sys.modules:
        sys.modules["surprise"] = types.ModuleType("surprise")
    
    surprise_mod = sys.modules["surprise"]
    
    # Ensure prediction_algorithms is treated as a package-like module
    if "surprise.prediction_algorithms" not in sys.modules:
        pa = types.ModuleType("surprise.prediction_algorithms")
        sys.modules["surprise.prediction_algorithms"] = pa
        surprise_mod.prediction_algorithms = pa
    
    pa = sys.modules["surprise.prediction_algorithms"]
    
    # Mock KNNs
    if "surprise.prediction_algorithms.knns" not in sys.modules:
        knns = types.ModuleType("surprise.prediction_algorithms.knns")
        sys.modules["surprise.prediction_algorithms.knns"] = knns
        pa.knns = knns
        
        class MockKNNBasic:
            def __setstate__(self, state): self.__dict__.update(state)
            def __getattr__(self, name): return None
        knns.KNNBasic = MockKNNBasic

    # Mock Matrix Factorization (Ensure SVD and NMF are always present)
    if "surprise.prediction_algorithms.matrix_factorization" not in sys.modules:
        mf = types.ModuleType("surprise.prediction_algorithms.matrix_factorization")
        sys.modules["surprise.prediction_algorithms.matrix_factorization"] = mf
        pa.matrix_factorization = mf
    
    mf = sys.modules["surprise.prediction_algorithms.matrix_factorization"]
    if not hasattr(mf, "SVD"):
        class MockSVD:
            def __setstate__(self, state): self.__dict__.update(state)
            def __getattr__(self, name): return None
        mf.SVD = MockSVD
    if not hasattr(mf, "NMF"):
        class MockNMF:
            def __setstate__(self, state): self.__dict__.update(state)
            def __getattr__(self, name): return None
        mf.NMF = MockNMF

    # Mock Trainset
    if "surprise.trainset" not in sys.modules:
        ts_mod = types.ModuleType("surprise.trainset")
        sys.modules["surprise.trainset"] = ts_mod
        
        class MockTrainset:
            def __setstate__(self, state): self.__dict__.update(state)
        ts_mod.Trainset = MockTrainset


_model = None
_disease_data: dict[str, DiseaseData] = {}
_inner2raw_users: dict[int, str] = {}


def load_data():
    global _model, _disease_data, _inner2raw_users
    print("📡 [DEBUG] Starting load_data...")
    try:
        _setup_mock_surprise()
        print("📡 [DEBUG] Mock Surprise setup complete.")
        with open("assets/surprise_recommender.pkl", "rb") as f:
            _model = pickle.load(f)
        print("📡 [DEBUG] Model pickled successfully.")
        ts = _model.trainset
        raw2inner_items = ts._raw2inner_id_items
        inner2raw_items = {v: k for k, v in raw2inner_items.items()}
        raw2inner_users = ts._raw2inner_id_users
        _inner2raw_users = {v: k for k, v in raw2inner_users.items()}
        import re
        def clean_text(text):
            # Remove emojis and other special characters that might look 'cheap'
            # This regex targets the emoji ranges
            emoji_pattern = re.compile("["
                "\U0001f600-\U0001f64f"  # emoticons
                "\U0001f300-\U0001f5ff"  # symbols & pictographs
                "\U0001f680-\U0001f6ff"  # transport & map symbols
                "\U0001f1e0-\U0001f1ff"  # flags (iOS)
                "\U00002702-\U000027b0"
                "\U000024c2-\U0001f251"
                "\u2000-\u206f"          # punctuation
                "\u2700-\u27bf"          # dingbats
                "\u2190-\u21ff"          # arrows
                "\u2b00-\u2bff"          # symbols
                "]+", flags=re.UNICODE)
            return emoji_pattern.sub('', text).strip()

        for user_inner_id in range(ts.n_users):
            disease = _inner2raw_users[user_inner_id]
            ratings = ts.ur[user_inner_id]
            medicines = []
            eat_items = []
            avoid_items = []
            advice_items = []

            def _sort_rating(x):
                return -x[1]

            for item_inner_id, rating in sorted(ratings, key=_sort_rating):
                item_name = inner2raw_items[item_inner_id]
                if item_name.startswith("EAT: "):
                    eat_items.append(clean_text(item_name[5:]))
                elif item_name.startswith("AVOID: "):
                    avoid_items.append(clean_text(item_name[7:]))
                elif item_name.startswith("ADVICE: "):
                    advice_items.append(clean_text(item_name[8:]))
                else:
                    medicines.append(clean_text(item_name))
            _disease_data[disease] = {
                "name": disease,
                "medicines": medicines,
                "foods_to_eat": eat_items,
                "foods_to_avoid": avoid_items,
                "precautions": advice_items,
            }
        print(f"📡 [DEBUG] Data loaded successfully: {len(_disease_data)} diseases found.")
    except Exception as e:
        print(f"❌ [DEBUG] ERROR in load_data: {e}")
        import logging
        logging.exception(e)


def get_all_diseases() -> list[DiseaseData]:
    if not _disease_data:
        load_data()
    return list(_disease_data.values())


def get_similar_diseases(disease_name: str) -> list[dict]:
    """
    Compute disease similarity from the trainset's item ratings using Jaccard
    similarity. Works with any model type (KNN, NMF, SVD) — no .sim matrix needed.
    """
    if not _disease_data:
        load_data()
    try:
        ts = _model.trainset
        if ts is None:
            return []

        # Build inner2raw_items map
        inner2raw_items = {v: k for k, v in ts._raw2inner_id_items.items()}

        # Find the inner id for the requested disease
        source_inner_id = -1
        for inner_id, raw_name in _inner2raw_users.items():
            if raw_name == disease_name:
                source_inner_id = inner_id
                break
        if source_inner_id == -1:
            return []

        source_items = set(item_inner for item_inner, _ in ts.ur[source_inner_id])

        results = []
        for j in range(ts.n_users):
            if j == source_inner_id:
                continue
            target_items = set(item_inner for item_inner, _ in ts.ur[j])

            # Jaccard similarity: |A ∩ B| / |A ∪ B|
            intersection = source_items & target_items
            union = source_items | target_items
            if not union:
                continue
            score = len(intersection) / len(union)
            if score == 0:
                continue

            target_disease = _inner2raw_users[j]
            shared_names = [inner2raw_items[i] for i in intersection]
            clean_shared = []
            for name in shared_names:
                if name.startswith("EAT: "):
                    clean_shared.append(name[5:])
                elif name.startswith("AVOID: "):
                    clean_shared.append(name[7:])
                elif name.startswith("ADVICE: "):
                    clean_shared.append(name[8:])
                else:
                    clean_shared.append(name)

            results.append({
                "name": target_disease,
                "score": score,
                "shared_items": sorted(clean_shared),
            })

        results.sort(key=lambda x: -x["score"])
        return results[:5]
    except Exception as e:
        import logging
        logging.warning(f"get_similar_diseases failed: {e}")
        return []