import reflex as rx
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState


def verify_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "mail-check",
                        class_name="h-10 w-10 text-cyan-400 mx-auto drop-shadow-[0_0_15px_rgba(34,211,238,0.8)]",
                    ),
                    class_name="w-20 h-20 rounded-[2rem] bg-cyan-500/10 border border-white/20 flex items-center justify-center mx-auto mb-8 shadow-2xl relative z-10 animate-float",
                ),
                rx.el.h1(
                    "Verify Your Email",
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-4xl font-[900] text-center text-white mb-4 tracking-[-0.05em] font-['Outfit']",
                        "text-4xl font-[900] text-center text-gray-900 mb-4 tracking-[-0.05em] font-['Outfit']",
                    ),
                ),
                rx.el.p(
                    f"A security code was sent to {AuthState.verification_email}",
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-center text-gray-400 mb-12 font-medium max-w-xs mx-auto",
                        "text-center text-gray-500 mb-12 font-medium max-w-xs mx-auto",
                    ),
                ),
                rx.cond(
                    AuthState.verification_error != "",
                    rx.el.div(
                        rx.icon("triangle-alert", class_name="h-4 w-4 mr-2"),
                        AuthState.verification_error,
                        class_name="flex items-center justify-center text-rose-500 text-sm mb-8 text-center p-4 bg-rose-500/10 rounded-2xl border border-rose-500/20 font-bold",
                    ),
                ),
                rx.el.form(
                    rx.el.div(
                        rx.icon(
                            "key-round",
                            class_name="absolute left-6 top-1/2 -translate-y-1/2 h-6 w-6 text-cyan-400/50",
                        ),
                        rx.el.input(
                            placeholder="6-DIGIT CODE",
                            name="token",
                            type="text",
                            max_length=6,
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "w-full pl-16 pr-6 py-5 rounded-2xl border border-white/10 bg-white/5 text-white text-center text-3xl tracking-[0.4em] font-[900] focus:border-cyan-400 outline-none transition-all shadow-inner placeholder:text-gray-800",
                                "w-full pl-16 pr-6 py-5 rounded-2xl border border-gray-200 bg-gray-50 text-gray-900 text-center text-3xl tracking-[0.4em] font-[900] focus:border-cyan-500 outline-none transition-all shadow-inner placeholder:text-gray-300",
                            ),
                        ),
                        class_name="relative mb-10 group",
                    ),
                    rx.el.button(
                        "Verify & Finalize",
                        type="submit",
                        class_name="w-full py-5 rounded-2xl font-black text-white text-lg bg-gradient-to-r from-cyan-500 to-blue-600 hover:shadow-[0_0_30px_rgba(34,211,238,0.5)] transition-all hover:-translate-y-1 active:scale-95 shadow-xl shadow-cyan-500/20",
                    ),
                    on_submit=AuthState.verify_email,
                ),
                rx.el.div(
                    rx.el.p(
                        "Didn't receive a code?",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-gray-500 mr-2", "text-gray-400 mr-2")
                    ),
                    rx.el.button(
                        "Resend Link",
                        on_click=AuthState.resend_verification,
                        class_name="text-cyan-400 hover:text-cyan-300 font-bold transition-colors cursor-pointer",
                    ),
                    class_name="mt-10 flex justify-center text-sm font-medium",
                ),
                rx.el.div(
                    rx.el.button(
                        "🚨 DEBUG: Bypass & Auto-Verify (Local Only)",
                        on_click=AuthState.bypass_verification,
                        class_name="text-rose-400/70 hover:text-rose-400 text-xs font-bold transition-all p-2 rounded-lg border border-rose-400/20 hover:bg-rose-400/5 mt-4",
                    ),
                    class_name="flex justify-center",
                ),
                rx.el.a(
                    "Back to login",
                    href="/login",
                    class_name="mt-6 block text-center text-sm text-gray-500 hover:text-gray-400 transition-colors",
                ),
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "w-full max-w-xl p-12 md:p-16 rounded-[3.5rem] bg-[#020617]/40 backdrop-blur-3xl border border-white/10 shadow-[0_0_80px_rgba(0,0,0,0.6)] animate-fade-in-up relative z-10",
                    "w-full max-w-xl p-12 md:p-16 rounded-[3.5rem] bg-white/95 backdrop-blur-3xl border border-gray-200 shadow-2xl animate-fade-in-up relative z-10",
                ),
            ),
            class_name="w-full flex items-center justify-center min-h-[85vh]",
        ),
        class_name="min-h-screen px-4 relative flex items-center justify-center",
    )