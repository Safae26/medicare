import reflex as rx
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState


def profile_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h1(
                "Your Profile",
                class_name=rx.cond(
                    ThemeState.theme == "dark", 
                    "text-4xl font-[900] bg-gradient-to-r from-white via-cyan-300 to-blue-500 bg-clip-text text-transparent tracking-[-0.05em] mb-10 font-['Outfit']", 
                    "text-4xl font-[900] bg-gradient-to-r from-gray-900 via-cyan-600 to-blue-700 bg-clip-text text-transparent tracking-[-0.05em] mb-10 font-['Outfit']"
                ),
            ),
            
            rx.cond(
                (AuthState.current_user["role"] == "user") & 
                ((AuthState.current_user["age"] == "") | (AuthState.current_user["gender"] == "") | (AuthState.current_user["phone"] == "")),
                rx.el.div(
                    rx.icon("triangle-alert", class_name="w-5 h-5 mr-2"),
                    rx.el.span("Please complete your profile to unlock all features."),
                    class_name="flex items-center justify-center p-4 mb-8 rounded-xl bg-amber-500/20 text-amber-500 border border-amber-500/30 font-bold animate-pulse-glow",
                )
            ),
            
            rx.el.div(
                rx.el.div(
                    # Left Column: Avatar and Info
                    rx.el.div(
                        rx.upload.root(
                            rx.cond(
                                AuthState.current_user["profile_picture"] != "",
                                rx.image(
                                    src=rx.get_upload_url(
                                        AuthState.current_user["profile_picture"]
                                    ),
                                    class_name="w-40 h-40 rounded-full object-cover border-4 border-cyan-500/30 shadow-[0_0_30px_rgba(6,182,212,0.2)]",
                                ),
                                rx.image(
                                    src="/placeholder.svg",
                                    class_name="w-40 h-40 rounded-full object-cover border-4 border-cyan-500/30 shadow-[0_0_30px_rgba(6,182,212,0.1)]",
                                ),
                            ),
                            rx.el.div(
                                rx.icon("camera", class_name="w-5 h-5 text-white"),
                                class_name="absolute bottom-2 right-2 bg-cyan-500 p-2.5 rounded-full shadow-lg cursor-pointer hover:scale-110 transition-transform",
                            ),
                            id="avatar_upload",
                            accept={"image/*": [".png", ".jpg", ".jpeg"]},
                            max_files=1,
                            on_drop=AuthState.upload_profile_picture,
                            class_name="relative w-40 h-40 mx-auto cursor-pointer",
                        ),
                        rx.el.div(
                            rx.el.h2(AuthState.current_user["username"], class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-bold text-white mt-4", "text-2xl font-bold text-gray-900 mt-4")),
                            rx.el.span(
                                AuthState.current_user["role"],
                                class_name="inline-block px-3 py-1 rounded-full bg-cyan-500/10 text-cyan-400 text-[10px] font-bold uppercase tracking-widest border border-cyan-500/20 mt-2",
                            ),
                            class_name="text-center",
                        ),
                        class_name="md:col-span-1 flex flex-col items-center justify-start py-6",
                    ),
                    
                    # Right Column: Form Fields
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.el.label("Email Address", class_name=rx.cond(ThemeState.theme == "dark", "block text-xs font-bold text-gray-500 uppercase tracking-wider mb-2", "block text-xs font-bold text-gray-400 uppercase tracking-wider mb-2")),
                                rx.el.input(
                                    disabled=True,
                                    class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/[0.02] border border-white/5 text-gray-500 cursor-not-allowed", "w-full p-3.5 rounded-xl bg-gray-50 border border-gray-100 text-gray-400 cursor-not-allowed"),
                                    value=AuthState.current_user["email"],
                                ),
                            ),
                            rx.el.div(
                                rx.el.label("Phone Number", class_name=rx.cond(ThemeState.theme == "dark", "block text-xs font-bold text-gray-500 uppercase tracking-wider mb-2", "block text-xs font-bold text-gray-400 uppercase tracking-wider mb-2")),
                                rx.el.input(
                                    placeholder="+1 234 567 890",
                                    class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 outline-none transition-all focus:ring-1 focus:ring-cyan-400/30", "w-full p-3.5 rounded-xl bg-white border border-gray-200 text-gray-900 focus:border-cyan-500 outline-none transition-all focus:ring-1 focus:ring-cyan-500/30"),
                                    value=AuthState.edit_phone,
                                    on_change=AuthState.set_edit_phone,
                                ),
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6",
                        ),
                        
                        rx.el.div(
                            rx.el.div(
                                rx.el.label("Age", class_name=rx.cond(ThemeState.theme == "dark", "block text-xs font-bold text-gray-500 uppercase tracking-wider mb-2", "block text-xs font-bold text-gray-400 uppercase tracking-wider mb-2")),
                                rx.el.input(
                                    placeholder="e.g. 25",
                                    class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 outline-none transition-all", "w-full p-3.5 rounded-xl bg-white border border-gray-200 text-gray-900 focus:border-cyan-500 outline-none transition-all"),
                                    value=AuthState.edit_age,
                                    on_change=AuthState.set_edit_age,
                                ),
                            ),
                            rx.el.div(
                                rx.el.label("Gender", class_name=rx.cond(ThemeState.theme == "dark", "block text-xs font-bold text-gray-500 uppercase tracking-wider mb-2", "block text-xs font-bold text-gray-400 uppercase tracking-wider mb-2")),
                                rx.el.input(
                                    placeholder="e.g. Female",
                                    class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 outline-none transition-all", "w-full p-3.5 rounded-xl bg-white border border-gray-200 text-gray-900 focus:border-cyan-500 outline-none transition-all"),
                                    value=AuthState.edit_gender,
                                    on_change=AuthState.set_edit_gender,
                                ),
                            ),
                            class_name="grid grid-cols-2 gap-6 mb-6",
                        ),
                        
                        rx.el.div(
                            rx.el.label("Bio", class_name=rx.cond(ThemeState.theme == "dark", "block text-xs font-bold text-gray-500 uppercase tracking-wider mb-2", "block text-xs font-bold text-gray-400 uppercase tracking-wider mb-2")),
                            rx.el.textarea(
                                placeholder="Tell us a little about yourself...",
                                class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 outline-none transition-all min-h-[120px]", "w-full p-3.5 rounded-xl bg-white border border-gray-200 text-gray-900 focus:border-cyan-500 outline-none transition-all min-h-[120px]"),
                                value=AuthState.edit_bio,
                                on_change=AuthState.set_edit_bio,
                            ),
                            class_name="mb-8",
                        ),
                        
                        rx.el.div(
                            rx.el.button(
                                "Save Profile Changes",
                                on_click=AuthState.save_profile,
                                class_name="w-full py-4 rounded-xl font-bold text-white text-lg bg-gradient-to-r from-cyan-500 to-blue-600 hover:shadow-[0_0_25px_rgba(6,182,212,0.5)] transition-all duration-300 btn-press hover:-translate-y-1",
                            ),
                            class_name="mb-10",
                        ),

                        rx.el.div(
                            rx.el.div(
                                rx.el.label(
                                    "Theme Preference",
                                    class_name=rx.cond(ThemeState.theme == "dark", "text-sm font-bold text-gray-300", "text-sm font-bold text-gray-700"),
                                ),
                                rx.el.button(
                                    rx.cond(ThemeState.theme == "dark", rx.icon("sun", class_name="w-4 h-4 mr-2"), rx.icon("moon", class_name="w-4 h-4 mr-2")),
                                    rx.cond(ThemeState.theme == "dark", "Light Mode", "Dark Mode"),
                                    on_click=ThemeState.toggle_theme,
                                    class_name=rx.cond(ThemeState.theme == "dark", "flex items-center px-4 py-2 rounded-xl bg-white/10 text-white hover:bg-white/20 transition-all font-bold text-xs uppercase tracking-widest", "flex items-center px-4 py-2 rounded-xl bg-gray-100 text-gray-900 hover:bg-gray-200 transition-all font-bold text-xs uppercase tracking-widest"),
                                ),
                                class_name="flex items-center justify-between pt-8 border-t border-gray-100 dark:border-white/5",
                            ),
                        ),
                        class_name="md:col-span-2",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-12",
                ),
                class_name=rx.cond(ThemeState.theme == "dark", "p-8 md:p-12 rounded-[3rem] bg-white/[0.03] border border-white/10 shadow-[0_0_80px_rgba(0,0,0,0.3)] max-w-5xl mx-auto backdrop-blur-3xl relative overflow-hidden", "p-8 md:p-12 rounded-[3rem] bg-white border border-gray-200 shadow-[0_30px_100px_rgba(0,0,0,0.1)] max-w-5xl mx-auto backdrop-blur-3xl"),
            ),
        ),
        class_name="py-12 px-4 w-full flex justify-center",
    )