import reflex as rx
from health_recommender_interface.states.admin_state import AdminState
from health_recommender_interface.states.auth_state import AuthState
from health_recommender_interface.states.theme_state import ThemeState


def stat_card(
    icon: str, label: str, value: str, color: str, border_color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name=f"absolute top-0 left-0 w-1 h-full {border_color} rounded-l-2xl"
        ),
        rx.icon(icon, class_name=f"h-8 w-8 {color} mb-2"),
        rx.el.h3(
            label,
            class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 text-sm font-medium", "text-gray-800 text-sm font-bold"),
        ),
        rx.el.p(
            value, class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-bold text-white", "text-3xl font-bold text-gray-900")
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "relative p-6 rounded-2xl bg-white/[0.03] border border-white/10 shadow-sm backdrop-blur-xl hover-lift cursor-pointer overflow-hidden",
            "relative p-6 rounded-2xl bg-white border border-gray-200 shadow-sm backdrop-blur-xl hover-lift cursor-pointer overflow-hidden"
        )
    )


def chart_container(title: str, chart: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            title,
            class_name=rx.cond(ThemeState.theme == "dark", "text-lg font-bold text-white mb-6", "text-lg font-bold text-gray-900 mb-6"),
        ),
        chart,
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "p-6 rounded-2xl bg-white/[0.03] border border-white/10 shadow-sm backdrop-blur-xl",
            "p-6 rounded-2xl bg-white border border-gray-200 shadow-sm backdrop-blur-xl"
        )
    )


def analytics_section():
    return rx.el.div(
        rx.el.h2(
            "Data Analyst Insights",
            class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-bold text-white mb-8", "text-2xl font-bold text-gray-900 mb-8"),
        ),
        rx.el.div(
            stat_card(
                "trending-up",
                "Avg Density",
                f"{(AdminState.stats['total_items'].to(float) / AdminState.stats['total_diseases'].to(float)).to_string()}",
                "text-violet-400",
                "bg-violet-400",
            ),
            class_name="grid grid-cols-1 md:grid-cols-1 max-w-sm mb-8",
        ),
        rx.el.div(
            chart_container(
                "Knowledge Distribution",
                rx.recharts.area_chart(
                    rx.recharts.cartesian_grid(
                        stroke_dasharray="3 3", vertical=False, opacity=0.1
                    ),
                    rx.recharts.graphing_tooltip(
                        content_style={
                            "borderRadius": "8px",
                            "border": "none",
                        }
                    ),
                    rx.recharts.area(
                        data_key="items",
                        stroke="#06b6d4",
                        fill="#06b6d4",
                        fill_opacity=0.2,
                        type_="monotone",
                    ),
                    rx.recharts.x_axis(data_key="name", hide=True),
                    rx.recharts.y_axis(custom_attrs={"fontSize": "12px"}),
                    data=AdminState.disease_chart_data,
                    width="100%",
                    height=250,
                ),
            ),
            chart_container(
                "Item Categories Overview",
                rx.recharts.bar_chart(
                    rx.recharts.cartesian_grid(
                        stroke_dasharray="3 3", vertical=False, opacity=0.1
                    ),
                    rx.recharts.graphing_tooltip(
                        content_style={"borderRadius": "8px", "border": "none"}
                    ),
                    rx.recharts.bar(
                        data_key="count", fill="#f59e0b", radius=[4, 4, 0, 0]
                    ),
                    rx.recharts.x_axis(
                        data_key="category", custom_attrs={"fontSize": "12px"}
                    ),
                    rx.recharts.y_axis(custom_attrs={"fontSize": "12px"}),
                    data=AdminState.category_chart_data,
                    width="100%",
                    height=250,
                ),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8",
        ),
        rx.el.h2(
            "Recommendation Engine Performance",
            class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-bold text-white mb-8", "text-2xl font-bold text-gray-900 mb-8"),
        ),
        rx.el.div(
            chart_container(
                "Algorithm Accuracy (Lower is Better)",
                rx.recharts.bar_chart(
                    rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False, opacity=0.1),
                    rx.recharts.graphing_tooltip(content_style={"borderRadius": "8px", "border": "none"}),
                    rx.recharts.legend(),
                    rx.recharts.bar(data_key="RMSE", fill="#ef4444", radius=[4, 4, 0, 0]),
                    rx.recharts.bar(data_key="MAE", fill="#f97316", radius=[4, 4, 0, 0]),
                    rx.recharts.x_axis(data_key="name", custom_attrs={"fontSize": "12px"}),
                    rx.recharts.y_axis(custom_attrs={"fontSize": "12px"}),
                    data=[
                        {"name": "SVD", "RMSE": 1.41, "MAE": 1.28},
                        {"name": "KNN", "RMSE": 1.37, "MAE": 1.21},
                        {"name": "NMF", "RMSE": 1.36, "MAE": 1.14},
                        {"name": "Content", "RMSE": 0.85, "MAE": 0.62},
                    ],
                    width="100%",
                    height=300,
                ),
            ),
            class_name="grid grid-cols-1 mb-8",
        ),
    )


def activity_item(item: dict[str, str]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                item["icon"].to(str),
                class_name=f"h-4 w-4 {item['color'].to(str)}",
            ),
            class_name=rx.cond(ThemeState.theme == "dark", "p-2 rounded-full bg-white/5", "p-2 rounded-full bg-gray-50"),
        ),
        rx.el.div(
            rx.el.p(
                rx.el.span(
                    item["user"].to(str),
                    class_name=rx.cond(ThemeState.theme == "dark", "font-bold text-white", "font-bold text-gray-900"),
                ),
                f" {item['action'].to(str)}",
                class_name=rx.cond(ThemeState.theme == "dark", "text-sm text-gray-300", "text-sm text-gray-900 font-bold"),
            ),
            rx.el.p(item["time"].to(str), class_name=rx.cond(ThemeState.theme == "dark", "text-xs text-gray-500", "text-xs text-gray-800 font-bold")),
            class_name="flex-1",
        ),
        class_name=rx.cond(ThemeState.theme == "dark", "flex items-center gap-4 py-3 border-b border-white/5 last:border-0", "flex items-center gap-4 py-3 border-b border-gray-100 last:border-0"),
    )


def overview_section():
    return rx.el.div(
        rx.el.h2(
            "Dashboard Overview",
            class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-bold text-white mb-6", "text-2xl font-bold text-gray-900 mb-6"),
        ),
        rx.el.div(
            stat_card(
                "users",
                "Total Users",
                AdminState.stats["total_users"].to_string(),
                "text-cyan-400",
                "bg-cyan-400",
            ),
            stat_card(
                "activity",
                "Tracked Diseases",
                AdminState.stats["total_diseases"].to_string(),
                "text-emerald-400",
                "bg-emerald-400",
            ),
            stat_card(
                "database",
                "Knowledge Items",
                AdminState.stats["total_items"].to_string(),
                "text-violet-400",
                "bg-violet-400",
            ),
            stat_card(
                "shield", "Total Roles", "3", "text-blue-400", "bg-blue-400"
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Recent Activity Feed",
                    class_name=rx.cond(ThemeState.theme == "dark", "text-lg font-bold text-white", "text-lg font-bold text-gray-900"),
                ),
                rx.cond(
                    AuthState.current_user["role"] == "admin",
                    rx.el.button(
                        rx.icon("trash-2", class_name="w-4 h-4 mr-2"),
                        "Clear History",
                        on_click=AdminState.clear_activity_history,
                        class_name="text-xs font-bold text-red-500 hover:text-red-400 transition-colors flex items-center px-3 py-1.5 rounded-lg border border-red-500/20 hover:bg-red-500/5",
                    ),
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.foreach(AdminState.recent_activities, activity_item),
                class_name="space-y-1",
            ),
            # Pagination
            rx.cond(
                AdminState.total_activity_pages > 1,
                rx.el.div(
                    rx.el.button(
                        rx.icon("chevron-left", class_name="w-4 h-4"),
                        on_click=lambda: AdminState.set_activity_page(AdminState.activity_page - 1),
                        disabled=AdminState.activity_page <= 1,
                        class_name="p-2 rounded-lg bg-white/5 hover:bg-white/10 disabled:opacity-30 disabled:cursor-not-allowed transition-all",
                    ),
                    rx.el.span(
                        f"Page {AdminState.activity_page} of {AdminState.total_activity_pages}",
                        class_name="text-xs font-bold text-gray-500",
                    ),
                    rx.el.button(
                        rx.icon("chevron-right", class_name="w-4 h-4"),
                        on_click=lambda: AdminState.set_activity_page(AdminState.activity_page + 1),
                        disabled=AdminState.activity_page >= AdminState.total_activity_pages,
                        class_name="p-2 rounded-lg bg-white/5 hover:bg-white/10 disabled:opacity-30 disabled:cursor-not-allowed transition-all",
                    ),
                    class_name="flex items-center justify-center gap-4 mt-8 pt-6 border-t border-white/5",
                ),
            ),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-6 rounded-2xl bg-white/[0.03] border border-white/10 shadow-sm backdrop-blur-xl mb-8",
                "p-6 rounded-2xl bg-white border border-gray-200 shadow-sm backdrop-blur-xl mb-8"
            ),
        ),
        rx.el.div(
            chart_container(
                "Role Distribution",
                rx.recharts.bar_chart(
                    rx.recharts.cartesian_grid(
                        stroke_dasharray="3 3", vertical=False, opacity=0.1
                    ),
                    rx.recharts.graphing_tooltip(
                        content_style={
                            "borderRadius": "8px",
                            "border": "none",
                            "boxShadow": "0 4px 6px -1px rgb(0 0 0 / 0.1)",
                        }
                    ),
                    rx.recharts.bar(
                        data_key="count", fill="#06b6d4", radius=[4, 4, 0, 0]
                    ),
                    rx.recharts.x_axis(
                        data_key="role", custom_attrs={"fontSize": "12px"}
                    ),
                    rx.recharts.y_axis(custom_attrs={"fontSize": "12px"}),
                    data=AdminState.role_chart_data,
                    width="100%",
                    height=250,
                ),
            ),
            chart_container(
                "Knowledge Density (Top 10)",
                rx.recharts.area_chart(
                    rx.recharts.cartesian_grid(
                        stroke_dasharray="3 3", vertical=False, opacity=0.1
                    ),
                    rx.recharts.graphing_tooltip(
                        content_style={
                            "borderRadius": "8px",
                            "border": "none",
                            "boxShadow": "0 4px 6px -1px rgb(0 0 0 / 0.1)",
                        }
                    ),
                    rx.recharts.area(
                        data_key="items",
                        stroke="#10b981",
                        fill="#10b981",
                        fill_opacity=0.2,
                        type_="monotone",
                    ),
                    rx.recharts.x_axis(data_key="name", hide=True),
                    rx.recharts.y_axis(custom_attrs={"fontSize": "12px"}),
                    data=AdminState.disease_chart_data,
                    width="100%",
                    height=250,
                ),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8",
        ),
        rx.el.div(class_name="h-12"),
        rx.cond(
            AuthState.current_user["role"] == "data_analyst",
            analytics_section(),
        ),
    )


def add_user_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.el.button(
                rx.icon("user-plus", class_name="h-5 w-5 mr-2.5"),
                "Add User",
                class_name="flex items-center px-6 py-3 bg-gradient-to-r from-cyan-500 to-blue-600 text-white rounded-xl font-bold hover:shadow-[0_0_20px_rgba(34,211,238,0.4)] hover:-translate-y-0.5 transition-all active:scale-95"
            )
        ),
        rx.dialog.content(
            rx.flex(
                rx.el.div(
                    rx.icon("user-plus", class_name="w-8 h-8 text-cyan-400 drop-shadow-[0_0_15px_rgba(34,211,238,0.5)]"),
                    class_name="w-16 h-16 rounded-2xl bg-cyan-500/10 flex items-center justify-center border border-cyan-500/20 mb-6 mx-auto shadow-[0_0_20px_rgba(34,211,238,0.2)]"
                ),
                rx.dialog.title("Add New User", class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-extrabold text-white mb-2 text-center tracking-tight", "text-3xl font-extrabold text-gray-900 mb-2 text-center tracking-tight")),
                rx.dialog.description("Create a new user account with role-based access.", class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 mb-8 text-center font-medium", "text-gray-500 mb-8 text-center font-medium")),
                direction="column",
                align="stretch",
            ),
            rx.flex(
                rx.el.div(
                    rx.el.label("Username", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.input(
                        placeholder="Enter username",
                        on_change=lambda val: AdminState.set_new_user_field("username", val),
                        value=AdminState.new_user_username,
                        class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600", "w-full p-3.5 rounded-xl bg-gray-50 border border-gray-300 text-gray-900 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all")
                    ),
                    class_name="mb-5",
                ),
                rx.el.div(
                    rx.el.label("Email", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.input(
                        placeholder="Enter email",
                        type="email",
                        on_change=lambda val: AdminState.set_new_user_field("email", val),
                        value=AdminState.new_user_email,
                        class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600", "w-full p-3.5 rounded-xl bg-gray-50 border border-gray-300 text-gray-900 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all")
                    ),
                    class_name="mb-5",
                ),
                rx.el.div(
                    rx.el.label("Password", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.input(
                        placeholder="Enter password",
                        type="password",
                        on_change=lambda val: AdminState.set_new_user_field("password", val),
                        value=AdminState.new_user_password,
                        class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all placeholder:text-gray-600", "w-full p-3.5 rounded-xl bg-gray-50 border border-gray-300 text-gray-900 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all")
                    ),
                    class_name="mb-5",
                ),
                rx.el.div(
                    rx.el.label("Role", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.div(
                        rx.el.select(
                            rx.el.option("User", value="user"),
                            rx.el.option("Admin", value="admin"),
                            rx.el.option("Data Analyst", value="data_analyst"),
                            value=AdminState.new_user_role,
                            on_change=lambda val: AdminState.set_new_user_field("role", val),
                            class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-transparent border border-white/10 text-white focus:border-cyan-400 focus:ring-1 focus:ring-cyan-400 outline-none transition-all appearance-none cursor-pointer [&>option]:bg-[#0f172a] [&>option]:text-white", "w-full p-3.5 rounded-xl bg-transparent border border-gray-300 text-gray-900 focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 outline-none transition-all appearance-none cursor-pointer")
                        ),
                        rx.icon("chevron-down", class_name=rx.cond(ThemeState.theme == "dark", "w-5 h-5 absolute right-4 top-1/2 -translate-y-1/2 text-gray-400 pointer-events-none", "w-5 h-5 absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 pointer-events-none")),
                        class_name=rx.cond(ThemeState.theme == "dark", "relative w-full rounded-xl bg-white/5", "relative w-full rounded-xl bg-gray-50"),
                    ),
                    class_name="mb-2",
                ),
                direction="column",
                width="100%",
            ),
            rx.flex(
                rx.dialog.close(
                    rx.el.button("Cancel", class_name=rx.cond(ThemeState.theme == "dark", "px-6 py-3 rounded-xl bg-white/10 text-white font-bold hover:bg-white/20 transition-all active:scale-95 w-full", "px-6 py-3 rounded-xl bg-gray-100 text-gray-900 font-bold hover:bg-gray-200 transition-all active:scale-95 w-full"))
                ),
                rx.dialog.close(
                    rx.el.button("Create User", on_click=AdminState.create_user, class_name="px-6 py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 text-white font-bold hover:shadow-[0_0_20px_rgba(34,211,238,0.4)] transition-all hover:-translate-y-0.5 active:scale-95 w-full")
                ),
                spacing="4",
                mt="8",
            ),
            class_name=rx.cond(ThemeState.theme == "dark", "bg-white/[0.03] backdrop-blur-3xl border border-white/10 p-10 rounded-[2.5rem] max-w-md shadow-[0_0_50px_rgba(0,0,0,0.5)]", "bg-white/95 backdrop-blur-3xl border border-gray-200 p-10 rounded-[2.5rem] max-w-md shadow-2xl"),
        )
    )

def edit_user_dialog(u: dict) -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.el.button(
                rx.icon("pencil", class_name="w-4 h-4 mr-1.5"),
                "Edit",
                on_click=lambda: AdminState.start_edit_user(u["id"].to(int), u["username"].to(str), u["email"].to(str), u["role"].to(str)),
                class_name=rx.cond(ThemeState.theme == "dark", "flex items-center text-blue-400 hover:text-blue-300 font-bold mr-4 bg-blue-500/10 px-3 py-1.5 rounded-lg border border-blue-500/20 hover:bg-blue-500/20 transition-colors", "flex items-center text-blue-600 hover:text-blue-700 font-bold mr-4 bg-blue-50 px-3 py-1.5 rounded-lg border border-blue-200 hover:bg-blue-100 transition-colors"),
            )
        ),
        rx.dialog.content(
            rx.flex(
                rx.el.div(
                    rx.icon("pencil", class_name="w-8 h-8 text-blue-400 drop-shadow-[0_0_15px_rgba(59,130,246,0.5)]"),
                    class_name="w-16 h-16 rounded-2xl bg-blue-500/10 flex items-center justify-center border border-blue-500/20 mb-6 mx-auto shadow-[0_0_20px_rgba(59,130,246,0.2)]"
                ),
                rx.dialog.title("Edit User", class_name=rx.cond(ThemeState.theme == "dark", "text-3xl font-extrabold text-white mb-2 text-center tracking-tight", "text-3xl font-extrabold text-gray-900 mb-2 text-center tracking-tight")),
                rx.dialog.description("Modify the details for this account.", class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 mb-8 text-center font-medium", "text-gray-500 mb-8 text-center font-medium")),
                direction="column",
                align="stretch",
            ),
            rx.flex(
                rx.el.div(
                    rx.el.label("Username", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.input(
                        on_change=lambda val: AdminState.set_edit_user_field("username", val),
                        value=AdminState.edit_user_username,
                        class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-blue-400 focus:ring-1 focus:ring-blue-400 outline-none transition-all placeholder:text-gray-600", "w-full p-3.5 rounded-xl bg-gray-50 border border-gray-300 text-gray-900 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none transition-all")
                    ),
                    class_name="mb-5",
                ),
                rx.el.div(
                    rx.el.label("Email", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.input(
                        type="email",
                        on_change=lambda val: AdminState.set_edit_user_field("email", val),
                        value=AdminState.edit_user_email,
                        class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-white/5 border border-white/10 text-white focus:border-blue-400 focus:ring-1 focus:ring-blue-400 outline-none transition-all placeholder:text-gray-600", "w-full p-3.5 rounded-xl bg-gray-50 border border-gray-300 text-gray-900 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none transition-all")
                    ),
                    class_name="mb-5",
                ),
                rx.el.div(
                    rx.el.label("Role", class_name=rx.cond(ThemeState.theme == "dark", "block text-sm font-bold text-gray-300 mb-2", "block text-sm font-bold text-gray-700 mb-2")),
                    rx.el.div(
                        rx.el.select(
                            rx.el.option("User", value="user"),
                            rx.el.option("Admin", value="admin"),
                            rx.el.option("Data Analyst", value="data_analyst"),
                            value=AdminState.edit_user_role,
                            on_change=lambda val: AdminState.set_edit_user_field("role", val),
                            class_name=rx.cond(ThemeState.theme == "dark", "w-full p-3.5 rounded-xl bg-transparent border border-white/10 text-white focus:border-blue-400 focus:ring-1 focus:ring-blue-400 outline-none transition-all appearance-none cursor-pointer [&>option]:bg-[#0f172a] [&>option]:text-white", "w-full p-3.5 rounded-xl bg-transparent border border-gray-300 text-gray-900 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 outline-none transition-all appearance-none cursor-pointer")
                        ),
                        rx.icon("chevron-down", class_name=rx.cond(ThemeState.theme == "dark", "w-5 h-5 absolute right-4 top-1/2 -translate-y-1/2 text-gray-400 pointer-events-none", "w-5 h-5 absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 pointer-events-none")),
                        class_name=rx.cond(ThemeState.theme == "dark", "relative w-full rounded-xl bg-white/5", "relative w-full rounded-xl bg-gray-50"),
                    ),
                    class_name="mb-2",
                ),
                direction="column",
                width="100%",
            ),
            rx.flex(
                rx.dialog.close(
                    rx.el.button("Cancel", class_name=rx.cond(ThemeState.theme == "dark", "px-6 py-3 rounded-xl bg-white/10 text-white font-bold hover:bg-white/20 transition-all active:scale-95 w-full", "px-6 py-3 rounded-xl bg-gray-100 text-gray-900 font-bold hover:bg-gray-200 transition-all active:scale-95 w-full"))
                ),
                rx.dialog.close(
                    rx.el.button("Save Changes", on_click=AdminState.save_user_edit, class_name="px-6 py-3 rounded-xl bg-gradient-to-r from-blue-500 to-indigo-600 text-white font-bold hover:shadow-[0_0_20px_rgba(59,130,246,0.4)] transition-all hover:-translate-y-0.5 active:scale-95 w-full")
                ),
                spacing="4",
                mt="8",
            ),
            class_name=rx.cond(ThemeState.theme == "dark", "bg-white/[0.03] backdrop-blur-3xl border border-white/10 p-10 rounded-[2.5rem] max-w-md shadow-[0_0_50px_rgba(0,0,0,0.5)]", "bg-white/95 backdrop-blur-3xl border border-gray-200 p-10 rounded-[2.5rem] max-w-md shadow-2xl"),
        )
    )


def users_section():
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "User Management",
                class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-bold text-white", "text-2xl font-bold text-gray-900"),
            ),
            add_user_dialog(),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.cond(
            AdminState.users.length() > 0,
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "ID",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-left p-4 text-gray-300 font-semibold", "text-left p-4 text-gray-900 font-bold"),
                            ),
                            rx.el.th(
                                "Username",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-left p-4 text-gray-300 font-semibold", "text-left p-4 text-gray-900 font-bold"),
                            ),
                            rx.el.th(
                                "Email",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-left p-4 text-gray-300 font-semibold", "text-left p-4 text-gray-900 font-bold"),
                            ),
                            rx.el.th(
                                "Role",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-left p-4 text-gray-300 font-semibold", "text-left p-4 text-gray-900 font-bold"),
                            ),
                            rx.el.th(
                                "Actions",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-left p-4 text-gray-300 font-semibold", "text-left p-4 text-gray-700 font-semibold"),
                            ),
                            class_name=rx.cond(ThemeState.theme == "dark", "bg-white/5", "bg-gray-100"),
                        )
                    ),
                    rx.el.tbody(
                        rx.foreach(
                            AdminState.users,
                            lambda u: rx.el.tr(
                                rx.el.td(
                                    u["id"].to_string(),
                                    class_name=rx.cond(ThemeState.theme == "dark", "p-4 border-t border-white/10 text-gray-200", "p-4 border-t border-gray-200 text-gray-900 font-bold"),
                                ),
                                rx.el.td(
                                    u["username"].to_string(),
                                    class_name=rx.cond(ThemeState.theme == "dark", "p-4 border-t border-white/10 text-gray-200", "p-4 border-t border-gray-200 text-gray-900 font-bold"),
                                ),
                                rx.el.td(
                                    u["email"].to_string(),
                                    class_name=rx.cond(ThemeState.theme == "dark", "p-4 border-t border-white/10 text-gray-200", "p-4 border-t border-gray-200 text-gray-600"),
                                ),
                                rx.el.td(
                                    rx.el.div(
                                        rx.el.select(
                                            rx.el.option("User", value="user", class_name="bg-[#1e293b] text-white"),
                                            rx.el.option("Admin", value="admin", class_name="bg-[#1e293b] text-white"),
                                            rx.el.option("Analyst", value="data_analyst", class_name="bg-[#1e293b] text-white"),
                                            value=u["role"],
                                            on_change=lambda val: AdminState.change_role(u["id"].to(int), val),
                                            class_name=rx.cond(
                                                ThemeState.theme == "dark",
                                                "appearance-none w-full bg-white/5 border border-white/20 rounded-lg px-3 py-1.5 text-white outline-none cursor-pointer hover:bg-white/10 transition-colors focus:border-cyan-400",
                                                "appearance-none w-full bg-white border border-gray-300 rounded-lg px-3 py-1.5 text-gray-900 outline-none cursor-pointer hover:bg-gray-50 transition-colors focus:border-cyan-500"
                                            ),
                                        ),
                                        rx.icon(
                                            "chevron-down",
                                            class_name="h-3 w-3 absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 pointer-events-none",
                                        ),
                                        class_name="relative min-w-[120px]",
                                    ),
                                    class_name=rx.cond(ThemeState.theme == "dark", "p-4 border-t border-white/10", "p-4 border-t border-gray-200"),
                                ),
                                rx.el.td(
                                    rx.el.div(
                                        edit_user_dialog(u),
                                        rx.alert_dialog.root(
                                            rx.alert_dialog.trigger(
                                                rx.el.button(
                                                    "Delete",
                                                    class_name="text-red-500 hover:text-red-400 font-medium cursor-pointer",
                                                )
                                            ),
                                            rx.alert_dialog.content(
                                                rx.flex(
                                                    rx.icon("circle-alert", class_name="w-14 h-14 text-red-500 mb-4 drop-shadow-[0_0_15px_rgba(239,68,68,0.5)]"),
                                                    rx.alert_dialog.title("Confirm Deletion", class_name=rx.cond(ThemeState.theme == "dark", "text-2xl font-extrabold text-white mb-2 tracking-tight", "text-2xl font-extrabold text-gray-900 mb-2 tracking-tight")),
                                                    rx.alert_dialog.description(
                                                        "Are you sure you want to permanently delete this user? This action cannot be undone.",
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
                                                            class_name=rx.cond(ThemeState.theme == "dark", "px-6 py-2.5 rounded-xl bg-white/10 text-white font-bold hover:bg-white/20 transition-all active:scale-95 cursor-pointer", "px-6 py-2.5 rounded-xl bg-gray-100 text-gray-900 font-bold hover:bg-gray-200 transition-all active:scale-95 cursor-pointer")
                                                        )
                                                    ),
                                                    rx.alert_dialog.action(
                                                        rx.button(
                                                            "Confirm Delete", 
                                                            on_click=AdminState.delete_user(u["id"].to(int)), 
                                                            class_name="px-6 py-2.5 rounded-xl bg-red-500 text-white font-bold hover:bg-red-600 transition-all active:scale-95 cursor-pointer"
                                                        )
                                                    ),
                                                    justify="center",
                                                    spacing="3",
                                                    width="100%",
                                                    class_name="mt-8",
                                                ),
                                                class_name=rx.cond(ThemeState.theme == "dark", "bg-[#1e293b] border border-white/20 p-10 rounded-[2.5rem] max-w-sm shadow-[0_20px_70px_rgba(0,0,0,0.8)]", "bg-white border border-gray-200 p-10 rounded-[2.5rem] max-w-sm shadow-2xl"),
                                            ),
                                        ),
                                        class_name="flex items-center",
                                    ),
                                    class_name=rx.cond(ThemeState.theme == "dark", "p-4 border-t border-white/10", "p-4 border-t border-gray-200"),
                                ),
                                class_name=rx.cond(ThemeState.theme == "dark", "hover:bg-white/5 transition-colors", "hover:bg-gray-50 transition-colors"),
                            ),
                        )
                    ),
                    class_name="w-full table-auto border-collapse",
                ),
                class_name=rx.cond(ThemeState.theme == "dark", "w-full overflow-x-auto bg-white/[0.03] rounded-2xl border border-white/10 shadow-sm backdrop-blur-md", "w-full overflow-x-auto bg-white rounded-2xl border border-gray-200 shadow-sm"),
            ),
            rx.el.div(
                rx.icon("users", class_name="h-12 w-12 text-gray-400 mb-4"),
                rx.el.p(
                    "No users found in the system.",
                    class_name="text-gray-500 font-medium",
                ),
                class_name=rx.cond(ThemeState.theme == "dark", "flex flex-col items-center justify-center p-20 bg-white/5 rounded-2xl border border-white/10 border-dashed", "flex flex-col items-center justify-center p-20 bg-white rounded-2xl border border-gray-200 border-dashed"),
            ),
        ),
    )


def admin_nav_item(label: str, icon: str, section: str) -> rx.Component:
    is_active = AdminState.admin_section == section
    return rx.el.button(
        rx.icon(icon, class_name=rx.cond(is_active, "h-4 w-4 mr-3 text-cyan-400 drop-shadow-[0_0_8px_rgba(34,211,238,0.5)]", "h-4 w-4 mr-3 text-gray-500")),
        label,
        on_click=lambda: AdminState.set_admin_section(section),
        class_name=rx.cond(
            is_active,
            rx.cond(ThemeState.theme == "dark", "w-full text-left px-4 py-3 bg-white/10 rounded-xl mb-2 text-white font-bold flex items-center shadow-lg border border-white/10 backdrop-blur-md", "w-full text-left px-4 py-3 bg-white rounded-xl mb-2 text-gray-900 font-bold flex items-center border border-gray-200 shadow-md"),
            rx.cond(ThemeState.theme == "dark", "w-full text-left px-4 py-3 hover:bg-white/5 rounded-xl mb-2 text-gray-400 font-medium flex items-center transition-all", "w-full text-left px-4 py-3 hover:bg-gray-200 rounded-xl mb-2 text-gray-900 font-black flex items-center transition-all")
        ),
    )


def admin_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.aside(
                rx.el.div(
                    rx.el.h2(
                        "Command Center",
                        class_name=rx.cond(ThemeState.theme == "dark", "text-xl font-bold px-4 text-white mb-6", "text-xl font-bold px-4 text-gray-900 mb-6"),
                    ),
                    rx.el.nav(
                        admin_nav_item("Admin Panel", "layout-dashboard", "overview"),
                        rx.cond(
                            AuthState.current_user["role"] == "admin",
                            admin_nav_item("User Management", "users", "users"),
                        ),
                        class_name="flex flex-col",
                    ),
                ),
                class_name=rx.cond(ThemeState.theme == "dark", "hidden md:flex w-64 border-r border-white/10 p-4 shrink-0 min-h-[calc(100vh-6rem)] flex-col", "hidden md:flex w-64 border-r border-gray-200 p-4 shrink-0 min-h-[calc(100vh-6rem)] flex-col"),
            ),
            rx.el.main(
                rx.el.div(
                    rx.el.button(
                        rx.flex(
                            rx.icon("layout-dashboard", class_name="w-4 h-4 mr-2"),
                            "Admin Panel",
                            align="center"
                        ),
                        on_click=lambda: AdminState.set_admin_section("overview"),
                        class_name=rx.cond(
                            AdminState.admin_section == "overview",
                            "px-5 py-2.5 rounded-xl bg-cyan-500/20 text-cyan-400 border border-cyan-500/30 font-bold transition-all",
                            rx.cond(ThemeState.theme == "dark", "px-5 py-2.5 text-gray-400 font-medium", "px-5 py-2.5 text-gray-600 font-medium"),
                        ),
                    ),
                    rx.cond(
                        AuthState.current_user["role"] == "admin",
                        rx.el.button(
                            rx.flex(
                                rx.icon("users", class_name="w-4 h-4 mr-2"),
                                "User Management",
                                align="center"
                            ),
                            on_click=lambda: AdminState.set_admin_section("users"),
                            class_name=rx.cond(
                                AdminState.admin_section == "users",
                                "px-5 py-2.5 rounded-xl bg-cyan-500/20 text-cyan-400 border border-cyan-500/30 font-bold transition-all",
                                rx.cond(ThemeState.theme == "dark", "px-5 py-2.5 text-gray-400 font-medium", "px-5 py-2.5 text-gray-600 font-medium"),
                            ),
                        ),
                    ),
                    class_name=rx.cond(ThemeState.theme == "dark", "md:hidden flex gap-2 mb-8 border-b border-white/5 pb-4 overflow-x-auto", "md:hidden flex gap-2 mb-8 border-b border-gray-100 pb-4 overflow-x-auto"),
                ),
                rx.match(
                    AdminState.admin_section,
                    ("overview", overview_section()),
                    ("users", users_section()),
                    overview_section(),
                ),
                class_name="flex-1 p-4 md:p-8",
            ),
            class_name="flex flex-col md:flex-row max-w-7xl mx-auto",
        ),
        class_name="min-h-screen pt-4",
    )