"""Draw the profile banner, once per GitHub theme.

    python tools/hero.py

Writes assets/hero-dark.svg and assets/hero-light.svg. Both carry their own
fonts (Space Grotesk and JetBrains Mono, the portfolio's two faces, both OFL)
as data URIs, because an SVG shown through an <img> cannot fetch anything.

The right half is a small service graph with requests moving along it: two
clients into a Spring Boot service, and out to Kafka, Postgres and Redis.
Motion is SMIL, which works inside an <img>; under reduced motion the moving
parts are hidden and the graph stands still.
"""

from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "tools" / "fonts"

W, H = 1280, 500

THEMES = {
    "dark": dict(
        bg="#050510", grid="rgba(34,211,238,0.055)", border="rgba(34,211,238,0.16)",
        glow_a="#34d399", glow_a_op=0.16, glow_b="#22d3ee", glow_b_op=0.08,
        ink="#e6edf7", muted="#8b97ad", faint="#6b7890",
        cyan="#22d3ee", emerald="#34d399", violet="#a78bfa",
        node="#0a1122", node_line="rgba(34,211,238,0.30)", node_ink="#d6e2f0",
        edge="rgba(34,211,238,0.36)", pill="rgba(52,211,153,0.08)",
        pill_line="rgba(52,211,153,0.35)",
    ),
    "light": dict(
        bg="#f6f8fb", grid="rgba(15,23,42,0.05)", border="rgba(15,23,42,0.10)",
        glow_a="#10b981", glow_a_op=0.14, glow_b="#06b6d4", glow_b_op=0.08,
        ink="#0b1220", muted="#475569", faint="#64748b",
        cyan="#0e7490", emerald="#047857", violet="#6d28d9",
        node="#ffffff", node_line="rgba(14,116,144,0.32)", node_ink="#0f172a",
        edge="rgba(14,116,144,0.40)", pill="rgba(4,120,87,0.07)",
        pill_line="rgba(4,120,87,0.35)",
    ),
}

# The graph. Centres, labels, a caption under each, and the colour of its dot.
NODES = {
    "app": (845, 164, "flutter app", "ios · android", "emerald"),
    "web": (845, 396, "next.js", "saas · web", "emerald"),
    "hub": (995, 280, "spring boot", "java 21", "cyan"),
    "kafka": (1165, 164, "kafka", "events", "violet"),
    "pg": (1165, 280, "postgres", "source of truth", "cyan"),
    "redis": (1165, 396, "redis", "queues · cache", "violet"),
}

# Edges run centre to centre, under the nodes, so a request seems to leave
# one node and enter the next. (path, packet colour, duration s, delay s)
EDGES = [
    ("M845,164 Q925,164 995,280", "emerald", 2.6, 0.0),
    ("M845,396 Q925,396 995,280", "emerald", 3.1, 1.2),
    ("M995,280 Q1075,164 1165,164", "violet", 2.8, 0.7),
    ("M995,280 L1165,280", "cyan", 2.2, 1.6),
    ("M995,280 Q1075,396 1165,396", "violet", 3.3, 0.3),
    ("M1165,164 L1165,280", "cyan", 2.4, 2.1),
]

MONO_ADVANCE = 0.6  # JetBrains Mono is 600 units to the em


def font_face(family: str, file: str) -> str:
    data = base64.b64encode((FONTS / file).read_bytes()).decode()
    return (
        f"@font-face{{font-family:'{family}';font-weight:100 900;"
        f"src:url(data:font/woff2;base64,{data}) format('woff2');}}"
    )


def mono_width(text: str, size: float, spacing: float = 0) -> float:
    return len(text) * (size * MONO_ADVANCE + spacing)


def node(key: str, t: dict) -> str:
    cx, cy, label, caption, dot = NODES[key]
    size = 14
    w = mono_width(label, size) + 52
    h = 40
    x, y = cx - w / 2, cy - h / 2
    hub = key == "hub"
    ring = (
        f'<rect class="ring" x="{x - 6:.1f}" y="{y - 6:.1f}" width="{w + 12:.1f}" '
        f'height="{h + 12:.1f}" rx="15" fill="none" stroke="{t["cyan"]}" '
        f'stroke-width="1.5"/>'
        if hub else ""
    )
    return f"""
  <g>
    {ring}
    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="10"
          fill="{t['node']}" stroke="{t['node_line']}" stroke-width="1.2"/>
    <circle cx="{x + 20:.1f}" cy="{cy}" r="4.5" fill="{t[dot]}"/>
    <text x="{x + 34:.1f}" y="{cy + 5}" class="mono" font-size="{size}"
          font-weight="500" fill="{t['node_ink']}">{label}</text>
    <text x="{cx}" y="{cy + 40}" class="mono" font-size="11.5" text-anchor="middle"
          letter-spacing="0.6" fill="{t['faint']}">{caption}</text>
  </g>"""


def svg(theme: str) -> str:
    t = THEMES[theme]

    edges = "\n".join(
        f'  <path id="e{i}" d="{d}" fill="none" stroke="{t["edge"]}" '
        f'stroke-width="1.4" stroke-dasharray="3 6"/>'
        for i, (d, *_rest) in enumerate(EDGES)
    )
    packets = "\n".join(
        f"""    <circle r="4" fill="{t[colour]}" filter="url(#soft)" opacity="0">
      <animateMotion dur="{dur}s" begin="{delay}s" repeatCount="indefinite" rotate="auto">
        <mpath href="#e{i}"/>
      </animateMotion>
      <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1"
               dur="{dur}s" begin="{delay}s" repeatCount="indefinite"/>
    </circle>"""
        for i, (_d, colour, dur, delay) in enumerate(EDGES)
    )
    nodes = "".join(node(k, t) for k in NODES)

    # The status pill, top right, sized to its words.
    status = "ALL SYSTEMS OPERATIONAL"
    status_w = mono_width(status, 11.5, 2.2) + 46
    status_x = W - 56 - status_w

    prompt = "~/chandan.verma"
    cursor_x = 56 + mono_width(prompt, 18)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
  <title id="title">Chandan Verma</title>
  <desc id="desc">Software Engineer: Java and Spring Boot microservices at Capgemini, plus solo builds of a Next.js SaaS and a Flutter social app.</desc>
  <style>
    {font_face('Space Grotesk', 'SpaceGrotesk-latin.woff2')}
    {font_face('JetBrains Mono', 'JetBrainsMono-latin.woff2')}
    .sans {{ font-family: 'Space Grotesk', 'Segoe UI', system-ui, sans-serif; }}
    .mono {{ font-family: 'JetBrains Mono', ui-monospace, 'Cascadia Mono', Consolas, monospace; }}
    .blink {{ animation: blink 1.1s steps(1, end) infinite; }}
    .pulse {{ animation: pulse 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .ring {{ animation: ring 3.2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
    @keyframes ring {{ 0% {{ opacity: .55; transform: scale(1); }} 100% {{ opacity: 0; transform: scale(1.12); }} }}
    @media (prefers-reduced-motion: reduce) {{
      .packets {{ display: none; }}
      .blink, .pulse, .ring {{ animation: none; }}
      .ring {{ opacity: 0; }}
    }}
  </style>
  <defs>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <radialGradient id="glowA" cx="1000" cy="280" r="380" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{t['glow_a']}" stop-opacity="{t['glow_a_op']}"/>
      <stop offset="1" stop-color="{t['glow_a']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowB" cx="120" cy="40" r="420" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{t['glow_b']}" stop-opacity="{t['glow_b_op']}"/>
      <stop offset="1" stop-color="{t['glow_b']}" stop-opacity="0"/>
    </radialGradient>
    <filter id="soft" x="-200%" y="-200%" width="500%" height="500%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  </defs>

  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="{t['bg']}"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#glowA)"/>
    <rect width="{W}" height="{H}" fill="url(#glowB)"/>
  </g>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="21.5" fill="none"
        stroke="{t['border']}" stroke-width="1.5"/>

  <!-- top bar -->
  <text x="56" y="62" class="mono" font-size="18" font-weight="500" fill="{t['cyan']}">{prompt}</text>
  <text x="{cursor_x:.1f}" y="62" class="mono blink" font-size="18" font-weight="500" fill="{t['cyan']}">_</text>

  <rect x="{status_x:.1f}" y="40" width="{status_w:.1f}" height="30" rx="15"
        fill="{t['pill']}" stroke="{t['pill_line']}" stroke-width="1"/>
  <circle class="pulse" cx="{status_x + 19:.1f}" cy="55" r="4" fill="{t['emerald']}"/>
  <text x="{status_x + 32:.1f}" y="59.5" class="mono" font-size="11.5" font-weight="600"
        letter-spacing="2.2" fill="{t['emerald']}">{status}</text>

  <!-- who -->
  <text x="56" y="152" class="mono" font-size="14" font-weight="600" letter-spacing="3.2"
        fill="{t['cyan']}">// SOFTWARE ENGINEER · BACKEND, WEB &amp; MOBILE</text>
  <text x="52" y="240" class="sans" font-size="90" font-weight="700" letter-spacing="-2.5"
        fill="{t['ink']}">Chandan Verma</text>
  <text class="sans" font-size="24" font-weight="400" fill="{t['muted']}">
    <tspan x="56" y="298">Java + Spring Boot microservices at Capgemini.</tspan>
    <tspan x="56" y="332">Solo builds: a Next.js SaaS and a Flutter social app,</tspan>
    <tspan x="56" y="366">each shipped and run end to end.</tspan>
  </text>
  <text x="56" y="446" class="mono" font-size="14.5" fill="{t['faint']}">hyderabad, india<tspan fill="{t['emerald']}">  ·  </tspan>chandan@hooksend.in<tspan fill="{t['emerald']}">  ·  </tspan>chandanverma.vercel.app</text>

  <!-- the system -->
{edges}
  <g class="packets">
{packets}
  </g>
{nodes}
</svg>
"""


def main() -> None:
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        path = out / f"hero-{theme}.svg"
        path.write_text(svg(theme), encoding="utf-8")
        print(path.name, f"{path.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
