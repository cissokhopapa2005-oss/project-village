from types import SimpleNamespace

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


CANONICAL_DOMAIN = "project-village-bay.vercel.app"


class PublicPagesSitemap(Sitemap):
    def items(self):
        return (
            "home",
            "history",
            "places",
            "activities",
            "gallery",
            "planner",
            "faq",
            "contact",
        )

    def location(self, item):
        return reverse(item)

    def get_urls(self, page=1, site=None, protocol=None):
        if settings.IS_PRODUCTION:
            site = SimpleNamespace(domain=CANONICAL_DOMAIN)
            protocol = "https"
        return super().get_urls(page=page, site=site, protocol=protocol)
