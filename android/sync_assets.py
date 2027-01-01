#!/usr/bin/env python3
"""Copy the current tracker and hub pages into the Android assets folder.

The packaged pages keep the same HTML, CSS, and JavaScript. Google Fonts links
are swapped for the bundled local fonts so the app works offline.
"""
from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANDROID = Path(__file__).resolve().parent
ASSETS = ANDROID / "app" / "src" / "main" / "assets"

FONT_LINK_RE = re.compile(
    r"[ \t]*<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*",
    re.IGNORECASE,
)


def offline_html(source: Path, dest: Path, font_href: str) -> None:
    html = source.read_text(encoding="utf-8")
    html = FONT_LINK_RE.sub("", html)
    needle = "<style>"
    inject = f'<link rel="stylesheet" href="{font_href}">\n'
    if needle not in html:
        raise SystemExit(f"Could not find <style> in {source}")
    html = html.replace(needle, inject + needle, 1)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")


def main() -> None:
    tracker = ROOT / "tracker-examples" / "index.html"
    hub = ROOT / "index.html"
    if not tracker.is_file() or not hub.is_file():
        raise SystemExit("Expected tracker-examples/index.html and index.html in the repo root")

    fonts_src = ASSETS / "fonts"
    if not (fonts_src / "fonts.css").is_file():
        raise SystemExit("Bundled fonts are missing from android/app/src/main/assets/fonts")

    offline_html(tracker, ASSETS / "tracker-examples" / "index.html", "../fonts/fonts.css")
    offline_html(hub, ASSETS / "index.html", "fonts/fonts.css")
    print(f"Synced tracker assets from {tracker}")
    print(f"Synced original hub assets from {hub}")


if __name__ == "__main__":
    main()
