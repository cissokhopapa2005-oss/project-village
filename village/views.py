from django.http import HttpResponse
from django.shortcuts import render


VILLAGE_NAME = "Kédougou"
CANONICAL_SITE_URL = "https://project-village-bay.vercel.app/"


def robots(request):
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {CANONICAL_SITE_URL}sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain; charset=utf-8")


def home(request):
    return render(request, "village/home.html", {"village_name": VILLAGE_NAME})


def history(request):
    return render(request, "village/history.html", {"village_name": VILLAGE_NAME})


def places(request):
    return render(request, "village/places.html", {"village_name": VILLAGE_NAME})


def activities(request):
    return render(request, "village/activities.html", {"village_name": VILLAGE_NAME})


def gallery(request):
    return render(request, "village/gallery.html", {"village_name": VILLAGE_NAME})


def planner(request):
    return render(request, "village/planner.html", {"village_name": VILLAGE_NAME})


def faq(request):
    return render(request, "village/faq.html", {"village_name": VILLAGE_NAME})


def contact(request):
    return render(request, "village/contact.html", {"village_name": VILLAGE_NAME})
