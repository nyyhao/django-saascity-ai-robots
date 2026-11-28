"""Drop-in Django views for /robots.txt and /llms.txt."""
from . import render_robots_txt, render_llms_txt


def robots_txt_view(request, sitemap_url: str = "", allow_ai: bool = True):
    from django.http import HttpResponse
    sitemap = sitemap_url or request.build_absolute_uri("/sitemap.xml")
    return HttpResponse(render_robots_txt(sitemap, allow_ai=allow_ai), content_type="text/plain; charset=utf-8")


def llms_txt_view(request, site_name: str = "SaaS App", summary: str = "", docs_links=()):
    from django.http import HttpResponse
    base_url = request.build_absolute_uri("/").rstrip("/")
    return HttpResponse(render_llms_txt(site_name, summary, base_url, docs_links=docs_links), content_type="text/markdown; charset=utf-8")
