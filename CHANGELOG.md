# Changelog

All notable changes to this project are documented in this file.

This project follows **semantic versioning** for internal tooling:

* MAJOR: breaking behavioral changes
* MINOR: new features or behavior refinements
* PATCH: bug fixes only

---

## [0.2.0] – Initial Stable Internal Release

### Added

* ACSS-aware RAG engine backed by Qdrant
* HTML analysis to detect real, in-page components only
* Design mode support (e.g. call-center interfaces)
* Scoped stylesheet generation using a page wrapper
* Strict guardrails to prevent:

  * ACSS variable hallucination
  * ACSS base-class overrides
  * Markup-only utility simulation
  * Invented components or selectors
* `--version` CLI flag

### Behavior Guarantees

* Never overrides ACSS base classes (e.g. `.btn`, `.form`)
* Never invents ACSS utilities, variables, or recipes
* Never styles components not detected in the HTML
* Uses raw CSS only when ACSS coverage is not documented
* Asks for clarification instead of guessing when confidence is low

### Notes

* This release is intended for **internal use**
* Prompt behavior is considered stable
* Output is intentionally conservative and review-safe

---

## [Unreleased]

* Strict mode (fail instead of fallback when ACSS coverage is insufficient)
* Optional explanation output ("why raw CSS was used here")
* HTML detection report before stylesheet generation
