---
name: runq
description: Single-step Drive queue executor. Polls philosophy-of-mathematics-bus/queue/to-agy/ for pending NNN-*-spec.md work orders in ascending order, executes only the single lowest-numbered spec under mode: redteam or mode: build with /tmp/pom-queue-logs/ telemetry, writes a verified report to queue/to-gemini/, archives the spec and payload bundles, and stops.
---

# `/runq` — Single-Step Drive Queue Executor for `philosophy-of-mathematics`

## Trigger
Invoke when the user types `/runq` (or asks to execute the single next pending Drive queue work order). Replaces the retired `/q` command to avoid `/quit` autocomplete collisions.

## Canonical Coordinates
- **Crostini Workspace Root:** `/home/tryggth2009/philosophy-of-mathematics`
- **Drive Bus Root:** `${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}`
- **Public GitHub Remote:** `https://github.com/tryggth/philosophy-of-mathematics` (branch `main`)
- **Command Telemetry Directory:** `/tmp/pom-queue-logs/`

## Critical Safety Rules & Mount Reality Gate
1. **NEVER `mkdir -p` the Drive Bus Root:** All bus directories (`specs/`, `queue/to-agy/`, `queue/to-gemini/`, `queue/archive/`, `releases/vol{1..4}-*/`) ALREADY EXIST on Google Drive. Before reading or writing the bus, verify that `${POM_BUS_DIR}` exists and contains `specs/` and `queue/to-agy/`. If missing or unmounted, **HALT immediately** and instruct the user to right-click `philosophy-of-mathematics-bus` in ChromeOS Files $\to$ Google Drive and re-enable **"Share with Linux"**.
2. **File-Piped Telemetry (Mandatory):** Pipe 100% of terminal outputs (`tetralogy_lint.py`, `latexmk`/`pdflatex`, TTS/`ffmpeg`, patchers, `git`) to `/tmp/pom-queue-logs/<spec-id>-<step>.log` and determine pass/fail status strictly by reading those log files and verifying exit codes.
3. **NotebookLM Permanently Retired:** Never write to NotebookLM.
4. **No Drive Folder Chips:** Do not emit Google Drive folder file-tags or folder chips in chat responses.

---

## Step-by-Step `/runq` Execution Loop (Single Spec Only)

1. **Verify Mount & Poll `queue/to-agy/`:**
   - Resolve `POM_BUS_DIR="${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}"`.
   - Confirm `$POM_BUS_DIR/specs` and `$POM_BUS_DIR/queue/to-agy` exist (otherwise HALT per Mount Reality Gate).
   - List `NNN-*-spec.md` files in `$POM_BUS_DIR/queue/to-agy/` sorted ascending by their numeric/lexical prefix `NNN`.
   - If zero pending `*-spec.md` files exist in `queue/to-agy/`, print a clean status line (`"Queue empty: 0 pending *-spec.md directives in queue/to-agy/."`) and exit `0` without modifying the repository.

2. **Housekeeping — Archive Prior Reviewed `to-gemini` Reports:**
   - Select **only the single lowest-numbered** pending spec `<spec-id>-spec.md` (prefix `NNN`).
   - Inspect `$POM_BUS_DIR/queue/to-gemini/` for older reviewed reports (`MMM-*-report.md` with `MMM < NNN`) and move them to `$POM_BUS_DIR/queue/archive/`.

3. **Load Spec & Canonical Context:**
   - Read `$POM_BUS_DIR/queue/to-agy/<spec-id>-spec.md` and note its declared mode (`mode: redteam` or `mode: build`).
   - Read `$POM_BUS_DIR/specs/000-canonical-coordinates-lock.md` and any referenced design/editorial specs (`shared/editorial/SERIES_REGISTRY.md`, `shared/editorial/LEXICAL_CONTRACT.md`, `shared/redteam/ELEPHANT_GOLDFISH_PROTOCOL.md`).

4. **Execute According to Mode (All Outputs Piped to `/tmp/pom-queue-logs/<spec-id>-<step>.log`):**
   - **`mode: redteam` (Strict Read-Only Audit Mode):**
     - Perform **ZERO edits** to any `manuscript/` or `latex/` files across `vol1-conjecture/`–`vol4-steering/`.
     - Run read-only audits (`tetralogy_lint.py --report-only`, stateless Goldfish clean-room passes, mathematical/chronology checks, Elephant synthesis) and verify via `git status --short` that no manuscript or LaTeX files were modified.
     - Only write designated audit artifacts under `<vol>/audits/` if explicitly requested by the spec.
   - **`mode: build` (Production Edit, Verify, Commit & Push Mode):**
     - Apply requested manuscript, LaTeX, design, or toolchain changes inside `/home/tryggth2009/philosophy-of-mathematics`.
     - Run every verification gate required by the spec (`tetralogy_lint.py`, unit tests, `make pdf-vol*`, `tts_preprocess.py --strict-digits`, math delimiter checks) and read every `/tmp/pom-queue-logs/<spec-id>-<step>.log` to confirm `EXIT=0`.
     - **Public Repository Safety Gate:** Before committing, scan all tracked/staged files for secrets/credentials (`.env*`, tokens, private keys, API keys), forbidden binaries (`*.pdf`, `*.m4b`, `*.mp3`, `*.wav`, `*.onnx`, `*.bin`, TeX intermediates), hardcoded `/home/tryggth2009` paths inside `shared/`, `.github/`, `Makefile`, `README.md`, `.gitignore`, and max file size `< 5 MB`.
     - **Binary Staging:** Never commit `.pdf` or `.m4b` masters into Git; copy finished release masters into `$POM_BUS_DIR/releases/<volume>/` (and optionally attach via `.github/workflows/attach-drive-release-asset.yml`).
     - Commit cleanly to `main` and attempt `git push origin main` (with a short timeout; if offline, record `PUSH_DEFERRED_OFFLINE` in the report without failing).

5. **Write & Verify Completion Report First:**
   - Write `$POM_BUS_DIR/queue/to-gemini/<spec-id>-report.md` containing spec ID, mode, timestamp, Git commit SHA (`git rev-parse HEAD`), `git status --short`, push status, file inventory/checksums, verbatim gate outcomes from `/tmp/pom-queue-logs/<spec-id>-*.log`, and notes for Gemini.
   - Verify non-zero byte size directly on the Drive mount (`test -s "$POM_BUS_DIR/queue/to-gemini/<spec-id>-report.md"`).

6. **Archive Processed Spec & Payload Bundles, Then Stop:**
   - Only after Step 5 succeeds, move `$POM_BUS_DIR/queue/to-agy/<spec-id>-spec.md` and any associated payload bundles (e.g., `*.zip`) into `$POM_BUS_DIR/queue/archive/`.
   - **Stop immediately** after completing this single spec (do not automatically proceed to the next spec in `queue/to-agy/`; use `/drainq` for batch execution).

7. **Concise Chat Confirmation:**
   - Reply concisely with the processed `<spec-id>`, mode, commit SHA / push status, gate summary, and clickable `file://` link to the report.
