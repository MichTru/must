# SEO — MUST Sigarette Elettroniche

Obiettivo: comparire nelle ricerche locali ("sigarette elettroniche Ravenna", "svapo Lugo", "negozio sigarette elettroniche vicino a me") e nel Local Pack di Google Maps per i tre negozi.

## Concorrenza locale (novembre 2026)

| Concorrente | Punto forte | Punto debole |
|---|---|---|
| Mr. Vape (C.C. ESP Ravenna) | Pagina per negozio con orari, WhatsApp, FAQ, verifica età | Sito da catena, poco locale |
| SAR E-Cig Store (Ravenna, Cesena, Forlì) | 169 recensioni Google a 4,7 | E-commerce fermo al 2017, sezioni vuote, blog con affermazioni sulla salute |
| Svapoweb (Ravenna) | 4,9 su Google, brand nazionale | Negozio fisico secondario rispetto all'e-commerce |
| Xvapo e negozi minori | Presenza su Google Maps | Nessun sito proprio |

Spazio libero: nessuno in zona ha un sito locale, veloce e curato con pagine negozio complete.

## Ricerca parole chiave (suggerimenti di Google, novembre 2026)

Le ricerche suggerite confermano la struttura scelta per il sito:

- Le ricerche locali citano già le vie: "sigarette elettroniche via ravegnana ravenna", "sigarette elettroniche via faentina ravenna", "negozio sigarette elettroniche lugo". Da qui una pagina per ogni negozio con la via nel titolo.
- Compare "negozio sigarette elettroniche vicino a me aperto": lo stato aperto/chiuso in tempo reale e gli orari nei dati strutturati rispondono a questa ricerca.
- Sui liquidi scomposti si cerca "come prepararli", "calcolatore" e "tabella": da qui la guida con il calcolatore.
- Sul tiro: "differenza tiro di guancia e polmone", "tiro di guancia ohm", trattati nella guida per chi inizia.
- Concorrenti citati nei suggerimenti: SAR, Svapoweb, Xvapo, ESP (Mr. Vape).

Volumi e difficoltà precisi richiedono uno strumento SEO (Semrush, Ahrefs o Search Console dopo il lancio).

## SEO on page: mappa delle parole chiave

| Pagina | Parola chiave principale | Correlate |
|---|---|---|
| Home `/` | sigarette elettroniche Ravenna | negozio svapo Ravenna Lugo, vape shop Ravenna |
| `/negozi/` | negozi sigarette elettroniche Ravenna | svapo vicino a me |
| `/negozi/ravenna-via-faentina/` | sigarette elettroniche via Faentina Ravenna | negozio svapo Ravenna |
| `/negozi/ravenna-via-ravegnana/` | sigarette elettroniche via Ravegnana Ravenna | negozio svapo Ravenna |
| `/negozi/lugo-via-baracca/` | sigarette elettroniche Lugo | svapo Lugo, negozio e-cig Lugo |
| `/liquidi-senza-nicotina/` | liquidi senza nicotina Ravenna | liquidi sigaretta elettronica Lugo |
| `/liquidi-senza-nicotina/{famiglia}/` | liquidi fruttati / tabaccosi / cremosi / freschi senza nicotina | aromi, basi neutre |
| `/servizi/` | riparazione sigaretta elettronica Ravenna | assistenza svapo, resistenze |
| `/guida/` | guide sigaretta elettronica | – |
| `/guida/prima-sigaretta-elettronica/` | come scegliere la prima sigaretta elettronica | differenza tiro di guancia e polmone, ohm |
| `/guida/liquidi-scomposti/` | liquidi scomposti come prepararli | calcolatore liquidi scomposti, 20 ml in 60 |
| `/domande-frequenti/` | domande sigarette elettroniche negozio | prenotazione ritiro, nicotina online |

Regole applicate su ogni pagina:

- Un solo H1 con la parola chiave principale, title unico sotto i 60 caratteri, description unica di 120–160 caratteri.
- URL brevi in italiano, senza parametri. Breadcrumb visibili e in JSON-LD.
- Testi scritti per le persone: indirizzo, orari, servizi reali. Nessun testo nascosto o ripetuto.
- Pagine negozio con testo proprio e domande frequenti specifiche (orari, giorni di chiusura, ritiro), marcate come `FAQPage`.
- Pagine famiglia con consigli di scelta propri, link alle altre famiglie e ai negozi.
- Link interni: home → negozi → altri negozi; catalogo → famiglie; guida → negozi.

## SEO tecnica

- **Dati strutturati** (JSON-LD, un grafo per pagina): `Organization`, `WebSite`, `Store` per ogni negozio con indirizzo, coordinate, `openingHoursSpecification` e `hasMap`, `BreadcrumbList`, `FAQPage`, `ItemList` per il catalogo, `Article` per la guida. Il markup `Product` non è usato: senza prezzo e disponibilità Google lo segnala come incompleto.
- **sitemap.xml** generata a ogni build, **robots.txt** con link alla sitemap.
- **Canonical** assoluto su ogni pagina, Open Graph e Twitter Card con immagine 1200×630.
- **Staging non indicizzabile**: `noindex` e `Disallow: /` quando `SITE_ENV=staging`.
- **Prestazioni**: HTML statico, un solo CSS e un solo JS principale, nessuna libreria esterna, font self-hosted con `font-display: swap` e preload, immagini con dimensioni dichiarate, mappa Google caricata solo al clic, fumo WebGL a mezza risoluzione e in pausa fuori schermo.
- **Accessibilità** (incide anche sulla SEO): contrasti AA verificati, focus visibile, skip link, dialog nativi, tabelle con intestazioni, target di almeno 44 px, rispetto di "riduci movimento".
- **Controllo automatico**: `scripts/audit.py` blocca il deploy se mancano title, description, H1 o canonical, se un JSON-LD non è valido o se c'è un link interno rotto.

Da fare al lancio: verifica della proprietà in Google Search Console, invio della sitemap, test dei dati strutturati con il Rich Results Test, redirect 301 dalle vecchie URL di sigarettaelettronicamust.it (oggi una sola pagina) verso la home.

## SEO off page: piano

### Subito (settimana 1)

1. **Google Business Profile**: oggi le due schede di Ravenna si chiamano "Must Ravenna Sigarette Elettroniche 1" e "2", e la seconda rimanda a ecigarete.eu, che ha il certificato scaduto. Rinominarle con l'indirizzo ("MUST Sigarette Elettroniche Ravenna Via Faentina"), puntare ognuna alla propria pagina negozio, categoria principale "Negozio di sigarette elettroniche", orari, foto, attributi.
2. **Coerenza NAP** (nome, indirizzo, telefono) identica tra sito, Google, Facebook, Instagram, Apple Maps, Bing Places, Waze.
3. **Dominio ecigarete.eu**: rinnovare il certificato e fare un redirect 301 al nuovo sito, oppure togliere il link da tutte le schede.

### Primo mese

4. **Recensioni**: un QR code alla cassa di ogni negozio verso la scheda Google del negozio stesso, e risposte a tutte le recensioni. Niente incentivi in cambio di recensioni: Google lo vieta.
5. **Citazioni locali**: PagineGialle, PagineBianche, Yelp, Infobel, oraridiapertura24 con dati corretti (oggi alcuni portali hanno CAP e telefoni diversi).
6. **Bing Places e Apple Business Connect**: stessi dati di Google.

### Continuativo

7. **Link locali**: associazioni di categoria del vaping, sponsorizzazioni sportive locali (dove consentito: niente comunicazione commerciale sui prodotti), giornali locali per aperture o eventi in negozio.
8. **Social**: profili coerenti con il sito, link alle pagine negozio. Attenzione: la normativa vieta la pubblicità delle sigarette elettroniche anche sui social (vedi `CONFORMITA.md`).

## Misurare

- Search Console: impressioni e clic per pagina negozio e per query locali.
- Google Business Profile: chiamate, richieste di indicazioni, clic al sito per scheda.
- Statistiche senza cookie (vedi `PROPOSTE.md`) per contare le richieste di ritiro inviate.
