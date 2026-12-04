# Conformità — vincoli di legge e come il sito li rispetta

Questa è una sintesi tecnica per guidare le scelte del sito, non una consulenza legale. Va fatta verificare da un legale o da un'associazione di categoria prima del lancio.

## Vendita a distanza

- Dal 1° gennaio 2025 la vendita online di prodotti con nicotina per sigarette elettroniche è vietata (D.Lgs. 141/2024).
- La vendita a distanza dei liquidi **senza nicotina** è ammessa solo per chi è autorizzato da ADM come **deposito** di prodotti liquidi da inalazione. L'autorizzazione di un normale punto vendita non basta.
- La manovra 2027 in discussione propone di togliere anche questa possibilità ai depositi.

**Scelta del sito**: niente e-commerce. La lista di ritiro è una richiesta di disponibilità: nessun pagamento online, nessuna spedizione, il contratto si conclude in negozio. Sul sito compaiono solo prodotti senza nicotina. Se in futuro MUST ottenesse l'autorizzazione come deposito, si potrà valutare la vendita online dei soli prodotti senza nicotina.

## Pubblicità

- L'art. 21, comma 10, del D.Lgs. 6/2016 vieta ogni forma di comunicazione commerciale sulle sigarette elettroniche e sui liquidi di ricarica, anche online e sui social.
- Il Tribunale di Roma (ordinanza del 5 novembre 2019) ha considerato pubblicità anche le foto dei prodotti sul sito di un'azienda e sui suoi social.

**Scelte del sito**:
- Nessuna foto di dispositivi, nessun marchio di produttori, nessuna offerta, sconto o promozione.
- Catalogo solo testuale e solo per prodotti senza nicotina, con descrizioni neutre del gusto.
- Nessuna affermazione sulla salute ("alternativa sana", "smettere di fumare", "zero rischi"). La frase "l'alternativa sana al fumo tradizionale" usata oggi su Facebook va tolta.
- Guida con contenuto informativo e di sicurezza (batterie, conservazione, smaltimento), senza invito all'acquisto.

## Minori

- Vendita vietata ai minori di 18 anni, con obbligo di verifica dell'età.
- **Sul sito**: verifica dell'età all'ingresso, conferma di maggiore età nella richiesta di ritiro, avviso in footer e nelle note legali, richiesta di documento al ritiro.

## Privacy (GDPR)

- Nessun cookie di profilazione o statistica, quindi nessun banner di consenso.
- Font self-hosted: nessuna chiamata a Google Fonts (evita il trasferimento dell'IP a terzi).
- Mappa Google caricata solo dopo un clic esplicito dell'utente.
- Lista di ritiro e conferma età salvate solo nel browser (localStorage), documentate nella pagina Cookie.
- La richiesta di ritiro parte dall'app di posta o da WhatsApp dell'utente: il sito non raccoglie né conserva dati.
- Informativa privacy in bozza, da completare con titolare, hosting e tempi di conservazione.

## Accessibilità (European Accessibility Act, D.Lgs. 82/2022)

- Dal 28 giugno 2025 i servizi di e-commerce rivolti ai consumatori devono rispettare i requisiti di accessibilità (riferimento: WCAG 2.1 livello AA, norma EN 301 549).
- Le **microimprese** (meno di 10 dipendenti e fatturato o bilancio annuo non superiore a 2 milioni di euro) sono esentate. MUST probabilmente rientra nell'esenzione, ma il sito è costruito comunque su livello AA: costa poco e protegge se l'attività cresce o se in futuro arriva la vendita online.

Cosa è stato fatto: contrasti verificati (testo secondario 6,6:1, rosso su bianco 7:1, bianco su rosso 4,96:1), navigazione da tastiera con focus visibile, skip link, dialog nativi, etichette sui campi, tabelle con intestazioni, target di almeno 44 px, animazioni disattivate con "riduci movimento", testi alternativi.

Da fare prima del lancio: test con lettore di schermo (NVDA o VoiceOver) e dichiarazione di accessibilità.

## RAEE

I distributori di apparecchiature elettriche ed elettroniche devono ritirare gratuitamente l'apparecchio usato quando ne vendono uno nuovo equivalente (ritiro "uno contro uno", D.Lgs. 49/2014). Il sito lo indica tra i servizi: **da confermare con MUST** che il servizio sia attivo nei tre negozi.

## Dati obbligatori

In footer e note legali: ragione sociale, P. IVA, sede legale, numero di autorizzazione ADM. Oggi sono segnaposto tra parentesi quadre.
