#!/usr/bin/env python3
"""Draw the terminal card in the README, in Catppuccin Mocha and Latte.

Edit ROWS, then run: python3 scripts/card.py
"""

from html import escape
from pathlib import Path

ROWS = [
    ("work", "Java, Spring Boot, distributed systems"),
    ("for fun", "TypeScript, React, Cloudflare Workers"),
    ("desk", "Arch Linux, KDE, Obsidian"),
    ("away", "calisthenics, hidden cafés, co-op RPGs"),
]

PALETTES = {
    "dark": {
        "base": "#1e1e2e", "border": "#313244", "text": "#cdd6f4",
        "accent": "#cba6f7", "prompt": "#a6e3a1",
        "dots": ["#f38ba8", "#fab387", "#f9e2af", "#a6e3a1", "#89b4fa", "#cba6f7"],
    },
    "light": {
        "base": "#eff1f5", "border": "#ccd0da", "text": "#4c4f69",
        "accent": "#8839ef", "prompt": "#40a02b",
        "dots": ["#d20f39", "#fe640b", "#df8e1d", "#40a02b", "#1e66f5", "#8839ef"],
    },
}

WIDTH, LEFT, COLUMN, LINE = 560, 28, 128, 28


def card(colors):
    y = 44
    body = [
        f'<text x="{LEFT}" y="{y}"><tspan class="prompt">❯</tspan> fastfetch</text>'
    ]
    y += 8
    for label, value in ROWS:
        y += LINE
        body.append(f'<text x="{LEFT}" y="{y}" class="label">{escape(label)}</text>')
        body.append(f'<text x="{COLUMN}" y="{y}">{escape(value)}</text>')
    y += LINE
    for i, color in enumerate(colors["dots"]):
        body.append(f'<circle cx="{COLUMN + 6 + i * 22}" cy="{y - 5}" r="6" fill="{color}"/>')
    y += LINE + 8
    body.append(f'<text x="{LEFT}" y="{y}" class="prompt">❯</text>')
    body.append(f'<rect x="{LEFT + 18}" y="{y - 13}" width="9" height="17" class="cursor"/>')
    height = y + 24
    summary = escape(". ".join(f"{label}: {value}" for label, value in ROWS))
    lines = "\n  ".join(body)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img">
  <title>{summary}</title>
  <style>
    text {{ font: 15px ui-monospace, "SF Mono", "Cascadia Mono", Menlo, Consolas, "Noto Sans Mono", monospace; fill: {colors["text"]}; }}
    .label {{ fill: {colors["accent"]}; }}
    .prompt {{ fill: {colors["prompt"]}; }}
    .cursor {{ fill: {colors["text"]}; animation: blink 1.2s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .cursor {{ animation: none; }} }}
  </style>
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="12" fill="{colors["base"]}" stroke="{colors["border"]}"/>
  {lines}
</svg>
"""


assets = Path(__file__).resolve().parent.parent / "assets"
for name, colors in PALETTES.items():
    (assets / f"card-{name}.svg").write_text(card(colors), encoding="utf-8")
