"""Fetches the latest Substack posts and saves them to posts.json.

Runs automatically via GitHub Actions (.github/workflows/update-posts.yml).
Set SUBSTACK_URL below to your Substack address.
"""
import html
import json
import re
import urllib.request
import xml.etree.ElementTree as ET

SUBSTACK_URL = "https://REPLACE-YOUR-SUBSTACK.substack.com"
MAX_POSTS = 6
PREVIEW_CHARS = 180


def clean(text):
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = html.unescape(re.sub(r"\s+", " ", text)).strip()
    return text


def main():
    req = urllib.request.Request(
        SUBSTACK_URL.rstrip("/") + "/feed",
        headers={"User-Agent": "Mozilla/5.0 (nickpettet.com post updater)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        root = ET.fromstring(resp.read())

    posts = []
    for item in root.iter("item"):
        desc = clean(item.findtext("description"))
        if len(desc) > PREVIEW_CHARS:
            desc = desc[:PREVIEW_CHARS].rsplit(" ", 1)[0] + "…"
        posts.append({
            "title": clean(item.findtext("title")),
            "link": (item.findtext("link") or "").strip(),
            "date": (item.findtext("pubDate") or "").strip(),
            "preview": desc,
        })
        if len(posts) >= MAX_POSTS:
            break

    with open("posts.json", "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(posts)} posts")


if __name__ == "__main__":
    main()
