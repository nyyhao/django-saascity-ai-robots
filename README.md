# django-saascity-ai-robots

Lightweight, zero-dependency Django helpers and drop-in views for serving AI-crawler-aware `robots.txt` (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `OAI-SearchBot`, `Google-Extended`) and `/llms.txt` manifests before your SaaS launch.

Maintained by **[SaaSCity](https://saascity.io)** — the interactive SaaS launch directory and technical SEO toolkit.

## Quick Start

```python
# urls.py
from django.urls import path
from django_saascity_ai_robots.views import robots_txt_view, llms_txt_view

urlpatterns = [
    path("robots.txt", robots_txt_view, {"allow_ai": True}),
    path("llms.txt", llms_txt_view, {"site_name": "My SaaS", "summary": "Short product summary."}),
]
```

## Related Free Launch Tools

- [SaaSCity Launch Directory](https://saascity.io)
- [Free AI-Crawler Robots.txt Generator](https://saascity.io/free-tools/robots-txt-generator)
- [Free Domain Rating v4 Checker](https://saascity.io/free-tools/domain-rating-checker)
- [SaaSCity Keyless MCP Server](https://saascity.io/mcp)

## License

MIT
