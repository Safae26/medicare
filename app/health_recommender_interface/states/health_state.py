import reflex as rx
from typing import TypedDict
from health_recommender_interface.data.model_loader import (
    get_all_diseases,
    get_similar_diseases,
    DiseaseData,
)


class HealthState(rx.State):
    active_tab: str = "treatment"
    diseases: list[DiseaseData] = []
    search_query: str = ""
    show_dropdown: bool = False
    selected_disease: str = ""
    similarity_search_query: str = ""
    show_similarity_dropdown: bool = False
    similarity_selected_disease: str = ""
    similar_diseases: list[dict[str, str | float | list[str]]] = []

    @rx.event
    def load_diseases(self):
        """Initialize the disease data from the model."""
        if not self.diseases:
            try:
                self.diseases = get_all_diseases()
            except Exception as e:
                import logging

                logging.exception(f"Error loading diseases: {e}")

    @rx.var
    def filtered_diseases(self) -> list[str]:
        if not self.search_query:
            return [d["name"] for d in self.diseases]
        return [
            d["name"]
            for d in self.diseases
            if self.search_query.lower() in d["name"].lower()
        ]

    @rx.var
    def filtered_similarity_diseases(self) -> list[str]:
        if not self.similarity_search_query:
            return [d["name"] for d in self.diseases]
        return [
            d["name"]
            for d in self.diseases
            if self.similarity_search_query.lower() in d["name"].lower()
        ]

    @rx.var
    def active_disease_data(self) -> DiseaseData:
        default_data = {
            "name": "",
            "medicines": [],
            "foods_to_eat": [],
            "foods_to_avoid": [],
            "precautions": [],
        }
        for d in self.diseases:
            if d["name"] == self.selected_disease:
                return d
        return default_data

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query
        self.show_dropdown = True if query else False

    @rx.event
    def select_disease(self, name: str):
        self.selected_disease = name
        self.search_query = name
        self.show_dropdown = False

    @rx.event
    def set_similarity_search_query(self, query: str):
        self.similarity_search_query = query
        self.show_similarity_dropdown = True if query else False

    @rx.event
    def select_similarity_disease(self, name: str):
        self.similarity_selected_disease = name
        self.similarity_search_query = name
        self.show_similarity_dropdown = False
        yield HealthState.find_similar_diseases

    @rx.event
    def find_similar_diseases(self):
        if not self.similarity_selected_disease:
            self.similar_diseases = []
            return
        self.similar_diseases = get_similar_diseases(
            self.similarity_selected_disease
        )

    @rx.event
    def toggle_tab(self, tab: str):
        self.active_tab = tab

    show_login_alert: bool = False

    @rx.event
    def set_show_login_alert(self, show: bool):
        self.show_login_alert = show

    @rx.event
    async def handle_nav(self, tab: str):
        from health_recommender_interface.states.auth_state import AuthState
        from health_recommender_interface.states.theme_state import ThemeState
        auth_state = await self.get_state(AuthState)
        theme_state = await self.get_state(ThemeState)
        
        if not auth_state.logged_in:
            self.show_login_alert = True
        else:
            self.active_tab = tab
            theme_state.mobile_menu_open = False
            yield rx.redirect("/app")

    @rx.event
    async def hide_dropdown(self):
        # Small delay to allow on_click events to fire before dropdown disappears
        import asyncio
        await asyncio.sleep(0.2)
        self.show_dropdown = False

    @rx.event
    async def hide_similarity_dropdown(self):
        import asyncio
        await asyncio.sleep(0.2)
        self.show_similarity_dropdown = False

    @rx.var
    def hybrid_recommendations(self) -> list[dict]:
        """Get hybrid recommendations for selected disease"""
        if not self.selected_disease:
            return []
        from health_recommender_interface.data.content_recommender import hybrid_recommendation

        print(f"📡 [DEBUG] Computing hybrid recommendations for: {self.selected_disease}")
        try:
            recs = hybrid_recommendation(self.selected_disease, top_n=3)
            print(f"📡 [DEBUG] Hybrid recs computed: {len(recs)} items found.")
            return recs
        except Exception as e:
            print(f"❌ [DEBUG] ERROR in hybrid_recommendations: {e}")
            import logging
            logging.exception(f"Error computing hybrid recommendations: {e}")
            return []