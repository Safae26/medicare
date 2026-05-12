import reflex as rx
from health_recommender_interface.states.contact_state import ContactState
from health_recommender_interface.states.theme_state import ThemeState


def contact_info_item(
    icon: str, label: str, value: str, href: str | None = None
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-5 w-5 text-cyan-400"),
            class_name=rx.cond(
                ThemeState.theme == "dark",
                "p-3 rounded-full bg-cyan-500/10 border border-cyan-500/20 flex items-center justify-center",
                "p-3 rounded-full bg-cyan-50 border border-cyan-200 flex items-center justify-center",
            ),
        ),
        rx.el.div(
            rx.el.p(
                label,
                class_name=rx.cond(
                    ThemeState.theme == "dark",
                    "text-xs text-gray-500 font-bold uppercase tracking-wider mb-1",
                    "text-xs text-gray-400 font-bold uppercase tracking-wider mb-1",
                ),
            ),
            rx.cond(
                href,
                rx.el.a(
                    value,
                    href=href,
                    target="_blank",
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-white font-medium hover:text-cyan-400 transition-colors",
                        "text-gray-900 font-medium hover:text-cyan-600 transition-colors",
                    ),
                ),
                rx.el.p(
                    value,
                    class_name=rx.cond(
                        ThemeState.theme == "dark",
                        "text-white font-medium",
                        "text-gray-900 font-medium",
                    ),
                ),
            ),
        ),
        class_name=rx.cond(
            ThemeState.theme == "dark",
            "flex items-center gap-4 p-4 rounded-2xl bg-white/5 border border-white/10 hover:border-cyan-500/30 transition-all",
            "flex items-center gap-4 p-4 rounded-2xl bg-white border border-gray-200 hover:border-cyan-500/30 transition-all",
        ),
    )


def contact_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(class_name="absolute top-[-10%] left-[-10%] w-[500px] h-[500px] bg-cyan-600/30 rounded-full blur-[120px] mix-blend-screen pointer-events-none"),
        rx.el.div(class_name="absolute bottom-[-10%] right-[-10%] w-[600px] h-[600px] bg-blue-600/20 rounded-full blur-[150px] mix-blend-screen pointer-events-none"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "mail", class_name="h-10 w-10 text-cyan-400 mx-auto"
                        ),
                        class_name="w-20 h-20 rounded-full bg-cyan-500/10 border border-cyan-500/20 flex items-center justify-center shrink-0 shadow-[0_0_30px_rgba(34,211,238,0.2)]",
                    ),
                    rx.el.div(
                        rx.el.h1(
                            "Contact Us",
                            class_name=rx.cond(ThemeState.theme == "dark", "text-4xl font-extrabold text-white mb-2 tracking-tight", "text-4xl font-extrabold text-gray-900 mb-2 tracking-tight"),
                        ),
                        rx.el.p(
                            "Have questions? We're here to help you navigate the platform.",
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "text-gray-400 font-medium",
                                "text-gray-500 font-medium",
                            ),
                        ),
                    ),
                    class_name="flex items-center gap-6 mb-12",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.image(
                                src="/founder.jpeg",
                                class_name="w-32 h-32 rounded-full mx-auto mb-6 object-cover border-2 border-cyan-500/50 shadow-[0_0_30px_rgba(34,211,238,0.3)]",
                            ),
                            rx.el.h2(
                                "MediCare Founder",
                                class_name=rx.cond(
                                    ThemeState.theme == "dark",
                                    "text-2xl font-extrabold text-white text-center mb-1 tracking-tight",
                                    "text-2xl font-extrabold text-gray-900 text-center mb-1 tracking-tight",
                                ),
                            ),
                            rx.el.p(
                                "Lead Developer & Health Researcher",
                                class_name="text-cyan-400 text-center text-sm font-bold mb-8 uppercase tracking-wider",
                            ),
                            rx.el.div(
                                contact_info_item(
                                    "user", "Profile", "Platform Lead"
                                ),
                                contact_info_item(
                                    "git_fork",
                                    "Source Code",
                                    "Safae26/medicare",
                                    href="https://github.com/Safae26/medicare",
                                ),
                                class_name="flex flex-col gap-4",
                            ),
                            class_name=rx.cond(
                                ThemeState.theme == "dark",
                                "p-10 rounded-[2.5rem] bg-white/[0.03] border border-white/10 backdrop-blur-3xl shadow-[0_0_50px_rgba(0,0,0,0.5)] h-fit relative z-10",
                                "p-10 rounded-[2.5rem] bg-white/95 border border-gray-200 backdrop-blur-3xl shadow-2xl h-fit relative z-10",
                            ),
                        )
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                "I'd love to hear from you!",
                                class_name=rx.cond(
                                    ThemeState.theme == "dark",
                                    "text-3xl font-black bg-gradient-to-r from-white via-cyan-100 to-indigo-200 bg-clip-text text-transparent mb-3 tracking-tighter",
                                    "text-3xl font-black text-gray-900 mb-3 tracking-tighter"
                                ),
                            ),
                            rx.el.p(
                                "Fill out the form below and I'll get back to you as soon as possible.",
                                class_name=rx.cond(ThemeState.theme == "dark", "text-gray-400 font-medium mb-10", "text-gray-500 font-medium mb-10"),
                            ),
                            rx.el.form(
                                rx.el.div(
                                    rx.el.label(
                                        "Full Name",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "block text-xs font-black text-cyan-400/70 uppercase tracking-widest mb-3 ml-1",
                                            "block text-xs font-black text-cyan-600 uppercase tracking-widest mb-3 ml-1",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.icon("user", class_name="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-gray-500 group-focus-within:text-cyan-400 transition-colors"),
                                        rx.el.input(
                                            name="name",
                                            placeholder="Your Name",
                                            class_name=rx.cond(
                                                ThemeState.theme == "dark",
                                                "w-full pl-12 pr-4 py-4 rounded-2xl bg-white/[0.03] border border-white/10 text-white font-medium focus:border-cyan-400/50 focus:ring-4 focus:ring-cyan-400/10 outline-none transition-all placeholder:text-gray-600 shadow-inner",
                                                "w-full pl-12 pr-4 py-4 rounded-2xl bg-gray-50 border border-gray-200 text-gray-900 font-medium focus:border-cyan-500/50 focus:ring-4 focus:ring-cyan-500/10 outline-none transition-all placeholder:text-gray-400 shadow-sm",
                                            ),
                                        ),
                                        class_name="relative group",
                                    ),
                                    class_name="mb-6",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Email Address",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "block text-xs font-black text-cyan-400/70 uppercase tracking-widest mb-3 ml-1",
                                            "block text-xs font-black text-cyan-600 uppercase tracking-widest mb-3 ml-1",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.icon("mail", class_name="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-gray-500 group-focus-within:text-cyan-400 transition-colors"),
                                        rx.el.input(
                                            name="email",
                                            type="email",
                                            placeholder="your@email.com",
                                            class_name=rx.cond(
                                                ThemeState.theme == "dark",
                                                "w-full pl-12 pr-4 py-4 rounded-2xl bg-white/[0.03] border border-white/10 text-white font-medium focus:border-cyan-400/50 focus:ring-4 focus:ring-cyan-400/10 outline-none transition-all placeholder:text-gray-600 shadow-inner",
                                                "w-full pl-12 pr-4 py-4 rounded-2xl bg-gray-50 border border-gray-200 text-gray-900 font-medium focus:border-cyan-500/50 focus:ring-4 focus:ring-cyan-500/10 outline-none transition-all placeholder:text-gray-400 shadow-sm",
                                            ),
                                        ),
                                        class_name="relative group",
                                    ),
                                    class_name="mb-6",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Subject",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "block text-xs font-black text-cyan-400/70 uppercase tracking-widest mb-3 ml-1",
                                            "block text-xs font-black text-cyan-600 uppercase tracking-widest mb-3 ml-1",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.select(
                                            rx.el.option(
                                                "Technical Support",
                                                value="Technical Support",
                                            ),
                                            rx.el.option(
                                                "Feature Request",
                                                value="Feature Request",
                                            ),
                                            rx.el.option(
                                                "Partnership", value="Partnership"
                                            ),
                                            rx.el.option("Other", value="Other"),
                                            name="subject",
                                            class_name=rx.cond(
                                                ThemeState.theme == "dark",
                                                "appearance-none w-full p-4 rounded-2xl border border-white/10 bg-transparent text-white font-medium focus:border-cyan-400/50 focus:ring-4 focus:ring-cyan-400/10 outline-none cursor-pointer pr-10 [&>option]:bg-[#121B2F]",
                                                "appearance-none w-full p-4 rounded-2xl border border-gray-200 bg-transparent text-gray-900 font-medium focus:border-cyan-500/50 focus:ring-4 focus:ring-cyan-500/10 outline-none cursor-pointer pr-10",
                                            ),
                                        ),
                                        rx.el.div(
                                            rx.icon(
                                                "chevron-down",
                                                class_name="h-5 w-5 text-gray-400 pointer-events-none",
                                            ),
                                            class_name="absolute right-4 top-1/2 -translate-y-1/2 flex items-center",
                                        ),
                                        class_name=rx.cond(ThemeState.theme == "dark", "relative bg-white/[0.03] rounded-2xl", "relative bg-gray-50 rounded-2xl"),
                                    ),
                                    class_name="mb-6",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Message",
                                        class_name=rx.cond(
                                            ThemeState.theme == "dark",
                                            "block text-xs font-black text-cyan-400/70 uppercase tracking-widest mb-3 ml-1",
                                            "block text-xs font-black text-cyan-600 uppercase tracking-widest mb-3 ml-1",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.icon("message-square", class_name="absolute left-4 top-6 h-5 w-5 text-gray-500 group-focus-within:text-cyan-400 transition-colors"),
                                        rx.el.textarea(
                                            name="message",
                                            placeholder="How can we help?",
                                            rows=5,
                                            class_name=rx.cond(
                                                ThemeState.theme == "dark",
                                                "w-full pl-12 pr-4 py-4 rounded-2xl bg-white/[0.03] border border-white/10 text-white font-medium focus:border-cyan-400/50 focus:ring-4 focus:ring-cyan-400/10 outline-none transition-all placeholder:text-gray-600 resize-none shadow-inner",
                                                "w-full pl-12 pr-4 py-4 rounded-2xl bg-gray-50 border border-gray-200 text-gray-900 font-medium focus:border-cyan-500/50 focus:ring-4 focus:ring-cyan-500/10 outline-none transition-all placeholder:text-gray-400 resize-none shadow-sm",
                                            ),
                                        ),
                                        class_name="relative group",
                                    ),
                                    class_name="mb-8",
                                ),
                                rx.el.button(
                                    rx.cond(
                                        ContactState.is_processing,
                                        rx.el.span(
                                            rx.icon("loader-circle", class_name="animate-spin h-6 w-6 mr-3 inline-block"),
                                            "Sending Message...",
                                            class_name="flex items-center justify-center"
                                        ),
                                        rx.el.span(
                                            "Send Message",
                                            rx.icon("send", class_name="h-5 w-5 ml-3 group-hover:translate-x-1 group-hover:-translate-y-1 transition-transform"),
                                            class_name="flex items-center justify-center"
                                        )
                                    ),
                                    type="submit",
                                    disabled=ContactState.is_processing,
                                    class_name=rx.cond(
                                        ContactState.is_processing,
                                        "w-full py-5 rounded-2xl font-black text-white text-lg bg-gray-600 cursor-not-allowed transition-all shadow-lg",
                                        "w-full py-5 rounded-2xl font-black text-white text-lg bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 hover:shadow-[0_0_30px_rgba(34,211,238,0.5)] transition-all hover:-translate-y-1 active:scale-[0.98] group relative overflow-hidden"
                                    ),
                                ),
                                on_submit=ContactState.submit_contact,
                                reset_on_submit=True,
                            ),
                        ),
                        class_name=rx.cond(
                            ThemeState.theme == "dark",
                            "p-10 rounded-[2.5rem] bg-white/[0.03] border border-white/10 backdrop-blur-3xl shadow-[0_0_50px_rgba(0,0,0,0.5)] relative z-10",
                            "p-10 rounded-[2.5rem] bg-white/95 border border-gray-200 backdrop-blur-3xl shadow-2xl relative z-10",
                        ),
                    ),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-8",
                ),
                class_name="max-w-5xl mx-auto relative z-10",
            ),
            class_name="px-6 py-20 w-full",
        ),
        class_name=rx.cond(ThemeState.theme == "dark", "relative overflow-hidden flex flex-col items-center justify-center animate-fade-in-up", "relative overflow-hidden flex flex-col items-center justify-center animate-fade-in-up bg-gray-50/50"),
    )