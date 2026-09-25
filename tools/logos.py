"""Build the badges whose logos shields.io no longer has, as files.

    python tools/logos.py

shields.io takes its logos from Simple Icons, which no longer carries
LinkedIn, Azure or Java. So these marks come from skillicons.dev (the same
set the Toolbox uses), saved in tools/icons/, with their square tile taken
off so only the mark is left, and go to shields as data URIs.

A data-URI logo makes a badge URL several KB long, too long to trust to
GitHub's image proxy, so each badge is rendered once by shields.io and kept
in assets/badges/, where the README points.
"""

from __future__ import annotations

import base64
import re
import subprocess
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / "tools" / "icons"
OUT = ROOT / "assets" / "badges"

INK = "0b1220"

# file name: (label, message, colour, logo)
BADGES = {
    "linkedin": ("LinkedIn", "", INK, "linkedin"),
    "az-204": ("AZ-204", "Azure Developer Associate", "0078D4", "azure"),
    "az-900": ("AZ-900", "Azure Fundamentals", "0078D4", "azure"),
    "ai-900": ("AI-900", "Azure AI Fundamentals", "0078D4", "azure"),
    "oca-java": ("OCA", "Java SE 8 Programmer", "C2410C", "java"),
}


def mark(name: str) -> str:
    """The icon's own <svg>, without skillicons' wrapper or its background tile."""
    raw = (ICONS / f"{name}.raw.svg").read_text(encoding="utf-8")
    inner = re.search(
        r'<g transform="translate\(0, 0\)">\s*(<svg.*</svg>)\s*</g>', raw, re.S
    ).group(1)
    return re.sub(r"<rect[^>]*/>", "", inner, count=1)


def escape(part: str) -> str:
    """shields' path escaping: a literal dash is written twice."""
    return urllib.parse.quote(part.replace("-", "--"), safe="")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for file, (label, message, colour, logo) in BADGES.items():
        svg = mark(logo)
        (ICONS / f"{logo}.svg").write_text(svg, encoding="utf-8")
        uri = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
        path = f"{escape(label)}-{escape(message)}-{colour}" if message else f"{escape(label)}-{colour}"
        url = (
            f"https://img.shields.io/badge/{path}?style=for-the-badge"
            f"&labelColor={INK}&logo={urllib.parse.quote(uri, safe='')}"
        )
        target = OUT / f"{file}.svg"
        subprocess.run(["curl", "-sf", "-o", str(target), url], check=True)
        body = target.read_text(encoding="utf-8")
        assert "<image" in body, f"{file}: shields dropped the logo"
        print(target.relative_to(ROOT), f"{len(body)} bytes")


if __name__ == "__main__":
    main()
