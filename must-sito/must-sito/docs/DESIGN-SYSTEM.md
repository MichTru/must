# Design system MUST

Un'idea guida: **il fumo vive solo nelle testate nere, il resto è bianco, nero e silenzioso**. Il rosso è il punto del logo e si usa con parsimonia: azioni principali, stato "aperto", dettagli di selezione.

Tutti i valori sono variabili CSS in `:root` dentro `static/css/main.css`. Fuori da `:root` non ci sono colori esadecimali scritti a mano.

## Colori

| Token | Valore | Uso |
|---|---|---|
| `--ink` | #000000 | Testate, footer, testo principale, bottone primario |
| `--paper` | #ffffff | Sfondo, testo su nero |
| `--graphite` | #161618 | Hover del bottone nero |
| `--smoke-50` | #f6f6f7 | Sezioni alternate, riquadri |
| `--smoke-100` | #ececee | Hover leggeri |
| `--smoke-300` | #cfcfd3 | Divisori, bordi dei campi |
| `--ash` | #5c5c62 | Testo secondario su bianco (6,6:1) |
| `--ash-dark` | #a3a3aa | Testo secondario su nero (8,4:1) |
| `--on-ink` | #d8d8dc | Testo lungo su nero (14,8:1) |
| `--line-ink` | #2a2a2e | Divisori su nero |
| `--ember` | #e10614 | Rosso del logo: bottone d'azione, stato aperto, focus |
| `--ember-deep` | #b5000d | Rosso per testo su bianco (7,1:1), hover del bottone rosso |
| `--ember-wash` | #fff4f4 | Sfondo degli avvisi |
| `--ring` | rgba(225,6,20,.25) | Alone di focus dei campi |
| `--scrim` | rgba(0,0,0,.72) | Velo dietro i dialog |

Regola: il rosso non si usa mai per grandi superfici né per il testo lungo.

## Tipografia

Una sola famiglia, **Montserrat** variabile (100–900), self-hosted. È geometrica come il payoff "SIGARETTE ELETTRONICHE" del logo.

| Token | Dimensione | Peso | Uso |
|---|---|---|---|
| `--fs-hero` | 46–118 px fluido | 200 | Titolo della home |
| `--fs-2xl` | 38–67 px fluido | 200–300 | H1 di pagina, famiglie di gusto |
| `--fs-xl` | 30–42 px fluido | 300 | H2 di sezione |
| `--fs-lg` | 25 px | 400 | Nomi di negozi e prodotti |
| `--fs-md` | 20 px | 600 | H3, lead |
| `--fs-base` | 17 px | 400 | Testo |
| `--fs-sm` | 14 px | 400–600 | Etichette, note |

I titoli grandi sono leggeri e stretti (letter-spacing negativo): il carattere fa da elemento visivo. Niente maiuscolo per etichette, niente numerazioni decorative.

## Spaziature e forme

- Spazi: `--space-1` 8 px, `--space-2` 16, `--space-3` 24, `--space-4` 40, `--space-5` 64, `--space-6` 72–136 px fluido tra le sezioni.
- Contenitore: `--wrap` 78rem.
- Raggi: bottoni e chip a pillola (`--radius`), riquadri a 16–20 px, campi a 10 px. Elenchi e tabelle senza bordi arrotondati, solo linee.
- Movimento: `--ease` cubic-bezier(.2,.7,.2,1). Un solo momento animato per pagina (il fumo). Tutto si ferma con "riduci movimento".

## Componenti

### Bottone `.btn`
| Variante | Uso |
|---|---|
| `--ember` | L'azione principale della schermata, una sola per vista |
| `--ink` | Azioni primarie su bianco |
| `--line` | Azioni secondarie su bianco; `aria-pressed="true"` lo rende pieno |
| `--ghost` | Azioni secondarie su nero |
| `--sm` | Dentro righe ed elenchi (altezza minima 44 px) |

Stati: hover cambia sfondo, focus con contorno rosso di 2 px. Le etichette iniziano con un verbo ("Prenota i liquidi", "Mostra la mappa").

### Stato del negozio `.status`
Pallino vuoto quando è chiuso, pieno e pulsante in rosso quando è aperto. Il testo dice sempre lo stato e il prossimo orario ("Aperto, chiude alle 19.30"): il colore non è mai l'unica informazione.

### Riga negozio `.store-row`
Nome e indirizzo, stato e orari raggruppati, azioni (Orari e info, Indicazioni, Chiama). Su mobile le tre colonne si impilano.

### Elenco tipografico `.families`
Righe con un titolo grande e leggero e una riga di testo. Usato per famiglie di gusto e guide. Hover: il titolo scorre di 10 px e compare il punto rosso.

### Scheda prodotto `.product`
Solo testo (nessuna foto, per i vincoli sulla pubblicità): famiglia in rosso scuro, nome, note, formato, bottone "Aggiungi alla lista".

### Dialog
Verifica età e lista di ritiro usano `<dialog>` nativo: focus intrappolato, velo `--scrim`, titolo collegato con `aria-labelledby`. La lista di ritiro entra da destra.

### Altri
Chip di filtro `.chip`, FAQ `details`, tabella orari `.hours` (oggi in grassetto con punto rosso), mappa su richiesta `.map-facade`, calcolatore `.calc` con unità di misura nei campi, avvisi `.draft`.

## Testi dell'interfaccia

| Cosa | Termine unico |
|---|---|
| Il contenitore dei prodotti da ritirare | Lista di ritiro (in header: "Lista ritiro") |
| Aggiungere un prodotto | Aggiungi alla lista / Nella lista |
| Inviare | Invia la richiesta di ritiro, poi "Richiesta pronta" |
| Prodotti venduti online | "Senza nicotina", mai "e-commerce" o "acquista" |

Tono: diretto e pratico, dare del tu, nessuna promessa sulla salute, nessun invito all'acquisto.
