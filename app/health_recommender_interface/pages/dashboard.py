import reflex as rx
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState
from health_recommender_interface.states.dashboard_state import DashboardState


def sidebar_item(icon: str, label: str, href: str, active: bool = False) -> rx.Component:
    return rx.el.a(
        rx.icon(icon, class_name="h-4 w-4 mr-3 z-10 relative"),
        rx.el.span(label, class_name="font-semibold z-10 relative text-sm"),
        href=href,
        class_name=rx.cond(
            active,
            "relative flex items-center px-4 py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 text-white shadow-[0_0_15px_rgba(34,211,238,0.3)] hover:shadow-[0_0_25px_rgba(34,211,238,0.5)] transition-all duration-300",
            rx.cond(
                ThemeState.theme == "dark",
                "relative flex items-center px-4 py-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/[0.05] transition-all duration-300",
                "relative flex items-center px-4 py-3 rounded-xl text-gray-600 hover:text-cyan-700 hover:bg-cyan-50 transition-all duration-300",
            ),
        ),
    )


def dashboard_sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("dna", class_name="h-7 w-7 text-cyan-400 animate-pulse"),
                rx.el.h1("MediCare", class_name="text-2xl font-black bg-gradient-to-r from-cyan-300 via-blue-400 to-indigo-500 bg-clip-text text-transparent tracking-tighter"),
                class_name="flex items-center gap-2.5 px-2 mb-10 mt-2",
            ),
            rx.el.nav(
                sidebar_item("layout-dashboard", "Activity", "/dashboard", active=True),
                sidebar_item("activity", "Symptom Checker", "/", active=False),
                sidebar_item("pill", "Treatment Guide", "/", active=False),
                rx.cond(
                    AuthState.logged_in,
                    sidebar_item("user", "Profile", "/profile", active=False),
                ),
                class_name="flex flex-col gap-1.5",
            ),
            rx.el.div(
                rx.alert_dialog.root(
                    rx.alert_dialog.trigger(
                        rx.el.button(
                            rx.icon("log-out", class_name="h-4 w-4 mr-3"),
                            rx.el.span("Logout", class_name="font-semibold text-sm"),
                            class_name="flex items-center w-full px-4 py-3 rounded-xl text-rose-400 hover:bg-rose-500/10 transition-all mt-auto group cursor-pointer",
                        )
                    ),
                    rx.alert_dialog.content(
                        rx.flex(
                            rx.icon("log-out", class_name="w-10 h-10 text-rose-500 mb-3"),
                            rx.alert_dialog.title("Logout", class_name=rx.cond(ThemeState.theme == "dark", "text-xl font-extrabold text-white mb-1", "text-xl font-extrabold text-gray-900 mb-1")),
                            rx.alert_dialog.description("Are you sure you want to log out?", class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 mb-6 text-sm", "text-gray-500 mb-6 text-sm")),
                            direction="column", align="center", text_align="center",
                        ),
                        rx.flex(
                            rx.alert_dialog.cancel(rx.el.button("Cancel", class_name=rx.cond(ThemeState.theme == "dark", "w-full px-5 py-2.5 rounded-xl bg-white/10 text-white font-bold hover:bg-white/20 transition-all text-sm", "w-full px-5 py-2.5 rounded-xl bg-gray-100 text-gray-900 font-bold hover:bg-gray-200 transition-all text-sm"))),
                            rx.alert_dialog.action(rx.el.button("Logout", on_click=AuthState.logout, class_name="w-full px-5 py-2.5 rounded-xl bg-gradient-to-r from-rose-500 to-red-600 text-white font-bold text-sm hover:shadow-[0_0_15px_rgba(244,63,94,0.4)] transition-all")),
                            spacing="3", width="100%",
                        ),
                        class_name=rx.cond(ThemeState.theme == "dark", "bg-white/[0.03] backdrop-blur-3xl border border-white/10 p-8 rounded-3xl max-w-sm shadow-2xl", "bg-white border border-gray-200 p-8 rounded-3xl max-w-sm shadow-2xl"),
                    ),
                ),
                class_name="mt-auto pb-2",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "hidden md:flex flex-col w-[240px] h-screen sticky top-0 bg-white/[0.02] backdrop-blur-3xl border-r border-white/[0.05] z-40 p-5 shadow-[10px_0_40px_rgba(0,0,0,0.4)]",
            "hidden md:flex flex-col w-[240px] h-screen sticky top-0 bg-white/90 backdrop-blur-3xl border-r border-gray-200 shadow-sm z-40 p-5",
        ),
    )


def stat_card(icon: str, label: str, value: rx.Var | str, subtitle: rx.Var | str, color_from: str, color_to: str, shadow_color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name="h-5 w-5 text-white"),
                class_name=f"p-2.5 rounded-xl bg-gradient-to-br {color_from} {color_to} shadow-md {shadow_color} mb-4 inline-flex",
            ),
            rx.el.p(label, class_name=rx.cond(ThemeState.theme == "dark", "text-[10px] font-black text-gray-400 mb-1 tracking-[0.15em] uppercase", "text-[10px] font-black text-gray-500 mb-1 tracking-[0.15em] uppercase")),
            rx.el.h3(value, class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-black text-white mb-1.5 tracking-tight", "text-3xl font-black text-gray-900 mb-1.5 tracking-tight")),
            rx.el.p(subtitle, class_name=f"text-[11px] font-semibold {color_from.replace('from-', 'text-')}"),
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "p-5 rounded-2xl bg-white/[0.03] border border-white/[0.07] backdrop-blur-xl shadow-lg hover:-translate-y-1 hover:bg-white/[0.06] transition-all duration-300 cursor-default",
            "p-5 rounded-2xl bg-white border border-gray-100 shadow-sm hover:-translate-y-1 hover:shadow-md transition-all duration-300 cursor-default",
        ),
    )


def activity_badge(badge_type: rx.Var[str], label: rx.Var[str]) -> rx.Component:
    return rx.el.span(
        label,
        class_name=rx.match(
            badge_type,
            ("prediction", "px-2.5 py-1 rounded-lg text-[10px] font-black uppercase tracking-wider bg-cyan-500/10 text-cyan-400 border border-cyan-500/20"),
            ("recommendation", "px-2.5 py-1 rounded-lg text-[10px] font-black uppercase tracking-wider bg-emerald-500/10 text-emerald-400 border border-emerald-500/20"),
            ("alert", "px-2.5 py-1 rounded-lg text-[10px] font-black uppercase tracking-wider bg-rose-500/10 text-rose-400 border border-rose-500/20"),
            "px-2.5 py-1 rounded-lg text-[10px] font-black uppercase tracking-wider bg-gray-500/10 text-gray-400 border border-gray-500/20",
        ),
    )


def activity_item(item: dict[str, str]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("zap", class_name="h-4 w-4 text-white"),
                class_name="h-10 w-10 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center shrink-0 shadow-md",
            ),
            rx.el.div(
                rx.el.p(item["title"].to(str), class_name=rx.cond(ThemeState.theme == "dark", "font-bold text-white text-sm", "font-bold text-gray-900 text-sm")),
                rx.el.p(item["subtitle"].to(str), class_name="text-xs text-gray-500 font-medium mt-0.5"),
            ),
            class_name="flex items-center gap-3",
        ),
        activity_badge(item["badge_type"].to(str), item["badge"].to(str)),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "flex items-center justify-between p-4 rounded-xl border border-white/[0.05] bg-white/[0.02] hover:bg-white/[0.05] transition-all duration-200",
            "flex items-center justify-between p-4 rounded-xl border border-gray-100 bg-gray-50 hover:bg-white hover:border-gray-200 transition-all duration-200 shadow-sm",
        ),
    )


def pagination_controls() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon("chevron-left", class_name="h-4 w-4"),
            on_click=DashboardState.prev_page,
            disabled=~DashboardState.has_prev,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-2 rounded-lg border border-white/10 text-gray-400 hover:bg-white/10 hover:text-white transition-all disabled:opacity-30 disabled:cursor-not-allowed",
                "p-2 rounded-lg border border-gray-200 text-gray-500 hover:bg-gray-100 transition-all disabled:opacity-30 disabled:cursor-not-allowed",
            ),
        ),
        rx.el.span(
            f"Page {DashboardState.activity_page + 1} of {DashboardState.total_pages}",
            class_name=rx.cond(ThemeState.theme == "dark", "text-xs font-semibold text-gray-400 px-3", "text-xs font-semibold text-gray-500 px-3"),
        ),
        rx.el.button(
            rx.icon("chevron-right", class_name="h-4 w-4"),
            on_click=DashboardState.next_page,
            disabled=~DashboardState.has_next,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-2 rounded-lg border border-white/10 text-gray-400 hover:bg-white/10 hover:text-white transition-all disabled:opacity-30 disabled:cursor-not-allowed",
                "p-2 rounded-lg border border-gray-200 text-gray-500 hover:bg-gray-100 transition-all disabled:opacity-30 disabled:cursor-not-allowed",
            ),
        ),
        class_name="flex items-center justify-center gap-1 mt-4",
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            # Header
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        f"Activity Hub, {AuthState.current_user['username']}",
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "text-2xl font-black text-white tracking-tight",
                            "text-2xl font-black text-gray-900 tracking-tight",
                        ),
                    ),
                    rx.el.p(
                        "Your personal health summary and activity history.",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-sm text-gray-400 mt-0.5", "text-sm text-gray-500 mt-0.5"),
                    ),
                    class_name="flex-1",
                ),
                class_name="flex items-center justify-between mb-6",
            ),
            # Stat Cards — compact 4-col grid
            rx.el.div(
                stat_card("activity", "Total Predictions", DashboardState.total_predictions.to_string(), "Your personal activity", "from-cyan-400", "to-blue-600", "shadow-cyan-500/30"),
                stat_card("heart", "Health Score", DashboardState.health_score.to_string(), "Your current standing", "from-emerald-400", "to-teal-600", "shadow-emerald-500/30"),
                stat_card("bookmark", "Tracked Items", DashboardState.total_recommendations.to_string(), "Saved for you", "from-amber-400", "to-orange-500", "shadow-amber-500/30"),
                stat_card("shield-alert", "Risk Alerts", DashboardState.risk_alerts.to_string(), rx.cond(DashboardState.risk_alerts == 0, "All clear", "Attention needed"), "from-rose-400", "to-red-600", "shadow-rose-500/30"),
                class_name="grid grid-cols-2 xl:grid-cols-4 gap-4 mb-6",
            ),
            # Recent Activity with clear button + pagination
            rx.el.div(
                # Section header
                rx.el.div(
                    rx.el.div(
                        rx.icon("activity", class_name=rx.cond(ThemeState.theme == "dark", "h-4 w-4 text-gray-400", "h-4 w-4 text-gray-500")),
                        rx.el.h3("Recent Activity", class_name=rx.cond(ThemeState.theme == "dark", "text-base font-black text-white tracking-tight", "text-base font-black text-gray-900 tracking-tight")),
                        class_name="flex items-center gap-2",
                    ),
                    rx.el.button(
                        rx.icon("trash-2", class_name="h-3.5 w-3.5 mr-1.5"),
                        "Clear History",
                        on_click=DashboardState.clear_history,
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "flex items-center text-xs font-semibold text-rose-400 hover:text-rose-300 hover:bg-rose-500/10 px-3 py-1.5 rounded-lg border border-rose-500/20 transition-all cursor-pointer",
                            "flex items-center text-xs font-semibold text-rose-500 hover:bg-rose-50 px-3 py-1.5 rounded-lg border border-rose-200 transition-all cursor-pointer",
                        ),
                    ),
                    class_name="flex items-center justify-between mb-4",
                ),
                # Activity list
                rx.el.div(
                    rx.foreach(DashboardState.paged_activities, activity_item),
                    class_name="flex flex-col gap-2",
                ),
                # Pagination
                rx.cond(
                    DashboardState.total_pages > 1,
                    pagination_controls(),
                ),
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "p-5 rounded-2xl bg-white/[0.02] border border-white/[0.06] backdrop-blur-xl shadow-lg",
                    "p-5 rounded-2xl bg-white border border-gray-100 shadow-sm",
                ),
            ),
            class_name="max-w-5xl mx-auto px-5 md:px-8 py-8",
        ),
        on_mount=DashboardState.load_dashboard_data,
        class_name="flex-1 overflow-y-auto",
    )