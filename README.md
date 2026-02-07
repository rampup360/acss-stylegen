# acss-stylegen

Internal CLI tool for generating **ACSS-compliant, page-scoped stylesheets** from real HTML.

This tool analyzes an HTML page and generates conservative CSS that:

* Respects Automatic.css (ACSS) philosophy
* Never overrides ACSS base classes
* Never invents ACSS utilities or variables
* Never styles components that do not exist in the HTML

The goal is **correctness and predictability**, not creative styling.

---

## What This Tool Is

* A **RAG-based assistant** trained on ACSS documentation
* A **safe CSS generator** for page-specific enhancements
* A guardrail-heavy tool designed for **reviewable output**

---

## What This Tool Is NOT

* It does NOT redesign layouts
* It does NOT reimplement ACSS systems
* It does NOT invent components
* It does NOT modify markup
* It does NOT apply global styles

---

## Installation (Internal)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

---

## Usage

### Generate a stylesheet from a local HTML file

```bash
acss-stylegen --file ./html/page.html --mode call-center
```

### Generate from a URL (public pages only)

```bash
acss-stylegen --url https://example.com --mode call-center
```

### Check version

```bash
acss-stylegen --version
```

---

## Design Modes

Design modes influence **tone and emphasis**, not structure.

Examples:

* `call-center`: high contrast, dense spacing, strong focus states
* (future) `dashboard`
* (future) `marketing`

Modes do **not** override ACSS rules.

---

## Guarantees

This tool guarantees:

* No direct styling of ACSS base classes (e.g. `.btn`, `.form`)
* No invented ACSS variables or utilities
* No simulated markup-only features (e.g. `.form--dark`)
* No invented selectors or components
* All CSS is scoped to a single page wrapper

If a change would violate these rules, the tool will:

* Ask for clarification, or
* Refuse to proceed

---

## Intended Workflow

1. Apply ACSS classes and structure in markup
2. Run `acss-stylegen` for page-specific refinements
3. Review generated CSS
4. Commit alongside the page or component

---

## Versioning

* Versioning follows semantic versioning for internal tools
* Prompt behavior is considered part of the public API
* Breaking behavior changes will increment the major version

---

## Status

* Current version: **0.2.0**
* Internal use only
* Prompt behavior locked
