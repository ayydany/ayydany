#!/usr/bin/env python3
"""Put the latest ayydany.com posts between the markers in the README."""

import re
import sys
import urllib.request
from html import unescape
from pathlib import Path

SITE = "https://ayydany.com"
COUNT = 3
README = Path(__file__).resolve().parent.parent / "README.md"

request = urllib.request.Request(
    f"{SITE}/writing/", headers={"User-Agent": "ayydany-profile"}
)
with urllib.request.urlopen(request, timeout=30) as response:
    page = response.read().decode("utf-8")

# The page lists posts newest first.
posts = re.findall(r'<a [^>]*href="(/\d{4}/\d{2}/\d{2}/[^"/]+/)"[^>]*>([^<]+)</a>', page)
if len(posts) < COUNT:
    sys.exit(f"Found {len(posts)} posts on {SITE}/writing/, so the README stays as is.")

lines = [f"- [{unescape(title).strip()}]({SITE}{path})" for path, title in posts[:COUNT]]
text = README.read_text(encoding="utf-8")
updated, found = re.subn(
    r"(<!-- posts -->\n).*?(<!-- /posts -->)",
    lambda match: match[1] + "\n".join(lines) + "\n" + match[2],
    text,
    flags=re.DOTALL,
)
if found != 1:
    sys.exit("The post markers are missing from README.md.")
README.write_text(updated, encoding="utf-8")
