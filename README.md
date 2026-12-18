# Philosophy of Mathematics (Tetralogy)

**Author:** James F. Walters  
**Live Showcase:** [`https://tryggth.github.io/philosophy-of-mathematics/`](https://tryggth.github.io/philosophy-of-mathematics/) · **Downloads:** [GitHub Release `v1.2.0`](https://github.com/tryggth/philosophy-of-mathematics/releases/tag/v1.2.0)

A four-volume analytical monograph series investigating mathematical knowledge, architecture, human intuition, and operational steering across the `0 AM` (*Mathocalypse*, Autumn 2026 CE) watershed—when formal proof manufacturing decoupled from human comprehension.

---

## Volumes

| Volume | Title | Directory | Scope & Role | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Vol. I** | ***Conjecture:** How Unsolved Problems Begin, Endure, and End* | [`vol1-conjecture/`](vol1-conjecture/) | **The Targets** — how open mathematical claims originate, organize research communities, resist or yield to proof, and reshape their surroundings afterward. | **v1.1 COVERED PRINT & AUDIOBOOK RELEASED** (Royal Octavo PDF `200 pp.` with full-bleed deterministic SVG cover + 11-chapter `Conjecture_v1.1.m4b` [`07:05:17`] with embedded `1400×1400` cover staged on Drive bus) |
| **Vol. II** | ***Theory Building:** Architecture, Sight, and the Craft of Mathematics* | [`vol2-theory-building/`](vol2-theory-building/) | **The Architecture** — the structural grammar of pruning, reifying, gating, evicting ambient axioms, and paying border tariffs that turns scattered proofs into habitable edifices. | **v1.2 COVERED PRINT & AUDIOBOOK RELEASED** (11-unit manuscript + Royal Octavo LaTeX, `181 pp.` with full-bleed deterministic SVG cover; 0 lint errors/warnings; `Theory_Building_v1.2.pdf` + 11-chapter `Theory_Building_v1.2.m4b` [`06:20:41`] with `1400×1400` cover staged on Drive bus) |
| **Vol. III** | ***Intuition:** One Word, Five Offices* | [`vol3-intuition/`](vol3-intuition/) | **The Navigator** — strictly third-person historical, mathematical, neurocognitive, and formal-methods inquiry into the single plastic neurocognitive instrument and five distinct offices assigned to *intuition* across four centuries. | **v1.2 COVERED PRINT & AUDIOBOOK RELEASED** (11-unit manuscript + Royal Octavo LaTeX, `244 pp.` with full-bleed deterministic SVG cover; 0 lint errors/warnings; `Intuition_v1.2.pdf` + 11-chapter `Intuition_v1.2.m4b` [`08:54:00`] with `1400×1400` cover staged on Drive bus) |
| **Vol. IV** | ***Steering*** | [`vol4-steering/`](vol4-steering/) | **Operational Agency** — first-person `0 AM` laboratory chronicles (referencing [`tryggth/incommensurate-cut`](https://github.com/tryggth/incommensurate-cut)), assimilation-speed brakes, pre-flight anti-centipeding vetoes, and adversarial oracle governance. | Charter & upstream source coordinates seeded |

---

## Repository Structure

```text
philosophy-of-mathematics/
├── .agents/skills/
│   ├── runq/SKILL.md                     # Single-step Drive queue executor (/runq)
│   └── drainq/SKILL.md                   # Sequential drain-all Drive queue executor (/drainq)
├── .github/workflows/
│   └── attach-drive-release-asset.yml    # Cloud-to-cloud Drive -> GitHub Release asset sync
├── Makefile                              # Build, lint, red-team, covers, site, PDF, M4B, and manifest targets
├── site/
│   ├── build_site.py                     # Deterministic static triptych builder (PDFs, 45s .m4a samples, og-card)
│   ├── styles.css                        # Obsidian-vellum triptych styles & multi-state pointer physics
│   ├── app.js                            # Hover/pin/touch/keyboard state machine & inline audio player
│   └── verify_site.py                    # Headless Playwright Desktop & Mobile visual/affordance verifier
├── shared/
│   ├── covers/build_covers.py            # Deterministic mathematical SVG/PDF/PNG cover generator
│   ├── latex/tetralogy-octavo.sty        # Royal Octavo (6.14 x 9.21 in) Palatino style + front cover macro
│   ├── editorial/
│   │   ├── SERIES_REGISTRY.md            # Unified 33-epigraph & Primary-Home case-study ledger
│   │   ├── LEXICAL_CONTRACT.md           # Unified lexical bans, BM/AM chronology & audio hygiene
│   │   └── tetralogy_lint.py             # Automated lexical, chronology & audio-hygiene linter
│   ├── redteam/
│   │   └── ELEPHANT_GOLDFISH_PROTOCOL.md # Clean-room hostile audit protocol & four-point gate
│   └── audiobook/
│       ├── phonetic_locks.json           # Unified pronunciation dictionary (Vols I–III merged)
│       ├── tts_normalize.py              # Deterministic BM/AM, year, & cardinal normalizer
│       ├── math_verbalizer.py            # LaTeX-to-spoken-English math verbalizer
│       ├── tts_preprocess.py             # Unified .tex/.md -> spoken script preprocessor
│       └── build_m4b.py                  # Kokoro ONNX + ffmpeg chaptered M4B synthesizer
├── vol1-conjecture/                      # design/, dossiers/, latex/, audits/
├── vol2-theory-building/                 # design/, dossiers/, manuscript/, latex/, audits/
├── vol3-intuition/                       # design/, dossiers/, manuscript/, latex/, audits/
└── vol4-steering/                        # design/, dossiers/, manuscript/, latex/, audits/
```

---

## Volume III (*Intuition*) Canonical As-Built Units (`vol3-intuition/manuscript/`)

| Unit | Canonical Filename | Part / Title |
| :--- | :--- | :--- |
| Prologue | `00_prologue_one_word_five_offices.md` | One Word, Five Offices |
| Ch. 1 | `01_mental_vision_and_blind_syntax.md` | *Part I: The Shifting Warrant* — Mental Vision and Blind Syntax |
| Ch. 2 | `02_expulsion_and_the_three_smugglers.md` | Expulsion and the Three Smugglers |
| Ch. 3 | `03_turings_hinge_and_the_infant_gauss.md` | Turing's Hinge and the Infant Gauss |
| Ch. 4 | `04_coordinates_without_cinema.md` | *Part II: The Amodal Drafting Tables* — Coordinates Without Cinema |
| Ch. 5 | `05_four_projections_and_their_blind_spots.md` | Four Projections and Their Blind Spots |
| Ch. 6 | `06_suppression_system_3_and_the_tenth_dimension.md` | *Part III: The Plastic Simulators* — Suppression, System 3, and the Tenth Dimension |
| Ch. 7 | `07_hallucinations_lock_in_and_the_externalized_loop.md` | Hallucinations, Lock-In, and the Externalized Loop |
| Ch. 8 | `08_type_checkers_synthetic_eyes_and_the_locus_of_warrant.md` | *Part IV: Mechanized Warrant and the Comprehension Bottleneck* — Type Checkers, Synthetic Eyes, and the Locus of Warrant |
| Ch. 9 | `09_empty_theorems_proof_indigestion_and_the_fifth_office.md` | Empty Theorems, Proof Indigestion, and the Fifth Office |
| Epilogue | `10_epilogue_the_bracketed_footnote.md` | The Bracketed Footnote |

---

## Common Commands

```bash
# Run cross-series lexical, BM/AM chronology, and audio-hygiene linter
make lint

# Strict zero-error & zero-warning gate across all 55 manuscript/LaTeX units
make lint-strict

# Inspect pending Drive bus work orders and report queue (use /runq or /drainq in agy)
make queue-status

# Generate deterministic full-bleed Octavo PDF, 1400x1400 PNG covers, and og-card.png
make covers

# Build static triptych showcase (with inline SVG emblems, PDFs, 45s .m4a samples) into /tmp/pom-site-dist/
make site

# Deploy built showcase cleanly to the orphan gh-pages branch
make deploy-site

# Compile Volume I, Volume II, or Volume III covered Royal Octavo PDFs into build/
make pdf-vol1
make pdf-vol2
make pdf-vol3

# Verify mounted Drive bus (override with POM_BUS_DIR if mounted elsewhere)
make bus-check

# Generate SHA-256 repository inventory manifest
make manifest
```

Heavy release masters (`.pdf` and chaptered `.m4b` audiobooks) are intentionally excluded from Git history, staged on the Google Drive bus (`${POM_BUS_DIR:-/mnt/chromeos/GoogleDrive/MyDrive/philosophy-of-mathematics-bus}/releases/`), and attached to tagged **GitHub Releases** via `.github/workflows/attach-drive-release-asset.yml`.
