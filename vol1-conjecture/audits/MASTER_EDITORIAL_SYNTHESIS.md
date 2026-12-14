# Master Editorial Synthesis: Elephant–Goldfish Clean-Room Audit of *Conjecture*

**Monograph Audited:** *Conjecture: How Unsolved Problems Begin, Endure, and End* by James F. Walters  
**Canonical Manuscript Baseline:** `conjecture_collated.tex` (6,045 lines; 100% byte-synced with `src/*.tex`; `verify_book.py` baseline 5/5 PASS; read-only lock verified via `MANUSCRIPT_LOCK.sha256`)  
**Phase-1 Clean-Room Seal:** `audit_cleanroom/CLEANROOM_MANIFEST.sha256` (10 isolated stateless Goldfish passes — `R1`–`R4`, `M1`–`M4`, `A1`, `C1` — 522,422 bytes total, sealed UTC `2026-12-04T00:58:21Z`, `chmod 444`)  
**Prior Audit Ledger:** `critical_editorial_audit_conjecture.md` *(note: referred to in the audit brief as `conjecture_editorial_audit_ledger.md`; 21 baseline items across 4 tiers)*  
**Notebook Sync Status:** Verified mechanically (`LaTeX 01` vs. local `src/ch00_prologue.tex`) that the 12 December-1 Socratic transition and debate-hardening edits are **already live** in `conjecture_collated.tex` and `src/*.tex`, while the older `LaTeX 00`–`99` notebook snapshots await write-back sync in Packet 3 (`E-T3-09`).

---

## 1. Executive Clean-Room Convergence Dashboard

| Tier | Category | `[CONVERGENT]` | `[CLEAN-ROOM NEW]` | `[LEDGER-ONLY VERIFIED]` | **Total Verified** |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Tier 1 (`E-T1-xx`)** | Mathematical, Technical & Documentary Accuracy | 5 | 21 | 1 | **27** |
| **Tier 2 (`E-T2-xx`)** | Macro-Structural & Section/Case-Study Reorderings | 5 | 4 | 0 | **9** |
| **Tier 3 (`E-T3-xx`)** | Cross-Chapter Consistency, Spoilers & Contract Alignment | 0 | 7 | 2 | **9** |
| **Tier 4 (`E-T4-xx`)** | Audience Digestibility & Jargon Decompression | 6 | 5 | 0 | **11** |
| **TOTAL** | **All Actionable Editorial Proposals** | **16** | **37** | **3** | **56** |

- **Quarantined False Positives / Already-Resolved / Stylistic Overreaches:** **15** (see `rejected_false_positives.md`), including **3 prior-ledger items** overturned or verified already resolved on `conjecture_collated.tex`:
  1. `LEDGER:T1-3` (Gowers July 26, 2026 Leiden Declaration quote) — **False positive in prior ledger**; primary sources (`7097e809` Gamburd *Overture* n.103 & `cd1bd980` Gowers's own blog) confirm Gowers wrote *two* separate non-signer posts (July 26 on Leiden, containing the exact `"there is no corresponding community of human experts"` quote, and September 17 on the Fields Medalists' letter).
  2. `LEDGER:T1-5` (core inner-involution bug in Walter's UGT) — **Already fixed** in `conjecture_collated.tex` L3932 (`its field involution (induced by the order-two automorphism of the finite field \mathbb{F}_{49})`), leaving only Remark 9.5's optional human-shortcut enrichment (`E-T1-19`).
  3. `LEDGER:T3-3` (alleged `1949` Weil epigraph date in Design 01) — **False positive in prior ledger**; `Monograph Design 01` L296–298 already matches `ch02` L872–873 (`Weil (1967)`).

### Highest-Impact `[CLEAN-ROOM NEW]` Discoveries (Absent from Prior Ledger)
1. **Gauss's Prime Table 200-Prime Error (`E-T1-01`, `M1`):** Exact sieve gives $\pi(1{,}920{,}000) - \pi(1{,}910{,}000) = 696$ (Gauss tallied $697$), NOT $896$/$897$ (`L0390–0391`).
2. **Mordell Torsion Omission & BSD $N_p$ Point-at-Infinity Asymptotic Shift (`E-T1-02`, `M1, R1`):** Omitting $E(\mathbb{Q})_{\mathrm{tors}}$ contradicts L0432, and omitting the projective point at infinity shifts $\prod (N_p/p)$ by Mertens' theorem from $(\ln X)^r$ to $(\ln X)^{r-1}$ (`L0426–0450`).
3. **Dulac's Problem Double Mathematical Error (`E-T1-09`, `M2, R2`):** $e^{-1/x}\sin(e^{1/x})$ is not even $C^1$ at $0$ (derivative blows up as $-x^{-2}\cos(e^{1/x})$—should be $e^{-1/x}\sin(1/x)$), and the vanishing asymptotic series belongs to $P(x)-x$, not $P(x)$ (`L2668–2678`).
4. **Scottish Book Problem 153 Triple Error (`E-T1-07`, `M2`):** Arbitrary bilinear sums are trivial by Stone–Weierstrass (must be sections of $f$); Problem 153 is equivalent to the Approximation Property, NOT Schauder bases (Szarek 1987); and Enflo—not Warsaw professor Mazur—traveled to Warsaw (`L1977–1986`).
5. **Odlyzko–te Riele Exponential Error (`E-T1-13`, `M3, R3`):** States `$y_0$ with $10^{65}$ digits` instead of a $65$-digit $y_0 \approx 10^{65}$ (making $x_0 = e^{y_0} \approx \exp(10^{10^{65}})$!), plus swaps Cray-1 vs. CDC CYBER 750 (`L3225–3228`).
6. **Hedetniemi's Conjecture Triple Error (`E-T1-14`, `M3, R3`):** Ratio $\chi(G\times H)/\min$ is proved $\le 1/2 + o(1)$, NOT unbounded away from zero (still open); $c=4$ took 3+ years (Tardif 2022–2023), not "within months"; and $\min \le 4$ is the ceiling where it *holds*, not *fails* (`L3352–3358`).
7. **Condensed Whitehead Inverted Model (`$V=L$`) & Light-vs.-$\kappa$-Condensed Conflation (`E-T1-17`, `M3, R3, M4`):** L3675 cites `$V=L$` for accidental splitting of non-free groups (contradicting L3635–3641; should be $\mathsf{MA}+\neg\mathsf{CH}$), and conflates light condensed independence with the $\kappa$-condensed / strongly compact cardinal theorem (`bb6bc485`).
8. **AlphaProof IMO 2024 P6 "Hard-Coded 2" Refutation (`E-T1-21`, `M4`):** Directly refuted by DeepMind's official release and IMO grader W. T. Gowers (`c2ff1407`).
9. **Alpöge–Buckmaster–Coiculescu Triple Error (`E-T1-22`, `M4`):** Matei (not Maria) Coiculescu; Sep 7–8 public release (Aug 15 was breakthrough); AI-assisted (Claude/Codex + Lean), not unaided "human preprints" (`L4210–4215`, `L5128–5134`).
10. **Ott-Heinrich (Not Ottokar) Keller (`E-T1-15`, `M3, M4`):** Wrong given name in Ch. 6 (`L3411`), Ch. 8 (`L4041`), and `references.tex` (`L5525`).
11. **Severe Ch. 7 $\to$ Ch. 8 Axiom Math CFSG Spoiler (`E-T2-08`, `A1, R3, R4`):** Ch. 7 narrates Axiom Math's October 2026 43.1M-line Lean 4 agent-swarm formalization before Ch. 8 ever defines Lean 4, `Mathlib`, or formal kernels and before Ch. 8's September 8 Navier–Stokes episode.
12. **Master Bibliography & Documentary Sweeps (`E-T1-24`, `E-T1-27`, `M1–M4`):** Misattributed `miniF2F` 2025 (Ospanov et al.) & `arXiv:2610.08144` (Bastounis–Circelli–Hansen) under `DeDeoDuede2026`; Poincaré chess-bystander analogy in *The Value of Science* (1905), not *Science and Method* (1908); `Rekvenyi2020`, `Buzzard2022`, `AlphaProof2024` (`Sifre` $\to$ `Sartran`), `Tao2010Epsilon` (Vol. I vs. II), `Avigad2024`, `Langlands1967`, `KhareWintenberger2009` (Shepherd-Barron).

---

## 2. Tier 2: Macro-Structural & Section/Case-Study Reordering Proposals (`E-T2-01`–`E-T2-09`)

*(Locking Tier 2 structure first is required before drafting final Tier 3/4 transition seams in Packets 2A–2D.)*

### `E-T2-01` `[CONVERGENT]` — Prologue Section Reordering (`1 -> 3 -> 4 -> 2`)
- **Sources:** `A1`, `LEDGER:T2-1` | **Module:** `src/ch00_prologue.tex` (`L0097–0334`)
- **Current Map:** (1) `Two Ledgers of Mathematics` $\to$ (2) `The Course of the Inquiry` $\to$ (3) `Definitions in Motion` $\to$ (4) `Certification, Comprehension, and the First Question`.
- **Diagnosis:** Placing the 5-figure book outline in slot #2 stalls philosophical momentum on page 3, introduces undefined terms (`conditional theorems`, `axiomatic independence`, `formal proof kernels`) before Sections 3–4 motivate them, and creates a 2022–2026 double-summary 90 lines apart (`L0228–0236` vs. `L0318–0326`).
- **Options:**
  - **`O1` (Recommended):** Reorder to `(1) Two Ledgers` $\to$ `(2) Definitions in Motion` $\to$ `(3) Certification, Comprehension, and the Pythiagora Threshold` $\to$ `(4) The Course of the Inquiry` (handing directly into Part I / Ch. 1 and eliminating the 2022–2026 double-summary).
  - **`O2` (Conservative):** Retain `1 -> 2 -> 3 -> 4`, tightening the `L0318–0326` overlap and adding inline glosses in Sec 2.
- **Downstream Seams Affected:** `E-T3-02`, `E-T3-06`, `E-T3-08`.

### `E-T2-02` `[CONVERGENT]` — Chapter 1 Placement & Density of Birch and Swinnerton-Dyer (`§1.1` vs. `§1.4`)
- **Sources:** `LEDGER:T2-3`, `R1` (altitude spike `L0412–0459`) | **Module:** `src/ch01_tables_machines.tex` (`L0356–0459`, `L0673–0782`)
- **Current Map:** `§1.1` pairs Gauss's hand prime tables (1791–1849) with BSD's EDSAC-2 elliptic-curve computations (1963–65), spiking into Mordell rank, modular point counts $N_p$, and $L(E,s)$ vanishing orders on pages 2–3 before `§1.2–1.3` drop back to elementary arithmetic ($8n+3 = a^2+2p$, Cramér coin flips).
- **Options:**
  - **`O1` (In-Place Decompression):** Keep Gauss + BSD as a hand-table / punched-tape diptych in `§1.1`, trimming ~25% of the elliptic-curve notation (discriminant $4A^3+27B^2\neq 0$) while sharpening the plain-language reciprocal link between $\prod(N_p/p)$ and $L(E,s)$.
  - **`O2` (Chronological Computational Arc):** Keep `§§1.1–1.3` entirely on accessible prime-number heuristics (`Gauss -> Euler/Pólya/Mazur -> Cramér/Granville/Hardy–Littlewood`), and move **BSD on EDSAC-2 (1963)** to open `§1.4` (*From Punched Tape to Automated Conjecturing*), forming a continuous 1963 $\to$ 1976 $\to$ 1980s $\to$ 2021 $\to$ 2023 computational progression.
- **Downstream Seams Affected:** `E-T3-08`, `E-T4-01`.

### `E-T2-03` `[CLEAN-ROOM NEW]` — Rebalance Chapter 1 `§§1.4–1.5`: DeepMind Saliency (Dec 2021) Before FunSearch (Late 2023)
- **Sources:** `A1` | **Module:** `src/ch01_tables_machines.tex` (`L0673–0860`)
- **Current Map:** `§1.4` runs AM (1976) $\to$ HR $\to$ Graffiti (1980s) $\to$ Ramanujan Machine (2021) $\to$ **FunSearch (late 2023, readable 20-line code)**; `§1.5` then steps *backward* two years to **Dec 2021 DeepMind neural saliency** (opaque weights + feature attribution) and runs only ~55 prose lines before the chapter wrap-up.
- **Options:**
  - **`O1` (Recommended):** End `§1.4` on the Ramanujan Machine (2021) opacity ceiling; open `§1.5` (*Peeking Inside the Black Box: Neural Saliency and Program Search*) with Dec 2021 DeepMind saliency (knots + Kazhdan–Lusztig) and climax on late-2023 FunSearch (readable emitted code), restoring strict chronology and epistemic escalation.
  - **`O2` (Keep Current Split):** Retain FunSearch in `§1.4` and Saliency in `§1.5`, adding a 1-sentence explicit non-chronological bridge at `L0786`.
- **Downstream Seams Affected:** `E-T3-08`, `E-T4-02`.

### `E-T2-04` `[CLEAN-ROOM NEW]` — Chapter 2 Epigraph Replacement, Riemann/Siegel & $\zeta(s)$ Placement, and Stray Shelah Coda
- **Sources:** `A1`, `R1`, `C1` | **Modules:** `src/ch02_analogies_margins.tex` (`L0869–0975`, `L1226–1232`), `src/ch01_tables_machines.tex` (`L0539–0555`), `src/ch04_lists_names_compact.tex` (`L2233–2246`)
- **Diagnosis:** (1) Ch. 2's epigraph is André Weil (1967, Modularity converse theorem), which is never explained in Ch. 2 and only analyzed in Ch. 4 §4.3 (`L2233–2246`); (2) Ch. 1 §1.2 (`L0539–0555`) deploys $\zeta(s)$, nontrivial zeros, critical line, and von Koch *before* Ch. 2 §2.1 (`L0902–0931`) defines $\zeta(s)$—and `§2.1` is an empirical debunking omitted from Ch. 2's title; (3) Saharon Shelah's 6-line model-theory coda (`L1226–1232`) is bolted awkwardly onto Monstrous Moonshine.
- **Options:**
  - **`O1` (Bold Architectural Fix — Recommended):** Replace Ch. 2's epigraph with Weil (1940/1949) or Langlands (1967) (moving Weil 1967 inline into Ch. 4 §4.3); **move Riemann 1859 / Siegel 1932 (`§2.1`) into Chapter 1** (solving the $\zeta(s)$ inversion cleanly and leaving Ch. 2 a pure 3-section triad matching *Analogies, Classifications, and Margins*); and cut or move Shelah (`L1226–1232`) to Ch. 7's independence section.
  - **`O2` (Conservative Fix):** Replace Ch. 2's epigraph with Weil (1940/1949) or Langlands (1967), **keep** Riemann/Siegel as Ch. 2 §2.1 (retitling Ch. 2 *Prophecies, Blueprints, and Margins*), trim Ch. 1's premature RH passage (`L0539–0555`) to 1 crisp sentence (also resolving `C1`'s single-home breach), and cut/relocate Shelah (`L1226–1232`).
- **Downstream Seams Affected:** `E-T3-02`, `E-T3-04`, `E-T3-08`, `E-T4-01`, `E-T4-03`.

### `E-T2-05` `[CONVERGENT]` — Chapter 3 §3.3 Misclassification of Barry Mazur's 1959 Swindle (Solved Theorem vs. "Productive Failure")
- **Sources:** `A1`, `R2`, `LEDGER:T2-5` | **Modules:** `src/ch03_scaffolding_failure.tex` (`L1582–1712`), optionally `src/ch07_independence_aftermath.tex` (`L3945–3980`)
- **Diagnosis:** §3.3 defines `\term{productive failure}` strictly around *unsuccessful or partial proof attempts* (`L1587`), yet its centerpiece middle vignette (`L1638–1670`) is Mazur's **successful 1959 proof** of the collared generalized Schoenflies Conjecture.
- **Options:**
  - **`O1` (Reframe In Place — Ledger Proposal):** Keep Mazur's swindle in Ch. 3 §3.3, retitle §3.3 *Productive Failure and Creative Obstruction: Ideal Numbers, Collars, and Deformations*, and attribute the *failure* explicitly to naive uncollared generalization refuted by Alexander's 1924 horned sphere.
  - **`O2` (Relocate to Ch. 7 — A1 Proposal):** Move Mazur's 1959 swindle (`L1638–1670`) to Ch. 7 §7.3 (`Proof-to-Toolkit Conversion`) alongside Modularity and Ricci flow, keeping Ch. 3 §3.3 strictly on unsuccessful/flanking attacks (Kummer + Mazur's Galois deformation rings).
- **Downstream Seams Affected:** `E-T3-08`, `E-T4-04`.

### `E-T2-06` `[CLEAN-ROOM NEW]` — Chapter 5 Epigraph Replacement (Narrow Tymoczko 1979 $\to$ Broad Communal Verification Quote)
- **Sources:** `A1` | **Module:** `src/ch05_disputes_deadlocks.tex` (`L2370–2371`, `L2732–2740`)
- **Diagnosis:** Tymoczko's 1979 epigraph applies strictly to computer proofs (`§5.3`), leaving `§5.1` (priority clashes), `§5.2` (human referee gaps), and `§5.4` (IUTT private-language deadlock) unframed.
- **Options:**
  - **`O1` (Recommended):** Replace Chapter 5's epigraph with a broader quote on communal proof verification (e.g., Thurston 1994 or Granville 2023) and fold Tymoczko's quote inline into `§5.3` (`L2732–2740`).
  - **`O2`:** Keep Tymoczko (1979) as Chapter 5's epigraph.
- **Downstream Seams Affected:** `E-T3-08`.

### `E-T2-07` `[CONVERGENT]` — Chapter 7 Section Swap (`§7.2 Dialectical Reframing` Before `§7.1 Axiomatic Independence`)
- **Sources:** `A1`, `LEDGER:T2-2` | **Modules:** `src/ch07_independence_aftermath.tex` (`L3491–3813`), `src/ch06_counterexamples_small_numbers.tex` (`L3469–3481`)
- **Current Map:** `§7.1 Axiomatic Independence` $\to$ `§7.2 Dialectical Reframing` $\to$ `§7.3 The Morning After`.
- **Proposed Map (`§7.2 -> §7.1 -> §7.3`, retitled *Reframing, Independence, and the Morning After*):**
  1. **New §7.1:** `Dialectical Reframing, Resurrection, and Surgical Reduction` (picks up immediately from Ch. 6's ZFC counterexamples and Chapter 7's Lakatos epigraph `L3494`).
  2. **New §7.2:** `Axiomatic Independence and Categorical Escape` (escalates via a clean Socratic turn from ZFC-refutable conjectures to ZFC-undecidable conjectures, culminating in condensed mathematics).
  3. **§7.3:** `The Morning After: Why Classifications and Prophecies Age Differently`.
- **Options:** `O1` (Recommended: Execute swap + retitle chapter) vs. `O2` (Keep current order and swap Lakatos's epigraph for a Gödel/Cohen independence epigraph).
- **Downstream Seams Affected:** `E-T3-06`, `E-T3-08`, `E-T3-09` (adapts Socratic bridge #10 polarity), `E-T4-08`, `E-T4-09`.

### `E-T2-08` `[CLEAN-ROOM NEW]` — Relocate Axiom Math's Oct 2026 CFSG Lean 4 Formalization from Chapter 7 §7.3 to Chapter 8 §8.4
- **Sources:** `A1`, `R3` (`CP-11`), `R4` (`CP-02`) | **Modules:** `src/ch07_independence_aftermath.tex` (`L3905–3944`, `L4002–4014`), `src/ch08_kernels_manufacturing.tex` (`L4191–4196`, `L4375–4461`)
- **Diagnosis:** Narrating Axiom Math's October 26, 2026 43.1M-line Lean 4 formalization in Ch. 7 §7.3 violates both technical pedagogy (uses `Lean 4`, `Mathlib`, `dependent type theory`, `formal kernel` before Ch. 8 §8.1 defines them) and chronology (narrates Oct 2026 before Ch. 8's Sep 8, 2026 Navier–Stokes, forcing an awkward `"One month earlier"` step backward at `L4195`, while also creating `R3-CP11`'s CFSG chronology strain at `L4002–4014`).
- **Options:**
  - **`O1` (Recommended):** Move the full Axiom Math Oct 2026 formalization (`L3905–3944`, plus `E-T1-19`'s Remark 9.5 human shortcut) into **Ch. 8 §8.4** (*Post-Proof Excavation and Big Math*) as the flagship concrete realization of human-steered "Big Math"; leave a crisp 2-sentence forward pointer at the close of Ch. 7's CFSG consolidation (`L3905`) and delete Ch. 8's backward callback (`L4191–4196`).
  - **`O2` (Conservative):** Keep Axiom Math in Ch. 7 §7.3, add brief inline glosses for Lean 4 / formal kernel / `Mathlib`, and repair Ch. 7's closing bridge (`L4002–4014`) so it does not claim formalization preceded human proof in CFSG.
- **Downstream Seams Affected:** `E-T1-19`, `E-T3-02`, `E-T3-04`, `E-T3-06`, `E-T3-08`, `E-T3-09`, `E-T4-10`, `E-T4-11`.

### `E-T2-09` `[CONVERGENT]` — De-Spoiler the Chapter 8 / Chapter 9 Boundary & Repair Chapter 9 §9.1 Chronology
- **Sources:** `A1`, `R4` (`CP-05`, `CP-08`), `LEDGER:T2-4` | **Modules:** `src/ch08_kernels_manufacturing.tex` (`L4426–4445`), `src/ch09_new_governance.tex` (`L4476–4586`, `L4684–4688`)
- **Diagnosis:** (1) Ch. 8 §8.4 (`L4426–4445`) quotes Terence Tao's Nov 27, 2026 *Hard Fork* `"toxic waste"` critique of `"raw GitHub dumps"` *before* Ch. 9 §9.1 (`L4567–4580`) narrates OpenAI's Oct 6 722-manuscript GitHub drop; (2) Ch. 9 §9.1 flashes backward from Sep 14 (Minzer) $\to$ Sep 11 (Fields Medalists) $\to$ Sep 6–7 (Buckmaster) $\to$ Oct 6; (3) Abouzaid's *First Proof* (`L4684–4688`) interrupts the Genre V `formal-conjectures`/`Palomar` pair.
- **Options:**
  - **`O1` (Recommended):** Keep Ch. 8 §8.4 strictly on epistemology/excavation (Sanderson, Erdős 1196, Tao's constructive "Big Math", plus Axiom Math if `E-T2-08: O1`); move Tao's `"toxic waste"` / `"raw GitHub dumps"` critique into Ch. 9 §9.1 immediately after the Oct 6 GitHub drop; reorder Ch. 9 §9.1 strictly chronologically (`May unit-distance -> Sep 6–8 Buckmaster/Navier–Stokes -> Sep 11 Fields Medalists -> Sep 11–14 Minzer -> Oct 6 722-manuscript drop -> Tao verdict`); move *First Proof* (`L4684–4688`) to Ch. 9 §9.1 (or Ch. 8 §8.2). *(Note: Gowers's July 26 Leiden quote remains in Ch. 9 §9.3 per `RFP-01`, with optional 1-sentence note of his Sep 17 Fields Medalists post in §9.1.)*
  - **`O2` (Partial):** Move Tao's `"toxic waste"` critique to Ch. 9 §9.1 and fix §9.1 chronology, leaving *First Proof* in §9.2 with a 1-sentence bridge.
- **Downstream Seams Affected:** `E-T3-04`, `E-T3-05`, `E-T3-06`, `E-T3-08`, `E-T3-09`, `E-T4-11`.

---

## 3. Tier 1: Mathematical, Technical & Documentary Accuracy Fixes (`E-T1-01`–`E-T1-27`)

| ID | Provenance (Sources) | Module & Lines | Concise Technical / Primary-Source Diagnosis |
| :--- | :--- | :--- | :--- |
| **`E-T1-01`** | `[CLEAN-ROOM NEW]` (`M1`) | `ch01` L0389–0392 | Exact sieve gives $\pi(1{,}920{,}000)-\pi(1{,}910{,}000) = 696$ (Gauss tallied `697`), NOT `896`/`897` (200-prime transcription slip inherited from Tschinkel 2006). |
| **`E-T1-02`** | `[CLEAN-ROOM NEW]` (`M1, R1`) | `ch01` L0426–0450 | Mordell's 1922 theorem omits finite torsion $E(\mathbb{Q})_{\mathrm{tors}}$ (contradicting L0432); BSD affine count $N_p$ omits point at infinity, shifting $\prod (N_p/p)$ from $(\ln X)^r$ to $(\ln X)^{r-1}$ by Mertens' theorem. |
| **`E-T1-03`** | `[CLEAN-ROOM NEW]` (`M1`) | `ch01` L0547–0782 | Five verified slips: von Koch 1901 proved $O(\sqrt{x}\ln x)$; Cramér proved $O(\sqrt{x}\ln x)$ in 1920 (not 1936); credit Emma Lehmer alongside D. H. Lehmer; 16 of 17 HR sequences believed novel; FunSearch's new asymptotic capacity bound ($2.2202$) came from *admissible sets*, not the $n=8$ 512-cap-set ($512^{1/8}\approx 2.181 < 2.2174$). |
| **`E-T1-04`** | `[CLEAN-ROOM NEW]` (`M1`) | `ch01` L0811–0824 | Davies–Juhász–Lackenby–Tomašev (2021) refined the knot bound using **injectivity radius** $\operatorname{inj}(K)$ (shortest closed geodesic), not "a second meridional cusp parameter"; input count was `17` invariants, not "dozens". |
| **`E-T1-05`** | `[CLEAN-ROOM NEW]` (`M1`) | `ch02` L0951–1291 | Four Ch. 2 errors: Siegel 1932's second unattained analytical result was a novel integral representation of $\zeta(s)$ (Gram/Backlund/Hutchinson had surpassed Riemann's first zeros); Weil's quotient `P_1(T)\cdots P_{2d-1}(T)` needs `P_3(T)` and `P_2(T)`; Gorenstein could not conjecture "26 sporadic groups" in 1972 (7 found 1973–76, contradicting L1193); Euler's June 30, 1742 reply still counted `1` as prime. |
| **`E-T1-06`** | `[CLEAN-ROOM NEW]` (`M2, R2`) | `ch03` L1415–1824 | GRH bounds smallest **primitive root** (not smallest prime, which is exponential in $\ln p$) polylogarithmically; specify analytic continuation for $\zeta, L$; qualify $R(k) > 2^{k/2}$ for $k \ge 3$ and "Since 1935 and 1947"; note Brown (1960) on Schoenflies, Fontaine–Mazur (1993), and add Tao 2019/2022 Collatz citation (currently cited to `Lagarias2010`). |
| **`E-T1-07`** | `[CLEAN-ROOM NEW]` (`M2`) | `ch04` L1977–1986 | Scottish Book Problem 153: arbitrary bilinear sums are trivial by Stone–Weierstrass (must use sections $f(a_k,y)f(x,b_k)$); Grothendieck proved equivalence to the **Approximation Property**, NOT Schauder bases (Szarek 1987 separated them); **Enflo** traveled to Warsaw (Mazur lived there). |
| **`E-T1-08`** | `[CLEAN-ROOM NEW]` (`M2`) | `ch04` L2005–2301 | OEIS has no `CONJ` field (conjectures live in `%C` Comments / `%F` Formula); Kirby 1978 was **40 pages** (pp. 273–312), not 80; `erdosproblems.com` had **1,221** entries by Oct 2026 (`Bloom2026`); Serre checked small conductors immediately (`Harris2020`); Granville's 2023 essay title (*"Accepted proofs: Objective truth, or culturally robust?"*) differs from the *Quanta* interview title. |
| **`E-T1-09`** | `[CLEAN-ROOM NEW]` (`M2, R2`) | `ch05` L2668–2678 | Dulac's Problem double error: (1) $e^{-1/x}\sin(e^{1/x})$ is not even $C^1$ at $0$ ($f'(x) \sim -x^{-2}\cos(e^{1/x})$ blows up; replace with $e^{-1/x}\sin(1/x)$); (2) the vanishing asymptotic series is for the displacement map $\Delta(x) = P(x) - x$, not $P(x)$. |
| **`E-T1-10`** | `[CLEAN-ROOM NEW]` (`M2`) | `ch05` L2499–2934 | Ch. 5 bundle: CMI award March 2010 vs. Perelman refusal July 2010, Yang Le June 3 Beijing press conference (25%), Kleiner–Lott 269 pp.; Papakyriakopoulos 1957 *PNAS* lacked Loop Theorem (separate *PLMS* paper) + tower two-case split; Appel–Haken 1,834 (1977) / 1,476 (1989); Hales 2005 *Annals* (121 pp.) published *without* attached disclaimer after Conway's objection; *abc* joint 1985 origin (Oesterlé–Masser), cite Elkies 1991 (not `Oesterle1988`), coprimality/effectivity in 3-line FLT, IUTT local *Tate* parameter $q$ (not Frobenius), *PRIMS* 723-page issue (721 pp. IUTT, not 722). |
| **`E-T1-11`** | `[CONVERGENT]` (`M3, LEDGER:T1-4`) | `ch06` L3021–3026 | Moser's Circle: pairs $\binom{n}{2}$ correspond to **whole chords**, not chord segments (crossings split chords into $\binom{n}{2}+2\binom{n}{4}$ segments, giving $R(n)=1+\binom{n}{2}+\binom{n}{4}$ by Euler's formula). |
| **`E-T1-12`** | `[CLEAN-ROOM NEW]` (`M3`) | `ch06` L3131–3138 | Offset $\operatorname{Li}(x)=\int_2^x dt/\ln t$ violates $\pi(x)<\operatorname{Li}(x)$ at $x\in\{2,3,4,5,7\}$ (requires $\operatorname{li}(x)$ or $x\ge 8$); $10^{19}$ was proved analytically from zeta zeros by **Büthe (2018)**, not "exhaustive prime tables" or `BaysHudson2000`. |
| **`E-T1-13`** | `[CLEAN-ROOM NEW]` (`M3, R3`) | `ch06` L3225–3239 | Odlyzko–te Riele (1985): $y_0 = \ln x_0$ has **~65 digits** ($y_0 \approx 10^{65}$), NOT "$10^{65}$ digits"; zero tables computed on **CDC CYBER 750**, LLL run on **Cray-1**; Mertens records past $10^{16}$ reach `0.585768 > 0.58` (Kuznetsov 2011). |
| **`E-T1-14`** | `[CLEAN-ROOM NEW]` (`M3, R3`) | `ch06` L3258–3358 | Hedetniemi triple error: ratio $\chi(G\times H)/\min$ proved $\le 1/2+o(1)$ (Zhu 2021), NOT unbounded away from zero (still open); $c=4$ took 3+ years (Tardif 2022–2023), not "within months"; $\min \le 4$ is ceiling where conjecture **holds**, not fails. Tait: 38-vertex minimality proved by Holton–McKay (1988), **Juraj** (not Jürgen) Bosák, vertex splitting to face-coloring (not dualization), 1880–1884. |
| **`E-T1-15`** | `[CONVERGENT]` (`M3, R3, M4, LEDGER:T1-1`) | `ch06` L3385–3435, `ch08` L4041, `refs` L5525 | Keller graph $G_{d,s}$ has **$(2s)^d$** vertices, NOT $s^d$ (self-contradicted by $12^7$ at L3453); **Ott-Heinrich Keller** (not Ottokar) in Ch. 6, Ch. 8, and `Keller1930`; Borsuk precision: Kahn–Kalai 1993 is **3 pages** (`60--62`), hyperplane dimension $\binom{m}{2}-1=1{,}325$, credit Perkal (1947), Hinrichs–Richter, Jenrich–Brouwer. |
| **`E-T1-16`** | `[CLEAN-ROOM NEW]` (`M3`) | `ch07` L3535–3591 | Hyperbolic triangle angle sums decrease **linearly** with area ($\pi - \mathrm{Area}/k$), not "vary inversely" ($\propto 1/\mathrm{Area}$); Cantor proved uncountability in 1874 and diagonal argument in **1891** (after 1878 CH); Cohen/Easton forcing allows **any** higher regular cardinal (indeed any cardinal of uncountable cofinality). |
| **`E-T1-17`** | `[CLEAN-ROOM NEW]` (`M3, R3, M4`) | `ch07` L3660–3680, `ch10` L4994–4999 | Condensed Whitehead (`bb6bc485`): (a) L3675 cites `$V=L$` for accidental splitting of non-free groups, contradicting L3635–3641 (should be $\mathsf{MA}+\neg\mathsf{CH}$); (b) strongly compact cardinals rule out universal failure across all uncountable $\kappa$-condensed categories, NOT light condensed independence; (c) Bergfalk et al. gave two **alternative** ZFC/forcing proofs, not "constructive"; (d) harmonize Epilogue L4994–4999. |
| **`E-T1-18`** | `[CLEAN-ROOM NEW]` (`M3`) | `ch07` L3771–3969, `refs` L5536–5539 | Greenfeld–Lev (2017) proved 3D Fuglede only for **convex polytopes** (not general convex bodies, per `86fc23db`); remove Nicholas Shepherd-Barron from CHT (2008) *IHÉS* in `KhareWintenberger2009` and credit Barnet-Lamb & Geraghty for the 2011 Sato–Tate completion. |
| **`E-T1-19`** | `[LEDGER-ONLY VERIFIED]` (`LEDGER:T1-5` [partial]) | `ch07` L3936–3944 *(or `ch08` §8.4 if `E-T2-08: O1`)* | *Depends on `E-T2-08`.* Add 1–2 sentences noting Axiom Math Remark 9.5 (`ea82364d`): after `AxiomProver` proved Theorem 2.3 ("Preservation of simple tops"), human mathematicians found a much shorter first-generation shortcut bypassing Theorem 2.3 entirely. |
| **`E-T1-20`** | `[CLEAN-ROOM NEW]` (`M4`) | `ch08` L4108–4128 | LTE completed **July 14, 2022**—one week *after* Kevin Buzzard's **July 7, 2022** ICM plenary (`facfc529`), not weeks before; Ruzsa (1999) proved single-subspace containment $|H|\le K^2 2^{K^4}|A|$, so covering by a subspace of size $\le |A|$ requires $2K^2 2^{K^4}$ cosets. |
| **`E-T1-21`** | `[CLEAN-ROOM NEW]` (`M4`) | `ch08` L4185–4188 | Delete false claim that human specialists `"hard-coded the numerical answer 2"` into IMO 2024 Problem 6 for AlphaProof (refuted verbatim by DeepMind & IMO grader W. T. Gowers in `c2ff1407`). |
| **`E-T1-22`** | `[CLEAN-ROOM NEW]` (`M4`) | `ch08` L4210–4215, `ch09` L4559, `refs` L5128–5134 | Alpöge–Buckmaster–**Matei** (not Maria) Coiculescu (2026): Aug 15 was private breakthrough, posted publicly **Sep 7–8, 2026** (`07ed0128`), and developed with substantial AI assistance (Claude/Codex + Lean), not unaided "human preprints"; harmonize Buckmaster statement date (`Sep 7--8`). |
| **`E-T1-23`** | `[CONVERGENT]` (`M4, LEDGER:T1-2`) | `ch08` L4224–4228 | Fefferman's official Clay Millennium Navier–Stokes specification explicitly permits smooth rapidly decaying external forcing under breakdown clauses (C)/(D) (`8ce6544b`); replace false "homogeneous source-free Clay specification" claim with the true distinctions (unforced $f\equiv 0$ problem remains open; OpenAI declined to claim prize pending scholarly review; 166-page/616k-line proof unread). |
| **`E-T1-24`** | `[CLEAN-ROOM NEW]` (`M4`) | `ch08` L4305–4323, `refs` L5312–5316 | Separate two misattributed citations from `DeDeoDuede2026` (`d86b63e2`): 2025 `miniF2F` audit is **Ospanov, Farnia, & Yousefzadeh (2025)** (`462391a7`), and *Navier–Stokes Lost in Translation* (`arXiv:2610.08144`, Oct 2026) is by **Alexander Bastounis, Fabian Circelli, & Anders C. Hansen**. |
| **`E-T1-25`** | `[CONVERGENT]` (`M4, LEDGER:T1-7`) | `ch09` L4552, L4569–4576 | Oct 6, 2026 bulk release (`07ed0128`, `8ce6544b`): note `3` manuscripts withdrawn and `14` revised within 24 hours, only ~half Lean-formalized (with some proving weaker claims than PDFs), `372` topics / `377` results, explicitly name the Unique Games claim before Moshkovitz's quote, and note Fields Medalists letter grew from `25` initial to `28` signatories (`13a1353d`, `07ed0128`). |
| **`E-T1-26`** | `[CONVERGENT]` (`M4, LEDGER:T1-6`) | `ch09` L4640–4833, `refs` L5101–5105 | Ch. 9 tooling & institutional bundle: (a) Kourovka quarantine began **Sep 30, 2026** (not "That same week") and remove unverified `"seventy-nine human-confirmed AI solutions"` (`1be4e0a0`); (b) *First Proof* (`arXiv:2602.05192`, title simply `"First Proof"`) tested 10 privately *proved* research lemmas, not open conjectures; (c) ICARM = Institute for **Computer-Aided** (not Assisted) Reasoning in Mathematics (`d7d96f58`); (d) Palomar (`549a5801`): name Lean's **`Comparator`** tool, **`formalization.yaml`**, and the **non-deterministic LLM** alignment check alongside verified external checkers `NanoDa` and `con-ron`; (e) AGMAI was formed by 9 independent mathematicians after OpenAI approached them and **hosted** at IAS (`0df5fe11`, `24de91d1`); (f) reframe `"Four-Way Split Model"` as authorial synthesis rather than attributing to unnamed `"sociologists of the 2026 transition"` (`499fae82`). |
| **`E-T1-27`** | `[CLEAN-ROOM NEW]` (`M1–M4`) | `ch10` L4925–5018, `refs` multiple | Epilogue: Graffiti's `7,500` were raw database-consistent *conjectures*, not "true graph bounds" (L4926); Poincaré's chess-bystander analogy is in ***The Value of Science*** (*La Valeur de la science*, **1905**, Ch. I), NOT *Science and Method* (1908) (L5013–5018). Master bibliography fixes: `Rekvenyi2020` (Vol. 34, 2019, pp. 134–142), `Langlands1967` (Mueller 2018, pp. 493–528), `Tao2010Epsilon` (Vol. II for Mazur's swindle), `AlphaProof2024` (`Sartran` not `Sifre`; separate *Nature* 2025 from AG1 *Nature* 625), `Buzzard2022` (*"What is the point of computers?"*, vol. 2, 2023, pp. 578–608), `Avigad2024` (2008/2010 dates & venues), `Visser2022` (2020), `AxiomCFSG2026` (Defant & Ono, *"The Unbalanced Group Theorem"*), `MinzerFeiWang2026` (alphabetical Fei, Minzer, Wang), `LeidenDeclaration2026` (arXiv Sep 28, 2026), `Ford2020` & `ZhangTan2026` (complete metadata). |

---

## 4. Tier 3: Cross-Chapter Consistency, Spoiler Removal & Design-Contract Alignment (`E-T3-01`–`E-T3-09`)

- **`E-T3-01`** `[LEDGER-ONLY VERIFIED]` (`LEDGER:T3-1`) — `ch04` §4.1, `ch09` §9.2 (`depends_on: []`): Bridge Prologue's directional conjecture definition with neutral open problems in *Kourovka* and `formal-conjectures`'s `answer(sorry)`.
- **`E-T3-02`** `[CLEAN-ROOM NEW]` (`C1, R1, R2, R4`) — `ch00, ch01, ch02, ch03, ch07, ch09` (`depends_on: ["E-T2-01", "E-T2-04", "E-T2-08"]`): Fix 14 Define-Before-Use (`\term{...}`) premature uses (`conditional theorem`, `axiomatic independence`, `categorical repair`, `formal kernel`, `proof certificate`, `interactive theorem prover`, `fractional relaxation`, `manifold`, `dependent type theory`, `sorry` before `answer(sorry)`, premature Ch. 1 `docket`).
- **`E-T3-03`** `[CLEAN-ROOM NEW]` (`C1`) — All chapters (`depends_on: []`): Design 02 Rules B & C lexical scrub in narrator voice (~35 verified physics/biology/astronomy/decorative metaphors: `evolutionary`, `sighting a comet`, `eclipsed`, `pass for a natural law`, `law in the empirical sciences`, `specimens ... axiomatic universe`, `specimen hunt`, `swarms` ×4, `natural history` ×2, `terminological fossils`, `spawned`, `crystallizes/crystallized` ×3, `phase interference`, `macroscopic` ×3, `engine` ×5, `tilt ... pole`, `repelling`, `empirical lens`, `anatomy`, `gestation`, `given birth to`, `anvil`, `ambush` ×5, `archival scar`, precautionary `equilibrium` $\to$ `stationary points`, quote technical `"wild"`).
- **`E-T3-04`** `[CLEAN-ROOM NEW]` (`C1, A1, R1, R4`) — `ch01, ch02, ch05, ch08, ch09, ch10` (`depends_on: ["E-T2-04", "E-T2-08", "E-T2-09"]`): Trim oversized single-home callbacks & deduplicate doublets (Ch. 1 premature Hedetniemi spoiler & RH callback; Ch. 5 redundant Thurston/Hamilton & Kempe/Heawood recaps; Ch. 8 *Sealed Vault* vs. Epilogue *Unenterable Deed*; Ch. 9 `misformalization` repeating Ch. 8 `x/0=0`; Epilogue 4-sentence Whitehead recap, duplicate 2026-reforms list, and 18-line Part I–IV roll-call).
- **`E-T3-05`** `[CLEAN-ROOM NEW]` (`A1, C1, R2, R4`) — `ch01, ch02, ch03, ch04, ch05, ch06, ch08, ch09` (`depends_on: ["E-T2-09"]`): Harmonize cross-chapter dates & seams (BCDT Modularity `1999 (published 2001)`, Gonthier Coq `2004 (published 2008)`, Appel–Haken `1,936/1,834/1,476`, Ch. 1 unfulfilled Ch. 6 forward promise on Granville/Hensley–Richards, premature Leiden citation in Ch. 9 §9.1, Ch. 8 *Navier–Stokes Lost in Translation* verdict clarity, Ch. 9 Minzer vs. OpenAI $2$-to-$1$/UGC payoff, remove premature `social-compact` `\metaphorcallback` tags in Ch. 2 L1328 and Ch. 3 L1835).
- **`E-T3-06`** `[CLEAN-ROOM NEW]` (`A1, R2`) — All chapters (`depends_on: ["E-T2-01", "E-T2-07", "E-T2-08", "E-T2-09"]`): Break 5 mechanical rhetorical templates (`Define \term{X} as...`, `"Yet...?"` section closings, theatrical `"strict formalist/skeptic might object"` cues, echo-recap chapter openings in Ch. 3/6/7, Ch. 9 list saturation) & refine Ch. 4 §4.1 dual taxonomy / Taniyama 1955 mimeograph grouping.
- **`E-T3-07`** `[CLEAN-ROOM NEW]` (`M1, M2, M3, R1, R2, R3`) — `ch01`–`ch07`, `ch10` (`depends_on: []`): Fix 18 LaTeX math-mode / stray tilde / Roman-numeral glitches (`L0424`, `L0633`, `L0657`, `L1007`, `L1517`, `L1642`, `L1686`, `L1798`, `L1803`, `L2187`, `L2847`, `L2893`, `L3072`, `L3298`, `L3421`, `L3424`, `L3740`, `L3965`), plus Pólya garbled syntax (`L3180–3181`) and Epilogue `"convex theorems"` (`L5069`) / mixed sheaf verb (`L5081`).
- **`E-T3-08`** `[CLEAN-ROOM NEW]` (`C1, M2`) — Notebook `Monograph Design 01–04` (`depends_on: ["E-T2-01", "E-T2-02", "E-T2-03", "E-T2-04", "E-T2-05", "E-T2-06", "E-T2-07", "E-T2-08", "E-T2-09"]`): Sync Design 01 outlines/epigraphs with approved `T2` moves; update Design 02 `\metaphorcallback` map & Prologue `sheaf` note; add 7 missing Primary Chapter rows + Borsuk date fix (`1933`) in Design 03; remove non-existent `OEIS (CONJ fields)` in Design 04.
- **`E-T3-09`** `[LEDGER-ONLY VERIFIED]` (`LEDGER:T3-2`) — Notebook `LaTeX 00`–`99` (`depends_on: ["E-T2-07", "E-T2-08", "E-T2-09"]`): Write back canonical `src/*.tex` (which already includes all 12 Dec-1 Socratic transition bridges, adapting bridge #10 polarity if `E-T2-07` is approved) to notebook `LaTeX 00`–`99` in Packet 3.

---

## 5. Tier 4: Audience Digestibility & Specialist-Jargon Decompression (`E-T4-01`–`E-T4-11`)

- **`E-T4-01`** `[CLEAN-ROOM NEW]` (`R1`) — `ch00, ch01` (`depends_on: ["E-T2-02", "E-T2-04"]`): Prologue/Ch. 1 §§1.1–1.3 mechanistic bridges & double-takes (hollow cube `2+2=4`, 1976 4CT vs. 2022–26, BSD reciprocal growth-vs.-vanishing & Siegel formulas, `\limsup`, Granville's factor of `2`, Maier's residue grids, Artin/Dirichlet $L$-functions, Riemann total-zero check).
- **`E-T4-02`** `[CONVERGENT]` (`R1, LEDGER:T4-5`) — `ch01` §1.5 (`depends_on: ["E-T2-03"]`): Hyperbolic knot cusp drilled-tube visual gloss & Kazhdan–Lusztig / Bruhat graph card-shuffling picture.
- **`E-T4-03`** `[CONVERGENT]` (`R1, C1, LEDGER:T4-3`) — `ch02` §§2.2–2.4 (`depends_on: ["E-T2-04"]`): Weil missing bridges ($\exp\leftrightarrow$ rational function; $T=q^{-s}\leftrightarrow$ RH), reconcile `"without numerical enumeration at all"` vs. worked cases, Langlands 10-term decompression, Moonshine ($q=e^{2\pi i\tau}$, `196,884 = 1+196,883`), Feit–Thompson even-order $\to$ involutions link, expand `ICM`, `JCT`, `Pali bácsi`, `Nachlass`.
- **`E-T4-04`** `[CLEAN-ROOM NEW]` (`R2, C1`) — `ch03` (`depends_on: ["E-T2-05"]`): Functional bridges for Frey–Serre–Ribet level-lowering, mod-$2$ cohomology class $\kappa(M)$ (fixing `"two-element cohomology invariant"`), Dedekind ideals, Mazur $R \cong \mathbb{T}$ & `$\operatorname{Spec}(\mathbb{Z})$`, Ribet/Deligne tricks, active-collapse (`UO-01`), survivorship-bias (`UO-05`), and Collatz vs. *abc* isolation (`UO-04`).
- **`E-T4-05`** `[CLEAN-ROOM NEW]` (`R2`) — `ch04` (`depends_on: []`): Serre's *FAC* free/projective module vector-space analogy, shared Modularity anchor for Shimura/Weil, Serre's earned-restraint rationale (`UO-07`), and Dalmatian-filter callback gloss (`L2327`).
- **`E-T4-06`** `[CONVERGENT]` (`R2, LEDGER:T4-4`) — `ch05` (`depends_on: []`): Functional glosses for Ricci flow, Katz's Selmer bound, Papakyriakopoulos's covering tower, Dulac's first-return map, and Scholze–Stix's scale-ruler analogy; PLUS answer `UO-02` (why Lean/Coq hasn't settled Corollary 3.12) and `UO-03` (how formal certification interacts with Tymoczko's surveyability).
- **`E-T4-07`** `[CLEAN-ROOM NEW]` (`R3`) — `ch06` (`depends_on: []`): Define `clique` and `independent set`, explain cyclotomic degree $48$, Euler $n=4$ $N^3$ search cost, zeta phase-waves & LLL vector shortening, Hedetniemi $G \boxtimes K_q$, Kahn–Kalai Frankl–Wilson, Keller offset-cube edge geometry, and split the 65-word SAT sentence.
- **`E-T4-08`** `[CONVERGENT]` (`R3, R4, LEDGER:T4-1`) — `ch07, ch10` (`depends_on: ["E-T2-07"]`): Condensed Whitehead decompression ($\operatorname{Ext}^1=0$ as untwisted gluing, test-space probing), explicit "moving the goalposts" defense (`R3-CP07`), and Epilogue distinction between foundational axioms ($\mathsf{ZFC}$) vs. ambient category (`R4-CP12`).
- **`E-T4-09`** `[CONVERGENT]` (`R3, C1, LEDGER:T4-2`) — `ch07` (`depends_on: ["E-T2-07"]`): Mori's Minimal Model Program birational-surgery decompression + fix Lakatosian taxonomy slippage on convex Fuglede (`exception-handling`, not `monster-barring`).
- **`E-T4-10`** `[CONVERGENT]` (`R3, LEDGER:T4-6`) — `ch07` §7.3 (`depends_on: ["E-T2-08"]`): Define `involution` and `centralizer` on first use, plain-English lead for Walter's UGT bug, gloss `$R \cong \mathbb{T}$` and `quarter-pinched curvature`.
- **`E-T4-11`** `[CLEAN-ROOM NEW]` (`R4`) — `ch08, ch09, ch10` (`depends_on: ["E-T2-08", "E-T2-09"]`): Part IV & Epilogue decompression bundle (propositions-as-types bridge, PFR entropy link, forced Navier–Stokes physical intuition, Sarnak $\Delta(q)=\sum\tau(n)q^n$, Erdős 1196 elementary statement, $4$-to-$1$/$2$-to-$1$ games gloss, Palomar axioms + LLM-audit/triviality-spam caveats, AGMAI Pathway 2A/2B numbering & enforcement leverage, and mathematical sheaf gloss).

---

## 6. Seam Dependency Graph (`E-T2-xx` $\to$ Dependent Proposals)

```text
E-T2-01 (Prologue reorder)          --> E-T3-02, E-T3-06, E-T3-08
E-T2-02 (Ch. 1 BSD placement)       --> E-T3-08, E-T4-01
E-T2-03 (Ch. 1 Saliency/FunSearch)  --> E-T3-08, E-T4-02
E-T2-04 (Ch. 2 Epigraph/Riemann)    --> E-T3-02, E-T3-04, E-T3-08, E-T4-01, E-T4-03
E-T2-05 (Ch. 3 Mazur swindle)       --> E-T3-08, E-T4-04
E-T2-06 (Ch. 5 Epigraph)            --> E-T3-08
E-T2-07 (Ch. 7 Sec 1/2 swap)        --> E-T3-06, E-T3-08, E-T3-09, E-T4-08, E-T4-09
E-T2-08 (Ch. 7->8 Axiom Math CFSG)  --> E-T1-19, E-T3-02, E-T3-04, E-T3-06, E-T3-08, E-T3-09, E-T4-10, E-T4-11
E-T2-09 (Ch. 8->9 Tao & Sec 9.1)    --> E-T3-04, E-T3-05, E-T3-06, E-T3-08, E-T3-09, E-T4-11
```
