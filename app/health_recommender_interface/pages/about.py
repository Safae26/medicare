import reflex as rx
from health_recommender_interface.states.theme_state import ThemeState


def tech_badge(label: str) -> rx.Component:
    return rx.el.span(
        label,
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "px-4 py-1.5 rounded-full bg-cyan-500/10 border border-cyan-500/30 text-cyan-400 text-xs font-bold uppercase tracking-wider hover:bg-cyan-500/20 hover:scale-105 transition-all cursor-default",
            "px-4 py-1.5 rounded-full bg-cyan-50 border border-cyan-200 text-cyan-600 text-xs font-bold uppercase tracking-wider hover:bg-cyan-100 hover:scale-105 transition-all cursor-default",
        ),
    )


def feature_item(
    icon: str, title: str, description: str, color_class: str
) -> rx.Component:
    accent_color = rx.match(
        color_class,
        ("text-cyan-400", "from-cyan-500/20 to-cyan-500/5 text-cyan-400 border-cyan-500/30 shadow-cyan-500/20"),
        ("text-violet-400", "from-violet-500/20 to-violet-500/5 text-violet-400 border-violet-500/30 shadow-violet-500/20"),
        ("text-amber-400", "from-amber-500/20 to-amber-500/5 text-amber-400 border-amber-500/30 shadow-amber-500/20"),
        ("text-emerald-400", "from-emerald-500/20 to-emerald-500/5 text-emerald-400 border-emerald-500/30 shadow-emerald-500/20"),
        ("text-rose-400", "from-rose-500/20 to-rose-500/5 text-rose-400 border-rose-500/30 shadow-rose-500/20"),
        ("text-indigo-400", "from-indigo-500/20 to-indigo-500/5 text-indigo-400 border-indigo-500/30 shadow-indigo-500/20"),
        "from-cyan-500/20 to-cyan-500/5 text-cyan-400 border-cyan-500/30 shadow-cyan-500/20",
    )
    
    glow_color = rx.match(
        color_class,
        ("text-cyan-400", "bg-cyan-500/10"),
        ("text-violet-400", "bg-violet-500/10"),
        ("text-amber-400", "bg-amber-500/10"),
        ("text-emerald-400", "bg-emerald-500/10"),
        ("text-rose-400", "bg-rose-500/10"),
        ("text-indigo-400", "bg-indigo-500/10"),
        "bg-cyan-500/10",
    )

    return rx.el.div(
        # Holographic shimmer effect
        rx.el.div(class_name="absolute inset-0 bg-gradient-to-tr from-white/[0.02] via-white/[0.1] to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-700 pointer-events-none"),
        
        # Dynamic accent glow
        rx.el.div(class_name=f"absolute -top-1/4 -right-1/4 w-1/2 h-1/2 rounded-full {glow_color} blur-[120px] pointer-events-none group-hover:scale-150 transition-all duration-700 opacity-50"),
        
        rx.el.div(
            rx.icon(icon, class_name=f"h-8 w-8 {color_class}"),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                f"w-20 h-20 rounded-[2rem] bg-gradient-to-br {accent_color} border flex items-center justify-center mb-10 shadow-2xl group-hover:rotate-[10deg] transition-all duration-500",
                f"w-20 h-20 rounded-[2rem] bg-gradient-to-br {accent_color} border flex items-center justify-center mb-10 shadow-xl group-hover:rotate-[10deg] transition-all duration-500",
            ),
        ),
        rx.el.h3(
            title,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "text-3xl font-[900] mb-5 text-white tracking-tight font-['Outfit'] group-hover:text-cyan-400 transition-colors",
                "text-3xl font-[900] mb-5 text-gray-900 tracking-tight font-['Outfit'] group-hover:text-cyan-600 transition-colors",
            ),
        ),
        rx.el.p(
            description,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "text-gray-400 text-lg leading-relaxed font-medium group-hover:text-gray-200 transition-colors",
                "text-gray-600 text-lg leading-relaxed font-medium group-hover:text-gray-800 transition-colors",
            ),
        ),
        
        # Learn more indicator
        rx.el.div(
            rx.el.span("Explore Intelligence", class_name="text-[10px] font-black uppercase tracking-[0.2em] mr-2"),
            rx.icon("arrow-right", class_name="h-4 w-4 transform group-hover:translate-x-2 transition-transform"),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "mt-10 flex items-center text-gray-500 group-hover:text-cyan-400 transition-colors",
                "mt-10 flex items-center text-gray-400 group-hover:text-cyan-600 transition-colors",
            ),
        ),
        
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "relative p-10 rounded-[3.5rem] min-w-[300px] md:min-w-[400px] shrink-0 snap-center bg-white/[0.02] border border-white/10 backdrop-blur-3xl hover:-translate-y-6 hover:shadow-[0_50px_100px_rgba(0,0,0,0.6)] hover:bg-white/[0.05] hover:border-white/30 transition-all duration-500 group overflow-hidden cursor-default shadow-2xl",
            "relative p-10 rounded-[4rem] min-w-[300px] md:min-w-[400px] shrink-0 snap-center bg-white border border-gray-100 shadow-[0_30px_60px_rgba(0,0,0,0.05)] hover:-translate-y-6 hover:shadow-[0_50px_100px_rgba(0,0,0,0.1)] hover:border-cyan-200 transition-all duration-500 group overflow-hidden cursor-default",
        ),
    )


def workflow_step(num: str, icon: str, title: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                num,
                class_name="absolute -top-3 -right-3 w-8 h-8 rounded-full bg-gradient-to-br from-cyan-400 to-blue-600 flex items-center justify-center text-white text-xs font-bold shadow-lg z-20",
            ),
            rx.icon(icon, class_name="h-10 w-10 text-cyan-400"),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-8 rounded-[2rem] bg-gradient-to-br from-white/[0.08] to-white/[0.02] border border-white/10 flex items-center justify-center shadow-[0_0_30px_rgba(0,0,0,0.5)] backdrop-blur-xl group-hover:border-cyan-500/50 group-hover:shadow-[0_0_30px_rgba(34,211,238,0.2)] transition-all duration-300",
                "p-8 rounded-[2rem] bg-white border border-gray-200 flex items-center justify-center shadow-xl group-hover:border-cyan-300 group-hover:shadow-[0_0_30px_rgba(34,211,238,0.1)] transition-all duration-300",
            ),
        ),
        rx.el.p(
            title,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "text-sm font-semibold text-gray-300 text-center mt-6",
                "text-sm font-semibold text-gray-700 text-center mt-6",
            ),
        ),
        class_name="flex flex-col items-center relative z-10 flex-1 group hover:-translate-y-2 transition-all duration-300 cursor-default",
    )


def stat_mini_card(val: str, label: str) -> rx.Component:
    return rx.el.div(
        rx.el.h4(
            val,
            class_name="text-5xl font-black bg-gradient-to-r from-cyan-400 to-blue-600 bg-clip-text text-transparent drop-shadow-[0_0_15px_rgba(34,211,238,0.3)]",
        ),
        rx.el.p(
            label,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "text-[10px] font-black text-gray-500 uppercase tracking-[0.3em] mt-3",
                "text-[10px] font-black text-gray-400 uppercase tracking-[0.3em] mt-3",
            ),
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "relative p-10 rounded-[3rem] bg-white/[0.03] border-l-4 border-cyan-500 border-y border-r border-white/10 flex flex-col items-start justify-center w-full hover:-translate-y-3 hover:shadow-[0_30px_60px_rgba(34,211,238,0.2)] hover:bg-white/[0.06] transition-all duration-500 backdrop-blur-3xl shadow-[0_20px_50px_rgba(0,0,0,0.4)] group overflow-hidden",
            "relative p-10 rounded-[3rem] bg-white border-l-4 border-cyan-500 border-y border-r border-gray-200 flex flex-col items-start justify-center w-full shadow-xl hover:-translate-y-3 hover:shadow-[0_30px_60px_rgba(0,0,0,0.05)] transition-all duration-500",
        ),
    )


def about_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            # Premium glowing gradient orbs for the hero section
            # State-of-the-art interactive background
            rx.cond(
                ThemeState.theme == "dark",
                rx.el.div(
                    rx.el.div(class_name="absolute top-[-10%] left-[-10%] w-[60vw] h-[60vw] rounded-full bg-cyan-600/20 blur-[120px] animate-pulse-glow pointer-events-none"),
                    rx.el.div(class_name="absolute bottom-[20%] right-[-5%] w-[50vw] h-[50vw] rounded-full bg-indigo-600/20 blur-[120px] animate-float pointer-events-none"),
                    rx.el.div(class_name="absolute top-[40%] left-[30%] w-[40vw] h-[40vw] rounded-full bg-fuchsia-600/10 blur-[120px] animate-pulse pointer-events-none"),
                    class_name="absolute inset-0 overflow-hidden pointer-events-none z-0",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "MediCare",
                        class_name="text-8xl lg:text-9xl font-black bg-gradient-to-r from-cyan-300 via-blue-500 to-indigo-600 bg-clip-text text-transparent mb-6 tracking-tighter animate-gradient bg-[length:200%_auto] drop-shadow-[0_0_30px_rgba(34,211,238,0.3)]",
                    ),
                    rx.el.p(
                        "Personalized Treatment Guide & Symptom Checker",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-2xl text-white font-semibold mb-6",
                            "text-2xl text-gray-900 font-semibold mb-6",
                        ),
                    ),
                    rx.el.p(
                        "Revolutionizing healthcare through state-of-the-art predictive analytics.",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-gray-400 text-lg leading-relaxed max-w-xl",
                            "text-gray-600 text-lg leading-relaxed max-w-xl",
                        ),
                    ),
                    class_name="flex flex-col items-start text-left",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.html(
                            """
                            <script src="https://unpkg.com/@lottiefiles/lottie-player@latest/dist/lottie-player.js"></script>
                            <lottie-player src="/Live%20chatbot.json" background="transparent" speed="1" style="width: 100%; max-width: 500px; height: auto; aspect-ratio: 1/1;" loop autoplay></lottie-player>
                            """
                        ),
                        class_name="relative flex items-center justify-center animate-float",
                    ),
                    class_name="flex justify-center lg:justify-end",
                ),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center relative z-10 max-w-7xl mx-auto px-6 w-full",
            ),
            class_name="flex flex-col items-center py-24 mb-20 relative overflow-hidden",
        ),
        rx.el.section(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "What is MediCare?",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-4xl font-bold mb-6 text-white tracking-tight",
                            "text-4xl font-bold mb-6 text-gray-900 tracking-tight",
                        ),
                    ),
                    rx.el.p(
                        "MediCare is an AI health ecosystem providing symptom prediction with 95%+ accuracy. We process vitals and patterns to offer immediate risk scoring and treatment roadmaps.",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-gray-400 text-lg leading-relaxed mb-12 max-w-3xl",
                            "text-gray-600 text-lg leading-relaxed mb-12 max-w-3xl",
                        ),
                    ),
                ),
                rx.el.div(
                    stat_mini_card("95%+", "Accuracy"),
                    stat_mini_card("15+", "Diseases"),
                    stat_mini_card("1000+", "Requests/min"),
                    class_name="grid grid-cols-1 sm:grid-cols-3 gap-6",
                ),
                class_name="max-w-7xl mx-auto px-6 mb-32",
            )
        ),
        rx.el.section(
            rx.el.div(
                # Premium Navigation Controls
                rx.el.div(
                    rx.el.button(
                        rx.icon("arrow-left", class_name=rx.cond(ThemeState.theme == "dark", "h-5 w-5 text-white", "h-5 w-5 text-gray-900")),
                        on_click=rx.call_script("document.getElementById('features-carousel').scrollBy({left: -500, behavior: 'smooth'})"),
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "w-14 h-14 rounded-2xl bg-white/5 border border-white/10 flex items-center justify-center hover:bg-white/10 hover:border-cyan-500/50 transition-all hover:scale-110 active:scale-95",
                            "w-14 h-14 rounded-2xl bg-white border border-gray-200 flex items-center justify-center shadow-lg hover:bg-gray-50 hover:border-cyan-400 transition-all hover:scale-110 active:scale-95",
                        ),
                    ),
                    rx.el.button(
                        rx.icon("arrow-right", class_name=rx.cond(ThemeState.theme == "dark", "h-5 w-5 text-white", "h-5 w-5 text-gray-900")),
                        on_click=rx.call_script("document.getElementById('features-carousel').scrollBy({left: 500, behavior: 'smooth'})"),
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "w-14 h-14 rounded-2xl bg-white/5 border border-white/10 flex items-center justify-center hover:bg-white/10 hover:border-cyan-500/50 transition-all hover:scale-110 active:scale-95",
                            "w-14 h-14 rounded-2xl bg-white border border-gray-200 flex items-center justify-center shadow-lg hover:bg-gray-50 hover:border-cyan-400 transition-all hover:scale-110 active:scale-95",
                        ),
                    ),
                    class_name="absolute top-1/2 -translate-y-1/2 left-0 right-0 flex justify-between px-4 z-30 pointer-events-none [&>button]:pointer-events-auto hidden lg:flex",
                ),
                
                # Dynamic Fades
                rx.el.div(class_name=rx.cond(ThemeState.theme == "dark", "absolute left-0 top-0 bottom-0 w-40 bg-gradient-to-r from-[#020617] via-[#020617]/50 to-transparent z-20 pointer-events-none", "absolute left-0 top-0 bottom-0 w-40 bg-gradient-to-r from-white via-white/50 to-transparent z-20 pointer-events-none")),
                rx.el.div(class_name=rx.cond(ThemeState.theme == "dark", "absolute right-0 top-0 bottom-0 w-40 bg-gradient-to-l from-[#020617] via-[#020617]/50 to-transparent z-20 pointer-events-none", "absolute right-0 top-0 bottom-0 w-40 bg-gradient-to-l from-white via-white/50 to-transparent z-20 pointer-events-none")),
                
                rx.el.div(
                    feature_item("zap", "Instant Predictions", "95%+ accuracy using ensemble ML models (RF, GB, LR).", "text-cyan-400"),
                    feature_item("pill", "Treatment Database", "Comprehensive medicine & advice for 15+ diseases.", "text-violet-400"),
                    feature_item("bar-chart-3", "Risk Assessment", "Low/Medium/High risk scoring with confidence scores.", "text-amber-400"),
                    feature_item("globe", "Scalable Platform", "Reflex backend handles thousands of concurrent requests.", "text-emerald-400"),
                    feature_item("shield-check", "RBAC Security", "Military-grade role-based access for all user tiers.", "text-rose-400"),
                    feature_item("database", "Hybrid Filtering", "Next-gen recommendation engine using surprise-based ML.", "text-indigo-400"),
                    id="features-carousel",
                    class_name="flex overflow-x-auto gap-12 pb-32 max-w-[90vw] mx-auto snap-x snap-mandatory scroll-smooth [scrollbar-width:none] [&::-webkit-scrollbar]:hidden relative z-10 px-[10vw]",
                ),
                class_name="relative w-full overflow-hidden",
            )
        ),
        class_name="min-h-screen pb-32 relative",
    )