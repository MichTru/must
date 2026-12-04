# Proposte di miglioramento

Già nel prototipo: pagine negozio, stato aperto/chiuso in tempo reale, negozio più vicino, catalogo con ricerca, lista di ritiro via WhatsApp o email, verifica età, fumo WebGL, mappa su richiesta, SEO tecnica completa, audit automatico.

## Prossimo passo (consigliato)

| Proposta | Perché | Impegno |
|---|---|---|
| **Numeri WhatsApp per negozio** | La richiesta di ritiro arriva direttamente al banco giusto | Basso: un campo in `stores.json` |
| **Catalogo dal gestionale** | Il catalogo resta aggiornato senza riscriverlo a mano: export CSV dal gestionale di cassa, convertito in `catalog.json` a ogni build | Medio |
| **Disponibilità per negozio** | "Disponibile a Lugo" evita viaggi a vuoto | Medio, dipende dal gestionale |
| **Statistiche senza cookie** (Plausible o Umami self-hosted) | Sapere quante richieste di ritiro partono e da quali pagine, senza banner | Basso |
| **Foto vere dei negozi** | Fiducia e più clic dalla scheda Google | Basso: una sessione di foto |
| **Recensioni Google** nel sito | Riprova sociale; con le API ufficiali o un widget leggero | Basso |

## Più avanti

| Proposta | Note |
|---|---|
| **Avvisi "è tornato disponibile"** via email o WhatsApp | Richiede un piccolo backend (es. una funzione serverless) e consenso esplicito |
| **Pagina eventi e novità in negozio** | Solo contenuti informativi (orari festivi, chiusure, nuovi servizi): niente promozioni di prodotto |
| **Pagina Cervia** | Se il negozio di Viale Roma 88 è dello stesso titolare: una voce in più in `stores.json` |
| **PWA** con orari offline | Il manifest c'è già; manca il service worker |
| **Versione inglese** per i turisti della costa | Utile soprattutto se si aggiunge Cervia |
| **Vendita online dei prodotti senza nicotina** | Solo se MUST ottiene l'autorizzazione ADM come deposito e se la manovra 2027 non la toglie |

## Da evitare

- Pop-up di sconto, newsletter con offerte, banner promozionali: sono comunicazione commerciale vietata per questi prodotti.
- Chatbot o widget di terze parti che caricano cookie: costringerebbero a un banner di consenso e rallenterebbero il sito.
- Testi sulla salute o sullo smettere di fumare.
