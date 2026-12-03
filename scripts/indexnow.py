"""Avvisa Bing e gli altri motori IndexNow delle pagine del sito (gratis, senza account)."""
import json, re, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parent.parent
KEY = "b1acb64aa0b1cce11df393d484c78651"
urls = re.findall(r"<loc>([^<]+)</loc>", (R / "sitemap.xml").read_text(encoding="utf-8"))
body = json.dumps({"host": "superocchiali.it", "key": KEY, "keyLocation": f"https://superocchiali.it/{KEY}.txt", "urlList": urls}).encode()
try:
    with urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                headers={"Content-Type": "application/json; charset=utf-8"}), timeout=30) as r:
        print("IndexNow", r.status, len(urls), "pagine")
except Exception as e:
    print("IndexNow non riuscito:", e)
