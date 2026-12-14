# The Elephant–Goldfish Clean-Room Audit Protocol & Four-Point Editorial Gate

This protocol governs pre-release verification across all volumes of the *Philosophy of Mathematics* tetralogy. Originally forged during the v1 red-team audit of Volume I (*Conjecture*, which surfaced 37 clean-room mathematical, structural, and documentary findings missed by earlier passes), it prevents authorial blind spots, confirmation bias, and multi-agent deference by enforcing strict stateless isolation during fault discovery followed by unified convergence synthesis.

---

## 1. The Four-Point Pre-Lock Editorial Gate (Per-Unit, Before Cold Audit)

Before any drafted chapter (`.md` or `.tex`) is admitted to the frozen manuscript baseline, it must clear four deterministic checks:

1. **Define-Before-Use Audit:** Every mathematical, logical, neurocognitive, or type-theoretic term is glossed in plain English inside the exact sentence where it first appears.
2. **Flint-Not-Sermon & Creed-vs.-Reflex Audit:** Concrete mathematical proofs, primary texts, or controlled measurements precede every philosophical moral; practitioners' explicit creeds are distinguished cleanly from measured operational reflexes.
3. **Single-Home & Cross-Series Non-Collision Audit:** Cross-chapter callbacks outside a case study's Primary Home in [`SERIES_REGISTRY.md`](../editorial/SERIES_REGISTRY.md) are capped at one sentence (or its recorded treaty cap); zero duplicate epigraphs; zero Volume IV first-person leakage in Volumes I–III.
4. **Automated Lexical, Chronology & Audio-Hygiene Gate:** `python3 shared/editorial/tetralogy_lint.py <unit>` exits with **0 errors** (zero banned hyperbole, zero banned physics/bio/pop-evo metaphors, exact `BM`/`AM` conversion arithmetic, `"sorry-free"` instead of `"zero-sorry"`, anchored first-occurrence `"0 AM"`).

---

## 2. The Elephant–Goldfish Clean-Room Architecture (Full-Manuscript Audit)

### Phase 0 — Cryptographic Manuscript Freeze
1. Collate all volume units into a single line-numbered read-only snapshot (`<volume>_collated.tex` or `.md`).
2. Compute and record `MANUSCRIPT_LOCK.sha256` and seal the snapshot read-only (`chmod 444`).
3. No edits may touch the manuscript until Phase 1 is sealed.

### Phase 1 — Stateless "Goldfish" Hostile Passes (Zero Cross-Contamination)
Launch **10 isolated, stateless audit agents** (each starting with a completely clean context window, seeing *only* the frozen manuscript, relevant primary dossiers/design specs, and its narrow adversarial mandate—never prior audit ledgers or sibling Goldfish reports):

| Pass ID | Scope | Adversarial Mandate |
| :--- | :--- | :--- |
| **`R1`–`R4`** | Parts I–IV (1 pass per Part) | **Reader / Pedagogical Stress-Test:** Flag undefined jargon, sudden altitude spikes, broken narrative transitions, circular intuition claims, and preachiness. |
| **`M1`–`M4`** | Parts I–IV (1 pass per Part) | **Mathematical & Documentary Auditor:** Re-verify every calculation, theorem hypothesis, edge case (e.g., vertical tangents, cardinality of rational grid lines, `1/0=0` semantics, asymptotic exponents), date, author name, and citation directly against primary facts. |
| **`A1`** | Full Manuscript | **Macro-Architecture & Spoiler Auditor:** Detect chronology inversions, premature spoilers across chapters, weak epigraph alignment, and duplicated case-study exposition. |
| **`C1`** | Full Manuscript + Design Specs | **Contract & Consistency Auditor:** Audit `SERIES_REGISTRY.md` Single-Home compliance, `LEXICAL_CONTRACT.md` compliance, `BM`/`AM` arithmetic, and stealth/terminology boundaries. |

**Phase-1 Seal:** Hash all 10 Goldfish reports into `CLEANROOM_MANIFEST.sha256` and lock them read-only (`chmod 444`) before opening Phase 2.

### Phase 2 — "Elephant" Convergence Synthesis
A single high-reasoning synthesis agent ingests all 10 sealed Goldfish reports together with any prior editorial ledger and produces `MASTER_EDITORIAL_SYNTHESIS.md` + `rejected_false_positives.md`:

- **Tag Every Finding:**
  - `[CONVERGENT]` — independently caught by both prior review and one or more clean-room Goldfish passes.
  - `[CLEAN-ROOM NEW]` — freshly discovered solely by stateless Goldfish passes.
  - `[QUARANTINED FALSE POSITIVE]` — refuted against primary sources or verified already resolved; documented transparently in `rejected_false_positives.md` so future passes do not re-open dead alarms.
- **Classify into Four Actionable Tiers:**
  - **Tier 1 (`E-T1-xx`):** Mathematical, Technical & Documentary Accuracy *(mandatory fixes)*.
  - **Tier 2 (`E-T2-xx`):** Macro-Structural & Section/Case-Study Reorderings *(lock first before polishing seams)*.
  - **Tier 3 (`E-T3-xx`):** Cross-Chapter Consistency, Spoilers & Contract Alignment.
  - **Tier 4 (`E-T4-xx`):** Audience Digestibility & Jargon Decompression.

### Phase 3 — Remediation, Regression Gates & Post-Edit Seal
1. Execute approved Tier 2 structural moves first, followed by Tier 1 mathematical/documentary repairs and Tier 3/4 prose polish.
2. Re-run `tetralogy_lint.py` (0 errors), compile the Royal Octavo PDF via `shared/latex/tetralogy-octavo.sty` (0 LaTeX errors, 0 undefined citations/references), and verify spoken audio normalization via `shared/audiobook/tts_preprocess.py` (0 leaked digits or raw TeX tokens).
3. Record final cryptographic checksums in `POST_EDIT_MANIFEST.sha256` and store all audit reports under `<volume>/audits/`.
