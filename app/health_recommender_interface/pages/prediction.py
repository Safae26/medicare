import reflex as rx
from health_recommender_interface.states.prediction_state import PredictionState
from health_recommender_interface.states.theme_state import ThemeState
from health_recommender_interface.components.ui import card_header


def symptom_toggle(label: str, icon_name: str, state_val: rx.Var[int], on_change) -> rx.Component:
    return rx.el.label(
        rx.el.div(
            rx.icon(icon_name, class_name=rx.cond(
                state_val == 1,
                "h-5 w-5 text-cyan-400 transition-all duration-300",
                rx.cond(ThemeState.theme == "dark", "h-5 w-5 text-gray-500 transition-all duration-300", "h-5 w-5 text-gray-400 transition-all duration-300"),
            )),
            rx.el.span(label, class_name=rx.cond(
                state_val == 1,
                rx.cond(ThemeState.theme == "dark", "text-sm font-semibold text-white", "text-sm font-semibold text-gray-900"),
                rx.cond(ThemeState.theme == "dark", "text-sm font-medium text-gray-400", "text-sm font-medium text-gray-500"),
            )),
            class_name="flex items-center gap-3",
        ),
        # Custom toggle switch
        rx.el.div(
            rx.el.div(
                class_name=rx.cond(
                    state_val == 1,
                    "absolute top-0.5 left-[calc(100%-22px)] w-5 h-5 rounded-full bg-white shadow-md transition-all duration-300",
                    "absolute top-0.5 left-0.5 w-5 h-5 rounded-full bg-white shadow-md transition-all duration-300",
                ),
            ),
            rx.el.input(
                type="checkbox",
                on_change=on_change,
                checked=state_val == 1,
                class_name="sr-only",
            ),
            class_name=rx.cond(
                state_val == 1,
                "relative w-12 h-6 rounded-full bg-gradient-to-r from-cyan-500 to-blue-600 shadow-[0_0_12px_rgba(34,211,238,0.5)] transition-all duration-300 cursor-pointer shrink-0",
                rx.cond(ThemeState.theme == "dark",
                    "relative w-12 h-6 rounded-full bg-white/10 border border-white/10 transition-all duration-300 cursor-pointer shrink-0",
                    "relative w-12 h-6 rounded-full bg-gray-200 border border-gray-300 transition-all duration-300 cursor-pointer shrink-0",
                ),
            ),
        ),
        class_name=rx.cond(
            state_val == 1,
            rx.cond(ThemeState.theme == "dark",
                "flex items-center justify-between p-4 rounded-2xl border border-cyan-500/30 bg-cyan-500/5 backdrop-blur-sm cursor-pointer transition-all duration-300 hover:border-cyan-400/50",
                "flex items-center justify-between p-4 rounded-2xl border border-cyan-400/40 bg-cyan-50 cursor-pointer transition-all duration-300 hover:border-cyan-500/60",
            ),
            rx.cond(ThemeState.theme == "dark",
                "flex items-center justify-between p-4 rounded-2xl border border-white/[0.07] bg-white/[0.02] cursor-pointer transition-all duration-300 hover:border-white/[0.15] hover:bg-white/[0.05]",
                "flex items-center justify-between p-4 rounded-2xl border border-gray-200 bg-white cursor-pointer transition-all duration-300 hover:border-gray-300 hover:bg-gray-50 shadow-sm",
            ),
        ),
    )


def vitals_select(label: str, icon_name: str, options: list[tuple[str, str]], value: rx.Var, on_change) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon_name, class_name=rx.cond(ThemeState.theme == "dark", "h-3.5 w-3.5 text-cyan-400", "h-3.5 w-3.5 text-cyan-600")),
            rx.el.label(label, class_name=rx.cond(ThemeState.theme == "dark", "text-[11px] font-black text-gray-400 uppercase tracking-widest", "text-[11px] font-black text-gray-500 uppercase tracking-widest")),
            class_name="flex items-center gap-1.5 mb-2",
        ),
        rx.el.div(
            rx.el.select(
                *[rx.el.option(
                    opt[0],
                    value=opt[1],
                    style=rx.cond(
                        ThemeState.theme == "dark",
                        {"background_color": "#0f172a", "color": "#f1f5f9"},
                        {"background_color": "#ffffff", "color": "#111827"},
                    ),
                ) for opt in options],
                value=value.to_string(),
                on_change=on_change,
                style=rx.cond(
                    ThemeState.theme == "dark",
                    {"background_color": "#0f172a", "color": "#f1f5f9"},
                    {"background_color": "#ffffff", "color": "#111827"},
                ),
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "appearance-none w-full px-4 py-3 pr-10 rounded-xl border border-white/10 text-sm font-medium outline-none focus:border-cyan-500/50 focus:shadow-[0_0_15px_rgba(34,211,238,0.15)] transition-all duration-300 cursor-pointer",
                    "appearance-none w-full px-4 py-3 pr-10 rounded-xl border border-gray-200 bg-white text-gray-900 text-sm font-medium outline-none focus:border-cyan-400 focus:shadow-[0_0_0_3px_rgba(34,211,238,0.1)] transition-all duration-300 cursor-pointer shadow-sm",
                ),
            ),
            rx.icon("chevron-down", class_name=rx.cond(ThemeState.theme == "dark", "absolute right-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-500 pointer-events-none", "absolute right-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400 pointer-events-none")),
            class_name="relative",
        ),
    )


def top_prediction_item(item: dict[str, str | float]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.span(item["disease"].to(str), class_name=rx.cond(ThemeState.theme == "dark", "text-sm font-bold text-white", "text-sm font-bold text-gray-900")),
            rx.el.span(
                f"{item['confidence'].to(float):.1f}%",
                class_name="text-xs font-black text-cyan-400 tabular-nums",
            ),
            class_name="flex justify-between items-center mb-2",
        ),
        rx.el.div(
            rx.el.div(
                class_name="h-full bg-gradient-to-r from-cyan-400 to-blue-500 rounded-full transition-all duration-700",
                style={"width": f"{item['confidence'].to(float)}%"},
            ),
            class_name=rx.cond(ThemeState.theme == "dark", "w-full h-1.5 bg-white/10 rounded-full overflow-hidden", "w-full h-1.5 bg-gray-100 rounded-full overflow-hidden border border-gray-200"),
        ),
        class_name="mb-3 last:mb-0",
    )


def prediction_view() -> rx.Component:
    return rx.el.div(
        # Form Card
        rx.el.div(
            # Top gradient accent bar
            rx.el.div(class_name="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-cyan-400 via-blue-500 to-violet-500 rounded-t-3xl"),

            # Header
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon("stethoscope", class_name="h-5 w-5 text-cyan-400"),
                        class_name=rx.cond(ThemeState.theme == "dark",
                            "p-2 rounded-xl bg-cyan-500/10 border border-cyan-500/20",
                            "p-2 rounded-xl bg-cyan-50 border border-cyan-200",
                        ),
                    ),
                    rx.el.div(
                        rx.el.h2("Disease Prediction", class_name=rx.cond(ThemeState.theme == "dark", "text-xl font-black text-white tracking-tight", "text-xl font-black text-gray-900 tracking-tight")),
                        rx.el.p("Enter symptoms and vitals for AI-powered diagnosis", class_name=rx.cond(ThemeState.theme == "dark", "text-xs text-gray-500 mt-0.5", "text-xs text-gray-400 mt-0.5")),
                    ),
                    class_name="flex items-center gap-3",
                ),
                class_name="flex items-center justify-between mb-8",
            ),

            # Error message
            rx.cond(
                PredictionState.error_message != "",
                rx.el.div(
                    rx.icon("circle-alert", class_name="h-4 w-4 text-rose-400 shrink-0"),
                    rx.el.span(PredictionState.error_message, class_name="text-sm text-rose-400 font-medium"),
                    class_name="flex items-center gap-2 p-3 mb-6 bg-rose-500/10 border border-rose-500/20 rounded-xl",
                ),
            ),

            # Two-column layout: Symptoms | Vitals
            rx.el.div(
                # Symptoms column
                rx.el.div(
                    rx.el.div(
                        rx.icon("activity", class_name=rx.cond(ThemeState.theme == "dark", "h-3.5 w-3.5 text-violet-400", "h-3.5 w-3.5 text-violet-600")),
                        rx.el.h3("Symptoms", class_name=rx.cond(ThemeState.theme == "dark", "text-[11px] font-black uppercase tracking-widest text-gray-400", "text-[11px] font-black uppercase tracking-widest text-gray-500")),
                        class_name="flex items-center gap-1.5 mb-4",
                    ),
                    rx.el.div(
                        symptom_toggle("Fever", "thermometer", PredictionState.fever, PredictionState.set_fever),
                        symptom_toggle("Cough", "wind", PredictionState.cough, PredictionState.set_cough),
                        symptom_toggle("Fatigue", "battery-low", PredictionState.fatigue, PredictionState.set_fatigue),
                        symptom_toggle("Difficulty Breathing", "wind", PredictionState.difficulty_breathing, PredictionState.set_breathing),
                        class_name="flex flex-col gap-2.5",
                    ),
                ),
                # Vitals column
                rx.el.div(
                    rx.el.div(
                        rx.icon("heart-pulse", class_name=rx.cond(ThemeState.theme == "dark", "h-3.5 w-3.5 text-rose-400", "h-3.5 w-3.5 text-rose-600")),
                        rx.el.h3("Vitals & Demographics", class_name=rx.cond(ThemeState.theme == "dark", "text-[11px] font-black uppercase tracking-widest text-gray-400", "text-[11px] font-black uppercase tracking-widest text-gray-500")),
                        class_name="flex items-center gap-1.5 mb-4",
                    ),
                    rx.el.div(
                        # Age input
                        rx.el.div(
                            rx.el.div(
                                rx.icon("calendar", class_name=rx.cond(ThemeState.theme == "dark", "h-3.5 w-3.5 text-cyan-400", "h-3.5 w-3.5 text-cyan-600")),
                                rx.el.label("Age", class_name=rx.cond(ThemeState.theme == "dark", "text-[11px] font-black text-gray-400 uppercase tracking-widest", "text-[11px] font-black text-gray-500 uppercase tracking-widest")),
                                class_name="flex items-center gap-1.5 mb-2",
                            ),
                            rx.el.input(
                                type="number",
                                min="1", max="120",
                                placeholder="30",
                                on_change=PredictionState.set_age,
                                default_value=PredictionState.age.to_string(),
                                class_name=rx.cond(ThemeState.theme == "dark",
                                    "w-full px-4 py-3 rounded-xl border border-white/10 bg-white/[0.03] text-white text-sm font-medium outline-none focus:border-cyan-500/50 focus:bg-white/[0.06] focus:shadow-[0_0_15px_rgba(34,211,238,0.15)] transition-all duration-300 placeholder-gray-600",
                                    "w-full px-4 py-3 rounded-xl border border-gray-200 bg-white text-gray-900 text-sm font-medium outline-none focus:border-cyan-400 focus:shadow-[0_0_0_3px_rgba(34,211,238,0.1)] transition-all duration-300 shadow-sm placeholder-gray-300",
                                ),
                            ),
                        ),
                        vitals_select("Gender", "users", [("Female", "0"), ("Male", "1")], PredictionState.gender, PredictionState.set_gender),
                        vitals_select("Blood Pressure", "gauge", [("Low", "0"), ("Normal", "1"), ("High", "2")], PredictionState.blood_pressure, PredictionState.set_blood_pressure),
                        vitals_select("Cholesterol", "flask-conical", [("Low", "0"), ("Normal", "1"), ("High", "2")], PredictionState.cholesterol, PredictionState.set_cholesterol),
                        class_name="flex flex-col gap-4",
                    ),
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8",
            ),

            # Predict button
            rx.el.button(
                rx.cond(
                    PredictionState.is_loading,
                    rx.el.div(
                        rx.icon("loader", class_name="h-4 w-4 animate-spin"),
                        rx.el.span("Analyzing symptoms...", class_name="font-bold text-sm"),
                        class_name="flex items-center justify-center gap-2",
                    ),
                    rx.el.div(
                        rx.icon("scan-line", class_name="h-4 w-4"),
                        rx.el.span("Predict Disease", class_name="font-bold text-sm"),
                        class_name="flex items-center justify-center gap-2",
                    ),
                ),
                on_click=PredictionState.predict,
                disabled=PredictionState.is_loading,
                class_name="w-full py-3.5 rounded-2xl font-bold text-white bg-gradient-to-r from-cyan-500 via-blue-500 to-violet-600 hover:shadow-[0_0_25px_rgba(34,211,238,0.4)] hover:-translate-y-0.5 active:translate-y-0 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:shadow-none disabled:hover:translate-y-0 cursor-pointer",
            ),
            class_name=rx.cond(ThemeState.theme == "dark",
                "relative p-8 rounded-3xl bg-white/[0.02] border border-white/[0.08] backdrop-blur-3xl shadow-[0_20px_60px_rgba(0,0,0,0.5)] overflow-hidden mb-6",
                "relative p-8 rounded-3xl bg-white border border-gray-100 shadow-[0_8px_40px_rgba(0,0,0,0.06)] overflow-hidden mb-6",
            ),
        ),

        # Results section
        rx.cond(
            PredictionState.prediction_done,
            rx.el.div(
                # Primary diagnosis card
                rx.el.div(
                    rx.el.div(class_name="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-emerald-400 to-cyan-500 rounded-t-3xl"),
                    rx.el.div(
                        rx.el.div(
                            rx.el.span("Primary Diagnosis", class_name=rx.cond(ThemeState.theme == "dark", "text-[10px] font-black uppercase tracking-widest text-gray-500 mb-1 block", "text-[10px] font-black uppercase tracking-widest text-gray-400 mb-1 block")),
                            rx.el.h1(
                                PredictionState.predicted_disease,
                                class_name="text-3xl md:text-4xl font-black bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent tracking-tight mb-3",
                            ),
                            rx.el.div(
                                rx.el.span(
                                    f"{PredictionState.confidence:.1f}% Confidence",
                                    class_name=rx.cond(ThemeState.theme == "dark", "text-sm font-bold text-white", "text-sm font-bold text-gray-900"),
                                ),
                                rx.el.span(
                                    PredictionState.risk_level.upper() + " RISK",
                                    class_name=rx.match(
                                        PredictionState.risk_level,
                                        ("high", "px-2.5 py-1 bg-rose-500/15 text-rose-400 border border-rose-500/25 rounded-full text-[10px] font-black tracking-wider"),
                                        ("medium", "px-2.5 py-1 bg-amber-500/15 text-amber-400 border border-amber-500/25 rounded-full text-[10px] font-black tracking-wider"),
                                        "px-2.5 py-1 bg-emerald-500/15 text-emerald-400 border border-emerald-500/25 rounded-full text-[10px] font-black tracking-wider",
                                    ),
                                ),
                                class_name="flex items-center gap-3",
                            ),
                            class_name="flex-1",
                        ),
                        # Top predictions mini-chart
                        rx.el.div(
                            rx.el.h3("Top Predictions", class_name=rx.cond(ThemeState.theme == "dark", "text-sm font-black text-white mb-4", "text-sm font-black text-gray-900 mb-4")),
                            rx.foreach(PredictionState.top_5, top_prediction_item),
                            class_name=rx.cond(ThemeState.theme == "dark",
                                "p-5 rounded-2xl bg-white/[0.03] border border-white/[0.07] w-full md:w-72 shrink-0",
                                "p-5 rounded-2xl bg-gray-50 border border-gray-100 w-full md:w-72 shrink-0",
                            ),
                        ),
                        class_name="flex flex-col md:flex-row gap-6",
                    ),
                    class_name=rx.cond(ThemeState.theme == "dark",
                        "relative p-7 rounded-3xl bg-white/[0.02] border border-white/[0.08] backdrop-blur-3xl shadow-[0_20px_60px_rgba(0,0,0,0.4)] overflow-hidden mb-4",
                        "relative p-7 rounded-3xl bg-white border border-gray-100 shadow-[0_8px_40px_rgba(0,0,0,0.06)] overflow-hidden mb-4",
                    ),
                ),
                # Treatment recommendations
                rx.cond(
                    (PredictionState.medicines.length() > 0) | (PredictionState.advice.length() > 0),
                    rx.el.div(
                        rx.el.div(class_name="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-violet-400 to-fuchsia-500 rounded-t-3xl"),
                        card_header("Recommended Treatment", "pill", "text-violet-400", "shadow-violet-500/20"),
                        rx.el.div(
                            rx.cond(
                                PredictionState.medicines.length() > 0,
                                rx.el.div(
                                    rx.el.h4("Medicines", class_name=rx.cond(ThemeState.theme == "dark", "text-[10px] font-black uppercase tracking-widest text-gray-500 mb-3", "text-[10px] font-black uppercase tracking-widest text-gray-400 mb-3")),
                                    rx.el.div(
                                        rx.foreach(
                                            PredictionState.medicines,
                                            lambda m: rx.el.div(
                                                rx.el.div(class_name="w-1.5 h-1.5 rounded-full bg-violet-400 shadow-[0_0_6px_rgba(167,139,250,0.6)] shrink-0 mt-1.5"),
                                                rx.el.span(m, class_name=rx.cond(ThemeState.theme == "dark", "text-sm text-gray-300 font-medium", "text-sm text-gray-700 font-medium")),
                                                class_name="flex gap-3",
                                            ),
                                        ),
                                        class_name="flex flex-col gap-2",
                                    ),
                                    class_name="flex-1",
                                ),
                            ),
                            rx.cond(
                                PredictionState.advice.length() > 0,
                                rx.el.div(
                                    rx.el.h4("Advice & Precautions", class_name=rx.cond(ThemeState.theme == "dark", "text-[10px] font-black uppercase tracking-widest text-gray-500 mb-3", "text-[10px] font-black uppercase tracking-widest text-gray-400 mb-3")),
                                    rx.el.div(
                                        rx.foreach(
                                            PredictionState.advice,
                                            lambda a: rx.el.div(
                                                rx.el.div(class_name="w-1.5 h-1.5 rounded-full bg-blue-400 shadow-[0_0_6px_rgba(96,165,250,0.6)] shrink-0 mt-1.5"),
                                                rx.el.span(a, class_name=rx.cond(ThemeState.theme == "dark", "text-sm text-gray-300 font-medium", "text-sm text-gray-700 font-medium")),
                                                class_name="flex gap-3",
                                            ),
                                        ),
                                        class_name="flex flex-col gap-2",
                                    ),
                                    class_name="flex-1",
                                ),
                            ),
                            class_name="flex flex-col md:flex-row gap-8",
                        ),
                        class_name=rx.cond(ThemeState.theme == "dark",
                            "relative p-7 rounded-3xl bg-white/[0.02] border border-white/[0.08] backdrop-blur-3xl shadow-[0_20px_60px_rgba(0,0,0,0.4)] overflow-hidden mb-4",
                            "relative p-7 rounded-3xl bg-white border border-gray-100 shadow-[0_8px_40px_rgba(0,0,0,0.06)] overflow-hidden mb-4",
                        ),
                    ),
                ),
                # Action buttons
                rx.el.div(
                    rx.el.button(
                        rx.icon("rotate-ccw", class_name="h-4 w-4"),
                        "Reset",
                        on_click=PredictionState.reset_prediction,
                        class_name=rx.cond(ThemeState.theme == "dark",
                            "flex items-center gap-2 px-5 py-2.5 rounded-xl border border-white/10 text-gray-400 hover:bg-white/5 hover:text-white transition-all text-sm font-semibold cursor-pointer",
                            "flex items-center gap-2 px-5 py-2.5 rounded-xl border border-gray-200 text-gray-500 hover:bg-gray-50 hover:text-gray-900 transition-all text-sm font-semibold cursor-pointer shadow-sm",
                        ),
                    ),
                    rx.el.button(
                        rx.icon("bookmark-plus", class_name="h-4 w-4"),
                        "Track This Condition",
                        on_click=PredictionState.track_disease,
                        class_name="flex items-center gap-2 px-5 py-2.5 rounded-xl bg-gradient-to-r from-emerald-500/20 to-teal-500/20 text-emerald-400 border border-emerald-500/30 hover:from-emerald-500/30 hover:to-teal-500/30 hover:shadow-[0_0_15px_rgba(16,185,129,0.2)] transition-all text-sm font-semibold cursor-pointer",
                    ),
                    class_name="flex items-center justify-center gap-3",
                ),
                class_name="animate-fade-in-up",
            ),
        ),
        class_name="max-w-4xl mx-auto",
    )