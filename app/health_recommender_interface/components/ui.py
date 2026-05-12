import reflex as rx
from health_recommender_interface.states.theme_state import ThemeState


def card_header(
    title: str, icon_name: str, text_color: str, glow_color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon_name, class_name=f"h-5 w-5 {text_color}"),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                f"p-2 rounded-full bg-white/5 border border-white/10 flex items-center justify-center shadow-lg {glow_color}",
                f"p-2 rounded-full bg-gray-50 border border-gray-100 flex items-center justify-center shadow-sm {glow_color}",
            ),
        ),
        rx.el.h3(
            title,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "text-lg font-bold text-white",
                "text-lg font-bold text-gray-900",
            ),
        ),
        class_name="flex items-center gap-3 mb-6",
    )


def list_item(text: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name="w-1.5 h-1.5 rounded-full bg-cyan-400 mt-2 shrink-0 shadow-[0_0_8px_rgba(34,211,238,0.6)]"
        ),
        rx.el.span(
            text,
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "text-gray-200 font-semibold text-[15px] leading-relaxed",
                "text-gray-700 font-semibold text-[15px] leading-relaxed",
            ),
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "flex gap-3 px-4 py-3 bg-white/[0.03] border border-white/[0.05] rounded-xl hover:bg-white/[0.08] hover:border-white/[0.1] hover:scale-[1.02] transition-all duration-300 shadow-sm cursor-default group",
            "flex gap-3 px-4 py-3 bg-gray-50 border border-gray-100 rounded-xl hover:bg-white hover:border-gray-200 hover:scale-[1.02] transition-all duration-300 shadow-sm cursor-default group",
        ),
    )


def plan_card(
    title: str,
    items: rx.Var,
    icon: str,
    gradient_border: str,
    text_color: str,
    glow_color: str,
) -> rx.Component:
    return rx.el.div(
        # Decorative gradient bar at the top
        rx.el.div(
            class_name=f"absolute top-0 left-0 w-full h-1.5 bg-gradient-to-r {gradient_border}"
        ),
        card_header(title, icon, text_color, glow_color),
        rx.el.div(
            rx.cond(
                items.length() > 0,
                rx.foreach(items, lambda x: list_item(x)),
                rx.el.div(
                    rx.icon("clipboard-x", class_name="h-5 w-5 mb-2 opacity-20"),
                    rx.el.p(
                        "No specific data available",
                        class_name="text-gray-500 text-xs italic",
                    ),
                    class_name="flex flex-col items-center justify-center py-8 opacity-50",
                ),
            ),
            class_name="flex flex-col gap-3",
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "relative bg-[#020617]/40 backdrop-blur-3xl p-8 rounded-[2.5rem] border border-white/10 shadow-[0_20px_50px_rgba(0,0,0,0.5)] overflow-hidden hover:shadow-[0_30px_80px_rgba(0,0,0,0.7)] transition-all duration-500 hover:-translate-y-2 group animate-fade-in-up",
            "relative bg-white p-8 rounded-[2.5rem] border border-gray-100 shadow-[0_20px_50px_rgba(0,0,0,0.05)] overflow-hidden hover:shadow-[0_30px_80px_rgba(0,0,0,0.1)] transition-all duration-500 hover:-translate-y-2 group animate-fade-in-up",
        ),
    )