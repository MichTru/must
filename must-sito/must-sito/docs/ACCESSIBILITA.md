## Accessibility Audit: sito MUST (prototipo)
**Standard:** WCAG 2.1 AA | **Data:** 30 novembre 2026

### Riepilogo
**Problemi trovati:** 4 | **Critici:** 0 | **Gravi:** 1 | **Minori:** 3 — tutti corretti.

Verifiche automatiche su 8 pagine tipo, a 1440 px e a 320 px di larghezza (equivale a uno zoom al 400% su 1280 px), con Chrome e Playwright: contrasto di ogni testo nel contenuto principale, nome accessibile di link, bottoni e campi, dimensione dei target, id duplicati, scorrimento orizzontale. Più prove da tastiera sulla home.

### Problemi trovati e corretti

| # | Problema | Criterio WCAG | Gravità | Correzione |
|---|---|---|---|---|
| 1 | Il contatore della lista di ritiro aveva un `aria-label` su uno `span`, ignorato dai lettori di schermo | 4.1.2 Name, Role, Value | Grave | Testo nascosto "prodotti in lista" dentro il bottone |
| 2 | Logo in header alto 35–42 px | 2.5.5 Target Size | Minore | Area cliccabile portata a 44 px |
| 3 | Link "Tutto il catalogo" e "Tutte le domande" alti 27 px | 2.5.5 Target Size | Minore | Altezza minima 44 px |
| 4 | Link della pagina Contatti alti 40 px | 2.5.5 Target Size | Minore | Altezza minima 44 px |

Correzione strutturale collegata: i titoli dei due dialog (lista di ritiro e verifica età) erano `h2` e comparivano nella struttura dei titoli di ogni pagina; ora sono paragrafi collegati con `aria-labelledby`.

### Contrasto colori

| Elemento | Testo | Sfondo | Rapporto | Richiesto | Esito |
|---|---|---|---|---|---|
| Testo principale | #000000 | #ffffff | 21:1 | 4.5:1 | ✅ |
| Testo secondario | #5c5c62 | #ffffff | 6.6:1 | 4.5:1 | ✅ |
| Testo secondario su grigio | #5c5c62 | #f6f6f7 | 6.2:1 | 4.5:1 | ✅ |
| Testo secondario su nero | #a3a3aa | #000000 | 8.4:1 | 4.5:1 | ✅ |
| Etichette rosse | #b5000d | #ffffff | 7.1:1 | 4.5:1 | ✅ |
| Bottone rosso | #ffffff | #e10614 | 4.96:1 | 4.5:1 | ✅ |
| Lead nella testata | #d8d8dc | #000000 | 14.8:1 | 4.5:1 | ✅ |

La scansione automatica non ha trovato testi sotto soglia.

### Tastiera

| Elemento | Ordine | Invio/Spazio | Esc | Note |
|---|---|---|---|---|
| Skip link | 1° | Va al contenuto | – | Visibile al focus |
| Verifica età | Focus automatico su "Sì, entra" | Conferma | Bloccato di proposito | Il focus resta nel dialog |
| Menu mobile | Dopo il logo | Apre e chiude, `aria-expanded` aggiornato | – | |
| Lista di ritiro | Bottone in header | Apre il pannello | Chiude | Dialog nativo, focus intrappolato |
| FAQ | In ordine di lettura | Apre e chiude | – | `details`/`summary` nativi |
| Mappa | Bottone "Mostra la mappa" | Carica l'iframe con titolo | – | |

Indicatore di focus: contorno rosso di 2 px con distanza di 3 px su tutti gli elementi.

### Lettore di schermo (atteso dalla struttura, da verificare dal vivo)

| Elemento | Letto come |
|---|---|
| Stato del negozio | "Aperto, chiude alle 19.30": il colore non è l'unica informazione |
| Bottone ritiro | "Ritiro, prodotti in lista: 2, pulsante" |
| Bottone prodotto | "Aggiungi al ritiro, pulsante, non premuto" e poi "Nella lista, premuto" |
| Fumo nelle testate | Ignorato (`aria-hidden`) |
| Orari | Tabella con intestazioni di riga per i giorni |

### Da fare prima del lancio
1. Prova reale con VoiceOver (iPhone) e NVDA (Windows) su prenotazione e verifica età.
2. Dichiarazione di accessibilità nel footer, se MUST non rientra nell'esenzione per le microimprese.
