from bs4 import BeautifulSoup


def detect_page_wrapper(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    candidates = []

    # High-confidence wrappers
    for el in soup.select("main, #app, #root"):
        if el.name == "main":
            candidates.append({
                "selector": "main",
                "confidence": "high"
            })
        elif el.get("id"):
            candidates.append({
                "selector": f"#{el.get('id')}",
                "confidence": "high"
            })

    # Medium-confidence wrappers
    for el in soup.select(".page, .layout, .wrapper"):
        if el.get("class"):
            selector = "." + ".".join(el.get("class"))
            candidates.append({
                "selector": selector,
                "confidence": "medium"
            })

    if candidates:
        return {
            "found": True,
            "candidates": candidates[:3]
        }

    return {
        "found": False,
        "suggested": ".page--call-center"
    }
