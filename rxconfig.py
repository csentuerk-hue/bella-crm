import reflex as rx
from reflex.plugins.sitemap import SitemapPlugin

config = rx.Config(
    app_name="bella_crm_reference",
    disable_plugins=[SitemapPlugin],
)
