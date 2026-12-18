#!/usr/bin/env python3
"""
Deterministic Static Site Builder for the Philosophy of Mathematics Triptych Showcase.

Assembles /tmp/pom-site-dist/ (deployed to orphan gh-pages) directly from the
canonical release masters in POM_BUS_DIR/releases/, the LaTeX chapter/epigraph
sources in vol{1,2,3}-*/, and the deterministic SVG engravings in shared/covers/build_covers.py.

Generates:
  - index.html (with embedded live vector SVG emblems + OpenGraph/Twitter meta tags)
  - styles.css, app.js, .nojekyll, favicon.svg
  - og-card.png (1200x630 gallery triptych card)
  - fonts/pagella-{regular,italic,bold}.woff (self-hosted Latin subset of TeX Gyre Pagella)
  - pdfs/<Book>.pdf (same-origin inline-viewable covered Royal Octavo PDFs)
  - audio/vol{1,2,3}_excerpt.m4a (clean ~45s AAC prologue samples fading on a sentence pause)
  - Optionally writes SHA256SUMS.txt into --release-meta-dir for GitHub Release v1.2.0

Usage:
  PYTHONHASHSEED=0 python3 site/build_site.py \\
    --bus-dir /path/to/philosophy-of-mathematics-bus \\
    --out-dir /tmp/pom-site-dist
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO_ROOT / "shared" / "covers"))
import build_covers  # noqa: E402

CANONICAL_URL = "https://tryggth.github.io/philosophy-of-mathematics/"
DEFAULT_REPO = "tryggth/philosophy-of-mathematics"
DEFAULT_TAG = "v1.2.0"

FONT_SRC_DIR = Path("/usr/share/texmf/fonts/opentype/public/tex-gyre")
FONT_MAP = {
    "regular": "texgyrepagella-regular.otf",
    "italic": "texgyrepagella-italic.otf",
    "bold": "texgyrepagella-bold.otf",
}

VOL_SPECS: List[dict] = [
    {
        "key": "vol1",
        "slug": "conjecture",
        "roman": "Volume I",
        "title": "Conjecture",
        "subtitle": "How Unsolved Problems Begin, Endure, and End",
        "pdf_rel": "vol1-conjecture/Conjecture_v1.1.pdf",
        "m4b_rel": "vol1-conjecture/Conjecture_v1.1.m4b",
        "pdf_name": "Conjecture_v1.1.pdf",
        "m4b_name": "Conjecture_v1.1.m4b",
        "latex_dir": "vol1-conjecture/latex",
        "edition": "v1.1",
        "synopsis": (
            "How open mathematical claims originate in tables, margins, and machines, "
            "organize communities for centuries, yield to counterexamples or independence, "
            "and confront formal proof manufacturing in 2026."
        ),
        "bibtex_key": "walters2026conjecture",
        "part_label": "The Targets",
    },
    {
        "key": "vol2",
        "slug": "theory-building",
        "roman": "Volume II",
        "title": "Theory Building",
        "subtitle": "Architecture, Sight, and the Craft of Mathematics",
        "pdf_rel": "vol2-theory-building/Theory_Building_v1.2.pdf",
        "m4b_rel": "vol2-theory-building/Theory_Building_v1.2.m4b",
        "pdf_name": "Theory_Building_v1.2.pdf",
        "m4b_name": "Theory_Building_v1.2.m4b",
        "latex_dir": "vol2-theory-building/latex",
        "edition": "v1.2",
        "synopsis": (
            "The structural grammar of pruning, reifying, gating, evicting ambient axioms, "
            "and paying border tariffs—turning scattered proofs into habitable rooms with "
            "many entrances, culminating in an open operator calculus of mathematical sight."
        ),
        "bibtex_key": "walters2026theorybuilding",
        "part_label": "The Architecture",
    },
    {
        "key": "vol3",
        "slug": "intuition",
        "roman": "Volume III",
        "title": "Intuition",
        "subtitle": "One Word, Five Offices",
        "pdf_rel": "vol3-intuition/Intuition_v1.2.pdf",
        "m4b_rel": "vol3-intuition/Intuition_v1.2.m4b",
        "pdf_name": "Intuition_v1.2.pdf",
        "m4b_name": "Intuition_v1.2.m4b",
        "latex_dir": "vol3-intuition/latex",
        "edition": "v1.2",
        "synopsis": (
            "A third-person historical, mathematical, neurocognitive, and formal-methods "
            "inquiry into the single plastic instrument behind mathematical sight—and the "
            "five distinct offices assigned to intuition across four centuries."
        ),
        "bibtex_key": "walters2026intuition",
        "part_label": "The Navigator",
    },
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_pdf_pages(pdf_path: Path) -> int:
    out = subprocess.check_output(["pdfinfo", str(pdf_path)], text=True)
    m = re.search(r"^Pages:\s+(\d+)", out, re.M)
    if not m:
        raise RuntimeError(f"Could not parse page count from pdfinfo on {pdf_path}")
    return int(m.group(1))


def probe_m4b(m4b_path: Path) -> Tuple[float, List[dict]]:
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_chapters", str(m4b_path)],
        text=True,
    )
    data = json.loads(raw)
    total_sec = float(data["format"]["duration"])
    chapters: List[dict] = []
    for ch in data.get("chapters", []):
        st = float(ch["start_time"])
        en = float(ch["end_time"])
        chapters.append({
            "title": ch.get("tags", {}).get("title", "").strip(),
            "duration_sec": max(0.0, en - st),
        })
    return total_sec, chapters


def fmt_hms(sec: float) -> str:
    s = int(round(sec))
    return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}"


def fmt_hm_short(sec: float) -> str:
    s = int(round(sec))
    h = s // 3600
    m = int(round((s % 3600) / 60.0))
    if m == 60:
        h += 1
        m = 0
    return f"{h}h {m:02d}m"


def fmt_ms(sec: float) -> str:
    s = int(round(sec))
    return f"{s // 60}:{s % 60:02d}"


def fmt_mb(n_bytes: int) -> str:
    return f"{round(n_bytes / (1024 * 1024)):.0f} MB"


# ---------------------------------------------------------------------------
# Deterministic LaTeX Chapter Title & Epigraph Attribution Extractor
# ---------------------------------------------------------------------------

_ACCENTS = {
    (r"\'", "a"): "á", (r"\'", "e"): "é", (r"\'", "i"): "í", (r"\'", "o"): "ó", (r"\'", "u"): "ú",
    (r"\'", "A"): "Á", (r"\'", "E"): "É", (r"\'", "I"): "Í", (r"\'", "O"): "Ó", (r"\'", "U"): "Ú",
    (r"\`", "a"): "à", (r"\`", "e"): "è", (r"\`", "u"): "ù",
    (r'\"', "a"): "ä", (r'\"', "o"): "ö", (r'\"', "u"): "ü", (r'\"', "A"): "Ä", (r'\"', "O"): "Ö", (r'\"', "U"): "Ü",
    (r"\^", "a"): "â", (r"\^", "e"): "ê", (r"\^", "i"): "î", (r"\^", "o"): "ô", (r"\^", "u"): "û",
    (r"\v", "s"): "š", (r"\v", "c"): "č", (r"\v", "z"): "ž", (r"\H", "o"): "ő", (r"\H", "u"): "ű",
    (r"\c", "c"): "ç", (r"\~", "n"): "ñ",
}


def _read_braced(text: str, start_idx: int) -> Tuple[str, int]:
    """Read balanced {...} content starting at index of '{'."""
    depth = 0
    i = start_idx
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[start_idx + 1 : i], i + 1
        i += 1
    raise ValueError(f"Unbalanced brace at index {start_idx}")


def clean_tex_text(s: str) -> str:
    s = re.sub(r"~?\\cite\{[^}]*\}", "", s)
    s = re.sub(r"\\emph\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textit\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textbf\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textsc\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\texttt\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\[,;:]", " ", s)
    s = s.replace(r"\&", "&").replace("~", " ").replace("---", "—").replace("--", "–")
    s = s.replace("``", "“").replace("''", "”").replace("`", "‘")
    # Convert LaTeX accent macros like \'e, \'{e}, \"o, \H{o}
    for (cmd, ch), uni in _ACCENTS.items():
        s = s.replace(f"{cmd}{{{ch}}}", uni)
        s = s.replace(f"{cmd}{ch}", uni)
        s = s.replace(f"{{{cmd}{ch}}}", uni)
    s = re.sub(r"\\([a-zA-Z]+)", "", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip()
    s = s.lstrip("—–- ").strip()
    return s


def extract_latex_syllabus(latex_dir: Path) -> List[dict]:
    files = sorted(p for p in latex_dir.glob("ch*.tex") if p.is_file())
    if len(files) != 11:
        raise RuntimeError(f"Expected 11 ch*.tex files in {latex_dir}, found {len(files)}")
    units: List[dict] = []
    for idx, fpath in enumerate(files):
        txt = fpath.read_text(encoding="utf-8")
        # Chapter title
        m_ch = re.search(r"\\chapter\*?\s*(?:\[[^\]]*\])?\s*\{", txt)
        if not m_ch:
            raise RuntimeError(f"Missing \\chapter in {fpath}")
        raw_title, _ = _read_braced(txt, m_ch.end() - 1)
        title = clean_tex_text(raw_title)

        # Epigraph attribution (second braced argument)
        epigraph_attr = ""
        m_ep = re.search(r"\\epigraph\s*\{", txt)
        if m_ep:
            _, after_q = _read_braced(txt, m_ep.end() - 1)
            j = after_q
            while j < len(txt) and txt[j].isspace():
                j += 1
            if j < len(txt) and txt[j] == "{":
                raw_attr, _ = _read_braced(txt, j)
                epigraph_attr = clean_tex_text(raw_attr)
                # Keep crisp author + work/year credit (strip trailing redundant punctuation)
                epigraph_attr = epigraph_attr.rstrip(".")

        if idx == 0:
            code = "Pro."
            title = re.sub(r"^Prologue:\s*", "", title)
        elif idx == 10:
            code = "Epi."
            title = re.sub(r"^Epilogue:\s*", "", title)
        else:
            code = f"Ch. {idx}"

        units.append({
            "index": idx,
            "code": code,
            "title": title,
            "epigraph_attr": epigraph_attr,
        })
    return units


# ---------------------------------------------------------------------------
# Audio Excerpt Extraction (~45s clean sentence-pause cut, cosine fade-out)
# ---------------------------------------------------------------------------

def pick_cut_timestamp(m4b_path: Path, target_min: float = 41.0, target_max: float = 50.0) -> float:
    proc = subprocess.run(
        ["ffmpeg", "-t", "58", "-i", str(m4b_path), "-af", "silencedetect=noise=-38dB:d=0.28", "-f", "null", "-"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
        check=True,
    )
    starts: List[float] = []
    pairs: List[Tuple[float, float]] = []
    cur_start: Optional[float] = None
    for line in proc.stderr.splitlines():
        ms = re.search(r"silence_start:\s*([0-9.]+)", line)
        me = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if ms:
            cur_start = float(ms.group(1))
            starts.append(cur_start)
        elif me and cur_start is not None:
            dur = float(me.group(2))
            pairs.append((cur_start, dur))
            cur_start = None

    candidates = [(st, dur) for st, dur in pairs if target_min <= st <= target_max]
    if candidates:
        # Prefer the longest natural sentence pause closest to 46s
        best_st, best_dur = max(candidates, key=lambda x: (round(x[1], 2), -abs(x[0] - 46.0)))
        return min(best_st + min(0.22, best_dur * 0.65), 50.0)
    wider = [(st, dur) for st, dur in pairs if 38.0 <= st <= 52.0]
    if wider:
        best_st, _ = min(wider, key=lambda x: abs(x[0] - 45.0))
        return best_st + 0.15
    return 45.0


def extract_excerpt(m4b_path: Path, out_m4a: Path) -> float:
    out_m4a.parent.mkdir(parents=True, exist_ok=True)
    cut_sec = pick_cut_timestamp(m4b_path)
    fade_d = 1.5
    fade_st = max(0.0, cut_sec - fade_d)
    cmd = [
        "ffmpeg", "-y",
        "-i", str(m4b_path),
        "-t", f"{cut_sec:.3f}",
        "-vn",
        "-af", f"afade=t=out:st={fade_st:.3f}:d={fade_d:.3f}:curve=qsin",
        "-ar", "44100",
        "-ac", "1",
        "-c:a", "aac",
        "-b:a", "64k",
        "-movflags", "+faststart",
        str(out_m4a),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(out_m4a)],
        text=True,
    ).strip()
    dur = float(raw)
    if not (40.0 <= dur <= 52.0):
        raise RuntimeError(f"Excerpt duration out of expected [40, 52]s window: {dur:.2f}s ({out_m4a})")
    return dur


# ---------------------------------------------------------------------------
# Self-Hosted TeX Gyre Pagella Webfont Subsetting (WOFF via fontTools)
# ---------------------------------------------------------------------------

def build_webfonts(fonts_out: Path) -> List[str]:
    fonts_out.mkdir(parents=True, exist_ok=True)
    written: List[str] = []
    use_woff = False
    try:
        from fontTools import subset  # type: ignore
        use_woff = True
    except ImportError:
        use_woff = False

    unicodes = "U+0020-00FF,U+2010-2026,U+2032-2033,U+2190-21FF,U+2212,U+0152-0153,U+0160-0161,U+017D-017E"
    for weight_name, filename in FONT_MAP.items():
        src = FONT_SRC_DIR / filename
        if not src.exists():
            raise FileNotFoundError(f"TeX Gyre Pagella OTF missing: {src}")
        dst = fonts_out / f"pagella-{weight_name}.woff"
        if use_woff:
            options = subset.Options()
            options.flavor = "woff"
            options.layout_features = ["kern", "liga", "smcp", "onum", "lnum", "tnum"]
            options.desubroutinize = True
            font = subset.load_font(str(src), options)
            subsetter = subset.Subsetter(options=options)
            subsetter.populate(unicodes=subset.parse_unicodes(unicodes))
            subsetter.subset(font)
            subset.save_font(font, str(dst), options)
        else:
            shutil.copy2(src, dst)
        written.append(f"{dst.name} ({dst.stat().st_size:,} B)")
    return written


# ---------------------------------------------------------------------------
# BibTeX & HTML Renderer
# ---------------------------------------------------------------------------

def build_bibtex_map(volumes_data: List[dict], repo: str, tag: str) -> Dict[str, str]:
    out: Dict[str, str] = {}
    for v in volumes_data:
        out[v["key"]] = (
            f"@book{{{v['bibtex_key']},\n"
            f"  author    = {{Walters, James F.}},\n"
            f"  title     = {{{v['title']}: {v['subtitle']}}},\n"
            f"  series    = {{Philosophy of Mathematics}},\n"
            f"  volume    = {{{v['roman'].replace('Volume ', '')}}},\n"
            f"  year      = {{2026}},\n"
            f"  edition   = {{{v['edition']}}},\n"
            f"  url       = {{{CANONICAL_URL}#{v['slug']}}},\n"
            f"  note      = {{Open-access Royal Octavo PDF ({v['pages']} pp.) and chaptered M4B audiobook ({v['hms']}); release {tag} at https://github.com/{repo}/releases/tag/{tag}}}\n"
            f"}}"
        )
    out["series"] = "\n\n".join(out[v["key"]] for v in volumes_data)
    return out


def render_monolith_html(v: dict, repo: str, tag: str) -> str:
    esc = html.escape
    pdf_href = f"./pdfs/{v['pdf_name']}"
    m4b_href = f"https://github.com/{repo}/releases/download/{tag}/{v['m4b_name']}"
    audio_href = f"./audio/{v['key']}_excerpt.m4a"
    emblem = build_covers.build_emblem_svg(v["key"])

    syl_rows: List[str] = []
    for u in v["syllabus"]:
        epi_html = f'<span class="syl-epi">{esc(u["epigraph_attr"])}</span>' if u["epigraph_attr"] else ""
        syl_rows.append(
            f'              <li class="syllabus-item">\n'
            f'                <span class="syl-idx">{esc(u["code"])}</span>\n'
            f'                <span class="syl-body"><span class="syl-title">{esc(u["title"])}</span>{epi_html}</span>\n'
            f'                <span class="syl-dur">{esc(u["dur_ms"])}</span>\n'
            f'              </li>'
        )
    syl_html = "\n".join(syl_rows)

    return f"""        <article
          class="monolith"
          id="vol-{v['slug']}"
          data-vol="{v['key']}"
          data-slug="{v['slug']}"
          data-pinned="false"
          tabindex="0"
          role="region"
          aria-expanded="false"
          aria-label="{esc(v['roman'])}: {esc(v['title'])} — {esc(v['subtitle'])}"
        >
          <div class="monolith-frame" aria-hidden="true"></div>
          <span class="corner-mark corner-tl" aria-hidden="true"></span>
          <span class="corner-mark corner-tr" aria-hidden="true"></span>
          <span class="corner-mark corner-bl" aria-hidden="true"></span>
          <span class="corner-mark corner-br" aria-hidden="true"></span>
          <div class="specular-layer" aria-hidden="true"></div>

          <div class="monolith-inner">
            <header class="monolith-head">
              <div class="monolith-overline-row">
                <span class="vol-roman">{esc(v['roman'])} &middot; {esc(v['part_label'])}</span>
                <span class="pin-bar">
                  <span class="pin-pill">Pinned &middot; Esc</span>
                  <button type="button" class="unpin-btn" aria-label="Unpin {esc(v['title'])}">&times;</button>
                </span>
              </div>
              <div class="vol-rule" aria-hidden="true"></div>
              <h2 class="vol-title">{esc(v['title'])}</h2>
              <p class="vol-subtitle">{esc(v['subtitle'])}</p>
            </header>

            <div class="emblem-wrap" aria-hidden="true">
              {emblem}
            </div>

            <div class="rest-whisper">
              <span>{v['pages']} pp. &middot; {esc(v['hms'])} &middot; {esc(v['edition'])}</span>
              <span class="rest-cta">Hover, tap, or press {v['key'][-1]} to open</span>
            </div>

            <div class="action-deck">
              <p class="vol-synopsis">{esc(v['synopsis'])}</p>

              <div class="meta-pills">
                <span class="meta-pill">Royal Octavo &middot; {v['pages']} pp.</span>
                <span class="meta-pill">PDF &middot; {esc(v['pdf_mb'])}</span>
                <span class="meta-pill">Audio &middot; {esc(v['hms'])}</span>
                <span class="meta-pill">11 Chapters &middot; {esc(v['edition'])}</span>
              </div>

              <div class="primary-actions">
                <div class="pdf-pair">
                  <a
                    class="btn btn-primary"
                    href="{esc(pdf_href)}"
                    target="_blank"
                    rel="noopener"
                    aria-label="Read {esc(v['title'])} PDF inline ({v['pages']} pages)"
                  >Read Book (PDF)</a>
                  <a
                    class="icon-btn"
                    href="{esc(pdf_href)}"
                    download="{esc(v['pdf_name'])}"
                    title="Download {esc(v['pdf_name'])}"
                    aria-label="Download {esc(v['title'])} PDF"
                  >
                    <svg width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                      <path d="M8 2.5v8"/>
                      <path d="M4.5 7.5 8 11l3.5-3.5"/>
                      <path d="M3 13.5h10"/>
                    </svg>
                  </a>
                </div>

                <a
                  class="btn btn-secondary"
                  href="{esc(m4b_href)}"
                  rel="noopener"
                  aria-label="Download {esc(v['title'])} audiobook M4B ({esc(v['hm_short'])}, {esc(v['m4b_mb'])})"
                >
                  <strong>Audiobook (.m4b)</strong>
                  <span class="btn-meta">{esc(v['hm_short'])} &middot; {esc(v['m4b_mb'])}</span>
                </a>
              </div>

              <p class="compat-note">DRM-free chaptered M4B &middot; Apple Books, VLC, BookPlayer, Smart AudioBook Player</p>

              <div class="audio-strip">
                <audio class="excerpt-audio" data-vol="{v['key']}" preload="metadata" src="{esc(audio_href)}"></audio>
                <button
                  type="button"
                  class="audio-btn"
                  data-vol="{v['key']}"
                  data-playing="false"
                  aria-label="Listen to 45s prologue sample of {esc(v['title'])}"
                >
                  <span class="ring-wrap" aria-hidden="true">
                    <svg class="progress-ring" viewBox="0 0 28 28">
                      <circle class="ring-track" cx="14" cy="14" r="11"/>
                      <circle class="ring-fill" cx="14" cy="14" r="11"/>
                    </svg>
                    <span class="ring-glyph">&#9654;</span>
                  </span>
                  <span class="audio-label">Listen to 45s Sample</span>
                </button>
                <input
                  type="range"
                  class="audio-scrub"
                  min="0"
                  max="1000"
                  value="0"
                  aria-label="Seek {esc(v['title'])} prologue sample"
                />
                <span class="audio-time">0:00 / {esc(fmt_ms(v['excerpt_dur']))}</span>
              </div>

              <div class="utility-row">
                <button
                  type="button"
                  class="util-btn syllabus-toggle"
                  aria-expanded="false"
                  aria-controls="syllabus-{v['key']}"
                >Contents &amp; Epigraphs (11)</button>
                <button type="button" class="util-btn cite-vol-btn">Cite (BibTeX)</button>
              </div>

              <div class="syllabus-drawer" id="syllabus-{v['key']}" data-open="false" aria-label="{esc(v['title'])} contents and epigraphs">
                <ol class="syllabus-list">
{syl_html}
                </ol>
              </div>
            </div>
          </div>
        </article>"""


def render_index_html(volumes_data: List[dict], bibtex_map: Dict[str, str], repo: str, tag: str) -> str:
    esc = html.escape
    monoliths = "\n\n".join(render_monolith_html(v, repo, tag) for v in volumes_data)
    bibtex_json = json.dumps(bibtex_map, ensure_ascii=False).replace("</", "<\\/")
    desc = (
        "Open-access Royal Octavo monographs and DRM-free chaptered M4B audiobooks by "
        "James F. Walters: Conjecture (Vol. I), Theory Building (Vol. II), and Intuition (Vol. III)."
    )
    release_url = f"https://github.com/{repo}/releases/tag/{tag}"
    repo_url = f"https://github.com/{repo}"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Philosophy of Mathematics — Volumes I–III | James F. Walters</title>
  <meta name="description" content="{esc(desc)}" />
  <meta name="author" content="James F. Walters" />
  <meta name="theme-color" content="#090C11" />
  <link rel="icon" type="image/svg+xml" href="./favicon.svg" />
  <link rel="canonical" href="{CANONICAL_URL}" />

  <!-- OpenGraph / LinkedIn Triptych Card -->
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Philosophy of Mathematics — Volumes I–III" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{CANONICAL_URL}" />
  <meta property="og:image" content="{CANONICAL_URL}og-card.png" />
  <meta property="og:image:type" content="image/png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Royal Octavo covers of Conjecture, Theory Building, and Intuition over obsidian stone" />

  <!-- Twitter / X Summary Card -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Philosophy of Mathematics — Volumes I–III" />
  <meta name="twitter:description" content="{esc(desc)}" />
  <meta name="twitter:image" content="{CANONICAL_URL}og-card.png" />

  <link rel="preload" href="./fonts/pagella-regular.woff" as="font" type="font/woff" crossorigin />
  <link rel="preload" href="./fonts/pagella-bold.woff" as="font" type="font/woff" crossorigin />
  <link rel="stylesheet" href="./styles.css" />
</head>
<body>
  <div class="ambient-glow" aria-hidden="true"></div>
  <div class="grain-overlay" aria-hidden="true"></div>

  <header class="masthead">
    <h1 class="sr-only">Philosophy of Mathematics — Volumes I to III by James F. Walters</h1>
    <div class="masthead-top">
      <span>Philosophy of Mathematics</span>
      <span class="masthead-sep" aria-hidden="true">&middot;</span>
      <span class="masthead-author">James F. Walters</span>
    </div>
    <p class="masthead-thesis">Mathematical practice, conceptual architecture, and human intuition in the age of formal verification</p>
  </header>

  <main class="stage-wrap">
    <section class="stage" id="triptych-stage" aria-label="Published volumes triptych">
{monoliths}
    </section>
  </main>

  <footer class="whisper-bar">
    <div class="whisper-left">Volume IV &middot; Steering &mdash; In Preparation</div>
    <div class="whisper-right">
      <span class="kbd-hint">Keys 1&ndash;3 &middot; Esc</span>
      <a class="whisper-link" href="{esc(release_url)}" target="_blank" rel="noopener">Release {esc(tag)}</a>
      <a class="whisper-link" href="{esc(repo_url)}" target="_blank" rel="noopener">GitHub Repository</a>
      <button type="button" class="whisper-link" id="cite-series-btn">Cite (BibTeX)</button>
    </div>
  </footer>

  <div class="toast" id="toast" role="status" aria-live="polite" data-visible="false"></div>
  <script type="application/json" id="bibtex-data">{bibtex_json}</script>
  <script src="./app.js" defer></script>
</body>
</html>
"""


def build_site(
    bus_dir: Path,
    out_dir: Path,
    repo: str,
    tag: str,
    release_meta_dir: Optional[Path] = None,
) -> dict:
    releases_dir = bus_dir / "releases"
    if not releases_dir.is_dir():
        raise FileNotFoundError(f"Drive bus releases/ directory not found at {releases_dir}")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "pdfs").mkdir(parents=True, exist_ok=True)
    (out_dir / "audio").mkdir(parents=True, exist_ok=True)
    (out_dir / "fonts").mkdir(parents=True, exist_ok=True)

    # 1. Self-hosted TeX Gyre Pagella webfonts
    font_notes = build_webfonts(out_dir / "fonts")
    print("[fonts]", ", ".join(font_notes), flush=True)

    # 2. Favicon & 1200x630 OpenGraph triptych card
    (out_dir / "favicon.svg").write_text(build_covers.build_favicon_svg(), encoding="utf-8")
    og_path = build_covers.generate_og_card(out_dir)
    # Remove intermediate og_card.svg from deployed gh-pages root
    og_svg = out_dir / "og_card.svg"
    if og_svg.exists():
        og_svg.unlink()
    print(f"[og-card] {og_path} ({og_path.stat().st_size:,} B)", flush=True)

    # 3. Volume metadata, PDFs, 45s excerpts, and 11-unit syllabi
    volumes_data: List[dict] = []
    sha_lines: List[str] = []

    for spec in VOL_SPECS:
        pdf_src = releases_dir / spec["pdf_rel"]
        m4b_src = releases_dir / spec["m4b_rel"]
        if not pdf_src.is_file() or pdf_src.stat().st_size == 0:
            raise FileNotFoundError(f"Missing PDF master: {pdf_src}")
        if not m4b_src.is_file() or m4b_src.stat().st_size == 0:
            raise FileNotFoundError(f"Missing M4B master: {m4b_src}")

        pages = probe_pdf_pages(pdf_src)
        pdf_sz = pdf_src.stat().st_size
        pdf_sha = sha256_file(pdf_src)

        total_sec, chaps = probe_m4b(m4b_src)
        m4b_sz = m4b_src.stat().st_size
        m4b_sha = sha256_file(m4b_src)
        if len(chaps) != 11:
            raise RuntimeError(f"Expected 11 M4B chapters in {m4b_src}, found {len(chaps)}")

        sha_lines.append(f"{pdf_sha}  {spec['pdf_name']}")
        sha_lines.append(f"{m4b_sha}  {spec['m4b_name']}")

        # Copy same-origin PDF for instant inline reading
        pdf_dst = out_dir / "pdfs" / spec["pdf_name"]
        shutil.copy2(pdf_src, pdf_dst)

        # Extract ~45s sentence-boundary AAC excerpt
        excerpt_dst = out_dir / "audio" / f"{spec['key']}_excerpt.m4a"
        excerpt_dur = extract_excerpt(m4b_src, excerpt_dst)

        # Merge LaTeX chapter/epigraph credits with exact M4B chapter durations
        latex_units = extract_latex_syllabus(REPO_ROOT / spec["latex_dir"])
        syllabus = []
        for u, ch in zip(latex_units, chaps):
            syllabus.append({
                "index": u["index"],
                "code": u["code"],
                "title": u["title"],
                "epigraph_attr": u["epigraph_attr"],
                "dur_sec": ch["duration_sec"],
                "dur_ms": fmt_ms(ch["duration_sec"]),
            })

        v_entry = {
            **spec,
            "pages": pages,
            "pdf_bytes": pdf_sz,
            "pdf_mb": fmt_mb(pdf_sz),
            "pdf_sha256": pdf_sha,
            "total_sec": total_sec,
            "hms": fmt_hms(total_sec),
            "hm_short": fmt_hm_short(total_sec),
            "m4b_bytes": m4b_sz,
            "m4b_mb": fmt_mb(m4b_sz),
            "m4b_sha256": m4b_sha,
            "excerpt_dur": excerpt_dur,
            "excerpt_bytes": excerpt_dst.stat().st_size,
            "syllabus": syllabus,
        }
        volumes_data.append(v_entry)
        print(
            f"[{spec['key']}] pages={pages} pdf={pdf_sz:,}B m4b={fmt_hms(total_sec)}/{m4b_sz:,}B "
            f"excerpt={excerpt_dur:.2f}s/{excerpt_dst.stat().st_size:,}B chapters={len(syllabus)}",
            flush=True,
        )

    # 4. Write HTML, CSS, JS, .nojekyll
    bibtex_map = build_bibtex_map(volumes_data, repo, tag)
    (out_dir / "index.html").write_text(render_index_html(volumes_data, bibtex_map, repo, tag), encoding="utf-8")
    shutil.copy2(SITE_SRC / "styles.css", out_dir / "styles.css")
    shutil.copy2(SITE_SRC / "app.js", out_dir / "app.js")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    # 5. Optional Release SHA256SUMS.txt
    if release_meta_dir is not None:
        release_meta_dir.mkdir(parents=True, exist_ok=True)
        sums_path = release_meta_dir / "SHA256SUMS.txt"
        sums_path.write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
        print(f"[checksums] wrote {sums_path} ({len(sha_lines)} entries)", flush=True)

    return {"volumes": volumes_data, "out_dir": str(out_dir)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Philosophy of Mathematics Triptych static showcase.")
    parser.add_argument(
        "--bus-dir",
        default=os.environ.get("POM_BUS_DIR", "/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus"),
        help="Path to mounted philosophy-of-mathematics-bus directory",
    )
    parser.add_argument("--out-dir", default="/tmp/pom-site-dist", help="Output directory for built static site")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="GitHub owner/repo slug")
    parser.add_argument("--release-tag", default=DEFAULT_TAG, help="GitHub Release tag for .m4b downloads")
    parser.add_argument(
        "--release-meta-dir",
        default="/tmp/pom-012-release",
        help="Optional directory to write SHA256SUMS.txt for the Release assets",
    )
    args = parser.parse_args()

    meta_dir = Path(args.release_meta_dir) if args.release_meta_dir else None
    build_site(Path(args.bus_dir), Path(args.out_dir), args.repo, args.release_tag, meta_dir)
    print(f"SITE_BUILD_OK -> {args.out_dir}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
