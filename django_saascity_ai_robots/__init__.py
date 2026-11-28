"""Django helpers for AI-crawler robots.txt and llms.txt launch readiness.

Built by SaaSCity (https://saascity.io).
"""
__version__ = "1.0.0"

AI_CRAWLERS = (
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "anthropic-ai",
    "PerplexityBot",
    "Google-Extended",
    "Applebot-Extended",
)


def render_robots_txt(sitemap_url: str, allow_ai: bool = True, disallow_paths=("/admin/", "/api/internal/")) -> str:
    """Render a standards-compliant robots.txt with explicit AI-crawler rules."""
    lines = ["User-agent: *", "Allow: /"]
    for p in disallow_paths:
        lines.append(f"Disallow: {p}")
    lines.append("")
    directive = "Allow: /" if allow_ai else "Disallow: /"
    for bot in AI_CRAWLERS:
        lines.append(f"User-agent: {bot}")
        lines.append(directive)
        lines.append("")
    if sitemap_url:
        lines.append(f"Sitemap: {sitemap_url}")
    return "\n".join(lines).strip() + "\n"


def render_llms_txt(site_name: str, summary: str, base_url: str, docs_links=()) -> str:
    """Render an llms.txt manifest for LLM discovery."""
    base = base_url.rstrip("/")
    lines = [f"# {site_name}", "", f"> {summary}", "", "## Key Pages", f"- [Homepage]({base})"]
    for label, path in docs_links:
        url = path if path.startswith("http") else f"{base}/{path.lstrip('/')}"
        lines.append(f"- [{label}]({url})")
    return "\n".join(lines).strip() + "\n"
