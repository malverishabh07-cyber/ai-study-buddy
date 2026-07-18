"""
themes.py - UI Theme Definitions for AI Study Buddy
Each theme returns a dict of CSS variables injected into the app.
Themes are designed to be clean and non-distracting for studying.
"""

THEMES = {
    "🌙 Midnight Slate": {
        "label": "Midnight Slate",
        "description": "Deep indigo & cyan — focused and modern.",
        # Page & sidebar
        "--bg-main":            "#0f172a",
        "--bg-sidebar":         "#0f172a",
        "--bg-card":            "rgba(99,102,241,0.07)",
        "--border-sidebar":     "#1e293b",
        "--border-card":        "rgba(99,102,241,0.2)",
        # Text
        "--text-primary":       "#f1f5f9",
        "--text-secondary":     "#94a3b8",
        "--text-quote":         "#cbd5e1",
        # Accent
        "--accent-primary":     "#6366f1",
        "--accent-secondary":   "#06b6d4",
        "--accent-panic":       "#818cf8",
        # Title gradient
        "--title-grad-start":   "#6366f1",
        "--title-grad-end":     "#06b6d4",
        # Sidebar header colour
        "--sidebar-header":     "#818cf8",
        # Pomodoro timer colours
        "--pomo-bg-start":      "#1e293b",
        "--pomo-bg-end":        "#0f172a",
        "--pomo-border":        "#334155",
        "--pomo-accent":        "#818cf8",
        # Quote bar
        "--quote-bar":          "#06b6d4",
        "--quote-bg":           "rgba(6,182,212,0.05)",
    },

    "💻 Hacker / Terminal": {
        "label": "Hacker / Terminal",
        "description": "Classic black with neon green — zero distraction.",
        "--bg-main":            "#0a0a0a",
        "--bg-sidebar":         "#0d0d0d",
        "--bg-card":            "rgba(0,255,65,0.04)",
        "--border-sidebar":     "#1a1a1a",
        "--border-card":        "rgba(0,255,65,0.15)",
        "--text-primary":       "#d4f7d4",
        "--text-secondary":     "#5a8a5a",
        "--text-quote":         "#7dbf7d",
        "--accent-primary":     "#00ff41",
        "--accent-secondary":   "#00cc33",
        "--accent-panic":       "#00ff41",
        "--title-grad-start":   "#00ff41",
        "--title-grad-end":     "#00cc33",
        "--sidebar-header":     "#00ff41",
        "--pomo-bg-start":      "#111111",
        "--pomo-bg-end":        "#0a0a0a",
        "--pomo-border":        "#1e3a1e",
        "--pomo-accent":        "#00ff41",
        "--quote-bar":          "#00cc33",
        "--quote-bg":           "rgba(0,204,51,0.04)",
    },

    "🧊 Nord / Arctic Frost": {
        "label": "Nord / Arctic Frost",
        "description": "Icy blues & soft grays — calm and easy on the eyes.",
        "--bg-main":            "#2e3440",
        "--bg-sidebar":         "#242933",
        "--bg-card":            "rgba(136,192,208,0.06)",
        "--border-sidebar":     "#3b4252",
        "--border-card":        "rgba(136,192,208,0.18)",
        "--text-primary":       "#eceff4",
        "--text-secondary":     "#9199a7",
        "--text-quote":         "#d8dee9",
        "--accent-primary":     "#88c0d0",
        "--accent-secondary":   "#81a1c1",
        "--accent-panic":       "#88c0d0",
        "--title-grad-start":   "#88c0d0",
        "--title-grad-end":     "#5e81ac",
        "--sidebar-header":     "#88c0d0",
        "--pomo-bg-start":      "#3b4252",
        "--pomo-bg-end":        "#2e3440",
        "--pomo-border":        "#434c5e",
        "--pomo-accent":        "#88c0d0",
        "--quote-bar":          "#81a1c1",
        "--quote-bg":           "rgba(129,161,193,0.06)",
    },

    "⚡ Cyberpunk / Night Owl": {
        "label": "Cyberpunk / Night Owl",
        "description": "Synthwave dark with neon accents — for night-mode warriors.",
        "--bg-main":            "#0d0d1a",
        "--bg-sidebar":         "#0a0a14",
        "--bg-card":            "rgba(0,255,255,0.04)",
        "--border-sidebar":     "#1a1a2e",
        "--border-card":        "rgba(255,0,255,0.15)",
        "--text-primary":       "#e0e0ff",
        "--text-secondary":     "#7070a0",
        "--text-quote":         "#b0b0d0",
        "--accent-primary":     "#ff00ff",
        "--accent-secondary":   "#00ffff",
        "--accent-panic":       "#00ffff",
        "--title-grad-start":   "#ff00ff",
        "--title-grad-end":     "#00ffff",
        "--sidebar-header":     "#ff00ff",
        "--pomo-bg-start":      "#16162a",
        "--pomo-bg-end":        "#0d0d1a",
        "--pomo-border":        "#2a1a3e",
        "--pomo-accent":        "#00ffff",
        "--quote-bar":          "#00ffff",
        "--quote-bg":           "rgba(0,255,255,0.04)",
    },
}

def get_theme_css(theme_vars: dict) -> str:
    """
    Converts a theme dict into a full CSS string using CSS custom properties.
    Injects both the :root variables and the themed selectors.
    """
    css_vars = "\n".join(
        f"        {k}: {v};" for k, v in theme_vars.items() if k.startswith("--")
    )

    return f"""
    <style>
        /* Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=Share+Tech+Mono&display=swap');

        :root {{
{css_vars}
        }}

        /* Base background */
        .stApp {{
            background-color: var(--bg-main) !important;
        }}

        /* Global fonts */
        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            color: var(--text-primary);
        }}

        /* Sidebar */
        div[data-testid="stSidebar"] {{
            background-color: var(--bg-sidebar) !important;
            border-right: 1px solid var(--border-sidebar) !important;
        }}
        div[data-testid="stSidebar"] * {{
            color: var(--text-primary) !important;
        }}

        /* Main page title */
        .main-title {{
            font-family: 'Outfit', sans-serif;
            font-size: 2.8rem;
            font-weight: 700;
            background: linear-gradient(135deg, var(--title-grad-start) 0%, var(--title-grad-end) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.1rem;
            margin-top: -1rem;
        }}

        .main-subtitle {{
            color: var(--text-secondary);
            font-size: 1.1rem;
            margin-bottom: 2rem;
            font-weight: 400;
        }}

        /* Panic / challenge card */
        .panic-card {{
            background: var(--bg-card);
            border: 1px solid var(--border-card);
            padding: 25px;
            border-radius: 16px;
            margin-top: 15px;
            margin-bottom: 15px;
            box-shadow: 0 10px 15px -3px rgba(0,0,0,0.2);
        }}

        .panic-title {{
            color: var(--accent-panic);
            font-size: 1.4rem;
            font-weight: 700;
            margin-bottom: 10px;
        }}

        .panic-description {{
            color: var(--text-primary);
            font-size: 1.05rem;
            line-height: 1.6;
            margin-bottom: 20px;
        }}

        /* Quote card */
        .quote-card {{
            border-left: 4px solid var(--quote-bar);
            background: var(--quote-bg);
            padding: 15px;
            border-radius: 0 12px 12px 0;
            font-style: italic;
            color: var(--text-quote);
            margin-top: 15px;
        }}

        /* Streamlit text inputs & selects */
        .stTextInput > div > div > input,
        .stSelectbox > div > div {{
            background-color: var(--bg-sidebar) !important;
            color: var(--text-primary) !important;
            border-color: var(--border-sidebar) !important;
        }}

        /* Chat message bubbles — assistant */
        div[data-testid="stChatMessage"]:has(svg[data-testid="stChatMessageAvatarAssistant"]) {{
            background: var(--bg-card) !important;
            border-radius: 12px;
        }}

        /* Buttons */
        .stButton > button {{
            border-radius: 8px;
            border: 1px solid var(--accent-primary) !important;
            color: var(--accent-primary) !important;
            background: transparent !important;
            transition: all 0.2s ease-in-out;
            font-weight: 600;
        }}
        .stButton > button:hover {{
            background: var(--accent-primary) !important;
            color: var(--bg-main) !important;
            transform: translateY(-1px);
            box-shadow: 0 0 10px var(--accent-primary);
        }}

        /* Primary buttons */
        .stButton > button[kind="primary"] {{
            background: var(--accent-primary) !important;
            color: var(--bg-main) !important;
        }}

        /* Tabs */
        .stTabs [data-baseweb="tab"] {{
            color: var(--text-secondary) !important;
        }}
        .stTabs [aria-selected="true"] {{
            color: var(--accent-primary) !important;
            border-bottom-color: var(--accent-primary) !important;
        }}
    </style>
    """
