import reflex as rx

try:
    from reflex.plugins.sitemap import SitemapPlugin
except ImportError:
    try:
        from reflex_base.plugins.sitemap import SitemapPlugin
    except ImportError:
        SitemapPlugin = None

config = rx.Config(
    app_name="health_recommender_interface",
    db_url="sqlite:///reflex.db",
    plugins=[
        rx.plugins.TailwindV3Plugin(),
        rx.plugins.RadixThemesPlugin(theme=rx.theme(appearance="dark", accent_color="cyan")),
    ],
    disable_plugins=[SitemapPlugin] if SitemapPlugin else [],
)
