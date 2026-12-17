#!/usr/bin/env python3
"""
Automated editorial, lexical, chronology, and audio-hygiene linter for the
Philosophy of Mathematics Tetralogy (Conjecture, Theory Building, Intuition, Steering).

Checks Markdown (.md) and LaTeX (.tex) manuscript units for:
  (a) Banned journalistic hyperbole (narrator voice)
  (b) Banned figurative physics, pop-evolutionary, and biological metaphors (narrator voice)
  (c) BM / AM / CE / BCE chronology arithmetic errors (BM + CE != 2026, BM - BCE != 2025, CE - AM != 2026)
  (d) Audio-hygiene hazards: raw "zero-sorry" / "0-sorry" and unanchored first-occurrence "0 AM" (or "0AM")

Usage:
  python3 shared/editorial/tetralogy_lint.py --report-only vol1-conjecture/latex vol2-theory-building/manuscript vol3-intuition/manuscript
  python3 shared/editorial/tetralogy_lint.py --strict vol3-intuition/manuscript
"""

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Sequence, Tuple


# ---------------------------------------------------------------------------
# Lexical Rule Tables (faithful to shared/editorial/LEXICAL_CONTRACT.md)
# ---------------------------------------------------------------------------

# (a) Banned journalistic hyperbole (ERROR in narrator voice)
BANNED_HYPERBOLE: List[Tuple[str, str]] = [
    ("seismic", r"\bseismic\b"),
    ("revolutionary", r"\brevolutionar(?:y|ily)\b"),
    ("breathtaking", r"\bbreathtaking(?:ly)?\b"),
    ("paradigm-shattering", r"\bparadigm[-\s]shattering\b"),
    ("miraculous", r"\bmiraculous(?:ly)?\b"),
    ("mind-bending", r"\bmind[-\s]bending\b"),
    ("mind-blowing", r"\bmind[-\s]blowing\b"),
    ("shocking", r"\bshocking(?:ly)?\b"),
    ("earth-shattering", r"\bearth[-\s]shattering\b"),
    ("magical", r"\bmagical(?:ly)?\b"),
    ("unbelievable", r"\bunbelievabl[ey]\b"),
    ("staggering", r"\bstaggering(?:ly)?\b"),
    ("devastating", r"\bdevastating(?:ly)?\b"),
    ("wild", r"\bwild(?:ly)?\b"),
    ("game-changer", r"\bgame[-\s]chang(?:er|ing)\b"),
    ("jaw-dropping", r"\bjaw[-\s]dropping\b"),
    ("tidal wave", r"\btidal\s+wave\b"),
    ("tsunami", r"\btsunami\b"),
    ("race against time", r"\brace\s+against\s+time\b"),
]

# Advisory-only hyperbole watch (WARN — e.g. bare shatter/shatters banned in Vol I, allowed cautiously in Vol III)
ADVISORY_HYPERBOLE: List[Tuple[str, str]] = [
    ("shatter*", r"\bshatter(?:s|ed|ing)?\b"),
    ("explodes/detonates", r"\b(?:explodes?|detonates?)\b"),
]

# (b) Banned figurative physics, pop-evolutionary, and biological metaphors (ERROR in narrator voice)
BANNED_METAPHORS: List[Tuple[str, str]] = [
    ("momentum", r"\bmomentum\b"),
    ("trajectory", r"\btrajector(?:y|ies)\b"),
    ("gravity", r"\bgravit(?:y|ational(?:\s+pull)?)\b"),
    ("friction", r"\bfriction(?:less)?\b"),
    ("catalyst", r"\bcatalyst(?:s)?\b"),
    ("shockwave", r"\bshockwave(?:s)?\b"),
    ("phase transition", r"\bphase\s+transitions?\b"),
    ("ecosystem", r"\becosystem(?:s)?\b"),
    ("megafauna", r"\bmegafauna\b"),
    ("evolutionary fitness", r"\bevolutionary\s+fitness\b"),
    ("caveman", r"\bcavem[ae]n\b"),
    ("primate brain", r"\bprimate\s+brains?\b"),
    ("saving glucose", r"\bsaving\s+glucose\b"),
    ("DNA", r"\bDNA\b"),
    ("immune system", r"\bimmune\s+system\b"),
    ("organ (figurative)", r"\borgan\b"),
    ("quantum leap", r"\bquantum\s+leap\b"),
    ("tectonic shift", r"\btectonic\s+shift\b"),
    ("ripple effect", r"\bripple\s+effect\b"),
]

# Literal domain exemptions so technical terms aren't falsely flagged
METAPHOR_LITERAL_CONTEXT_RE: Dict[str, re.Pattern] = {
    # Allow literal sensory/neurobiological organs when reporting empirical cognitive science
    "organ (figurative)": re.compile(
        r"\b(?:sense|sensory|visual|perceptual|bodily|innate|biological|cortical)\s+organ\b",
        re.IGNORECASE,
    ),
    # Allow literal physics hypothesis references (e.g., Penrose-Hameroff quantum-gravitational collapse)
    "gravity": re.compile(r"\bquantum[-\s]gravitational\b", re.IGNORECASE),
    # Formal mathematical "wild" predicates (algebraic number theory, topology, representation theory)
    "wild": re.compile(
        r"\b(?:"
        r"wild\s+(?:ramification|inertia|embeddings?|knots?|spheres?|arcs?|representations?(?:\s+type)?|type|quivers?|automorphisms?|(?:infinite\s+)?points?)"
        r"|wildly\s+ramified"
        r"|tame\s+and\s+wild"
        r"|tame\s*/\s*wild"
        r"|tame-wild"
        r")\b",
        re.IGNORECASE,
    ),
}

ANCHOR_WORDS_RE = re.compile(
    r"(?:2026|autumn|mathocalypse|watershed|after\s+mathocalypse|zero\s+a\.m\.|inflection|unveiling)",
    re.IGNORECASE,
)


@dataclass
class Finding:
    file: str
    line: int
    severity: str  # "ERROR" or "WARN"
    category: str  # "hyperbole", "metaphor", "chronology", "audio_hygiene"
    rule: str
    match: str
    message: str
    snippet: str


# ---------------------------------------------------------------------------
# Text Masking Helpers (preserve line numbers while masking quotes/epigraphs)
# ---------------------------------------------------------------------------

def _blank_preserving_newlines(s: str) -> str:
    return re.sub(r"[^\n]", " ", s)


def mask_tex_comments_and_epigraphs(text: str) -> str:
    """Mask LaTeX % comments, \\epigraph{...}{...}, and \\cite{...} while preserving line numbers."""
    out = list(text)
    n = len(text)

    # 1. Mask unescaped % line comments
    i = 0
    while i < n:
        if text[i] == "%" and (i == 0 or text[i - 1] != "\\"):
            while i < n and text[i] != "\n":
                out[i] = " "
                i += 1
        else:
            i += 1
    s = "".join(out)

    # 2. Mask \epigraph{...}{...}
    pos = 0
    while True:
        idx = s.find(r"\epigraph{", pos)
        if idx == -1:
            break
        # Walk two braced args
        p = idx + len(r"\epigraph")
        for _ in range(2):
            if p >= len(s) or s[p] != "{":
                break
            depth = 1
            p += 1
            while p < len(s) and depth > 0:
                if s[p] == "\\" and p + 1 < len(s) and s[p + 1] in "{}":
                    p += 2
                    continue
                if s[p] == "{":
                    depth += 1
                elif s[p] == "}":
                    depth -= 1
                p += 1
        s = s[:idx] + _blank_preserving_newlines(s[idx:p]) + s[p:]
        pos = p

    # 3. Mask \cite[...]{...}, \label{...}, \index{...}
    s = re.sub(r"\\(?:cite|label|index|ref|eqref)(?:\[[^\]]*\])?\{[^}]*\}", lambda m: _blank_preserving_newlines(m.group(0)), s)
    return s


def mask_markdown_epigraphs(text: str) -> str:
    """Mask top-of-file epigraph blockquotes (> ...) in Markdown while preserving line numbers."""
    lines = text.splitlines(keepends=True)
    masked = []
    for idx, line in enumerate(lines):
        # Mask blockquote lines (epigraphs and verbatim indented block quotations)
        if re.match(r"^\s*>", line):
            masked.append(_blank_preserving_newlines(line))
        else:
            masked.append(line)
    return "".join(masked)


def mask_quoted_speech(text: str) -> str:
    """Mask direct quoted primary-source text ("...", “...”, ``...'') preserving line numbers."""
    # TeX double quotes ``...''
    s = re.sub(r"``[^']*?(?:'[^']*?)*?''", lambda m: _blank_preserving_newlines(m.group(0)), text)
    # Typographic double quotes “...”
    s = re.sub(r"“[^”\n]*”", lambda m: _blank_preserving_newlines(m.group(0)), s)
    # Straight double quotes "..." on a single line (avoid spanning across paragraphs)
    s = re.sub(r'"[^"\n]{1,300}"', lambda m: _blank_preserving_newlines(m.group(0)), s)
    return s


def offset_to_line(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def line_snippet(lines: List[str], line_no: int) -> str:
    if 1 <= line_no <= len(lines):
        return lines[line_no - 1].strip()[:140]
    return ""


# ---------------------------------------------------------------------------
# Checkers
# ---------------------------------------------------------------------------

def check_lexical(path: str, raw_text: str, is_tex: bool) -> List[Finding]:
    findings: List[Finding] = []
    lines = raw_text.splitlines()

    if is_tex:
        narrator_text = mask_tex_comments_and_epigraphs(raw_text)
    else:
        narrator_text = mask_markdown_epigraphs(raw_text)
    narrator_text = mask_quoted_speech(narrator_text)

    # (a) Banned hyperbole (ERROR)
    for label, pat in BANNED_HYPERBOLE:
        for m in re.finditer(pat, narrator_text, flags=re.IGNORECASE):
            ln = offset_to_line(narrator_text, m.start())
            snip = line_snippet(lines, ln)
            local_ctx = narrator_text[max(0, m.start() - 40) : min(len(narrator_text), m.end() + 40)]
            # Check literal mathematical exemption (e.g. "wild knot", "wild point")
            ex = METAPHOR_LITERAL_CONTEXT_RE.get(label)
            if ex and ex.search(local_ctx):
                continue
            findings.append(
                Finding(
                    file=path,
                    line=ln,
                    severity="ERROR",
                    category="hyperbole",
                    rule=f"banned_hyperbole:{label}",
                    match=m.group(0),
                    message=f"Banned journalistic hyperbole '{m.group(0)}' in narrator voice.",
                    snippet=snip,
                )
            )

    # (a-warn) Advisory hyperbole (WARN)
    for label, pat in ADVISORY_HYPERBOLE:
        for m in re.finditer(pat, narrator_text, flags=re.IGNORECASE):
            ln = offset_to_line(narrator_text, m.start())
            findings.append(
                Finding(
                    file=path,
                    line=ln,
                    severity="WARN",
                    category="hyperbole",
                    rule=f"advisory_hyperbole:{label}",
                    match=m.group(0),
                    message=f"Advisory hyperbole watch '{m.group(0)}' (banned in Vol I; verify literal usage).",
                    snippet=line_snippet(lines, ln),
                )
            )

    # (b) Banned metaphors (ERROR)
    for label, pat in BANNED_METAPHORS:
        flags = 0 if label == "DNA" else re.IGNORECASE
        for m in re.finditer(pat, narrator_text, flags=flags):
            ln = offset_to_line(narrator_text, m.start())
            snip = line_snippet(lines, ln)
            local_ctx = narrator_text[max(0, m.start() - 40) : min(len(narrator_text), m.end() + 40)]
            ex = METAPHOR_LITERAL_CONTEXT_RE.get(label)
            if ex and ex.search(local_ctx):
                continue
            findings.append(
                Finding(
                    file=path,
                    line=ln,
                    severity="ERROR",
                    category="metaphor",
                    rule=f"banned_metaphor:{label}",
                    match=m.group(0),
                    message=f"Banned figurative physics/bio/pop-evo metaphor '{m.group(0)}' in narrator voice.",
                    snippet=snip,
                )
            )

    return findings


def check_chronology(path: str, raw_text: str, is_tex: bool) -> List[Finding]:
    """Verify BM/AM/CE/BCE conversion arithmetic across all paired date expressions."""
    findings: List[Finding] = []
    lines = raw_text.splitlines()
    text = mask_tex_comments_and_epigraphs(raw_text) if is_tex else raw_text
    # Normalize ~ and backticks to spaces (preserving newlines and character offsets cleanly: 1-to-1)
    norm = text.replace("~", " ").replace("`", " ")

    checked_spans: List[Tuple[int, int]] = []

    def overlaps(a: int, b: int) -> bool:
        return any(not (b <= s or a >= e) for s, e in checked_spans)

    def add_err(start: int, end: int, match_str: str, msg: str):
        ln = offset_to_line(norm, start)
        findings.append(
            Finding(
                file=path,
                line=ln,
                severity="ERROR",
                category="chronology",
                rule="bm_am_arithmetic",
                match=match_str,
                message=msg,
                snippet=line_snippet(lines, ln),
            )
        )

    # 1a. BM range paired with CE range: "398 BM–154 BM / 1628–1872"
    range_bm_ce = re.compile(
        r"\b(\d{1,4})\s*BM\s*(?:--|–|-|to)\s*(\d{1,4})\s*BM\s*(?:/|\()\s*(\d{3,4})\s*(?:--|–|-|to|and)\s*(\d{3,4})(?:\s*CE)?\)?",
    )
    for m in range_bm_ce.finditer(norm):
        checked_spans.append((m.start(), m.end()))
        bm1, bm2, ce1, ce2 = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
        if bm1 + ce1 != 2026:
            add_err(m.start(), m.end(), m.group(0), f"BM+CE mismatch: {bm1} BM + {ce1} CE = {bm1 + ce1} (expected 2026; {ce1} CE = {2026 - ce1} BM).")
        if bm2 + ce2 != 2026:
            add_err(m.start(), m.end(), m.group(0), f"BM+CE mismatch: {bm2} BM + {ce2} CE = {bm2 + ce2} (expected 2026; {ce2} CE = {2026 - ce2} BM).")

    # 1b. CE range paired with BM range: "1934 and 1941 (92 BM to 85 BM)", "1958–1963 (68 BM to 63 BM)", "1960–1966 (66–60 BM)"
    range_ce_bm = re.compile(
        r"\b(1\d{3}|20[0-2]\d)\s*(?:--|–|-|\band\b|\bto\b)\s*(1\d{3}|20[0-2]\d)(?:\s*CE)?\s*(?:/|\()\s*(\d{1,4})(?:\s*BM)?\s*(?:--|–|-|\bto\b)\s*(\d{1,4})\s*BM\)?",
    )
    for m in range_ce_bm.finditer(norm):
        if overlaps(m.start(), m.end()):
            continue
        checked_spans.append((m.start(), m.end()))
        ce1, ce2, bm1, bm2 = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
        if bm1 + ce1 != 2026:
            add_err(m.start(), m.end(), m.group(0), f"BM+CE mismatch: {bm1} BM + {ce1} CE = {bm1 + ce1} (expected 2026; {ce1} CE = {2026 - ce1} BM).")
        if bm2 + ce2 != 2026:
            add_err(m.start(), m.end(), m.group(0), f"BM+CE mismatch: {bm2} BM + {ce2} CE = {bm2 + ce2} (expected 2026; {ce2} CE = {2026 - ce2} BM).")

    # 1c. CE range with single BM anchor: e.g. "1829–1830 / 197 BM" (valid if 2026 - bm lies within [ce1, ce2])
    range_ce_single_bm = re.compile(
        r"\b(1\d{3}|20[0-2]\d)\s*(?:--|–|-)\s*(1\d{3}|20[0-2]\d)(?:\s*CE)?\s*(?:/|\()\s*(\d{1,4})\s*BM\)?",
    )
    for m in range_ce_single_bm.finditer(norm):
        if overlaps(m.start(), m.end()):
            continue
        checked_spans.append((m.start(), m.end()))
        ce1, ce2, bm = int(m.group(1)), int(m.group(2)), int(m.group(3))
        lo, hi = min(ce1, ce2), max(ce1, ce2)
        if not (lo <= 2026 - bm <= hi):
            add_err(
                m.start(),
                m.end(),
                m.group(0),
                f"BM/CE range mismatch: {bm} BM = {2026 - bm} CE, outside range {ce1}-{ce2} CE.",
            )

    # 2. BCE pairs:
    #    "2325 BM / c. 300 BCE", "2325 BM (c. 300 BCE)", "c. 300 BCE (c. 2325 BM)", "300 BCE = c. 2325 BM"
    bce_pats = [
        (re.compile(r"\b(\d{3,4})\s*BM\s*(?:/|\(|=)\s*(?:c\.|circa)?\s*(\d{1,4})\s*BCE\b"), "bm_first"),
        (re.compile(r"\b(\d{1,4})\s*BCE\s*(?:/|\(|=)\s*(?:c\.|circa)?\s*(\d{3,4})\s*BM\b"), "bce_first"),
    ]
    for pat, order in bce_pats:
        for m in pat.finditer(norm):
            if overlaps(m.start(), m.end()):
                continue
            checked_spans.append((m.start(), m.end()))
            if order == "bm_first":
                bm, bce = int(m.group(1)), int(m.group(2))
            else:
                bce, bm = int(m.group(1)), int(m.group(2))
            if bm - bce != 2025:
                add_err(
                    m.start(),
                    m.end(),
                    m.group(0),
                    f"BM/BCE mismatch: {bce} BCE corresponds to {2026 + bce - 1} BM (found {bm} BM; expected BM - BCE == 2025).",
                )

    # 3. Single CE <-> BM pairs:
    #    "149 BM / 1877", "149 BM (1877 CE)", "1877 CE = 149 BM", "1877 (149 BM)"
    ce_bm_pats = [
        (re.compile(r"\b(\d{1,4})\s*BM\s*(?:/|\(|=)\s*(\d{3,4})(?:\s*CE)?\b(?!\s*BCE)"), "bm_first"),
        (re.compile(r"\b(1\d{3}|20[0-2]\d)(?:\s*CE)?\s*(?:/|\(|=)\s*(\d{1,4})\s*BM\b"), "ce_first"),
    ]
    for pat, order in ce_bm_pats:
        for m in pat.finditer(norm):
            if overlaps(m.start(), m.end()):
                continue
            checked_spans.append((m.start(), m.end()))
            if order == "bm_first":
                bm, ce = int(m.group(1)), int(m.group(2))
            else:
                ce, bm = int(m.group(1)), int(m.group(2))
            # Skip non-year numbers like page counts if ce > 2025 or ce < 100
            if ce < 100 or ce > 2025:
                continue
            if bm + ce != 2026:
                add_err(
                    m.start(),
                    m.end(),
                    m.group(0),
                    f"BM+CE mismatch: {bm} BM + {ce} CE = {bm + ce} (expected 2026; {ce} CE = {2026 - ce} BM).",
                )

    # 4. Post-watershed AM <-> CE pairs:
    #    "0 AM / 2026", "10 AM (2036)", "2026 (0 AM)", "Autumn 2026 (0 AM)"
    am_ce_pats = [
        (re.compile(r"\b(\d{1,3})\s*AM\s*(?:/|\(|=)\s*(?:Autumn|Spring|Summer|Winter|[A-Z][a-z]+\.?)?\s*(20\d{2})(?:\s*CE)?\b"), "am_first"),
        (re.compile(r"\b(20\d{2})(?:\s*CE)?\s*(?:/|\(|=)\s*(\d{1,3})\s*AM\b"), "ce_first"),
    ]
    for pat, order in am_ce_pats:
        for m in pat.finditer(norm):
            if overlaps(m.start(), m.end()):
                continue
            checked_spans.append((m.start(), m.end()))
            if order == "am_first":
                am, ce = int(m.group(1)), int(m.group(2))
            else:
                ce, am = int(m.group(1)), int(m.group(2))
            if ce - am != 2026:
                add_err(
                    m.start(),
                    m.end(),
                    m.group(0),
                    f"CE-AM mismatch: {ce} CE - {am} AM = {ce - am} (expected 2026; {ce} CE = {ce - 2026} AM).",
                )

    return findings


def check_audio_hygiene(path: str, raw_text: str, is_tex: bool) -> List[Finding]:
    """Flag raw 'zero-sorry' and unanchored first-occurrence '0 AM' (or unspaced '0AM')."""
    findings: List[Finding] = []
    lines = raw_text.splitlines()
    text = mask_tex_comments_and_epigraphs(raw_text) if is_tex else raw_text

    # 1. Ban raw "zero-sorry" / "0-sorry" everywhere in prose
    for m in re.finditer(r"\b(?:zero|0)[-\s]sorry\b", text, flags=re.IGNORECASE):
        ln = offset_to_line(text, m.start())
        findings.append(
            Finding(
                file=path,
                line=ln,
                severity="ERROR",
                category="audio_hygiene",
                rule="ban_zero_sorry",
                match=m.group(0),
                message="Raw 'zero-sorry' is an audio-prosody hazard; replace with 'sorry-free' or 'without unproved placeholders'.",
                snippet=line_snippet(lines, ln),
            )
        )

    # 2. Ban unspaced "0AM" anywhere
    for m in re.finditer(r"\b0AM\b", text):
        ln = offset_to_line(text, m.start())
        findings.append(
            Finding(
                file=path,
                line=ln,
                severity="ERROR",
                category="audio_hygiene",
                rule="unspaced_0AM",
                match=m.group(0),
                message="Unspaced '0AM' violates chronology & TTS formatting; use '0 AM' with an epochal anchor.",
                snippet=line_snippet(lines, ln),
            )
        )

    # 3. Check first occurrence of "0 AM" (or "0~AM") in each file for calendrical/epochal anchor in same paragraph
    first_0am = re.search(r"\b0(?:\s|~)+AM\b", text)
    if first_0am:
        # Locate enclosing paragraph (blank-line bounded)
        p_start = text.rfind("\n\n", 0, first_0am.start())
        p_start = 0 if p_start == -1 else p_start + 2
        p_end = text.find("\n\n", first_0am.end())
        p_end = len(text) if p_end == -1 else p_end
        para = text[p_start:p_end]
        if not ANCHOR_WORDS_RE.search(para):
            ln = offset_to_line(text, first_0am.start())
            findings.append(
                Finding(
                    file=path,
                    line=ln,
                    severity="ERROR",
                    category="audio_hygiene",
                    rule="unanchored_first_0_AM",
                    match=first_0am.group(0),
                    message=(
                        "First occurrence of '0 AM' in this unit lacks a calendrical/epochal anchor "
                        "(e.g., 'Autumn 2026', 'Mathocalypse', 'zero A.M.') in the same paragraph."
                    ),
                    snippet=line_snippet(lines, ln),
                )
            )

    return findings


# ---------------------------------------------------------------------------
# File Discovery & CLI
# ---------------------------------------------------------------------------

def collect_files(paths: Sequence[str], include_txt: bool = False) -> List[str]:
    exts = (".md", ".tex", ".txt") if include_txt else (".md", ".tex")
    files: List[str] = []
    for p in paths:
        if os.path.isfile(p):
            files.append(p)
        elif os.path.isdir(p):
            for root, dirs, fnames in os.walk(p):
                dirs.sort()
                for fn in sorted(fnames):
                    if not fn.endswith(exts):
                        continue
                    # Skip TeX master shells and bibliographies
                    if fn in ("main.tex", "references.tex"):
                        continue
                    files.append(os.path.join(root, fn))
    return files


def lint_file(path: str) -> List[Finding]:
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()
    is_tex = path.endswith(".tex")
    findings: List[Finding] = []
    findings.extend(check_lexical(path, raw, is_tex))
    findings.extend(check_chronology(path, raw, is_tex))
    findings.extend(check_audio_hygiene(path, raw, is_tex))
    findings.sort(key=lambda x: (x.line, x.severity, x.category))
    return findings


def run_self_test() -> int:
    """Built-in unit tests covering formal-wild allowlist, colloquial wild detection, chronology, and audio hygiene."""
    formal_wild_samples = [
        "Local class field theory separates tame and wild ramification via the wild inertia group.",
        "A wildly ramified extension requires higher ramification filtration.",
        "Alexander's horned sphere is a classic wild embedding, producing a wild sphere and wild arcs alongside wild knots.",
        "Drozd's tame/wild and tame-wild dichotomy distinguishes tame algebras from wild representation type and wild representations.",
        "Quiver theory classifies wild quivers, wild type categories, and wild automorphisms of polynomial rings.",
        "Mazur's geometric swindle concentrates knots at a wild point or wild infinite points.",
    ]
    for s in formal_wild_samples:
        errs = [x for x in check_lexical("self_test.md", s, False) if x.severity == "ERROR"]
        assert not errs, f"False positive on formal mathematical wild predicate: {s!r} -> {errs}"

    colloquial_wild_samples = [
        "These wildly different constructions agreed on every Betti number.",
        "The quotient can be any wild, enormous field extension.",
        "Reverse-Engineering Conjectural Shells Around Wild Problems.",
        "When faced with a wild iterative puzzle like Collatz.",
    ]
    for s in colloquial_wild_samples:
        errs = [x for x in check_lexical("self_test.md", s, False) if x.rule == "banned_hyperbole:wild"]
        assert len(errs) == 1, f"Failed to flag colloquial wild in: {s!r} -> {errs}"

    synthetic = (
        "This seismic trajectory broke momentum in 1964 (63 BM), 1829–1830 / 199 BM, and c. 300 BCE (2326 BM).\n\n"
        "In 0 AM we proved zero-sorry theorems.\n"
    )
    syn_errs = [
        x for x in (
            check_lexical("syn.md", synthetic, False)
            + check_chronology("syn.md", synthetic, False)
            + check_audio_hygiene("syn.md", synthetic, False)
        )
        if x.severity == "ERROR"
    ]
    cats = sorted(x.category for x in syn_errs)
    expected = ["audio_hygiene", "audio_hygiene", "chronology", "chronology", "chronology", "hyperbole", "metaphor", "metaphor"]
    assert cats == expected, f"Synthetic defect mismatch: got {cats}, expected {expected}"

    print(
        f"SELF-TEST PASS: {len(formal_wild_samples)} formal-wild exemptions verified, "
        f"{len(colloquial_wild_samples)} colloquial wild detections verified, "
        f"8/8 synthetic multi-category defects caught."
    )
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Philosophy of Mathematics Tetralogy Linter")
    parser.add_argument("paths", nargs="*", help="Files or directories to scan (.md / .tex)")
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit tests and exit")
    parser.add_argument("--report-only", action="store_true", help="Exit 0 even if errors are found")
    parser.add_argument("--strict", action="store_true", help="Treat WARN findings as errors too")
    parser.add_argument("--include-txt", action="store_true", help="Also scan .txt files (e.g. raw NotebookLM snapshots)")
    parser.add_argument("--json", dest="json_out", default=None, help="Write structured JSON report to path")
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    if not args.paths:
        parser.error("the following arguments are required: paths (unless --self-test is specified)")

    targets = collect_files(args.paths, include_txt=args.include_txt)
    if not targets:
        print("No .md or .tex manuscript units found in target paths.", file=sys.stderr)
        return 2

    all_findings: List[Finding] = []
    by_cat_err: Dict[str, int] = {"hyperbole": 0, "metaphor": 0, "chronology": 0, "audio_hygiene": 0}
    by_cat_warn: Dict[str, int] = {"hyperbole": 0, "metaphor": 0, "chronology": 0, "audio_hygiene": 0}

    for fpath in targets:
        ff = lint_file(fpath)
        all_findings.extend(ff)
        for item in ff:
            if item.severity == "ERROR":
                by_cat_err[item.category] = by_cat_err.get(item.category, 0) + 1
            else:
                by_cat_warn[item.category] = by_cat_warn.get(item.category, 0) + 1

    total_errors = sum(by_cat_err.values())
    total_warns = sum(by_cat_warn.values())

    print(f"=== Tetralogy Lint Report ({len(targets)} files scanned) ===")
    print(
        f"Errors: {total_errors} "
        f"(hyperbole={by_cat_err['hyperbole']}, metaphor={by_cat_err['metaphor']}, "
        f"chronology={by_cat_err['chronology']}, audio_hygiene={by_cat_err['audio_hygiene']})"
    )
    print(f"Warnings: {total_warns} (advisory_hyperbole={by_cat_warn['hyperbole']})")

    if all_findings:
        print("")
        for item in all_findings:
            print(f"[{item.severity:5s}] {item.file}:{item.line} ({item.category}/{item.rule}) -> {item.message}")
            print(f"        | {item.snippet}")

    if args.json_out:
        payload = {
            "files_scanned": len(targets),
            "files": targets,
            "errors": total_errors,
            "warnings": total_warns,
            "errors_by_category": by_cat_err,
            "warnings_by_category": by_cat_warn,
            "findings": [asdict(x) for x in all_findings],
        }
        with open(args.json_out, "w", encoding="utf-8") as jf:
            json.dump(payload, jf, indent=2, ensure_ascii=False)

    if args.report_only:
        return 0
    if total_errors > 0 or (args.strict and total_warns > 0):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
