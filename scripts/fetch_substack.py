"""Fetch the latest posts from the Substack feed named in config.json and save them to writing.json.

Runs daily from .github/workflows/substack.yml. Does nothing until writing.enabled is true
and substackUrl is set in config.json.
"""
import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

with open("config.json", encoding="utf-8") as f:
    writing = json.load(f).get("writing", {})

base = (writing.get("substackUrl") or "").rstrip("/")
if not writing.get("enabled") or not base:
    print("Writing section is off or substackUrl is empty; nothing to fetch.")
    sys.exit(0)

req = urllib.request.Request(base + "/feed", headers={"User-Agent": "Mozilla/5.0 (portfolio feed fetcher)"})
with urllib.request.urlopen(req, timeout=30) as r:
    root = ET.fromstring(r.read())


def clean(text, limit=200):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


posts = []
for item in root.iter("item"):
    date = item.findtext("pubDate") or ""
    try:
        date = parsedate_to_datetime(date).date().isoformat()
    except (TypeError, ValueError):
        pass
    enclosure = item.find("enclosure")
    posts.append({
        "title": clean(item.findtext("title"), 160),
        "link": item.findtext("link") or base,
        "date": date,
        "excerpt": clean(item.findtext("description")),
        "image": enclosure.get("url") if enclosure is not None else "",
    })

with open("writing.json", "w", encoding="utf-8") as f:
    json.dump(posts[:12], f, ensure_ascii=False, indent=2)
print(f"Saved {len(posts[:12])} posts.")
