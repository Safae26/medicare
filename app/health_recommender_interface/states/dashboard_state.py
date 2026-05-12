import reflex as rx
from sqlalchemy import text

PAGE_SIZE = 5


class DashboardState(rx.State):
    total_predictions: int = 0
    health_score: int = 85
    total_recommendations: int = 0
    risk_alerts: int = 0
    recent_activities: list[dict[str, str]] = []
    user_preferences: list[str] = []
    activity_page: int = 0          # current page index (0-based)

    @rx.var
    def total_pages(self) -> int:
        total = len(self.recent_activities)
        return max(1, (total + PAGE_SIZE - 1) // PAGE_SIZE)

    @rx.var
    def paged_activities(self) -> list[dict[str, str]]:
        start = self.activity_page * PAGE_SIZE
        return self.recent_activities[start: start + PAGE_SIZE]

    @rx.var
    def has_prev(self) -> bool:
        return self.activity_page > 0

    @rx.var
    def has_next(self) -> bool:
        return self.activity_page < self.total_pages - 1

    @rx.event
    def prev_page(self):
        if self.activity_page > 0:
            self.activity_page -= 1

    @rx.event
    def next_page(self):
        if self.activity_page < self.total_pages - 1:
            self.activity_page += 1

    @rx.event
    async def clear_history(self):
        from health_recommender_interface.states.auth_state import AuthState, DB_URL
        auth = await self.get_state(AuthState)
        if not auth.logged_in:
            return
        user_email = auth.current_user.get("email", "")
        async with rx.asession(DB_URL) as session:
            await session.execute(
                text("DELETE FROM predictions WHERE user_email = :email"),
                {"email": user_email},
            )
            await session.commit()
        self.recent_activities = []
        self.total_predictions = 0
        self.risk_alerts = 0
        self.health_score = 95
        self.activity_page = 0
        yield rx.toast.success("Activity history cleared.", duration=3000, close_button=True)

    @rx.event
    async def load_dashboard_data(self):
        from health_recommender_interface.states.auth_state import AuthState, DB_URL

        auth = await self.get_state(AuthState)
        if not auth.logged_in:
            return
        user_email = auth.current_user.get("email", "")
        async with rx.asession(DB_URL) as session:
            is_admin = auth.current_user.get("role") == "admin"

            if is_admin:
                result = await session.execute(text("SELECT COUNT(*) FROM predictions"))
                self.total_predictions = result.scalar() or 0
                result = await session.execute(text("SELECT COUNT(*) FROM predictions WHERE risk_level = 'high'"))
                self.risk_alerts = result.scalar() or 0
                result = await session.execute(text("SELECT COUNT(*) FROM users"))
                self.total_recommendations = result.scalar() or 0
            else:
                result = await session.execute(
                    text("SELECT COUNT(*) FROM predictions WHERE user_email = :email"),
                    {"email": user_email},
                )
                self.total_predictions = result.scalar() or 0
                result = await session.execute(
                    text("SELECT COUNT(*) FROM predictions WHERE user_email = :email AND risk_level = 'high'"),
                    {"email": user_email},
                )
                self.risk_alerts = result.scalar() or 0
                # Tracked Items — count diseases saved via "Track This Condition"
                pref_result = await session.execute(
                    text("SELECT tracked_diseases FROM user_preferences WHERE user_email = :email"),
                    {"email": user_email},
                )
                pref_row = pref_result.first()
                if pref_row and pref_row[0]:
                    self.total_recommendations = len([d for d in pref_row[0].split(",") if d.strip()])
                else:
                    self.total_recommendations = 0

            # Load ALL activity rows (for pagination)
            if is_admin:
                result = await session.execute(
                    text("SELECT disease, confidence, risk_level FROM predictions ORDER BY created_at DESC LIMIT 50")
                )
            else:
                result = await session.execute(
                    text("SELECT disease, confidence, risk_level FROM predictions WHERE user_email = :email ORDER BY created_at DESC LIMIT 50"),
                    {"email": user_email},
                )

            rows = result.all()
            activities = []
            for r in rows:
                disease, conf, risk = r[0], r[1], r[2]
                activities.append({
                    "title": "Disease Prediction",
                    "subtitle": f"{disease} · {conf:.0f}% confidence",
                    "badge": "Prediction",
                    "badge_type": "prediction",
                })
                if risk == "high":
                    activities.append({
                        "title": "Risk Alert",
                        "subtitle": f"High risk for {disease}",
                        "badge": "Alert",
                        "badge_type": "alert",
                    })

            if not activities:
                activities = [{
                    "title": "Welcome!",
                    "subtitle": "Make your first prediction to see activity here.",
                    "badge": "Info",
                    "badge_type": "recommendation",
                }]
            self.recent_activities = activities
            self.activity_page = 0

            row = (await session.execute(
                text("SELECT tracked_diseases FROM user_preferences WHERE user_email = :email"),
                {"email": user_email},
            )).first()
            if row and row[0]:
                self.user_preferences = [d.strip() for d in row[0].split(",") if d.strip()]
            if self.total_predictions > 0:
                self.health_score = max(50, 95 - self.risk_alerts * 10)