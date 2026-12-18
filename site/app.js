/* ============================================================================
 * Philosophy of Mathematics — Triptych State, Audio Player & Keyboard Engine
 * Pure Vanilla JS · Zero external dependencies · Touch + Keyboard + Fine Pointer
 * ============================================================================ */
(function () {
  "use strict";

  const VOL_ORDER = ["vol1", "vol2", "vol3"];
  const VOL_SLUGS = {
    vol1: "conjecture",
    vol2: "theory-building",
    vol3: "intuition",
  };
  const SLUG_TO_VOL = {
    conjecture: "vol1",
    "theory-building": "vol2",
    intuition: "vol3",
  };
  const RING_CIRC = 69.115; // 2 * pi * 11

  const stage = document.getElementById("triptych-stage");
  if (!stage) return;

  const cards = Array.from(stage.querySelectorAll(".monolith"));
  const cardByVol = {};
  const rectsByVol = {};
  cards.forEach((c) => {
    const v = c.dataset.vol;
    cardByVol[v] = c;
    rectsByVol[v] = c.getBoundingClientRect();
  });

  const toastEl = document.getElementById("toast");
  const fineHoverQuery = window.matchMedia("(hover: hover) and (pointer: fine)");
  const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

  const bibtexNode = document.getElementById("bibtex-data");
  const BIBTEX = bibtexNode ? JSON.parse(bibtexNode.textContent) : {};

  let hoveredVol = null;
  let pinnedVol = null;
  let activeAudioVol = null;
  let toastTimer = null;

  function showToast(message) {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.dataset.visible = "true";
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toastEl.dataset.visible = "false";
    }, 2400);
  }

  function syncStageState() {
    const active = pinnedVol || hoveredVol || null;
    if (active) {
      stage.dataset.active = active;
      document.body.dataset.activeVol = active;
    } else {
      delete stage.dataset.active;
      delete document.body.dataset.activeVol;
    }
    if (pinnedVol) {
      stage.dataset.pinned = pinnedVol;
    } else {
      delete stage.dataset.pinned;
    }
    cards.forEach((c) => {
      const v = c.dataset.vol;
      const isPinned = pinnedVol === v;
      c.dataset.pinned = isPinned ? "true" : "false";
      c.setAttribute("aria-expanded", active === v ? "true" : "false");
    });
  }

  function setSyllabusOpen(vol, open) {
    const card = cardByVol[vol];
    if (!card) return;
    const drawer = card.querySelector(".syllabus-drawer");
    const toggle = card.querySelector(".syllabus-toggle");
    if (drawer) drawer.dataset.open = open ? "true" : "false";
    if (toggle) toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }

  function pinVolume(vol, opts) {
    const options = opts || {};
    if (!cardByVol[vol]) return;
    pinnedVol = vol;
    VOL_ORDER.forEach((v) => setSyllabusOpen(v, v === vol && options.openSyllabus !== false));
    syncStageState();
    if (options.updateHash !== false) {
      const targetHash = "#" + VOL_SLUGS[vol];
      if (window.location.hash !== targetHash) {
        history.replaceState(null, "", targetHash);
      }
    }
    if (options.scrollIntoView) {
      cardByVol[vol].scrollIntoView({
        behavior: reducedMotionQuery.matches ? "auto" : "smooth",
        block: "nearest",
      });
    }
  }

  function unpinVolume(opts) {
    const options = opts || {};
    pinnedVol = null;
    VOL_ORDER.forEach((v) => setSyllabusOpen(v, false));
    if (options.clearHover) hoveredVol = null;
    syncStageState();
    if (options.updateHash !== false && window.location.hash) {
      history.replaceState(null, "", window.location.pathname + window.location.search);
    }
  }

  /* Cache rects cleanly for zero-thrash pointer tracking */
  if (typeof ResizeObserver !== "undefined") {
    const ro = new ResizeObserver((entries) => {
      for (const entry of entries) {
        const vol = entry.target.dataset.vol;
        if (vol) rectsByVol[vol] = entry.target.getBoundingClientRect();
      }
    });
    cards.forEach((c) => ro.observe(c));
  }
  window.addEventListener("resize", () => {
    cards.forEach((c) => {
      rectsByVol[c.dataset.vol] = c.getBoundingClientRect();
    });
  }, { passive: true });

  /* Clear any stuck press affordances */
  let pressedEl = null;
  function clearPressed() {
    if (pressedEl) {
      pressedEl.classList.remove("is-pressed");
      pressedEl = null;
    }
  }
  window.addEventListener("pointerup", clearPressed, { passive: true });
  window.addEventListener("mouseup", clearPressed, { passive: true });
  window.addEventListener("pointercancel", clearPressed, { passive: true });
  window.addEventListener("blur", clearPressed, { passive: true });

  /* Per-monolith pointer, press, click, and focus handlers */
  cards.forEach((card) => {
    const vol = card.dataset.vol;

    card.addEventListener("pointerenter", (e) => {
      if (e.pointerType !== "mouse" && e.pointerType !== "pen") return;
      if (!fineHoverQuery.matches) return;
      rectsByVol[vol] = card.getBoundingClientRect();
      hoveredVol = vol;
      if (!pinnedVol) syncStageState();
    });

    card.addEventListener("pointerleave", (e) => {
      if (e.pointerType !== "mouse" && e.pointerType !== "pen") return;
      if (hoveredVol === vol) {
        hoveredVol = null;
        if (!pinnedVol) syncStageState();
      }
      card.style.setProperty("--rx", "0deg");
      card.style.setProperty("--ry", "0deg");
    });

    card.addEventListener("pointermove", (e) => {
      if (e.pointerType !== "mouse" && e.pointerType !== "pen") return;
      if (!fineHoverQuery.matches) return;
      const rect = card.getBoundingClientRect();
      rectsByVol[vol] = rect;
      if (rect.width <= 0 || rect.height <= 0) return;
      const nx = Math.max(0, Math.min(1, (e.clientX - rect.left) / rect.width));
      const ny = Math.max(0, Math.min(1, (e.clientY - rect.top) / rect.height));
      card.style.setProperty("--px", (nx * 100).toFixed(2) + "%");
      card.style.setProperty("--py", (ny * 100).toFixed(2) + "%");
      if (!reducedMotionQuery.matches && pinnedVol !== vol) {
        const rx = (0.5 - ny) * 4.4; // clamped +/- 2.2 deg
        const ry = (nx - 0.5) * 4.8; // clamped +/- 2.4 deg
        card.style.setProperty("--rx", rx.toFixed(2) + "deg");
        card.style.setProperty("--ry", ry.toFixed(2) + "deg");
      } else {
        card.style.setProperty("--rx", "0deg");
        card.style.setProperty("--ry", "0deg");
      }
    }, { passive: true });

    card.addEventListener("focusin", () => {
      if (!pinnedVol && !hoveredVol) {
        hoveredVol = vol;
        syncStageState();
      }
    });

    card.addEventListener("focusout", (e) => {
      if (!pinnedVol && !card.contains(e.relatedTarget) && hoveredVol === vol) {
        hoveredVol = null;
        syncStageState();
      }
    });

    /* Immediate mechanical mousedown / pointerdown feedback (< 16ms) */
    function handlePressStart(e) {
      if (e.button !== undefined && e.button !== 0) return;
      const ctrl = e.target.closest("a, button, input");
      clearPressed();
      pressedEl = ctrl && card.contains(ctrl) ? ctrl : card;
      pressedEl.classList.add("is-pressed");
    }
    card.addEventListener("pointerdown", handlePressStart, { passive: true });
    card.addEventListener("mousedown", handlePressStart, { passive: true });

    /* Click / Tap pinning with mobile single-tap expansion safety */
    card.addEventListener("click", (e) => {
      const hitUnpin = e.target.closest(".unpin-btn");
      if (hitUnpin) {
        e.stopPropagation();
        unpinVolume({ clearHover: true });
        return;
      }

      const hitSyllabus = e.target.closest(".syllabus-toggle");
      if (hitSyllabus) {
        e.stopPropagation();
        const drawer = card.querySelector(".syllabus-drawer");
        const isOpen = drawer && drawer.dataset.open === "true";
        if (pinnedVol !== vol) {
          pinVolume(vol, { openSyllabus: true });
        } else {
          setSyllabusOpen(vol, !isOpen);
        }
        return;
      }

      const hitCite = e.target.closest(".cite-vol-btn");
      if (hitCite) {
        e.stopPropagation();
        copyText(BIBTEX[vol] || "", "BibTeX copied — " + (VOL_SLUGS[vol] || vol));
        return;
      }

      const hitControl = e.target.closest("a, button, input, .audio-strip, .syllabus-drawer");
      if (!fineHoverQuery.matches && stage.dataset.active !== vol) {
        // First tap on a collapsed card on touch devices expands/pins instead of triggering links
        if (hitControl && e.target.closest("a")) {
          e.preventDefault();
        }
        pinVolume(vol, { scrollIntoView: true, openSyllabus: false });
        return;
      }
      if (hitControl) {
        return;
      }
      if (pinnedVol === vol) {
        return;
      }
      pinVolume(vol, { scrollIntoView: !fineHoverQuery.matches });
    });

    /* Enter / Space activates focused monolith */
    card.addEventListener("keydown", (e) => {
      if (e.target !== card) return;
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        if (pinnedVol === vol) {
          unpinVolume();
        } else {
          pinVolume(vol);
        }
      }
    });
  });

  /* Click outside any monolith unpins */
  document.addEventListener("click", (e) => {
    if (!pinnedVol) return;
    if (e.target.closest(".monolith") || e.target.closest(".whisper-link")) return;
    unpinVolume({ clearHover: true });
  });

  /* Keyboard shortcuts: 1-3, ArrowLeft/ArrowRight, Escape */
  document.addEventListener("keydown", (e) => {
    const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : "";
    if (tag === "input" || tag === "textarea" || tag === "select") return;
    if (e.metaKey || e.ctrlKey || e.altKey) return;

    if (e.key === "Escape") {
      if (pinnedVol || hoveredVol) {
        e.preventDefault();
        unpinVolume({ clearHover: true });
      }
      return;
    }
    if (e.key === "1" || e.key === "2" || e.key === "3") {
      const vol = VOL_ORDER[Number(e.key) - 1];
      e.preventDefault();
      pinVolume(vol);
      cardByVol[vol].focus();
      return;
    }
    if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
      const current = pinnedVol || hoveredVol;
      if (!current) return;
      e.preventDefault();
      const idx = VOL_ORDER.indexOf(current);
      const nextIdx = (idx + (e.key === "ArrowRight" ? 1 : -1) + VOL_ORDER.length) % VOL_ORDER.length;
      const nextVol = VOL_ORDER[nextIdx];
      pinVolume(nextVol);
      cardByVol[nextVol].focus();
    }
  });

  /* --------------------------------------------------------------------------
   * Inline 45-Second Audio Excerpt Player (Mutually Exclusive)
   * -------------------------------------------------------------------------- */
  function fmtSec(sec) {
    if (!Number.isFinite(sec) || sec < 0) return "0:00";
    const s = Math.floor(sec);
    const m = Math.floor(s / 60);
    const r = s % 60;
    return m + ":" + String(r).padStart(2, "0");
  }

  const audioPlayers = {};
  cards.forEach((card) => {
    const vol = card.dataset.vol;
    const audio = card.querySelector(".excerpt-audio");
    const btn = card.querySelector(".audio-btn");
    const label = card.querySelector(".audio-label");
    const glyph = card.querySelector(".ring-glyph");
    const ring = card.querySelector(".ring-fill");
    const scrub = card.querySelector(".audio-scrub");
    const timeEl = card.querySelector(".audio-time");
    if (!audio || !btn) return;

    audioPlayers[vol] = { audio, btn, label, glyph, ring, scrub, timeEl };

    function renderTime() {
      const dur = Number.isFinite(audio.duration) && audio.duration > 0 ? audio.duration : 45;
      const cur = Math.min(dur, Math.max(0, audio.currentTime || 0));
      const frac = dur > 0 ? cur / dur : 0;
      if (ring) ring.style.strokeDashoffset = (RING_CIRC * (1 - frac)).toFixed(3);
      if (scrub) scrub.value = String(Math.round(frac * 1000));
      if (timeEl) timeEl.textContent = fmtSec(cur) + " / " + fmtSec(dur);
    }

    function setPlayingUI(playing) {
      btn.dataset.playing = playing ? "true" : "false";
      if (label) label.textContent = playing ? "Pause Sample" : "Listen to 45s Sample";
      if (glyph) glyph.innerHTML = playing ? "&#10074;&#10074;" : "&#9654;";
    }

    audio.addEventListener("loadedmetadata", renderTime);
    audio.addEventListener("timeupdate", renderTime);
    audio.addEventListener("pause", () => {
      setPlayingUI(false);
      if (activeAudioVol === vol) activeAudioVol = null;
    });
    audio.addEventListener("ended", () => {
      audio.currentTime = 0;
      setPlayingUI(false);
      renderTime();
      if (activeAudioVol === vol) activeAudioVol = null;
    });

    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      if (!audio.paused) {
        audio.pause();
        return;
      }
      // Pause any other playing volume excerpt
      Object.keys(audioPlayers).forEach((other) => {
        if (other !== vol && !audioPlayers[other].audio.paused) {
          audioPlayers[other].audio.pause();
        }
      });
      activeAudioVol = vol;
      setPlayingUI(true);
      const p = audio.play();
      if (p && typeof p.catch === "function") {
        p.catch(() => {
          setPlayingUI(false);
          activeAudioVol = null;
        });
      }
    });

    if (scrub) {
      scrub.addEventListener("input", (e) => {
        e.stopPropagation();
        const dur = Number.isFinite(audio.duration) && audio.duration > 0 ? audio.duration : 45;
        audio.currentTime = (Number(scrub.value) / 1000) * dur;
        renderTime();
      });
      scrub.addEventListener("click", (e) => e.stopPropagation());
    }

    renderTime();
  });

  /* --------------------------------------------------------------------------
   * One-Click BibTeX Copy (Per-Volume & Series Footer)
   * -------------------------------------------------------------------------- */
  function copyText(text, successMsg) {
    if (!text) return;
    if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
      navigator.clipboard.writeText(text).then(
        () => showToast(successMsg),
        () => fallbackCopy(text, successMsg)
      );
    } else {
      fallbackCopy(text, successMsg);
    }
  }

  function fallbackCopy(text, successMsg) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      showToast(successMsg);
    } catch (_) {
      showToast("Copy unavailable in this browser");
    }
    document.body.removeChild(ta);
  }

  const citeFooterBtn = document.getElementById("cite-series-btn");
  if (citeFooterBtn) {
    citeFooterBtn.addEventListener("click", () => {
      const key = pinnedVol || "series";
      const label = pinnedVol
        ? "BibTeX copied (" + VOL_SLUGS[pinnedVol] + ")"
        : "BibTeX copied (Volumes I–III)";
      copyText(BIBTEX[key] || BIBTEX.series || "", label);
    });
  }

  /* Deep-link hash initialization (#conjecture | #theory-building | #intuition) */
  function applyHash() {
    const slug = (window.location.hash || "").replace(/^#/, "").toLowerCase();
    const vol = SLUG_TO_VOL[slug];
    if (vol && cardByVol[vol]) {
      pinVolume(vol, { updateHash: false, scrollIntoView: true });
    }
  }
  window.addEventListener("hashchange", applyHash);
  applyHash();
})();
