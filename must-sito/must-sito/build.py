#!/usr/bin/env python3
"""Genera il sito statico di MUST in dist/.

Uso:
  python3 build.py                       # build di produzione (indicizzabile)
  SITE_ENV=staging BASE_PATH=/must-sito python3 build.py   # anteprima GitHub Pages, noindex

Variabili d'ambiente:
  SITE_ENV   production | staging (staging aggiunge noindex e blocca robots.txt)
  BASE_URL   URL assoluto del sito (default: production_url in data/site.json)
  BASE_PATH  prefisso dei percorsi, es. /must-sito per un sito di progetto GitHub Pages
"""
import json
import os
import shutil
from datetime import date
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
DATA = ROOT / "data"

SITE = json.loads((DATA / "site.json").read_text(encoding="utf-8"))
STORES = json.loads((DATA / "stores.json").read_text(encoding="utf-8"))
CATALOG = json.loads((DATA / "catalog.json").read_text(encoding="utf-8"))
FAQ = json.loads((DATA / "faq.json").read_text(encoding="utf-8"))

ENV_NAME = os.environ.get("SITE_ENV", "production")
BASE_URL = os.environ.get("BASE_URL", SITE["production_url"]).rstrip("/")
BASE_PATH = os.environ.get("BASE_PATH", "").rstrip("/")
RELATIVE = os.environ.get("RELATIVE") == "1"  # link relativi: il sito si apre anche da file o da un artifact
_CURRENT = {"path": "/"}
TODAY = date.today().isoformat()

DAYS = [
    ("mo", "Lunedì", "Monday"),
    ("tu", "Martedì", "Tuesday"),
    ("we", "Mercoledì", "Wednesday"),
    ("th", "Giovedì", "Thursday"),
    ("fr", "Venerdì", "Friday"),
    ("sa", "Sabato", "Saturday"),
    ("su", "Domenica", "Sunday"),
]


def url(path: str) -> str:
    """Percorso interno: con prefisso (GitHub Pages di progetto) o relativo alla pagina corrente."""
    if not RELATIVE:
        return f"{BASE_PATH}{path}"
    frag = ""
    if "#" in path:
        path, frag = path.split("#", 1)
        frag = "#" + frag
    here = _CURRENT["path"]
    here_dir = here if here.endswith("/") else here.rsplit("/", 1)[0] + "/"
    target = path or here
    if target.endswith("/"):
        target += "index.html"
    rel = os.path.relpath(target, here_dir) if target != "/" else "index.html"
    return rel.replace(os.sep, "/") + frag


def abs_url(path: str) -> str:
    return f"{BASE_URL}{BASE_PATH}{path}"


def fmt_slots(slots):
    if not slots:
        return "Chiuso"
    t = lambda x: x.lstrip("0").replace(":", ".")
    return ", ".join(f"{t(a)}–{t(b)}" for a, b in slots)


def hours_rows(store):
    return [{"key": k, "label": it, "text": fmt_slots(store["hours"][k])} for k, it, _ in DAYS]


def hours_summary(store):
    """Riassunto compatto: raggruppa i giorni consecutivi con lo stesso orario."""
    groups = []
    for k, it, _ in DAYS:
        text = fmt_slots(store["hours"][k])
        if groups and groups[-1]["text"] == text:
            groups[-1]["days"].append(it)
        else:
            groups.append({"days": [it], "text": text})
    out = []
    for g in groups:
        d = g["days"]
        label = d[0] if len(d) == 1 else f"{d[0]}–{d[-1]}"
        out.append({"label": label, "text": g["text"]})
    return out


def maps_dir_url(store):
    q = f"{SITE['name']}, {store['street']}, {store['postal_code']} {store['city']}"
    return "https://www.google.com/maps/dir/?api=1&destination=" + q.replace(" ", "+").replace(",", "%2C").replace("/", "%2F")


def maps_embed_url(store):
    return f"https://maps.google.com/maps?q={store['lat']},{store['lng']}&z=16&output=embed"


for s in STORES:
    s["url"] = f"/negozi/{s['slug']}/"
    s["hours_rows"] = hours_rows(s)
    s["hours_summary"] = hours_summary(s)
    s["maps_dir"] = maps_dir_url(s)
    s["maps_embed"] = maps_embed_url(s)
    s["hours_json"] = json.dumps(s["hours"], separators=(",", ":"))

def store_faq(s):
    days_closed = [it.lower() for k, it, _ in DAYS if not s["hours"][k]]
    summary = "; ".join(f"{h['label']} {h['text']}" for h in s["hours_summary"])
    faq = [
        {"q": f"Che orari fa MUST {s['city']} {s['street']}?", "a": f"{summary}."},
        {"q": f"Posso ritirare a {s['city']}, {s['street']} una prenotazione fatta online?", "a": "Sì. Aggiungi i liquidi senza nicotina alla lista di ritiro, scegli questo negozio e invia la richiesta: ti confermiamo quando è pronta. Paghi al banco."},
        {"q": f"In quali giorni è chiuso il negozio di {s['street']}?", "a": "Chiuso " + " e ".join(days_closed) + "." if days_closed else "È aperto tutti i giorni."},
        {"q": "Riparate sigarette elettroniche acquistate altrove?", "a": "Sì, portala in negozio: la controlliamo insieme e ti diciamo se conviene ripararla o sostituire un componente."},
    ]
    return faq


for s in STORES:
    s["faq"] = store_faq(s)

FAMILIES = CATALOG["families"]
FAM_BY_SLUG = {f["slug"]: f for f in FAMILIES}
for f in FAMILIES:
    f["url"] = f"/liquidi-senza-nicotina/{f['slug']}/"
    f["products"] = [p for p in CATALOG["products"] if p["family"] == f["slug"]]
for p in CATALOG["products"]:
    p["family_name"] = FAM_BY_SLUG[p["family"]]["name"]


# ---------- dati strutturati (JSON-LD) ----------

ORG_ID = abs_url("/#organization")
WEBSITE_ID = abs_url("/#website")


def schema_org():
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": SITE["name"],
        "url": abs_url("/"),
        "logo": {"@type": "ImageObject", "url": abs_url("/static/img/logo-dark.png"), "width": 280, "height": 120},
        "email": SITE["email"],
        "telephone": SITE["phone"],
        "sameAs": [SITE["facebook"], SITE["instagram"]],
        "department": [{"@id": abs_url(s["url"]) + "#store"} for s in STORES],
    }


def schema_website():
    return {"@type": "WebSite", "@id": WEBSITE_ID, "url": abs_url("/"), "name": SITE["name"], "inLanguage": "it-IT", "publisher": {"@id": ORG_ID}}


def schema_store(s):
    spec = []
    for k, _, en in DAYS:
        for a, b in s["hours"][k]:
            spec.append({"@type": "OpeningHoursSpecification", "dayOfWeek": en, "opens": a, "closes": b})
    data = {
        "@type": "Store",
        "@id": abs_url(s["url"]) + "#store",
        "name": s["name"],
        "url": abs_url(s["url"]),
        "image": abs_url("/static/img/og-must.jpg"),
        "logo": abs_url("/static/img/logo-dark.png"),
        "telephone": s["phone"],
        "email": s["email"],
        "priceRange": "€",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": s["street"],
            "postalCode": s["postal_code"],
            "addressLocality": s["city"],
            "addressRegion": s["province"],
            "addressCountry": "IT",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": s["lat"], "longitude": s["lng"]},
        "hasMap": f"https://www.google.com/maps?cid={int(s['google_maps_cid'], 16)}",
        "openingHoursSpecification": spec,
        "areaServed": {"@type": "City", "name": s["city"]},
        "parentOrganization": {"@id": ORG_ID},
    }
    return data


def schema_breadcrumbs(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": abs_url(path)} for i, (name, path) in enumerate(items)
        ],
    }


def schema_faq(items):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in items
        ],
    }


def schema_itemlist(name, products):
    return {
        "@type": "ItemList",
        "name": name,
        "numberOfItems": len(products),
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"]} for i, p in enumerate(products)],
    }


def graph(*nodes):
    return json.dumps({"@context": "https://schema.org", "@graph": [n for n in nodes if n]}, ensure_ascii=False, indent=1)


# ---------- pagine ----------

def page(path, template, title, description, crumbs=None, schema=(), priority="0.6", ctx=None, sitemap=True):
    crumbs = crumbs or []
    nodes = [schema_website()] + list(schema)
    if crumbs:
        nodes.append(schema_breadcrumbs([("Home", "/")] + crumbs))
    return {
        "path": path,
        "template": template,
        "title": title,
        "description": description,
        "crumbs": crumbs,
        "jsonld": graph(*nodes),
        "priority": priority,
        "sitemap": sitemap,
        "ctx": ctx or {},
    }


PAGES = [
    page(
        "/",
        "home.html",
        "Sigarette elettroniche a Ravenna e Lugo | MUST",
        "Negozi MUST di sigarette elettroniche a Ravenna (Via Faentina, Via Ravegnana) e Lugo: liquidi senza nicotina da prenotare e ritirare, riparazioni.",
        schema=[schema_org()] + [schema_store(s) for s in STORES],
        priority="1.0",
        ctx={"faq_home": [f for f in FAQ if f.get("home")]},
    ),
    page(
        "/negozi/",
        "stores.html",
        "Negozi di sigarette elettroniche a Ravenna e Lugo | MUST",
        "Indirizzi, orari e contatti dei negozi MUST: Ravenna Via Faentina 92/A, Ravenna Via Ravegnana 146/A, Lugo Via Baracca 69.",
        crumbs=[("Negozi", "/negozi/")],
        schema=[schema_org()],
        priority="0.9",
    ),
]

for s in STORES:
    others = [o for o in STORES if o["slug"] != s["slug"]]
    PAGES.append(
        page(
            s["url"],
            "store.html",
            f"Sigarette elettroniche {s['city']}, {s['street']} | MUST",
            f"MUST {s['city']}, {s['street']}: orari, indicazioni e contatti. Liquidi senza nicotina con ritiro in negozio, assistenza e riparazioni.",
            crumbs=[("Negozi", "/negozi/"), (f"{s['city']}, {s['street']}", s["url"])],
            schema=[schema_store(s), schema_faq(s["faq"])],
            priority="0.9",
            ctx={"store": s, "others": others},
        )
    )

PAGES.append(
    page(
        "/liquidi-senza-nicotina/",
        "catalog.html",
        "Liquidi senza nicotina a Ravenna e Lugo, prenota e ritira | MUST",
        "Liquidi pronti e scomposti, aromi e basi senza nicotina: prenota online e ritira in uno dei negozi MUST di Ravenna e Lugo.",
        crumbs=[("Liquidi senza nicotina", "/liquidi-senza-nicotina/")],
        schema=[schema_itemlist("Liquidi senza nicotina", CATALOG["products"])],
        priority="0.8",
        ctx={"family": None, "products": CATALOG["products"]},
    )
)
for f in FAMILIES:
    PAGES.append(
        page(
            f["url"],
            "catalog.html",
            f"{f['title']} | MUST Ravenna e Lugo",
            f"{f['title']}: {f['lead'][0].lower() + f['lead'][1:]} Prenota online e ritira nei negozi MUST di Ravenna e Lugo.",
            crumbs=[("Liquidi senza nicotina", "/liquidi-senza-nicotina/"), (f["name"], f["url"])],
            schema=[schema_itemlist(f["title"], f["products"])],
            priority="0.7",
            ctx={"family": f, "products": f["products"]},
        )
    )

GUIDE_TITLE = "Prima sigaretta elettronica: come orientarsi"
SCOMP_TITLE = "Liquidi scomposti: cosa sono e come prepararli"
GUIDES = [
    {"title": GUIDE_TITLE, "url": "/guida/prima-sigaretta-elettronica/", "lead": "Tiro di guancia o di polmone, pod o box, resistenze, liquidi e manutenzione."},
    {"title": SCOMP_TITLE, "url": "/guida/liquidi-scomposti/", "lead": "Come si completa uno scomposto, quanta base serve e un calcolatore per le dosi."},
]


def article(title, path):
    return {
        "@type": "Article",
        "headline": title,
        "inLanguage": "it-IT",
        "datePublished": TODAY,
        "dateModified": TODAY,
        "author": {"@id": ORG_ID},
        "publisher": {"@id": ORG_ID},
        "image": abs_url("/static/img/og-must.jpg"),
        "mainEntityOfPage": abs_url(path),
    }


PAGES += [
    page(
        "/guida/",
        "guides.html",
        "Guide alla sigaretta elettronica | MUST Ravenna e Lugo",
        "Guide semplici per orientarsi tra dispositivi, resistenze e liquidi, e un calcolatore per preparare i liquidi scomposti senza errori.",
        crumbs=[("Guide", "/guida/")],
        priority="0.6",
        ctx={"guides": GUIDES},
    ),
    page(
        "/guida/liquidi-scomposti/",
        "guide-scomposti.html",
        f"{SCOMP_TITLE} | MUST",
        "Cos'è un liquido scomposto, come si completa con base neutra e quanta base aggiungere: guida con calcolatore delle dosi per 20 ml in 60 e altri formati.",
        crumbs=[("Guide", "/guida/"), ("Liquidi scomposti", "/guida/liquidi-scomposti/")],
        schema=[article(SCOMP_TITLE, "/guida/liquidi-scomposti/")],
        priority="0.7",
        ctx={"guide_title": SCOMP_TITLE},
    ),
    page(
        "/guida/prima-sigaretta-elettronica/",
        "guide.html",
        f"{GUIDE_TITLE} | MUST",
        "Tiro di guancia o di polmone, pod o box, resistenze, liquidi e manutenzione: le basi per scegliere con calma, spiegate in modo semplice.",
        crumbs=[("Guide", "/guida/"), ("Prima sigaretta elettronica", "/guida/prima-sigaretta-elettronica/")],
        schema=[article(GUIDE_TITLE, "/guida/prima-sigaretta-elettronica/")],
        priority="0.7",
        ctx={"guide_title": GUIDE_TITLE},
    ),
    page(
        "/servizi/",
        "services.html",
        "Riparazione sigarette elettroniche a Ravenna e Lugo | MUST",
        "Diagnosi e riparazione di sigarette elettroniche anche acquistate altrove, ricambi e resistenze, ritiro del vecchio dispositivo nei negozi MUST di Ravenna e Lugo.",
        crumbs=[("Servizi", "/servizi/")],
        priority="0.7",
    ),
    page(
        "/domande-frequenti/",
        "faq.html",
        "Domande frequenti | MUST Sigarette Elettroniche",
        "Prenotazione e ritiro, nicotina, età minima, riparazioni, orari e pagamenti nei negozi MUST di Ravenna e Lugo.",
        crumbs=[("Domande frequenti", "/domande-frequenti/")],
        schema=[schema_faq(FAQ)],
        priority="0.6",
    ),
    page(
        "/contatti/",
        "contacts.html",
        "Contatti | MUST Sigarette Elettroniche Ravenna e Lugo",
        "Telefono, email, Facebook, Instagram e indirizzi dei negozi MUST di sigarette elettroniche a Ravenna e Lugo.",
        crumbs=[("Contatti", "/contatti/")],
        schema=[schema_org()],
        priority="0.6",
    ),
    page("/privacy/", "privacy.html", "Informativa privacy | MUST", "Come MUST tratta i dati personali raccolti tramite il sito e le richieste di prenotazione con ritiro in negozio.", crumbs=[("Privacy", "/privacy/")], priority="0.2"),
    page("/cookie/", "cookie.html", "Cookie e archiviazione locale | MUST", "Il sito MUST non usa cookie di profilazione: ecco cosa salva il browser e perché.", crumbs=[("Cookie", "/cookie/")], priority="0.2"),
    page("/note-legali/", "legal.html", "Note legali | MUST", "Dati societari, autorizzazioni e condizioni della prenotazione con ritiro in negozio.", crumbs=[("Note legali", "/note-legali/")], priority="0.2"),
    page("/404.html", "404.html", "Pagina non trovata | MUST", "La pagina cercata non esiste.", sitemap=False),
]

NAV = [
    ("Negozi", "/negozi/"),
    ("Liquidi senza nicotina", "/liquidi-senza-nicotina/"),
    ("Servizi", "/servizi/"),
    ("Guide", "/guida/"),
    ("Domande", "/domande-frequenti/"),
]


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "static", DIST / "static")
    shutil.copy(ROOT / "static" / "favicon.ico", DIST / "favicon.ico")

    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)
    env.globals.update(url=url, abs_url=abs_url, site=SITE, stores=STORES, families=FAMILIES, faq=FAQ, nav=NAV, env_name=ENV_NAME, days=DAYS, year=date.today().year)

    for p in PAGES:
        tpl = env.get_template(p["template"])
        _CURRENT["path"] = p["path"]
        html = tpl.render(page=p, **p["ctx"])
        out = DIST / (p["path"].lstrip("/") + ("index.html" if p["path"].endswith("/") else ""))
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")

    # sitemap.xml
    urls = "\n".join(
        f"  <url><loc>{abs_url(p['path'])}</loc><lastmod>{TODAY}</lastmod><priority>{p['priority']}</priority></url>"
        for p in PAGES
        if p["sitemap"]
    )
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8"
    )

    # robots.txt
    if ENV_NAME == "production":
        robots = f"User-agent: *\nAllow: /\n\nSitemap: {abs_url('/sitemap.xml')}\n"
    else:
        robots = "# Anteprima: non indicizzare\nUser-agent: *\nDisallow: /\n"
    (DIST / "robots.txt").write_text(robots, encoding="utf-8")

    # web app manifest
    manifest = {
        "name": SITE["name"],
        "short_name": SITE["short_name"],
        "lang": "it",
        "start_url": url("/"),
        "scope": url("/"),
        "display": "browser",
        "background_color": "#ffffff",
        "theme_color": SITE["theme_color"],
        "icons": [
            {"src": url("/static/img/icon-192.png"), "sizes": "192x192", "type": "image/png"},
            {"src": url("/static/img/icon-512.png"), "sizes": "512x512", "type": "image/png"},
            {"src": url("/static/img/icon-maskable-512.png"), "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    (DIST / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    # GitHub Pages: niente elaborazione Jekyll
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Build {ENV_NAME}: {len(PAGES)} pagine in {DIST} (base {BASE_URL}{BASE_PATH or '/'})")


if __name__ == "__main__":
    build()
