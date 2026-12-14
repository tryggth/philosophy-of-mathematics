#!/usr/bin/env python3
"""
Unified Chaptered AAC/M4B Audiobook Synthesizer & Metadata Tagger for the
Philosophy of Mathematics Tetralogy.

Synthesizes preprocessed chapter JSON scripts (from tts_preprocess.py) using
Kokoro ONNX (default voice bm_george, en-gb, speed=0.97) with SHA-256 WAV chunk
caching, masters chapters via ffmpeg loudnorm (I=-16 LUFS, TP=-1.5 dBTP, 44.1kHz
mono 64k AAC), and packages a chaptered .m4b audiobook with FFMETADATA1 chapter
markers and optional embedded cover art.

Usage:
  python3 shared/audiobook/build_m4b.py \\
    --scripts-dir build/vol3/speech_scripts \\
    --work-dir build/vol3/audio \\
    --out-m4b dist/Intuition_v1.m4b \\
    --title "Intuition: One Word, Five Offices" \\
    --album "Intuition" \\
    --model-dir /path/to/kokoro-models
"""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from typing import List, Optional, Tuple

SR = 24000
MAX_CHUNK_CHARS = 360
_KOKORO = None


def get_kokoro(model_onnx: str, model_voices: str):
    global _KOKORO
    if _KOKORO is None:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        so = ort.SessionOptions()
        so.intra_op_num_threads = int(os.environ.get("KOKORO_INTRA_THREADS", "4"))
        so.inter_op_num_threads = 1
        so.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        sess = ort.InferenceSession(model_onnx, sess_options=so, providers=["CPUExecutionProvider"])
        _KOKORO = Kokoro.from_session(sess, model_voices)
    return _KOKORO


def _protect_abbrev_dots(text: str) -> str:
    s = re.sub(
        r"\b((?:[A-Z]\.){2,4})(?=\s+[a-z0-9\"(]|\s*$|\s*[;,:\)])",
        lambda m: m.group(1).replace(".", "\u2024"),
        text,
    )
    s = re.sub(r"\b([A-Z])\.([A-Z])\.([A-Z])\.", lambda m: f"{m.group(1)}\u2024{m.group(2)}\u2024{m.group(3)}.", s)
    s = re.sub(r"\b([A-Z])\.([A-Z])\.", lambda m: f"{m.group(1)}\u2024{m.group(2)}.", s)
    s = re.sub(r"\b([A-Z])\.(?=\s+[A-Z])", lambda m: f"{m.group(1)}\u2024", s)
    return s


def chunk_text(text: str, max_chars: int = MAX_CHUNK_CHARS) -> List[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    if len(text) <= max_chars:
        return [text]

    protected = _protect_abbrev_dots(text)
    sents = re.split(
        r'(?<=[.!?])\s+(?=[A-Z0-9"(\'])|(?<=[.!?]")\s+(?=[A-Z0-9"(\'])|(?<=[.!?]\')\s+(?=[A-Z0-9"(\'])',
        protected,
    )
    sents = [s.replace("\u2024", ".") for s in sents]

    chunks: List[str] = []
    buf = ""
    for sent in sents:
        if len(sent) > max_chars:
            if buf:
                chunks.append(buf)
                buf = ""
            sub_parts = re.split(r"(?<=[;—])\s+|(?<=,)\s+", sent)
            sub_buf = ""
            for p in sub_parts:
                if not sub_buf:
                    sub_buf = p
                elif len(sub_buf) + 1 + len(p) <= max_chars:
                    sub_buf += " " + p
                else:
                    chunks.append(sub_buf)
                    sub_buf = p
            while len(sub_buf) > max_chars:
                cut = sub_buf.rfind(" ", 0, max_chars)
                if cut <= 0:
                    cut = max_chars
                chunks.append(sub_buf[:cut].strip())
                sub_buf = sub_buf[cut:].strip()
            if sub_buf:
                chunks.append(sub_buf)
            continue

        if not buf:
            buf = sent
        elif len(buf) + 1 + len(sent) <= max_chars:
            buf += " " + sent
        else:
            chunks.append(buf)
            buf = sent
    if buf:
        chunks.append(buf)
    return chunks


def prepare_kokoro_input(text: str) -> str:
    """Convert dotted initialisms to hyphenated form at the Kokoro G2P boundary."""
    t = text
    for dotted, hyph in (
        ("B.C.E.", "B-C-E"),
        ("C.E.", "C-E"),
        ("A.M.", "A-M"),
        ("B.M.", "B-M"),
        ("M.S.C.", "M-S-C"),
        ("A.F.P.", "A-F-P"),
    ):
        t = re.sub(re.escape(dotted) + r"(?=$|\s+[A-Z])", hyph + ".", t)
        t = t.replace(dotted, hyph)
    return re.sub(r"\s+", " ", t).strip()


def pre_pause_ms(seg_type: str) -> int:
    return {"section_title": 1000, "subsection_title": 850, "list_item": 500, "blockquote": 500}.get(seg_type, 0)


def post_pause_ms(seg_type: str) -> int:
    return {
        "book_intro": 1200, "part_header": 1400, "chapter_title": 1200,
        "epigraph_quote": 550, "epigraph_attribution": 900, "authorial_epigram": 1200,
        "section_title": 700, "subsection_title": 600, "list_item": 420,
        "blockquote": 500, "paragraph": 380,
    }.get(seg_type, 380)


def synthesize_chapter(task: Tuple[str, str, str, str, str, float]) -> dict:
    import numpy as np
    import soundfile as sf

    json_path, work_dir, model_onnx, model_voices, voice, speed = task
    cache_dir = os.path.join(work_dir, "tts_cache")
    raw_dir = os.path.join(work_dir, "raw_chapters")
    norm_dir = os.path.join(work_dir, "norm_chapters")
    os.makedirs(cache_dir, exist_ok=True)
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(norm_dir, exist_ok=True)

    t0 = time.monotonic()
    with open(json_path, "r", encoding="utf-8") as f:
        chap = json.load(f)

    def silence(ms: int) -> np.ndarray:
        return np.zeros(int(round(SR * ms / 1000.0)), dtype=np.float32)

    def synth_chunk(text: str) -> np.ndarray:
        k_text = prepare_kokoro_input(text)
        digest = hashlib.sha256(f"kokoro|{voice}|{speed:.3f}|{k_text}".encode("utf-8")).hexdigest()
        cpath = os.path.join(cache_dir, f"{digest}.wav")
        if os.path.exists(cpath) and os.path.getsize(cpath) > 44:
            samples, sr = sf.read(cpath, dtype="float32")
            if sr == SR:
                return samples
        k = get_kokoro(model_onnx, model_voices)
        lang = "en-gb" if voice.startswith("b") else "en-us"
        samples, sr = k.create(k_text, voice=voice, speed=speed, lang=lang)
        samples = np.asarray(samples, dtype=np.float32)
        if sr != SR:
            raise RuntimeError(f"Expected SR {SR}, got {sr}")
        tmp_path = f"{cpath}.{os.getpid()}.tmp.wav"
        sf.write(tmp_path, samples, SR, subtype="PCM_16")
        os.replace(tmp_path, cpath)
        return samples

    idx = chap["index"]
    pieces: List[np.ndarray] = [silence(250)]
    prev_type = None
    total_chunks = 0

    for seg in chap["segments"]:
        seg_type = seg["type"]
        if prev_type is not None:
            pieces.append(silence(max(post_pause_ms(prev_type), pre_pause_ms(seg_type))))
        for ci, ch in enumerate(chunk_text(seg["tts_text"], MAX_CHUNK_CHARS)):
            if ci > 0:
                pieces.append(silence(180))
            pieces.append(synth_chunk(ch))
            total_chunks += 1
        prev_type = seg_type

    pieces.append(silence(2000))
    full = np.concatenate(pieces)
    peak = float(np.max(np.abs(full))) if len(full) else 0.0
    if peak > 0.98:
        full = full * (0.98 / peak)

    raw_wav = os.path.join(raw_dir, f"ch{idx:02d}.wav")
    tmp_raw = f"{raw_wav}.{os.getpid()}.tmp.wav"
    sf.write(tmp_raw, full, SR, subtype="PCM_16")
    os.replace(tmp_raw, raw_wav)

    m4a_out = os.path.join(norm_dir, f"ch{idx:02d}.m4a")
    af = "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11"
    subprocess.run(
        ["ffmpeg", "-y", "-i", raw_wav, "-filter:a", af, "-ar", "44100", "-ac", "1", "-c:a", "aac", "-b:a", "64k", m4a_out],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    dur_sec = len(full) / SR
    elapsed = time.monotonic() - t0
    print(f"[ch{idx:02d}] DONE {chap['slug']} | chunks={total_chunks} | audio={dur_sec:.1f}s | wall={elapsed:.1f}s", flush=True)
    return {"index": idx, "slug": chap["slug"], "chunks": total_chunks, "duration_sec": dur_sec}


def escape_ffmeta(val: str) -> str:
    for ch in ("\\", "=", ";", "#", "\n"):
        val = val.replace(ch, "\\" + ch)
    return val


def probe_duration_ms(path: str) -> int:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    ).strip()
    return int(round(float(out) * 1000.0))


def package_m4b(
    scripts_dir: str,
    work_dir: str,
    out_m4b: str,
    title: str,
    album: str,
    author: str,
    year: str,
    cover_png: Optional[str],
) -> None:
    norm_dir = os.path.join(work_dir, "norm_chapters")
    concat_txt = os.path.join(work_dir, "concat_list.txt")
    ffmeta_txt = os.path.join(work_dir, "ffmetadata.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out_m4b)), exist_ok=True)

    json_files = sorted(p for p in glob.glob(os.path.join(scripts_dir, "*.json")) if os.path.basename(p) != "math_inventory.json")
    if not json_files:
        raise FileNotFoundError(f"No chapter script JSON files found in {scripts_dir}")

    concat_lines = []
    meta_lines = [
        ";FFMETADATA1",
        "title=" + escape_ffmeta(title),
        "artist=" + escape_ffmeta(author),
        "album=" + escape_ffmeta(album),
        "date=" + escape_ffmeta(year),
        "genre=Audiobook",
        "",
    ]

    cur_ms = 0
    for jf in json_files:
        with open(jf, "r", encoding="utf-8") as f:
            chap = json.load(f)
        idx = chap["index"]
        m4a_path = os.path.abspath(os.path.join(norm_dir, f"ch{idx:02d}.m4a"))
        if not os.path.exists(m4a_path):
            raise FileNotFoundError(f"Missing normalized chapter audio: {m4a_path}")
        dur_ms = probe_duration_ms(m4a_path)
        start_ms, end_ms = cur_ms, cur_ms + dur_ms
        cur_ms = end_ms
        concat_lines.append(f"file '{m4a_path}'")
        meta_lines.extend([
            "[CHAPTER]",
            "TIMEBASE=1/1000",
            f"START={start_ms}",
            f"END={end_ms}",
            "title=" + escape_ffmeta(chap["m4b_title"]),
            "",
        ])

    with open(concat_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(concat_lines) + "\n")
    with open(ffmeta_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(meta_lines))

    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-i", ffmeta_txt]
    if cover_png and os.path.exists(cover_png):
        cmd.extend([
            "-i", cover_png, "-map", "0:a", "-map", "2:v",
            "-map_metadata", "1", "-map_chapters", "1",
            "-c:a", "copy", "-c:v", "png", "-disposition:v:0", "attached_pic",
        ])
    else:
        cmd.extend(["-map", "0:a", "-map_metadata", "1", "-map_chapters", "1", "-c:a", "copy"])
    cmd.extend(["-movflags", "+faststart", out_m4b])
    subprocess.run(cmd, check=True)
    size_mb = os.path.getsize(out_m4b) / (1024 * 1024)
    print(f"Packaged {out_m4b} ({size_mb:.2f} MiB, {len(json_files)} chapters, {cur_ms/60000:.1f} min)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Tetralogy Chaptered AAC/M4B Audiobook Builder")
    parser.add_argument("--scripts-dir", required=True, help="Directory of chapter JSON scripts from tts_preprocess.py")
    parser.add_argument("--work-dir", required=True, help="Scratch build directory for WAV cache & normalized M4A chapters")
    parser.add_argument("--out-m4b", required=True, help="Output path for chaptered .m4b file")
    parser.add_argument("--title", required=True, help="Audiobook full title")
    parser.add_argument("--album", required=True, help="Audiobook album/short title")
    parser.add_argument("--author", default="James F. Walters", help="Author metadata tag")
    parser.add_argument("--year", default="2026", help="Release year metadata tag")
    parser.add_argument("--cover", default=None, help="Optional cover art PNG")
    parser.add_argument("--model-dir", default=os.environ.get("KOKORO_MODEL_DIR", ""), help="Directory containing kokoro-v1.0.onnx and voices-v1.0.bin")
    parser.add_argument("--voice", default="bm_george", help="Kokoro voice ID")
    parser.add_argument("--speed", type=float, default=0.97, help="Narration speed")
    parser.add_argument("--workers", type=int, default=1, help="Parallel chapter synthesis workers")
    parser.add_argument("--threads", type=int, default=4, help="ONNX intra-op CPU threads")
    parser.add_argument("--package-only", action="store_true", help="Skip TTS synthesis and package existing norm_chapters/*.m4a")
    args = parser.parse_args()

    os.environ["KOKORO_INTRA_THREADS"] = str(args.threads)

    if not args.package_only:
        model_onnx = os.path.join(args.model_dir, "kokoro-v1.0.onnx")
        model_voices = os.path.join(args.model_dir, "voices-v1.0.bin")
        if not (os.path.exists(model_onnx) and os.path.exists(model_voices)):
            print(
                f"Kokoro model files not found in '{args.model_dir}'. "
                "Set --model-dir or KOKORO_MODEL_DIR containing kokoro-v1.0.onnx and voices-v1.0.bin.",
                file=sys.stderr,
            )
            return 2

        json_files = sorted(p for p in glob.glob(os.path.join(args.scripts_dir, "*.json")) if os.path.basename(p) != "math_inventory.json")
        tasks = [(jf, args.work_dir, model_onnx, model_voices, args.voice, args.speed) for jf in json_files]
        if args.workers <= 1:
            for t in tasks:
                synthesize_chapter(t)
        else:
            with ProcessPoolExecutor(max_workers=args.workers) as ex:
                futs = [ex.submit(synthesize_chapter, t) for t in tasks]
                for fut in as_completed(futs):
                    fut.result()

    package_m4b(
        scripts_dir=args.scripts_dir,
        work_dir=args.work_dir,
        out_m4b=args.out_m4b,
        title=args.title,
        album=args.album,
        author=args.author,
        year=args.year,
        cover_png=args.cover,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
