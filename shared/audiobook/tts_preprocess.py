#!/usr/bin/env python3
"""
Unified LaTeX / Markdown -> audio-hardened spoken script preprocessor for the
Philosophy of Mathematics Tetralogy.

Loads shared/audiobook/phonetic_locks.json, verbalizes inline & display math,
normalizes BM/AM coordinates, calendar years, cardinals, and audio-hygiene guards
("sorry-free", "zero A.M."), and verifies zero leaked digits or raw TeX tokens.

Usage:
  python3 shared/audiobook/tts_preprocess.py --input-dir vol3-intuition/manuscript --out-dir build/vol3/speech_scripts
  python3 shared/audiobook/tts_preprocess.py --input-dir vol1-conjecture/latex --out-dir build/vol1/speech_scripts
"""

import argparse
import glob
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from math_verbalizer import INVENTORY, reset_inventory, save_inventory, verbalize_display_math, verbalize_inline_math
from tts_normalize import normalize_for_tts

DEFAULT_LOCKS_PATH = SCRIPT_DIR / "phonetic_locks.json"

ACCENT_MAP: List[Tuple[str, str]] = [
    (r"\hookabove{a}", "ả"),
    (r"\'{\i}", "í"), (r"\'\i", "í"),
    (r"\'{e}", "é"), (r"\'{E}", "É"), (r"\'{a}", "á"), (r"\'{A}", "Á"),
    (r"\'{o}", "ó"), (r"\'{O}", "Ó"), (r"\'{i}", "í"), (r"\'{I}", "Í"),
    (r"\'{u}", "ú"), (r"\'{U}", "Ú"), (r"\'{y}", "ý"),
    (r"\'e", "é"), (r"\'E", "É"), (r"\'a", "á"), (r"\'A", "Á"),
    (r"\'o", "ó"), (r"\'O", "Ó"), (r"\'i", "í"), (r"\'I", "Í"),
    (r"\'u", "ú"), (r"\'U", "Ú"), (r"\'y", "ý"),
    (r"\'{n}", "ń"), (r"\'n", "ń"), (r"\'{c}", "ć"), (r"\'c", "ć"),
    (r"\'{s}", "ś"), (r"\'s", "ś"), (r"\'{z}", "ź"), (r"\'z", "ź"),
    (r"\ss{}", "ss"),
    (r"\`{e}", "è"), (r"\`{a}", "à"), (r"\`e", "è"), (r"\`a", "à"),
    (r'\"{o}', "ö"), (r'\"{O}', "Ö"), (r'\"{u}', "ü"), (r'\"{U}', "Ü"),
    (r'\"{a}', "ä"), (r'\"{A}', "Ä"), (r'\"{e}', "ë"), (r'\"{i}', "ï"),
    (r'\"o', "ö"), (r'\"O', "Ö"), (r'\"u', "ü"), (r'\"U', "Ü"),
    (r'\"a', "ä"), (r'\"A', "Ä"), (r'\"e', "ë"), (r'\"i', "ï"),
    (r"\H{o}", "ő"), (r"\H{O}", "Ő"), (r"\H{u}", "ű"),
    (r"\v{S}", "Š"), (r"\v{s}", "š"), (r"\v{C}", "Č"), (r"\v{c}", "č"),
    (r"\v{z}", "ž"), (r"\v{r}", "ř"), (r"\v{e}", "ě"), (r"\r{u}", "ů"),
    (r"\l{}", "ł"), (r"\L{}", "Ł"),
    (r"\=o", "ō"), (r"\={o}", "ō"), (r"\=a", "ā"), (r"\={a}", "ā"),
    (r"\={\i}", "ī"), (r"\=\i", "ī"), (r"\={i}", "ī"), (r"\=i", "ī"),
    (r"\={u}", "ū"), (r"\=u", "ū"),
    (r"\d{n}", "ṇ"), (r"\d{N}", "Ṇ"),
    (r"\d{s}", "ṣ"), (r"\d{S}", "Ṣ"),
    (r"\d{t}", "ṭ"), (r"\d{T}", "Ṭ"),
    (r"\d{d}", "ḍ"), (r"\d{D}", "Ḍ"),
    (r"\k{e}", "ę"), (r"\k{a}", "ą"),
    (r"\c{c}", "ç"), (r"\c{C}", "Ç"), (r"\c{n}", "ņ"), (r"\c{N}", "Ņ"),
    (r"\~n", "ñ"),
    (r"\^{e}", "ê"), (r"\^e", "ê"), (r"\^{a}", "â"), (r"\^a", "â"),
    (r"\^{o}", "ô"), (r"\^o", "ô"), (r"\^{i}", "î"), (r"\^i", "î"),
]

TEXTTT_MAP: Dict[str, str] = {
    "Mathlib": "Mathlib",
    "afp-2026": "A.F.P. twenty twenty-six",
    "erdosproblems.com": "erdos problems dot com",
    "palomar-registry.org": "palomar dash registry dot org",
    "formal-conjectures": "formal conjectures",
    "miniF2F": "mini F-two-F",
    "miniF2F-test": "mini F-two-F test",
    "free(x)": "free of x",
    "malloc": "mal-lock",
    "sorry": "sorry",
    "Prop": "Prop",
    "anthropics/fermats-last-theorem": "anthropics slash fermat's last theorem",
    "lsernau/grh-lean": "l sernau slash G-R-H lean",
    "Quotient.liftOn": "Quotient dot lift On",
    "by_cases h : x = 0": "by cases h, x equals zero",
    "[x] := 42": "bracket x becomes forty-two",
    "[100] := 42": "bracket one hundred becomes forty-two",
    "con-leche": "con-leche",
    "nanoda": "nanoda",
    "BEq+": "BEq+",
    "[*]": "asterisk",
    "@[simp]": "at-simp",
    "1 / 0 = 0": "one divided by zero equals zero",
    "1 / 0": "one divided by zero",
    "1 / 2": "one half",
    "2 - 3 = 0": "two minus three equals zero",
    "Real.log 0 = 0": "Real dot log of zero equals zero",
    "Real.log": "Real dot log",
    "Real.sqrt 2": "Real dot square root of two",
    "Nat.Prime 5": "Nat dot Prime five",
    "p.Prime": "p dot Prime",
    "p = 1": "p equals one",
    "f7": "f-seven",
    "g5": "g-five",
    "g8": "g-eight",
    "b2": "b-two",
    "h6": "h-six",
    "h7": "h-seven",
    "g7": "g-seven",
    "|": "one stroke",
    "||": "two strokes",
    "|||": "three strokes",
    "|||||": "five strokes",
    "||||||||||": "ten strokes",
    "openai/math": "OpenAI slash math",
    "Challenge.lean": "Challenge dot lean",
    "YauCounterexample.lean": "Yau Counterexample dot lean",
    "Lean.ofReduceBool": "Lean dot of Reduce Bool",
    "Lean.collectAxioms": "Lean dot collect Axioms",
    "Classical.choice": "Classical dot choice",
    "Classical.em": "Classical dot excluded middle",
    "Quot.sound": "Quot dot sound",
    "v4.28.0+": "version four point twenty-eight point zero and up",
    ".olean": "dot olean",
    "apply?": "apply-question-mark",
    "theorem ... : True := by trivial": "theorem colon True is defined by trivial",
    "#check @theorem_name": "hash check at theorem name",
    "#print axioms": "hash print axioms",
    "0 = 1": "zero equals one",
    "VI = VII + I": "six equals seven plus one",
    "VII = VI + I": "seven equals six plus one",
    "IV = III - I": "four equals three minus one",
    "IV - III = I": "four minus three equals one",
    "III = III + III": "three equals three plus three",
    "III = III = III": "three equals three equals three",
    "+": "plus",
    "-": "minus",
    "=": "equals",
    "/": "slash",
}


def load_phonetic_locks(path: Path = DEFAULT_LOCKS_PATH) -> List[Tuple[str, str]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [(pat, repl) for pat, repl in data["ordered_replacements"]]


def apply_phonetic_locks(text: str, locks: List[Tuple[str, str]]) -> str:
    out = text
    for pat, repl in locks:
        out = re.sub(pat, repl, out)
    out = out.replace("%", " percent")
    return out


# ---------------------------------------------------------------------------
# Balanced LaTeX Macro Utilities
# ---------------------------------------------------------------------------

def read_braced_arg(s: str, open_brace_idx: int) -> Tuple[str, int]:
    assert s[open_brace_idx] == "{", f"Expected '{{' at {open_brace_idx}"
    depth = 1
    i = open_brace_idx + 1
    while i < len(s) and depth > 0:
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] in ("{", "}"):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        i += 1
    if depth != 0:
        raise ValueError(f"Unbalanced brace near {s[open_brace_idx:open_brace_idx+40]!r}")
    return s[open_brace_idx + 1 : i - 1], i


def unwrap_macro(s: str, cmd: str, transform=None) -> str:
    token = "\\" + cmd + "{"
    out = []
    pos = 0
    while True:
        idx = s.find(token, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        if idx > 0 and s[idx - 1] == "\\":
            out.append(s[pos : idx + len(token)])
            pos = idx + len(token)
            continue
        out.append(s[pos:idx])
        inner, end_idx = read_braced_arg(s, idx + len(cmd) + 1)
        out.append(transform(inner) if transform else inner)
        pos = end_idx
    return "".join(out)


def unwrap_two_arg_macro(s: str, cmd: str, choose_arg: int = 1) -> str:
    token = "\\" + cmd + "{"
    out = []
    pos = 0
    while True:
        idx = s.find(token, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:idx])
        arg1, p = read_braced_arg(s, idx + len(cmd) + 1)
        arg2, end_idx = read_braced_arg(s, p)
        out.append(arg1 if choose_arg == 1 else arg2)
        pos = end_idx
    return "".join(out)


def strip_macro(s: str, cmd: str) -> str:
    return unwrap_macro(s, cmd, lambda _: "")


def decode_accents(s: str) -> str:
    for tex, utf in ACCENT_MAP:
        s = s.replace(tex, utf)
    s = re.sub(r"\\l(?![A-Za-z])", "ł", s)
    s = re.sub(r"\\L(?![A-Za-z])", "Ł", s)
    return s


def convert_texttt(inner: str) -> str:
    cleaned = inner.replace(r"\allowbreak{}", "").replace(r"\allowbreak", "")
    cleaned = cleaned.replace(r"\_", "_").replace(r"\#", "#")
    norm = re.sub(r"\s+", " ", cleaned.strip())
    if norm in TEXTTT_MAP:
        return TEXTTT_MAP[norm]
    if re.fullmatch(r"\|+", norm):
        return f"{len(norm)} strokes" if len(norm) > 1 else "one stroke"
    out = norm.replace(":=", " defined as ").replace("@", "at ").replace("#", "hash ")
    out = out.replace(" / ", " divided by ").replace("/", " slash ")
    out = out.replace("[", "").replace("]", "")
    out = out.replace("_", " ").replace("-", " ")
    return re.sub(r"\s+", " ", out).strip()


def _convert_alltt_block(body: str) -> str:
    s = body
    s = re.sub(r"\\\((.*?)\\\)", lambda m: verbalize_inline_math(m.group(1)), s, flags=re.S)
    s = s.replace("ℚ", "Q").replace("ℕ", "N").replace("ℝ", "R").replace("↦", " maps to ")
    out_lines = []
    for raw_ln in s.splitlines():
        ln = raw_ln.strip()
        if not ln:
            continue
        if ln.startswith("--"):
            txt = ln.lstrip("- ").strip().replace("(#eval)", "using hash eval").replace("#eval", "hash eval")
            txt = txt.replace("(noncomputable the real numbers R)", "over the noncomputable real numbers R")
            txt = txt.replace("(noncomputable R)", "over the noncomputable real numbers R")
            out_lines.append(txt.rstrip(":"))
        elif ln.startswith("#eval"):
            parts = ln[5:].split("--", 1)
            expr = parts[0].strip().replace("/", " divided by ").replace(" - ", " minus ").replace(":", " in ")
            expr = re.sub(r"[()]", "", expr)
            comment = parts[1].strip() if len(parts) > 1 else ""
            out_lines.append(f"evaluate {expr}, {comment}" if comment else f"evaluate {expr}")
        elif ln.startswith("theorem ") or ln.startswith(":="):
            txt = ln
            txt = re.sub(r"^theorem\s+[A-Za-z0-9_]+\s*:\s*", "theorem, ", txt)
            txt = re.sub(
                r"deriv\s*\(\s*fun\s+x\s*:\s*[^|]+?\|x\|\s*\)\s*0\s*=\s*0",
                "the derivative of the absolute value of x at zero equals zero",
                txt,
            )
            txt = txt.replace("|x|", "absolute value of x")
            txt = txt.replace(":=", ", proved by ")
            txt = txt.replace("/", " divided by ")
            txt = txt.replace("=", " equals ")
            txt = txt.replace(":", " in ")
            txt = txt.replace("Real.log 0", "Real dot log of zero")
            txt = txt.replace("Real.log", "Real dot log")
            txt = txt.replace("deriv_zero_of_not_differentiableAt", "deriv zero of not differentiable at")
            txt = txt.replace("div_zero 1", "div zero of one")
            txt = txt.replace("div_zero", "div zero")
            txt = txt.replace("log_zero", "log zero")
            txt = txt.replace("...", "")
            txt = re.sub(r"[()]", "", txt)
            txt = txt.replace("_", " ").replace(".", " dot ")
            txt = re.sub(r"\s+", " ", txt).strip().rstrip(",")
            if txt.startswith(", proved by") and out_lines:
                out_lines[-1] = out_lines[-1].rstrip(".") + txt
            else:
                out_lines.append(txt)
        else:
            ln = ln.replace("|x|", "absolute value of x").replace("=", " equals ").replace(".", " dot ").replace("_", " ")
            out_lines.append(ln)
    return ". ".join(ln.rstrip(".") for ln in out_lines if ln) + "."


def _convert_tabularx_block(block: str) -> List[str]:
    m = re.search(r"\\begin\{tabularx\}\{[^}]*\}\{[^}]*\}(.*?)\\end\{tabularx\}", block, flags=re.S)
    if not m:
        return []
    body = m.group(1)
    body = re.sub(r"\\(?:toprule|midrule|bottomrule)\b", "", body)
    body = re.sub(r"\\addlinespace(?:\[[^\]]*\])?", "", body)
    raw_rows = [r.strip() for r in re.split(r"\\\\", body) if r.strip()]
    if len(raw_rows) < 2:
        return []
    headers = [c.strip() for c in re.split(r"(?<!\\)&", raw_rows[0])]
    segs = []
    for row in raw_rows[1:]:
        cells = [c.strip() for c in re.split(r"(?<!\\)&", row)]
        if not any(cells):
            continue
        parts = [cells[0].rstrip(".")]
        for h, c in zip(headers[1:], cells[1:]):
            if c:
                parts.append(f"{h}: {c.rstrip('.')}")
        segs.append(". ".join(parts) + ".")
    return segs


# ---------------------------------------------------------------------------
# Converters: LaTeX & Markdown -> Clean Spoken Prose
# ---------------------------------------------------------------------------

def convert_tex_fragment(raw: str) -> str:
    s = raw
    s = re.sub(r"(?m)(?<!\\)%.*$", "", s)
    s = unwrap_two_arg_macro(s, "texorpdfstring", choose_arg=1)

    for m in ("label", "chaptermark", "sectionmark", "index", "metaphoranchor", "metaphorcallback", "microtypesetup"):
        s = strip_macro(s, m)

    s = re.sub(r"\\begin\{alltt\}(.*?)\\end\{alltt\}", lambda m: " " + _convert_alltt_block(m.group(1)) + " ", s, flags=re.S)
    s = re.sub(r"\\begin\{(?:quote|itemize|enumerate|center|minipage)\}(?:\{[^}]*\})?", " ", s)
    s = re.sub(r"\\end\{(?:quote|itemize|enumerate|center|minipage)\}", " ", s)
    s = re.sub(r"\\(?:item|small|footnotesize)\b", " ", s)

    s = re.sub(r"\\\$(\d[\d{,}.]*)", lambda m: m.group(1).replace("{,}", ",") + " dollars", s)

    # Display math environments BEFORE \[...\] so \\[4pt] inside gather* never splits
    s = re.sub(
        r"\\begin\{(align\*?|gather\*?|multline\*?|equation\*?)\}(.*?)\\end\{\1\}",
        lambda m: " " + verbalize_display_math(m.group(2)) + " ",
        s,
        flags=re.S,
    )
    s = re.sub(r"(?<!\\)\\\[(.*?)(?<!\\)\\\]", lambda m: " " + verbalize_display_math(m.group(1)) + " ", s, flags=re.S)
    s = re.sub(r"\\\((.*?)\\\)", lambda m: verbalize_inline_math(m.group(1)), s, flags=re.S)
    s = re.sub(r"(?<!\\)\$(.*?)(?<!\\)\$", lambda m: verbalize_inline_math(m.group(1)), s, flags=re.S)
    s = re.sub(r"[~\s]*\\cite(?:\[[^\]]*\])?\{[^}]+\}", "", s)

    s = unwrap_macro(s, "texttt", convert_texttt)
    for _ in range(3):
        for cmd in ("term", "emph", "textsc", "textbf", "textit", "noindent"):
            s = unwrap_macro(s, cmd)
    s = s.replace(r"\noindent", "").replace(r"\itshape", "")
    s = s.replace(r"\allowbreak{}", "").replace(r"\allowbreak", "")
    s = s.replace(r"\S{}\S{}", "Sections ").replace(r"\S{}", "Section ").replace(r"\S ", "Section ")
    s = s.replace(r"\textasciitilde{}", "approximately ").replace(r"\textasciitilde", "approximately ")

    s = s.replace(r"\LaTeX{}", "Lay-tech").replace(r"\LaTeX", "Lay-tech")
    s = s.replace(r"\TeX{}", "Tech").replace(r"\TeX", "Tech")
    s = s.replace(r"\emdash{}", " — ").replace(r"\emdash", " — ")
    s = s.replace(r"\$", "$").replace(r"\%", " percent").replace(r"\&", "and").replace(r"\#", "hash ")
    s = s.replace(r"\,", " ").replace(r"\ ", " ")

    s = decode_accents(s)
    s = s.replace("~", " ").replace("---", " — ")
    s = re.sub(r"\b(\d+)--(\d+)\b", r"\1–\2", s)
    s = s.replace("--", "-")
    s = s.replace("``", '"').replace("''", '"')
    s = re.sub(r"`([^'\n]+)'", r"'\1'", s)
    s = re.sub(r"\*", " star ", s)
    s = re.sub(r"\s+\|\|\|\s+", " three strokes ", s)
    s = re.sub(r"\s+\|\|\s+", " two strokes ", s)
    s = re.sub(r"\s+\|\s+", " one stroke ", s)
    s = s.replace("|", "")

    return _polish_spoken_punctuation(s)


def convert_markdown_fragment(raw: str) -> str:
    s = raw
    # Display math $$...$$
    s = re.sub(r"\$\$(.*?)\$\$", lambda m: " " + verbalize_display_math(m.group(1)) + " ", s, flags=re.S)
    # Inline math $...$ (avoid matching escaped \$)
    s = re.sub(r"(?<!\\)\$([^$\n]+?)(?<!\\)\$", lambda m: verbalize_inline_math(m.group(1)), s)
    # Escaped currency \$
    s = re.sub(r"\\\$(\d[\d,.]*)", r"\1 dollars", s)
    # Markdown links [text](url) -> text
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    # Inline code `...`
    s = re.sub(r"`([^`]+)`", lambda m: convert_texttt(m.group(1)), s)
    # Bold / italic markers
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"\*([^*\n]+)\*", r"\1", s)
    s = re.sub(r"_([^_\n]+)_", r"\1", s)
    # HTML break tags if any
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.IGNORECASE)
    return _polish_spoken_punctuation(s)


def _polish_spoken_punctuation(s: str) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,.;:?!)])", r"\1", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+—\s+", " — ", s)
    s = s.replace("..", ".").replace(",.", ".").replace(".,", ",")
    return s


# ---------------------------------------------------------------------------
# Full Unit Parsers (.tex and .md)
# ---------------------------------------------------------------------------

def preprocess_text(raw: str, is_tex: bool, locks: List[Tuple[str, str]], audit: Optional[List[Dict[str, str]]] = None) -> Tuple[str, str, str]:
    """Return (clean_text, normalized_text, tts_text) for any LaTeX or Markdown prose fragment."""
    clean = convert_tex_fragment(raw) if is_tex else convert_markdown_fragment(raw)
    norm = normalize_for_tts(clean, audit=audit)
    tts = apply_phonetic_locks(norm, locks)
    return clean, norm, tts


def parse_tex_unit(index: int, filepath: str, locks: List[Tuple[str, str]]) -> Tuple[dict, List[Dict[str, str]]]:
    with open(filepath, "r", encoding="utf-8") as f:
        raw_tex = f.read()
    slug = Path(filepath).stem
    ch_audit: List[Dict[str, str]] = []
    segments: List[dict] = []

    def add_seg(seg_type: str, text: str):
        clean, norm, tts = preprocess_text(text, is_tex=True, locks=locks, audit=ch_audit)
        if clean:
            segments.append({"type": seg_type, "text": clean, "normalized_text": norm, "tts_text": tts})

    ch_m = re.search(r"\\chapter(\*?)\{([^}]+)\}", raw_tex)
    if ch_m:
        is_starred = (ch_m.group(1) == "*")
        raw_title = convert_tex_fragment(ch_m.group(2))
        m4b_title = raw_title if is_starred else f"Chapter {index}: {raw_title}"
    else:
        m4b_title = slug
    add_seg("chapter_title", m4b_title + ".")

    s = raw_tex
    epi_idx = s.find(r"\epigraph{")
    if epi_idx != -1:
        q_raw, p = read_braced_arg(s, epi_idx + len(r"\epigraph"))
        a_raw, p2 = read_braced_arg(s, p)
        add_seg("epigraph_quote", q_raw.replace(r"\itshape", "").strip())
        add_seg("epigraph_attribution", "Epigraph from " + a_raw.strip().lstrip("-").strip() + ".")
        s = s[:epi_idx] + s[p2:]

    aepi_idx = s.find(r"\authorialepigram{")
    if aepi_idx != -1:
        ae_raw, p2 = read_braced_arg(s, aepi_idx + len(r"\authorialepigram"))
        add_seg("authorial_epigram", ae_raw)
        s = s[:aepi_idx] + s[p2:]

    for cmd in ("chapter*", "chapter", "chaptermark", "sectionmark", "label"):
        s = strip_macro(s, cmd)
    for multi, n_args in ((r"\addcontentsline{", 3), (r"\markboth{", 2)):
        while multi in s:
            i = s.find(multi)
            p = i + len(multi) - 1
            for _ in range(n_args):
                _, p = read_braced_arg(s, p)
            s = s[:i] + s[p:]

    # Keep alltt blocks intact across internal blank lines before paragraph splitting
    s = re.sub(
        r"\\begin\{alltt\}(.*?)\\end\{alltt\}",
        lambda m: r"\begin{alltt}" + "\n".join(ln for ln in m.group(1).splitlines() if ln.strip()) + r"\end{alltt}",
        s,
        flags=re.S,
    )
    lines = [re.sub(r"(?<!\\)%.*$", "", ln) for ln in s.splitlines() if not re.match(r"^\s*%", ln)]
    blocks = [b.strip() for b in re.split(r"\n\s*\n", "\n".join(lines)) if b.strip()]
    for b in blocks:
        if r"\begin{tabularx}" in b:
            for row_txt in _convert_tabularx_block(b):
                add_seg("table_row", row_txt)
        elif b.startswith(r"\secwithmark{"):
            _, p = read_braced_arg(b, len(r"\secwithmark"))
            title, end_p = read_braced_arg(b, p)
            add_seg("section_title", title)
            if b[end_p:].strip():
                add_seg("paragraph", b[end_p:].strip())
        elif re.match(r"^\\section\*?(?:\[[^\]]*\])?\{", b):
            m_sec = re.match(r"^\\section\*?(?:\[[^\]]*\])?", b)
            title, end_p = read_braced_arg(b, m_sec.end())
            add_seg("section_title", title)
            if b[end_p:].strip():
                add_seg("paragraph", b[end_p:].strip())
        elif re.match(r"^\\subsection\*?(?:\[[^\]]*\])?\{", b):
            m_sub = re.match(r"^\\subsection\*?(?:\[[^\]]*\])?", b)
            title, end_p = read_braced_arg(b, m_sub.end())
            add_seg("subsection_title", title)
            if b[end_p:].strip():
                add_seg("paragraph", b[end_p:].strip())
        elif r"\item " in b or b.startswith(r"\begin{itemize}") or b.startswith(r"\begin{enumerate}"):
            parts = re.split(r"\\item\b", b)
            for part in parts:
                cleaned = re.sub(r"\\(?:begin|end)\{(?:itemize|enumerate)\}", "", part).strip()
                if cleaned:
                    add_seg("paragraph", cleaned)
        else:
            add_seg("paragraph", b)

    word_count = sum(len(seg["tts_text"].split()) for seg in segments)
    return {
        "index": index,
        "source_file": os.path.basename(filepath),
        "slug": slug,
        "m4b_title": m4b_title,
        "word_count": word_count,
        "segment_count": len(segments),
        "segments": segments,
    }, ch_audit


def parse_markdown_unit(index: int, filepath: str, locks: List[Tuple[str, str]]) -> Tuple[dict, List[Dict[str, str]]]:
    with open(filepath, "r", encoding="utf-8") as f:
        raw_md = f.read()
    slug = Path(filepath).stem
    ch_audit: List[Dict[str, str]] = []
    segments: List[dict] = []

    def add_seg(seg_type: str, text: str):
        clean, norm, tts = preprocess_text(text, is_tex=False, locks=locks, audit=ch_audit)
        if clean:
            segments.append({"type": seg_type, "text": clean, "normalized_text": norm, "tts_text": tts})

    m4b_title = slug
    # Keep fenced code blocks together before blank-line splitting
    raw_norm = re.sub(
        r"```[A-Za-z0-9_-]*\n(.*?)```",
        lambda m: "\n" + _convert_alltt_block(m.group(1)) + "\n",
        raw_md,
        flags=re.S,
    )
    blocks = [b.strip() for b in re.split(r"\n\s*\n", raw_norm) if b.strip()]
    for b in blocks:
        if re.fullmatch(r"[-*_]{3,}", b):
            continue
        hm = re.match(r"^(#{1,6})\s+(.+)$", b)
        if hm:
            lvl = len(hm.group(1))
            htext = hm.group(2).strip()
            if re.match(r"^PART\s+", htext, re.IGNORECASE):
                add_seg("part_header", htext + ".")
            elif lvl == 1 or re.match(r"^(?:Prologue|Chapter\s+\d+|Epilogue)\s*:", htext, re.IGNORECASE):
                m4b_title = convert_markdown_fragment(htext)
                add_seg("chapter_title", m4b_title + ".")
            elif lvl in (2, 4, 5):
                add_seg("section_title", htext)
            else:
                add_seg("subsection_title", htext)
        elif b.startswith(">"):
            quote_body = " ".join(ln.lstrip("> ").strip() for ln in b.splitlines())
            add_seg("blockquote", quote_body)
        else:
            add_seg("paragraph", b)

    word_count = sum(len(seg["tts_text"].split()) for seg in segments)
    return {
        "index": index,
        "source_file": os.path.basename(filepath),
        "slug": slug,
        "m4b_title": m4b_title,
        "word_count": word_count,
        "segment_count": len(segments),
        "segments": segments,
    }, ch_audit


def main() -> int:
    parser = argparse.ArgumentParser(description="Tetralogy Audio-Hardened TTS Preprocessor (.tex & .md)")
    parser.add_argument("--input-dir", required=True, help="Directory of chapter .tex or .md files")
    parser.add_argument("--out-dir", required=True, help="Output directory for speech_scripts JSON/TXT")
    parser.add_argument("--locks", default=str(DEFAULT_LOCKS_PATH), help="Path to phonetic_locks.json")
    parser.add_argument("--strict-digits", action="store_true", help="Exit non-zero if any [0-9] digit leaks into tts_text")
    args = parser.parse_args()

    locks = load_phonetic_locks(Path(args.locks))
    os.makedirs(args.out_dir, exist_ok=True)
    reset_inventory()

    candidates = sorted(
        p for p in glob.glob(os.path.join(args.input_dir, "*"))
        if os.path.isfile(p)
        and (p.endswith(".tex") or p.endswith(".md"))
        and os.path.basename(p) not in ("main.tex", "references.tex", "README.md")
    )
    if not candidates:
        print(f"No chapter .tex or .md files found in {args.input_dir}", file=sys.stderr)
        return 2

    total_words = 0
    leaked_digits = 0
    for idx, fpath in enumerate(candidates):
        if fpath.endswith(".tex"):
            chap, ch_audit = parse_tex_unit(idx, fpath, locks)
        else:
            chap, ch_audit = parse_markdown_unit(idx, fpath, locks)

        for seg in chap["segments"]:
            if re.search(r"\d", seg["tts_text"]):
                leaked_digits += 1

        total_words += chap["word_count"]
        json_path = os.path.join(args.out_dir, f"{chap['slug']}.json")
        txt_path = os.path.join(args.out_dir, f"{chap['slug']}.txt")
        with open(json_path, "w", encoding="utf-8") as jf:
            json.dump(chap, jf, indent=2, ensure_ascii=False)
        with open(txt_path, "w", encoding="utf-8") as tf:
            tf.write(f"=== {chap['m4b_title']} ({chap['word_count']} spoken words) ===\n\n")
            for seg in chap["segments"]:
                tf.write(seg["tts_text"] + "\n\n")
        print(
            f"[{idx:02d}] {chap['slug']:42s} | segments={chap['segment_count']:3d} | "
            f"words={chap['word_count']:5d} | norm_hits={len(ch_audit):3d}"
        )

    save_inventory(os.path.join(args.out_dir, "math_inventory.json"))
    print(f"Total spoken words across {len(candidates)} units: {total_words:,} | digit_leak_segments={leaked_digits}")
    if args.strict_digits and leaked_digits > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
