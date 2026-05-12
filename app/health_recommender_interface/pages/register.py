import reflex as rx
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState


def register_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(class_name="absolute top-[-10%] right-[-10%] w-[500px] h-[500px] bg-cyan-600/30 rounded-full blur-[120px] mix-blend-screen pointer-events-none"),
        rx.el.div(class_name="absolute bottom-[-10%] left-[-10%] w-[600px] h-[600px] bg-blue-600/20 rounded-full blur-[150px] mix-blend-screen pointer-events-none"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "dna",
                        class_name="h-10 w-10 text-cyan-400 mx-auto animate-pulse-glow",
                    ),
                    class_name="w-20 h-20 rounded-full bg-cyan-500/10 border border-cyan-500/20 flex items-center justify-center mx-auto mb-6 shadow-[0_0_30px_rgba(34,211,238,0.2)]",
                ),
                rx.el.h1(
                    "Create Account",
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-3xl font-extrabold text-white text-center mb-2 tracking-tight",
                        "text-3xl font-extrabold text-gray-900 text-center mb-2 tracking-tight",
                    ),
                ),
                rx.el.p(
                    "Join MediCare today",
                    class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 text-center mb-8 font-medium", "text-gray-500 text-center mb-8 font-medium"),
                ),
                rx.cond(
                    AuthState.register_error != "",
                    rx.el.div(
                        rx.icon("triangle-alert", class_name="h-4 w-4 mr-2"),
                        AuthState.register_error,
                        class_name="flex items-center text-rose-500 text-sm mb-6 text-center p-3 bg-rose-500/10 rounded-xl border border-rose-500/20 font-bold",
                    ),
                ),
                rx.el.form(
                    rx.el.div(
                        # Column 1
                        rx.el.div(
                            rx.el.div(
                                rx.el.label(
                                    "Username",
                                    class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2"),
                                ),
                                rx.el.div(
                                    rx.icon("user", class_name="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400"),
                                    rx.el.input(
                                        placeholder="Choose a username",
                                        name="username",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-white font-medium bg-white/5 border border-white/10 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-gray-900 font-medium bg-gray-50 border border-gray-200 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all placeholder:text-gray-400",
                                        ),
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
                                        type="password",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-white font-medium bg-white/5 border border-white/10 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-gray-900 font-medium bg-gray-50 border border-gray-200 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all placeholder:text-gray-400",
                                        ),
                                    ),
                                    class_name="relative",
                                ),
                                class_name="mb-5",
                            ),
                        ),
                        # Column 2
                        rx.el.div(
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
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-white font-medium bg-white/5 border border-white/10 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-gray-900 font-medium bg-gray-50 border border-gray-200 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all placeholder:text-gray-400",
                                        ),
                                    ),
                                    class_name="relative",
                                ),
                                class_name="mb-5",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Confirm Password",
                                    class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2"),
                                ),
                                rx.el.div(
                                    rx.icon("lock", class_name="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400"),
                                    rx.el.input(
                                        placeholder="••••••••",
                                        name="confirm_password",
                                        type="password",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-white font-medium bg-white/5 border border-white/10 focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600",
                                            "w-full pl-12 pr-4 py-3.5 rounded-xl text-gray-900 font-medium bg-gray-50 border border-gray-200 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all placeholder:text-gray-400",
                                        ),
                                    ),
                                    class_name="relative",
                                ),
                                class_name="mb-5",
                            ),
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 gap-x-8",
                    ),
                    
                    # Password Requirements Hint
                    rx.el.div(
                        rx.el.p(
                            "Password must contain:",
                            class_name=rx.cond(ThemeState.theme == "dark", "text-[10px] font-black uppercase tracking-widest text-gray-500 mb-3", "text-[10px] font-black uppercase tracking-widest text-gray-400 mb-3"),
                        ),
                        rx.el.div(
                            rx.el.div(rx.icon("circle-check", class_name="w-3 h-3 mr-1.5 text-cyan-500"), "8+ Characters", class_name="flex items-center"),
                            rx.el.div(rx.icon("circle-check", class_name="w-3 h-3 mr-1.5 text-cyan-500"), "Uppercase", class_name="flex items-center"),
                            rx.el.div(rx.icon("circle-check", class_name="w-3 h-3 mr-1.5 text-cyan-500"), "Lowercase", class_name="flex items-center"),
                            rx.el.div(rx.icon("circle-check", class_name="w-3 h-3 mr-1.5 text-cyan-500"), "Number", class_name="flex items-center"),
                            rx.el.div(rx.icon("circle-check", class_name="w-3 h-3 mr-1.5 text-cyan-500"), "Special Char", class_name="flex items-center"),
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "flex flex-wrap gap-x-6 gap-y-2 text-[11px] font-bold text-gray-400",
                                "flex flex-wrap gap-x-6 gap-y-2 text-[11px] font-bold text-gray-600"
                            ),
                        ),
                        class_name="mb-8 p-5 rounded-2xl bg-white/[0.02] border border-white/5",
                    ),
                    rx.el.button(
                        "Create Account",
                        type="submit",
                        class_name="w-full py-4 rounded-xl font-bold text-white text-lg bg-gradient-to-r from-cyan-500 to-blue-600 hover:shadow-[0_0_20px_rgba(34,211,238,0.4)] transition-all hover:-translate-y-0.5 active:scale-95 btn-press mt-4",
                    ),
                    on_submit=AuthState.register,
                ),
                rx.el.div(
                    rx.el.p(
                        "Already have an account?",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 mr-2", "text-gray-500 mr-2")
                    ),
                    rx.el.a(
                        "Sign in",
                        href="/login",
                        class_name="text-cyan-400 hover:text-cyan-300 font-bold transition-colors",
                    ),
                    class_name="mt-8 flex justify-center text-sm",
                ),
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "w-full max-w-3xl p-12 rounded-[3rem] bg-white/[0.03] backdrop-blur-3xl border border-white/10 shadow-[0_0_50px_rgba(0,0,0,0.5)] animate-fade-in-up relative z-10",
                    "w-full max-w-3xl p-12 rounded-[3rem] bg-white/95 backdrop-blur-3xl border border-gray-200 shadow-2xl animate-fade-in-up relative z-10",
                ),
            ),
            class_name="py-20 px-4 w-full flex items-center justify-center relative z-10",
        ),
        class_name=rx.cond(ThemeState.theme == "dark", "relative overflow-hidden flex flex-col items-center justify-center pt-16 py-12", "relative overflow-hidden flex flex-col items-center justify-center bg-gray-50/50 pt-16 py-12"),
    )