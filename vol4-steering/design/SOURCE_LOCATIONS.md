# Volume IV (*Steering*): Upstream Source Locations

> **Boundary Rule:** Raw Lean 4, Rust, and computational source files from `incommensurate-cut` are **not** copied into `tryggth/philosophy-of-mathematics`. This file records the canonical local workstation and public GitHub coordinates for all upstream field logs, audit trails, and research manuscripts referenced during the drafting of Volume IV (*Steering*).

---

## 1. Canonical Repository Coordinates

| Field | Value |
| :--- | :--- |
| **Upstream Project** | `incommensurate-cut` (Bookend Hourglass / Spectral Graph & Lean 4 Formalization Chronicle) |
| **Public GitHub Remote** | `https://github.com/tryggth/incommensurate-cut.git` |
| **Canonical Local Path** | `/home/tryggth2009/prob-graph` |
| **Active Branch** | `main` |
| **Verified HEAD Commit** | `eb2802b` (*"Polish GitHub Markdown/MathJax in backstory chronicle and lock 127-entry v5.0.0 SHA256SUMS"*, Dec 10, 2026) |
| **Milestone Release Anchor** | `62dcc17` (*"v5.0.0 Bookend Hourglass release: CutEquipment.lean (215 thms / 24 mods) and 17/17 red-team audit closures"*) |

---

## 2. Primary Narrative & Field-Log Documents (Read-Only Reference)

All paths below are relative to `/home/tryggth2009/prob-graph` (and mirrored at the same relative paths on GitHub `main` at commit `eb2802b`):

| Relative Path | Size (Bytes) | Role for Volume IV (*Steering*) |
| :--- | ---: | :--- |
| `docs/the_story_of_the_paper.md` (`.tex`, `.pdf`) | 130,462 | Unabridged 33-page first-person backstory chronicle incorporating 24 author rationale notes across the eight-day research sprint |
| `docs/BACKSTORY_RATIONALE_HOLES.md` | 29,780 | Ledger of implicit decision gaps and author rationale closures extracted during backstory reconstruction |
| `docs/theory_building_overview.md` (`.tex`, `.pdf`) | 15,234 | Bridge note linking the operational `incommensurate-cut` workflow to Volume II's theory-building grammar |
| `monograph_master.tex` / `monograph_master.pdf` | 374,532 | Primary technical research monograph (v5.0.0 Bookend Hourglass) |
| `README.md` & `SHA256SUMS.txt` | 17,393 / 13,475 | Top-level overview and 127-entry cryptographic release manifest |

---

## 3. Audit Trail & Adversarial Oracle Governance Logs

Located under `/home/tryggth2009/prob-graph/docs/audit_trail/`:

- **Red-Team & Remediation Reports:**
  - `RED_TEAM_AUDIT_V4.md` (78,572 B), `RED_TEAM_AUDIT_V5.md` (47,218 B)
  - `V5_BUILD_MANIFEST.md` (7,024 B), `V5_REMEDIATION_VERIFICATION.md` (11,818 B)
  - `STAGE_A_REMEDIATION_REPORT.md` (22,571 B), `STAGE_B_RELEASE_AUDIT.md` (6,968 B)
- **Round-by-Round Research & Formalization Reports:**
  - `NT_ROUND1_CARRY_REPORT.md` through `NT_ROUND5_COROLLARIES_REPORT.md` (5 round reports)
  - `REVIEW_PACKET.md`, `REVIEW_PACKET_ROUND2.md`–`REVIEW_PACKET_ROUND6_LEAN.md`
  - `REVIEW_PACKET_CONJ2_ROUND1.md`, `REVIEW_PACKET_CONJ2_ROUND2_LEAN.md`, `REVIEW_PACKET_CONJ3_ROUND1_LEAN.md`, `REVIEW_PACKET_CONJ4_ROUND1_LEAN.md`, `REVIEW_PACKET_CONJ4_ROUND2_LEAN.md`
  - `REVIEW_PACKET_MONOGRAPH_MASTER_V2.md`–`V4.md`
- **Execution Transcripts & Versioned Monographs:**
  - `execution.log`, `round2_execution.log`–`round6_lean_execution.log`, `conj2_round1_execution.log`–`conj4_round2_lean_execution.log`
  - `monograph_master_v2.log`–`v4.log`, `monograph_revision.log`, `v1_monograph/`, `v4_monograph/`

---

## 4. Upstream Formal & Computational Directories (Not Copied)

- `lean/` — Lean 4 formalization modules (`IncommensurateCut*`, `CutEquipment.lean`, 215 sorry-free theorems across 24 modules)
- `src/`, `tests/`, `Cargo.toml`, `Cargo.lock` — Rust numerical verification engine and test harness
- `scripts/`, `results/`, `figures/`, `history/` — Supporting scripts, outputs, and historical snapshots
