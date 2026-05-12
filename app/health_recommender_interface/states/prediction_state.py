import reflex as rx
from health_recommender_interface.data.model_loader import get_all_diseases
from health_recommender_interface.states.auth_state import AuthState, DB_URL
from sqlalchemy import text


class PredictionState(rx.State):
    fever: int = 0
    cough: int = 0
    fatigue: int = 0
    difficulty_breathing: int = 0
    age: int = 30
    gender: int = 0
    blood_pressure: int = 1
    cholesterol: int = 1
    predicted_disease: str = ""
    confidence: float = 0.0
    risk_level: str = ""
    top_5: list[dict[str, str | float]] = []
    medicines: list[str] = []
    advice: list[str] = []
    is_loading: bool = False
    prediction_done: bool = False
    error_message: str = ""

    @rx.event
    def set_fever(self, val: bool):
        self.fever = 1 if val else 0

    @rx.event
    def set_cough(self, val: bool):
        self.cough = 1 if val else 0

    @rx.event
    def set_fatigue(self, val: bool):
        self.fatigue = 1 if val else 0

    @rx.event
    def set_breathing(self, val: bool):
        self.difficulty_breathing = 1 if val else 0

    @rx.event
    def set_age(self, val: str | float):
        try:
            self.age = int(float(val))
        except (ValueError, TypeError):
            pass

    @rx.event
    def set_gender(self, val: str):
        try:
            self.gender = int(val)
        except ValueError:
            pass

    @rx.event
    def set_blood_pressure(self, val: str):
        try:
            self.blood_pressure = int(val)
        except ValueError:
            pass

    @rx.event
    def set_cholesterol(self, val: str):
        try:
            self.cholesterol = int(val)
        except ValueError:
            pass

    @rx.event(background=True)
    async def predict(self):
        async with self:
            auth_state = await self.get_state(AuthState)
            if not auth_state.logged_in:
                self.error_message = (
                    "Please log in to use the prediction service."
                )
                return
            self.is_loading = True
            self.error_message = ""
        yield
        try:
            import joblib
            import pickle
            import pandas as pd
            import numpy as np

            model = joblib.load("assets/best_model.pkl")
            with open("assets/disease_encoder.pkl", "rb") as f:
                encoder = pickle.load(f)
            async with self:
                input_dict = {
                    "fever": [self.fever],
                    "cough": [self.cough],
                    "fatigue": [self.fatigue],
                    "difficulty_breathing": [self.difficulty_breathing],
                    "age": [self.age],
                    "gender": ["male" if self.gender == 1 else "female"],
                    "blood_pressure": [self.blood_pressure],
                    "cholesterol_level": [self.cholesterol],
                }
                input_df = pd.DataFrame(input_dict)
                input_df["age_scaled"] = input_df["age"]
                input_df["bp_scaled"] = input_df["blood_pressure"]
                input_df["chol_scaled"] = input_df["cholesterol_level"]
                input_df["outcome_variable"] = 0
                input_df["risk_level"] = 0
                prediction = model.predict(input_df)[0]
                probabilities = model.predict_proba(input_df)[0]
                self.predicted_disease = str(encoder.classes_[prediction])
                self.confidence = float(probabilities[prediction] * 100)
                symptom_count = (
                    self.fever
                    + self.cough
                    + self.fatigue
                    + self.difficulty_breathing
                )
                if symptom_count >= 3 and (
                    self.age > 60 or self.blood_pressure == 2
                ):
                    self.risk_level = "high"
                elif symptom_count >= 2:
                    self.risk_level = "medium"
                else:
                    self.risk_level = "low"
                top_5_idx = np.argsort(probabilities)[-5:][::-1]
                top_5_list = []
                for idx in top_5_idx:
                    top_5_list.append(
                        {
                            "disease": str(encoder.classes_[idx]),
                            "confidence": float(probabilities[idx] * 100),
                        }
                    )
                self.top_5 = top_5_list
                all_diseases = get_all_diseases()
                self.medicines = []
                self.advice = []
                for d in all_diseases:
                    if d["name"] == self.predicted_disease:
                        self.medicines = d.get("medicines", [])
                        self.advice = d.get("precautions", [])
                        break
                self.prediction_done = True
                auth_state = await self.get_state(AuthState)
                if auth_state.logged_in:
                    user_email = auth_state.current_user.get("email", "")
                    symptoms_str = f"fever={self.fever},cough={self.cough},fatigue={self.fatigue},breathing={self.difficulty_breathing}"
                    async with rx.asession(DB_URL) as session:
                        await session.execute(
                            text(
                                "INSERT INTO predictions (user_email, disease, confidence, risk_level, symptoms) VALUES (:email, :disease, :conf, :risk, :symptoms)"
                            ),
                            {
                                "email": user_email,
                                "disease": self.predicted_disease,
                                "conf": self.confidence,
                                "risk": self.risk_level,
                                "symptoms": symptoms_str,
                            },
                        )
                        await session.execute(
                            text(
                                "INSERT INTO user_activities (user_email, activity_type, activity_data) VALUES (:email, :type, :data)"
                            ),
                            {
                                "email": user_email,
                                "type": "prediction",
                                "data": f"Predicted {self.predicted_disease} with {self.confidence:.1f}% confidence",
                            },
                        )
                        await session.commit()
        except Exception as e:
            import logging

            logging.exception(f"Error during prediction: {e}")
            async with self:
                self.error_message = f"Prediction failed: {str(e)}"
        finally:
            async with self:
                self.is_loading = False

    @rx.event
    def reset_prediction(self):
        self.prediction_done = False
        self.predicted_disease = ""
        self.confidence = 0.0
        self.risk_level = ""
        self.top_5 = []
        self.medicines = []
        self.advice = []
        self.error_message = ""

    @rx.event
    async def track_disease(self):
        """Save predicted disease to user's tracked conditions"""
        auth = await self.get_state(AuthState)
        if not auth.logged_in or not self.predicted_disease:
            yield rx.toast.warning(
                "Please log in to track conditions 🔒",
                duration=4000,
                close_button=True,
            )
            return
        user_email = auth.current_user.get("email", "")
        async with rx.asession(DB_URL) as session:
            result = await session.execute(
                text(
                    "SELECT tracked_diseases FROM user_preferences WHERE user_email = :email"
                ),
                {"email": user_email},
            )
            row = result.first()
            if row:
                existing = row[0] or ""
                diseases = [d.strip() for d in existing.split(",") if d.strip()]
                if self.predicted_disease not in diseases:
                    diseases.append(self.predicted_disease)
                new_val = ",".join(diseases)
                await session.execute(
                    text(
                        "UPDATE user_preferences SET tracked_diseases = :diseases, updated_at = CURRENT_TIMESTAMP WHERE user_email = :email"
                    ),
                    {"diseases": new_val, "email": user_email},
                )
            else:
                await session.execute(
                    text(
                        "INSERT INTO user_preferences (user_email, tracked_diseases) VALUES (:email, :diseases)"
                    ),
                    {"email": user_email, "diseases": self.predicted_disease},
                )
            await session.execute(
                text(
                    "INSERT INTO user_activities (user_email, activity_type, activity_data) VALUES (:email, :type, :data)"
                ),
                {
                    "email": user_email,
                    "type": "track_disease",
                    "data": f"Started tracking {self.predicted_disease}",
                },
            )
            await session.commit()
        yield rx.toast.success(
            f"Now tracking {self.predicted_disease} 📋",
            duration=3000,
            close_button=True,
        )