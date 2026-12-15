"""Point the built public page's canonical and og:url at /landscape/, the address GitHub Pages serves.

landscape2 1.1.0 prints `url` without a trailing slash, and /landscape redirects to /landscape/, so search engines got a
canonical that redirects. `url` itself stays without a slash because landscape2's app also uses it.
Usage: python3 scripts/canonical_slash.py build
"""
import sys
from pathlib import Path

URL = "https://data-inconsistencies.github.io/landscape"
TAGS = ('<link rel="canonical" href="%s" />', '<meta property="og:url" content="%s" />')


def add_slash(site):
    page = site / "index.html"
    text = page.read_text()
    for tag in TAGS:
        if text.count(tag % URL) != 1:
            sys.exit(f"{page}: expected one {tag % URL}")
        text = text.replace(tag % URL, tag % f"{URL}/")
    page.write_text(text)


if __name__ == "__main__":
    add_slash(Path(sys.argv[1]))
