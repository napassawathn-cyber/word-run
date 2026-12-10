/* รอบวันนี้ — v1 PWA. Progress stays on the device. */
(() => {
  "use strict";

  const FORM_ACTION =
    "https://docs.google.com/forms/d/e/1FAIpQLSewhNJsPBm2w9rUOpm9_6lk0uHqH5n41SUjUawfRagdj8g50Q/formResponse";
  const FORM_TOPIC = "entry.1661361388";
  const FORM_MSG = "entry.282695277";
  const DB_NAME = "word-run";
  const DB_VER = 1;
  const CAT_ORDER = ["formal", "bio", "food"];
  const CAT_TH = { formal: "คำทางการ", bio: "ชีวะ", food: "อาหาร" };
  const DAY = 24 * 60 * 60 * 1000;

  const $app = () => document.getElementById("app");

  const state = {
    words: [],
    byId: new Map(),
    progress: new Map(),
    run: null,
    screen: "boot",
    outbox: [],
    revealThai: false,
    revealHint: false,
    draftSentence: "",
    game: null,
    reportFor: null,
    reportNote: "",
    usage: null,
    flash: "",
  };

  /* ---------- helpers ---------- */
  function esc(s) {
    return String(s ?? "").replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
    }[c]));
  }
  function escapeRe(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }
  function todayKey(d = new Date()) {
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${day}`;
  }
  const REVIEW_SEEN_KEY = "word-run-daily-review";
  function reviewSeenToday() {
    try { return localStorage.getItem(REVIEW_SEEN_KEY) === todayKey(); }
    catch { return false; }
  }
  function markReviewSeen() {
    try { localStorage.setItem(REVIEW_SEEN_KEY, todayKey()); }
    catch { /* private mode may block storage */ }
  }
  function clearReviewSeen() {
    try { localStorage.removeItem(REVIEW_SEEN_KEY); }
    catch { /* ignore */ }
  }
  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }
  function uid() {
    return Math.random().toString(36).slice(2) + Date.now().toString(36);
  }
  function norm(s) {
    return String(s ?? "")
      .normalize("NFKC")
      .replace(/[\u200B-\u200D\u2060\uFEFF\u00AD]/g, "")
      .replace(/[\u00A0\u1680\u2000-\u200A\u202F\u205F\u3000]/g, " ")
      .replace(/[\u2011\u2010\u2212]/g, "-")
      .trim()
      .toLowerCase()
      .replace(/[’‘`´]/g, "'")
      .replace(/[“”«»]/g, "")
      .replace(/[.,;:!?()[\]{}]/g, "")
      .replace(/[-–—−‐‑]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }
  function liveTyped(g) {
    const el = document.getElementById("answer");
    if (g && el) g.typed = el.value;
    return (g && g.typed) || "";
  }
  function toUS(s) {
    return s
      .replace(/isations\b/g, "izations")
      .replace(/isation\b/g, "ization")
      .replace(/ising\b/g, "izing")
      .replace(/ised\b/g, "ized")
      .replace(/ises\b/g, "izes")
      .replace(/ise\b/g, "ize")
      .replace(/\btitre\b/g, "titer")
      .replace(/\bhaem/g, "hem")
      .replace(/\bleucocyte/g, "leukocyte")
      .replace(/\bleucocytes/g, "leukocytes")
      .replace(/\bglycaemic\b/g, "glycemic")
      .replace(/\bcolour\b/g, "color")
      .replace(/\bcolours\b/g, "colors");
  }
  function answersMatch(input, expected) {
    const a = norm(input);
    const b = norm(expected);
    if (!a || !b) return false;
    if (a === b) return true;
    if (toUS(a) === toUS(b)) return true;
    return false;
  }
  function preferredSpellingNote(input, expected) {
    if (answersMatch(input, expected) && norm(input) !== norm(expected) && toUS(norm(input)) === toUS(norm(expected))) {
      return `ในแอปนี้สะกดแบบออสเตรเลียว่า ${expected}`;
    }
    return "";
  }
  function speakerSvg() {
    return `<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="1" y="5" width="4" height="6" rx="1"/><path d="M5 6.2 9.5 3.5v9L5 9.8z"/><path d="M11 5.2a3.2 3.2 0 0 1 0 5.6" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>`;
  }

  /* ---------- TTS ---------- */
  function loadVoices() {
    return (typeof speechSynthesis !== "undefined" && speechSynthesis.getVoices()) || [];
  }
  if (typeof speechSynthesis !== "undefined") {
    speechSynthesis.addEventListener("voiceschanged", loadVoices);
    loadVoices();
  }
  function voiceScore(v) {
    const blob = `${v.name || ""} ${v.voiceURI || ""} ${v.lang || ""}`.toLowerCase();
    let s = 0;
    if (/en-au/i.test(v.lang || "") || /australia/.test(blob)) s += 50;
    else if (/en-gb/i.test(v.lang || "") || /united kingdom/.test(blob)) s += 40;
    else if (/^en([-_]|$)/i.test(v.lang || "")) s += 8;
    else return -1;
    if (/\bpremium\b/.test(blob)) s += 30;
    else if (/\benhanced\b/.test(blob)) s += 20;
    return s + (v.localService ? 1 : 0);
  }
  function pickVoice() {
    const list = loadVoices().filter((v) => voiceScore(v) >= 0);
    if (!list.length) return null;
    return list.slice().sort((a, b) => voiceScore(b) - voiceScore(a))[0];
  }
  function speak(text, rate = 0.92) {
    if (typeof speechSynthesis === "undefined" || !text) return Promise.resolve();
    return new Promise((resolve) => {
      const u = new SpeechSynthesisUtterance(text);
      const voice = pickVoice();
      if (voice) u.voice = voice;
      u.lang = voice?.lang || "en-AU";
      u.rate = rate;
      u.onend = () => resolve();
      u.onerror = () => resolve();
      speechSynthesis.cancel();
      speechSynthesis.speak(u);
    });
  }

  /* ---------- IndexedDB ---------- */
  let dbp;
  function openDb() {
    if (dbp) return dbp;
    dbp = new Promise((resolve, reject) => {
      const req = indexedDB.open(DB_NAME, DB_VER);
      req.onupgradeneeded = () => {
        const db = req.result;
        if (!db.objectStoreNames.contains("progress")) db.createObjectStore("progress", { keyPath: "id" });
        if (!db.objectStoreNames.contains("meta")) db.createObjectStore("meta", { keyPath: "key" });
        if (!db.objectStoreNames.contains("outbox")) db.createObjectStore("outbox", { keyPath: "id" });
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error);
    });
    return dbp;
  }
  function txDone(tx) {
    return new Promise((resolve, reject) => {
      tx.oncomplete = () => resolve();
      tx.onerror = () => reject(tx.error);
      tx.onabort = () => reject(tx.error);
    });
  }
  async function loadProgress() {
    const db = await openDb();
    const tx = db.transaction("progress", "readonly");
    const req = tx.objectStore("progress").getAll();
    const rows = await new Promise((res, rej) => {
      req.onsuccess = () => res(req.result || []);
      req.onerror = () => rej(req.error);
    });
    await txDone(tx);
    const map = new Map();
    for (const row of rows) map.set(row.id, row);
    state.progress = map;
  }
  async function saveProgress(row) {
    const db = await openDb();
    const tx = db.transaction("progress", "readwrite");
    tx.objectStore("progress").put(row);
    await txDone(tx);
    state.progress.set(row.id, row);
  }
  async function saveAllProgress(rows) {
    const db = await openDb();
    const tx = db.transaction("progress", "readwrite");
    const store = tx.objectStore("progress");
    for (const row of rows) store.put(row);
    await txDone(tx);
    for (const row of rows) state.progress.set(row.id, row);
  }
  async function loadOutbox() {
    const db = await openDb();
    const tx = db.transaction("outbox", "readonly");
    const req = tx.objectStore("outbox").getAll();
    state.outbox = await new Promise((res, rej) => {
      req.onsuccess = () => res(req.result || []);
      req.onerror = () => rej(req.error);
    });
    await txDone(tx);
  }
  async function addOutbox(item) {
    const db = await openDb();
    const tx = db.transaction("outbox", "readwrite");
    tx.objectStore("outbox").put(item);
    await txDone(tx);
    state.outbox.push(item);
  }
  async function removeOutbox(id) {
    const db = await openDb();
    const tx = db.transaction("outbox", "readwrite");
    tx.objectStore("outbox").delete(id);
    await txDone(tx);
    state.outbox = state.outbox.filter((x) => x.id !== id);
  }
  async function getMeta(key) {
    const db = await openDb();
    const tx = db.transaction("meta", "readonly");
    const req = tx.objectStore("meta").get(key);
    const row = await new Promise((res, rej) => {
      req.onsuccess = () => res(req.result);
      req.onerror = () => rej(req.error);
    });
    await txDone(tx);
    return row ? row.value : undefined;
  }
  async function setMeta(key, value) {
    const db = await openDb();
    const tx = db.transaction("meta", "readwrite");
    tx.objectStore("meta").put({ key, value });
    await txDone(tx);
  }
  async function deleteMeta(key) {
    const db = await openDb();
    const tx = db.transaction("meta", "readwrite");
    tx.objectStore("meta").delete(key);
    await txDone(tx);
  }

  /* ---------- SRS ---------- */
  function blankProgress(id) {
    return {
      id, stage: "new", due: 0, interval: 0, ease: 2.5,
      reps: 0, lapses: 0, streak: 0, last: 0, seen: false,
    };
  }
  function getP(id) {
    return state.progress.get(id) || blankProgress(id);
  }
  function isUnseen(id) {
    const p = getP(id);
    return !p.seen && p.stage === "new";
  }
  function isDue(id, now) {
    const p = getP(id);
    return p.seen && p.due <= now;
  }
  function isKnown(id) {
    const p = getP(id);
    return p.seen && p.reps >= 1;
  }
  function isWellReviewed(id) {
    const p = getP(id);
    return p && p.interval >= 7 && p.reps >= 3;
  }
  function applyResult(id, correct) {
    const p = { ...getP(id) };
    const now = Date.now();
    p.last = now;
    p.seen = true;
    if (!correct) {
      p.lapses += 1;
      p.streak = 0;
      p.ease = Math.max(1.3, (p.ease || 2.5) - 0.2);
      p.interval = 0;
      const wait = p.lapses >= 3 ? 4 * 60 * 60 * 1000 : 10 * 60 * 60 * 1000;
      p.due = now + wait;
      p.stage = p.reps === 0 ? "learning" : "relearn";
    } else {
      p.streak += 1;
      p.reps += 1;
      if (p.stage === "new" || p.stage === "learning" || p.stage === "relearn" || p.interval === 0) {
        p.interval = 1;
        p.stage = "review";
      } else {
        p.ease = Math.min(2.8, (p.ease || 2.5) + 0.08);
        p.interval = Math.max(2, Math.round(p.interval * p.ease));
      }
      p.due = now + p.interval * DAY;
      if (p.interval >= 7 && p.reps >= 3) p.stage = "known";
    }
    return p;
  }

  /* ---------- Feedback queue ---------- */
  async function postForm(topic, message) {
    const body = new URLSearchParams();
    body.set(FORM_TOPIC, topic);
    body.set(FORM_MSG, message);
    await fetch(FORM_ACTION, {
      method: "POST",
      mode: "no-cors",
      body,
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
    });
  }
  async function flushOutbox() {
    if (!navigator.onLine) return;
    const items = state.outbox.slice();
    for (const item of items) {
      try {
        await postForm(item.topic, item.message);
        await removeOutbox(item.id);
      } catch {
        /* stay queued */
      }
    }
  }
  async function queueFeedback(topic, message) {
    const item = { id: uid(), topic, message, created: Date.now() };
    if (navigator.onLine) {
      try {
        await postForm(topic, message);
        return "sent";
      } catch {
        await addOutbox(item);
        return "queued";
      }
    }
    await addOutbox(item);
    return "queued";
  }

  /* ---------- Anonymous weekly usage (wrong typed answers only; no name, location, or device info) ---------- */
  const GAME_KEYS = ["cloze", "rewrite", "listen", "collocate", "family", "spot", "challenge"];
  function emptyAcc() {
    const acc = {};
    for (const k of GAME_KEYS) acc[k] = { ok: 0, n: 0 };
    return acc;
  }
  function blankUsage() {
    return {
      anchor: 0,
      lastSent: 0,
      days: [],
      minutes: [],
      tod: { morning: 0, afternoon: 0, evening: 0, night: 0 },
      runsCompleted: 0,
      runsQuit: 0,
      quitAt: {},
      accCat: { formal: { ok: 0, n: 0 }, bio: { ok: 0, n: 0 }, food: { ok: 0, n: 0 } },
      accGame: emptyAcc(),
      missed: {},
      taps: { thai: 0, hint: 0, listen: 0 },
      afterWrong: { n: 0, fixed: 0, revealed: 0 },
      challengePass: 0,
      challengeTry: 0,
      openRun: null,
    };
  }
  function timeBucket(d = new Date()) {
    const h = d.getHours();
    if (h >= 5 && h < 12) return "morning";
    if (h >= 12 && h < 17) return "afternoon";
    if (h >= 17 && h < 21) return "evening";
    return "night";
  }
  function pct(ok, n) {
    return n ? Math.round((ok / n) * 100) : 0;
  }
  async function loadUsage() {
    const wl = await getMeta("wrongLog");
    state.wrongLog = Array.isArray(wl) ? wl : [];
    state.lastDone = (await getMeta("lastDone")) || "";
    const saved = await getMeta("usage");
    state.usage = saved && typeof saved === "object" ? { ...blankUsage(), ...saved } : blankUsage();
    if (!state.usage.accGame || !state.usage.accCat) state.usage = { ...blankUsage(), ...state.usage, accGame: state.usage.accGame || emptyAcc(), accCat: state.usage.accCat || blankUsage().accCat };
    if (!state.usage.afterWrong) state.usage.afterWrong = { n: 0, fixed: 0, revealed: 0 };
    if (!state.usage.anchor) {
      state.usage.anchor = Date.now();
      await saveUsage();
    }
  }
  async function saveUsage() {
    await setMeta("usage", state.usage);
  }
  function cloneData(x) {
    return JSON.parse(JSON.stringify(x));
  }
  async function ensureDailySnapshot() {
    const today = todayKey();
    const snap = await getMeta("dailySnapshot");
    if (snap && snap.date === today && Array.isArray(snap.progress) && snap.usageBaseline) return;
    await setMeta("dailySnapshot", {
      date: today,
      progress: [...state.progress.values()].map((row) => cloneData(row)),
      usageBaseline: cloneData(state.usage),
    });
  }
  async function refreshUsageBaseline() {
    const today = todayKey();
    const snap = await getMeta("dailySnapshot");
    if (!snap || snap.date !== today) return;
    snap.usageBaseline = cloneData(state.usage);
    await setMeta("dailySnapshot", snap);
  }
  function stageCounts() {
    let neu = 0, learning = 0, mastered = 0;
    for (const w of state.words) {
      const p = getP(w.id);
      if (!p.seen || p.stage === "new") neu += 1;
      else if (p.stage === "known" || (p.interval >= 7 && p.reps >= 3)) mastered += 1;
      else learning += 1;
    }
    return { new: neu, learning, mastered };
  }
  function buildWeeklyPayload() {
    const u = state.usage;
    const accOut = (obj, keys) => {
      const out = {};
      for (const k of keys) {
        const row = obj[k] || { ok: 0, n: 0 };
        out[k] = { ok: row.ok || 0, n: row.n || 0, pct: pct(row.ok, row.n) };
      }
      return out;
    };
    const missed = Object.entries(u.missed || {})
      .map(([id, n]) => {
        const w = state.byId.get(id);
        return { id, w: w ? w.word : id, n };
      })
      .sort((a, b) => b.n - a.n || a.id.localeCompare(b.id))
      .slice(0, 10);
    return {
      v: 1,
      from: todayKey(new Date(u.anchor || Date.now())),
      to: todayKey(),
      daysPlayed: (u.days || []).length,
      minutesPerRun: (u.minutes || []).map((m) => Math.round(m * 10) / 10),
      tod: u.tod,
      runs: { completed: u.runsCompleted || 0, quit: u.runsQuit || 0, quitAt: u.quitAt || {} },
      accCat: accOut(u.accCat, ["formal", "bio", "food"]),
      accGame: accOut(u.accGame, GAME_KEYS),
      stages: stageCounts(),
      missed,
      taps: u.taps,
      afterWrong: u.afterWrong || { n: 0, fixed: 0, revealed: 0 },
      // Typed wrong answers since this week's start (approved by ภัส 1 Dec 2026, น้ำ told). Full list; sendSummary() splits it into rows of 150 (ภัส chose option 3, 1 Dec 2026).
      wrongTyped: (state.wrongLog || [])
        .filter((x) => x.d >= todayKey(new Date(u.anchor || Date.now())))
        .map((x) => [x.d, x.id, x.game, x.typed, x.want]),
      challenge: { pass: u.challengePass || 0, try: u.challengeTry || 0 },
    };
  }
  // Send a summary as one or more form rows: 150 wrong answers per row so each cell stays far under Google Sheets' 50,000-character limit.
  // Every row of one send shares "sid" and carries "part": [i, total]; only part 1 has the other numbers.
  const WRONG_CHUNK = 150;
  async function sendSummary(payload) {
    const all = payload.wrongTyped || [];
    const total = Math.max(1, Math.ceil(all.length / WRONG_CHUNK));
    const sid = uid();
    let allSent = true;
    for (let i = 0; i < total; i++) {
      const chunk = all.slice(i * WRONG_CHUNK, (i + 1) * WRONG_CHUNK);
      const head = { v: payload.v, from: payload.from, to: payload.to, sid, part: [i + 1, total] };
      if (payload.manual) head.manual = true;
      const msg = i === 0 ? { ...payload, ...head, wrongTyped: chunk } : { ...head, wrongTyped: chunk };
      const res = await queueFeedback("สรุปรายสัปดาห์", JSON.stringify(msg));
      if (res !== "sent") allSent = false;
    }
    return allSent ? "sent" : "queued";
  }
  function resetWeekCounters(keepAnchor) {
    const lastSent = state.usage.lastSent;
    const next = blankUsage();
    next.anchor = keepAnchor;
    next.lastSent = lastSent;
    state.usage = next;
  }
  async function maybeSendWeekly() {
    const u = state.usage;
    const start = u.lastSent || u.anchor;
    if (!start || Date.now() - start < 7 * DAY) return false;
    const payload = buildWeeklyPayload();
    await sendSummary(payload);
    const now = Date.now();
    resetWeekCounters(now);
    state.usage.lastSent = now;
    state.usage.anchor = now;
    await saveUsage();
    return true;
  }
  function quitLabel() {
    const run = state.run;
    if (!run) return "unknown";
    const step = run.steps[run.index];
    if (state.game && state.game.kind === "challenge") return "challenge";
    if (!step) return "unknown";
    if (step.type === "game") return step.game || "game";
    if (step.type === "challenge-start" || step.type === "challenge") return "challenge";
    return step.type;
  }
  async function rememberOpenRun() {
    const run = state.run;
    if (!run || run.usageClosed) return;
    state.usage.openRun = { startedAt: run.startedAt, lastActive: Date.now(), at: quitLabel() };
    await saveUsage();
  }
  async function finishRun(kind) {
    const run = state.run;
    if (!run || run.usageClosed) return;
    run.usageClosed = true;
    const u = state.usage;
    const day = run.date || todayKey();
    if (!u.days.includes(day)) u.days.push(day);
    const end = Date.now();
    const minutes = Math.max(0, (end - (run.startedAt || end)) / 60000);
    u.minutes.push(Math.round(minutes * 10) / 10);
    u.tod[timeBucket(new Date(run.startedAt || end))] = (u.tod[timeBucket(new Date(run.startedAt || end))] || 0) + 1;
    if (kind === "completed") { u.runsCompleted += 1; state.lastDone = day; await setMeta("lastDone", day); }
    else {
      u.runsQuit += 1;
      const at = quitLabel();
      u.quitAt[at] = (u.quitAt[at] || 0) + 1;
    }
    if (run.challengeTries > 0) {
      u.challengeTry += 1;
      if (run.challengeStreak >= 3) u.challengePass += 1;
    }
    u.openRun = null;
    await saveUsage();
  }
  async function closeDanglingRun() {
    const open = state.usage && state.usage.openRun;
    if (!open) return;
    const u = state.usage;
    const day = todayKey(new Date(open.startedAt || Date.now()));
    if (!u.days.includes(day)) u.days.push(day);
    const minutes = Math.max(0, ((open.lastActive || open.startedAt) - (open.startedAt || 0)) / 60000);
    u.minutes.push(Math.round(minutes * 10) / 10);
    const when = new Date(open.startedAt || Date.now());
    u.tod[timeBucket(when)] = (u.tod[timeBucket(when)] || 0) + 1;
    u.runsQuit += 1;
    const at = open.at || "unknown";
    u.quitAt[at] = (u.quitAt[at] || 0) + 1;
    u.openRun = null;
    await saveUsage();
  }
  async function trackAnswer(word, correct, game) {
    const u = state.usage;
    if (word && word.category && u.accCat[word.category]) {
      u.accCat[word.category].n += 1;
      if (correct) u.accCat[word.category].ok += 1;
    }
    const key = GAME_KEYS.includes(game) ? game : null;
    if (key) {
      u.accGame[key].n += 1;
      if (correct) u.accGame[key].ok += 1;
    }
    if (!correct && word) u.missed[word.id] = (u.missed[word.id] || 0) + 1;
    await saveUsage();
  }
  async function trackTap(kind) {
    if (!state.usage || !state.usage.taps) return;
    if (kind in state.usage.taps) state.usage.taps[kind] += 1;
    await saveUsage();
  }
  async function resetAllLocalData() {
    clearReviewSeen();
    const db = await openDb();
    const tx = db.transaction(["progress", "meta"], "readwrite");
    tx.objectStore("progress").clear();
    tx.objectStore("meta").delete("usage");
    tx.objectStore("meta").delete("dailySnapshot");
    tx.objectStore("meta").delete("wrongLog");
    tx.objectStore("meta").delete("lastDone");
    state.lastDone = "";
    await txDone(tx);
    state.wrongLog = [];
    const weekly = (state.outbox || []).filter((x) => x.topic === "สรุปรายสัปดาห์");
    for (const item of weekly) await removeOutbox(item.id);
    state.progress = new Map();
    state.usage = blankUsage();
    state.usage.anchor = Date.now();
    await saveUsage();
    await deleteMeta("dailySnapshot");
    await ensureDailySnapshot();
    state.run = null;
    state.flash = "ลบความคืบหน้าบนเครื่องนี้แล้ว คำทั้งหมดกลับไปเป็นคำใหม่";
  }
  async function resetToday() {
    clearReviewSeen();
    const today = todayKey();
    const snap = await getMeta("dailySnapshot");
    state.run = null;
    state.game = null;
    state.lastDone = ""; state.extraOk = false;
    await setMeta("lastDone", "");
    if (!snap || snap.date !== today || !Array.isArray(snap.progress)) {
      if (state.usage) {
        state.usage.openRun = null;
        await saveUsage();
      }
      state.flash = "ยังไม่มีจุดเริ่มของวันนี้ จึงยกเลิกได้แค่รอบที่เปิดอยู่  ความคืบหน้าก่อนหน้ายังอยู่";
      return;
    }
    const lastSent = state.usage.lastSent;
    const anchor = state.usage.anchor;
    const baseline = snap.usageBaseline && typeof snap.usageBaseline === "object"
      ? { ...blankUsage(), ...cloneData(snap.usageBaseline) }
      : blankUsage();
    baseline.lastSent = lastSent;
    baseline.anchor = anchor;
    baseline.openRun = null;
    state.usage = baseline;
    await saveUsage();
    const rows = snap.progress.filter((r) => r && r.id).map((r) => cloneData(r));
    const db = await openDb();
    const tx = db.transaction("progress", "readwrite");
    tx.objectStore("progress").clear();
    for (const row of rows) tx.objectStore("progress").put(row);
    await txDone(tx);
    const map = new Map();
    for (const row of rows) map.set(row.id, row);
    state.progress = map;
    state.flash = "ยกเลิกกิจกรรมของวันนี้แล้ว  คำกลับไปเป็นสภาพตอนต้นวัน และรอบวันนี้เริ่มใหม่ได้";
  }

  /* ---------- Diagrams ---------- */
  const ink = "#F3EFE6";
  const mute = "#A8B0C0";
  const teal = "#2F8F8A";
  const amber = "#E2B86A";
  function diagrams(id) {
    const map = {
      opsonisation: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg"><circle cx="90" cy="70" r="22" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="90" cy="70" r="32" fill="none" stroke="${teal}" stroke-width="2" stroke-dasharray="4 4"/><text x="90" y="18" text-anchor="middle" fill="${mute}" font-size="11">เชื้อ+เคลือบ</text><path d="M150 70 L190 70" stroke="${amber}" stroke-width="2"/><ellipse cx="250" cy="70" rx="36" ry="28" fill="none" stroke="${ink}" stroke-width="2"/><text x="250" y="18" text-anchor="middle" fill="${mute}" font-size="11">เซลล์กินเชื้อ</text></svg>`,
      phagocytosis: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg"><path d="M70 40 C40 40 30 70 50 95 C80 120 160 110 180 80 C200 50 160 28 120 32 C100 20 85 28 70 40Z" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="168" cy="78" r="12" fill="none" stroke="${teal}" stroke-width="2"/><text x="160" y="20" text-anchor="middle" fill="${mute}" font-size="11">เซลล์กลืนกินเชื้อ</text></svg>`,
      "antigen-presentation": `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg"><ellipse cx="90" cy="72" rx="40" ry="30" fill="none" stroke="${ink}" stroke-width="2"/><rect x="118" y="50" width="16" height="28" rx="3" fill="none" stroke="${teal}" stroke-width="2"/><circle cx="240" cy="72" r="24" fill="none" stroke="${ink}" stroke-width="2"/><text x="90" y="20" text-anchor="middle" fill="${mute}" font-size="11">เซลล์นำเสนอ</text><text x="240" y="20" text-anchor="middle" fill="${mute}" font-size="11">ทีเซลล์</text></svg>`,
      transpiration: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg"><path d="M160 110 C160 70 90 70 80 40 C130 50 150 20 160 8 C170 20 190 50 240 40 C230 70 160 70 160 110Z" fill="none" stroke="${teal}" stroke-width="2"/><path d="M120 36 L112 14 M160 20 L160 4 M200 36 L208 14" stroke="${amber}" stroke-width="2" stroke-linecap="round"/><text x="160" y="126" text-anchor="middle" fill="${mute}" font-size="11">ไอน้ำออกจากใบ</text></svg>`,
      stomata: `<svg viewBox="0 0 320 110" xmlns="http://www.w3.org/2000/svg"><ellipse cx="130" cy="55" rx="36" ry="18" fill="none" stroke="${ink}" stroke-width="2"/><ellipse cx="190" cy="55" rx="36" ry="18" fill="none" stroke="${ink}" stroke-width="2"/><ellipse cx="160" cy="55" rx="10" ry="22" fill="none" stroke="${teal}" stroke-width="2"/><text x="160" y="18" text-anchor="middle" fill="${mute}" font-size="11">ปากใบ (ช่องกลาง)</text></svg>`,
      meristem: `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg"><path d="M160 20 C148 40 146 60 150 90 L170 90 C174 60 172 40 160 20Z" fill="none" stroke="${ink}" stroke-width="2"/><ellipse cx="160" cy="38" rx="16" ry="12" fill="none" stroke="${teal}" stroke-width="2"/><text x="160" y="116" text-anchor="middle" fill="${mute}" font-size="11">ปลายยอดที่ยังแบ่งตัว</text></svg>`,
      "xylem-phloem": `<svg viewBox="0 0 320 130" xmlns="http://www.w3.org/2000/svg"><circle cx="160" cy="70" r="46" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="160" cy="70" r="24" fill="none" stroke="${teal}" stroke-width="2"/><text x="160" y="74" text-anchor="middle" fill="${ink}" font-size="11">ไซเลม</text><text x="160" y="28" text-anchor="middle" fill="${mute}" font-size="11">โฟลเอ็ม (วงนอก)</text></svg>`,
      cuticle: `<svg viewBox="0 0 320 110" xmlns="http://www.w3.org/2000/svg"><path d="M40 48 Q160 20 280 48" fill="none" stroke="${amber}" stroke-width="3"/><path d="M40 58 Q160 36 280 58 L280 90 Q160 70 40 90Z" fill="none" stroke="${ink}" stroke-width="2"/><text x="160" y="18" text-anchor="middle" fill="${mute}" font-size="11">ชั้นขี้ผึ้งบนผิวใบ</text></svg>`,
      mesophyll: `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><rect x="40" y="24" width="240" height="16" fill="none" stroke="${ink}" stroke-width="2"/><rect x="40" y="44" width="240" height="44" fill="none" stroke="${teal}" stroke-width="2"/><rect x="40" y="88" width="240" height="16" fill="none" stroke="${ink}" stroke-width="2"/><text x="160" y="70" text-anchor="middle" fill="${ink}" font-size="12">มีโซฟิลล์</text></svg>`,
      haemolysis: `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><circle cx="160" cy="62" r="16" fill="none" stroke="${teal}" stroke-width="2"/><circle cx="110" cy="40" r="10" fill="none" stroke="${ink}" stroke-width="1.5"/><circle cx="210" cy="44" r="10" fill="none" stroke="${ink}" stroke-width="1.5"/><text x="160" y="16" text-anchor="middle" fill="${mute}" font-size="11">โคโลนีและเม็ดเลือดที่แตก</text></svg>`,
      denaturation: `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><path d="M40 70 C60 20 90 20 110 70 C130 110 150 90 160 70" fill="none" stroke="${ink}" stroke-width="2"/><path d="M180 70 C200 30 230 110 260 40 290 90 300 60 310 70" fill="none" stroke="${amber}" stroke-width="2"/><text x="90" y="18" text-anchor="middle" fill="${mute}" font-size="11">พับตามธรรมชาติ</text><text x="250" y="18" text-anchor="middle" fill="${mute}" font-size="11">คลายตัว</text></svg>`,
      gelatinisation: `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><circle cx="70" cy="70" r="12" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="110" cy="78" r="8" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="230" cy="64" r="28" fill="none" stroke="${teal}" stroke-width="2"/><circle cx="275" cy="80" r="20" fill="none" stroke="${teal}" stroke-width="2"/><text x="160" y="20" text-anchor="middle" fill="${mute}" font-size="11">เม็ดแป้งพองเมื่อร้อน</text></svg>`,
      emulsion: `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><rect x="36" y="28" width="248" height="76" rx="10" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="90" cy="58" r="10" fill="none" stroke="${teal}" stroke-width="2"/><circle cx="140" cy="80" r="8" fill="none" stroke="${teal}" stroke-width="2"/><circle cx="190" cy="54" r="12" fill="none" stroke="${teal}" stroke-width="2"/><circle cx="240" cy="76" r="9" fill="none" stroke="${teal}" stroke-width="2"/><text x="160" y="18" text-anchor="middle" fill="${mute}" font-size="11">หยดน้ำมันในน้ำ</text></svg>`,
      coagulation: `<svg viewBox="0 0 320 120" xmlns="http://www.w3.org/2000/svg"><path d="M50 40 C90 20 110 80 150 50 C180 30 190 90 230 60 C260 40 280 90 300 70" fill="none" stroke="${teal}" stroke-width="2"/><path d="M40 80 C80 60 100 110 150 90 C190 70 210 110 270 80" fill="none" stroke="${ink}" stroke-width="2"/><text x="160" y="18" text-anchor="middle" fill="${mute}" font-size="11">โปรตีนจับกันเป็นร่างแห</text></svg>`,
    };
    return map[id] || "";
  }

  /* ---------- Run planning ---------- */
  // Mixed new words per day (ภัส 1 Dec 2026): about half formal, rest split bio/food; e.g. 8 -> 4/2/2.
  function newQuota(n, unseen) {
    const f = Math.ceil(n / 2), b = Math.ceil((n - f) / 2);
    const q = { formal: f, bio: b, food: n - f - b };
    let spare = 0;
    for (const c of CAT_ORDER) { const t = Math.min(q[c], unseen[c]); spare += q[c] - t; q[c] = t; }
    for (const c of CAT_ORDER) { const t = Math.min(spare, unseen[c] - q[c]); q[c] += t; spare -= t; }
    return q;
  }
  function wordsByCat(cat) {
    return state.words.filter((w) => w.category === cat);
  }
  function planRun() {
    const now = Date.now();
    const due = state.words.filter((w) => isDue(w.id, now));
    due.sort((a, b) => {
      const pa = getP(a.id), pb = getP(b.id);
      return (pa.interval - pb.interval) || (pb.lapses - pa.lapses) || (pa.due - pb.due);
    });
    const reviews = due.slice(0, 16);
    let newTarget = 6;
    if (reviews.length > 14) newTarget = 5;
    else if (reviews.length < 6) newTarget = 8;
    const usedGroups = new Set();
    const newWords = [];
    const unseenN = { formal: 0, bio: 0, food: 0 };
    for (const w of state.words) if (isUnseen(w.id)) unseenN[w.category]++;
    const quota = newQuota(newTarget, unseenN);
    const addFrom = (cat, limit) => {
      for (const w of wordsByCat(cat).filter((x) => isUnseen(x.id))) {
        if (limit <= 0 || newWords.length >= newTarget) break;
        if (newWords.some((n) => n.id === w.id)) continue;
        if (w.related && usedGroups.has(w.related)) continue;
        newWords.push(w); limit--;
        if (w.related) usedGroups.add(w.related);
      }
    };
    for (const cat of CAT_ORDER) addFrom(cat, quota[cat]);
    for (const cat of CAT_ORDER) addFrom(cat, newTarget); // fill gaps left by related-word skips
    const known = state.words.filter((w) => isKnown(w.id) && !newWords.some((n) => n.id === w.id));
    const warmupPairs = known.length >= 4 ? shuffle(known).slice(0, Math.min(6, known.length)) : [];
    const steps = [];
    if (warmupPairs.length >= 4) steps.push({ type: "warmup", words: warmupPairs, seconds: 90 }); // 90s per น้ำ's request 1 Dec 2026
    for (const w of newWords) steps.push({ type: "teach", wordId: w.id });
    const gameWords = shuffle([...newWords, ...reviews]);
    let prevType = "";
    for (const w of gameWords) {
      const type = pickGameType(w, prevType);
      prevType = type;
      steps.push(makeGameStep(type, w));
    }
    const challengePool = shuffle([...newWords, ...reviews.slice(0, 8)]);
    if (challengePool.length) steps.push({ type: "challenge-start", pool: challengePool.map((w) => w.id) });
    steps.push({ type: "done" });
    return {
      date: todayKey(),
      startedAt: Date.now(),
      newIds: newWords.map((w) => w.id),
      reviewIds: reviews.map((w) => w.id),
      steps,
      index: 0,
      results: [],
      challengeStreak: 0,
      challengeTries: 0,
      warmupFinished: 0,
      warmupTotal: warmupPairs.length,
      requeued: new Set(),
    };
  }
  function pickGameType(word, prev) {
    const types = [];
    if (word.informal || word.paraphrase) types.push("rewrite", "spot");
    types.push("cloze", "listen");
    if (word.collocation) types.push("collocate");
    if ((word.family && word.family.length >= 2) || word.familyPrompt) types.push("family");
    const pool = types.filter((t) => t !== prev);
    const use = pool.length ? pool : types;
    if (word.category === "formal" && use.includes("rewrite") && Math.random() < 0.45) return "rewrite";
    return use[Math.floor(Math.random() * use.length)];
  }
  function makeGameStep(type, word) {
    const step = { type: "game", game: type, wordId: word.id, timed: false };
    if (type === "collocate" && isWellReviewed(word.id)) {
      step.timed = true;
      step.seconds = 40;
    }
    return step;
  }
  function countsForHome() {
    const now = Date.now();
    const due = state.words.filter((w) => isDue(w.id, now));
    const unseen = { formal: 0, bio: 0, food: 0 };
    for (const w of state.words) if (isUnseen(w.id)) unseen[w.category]++;
    const reviewN = Math.min(16, due.length);
    let newN = 6;
    if (reviewN > 14) newN = 5;
    else if (reviewN < 6) newN = 8;
    newN = Math.min(newN, CAT_ORDER.reduce((n, c) => n + unseen[c], 0));
    const dueBy = { formal: 0, bio: 0, food: 0 };
    for (const w of due.slice(0, reviewN)) dueBy[w.category]++;
    const newBy = newQuota(newN, unseen);
    const byCat = {};
    for (const c of CAT_ORDER) byCat[c] = { review: dueBy[c], neu: newBy[c], total: dueBy[c] + newBy[c] };
    return { due: due.length, unseen, reviewN, newN, byCat };
  }

  /* ---------- View chrome ---------- */
  function topbar({ left = "", right = "", brand = "รอบวันนี้" } = {}) {
    return `<div class="topbar"><div class="left">${left}</div><div class="brand">${esc(brand)}</div><div class="right">${right}</div></div>`;
  }
  function backBtn(label, action) {
    return `<button class="linkish" data-act="${esc(action)}">${esc(label)}</button>`;
  }
  function progressBar(ratio, label, value) {
    const pct = Math.round(Math.max(0, Math.min(1, ratio)) * 100);
    return `<div class="progress-label"><span class="lbl">${esc(label)}</span><span class="val">${esc(value)}</span></div>
      <div class="track" aria-hidden="true"><span style="width:${pct}%"></span></div>`;
  }
  function listenBtn(text, label = "ฟัง") {
    return `<button type="button" class="listen" data-speak="${esc(text)}">${speakerSvg()}${esc(label)}</button>`;
  }
  function ringSvg(ratio) {
    const r = 30, c = 2 * Math.PI * r;
    const off = c * (1 - Math.max(0, Math.min(1, ratio)));
    return `<svg viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="${r}" fill="none" stroke="#3A455C" stroke-width="8"/><circle cx="36" cy="36" r="${r}" fill="none" stroke="#7EBEA8" stroke-width="8" stroke-linecap="round" stroke-dasharray="${c}" stroke-dashoffset="${off}"/></svg>`;
  }
  function stepInfo() {
    const run = state.run;
    if (!run) return { i: 0, n: 0 };
    const total = run.steps.filter((s) => s.type !== "done" && s.type !== "challenge-start").length;
    const done = Math.min(run.index, total);
    return { i: done, n: total };
  }

  function renderHome() {
    const plan = countsForHome();
    const ratio = plan.reviewN + plan.newN === 0 ? 0 : plan.reviewN / Math.max(1, plan.reviewN + plan.newN);
    const rows = CAT_ORDER.map((c, idx) => {
      const row = plan.byCat[c];
      const hint = row.total ? `${row.review} ทบทวน · ${row.neu} คำใหม่` : "ยังไม่มีในรอบนี้";
      return `<li class="${idx === 0 ? "on" : ""}"><div class="num">${idx + 1}</div><div class="body"><div class="title">${esc(CAT_TH[c])}  ${row.total} คำ</div><div class="hint">${idx === 0 ? "เริ่มที่นี่ก่อน" : esc(hint)}</div></div></li>`;
    }).join("");
    const canStart = plan.reviewN + plan.newN > 0;
    if (state.lastDone === todayKey() && !state.extraOk) {
      $app().innerHTML = `
      ${topbar({ brand: "" })}
      <h1>วันนี้ครบแล้ว</h1>
      <p class="sub">เก่งมาก พรุ่งนี้มีคำใหม่กับคำทบทวนรอให้</p>
      <div class="card"><p class="muted">ถ้ายังอยากเล่นต่อ กดเล่นเพิ่มได้ ไม่บังคับ</p></div>
      <button class="btn ghost" data-act="play-extra" ${canStart ? "" : "disabled"}>${canStart ? "เล่นเพิ่ม" : "วันนี้ไม่มีคำเหลือแล้ว"}</button>
      ${state.flash ? `<p class="foot-note">${esc(state.flash)}</p>` : ""}
      <div class="nav-row">
        <button type="button" data-act="weak">คำที่ยังไม่แม่น</button>
        <button type="button" data-act="feedback">ขอ / ติชม</button>
        <button type="button" data-act="install">วิธีติดตั้ง</button>
        <button type="button" data-act="backup">สำรองข้อมูล</button>
        <button type="button" data-act="settings">ตั้งค่า</button>
      </div>`;
      if (state.flash) state.flash = "";
      return;
    }
    $app().innerHTML = `
      ${topbar({ brand: "" })}
      <h1>${state.extraOk ? "เล่นเพิ่ม" : "รอบวันนี้"}</h1>
      <p class="sub">ประมาณ 15–20 นาที · ส่วนใหญ่เป็นทบทวน</p>
      <div class="card"><div class="ring-row">
        <div class="ring">${ringSvg(ratio)}</div>
        <div class="plan-lines">
          <p class="amber">แผนรอบนี้</p>
          <p class="big">ทบทวน ${plan.reviewN} คำ</p>
          <p class="big">คำใหม่ ${plan.newN} คำ  (ไม่เกิน 5–8)</p>
          <p class="muted">ส่วนใหญ่เป็นทบทวน</p>
        </div>
      </div></div>
      <ul class="steps">${rows}</ul>
      <button class="btn" data-act="start" ${canStart ? "" : "disabled"}>${canStart ? "เริ่มรอบ 15 นาที" : "ยังไม่มีคำในรอบนี้"}</button>
      ${state.flash ? `<p class="foot-note">${esc(state.flash)}</p>` : `<p class="foot-note">ไม่ต้องทำทุกวันติดกัน ก็กลับมาทบทวนได้</p>`}
      <div class="nav-row">
        <button type="button" data-act="weak">คำที่ยังไม่แม่น</button>
        <button type="button" data-act="feedback">ขอ / ติชม</button>
        <button type="button" data-act="install">วิธีติดตั้ง</button>
        <button type="button" data-act="backup">สำรองข้อมูล</button>
        <button type="button" data-act="settings">ตั้งค่า</button>
      </div>`;
    if (state.flash) state.flash = "";
  }

  function tileClass(t, g) {
    if (t.state === "ok") return "ok used";
    if (t.state === "bad") return "bad";
    if (g.selected && g.selected.key === t.key) return "sel";
    return "";
  }
  function renderWarmup() {
    const g = state.game;
    const left = Math.max(0, g.remaining);
    $app().innerHTML = `
      ${topbar({ left: backBtn("ออก", "abort"), right: `<span class="timer ${left <= 10 ? "warn" : ""}">เหลือ ${left} วินาที</span>` })}
      <h1 class="tight">อุ่นเครื่อง</h1>
      <p class="sub">จับคู่คำกับความหมายของคำที่เคยเจอแล้ว  หมดเวลาไม่ถือว่าแพ้</p>
      ${progressBar(g.matched / g.pairs.length, `จับคู่ได้ ${g.matched} จาก ${g.pairs.length}`, `${g.matched} / ${g.pairs.length}`)}
      <div style="height:10px"></div>
      <div class="match">${g.tiles.map((t) => `<button type="button" data-tile="${t.key}" class="${tileClass(t, g)}">${esc(t.label)}</button>`).join("")}</div>
      <p class="foot-note">แตะด้านหนึ่ง แล้วแตะคู่ของมัน</p>`;
  }

  function bindReportNote() {
    const el = document.getElementById("report-note");
    if (!el) return;
    el.addEventListener("input", () => { state.reportNote = el.value; });
  }
  function reportBlock(word) {
    if (!word) return "";
    const open = state.reportFor === word.id;
    if (!open) {
      return `<button type="button" class="report-btn" data-act="report-open" data-word="${esc(word.id)}">แจ้งคำนี้ผิด</button>`;
    }
    return `<div class="card report-card" id="report-box">
      <p class="kicker">แจ้งคำนี้ผิด</p>
      <p class="meta-line" style="margin-bottom:8px">${esc(word.word)} · ${esc(word.id)}</p>
      <textarea class="field" id="report-note" placeholder="หมายเหตุเพิ่มเติม (ไม่บังคับ)…">${esc(state.reportNote || "")}</textarea>
      <button class="btn" data-act="report-send" data-word="${esc(word.id)}">ส่งการแจ้ง</button>
      <button class="btn ghost" data-act="report-cancel">ยกเลิก</button>
    </div>`;
  }

  function renderTeach(word, pos, total) {
    const src = word.category === "formal" ? "คำทางการ" : word.source;
    const pic = word.picture !== "none" && word.pictureId ? diagrams(word.pictureId) : "";
    const thaiOpen = state.revealThai;
    const hintOpen = state.revealHint;
    $app().innerHTML = `
      ${topbar({ left: backBtn("ออก", "abort"), right: `<span class="meta-chip">คำใหม่ ${pos} จาก ${total}</span>` })}
      <p class="sub" style="margin-bottom:8px">${esc(src)} · ครั้งแรก</p>
      <div class="word-row">
        <h1 class="word">${esc(word.word)}</h1>
        ${listenBtn(word.word)}
      </div>
      ${word.pronunciation ? `<p class="pron">${esc(word.pronunciation)}</p>` : ""}
      <div class="card"><p class="kicker">ความหมาย</p><p style="margin:0;font-weight:500">${esc(word.definition)}</p></div>
      <button type="button" class="reveal ${thaiOpen ? "open" : ""}" data-act="thai">${thaiOpen ? `<span class="lab">คำแปลไทย</span><span class="body">${esc(word.thai || "—")}</span>` : "ดูคำแปลไทย"}</button>
      <button type="button" class="reveal ${hintOpen ? "open" : ""}" data-act="hint">${hintOpen ? `<span class="lab">ช่วยจำ</span><span class="body">${esc(word.hint)}</span>` : "ดูวิธีช่วยจำ"}</button>
      ${pic ? `<div class="diagram">${pic}</div>` : ""}
      <div class="card">
        <p class="kicker">${word.category === "formal" ? "ประโยคตัวอย่าง" : "ประโยคจากวิชา (ตัวอย่าง)"}</p>
        <p style="margin:0 0 8px;font-weight:500">${esc(word.example)}</p>
        <p class="meta-line">คำคู่: ${esc(word.collocation)}</p>
        ${word.family && word.family.length ? `<div class="chip-row">${word.family.map((f) => `<span class="chip">${esc(f)}</span>`).join("")}</div>` : ""}
      </div>
      <p class="sub" style="margin:4px 0 8px">แต่งประโยคสั้น ๆ  (หลังดูตัวอย่างแล้ว)</p>
      <textarea class="field" id="sentence" placeholder="พิมพ์ประโยคสั้น ๆ…">${esc(state.draftSentence)}</textarea>
      <button class="btn" data-act="next-teach">ต่อคำถัดไป</button>
      ${reportBlock(word)}`;
    const ta = document.getElementById("sentence");
    if (ta) ta.addEventListener("input", () => { state.draftSentence = ta.value; });
    bindReportNote();
  }

  function clozeMarkup(sentence, answer) {
    const re = new RegExp(`(\\b${escapeRe(answer)}\\b)`, "i");
    const m = sentence.match(re);
    if (!m) return esc(sentence) + ` <span class="blank">&nbsp;</span>`;
    const i = m.index;
    return esc(sentence.slice(0, i)) + `<span class="blank">&nbsp;</span>` + esc(sentence.slice(i + m[0].length));
  }
  function rewriteMarkup(sentence, phrase) {
    const re = new RegExp(escapeRe(phrase), "i");
    const m = sentence.match(re);
    if (!m) return esc(sentence);
    const i = m.index;
    return esc(sentence.slice(0, i)) + `<span class="mark">${esc(m[0])}</span>` + esc(sentence.slice(i + m[0].length));
  }
  function spotMarkup(sentence, phrase, selected) {
    const re = new RegExp(`(${escapeRe(phrase)})`, "i");
    const parts = sentence.split(re);
    return parts.map((part, idx) => {
      if (!part) return "";
      if (idx % 2 === 1) {
        const sel = selected === "__target__" ? "sel" : "";
        return `<span class="tappable ${sel}" data-spot="__target__">${esc(part)}</span>`;
      }
      return part.split(/(\s+)/).map((tok) => {
        if (/^\s+$/.test(tok) || !tok) return esc(tok);
        const clean = tok.replace(/[.,;:!?]/g, "");
        if (!clean) return esc(tok);
        const sel = selected === clean ? "sel" : "";
        return `<span class="tappable ${sel}" data-spot="${esc(clean)}">${esc(tok)}</span>`;
      }).join("");
    }).join("");
  }
  function rewriteSentence(word) {
    if (word.informal) {
      const ans = word.clozeAnswer || word.word;
      const re = new RegExp(`\\b${escapeRe(ans)}\\b`, "i");
      if (re.test(word.example)) return word.example.replace(re, word.informal);
      return `The work was ${word.informal}.`;
    }
    return `This is also called ${word.paraphrase}.`;
  }

  function renderGame() {
    const run = state.run;
    const step = run.steps[run.index];
    const word = state.byId.get(step.wordId);
    const g = state.game;
    const info = stepInfo();
    const remainingLabel = step.timed && g && typeof g.remaining === "number"
      ? `<span class="timer ${g.remaining <= 10 ? "warn" : ""}">เหลือ ${g.remaining} วินาที</span>`
      : "";
    const head = topbar({
      left: backBtn("ออก", "abort"),
      right: remainingLabel || `<span class="meta-chip">ข้อ ${Math.min(info.i + 1, info.n)} จาก ${info.n} ในรอบนี้</span>`,
    });
    const bar = progressBar(info.i / Math.max(1, info.n), `ข้อ ${Math.min(info.i + 1, info.n)} จาก ${info.n} ในรอบนี้`, `${Math.min(info.i + 1, info.n)} / ${info.n}`);
    const cat = `${CAT_TH[word.category]}${word.source && word.category !== "formal" ? " · " + word.source : ""}`;
    let body = "";
    if (step.game === "cloze") {
      body = `<p class="sub" style="margin-bottom:8px">${esc(cat)} · เติมคำในประโยค</p>
        <h1 class="tight">เติมคำในช่องว่าง</h1>
        <p class="prompt">${clozeMarkup(word.example, word.clozeAnswer || word.word)}</p>
        <input class="field" id="answer" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="พิมพ์คำที่นึกได้…" />
        <button class="btn" data-act="check">ตรวจคำ</button>`;
    } else if (step.game === "listen") {
      body = `<p class="sub" style="margin-bottom:8px">แบบฟังแบบ IELTS</p>
        <h1 class="tight">ฟังแล้วเติมคำ</h1>
        <p class="sub">เติมไม่เกิน 2 คำ</p>
        <div class="card" style="display:flex;gap:12px;align-items:center">
          ${listenBtn(word.example, "")}
          <div><div style="font-weight:650">ฟังบรรยายสั้น ๆ อีกครั้ง</div><div class="meta-line">คลิปเดียว ไม่ใช่ข้อสอบเต็มชุด</div></div>
        </div>
        <p class="prompt">${clozeMarkup(word.example, word.clozeAnswer || word.word)}</p>
        <input class="field" id="answer" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="พิมพ์คำที่นึกได้…" />
        <button class="btn" data-act="check">ตรวจคำ</button>
        <p class="foot-note">นึกคำก่อน แล้วค่อยแตะฟังซ้ำได้</p>`;
    } else if (step.game === "rewrite") {
      const phrase = word.informal || word.paraphrase;
      body = `<p class="sub" style="margin-bottom:8px">เปลี่ยนเป็นคำเดียว</p>
        <h1 class="tight">เปลี่ยนเป็นคำเดียว</h1>
        <p class="sub">แทนวลีที่ขีดเส้นด้วยคำทางการคำเดียว</p>
        <p class="prompt">${rewriteMarkup(rewriteSentence(word), phrase)}</p>
        <input class="field" id="answer" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="พิมพ์คำเดียว…" />
        <p class="sub">อย่าตอบเป็นประโยคอธิบายยาว  ให้หาคำเดียว</p>
        <button class="btn" data-act="check">ตรวจคำ</button>
        <p class="foot-note">แบบเดียวกับที่ต้องถอดความในงานเขียน</p>`;
    } else if (step.game === "spot") {
      const phrase = word.informal || word.paraphrase;
      body = `<p class="sub" style="margin-bottom:8px">จับคำที่ไม่เหมาะ</p>
        <h1 class="tight">จับคำที่ไม่เหมาะ</h1>
        <p class="sub">แตะส่วนที่อ่อนหรือไม่เป็นทางการ แล้วพิมพ์คำที่ถูก</p>
        <p class="prompt">${spotMarkup(rewriteSentence(word), phrase, g && g.spot)}</p>
        <input class="field" id="answer" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="พิมพ์คำที่ควรใช้…" />
        <button class="btn" data-act="check">ตรวจคำ</button>`;
    } else if (step.game === "collocate") {
      body = `<p class="sub" style="margin-bottom:8px">คำที่มักอยู่ด้วยกัน</p>
        <h1 class="tight">เลือกคำคู่ที่ใช้ธรรมชาติ</h1>
        <p class="sub">${esc(word.word)}</p>
        <div class="choices">${g.options.map((o, i) => `<button type="button" data-choice="${i}">${esc(o)}</button>`).join("")}</div>`;
    } else if (step.game === "family") {
      body = `<p class="sub" style="margin-bottom:8px">รูปคำในครอบครัว</p>
        <h1 class="tight">เลือกหรือพิมพ์รูปที่ถูก</h1>
        <p class="prompt">${clozeMarkup(g.prompt, g.answer)}</p>
        ${g.options ? `<div class="choices">${g.options.map((o, i) => `<button type="button" data-choice="${i}">${esc(o)}</button>`).join("")}</div>` : ""}
        <input class="field" id="answer" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="พิมพ์รูปคำ…" />
        <button class="btn" data-act="check">ตรวจคำ</button>`;
    }
    $app().innerHTML = `${head}${bar}<div style="height:14px"></div>${body}${renderFeedbackBanner()}${reportBlock(word)}`;
    const input = document.getElementById("answer");
    if (input) {
      input.value = (g && g.typed) || "";
      input.addEventListener("input", () => { if (state.game) state.game.typed = input.value; });
      input.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); checkAnswer(); } });
      if (!g || !g.checked) setTimeout(() => input.focus(), 50);
    }
    bindReportNote();
  }
  function renderFeedbackBanner() {
    const g = state.game;
    if (!g || !g.checked) return "";
    const run0 = state.run && state.run.steps[state.run.index];
    const curWord = run0 && run0.wordId ? state.byId.get(run0.wordId) : null;
    const cmp = g.confused && curWord && state.byId.get(g.confused) ? compareCard(curWord, state.byId.get(g.confused)) : "";
    if (g.correct && g.formFix) {
      return `<div class="banner form">ถูกคำแล้ว ✓ แค่ต้องเป็น ${g.formFix}</div>${cmp}<button class="btn" data-act="advance">ไปต่อ</button>`;
    }
    if (g.correct) {
      const note = g.note ? `<div class="model">${esc(g.note)}</div>` : "";
      return `<div class="banner ok">ถูกแล้ว${note}</div>${cmp}<button class="btn" data-act="advance">ไปต่อ</button>`;
    }
    if (g.timedOut) {
      return `<div class="banner info">หมดเวลาแล้ว ไม่ถือว่าแพ้<div class="model">${esc(g.model || "")}</div></div><button class="btn" data-act="advance">ไปต่อ</button>`;
    }
    // First wrong try: no model sentence (it would give the answer away). Show it after a
    // second wrong try or when she taps "ดูคำตอบ" (decided by ภัส 1 Dec 2026).
    if (g.revealed || (g.wrongCount || 0) >= 2) {
      return `<div class="banner bad">ยังไม่ถูก<div class="model">คำตอบ: ${esc(g.expected || "")}</div><div class="model">ประโยคตัวอย่าง: ${esc(g.model)}</div></div>${cmp}
      <button class="btn" data-act="advance">ไปต่อ</button>`;
    }
    const hintBtn = !g.hintShown
      ? `<button class="btn ghost" data-act="show-hint">ดูคำใบ้</button>`
      : `<div class="banner info"><span class="kicker">คำใบ้</span><div>${esc(g.hintText)}</div></div>`;
    return `<div class="banner bad">ยังไม่ถูก</div>${hintBtn}
      <button class="btn ghost" data-act="reveal-ans">ดูคำตอบ</button>
      <button class="btn" data-act="retry">ลองอีกครั้ง</button>`;
  }

  function renderChallengeStart(pool) {
    $app().innerHTML = `
      ${topbar({ right: `<span class="meta-chip">โจทย์ท้ายรอบ</span>` })}
      <h1>โจทย์ท้ายรอบนี้</h1>
      <p class="sub">ใช้คำให้ถูก 3 ข้อติดกัน จากคำในรอบวันนี้  ไม่มีแต้มหรือเหรียญ</p>
      <div class="card amber-ring"><p class="kicker">โจทย์ท้ายรอบ</p>
        <p style="margin:0;font-weight:650">ใช้คำถูก 3 ข้อติด</p>
        <p class="meta-line">${pool.length} คำที่สุ่มมาจากรอบนี้</p></div>
      <button class="btn" data-act="challenge-go">เริ่มโจทย์ท้ายรอบ</button>
      <p class="foot-note">ท้าทายด้วยความยากของโจทย์ ไม่ใช้แต้มหรือเหรียญ</p>`;
  }
  function renderChallenge() {
    const run = state.run;
    const g = state.game;
    const word = state.byId.get(g.wordId);
    const streak = run.challengeStreak;
    const pips = [0, 1, 2].map((i) => `<div class="pip ${i < streak ? "on" : ""} ${i === streak ? "now" : ""}"></div>`).join("");
    $app().innerHTML = `
      ${topbar({ right: `<span class="meta-chip">โจทย์ท้ายรอบ</span>` })}
      <p class="sub" style="margin-bottom:8px">ใช้คำถูก 3 ข้อติดกัน</p>
      ${progressBar(streak / 3, `ข้อติดกัน ${streak} จาก 3`, `${streak} / 3`)}
      <div class="pips" style="margin-top:12px">${pips}</div>
      <p class="kicker">${esc(CAT_TH[word.category])}${word.category !== "formal" ? " · " + esc(word.source) : ""}</p>
      <h1 class="tight">พิมพ์คำจากความหมาย</h1>
      <p class="prompt">${esc(word.definition)}</p>
      <input class="field" id="answer" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="พิมพ์คำที่นึกได้…" />
      <button class="btn" data-act="check-challenge">ตรวจคำ</button>
      ${renderChallengeBanner()}
      ${reportBlock(word)}
      <p class="foot-note">ไม่มีแต้มหรือเหรียญ  ผ่านเมื่อใช้คำได้ติดกัน</p>`;
    const input = document.getElementById("answer");
    if (input) {
      input.value = g.typed || "";
      input.addEventListener("input", () => { state.game.typed = input.value; });
      input.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); checkChallenge(); } });
      if (!g.checked) setTimeout(() => input.focus(), 50);
    }
    bindReportNote();
  }
  function renderChallengeBanner() {
    const g = state.game;
    if (!g || !g.checked) return "";
    if (g.correct && g.formFix) return `<div class="banner form">ถูกคำแล้ว ✓ แค่ต้องเป็น ${g.formFix}</div><button class="btn" data-act="challenge-next">ไปต่อ</button>`;
    if (g.correct) return `<div class="banner ok">ถูกแล้ว  คำนี้คือ ${esc(g.expected)}</div><button class="btn" data-act="challenge-next">ไปต่อ</button>`;
    if (g.formSlipExplain) return `<div class="banner bad"><b>Wrong word form</b><div class="model">${esc(g.formSlipExplain)}</div><div class="model">The correct word is ${esc(g.expected)}</div></div>
      <button class="btn" data-act="challenge-next">ไปต่อ  (รอบติดกันเริ่มใหม่)</button>`;
    return `<div class="banner bad">ยังไม่ถูก  คำที่ต้องการคือ ${esc(g.expected)}<div class="model">${esc(g.model)}</div></div>
      <button class="btn" data-act="challenge-next">ไปต่อ  (รอบติดกันเริ่มใหม่)</button>`;
  }

  function renderDone() {
    const run = state.run;
    finishRun("completed");
    const reviewN = run.reviewIds.length;
    const newN = run.newIds.length;
    const wrongIds = [...new Set(run.results.filter((r) => r.correct === false).map((r) => r.id))];
    const chPassed = run.challengeStreak >= 3;
    const weak = wrongIds.map((id) => state.byId.get(id)).filter(Boolean);
    $app().innerHTML = `
      ${topbar({ right: `<span class="meta-chip ok">จบรอบแล้ว</span>` })}
      <h1>จบรอบวันนี้</h1>
      <p class="sub">${chPassed ? "ผ่านโจทย์ท้ายรอบแล้ว" : run.challengeTries ? "ยังไม่ครบ 3 ข้อติด แต่รอบวันนี้จบได้" : "รอบวันนี้ครบแล้ว"}</p>
      <div class="stats-two">
        <div class="card"><div class="kicker">ทบทวน</div><div class="num">${reviewN}</div></div>
        <div class="card"><div class="kicker">คำใหม่</div><div class="num">${newN}</div></div>
      </div>
      ${progressBar(1, "รอบนี้ครบแล้ว", `${reviewN + newN} คำ`)}
      <div style="height:14px"></div>
      ${weak.length ? `<div class="card"><p class="kicker">คำที่ยังไม่แม่น</p>${weak.slice(0, 8).map((w) => `<div style="margin-top:8px"><strong>${esc(w.word)}</strong> · ${esc(CAT_TH[w.category])}<div class="meta-line">${esc(w.definition)}</div></div>`).join("")}</div>` : `<div class="card"><p style="margin:0">ในรอบนี้ยังไม่มีคำที่ผิดซ้ำ</p></div>`}
      <p class="sub">พักได้เลย รอบหน้าระบบจะเอาคำที่ยังไม่แม่นกลับมาทบทวนให้เอง</p>
      <button class="btn" data-act="home">ปิดรอบวันนี้</button>`;
  }

  function renderFeedback() {
    $app().innerHTML = `
      ${topbar({ left: backBtn("กลับ", "home") })}
      <h1>ขอ / ติชม</h1>
      <p class="sub">เขียนไว้ได้เลย ไม่ได้ส่งถึงใครทันที จะถูกรวบรวมไปอ่านเป็นรอบ</p>
      <label class="lab" for="topic">หัวข้อ</label>
      <select class="field" id="topic">
        <option>หมวดหมู่ใหม่</option>
        <option>อยากเน้นหมวดไหนมากขึ้นหรือน้อยลง</option>
        <option>หน้าตาแอป</option>
        <option>รูปแบบแอป</option>
        <option>อื่น ๆ</option>
      </select>
      <label class="lab" for="msg">ข้อความ</label>
      <textarea class="field" id="msg" placeholder="พิมพ์สิ่งที่อยากขอหรืออยากติชม…"></textarea>
      <button class="btn" data-act="send-feedback">บันทึกข้อความ</button>
      <p class="foot-note" id="fb-note"></p>`;
  }
  function renderInstall() {
    $app().innerHTML = `
      ${topbar({ left: backBtn("กลับ", "home") })}
      <h1>วิธีติดตั้งบน iPhone</h1>
      <div class="install card"><ol>
        <li>เปิดลิงก์นี้ใน <strong>Safari</strong> เท่านั้น ไม่ใช่ Chrome</li>
        <li>แตะปุ่มแชร์ แล้วเลือก <strong>Add to Home Screen</strong> จากนั้นเปิดไอคอนที่หน้าจอโฮม</li>
        <li>อย่าล้างข้อมูลเว็บไซต์ของ Safari สำหรับแอปนี้ เพราะความคืบหน้าเก็บในเครื่อง ควรสำรองข้อมูลไว้ด้วย</li>
        <li>หลังเปิดครั้งแรก รายการคำที่เคยโหลดแล้วใช้ได้แม้เน็ตไม่ค่อยดี การอัปเดตรายการคำครั้งใหม่ต้องมีเน็ตสักครั้ง</li>
      </ol></div>
      <p class="sub">เสียงอ่านใช้เสียงในเครื่องของ iPhone ไม่มีค่าใช้จ่ายเพิ่ม  วิธีตั้งเสียงภาษาอังกฤษแบบ Enhanced อยู่ในหน้าตั้งค่า</p>
      <button class="btn ghost" data-act="settings">ไปหน้าตั้งค่าและเสียงอ่าน</button>`;
  }
  function renderSettings() {
    $app().innerHTML = `
      ${topbar({ left: backBtn("กลับ", "home") })}
      <h1>ตั้งค่า</h1>
      <div class="card">
        <p class="kicker">เสียงอ่านบน iPhone</p>
        <p style="margin:0 0 8px;font-weight:500">แอปจะเลือกเสียงภาษาอังกฤษแบบออสเตรเลียหรืออังกฤษ ที่เป็น Enhanced หรือ Premium ให้เอง ถ้ามีในเครื่อง</p>
        <p class="meta-line">บน iOS รุ่นใหม่: ตั้งค่า &gt; การเข้าถึง (Accessibility) &gt; อ่านและพูด (Read &amp; Speak) &gt; เสียง (Voices)</p>
        <p class="meta-line">บน iOS 18 และรุ่นก่อนหน้า: ตั้งค่า &gt; การเข้าถึง &gt; Spoken Content &gt; Voices</p>
        <ol class="plain-ol">
          <li>เปิด Voices แล้วเลือก English (Australia) เช่น Karen, Matilda หรือ Lee แบบ Enhanced/Premium หรือ English (United Kingdom) เช่น Daniel, Jamie หรือ Serena</li>
          <li>ดาวน์โหลดเสียงผ่าน Wi-Fi แล้วแตะเลือกเสียงนั้น</li>
          <li>กลับมาเปิดแอปนี้ใหม่อีกครั้ง ไม่มีค่าใช้จ่ายเพิ่ม</li>
        </ol>
      </div>
      <div class="card">
        <p class="kicker">สรุปรายสัปดาห์แบบไม่ระบุชื่อ</p>
        <p style="margin:0;font-weight:500">ทุก 7 วัน เมื่อเปิดแอปครั้งแรกหลังจากครบ 7 วัน แอปจะส่งสรุปการใช้งานแบบไม่ระบุชื่อไปให้ภัสดูว่าแอปช่วยน้ำได้แค่ไหน</p>
        <p class="meta-line" style="margin-top:8px">สิ่งที่ส่ง: จำนวนวันที่เล่นและนาทีต่อรอบ, ช่วงเวลาที่เปิดใช้ (เช้า/บ่าย/เย็น/กลางคืน), รอบที่จบกับรอบที่ออกกลางคันและเกมที่ออก, ความแม่นตามหมวด (คำทางการ/ชีวะ/อาหาร) และตามเกมทั้ง 7 แบบ, จำนวนคำใหม่/กำลังเรียน/แม่นแล้ว, คำที่พลาดบ่อย 10 คำ (รหัสและคำ), จำนวนครั้งที่เปิดคำแปลไทย วิธีช่วยจำ และปุ่มฟัง, ผลโจทย์ท้ายรอบ 3 ข้อติด, จำนวนข้อที่ผิดครั้งแรกแล้วแก้เองได้หรือกดดูคำตอบ, และคำที่พิมพ์ตอนตอบผิดในสัปดาห์นั้นทุกข้อ (ถ้าเกิน 150 ข้อจะแบ่งส่งเป็นหลายส่วน) เพื่อดูว่าพลาดแบบไหนบ่อย</p>
        <p class="meta-line">ไม่มีการส่งคำที่พิมพ์ตอนตอบถูก, ชื่อ, ที่อยู่, ตำแหน่ง, หรือข้อมูลเครื่อง</p>
        <button class="btn ghost" data-act="send-summary-now" style="margin-top:10px">ส่งสรุปตอนนี้</button>
        <p class="meta-line" id="send-now-note">ส่งสรุปเท่าที่มีถึงตอนนี้ให้ภัสดู ไม่กระทบสรุปอัตโนมัติทุก 7 วัน</p>
      </div>
      <div class="card">
        <p class="kicker">ความคืบหน้าบนเครื่องนี้</p>
        <p class="meta-line" style="margin-bottom:10px">การอัปเดตแอปจะไม่ลบความคืบหน้าให้อัตโนมัติ  เลือกได้ว่าจะเริ่มวันนี้ใหม่ หรือเริ่มใหม่ทั้งหมด</p>
        <button class="btn ghost" data-act="reset-today">เริ่มวันนี้ใหม่</button>
        <p class="meta-line">ยกเลิกเฉพาะวันนี้ ตามวันที่ในเครื่อง คำกลับไปเป็นสภาพตอนต้นวัน วันก่อนหน้ายังอยู่</p>
        <button class="btn danger" data-act="reset-all" style="margin-top:12px">เริ่มใหม่ทั้งหมด</button>
        <p class="meta-line">ลบความคืบหน้า สถิติ และสรุปรายสัปดาห์บนเครื่องนี้ การ์ดคำยังอยู่</p>
      </div>`;
  }
  function renderBackup() {
    $app().innerHTML = `
      ${topbar({ left: backBtn("กลับ", "home") })}
      <h1>สำรองข้อมูล</h1>
      <p class="sub">ความคืบหน้าอยู่บนเครื่องนี้เท่านั้น ส่งออกไฟล์ไว้ใน Files หรือ iCloud จะได้ย้ายเครื่องได้</p>
      <button class="btn" data-act="export">ส่งออกไฟล์สำรอง</button>
      <p class="lab">นำเข้าไฟล์สำรอง</p>
      <input class="field" type="file" id="import-file" accept="application/json,.json" />
      <p class="foot-note" id="backup-note">การนำเข้าจะรวมกับข้อมูลเดิมของคำแต่ละคำ ไม่ล้างประวัติทั้งก้อน</p>`;
    const input = document.getElementById("import-file");
    if (input) input.addEventListener("change", onImportFile);
  }
  function renderWeak() {
    const weak = state.words
      .map((w) => ({ w, p: getP(w.id) }))
      .filter((x) => x.p.seen && (x.p.lapses > 0 || x.p.stage === "relearn"))
      .sort((a, b) => b.p.lapses - a.p.lapses || a.p.interval - b.p.interval)
      .slice(0, 30);
    $app().innerHTML = `
      ${topbar({ left: backBtn("กลับ", "home") })}
      <h1>คำที่ยังไม่แม่น</h1>
      <p class="sub">ระบบจะเอาคำเหล่านี้กลับมาทบทวนบ่อยขึ้น</p>
      ${weak.length === 0 ? `<div class="card">ยังไม่มีคำที่ถูกทำเครื่องหมายว่าไม่แม่น</div>` : `<ul class="weak-list">${weak.map(({ w, p }) => `<li><div class="w">${esc(w.word)}</div><div class="d">${esc(w.definition)}</div><div class="meta-line">${esc(CAT_TH[w.category])} · พลาด ${p.lapses} ครั้ง</div></li>`).join("")}</ul>`}`;
  }

  /* ---------- Game setup / checking ---------- */
  function renderDailyReview(run) {
    const section = (label, ids) => {
      const words = (ids || []).map((id) => state.byId.get(id)).filter(Boolean);
      if (!words.length) return "";
      return `<p class="kicker" style="margin-top:12px">${esc(label)}</p>
        <ul class="weak-list">${words.map((w) => `<li>
          <div class="w">${esc(w.word)}</div>
          <div class="d">${esc(w.definition || "")}</div>
          ${w.thai ? `<div class="t">${esc(w.thai)}</div>` : ""}
        </li>`).join("")}</ul>`;
    };
    const n = (run.newIds || []).length + (run.reviewIds || []).length;
    $app().innerHTML = `
      ${topbar({ left: backBtn("กลับ", "home") })}
      <h1>ทบทวนคำวันนี้</h1>
      <p class="sub">ดูความหมายสั้น ๆ ก่อนเริ่มรอบ  ${n} คำ</p>
      <div class="review-scroll">
        ${section("คำใหม่", run.newIds)}
        ${section("ทบทวน", run.reviewIds)}
      </div>
      <div class="review-actions">
        <button class="btn" data-act="review-start">เริ่มรอบ</button>
        <button class="btn ghost" data-act="review-skip">ข้าม</button>
        <p class="foot-note">หน้านี้ขึ้นครั้งเดียวต่อวัน บนเครื่องนี้</p>
      </div>`;
  }
  function beginCurrentStep() {
    const run = state.run;
    const step = run.steps[run.index];
    state.revealThai = false;
    state.revealHint = false;
    state.draftSentence = "";
    state.reportFor = null;
    state.reportNote = "";
    state.game = null;
    rememberOpenRun();
    if (!step || step.type === "done") return renderDone();
    if (step.type === "warmup") return startWarmup(step);
    if (step.type === "teach") {
      const list = run.steps.filter((s) => s.type === "teach");
      const pos = list.findIndex((s) => s === step) + 1;
      return renderTeach(state.byId.get(step.wordId), pos, list.length);
    }
    if (step.type === "game") return startGame(step);
    if (step.type === "challenge-start") return renderChallengeStart(step.pool.map((id) => state.byId.get(id)).filter(Boolean));
    if (step.type === "challenge") return startChallengeItem();
    renderHome();
  }
  function startWarmup(step) {
    const pairs = step.words.map((w) => ({
      id: w.id,
      word: w.word,
      meaning: w.category === "formal" ? (w.informal || w.definition) : w.definition,
    }));
    const tiles = shuffle([
      ...pairs.map((p) => ({ key: "w-" + p.id, pair: p.id, side: "word", label: p.word, state: "" })),
      ...pairs.map((p) => ({ key: "m-" + p.id, pair: p.id, side: "meaning", label: p.meaning, state: "" })),
    ]);
    state.game = { kind: "warmup", pairs, tiles, selected: null, matched: 0, remaining: step.seconds || 90, timedOut: false };
    renderWarmup();
    startTimer(() => {
      state.game.timedOut = true;
      if (state.run) state.run.warmupFinished = state.game.matched;
      showWarmupEnd();
    });
  }
  function showWarmupEnd() {
    clearTimer();
    const g = state.game;
    $app().innerHTML = `
      ${topbar({ right: `<span class="meta-chip">อุ่นเครื่อง</span>` })}
      <h1>จบการอุ่นเครื่อง</h1>
      <p class="sub">หมดเวลาไม่ถือว่าแพ้  จับคู่ได้ ${g.matched} จาก ${g.pairs.length} คู่</p>
      <button class="btn" data-act="advance">ไปต่อ</button>`;
  }
  function onWarmupTile(key) {
    const g = state.game;
    if (!g || g.timedOut) return;
    const tile = g.tiles.find((t) => t.key === key);
    if (!tile || tile.state === "ok") return;
    if (!g.selected) { g.selected = tile; renderWarmup(); return; }
    if (g.selected.key === tile.key) { g.selected = null; renderWarmup(); return; }
    if (g.selected.pair === tile.pair && g.selected.side !== tile.side) {
      tile.state = "ok";
      g.selected.state = "ok";
      g.selected = null;
      g.matched += 1;
      renderWarmup();
      if (g.matched === g.pairs.length) {
        if (state.run) state.run.warmupFinished = g.matched;
        setTimeout(showWarmupEnd, 350);
      }
    } else {
      tile.state = "bad";
      g.selected.state = "bad";
      const first = g.selected;
      renderWarmup();
      setTimeout(() => {
        tile.state = "";
        first.state = "";
        g.selected = null;
        if (state.game === g) renderWarmup();
      }, 450);
    }
  }

  let timerId = null;
  function startTimer(onEnd) {
    clearTimer();
    timerId = setInterval(() => {
      if (!state.game || typeof state.game.remaining !== "number") return;
      state.game.remaining -= 1;
      if (state.game.remaining <= 0) {
        state.game.remaining = 0;
        clearTimer();
        onEnd();
      } else if (state.game.kind === "warmup") {
        renderWarmup();
      } else if (state.game.kind === "collocate") {
        const el = document.querySelector(".timer");
        if (el) {
          el.textContent = `เหลือ ${state.game.remaining} วินาที`;
          el.classList.toggle("warn", state.game.remaining <= 10);
        }
      }
    }, 1000);
  }
  function clearTimer() {
    if (timerId) clearInterval(timerId);
    timerId = null;
  }

  function startGame(step) {
    const word = state.byId.get(step.wordId);
    const g = { kind: step.game, wordId: word.id, checked: false, correct: false, typed: "", hintShown: false };
    if (step.game === "collocate") {
      g.options = collocateOptions(word);
      g.answer = word.collocation;
      if (step.timed) { g.remaining = step.seconds || 40; g.timed = true; }
    }
    if (step.game === "family") {
      const fam = familyExercise(word);
      g.prompt = fam.prompt;
      g.answer = fam.answer;
      g.options = fam.options;
    }
    state.game = g;
    renderGame();
    if (step.game === "listen") speak(word.example, 0.9);
    if (g.timed) {
      startTimer(() => {
        if (!state.game || state.game.checked) return;
        state.game.checked = true;
        state.game.correct = false;
        state.game.timedOut = true;
        state.game.model = `${word.word} · ${word.collocation}`;
        renderGame();
      });
    }
  }
  function collocateOptions(word) {
    const correct = word.collocation;
    const pool = state.words.filter((w) => w.id !== word.id && w.collocation && w.collocation !== correct).map((w) => w.collocation);
    return shuffle([correct, ...shuffle(pool).slice(0, 3)]);
  }
  function familyExercise(word) {
    if (word.familyPrompt && word.familyAnswer) {
      const opts = shuffle([...new Set([word.familyAnswer, ...word.family])]).slice(0, 4);
      if (!opts.includes(word.familyAnswer)) opts[0] = word.familyAnswer;
      return { prompt: word.familyPrompt, answer: word.familyAnswer, options: shuffle(opts) };
    }
    const forms = word.family && word.family.length ? word.family : [word.word];
    const answer = forms.find((f) => f.toLowerCase() !== word.word.toLowerCase()) || forms[0];
    return { prompt: "The related form needed here is _____.", answer, options: shuffle(forms.slice(0, 4)) };
  }

  async function markAndMaybeRequeue(word, correct, game) {
    if (state.game && state.game.timedOut && !correct) return;
    const row = applyResult(word.id, correct);
    await saveProgress(row);
    state.run.results.push({ id: word.id, correct, game });
    await trackAnswer(word, correct, game);
    if (!correct && state.run && !state.run.requeued.has(word.id)) {
      state.run.requeued.add(word.id);
      const insertAt = Math.min(state.run.index + 3, state.run.steps.length - 1);
      state.run.steps.splice(insertAt, 0, makeGameStep(pickGameType(word, game), word));
    }
  }
  function hintFor(word, game) {
    if (game === "collocate") return `คำคู่ที่มักใช้ด้วยกัน: ${word.collocation}`;
    if (game === "family") return `ดูรูปในครอบครัว: ${word.family.join(", ")}`;
    if (game === "rewrite" || game === "spot") return `ขึ้นต้นด้วย “${word.word[0]}…”`;
    return `ขึ้นต้นด้วย “${(word.clozeAnswer || word.word)[0]}…” · คำคู่: ${word.collocation}`;
  }
  // Right word, wrong ending (น้ำ's request 1 Dec 2026): accept the word, show the correct form in yellow.
  function wordForms(base) {
    const w = norm(base);
    if (!w || w.includes(" ")) return new Set([w]);
    const f = new Set([w, w + "s", w + "es", w + "ed", w + "d", w + "ing"]);
    if (w.endsWith("e")) { f.add(w.slice(0, -1) + "ing"); }
    if (w.endsWith("y")) { f.add(w.slice(0, -1) + "ies"); f.add(w.slice(0, -1) + "ied"); }
    return f;
  }
  function isFormSlip(input, expected, word) {
    const a = norm(input), e = norm(expected);
    if (!a || a === e || a.includes(" ")) return false;
    return wordForms(word.word).has(a) && wordForms(word.word).has(e);
  }
  // Meaning-to-word questions (end-of-round challenge) may list extra accepted
  // forms per card. Not used in cloze/family/rewrite/spot, which ask for a
  // specific form. Wrong-POS family members are not accepted; see findFormSlip.
  function isAcceptedAlt(input, word) {
    const a = norm(input);
    if (!a || !word || !Array.isArray(word.accepted)) return false;
    for (const alt of word.accepted) {
      if (!alt) continue;
      if (answersMatch(input, alt)) return true;
      const forms = wordForms(alt);
      if (forms.has(a) || forms.has(toUS(a))) return true;
    }
    return false;
  }
  // Wrong part of speech in the same family (ภัส, 7 Dec 2026): not counted
  // correct, labelled "Wrong word form", and scheduled like a wrong answer. Only used
  // in the meaning-to-word challenge. Inflections of the same word and POS
  // still go through isFormSlip and count as correct.
  function fallbackFormSlipExplain(word) {
    return "This is a different form of the word. Answer: " + (word && word.word ? word.word : "");
  }
  function findFormSlip(input, word) {
    const a = norm(input);
    if (!a || !word || !word.formSlips || typeof word.formSlips !== "object") return null;
    for (const key of Object.keys(word.formSlips)) {
      if (!key) continue;
      const expl = word.formSlips[key] || fallbackFormSlipExplain(word);
      if (answersMatch(input, key)) return { key, expl };
      const forms = wordForms(key);
      for (const f of forms) {
        if (a === f || toUS(a) === toUS(f)) return { key, expl };
      }
    }
    return null;
  }
  function formHighlight(input, expected) {
    const a = norm(input), e = String(expected);
    let i = 0;
    while (i < a.length && i < e.length && a[i] === e[i].toLowerCase()) i++;
    if (i >= e.length) return `<b>${esc(e)}</b> (ไม่ต้องเติมท้าย)`;
    return `${esc(e.slice(0, i))}<b>${esc(e.slice(i))}</b>`;
  }
  // Mixed-up word pairs: typed answer is a form of another word in the list.
  const CONFUSE_TIPS = {
    "formal-conduct|formal-establish": "จำง่ายๆ: สร้าง/ตั้งของใหม่ขึ้นมา → establish · ลงมือทำงาน/ทดลอง → conduct",
  };
  function findConfused(input, word) {
    const a = norm(input);
    if (!a || a.includes(" ")) return null;
    return state.words.find((w) => w.id !== word.id && wordForms(w.word).has(a)) || null;
  }
  function compareCard(word, other) {
    const key = [word.id, other.id].sort().join("|");
    const tip = CONFUSE_TIPS[key] ? `<p><b>${esc(CONFUSE_TIPS[key])}</b></p>` : "";
    const row = (w) => `<p><b>${esc(w.word)}</b> = ${esc(w.thai || "")}<br><span class="muted">${esc(w.definition || "")}</span><br><i>${esc(w.example || "")}</i></p>`;
    return `<div class="compare"><p class="kicker">ระวังสลับกัน</p>${row(word)}${row(other)}${tip}</div>`;
  }
  async function checkAnswer(choiceIndex) {
    const run = state.run;
    const step = run.steps[run.index];
    if (!step || step.type !== "game") return;
    const word = state.byId.get(step.wordId);
    const g = state.game;
    if (!g || (g.checked && g.correct)) return;
    const pickedChoice = (step.game === "collocate" || step.game === "family") && typeof choiceIndex === "number";
    if (!pickedChoice) liveTyped(g);
    let expected = word.word;
    let input = (g.typed || "").trim();
    if (step.game === "cloze" || step.game === "listen") expected = word.clozeAnswer || word.word;
    if (step.game === "rewrite" || step.game === "spot") {
      expected = word.word;
      // The rewrite sentence is built from the example with clozeAnswer swapped out,
      // so the answer must be that same inflected form (e.g. "continued", not "continue").
      if (word.informal && word.clozeAnswer && new RegExp(`\\b${escapeRe(word.clozeAnswer)}\\b`, "i").test(word.example)) {
        expected = word.clozeAnswer;
      }
    }
    if (step.game === "family") {
      expected = g.answer;
      if (typeof choiceIndex === "number") {
        input = g.options[choiceIndex];
        g.picked = choiceIndex;
      }
    }
    if (step.game === "collocate") {
      expected = word.collocation;
      input = typeof choiceIndex === "number" ? g.options[choiceIndex] : input;
      if (typeof choiceIndex === "number") g.picked = choiceIndex;
    }
    const typedOk = answersMatch(input, expected);
    const typedGame = ["cloze", "listen", "rewrite", "spot"].includes(step.game);
    const formSlip = !typedOk && typedGame && isFormSlip(input, expected, word);
    const correct = typedOk || formSlip;
    g.formFix = formSlip ? formHighlight(input, expected) : "";
    if (formSlip) {
      state.wrongLog = state.wrongLog || [];
      state.wrongLog.push({ d: todayKey(), id: word.id, game: step.game + "-form", typed: String(input || "").slice(0, 80), want: expected });
      if (state.wrongLog.length > 1000) state.wrongLog = state.wrongLog.slice(-1000);
      await setMeta("wrongLog", state.wrongLog);
    }
    if (!typedOk && !formSlip && typedGame && !g.confused) {
      const other = findConfused(input, word);
      if (other) {
        g.confused = other.id;
        const op = getP(other.id);
        if (op.seen && op.due > Date.now()) { op.due = Date.now(); await saveProgress(op); } // bring the mixed-up word back soon
      }
    }
    g.checked = true;
    g.correct = correct;
    const priorWrong = g.wrongCount || 0;
    if (!correct) g.wrongCount = priorWrong + 1;
    g.expected = expected;
    // On-device only (never in the weekly summary): what she typed when wrong, for ภัส to review from an export.
    if (!correct) {
      state.wrongLog = state.wrongLog || [];
      state.wrongLog.push({ d: todayKey(), id: word.id, game: step.game, typed: String(input || "").slice(0, 80), want: expected });
      if (state.wrongLog.length > 1000) state.wrongLog = state.wrongLog.slice(-1000);
      await setMeta("wrongLog", state.wrongLog);
    }
    const aw = state.usage && (state.usage.afterWrong = state.usage.afterWrong || { n: 0, fixed: 0, revealed: 0 });
    if (aw) {
      if (!correct && priorWrong === 0) aw.n += 1;
      if (correct && priorWrong > 0) aw.fixed += 1;
      await saveUsage();
    }
    g.model = word.example;
    g.note = preferredSpellingNote(input, expected);
    g.hintText = hintFor(word, step.game);
    clearTimer();
    await markAndMaybeRequeue(word, correct, step.game);
    renderGame();
    if ((step.game === "collocate" || step.game === "family") && g.options) {
      document.querySelectorAll("[data-choice]").forEach((btn) => {
        const i = Number(btn.getAttribute("data-choice"));
        const val = g.options[i];
        if (answersMatch(val, expected)) btn.classList.add("ok");
        else if (i === g.picked) btn.classList.add("bad");
      });
    }
    if (correct && !g.formFix && !g.confused) setTimeout(() => { if (state.game === g && g.correct) advance(); }, 900);
  }
  function startChallengeItem() {
    const run = state.run;
    const start = run.steps.find((s) => s.type === "challenge-start");
    const pool = start ? start.pool : [...run.newIds, ...run.reviewIds];
    const lastId = state.game && state.game.wordId;
    const choices = pool.filter((id) => id !== lastId);
    const wordId = (choices.length ? shuffle(choices) : pool)[0];
    state.game = { kind: "challenge", wordId, checked: false, typed: "", expected: state.byId.get(wordId).word };
    renderChallenge();
  }
  async function checkChallenge() {
    const g = state.game;
    if (!g || g.checked) return;
    const word = state.byId.get(g.wordId);
    const input = liveTyped(g);
    const expected = word.word;
    const typedOk = answersMatch(input, expected);
    const inflectionSlip = !typedOk && isFormSlip(input, expected, word);
    const acceptedAlt = !typedOk && !inflectionSlip && isAcceptedAlt(input, word);
    const posHit = !typedOk && !inflectionSlip && !acceptedAlt ? findFormSlip(input, word) : null;
    const formSlip = inflectionSlip || !!posHit;
    const ok = typedOk || inflectionSlip || acceptedAlt;
    g.checked = true;
    g.correct = ok;
    g.expected = expected;
    g.formFix = inflectionSlip ? formHighlight(input, expected) : "";
    g.formSlipExplain = posHit ? posHit.expl : "";
    g.model = word.example;
    g.note = preferredSpellingNote(input, expected);
    if (inflectionSlip) {
      state.wrongLog = state.wrongLog || [];
      state.wrongLog.push({ d: todayKey(), id: word.id, game: "challenge-form", typed: String(input || "").slice(0, 80), want: expected });
      if (state.wrongLog.length > 1000) state.wrongLog = state.wrongLog.slice(-1000);
      await setMeta("wrongLog", state.wrongLog);
    }
    if (posHit) {
      state.wrongLog = state.wrongLog || [];
      state.wrongLog.push({ d: todayKey(), id: word.id, game: "challenge-pos", typed: String(input || "").slice(0, 80), want: expected });
      if (state.wrongLog.length > 1000) state.wrongLog = state.wrongLog.slice(-1000);
      await setMeta("wrongLog", state.wrongLog);
    }
    const run = state.run;
    run.challengeTries += 1;
    if (ok) run.challengeStreak += 1;
    else run.challengeStreak = 0;
    await saveProgress(applyResult(word.id, ok));
    run.results.push({ id: word.id, correct: ok, game: "challenge" });
    await trackAnswer(word, ok, "challenge");
    renderChallenge();
  }
  function afterChallengeItem() {
    const run = state.run;
    if (run.challengeStreak >= 3 || run.challengeTries >= 8) {
      run.index = run.steps.findIndex((s) => s.type === "done");
      beginCurrentStep();
      return;
    }
    startChallengeItem();
  }
  function advance() {
    clearTimer();
    const run = state.run;
    if (!run) return renderHome();
    run.index += 1;
    if (run.index >= run.steps.length) run.index = run.steps.length - 1;
    beginCurrentStep();
  }

  function exportBackup() {
    const payload = { app: "word-run", version: 1, exported: new Date().toISOString(), progress: [...state.progress.values()], wrongAnswers: state.wrongLog || [] };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `word-run-backup-${todayKey()}.json`;
    a.click();
    URL.revokeObjectURL(a.href);
    const note = document.getElementById("backup-note");
    if (note) note.textContent = "ส่งออกแล้ว  เก็บไฟล์นี้ไว้ใน Files หรือ iCloud";
  }
  async function onImportFile(ev) {
    const file = ev.target.files && ev.target.files[0];
    const note = document.getElementById("backup-note");
    if (!file) return;
    try {
      const data = JSON.parse(await file.text());
      const rows = Array.isArray(data.progress) ? data.progress : Array.isArray(data) ? data : [];
      if (!rows.length) throw new Error("empty");
      await saveAllProgress(rows.filter((r) => r && r.id));
      await loadProgress();
      if (note) note.textContent = `นำเข้าแล้ว ${rows.length} คำ  ประวัติคำอื่นยังอยู่ครบ`;
    } catch {
      if (note) note.textContent = "อ่านไฟล์ไม่สำเร็จ  ตรวจว่าเป็นไฟล์สำรองจากแอปนี้";
    }
    ev.target.value = "";
  }

  function onClick(ev) {
    const speakBtn = ev.target.closest("[data-speak]");
    if (speakBtn) { ev.preventDefault(); trackTap("listen"); speak(speakBtn.getAttribute("data-speak")); return; }
    const tile = ev.target.closest("[data-tile]");
    if (tile && state.game && state.game.kind === "warmup") { ev.preventDefault(); onWarmupTile(tile.getAttribute("data-tile")); return; }
    const spot = ev.target.closest("[data-spot]");
    if (spot && state.game) { ev.preventDefault(); state.game.spot = spot.getAttribute("data-spot"); renderGame(); return; }
    const choice = ev.target.closest("[data-choice]");
    if (choice) {
      ev.preventDefault();
      const i = Number(choice.getAttribute("data-choice"));
      if (state.game && !state.game.checked) {
        state.game.picked = i;
        if (state.game.kind === "collocate" || state.game.kind === "family") checkAnswer(i);
      }
      return;
    }
    const actBtn = ev.target.closest("[data-act]");
    if (!actBtn) return;
    ev.preventDefault();
    handleAct(actBtn.getAttribute("data-act"), actBtn);
  }
  function evWordId(btn) {
    return (btn && btn.getAttribute("data-word")) || state.reportFor;
  }
  function rerenderCurrent() {
    const run = state.run;
    if (!run) { renderHome(); return; }
    const step = run.steps[run.index];
    if (!step) { renderHome(); return; }
    if (step.type === "teach") {
      const list = run.steps.filter((s) => s.type === "teach");
      const pos = list.findIndex((s) => s === step) + 1;
      renderTeach(state.byId.get(step.wordId), pos, list.length);
      return;
    }
    if (step.type === "game") { renderGame(); return; }
    if (state.game && state.game.kind === "challenge") { renderChallenge(); return; }
    beginCurrentStep();
  }
  async function handleAct(act, btn) {
    if (act === "home") { clearTimer(); state.run = null; renderHome(); return; }
    if (act === "abort") {
      clearTimer();
      if (confirm("ออกจากรอบนี้? ความคืบหน้าที่บันทึกแล้วยังอยู่ คำที่ยังไม่ถึงจะรอในรอบถัดไป")) {
        await finishRun("quit");
        state.run = null;
        renderHome();
      }
      return;
    }
    if (act === "play-extra") { state.extraOk = true; renderHome(); return; }
    if (act === "start") {
      state.run = planRun();
      if (!state.run.newIds.length && !state.run.reviewIds.length) { renderHome(); return; }
      if (!reviewSeenToday()) { renderDailyReview(state.run); return; }
      beginCurrentStep();
      return;
    }
    if (act === "review-start" || act === "review-skip") {
      markReviewSeen();
      if (!state.run || (!state.run.newIds.length && !state.run.reviewIds.length)) { renderHome(); return; }
      beginCurrentStep();
      return;
    }
    if (act === "thai" || act === "hint") {
      if (act === "thai") {
        if (!state.revealThai) await trackTap("thai");
        state.revealThai = !state.revealThai;
      }
      if (act === "hint") {
        if (!state.revealHint) await trackTap("hint");
        state.revealHint = !state.revealHint;
      }
      const run = state.run;
      const step = run && run.steps[run.index];
      if (step && step.type === "teach") {
        const list = run.steps.filter((s) => s.type === "teach");
        const pos = list.findIndex((s) => s === step) + 1;
        renderTeach(state.byId.get(step.wordId), pos, list.length);
      }
      return;
    }
    if (act === "next-teach") {
      const run = state.run;
      const step = run.steps[run.index];
      const word = state.byId.get(step.wordId);
      const p = getP(word.id);
      p.seen = true;
      p.stage = p.stage === "new" ? "learning" : p.stage;
      p.last = Date.now();
      await saveProgress(p);
      advance();
      return;
    }
    if (act === "check") { await checkAnswer(); return; }
    if (act === "advance") { advance(); return; }
    if (act === "show-hint") { if (state.game) state.game.hintShown = true; renderGame(); return; }
    if (act === "retry") {
      if (state.game) { state.game.checked = false; state.game.correct = false; state.game.typed = ""; state.game.picked = undefined; }
      renderGame();
      return;
    }
    if (act === "reveal-ans") {
      if (state.game && !state.game.revealed) {
        state.game.revealed = true;
        if (state.usage) { state.usage.afterWrong = state.usage.afterWrong || { n: 0, fixed: 0, revealed: 0 }; state.usage.afterWrong.revealed += 1; await saveUsage(); }
      }
      renderGame();
      return;
    }
    if (act === "challenge-go") { startChallengeItem(); return; }
    if (act === "check-challenge") { await checkChallenge(); return; }
    if (act === "challenge-next") { afterChallengeItem(); return; }
    if (act === "feedback") { renderFeedback(); return; }
    if (act === "install") { renderInstall(); return; }
    if (act === "settings") { renderSettings(); return; }
    if (act === "send-summary-now") {
      // Manual mid-week snapshot (ภัส 1 Dec 2026). Does NOT reset weekly counters or lastSent.
      const payload = { ...buildWeeklyPayload(), manual: true };
      const res = await sendSummary(payload); // same topic value: the Form may only accept known topics; "manual":true marks it
      const note = document.getElementById("send-now-note");
      if (note) note.textContent = res === "sent" ? "ส่งแล้ว ขอบคุณนะ" : "ยังไม่มีเน็ต เก็บไว้ส่งให้อัตโนมัติเมื่อออนไลน์";
      return;
    }
    if (act === "reset-today") {
      const ok = confirm("จะยกเลิกเฉพาะกิจกรรมของวันนี้ (ตามวันที่ในเครื่อง) คำจะกลับไปเป็นสภาพตอนต้นวัน รอบวันนี้เริ่มใหม่ได้ และความคืบหน้าของวันก่อนหน้ายังอยู่ ต้องการเริ่มวันนี้ใหม่หรือไม่?");
      if (!ok) return;
      await resetToday();
      renderHome();
      return;
    }
    if (act === "reset-all") {
      const ok = confirm("จะลบความคืบหน้าทั้งหมดบนเครื่องนี้ รวมถึงสถิติและสรุปรายสัปดาห์ การ์ดคำยังอยู่ แต่คำที่เรียนแล้วจะกลับไปเป็นคำใหม่ และย้อนกลับไม่ได้ ต้องการเริ่มใหม่ทั้งหมดจริง ๆ หรือไม่?");
      if (!ok) return;
      await resetAllLocalData();
      renderHome();
      return;
    }
    if (act === "backup") { renderBackup(); return; }
    if (act === "weak") { renderWeak(); return; }
    if (act === "export") { exportBackup(); return; }
    if (act === "report-open") {
      const id = evWordId(btn);
      state.reportFor = id;
      state.reportNote = "";
      rerenderCurrent();
      document.getElementById("report-note")?.focus();
      return;
    }
    if (act === "report-cancel") {
      state.reportFor = null;
      state.reportNote = "";
      rerenderCurrent();
      return;
    }
    if (act === "report-send") {
      const id = evWordId(btn);
      const word = state.byId.get(id);
      if (!word) return;
      const note = (document.getElementById("report-note")?.value || "").trim();
      const message = note ? `${word.id} · ${word.word} — ${note}` : `${word.id} · ${word.word}`;
      const result = await queueFeedback("แจ้งคำผิด", message);
      state.reportFor = null;
      state.reportNote = "";
      rerenderCurrent();
      const thanks = document.createElement("p");
      thanks.className = "foot-note";
      thanks.textContent = result === "sent" ? "รับเรื่องแล้ว จะถูกรวบรวมไปอ่านเป็นรอบ" : "ตอนนี้ไม่มีเน็ต ข้อความถูกเก็บไว้ในเครื่อง จะส่งเมื่อมีเน็ต";
      document.querySelector(".report-btn")?.after(thanks);
      return;
    }
    if (act === "send-feedback") {
      const topic = document.getElementById("topic")?.value || "อื่น ๆ";
      const message = (document.getElementById("msg")?.value || "").trim();
      const note = document.getElementById("fb-note");
      if (!message) { if (note) note.textContent = "พิมพ์ข้อความก่อนนะ"; return; }
      const result = await queueFeedback(topic, message);
      if (note) note.textContent = result === "sent" ? "บันทึกแล้ว จะถูกรวบรวมไปอ่านเป็นรอบ" : "ตอนนี้ไม่มีเน็ต ข้อความถูกเก็บไว้ในเครื่อง จะส่งเมื่อมีเน็ต";
      const box = document.getElementById("msg");
      if (box) box.value = "";
    }
  }

  async function boot() {
    try {
      const res = await fetch("words.json");
      if (!res.ok) throw new Error("words");
      const data = await res.json();
      state.words = data.words || [];
      state.byId = new Map(state.words.map((w) => [w.id, w]));
      await openDb();
      await loadProgress();
      await loadOutbox();
      await loadUsage();
      await ensureDailySnapshot();
      await closeDanglingRun();
      window.addEventListener("online", () => flushOutbox());
      await flushOutbox();
      if (await maybeSendWeekly()) await refreshUsageBaseline();
      if ("serviceWorker" in navigator) {
        try { await navigator.serviceWorker.register("./sw.js"); } catch { /* first load may be offline */ }
      }
      $app().addEventListener("click", onClick);
      renderHome();
    } catch (err) {
      $app().innerHTML = `<div class="card"><h1>เปิดแอปไม่สำเร็จ</h1><p>ลองเปิดใหม่อีกครั้ง เมื่อมีเน็ตสักครู่ แล้วแอปจะจำรายการคำไว้ใช้ต่อได้</p></div>`;
      console.error(err);
    }
  }
  boot();
})();
