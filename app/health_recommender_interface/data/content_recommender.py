"""Content-Based Filtering using TF-IDF Vectorization and Cosine Similarity"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from health_recommender_interface.data.model_loader import get_all_diseases

_vectorizer = None
_tfidf_matrix = None
_disease_names = []
_disease_descriptions = []


def _build_corpus():
    """Build TF-IDF matrix from disease data"""
    global _vectorizer, _tfidf_matrix, _disease_names, _disease_descriptions
    if _vectorizer is not None:
        return
    diseases = get_all_diseases()
    _disease_names = []
    _disease_descriptions = []
    for d in diseases:
        name = d["name"]
        medicines_text = " ".join(d.get("medicines", []))
        foods_eat_text = " ".join(d.get("foods_to_eat", []))
        foods_avoid_text = " ".join(d.get("foods_to_avoid", []))
        precautions_text = " ".join(d.get("precautions", []))
        full_description = f"{name} {medicines_text} {foods_eat_text} {foods_avoid_text} {precautions_text}"
        _disease_names.append(name)
        _disease_descriptions.append(full_description)
    _vectorizer = TfidfVectorizer(stop_words="english")
    _tfidf_matrix = _vectorizer.fit_transform(_disease_descriptions)


def content_based_search(query: str, top_n: int = 5) -> list[dict]:
    """
    Search for diseases/medicines using content-based filtering.
    Returns list of {disease, score, medicines} sorted by relevance.
    """
    _build_corpus()
    if not query.strip():
        return []
    query_vector = _vectorizer.transform([query])
    similarities = cosine_similarity(query_vector, _tfidf_matrix)[0]
    top_indices = np.argsort(similarities)[-top_n:][::-1]
    results = []
    diseases = get_all_diseases()
    for idx in top_indices:
        if similarities[idx] > 0:
            disease = diseases[idx]
            results.append(
                {
                    "disease": _disease_names[idx],
                    "score": float(similarities[idx]),
                    "medicines": disease.get("medicines", [])[:5],
                    "recommendation_type": "content_based",
                }
            )
    return results


def get_similar_by_content(disease_name: str, top_n: int = 5) -> list[dict]:
    """
    Find diseases similar to a given disease using content-based similarity.
    This complements the collaborative filtering from surprise.
    """
    _build_corpus()
    if disease_name not in _disease_names:
        return []
    idx = _disease_names.index(disease_name)
    similarities = cosine_similarity(
        _tfidf_matrix[idx : idx + 1], _tfidf_matrix
    )[0]
    top_indices = np.argsort(similarities)[-top_n - 1 :][::-1]
    results = []
    diseases = get_all_diseases()
    for i in top_indices:
        if i != idx and similarities[i] > 0:
            disease = diseases[i]
            results.append(
                {
                    "disease": _disease_names[i],
                    "score": float(similarities[i]),
                    "medicines": disease.get("medicines", [])[:3],
                    "recommendation_type": "content_based",
                }
            )
    return results[:top_n]


def hybrid_recommendation(disease_name: str, top_n: int = 5) -> list[dict]:
    """
    Hybrid Recommendation combining:
    - Content-Based Filtering (60% weight) - TF-IDF cosine similarity
    - Collaborative Filtering (40% weight) - Surprise KNN similarity

    As described in the README:
    final_score = (content_score * 0.6) + (collab_score * 0.4)

    Boosting based on Context (Time of Day):
    - Morning: Boost respiratory/energy related
    - Night: Boost sleep/pain relief related
    """
    from datetime import datetime
    from health_recommender_interface.data.model_loader import get_similar_diseases

    # Contextual Boost Logic
    current_hour = datetime.now().hour
    context_boosts = {}
    
    # Simple rule: certain diseases might be more "relevant" at different times
    # e.g., Asthma/Allergy often worse in morning, Migraines/Insomnia at night
    if 5 <= current_hour <= 11: # Morning
        context_boosts = {"Asthma": 1.2, "Allergy": 1.2, "Common Cold": 1.1}
    elif 18 <= current_hour <= 23: # Night
        context_boosts = {"Migraine": 1.2, "Hypertension": 1.1, "Stress": 1.2}

    content_results = get_similar_by_content(disease_name, top_n=10)
    collab_results = get_similar_diseases(disease_name)
    content_scores = {r["disease"]: r["score"] for r in content_results}
    collab_scores = {r["name"]: r["score"] for r in collab_results}
    all_diseases = set(list(content_scores.keys()) + list(collab_scores.keys()))
    hybrid_results = []
    for disease in all_diseases:
        if disease == disease_name:
            continue
        content_score = content_scores.get(disease, 0.0)
        collab_score = collab_scores.get(disease, 0.0)
        
        # Apply Hybrid Base Score
        base_score = content_score * 0.6 + collab_score * 0.4
        
        # Apply Contextual Boost
        boost = context_boosts.get(disease, 1.0)
        final_score = base_score * boost

        hybrid_results.append(
            {
                "disease": disease,
                "score": final_score,
                "content_score": content_score,
                "collab_score": collab_score,
                "context_boost": boost,
                "recommendation_type": "hybrid",
            }
        )

    def get_score(x):
        return -x["score"]

    hybrid_results.sort(key=get_score)
    return hybrid_results[:top_n]