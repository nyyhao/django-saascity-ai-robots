import unittest
from django_saascity_ai_robots import render_robots_txt, render_llms_txt


class TestDjangoSaaSCityAiRobots(unittest.TestCase):
    def test_robots_allow_ai(self):
        out = render_robots_txt("https://example.com/sitemap.xml", allow_ai=True)
        self.assertIn("User-agent: GPTBot", out)
        self.assertIn("User-agent: ClaudeBot", out)
        self.assertIn("Sitemap: https://example.com/sitemap.xml", out)

    def test_robots_block_ai(self):
        out = render_robots_txt("https://example.com/sitemap.xml", allow_ai=False)
        self.assertIn("User-agent: PerplexityBot\nDisallow: /", out)

    def test_llms_txt(self):
        out = render_llms_txt("Acme", "Fast billing", "https://acme.example", [("Docs", "/docs")])
        self.assertIn("# Acme", out)
        self.assertIn("- [Docs](https://acme.example/docs)", out)


if __name__ == "__main__":
    unittest.main()
