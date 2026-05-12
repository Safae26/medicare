import reflex as rx
from health_recommender_interface.states.auth_state import AuthState


class ThemeState(rx.State):
    theme: str = "dark"
    mobile_menu_open: bool = False

    @rx.event
    async def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        auth = await self.get_state(AuthState)
        if auth.logged_in:
            await auth.update_profile("theme_preference", self.theme)

    @rx.event
    def toggle_mobile_menu(self):
        self.mobile_menu_open = not self.mobile_menu_open

    @rx.event
    def close_mobile_menu(self):
        self.mobile_menu_open = False