#!/usr/bin/env python3
"""Controllo SEO e qualità sul sito generato in dist/: title, description, H1, canonical,
alt delle immagini, JSON-LD valido e link interni rotti. Esce con codice 1 se trova errori."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

DIST = Path(__file__).resolve().parent.parent / "dist"
BASE_PATH = sys.argv[1] if len(sys.argv) > 1 else ""

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.title=""; self._t=False; self.meta={}; self.h1=0; self.links=[]; self.imgs=[]; self.ld=[]; self._ld=False; self.canon=None; self.ids=set()
    def handle_starttag(self, tag, a):
        a=dict(a)
        if "id" in a: self.ids.add(a["id"])
        if tag=="title": self._t=True
        if tag=="meta" and a.get("name"): self.meta[a["name"]]=a.get("content","")
        if tag=="h1": self.h1+=1
        if tag=="a" and a.get("href"): self.links.append(a["href"])
        if tag=="img": self.imgs.append(a)
        if tag=="link" and a.get("rel")=="canonical": self.canon=a.get("href")
        if tag=="script" and a.get("type")=="application/ld+json": self._ld=True; self.ld.append("")
    def handle_endtag(self, tag):
        if tag=="title": self._t=False
        if tag=="script": self._ld=False
    def handle_data(self, d):
        if self._t: self.title+=d
        if self._ld: self.ld[-1]+=d

errors, warns, titles, descs = [], [], {}, {}
files = sorted(DIST.rglob("*.html"))
for f in files:
    rel = "/" + str(f.relative_to(DIST)).replace("index.html", "")
    p = P(); p.feed(f.read_text(encoding="utf-8"))
    t, d = p.title.strip(), p.meta.get("description", "")
    if not t: errors.append(f"{rel}: title mancante")
    elif len(t) > 65: warns.append(f"{rel}: title lungo ({len(t)})")
    if not (70 <= len(d) <= 165): warns.append(f"{rel}: description di {len(d)} caratteri")
    titles.setdefault(t, []).append(rel); descs.setdefault(d, []).append(rel)
    if p.h1 != 1: errors.append(f"{rel}: {p.h1} H1")
    if not p.canon: errors.append(f"{rel}: canonical mancante")
    for img in p.imgs:
        if "alt" not in img: errors.append(f"{rel}: immagine senza alt ({img.get('src')})")
        if not img.get("width") or not img.get("height"): warns.append(f"{rel}: immagine senza dimensioni ({img.get('src')})")
    for block in p.ld:
        try: json.loads(block)
        except Exception as e: errors.append(f"{rel}: JSON-LD non valido ({e})")
    for href in p.links:
        if href.startswith(("http", "mailto:", "tel:")): continue
        if href.startswith("#"):
            if href[1:] and href[1:] not in p.ids: errors.append(f"{rel}: ancora {href} inesistente")
            continue
        path = href.split("#")[0].split("?")[0]
        if BASE_PATH and path.startswith(BASE_PATH): path = path[len(BASE_PATH):]
        target = (DIST / path.lstrip("/")) if path.startswith("/") else (f.parent / path).resolve()
        if path.endswith("/") or path == "": target = target / "index.html"
        if not target.exists(): errors.append(f"{rel}: link rotto {href}")
for t, pages in titles.items():
    if len(pages) > 1: errors.append(f"title duplicato '{t}': {pages}")
for d, pages in descs.items():
    if len(pages) > 1: errors.append(f"description duplicata: {pages}")

print(f"{len(files)} pagine controllate")
for w in warns: print("  attenzione:", w)
for e in errors: print("  ERRORE:", e)
print("OK" if not errors else f"{len(errors)} errori")
sys.exit(1 if errors else 0)
