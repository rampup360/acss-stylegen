def get_design_mode(mode: str) -> dict:
    modes = {
        "call-center": {
            "description": "High-contrast, task-focused interface optimized for speed, clarity, and long sessions.",
            "priorities": [
                "high contrast between surfaces",
                "clear visual hierarchy",
                "strong focus and hover states",
                "readable typography for long sessions",
                "dense but breathable spacing"
            ],
            "interaction_emphasis": [
                "buttons",
                "forms",
                "tables",
                "status indicators"
            ],
            "tone": "functional, calm, efficient"
        },

        "admin": {
            "description": "Control-oriented interface for configuration and management.",
            "priorities": [
                "clear grouping of controls",
                "predictable spacing",
                "low visual noise",
                "clear disabled and error states"
            ],
            "interaction_emphasis": [
                "forms",
                "toggles",
                "tables"
            ],
            "tone": "neutral, structured"
        },

        "dashboard": {
            "description": "Information-dense overview interface emphasizing scannability.",
            "priorities": [
                "card-based grouping",
                "consistent spacing",
                "visual separation of data blocks",
                "subtle emphasis for key metrics"
            ],
            "interaction_emphasis": [
                "cards",
                "tables",
                "charts (if present)"
            ],
            "tone": "informative, composed"
        },

        "internal-tool": {
            "description": "Neutral internal interface with minimal stylistic assumptions.",
            "priorities": [
                "consistency",
                "clarity",
                "minimal overrides",
                "ACSS defaults where possible"
            ],
            "interaction_emphasis": [],
            "tone": "neutral"
        }
    }

    return modes.get(mode, modes["internal-tool"])
