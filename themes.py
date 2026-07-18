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
        "description": "Pure black + cyan CRT — the classic Hacker GTK terminal aesthetic.",
        # colours pulled directly from the Hacker GTK theme screenshot
        "--bg-main":            "#000000",
        "--bg-sidebar":         "#000000",
        "--bg-card":            "#000000",
        "--border-sidebar":     "#00ccaa",
        "--border-card":        "#00ffcc",
        "--text-primary":       "#00ffcc",
        "--text-secondary":     "#008866",
        "--text-quote":         "#00ccaa",
        "--accent-primary":     "#00ffcc",
        "--accent-secondary":   "#00ccaa",
        "--accent-panic":       "#00ffcc",
        "--title-grad-start":   "#00ffcc",
        "--title-grad-end":     "#00ccaa",
        "--sidebar-header":     "#00ffcc",
        "--pomo-bg-start":      "#000000",
        "--pomo-bg-end":        "#000000",
        "--pomo-border":        "#00ffcc",
        "--pomo-accent":        "#00ffcc",
        "--quote-bar":          "#00ffcc",
        "--quote-bg":           "rgba(0,255,204,0.04)",
        # extra flags consumed by get_theme_css
        "--is-hacker":          "1",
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
    For the Hacker theme, appends extra CRT/GTK-specific overrides.
    """
    css_vars = "\n".join(
        f"        {k}: {v};" for k, v in theme_vars.items() if k.startswith("--")
    )

    # Detect hacker theme via its special flag and inject extra overrides
    hacker_css = _HACKER_EXTRA_CSS if theme_vars.get("--is-hacker") == "1" else ""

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
    {hacker_css}
    """

# ── Hacker GTK extra CSS injected only when that theme is active ──────────────
_HACKER_EXTRA_CSS = """
<style>
    /* ===== HACKER GTK — CRT TERMINAL OVERRIDES ===== */

    /* Force monospace everywhere */
    html, body, [class*="css"], p, span, div, input, textarea, select, button {{
        font-family: 'Share Tech Mono', 'Courier New', monospace !important;
        letter-spacing: 0.03em;
    }}

    /* Pure black main canvas */
    .stApp, .main, section.main, .block-container {{
        background-color: #000000 !important;
    }}

    /* Sidebar: black bg + glowing cyan right border */
    div[data-testid="stSidebar"] {{
        background-color: #000000 !important;
        border-right: 2px solid #00ffcc !important;
        box-shadow: 2px 0 12px rgba(0,255,204,0.25) !important;
    }}

    /* All text cyan */
    html, body, [class*="css"],
    div[data-testid="stSidebar"] * {{
        color: #00ffcc !important;
    }}
    .main-subtitle {{ color: #008866 !important; }}

    /* Tabs: monospace + sharp borders */
    .stTabs [data-baseweb="tab-list"] {{
        background: #000000 !important;
        border-bottom: 1px solid #00ffcc !important;
    }}
    .stTabs [data-baseweb="tab"] {{
        color: #008866 !important;
        border-radius: 0 !important;
        font-family: 'Share Tech Mono', monospace !important;
    }}
    .stTabs [aria-selected="true"] {{
        color: #00ffcc !important;
        background: rgba(0,255,204,0.06) !important;
        border-bottom: 2px solid #00ffcc !important;
        box-shadow: 0 0 8px rgba(0,255,204,0.4) !important;
        border-radius: 0 !important;
    }}

    /* Cards: sharp corners, glowing cyan border */
    .panic-card {{
        background: #000000 !important;
        border: 1px solid #00ffcc !important;
        border-radius: 0 !important;
        box-shadow: 0 0 10px rgba(0,255,204,0.3),
                    inset 0 0 4px rgba(0,255,204,0.05) !important;
    }}

    /* Quote card */
    .quote-card {{
        border-left: 4px solid #00ffcc !important;
        background: rgba(0,255,204,0.03) !important;
        border-radius: 0 !important;
    }}

    /* Input boxes: black bg, cyan border + glow */
    .stTextInput > div > div > input,
    .stChatInput textarea,
    input[type="text"], input[type="password"], textarea {{
        background-color: #000000 !important;
        color: #00ffcc !important;
        border: 1px solid #00ffcc !important;
        border-radius: 0 !important;
        box-shadow: 0 0 6px rgba(0,255,204,0.35) !important;
        caret-color: #00ffcc !important;
        font-family: 'Share Tech Mono', monospace !important;
    }}
    .stTextInput > div > div > input:focus,
    .stChatInput textarea:focus {{
        box-shadow: 0 0 14px rgba(0,255,204,0.6) !important;
        outline: none !important;
    }}

    /* Selectbox */
    .stSelectbox > div > div {{
        background: #000000 !important;
        border: 1px solid #00ffcc !important;
        border-radius: 0 !important;
        color: #00ffcc !important;
        box-shadow: 0 0 6px rgba(0,255,204,0.2) !important;
    }}

    /* Buttons: sharp, glowing on hover */
    .stButton > button {{
        border-radius: 0 !important;
        border: 1px solid #00ffcc !important;
        color: #00ffcc !important;
        background: #000000 !important;
        font-family: 'Share Tech Mono', monospace !important;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }}
    .stButton > button:hover {{
        background: #00ffcc !important;
        color: #000000 !important;
        box-shadow: 0 0 16px rgba(0,255,204,0.7) !important;
        transform: none !important;
    }}

    /* Chat bubbles */
    div[data-testid="stChatMessage"] {{
        background: #000000 !important;
        border: 1px solid #003322 !important;
        border-radius: 0 !important;
    }}
    div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {{
        border-color: #00ffcc !important;
        box-shadow: 0 0 6px rgba(0,255,204,0.15) !important;
    }}

    /* Dividers */
    hr {{
        border-color: #00ffcc !important;
        opacity: 0.3 !important;
    }}

    /* Expanders */
    details, .streamlit-expanderHeader {{
        border: 1px solid #00ffcc !important;
        border-radius: 0 !important;
        background: #000000 !important;
    }}

    /* Subtle scanline overlay on main area */
    .main::before {{
        content: "";
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background: repeating-linear-gradient(
            0deg,
            rgba(0,0,0,0.06) 0px,
            rgba(0,0,0,0.06) 1px,
            transparent 1px,
            transparent 3px
        );
        pointer-events: none;
        z-index: 9999;
    }}
</style>
"""

