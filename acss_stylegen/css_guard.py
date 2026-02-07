import re

# ACSS base classes and elements that must NEVER be styled directly
FORBIDDEN_PATTERNS = [
    r'(^|\s)\.btn\s*\{',
    r'(^|\s)\.form\s*\{',
    r'(^|\s)form\s*\{',
    r'(^|\s)input\s*\{',
    r'(^|\s)select\s*\{',
    r'(^|\s)textarea\s*\{',
]


def validate_css(css: str) -> None:
    """
    Raise an error if generated CSS attempts to override ACSS base classes
    or global elements.
    """
    violations = []

    for pattern in FORBIDDEN_PATTERNS:
        if re.search(pattern, css, re.MULTILINE):
            violations.append(pattern)

    if violations:
        raise ValueError(
            "ACSS base-class override detected. "
            "Generated CSS is invalid.\n"
            f"Matched patterns: {violations}"
        )
