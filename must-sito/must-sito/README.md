# MUST Sigarette Elettroniche — sito

Prototipo del nuovo sito di MUST, tre negozi di sigarette elettroniche a Ravenna (Via Faentina 92/A, Via Ravegnana 146/A) e Lugo (Via Baracca 69).

Sito statico generato con Python e Jinja2: nessun CMS, nessun database, nessun tracciamento. Si pubblica su GitHub Pages o su qualsiasi hosting statico.

## Cosa fa

- **Una pagina per ogni negozio**, con orari, stato aperto/chiuso calcolato sull'ora di Roma, indicazioni, chiamata e mappa caricata solo su richiesta.
- **Negozio più vicino**: ordina i negozi per distanza. La posizione resta nel browser.
- **Catalogo dei liquidi senza nicotina** per famiglia di gusto, con ricerca e consigli di scelta.
- **Guide**: prima sigaretta elettronica e liquidi scomposti, con un calcolatore di base e nicotina.
- **Lista di ritiro**: il cliente sceglie i prodotti e il negozio, e la richiesta parte via WhatsApp (se il numero è configurato) o via email. Niente pagamenti online, niente spedizioni.
- **Verifica dell'età** in un dialog accessibile, ricordata per 30 giorni. Il contenuto resta leggibile ai motori di ricerca.
- **Fumo animato** in WebGL nelle testate, a mezza risoluzione. Si ferma fuori schermo e con "riduci movimento" diventa un fotogramma fisso.

## Struttura

```
data/          contenuti: negozi, catalogo, FAQ, dati aziendali
templates/     pagine Jinja2 (base, home, negozio, catalogo…)
static/        css, js, font (Montserrat self-hosted), immagini e icone
scripts/       audit.py: controllo SEO e link sul sito generato
docs/          SEO, conformità, accessibilità, design system, proposte
build.py       genera dist/ con pagine, sitemap.xml, robots.txt, manifest
```

## Comandi

```bash
pip install -r requirements.txt
python3 build.py                     # build di produzione in dist/
python3 scripts/audit.py             # title, description, H1, canonical, alt, JSON-LD, link
python3 -m http.server -d dist 8000  # anteprima su http://localhost:8000
```

Versione con link relativi, apribile anche facendo doppio clic su `dist/index.html`:

```bash
RELATIVE=1 SITE_ENV=staging python3 build.py
```

Anteprima non indicizzabile (per GitHub Pages di progetto):

```bash
SITE_ENV=staging BASE_URL=https://michtru.github.io BASE_PATH=/must-sito python3 build.py
```

In `staging` ogni pagina ha `noindex` e `robots.txt` blocca tutto, così il prototipo non finisce su Google in concorrenza con il sito vero.

## Pubblicazione

Il workflow `.github/workflows/deploy.yml` genera il sito in modalità staging, esegue l'audit e lo pubblica su GitHub Pages a ogni push su `main`. Per attivarlo: Settings › Pages › Source: GitHub Actions.

Per andare in produzione sul dominio `sigarettaelettronicamust.it`: build con `SITE_ENV=production`, dominio puntato all'hosting, file `CNAME` se si resta su GitHub Pages.

## Prima di andare online

Dati da chiedere a MUST, oggi segnati tra parentesi quadre nel sito:

- [ ] Ragione sociale, P. IVA, sede legale (`data/site.json`)
- [ ] Numero dell'autorizzazione ADM alla vendita di liquidi da inalazione
- [ ] Numero WhatsApp per negozio (`whatsapp` in `data/stores.json`, formato `39333…`)
- [ ] Conferma degli orari (presi dalle schede Google a novembre 2026)
- [ ] Metodi di pagamento accettati
- [ ] Foto vere dei negozi, esterno e interno (`photos` in `data/stores.json`)
- [ ] Logo in vettoriale (SVG, AI o PDF): quello attuale è ricavato da un JPG da 447 px
- [ ] Catalogo reale dei prodotti senza nicotina (`data/catalog.json` contiene esempi generici)
- [ ] Negozio di Cervia (Viale Roma 88): stesso marchio e stesso titolare? Se sì, si aggiunge una voce in `stores.json`
- [ ] Revisione di privacy e note legali da parte del loro consulente

## Licenze

Montserrat è distribuito con licenza SIL Open Font License (`static/fonts/OFL-Montserrat.txt`). Logo e marchio MUST appartengono ai rispettivi titolari.
