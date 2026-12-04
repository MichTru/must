/* MUST — interazioni del sito. Nessuna dipendenza, nessun tracciamento.
   Tutto funziona anche senza JavaScript tranne le parti marcate come "migliorative". */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = {
    get(k, fallback) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : fallback; } catch { return fallback; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* archiviazione non disponibile */ } },
  };

  /* ---------- verifica età ---------- */
  const AGE_KEY = "must-age";
  const AGE_DAYS = 30;
  const gate = $("#agegate");
  const ageOk = () => Date.now() - (store.get(AGE_KEY, 0) || 0) < AGE_DAYS * 864e5;
  if (gate && !ageOk() && typeof gate.showModal === "function") {
    gate.showModal();
    gate.addEventListener("cancel", (e) => e.preventDefault()); // Esc non salta la verifica
    $("[data-age-yes]", gate).addEventListener("click", () => { store.set(AGE_KEY, Date.now()); gate.close(); });
  }

  /* ---------- menu mobile ---------- */
  const toggle = $(".menu-toggle");
  const menu = $("#menu");
  toggle?.addEventListener("click", () => {
    const open = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", String(open));
    menu.toggleAttribute("data-open", open);
  });

  /* ---------- aperto / chiuso (ora di Roma) ---------- */
  const DAY_KEYS = ["su", "mo", "tu", "we", "th", "fr", "sa"];
  const DAY_NAMES = { mo: "lunedì", tu: "martedì", we: "mercoledì", th: "giovedì", fr: "venerdì", sa: "sabato", su: "domenica" };
  const nowInRome = () => {
    const parts = Object.fromEntries(
      new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/Rome", weekday: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
        .formatToParts(new Date()).map((p) => [p.type, p.value])
    );
    const day = { Sun: "su", Mon: "mo", Tue: "tu", Wed: "we", Thu: "th", Fri: "fr", Sat: "sa" }[parts.weekday];
    return { day, minutes: +parts.hour * 60 + +parts.minute };
  };
  const toMin = (t) => { const [h, m] = t.split(":").map(Number); return h * 60 + m; };
  const fmt = (t) => t.replace(/^0/, "").replace(":", ".");

  function describe(hours) {
    const { day, minutes } = nowInRome();
    const today = hours[day] || [];
    for (const [a, b] of today) {
      if (minutes >= toMin(a) && minutes < toMin(b)) return { open: true, text: `Aperto, chiude alle ${fmt(b)}` };
      if (minutes < toMin(a)) return { open: false, text: `Chiuso, apre alle ${fmt(a)}` };
    }
    const idx = DAY_KEYS.indexOf(day);
    for (let i = 1; i <= 7; i++) {
      const k = DAY_KEYS[(idx + i) % 7];
      if (hours[k] && hours[k].length) {
        const when = i === 1 ? "domani" : DAY_NAMES[k];
        return { open: false, text: `Chiuso, apre ${when} alle ${fmt(hours[k][0][0])}` };
      }
    }
    return { open: false, text: "Chiuso" };
  }

  function paintStatus() {
    $$("[data-status]").forEach((el) => {
      const s = describe(JSON.parse(el.dataset.hours));
      el.toggleAttribute("data-open", s.open);
      $("[data-status-text]", el).textContent = s.text;
    });
    const { day } = nowInRome();
    $$("[data-hours-table] tr").forEach((tr) => tr.toggleAttribute("data-today", tr.dataset.day === day));
  }
  paintStatus();
  setInterval(paintStatus, 60_000);

  /* ---------- negozio più vicino (posizione usata solo nel browser) ---------- */
  const km = (a, b) => {
    const R = 6371, r = Math.PI / 180;
    const dLat = (b.lat - a.lat) * r, dLng = (b.lng - a.lng) * r;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dLng / 2) ** 2;
    return 2 * R * Math.asin(Math.sqrt(h));
  };
  $$("[data-locate]").forEach((btn) => btn.addEventListener("click", () => {
    const msg = $("[data-locate-msg]");
    if (!("geolocation" in navigator)) { msg.textContent = "Il browser non condivide la posizione. Scegli il negozio dall'elenco."; return; }
    msg.textContent = "Cerco la tua posizione…";
    navigator.geolocation.getCurrentPosition((pos) => {
      const me = { lat: pos.coords.latitude, lng: pos.coords.longitude };
      const list = $("[data-store-list]");
      const rows = $$("[data-store]", list).map((row) => {
        const d = km(me, window.MUST.storeData[row.dataset.store]);
        const out = $("[data-distance]", row);
        out.textContent = d < 1 ? `A ${Math.round(d * 1000)} m da te` : `A ${d.toFixed(1).replace(".", ",")} km da te`;
        out.hidden = false;
        return { row, d };
      }).sort((x, y) => x.d - y.d);
      rows.forEach(({ row }) => list.appendChild(row));
      const first = window.MUST.storeData[rows[0].row.dataset.store];
      msg.textContent = `Il più vicino è ${first.name}.`;
      list.closest("section")?.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    }, () => { msg.textContent = "Posizione non disponibile. Scegli il negozio dall'elenco."; }, { enableHighAccuracy: false, timeout: 8000, maximumAge: 600000 });
  }));

  /* ---------- lista di ritiro ---------- */
  const PICK_KEY = "must-pickup";
  const dlg = $("#pickup");
  let items = store.get(PICK_KEY, []);
  const save = () => { store.set(PICK_KEY, items); render(); };

  function render() {
    const count = $("[data-pickup-count]");
    count.textContent = items.length;
    count.toggleAttribute("data-filled", items.length > 0);
    const ul = $("[data-pickup-items]", dlg);
    ul.replaceChildren(...items.map((it) => {
      const li = document.createElement("li");
      const span = document.createElement("span"); span.textContent = it.name;
      const rm = document.createElement("button"); rm.type = "button"; rm.textContent = "Togli";
      rm.setAttribute("aria-label", `Togli ${it.name} dalla lista`);
      rm.addEventListener("click", () => { items = items.filter((x) => x.id !== it.id); save(); });
      li.append(span, rm); return li;
    }));
    const sent = $("[data-pickup-sent]", dlg);
    $("[data-pickup-empty]", dlg).hidden = items.length > 0 || !sent.hidden;
    $("[data-pickup-fields]", dlg).hidden = items.length === 0 || !sent.hidden;
    ul.hidden = items.length === 0;
    $$("[data-add]").forEach((b) => {
      const inList = items.some((x) => x.id === b.dataset.add);
      b.setAttribute("aria-pressed", String(inList));
      b.textContent = inList ? "Nella lista" : "Aggiungi alla lista";
    });
  }

  $$("[data-add]").forEach((b) => b.addEventListener("click", () => {
    const id = b.dataset.add;
    items = items.some((x) => x.id === id) ? items.filter((x) => x.id !== id) : [...items, { id, name: b.dataset.addName }];
    save();
  }));
  $$("[data-pickup-open]").forEach((b) => b.addEventListener("click", () => dlg.showModal()));
  $("[data-pickup-close]", dlg).addEventListener("click", () => dlg.close());
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });

  $("[data-pickup-form]", dlg).addEventListener("submit", (e) => {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const s = window.MUST.storeData[f.get("store")];
    const name = String(f.get("name")).trim();
    const body = [
      `Ciao, sono ${name}.`,
      `Vorrei ritirare nel negozio MUST di ${s.name}:`,
      ...items.map((it) => `- ${it.name}`),
      "",
      "Confermo di essere maggiorenne. Grazie!",
    ].join("\n");
    const href = s.whatsapp
      ? `https://wa.me/${s.whatsapp}?text=${encodeURIComponent(body)}`
      : `mailto:${s.email}?subject=${encodeURIComponent(`Prenotazione ritiro - ${name}`)}&body=${encodeURIComponent(body)}`;
    $("[data-pickup-sent-text]", dlg).textContent = s.whatsapp
      ? "Abbiamo aperto WhatsApp con il messaggio già scritto: invialo da lì. Ti rispondiamo per confermare quando è tutto pronto."
      : "Abbiamo aperto la tua app di posta con il messaggio già scritto: invialo da lì. Ti rispondiamo per confermare quando è tutto pronto.";
    $("[data-pickup-sent]", dlg).hidden = false;
    render();
    window.location.href = href;
  });
  $("[data-pickup-clear]", dlg).addEventListener("click", () => { items = []; $("[data-pickup-sent]", dlg).hidden = true; save(); dlg.close(); });
  $("[data-pickup-back]", dlg).addEventListener("click", () => { $("[data-pickup-sent]", dlg).hidden = true; render(); });
  render();

  /* ---------- catalogo: ricerca ---------- */
  const search = $("[data-search]");
  if (search) {
    const cards = $$("[data-product]");
    const count = $("[data-count]");
    const empty = $("[data-empty]");
    const norm = (t) => t.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase();
    const apply = () => {
      const q = norm(search.value.trim());
      let n = 0;
      cards.forEach((c) => { const hit = !q || norm(c.dataset.name).includes(q); c.hidden = !hit; if (hit) n++; });
      $$("[data-group]").forEach((g) => { g.hidden = !$$("[data-product]:not([hidden])", g).length; });
      count.textContent = n === 1 ? "1 prodotto" : `${n} prodotti`;
      empty.hidden = n > 0;
    };
    const q = new URLSearchParams(location.search).get("q");
    if (q) search.value = q;
    search.addEventListener("input", apply);
    apply();
  }

  /* ---------- calcolatore scomposti ---------- */
  const calc = $("[data-calc]");
  if (calc) {
    const num = (sel) => parseFloat(String($(sel, calc).value).replace(",", ".")) || 0;
    const ml = (v) => (Math.round(v * 10) / 10).toString().replace(".", ",");
    const run = () => {
      const tot = num("[data-calc-tot]"), aroma = num("[data-calc-aroma]"), nic = num("[data-calc-nic]"), shot = num("[data-calc-shot]");
      const out = $("[data-calc-out]", calc);
      if (tot <= 0 || aroma <= 0 || aroma >= tot) { out.textContent = "L'aroma deve essere meno della capacità del flacone."; return; }
      const nicMl = nic > 0 && shot > 0 ? (nic * tot) / shot : 0;
      const base = tot - aroma - nicMl;
      if (nic > 0 && shot <= nic) { out.textContent = "La nicotina desiderata deve essere più bassa della concentrazione del flacone di nicotina."; return; }
      if (base < 0) { out.textContent = `Non c'è spazio: servirebbero ${ml(nicMl)} ml di nicotina ma ne restano ${ml(tot - aroma)}. Abbassa la nicotina o usa un flacone più grande.`; return; }
      const pct = Math.round((aroma / tot) * 100);
      out.textContent = nicMl
        ? `Aggiungi ${ml(base)} ml di base neutra e ${ml(nicMl)} ml di nicotina (${Math.ceil(nicMl / 10) === 1 ? "un flacone" : `circa ${Math.ceil(nicMl / 10)} flaconi`} da 10 ml). Aroma al ${pct}%.`
        : `Aggiungi ${ml(base)} ml di base neutra. Aroma al ${pct}%.`;
    };
    $$("input", calc).forEach((i) => i.addEventListener("input", run));
    run();
  }

  /* ---------- mappa caricata solo su richiesta ---------- */
  $$("[data-map-facade]").forEach((box) => {
    $("[data-map-load]", box)?.addEventListener("click", () => {
      const f = document.createElement("iframe");
      f.src = box.dataset.src; f.title = "Mappa del negozio"; f.loading = "lazy";
      f.referrerPolicy = "no-referrer-when-downgrade";
      box.append(f);
    }, { once: true });
  });
})();
