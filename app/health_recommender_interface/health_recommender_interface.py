import reflex as rx
from health_recommender_interface.states.health_state import HealthState
from health_recommender_interface.states.theme_state import ThemeState
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.components.ui import plan_card


def treatment_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="absolute left-4 top-1/2 transform -translate-y-1/2 text-cyan-400 h-5 w-5",
                    ),
                    rx.el.input(
                        placeholder="Search for a condition to unlock insights...",
                        on_change=HealthState.set_search_query.debounce(300),
                        on_blur=HealthState.hide_dropdown,
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "w-full pl-12 pr-4 py-4 rounded-2xl border border-white/20 bg-white/5 backdrop-blur-xl focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 focus:shadow-[0_0_20px_rgba(34,211,238,0.4)] transition-all outline-none text-white placeholder-gray-400 shadow-lg shadow-black/20",
                            "w-full pl-12 pr-4 py-4 rounded-2xl border border-gray-200 bg-white focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 transition-all outline-none text-gray-900 placeholder-gray-400 shadow-sm",
                        ),
                        default_value=HealthState.search_query,
                    ),
                    class_name="relative w-full max-w-2xl mx-auto",
                ),
                rx.cond(
                    HealthState.show_dropdown,
                    rx.el.div(
                        rx.cond(
                            HealthState.filtered_diseases.length() > 0,
                            rx.foreach(
                                HealthState.filtered_diseases,
                                lambda d, i: rx.el.div(
                                    d,
                                    on_mouse_down=lambda: HealthState.select_disease(
                                        d
                                    ),
                                    class_name=rx.match(
                                        i % 4,
                                        (
                                            0,
                                            rx.cond(
                                                ThemeState.theme == "dark",
                                                "px-6 py-3 hover:bg-white/10 cursor-pointer text-gray-200 font-medium transition-colors border-b border-white/10 last:border-0 animate-slide-in stagger-1",
                                                "px-6 py-3 hover:bg-gray-50 cursor-pointer text-gray-700 font-medium transition-colors border-b border-gray-100 last:border-0 animate-slide-in stagger-1",
                                            ),
                                        ),
                                        (
                                            1,
                                            rx.cond(
                                                ThemeState.theme == "dark",
                                                "px-6 py-3 hover:bg-white/10 cursor-pointer text-gray-200 font-medium transition-colors border-b border-white/10 last:border-0 animate-slide-in stagger-2",
                                                "px-6 py-3 hover:bg-gray-50 cursor-pointer text-gray-700 font-medium transition-colors border-b border-gray-100 last:border-0 animate-slide-in stagger-2",
                                            ),
                                        ),
                                        (
                                            2,
                                            rx.cond(
                                                ThemeState.theme == "dark",
                                                "px-6 py-3 hover:bg-white/10 cursor-pointer text-gray-200 font-medium transition-colors border-b border-white/10 last:border-0 animate-slide-in stagger-3",
                                                "px-6 py-3 hover:bg-gray-50 cursor-pointer text-gray-700 font-medium transition-colors border-b border-gray-100 last:border-0 animate-slide-in stagger-3",
                                            ),
                                        ),
                                        rx.cond(
                                            ThemeState.theme == "dark",
                                            "px-6 py-3 hover:bg-white/10 cursor-pointer text-gray-200 font-medium transition-colors border-b border-white/10 last:border-0 animate-slide-in stagger-4",
                                            "px-6 py-3 hover:bg-gray-50 cursor-pointer text-gray-700 font-medium transition-colors border-b border-gray-100 last:border-0 animate-slide-in stagger-4",
                                        ),
                                    ),
                                ),
                            ),
                            rx.el.div(
                                "No matching conditions found",
                                class_name="px-6 py-4 text-gray-400 text-sm font-medium",
                            ),
                        ),
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "absolute z-50 w-full max-w-2xl left-1/2 transform -translate-x-1/2 mt-2 bg-slate-800/95 backdrop-blur-xl rounded-xl shadow-2xl border border-white/10 max-h-60 overflow-y-auto",
                            "absolute z-50 w-full max-w-2xl left-1/2 transform -translate-x-1/2 mt-2 bg-white rounded-xl shadow-2xl border border-gray-200 max-h-60 overflow-y-auto",
                        ),
                    ),
                ),
                class_name="relative",
            ),
            class_name="mb-12",
        ),
        rx.cond(
            HealthState.selected_disease == "",
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "search", class_name="h-20 w-20 text-cyan-400/50"
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.h2(
                        "Select a condition to unlock platform insights",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-white/70 text-xl font-medium mt-2",
                            "text-gray-600 text-xl font-medium mt-2",
                        ),
                    ),
                    class_name="flex flex-col items-center",
                ),
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "flex flex-col items-center justify-center py-32 bg-white/5 backdrop-blur-xl rounded-3xl border border-white/10 shadow-xl animate-gradient bg-gradient-to-br from-white/5 to-cyan-500/5",
                    "flex flex-col items-center justify-center py-32 bg-white rounded-3xl border border-gray-200 shadow-sm",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon("brain-circuit", class_name="h-5 w-5 text-cyan-400"),
                            rx.el.span("AI DIAGNOSTIC INSIGHTS", class_name="text-[10px] font-black tracking-[0.3em] text-cyan-500/80 uppercase"),
                            class_name="flex items-center gap-3 mb-2"
                        ),
                        rx.el.h2(
                            f"Intelligence for {HealthState.selected_disease}",
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "text-4xl md:text-5xl font-black text-white mb-10 tracking-tighter drop-shadow-2xl",
                                "text-4xl md:text-5xl font-black text-gray-900 mb-10 tracking-tighter",
                            ),
                        ),
                        class_name="flex flex-col mb-4"
                    ),
                    rx.el.div(
                        plan_card(
                            "Medicines & Therapies",
                            HealthState.active_disease_data["medicines"],
                            "pill",
                            "from-violet-400 to-fuchsia-500",
                            "text-violet-400",
                            "shadow-violet-500/20",
                        ),
                        plan_card(
                            "Dietary Recommendations",
                            HealthState.active_disease_data["foods_to_eat"],
                            "apple",
                            "from-emerald-400 to-teal-500",
                            "text-emerald-400",
                            "shadow-emerald-500/20",
                        ),
                        plan_card(
                            "What to Avoid",
                            HealthState.active_disease_data["foods_to_avoid"],
                            "ban",
                            "from-rose-400 to-red-500",
                            "text-rose-400",
                            "shadow-rose-500/20",
                        ),
                        plan_card(
                            "Precautions & Advice",
                            HealthState.active_disease_data["precautions"],
                            "shield-alert",
                            "from-amber-400 to-orange-500",
                            "text-amber-400",
                            "shadow-amber-500/20",
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                    ),
                    rx.cond(
                        HealthState.hybrid_recommendations.length() > 0,
                        rx.el.div(
                            rx.el.h3(
                                "🔗 Hybrid Recommendations (Content + Collaborative)",
                                class_name="text-xl font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent mb-2",
                            ),
                            rx.el.p(
                                "Combines TF-IDF content similarity (60%) with collaborative filtering (40%)",
                                class_name="text-xs text-gray-500 mb-4",
                            ),
                            rx.foreach(
                                HealthState.hybrid_recommendations,
                                lambda r: rx.el.div(
                                    rx.el.div(
                                        rx.el.span(
                                            r["disease"].to(str),
                                            class_name=rx.cond(
                                                ThemeState.theme == "dark",
                                                "font-bold text-white",
                                                "font-bold text-gray-900",
                                            ),
                                        ),
                                        rx.el.span(
                                            f"Score: {r['score'].to(float) * 100:.0f}%",
                                            class_name="text-cyan-400 text-xs font-semibold",
                                        ),
                                        class_name="flex justify-between items-center mb-1",
                                    ),
                                    rx.el.div(
                                        rx.el.div(
                                            class_name="h-full bg-gradient-to-r from-cyan-400 to-blue-500 rounded-full",
                                            style={
                                                "width": f"{r['score'].to(float) * 100}%"
                                            },
                                        ),
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "w-full h-1.5 bg-white/10 rounded-full overflow-hidden mb-2",
                                            "w-full h-1.5 bg-gray-200 rounded-full overflow-hidden mb-2",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.span(
                                            f"Content: {r['content_score'].to(float) * 100:.0f}%",
                                            class_name="text-xs text-emerald-400 font-medium",
                                        ),
                                        rx.el.span(
                                            f"Collab: {r['collab_score'].to(float) * 100:.0f}%",
                                            class_name="text-xs text-violet-400 font-medium",
                                        ),
                                        class_name="flex gap-4",
                                    ),
                                    class_name=rx.cond(
                                        ThemeState.theme == "dark",
                                        "p-4 rounded-xl bg-white/5 border border-white/10 mb-3 shadow-sm hover:bg-white/10 transition-colors",
                                        "p-4 rounded-xl bg-white border border-gray-200 mb-3 shadow-sm hover:bg-gray-50 transition-colors",
                                    ),
                                ),
                            ),
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "mt-8 p-6 md:p-8 rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xl shadow-xl animate-fade-in-up stagger-2",
                                "mt-8 p-6 md:p-8 rounded-2xl bg-white border border-gray-200 shadow-sm animate-fade-in-up stagger-2",
                            ),
                        ),
                    ),
                    class_name="animate-in fade-in slide-in-from-bottom-4 duration-700",
                ),
            ),
        ),
        class_name="max-w-6xl mx-auto",
    )


def similarity_card(item: dict[str, str | float | list[str]]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    item["name"].to(str),
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-xl font-bold text-white",
                        "text-xl font-bold text-gray-900",
                    ),
                ),
                rx.el.div(
                    f"{item['score'].to(float) * 100:.0f}% Match",
                    class_name="px-3 py-1 rounded-full bg-gradient-to-r from-cyan-500/20 to-blue-500/20 text-cyan-300 border border-cyan-500/30 text-xs font-bold uppercase tracking-wider shadow-lg shadow-cyan-500/20 animate-pulse",
                ),
                class_name="flex items-center justify-between mb-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        class_name="h-full bg-gradient-to-r from-cyan-400 via-white/30 to-blue-500 rounded-full animate-shimmer",
                        style={
                            "width": f"{item['score'].to(float) * 100}%",
                            "background-size": "200% 100%",
                        },
                    ),
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "w-full h-1.5 bg-white/10 rounded-full mb-6 overflow-hidden",
                        "w-full h-1.5 bg-gray-200 rounded-full mb-6 overflow-hidden",
                    ),
                )
            ),
            rx.el.div(
                rx.el.p(
                    "Shared Insights:",
                    class_name="text-xs font-semibold text-gray-400 uppercase tracking-tight mb-3",
                ),
                rx.el.div(
                    rx.foreach(
                        item["shared_items"].to(list[str]),
                        lambda x: rx.el.span(
                            x,
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "px-3 py-1 bg-white/5 border border-white/10 rounded-full text-xs text-gray-200 font-medium shadow-sm hover:scale-110 transition-transform cursor-default",
                                "px-3 py-1 bg-gray-50 border border-gray-100 rounded-full text-xs text-gray-700 font-medium shadow-sm hover:scale-110 transition-transform cursor-default",
                            ),
                        ),
                    ),
                    class_name="flex flex-wrap gap-2",
                ),
            ),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-6 bg-white/5 backdrop-blur-xl rounded-2xl border border-white/10 shadow-xl hover-lift cursor-pointer",
                "p-6 bg-white rounded-2xl border border-gray-200 shadow-sm hover-lift cursor-pointer",
            ),
        ),
        class_name="w-full animate-fade-in-up",
    )


def similarity_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "network",
                        class_name="absolute left-4 top-1/2 transform -translate-y-1/2 text-cyan-400 h-5 w-5",
                    ),
                    rx.el.input(
                        placeholder="Select a condition to map its similarity network...",
                        on_change=HealthState.set_similarity_search_query.debounce(
                            300
                        ),
                        on_blur=HealthState.hide_similarity_dropdown,
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "w-full pl-12 pr-4 py-4 rounded-2xl border border-white/20 bg-white/5 backdrop-blur-xl focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 transition-all outline-none text-white placeholder-gray-400 shadow-lg shadow-black/20",
                            "w-full pl-12 pr-4 py-4 rounded-2xl border border-gray-200 bg-white focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 transition-all outline-none text-gray-900 placeholder-gray-400 shadow-sm",
                        ),
                        default_value=HealthState.similarity_search_query,
                    ),
                    class_name="relative w-full max-w-2xl mx-auto",
                ),
                rx.cond(
                    HealthState.show_similarity_dropdown,
                    rx.el.div(
                        rx.cond(
                            HealthState.filtered_similarity_diseases.length()
                            > 0,
                            rx.foreach(
                                HealthState.filtered_similarity_diseases,
                                lambda d: rx.el.div(
                                    d,
                                    on_mouse_down=lambda: (
                                        HealthState.select_similarity_disease(d)
                                    ),
                                    class_name=rx.cond(
                                        ThemeState.theme == "dark",
                                        "px-6 py-3 hover:bg-white/10 cursor-pointer text-gray-200 font-medium transition-colors border-b border-white/10 last:border-0",
                                        "px-6 py-3 hover:bg-gray-50 cursor-pointer text-gray-700 font-medium transition-colors border-b border-gray-100 last:border-0",
                                    ),
                                ),
                            ),
                            rx.el.div(
                                "No matching conditions found",
                                class_name="px-6 py-4 text-gray-400 text-sm font-medium",
                            ),
                        ),
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "absolute z-50 w-full max-w-2xl left-1/2 transform -translate-x-1/2 mt-2 bg-slate-800/95 backdrop-blur-xl rounded-xl shadow-2xl border border-white/10 max-h-60 overflow-y-auto",
                            "absolute z-50 w-full max-w-2xl left-1/2 transform -translate-x-1/2 mt-2 bg-white rounded-xl shadow-2xl border border-gray-200 max-h-60 overflow-y-auto",
                        ),
                    ),
                ),
                class_name="relative",
            ),
            class_name="mb-12",
        ),
        rx.cond(
            HealthState.similarity_selected_disease == "",
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "network",
                                class_name="h-20 w-20 text-cyan-400/50",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.h2(
                            "Condition Similarity Network",
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "text-white/80 text-2xl font-bold mb-2",
                                "text-gray-900 text-2xl font-bold mb-2",
                            ),
                        ),
                        rx.el.p(
                            "Select a condition to map related treatments using ML",
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "text-gray-400 max-w-md text-center font-medium",
                                "text-gray-600 max-w-md text-center font-medium",
                            ),
                        ),
                        class_name="flex flex-col items-center",
                    ),
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "flex flex-col items-center justify-center py-32 bg-white/5 backdrop-blur-xl rounded-3xl border border-white/10 shadow-xl",
                        "flex flex-col items-center justify-center py-32 bg-white rounded-3xl border border-gray-200 shadow-sm",
                    ),
                )
            ),
            rx.el.div(
                rx.el.h2(
                    f"Conditions similar to {HealthState.similarity_selected_disease}",
                    class_name="text-2xl font-bold bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent mb-8 px-2",
                ),
                rx.cond(
                    HealthState.similar_diseases.length() > 0,
                    rx.el.div(
                        rx.foreach(
                            HealthState.similar_diseases, similarity_card
                        ),
                        class_name="flex flex-col gap-6 animate-in fade-in slide-in-from-bottom-6 duration-700",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "info",
                                class_name="h-10 w-10 text-cyan-400/50 mb-4",
                            ),
                            rx.el.p(
                                "No highly similar conditions found in the model.",
                                class_name=rx.cond(
                                    ThemeState.theme == "dark",
                                    "text-gray-300 font-medium",
                                    "text-gray-600 font-medium",
                                ),
                            ),
                            class_name="flex flex-col items-center",
                        ),
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "bg-white/5 backdrop-blur-xl rounded-2xl border border-white/10 p-16 flex justify-center items-center",
                            "bg-white rounded-2xl border border-gray-200 p-16 flex justify-center items-center shadow-sm",
                        ),
                    ),
                ),
                class_name="max-w-4xl mx-auto",
            ),
        ),
        class_name="max-w-6xl mx-auto",
    )


from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState
from health_recommender_interface.pages.login import login_page
from health_recommender_interface.pages.register import register_page
from health_recommender_interface.pages.profile import profile_page
from health_recommender_interface.pages.prediction import prediction_view
from health_recommender_interface.pages.verify import verify_page


def desktop_nav_item(label: str, tab: str) -> rx.Component:
    is_active = HealthState.active_tab == tab
    return rx.el.button(
        label,
        on_click=lambda: HealthState.handle_nav(tab),
        class_name=rx.cond(
            is_active,
            "px-6 py-2 rounded-full bg-gradient-to-r from-cyan-400 to-blue-600 text-white text-[15px] font-bold shadow-[0_0_25px_rgba(34,211,238,0.5)] border border-cyan-300/30 transition-all transform scale-100",
            rx.cond(
                ThemeState.theme == "dark",
                "px-6 py-2 rounded-full text-gray-400 hover:text-white hover:bg-white/[0.08] hover:shadow-[inset_0_0_15px_rgba(255,255,255,0.02)] transition-all text-[15px] font-semibold",
                "px-6 py-2 rounded-full text-gray-600 hover:text-gray-900 hover:bg-cyan-50 transition-all text-[15px] font-semibold",
            ),
        ),
    )


def desktop_secondary_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "text-[15px] font-semibold text-gray-400 hover:text-cyan-300 transition-all transform hover:-translate-y-0.5",
            "text-[15px] font-semibold text-gray-600 hover:text-cyan-600 transition-all transform hover:-translate-y-0.5",
        ),
    )


def mobile_nav_link(label: str, tab: str) -> rx.Component:
    is_active = HealthState.active_tab == tab
    return rx.el.button(
        label,
        on_click=lambda: HealthState.handle_nav(tab),
        class_name=rx.cond(
            is_active,
            "w-full text-left px-6 py-3 text-cyan-400 font-bold bg-white/5",
            "w-full text-left px-6 py-3 text-gray-400 font-medium hover:bg-white/5 transition-all",
        ),
    )


def mobile_secondary_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        on_click=ThemeState.close_mobile_menu,
        class_name="w-full text-left px-6 py-3 text-gray-500 font-medium text-sm hover:text-white hover:bg-white/5 transition-all",
    )


def header_nav() -> rx.Component:
    logo = rx.el.a(
        rx.icon("dna", class_name="h-8 w-8 text-cyan-400 drop-shadow-[0_0_10px_rgba(34,211,238,0.8)] animate-pulse"),
        rx.el.span(
            "MediCare",
            class_name="inline-block text-2xl font-[900] bg-gradient-to-r from-white via-cyan-300 to-blue-500 bg-clip-text text-transparent tracking-[-0.07em] animate-gradient bg-[length:200%_auto] drop-shadow-[0_0_15px_rgba(34,211,238,0.4)] font-['Outfit'] pr-6",
        ),
        href="/",
        class_name="flex items-center gap-2.5 cursor-pointer hover:opacity-80 transition-opacity shrink-0",
    )
    desktop_main_nav = rx.el.div(
        desktop_nav_item("Treatment Guide", "treatment"),
        desktop_nav_item("Symptom Checker", "predict"),
        desktop_nav_item("Similar Conditions", "similarity"),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "flex items-center gap-1 p-1.5 rounded-full bg-white/[0.03] border border-white/10 shadow-[inset_0_0_20px_rgba(255,255,255,0.02)] ring-1 ring-white/5 backdrop-blur-xl",
            "flex items-center gap-1 p-1.5 rounded-full bg-gray-50/80 border border-gray-200 shadow-inner ring-1 ring-gray-100 backdrop-blur-xl",
        ),
    )
    desktop_secondary_nav = rx.el.div(
        rx.cond(
            AuthState.logged_in & (AuthState.current_user["role"] == "user"),
            desktop_secondary_link("Activity", "/dashboard"),
        ),
        rx.cond(
            ~ (AuthState.logged_in & ((AuthState.current_user["role"] == "admin") | (AuthState.current_user["role"] == "data_analyst"))),
            rx.fragment(
                desktop_secondary_link("About", "/about"),
                desktop_secondary_link("Contact", "/contact"),
            )
        ),
        rx.cond(
            AuthState.logged_in
            & (AuthState.current_user["role"] == "admin"),
            desktop_secondary_link("Admin Panel", "/admin"),
        ),
        rx.cond(
            AuthState.logged_in
            & (AuthState.current_user["role"] == "data_analyst"),
            desktop_secondary_link("Analyst Terminal", "/analyst"),
        ),
        class_name="flex items-center gap-4 ml-4 border-l dark:border-white/10 border-gray-200 pl-4",
    )
    actions = rx.el.div(
        rx.el.button(
            rx.cond(
                ThemeState.theme == "dark",
                rx.icon(
                    "sun",
                    class_name="h-5 w-5 text-gray-400 hover:text-white transition-all",
                ),
                rx.icon(
                    "moon",
                    class_name="h-5 w-5 text-gray-600 hover:text-gray-900 transition-all",
                ),
            ),
            on_click=ThemeState.toggle_theme,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-2.5 rounded-full bg-white/[0.05] hover:bg-white/10 border border-white/10 transition-all btn-press shadow-inner ring-1 ring-white/5",
                "p-2.5 rounded-full bg-gray-100 hover:bg-gray-200 border border-gray-200 transition-all btn-press shadow-inner ring-1 ring-gray-300/30",
            ),
        ),
        rx.cond(
            AuthState.logged_in,
            rx.el.div(
                rx.el.a(
                    rx.cond(
                        AuthState.current_user["profile_picture"].to(str) != "",
                        rx.image(
                            src=rx.get_upload_url(
                                AuthState.current_user["profile_picture"].to(
                                    str
                                )
                            ),
                            class_name="w-8 h-8 rounded-full object-cover",
                        ),
                        rx.image(
                            src="/placeholder.svg",
                            class_name="w-8 h-8 rounded-full object-cover",
                        ),
                    ),
                    href="/profile",
                    class_name="w-9 h-9 rounded-full flex items-center justify-center bg-white/5 hover:bg-white/10 border border-white/10 transition-colors cursor-pointer",
                ),
                rx.el.button(
                    rx.icon(
                        "log-out",
                        class_name="h-5 w-5 dark:text-gray-400 text-gray-600 hover:text-red-500",
                    ),
                    on_click=AuthState.toggle_logout_dialog,
                    class_name="p-2 transition-colors cursor-pointer",
                ),
                rx.alert_dialog.root(
                    rx.alert_dialog.content(
                        rx.flex(
                            rx.icon("log-out", class_name="w-14 h-14 text-rose-500 mb-4 drop-shadow-[0_0_15px_rgba(244,63,94,0.5)]"),
                            rx.alert_dialog.title("Logout", class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-extrabold text-white mb-2 tracking-tight", "text-2xl font-extrabold text-gray-900 mb-2 tracking-tight")),
                            rx.alert_dialog.description(
                                "Are you sure you want to log out of your account?",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 mb-8 font-medium", "text-gray-500 mb-8 font-medium")
                            ),
                            direction="column",
                            align="center",
                            text_align="center",
                        ),
                        rx.flex(
                            rx.alert_dialog.cancel(
                                rx.button(
                                    "Cancel", 
                                    on_click=AuthState.toggle_logout_dialog,
                                    class_name=rx.cond(ThemeState.theme == "dark", "px-6 py-2.5 rounded-xl bg-white/10 text-white font-bold hover:bg-white/20 transition-all active:scale-95 cursor-pointer", "px-6 py-2.5 rounded-xl bg-gray-100 text-gray-900 font-bold hover:bg-gray-200 transition-all active:scale-95 cursor-pointer")
                                )
                            ),
                            rx.alert_dialog.action(
                                rx.button(
                                    "Logout", 
                                    on_click=AuthState.logout, 
                                    class_name="px-6 py-2.5 rounded-xl bg-gradient-to-r from-rose-500 to-red-600 text-white font-bold hover:shadow-[0_0_20px_rgba(244,63,94,0.4)] transition-all hover:-translate-y-0.5 active:scale-95 cursor-pointer"
                                )
                            ),
                            justify="center",
                            spacing="3",
                            width="100%",
                            class_name="mt-8",
                        ),
                        class_name=rx.cond(ThemeState.theme == "dark", "bg-[#1e293b] border border-white/20 p-10 rounded-[2.5rem] max-w-sm shadow-[0_20px_70px_rgba(0,0,0,0.8)]", "bg-white border border-gray-200 p-10 rounded-[2.5rem] max-w-sm shadow-2xl"),
                    ),
                    open=AuthState.show_logout_dialog,
                    on_open_change=AuthState.set_show_logout_dialog,
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.a(
                "Sign In",
                href="/login",
                class_name="px-6 py-2.5 rounded-full bg-gradient-to-r from-cyan-500 to-blue-600 text-white text-[15px] font-extrabold hover:shadow-[0_0_30px_rgba(34,211,238,0.6)] ring-2 ring-cyan-400/30 hover:ring-cyan-400/60 transition-all hover:-translate-y-0.5 shrink-0 active:scale-95",
            ),
        ),
        class_name="flex items-center gap-4 ml-4",
    )
    return rx.el.header(
        rx.el.div(
            # Desktop Header Content
            rx.el.div(
                logo,
                rx.el.div(
                    rx.cond(
                        ~ (AuthState.logged_in & ((AuthState.current_user["role"] == "admin") | (AuthState.current_user["role"] == "data_analyst"))),
                        desktop_main_nav,
                    ),
                    class_name="flex-1 flex justify-center"
                ),
                rx.el.div(
                    desktop_secondary_nav,
                    actions,
                    class_name="flex items-center shrink-0",
                ),
                class_name="hidden md:flex items-center w-full h-16 lg:h-20",
            ),
            # Mobile Header Content
            rx.el.div(
                logo,
                rx.el.div(
                    rx.el.button(
                        rx.cond(
                            ThemeState.mobile_menu_open,
                            rx.icon("x", class_name="h-6 w-6"),
                            rx.icon("menu", class_name="h-6 w-6"),
                        ),
                        on_click=ThemeState.toggle_mobile_menu,
                        class_name="p-2 text-gray-400",
                    ),
                    actions,
                    class_name="flex items-center gap-2",
                ),
                class_name="md:hidden flex items-center justify-between h-14",
            ),
            class_name="max-w-[1400px] mx-auto px-6",
        ),
        rx.cond(
            ThemeState.mobile_menu_open,
            rx.el.div(
                rx.el.nav(
                    rx.cond(
                        ~ (AuthState.logged_in & ((AuthState.current_user["role"] == "admin") | (AuthState.current_user["role"] == "data_analyst"))),
                        rx.fragment(
                            mobile_nav_link("Treatment Guide", "treatment"),
                            mobile_nav_link("Symptom Checker", "predict"),
                            mobile_nav_link("Similar Conditions", "similarity"),
                        )
                    ),
                    rx.cond(
                        AuthState.logged_in & (AuthState.current_user["role"] == "user"),
                        mobile_nav_link("Activity", "layout-dashboard"),
                    ),
                    rx.cond(
                        AuthState.logged_in & (AuthState.current_user["role"] == "admin"),
                        mobile_secondary_link("Admin Panel", "/admin"),
                    ),
                    rx.cond(
                        AuthState.logged_in & (AuthState.current_user["role"] == "data_analyst"),
                        mobile_secondary_link("Analyst Terminal", "/analyst"),
                    ),
                    rx.cond(
                        ~ (AuthState.logged_in & ((AuthState.current_user["role"] == "admin") | (AuthState.current_user["role"] == "data_analyst"))),
                        rx.fragment(
                            mobile_nav_link("About", "info"),
                            mobile_nav_link("Contact", "mail"),
                        )
                    ),
                    class_name="flex flex-col gap-2 p-6",
                ),
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "md:hidden border-t border-white/5 bg-[#020617]/90 backdrop-blur-3xl animate-slide-in",
                    "md:hidden border-t border-gray-200/50 bg-white/90 backdrop-blur-3xl animate-slide-in",
                ),
            ),
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "sticky top-0 w-full z-50 bg-[#020617]/80 backdrop-blur-2xl border-b border-white/[0.05] shadow-[0_10px_40px_rgba(0,0,0,0.3)]",
            "sticky top-0 w-full z-50 bg-white/70 backdrop-blur-2xl border-b border-gray-200/50 shadow-sm",
        ),
    )


def footer_link(label: str, href: str = "#") -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "text-sm text-gray-400 hover:text-cyan-400 transition-colors duration-200",
            "text-sm text-gray-600 hover:text-cyan-400 transition-colors duration-200",
        ),
    )


def footer_column_header(label: str) -> rx.Component:
    return rx.el.h4(
        label,
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "text-xs font-bold uppercase tracking-wider text-gray-500 mb-4",
            "text-xs font-bold uppercase tracking-wider text-gray-400 mb-4",
        ),
    )


def footer_section() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("dna", class_name="h-6 w-6 text-cyan-400"),
                        rx.el.span(
                            "MediCare",
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "inline-block text-xl font-[900] bg-gradient-to-r from-white via-cyan-300 to-blue-500 bg-clip-text text-transparent tracking-[-0.07em] font-['Outfit'] pr-6",
                                "inline-block text-xl font-[900] bg-gradient-to-r from-gray-900 via-cyan-600 to-blue-700 bg-clip-text text-transparent tracking-[-0.07em] font-['Outfit'] pr-6",
                            ),
                        ),
                        class_name="flex items-center gap-2 mb-4",
                    ),
                    rx.el.p(
                        "Personalized Healthcare & Medicine Recommendation System powered by Machine Learning",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-sm text-gray-500 leading-relaxed mb-4", "text-sm text-gray-600 leading-relaxed mb-4"),
                    ),
                    rx.el.p(
                        "Built by Safae ERAJI",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-xs text-gray-500 font-medium", "text-xs text-gray-600 font-medium"),
                    ),
                    class_name="flex flex-col",
                ),
                rx.cond(
                    ~ (AuthState.logged_in & ((AuthState.current_user["role"] == "admin") | (AuthState.current_user["role"] == "data_analyst"))),
                    rx.el.div(
                        footer_column_header("Platform"),
                        rx.el.nav(
                            footer_link("Treatment Guide", "/app"),
                            footer_link("Symptom Checker", "/app"),
                            footer_link("Similar Conditions", "/app"),
                            rx.cond(
                                AuthState.logged_in,
                                footer_link("Activity", "/dashboard"),
                            ),
                            class_name="flex flex-col gap-2",
                        ),
                        class_name="flex flex-col",
                    ),
                ),
                rx.cond(
                    ~ (AuthState.logged_in & ((AuthState.current_user["role"] == "admin") | (AuthState.current_user["role"] == "data_analyst"))),
                    rx.el.div(
                        footer_column_header("Company"),
                        rx.el.nav(
                            footer_link("About MediCare", "/about"),
                            footer_link("Contact Us", "/contact"),
                            rx.cond(
                                AuthState.logged_in,
                                footer_link("Your Profile", "/profile"),
                            ),
                            class_name="flex flex-col gap-2",
                        ),
                        class_name="flex flex-col",
                    ),
                ),
                rx.el.div(
                    footer_column_header("Connect"),
                    rx.el.div(
                        rx.el.div(
                            rx.icon("mail", class_name="h-4 w-4 text-cyan-500"),
                            footer_link(
                                "support@medicare.ai",
                                "mailto:support@medicare.ai",
                            ),
                            class_name="flex items-center gap-2",
                        ),
                        rx.el.div(
                            rx.icon(
                                "git_fork", class_name="h-4 w-4 text-cyan-500"
                            ),
                            footer_link(
                                "MediCare-AI/platform", "https://github.com/MediCare-AI/platform"
                            ),
                            class_name="flex items-center gap-2",
                        ),
                        class_name="flex flex-col gap-3",
                    ),
                    class_name="flex flex-col",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 mb-12",
            ),
            rx.el.div(
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "border-t border-white/5",
                    "border-t border-gray-200",
                )
            ),
            rx.el.div(
                rx.el.p(
                    "© 2026 MediCare. All rights reserved.",
                    class_name=rx.cond(ThemeState.theme == "dark", "text-xs text-gray-500", "text-xs text-gray-600"),
                ),
                rx.el.p(
                    "Platform insights are for informational purposes only. Not a substitute for professional medical advice.",
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-[10px] md:text-xs text-white/30 text-center max-w-md mx-auto",
                        "text-[10px] md:text-xs text-gray-500 text-center max-w-md mx-auto",
                    ),
                ),
                class_name="flex flex-col md:flex-row items-center justify-between gap-6 pt-8",
            ),
            class_name="max-w-7xl mx-auto px-6",
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "bg-[#020617] border-t border-white/10 py-12 md:py-16",
            "bg-gray-50/80 backdrop-blur-xl border-t border-gray-200 py-12 md:py-16",
        ),
    )


def login_required_dialog() -> rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.content(
            rx.el.div(
                # Top decorative orb
                rx.el.div(class_name="absolute top-[-20%] left-1/2 -translate-x-1/2 w-40 h-40 bg-cyan-500/20 blur-3xl rounded-full pointer-events-none"),
                
                rx.flex(
                    rx.el.div(
                        rx.icon("lock", class_name="w-10 h-10 text-cyan-400 drop-shadow-[0_0_15px_rgba(34,211,238,0.8)] animate-pulse-glow"),
                        class_name="w-20 h-20 rounded-[2rem] bg-gradient-to-br from-white/[0.08] to-transparent border border-white/20 flex items-center justify-center mb-8 mx-auto shadow-2xl relative z-10"
                    ),
                    rx.alert_dialog.title(
                        "Login Required",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-4xl font-[900] text-white mb-4 tracking-[-0.05em] text-center font-['Outfit']",
                            "text-4xl font-[900] text-gray-900 mb-4 tracking-[-0.05em] text-center font-['Outfit']"
                        )
                    ),
                    rx.alert_dialog.description(
                        "Join MediCare to unlock our full suite of AI diagnostic tools and personalized treatment recommendations.",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-gray-400 mb-12 font-medium text-center leading-relaxed max-w-xs mx-auto",
                            "text-gray-500 mb-12 font-medium text-center leading-relaxed max-w-xs mx-auto"
                        )
                    ),
                    direction="column",
                    align="center",
                ),
                rx.flex(
                    rx.alert_dialog.action(
                        rx.button(
                            "Sign In Now",
                            on_click=rx.redirect("/login"),
                            class_name="w-full px-8 py-4 rounded-2xl bg-gradient-to-r from-cyan-500 to-blue-600 text-white font-black hover:shadow-[0_0_30px_rgba(34,211,238,0.5)] transition-all hover:-translate-y-1 active:scale-95 cursor-pointer shadow-lg shadow-cyan-500/20"
                        )
                    ),
                    rx.alert_dialog.cancel(
                        rx.button(
                            "Maybe Later",
                            on_click=lambda: HealthState.set_show_login_alert(False),
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "w-full px-8 py-4 rounded-2xl bg-white/5 text-gray-400 font-bold hover:bg-white/10 hover:text-white transition-all active:scale-95 cursor-pointer",
                                "w-full px-8 py-4 rounded-2xl bg-gray-100 text-gray-500 font-bold hover:bg-gray-200 hover:text-gray-900 transition-all active:scale-95 cursor-pointer"
                            )
                        )
                    ),
                    direction="column",
                    spacing="3",
                    width="100%",
                ),
                class_name="relative",
            ),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "bg-[#020617]/95 backdrop-blur-3xl border border-white/10 p-12 rounded-[3rem] max-w-md shadow-[0_30px_100px_rgba(0,0,0,0.8)] relative overflow-hidden",
                "bg-white/95 backdrop-blur-3xl border border-gray-200 p-12 rounded-[3rem] max-w-md shadow-2xl relative overflow-hidden"
            ),
        ),
        open=HealthState.show_login_alert,
        on_open_change=HealthState.set_show_login_alert,
    )


def main_layout(content: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap",
            rel="stylesheet",
        ),
        rx.el.style("""
            @keyframes drift-slow {
                0%, 100% { transform: translate(0, 0) scale(1); }
                33% { transform: translate(30px, -50px) scale(1.1); }
                66% { transform: translate(-20px, 40px) scale(0.9); }
            }
            @keyframes float-alt {
                0%, 100% { transform: translate(0, 0) scale(1.1); }
                50% { transform: translate(-40px, 30px) scale(0.95); }
            }
            .animate-drift-slow { animation: drift-slow 20s ease-in-out infinite; }
            .animate-float-alt { animation: float-alt 25s ease-in-out infinite; }
        """),
        # Drifting Atmospheric Orbs (Global)
        rx.cond(
            ThemeState.theme == "dark",
            rx.el.div(
                rx.el.div(class_name="absolute top-[-10%] left-[-5%] w-[60vw] h-[60vw] rounded-full bg-cyan-500/20 blur-[140px] animate-drift-slow pointer-events-none"),
                rx.el.div(class_name="absolute bottom-[-10%] right-[-5%] w-[55vw] h-[55vw] rounded-full bg-indigo-600/20 blur-[140px] animate-float-alt pointer-events-none"),
                rx.el.div(class_name="absolute top-[30%] right-[15%] w-[40vw] h-[40vw] rounded-full bg-blue-400/10 blur-[120px] animate-drift-slow pointer-events-none"),
                rx.el.div(class_name="absolute bottom-[20%] left-[10%] w-[35vw] h-[35vw] rounded-full bg-fuchsia-600/10 blur-[110px] animate-pulse-glow pointer-events-none"),
                class_name="fixed inset-0 overflow-hidden pointer-events-none z-0",
            ),
            rx.el.div(
                rx.el.div(class_name="absolute top-[-10%] left-[-5%] w-[60vw] h-[60vw] rounded-full bg-cyan-100/60 blur-[120px] animate-drift-slow pointer-events-none"),
                rx.el.div(class_name="absolute bottom-[-10%] right-[-5%] w-[55vw] h-[55vw] rounded-full bg-rose-100/60 blur-[130px] animate-float-alt pointer-events-none"),
                rx.el.div(class_name="absolute top-[30%] right-[15%] w-[40vw] h-[40vw] rounded-full bg-blue-100/50 blur-[110px] animate-drift-slow pointer-events-none"),
                rx.el.div(class_name="absolute middle-left w-[30vw] h-[30vw] rounded-full bg-amber-50/50 blur-[100px] animate-pulse-glow pointer-events-none"),
                class_name="fixed inset-0 overflow-hidden pointer-events-none z-0",
            ),
        ),
        rx.el.div(
            class_name="fixed top-0 left-0 right-0 h-[3px] bg-gradient-to-r from-cyan-400 via-blue-500 to-indigo-600 z-[100] origin-left shadow-[0_0_15px_rgba(34,211,238,0.8)]",
            style={"transform": "scaleX(0)", "transition": "transform 0.1s ease-out"},
            id="scroll-progress"
        ),
        header_nav(),
        rx.el.main(content, class_name="flex-1"),
        footer_section(),
        login_required_dialog(),
        rx.el.script("""
            window.addEventListener('scroll', () => {
                const winScroll = document.body.scrollTop || document.documentElement.scrollTop;
                const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
                const scrolled = (winScroll / height);
                const progress = document.getElementById('scroll-progress');
                if (progress) progress.style.transform = `scaleX(${scrolled})`;
            });
        """),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "min-h-screen bg-[#020617] bg-gradient-to-br from-[#020617] via-[#020617] to-[#0f172a] text-white font-['Inter'] selection:bg-cyan-500/30 flex flex-col",
            "min-h-screen bg-gray-50 bg-gradient-to-tr from-gray-50 via-white to-cyan-50/30 text-gray-900 font-['Inter'] selection:bg-cyan-500/30 flex flex-col",
        ),
    )


def index() -> rx.Component:
    return main_layout(
        rx.el.div(
            rx.match(
                HealthState.active_tab,
                ("treatment", treatment_view()),
                ("similarity", similarity_view()),
                ("predict", prediction_view()),
                treatment_view(),
            ),
            class_name="px-4 md:px-6 py-16 flex-1",
        )
    )


app = rx.App(
    head_components=[
        rx.el.script(
            src="https://unpkg.com/@lottiefiles/lottie-player@2.0.8/dist/lottie-player.js"
        ),
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
rx.el.style("""
html, body {
  background-color: #0f172a !important; /* matches slate-900 */
  margin: 0;
  padding: 0;
}
.rt-Theme {
  background-color: transparent !important;
}
@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes shimmer {
  0% { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}
@keyframes glow {
  0%, 100% { box-shadow: 0 0 5px rgba(6, 182, 212, 0.3); }
  50% { box-shadow: 0 0 20px rgba(6, 182, 212, 0.6); }
}
@keyframes gradientShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
@keyframes slideIn {
  from { opacity: 0; transform: translateX(-10px); }
  to { opacity: 1; transform: translateX(0); }
}
@keyframes pulse-glow {
  0%, 100% { opacity: 0.6; }
  50% { opacity: 1; }
}
.animate-float { animation: float 3s ease-in-out infinite; }
.animate-fade-in-up { animation: fadeInUp 0.6s ease-out forwards; }
.animate-shimmer { background-size: 200% 100%; animation: shimmer 2s linear infinite; }
.animate-glow { animation: glow 2s ease-in-out infinite; }
.animate-gradient { background-size: 200% 200%; animation: gradientShift 8s ease infinite; }
.animate-slide-in { animation: slideIn 0.3s ease-out forwards; }
.animate-pulse-glow { animation: pulse-glow 2s ease-in-out infinite; }
.hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease; }
.hover-lift:hover { transform: translateY(-4px); box-shadow: 0 12px 40px rgba(0,0,0,0.15); }
.btn-press:active { transform: scale(0.95); }
.stagger-1 { animation-delay: 0.1s; }
.stagger-2 { animation-delay: 0.2s; }
.stagger-3 { animation-delay: 0.3s; }
.stagger-4 { animation-delay: 0.4s; }
        """),
    ],
)
def root_redirect_page() -> rx.Component:
    return rx.el.div(class_name="min-h-screen bg-slate-900")

app.add_page(
    root_redirect_page,
    route="/",
    on_load=[
        AuthState.seed_admin,
        AuthState.root_redirect,
    ],
)

app.add_page(
    index,
    route="/app",
    on_load=[
        AuthState.check_auth,
        HealthState.load_diseases,
    ],
)
app.add_page(
    lambda: main_layout(login_page()),
    route="/login",
    on_load=[AuthState.seed_admin, AuthState.redirect_if_logged_in],
)
app.add_page(
    lambda: main_layout(register_page()),
    route="/register",
    on_load=[AuthState.seed_admin, AuthState.redirect_if_logged_in],
)
app.add_page(lambda: main_layout(verify_page()), route="/verify")
app.add_page(
    lambda: main_layout(profile_page()),
    route="/profile",
    on_load=AuthState.check_auth,
)
from health_recommender_interface.states.admin_state import AdminState
from health_recommender_interface.pages.admin import admin_page
from health_recommender_interface.pages.analyst import analyst_page
from health_recommender_interface.pages.about import about_page
from health_recommender_interface.pages.contact import contact_page
from health_recommender_interface.pages.dashboard import dashboard_page
from health_recommender_interface.states.dashboard_state import DashboardState

app.add_page(
    lambda: main_layout(about_page()),
    route="/about",
    on_load=AuthState.check_not_staff,
)
app.add_page(
    lambda: main_layout(contact_page()), 
    route="/contact",
    on_load=AuthState.check_not_staff,
)
app.add_page(
    lambda: main_layout(dashboard_page()),
    route="/dashboard",
    on_load=[AuthState.check_auth, DashboardState.load_dashboard_data],
)
app.add_page(
    lambda: main_layout(admin_page()),
    route="/admin",
    on_load=[AuthState.check_staff, AdminState.load_admin_data],
)
app.add_page(
    lambda: main_layout(analyst_page()),
    route="/analyst",
    on_load=[AuthState.check_analyst, AdminState.load_admin_data],
)