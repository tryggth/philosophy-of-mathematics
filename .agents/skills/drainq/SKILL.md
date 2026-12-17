---
name: drainq
description: Sequential drain-all Drive queue executor with fail-fast safety. Polls philosophy-of-mathematics-bus/queue/to-agy/ for all pending NNN-*-spec.md work orders in ascending order and executes them one by one under /runq rules; halts immediately on any non-zero gate/step failure after writing <spec-id>-FAILED-report.md and leaving failed/higher specs untouched.
---

# `/drainq` — Sequential Drain-All Drive Queue Executor (Fail-Fast)

## Trigger
Invoke when the user types `/drainq` (or asks to execute all pending Drive queue work orders in sequence).

## Canonical Coordinates
- **Crostini Workspace Root:** `/home/tryggth2009/philosophy-of-mathematics`
- **Drive Bus Root:** `${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}`
- **Public GitHub Remote:** `https://github.com/tryggth/philosophy-of-mathematics` (branch `main`)
- **Command Telemetry Directory:** `/tmp/pom-queue-logs/`

## Critical Safety Rules & Fail-Fast Invariant
1. **Mount Reality Gate (NEVER `mkdir -p` Bus Root):** Verify `${POM_BUS_DIR}/specs` and `${POM_BUS_DIR}/queue/to-agy` exist before reading or writing. If missing or unmounted, **HALT immediately** and instruct the user to re-enable **"Share with Linux"** on `philosophy-of-mathematics-bus` in ChromeOS Files.
2. **Empty-Queue No-Op:** If `queue/to-agy/` contains zero pending `*-spec.md` files, print a clean status line (`"Queue empty: 0 pending *-spec.md directives in queue/to-agy/."`) and exit `0` without modifying the repository.
3. **Full `/runq` Parity Per Spec:** Every spec in the batch runs under the exact same logging (`/tmp/pom-queue-logs/<spec-id>-<step>.log`), `mode: redteam` vs. `mode: build` enforcement, public-repo safety gate, commit/push, verified report-writing (`test -s`), and archival rules defined in `.agents/skills/runq/SKILL.md`.
4. **Fail-Fast Invariant (Mandatory):** If **any** patch step, verification gate, or git step in spec $k$ exits non-zero:
   - Immediately abort execution of spec $k$ and do **NOT** start spec $k+1$ or any higher-numbered spec.
   - Write `$POM_BUS_DIR/queue/to-gemini/<spec-id>-FAILED-report.md` containing the failing step name, exit code, verbatim failing log excerpts from `/tmp/pom-queue-logs/<spec-id>-*.log`, current `git status --short`, and recovery guidance.
   - Verify `test -s "$POM_BUS_DIR/queue/to-gemini/<spec-id>-FAILED-report.md"`.
   - Leave spec $k$ (and its payload bundles) plus all higher-numbered specs **untouched** in `$POM_BUS_DIR/queue/to-agy/`.
   - **Halt immediately** and report the failure concisely to the user.
5. **NotebookLM Permanently Retired:** Never write to NotebookLM.
6. **No Drive Folder Chips:** Do not emit Google Drive folder file-tags or folder chips in chat responses.

---

## Step-by-Step `/drainq` Execution Loop

1. **Verify Mount & Snapshot Pending Queue:**
   - Resolve `POM_BUS_DIR="${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}"`.
   - Verify mount presence (`specs/` and `queue/to-agy/` exist).
   - Enumerate all `NNN-*-spec.md` files in `$POM_BUS_DIR/queue/to-agy/` in ascending numeric/lexical order.
   - If empty, print the clean status line and stop with exit `0`.

2. **Sequential Loop (Re-Evaluating `queue/to-agy/` After Each Spec):**
   - Because an earlier spec may legitimately supersede and archive a later spec (as `001d` superseded `002`), re-poll `$POM_BUS_DIR/queue/to-agy/` before starting each iteration and pick the lowest-numbered remaining `NNN-*-spec.md`.
   - For each selected spec `<spec-id>-spec.md`:
     1. Archive any older reviewed reports (`MMM < NNN`) in `queue/to-gemini/` to `queue/archive/`.
     2. Read `<spec-id>-spec.md` and execute every step under its declared mode (`redteam` or `build`), piping 100% of terminal outputs to `/tmp/pom-queue-logs/<spec-id>-<step>.log` and verifying exit codes strictly from logs.
     3. If **any** step or gate fails (non-zero exit code), trigger the **Fail-Fast Invariant** immediately: write `<spec-id>-FAILED-report.md`, leave `<spec-id>-spec.md` and all remaining specs in `queue/to-agy/`, and halt.
     4. If all steps and gates pass (`EXIT=0`), write `$POM_BUS_DIR/queue/to-gemini/<spec-id>-report.md`, verify `test -s` on the Drive mount, and move `<spec-id>-spec.md` plus its processed payload bundles to `$POM_BUS_DIR/queue/archive/`.
   - Repeat until `queue/to-agy/` has zero remaining `*-spec.md` files.

3. **Concise Batch Summary:**
   - Output a concise table listing every processed `<spec-id>`, mode, commit SHA / push status, gate pass count, and clickable `file://` links to each report in `queue/to-gemini/`.
