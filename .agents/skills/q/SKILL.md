---
name: q
description: Poll philosophy-of-mathematics-bus/queue/to-agy for the next numbered Markdown work order (NNN-*-spec.md), archive prior reviewed to-gemini reports, execute under mode: redteam or mode: build with /tmp/pom-queue-logs/ telemetry, write a verified report to queue/to-gemini/, and move the processed spec to queue/archive/.
---

# `/q` — Drive Queue Directive Executor for `philosophy-of-mathematics`

## Trigger
Invoke when the user types `/q` (or asks to check/run the next Drive queue work order).

## Canonical Coordinates
- **Crostini Workspace Root:** `/home/tryggth2009/philosophy-of-mathematics`
- **Drive Bus Root:** `${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}`
- **Public GitHub Remote:** `https://github.com/tryggth/philosophy-of-mathematics` (branch `main`)
- **Command Telemetry Directory:** `/tmp/pom-queue-logs/`

## Critical Safety Rules & Mount Reality Gate
1. **NEVER `mkdir -p` the Drive Bus Root:** All bus directories (`specs/`, `queue/to-agy/`, `queue/to-gemini/`, `queue/archive/`, `releases/vol{1..4}-*/`) ALREADY EXIST on Google Drive. Before reading or writing the bus, verify that `${POM_BUS_DIR}` exists and contains `specs/` and `queue/`. If missing or unmounted, **HALT immediately** and instruct the user to right-click `philosophy-of-mathematics-bus` in ChromeOS Files $\to$ Google Drive and re-enable **"Share with Linux"**.
2. **File-Piped Telemetry (Mandatory):** Pipe ALL shell, `tetralogy_lint.py`, `latexmk`/`pdflatex`, TTS/`ffmpeg`, and `git` command outputs to `/tmp/pom-queue-logs/NNN-<step>.log` and determine pass/fail status strictly by reading those log files and verifying exit codes.
3. **NotebookLM Permanently Retired:** Never write to NotebookLM.
4. **No Drive Folder Chips:** Do not emit Google Drive folder file-tags or folder chips in chat responses.

---

## Step-by-Step `/q` Execution Loop

1. **Verify Mount & Poll `queue/to-agy/`:**
   - Resolve `POM_BUS_DIR="${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}"`.
   - Confirm `$POM_BUS_DIR/specs` and `$POM_BUS_DIR/queue/to-agy` exist (otherwise HALT per Mount Reality Gate).
   - List `NNN-*-spec.md` (or `NNN-*.md`) files in `$POM_BUS_DIR/queue/to-agy/` sorted ascending by their 3-digit prefix `NNN`.
   - If `queue/to-agy/` is empty, report `"No pending directives in queue/to-agy/."` and stop.

2. **Housekeeping — Archive Prior Reviewed `to-gemini` Reports:**
   - For the selected directive prefix `NNN`, inspect `$POM_BUS_DIR/queue/to-gemini/` for any older report `MMM-*-report.md` with numeric prefix `MMM < NNN`.
   - Move any such older `MMM-*-report.md` into `$POM_BUS_DIR/queue/archive/` so `queue/to-gemini/` remains clean.

3. **Load Spec & Canonical Context:**
   - Read the lowest-numbered spec `$POM_BUS_DIR/queue/to-agy/NNN-<slug>-spec.md` (inspecting its declared `mode: redteam` or `mode: build`).
   - Read `$POM_BUS_DIR/specs/000-canonical-coordinates-lock.md` plus any referenced specs in `specs/`, `shared/editorial/SERIES_REGISTRY.md`, `shared/editorial/LEXICAL_CONTRACT.md`, and `shared/redteam/ELEPHANT_GOLDFISH_PROTOCOL.md`.

4. **Execute According to Mode (All Outputs Piped to `/tmp/pom-queue-logs/NNN-<step>.log`):**
   - **`mode: redteam` (Strict Read-Only Audit Mode):**
     - Perform **ZERO edits** to any `manuscript/` or `latex/` files across `vol1-conjecture/`–`vol4-steering/`.
     - Run read-only audits (`tetralogy_lint.py --report-only`, stateless Goldfish clean-room passes, mathematical/chronology checks, Elephant synthesis) and verify via `git status --short` that no manuscript/LaTeX files were modified.
     - Only write designated audit artifacts under `<vol>/audits/` if explicitly requested by the spec.
   - **`mode: build` (Production Edit, Verify & Stage Mode):**
     - Apply requested manuscript, LaTeX, design, or toolchain changes inside `/home/tryggth2009/philosophy-of-mathematics`.
     - Run `python3 shared/editorial/tetralogy_lint.py` (strict 0 errors on target units), compile Royal Octavo PDF (`latexmk` / `pdflatex` + `makeindex` via `Makefile`) and/or TTS/`ffmpeg` M4B build as specified, reading every `/tmp/pom-queue-logs/NNN-<step>.log` file to confirm `EXIT=0`.
     - **Public Repository Safety Gate:** Before committing, scan all staged files for secrets/credentials (`.env*`, tokens, private keys, API keys), forbidden binaries (`*.pdf`, `*.m4b`, `*.mp3`, `*.wav`, `*.onnx`, `*.bin`, TeX intermediates), hardcoded `/home/tryggth2009` paths inside `shared/`/`Makefile`/`README.md`, and max tracked file size `< 5 MB`.
     - **Binary Staging:** Never commit `.pdf` or `.m4b` masters into Git; copy finished release masters into `$POM_BUS_DIR/releases/<volume>/` (and optionally attach to GitHub Releases via `.github/workflows/attach-drive-release-asset.yml`).
     - Commit changes cleanly on `main` (and attempt `git push origin main` with a short timeout; if offline, note `PUSH_DEFERRED_OFFLINE` in the report without failing the run).

5. **Write & Verify Completion Report First:**
   - Write `$POM_BUS_DIR/queue/to-gemini/NNN-<slug>-report.md` containing:
     - Spec ID, execution mode (`redteam` / `build`), timestamp, Git commit SHA (`git rev-parse HEAD`), `git status --short`, and push status (`PUSHED` or `PUSH_DEFERRED_OFFLINE`).
     - Complete file manifest created/modified (with SHA-256 digests where applicable).
     - Verbatim gate outcomes and log excerpts from `/tmp/pom-queue-logs/NNN-*.log`.
     - Open findings, anomalies, or follow-up recommendations for Gemini.
   - Verify non-zero file size directly on the mounted Drive bus (`test -s "$POM_BUS_DIR/queue/to-gemini/NNN-<slug>-report.md"`) and confirm readability before archiving the spec.

6. **Archive Processed Spec:**
   - Only after Step 5 succeeds, move `$POM_BUS_DIR/queue/to-agy/NNN-<slug>-spec.md` $\to$ `$POM_BUS_DIR/queue/archive/NNN-<slug>-spec.md`.

7. **Concise Chat Confirmation:**
   - Reply concisely with the processed directive ID, mode, commit SHA / push status, gate summary, and clickable `file://` link to the report.
