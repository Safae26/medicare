import reflex as rx
from health_recommender_interface.states.admin_state import AdminState
from health_recommender_interface.states.theme_state import ThemeState
from health_recommender_interface.states.auth_state import AuthState


def analyst_nav_item(label: str, icon: str, section: str) -> rx.Component:
    is_active = AdminState.analyst_section == section
    return rx.el.div(
        rx.icon(icon, class_name=rx.cond(is_active, "h-4 w-4 mr-3 text-cyan-400 drop-shadow-[0_0_8px_rgba(34,211,238,0.5)]", "h-4 w-4 mr-3 text-gray-500")),
        rx.el.span(label),
        on_click=lambda: AdminState.set_analyst_section(section),
        class_name=rx.cond(
            is_active,
            rx.cond(ThemeState.theme == "dark", 
                "w-full text-left px-4 py-3 bg-white/10 rounded-xl mb-2 text-white font-bold flex items-center shadow-lg border border-white/10 backdrop-blur-md cursor-pointer",
                "w-full text-left px-4 py-3 bg-cyan-50 rounded-xl mb-2 text-cyan-700 font-bold flex items-center border border-cyan-100 shadow-sm cursor-pointer"
            ),
            rx.cond(ThemeState.theme == "dark",
                "w-full text-left px-4 py-3 hover:bg-white/5 rounded-xl mb-2 text-gray-400 font-medium flex items-center transition-all cursor-pointer",
                "w-full text-left px-4 py-3 hover:bg-gray-50 rounded-xl mb-2 text-gray-600 font-medium flex items-center transition-all cursor-pointer"
            )
        ),
    )


def stat_box(title: str, value: str, icon: str, color: str, trend: str = "+12%") -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-6 w-6 {color}"),
            rx.el.span(trend, class_name="text-[10px] font-black text-emerald-400 bg-emerald-400/10 px-2 py-0.5 rounded-full"),
            class_name="flex justify-between items-start mb-4",
        ),
        rx.el.h3(title, class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 text-xs font-bold uppercase tracking-widest", "text-gray-500 text-xs font-bold uppercase tracking-widest")),
        rx.el.p(value, class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-black text-white mt-1", "text-3xl font-black text-gray-900 mt-1")),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "p-6 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl shadow-xl hover:border-cyan-500/30 transition-all group",
            "p-6 rounded-3xl bg-white border border-gray-100 shadow-md hover:border-cyan-400 transition-all group"
        ),
    )


def chart_card(title: str, chart: rx.Component, subtitle: str = "") -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(title, class_name=rx.cond(ThemeState.theme == "dark", "text-lg font-black text-white", "text-lg font-black text-gray-900")),
                rx.el.p(subtitle, class_name="text-xs text-gray-500 mt-0.5"),
                class_name="mb-6",
            ),
            chart,
            class_name="p-8",
        ),
        class_name=rx.cond(ThemeState.theme == "dark", 
            "rounded-[2.5rem] bg-white/[0.02] border border-white/10 backdrop-blur-3xl shadow-2xl overflow-hidden",
            "rounded-[2.5rem] bg-white border border-gray-100 shadow-xl overflow-hidden"
        ),
    )


def analyst_page() -> rx.Component:
    # Views defined inside to ensure stable state scope
    overview = rx.el.div(
        # Quick Stats
        rx.el.div(
            stat_box("Knowledge Depth", AdminState.stats["total_items"].to_string(), "database", "text-cyan-400", "Live"),
            stat_box("Disease Coverage", AdminState.stats["total_diseases"].to_string(), "activity", "text-emerald-400", "Stable"),
            stat_box("System Latency", "42ms", "zap", "text-amber-400", "Optimal"),
            stat_box("User Base", AdminState.stats["total_users"].to_string(), "users", "text-violet-400", "Active"),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-10",
        ),

        # Charts
        rx.el.div(
            chart_card(
                "Knowledge Distribution",
                rx.recharts.area_chart(
                    rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False, opacity=0.1),
                    rx.recharts.graphing_tooltip(content_style={"borderRadius": "16px", "border": "none", "backgroundColor": "rgba(15, 23, 42, 0.9)", "backdropFilter": "blur(8px)"}),
                    rx.recharts.area(data_key="items", stroke="#06b6d4", fill="#06b6d4", fill_opacity=0.2, type_="monotone"),
                    rx.recharts.x_axis(data_key="name", hide=True),
                    rx.recharts.y_axis(hide=True),
                    data=AdminState.disease_chart_data,
                    width="100%",
                    height=300,
                ),
                "Total recommendation items per disease classification"
            ),
            chart_card(
                "Resource Allocation",
                rx.recharts.bar_chart(
                    rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False, opacity=0.1),
                    rx.recharts.graphing_tooltip(content_style={"borderRadius": "16px", "border": "none"}),
                    rx.recharts.bar(data_key="count", fill="#8b5cf6", radius=[8, 8, 0, 0]),
                    rx.recharts.x_axis(data_key="category", custom_attrs={"fontSize": "10px", "fontWeight": "bold"}),
                    rx.recharts.y_axis(hide=True),
                    data=AdminState.category_chart_data,
                    width="100%",
                    height=300,
                ),
                "Distribution of medicines, foods, and advice across database"
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-10",
        ),

        # Platform Insights Section
        rx.el.div(
            rx.el.div(
                rx.el.h3("User Role Demographics", class_name="text-lg font-black mb-6"),
                rx.recharts.bar_chart(
                    rx.recharts.bar(data_key="count", fill="#06b6d4", radius=[4, 4, 0, 0]),
                    rx.recharts.x_axis(data_key="role", custom_attrs={"fontSize": "10px"}),
                    rx.recharts.y_axis(hide=True),
                    data=AdminState.role_chart_data,
                    width="100%",
                    height=200,
                ),
                class_name=rx.cond(ThemeState.theme == "dark", 
                    "p-8 rounded-[2.5rem] bg-white/[0.02] border border-white/10",
                    "p-8 rounded-[2.5rem] bg-white border border-gray-100 shadow-lg"
                ),
            ),
            rx.el.div(
                rx.el.h3("System Health", class_name="text-lg font-black mb-6"),
                rx.el.div(
                    rx.el.div(
                        rx.el.span("Database Integrity", class_name="text-xs font-bold"),
                        rx.el.span("99.9%", class_name="text-xs font-black text-cyan-400"),
                        class_name="flex justify-between mb-2"
                    ),
                    rx.el.div(rx.el.div(class_name="h-full bg-cyan-400 w-[99%]",), class_name="h-1.5 w-full bg-white/5 rounded-full overflow-hidden mb-6"),
                    
                    rx.el.div(
                        rx.el.span("API Latency", class_name="text-xs font-bold"),
                        rx.el.span("Excellent", class_name="text-xs font-black text-emerald-400"),
                        class_name="flex justify-between mb-2"
                    ),
                    rx.el.div(rx.el.div(class_name="h-full bg-emerald-400 w-[95%]",), class_name="h-1.5 w-full bg-white/5 rounded-full overflow-hidden mb-6"),
                    
                    rx.el.div(
                        rx.el.span("Model Precision", class_name="text-xs font-bold"),
                        rx.el.span("95.4%", class_name="text-xs font-black text-violet-400"),
                        class_name="flex justify-between mb-2"
                    ),
                    rx.el.div(rx.el.div(class_name="h-full bg-violet-400 w-[95.4%]",), class_name="h-1.5 w-full bg-white/5 rounded-full overflow-hidden"),
                    class_name="mt-4"
                ),
                class_name=rx.cond(ThemeState.theme == "dark", 
                    "p-8 rounded-[2.5rem] bg-white/[0.02] border border-white/10",
                    "p-8 rounded-[2.5rem] bg-white border border-gray-100 shadow-lg"
                ),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-8",
        ),
        class_name="animate-fade-in-up"
    )

    performance = rx.el.div(
        rx.el.h3("Model Performance Analytics", class_name="text-2xl font-black mb-8"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.h4("Model Training State", class_name="text-sm font-bold text-gray-500 uppercase tracking-widest mb-4"),
                        rx.el.div(
                            rx.el.div(
                                rx.el.span("Latest Update", class_name="text-xs"),
                                rx.el.span("2 hours ago", class_name="text-xs font-bold text-cyan-400"),
                                class_name="flex justify-between mb-1"
                            ),
                            rx.el.div(
                                rx.el.span("Epochs Completed", class_name="text-xs"),
                                rx.el.span("150 / 150", class_name="text-xs font-bold"),
                                class_name="flex justify-between"
                            ),
                            class_name="space-y-3"
                        ),
                        class_name="p-6 rounded-3xl bg-white/[0.03] border border-white/10"
                    ),
                    rx.el.div(
                        rx.el.h4("Inference Metrics", class_name="text-sm font-bold text-gray-500 uppercase tracking-widest mb-4"),
                        rx.el.div(
                            rx.el.div(
                                rx.el.span("Avg Response Time", class_name="text-xs"),
                                rx.el.span("42ms", class_name="text-xs font-bold text-emerald-400"),
                                class_name="flex justify-between mb-1"
                            ),
                            rx.el.div(
                                rx.el.span("Peak Concurrency", class_name="text-xs"),
                                rx.el.span("1.2k req/s", class_name="text-xs font-bold"),
                                class_name="flex justify-between"
                            ),
                            class_name="space-y-3"
                        ),
                        class_name="p-6 rounded-3xl bg-white/[0.03] border border-white/10"
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8"
                ),
                class_name="flex-1"
            ),
            class_name="animate-fade-in-up"
        )
    )

    audit = rx.el.div(
        rx.el.h3("Knowledge Base Audit", class_name="text-2xl font-black mb-8"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th("Activity", class_name="text-left py-4 px-6 text-xs font-bold uppercase tracking-widest text-gray-500"),
                                rx.el.th("Admin", class_name="text-left py-4 px-6 text-xs font-bold uppercase tracking-widest text-gray-500"),
                                rx.el.th("Time", class_name="text-left py-4 px-6 text-xs font-bold uppercase tracking-widest text-gray-500"),
                                class_name="border-b border-white/10"
                            )
                        ),
                        rx.el.tbody(
                            rx.foreach(
                                AdminState.recent_activities,
                                lambda activity: rx.el.tr(
                                    rx.el.td(
                                        rx.el.div(
                                            rx.icon(activity["icon"], class_name="h-4 w-4 mr-3 " + activity["color"]),
                                            rx.el.span(activity["action"], class_name="text-sm font-medium"),
                                            class_name="flex items-center"
                                        ),
                                        class_name="py-4 px-6"
                                    ),
                                    rx.el.td(activity["user"], class_name="py-4 px-6 text-sm text-gray-400"),
                                    rx.el.td("Recent", class_name="py-4 px-6 text-sm text-gray-500"),
                                    class_name="border-b border-white/5 hover:bg-white/[0.02] transition-colors"
                                )
                            )
                        ),
                        class_name="w-full"
                    ),
                    class_name="rounded-[2.5rem] bg-white/[0.02] border border-white/10 overflow-hidden"
                ),
                class_name="animate-fade-in-up"
            )
        )
    )

    export = rx.el.div(
        rx.el.h3("Export Platform Reports", class_name="text-2xl font-black mb-8"),
        rx.el.div(
            rx.el.div(
                rx.el.p("Select the data segments you wish to export as a professional report.", class_name="text-gray-500 mb-10"),
                rx.el.div(
                    rx.el.button(
                        rx.icon("file-text", class_name="h-10 w-10 text-cyan-400 mb-4"),
                        rx.el.span("Database Snapshot (JSON)", class_name="text-sm font-bold"),
                        on_click=AdminState.export_data_as_json,
                        class_name="flex flex-col items-center p-8 rounded-[2.5rem] bg-white/5 border border-white/10 hover:bg-white/10 hover:border-cyan-400/50 transition-all"
                    ),
                    rx.el.button(
                        rx.icon("pie-chart", class_name="h-10 w-10 text-emerald-400 mb-4"),
                        rx.el.span("Analytics Report (PDF)", class_name="text-sm font-bold"),
                        on_click=lambda: rx.toast.info("PDF Generation requires a server-side Chromium instance. Using JSON export for now.", duration=5000),
                        class_name="flex flex-col items-center p-8 rounded-[2.5rem] bg-white/5 border border-white/10 hover:bg-white/10 hover:border-emerald-400/50 transition-all"
                    ),
                    rx.el.button(
                        rx.icon("users", class_name="h-10 w-10 text-violet-400 mb-4"),
                        rx.el.span("User Audit Log (CSV)", class_name="text-sm font-bold"),
                        on_click=AdminState.export_user_log_as_csv,
                        class_name="flex flex-col items-center p-8 rounded-[2.5rem] bg-white/5 border border-white/10 hover:bg-white/10 hover:border-violet-400/50 transition-all"
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-6"
                ),
                class_name="animate-fade-in-up"
            )
        )
    )

    return rx.el.div(
        rx.el.div(
            # Sidebar
            rx.el.aside(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon("brain-circuit", class_name="h-6 w-6 text-cyan-400"),
                            class_name="p-2 rounded-xl bg-cyan-400/10 border border-cyan-400/20 mb-4 inline-block"
                        ),
                        rx.el.h2("Intelligence", class_name=rx.cond(ThemeState.theme == "dark", "text-xl font-black text-white", "text-xl font-black text-gray-900")),
                        rx.el.p("Data Analyst Terminal", class_name="text-[10px] text-gray-500 font-bold uppercase tracking-widest"),
                        class_name="px-4 mb-10 mt-4",
                    ),
                    rx.el.nav(
                        analyst_nav_item("Insights Overview", "layout-dashboard", "overview"),
                        analyst_nav_item("Model Performance", "activity", "performance"),
                        analyst_nav_item("Knowledge Audit", "database", "audit"),
                        analyst_nav_item("Export Reports", "download", "export"),
                        class_name="space-y-1",
                    ),
                    rx.el.div(class_name="flex-1"),
                    # User Info Mini Card
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(class_name="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"),
                            rx.el.span("System Online", class_name="text-[10px] font-bold text-emerald-400 uppercase tracking-tighter"),
                            class_name="flex items-center gap-2 mb-2"
                        ),
                        rx.el.p(AuthState.current_user["username"], class_name=rx.cond(ThemeState.theme == "dark", "text-sm font-bold text-white", "text-sm font-bold text-gray-900")),
                        rx.el.p("Level 4 Analyst", class_name="text-[10px] text-gray-500"),
                        class_name="p-4 rounded-2xl bg-white/5 border border-white/5 mx-2 mt-auto mb-4"
                    ),
                ),
                class_name=rx.cond(ThemeState.theme == "dark", 
                    "hidden lg:flex w-72 border-r border-white/10 p-4 shrink-0 min-h-[calc(100vh-6rem)] flex-col",
                    "hidden lg:flex w-72 border-r border-gray-100 p-4 shrink-0 min-h-[calc(100vh-6rem)] flex-col"
                ),
            ),
            
            # Main Content
            rx.el.main(
                rx.el.div(
                    # Header
                    rx.el.div(
                        rx.el.div(
                            rx.el.h1("Platform Intelligence Dashboard", class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-black text-white tracking-tight", "text-3xl font-black text-gray-900 tracking-tight")),
                            rx.el.p(
                                "Analyzing ",
                                AdminState.stats["total_diseases"].to_string(),
                                " diseases and ",
                                AdminState.stats["total_items"].to_string(),
                                " recommendation mappings",
                                class_name="text-sm text-gray-500 mt-1"
                            ),
                        ),
                        rx.el.div(
                            rx.el.button(
                                rx.icon("refresh-cw", class_name="h-4 w-4 mr-2"),
                                "Sync Data",
                                on_click=AdminState.load_admin_data,
                                class_name="px-4 py-2 rounded-xl bg-white/5 border border-white/10 text-xs font-bold hover:bg-white/10 transition-all"
                            ),
                            class_name="flex gap-3"
                        ),
                        class_name="flex flex-col md:flex-row justify-between items-start md:items-center mb-10",
                    ),

                    # Dynamic Content
                    rx.match(
                        AdminState.analyst_section,
                        ("overview", overview),
                        ("performance", performance),
                        ("audit", audit),
                        ("export", export),
                        overview,
                    ),
                    class_name="flex-1 p-8",
                ),
                class_name="flex-1",
            ),
            class_name="flex flex-col lg:flex-row max-w-7xl mx-auto",
        ),
        class_name="min-h-screen pt-4",
    )