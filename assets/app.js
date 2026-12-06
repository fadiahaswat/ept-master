/* ==========================================================================
   EPT Master 3000 — Application Engine
   ========================================================================== */
(function () {
  "use strict";

  const STORAGE_KEY = "ept_master_3000_state_v1";
  const BACKUP_KEY = "ept_master_3000_backup_v1";
  const GIST_CFG_KEY = "ept_master_3000_gist_cfg_v1";
  const GIST_FILENAME = "ept-master-sync.json";

  // --------------------------------------------------------------------------
  // 1. Load Banks
  // --------------------------------------------------------------------------
  const BANK = {
    listening: window.EPT_LISTENING || [],
    structure: window.EPT_STRUCTURE || [],
    written: window.EPT_WRITTEN || [],
    reading: (window.EPT_READING && window.EPT_READING.questions) || [],
    vocab: window.EPT_VOCAB || [],
  };
  const PASSAGES = (window.EPT_READING && window.EPT_READING.passages) || {};
  const ALL_QUESTIONS = [
    ...BANK.listening,
    ...BANK.structure,
    ...BANK.written,
    ...BANK.reading,
    ...BANK.vocab,
  ];
  const Q_BY_ID = Object.fromEntries(ALL_QUESTIONS.map((q) => [q.id, q]));
  const FLASHCARDS = window.EPT_FLASHCARDS || [];
  const LESSONS = window.EPT_LESSONS || [];

  function findLesson(section, skill) {
    return (
      LESSONS.find((l) => l.section === section && l.skills.includes(skill)) ||
      LESSONS.find((l) => l.section === section) ||
      null
    );
  }

  // --------------------------------------------------------------------------
  // 2. Persistent User State
  // --------------------------------------------------------------------------
  function defaultState() {
    return {
      theme: "light",
      history: {},
      mistakes: [],
      bookmarks: [],
      notes: {}, // qid -> personal study note string
      flashcards: {}, // fcId -> "again" | "good" | "mastered"
      goals: { targetScore: 550, dailyTarget: 30, examDate: "" },
      dailyLog: {}, // YYYY-MM-DD -> count solved today
      exams: [],
      streak: { count: 1, lastDate: todayKey() },
    };
  }

  function todayKey() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
  }

  function loadState() {
    for (const key of [STORAGE_KEY, BACKUP_KEY]) {
      try {
        const raw = localStorage.getItem(key);
        if (!raw) continue;
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object") {
          return Object.assign(defaultState(), parsed);
        }
      } catch {}
    }
    return defaultState();
  }

  let state = loadState();

  function updateStreak() {
    const today = todayKey();
    if (!state.streak || !state.streak.lastDate) {
      state.streak = { count: 1, lastDate: today };
      return;
    }
    if (state.streak.lastDate === today) return;
    const prev = new Date(state.streak.lastDate + "T00:00:00");
    const curr = new Date(today + "T00:00:00");
    const diffDays = Math.round((curr - prev) / 86400000);
    if (diffDays === 1) {
      state.streak.count = (state.streak.count || 0) + 1;
    } else if (diffDays > 1) {
      state.streak.count = 1;
    }
    state.streak.lastDate = today;
  }

  let autoSyncTimer = null;

  function saveState(skipCloudPush = false) {
    updateStreak();
    try {
      const serialized = JSON.stringify(state);
      localStorage.setItem(STORAGE_KEY, serialized);
      localStorage.setItem(BACKUP_KEY, serialized);
    } catch (e) {
      console.warn("Could not save state:", e);
    }
    if (!skipCloudPush) scheduleAutoSync();
  }

  // --------------------------------------------------------------------------
  // 2B. Smart 2-Way GitHub Gist Cloud Sync (Private Secret Gist)
  // --------------------------------------------------------------------------
  function loadGistCfg() {
    try {
      return JSON.parse(localStorage.getItem(GIST_CFG_KEY) || "null") || { token: "", gistId: "", lastSyncAt: "" };
    } catch {
      return { token: "", gistId: "", lastSyncAt: "" };
    }
  }

  function saveGistCfg(cfg) {
    try {
      localStorage.setItem(GIST_CFG_KEY, JSON.stringify(cfg));
    } catch {}
    updateSyncIndicators();
  }

  function mergeStates(local, remote) {
    if (!remote || typeof remote !== "object") return local;
    const merged = defaultState();
    merged.theme = local.theme || remote.theme || "light";

    // Merge history (keep latest attempt per question)
    merged.history = Object.assign({}, remote.history || {});
    for (const [qid, lRec] of Object.entries(local.history || {})) {
      const rRec = merged.history[qid];
      if (!rRec || (lRec.lastAt || 0) >= (rRec.lastAt || 0)) {
        merged.history[qid] = {
          correct: lRec.correct,
          attempts: Math.max(lRec.attempts || 1, (rRec && rRec.attempts) || 0),
          lastAt: Math.max(lRec.lastAt || 0, (rRec && rRec.lastAt) || 0),
        };
      }
    }

    // Merge bookmarks & mistakes
    merged.bookmarks = Array.from(new Set([...(local.bookmarks || []), ...(remote.bookmarks || [])]));
    const rawMistakes = Array.from(new Set([...(local.mistakes || []), ...(remote.mistakes || [])]));
    merged.mistakes = rawMistakes.filter((id) => !(merged.history[id] && merged.history[id].correct));

    // Merge personal notes
    merged.notes = Object.assign({}, remote.notes || {}, local.notes || {});

    // Merge flashcards (prefer highest mastery)
    const rank = { again: 1, good: 2, mastered: 3 };
    merged.flashcards = Object.assign({}, remote.flashcards || {});
    for (const [fcId, val] of Object.entries(local.flashcards || {})) {
      if ((rank[val] || 0) >= (rank[merged.flashcards[fcId]] || 0)) {
        merged.flashcards[fcId] = val;
      }
    }

    // Merge exams (deduplicate by date+mode+total)
    const seenEx = new Set();
    const allEx = [...(local.exams || []), ...(remote.exams || [])];
    merged.exams = [];
    for (const ex of allEx) {
      const sig = `${ex.date}|${ex.mode}|${ex.total}`;
      if (seenEx.has(sig)) continue;
      seenEx.add(sig);
      merged.exams.push(ex);
    }

    // Merge dailyLog (take max per date)
    merged.dailyLog = Object.assign({}, remote.dailyLog || {});
    for (const [d, cnt] of Object.entries(local.dailyLog || {})) {
      merged.dailyLog[d] = Math.max(cnt || 0, merged.dailyLog[d] || 0);
    }

    // Merge goals & streak
    merged.goals = Object.assign({}, remote.goals || {}, local.goals || {});
    const ls = local.streak || { count: 1, lastDate: todayKey() };
    const rs = remote.streak || { count: 1, lastDate: todayKey() };
    merged.streak = (ls.lastDate || "") >= (rs.lastDate || "")
      ? { count: Math.max(ls.count || 1, rs.count || 1), lastDate: ls.lastDate }
      : { count: Math.max(ls.count || 1, rs.count || 1), lastDate: rs.lastDate };

    return merged;
  }

  function updateSyncIndicators(syncing = false) {
    const cfg = loadGistCfg();
    const openBtn = document.getElementById("openSyncBtn");
    const statusPill = document.getElementById("syncStatusPill");
    const discBtn = document.getElementById("syncDisconnectBtn");
    const connected = !!(cfg.token && cfg.gistId);

    if (openBtn) {
      openBtn.textContent = syncing ? "🔄 Syncing..." : connected ? "☁️ Synced ✓" : "☁️ Cloud Sync";
      openBtn.classList.toggle("btn-emerald", connected && !syncing);
      openBtn.classList.toggle("btn-primary", !connected || syncing);
    }
    if (statusPill) {
      statusPill.textContent = syncing
        ? "🔄 Menyinkronkan..."
        : connected
        ? `✅ Terhubung (${cfg.lastSyncAt || "Baru saja"})`
        : "☁️ Belum Terhubung";
      statusPill.className = `pill ${connected ? "pill-emerald" : "pill-primary"}`;
    }
    if (discBtn) discBtn.classList.toggle("hidden", !connected);
  }

  function scheduleAutoSync() {
    const cfg = loadGistCfg();
    if (!cfg.token || !cfg.gistId) return;
    clearTimeout(autoSyncTimer);
    autoSyncTimer = setTimeout(() => {
      syncWithGist({ silent: true });
    }, 3000);
  }

  async function syncWithGist({ silent = false, tokenOverride = "", gistIdOverride = "" } = {}) {
    const cfg = loadGistCfg();
    const token = (tokenOverride || cfg.token || "").trim();
    let gistId = (gistIdOverride || cfg.gistId || "").trim();
    if (!token) {
      if (!silent) showToast("Masukkan GitHub Token terlebih dahulu!", "coral");
      return false;
    }

    const headers = {
      Authorization: `token ${token}`,
      Accept: "application/vnd.github+json",
      "Content-Type": "application/json",
    };

    updateSyncIndicators(true);
    try {
      // 1. If no Gist ID yet, auto-discover existing private ept-master-sync.json Gist!
      if (!gistId) {
        const listRes = await fetch("https://api.github.com/gists?per_page=50", { headers });
        if (!listRes.ok) throw new Error(`GitHub Auth gagal (${listRes.status}). Pastikan token memiliki izin 'gist'.`);
        const gists = await listRes.json();
        const found = gists.find((g) => g.files && g.files[GIST_FILENAME]);
        if (found) gistId = found.id;
      }

      // 2. If Gist exists, fetch remote state & 2-way merge!
      if (gistId) {
        const getRes = await fetch(`https://api.github.com/gists/${gistId}`, { headers });
        if (!getRes.ok) throw new Error(`Gist tidak ditemukan (${getRes.status}). Periksa Gist ID.`);
        const gistData = await getRes.json();
        const fileObj = gistData.files && gistData.files[GIST_FILENAME];
        if (fileObj && fileObj.content) {
          try {
            const remoteState = JSON.parse(fileObj.content);
            state = mergeStates(state, remoteState);
            saveState(true);
          } catch {}
        }
        // Push merged state back to Gist
        const patchRes = await fetch(`https://api.github.com/gists/${gistId}`, {
          method: "PATCH",
          headers,
          body: JSON.stringify({
            description: "EPT Master 3000 — Private Cloud Sync",
            files: { [GIST_FILENAME]: { content: JSON.stringify(state) } },
          }),
        });
        if (!patchRes.ok) throw new Error(`Gagal menyimpan ke Gist (${patchRes.status}).`);
      } else {
        // 3. Create brand-new Private Secret Gist
        const createRes = await fetch("https://api.github.com/gists", {
          method: "POST",
          headers,
          body: JSON.stringify({
            description: "EPT Master 3000 — Private Cloud Sync",
            public: false,
            files: { [GIST_FILENAME]: { content: JSON.stringify(state) } },
          }),
        });
        if (!createRes.ok) throw new Error(`Gagal membuat Gist baru (${createRes.status}).`);
        const created = await createRes.json();
        gistId = created.id;
      }

      const nowStr = new Date().toLocaleTimeString("id-ID", { hour: "2-digit", minute: "2-digit" });
      saveGistCfg({ token, gistId, lastSyncAt: nowStr });

      const gidInput = document.getElementById("syncGistIdInput");
      if (gidInput) gidInput.value = gistId;

      if (!document.getElementById("view-dashboard").classList.contains("hidden")) {
        renderDashboard();
      }
      if (!silent) showToast("☁️ Sinkronisasi GitHub Gist berhasil!");
      return true;
    } catch (err) {
      updateSyncIndicators(false);
      if (!silent) showToast(`❌ ${err.message || "Gagal sinkronisasi"}`, "coral");
      return false;
    }
  }

  // --------------------------------------------------------------------------
  // 3. TOEFL ITP / EPT Scaled Score Conversion (310 - 677)
  // --------------------------------------------------------------------------
  function scaleSection(correctCount, totalCount, maxScale) {
    if (!totalCount) return 31;
    const ratio = Math.max(0, Math.min(1, correctCount / totalCount));
    // Realistic TOEFL ITP curve (non-linear slight boost in middle, 31..68 or 31..67)
    const curved = Math.pow(ratio, 0.92);
    return Math.round(31 + curved * (maxScale - 31));
  }

  function computeTotalEPT(s1, s2, s3) {
    return Math.round(((s1 + s2 + s3) * 10) / 3);
  }

  function scoreBandLabel(score) {
    if (score >= 627) return "C1 Advanced — Sangat Unggul";
    if (score >= 543) return "B2 Upper-Intermediate — Siap CPNS/Beasiswa";
    if (score >= 460) return "B1 Intermediate — Cukup Baik";
    return "A2 Elementary — Terus Berlatih!";
  }

  // --------------------------------------------------------------------------
  // 4. Studio Neural HD MP3 Audio Engine (+ Web Speech Fallback)
  // --------------------------------------------------------------------------
  function fmtTime(sec) {
    if (!isFinite(sec) || sec < 0) return "0:00";
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return `${m}:${String(s).padStart(2, "0")}`;
  }

  const audioEngine = {
    el: new Audio(),
    playing: false,
    queueIdx: 0,
    lines: [],
    voices: [],
    init() {
      this.el.preload = "auto";
      this.el.addEventListener("timeupdate", () => {
        const bar = document.getElementById("audioSeekBar");
        const timeEl = document.getElementById("audioTimeText");
        if (this.el.duration && isFinite(this.el.duration)) {
          if (bar) bar.value = Math.round((this.el.currentTime / this.el.duration) * 100);
          if (timeEl) timeEl.textContent = `${fmtTime(this.el.currentTime)} / ${fmtTime(this.el.duration)}`;
        }
      });
      this.el.addEventListener("loadedmetadata", () => {
        const timeEl = document.getElementById("audioTimeText");
        if (timeEl && isFinite(this.el.duration)) {
          timeEl.textContent = `0:00 / ${fmtTime(this.el.duration)}`;
        }
      });
      this.el.addEventListener("ended", () => {
        this.playing = false;
        const wave = document.getElementById("waveBars");
        const status = document.getElementById("audioStatusText");
        const btn = document.getElementById("playAudioBtn");
        if (wave) wave.classList.remove("playing");
        if (status) status.textContent = "Audio selesai ✓";
        if (btn) btn.textContent = "↻ Putar Ulang";
      });
      if ("speechSynthesis" in window) {
        const load = () => { this.voices = window.speechSynthesis.getVoices() || []; };
        load();
        window.speechSynthesis.onvoiceschanged = load;
      }
    },
    preload(audioFile) {
      this.stop();
      const bar = document.getElementById("audioSeekBar");
      const timeEl = document.getElementById("audioTimeText");
      const btn = document.getElementById("playAudioBtn");
      const status = document.getElementById("audioStatusText");
      if (bar) bar.value = 0;
      if (timeEl) timeEl.textContent = "0:00 / 0:00";
      if (btn) btn.textContent = "▶ Putar Audio";
      if (audioFile) {
        this.el.src = audioFile;
        this.el.load();
        if (status) status.textContent = "Siap diputar (Neural HD)";
      } else {
        this.el.removeAttribute("src");
        if (status) status.textContent = "Siap diputar";
      }
    },
    setRate(rate) {
      const r = parseFloat(rate) || 1.0;
      this.el.playbackRate = r;
    },
    seek(percent) {
      if (this.el.duration && isFinite(this.el.duration)) {
        this.el.currentTime = (percent / 100) * this.el.duration;
      }
    },
    stop() {
      this.playing = false;
      this.lines = [];
      this.queueIdx = 0;
      try {
        this.el.pause();
        this.el.currentTime = 0;
      } catch {}
      if ("speechSynthesis" in window) {
        window.speechSynthesis.cancel();
      }
      const wave = document.getElementById("waveBars");
      const status = document.getElementById("audioStatusText");
      const btn = document.getElementById("playAudioBtn");
      const bar = document.getElementById("audioSeekBar");
      if (wave) wave.classList.remove("playing");
      if (status) status.textContent = "Siap diputar (Neural HD)";
      if (btn) btn.textContent = "▶ Putar Audio";
      if (bar) bar.value = 0;
    },
    playItem(q, rate = 1.0) {
      const r = parseFloat(rate) || 1.0;
      if (q && q.audioFile) {
        // Toggle pause/resume if same file is currently playing
        if (this.playing && !this.el.paused) {
          this.el.pause();
          this.playing = false;
          const wave = document.getElementById("waveBars");
          const btn = document.getElementById("playAudioBtn");
          const status = document.getElementById("audioStatusText");
          if (wave) wave.classList.remove("playing");
          if (btn) btn.textContent = "▶ Lanjutkan";
          if (status) status.textContent = "Dijeda";
          return;
        }
        if ("speechSynthesis" in window) window.speechSynthesis.cancel();
        if (!this.el.src || !this.el.src.endsWith(q.audioFile)) {
          this.el.src = q.audioFile;
        }
        this.el.playbackRate = r;
        this.playing = true;
        const wave = document.getElementById("waveBars");
        const btn = document.getElementById("playAudioBtn");
        const status = document.getElementById("audioStatusText");
        if (wave) wave.classList.add("playing");
        if (btn) btn.textContent = "⏸ Jeda";
        if (status) status.textContent = "Memutar Audio Neural HD...";
        this.el.play().catch(() => {
          // Automatic fallback to speechSynthesis only if MP3 fails to load
          this.playFallback(q.audio, r);
        });
        return;
      }
      this.playFallback(q ? q.audio : [], r);
    },
    pickVoice(speaker) {
      const enVoices = this.voices.filter((v) => /^en/i.test(v.lang));
      if (!enVoices.length) return null;
      const sp = (speaker || "").toLowerCase();
      if (sp.includes("woman") || sp.includes("female")) {
        return enVoices.find((v) => /aria|jenny|ava|emma|sonia|zira|samantha|female/i.test(v.name)) || enVoices[0];
      }
      return enVoices.find((v) => /andrew|brian|guy|ryan|david|mark|male/i.test(v.name)) || enVoices[Math.min(1, enVoices.length - 1)];
    },
    playFallback(lines, rate = 1.0) {
      if (!("speechSynthesis" in window)) {
        showToast("Audio tidak tersedia di browser ini. Kamu tetap bisa baca Transkrip.", "coral");
        return;
      }
      this.stop();
      this.lines = lines || [];
      this.queueIdx = 0;
      this.playing = true;
      const wave = document.getElementById("waveBars");
      if (wave) wave.classList.add("playing");
      this._speakNext(rate);
    },
    _speakNext(rate) {
      if (!this.playing || this.queueIdx >= this.lines.length) {
        this.stop();
        const status = document.getElementById("audioStatusText");
        if (status) status.textContent = "Audio selesai ✓";
        return;
      }
      const line = this.lines[this.queueIdx];
      const status = document.getElementById("audioStatusText");
      if (status) status.textContent = `Berbicara: ${line.speaker}...`;
      const utter = new SpeechSynthesisUtterance(line.text);
      utter.lang = "en-US";
      utter.rate = parseFloat(rate) || 1.0;
      const voice = this.pickVoice(line.speaker);
      if (voice) utter.voice = voice;
      utter.onend = () => {
        if (!this.playing) return;
        this.queueIdx += 1;
        setTimeout(() => this._speakNext(rate), 280);
      };
      utter.onerror = () => this.stop();
      window.speechSynthesis.speak(utter);
    },
  };
  audioEngine.init();

  // --------------------------------------------------------------------------
  // 5. Navigation & Theme
  // --------------------------------------------------------------------------
  const views = ["dashboard", "practice", "exam", "flashcards", "runner", "summary", "mistakes", "guide"];

  const REDUCED_MOTION = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Crisp Web Audio API Micro-SFX (zero external files, super gentle volume!)
  const sfx = {
    ctx: null,
    enabled() {
      return state.sfx !== false;
    },
    tone(freq, dur, type = "sine", vol = 0.06, delay = 0) {
      if (!this.enabled() || REDUCED_MOTION) return;
      try {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (!AC) return;
        if (!this.ctx) this.ctx = new AC();
        if (this.ctx.state === "suspended") this.ctx.resume();
        const t = this.ctx.currentTime + delay;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = type;
        osc.frequency.setValueAtTime(freq, t);
        gain.gain.setValueAtTime(0.0001, t);
        gain.gain.exponentialRampToValueAtTime(vol, t + 0.015);
        gain.gain.exponentialRampToValueAtTime(0.0001, t + dur);
        osc.connect(gain);
        gain.connect(this.ctx.destination);
        osc.start(t);
        osc.stop(t + dur + 0.02);
      } catch {}
    },
    correct() {
      this.tone(587.33, 0.11, "sine", 0.055, 0);
      this.tone(880.0, 0.16, "sine", 0.06, 0.08);
    },
    wrong() {
      this.tone(240, 0.14, "triangle", 0.05, 0);
      this.tone(196, 0.18, "triangle", 0.045, 0.09);
    },
    flip() {
      this.tone(440, 0.06, "sine", 0.03, 0);
    },
    celebrate() {
      this.tone(523.25, 0.12, "sine", 0.06, 0);
      this.tone(659.25, 0.12, "sine", 0.06, 0.1);
      this.tone(783.99, 0.14, "sine", 0.065, 0.2);
      this.tone(1046.5, 0.28, "sine", 0.07, 0.3);
    },
  };

  function animateNumber(el, target, { prefix = "", suffix = "", duration = 520 } = {}) {
    if (!el || !isFinite(target)) return;
    if (REDUCED_MOTION || target === 0) {
      el.textContent = `${prefix}${target.toLocaleString("id-ID")}${suffix}`;
      return;
    }
    const startVal = 0;
    const t0 = performance.now();
    const step = (now) => {
      const p = Math.min(1, (now - t0) / duration);
      const eased = 1 - Math.pow(1 - p, 3);
      const val = Math.round(startVal + (target - startVal) * eased);
      el.textContent = `${prefix}${val.toLocaleString("id-ID")}${suffix}`;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  function launchConfetti() {
    if (REDUCED_MOTION) return;
    const layer = document.createElement("div");
    layer.className = "confetti-layer";
    const colors = ["#2563eb", "#ff5a36", "#10b981", "#f59e0b", "#7c3aed"];
    for (let i = 0; i < 34; i++) {
      const bit = document.createElement("span");
      bit.className = "confetti-bit";
      bit.style.left = `${Math.random() * 100}%`;
      bit.style.background = colors[i % colors.length];
      bit.style.animationDelay = `${(Math.random() * 0.45).toFixed(2)}s`;
      bit.style.setProperty("--dx", `${Math.round((Math.random() - 0.5) * 140)}px`);
      layer.appendChild(bit);
    }
    document.body.appendChild(layer);
    setTimeout(() => layer.remove(), 2400);
  }

  function showToast(msg, variant = "emerald") {
    const stack = document.getElementById("toastStack");
    if (!stack) return;
    const item = document.createElement("div");
    item.className = `toast-item${variant === "coral" ? " coral" : ""}`;
    item.textContent = msg;
    stack.appendChild(item);
    setTimeout(() => {
      item.style.opacity = "0";
      item.style.transform = "translateY(8px)";
      item.style.transition = "all 0.2s ease";
      setTimeout(() => item.remove(), 220);
    }, 2400);
  }

  function askConfirm({ title = "Konfirmasi", message = "", okText = "Ya, Lanjutkan", cancelText = "Batal", okClass = "btn-coral" } = {}) {
    return new Promise((resolve) => {
      const existing = document.getElementById("customConfirmBackdrop");
      if (existing) existing.remove();
      const wrap = document.createElement("div");
      wrap.id = "customConfirmBackdrop";
      wrap.className = "modal-backdrop";
      wrap.innerHTML = `
        <div class="modal-card" style="max-width:420px; padding:22px 24px;">
          <h3 style="font-size:18px; font-weight:800; margin-bottom:8px;">${escapeHtml(title)}</h3>
          <p class="page-desc" style="margin-bottom:20px; line-height:1.6;">${escapeHtml(message)}</p>
          <div style="display:flex; justify-content:flex-end; gap:8px; flex-wrap:wrap;">
            <button type="button" class="btn btn-outline btn-sm" id="ccCancelBtn">${escapeHtml(cancelText)}</button>
            <button type="button" class="btn ${okClass} btn-sm" id="ccOkBtn">${escapeHtml(okText)}</button>
          </div>
        </div>
      `;
      document.body.appendChild(wrap);
      const done = (val) => {
        document.removeEventListener("keydown", onKey);
        wrap.remove();
        resolve(val);
      };
      const onKey = (e) => { if (e.key === "Escape") done(false); };
      document.addEventListener("keydown", onKey);
      wrap.addEventListener("click", (e) => { if (e.target === wrap) done(false); });
      wrap.querySelector("#ccCancelBtn").addEventListener("click", () => done(false));
      wrap.querySelector("#ccOkBtn").addEventListener("click", () => done(true));
    });
  }

  function showView(name) {
    audioEngine.stop();
    if (name !== "runner") document.body.classList.remove("zen-mode");
    views.forEach((v) => {
      const el = document.getElementById(`view-${v}`);
      if (el) el.classList.toggle("hidden", v !== name);
    });
    document.querySelectorAll(".nav-btn, .mob-nav-btn").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.view === name);
    });
    const hairline = document.getElementById("runnerHairline");
    if (hairline) hairline.classList.toggle("hidden", name !== "runner");
    if (name === "dashboard") renderDashboard();
    if (name === "practice") updatePracticeMatchCount();
    if (name === "mistakes") renderMistakesView();
    if (name === "flashcards") renderFlashcard();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute("data-theme", theme);
    const btn = document.getElementById("themeToggleBtn");
    if (btn) btn.textContent = theme === "dark" ? "☀️ Mode Terang" : "🌙 Mode Gelap";
    saveState();
  }

  // --------------------------------------------------------------------------
  // 6. Dashboard Rendering
  // --------------------------------------------------------------------------
  function renderDashboard() {
    const totalBank = ALL_QUESTIONS.length;
    document.getElementById("sidebarBankCount").textContent = `${totalBank.toLocaleString("id-ID")} Soal Terverifikasi`;

    const histEntries = Object.entries(state.history);
    const solvedCount = histEntries.length;
    const correctCount = histEntries.filter(([, v]) => v.correct).length;
    const accuracy = solvedCount ? Math.round((correctCount / solvedCount) * 100) : 0;

    animateNumber(document.getElementById("statSolved"), solvedCount);
    document.getElementById("statSolvedPct").textContent = `${((solvedCount / totalBank) * 100).toFixed(1)}% dari ${totalBank.toLocaleString("id-ID")} soal`;
    animateNumber(document.getElementById("statAccuracy"), accuracy, { suffix: "%" });
    document.getElementById("statCorrectCount").textContent = `${correctCount} benar / ${solvedCount} soal`;
    animateNumber(document.getElementById("statMistakes"), state.mistakes.length);
    document.getElementById("statBookmarks").textContent = `${state.bookmarks.length} soal di-bookmark`;
    document.getElementById("streakPill").textContent = `🔥 Streak: ${state.streak.count || 1} Hari`;

    // Daily Goal, Target Score & Exam Countdown
    const goals = Object.assign({ targetScore: 550, dailyTarget: 30, examDate: "" }, state.goals);
    state.goals = goals;
    const todaySolved = (state.dailyLog && state.dailyLog[todayKey()]) || 0;
    const dailyPct = Math.min(100, Math.round((todaySolved / goals.dailyTarget) * 100));
    document.getElementById("targetPill").textContent = `🎯 Target: ${goals.targetScore}+`;
    document.getElementById("chartTargetBadge").textContent = `Garis Target: ${goals.targetScore}`;
    document.getElementById("dailyGoalLabel").textContent = `📅 Target Harian: ${todaySolved} / ${goals.dailyTarget} soal hari ini${todaySolved >= goals.dailyTarget ? " 🎉 Tercapai!" : ""}`;
    document.getElementById("dailyGoalFill").style.width = `${dailyPct}%`;
    const ringFill = document.getElementById("dailyRingFill");
    const ringPct = document.getElementById("dailyRingPct");
    const goalBadge = document.getElementById("dailyGoalBadge");
    if (ringFill) {
      const circ = 201.06;
      ringFill.style.strokeDashoffset = (circ * (1 - dailyPct / 100)).toFixed(2);
    }
    if (ringPct) ringPct.textContent = `${dailyPct}%`;
    if (goalBadge) {
      goalBadge.textContent = todaySolved >= goals.dailyTarget ? "🎉 Tercapai!" : `${todaySolved}/${goals.dailyTarget}`;
    }
    render7DayActivity(goals.dailyTarget);
    document.getElementById("goalScoreSelect").value = String(goals.targetScore);
    document.getElementById("goalDailySelect").value = String(goals.dailyTarget);
    document.getElementById("goalExamDate").value = goals.examDate || "";

    const cdEl = document.getElementById("examCountdownText");
    if (goals.examDate) {
      const dExam = new Date(goals.examDate + "T00:00:00");
      const dNow = new Date(todayKey() + "T00:00:00");
      const daysLeft = Math.round((dExam - dNow) / 86400000);
      cdEl.textContent =
        daysLeft > 0
          ? `⏳ H-${daysLeft} Hari Menuju Ujian EPT`
          : daysLeft === 0
          ? "🔥 Hari Ini Ujian EPT — Semangat!"
          : `✅ Ujian telah berlalu (${Math.abs(daysLeft)} hari lalu)`;
    } else {
      cdEl.textContent = "Atur tanggal ujianmu di samping →";
    }

    renderScoreChart(goals.targetScore);

    const badge = document.getElementById("mistakeBadge");
    if (state.mistakes.length > 0) {
      badge.textContent = state.mistakes.length;
      badge.classList.remove("hidden");
    } else {
      badge.classList.add("hidden");
    }

    // Estimated EPT Score + Animated SVG Score Gauge
    let numericScore = 0;
    if (state.exams.length > 0) {
      const latest = state.exams[0];
      numericScore = latest.total;
      animateNumber(document.getElementById("statEstScore"), latest.total);
      document.getElementById("statEstBand").textContent = scoreBandLabel(latest.total);
    } else if (solvedCount >= 5) {
      const secAcc = (secList) => {
        const solved = secList.filter((q) => state.history[q.id]);
        if (!solved.length) return accuracy / 100;
        return solved.filter((q) => state.history[q.id].correct).length / solved.length;
      };
      const s1 = scaleSection(secAcc(BANK.listening) * 50, 50, 68);
      const s2 = scaleSection(secAcc([...BANK.structure, ...BANK.written]) * 40, 40, 68);
      const s3 = scaleSection(secAcc(BANK.reading) * 50, 50, 67);
      const est = computeTotalEPT(s1, s2, s3);
      numericScore = est;
      animateNumber(document.getElementById("statEstScore"), est, { prefix: "~" });
      document.getElementById("statEstBand").textContent = scoreBandLabel(est);
    } else {
      document.getElementById("statEstScore").textContent = "—";
      document.getElementById("statEstBand").textContent = "Kerjakan min. 5 soal untuk estimasi";
    }
    const gaugeEl = document.getElementById("scoreGaugeFill");
    if (gaugeEl) {
      const circ = 314.16;
      const ratio = numericScore > 0 ? Math.max(0.05, Math.min(1, (numericScore - 310) / (677 - 310))) : 0;
      gaugeEl.style.strokeDashoffset = (circ * (1 - ratio)).toFixed(2);
    }

    renderMilestones(solvedCount, numericScore);
    renderSmartRecommendation(solvedCount, numericScore);

    // Section Progress Bars
    const sections = [
      { key: "listening", label: "Section 1: Listening Comprehension", color: "sky" },
      { key: "structure", label: "Section 2A: Structure", color: "primary" },
      { key: "written", label: "Section 2B: Written Expression", color: "violet" },
      { key: "reading", label: "Section 3: Reading Comprehension", color: "emerald" },
      { key: "vocab", label: "Bonus: Academic Vocabulary & Idioms", color: "amber" },
    ];
    const progHtml = sections
      .map((s) => {
        const list = BANK[s.key];
        const done = list.filter((q) => state.history[q.id]).length;
        const ok = list.filter((q) => state.history[q.id] && state.history[q.id].correct).length;
        const pct = list.length ? Math.round((done / list.length) * 100) : 0;
        const acc = done ? Math.round((ok / done) * 100) : 0;
        return `
          <div class="prog-row">
            <div class="prog-head">
              <span>${s.label}</span>
              <span style="color:var(--text-muted);">${done}/${list.length} (${pct}%) • Akurasi ${acc}%</span>
            </div>
            <div class="prog-track">
              <div class="prog-fill ${s.color}" style="width:${Math.max(pct, done ? 2 : 0)}%"></div>
            </div>
          </div>
        `;
      })
      .join("");
    document.getElementById("sectionProgressList").innerHTML = progHtml;

    // Weakest Skills Analysis
    const skillStats = {};
    for (const [qid, rec] of histEntries) {
      const q = Q_BY_ID[qid];
      if (!q) continue;
      if (!skillStats[q.skill]) skillStats[q.skill] = { total: 0, correct: 0 };
      skillStats[q.skill].total += 1;
      if (rec.correct) skillStats[q.skill].correct += 1;
    }
    const ranked = Object.entries(skillStats)
      .filter(([, v]) => v.total >= 2)
      .map(([skill, v]) => ({ skill, acc: Math.round((v.correct / v.total) * 100), total: v.total }))
      .sort((a, b) => a.acc - b.acc)
      .slice(0, 5);

    const weakBox = document.getElementById("weakSkillsList");
    if (!ranked.length) {
      weakBox.innerHTML = `<p class="page-desc">Belum ada data cukup. Kerjakan minimal 10 soal untuk melihat topik terlemah yang perlu diprioritaskan!</p>`;
    } else {
      weakBox.innerHTML = ranked
        .map(
          (r) => `
          <button class="weak-row-btn" data-skill="${escapeHtml(r.skill)}" title="Klik untuk langsung latihan 10 soal topik ini">
            <div class="prog-head" style="margin-bottom:5px;">
              <span>${escapeHtml(r.skill)}</span>
              <span style="color:${r.acc < 70 ? "var(--rose)" : "var(--emerald)"};">${r.acc}% (${r.total}) →</span>
            </div>
            <div class="prog-track">
              <div class="prog-fill ${r.acc < 60 ? "rose" : r.acc < 80 ? "amber" : "emerald"}" style="width:${r.acc}%"></div>
            </div>
          </button>
        `
        )
        .join("");
      weakBox.querySelectorAll(".weak-row-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const sk = btn.dataset.skill;
          const pool = ALL_QUESTIONS.filter((q) => q.skill === sk);
          startSession({
            title: `🎯 Drill Fokus: ${sk}`,
            mode: "practice",
            questions: sampleDiverse(pool, 10),
            feedbackMode: "instant",
            durationSeconds: 0,
          });
        });
      });
    }

    // Exam History Table
    document.getElementById("simCountPill").textContent = `${state.exams.length} Simulasi`;
    const simNum = document.getElementById("simCountNum");
    if (simNum) simNum.textContent = state.exams.length;
    const tbody = document.getElementById("examHistoryBody");
    if (!state.exams.length) {
      tbody.innerHTML = `<tr><td colspan="6" style="color:var(--text-muted); text-align:center; padding:18px;">Belum ada riwayat simulasi ujian. Mulai simulasi pertama di menu Simulasi Ujian EPT!</td></tr>`;
    } else {
      tbody.innerHTML = state.exams
        .slice(0, 15)
        .map(
          (ex) => `
          <tr>
            <td>${ex.date}</td>
            <td><span class="pill ${ex.mode === "Full EPT" ? "pill-primary" : "pill-emerald"}">${ex.mode}</span></td>
            <td><strong>${ex.s1}</strong> <span style="color:var(--text-muted); font-size:12px;">(${ex.raw.s1})</span></td>
            <td><strong>${ex.s2}</strong> <span style="color:var(--text-muted); font-size:12px;">(${ex.raw.s2})</span></td>
            <td><strong>${ex.s3}</strong> <span style="color:var(--text-muted); font-size:12px;">(${ex.raw.s3})</span></td>
            <td><strong style="font-size:15px; color:var(--primary);">${ex.total}</strong></td>
          </tr>
        `
        )
        .join("");
    }
  }

  function render7DayActivity(dailyTarget) {
    const el = document.getElementById("activity7d");
    if (!el) return;
    const days = ["Min", "Sen", "Sel", "Rab", "Kam", "Jum", "Sab"];
    const log = state.dailyLog || {};
    const cols = [];
    for (let offset = 6; offset >= 0; offset--) {
      const d = new Date();
      d.setDate(d.getDate() - offset);
      const key = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
      const cnt = log[key] || 0;
      const hPct = cnt > 0 ? Math.max(18, Math.min(100, Math.round((cnt / Math.max(15, dailyTarget)) * 100))) : 10;
      const cls = offset === 0 ? "act-bar is-today" : cnt > 0 ? "act-bar has-val" : "act-bar";
      cols.push(`
        <div class="act-col" title="${key}: ${cnt} soal">
          <div class="${cls}" style="height:${hPct}%"></div>
          <span class="act-day">${days[d.getDay()]}</span>
        </div>
      `);
    }
    el.innerHTML = cols.join("");
  }

  let recActionHandler = null;

  function renderMilestones(solvedCount, estScore) {
    const row = document.getElementById("milestonesRow");
    if (!row) return;
    const fcMastered = Object.values(state.flashcards || {}).filter((v) => v === "mastered").length;
    const bestExam = state.exams.reduce((m, e) => Math.max(m, e.total || 0), estScore || 0);
    const items = [
      { icon: "🎯", title: "Pemanasan", sub: "10+ soal selesai", ok: solvedCount >= 10 },
      { icon: "⚡", title: "100 Club", sub: "100+ soal selesai", ok: solvedCount >= 100 },
      { icon: "🔥", title: "Konsisten", sub: "Streak 3+ hari", ok: (state.streak.count || 1) >= 3 },
      { icon: "🏆", title: "Siap CPNS 550+", sub: "Skor ≥ 550", ok: bestExam >= 550 },
      { icon: "💎", title: "Elite C1 625+", sub: "Skor ≥ 625", ok: bestExam >= 625 },
      { icon: "🃏", title: "Vocab Master", sub: "25+ kartu hafal", ok: fcMastered >= 25 },
    ];
    row.innerHTML = items
      .map(
        (m) => `
        <div class="milestone-chip${m.ok ? " unlocked" : ""}">
          <span class="ms-icon">${m.icon}</span>
          <div>
            <div class="ms-title">${m.title}${m.ok ? " ✓" : ""}</div>
            <div class="ms-sub">${m.sub}</div>
          </div>
        </div>
      `
      )
      .join("");
  }

  function renderSmartRecommendation(solvedCount, estScore) {
    const msgEl = document.getElementById("recMessage");
    const btnEl = document.getElementById("recActionBtn");
    if (!msgEl || !btnEl) return;

    if (state.exams.length > 0 && state.exams[0].s2 < Math.min(state.exams[0].s1, state.exams[0].s3) - 4) {
      const ex = state.exams[0];
      msgEl.textContent = `Section 2 kamu (${ex.s2}) punya potensi lonjakan terbesar dibanding S1 (${ex.s1}) & S3 (${ex.s3}). Fokus 15 menit ke Paket 6 Pola Target 650+!`;
      btnEl.textContent = "🚀 Drill 6 Pola 650+";
      recActionHandler = () => document.getElementById("dashBoosterBtn").click();
    } else if (state.mistakes.length >= 5) {
      msgEl.textContent = `Ada ${state.mistakes.length} soal di Bank Salah yang siap kamu tuntaskan hari ini agar tidak terulang di hari ujian!`;
      btnEl.textContent = `🎯 Review ${Math.min(20, state.mistakes.length)} Soal Salah`;
      recActionHandler = () => document.getElementById("dashWeakDrillBtn").click();
    } else if (solvedCount < 15) {
      msgEl.textContent = "Baru mulai? Coba Mini EPT Express (35 soal • 30 menit) atau Latihan Cepat 20 soal untuk memetakan kekuatan & kelemahanmu!";
      btnEl.textContent = "⚡ Mulai Latihan Cepat";
      recActionHandler = () => document.getElementById("dashQuickDrillBtn").click();
    } else {
      msgEl.textContent = `Progres mantap (${solvedCount} soal selesai)! Asah kecepatan refleks Section 2 dengan 1 sesi Grammar Speed Blitz (5 menit).`;
      btnEl.textContent = "🔥 Mulai Speed Blitz";
      recActionHandler = () => document.getElementById("startBlitzBtn").click();
    }
  }

  function renderScoreChart(targetScore) {
    const wrap = document.getElementById("scoreChartWrap");
    if (!wrap) return;
    if (!state.exams || !state.exams.length) {
      wrap.innerHTML = `<p class="page-desc" style="text-align:center; padding:18px;">Selesaikan minimal 1 Simulasi (Mini atau Full) untuk melihat grafik perkembangan skormu dibanding garis target!</p>`;
      return;
    }
    const pts = [...state.exams].reverse().slice(-12);
    const W = 680, H = 185, padL = 42, padR = 24, padT = 20, padB = 30;
    const minY = 310, maxY = 677;
    const yOf = (val) => padT + ((maxY - val) / (maxY - minY)) * (H - padT - padB);
    const xOf = (idx) => pts.length === 1 ? W / 2 : padL + (idx / (pts.length - 1)) * (W - padL - padR);

    const targetY = yOf(targetScore);
    const polyPts = pts.map((p, i) => `${xOf(i).toFixed(1)},${yOf(p.total).toFixed(1)}`).join(" ");
    const gridVals = [350, 450, 550, 650];
    const gridLines = gridVals.map((v) => {
      const y = yOf(v).toFixed(1);
      return `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="var(--border)" stroke-width="1"/>
              <text x="${padL - 8}" y="${parseFloat(y) + 4}" text-anchor="end" font-size="11" fill="var(--text-muted)">${v}</text>`;
    }).join("");

    const dots = pts.map((p, i) => {
      const cx = xOf(i).toFixed(1);
      const cy = yOf(p.total).toFixed(1);
      const color = p.total >= targetScore ? "var(--emerald)" : "var(--primary)";
      return `<circle cx="${cx}" cy="${cy}" r="5.5" fill="${color}" stroke="var(--surface)" stroke-width="2"/>
              <text x="${cx}" y="${parseFloat(cy) - 10}" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">${p.total}</text>
              <text x="${cx}" y="${H - 8}" text-anchor="middle" font-size="10.5" fill="var(--text-muted)">#${i + 1}</text>`;
    }).join("");

    wrap.innerHTML = `
      <svg class="chart-svg" viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet">
        ${gridLines}
        <line x1="${padL}" y1="${targetY.toFixed(1)}" x2="${W - padR}" y2="${targetY.toFixed(1)}" stroke="var(--emerald)" stroke-width="1.5" stroke-dasharray="6 4"/>
        <text x="${W - padR}" y="${(targetY - 5).toFixed(1)}" text-anchor="end" font-size="10.5" font-weight="700" fill="var(--emerald)">Target ${targetScore}</text>
        ${pts.length > 1 ? `<polyline fill="none" stroke="var(--primary)" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" points="${polyPts}"/>` : ""}
        ${dots}
      </svg>
    `;
  }

  // --------------------------------------------------------------------------
  // 7. Practice Filters & Pool Builder
  // --------------------------------------------------------------------------
  function populateSkillDropdown() {
    const sec = document.getElementById("pracSection").value;
    const pool = sec === "all" ? ALL_QUESTIONS : BANK[sec] || [];
    const skills = Array.from(new Set(pool.map((q) => q.skill))).sort();
    const sel = document.getElementById("pracSkill");
    sel.innerHTML = `<option value="all">Semua Topik (${skills.length} topik)</option>` +
      skills.map((sk) => `<option value="${escapeHtml(sk)}">${escapeHtml(sk)}</option>`).join("");
  }

  function getFilteredPracticePool() {
    const sec = document.getElementById("pracSection").value;
    const skill = document.getElementById("pracSkill").value;
    const diff = document.getElementById("pracDiff").value;
    const status = document.getElementById("pracStatus").value;

    let pool = sec === "all" ? [...ALL_QUESTIONS] : [...(BANK[sec] || [])];
    if (skill !== "all") pool = pool.filter((q) => q.skill === skill);
    if (diff !== "all" && diff !== "progressive") pool = pool.filter((q) => q.difficulty === diff);

    if (status === "mistakes") {
      const mset = new Set(state.mistakes);
      pool = pool.filter((q) => mset.has(q.id));
    } else if (status === "bookmarked") {
      const bset = new Set(state.bookmarks);
      pool = pool.filter((q) => bset.has(q.id));
    } else if (status === "unseen") {
      const unseen = pool.filter((q) => !state.history[q.id]);
      const seen = pool.filter((q) => state.history[q.id]);
      return [...shuffle(unseen), ...shuffle(seen)];
    }
    return shuffle(pool);
  }

  function updatePracticeMatchCount() {
    const pool = getFilteredPracticePool();
    document.getElementById("pracMatchCount").textContent = `Tersedia: ${pool.length.toLocaleString("id-ID")} soal cocok`;
    document.getElementById("startPracticeBtn").disabled = pool.length === 0;

    // Show "Konsep Dasar Sebelum Mulai" brief whenever a specific topic or section is chosen
    const briefEl = document.getElementById("pracConceptBrief");
    if (briefEl) {
      const sec = document.getElementById("pracSection").value;
      const skill = document.getElementById("pracSkill").value;
      const les = skill !== "all"
        ? LESSONS.find((l) => (sec === "all" || l.section === sec) && l.skills.includes(skill))
        : sec !== "all"
        ? LESSONS.find((l) => l.section === sec)
        : null;
      if (les) {
        briefEl.classList.remove("hidden");
        briefEl.innerHTML = `
          <div style="font-size:11.5px; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:var(--emerald); margin-bottom:4px;">📘 Konsep Dasar Sebelum Mulai — ${escapeHtml(les.title)}</div>
          <div style="font-size:13.8px; font-weight:500; margin-bottom:6px;">${escapeHtml(les.simple)}</div>
          <div style="font-size:13px; color:var(--text-2);"><strong>✅ Contoh Benar:</strong> ${escapeHtml(les.right)}</div>
        `;
      } else {
        briefEl.classList.add("hidden");
      }
    }
  }

  // --------------------------------------------------------------------------
  // 8. Quiz / Exam Runner State
  // --------------------------------------------------------------------------
  let session = null;
  let timerInterval = null;

  function startSession({ title, mode, questions, feedbackMode, durationSeconds }) {
    if (!questions || !questions.length) {
      showToast("Tidak ada soal yang cocok dengan filter tersebut.", "coral");
      return;
    }
    clearInterval(timerInterval);
    session = {
      title,
      mode, // "practice" | "Full EPT" | "Mini EPT" | "Speed Blitz"
      questions,
      feedbackMode, // "instant" | "end"
      index: 0,
      answers: {}, // idx -> choice (0..3)
      flags: new Set(),
      remainingSec: durationSeconds || 0,
      totalSec: durationSeconds || 0,
      startedAt: Date.now(),
      navDir: "next",
      combo: 0,
      bestCombo: 0,
      finished: false,
    };
    const comboPill = document.getElementById("comboPill");
    if (comboPill) comboPill.classList.add("hidden");

    document.getElementById("runnerTitle").textContent = title;
    const timerWrap = document.getElementById("timerWrap");
    if (durationSeconds > 0) {
      if (timerWrap) {
        timerWrap.classList.remove("hidden");
        timerWrap.classList.remove("warning");
      }
      renderTimer();
      timerInterval = setInterval(() => {
        if (!session || session.finished) {
          clearInterval(timerInterval);
          return;
        }
        session.remainingSec -= 1;
        renderTimer();
        if (session.remainingSec <= 0) {
          clearInterval(timerInterval);
          showToast("⏱️ Waktu ujian habis! Menilai otomatis...", "coral");
          finishSession();
        }
      }, 1000);
    } else if (timerWrap) {
      timerWrap.classList.add("hidden");
    }

    showView("runner");
    renderCurrentQuestion();
  }

  function renderTimer() {
    const el = document.getElementById("runnerTimer");
    const wrap = document.getElementById("timerWrap");
    const arc = document.getElementById("timerRingArc");
    const s = Math.max(0, session.remainingSec);
    const mins = Math.floor(s / 60);
    const secs = s % 60;
    if (el) el.textContent = `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
    if (wrap) wrap.classList.toggle("warning", s <= 180);
    if (arc && session.totalSec > 0) {
      const circ = 59.69;
      const ratio = Math.max(0, Math.min(1, s / session.totalSec));
      arc.style.strokeDashoffset = (circ * (1 - ratio)).toFixed(2);
    }
  }

  function renderWrittenText(raw, revealErrorIdx, correctionText = "") {
    return escapeHtml(raw).replace(/\[(A|B|C|D)\](.*?)\[\/\1\]/g, (_, letter, inner) => {
      const idx = "ABCD".indexOf(letter);
      const isErr = revealErrorIdx !== null && idx === revealErrorIdx;
      const fixHtml = isErr && correctionText
        ? `<span class="we-fix-badge">→ ${escapeHtml(correctionText)}</span>`
        : "";
      return `<span class="we-seg${isErr ? " is-error" : ""}" data-letter="${letter}">${inner}</span>${fixHtml}`;
    });
  }

  // Visual Rule Flow Diagrams tailored per EPT skill (for Interactive Animated Discussion!)
  function getSkillDiagram(q) {
    const sk = (q.skill || "").toLowerCase();
    if (sk.includes("subjunctive")) {
      return [["insist / recommend + that", ""], ["Subjek", ""], ["V1 Polos / be + V3", "accent"]];
    }
    if (sk.includes("inversion")) {
      return [["Negatif di Awal", "coral"], ["Auxiliary (did/have/can)", ""], ["Subjek", ""], ["Verb", "accent"]];
    }
    if (sk.includes("participle") || sk.includes("reduced")) {
      return [["Sudah ada Verb Utama", ""], ["Aktif → V-ing", "accent"], ["Pasif → V3", "accent"]];
    }
    if (sk.includes("preposition") || sk.includes("adverb")) {
      return [["Frasa Benda → Despite / Because of", ""], ["Klausa S+V → Although / Because", "accent"]];
    }
    if (sk.includes("subject-verb")) {
      return [["Subjek Inti", ""], ["Coret (of/in/on)", "coral"], ["Tunggal +s | Jamak polos", "accent"]];
    }
    if (sk.includes("verb form") || sk.includes("tense") || sk.includes("gerund")) {
      return [["has/was + V3", "accent"], ["modal + V1 polos", ""], ["preposisi + V-ing", "accent"]];
    }
    if (sk.includes("parallel")) {
      return [["both → and", "accent"], ["neither → nor", "accent"], ["not only → but also", "accent"]];
    }
    if (sk.includes("pronoun")) {
      return [["Each / Every + Benda", ""], ["Tunggal", "coral"], ["its / his or her", "accent"]];
    }
    if (sk.includes("word form")) {
      return [["Adj + Benda", "accent"], ["Adv (-ly) + Verb / Adj", "accent"]];
    }
    if (sk.includes("comparative")) {
      return [["The + lebih...", ""], ["the + lebih...", "accent"], ["2 hal: -er | ≥3 hal: -est", ""]];
    }
    if (sk.includes("appositive")) {
      return [["Subjek", ""], [", Frasa Penjelas (tanpa is/was) ,", "coral"], ["Verb Utama", "accent"]];
    }
    if (q.section === "listening") {
      return [["Fokus Pembicara 2", "coral"], ["Tangkap Idiom / Makna Tersirat", ""], ["Pilih Parafrase", "accent"]];
    }
    if (q.section === "reading") {
      return [["Scan Kata Kunci", ""], ["Baca 1–2 Kalimat Konteks", ""], ["Cocokkan Parafrase", "accent"]];
    }
    return [["Cek Konteks Kalimat", ""], ["Tentukan Nuansa / Kolokasi", "accent"]];
  }

  function highlightExplanationText(text) {
    let safe = escapeHtml(text);
    // Highlight quoted grammar words/phrases cleanly
    safe = safe.replace(/'([^']{1,42})'/g, `<span class="exp-hl">$1</span>`);
    return safe;
  }

  function diagnoseWrongChoice(q, chosen, letters) {
    if (chosen === null || chosen === undefined || chosen === q.answer) return "";
    const ch = String(q.options[chosen] || "").trim();
    const ok = String(q.options[q.answer] || "").trim();
    const chL = ch.toLowerCase();
    const okL = ok.toLowerCase();
    const sk = String(q.skill || "").toLowerCase();

    // 1. Written Expression: user clicked a segment that is actually already correct
    if (q.section === "written") {
      const fixTxt = q.correction ? ` → seharusnya diganti menjadi '${q.correction}'` : "";
      return `Bagian '${ch}' sebenarnya sudah benar. Kesalahannya ada di (${letters[q.answer]}) '${ok}'${fixTxt}.`;
    }

    // 2. Modal / do-did-does + wrong verb form (e.g., "could neighboring states resolved" vs "can neighboring states resolve")
    const modalMatch = chL.match(/\b(can|could|will|would|shall|should|may|might|must|do|does|did)\b/);
    if (modalMatch) {
      const mod = modalMatch[1];
      if (/\b(can|could|will|would|shall|should|may|might|must)\s+to\b/.test(chL)) {
        return `Setelah kata bantu '${mod}', TIDAK BOLEH pakai 'to' — langsung kata kerja dasar polos!`;
      }
      const chWords = chL.split(/\s+/);
      const okWords = okL.split(/\s+/);
      const badEd = chWords.find((w) => /(ed|ing)$/.test(w) && okWords.some((ow) => w.startsWith(ow.slice(0, Math.max(3, ow.length - 1))) && ow !== w));
      if (badEd) {
        const goodV = okWords.find((ow) => badEd.startsWith(ow.slice(0, Math.max(3, ow.length - 1))) && ow !== badEd);
        return `Urutannya mungkin sudah mirip, TAPI setelah kata bantu '${mod}', kata kerjanya WAJIB bentuk dasar polos ('${goodV}'), bukan '${badEd}'!`;
      }
    }

    // 3. Same words, wrong word order (Inversion vs Indirect Question)
    const normSort = (s) => s.toLowerCase().replace(/[^a-z0-9\s]/g, "").split(/\s+/).filter(Boolean).sort().join(" ");
    if (normSort(ch) === normSort(ok) && chL !== okL) {
      if (sk.includes("invers")) {
        return `Kata-katanya sudah pas, TAPI urutannya belum dibalik! Pindahkan kata bantu ke depan subjek (seperti kalimat tanya).`;
      }
      return `Kata-katanya sudah tepat, TAPI urutannya salah. Di tengah kalimat pernyataan, subjek harus tetap di depan kata kerja ('${ok}').`;
    }

    // 4. Singular vs Plural SVA mismatch
    const plurals = new Set(["are", "were", "have", "have been", "do"]);
    const singulars = new Set(["is", "was", "has", "has been", "does"]);
    if (plurals.has(chL) && singulars.has(okL)) {
      return `'${ch}' hanya untuk subjek JAMAK (banyak), padahal subjek asli kalimat ini dianggap TUNGGAL (1), jadi wajib pakai '${ok}'.`;
    }
    if (singulars.has(chL) && plurals.has(okL)) {
      return `'${ch}' hanya untuk subjek TUNGGAL (1), padahal subjek asli kalimat ini JAMAK (lebih dari 1), jadi wajib pakai '${ok}'.`;
    }

    // 4.5. do/does/did vs to be (is/am/are/was/were) — VERY common beginner confusion!
    const chHasDo = /\b(do|does|did)\b/.test(chL);
    const okHasBe = /\b(is|am|are|was|were)\b/.test(okL);
    const chHasBe = /\b(is|am|are|was|were)\b/.test(chL);
    const okHasDo = /\b(do|does|did)\b/.test(okL);
    if (chHasDo && okHasBe && !okHasDo) {
      const doW = chL.match(/\b(do|does|did)\b/)[1];
      const beW = okL.match(/\b(is|am|are|was|were)\b/)[1];
      return `Kapan pakai '${doW}' vs '${beW}'? Kata bantu '${doW}' WAJIB ada kata kerja aksi (seperti appear, occur, show) di belakangnya. Karena di kalimat ini tidak ada kata kerja aksi (hanya kata sifat/benda/pasif), maka wajib pakai to be '${beW}'!`;
    }
    if (chHasBe && okHasDo && !okHasBe) {
      const beW = chL.match(/\b(is|am|are|was|were)\b/)[1];
      const doW = okL.match(/\b(do|does|did)\b/)[1];
      return `Kapan pakai '${beW}' vs '${doW}'? Karena kalimat ini punya kata kerja aksi bentuk dasar (V1), kata bantu yang tepat adalah '${doW}', bukan to be '${beW}'!`;
    }

    // 4.6. has/have/had vs do/does/did
    if (/\b(has|have|had)\b/.test(chL) && okHasDo && !/\b(has|have|had)\b/.test(okL)) {
      return `'has/have/had' hanya berpasangan dengan V3 (bentuk ketiga), sedangkan untuk kata kerja dasar (V1) pasangannya adalah 'do/does/did'.`;
    }
    if (chHasDo && /\b(has|have|had)\b/.test(okL) && !okHasDo) {
      return `'do/does/did' hanya berpasangan dengan V1 polos, sedangkan karena di kalimat ini ada V3 (bentuk ketiga), kata bantunya wajib 'has/have/had'.`;
    }

    // 4.7. Relative pronouns: who / whom / whose / which / where
    const relMap = {
      who: "'who' untuk ORANG sebagai pelaku (diikuti kata kerja)",
      whom: "'whom' untuk ORANG sebagai objek (diikuti Subjek + Verb)",
      whose: "'whose' untuk KEPEMILIKAN (selalu diikuti Kata Benda)",
      which: "'which' untuk BENDA/HAL (juga wajib dipakai setelah preposisi in/of/to)",
      where: "'where' untuk TEMPAT (tanpa preposisi in/at di depannya)",
    };
    const chRel = chL.match(/\b(who|whom|whose|which|where)\b/);
    const okRel = okL.match(/\b(who|whom|whose|which|where)\b/);
    if (chRel && okRel && chRel[1] !== okRel[1]) {
      return `Beda pemakaiannya: ${relMap[chRel[1]]}, sedangkan ${relMap[okRel[1]]}.`;
    }

    // 5. Despite/In spite of vs Although/Even though
    if ((/\b(despite|in spite of)\b/.test(chL) && /\b(although|though|even though)\b/.test(okL)) ||
        (/\b(although|though|even though)\b/.test(chL) && /\b(despite|in spite of)\b/.test(okL))) {
      return `Ingat bedanya: 'Despite / In spite of' hanya diikuti KATA BENDA, sedangkan 'Although / Even though' wajib diikuti Subjek + Kata Kerja.`;
    }

    // 6. Because vs Because of
    if ((/\bbecause of\b/.test(chL) && /\bbecause\b/.test(okL) && !/\bbecause of\b/.test(okL)) ||
        (/\bbecause\b/.test(chL) && !/\bbecause of\b/.test(chL) && /\bbecause of\b/.test(okL))) {
      return `Ingat bedanya: 'Because of' diikuti KATA BENDA saja, sedangkan 'Because' diikuti kalimat lengkap (Subjek + Kata Kerja).`;
    }

    // 7. Present Continuous (is/are + V-ing) vs Present Perfect (has/have + V3)
    const chIsCont = /\b(is|am|are)\s+\w+ing\b/.test(chL);
    const okIsPresPerf = /\b(has|have)\s+(been\s+)?\w+/.test(okL);
    if (chIsCont && okIsPresPerf) {
      return `'is/are + V-ing' ('${ch}') hanya untuk kejadian yang sedang berlangsung sesaat sekarang. Karena kalimat ini menyatakan hal yang sudah berlangsung dari dulu sampai sekarang (biasanya ada penanda 'since / for / over the past / in recent years'), wajib pakai Present Perfect ('${ok}').`;
    }

    // 8. Past Perfect (had + V3) vs Simple Past / Present Perfect
    const okIsPastPerf = /\bhad\s+(been\s+)?\w+/.test(okL);
    const chIsPastPerf = /\bhad\s+(been\s+)?\w+/.test(chL);
    if (!chIsPastPerf && okIsPastPerf) {
      return `Kenapa harus pakai 'had + V3' ('${ok}')? Karena kejadian ini SUDAH SELESAI lebih dulu sebelum waktu/kejadian lampau lainnya (cek penanda 'by + tahun lampau / before / by the time / already').`;
    }

    // 9. Conditional / Pengandaian (will vs would vs would have)
    const chHasWill = /\bwill\b/.test(chL);
    const okHasWouldHave = /\bwould\s+have\b/.test(okL);
    const okHasWould = /\bwould\b/.test(okL) && !okHasWouldHave;
    if (chHasWill && okHasWouldHave) {
      return `'will' hanya untuk pengandaian nyata masa depan (If + V1). Karena klausa 'If'-nya memakai 'had + V3' (pengandaian masa lalu yang sudah lewat), pasangannya WAJIB 'would have + V3' ('${ok}').`;
    }
    if (chHasWill && okHasWould) {
      return `'will' dipakai kalau klausa 'If' pakai V1 (present). Karena di sini pengandaian tidak nyata (If + V2 / were), pasangannya wajib 'would + V1' ('${ok}').`;
    }
    if (/\bwould\b/.test(chL) && !/\bwould\s+have\b/.test(chL) && okHasWouldHave) {
      return `'would + V1' untuk pengandaian sekarang (Tipe 2). Karena klausa 'If'-nya memakai 'had + V3' (masa lalu / Tipe 3), pasangannya WAJIB 'would have + V3' ('${ok}').`;
    }

    // 10. Gerund (V-ing) vs Infinitive (to + V1)
    const chIsToV = /^to\s+[a-z]+/.test(chL);
    const okIsIng = /^[a-z]+ing\b/.test(okL);
    const chIsIng = /^[a-z]+ing\b/.test(chL);
    const okIsToV = /^to\s+[a-z]+/.test(okL);
    if (chIsToV && okIsIng) {
      return `Kata sebelum titik-titik (preposisi atau kata kerja khusus seperti avoid/postpone/consider/look forward to) WAJIB diikuti bentuk V-ing ('${ok}'), bukan 'to + V1' ('${ch}').`;
    }
    if (chIsIng && okIsToV) {
      return `Kata kerja di depan titik-titik (seperti decide/aim/agree/require/allow) pasangannya WAJIB 'to + V1' ('${ok}'), bukan V-ing ('${ch}').`;
    }

    // No generic "you picked X instead of Y" filler — only return when we have a genuinely useful grammar reason!
    return "";
  }

  function buildAnimatedExplanationHtml(q, chosen, letters) {
    const ok = chosen === q.answer;
    const les = findLesson(q.section, q.skill);
    const whyWrong = !ok ? diagnoseWrongChoice(q, chosen, letters) : "";

    // Visual Comparison strip when user picked a different option
    const compareHtml = !ok
      ? `
        <div class="exp-compare">
          <div class="exp-cmp-pill is-yours">❌ Pilihanmu: (${letters[chosen]}) ${escapeHtml(q.options[chosen])}</div>
          <div class="exp-cmp-pill is-key">✅ Kunci Benar: (${letters[q.answer]}) ${escapeHtml(q.options[q.answer])}</div>
        </div>
        ${whyWrong ? `<div class="exp-why-wrong"><strong>🔍 Kenapa pilihanmu (${letters[chosen]}) salah?</strong> ${highlightExplanationText(whyWrong)}</div>` : ""}
      `
      : "";

    // Split structured step-by-step reasoning if markers exist, otherwise sentence-split
    const rawExp = q.explanation || "";
    let stepParts = [];
    if (rawExp.includes("🎯") || rawExp.includes("📐")) {
      stepParts = rawExp
        .split(/(?=🎯|📐|✅)/g)
        .map((s) => s.trim())
        .filter(Boolean);
    } else {
      const sents = rawExp.split(/(?<=[.!])\s+/).filter(Boolean);
      stepParts = sents.length > 1 ? sents.slice(0, 3) : [rawExp];
    }

    const stepsHtml = `<div class="exp-steps">${stepParts
      .map((s) => `<div class="exp-step">${highlightExplanationText(s)}</div>`)
      .join("")}</div>`;

    // Quick Tip & Similar Everyday Example from matched Lesson (guarantees beginner clarity on ALL 3,096 questions!)
    const extraGuideHtml = les
      ? `
        <div class="exp-step" style="background:var(--amber-soft); border-color:rgba(217,119,6,0.28);">
          <strong>⚡ Trik Cepat:</strong> ${escapeHtml(les.tip)}
        </div>
        <div class="exp-step" style="background:var(--emerald-soft); border-color:rgba(5,150,105,0.25);">
          <strong>🎯 Contoh Serupa:</strong> ${escapeHtml(les.right)}
        </div>
      `
      : "";

    // Visual Diagram (expandable)
    const nodes = getSkillDiagram(q);
    const diagHtml = `<div class="exp-diagram hidden" id="expDiagramBox">${nodes
      .map(
        ([label, tone], idx) =>
          `<span class="diag-node ${tone}">${escapeHtml(label)}</span>${
            idx < nodes.length - 1 ? `<span class="diag-arrow">→</span>` : ""
          }`
      )
      .join("")}</div>`;

    return `
      <strong>${ok ? "✅ Tepat Sekali!" : "❌ Belum Tepat — Yuk Bedah Pelan-Pelan:"}</strong>
      ${compareHtml}
      ${stepsHtml}
      ${extraGuideHtml}
      ${diagHtml}
      <div class="exp-actions-row">
        <button class="btn btn-outline btn-sm" id="toggleDiagBtn">🔍 Diagram Rumus</button>
        <button class="btn btn-coral btn-sm" id="practiceSimilarBtn">🔁 Latih 1 Soal Serupa</button>
        ${les ? `<button class="btn btn-primary btn-sm open-lesson-btn" data-lid="${les.id}">📘 Materi Lengkap</button>` : ""}
      </div>
    `;
  }

  function renderCurrentQuestion() {
    if (!session) return;
    audioEngine.stop();

    const qCard = document.getElementById("questionCard");
    if (qCard && !REDUCED_MOTION && session.navDir) {
      qCard.classList.remove("q-slide-next", "q-slide-prev");
      void qCard.offsetWidth;
      qCard.classList.add(session.navDir === "prev" ? "q-slide-prev" : "q-slide-next");
      session.navDir = null;
    }

    const q = session.questions[session.index];
    const total = session.questions.length;
    const chosen = session.answers[session.index];
    const isAnswered = chosen !== undefined;
    const showResult = isAnswered && session.feedbackMode === "instant";

    document.getElementById("runnerProgressPill").textContent = `Soal ${session.index + 1} / ${total}`;
    const hf = document.getElementById("runnerHairlineFill");
    if (hf) hf.style.width = `${Math.round(((session.index + 1) / total) * 100)}%`;
    document.getElementById("qPartBadge").textContent = q.part;
    document.getElementById("qSkillBadge").textContent = q.skill;
    const diffMap = { easy: "Easy", medium: "Medium", hard: "Hard" };
    document.getElementById("qDiffBadge").textContent = diffMap[q.difficulty] || q.difficulty;

    // Flag & Bookmark buttons
    const flagBtn = document.getElementById("flagBtn");
    flagBtn.textContent = session.flags.has(session.index) ? "🚩 Ditandai" : "🚩 Ragu";
    flagBtn.classList.toggle("btn-primary", session.flags.has(session.index));
    flagBtn.classList.toggle("btn-outline", !session.flags.has(session.index));

    const bmBtn = document.getElementById("bookmarkBtn");
    const isBm = state.bookmarks.includes(q.id);
    bmBtn.textContent = isBm ? "★ Tersimpan" : "☆ Bookmark";
    bmBtn.classList.toggle("btn-primary", isBm);
    bmBtn.classList.toggle("btn-outline", !isBm);

    // Personal Study Note
    const existingNote = (state.notes && state.notes[q.id]) || "";
    const noteToggleBtn = document.getElementById("noteToggleBtn");
    const noteBox = document.getElementById("noteBox");
    const noteTextarea = document.getElementById("noteTextarea");
    const noteStatus = document.getElementById("noteSavedStatus");
    if (noteToggleBtn && noteBox && noteTextarea) {
      noteToggleBtn.textContent = existingNote ? "📝 Catatan ✓" : "📝 Catatan";
      noteToggleBtn.classList.toggle("btn-primary", !!existingNote);
      noteToggleBtn.classList.toggle("btn-outline", !existingNote);
      noteTextarea.value = existingNote;
      noteBox.classList.toggle("hidden", !existingNote);
      if (noteStatus) noteStatus.textContent = "";
    }

    // Reading Split Pane + Mobile Reading Tab Switcher
    const layout = document.getElementById("runnerLayout");
    const passagePane = document.getElementById("passagePane");
    const navPanel = document.getElementById("navPanel");
    const mobReadTabs = document.getElementById("mobileReadingTabs");
    if (q.section === "reading" && q.passageId && PASSAGES[q.passageId]) {
      const pas = PASSAGES[q.passageId];
      layout.classList.add("reading-split");
      if (!layout.classList.contains("mob-show-passage") && !layout.classList.contains("mob-show-question")) {
        layout.classList.add("mob-show-question");
      }
      if (mobReadTabs) mobReadTabs.classList.add("is-reading");
      passagePane.classList.remove("hidden");
      navPanel.classList.add("hidden");
      document.getElementById("passageTopic").textContent = pas.topic;
      document.getElementById("passageTitle").textContent = pas.title;
      document.getElementById("passageBody").innerHTML = pas.paragraphs
        .map((p, idx) => `<p class="passage-para"><span class="para-num">${idx + 1}</span>${escapeHtml(p)}</p>`)
        .join("");
    } else {
      layout.classList.remove("reading-split", "mob-show-passage", "mob-show-question");
      if (mobReadTabs) mobReadTabs.classList.remove("is-reading");
      passagePane.classList.add("hidden");
      navPanel.classList.remove("hidden");
    }

    // Listening Audio Panel
    const audioPanel = document.getElementById("audioPanel");
    const transcriptBox = document.getElementById("transcriptBox");
    const toggleTransBtn = document.getElementById("toggleTranscriptBtn");
    if (q.section === "listening" && q.audio) {
      audioPanel.classList.remove("hidden");
      audioEngine.preload(q.audioFile || null);
      transcriptBox.classList.add("hidden");
      transcriptBox.innerHTML = q.audio
        .map((line) => `<div class="transcript-line"><strong>${escapeHtml(line.speaker)}:</strong> ${escapeHtml(line.text)}</div>`)
        .join("");
      toggleTransBtn.textContent = "📄 Lihat Transkrip";
      // Hide transcript button in strict Exam Simulation unless answered
      toggleTransBtn.classList.toggle("hidden", session.feedbackMode === "end");
    } else {
      audioPanel.classList.add("hidden");
    }

    // Question Text (with Live Inline Repair Badge on Written Expression!)
    const qTextEl = document.getElementById("qText");
    if (q.section === "written") {
      qTextEl.innerHTML = renderWrittenText(q.question, showResult ? q.answer : null, showResult ? q.correction : "");
    } else {
      qTextEl.textContent = q.question;
    }

    // Options
    const letters = ["A", "B", "C", "D"];
    const optsHtml = q.options
      .map((opt, idx) => {
        let cls = "opt-btn";
        if (showResult) {
          if (idx === q.answer) cls += " correct";
          else if (idx === chosen && chosen !== q.answer) cls += " wrong";
        } else if (chosen === idx) {
          cls += " selected";
        }
        return `
          <button class="${cls}" data-opt="${idx}" ${showResult ? "disabled" : ""}>
            <span class="opt-key">${letters[idx]}</span>
            <span>${escapeHtml(opt)}</span>
          </button>
        `;
      })
      .join("");
    const optsEl = document.getElementById("optionsList");
    optsEl.innerHTML = optsHtml;
    optsEl.querySelectorAll(".opt-btn").forEach((btn) => {
      btn.addEventListener("click", () => selectOption(parseInt(btn.dataset.opt, 10)));
    });

    // Animated Interactive Explanation Box + Visual Diagram + 1-Click Materi
    const expBox = document.getElementById("explanationBox");
    if (showResult) {
      const ok = chosen === q.answer;
      expBox.className = `explanation-box ${ok ? "correct-exp" : "wrong-exp"}`;
      expBox.innerHTML = buildAnimatedExplanationHtml(q, chosen, letters);
      const lbtn = expBox.querySelector(".open-lesson-btn");
      if (lbtn) lbtn.addEventListener("click", () => openLessonModal(lbtn.dataset.lid));
      const dbtn = expBox.querySelector("#toggleDiagBtn");
      const dbox = expBox.querySelector("#expDiagramBox");
      if (dbtn && dbox) {
        dbtn.addEventListener("click", () => {
          const hidden = dbox.classList.toggle("hidden");
          dbtn.textContent = hidden ? "🔍 Diagram Rumus" : "🔼 Sembunyikan Diagram";
        });
      }
      const simBtn = expBox.querySelector("#practiceSimilarBtn");
      if (simBtn) {
        simBtn.addEventListener("click", () => {
          const usedIds = new Set(session.questions.map((x) => x.id));
          const candidates = (BANK[q.section] || []).filter((x) => x.skill === q.skill && !usedIds.has(x.id));
          const nextSimilar = sampleDiverse(candidates, 1)[0];
          if (!nextSimilar) {
            showToast("Semua soal serupa sudah ada di sesi ini!", "coral");
            return;
          }
          // Shift existing answers & flags after current index cleanly
          const insertPos = session.index + 1;
          session.questions.splice(insertPos, 0, nextSimilar);
          const newAns = {};
          for (const [k, v] of Object.entries(session.answers)) {
            const ki = parseInt(k, 10);
            newAns[ki >= insertPos ? ki + 1 : ki] = v;
          }
          session.answers = newAns;
          const newFlags = new Set();
          session.flags.forEach((fi) => newFlags.add(fi >= insertPos ? fi + 1 : fi));
          session.flags = newFlags;
          session.navDir = "next";
          session.index = insertPos;
          showToast(`🔁 Soal serupa (${q.skill}) ditambahkan!`);
          renderCurrentQuestion();
        });
      }
    } else {
      expBox.className = "explanation-box hidden";
      expBox.innerHTML = "";
    }

    // Prev / Next buttons
    document.getElementById("prevQBtn").disabled = session.index === 0;
    const nextBtn = document.getElementById("nextQBtn");
    if (session.index === total - 1) {
      nextBtn.textContent = "Selesai & Nilai ✓";
    } else {
      nextBtn.textContent = "Berikutnya →";
    }

    renderNavigator();
  }

  function selectOption(optIdx) {
    if (!session || session.finished) return;
    if (session.feedbackMode === "instant" && session.answers[session.index] !== undefined) return;

    session.answers[session.index] = optIdx;
    const q = session.questions[session.index];

    // Record immediately in instant mode
    if (session.feedbackMode === "instant") {
      const ok = optIdx === q.answer;
      recordAnswer(q, ok);
      if (ok) sfx.correct();
      else sfx.wrong();
      session.combo = ok ? (session.combo || 0) + 1 : 0;
      session.bestCombo = Math.max(session.bestCombo || 0, session.combo);
      const comboPill = document.getElementById("comboPill");
      if (comboPill) {
        if (session.combo >= 2) {
          comboPill.textContent = `🔥 Combo x${session.combo}`;
          comboPill.classList.remove("hidden");
          if (session.combo === 5 || session.combo === 10) sfx.celebrate();
        } else {
          comboPill.classList.add("hidden");
        }
      }
    }
    renderCurrentQuestion();
  }

  function recordAnswer(q, isCorrect) {
    const prev = state.history[q.id] || { attempts: 0, correct: false };
    state.history[q.id] = {
      attempts: prev.attempts + 1,
      correct: isCorrect,
      lastAt: Date.now(),
    };
    if (!state.dailyLog) state.dailyLog = {};
    const tk = todayKey();
    const prevToday = state.dailyLog[tk] || 0;
    state.dailyLog[tk] = prevToday + 1;
    const goalTarget = (state.goals && state.goals.dailyTarget) || 30;
    if (prevToday < goalTarget && state.dailyLog[tk] >= goalTarget) {
      showToast(`🎉 Target Harian ${goalTarget} soal tercapai!`);
      launchConfetti();
    }
    if (isCorrect) {
      state.mistakes = state.mistakes.filter((id) => id !== q.id);
    } else if (!state.mistakes.includes(q.id)) {
      state.mistakes.unshift(q.id);
    }
    saveState();
  }

  function renderNavigator() {
    if (!session) return;
    const total = session.questions.length;
    const answeredCnt = Object.keys(session.answers).length;
    document.getElementById("navAnsweredSummary").textContent = `${answeredCnt}/${total}`;

    const mapHtml = session.questions
      .map((q, idx) => {
        const ans = session.answers[idx];
        let cls = "qnum-btn";
        if (idx === session.index) cls += " current";
        if (ans !== undefined) {
          if (session.feedbackMode === "instant") {
            cls += ans === q.answer ? " ok" : " bad";
          } else {
            cls += " answered";
          }
        }
        if (session.flags.has(idx)) cls += " flagged";
        return `<button class="${cls}" data-qidx="${idx}">${idx + 1}</button>`;
      })
      .join("");

    const navGrid = document.getElementById("navGrid");
    navGrid.innerHTML = mapHtml;
    const mobGrid = document.getElementById("mobileNavGrid");
    if (mobGrid) mobGrid.innerHTML = mapHtml;

    const bindJump = (root, closeSheet) => {
      if (!root) return;
      root.querySelectorAll(".qnum-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const targetIdx = parseInt(btn.dataset.qidx, 10);
          session.navDir = targetIdx < session.index ? "prev" : "next";
          session.index = targetIdx;
          if (closeSheet) {
            const sh = document.getElementById("mobileNavSheet");
            if (sh) sh.classList.add("hidden");
          }
          renderCurrentQuestion();
        });
      });
    };
    bindJump(navGrid, false);
    bindJump(mobGrid, true);
  }

  // --------------------------------------------------------------------------
  // 9. Finish Session & Summary Report
  // --------------------------------------------------------------------------
  function finishSession() {
    if (!session) return;
    clearInterval(timerInterval);
    audioEngine.stop();
    session.finished = true;

    // Record answers for "end" feedback mode
    if (session.feedbackMode === "end") {
      session.questions.forEach((q, idx) => {
        const chosen = session.answers[idx];
        if (chosen !== undefined) {
          recordAnswer(q, chosen === q.answer);
        }
      });
    }

    const total = session.questions.length;
    let correct = 0;
    let wrong = 0;
    let skipped = 0;
    const secBuckets = {
      s1: { ok: 0, tot: 0 },
      s2: { ok: 0, tot: 0 },
      s3: { ok: 0, tot: 0 },
    };

    session.questions.forEach((q, idx) => {
      const chosen = session.answers[idx];
      const isOk = chosen === q.answer;
      if (chosen === undefined) skipped += 1;
      else if (isOk) correct += 1;
      else wrong += 1;

      if (q.section === "listening") {
        secBuckets.s1.tot += 1;
        if (isOk) secBuckets.s1.ok += 1;
      } else if (q.section === "structure" || q.section === "written") {
        secBuckets.s2.tot += 1;
        if (isOk) secBuckets.s2.ok += 1;
      } else if (q.section === "reading") {
        secBuckets.s3.tot += 1;
        if (isOk) secBuckets.s3.ok += 1;
      }
    });

    const isExam = session.mode === "Full EPT" || session.mode === "Mini EPT";
    const pct = Math.round((correct / total) * 100);

    if (isExam) {
      const s1 = scaleSection(secBuckets.s1.ok, secBuckets.s1.tot, 68);
      const s2 = scaleSection(secBuckets.s2.ok, secBuckets.s2.tot, 68);
      const s3 = scaleSection(secBuckets.s3.ok, secBuckets.s3.tot, 67);
      const eptTotal = computeTotalEPT(s1, s2, s3);

      state.exams.unshift({
        date: new Date().toLocaleString("id-ID", { dateStyle: "medium", timeStyle: "short" }),
        mode: session.mode,
        s1, s2, s3,
        total: eptTotal,
        raw: {
          s1: `${secBuckets.s1.ok}/${secBuckets.s1.tot}`,
          s2: `${secBuckets.s2.ok}/${secBuckets.s2.tot}`,
          s3: `${secBuckets.s3.ok}/${secBuckets.s3.tot}`,
        },
      });
      saveState();

      document.getElementById("summarySubtitle").textContent = `Hasil ${session.mode} Simulation (Skala Resmi 310–677)`;
      document.getElementById("summaryBigScore").textContent = eptTotal;
      document.getElementById("summaryMessage").textContent = scoreBandLabel(eptTotal);
      document.getElementById("summaryStatsGrid").innerHTML = `
        <div class="stat-card"><span class="stat-label">Section 1: Listening</span><span class="stat-value" style="color:var(--sky);">${s1}</span><span class="stat-sub">${secBuckets.s1.ok}/${secBuckets.s1.tot} benar</span></div>
        <div class="stat-card"><span class="stat-label">Section 2: Structure & WE</span><span class="stat-value" style="color:var(--primary);">${s2}</span><span class="stat-sub">${secBuckets.s2.ok}/${secBuckets.s2.tot} benar</span></div>
        <div class="stat-card"><span class="stat-label">Section 3: Reading</span><span class="stat-value" style="color:var(--emerald);">${s3}</span><span class="stat-sub">${secBuckets.s3.ok}/${secBuckets.s3.tot} benar</span></div>
        <div class="stat-card"><span class="stat-label">Akurasi Total</span><span class="stat-value">${pct}%</span><span class="stat-sub">${correct} benar • ${wrong} salah • ${skipped} kosong</span></div>
      `;
    } else {
      const elapsedSec = Math.max(1, Math.round((Date.now() - (session.startedAt || Date.now())) / 1000));
      const avgSec = (elapsedSec / Math.max(1, total - skipped)).toFixed(1);
      const comboInfo = session.bestCombo >= 2 ? ` • Best Combo: x${session.bestCombo}` : "";
      document.getElementById("summarySubtitle").textContent = `Hasil ${session.title}`;
      document.getElementById("summaryBigScore").textContent = `${pct}%`;
      document.getElementById("summaryMessage").textContent =
        (pct >= 80
          ? "Mantap! Penguasaan materimu sangat kuat—lanjutkan ke level Hard atau Simulasi Ujian!"
          : pct >= 60
          ? "Bagus! Review soal yang salah di bawah agar pemahamanmu makin tajam."
          : "Terus semangat! Semua soal salah sudah tersimpan di Bank Kesalahan untuk diulang.") + comboInfo;
      document.getElementById("summaryStatsGrid").innerHTML = `
        <div class="stat-card"><span class="stat-label">Jawaban Benar</span><span class="stat-value" style="color:var(--emerald);">${correct}</span><span class="stat-sub">dari ${total} soal</span></div>
        <div class="stat-card"><span class="stat-label">Jawaban Salah</span><span class="stat-value" style="color:var(--rose);">${wrong}</span><span class="stat-sub">Tersimpan di Bank Salah</span></div>
        <div class="stat-card"><span class="stat-label">Kecepatan Rata-rata</span><span class="stat-value" style="color:var(--amber);">${avgSec}s</span><span class="stat-sub">per soal (Target EPT: ≤35s)</span></div>
        <div class="stat-card"><span class="stat-label">Akurasi Sesi</span><span class="stat-value" style="color:var(--primary);">${pct}%</span><span class="stat-sub">${session.title}</span></div>
      `;
    }

    renderSummaryReview(false);
    showView("summary");
    const targetScore = (state.goals && state.goals.targetScore) || 550;
    if ((isExam && state.exams[0] && state.exams[0].total >= targetScore) || (!isExam && pct >= 80)) {
      launchConfetti();
      sfx.celebrate();
    }
  }

  function renderSummaryReview(onlyWrong) {
    if (!session) return;
    const letters = ["A", "B", "C", "D"];
    const items = session.questions
      .map((q, idx) => ({ q, idx, chosen: session.answers[idx] }))
      .filter((x) => !onlyWrong || x.chosen !== x.q.answer);

    const box = document.getElementById("summaryReviewList");
    if (!items.length) {
      box.innerHTML = `<p style="color:var(--emerald); font-weight:600; padding:12px 0;">🎉 Sempurna! Tidak ada jawaban salah pada sesi ini.</p>`;
      return;
    }

    box.innerHTML = items
      .map(({ q, idx, chosen }) => {
        const isOk = chosen === q.answer;
        const qDisplay = q.section === "written" ? renderWrittenText(q.question, q.answer) : escapeHtml(q.question);
        return `
          <div class="guide-card" style="border-left:4px solid ${isOk ? "var(--emerald)" : "var(--rose)"};">
            <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px; margin-bottom:8px;">
              <div>
                <span class="pill ${isOk ? "pill-emerald" : "pill-rose"}">#${idx + 1} ${isOk ? "Benar" : chosen === undefined ? "Kosong" : "Salah"}</span>
                <span class="pill pill-violet">${escapeHtml(q.skill)}</span>
              </div>
              <span style="font-size:12px; color:var(--text-muted);">${q.id}</span>
            </div>
            <div style="font-weight:600; margin-bottom:8px; line-height:1.7;">${qDisplay}</div>
            <div style="font-size:13.5px; margin-bottom:6px;">
              ${chosen !== undefined && !isOk ? `<div style="color:var(--rose);">Jawabanmu: (${letters[chosen]}) ${escapeHtml(q.options[chosen])}</div>` : ""}
              <div style="color:var(--emerald); font-weight:600;">Kunci Jawaban: (${letters[q.answer]}) ${escapeHtml(q.options[q.answer])}</div>
            </div>
            <div style="font-size:13px; color:var(--text-muted); background:var(--surface-2); padding:9px 12px; border-radius:8px; display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
              <span>💡 ${escapeHtml(q.explanation)}</span>
              ${(() => { const l = findLesson(q.section, q.skill); return l ? `<button class="btn btn-outline btn-sm open-lesson-btn" data-lid="${l.id}">📘 Materi</button>` : ""; })()}
            </div>
          </div>
        `;
      })
      .join("");
    box.querySelectorAll(".open-lesson-btn").forEach((b) => {
      b.addEventListener("click", () => openLessonModal(b.dataset.lid));
    });
  }

  // --------------------------------------------------------------------------
  // 10. Anti-Repetition Diverse Sampler & Exam Builder (Full 140Q / Mini 35Q)
  // --------------------------------------------------------------------------
  function sampleDiverse(pool, count, { preferUnseen = true } = {}) {
    if (!pool || !pool.length) return [];
    const ordered = preferUnseen
      ? [...shuffle(pool.filter((q) => !state.history[q.id])), ...shuffle(pool.filter((q) => state.history[q.id]))]
      : shuffle(pool);

    const picked = [];
    const pickedIds = new Set();
    const usedFamilies = new Set();
    const skillCounts = {};

    // Pass 1: Strictly at most ONE question per structural family (zero repetitive templates!)
    for (const q of ordered) {
      if (picked.length >= count) break;
      const fam = q.family || q.id;
      if (pickedIds.has(q.id) || usedFamilies.has(fam)) continue;
      // Soft skill balancing when pool has many skills
      const sk = q.skill || "other";
      if ((skillCounts[sk] || 0) >= Math.max(4, Math.ceil(count / 4)) && ordered.length > count * 2) continue;
      picked.push(q);
      pickedIds.add(q.id);
      usedFamilies.add(fam);
      skillCounts[sk] = (skillCounts[sk] || 0) + 1;
    }

    // Pass 2: If still under count (e.g. user filtered 1 specific skill), allow more of that skill but still unique family
    if (picked.length < count) {
      for (const q of ordered) {
        if (picked.length >= count) break;
        const fam = q.family || q.id;
        if (pickedIds.has(q.id) || usedFamilies.has(fam)) continue;
        picked.push(q);
        pickedIds.add(q.id);
        usedFamilies.add(fam);
      }
    }

    // Pass 3: Final fill only if requested count exceeds total unique families in filtered pool
    if (picked.length < count) {
      for (const q of ordered) {
        if (picked.length >= count) break;
        if (pickedIds.has(q.id)) continue;
        picked.push(q);
        pickedIds.add(q.id);
      }
    }
    return picked;
  }

  function buildExamQuestions(s1Count, structCount, writtenCount, readCount) {
    // Listening: mix diverse Part A (max 1 per family) + grouped Part B/C
    const lisPartA = BANK.listening.filter((q) => !q.groupId);
    const lisGroups = groupBy(BANK.listening.filter((q) => q.groupId), "groupId");
    const chosenLis = [];
    const targetA = Math.round(s1Count * 0.6);
    chosenLis.push(...sampleDiverse(lisPartA, targetA));
    for (const g of shuffle(Object.values(lisGroups))) {
      if (chosenLis.length >= s1Count) break;
      chosenLis.push(...g.slice(0, s1Count - chosenLis.length));
    }

    // Structure & Written Expression: strictly diverse families!
    const chosenStruct = sampleDiverse(BANK.structure, structCount);
    const chosenWritten = sampleDiverse(BANK.written, writtenCount);

    // Reading: keep passages grouped, prioritizing rich curated passages + unseen passages
    const readGroups = groupBy(BANK.reading, "passageId");
    const allPassages = Object.entries(readGroups);
    const curatedP = shuffle(allPassages.filter(([pid]) => pid.startsWith("ITP-") || parseInt(pid.replace("PAS-", ""), 10) <= 8));
    const otherP = shuffle(allPassages.filter(([pid]) => !pid.startsWith("ITP-") && parseInt(pid.replace("PAS-", ""), 10) > 8));
    const chosenRead = [];
    for (const [, g] of [...curatedP, ...otherP]) {
      if (chosenRead.length >= readCount) break;
      chosenRead.push(...g.slice(0, readCount - chosenRead.length));
    }

    return [...chosenLis, ...chosenStruct, ...chosenWritten, ...chosenRead];
  }

  // --------------------------------------------------------------------------
  // 11. Mistakes, Bookmarks & Personal Notes View
  // --------------------------------------------------------------------------
  let mistakeTab = "mistakes";

  function renderMistakesView() {
    const noteIds = Object.keys(state.notes || {}).filter((id) => (state.notes[id] || "").trim().length > 0);
    document.getElementById("tabMistakesCnt").textContent = state.mistakes.length;
    document.getElementById("tabBookmarksCnt").textContent = state.bookmarks.length;
    document.getElementById("tabNotesCnt").textContent = noteIds.length;
    document.getElementById("drillAllMistakesBtn").disabled = state.mistakes.length === 0;
    document.getElementById("drillAllBookmarksBtn").disabled = state.bookmarks.length === 0;

    document.getElementById("tabMistakesBtn").className = `btn btn-sm ${mistakeTab === "mistakes" ? "btn-primary" : "btn-outline"}`;
    document.getElementById("tabBookmarksBtn").className = `btn btn-sm ${mistakeTab === "bookmarks" ? "btn-primary" : "btn-outline"}`;
    document.getElementById("tabNotesBtn").className = `btn btn-sm ${mistakeTab === "notes" ? "btn-primary" : "btn-outline"}`;

    const query = (document.getElementById("mistakeSearch").value || "").trim().toLowerCase();
    const idList = mistakeTab === "mistakes" ? state.mistakes : mistakeTab === "bookmarks" ? state.bookmarks : noteIds;
    const qs = idList
      .map((id) => Q_BY_ID[id])
      .filter(Boolean)
      .filter((q) => {
        if (!query) return true;
        const noteTxt = ((state.notes && state.notes[q.id]) || "").toLowerCase();
        return (
          q.question.toLowerCase().includes(query) ||
          q.skill.toLowerCase().includes(query) ||
          q.explanation.toLowerCase().includes(query) ||
          noteTxt.includes(query)
        );
      });

    const container = document.getElementById("mistakeListContainer");
    if (!qs.length) {
      const emptyMsg =
        mistakeTab === "mistakes"
          ? "Belum ada catatan kesalahan! Semua soal yang dijawab salah akan muncul otomatis di sini."
          : mistakeTab === "bookmarks"
          ? "Belum ada soal yang di-bookmark. Klik tombol ☆ Bookmark saat berlatih untuk menyimpan soal penting."
          : "Belum ada catatan pribadi. Klik tombol 📝 Catatan saat mengerjakan soal untuk menyimpan trik pribadimu!";
      container.innerHTML = `<div class="card"><p class="page-desc" style="text-align:center; padding:18px;">${emptyMsg}</p></div>`;
      return;
    }

    const letters = ["A", "B", "C", "D"];
    container.innerHTML = qs
      .slice(0, 80)
      .map((q) => {
        const qDisplay = q.section === "written" ? renderWrittenText(q.question, q.answer) : escapeHtml(q.question);
        const noteTxt = (state.notes && state.notes[q.id]) || "";
        return `
          <div class="guide-card">
            <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
              <div>
                <span class="pill pill-sky">${escapeHtml(q.part)}</span>
                <span class="pill pill-violet">${escapeHtml(q.skill)}</span>
              </div>
              <button class="btn btn-ghost btn-sm remove-item-btn" data-id="${q.id}">✕ Hapus</button>
            </div>
            <div style="font-weight:600; margin-bottom:8px; line-height:1.7;">${qDisplay}</div>
            <div style="color:var(--emerald); font-weight:600; font-size:13.5px; margin-bottom:6px;">
              ✓ Kunci: (${letters[q.answer]}) ${escapeHtml(q.options[q.answer])}
            </div>
            ${noteTxt ? `<div style="font-size:13px; background:var(--amber-soft); border-left:3px solid var(--amber); padding:8px 11px; border-radius:6px; margin-bottom:6px;"><strong>📝 Catatanmu:</strong> ${escapeHtml(noteTxt)}</div>` : ""}
            <div style="font-size:13px; color:var(--text-muted); background:var(--surface-2); padding:9px 12px; border-radius:8px; display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
              <span>💡 ${escapeHtml(q.explanation)}</span>
              ${(() => { const l = findLesson(q.section, q.skill); return l ? `<button class="btn btn-outline btn-sm open-lesson-btn" data-lid="${l.id}">📘 Materi</button>` : ""; })()}
            </div>
          </div>
        `;
      })
      .join("");

    container.querySelectorAll(".open-lesson-btn").forEach((b) => {
      b.addEventListener("click", () => openLessonModal(b.dataset.lid));
    });

    container.querySelectorAll(".remove-item-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.id;
        if (mistakeTab === "mistakes") {
          state.mistakes = state.mistakes.filter((x) => x !== id);
        } else if (mistakeTab === "bookmarks") {
          state.bookmarks = state.bookmarks.filter((x) => x !== id);
        } else if (state.notes) {
          delete state.notes[id];
        }
        saveState();
        renderMistakesView();
      });
    });
  }

  // --------------------------------------------------------------------------
  // 11B. 3D Flashcards (Spaced Repetition Engine)
  // --------------------------------------------------------------------------
  let fcDeck = [...FLASHCARDS];
  let fcIndex = 0;

  function rebuildFlashcardDeck() {
    const cat = document.getElementById("fcCategorySelect").value;
    const mastery = state.flashcards || {};
    if (cat === "all") fcDeck = [...FLASHCARDS];
    else if (cat === "unmastered") fcDeck = FLASHCARDS.filter((c) => mastery[c.id] !== "mastered");
    else fcDeck = FLASHCARDS.filter((c) => c.category === cat);
    fcIndex = 0;
    renderFlashcard();
  }

  function renderFlashcard() {
    const mastery = state.flashcards || {};
    const masteredTotal = FLASHCARDS.filter((c) => mastery[c.id] === "mastered").length;
    const pct = FLASHCARDS.length ? Math.round((masteredTotal / FLASHCARDS.length) * 100) : 0;
    document.getElementById("fcMasteredPill").textContent = `✅ Hafal: ${masteredTotal} / ${FLASHCARDS.length}`;
    document.getElementById("fcMasteryPct").textContent = `${pct}% dikuasai`;
    document.getElementById("fcProgressBar").style.width = `${pct}%`;

    const cardEl = document.getElementById("fcCard");
    cardEl.classList.remove("flipped");

    if (!fcDeck.length) {
      document.getElementById("fcProgressLabel").textContent = "Semua kartu sudah hafal! 🎉";
      document.getElementById("fcCatBadge").textContent = "Selesai";
      document.getElementById("fcTerm").textContent = "Luar Biasa!";
      document.getElementById("fcSynBadge").textContent = "100% Dikuasai";
      document.getElementById("fcIndo").textContent = "Pilih kategori lain atau klik Acak Kartu untuk review ulang.";
      document.getElementById("fcExample").textContent = "";
      return;
    }

    if (fcIndex >= fcDeck.length) fcIndex = 0;
    const c = fcDeck[fcIndex];
    const st = mastery[c.id];
    const stTag = st === "mastered" ? " • ✅ Hafal" : st === "again" ? " • 🔁 Review" : "";
    document.getElementById("fcProgressLabel").textContent = `Kartu ${fcIndex + 1} / ${fcDeck.length}${stTag}`;
    document.getElementById("fcCatBadge").textContent = c.category;
    document.getElementById("fcTerm").textContent = c.term;
    document.getElementById("fcSynBadge").textContent = `Sinonim: ${c.synonym}`;
    document.getElementById("fcIndo").textContent = c.indo;
    document.getElementById("fcExample").textContent = `"${c.example}"`;
  }

  function rateFlashcard(rating) {
    if (!fcDeck.length) return;
    const c = fcDeck[fcIndex];
    if (!state.flashcards) state.flashcards = {};
    state.flashcards[c.id] = rating;
    saveState();

    if (rating === "again") {
      // Spaced repetition: re-insert card 3 positions ahead so user practices it again soon!
      fcDeck.splice(fcIndex, 1);
      const insertAt = Math.min(fcDeck.length, fcIndex + 3);
      fcDeck.splice(insertAt, 0, c);
      showToast("🔁 Kartu dijadwalkan ulang 3 giliran lagi", "coral");
    } else {
      if (rating === "mastered") showToast("✅ Kartu ditandai Hafal!");
      fcIndex = (fcIndex + 1) % fcDeck.length;
    }
    renderFlashcard();
  }

  // --------------------------------------------------------------------------
  // 11C. Complete Materi Renderer & Instant Lesson Modal
  // --------------------------------------------------------------------------
  function renderSingleInlineDiff(wStr, rStr) {
    const cleanW = String(wStr || "").replace(/\[([^\]]+)\]/g, "$1").trim();
    const cleanR = String(rStr || "").trim();
    const wToks = cleanW.split(/\s+/).filter(Boolean);
    const rToks = cleanR.split(/\s+/).filter(Boolean);
    let pre = 0;
    while (pre < wToks.length && pre < rToks.length && wToks[pre] === rToks[pre]) pre++;
    let suf = 0;
    while (
      suf < wToks.length - pre &&
      suf < rToks.length - pre &&
      wToks[wToks.length - 1 - suf] === rToks[rToks.length - 1 - suf]
    ) {
      suf++;
    }
    const prefix = wToks.slice(0, pre).join(" ");
    const delPart = wToks.slice(pre, wToks.length - suf).join(" ");
    const insPart = rToks.slice(pre, rToks.length - suf).join(" ");
    const suffix = suf > 0 ? wToks.slice(wToks.length - suf).join(" ") : "";

    let mid = "";
    if (delPart && insPart) {
      mid = `<span class="diff-pair"><del class="diff-del">${escapeHtml(delPart)}</del><span class="diff-arr">→</span><ins class="diff-ins">${escapeHtml(insPart)}</ins></span>`;
    } else if (delPart) {
      mid = `<del class="diff-del" title="Hapus kata ini">${escapeHtml(delPart)}</del>`;
    } else if (insPart) {
      mid = `<ins class="diff-ins" title="Tambahkan kata ini">+ ${escapeHtml(insPart)}</ins>`;
    }
    return [prefix ? escapeHtml(prefix) : "", mid, suffix ? escapeHtml(suffix) : ""].filter(Boolean).join(" ");
  }

  function buildDiffItemFromQuestion(q) {
    if (!q) return "";
    const rawWhy = String(q.explanation || "").replace(/^(🎯|📐|✅)\s*/g, "").trim();
    const shortWhy = rawWhy.length > 165 ? rawWhy.slice(0, 162).replace(/\s+\S*$/, "") + "…" : rawWhy;

    if (q.section === "written") {
      const letters = ["A", "B", "C", "D"];
      const errLetter = letters[q.answer];
      let html = escapeHtml(q.question || "");
      html = html.replace(/\[(A|B|C|D)\](.*?)\[\/\1\]/g, (_, ltr, seg) => {
        if (ltr === errLetter) {
          const fix = q.correction ? `<span class="diff-arr">→</span><ins class="diff-ins">${escapeHtml(q.correction)}</ins>` : "";
          return `<span class="diff-pair"><del class="diff-del">${seg}</del>${fix}</span>`;
        }
        return seg;
      });
      return `<div class="diff-item"><div class="diff-line">${html}</div>${shortWhy ? `<div class="diff-why">${highlightExplanationText(shortWhy)}</div>` : ""}</div>`;
    }

    // Structure: pick the closest plausible wrong option to contrast against the correct answer
    const correctOpt = String(q.options[q.answer] || "").trim();
    const wrongOpts = (q.options || []).filter((_, i) => i !== q.answer && q.options[i]);
    const bestWrong = wrongOpts.sort((a, b) => Math.abs(a.length - correctOpt.length) - Math.abs(b.length - correctOpt.length))[0] || "";
    const pairHtml = bestWrong
      ? `<span class="diff-pair"><del class="diff-del">${escapeHtml(bestWrong)}</del><span class="diff-arr">→</span><ins class="diff-ins">${escapeHtml(correctOpt)}</ins></span>`
      : `<ins class="diff-ins">${escapeHtml(correctOpt)}</ins>`;

    const qText = escapeHtml(q.question || "").replace(/_{3,}/, pairHtml);
    return `<div class="diff-item"><div class="diff-line">${qText}</div>${shortWhy ? `<div class="diff-why">${highlightExplanationText(shortWhy)}</div>` : ""}</div>`;
  }

  function renderInlineDiffSentence(wrongStr, rightStr, totalBankExamples = 0) {
    let meaning = "";
    let rMain = String(rightStr || "");
    const mMatch = rMain.match(/\((Artinya:[^)]+)\)\s*$/i);
    if (mMatch) {
      meaning = mMatch[1].trim();
      rMain = rMain.slice(0, mMatch.index).trim();
    }
    const wParts = String(wrongStr || "").split(/\s+\/\s+/).map((s) => s.trim()).filter(Boolean);
    const rParts = rMain.split(/\s+\/\s+/).map((s) => s.trim()).filter(Boolean);

    const rows = rParts.map((rp, i) => {
      const wp = wParts[i];
      if (!wp) return `<div class="diff-line">✅ ${escapeHtml(rp)}</div>`;
      return `<div class="diff-line">${renderSingleInlineDiff(wp, rp)}</div>`;
    });

    const coreHtml = `<div class="diff-item is-core">${rows.join("")}${meaning ? `<div class="diff-meaning">${escapeHtml(meaning)}</div>` : ""}</div>`;
    const totalAll = totalBankExamples + 1;
    const expandCount = Math.min(20, totalAll);

    return `
      <div class="diff-box" data-core-html="${escapeHtml(coreHtml)}">
        <div class="diff-head">
          <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
            <span class="diff-label" style="margin-bottom:0;">👀 Contoh Kata yang Dicoret &amp; Diganti</span>
            <span class="pill pill-amber diff-count-pill">3 dari ${totalAll} contoh</span>
          </div>
          <div style="display:flex; gap:6px; flex-wrap:wrap;">
            <button class="btn btn-outline btn-sm diff-more-btn" type="button">🔄 3 Contoh Lain</button>
            <button class="btn btn-ghost btn-sm diff-expand-btn" type="button">📋 Lihat ${expandCount} Contoh</button>
          </div>
        </div>
        <div class="diff-list">${coreHtml}</div>
      </div>
    `;
  }

  // Beginner-friendly Pattern Cards with "When to Use + Rule + Concrete Example + Indonesian Meaning"
  // for ALL 26 Structure (17) & Written Expression (9) lessons!
  const LESSON_PATTERN_GUIDES = {
    "LES-STR-01": [
      { k: "Subjek 1 orang/benda (Tunggal)", r: "Verb + s / is / was / has", ex: "The report indicates a shift.", idn: "Laporan itu (1) menunjukkan perubahan." },
      { k: "Subjek banyak (Jamak)", r: "Verb polos / are / were / have", ex: "The reports indicate a shift.", idn: "Laporan-laporan itu (banyak) menunjukkan perubahan." },
      { k: "Setiap / Masing-masing (Every / Each)", r: "SELALU Tunggal (is / has / V+s)", ex: "Every student and teacher is ready.", idn: "Walau ada 'and', setiap/each tetap dianggap tunggal." },
      { k: "The number of vs A number of", r: "The number = Tunggal | A number = Jamak", ex: "The number of cars is rising. / A number of cars are parked.", idn: "'Jumlahnya' (1 angka = is) vs 'Sejumlah/banyak' (= are)." },
    ],
    "LES-STR-02": [
      { k: "Rumus Wajib Kalimat Utuh", r: "1 Subjek + 1 Kata Kerja Utama", ex: "Solar panels generate clean energy.", idn: "Harus ada pelaku (Solar panels) dan aksi (generate)." },
      { k: "Jangan Dobel Subjek!", r: "Tanpa 'it / they' ulangan", ex: "Solar panels generate energy (BUKAN: Solar panels they generate).", idn: "Cukup sebut subjeknya sekali saja." },
      { k: "Jangan V-ing Sendirian!", r: "V-ing butuh 'is/are/was/were'", ex: "The team is working (BUKAN: The team working).", idn: "V-ing tanpa to be bukan kata kerja utama." },
    ],
    "LES-STR-03": [
      { k: "Penjelas di Tengah (Appositive)", r: "Subjek, [penjelas tanpa is/was], Verb", ex: "Jakarta, the capital of Indonesia, is busy.", idn: "Bagian di antara dua koma cuma keterangan tambahan." },
      { k: "Penjelas di Awal Kalimat", r: "[Frasa Benda], Subjek + Verb", ex: "A skilled diplomat, she resolved the crisis.", idn: "Setelah koma wajib langsung Subjek aslinya." },
    ],
    "LES-STR-04": [
      { k: "Makna Aktif ('yang me-...')", r: "Pakai V-ing", ex: "The man sitting there is my boss.", idn: "Pria yang duduk (melakukan sendiri) → sitting." },
      { k: "Makna Pasif ('yang di-... oleh')", r: "Pakai V3", ex: "The letter written by Ana arrived today.", idn: "Surat yang ditulis (dikenai aksi) → written." },
    ],
    "LES-STR-05": [
      { k: "Diikuti Benda Saja (Tanpa Verb)", r: "Despite / In spite of / Because of / During", ex: "Despite the heavy rain, the event went on.", idn: "'the heavy rain' cuma kata benda (tidak ada kata kerja)." },
      { k: "Diikuti Kalimat Lengkap (Subjek + Verb)", r: "Although / Even though / Because / While", ex: "Although it rained heavily, the event went on.", idn: "'it rained' punya Subjek (it) + Verb (rained)." },
    ],
    "LES-STR-06": [
      { k: "Untuk Orang (Pelaku vs Objek)", r: "who (+ Verb) | whom (+ Subjek + Verb)", ex: "The doctor who helped me / The doctor whom I met.", idn: "Pelaku pakai 'who', dikenai/objek pakai 'whom'." },
      { k: "Kepemilikan ('yang ...-nya')", r: "whose + Kata Benda", ex: "The country whose economy grew fast.", idn: "Negara yang ekonominya tumbuh cepat." },
      { k: "Benda vs Tempat", r: "which (benda / setelah in,of,to) | where (tempat)", ex: "The room in which we met / The room where we met.", idn: "Kalau ada 'in/at/to' di depannya, wajib 'which'!" },
      { k: "Kalimat Tanya di Tengah", r: "Kata Tanya + Subjek + Verb (JANGAN dibalik)", ex: "I know where he lives (BUKAN: where does he live).", idn: "Karena kalimat pernyataan biasa, urutannya normal." },
    ],
    "LES-STR-07": [
      { k: "Diawali Kata Negatif / Jarang", r: "Kata Negatif + Kata Bantu + Subjek + Verb", ex: "Rarely do they arrive late.", idn: "Jarang sekali mereka terlambat (urutan dibalik seperti kalimat tanya)." },
      { k: "Pengandaian Tanpa 'If' (Masa Lalu)", r: "Had + Subjek + V3", ex: "Had she studied, she would have passed.", idn: "Pengganti 'If she had studied...' (seandainya dulu...)." },
      { k: "Pengandaian Tanpa 'If' (Sekarang)", r: "Were + Subjek + to V1 / Sifat", ex: "Were I in charge, I would fix it.", idn: "Pengganti 'If I were in charge...' (andaikan aku...)." },
      { k: "Pengandaian Tanpa 'If' (Masa Depan)", r: "Should + Subjek + V1", ex: "Should you need help, call me.", idn: "Pengganti 'If you should need help...' (jika nanti butuh...)." },
    ],
    "LES-STR-08": [
      { k: "Daftar Berurutan (A, B, and C)", r: "Semua bentuk harus SETARA", ex: "She likes reading, writing, and swimming.", idn: "Kalau V-ing semua, belakangnya juga wajib V-ing." },
      { k: "Pasangan Wajib (Jangan Tertukar!)", r: "both..and | either..or | neither..nor | not only..but also", ex: "Not only is it fast, but also affordable.", idn: "Hafalkan 4 pasangan tetap ini — sering dijebak di ujian." },
    ],
    "LES-STR-09": [
      { k: "Makin ... Makin ... (Double Comparative)", r: "The + lebih ..., the + lebih ...", ex: "The higher we climb, the colder it gets.", idn: "Semakin tinggi kita naik, semakin dingin udaranya." },
      { k: "2 Hal vs ≥3 Hal", r: "2 hal: lebih (-er/more) | ≥3 hal: paling (-est/most)", ex: "Of the two plans, this is the better one.", idn: "Cuma 2 pilihan → pakai 'better', bukan 'best'." },
      { k: "Kata Ganti Pembanding", r: "Tunggal: that of | Jamak: those of", ex: "The climate of Bali is warmer than that of London.", idn: "'that of' menggantikan 'the climate of' (tunggal)." },
    ],
    "LES-STR-10": [
      { k: "Kata Saran / Perintah / Penting", r: "recommend/insist/essential + that + S + V1 polos", ex: "They insisted that he attend the meeting.", idn: "Walau subjeknya 'he', tetap 'attend' (tanpa -s / -ed)!" },
      { k: "Bentuk Negatif & Pasif Subjunctive", r: "not + V1 polos | be + V3", ex: "It is vital that the file be signed today.", idn: "Pasifnya langsung pakai 'be + V3' (bukan is/was)." },
    ],
    "LES-STR-11": [
      { k: "Menyuruh ORANG (Aktif)", r: "have / make / let + ORANG + V1 polos", ex: "She had the assistant send the email.", idn: "Tanpa 'to' setelah have/make/let!" },
      { k: "Membujuk ORANG (Get)", r: "get + ORANG + to V1", ex: "She got the assistant to send the email.", idn: "Khusus 'get' + orang wajib pakai 'to'." },
      { k: "Menyuruh BENDA Dikerjakan (Pasif)", r: "have / get + BENDA + V3", ex: "I had my laptop repaired yesterday.", idn: "Laptop tidak memperbaiki sendiri → pakai V3 (repaired)." },
    ],
    "LES-STR-12": [
      { k: "Wajib Diikuti V-ing (Gerund)", r: "avoid / postpone / consider / suggest + V-ing", ex: "They postponed signing the contract.", idn: "Kata kerja kelompok ini tidak boleh diikuti 'to V1'." },
      { k: "Wajib Diikuti to + V1", r: "decide / agree / refuse / manage + to V1", ex: "He decided to accept the assignment.", idn: "Kata kerja kelompok ini pasangannya 'to + V1'." },
      { k: "Setelah Preposisi (Jebakan 'to'!)", r: "in / by / of / look forward to / committed to + V-ing", ex: "We look forward to meeting you.", idn: "'to' di frasa ini adalah preposisi → wajib V-ing!" },
    ],
    "LES-STR-13": [
      { k: "Tipe 1 — Mungkin Terjadi (Masa Depan)", r: "If + V1  →  will + V1", ex: "If it rains, we will cancel the trip.", idn: "Kalau hujan nanti, kita akan batalkan perjalanan." },
      { k: "Tipe 2 — Berandai-andai Sekarang (Tidak Nyata)", r: "If + V2 / were  →  would + V1", ex: "If I were you, I would accept the job.", idn: "Andaikan aku jadi kamu sekarang, aku akan terima." },
      { k: "Tipe 3 — Menyesali Masa Lalu (Sudah Lewat)", r: "If + had V3  →  would have + V3", ex: "If she had studied, she would have passed.", idn: "Seandainya dulu dia belajar, dia pasti sudah lulus." },
      { k: "Kesimpulan / Penyesalan Lampau", r: "must / should + have + V3", ex: "You should have called me earlier.", idn: "Seharusnya tadi kamu meneleponku lebih awal." },
    ],
    "LES-STR-14": [
      { k: "Kapan Pakai Pasif ('di-...')?", r: "Subjek Penerima + be (is/was/has been) + V3", ex: "The treaty was signed in 2024.", idn: "Perjanjian tidak menandatangani sendiri, tapi ditandatangani." },
      { k: "Pasif dengan Modal (can/will/must)", r: "modal + be + V3", ex: "All forms must be submitted by Friday.", idn: "Semua formulir harus dikumpulkan sebelum Jumat." },
    ],
    "LES-STR-15": [
      { k: "So ... that (Cuma Sifat / Banyak)", r: "so + Kata Sifat / many / much + that", ex: "The test was so hard that few passed.", idn: "Setelah 'so' langsung kata sifat (tanpa kata benda)." },
      { k: "Such ... that (Ada Kata Bendanya)", r: "such + (a/an) + Sifat + Benda + that", ex: "It was such a hard test that few passed.", idn: "Ada kata benda ('a hard test') → wajib pakai 'such'." },
      { k: "Too vs Enough", r: "too + Sifat + to V1 | Sifat + enough + to V1", ex: "Too cold to swim / Warm enough to swim.", idn: "'enough' ditaruh SETELAH kata sifat." },
    ],
    "LES-STR-16": [
      { k: "Menjelaskan Kata Benda", r: "the / a + Kata Sifat (Adj) + Kata Benda (Noun)", ex: "A rapid expansion (BUKAN: a rapidly expansion).", idn: "Di depan kata benda selalu Kata Sifat, bukan -ly." },
      { k: "Menjelaskan Kata Kerja / Kata Sifat", r: "Verb + Adverb (-ly) | Adverb (-ly) + Adj", ex: "She spoke clearly. / The soil is extremely fertile.", idn: "Untuk menjelaskan cara kerja atau tingkat sifat → pakai -ly." },
    ],
    "LES-STR-17": [
      { k: "Pasangan WITH & ON", r: "consistent WITH | reliant / based ON", ex: "The policy is consistent with our goals.", idn: "Preposisi pasangan ini baku — tidak bisa diganti sembarangan." },
      { k: "Pasangan IN & TO", r: "proficient / specialize IN | vulnerable / superior TO", ex: "Coastal towns are vulnerable to storms.", idn: "'superior/vulnerable' selalu pakai 'to' (bukan 'than/for')." },
      { k: "Pasangan FOR, FROM, OF", r: "renowned FOR | abstain / stem FROM | consist OF", ex: "The committee consists of five members.", idn: "'consist of' = terdiri dari (aktif, tidak pernah pasif)." },
    ],
    "LES-WRT-01": [
      { k: "Adverb (-ly) Salah Tempat", r: "Jangan taruh -ly di depan Kata Benda", ex: "A rapid growth (BUKAN: a rapidly growth).", idn: "Kata benda dijelaskan oleh Adjective (rapid), bukan -ly." },
      { k: "Adjective Salah Tempat", r: "Menjelaskan Verb/Adj wajib pakai -ly", ex: "Extremely fertile (BUKAN: extreme fertile).", idn: "'fertile' itu kata sifat → penekannya pakai 'extremely'." },
    ],
    "LES-WRT-02": [
      { k: "Modal + Verb Polos", r: "must / can / will + V1 (TANPA 'to')", ex: "Applicants must submit forms (BUKAN: must to submit).", idn: "Setelah modal tidak pernah ada kata 'to'." },
      { k: "Pasif & Perfect Wajib V3", r: "be / has / have / had + V3 (BUKAN V2!)", ex: "The letter was written (BUKAN: was wrote).", idn: "Hati-hati V2 vs V3: wrote→written, began→begun, spoke→spoken." },
    ],
    "LES-WRT-03": [
      { k: "Despite Tanpa 'of'", r: "Despite + Benda | In spite OF + Benda", ex: "Despite the delay (BUKAN: Despite of the delay).", idn: "'Despite' tidak pernah bergandengan dengan 'of'." },
      { k: "Between vs Among & Different", r: "between (2 pihak) | among (≥3) | different FROM", ex: "Between Indonesia and Japan / Different from before.", idn: "Cek jumlah pihak dan pasangan 'different from'." },
    ],
    "LES-WRT-04": [
      { k: "Subjek Tunggal Terjebak Jamak", r: "Each / Every / The number of → is / has / V+s", ex: "Each of the delegates has a badge.", idn: "Abaikan kata jamak setelah 'of' — lihat subjek depannya!" },
      { k: "Subjek Jamak Terjebak Tunggal", r: "A number of / Both / Results → are / have / V polos", ex: "A number of issues remain unresolved.", idn: "'A number of' artinya 'banyak' → kata kerjanya jamak." },
    ],
    "LES-WRT-05": [
      { k: "Daftar Tidak Setara", r: "Cek kata sebelum & sesudah 'and / or'", ex: "To plan, execute, and evaluate (BUKAN: evaluating).", idn: "Bentuk kata di kiri dan kanan 'and' wajib seragam." },
      { k: "Pasangan Konektor Salah", r: "not only..BUT also | neither..NOR | both..AND", ex: "Neither rain nor wind (BUKAN: neither rain or wind).", idn: "Sering dijebak pakai 'or' untuk 'neither' atau 'and' untuk 'not only'." },
    ],
    "LES-WRT-06": [
      { k: "Kata Benda Tak Bisa Dihitung (Uncountable)", r: "information, equipment, research, evidence (TANPA -s)", ex: "Much information (BUKAN: many informations).", idn: "Tidak boleh ditambah -s dan pasangannya much/little/less." },
      { k: "Kata Benda Jamak (+ Angka)", r: "three years, five days + many / few / fewer", ex: "Fewer mistakes (BUKAN: less mistakes).", idn: "Benda yang bisa dihitung pakai many/few/fewer + -s." },
    ],
    "LES-WRT-07": [
      { k: "Jangan Dobel Lebih/Paling!", r: "cheaper (BUKAN more cheaper) | highest (BUKAN most highest)", ex: "This route is shorter (BUKAN: more shorter).", idn: "Sudah ada -er/-est, jangan tambah more/most lagi." },
      { k: "Artikel a vs an (Ikuti BUNYI, bukan huruf)", r: "an hour / honest | a university / European", ex: "An honest leader / A university degree.", idn: "'hour' dibaca 'auer' (vokal → an); 'university' dibaca 'yu-' (konsonan → a)." },
    ],
    "LES-WRT-08": [
      { k: "Kesesuaian Kata Ganti", r: "Each state → its | People → their", ex: "Every country protects its borders (BUKAN: their).", idn: "Subjek tunggal ('every country') kata gantinya juga tunggal ('its')." },
      { k: "Setelah Preposisi Pakai Objek", r: "to / for / between + me, him, her, us, them", ex: "Between you and me (BUKAN: between you and I).", idn: "Setelah preposisi wajib bentuk objek (me/him/us)." },
    ],
    "LES-WRT-09": [
      { k: "Hindari Kata Boros (Redundancy)", r: "return (tanpa back) | repeat (tanpa again) | merge (tanpa together)", ex: "They returned to Jakarta (BUKAN: returned back).", idn: "'return' sudah berarti kembali — jangan tambah 'back' lagi." },
      { k: "Kata Mirip Beda Makna", r: "affect (Verb) vs effect (Noun) | rise (naik) vs raise (menaikkan)", ex: "Prices rose sharply. / They raised the prices.", idn: "'rise' tidak butuh objek; 'raise' wajib ada objek yang dinaikkan." },
    ],
  };

  function renderFormulaVisual(formulaStr, lessonId = "") {
    const rich = lessonId && LESSON_PATTERN_GUIDES[lessonId];
    if (rich && rich.length) {
      return `<div class="pcard-grid">${rich
        .map(
          (p) => `
          <div class="pcard">
            <div class="pcard-k">${escapeHtml(p.k)}</div>
            <div class="pcard-r">${escapeHtml(p.r)}</div>
            <div class="pcard-ex">💬 ${escapeHtml(p.ex)}</div>
            <div class="pcard-idn">${escapeHtml(p.idn)}</div>
          </div>`
        )
        .join("")}</div>`;
    }

    const parts = String(formulaStr || "")
      .split(/\s*\|\s*/)
      .map((s) => s.trim())
      .filter(Boolean);
    if (!parts.length) return "";
    const chips = parts
      .map((item) => {
        if (item.includes("→")) {
          const [left, ...rest] = item.split("→");
          const right = rest.join("→").trim();
          return `<div class="fchip"><span class="fchip-k">${escapeHtml(left.trim())}</span><span class="fchip-arr">→</span><span class="fchip-v">${escapeHtml(right)}</span></div>`;
        }
        if (item.includes("=")) {
          const [left, ...rest] = item.split("=");
          const right = rest.join("=").trim();
          return `<div class="fchip"><span class="fchip-k">${escapeHtml(left.trim())}</span><span class="fchip-arr">=</span><span class="fchip-v">${escapeHtml(right)}</span></div>`;
        }
        return `<div class="fchip"><span class="fchip-v">${escapeHtml(item)}</span></div>`;
      })
      .join("");
    return `<div class="formula-grid">${chips}</div>`;
  }

  function renderLessonCardHtml(les, idx, includeDrillBtn = true) {
    const numPrefix = idx !== null ? `${idx + 1}. ` : "";
    const pool = (BANK[les.section] || []).filter((q) => les.skills.includes(q.skill));
    const cnt = pool.length;
    const isInteractive = includeDrillBtn && (les.section === "structure" || les.section === "written") && cnt > 0;

    if (!isInteractive) {
      return `
        <div class="rule-card">
          <div class="rule-head">
            <h4>${numPrefix}${escapeHtml(les.title)}</h4>
            ${includeDrillBtn ? `<button class="btn btn-primary btn-sm dyn-drill-btn" data-sec="${les.section}" data-skills="${escapeHtml(les.skills.join("||"))}">🎯 Latih 10 Soal (${cnt})</button>` : ""}
          </div>
          <p class="rule-simple"><strong>Inti mudahnya:</strong> ${escapeHtml(les.simple)}</p>
          <div class="rule-formula-wrap">
            <div class="rf-label">📐 Pola Cepat &amp; Contoh Nyata</div>
            ${renderFormulaVisual(les.formula, les.id)}
          </div>
          <div class="compare-grid">
            <div class="cmp-box cmp-wrong"><span class="cmp-label">❌ Jebakan Salah</span>${escapeHtml(les.wrong)}</div>
            <div class="cmp-box cmp-right"><span class="cmp-label">✅ Jawaban Benar</span>${escapeHtml(les.right)}</div>
          </div>
          <div class="rule-tip">💡 <strong>Trik Cepat Ujian:</strong> ${escapeHtml(les.tip)}</div>
        </div>
      `;
    }

    // Hands-On Interactive Micro-Lab Card for ALL Structure (17) & Written Exp (9) Topics!
    return `
      <div class="iless-card" data-les-id="${les.id}" data-sec="${les.section}" data-skills="${escapeHtml(les.skills.join("||"))}">
        <div class="rule-head">
          <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
            <h4>${numPrefix}${escapeHtml(les.title)}</h4>
            <span class="pill pill-emerald hidden iless-done-pill">✓ Paham</span>
          </div>
          <button class="btn btn-outline btn-sm dyn-drill-btn" data-sec="${les.section}" data-skills="${escapeHtml(les.skills.join("||"))}">🎯 Latih 10 Soal (${cnt})</button>
        </div>

        <p class="rule-simple" style="margin-bottom:8px;">${escapeHtml(les.simple)}</p>

        <!-- Stage 1: Instant Inline Visual Diff (Dozens of Real Examples from Bank!) -->
        ${renderInlineDiffSentence(les.wrong, les.right, cnt)}

        <!-- Stage 2: Embedded Live Practice Question right inside the card! -->
        <div class="iless-practice">
          <div class="iless-p-head">
            <span class="pill pill-primary">🧪 Praktek Langsung di Sini</span>
            <div style="display:flex; gap:6px;">
              <button class="btn btn-ghost btn-sm iless-tip-toggle">💡 Trik</button>
              <button class="btn btn-outline btn-sm iless-next-q">🔄 Soal Lain</button>
            </div>
          </div>
          <div class="iless-cheat hidden iless-tip-box">
            <div class="rf-label">📐 Pola Cepat &amp; Contoh Nyata (Kapan Dipakai)</div>
            ${renderFormulaVisual(les.formula, les.id)}
            <div class="rf-tip-row"><strong>💡 Trik:</strong> ${escapeHtml(les.tip)}</div>
          </div>
          <div class="iless-p-q"></div>
          <div class="iless-opts"></div>
          <div class="iless-fb"></div>
        </div>
      </div>
    `;
  }

  function wireInteractiveLessonCard(card) {
    const sec = card.dataset.sec;
    const skillList = (card.dataset.skills || "").split("||").filter(Boolean);
    const pool = shuffle((BANK[sec] || []).filter((q) => skillList.includes(q.skill)));
    let pIdx = 0;

    // 1. Dozens of Real Inline-Diff Examples (Wrong -> Green Fix)
    const diffBox = card.querySelector(".diff-box");
    const diffList = card.querySelector(".diff-list");
    const diffMoreBtn = card.querySelector(".diff-more-btn");
    const diffExpandBtn = card.querySelector(".diff-expand-btn");
    const diffCountPill = card.querySelector(".diff-count-pill");
    if (diffBox && diffList) {
      const coreItemHtml = diffList.innerHTML;
      // Build diverse example order (different families first so user sees rich variety)
      const exPool = sampleDiverse(pool, Math.min(pool.length, 40));
      let exCursor = 0;
      let expanded = false;
      const totalAll = pool.length + 1;
      const maxExpand = Math.min(20, totalAll);

      const renderDiffBatch = () => {
        if (expanded) {
          const slice = exPool.slice(0, maxExpand - 1);
          diffList.innerHTML = coreItemHtml + slice.map(buildDiffItemFromQuestion).join("");
          diffList.classList.add("is-expanded");
          if (diffCountPill) diffCountPill.textContent = `Menampilkan ${slice.length + 1} dari ${totalAll} contoh`;
          if (diffExpandBtn) diffExpandBtn.textContent = "▲ Ringkas (3 Contoh)";
        } else {
          const items = [];
          if (exCursor === 0) {
            items.push(coreItemHtml);
            for (let i = 0; i < 2 && i < exPool.length; i++) items.push(buildDiffItemFromQuestion(exPool[i]));
          } else {
            for (let i = 0; i < 3 && exPool.length > 0; i++) {
              items.push(buildDiffItemFromQuestion(exPool[(exCursor + i) % exPool.length]));
            }
          }
          diffList.innerHTML = items.join("");
          diffList.classList.remove("is-expanded");
          if (diffCountPill) diffCountPill.textContent = `${items.length} dari ${totalAll} contoh`;
          if (diffExpandBtn) diffExpandBtn.textContent = `📋 Lihat ${maxExpand} Contoh`;
        }
      };

      if (diffMoreBtn) {
        diffMoreBtn.addEventListener("click", () => {
          sfx.flip();
          expanded = false;
          exCursor = (exCursor + 3) % Math.max(1, exPool.length);
          renderDiffBatch();
        });
      }
      if (diffExpandBtn) {
        diffExpandBtn.addEventListener("click", () => {
          sfx.flip();
          expanded = !expanded;
          renderDiffBatch();
        });
      }
      renderDiffBatch();
    }

    // 2. Collapsible Tip toggle
    const tipBtn = card.querySelector(".iless-tip-toggle");
    const tipBox = card.querySelector(".iless-tip-box");
    if (tipBtn && tipBox) {
      tipBtn.addEventListener("click", () => tipBox.classList.toggle("hidden"));
    }

    // 3. Embedded Live Practice Runner
    const qEl = card.querySelector(".iless-p-q");
    const optsEl = card.querySelector(".iless-opts");
    const fbEl = card.querySelector(".iless-fb");
    const nextBtn = card.querySelector(".iless-next-q");
    const donePill = card.querySelector(".iless-done-pill");
    const letters = ["A", "B", "C", "D"];

    const loadMiniQ = () => {
      if (!pool.length || !qEl || !optsEl) return;
      const q = pool[pIdx % pool.length];
      qEl.innerHTML = q.section === "written" ? renderWrittenText(q.question, null) : escapeHtml(q.question);
      fbEl.innerHTML = "";
      optsEl.innerHTML = q.options
        .map((opt, i) => `<button class="iless-opt" data-oi="${i}"><span class="opt-key" style="width:24px;height:24px;font-size:12px;">${letters[i]}</span><span>${escapeHtml(opt)}</span></button>`)
        .join("");

      optsEl.querySelectorAll(".iless-opt").forEach((btn) => {
        btn.addEventListener("click", () => {
          const chosen = parseInt(btn.dataset.oi, 10);
          const isOk = chosen === q.answer;
          optsEl.querySelectorAll(".iless-opt").forEach((b) => {
            b.disabled = true;
            const bi = parseInt(b.dataset.oi, 10);
            if (bi === q.answer) b.classList.add("ok");
            else if (bi === chosen && !isOk) b.classList.add("bad");
          });
          if (q.section === "written") {
            qEl.innerHTML = renderWrittenText(q.question, q.answer, q.correction || "");
          }
          if (isOk) {
            sfx.correct();
            card.classList.add("mastered");
            if (donePill) donePill.classList.remove("hidden");
            fbEl.innerHTML = `<span style="color:var(--emerald); font-weight:700;">✅ Mantap, Benar!</span> ${highlightExplanationText(q.explanation)}`;
          } else {
            sfx.wrong();
            const whyWrong = diagnoseWrongChoice(q, chosen, letters);
            const whyBox = whyWrong
              ? `<div class="exp-why-wrong" style="margin-bottom:8px;"><strong>🔍 Kenapa pilihanmu (${letters[chosen]}) salah?</strong> ${highlightExplanationText(whyWrong)}</div>`
              : "";
            fbEl.innerHTML = `${whyBox}<div><span style="color:var(--emerald); font-weight:700;">✅ Jawaban benar: (${letters[q.answer]}) ${escapeHtml(q.options[q.answer])}.</span> ${highlightExplanationText(q.explanation)}</div>`;
          }
        });
      });
    };

    if (nextBtn) {
      nextBtn.addEventListener("click", () => {
        pIdx += 1;
        sfx.flip();
        loadMiniQ();
      });
    }
    loadMiniQ();
  }

  function wireDynamicDrillButtons(root) {
    root.querySelectorAll(".iless-card").forEach(wireInteractiveLessonCard);
    root.querySelectorAll(".dyn-drill-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sec = btn.dataset.sec;
        const skillList = (btn.dataset.skills || "").split("||").filter(Boolean);
        let pool = (BANK[sec] || []).filter((q) => !skillList.length || skillList.includes(q.skill));
        if (!pool.length) pool = [...(BANK[sec] || [])];
        let selected;
        if (sec === "reading") {
          const groups = shuffle(Object.values(groupBy(pool, "passageId")));
          selected = groups[0] || [];
        } else {
          selected = sampleDiverse(pool, 10);
        }
        startSession({
          title: `Latihan Materi: ${skillList[0] || sec.toUpperCase()}`,
          mode: "practice",
          questions: selected,
          feedbackMode: "instant",
          durationSeconds: 0,
        });
      });
    });
  }

  function renderAllGuideLessons() {
    const secs = ["structure", "written", "listening", "reading", "vocab"];
    secs.forEach((sec) => {
      const pane = document.getElementById(`gtab-${sec}`);
      if (!pane) return;
      const list = LESSONS.filter((l) => l.section === sec);
      pane.innerHTML = list.map((les, i) => renderLessonCardHtml(les, i, true)).join("");
      wireDynamicDrillButtons(pane);
    });
  }

  function openLessonModal(lessonId) {
    const les = LESSONS.find((l) => l.id === lessonId);
    if (!les) return;
    const secLabels = {
      structure: "Materi Structure",
      written: "Materi Written Expression",
      listening: "Materi Listening",
      reading: "Materi Reading Comprehension",
      vocab: "Materi Academic Vocab & Idioms",
    };
    document.getElementById("lmSectionPill").textContent = secLabels[les.section] || "Materi EPT";
    document.getElementById("lessonModalBody").innerHTML = renderLessonCardHtml(les, null, false);
    document.getElementById("lessonModal").classList.remove("hidden");
  }

  function closeLessonModal() {
    document.getElementById("lessonModal").classList.add("hidden");
  }

  // --------------------------------------------------------------------------
  // 11D. Interactive Visual Grammar Lab (4 Hands-On Structure & WE Modules)
  // --------------------------------------------------------------------------
  function initGrammarLab() {
    // --- LAB 1: X-Ray SVA Coret Jebakan ---
    const xraySamples = [
      { subj: "The report", dist: "(on twenty international tariffs)", verb: "indicates", tail: "a major shift.", note: "Subjek = 'The report' (1 laporan / Tunggal) → indicates (+s)!" },
      { subj: "Each", dist: "(of the regional trade proposals)", verb: "requires", tail: "careful review.", note: "Subjek = 'Each' (selalu Tunggal!) → requires (+s)!" },
      { subj: "The number", dist: "(of electric ferries in Asia)", verb: "has doubled", tail: "since 2022.", note: "'The number of' = Jumlah (Tunggal) → has doubled!" },
      { subj: "A number", dist: "(of coastal fishing villages)", verb: "depend", tail: "on healthy reefs.", note: "'A number of' = Banyak (Jamak) → depend (tanpa -s)!" },
      { subj: "The collection", dist: "(of rare seventeenth-century maps)", verb: "is kept", tail: "in a dry vault.", note: "Subjek = 'The collection' (1 koleksi / Tunggal) → is kept!" },
    ];
    let xrayIdx = 0;
    let xrayOn = false;
    const renderXray = () => {
      const s = xraySamples[xrayIdx];
      const canvas = document.getElementById("xrayCanvas");
      const btn = document.getElementById("xrayToggleBtn");
      const note = document.getElementById("xrayNote");
      if (!canvas) return;
      canvas.classList.toggle("xray-active", xrayOn);
      canvas.innerHTML = `<span class="xray-subj">${escapeHtml(s.subj)}</span> <span class="xray-distractor">${escapeHtml(s.dist)}</span> <span class="xray-verb">${escapeHtml(s.verb)}</span> ${escapeHtml(s.tail)}`;
      if (btn) btn.textContent = xrayOn ? "👁️ Tampilkan Kalimat Normal" : "✂️ Aktifkan X-Ray (Coret Jebakan)";
      if (note) note.textContent = xrayOn ? `✅ ${s.note}` : "Klik X-Ray untuk mencoret jebakan di tengah!";
    };
    const xToggle = document.getElementById("xrayToggleBtn");
    const xNext = document.getElementById("xrayNextBtn");
    if (xToggle) xToggle.addEventListener("click", () => { xrayOn = !xrayOn; sfx.flip(); renderXray(); });
    if (xNext) xNext.addEventListener("click", () => { xrayIdx = (xrayIdx + 1) % xraySamples.length; xrayOn = false; renderXray(); });
    renderXray();

    // --- LAB 2: Mesin Animasi Inversi ---
    const invSamples = [
      {
        neg: "Rarely",
        subj: "diplomats",
        aux: "have",
        verb: "encountered",
        tail: "such an impasse.",
        normalCap: "Kalimat Normal: Subjek (diplomats) + Auxiliary (have) + Verb",
        invCap: "⚡ Inversi Aktif: Rarely + Auxiliary (have) MELOMPAT ke depan Subjek!",
      },
      {
        neg: "Not only",
        subj: "the treaty",
        aux: "did",
        verb: "lower",
        tail: "tariffs, but it also boosted trade.",
        normalCap: "Kalimat Normal: The treaty lowered tariffs...",
        invCap: "⚡ Inversi Aktif: Not only + did + the treaty + V1 polos (lower)!",
      },
      {
        neg: "Never before",
        subj: "the city",
        aux: "had",
        verb: "witnessed",
        tail: "such heavy monsoon rain.",
        normalCap: "Kalimat Normal: The city had witnessed...",
        invCap: "⚡ Inversi Aktif: Never before + had + the city + witnessed!",
      },
      {
        neg: "Had (tanpa If)",
        subj: "the system",
        aux: "been",
        verb: "ready,",
        tail: "casualties would have been minimal.",
        normalCap: "Conditional Normal: If the system had been ready...",
        invCap: "⚡ Inversi Conditional 3: Hapus 'If', tarik 'Had' ke paling depan!",
      },
    ];
    let invIdx = 0;
    let invOn = false;
    const renderInv = () => {
      const it = invSamples[invIdx];
      const track = document.getElementById("invTrack");
      const btn = document.getElementById("invToggleBtn");
      const cap = document.getElementById("invCaption");
      if (!track) return;
      if (!invOn) {
        track.innerHTML = `
          <span class="word-tile tile-subj">${escapeHtml(it.subj)}</span>
          <span class="word-tile tile-aux">${escapeHtml(it.aux)}</span>
          <span class="word-tile tile-verb">${escapeHtml(it.verb)}</span>
          <span class="word-tile">${escapeHtml(it.tail)}</span>
        `;
        if (btn) btn.textContent = `⚡ Tambahkan "${it.neg}" (Inversi!)`;
        if (cap) cap.textContent = it.normalCap;
      } else {
        track.innerHTML = `
          <span class="word-tile tile-neg">${escapeHtml(it.neg)}</span>
          <span class="word-tile tile-aux">${escapeHtml(it.aux)}</span>
          <span class="word-tile tile-subj">${escapeHtml(it.subj)}</span>
          <span class="word-tile tile-verb">${escapeHtml(it.verb)}</span>
          <span class="word-tile">${escapeHtml(it.tail)}</span>
        `;
        if (btn) btn.textContent = "↩ Kembalikan ke Normal";
        if (cap) cap.textContent = it.invCap;
      }
    };
    const iToggle = document.getElementById("invToggleBtn");
    const iNext = document.getElementById("invNextBtn");
    if (iToggle) iToggle.addEventListener("click", () => { invOn = !invOn; sfx.flip(); renderInv(); });
    if (iNext) iNext.addEventListener("click", () => { invIdx = (invIdx + 1) % invSamples.length; invOn = false; renderInv(); });
    renderInv();

    // --- LAB 3: Dokter Kalimat (Hands-On Written Expression Repair!) ---
    const docCases = [
      { parts: ["Port modernization ", "has", " ", "began", " ahead of ", "schedule", "."], chips: [1, 3, 5], errIdx: 3, fix: "begun", opts: ["begun", "begin", "beginning"], exp: "Setelah 'has', wajib V3 ('begun'), bukan V2 ('began')!" },
      { parts: ["Each ", "member state", " must submit ", "their", " annual ", "report", "."], chips: [1, 3, 5], errIdx: 3, fix: "its", opts: ["its", "them", "our"], exp: "'Each member state' itu TUNGGAL (1 negara) → wajib pakai 'its', bukan 'their'!" },
      { parts: ["Experts emphasized ", "both", " planning ", "as well as", " ", "executing", "."], chips: [1, 3, 5], errIdx: 3, fix: "and", opts: ["and", "or", "nor"], exp: "Pasangan jodoh wajib 'both' selalu 'and' (bukan 'as well as')!" },
      { parts: ["The ", "grant", " was divided ", "between", " ten ASEAN ", "nations", "."], chips: [1, 3, 5], errIdx: 3, fix: "among", opts: ["among", "from", "into"], exp: "Untuk lebih dari 2 pihak (10 negara) wajib pakai 'among', bukan 'between'!" },
      { parts: ["The embassy submitted a ", "comprehensively", " ", "report", " on ", "tariffs", "."], chips: [1, 3, 5], errIdx: 1, fix: "comprehensive", opts: ["comprehensive", "comprehension", "comprehend"], exp: "Kata berakhiran -ly dilarang menjelaskan kata benda ('report') → ubah ke kata sifat 'comprehensive'!" },
      { parts: ["The secretariat is ", "committed", " to ", "coordinate", " disaster ", "relief", "."], chips: [1, 3, 5], errIdx: 3, fix: "coordinating", opts: ["coordinating", "coordinated", "coordination"], exp: "Dalam 'committed to', kata 'to' adalah preposisi → wajib diikuti V-ing ('coordinating')!" },
      { parts: ["The ancient parchment ", "was", " ", "tore", " along its lower ", "margin", "."], chips: [1, 3, 5], errIdx: 3, fix: "torn", opts: ["torn", "tear", "tearing"], exp: "Setelah 'was' (pasif), wajib bentuk V3 ('torn'), bukan V2 ('tore')!" },
      { parts: ["", "Despite of", " heavy ", "monsoon", " rain, the summit ", "continued", "."], chips: [1, 3, 5], errIdx: 1, fix: "Despite", opts: ["Despite", "Although", "Because"], exp: "'Despite of' SELALU SALAH! Cukup 'Despite' (tanpa 'of') atau 'In spite of'." },
      { parts: ["The panel insisted that the ", "agency", " ", "publishes", " all ", "data", "."], chips: [1, 3, 5], errIdx: 3, fix: "publish", opts: ["publish", "published", "to publish"], exp: "Subjunctive ('insisted that') mewajibkan V1 polos ('publish') tanpa -s!" },
      { parts: ["The ", "timely", " ", "navigate", " of these ", "measures", " helped everyone."], chips: [1, 3, 5], errIdx: 3, fix: "navigation", opts: ["navigation", "navigating", "navigated"], exp: "Di antara 'The timely' dan 'of' wajib Kata Benda ('navigation'), bukan kata kerja!" },
    ];
    let docIdx = 0;
    let docHealedSet = new Set();
    let docSpotted = false;

    const renderDoc = () => {
      const c = docCases[docIdx];
      const canvas = document.getElementById("docCanvas");
      const dock = document.getElementById("docRepairDock");
      const fb = document.getElementById("docFeedback");
      const scorePill = document.getElementById("docScorePill");
      if (!canvas) return;
      const isHealed = docHealedSet.has(docIdx);
      if (scorePill) scorePill.textContent = `🩺 Disembuhkan: ${docHealedSet.size} / ${docCases.length}`;

      canvas.innerHTML = c.parts
        .map((seg, i) => {
          if (!c.chips.includes(i)) return escapeHtml(seg);
          if (isHealed && i === c.errIdx) {
            return `<span class="doc-chip doc-healed">✓ ${escapeHtml(c.fix)}</span>`;
          }
          const cls = docSpotted && i === c.errIdx ? "doc-chip doc-spotted" : "doc-chip";
          return `<button class="${cls}" data-didx="${i}">${escapeHtml(seg)}</button>`;
        })
        .join("");

      if (isHealed) {
        dock.classList.add("hidden");
        fb.innerHTML = `<span style="color:var(--emerald); font-weight:700;">✅ Sembuh! ${escapeHtml(c.exp)}</span>`;
      } else if (docSpotted) {
        dock.classList.remove("hidden");
        dock.innerHTML = `<span style="font-size:13px; font-weight:700; width:100%; color:var(--text-muted);">Pilih perbaikan yang benar untuk "${escapeHtml(c.parts[c.errIdx])}":</span>` +
          shuffle(c.opts)
            .map((opt) => `<button class="btn btn-outline btn-sm doc-opt-btn" data-opt="${escapeHtml(opt)}">${escapeHtml(opt)}</button>`)
            .join("");
        fb.innerHTML = `<span style="color:var(--primary); font-weight:700;">🎯 Ketemu kata yang salah! Sekarang pilih perbaikannya di atas.</span>`;
        dock.querySelectorAll(".doc-opt-btn").forEach((b) => {
          b.addEventListener("click", () => {
            if (b.dataset.opt === c.fix) {
              docHealedSet.add(docIdx);
              sfx.correct();
              if (docHealedSet.size === docCases.length) launchConfetti();
              renderDoc();
            } else {
              sfx.wrong();
              b.classList.add("btn-danger");
              fb.innerHTML = `<span style="color:var(--rose); font-weight:700;">❌ Belum tepat — coba pilih opsi perbaikan lain!</span>`;
            }
          });
        });
      } else {
        dock.classList.add("hidden");
        fb.innerHTML = `<span style="color:var(--text-muted);">👆 Klik salah satu kata berkotak garis putus yang menurutmu SALAH.</span>`;
      }

      canvas.querySelectorAll(".doc-chip[data-didx]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (isHealed || docSpotted) return;
          const picked = parseInt(btn.dataset.didx, 10);
          if (picked === c.errIdx) {
            docSpotted = true;
            sfx.flip();
            renderDoc();
          } else {
            sfx.wrong();
            btn.classList.add("doc-wrong-pick");
            fb.innerHTML = `<span style="color:var(--amber); font-weight:700;">🤔 Kata "${escapeHtml(c.parts[picked])}" sudah benar! Coba klik kata berkotak lain.</span>`;
          }
        });
      });
    };

    const docNext = document.getElementById("docNextBtn");
    if (docNext) {
      docNext.addEventListener("click", () => {
        docIdx = (docIdx + 1) % docCases.length;
        docSpotted = false;
        renderDoc();
      });
    }
    renderDoc();

    // --- LAB 4: Sakelar Visual Despite/Although & V-ing/V3 ---
    const swPhrase = document.getElementById("swPhraseBtn");
    const swClause = document.getElementById("swClauseBtn");
    const swConnV = document.getElementById("swConnVisual");
    const swConnR = document.getElementById("swConnRule");
    const setConnMode = (isClause) => {
      if (!swConnV) return;
      swPhrase.classList.toggle("active", !isClause);
      swClause.classList.toggle("active", isClause);
      if (!isClause) {
        swConnV.innerHTML = `<span class="xray-verb">Despite / Because of</span> <span class="xray-subj">the heavy rain</span>, talks continued.`;
        swConnR.textContent = "Tidak ada kata kerja setelah titik-titik → pakai Preposisi (Despite / Because of / During).";
      } else {
        swConnV.innerHTML = `<span class="xray-verb">Although / Because</span> <span class="xray-subj">it</span> <span class="word-tile tile-neg" style="padding:2px 8px; font-size:14px;">rained</span> heavily, talks continued.`;
        swConnR.textContent = "Ada Pelaku (it) + Aksi (rained) → wajib pakai Konjungsi (Although / Because / While).";
      }
    };
    if (swPhrase && swClause) {
      swPhrase.addEventListener("click", () => { sfx.flip(); setConnMode(false); });
      swClause.addEventListener("click", () => { sfx.flip(); setConnMode(true); });
      setConnMode(false);
    }

    const swAct = document.getElementById("swActiveBtn");
    const swPas = document.getElementById("swPassiveBtn");
    const swPartV = document.getElementById("swPartVisual");
    const swPartR = document.getElementById("swPartRule");
    const setPartMode = (isPassive) => {
      if (!swPartV) return;
      swAct.classList.toggle("active", !isPassive);
      swPas.classList.toggle("active", isPassive);
      if (!isPassive) {
        swPartV.innerHTML = `<span class="xray-subj">Historians</span> <span class="xray-verb">investigating</span> spice routes <u>uncovered</u> old logs.`;
        swPartR.textContent = "Sejarawan MELAKUKAN aksi ('yang meneliti') → cukup V-ing (tanpa 'are' karena sudah ada 'uncovered').";
      } else {
        swPartV.innerHTML = `<span class="xray-subj">Fossils</span> <span class="xray-verb">unearthed</span> in the quarry <u>belonged</u> to a mammal.`;
        swPartR.textContent = "Fosil DIKENAI aksi ('yang digali') → cukup V3 (tanpa 'were' karena sudah ada 'belonged').";
      }
    };
    if (swAct && swPas) {
      swAct.addEventListener("click", () => { sfx.flip(); setPartMode(false); });
      swPas.addEventListener("click", () => { sfx.flip(); setPartMode(true); });
      setPartMode(false);
    }
  }

  // --------------------------------------------------------------------------
  // 12. Helpers
  // --------------------------------------------------------------------------
  function shuffle(arr) {
    const a = [...arr];
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function groupBy(arr, key) {
    const map = {};
    for (const item of arr) {
      const k = item[key];
      if (!map[k]) map[k] = [];
      map[k].push(item);
    }
    return map;
  }

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // --------------------------------------------------------------------------
  // 13. Event Wiring
  // --------------------------------------------------------------------------
  function initEvents() {
    // Sidebar + Mobile Bottom Tab Bar nav
    document.querySelectorAll(".nav-btn, .mob-nav-btn").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (session && !session.finished && !document.getElementById("view-runner").classList.contains("hidden")) {
          if (session.mode !== "practice") {
            const ok = await askConfirm({
              title: "Keluar dari Simulasi?",
              message: "Simulasi yang belum diselesaikan tidak akan masuk ke riwayat skor.",
              okText: "Ya, Keluar",
              cancelText: "Lanjut Kerjakan",
            });
            if (!ok) return;
          }
          clearInterval(timerInterval);
          session = null;
        }
        showView(btn.dataset.view);
      });
    });

    // Interactive Section Picker Tiles in Smart Practice
    document.querySelectorAll(".sec-tile").forEach((tile) => {
      tile.addEventListener("click", () => {
        const val = tile.dataset.val;
        document.querySelectorAll(".sec-tile").forEach((t) => t.classList.toggle("selected", t === tile));
        const sel = document.getElementById("pracSection");
        if (sel) {
          sel.value = val;
          populateSkillDropdown();
          updatePracticeMatchCount();
        }
      });
    });

    // Theme toggle
    document.getElementById("themeToggleBtn").addEventListener("click", () => {
      applyTheme(state.theme === "dark" ? "light" : "dark");
    });

    // Backup / Restore JSON
    document.getElementById("exportBtn").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `ept-master-backup-${todayKey()}.json`;
      a.click();
      URL.revokeObjectURL(url);
      showToast("💾 Backup JSON berhasil diunduh!");
    });

    document.getElementById("importBtn").addEventListener("click", () => {
      document.getElementById("importFileInput").click();
    });

    document.getElementById("importFileInput").addEventListener("change", (e) => {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const parsed = JSON.parse(reader.result);
          state = Object.assign(defaultState(), parsed);
          saveState();
          applyTheme(state.theme);
          renderDashboard();
          showToast("✅ Progres berhasil dipulihkan!");
        } catch {
          showToast("❌ File JSON tidak valid.", "coral");
        }
      };
      reader.readAsText(file);
    });

    // Dashboard Quick Buttons
    document.getElementById("dashStartSimBtn").addEventListener("click", () => showView("exam"));
    const launchBoosterDrill = () => {
      const boosterPool = [...BANK.structure, ...BANK.written].filter((q) => q.booster);
      const selected = sampleDiverse(boosterPool, 25);
      startSession({
        title: "🚀 Paket Drill Khusus: 6 Pola Target 650+ (25 Soal)",
        mode: "practice",
        questions: selected,
        feedbackMode: "instant",
        durationSeconds: 0,
      });
    };
    document.getElementById("dashBoosterBtn").addEventListener("click", launchBoosterDrill);
    document.getElementById("guideBoosterDrillBtn").addEventListener("click", launchBoosterDrill);
    document.getElementById("dashQuickDrillBtn").addEventListener("click", () => {
      // Mix 4 Listening + 6 Structure + 5 Written + 5 Vocab — all strictly unique families!
      const pool = [
        ...sampleDiverse(BANK.listening.filter((q) => !q.groupId), 4),
        ...sampleDiverse(BANK.structure, 6),
        ...sampleDiverse(BANK.written, 5),
        ...sampleDiverse(BANK.vocab, 5),
      ];
      startSession({ title: "Latihan Cepat Campuran (20 Soal)", mode: "practice", questions: shuffle(pool), feedbackMode: "instant", durationSeconds: 0 });
    });

    const launchWeakDrill = () => {
      if (state.mistakes.length > 0) {
        const qs = sampleDiverse(state.mistakes.map((id) => Q_BY_ID[id]).filter(Boolean), 25, { preferUnseen: false });
        startSession({ title: "Drill Kelemahan & Soal Salah", mode: "practice", questions: qs, feedbackMode: "instant", durationSeconds: 0 });
      } else {
        const qs = sampleDiverse([...BANK.structure, ...BANK.written], 20);
        startSession({ title: "Drill Structure & Written Expression", mode: "practice", questions: qs, feedbackMode: "instant", durationSeconds: 0 });
      }
    };
    document.getElementById("dashWeakDrillBtn").addEventListener("click", launchWeakDrill);
    document.getElementById("practiceWeakestBtn").addEventListener("click", launchWeakDrill);

    // Practice Filter Controls
    document.getElementById("pracSection").addEventListener("change", (e) => {
      document.querySelectorAll(".sec-tile").forEach((t) => t.classList.toggle("selected", t.dataset.val === e.target.value));
      populateSkillDropdown();
      updatePracticeMatchCount();
    });
    ["pracSkill", "pracDiff", "pracStatus"].forEach((id) => {
      document.getElementById(id).addEventListener("change", updatePracticeMatchCount);
    });

    document.getElementById("startPracticeBtn").addEventListener("click", () => {
      const pool = getFilteredPracticePool();
      const cnt = parseInt(document.getElementById("pracCount").value, 10) || 20;
      const feedbackMode = document.getElementById("pracFeedback").value;
      const secVal = document.getElementById("pracSection").value;
      const secLabel = document.getElementById("pracSection").selectedOptions[0].textContent;
      const statusVal = document.getElementById("pracStatus").value;
      let selected;
      if (secVal === "reading") {
        const groups = groupBy(pool, "passageId");
        const orderedP = shuffle(Object.values(groups));
        selected = [];
        for (const g of orderedP) {
          if (selected.length >= cnt) break;
          selected.push(...g.slice(0, cnt - selected.length));
        }
      } else {
        selected = sampleDiverse(pool, cnt, { preferUnseen: statusVal === "unseen" });
        if (document.getElementById("pracDiff").value === "progressive") {
          const rank = { easy: 1, medium: 2, hard: 3 };
          selected.sort((a, b) => (rank[a.difficulty] || 2) - (rank[b.difficulty] || 2));
        }
      }
      startSession({
        title: `Latihan: ${secLabel}`,
        mode: "practice",
        questions: selected,
        feedbackMode,
        durationSeconds: 0,
      });
    });

    document.querySelectorAll(".quick-sec-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const sec = btn.dataset.sec;
        const cnt = sec === "reading" ? 16 : 20;
        let selected;
        if (sec === "reading") {
          const groups = shuffle(Object.values(groupBy(BANK.reading, "passageId")));
          selected = [];
          for (const g of groups) {
            if (selected.length >= cnt) break;
            selected.push(...g.slice(0, cnt - selected.length));
          }
        } else {
          selected = sampleDiverse(BANK[sec], cnt);
        }
        startSession({
          title: `Latihan Cepat: ${sec.toUpperCase()}`,
          mode: "practice",
          questions: selected,
          feedbackMode: "instant",
          durationSeconds: 0,
        });
      });
    });

    // Exam Simulations
    document.getElementById("startFullExamBtn").addEventListener("click", () => {
      const qs = buildExamQuestions(50, 15, 25, 50);
      startSession({
        title: "Full EPT / TOEFL ITP Simulation (140 Soal)",
        mode: "Full EPT",
        questions: qs,
        feedbackMode: "end",
        durationSeconds: 115 * 60,
      });
    });

    document.getElementById("startMiniExamBtn").addEventListener("click", () => {
      const qs = buildExamQuestions(12, 5, 6, 12);
      startSession({
        title: "Mini EPT Simulation (35 Soal)",
        mode: "Mini EPT",
        questions: qs,
        feedbackMode: "end",
        durationSeconds: 30 * 60,
      });
    });

    document.getElementById("startBlitzBtn").addEventListener("click", () => {
      const qs = shuffle([
        ...sampleDiverse(BANK.structure, 8),
        ...sampleDiverse(BANK.written, 7),
      ]);
      startSession({
        title: "🔥 Grammar Speed Blitz (15 Soal • 5 Menit)",
        mode: "Speed Blitz",
        questions: qs,
        feedbackMode: "instant",
        durationSeconds: 5 * 60,
      });
    });

    const itpReadBtn = document.getElementById("startItpReadingBtn");
    if (itpReadBtn) {
      itpReadBtn.addEventListener("click", () => {
        const qs = BANK.reading.filter((q) => q.itpAuthentic);
        startSession({
          title: "📖 Reading ITP Authentic Drill (50 Soal • 55 Menit)",
          mode: "ITP Reading Drill",
          questions: qs,
          feedbackMode: "end",
          durationSeconds: 55 * 60,
        });
      });
    }

    const itpStructBtn = document.getElementById("startItpStructureBtn");
    if (itpStructBtn) {
      itpStructBtn.addEventListener("click", () => {
        const qs = [
          ...BANK.structure.filter((q) => q.itpAuthentic),
          ...BANK.written.filter((q) => q.itpAuthentic),
        ];
        startSession({
          title: "✍️ Structure & WE ITP Authentic Drill (40 Soal • 25 Menit)",
          mode: "ITP Section 2 Drill",
          questions: qs,
          feedbackMode: "end",
          durationSeconds: 25 * 60,
        });
      });
    }

    // Dashboard Goal & Exam Countdown Controls
    document.getElementById("goalScoreSelect").addEventListener("change", (e) => {
      state.goals.targetScore = parseInt(e.target.value, 10) || 550;
      saveState();
      renderDashboard();
    });
    document.getElementById("goalDailySelect").addEventListener("change", (e) => {
      state.goals.dailyTarget = parseInt(e.target.value, 10) || 30;
      saveState();
      renderDashboard();
    });
    document.getElementById("goalExamDate").addEventListener("change", (e) => {
      state.goals.examDate = e.target.value || "";
      saveState();
      renderDashboard();
    });

    // Personal Note Toggle & Auto-Save
    document.getElementById("noteToggleBtn").addEventListener("click", () => {
      const box = document.getElementById("noteBox");
      box.classList.toggle("hidden");
      if (!box.classList.contains("hidden")) {
        document.getElementById("noteTextarea").focus();
      }
    });
    document.getElementById("noteTextarea").addEventListener("input", (e) => {
      if (!session) return;
      const q = session.questions[session.index];
      if (!state.notes) state.notes = {};
      const val = e.target.value.trim();
      if (val) state.notes[q.id] = val;
      else delete state.notes[q.id];
      saveState();
      document.getElementById("noteSavedStatus").textContent = "✓ Tersimpan";
      const btn = document.getElementById("noteToggleBtn");
      btn.textContent = val ? "📝 Catatan ✓" : "📝 Catatan";
    });

    // Notes Tab in Mistakes View
    document.getElementById("tabNotesBtn").addEventListener("click", () => {
      mistakeTab = "notes";
      renderMistakesView();
    });

    // Flashcards SRS Controls
    document.getElementById("fcCategorySelect").addEventListener("change", rebuildFlashcardDeck);
    document.getElementById("fcCard").addEventListener("click", (e) => {
      if (e.target.closest("#fcSpeakBtn")) return;
      sfx.flip();
      document.getElementById("fcCard").classList.toggle("flipped");
    });
    document.getElementById("fcSpeakBtn").addEventListener("click", (e) => {
      e.stopPropagation();
      if (!fcDeck.length) return;
      const word = fcDeck[fcIndex].term.split("(")[0].trim();
      audioEngine.playFallback([{ speaker: "Woman", text: word }], 0.95);
    });
    document.getElementById("fcRateAgain").addEventListener("click", () => rateFlashcard("again"));
    document.getElementById("fcRateGood").addEventListener("click", () => rateFlashcard("good"));
    document.getElementById("fcRateMaster").addEventListener("click", () => rateFlashcard("mastered"));
    document.getElementById("fcShuffleBtn").addEventListener("click", () => {
      fcDeck = shuffle(fcDeck);
      fcIndex = 0;
      renderFlashcard();
    });

    // Interactive Guide Tabs & Search Materi
    document.querySelectorAll(".guide-tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.dataset.gtab;
        document.getElementById("guideSearchInput").value = "";
        document.getElementById("guideSearchResults").classList.add("hidden");
        document.querySelectorAll(".guide-tab-btn").forEach((b) => b.classList.toggle("active", b === btn));
        document.querySelectorAll(".guide-pane").forEach((p) => p.classList.toggle("hidden", p.id !== `gtab-${target}`));
      });
    });

    document.getElementById("guideSearchInput").addEventListener("input", (e) => {
      const q = e.target.value.trim().toLowerCase();
      const resBox = document.getElementById("guideSearchResults");
      if (!q) {
        resBox.classList.add("hidden");
        const activeTab = document.querySelector(".guide-tab-btn.active");
        const target = activeTab ? activeTab.dataset.gtab : "zero";
        document.querySelectorAll(".guide-pane").forEach((p) => p.classList.toggle("hidden", p.id !== `gtab-${target}`));
        return;
      }
      document.querySelectorAll(".guide-pane").forEach((p) => p.classList.add("hidden"));
      const matches = LESSONS.filter(
        (l) =>
          l.title.toLowerCase().includes(q) ||
          l.simple.toLowerCase().includes(q) ||
          l.formula.toLowerCase().includes(q) ||
          l.skills.some((s) => s.toLowerCase().includes(q))
      );
      resBox.classList.remove("hidden");
      if (!matches.length) {
        resBox.innerHTML = `<div class="card"><p class="page-desc" style="text-align:center;">Tidak ditemukan materi untuk "${escapeHtml(q)}".</p></div>`;
      } else {
        resBox.innerHTML = matches.map((les, i) => renderLessonCardHtml(les, i, true)).join("");
        wireDynamicDrillButtons(resBox);
      }
    });

    // Lesson Modal & Sync Modal close handlers
    document.getElementById("closeLessonModalBtn").addEventListener("click", closeLessonModal);
    document.getElementById("lessonModal").addEventListener("click", (e) => {
      if (e.target.id === "lessonModal") closeLessonModal();
    });

    const syncModal = document.getElementById("syncModal");
    const openSyncModal = () => {
      const cfg = loadGistCfg();
      document.getElementById("syncTokenInput").value = cfg.token || "";
      document.getElementById("syncGistIdInput").value = cfg.gistId || "";
      updateSyncIndicators(false);
      syncModal.classList.remove("hidden");
    };
    const closeSyncModal = () => syncModal.classList.add("hidden");
    document.getElementById("openSyncBtn").addEventListener("click", openSyncModal);
    document.getElementById("closeSyncModalBtn").addEventListener("click", closeSyncModal);
    syncModal.addEventListener("click", (e) => {
      if (e.target === syncModal) closeSyncModal();
    });
    document.getElementById("syncNowBtn").addEventListener("click", async () => {
      const tok = document.getElementById("syncTokenInput").value.trim();
      const gid = document.getElementById("syncGistIdInput").value.trim();
      const ok = await syncWithGist({ silent: false, tokenOverride: tok, gistIdOverride: gid });
      if (ok) closeSyncModal();
    });
    document.getElementById("syncDisconnectBtn").addEventListener("click", async () => {
      const ok = await askConfirm({
        title: "Putuskan Cloud Sync?",
        message: "Cloud Sync di perangkat ini akan diputuskan, tapi semua progres lokalmu tetap aman.",
        okText: "Putuskan",
        cancelText: "Batal",
      });
      if (!ok) return;
      saveGistCfg({ token: "", gistId: "", lastSyncAt: "" });
      document.getElementById("syncTokenInput").value = "";
      document.getElementById("syncGistIdInput").value = "";
      showToast("Cloud Sync diputuskan", "coral");
    });

    // SFX Toggle
    const sfxBtn = document.getElementById("sfxToggleBtn");
    const syncSfxBtn = () => {
      if (!sfxBtn) return;
      sfxBtn.textContent = state.sfx === false ? "🔇" : "🔊";
    };
    syncSfxBtn();
    if (sfxBtn) {
      sfxBtn.addEventListener("click", () => {
        state.sfx = state.sfx === false ? true : false;
        saveState();
        syncSfxBtn();
        if (state.sfx) sfx.correct();
        showToast(state.sfx ? "🔊 Efek suara aktif" : "🔇 Efek suara dimatikan");
      });
    }

    // Zen Focus Mode & Font Size Switcher in Runner
    const zenBtn = document.getElementById("zenModeBtn");
    if (zenBtn) {
      zenBtn.addEventListener("click", () => {
        const on = document.body.classList.toggle("zen-mode");
        zenBtn.textContent = on ? "↩ Keluar Fokus" : "🧘 Fokus";
        showToast(on ? "🧘 Mode Fokus aktif — bebas gangguan!" : "Mode normal kembali");
      });
    }
    const fontBtn = document.getElementById("fontSizeBtn");
    const fontModes = ["", "font-lg", "font-sm"];
    let fontIdx = 0;
    if (fontBtn) {
      fontBtn.addEventListener("click", () => {
        const runnerEl = document.getElementById("view-runner");
        if (!runnerEl) return;
        runnerEl.classList.remove("font-lg", "font-sm");
        fontIdx = (fontIdx + 1) % fontModes.length;
        if (fontModes[fontIdx]) runnerEl.classList.add(fontModes[fontIdx]);
        const labels = ["Normal", "Besar", "Ringkas"];
        showToast(`🔤 Ukuran teks: ${labels[fontIdx]}`);
      });
    }

    // Mobile Reading Split-Tab Switcher
    const mrtP = document.getElementById("mrtPassageBtn");
    const mrtQ = document.getElementById("mrtQuestionBtn");
    if (mrtP && mrtQ) {
      mrtP.addEventListener("click", () => {
        const l = document.getElementById("runnerLayout");
        l.classList.add("mob-show-passage");
        l.classList.remove("mob-show-question");
        mrtP.classList.add("active");
        mrtQ.classList.remove("active");
      });
      mrtQ.addEventListener("click", () => {
        const l = document.getElementById("runnerLayout");
        l.classList.add("mob-show-question");
        l.classList.remove("mob-show-passage");
        mrtQ.classList.add("active");
        mrtP.classList.remove("active");
      });
    }

    // Spotlight Command Palette (Ctrl + K)
    const cmdModal = document.getElementById("cmdModal");
    const cmdInput = document.getElementById("cmdInput");
    const cmdResults = document.getElementById("cmdResults");

    const buildCmdActions = () => {
      const quick = [
        { label: "🚀 Drill 6 Pola Target 650+ (25 Soal)", tag: "Latihan", run: () => document.getElementById("dashBoosterBtn").click() },
        { label: "🏆 Full EPT Simulation (140 Soal • 115 Menit)", tag: "Ujian", run: () => document.getElementById("startFullExamBtn").click() },
        { label: "⚡ Mini EPT Express (35 Soal • 30 Menit)", tag: "Ujian", run: () => document.getElementById("startMiniExamBtn").click() },
        { label: "🔥 Grammar Speed Blitz (15 Soal • 5 Menit)", tag: "Blitz", run: () => document.getElementById("startBlitzBtn").click() },
        { label: "🃏 Buka Flashcard 3D Vocab & Idioms", tag: "Vocab", run: () => showView("flashcards") },
        { label: "📌 Buka Bank Salah, Bookmark & Catatan", tag: "Review", run: () => showView("mistakes") },
        { label: "☁️ Buka Cloud Sync (GitHub Gist)", tag: "Sync", run: () => document.getElementById("openSyncBtn").click() },
        { label: "🌙 Ganti Mode Gelap / Terang", tag: "Tema", run: () => document.getElementById("themeToggleBtn").click() },
      ];
      const lesItems = LESSONS.map((l) => ({
        label: `📘 Materi: ${l.title}`,
        tag: l.section.toUpperCase(),
        run: () => openLessonModal(l.id),
      }));
      return [...quick, ...lesItems];
    };

    const renderCmdList = (qStr = "") => {
      const q = qStr.trim().toLowerCase();
      const all = buildCmdActions();
      const filtered = q ? all.filter((x) => x.label.toLowerCase().includes(q) || x.tag.toLowerCase().includes(q)) : all.slice(0, 10);
      if (!filtered.length) {
        cmdResults.innerHTML = `<div style="padding:16px; text-align:center; color:var(--text-muted); font-size:13.5px;">Tidak ada hasil untuk "${escapeHtml(q)}"</div>`;
        return;
      }
      cmdResults.innerHTML = filtered
        .slice(0, 14)
        .map((it, i) => `<button class="cmd-item" data-cidx="${i}"><span>${escapeHtml(it.label)}</span><span class="cmd-kbd">${escapeHtml(it.tag)}</span></button>`)
        .join("");
      cmdResults.querySelectorAll(".cmd-item").forEach((b) => {
        b.addEventListener("click", () => {
          closeCmd();
          filtered[parseInt(b.dataset.cidx, 10)].run();
        });
      });
    };

    const openCmd = () => {
      cmdModal.classList.remove("hidden");
      cmdInput.value = "";
      renderCmdList("");
      setTimeout(() => cmdInput.focus(), 20);
    };
    const closeCmd = () => cmdModal.classList.add("hidden");

    document.getElementById("openCmdBtn").addEventListener("click", openCmd);
    cmdInput.addEventListener("input", (e) => renderCmdList(e.target.value));
    cmdModal.addEventListener("click", (e) => {
      if (e.target === cmdModal) closeCmd();
    });

    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        if (cmdModal.classList.contains("hidden")) openCmd();
        else closeCmd();
      }
      if (e.key === "Escape") {
        closeCmd();
        closeLessonModal();
        closeSyncModal();
      }
    });

    // Interactive Mini-Quizzes inside "Mulai Dari Nol" Guide Tab
    document.querySelectorAll(".mini-quiz").forEach((box) => {
      const correct = box.dataset.ans;
      const exp = box.dataset.exp;
      const resEl = box.nextElementSibling;
      box.querySelectorAll(".mq-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
          const chosen = btn.dataset.choice;
          box.querySelectorAll(".mq-btn").forEach((b) => {
            b.classList.remove("btn-emerald", "btn-danger", "btn-outline");
            if (b.dataset.choice === correct) b.classList.add("btn-emerald");
            else if (b === btn && chosen !== correct) b.classList.add("btn-danger");
            else b.classList.add("btn-outline");
          });
          if (resEl) {
            resEl.innerHTML =
              chosen === correct
                ? `<span style="color:var(--emerald); font-weight:700;">✅ ${escapeHtml(exp)}</span>`
                : `<span style="color:var(--rose); font-weight:700;">❌ Hampir! Jawaban yang tepat adalah ${correct}.</span> <span style="color:var(--text);">${escapeHtml(exp)}</span>`;
          }
        });
      });
    });

    const begBtn = document.getElementById("startBeginnerEasyBtn");
    if (begBtn) {
      begBtn.addEventListener("click", () => {
        const easyPool = [...BANK.structure, ...BANK.written].filter((q) => q.difficulty === "easy");
        startSession({
          title: "🌱 Latihan Pemula — Level Easy (10 Soal)",
          mode: "practice",
          questions: sampleDiverse(easyPool, 10),
          feedbackMode: "instant",
          durationSeconds: 0,
        });
      });
    }

    document.getElementById("testVoiceBtn").addEventListener("click", () => {
      const sample = BANK.listening.find((q) => q.audioFile) || BANK.listening[0];
      audioEngine.playItem(sample, 1.0);
    });

    // Runner Controls
    document.getElementById("exitRunnerBtn").addEventListener("click", async () => {
      if (session && !session.finished && session.mode !== "practice") {
        const ok = await askConfirm({
          title: "Keluar dari Simulasi?",
          message: "Simulasi yang belum dinilai tidak akan dihitung ke dalam riwayat skor.",
          okText: "Ya, Keluar",
          cancelText: "Lanjut Kerjakan",
        });
        if (!ok) return;
      }
      clearInterval(timerInterval);
      session = null;
      showView("dashboard");
    });

    document.getElementById("finishSessionBtn").addEventListener("click", async () => {
      if (!session) return;
      const unanswered = session.questions.length - Object.keys(session.answers).length;
      if (unanswered > 0) {
        const ok = await askConfirm({
          title: "Selesaikan & Nilai Sekarang?",
          message: `Masih ada ${unanswered} soal yang belum dijawab. Yakin ingin mengakhiri sesi sekarang?`,
          okText: "✓ Ya, Nilai Sekarang",
          cancelText: "Kembali ke Soal",
          okClass: "btn-emerald",
        });
        if (!ok) return;
      }
      finishSession();
    });

    document.getElementById("prevQBtn").addEventListener("click", () => {
      if (session && session.index > 0) {
        session.navDir = "prev";
        session.index -= 1;
        renderCurrentQuestion();
      }
    });

    document.getElementById("nextQBtn").addEventListener("click", () => {
      if (!session) return;
      if (session.index < session.questions.length - 1) {
        session.navDir = "next";
        session.index += 1;
        renderCurrentQuestion();
      } else {
        document.getElementById("finishSessionBtn").click();
      }
    });

    // Smart Recommendation CTA
    const recBtn = document.getElementById("recActionBtn");
    if (recBtn) {
      recBtn.addEventListener("click", () => {
        if (typeof recActionHandler === "function") recActionHandler();
      });
    }

    // Mobile Slide-Up Question Map Sheet
    const mobSheet = document.getElementById("mobileNavSheet");
    const openMobBtn = document.getElementById("openMobileMapBtn");
    const closeMobBtn = document.getElementById("closeMobileMapBtn");
    if (openMobBtn && mobSheet) {
      openMobBtn.addEventListener("click", () => mobSheet.classList.remove("hidden"));
    }
    if (closeMobBtn && mobSheet) {
      closeMobBtn.addEventListener("click", () => mobSheet.classList.add("hidden"));
    }
    if (mobSheet) {
      mobSheet.addEventListener("click", (e) => {
        if (e.target === mobSheet) mobSheet.classList.add("hidden");
      });
    }

    // Touch Swipe Gestures (Left/Right) on Question Card & 3D Flashcards
    function bindHorizontalSwipe(el, onSwipeLeft, onSwipeRight) {
      if (!el) return;
      let startX = 0, startY = 0;
      el.addEventListener("touchstart", (e) => {
        if (e.touches.length !== 1) return;
        startX = e.touches[0].clientX;
        startY = e.touches[0].clientY;
      }, { passive: true });
      el.addEventListener("touchend", (e) => {
        if (!e.changedTouches.length) return;
        const dx = e.changedTouches[0].clientX - startX;
        const dy = e.changedTouches[0].clientY - startY;
        if (Math.abs(dx) > 65 && Math.abs(dx) > Math.abs(dy) * 1.5) {
          if (dx < 0) onSwipeLeft();
          else onSwipeRight();
        }
      }, { passive: true });
    }

    bindHorizontalSwipe(
      document.getElementById("questionCard"),
      () => { if (session && session.index < session.questions.length - 1) document.getElementById("nextQBtn").click(); },
      () => { if (session && session.index > 0) document.getElementById("prevQBtn").click(); }
    );
    bindHorizontalSwipe(
      document.getElementById("fcCard"),
      () => rateFlashcard("good"),
      () => rateFlashcard("again")
    );

    document.getElementById("flagBtn").addEventListener("click", () => {
      if (!session) return;
      if (session.flags.has(session.index)) session.flags.delete(session.index);
      else session.flags.add(session.index);
      renderCurrentQuestion();
    });

    document.getElementById("bookmarkBtn").addEventListener("click", () => {
      if (!session) return;
      const q = session.questions[session.index];
      if (state.bookmarks.includes(q.id)) {
        state.bookmarks = state.bookmarks.filter((id) => id !== q.id);
        showToast("Bookmark dihapus", "coral");
      } else {
        state.bookmarks.unshift(q.id);
        showToast("⭐ Disimpan ke Bookmark!");
      }
      saveState();
      renderCurrentQuestion();
    });

    // Audio Controls
    document.getElementById("playAudioBtn").addEventListener("click", () => {
      if (!session) return;
      const q = session.questions[session.index];
      const rate = document.getElementById("audioSpeed").value;
      if (q) audioEngine.playItem(q, rate);
    });
    document.getElementById("stopAudioBtn").addEventListener("click", () => audioEngine.stop());
    document.getElementById("audioSpeed").addEventListener("change", (e) => {
      audioEngine.setRate(e.target.value);
    });
    document.getElementById("audioSeekBar").addEventListener("input", (e) => {
      audioEngine.seek(parseFloat(e.target.value));
    });
    document.getElementById("toggleTranscriptBtn").addEventListener("click", () => {
      const box = document.getElementById("transcriptBox");
      const btn = document.getElementById("toggleTranscriptBtn");
      const hidden = box.classList.toggle("hidden");
      btn.textContent = hidden ? "📄 Lihat Transkrip" : "🙈 Sembunyikan Transkrip";
    });

    // Summary Review Filter
    document.getElementById("filterReviewAll").addEventListener("click", () => renderSummaryReview(false));
    document.getElementById("filterReviewWrong").addEventListener("click", () => renderSummaryReview(true));
    document.getElementById("backToDashBtn").addEventListener("click", () => showView("dashboard"));

    // Mistakes View
    document.getElementById("tabMistakesBtn").addEventListener("click", () => {
      mistakeTab = "mistakes";
      renderMistakesView();
    });
    document.getElementById("tabBookmarksBtn").addEventListener("click", () => {
      mistakeTab = "bookmarks";
      renderMistakesView();
    });
    document.getElementById("mistakeSearch").addEventListener("input", renderMistakesView);
    document.getElementById("drillAllMistakesBtn").addEventListener("click", () => {
      const qs = shuffle(state.mistakes.map((id) => Q_BY_ID[id]).filter(Boolean));
      startSession({ title: "Review Semua Soal Salah", mode: "practice", questions: qs, feedbackMode: "instant", durationSeconds: 0 });
    });
    document.getElementById("drillAllBookmarksBtn").addEventListener("click", () => {
      const qs = shuffle(state.bookmarks.map((id) => Q_BY_ID[id]).filter(Boolean));
      startSession({ title: "Latihan Soal Bookmark", mode: "practice", questions: qs, feedbackMode: "instant", durationSeconds: 0 });
    });

    // Keyboard Shortcuts in Runner & Flashcards
    document.addEventListener("keydown", (e) => {
      if (["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName)) return;

      // Flashcards shortcuts
      if (!document.getElementById("view-flashcards").classList.contains("hidden")) {
        if (e.code === "Space") {
          e.preventDefault();
          document.getElementById("fcCard").classList.toggle("flipped");
        } else if (e.key === "1") rateFlashcard("again");
        else if (e.key === "2") rateFlashcard("good");
        else if (e.key === "3") rateFlashcard("mastered");
        return;
      }

      if (!session || session.finished || document.getElementById("view-runner").classList.contains("hidden")) return;

      const key = e.key.toLowerCase();
      if (["a", "b", "c", "d"].includes(key)) {
        selectOption("abcd".indexOf(key));
      } else if (["1", "2", "3", "4"].includes(key)) {
        selectOption(parseInt(key, 10) - 1);
      } else if (e.key === "ArrowRight" || e.key === "Enter") {
        e.preventDefault();
        document.getElementById("nextQBtn").click();
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        document.getElementById("prevQBtn").click();
      } else if (key === "f") {
        document.getElementById("flagBtn").click();
      } else if (e.code === "Space") {
        const q = session.questions[session.index];
        if (q && q.section === "listening") {
          e.preventDefault();
          document.getElementById("playAudioBtn").click();
        }
      }
    });
  }

  // --------------------------------------------------------------------------
  // 14. Boot
  // --------------------------------------------------------------------------
  function boot() {
    applyTheme(state.theme || "light");
    document.getElementById("cntListening").textContent = BANK.listening.length.toLocaleString("id-ID");
    const cStr = document.getElementById("cntStruct");
    if (cStr) cStr.textContent = BANK.structure.length.toLocaleString("id-ID");
    document.getElementById("cntSwe").textContent = BANK.written.length.toLocaleString("id-ID");
    const cRd = document.getElementById("cntRead");
    if (cRd) cRd.textContent = BANK.reading.length.toLocaleString("id-ID");
    document.getElementById("cntRdVoc").textContent = BANK.vocab.length.toLocaleString("id-ID");
    populateSkillDropdown();
    renderAllGuideLessons();
    initGrammarLab();
    initEvents();
    renderDashboard();
    updateSyncIndicators(false);
    // Auto-pull & merge silently on startup if Cloud Sync is connected
    const cfg = loadGistCfg();
    if (cfg.token && cfg.gistId) {
      syncWithGist({ silent: true });
    }
  }

  boot();
})();
