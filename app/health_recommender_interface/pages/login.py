import reflex as rx
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState

class LoginUIState(rx.State):
    avatar_state: str = "idle"
    show_password: bool = False
    
    @rx.event
    def set_idle(self):
        self.avatar_state = "idle"
        
    @rx.event
    def set_typing(self):
        self.avatar_state = "typing"
        
    @rx.event
    def set_hidden(self):
        self.avatar_state = "hidden"

    @rx.event
    def toggle_password(self):
        self.show_password = not self.show_password

def login_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(class_name="absolute top-[-10%] left-[-10%] w-[500px] h-[500px] bg-cyan-600/30 rounded-full blur-[120px] mix-blend-screen pointer-events-none"),
        rx.el.div(class_name="absolute bottom-[-10%] right-[-10%] w-[600px] h-[600px] bg-blue-600/20 rounded-full blur-[150px] mix-blend-screen pointer-events-none"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    # The Base Avatar
                    rx.image(
                        src="/medical_avatar.png",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "w-32 h-32 rounded-full mx-auto object-cover bg-white/5 border border-white/20 shadow-[0_0_30px_rgba(34,211,238,0.2)] transition-all duration-500",
                            "w-32 h-32 rounded-full mx-auto object-cover bg-gray-50 border border-gray-200 shadow-xl transition-all duration-500",
                        ),
                    ),
                    # The Holographic Privacy Shield (Over eyes)
                    rx.el.div(
                        class_name=rx.cond(
                            LoginUIState.avatar_state == "hidden",
                            rx.cond(
                                LoginUIState.show_password,
                                "absolute top-[38%] left-1/2 -translate-x-1/2 w-16 h-4 bg-cyan-400/20 blur-[4px] rounded-full border border-white/10 transition-all duration-500 opacity-60 scale-95",
                                "absolute top-[38%] left-1/2 -translate-x-1/2 w-16 h-4 bg-cyan-400/80 blur-[2px] rounded-full shadow-[0_0_15px_rgba(34,211,238,0.8)] border border-white/30 transition-all duration-500 opacity-100 scale-100",
                            ),
                            "absolute top-[38%] left-1/2 -translate-x-1/2 w-0 h-4 bg-cyan-400/0 blur-[10px] transition-all duration-500 opacity-0 scale-50",
                        ),
                    ),
                    class_name=rx.match(
                        LoginUIState.avatar_state,
                        ("idle", "animate-float mb-8 relative"),
                        ("typing", "scale-105 rotate-3 transition-all duration-500 mb-8 relative"),
                        ("hidden", "scale-95 transition-all duration-500 mb-8 relative"),
                        "animate-float mb-8 relative",
                    ),
                ),
                rx.el.h1(
                    "Welcome Back",
                    class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-extrabold text-white text-center mb-2 tracking-tight", "text-3xl font-extrabold text-gray-900 text-center mb-2 tracking-tight"),
                ),
                rx.el.p(
                    "Log in to your MediCare account",
                    class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 text-center mb-8 font-medium", "text-gray-500 text-center mb-8 font-medium"),
                ),
                rx.cond(
                    AuthState.login_error != "",
                    rx.el.div(
                        rx.icon("triangle-alert", class_name="h-4 w-4 mr-2"),
                        AuthState.login_error,
                        class_name="flex items-center text-rose-500 text-sm mb-6 text-center p-3 bg-rose-500/10 rounded-xl border border-rose-500/20 font-bold",
                    ),
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label(
                            "Email Address",
                            class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2"),
                        ),
                        rx.el.div(
                            rx.icon("mail", class_name="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400"),
                            rx.el.input(
                                placeholder="you@medicare.com",
                                name="email",
                                type="email",
                                class_name=rx.cond(ThemeState.theme == "dark", "w-full pl-12 pr-4 py-3.5 rounded-xl text-white font-medium bg-white/5 border border-white/10 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600", "w-full pl-12 pr-4 py-3.5 rounded-xl text-gray-900 font-medium bg-gray-50 border border-gray-200 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all placeholder:text-gray-400"),
                                on_focus=LoginUIState.set_typing,
                                on_blur=LoginUIState.set_idle,
                            ),
                            class_name="relative",
                        ),
                        class_name="mb-5",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Password",
                            class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2"),
                        ),
                        rx.el.div(
                            rx.icon("lock", class_name="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400"),
                            rx.el.input(
                                placeholder="••••••••",
                                name="password",
                                type=rx.cond(LoginUIState.show_password, "text", "password"),
                                class_name=rx.cond(ThemeState.theme == "dark", "w-full pl-12 pr-12 py-3.5 rounded-xl text-white font-medium bg-white/5 border border-white/10 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600", "w-full pl-12 pr-12 py-3.5 rounded-xl text-gray-900 font-medium bg-gray-50 border border-gray-200 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all placeholder:text-gray-400"),
                                on_focus=LoginUIState.set_hidden,
                                on_blur=LoginUIState.set_idle,
                            ),
                            rx.el.button(
                                rx.icon(rx.cond(LoginUIState.show_password, "eye-off", "eye"), class_name="w-5 h-5"),
                                type="button",
                                on_click=LoginUIState.toggle_password,
                                class_name="absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 hover:text-cyan-400 transition-colors",
                            ),
                            class_name="relative",
                        ),
                        class_name="mb-8",
                    ),
                    rx.el.button(
                        "Sign In",
                        type="submit",
                        class_name="w-full py-4 rounded-xl font-bold text-white text-lg bg-gradient-to-r from-cyan-500 to-blue-600 hover:shadow-[0_0_20px_rgba(34,211,238,0.4)] transition-all hover:-translate-y-0.5 active:scale-95 btn-press",
                    ),
                    on_submit=AuthState.login,
                ),
                rx.el.div(
                    rx.el.p(
                        "Don't have an account?",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 mr-2", "text-gray-500 mr-2")
                    ),
                    rx.el.a(
                        "Create one now",
                        href="/register",
                        class_name="text-cyan-400 hover:text-cyan-300 font-bold transition-colors",
                    ),
                    class_name="mt-8 flex justify-center text-sm",
                ),
                class_name=rx.cond(ThemeState.theme == "dark", "w-full max-w-md p-10 rounded-[2.5rem] border border-white/10 bg-white/[0.03] backdrop-blur-3xl shadow-[0_0_50px_rgba(0,0,0,0.5)] relative z-10 animate-fade-in-up", "w-full max-w-md p-10 rounded-[2.5rem] border border-gray-200 bg-white/95 backdrop-blur-3xl shadow-2xl relative z-10 animate-fade-in-up"),
            ),
            class_name="py-20 w-full flex items-center justify-center relative z-10",
        ),
        class_name=rx.cond(ThemeState.theme == "dark", "relative overflow-hidden flex flex-col items-center justify-center py-12", "relative overflow-hidden flex flex-col items-center justify-center bg-gray-50/50 py-12"),
    )