import argparse
import sys

from acss_stylegen.css_guard import validate_css
from acss_stylegen.html_loader import load_from_url, load_from_file
from acss_stylegen.html_analyzer import analyze_html
from acss_stylegen.wrapper_detector import detect_page_wrapper
from acss_stylegen.rag_engine import generate_stylesheet
from acss_stylegen.design_modes import get_design_mode
from acss_stylegen import __version__


def main():
    parser = argparse.ArgumentParser(
        description="ACSS Page Stylesheet Generator"
    )

    parser.add_argument("--url", help="Public page URL")
    parser.add_argument("--file", help="Local HTML file")
    parser.add_argument("--scope", help="Force wrapper selector")
    parser.add_argument(
        "--mode",
        default="call-center",
        help="Design intent / design mode",
    )
    parser.add_argument("--output", help="Output CSS file")

    parser.add_argument(
        "--version",
        action="version",
        version=f"acss-stylegen {__version__}",
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Print debug information (HTML analysis, retrieval scores, prompts).",
    )

    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail if ACSS documentation coverage is insufficient.",
    )

    args = parser.parse_args()
    design_mode = get_design_mode(args.mode)

    if not args.url and not args.file:
        raise SystemExit("Provide --url or --file")

    # Load HTML
    html = load_from_url(args.url) if args.url else load_from_file(args.file)

    # Analyze HTML
    analysis = analyze_html(html)
    wrapper = detect_page_wrapper(html)

    scope_instruction = args.scope or (
        wrapper["candidates"][0]["selector"]
        if wrapper.get("found")
        else ".page--call-center"
    )

    question = f"""
Analyze this HTML and create a scoped ACSS-based stylesheet.

Design mode: {args.mode}
Design intent:
- Description: {design_mode['description']}
- Tone: {design_mode['tone']}
- Priorities:
{chr(10).join(f"  - {p}" for p in design_mode['priorities'])}
- Interaction emphasis:
{chr(10).join(f"  - {i}" for i in design_mode['interaction_emphasis'])}

Detected components:
{analysis['components']}

Detected classes:
{analysis['classes']}

Page scope:
All CSS must be scoped under: {scope_instruction}

Hard rules:
- Do NOT style elements not present in the HTML
- Do NOT invent components
- Do NOT invent ACSS variables or utilities
- Use ACSS variables and conventions ONLY when supported by documentation
- Ask clarifying questions if required assumptions are needed

Output format:
1) Explicit assumptions (if any)
2) Scoped stylesheet (CSS)
3) Sources used
"""

    try:
        css = generate_stylesheet(
            question,
            debug=args.debug,
            strict=args.strict,
        )
    except RuntimeError as e:
        print(f"Error: {e}")
        sys.exit(1)
				
		# 🔒 ACSS safety check
		try:
				validate_css(css)
		except ValueError as e:
				print(f"CSS Guard Error: {e}")
				sys.exit(1)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(css)
        print(f"Stylesheet written to {args.output}")
    else:
        print(css)


if __name__ == "__main__":
    main()
