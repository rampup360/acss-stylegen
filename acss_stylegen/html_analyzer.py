from bs4 import BeautifulSoup
from collections import Counter


def analyze_html(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")

    # Remove noise
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    analysis = {
        "title": soup.title.string.strip() if soup.title else "",
        "components": {},
        "classes": Counter(),
    }

    def count(selector, name):
        elements = soup.select(selector)
        if elements:
            analysis["components"][name] = len(elements)
            for el in elements:
                for cls in el.get("class", []):
                    analysis["classes"][cls] += 1

    count("form", "forms")
    count("button, .btn, [role=button]", "buttons")
    count("input, select, textarea", "inputs")
    count("table", "tables")
    count("nav", "navigation")
    count("header", "headers")
    count("footer", "footers")
    count("aside", "asides")
    count("section, article, .card, .panel", "content_blocks")

    # Keep only most common classes (signal > noise)
    analysis["classes"] = dict(analysis["classes"].most_common(30))

    return analysis
