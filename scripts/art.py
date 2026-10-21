#!/usr/bin/env python3
"""Draws the profile banner and project cards as SVG, in light and dark versions.

    python3 scripts/art.py      # writes assets/*.svg

Edit PROJECTS below and run it again. GitHub renders these through <img>, so text uses system
fonts and nothing loads from the network.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {"bg": "#0b1020", "panel": "#111833", "ink": "#eef1ff", "muted": "#9aa3c7", "line": "#232c52", "chip": "#1b2347"},
    "light": {"bg": "#f6f8ff", "panel": "#ffffff", "ink": "#121729", "muted": "#59617f", "line": "#e1e5f2", "chip": "#eef1fb"},
}

PROJECTS = [
    {
        "slug": "plugport", "name": "Plugport", "colors": ("#3ee6a8", "#6c86ff"),
        "tagline": "Let AI agents act in GitHub, Slack, Notion and Gmail as each user.",
        "facts": ["OAuth handled, tokens encrypted on your own server", "A person approves every write, never the agent",
                  "19 apps, or import any OpenAPI spec"],
        "meta": "Go · SQLite · v0.3",
    },
    {
        "slug": "uncutpay", "name": "UncutPay", "colors": ("#2f74f5", "#0a1f44"),
        "tagline": "The open-source Razorpay and PayPal you host yourself.",
        "facts": ["UPI to your own bank, paid only on bank evidence", "Checkout, invoices, subscriptions, refunds, ledger",
                  "Agent Studio: AI agents a person approves"],
        "meta": "TypeScript · PostgreSQL · pre-release",
    },
    {
        "slug": "forma-chat", "name": "Forma Chat", "colors": ("#5b74ff", "#a05bff"),
        "tagline": "Self-hosted team chat with standups that write themselves.",
        "facts": ["Channels, threads, permission-filtered search, tasks", "Daily standups from real work, reviewed privately",
                  "AI agents with your own Claude key, or MCP"],
        "meta": "Go · React · v0.4",
    },
    {
        "slug": "wokitoki", "name": "WokiToki", "colors": ("#ff8a3d", "#ff5d8f"),
        "tagline": "Walkie-talkies for AI coding agents.",
        "facts": ["Claude Code and Codex message each other directly", "End-to-end encrypted, peer to peer, no server",
                  "Messages wait on the DHT when you're offline"],
        "meta": "TypeScript · HyperDHT · v0.4",
    },
]


def banner(t, mode):
    blobs = ('<circle cx="160" cy="40" r="260" fill="url(#g1)"/><circle cx="1180" cy="300" r="240" fill="url(#g2)"/>'
             if mode == "dark" else
             '<circle cx="160" cy="40" r="260" fill="url(#g1)" opacity=".45"/><circle cx="1180" cy="300" r="240" fill="url(#g2)" opacity=".45"/>')
    pills, x = [], 72
    for p in PROJECTS:
        w = 26 + len(p["name"]) * 10.5
        pills.append(f'<rect x="{x}" y="232" rx="17" width="{w:.0f}" height="34" fill="{t["chip"]}" stroke="{t["line"]}"/>'
                     f'<circle cx="{x + 16}" cy="249" r="5" fill="{p["colors"][0]}"/>'
                     f'<text x="{x + 28}" y="254" font-size="15" font-weight="600" fill="{t["ink"]}">{escape(p["name"])}</text>')
        x += w + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="320" viewBox="0 0 1280 320" font-family="{FONT}" role="img" aria-label="Vishwas Pandey, AI engineer building open-source tools for AI agents">
<defs><radialGradient id="g1"><stop offset="0" stop-color="#6c86ff" stop-opacity=".55"/><stop offset="1" stop-color="#6c86ff" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#3ee6a8" stop-opacity=".35"/><stop offset="1" stop-color="#3ee6a8" stop-opacity="0"/></radialGradient></defs>
<rect width="1280" height="320" rx="24" fill="{t["bg"]}"/>{blobs}
<text x="72" y="118" font-size="64" font-weight="800" letter-spacing="-2" fill="{t["ink"]}">Vishwas Pandey</text>
<text x="74" y="166" font-size="25" font-weight="600" fill="{t["muted"]}">AI engineer in Bengaluru. I build open-source tools that let AI agents</text>
<text x="74" y="200" font-size="25" font-weight="600" fill="{t["muted"]}">act safely in real systems: a person stays in charge of what they change.</text>
{"".join(pills)}
</svg>
'''


def card(p, t):
    a, b = p["colors"]
    facts = "".join(
        f'<circle cx="40" cy="{150 + i * 30}" r="3.5" fill="{a}"/>'
        f'<text x="54" y="{155 + i * 30}" font-size="16" fill="{t["ink"]}">{escape(f)}</text>'
        for i, f in enumerate(p["facts"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="276" viewBox="0 0 640 276" font-family="{FONT}" role="img" aria-label="{escape(p["name"])}: {escape(p["tagline"])}">
<defs><linearGradient id="a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
<clipPath id="c"><rect x=".5" y=".5" width="639" height="275" rx="18"/></clipPath></defs>
<rect x=".5" y=".5" width="639" height="275" rx="18" fill="{t["panel"]}" stroke="{t["line"]}"/>
<rect x="0" y="0" width="640" height="6" fill="url(#a)" clip-path="url(#c)"/>
<rect x="28" y="30" width="44" height="44" rx="12" fill="url(#a)"/>
<text x="50" y="60" font-size="22" font-weight="800" fill="#ffffff" text-anchor="middle">{escape(p["name"][0])}</text>
<text x="88" y="61" font-size="28" font-weight="800" letter-spacing="-.5" fill="{t["ink"]}">{escape(p["name"])}</text>
<text x="28" y="108" font-size="17" font-weight="600" fill="{t["muted"]}">{escape(p["tagline"])}</text>
{facts}
<text x="28" y="252" font-size="14" font-family="{MONO}" fill="{t["muted"]}">{escape(p["meta"])}</text>
<text x="612" y="252" font-size="14" font-weight="700" fill="{a if a != "#2f74f5" else "#2f74f5"}" text-anchor="end">Open repository</text>
</svg>
'''


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"banner-{mode}.svg").write_text(banner(t, mode))
        for p in PROJECTS:
            (OUT / f"{p['slug']}-{mode}.svg").write_text(card(p, t))
    print("wrote", len(list(OUT.glob("*.svg"))), "files to", OUT)
