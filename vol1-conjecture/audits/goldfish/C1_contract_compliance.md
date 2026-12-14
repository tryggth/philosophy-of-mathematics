# Goldfish Pass C1: Style-Sheet & Editorial-Contract Compliance Audit

**Manuscript Audited:** *Conjecture: How Unsolved Problems Begin, Endure, and End* (`slice_full_manuscript.txt`, prose lines 1–5010 / `conjecture_collated.tex` lines 0083–5092; Prologue through Epilogue, 100% sequential read)  
**Governing Contracts:** Monograph Design 02 (*Editorial Style Sheet & Lexical Contract*) and Monograph Design 03 (*Master Case-Study Matrix & Source Map*)  
**Temporal Anchor:** December 2026 (2025–2026 mathematical and institutional events treated as contemporary history)  
**Audit Scope:** Six contract compliance dimensions — (1) Define-Before-Use (`\term{...}`), (2) Single-Home Case-Study Discipline, (3) No Textbook Detours, (4) Epistemic Tagging, (5) Banned Hyperbole & Physics/Biology/Physical-Universe Metaphors (Rules A–C), and (6) Approved Figurative Domains, Collective Nouns, & Load-Bearing Metaphors (`\metaphoranchor` / `\metaphorcallback`).

---

## Executive Summary & Compliance Scorecard

| Audit Dimension | Hard Contract Violations | Moderate / Borderline Findings | Clean / Verified Exceptions | Overall Compliance |
|---|---:|---:|---:|---|
| 1. Define-Before-Use (`\term{...}`) | **14** (premature analytical uses before `\term{...}` / late tags) | **15** clusters of unglossed specialist jargon | 39 properly defined `\term{...}` tags | **Needs Revision** |
| 2. Single-Home Case-Study Discipline (Design 03) | **5** major multi-sentence/multi-paragraph callback breaches | **3** mild 2-sentence callbacks + **6** unfulfilled callback entries + **7** major manuscript cases missing primary rows in Design 03 | 27 of 32 Design 03 rows properly homed | **Needs Revision** |
| 3. No Textbook Detours | **0** severe mini-textbooks | **4** brief dense technical passages | Forcing, étale cohomology, Katz's Euler system, Scholze–Stix Cor. 3.12 all compliant | **Strong** |
| 4. Epistemic Tagging | **0** hard blurs | **1** minor citation-attribution coupling (`DeDeoDuede2026`) | Outstanding discipline on IUTT/Joshi 2025, Sept 2026 Navier–Stokes, Buckmaster/Bubeck | **Exemplary** |
| 5. Banned Hyperbole (Rule A) & Physics/Biology/Universe Metaphors (Rules B & C) | **0** narrator Rule A hyperbole; **44** narrator Rule B/C instances (**25** Rule B + **19** Rule C, incl. verbatim `evolutionary`, `comet`, `natural law`, `swarms`, `crystallized`, `phase interference`, `engine`, `macroscopic`) | **18** fluid/weather/geological/trigger dead metaphors | 8 verified exemptions (`"mathocalypse"`, `"dopamine hit"`, `wild` knot, `entropy`, `equilibrium`, `vector`, set-theoretic `universe`, PDE names) | **Needs Lexical Scrub** |
| 6. Figurative Domains, Collective Nouns, & `\metaphorcallback` Map | **18** `\metaphorcallback` placements outside Design 02's chapter map; **3** premature Ch. 1 uses of `docket`; **1** early Prologue `\term{sheaf of conjectures}` | **21** unauthorized decorative metaphors (metallurgy, warfare, medical) | All 5 `\metaphoranchor` tags properly placed in Prologue; `post-proof-excavation` 100% map-compliant | **Needs Sync/Trim** |

---

## Dimension 1: Define-Before-Use (`\term{...}`) Audit

Monograph Design 02 (§4, line 83) requires that every technical mathematical, logical, or sociological term (explicitly naming `conditional theorem`, `axiomatic independence`, `surveyability`, `eponymy`, `formal kernel`, `de Bruijn criterion`, and `Strong Law of Small Numbers`) be defined in plain language at first appearance (`\term{...}`) before being used analytically.

### 1A. Hard Violations: Terms Used Analytically Before Their `\term{...}` Definition (14 Findings)

1. **`conditional theorem` — Used in Prologue before Ch. 3 definition** *(Design 02 named exemplar)*
   - **Premature analytical uses:**
     - `0206:` `"unproven pillars upon which mathematicians erect extensive towers of conditional theorems"`
     - `0226:` `"the stabilization or invalidation of conditional theorem networks (Chapter~7)"`
   - **Actual `\term{...}` definition:** `1384:` `"Define a \term{conditional theorem} as a proposition proved by strict logical deduction from the explicit hypothesis that a specified open conjecture~$C$ holds"`
   - **Remedy:** Add an inline plain-language appositive at line `0206` (e.g., `"conditional theorems---results proved strictly on the assumption that an open conjecture holds"`) or move `\term{conditional theorem}` to first appearance.

2. **`axiomatic independence` — Used in Prologue before Ch. 7 definition** *(Design 02 named exemplar)*
   - **Premature analytical use:** `0223:` `"or dissolve through axiomatic independence, categorical repair, and conceptual reframing"`
   - **Actual `\term{...}` definition:** `3508:` `"Define \term{axiomatic independence} as the metamathematical property that a proposition~$P$ can neither be proved nor refuted from a specified consistent system of axioms~$\mathsf{T}$"`
   - **Remedy:** Gloss plainly at `0223` (`"axiomatic independence---being provably neither true nor false from the standard axioms"`).

3. **`formal kernel` — Used in Prologue, Ch. 1, Ch. 5, and Ch. 7 before Ch. 8 definition** *(Design 02 named exemplar)*
   - **Premature analytical uses:**
     - `0230:` `"formal proof kernels and automated reasoning systems began emitting machine-checked proof certificates"`
     - `0323:` `"verified without gap by a small software kernel"`
     - `0553:` `"Inside a formal proof kernel, equivalent propositions are interchangeable"`
     - `2802:` `"whose small, auditable logical kernel checks every elementary inference step mechanically"`
     - `3913:` `"verified by the Lean~4 kernel"`
     - `3915:` `"What the formal kernel uncovered vindicated Aschbacher's probabilistic realism"`
   - **Actual `\term{...}` definition:** `4069:` `"checkable by a \term{formal kernel}: a tiny, standalone, auditable type-checking program"`
   - **Remedy:** Give a crisp one-clause gloss at first appearance (`0230`) or introduce `\term{formal kernel}` in the Prologue when introducing the 2022–2026 shift.

4. **`interactive theorem prover` — Used in Prologue and Ch. 7 before Ch. 8 definition**
   - **Premature analytical uses:**
     - `0319:` `"Between 2022 and 2026, interactive theorem provers paired with automated search systems"`
     - `4011:` `"Between 2022 and 2026, interactive theorem provers and automated search engines broke that coupling apart"`
   - **Actual `\term{...}` definition:** `4051:` `"Define an \term{interactive theorem prover} (ITP)---such as \textsc{Automath}, Mizar, HOL Light, Isabelle, Coq (now Rocq), or Lean---as a specialized programming environment"`
   - **Remedy:** Gloss briefly at `0319` (`"interactive theorem provers---software systems that check formal derivations step by step"`).

5. **`proof certificate` — Used in Prologue and Ch. 7 before Ch. 8 definition**
   - **Premature analytical uses:**
     - `0231:` `"emitting machine-checked proof certificates faster than human specialists could read"`
     - `0322:` `"it emits a formal proof certificate whose elementary deductive steps are verified"`
     - `3906:` `"crossed into the era of machine-checked proof certificates"`
   - **Actual `\term{...}` definition:** `4081:` `"the resulting digital artifact constitutes a \term{proof certificate}: a machine-checkable witness guaranteeing formal deductive validity"`
   - **Remedy:** Gloss plainly at `0231` (or move the partial gloss from `0322` up to `0231`).

6. **`docket` / `docket of conjectures` — Used analytically in Ch. 1 before Ch. 4 definition**
   - **Premature analytical uses:**
     - `0714:` `"already holds a finite docket of accepted conjectures"`
     - `0740:` `"\textsc{Graffiti}'s docket prompted more than sixty published research papers"`
     - `0757:` `"most entries in the project's expanded online docket remain unproven"`
   - **Actual `\term{...}` definition:** `1876:` `"A \term{docket of conjectures} denotes a numbered institutional register of pending open problems"`
   - **Remedy:** Replace `docket` in Ch. 1 (`0714`, `0740`, `0757`) with `list` or `register`, reserving `docket` strictly for Chapter 4 onward per Design 02 (line 64).

7. **`manifold` — Used three times in Ch. 2 §2 before its `\term{manifold}` definition in Ch. 2 §3**
   - **Premature analytical uses:**
     - `1019:` `"In the topology of continuous complex manifolds, Solomon Lefschetz had proved"`
     - `1032:` `"behaving like those of a continuous manifold"`
     - `1052:` `"of the corresponding continuous complex manifold"`
   - **Actual `\term{...}` definition:** `1144:` `"Define a \term{manifold} of dimension~$d$ as a topological space that locally resembles ordinary $d$-dimensional Euclidean space around every point."`
   - **Remedy:** Move the brief plain-language definition of `\term{manifold}` up to line `1019` (first occurrence) and trim the repeated definition at `1144`.

8. **`fractional relaxation` — Used analytically in Ch. 1 before Ch. 6 definition**
   - **Premature analytical use:** `0513:` `"proving a continuous fractional relaxation unconditionally can reinforce belief in a discrete conjecture for half a century"`
   - **Actual `\term{...}` definition:** `3317:` `"Define a \term{fractional relaxation} of a discrete combinatorial problem as the continuous optimization problem obtained by replacing integer choices..."`
   - **Remedy:** Gloss briefly at `0513` (`"a continuous fractional version allowing real-valued weights instead of whole colors"`).

9. **`social compact` — Late `\term{...}` tag in Ch. 4 after Prologue anchor and Ch. 2–3 callbacks**
   - **Earlier analytical uses:**
     - `0213:` `"governed by an institutional \emph{social compact}\metaphoranchor{social-compact}"`
     - `1328:` `"a prized badge of the discipline's \emph{social compact}\metaphorcallback{social-compact}"`
     - `1835:` `"compete for scarce communal labor under the \emph{social compact}\metaphorcallback{social-compact}"`
   - **Late `\term{...}` tag:** `2292:` `"governed not by formal logic alone, but by an institutional \term{social compact}\metaphorcallback{social-compact}---an unwritten mutual agreement"`
   - **Remedy:** Place `\term{social compact}` with its plain-language definition at the Prologue anchor (`0213`), or remove the premature Ch. 2–3 callbacks so Ch. 4 genuinely introduces it analytically.

10. **`post-proof excavation` — Late `\term{...}` tag in Ch. 8 after Prologue anchor and Ch. 7 callback**
    - **Earlier analytical uses:**
      - `0233:` `"inaugurating a practice of \emph{post-proof excavation}\metaphoranchor{post-proof-excavation}"`
      - `4014:` `"and \emph{post-proof excavation}\metaphorcallback{post-proof-excavation} left for afterward"`
    - **Late `\term{...}` tag:** `4382:` `"a subsequent research task of \term{post-proof excavation}\metaphorcallback{post-proof-excavation}"`
    - **Remedy:** Standardize `\term{...}` placement at first definition (Prologue `0233` already supplies a plain-language gloss: `"in which truth value is certified first and human understanding must be quarried afterward"`).

11. **`projective modules` — Used unglossed in Prologue and Ch. 3 before Ch. 4 explanation (and never `\term{...}`-tagged)**
    - **Premature unglossed uses:**
      - `0121:` `"when his neutral 1955 question on projective modules was promptly christened"`
      - `1667:` `"Eilenberg's algebraic swindle $P \oplus F \cong F$ for projective modules"`
    - **Plain-language gloss:** `2105–2107:` `"isolated ``projective modules'' over a ring~$A$---direct summands of free modules, characterized by a universal homomorphism-lifting property"`
    - **Remedy:** Briefly gloss `"projective modules"` in plain language at `0121` and `1667`.

12. **`Riemann zeta function`, `nontrivial zero`, and `critical line` — Used analytically in Ch. 1 before Ch. 2 introduction**
    - **Premature analytical uses:** `0540–0545:` `"every nontrivial zero of the Riemann zeta function $\zeta(s)$ has real part equal to $1/2$. Its contrapositive asserts that every complex number~$s$ outside the critical line (and distinct from the trivial negative even integers) satisfies $\zeta(s) \neq 0$."`
    - **Full explanation:** `0902–0924:` Ch. 2 introduces $\zeta(s)$, analytic continuation, trivial zeros, critical strip, and critical line.
    - **Remedy:** Trim Ch. 1's RH callback to one sentence (see Dimension 2) so technical terms (`critical line`, `nontrivial zero`) are introduced first in Ch. 2.

13. **`dependent type theory` — Used unglossed in Ch. 7 before Ch. 8 contextualization**
    - **Premature use:** `3917:` `"Translating decades of dispersed journal prose into strict dependent type theory"`
    - **Contextualization:** `4054:` `"written in a strict formal logic (most commonly dependent type theory or higher-order logic)"`
    - **Remedy:** Gloss plainly at `3917` (`"strict formal type theory"`).

14. **`categorical repair` / `categorical reframing` — Used in Prologue before Ch. 7 definition**
    - **Premature use:** `0223:` `"dissolve through axiomatic independence, categorical repair, and conceptual reframing"`
    - **Actual `\term{...}` definition:** `3646:` `"through \term{categorical reframing}: resolving a malformed or undecidable problem not by adjoining new set-theoretic axioms, but by embedding the objects of study into an enlarged ambient category"`
    - **Remedy:** Gloss briefly at `0223` (`"enlarging the ambient mathematical category"`).

*(Note on `sheaf of conjectures`: Tagged `\term{sheaf of conjectures}` at Prologue line `0180` and italicized at Ch. 4 line `1885`. Internally consistent, though Design 02 line 64 states that all four collective nouns are `"Introduced Analytically in Chapter 4"` — see Dimension 6.)*

### 1B. Specialist Terms Never Glossed in Plain Language for General Readers (15 Clusters)

Per Design 02 (§1 line 10 & §4 line 83), the target reader is a *"scientifically and mathematically literate general reader ... without requiring specialist prerequisites in algebraic geometry or analytic number theory."* The following specialist terms/notations appear without plain-language explanation:

- **Ch. 1 (`0550`, `0587`; also Ch. 5 `2418`, Ch. 6 `3202`, `3231`, `3233`):** Asymptotic notation `$O(x^{1/2+\varepsilon})$`, `$\limsup_{x \to \infty}$`, and `$\liminf_{x \to \infty}$` used repeatedly without a one-clause plain-language gloss.
- **Ch. 1 (`0584`, `0598`, `0601`, `0643`):** `"Borel--Cantelli lemma"` (`0584`), `"primitive root"` (`0598`), `"quadratic reciprocity"` (`0601`), `"exceptional zeros of Dirichlet $L$-functions"` (`0643`).
- **Ch. 1 (`0822`, `0830`):** `"meridional cusp parameter"` (`0822`), `"Bruhat interval graph"` (`0830`).
- **Ch. 2 (`0915`, `0935`, `0954`):** `"a single pole at $s = 1$"` (`0915`), `"contour integrals"` (`0935`), `"saddle-point asymptotic expansion"` (`0954`).
- **Ch. 2 (`1005`, `1033–1035`, `1045`, `1051`, `1060–1061`):** `"smooth projective variety"` (`1005`), `"Poincar\'e duality"` (`1033`), `"Zariski topology"` (`1035`), `"self-intersection Euler characteristic"` (`1045`), `"Betti number"` (`1051`), `"schemes"` (`1060`), and `"\emph{\'etale cohomology}"` (`1061`, italicized rather than `\term{...}` — keeping it brief avoids a textbook detour, but `schemes` and `Zariski topology` lack even a 3-word gloss).
- **Ch. 2 (`1085–1093`):** `"reductive algebraic group"` (`1085`), `"functorial"` (`1087`), `"reductive Lie groups"` (`1092`), `"$p$-adic representation theory"` (`1093`).
- **Ch. 2 (`1221–1224`, `1229–1231`):** `"genus-zero modular function"` (`1221`), `"vertex operator algebras"` and `"generalized Kac--Moody algebras"` (`1223–1224`), `"cardinal invariant classifications"` (`1230–1231`).
- **Ch. 3 (`1445`):** `"$\mathsf{P} \neq \mathsf{NP}$"` (`1445`) — `$\mathsf{P}$` is glossed via polynomial time at `1436–1440`, but `$\mathsf{NP}$` is never defined in plain language.
- **Ch. 3 (`1544–1558`):** `"homomorphisms on homology groups"` (`1544`), `"homotopy invariance"` (`1546`), `"Reidemeister torsion"` (`1557`), `"open-manifold compactifications"` (`1558`).
- **Ch. 3 (`1667–1690`):** `"Banach spaces"` (`1668`), **`$\operatorname{Spec}(\mathbb{Z})$`** (`1674` — opaque scheme-theoretic notation dropped without explanation!), `"universal complete local ring"` (`1687`), `"modular Hecke operators"` (`1690`).
- **Ch. 4 (`2109`, `2133`, `2167`, `2221–2223`):** `"sheaf cohomology"` (`2109`), `"principal ideal domain"` (`2133`), `"contractibility"` (`2167`), `"Jacobian varieties"` (`2221`), `"endomorphism symmetries ($\mathrm{GL}_{2}$-type)"` (`2223`).
- **Ch. 5 (`2424`, `2480`, `2566`, `2655–2683`):** `"Tauberian-style step"` (`2424`), `"cigar solitons"` (`2480`), `"dual Selmer group"` (`2566`), `"separatrices"` (`2656`), `"Stokes sectors"` (`2681`), `"resurgent functions, alien derivatives, and accelerosummation"` (`2682–2683`).
- **Ch. 6 (`3105`, `3225`, `3458–3463`):** `"lattice basis reduction"` (`3105`), `"Lenstra--Lenstra--Lov\'asz (LLL) polynomial-time lattice basis-reduction algorithm"` (`3225–3226`), `"cube-and-conquer SAT runs"` / `"formal resolution proofs"` (`3462–3463`).
- **Ch. 7 (`3654–3680`, `3797–3810`, `3934–3939`):** `"profinite (compact, Hausdorff, totally disconnected) spaces"` (`3653–3654`), `"extremally disconnected compact Hausdorff test spaces"` (`3670`), `"strongly compact cardinals"` (`3680`); Mori MMP jargon (`"blowing down"`, `"divisorial contractions"`, `"codimension-two"`, `"numerically non-negative canonical class"`, `"varieties of log general type"`, `3799–3806`); `"Mersenne prime"` (`3935`), `"maximal $2$-components"` (`3939`).
- **Ch. 9 (`4715–4716`):** `"propositional extensionality, quotient soundness, and classical choice"` (`4715–4716`).

---

## Dimension 2: Single-Home Case-Study Discipline (Design 03 Audit)

Monograph Design 02 (§4, line 92) mandates: *"Each major historical or 2026 case study has one designated primary chapter (tracked in Monograph Design 03). Other chapters may reference it briefly in one sentence for continuity, but must not re-narrate its backstory."*

### 2A. Hard Single-Home / Callback-Length Violations (5 Major Breaches)

1. **Euler's Polyhedra (Lakatos) — Primary Home: Ch. 7 | SEVERE BREACH in Prologue (`0255–0288`, 3 full paragraphs / 34 lines)**
   - **Design 03 assignment (line 497–501):** Primary Chapter = **Ch. 7**; Brief Callbacks = `Prologue, Ch. 2`.
   - **Violation:** Prologue lines `0255–0288` narrate Descartes's angle formulas, Euler's 1750 $V - E + F = 2$ conjecture, Lakatos's fictional blackboard stretching of a hollow polyhedron with one face removed, the decomposition into three contestable sub-conjectures, and the nested hollow cube global counterexample ($V - E + F = 4$). Chapter 7 (`3703–3721`) then re-cites the exact same hollow cube and blackboard-stretching proof.
   - **Remedy:** Condense the Prologue passage (`0255–0288`) to a 1–2 sentence conceptual preview of Lakatos's dialectic (moving the Descartes/blackboard/hollow-cube narrative solely to Ch. 7), OR formally reassign Euler's Polyhedra's primary home to the Prologue in Design 03 and trim Ch. 7's repetition.

2. **Classification of Finite Simple Groups (CFSG) — Primary Home: Ch. 7 | SEVERE BREACH in Ch. 2 (`1173–1207`, 4 full paragraphs / 35 lines)**
   - **Design 03 assignment (line 521–529):** Primary Chapter = **Ch. 7**; Brief Callbacks = `Ch. 2 (census without bridge), Ch. 8 (large formal certificates)`.
   - **Violation:** Chapter 2 (`1173–1207`) narrates the entire pre-1983 history of CFSG in four full paragraphs: the Jordan–Hölder theorem, `\term{simple groups}`, cyclic/alternating/16 Lie-type families, Émile Mathieu's 5 sporadic groups (1861, 1873), the 92-year gap, Zvonimir Janko's $J_1$ (1965, order $175{,}560$), 21 further sporadic groups, Fischer & Griess (1973/1980) and the $196{,}884$-dimensional Monster $M$ of order $8 \times 10^{53}$, Daniel Gorenstein's 1972 16-step program, Brauer (1954), and Feit–Thompson (1963, 255 pages). This vastly exceeds a one-sentence callback and splits CFSG's narrative across Ch. 2 and Ch. 7.
   - **Remedy:** Compress Ch. 2's CFSG setup to a concise 1–2 sentence bridge into Monstrous Moonshine (keeping only the Monster's $196{,}883$ dimension needed for McKay's observation) and consolidate the Mathieu–Janko–Gorenstein–Feit–Thompson census backstory in Ch. 7 — OR amend Design 03 to split CFSG explicitly into Genesis (Ch. 2) vs. Aftermath/Axiom 2026 (Ch. 7).

3. **Riemann Hypothesis (1859) — Primary Home: Ch. 2 | BREACH in Ch. 1 (`0539–0553`, 5 sentences / 15 lines)**
   - **Design 03 assignment (line 115–123):** Primary Chapter = **Ch. 2**; Brief Callbacks = `Ch. 1 (Hempel test), Ch. 3, Ch. 8`.
   - **Violation:** Chapter 1 (`0539–0553`) spends five full sentences stating the Riemann Hypothesis, stating its contrapositive, evaluating $\zeta(3+7i)$, citing billions of verified zeros on $\operatorname{Re}(s) = 1/2$, and introducing Helge von Koch's 1901 equivalent prime-counting error bound $|\operatorname{Li}(x) - \pi(x)| = O(x^{1/2+\varepsilon})$ — exceeding the one-sentence callback limit and introducing RH technical vocabulary ahead of Ch. 2.
   - **Remedy:** Compress `0539–0553` to a single crisp sentence illustrating Hempel asymmetry via RH vs. its contrapositive (deferring von Koch's equivalence and $\zeta(s)$ details to Ch. 2).

4. **Fermat's Last Theorem (Kummer's Ideal Numbers) — Listed as Brief Callback in Ch. 3 | BREACH / MATRIX MISMATCH in Ch. 3 (`1594–1636`, 5 paragraphs / 43 lines)**
   - **Design 03 assignment (line 179–183):** `Fermat's Last Theorem (Margin Note) & Goldbach's Letter` -> Primary Chapter = **Ch. 2**; Brief Callbacks = `Ch. 3 (Kummer), Ch. 5 (Wiles)`.
   - **Violation:** While Wiles–Taylor (1993–94) was given its own separate Primary Chapter = Ch. 5 row in Design 03, Kummer's ideal numbers / Lamé's 1847 failed proof was NOT given a Primary Chapter = Ch. 3 row and is listed only as a Brief Callback under Ch. 2's FLT — yet Ch. 3 devotes five full paragraphs (`1594–1636`) to Lamé, Liouville, Kummer's $p=23$ failure, cyclotomic factorization, ideal class groups, and Dedekind's 1871 ideals.
   - **Remedy:** Add `"Kummer's Ideal Numbers & Lamé's 1847 Failed FLT Proof"` as a dedicated Primary Chapter = **Ch. 3** row in Design 03 (matching how Wiles–Taylor is separated from FLT's margin-note genesis).

5. **Whitehead's Problem in `Ab` vs. `CondAb` — Primary Home: Ch. 7 | BREACH in Epilogue (`4990–5003`, 4 full sentences / 14 lines)**
   - **Design 03 assignment (line 471–484):** Primary Chapter = **Ch. 7**; Brief Callbacks = `Epilogue (conceptual framing)`.
   - **Violation:** Epilogue lines `4990–5003` re-narrate Whitehead's 1950 question, Shelah's 1974 $\mathsf{ZFC}$ independence proof, Clausen & Scholze's condensed abelian groups, and Bergfalk–Lambie-Hanson–Šaroch's resolution across four full sentences — exceeding the one-sentence callback limit.
   - **Remedy:** Condense `4990–5003` to a single synthesis sentence referencing Chapter 7.

### 2B. Mild Callback Exceedances (3) & Unfulfilled Design 03 Callback Promises (6)

- **Mild 2-sentence callbacks (slightly over the strict 1-sentence cap):**
  1. **Poincaré Conjecture in Ch. 2 (`1149–1157`):** Two sentences narrating Poincaré's 1904 homology counterexample and 3-sphere question inside Thurston's Geometrization section (Primary Home for Poincaré = Ch. 5).
  2. **Riemann's Explicit Formula in Ch. 6 (`3143–3152`):** Two sentences summarizing Riemann's 1859 explicit formula and zeta-zero oscillatory terms during the Skewes section.
  3. **Pólya & Mazur (Hempel) in Epilogue (`4938–4943`):** Two sentences revisiting logical equivalence vs. heuristic plausibility on RH / von Koch.
- **Callbacks listed in Design 03 that do not actually appear in the manuscript (6):**
  1. *Cramér / Maier / Granville*: Design 03 lists `Ch. 6 (small-number limits)`, but Ch. 6 cites Hensley–Richards (`3171`), not Cramér/Maier/Granville.
  2. *Automated Conjecturing*: Design 03 lists `Ch. 8`, absent from Ch. 8.
  3. *Riemann Hypothesis*: Design 03 lists `Ch. 8`, absent from Ch. 8.
  4. *GRH & Ribet*: Design 03 lists `Ch. 7 (conditional towers), Ch. 8`, neither chapter mentions GRH or Ribet (Ch. 7 cites full Modularity at `3991`).
  5. *Erdős–Selberg Dispute*: Design 03 lists `Ch. 4 (Mertonian priority)`, absent from Ch. 4.
  6. *Euler's Polyhedra (Lakatos)*: Design 03 lists `Ch. 2 (censuses)`, absent from Ch. 2.

### 2C. Major Manuscript Case Studies Missing Primary Rows in Design 03 (7 Entries)

The manuscript contains seven substantial multi-paragraph (or standalone full-paragraph) case studies that lack dedicated Primary Chapter rows in Monograph Design 03:

1. **Kummer's Ideal Numbers & Lamé's 1847 Failed Proof** — Ch. 3 (`1594–1636`, 5 paragraphs; currently misclassified as a Brief Callback under Ch. 2 FLT).
2. **Barry Mazur's Swindle (1959) & Universal Galois Deformation Rings (1989)** — Ch. 3 (`1638–1697`, 5 paragraphs; completely absent from Design 03).
3. **Gowers's Two Cultures (2000), Erdős's Probabilistic Ramsey Bound (1947), Campos–Griffiths–Morris–Sahasrabudhe (2023), & Calegari (2012)** — Ch. 3 (`1714–1786`, 6 paragraphs; only a parenthetical callback label under Ch. 2 Langlands).
4. **Pólya's Liouville-Function Conjecture (1919 / Haselgrove 1958 / Tanaka 1980)** — Ch. 6 (`3179–3190`, full paragraph) and **Leo Moser's Circle Division Puzzle** — Ch. 6 (`3008–3031`, full paragraph).
5. **Scholze's Liquid Tensor Experiment (2020–2022)** — Ch. 8 (`4103–4115`, omitted from Design 03's Ch. 8 row `Lean 4 / Mathlib, PFR (2023), & AlphaProof IMO (2024)`).
6. **OpenAI Sept 8, 2026 Smooth-Source Navier–Stokes Singularity Run vs. Alpöge–Buckmaster (Aug 2026), DeDeo–Duede Correspondence Problem / *Navier–Stokes Lost in Translation* (Oct 2026), & Erdős Problem 1196 Excavation (2026)** — Ch. 8 (`4201–4230`, `4290–4324`, `4402–4415`; only implicitly folded under the generic row `2026 Automated Proof Certificates, Sarnak's AlphaZero Test, & Post-Proof Excavation`).
7. **OpenAI May 2026 Erdős Planar Unit-Distance Counterexample** (`4504–4515`) & **Abouzaid's *First Proof* Benchmark (2026)** (`4684–4688`) — Ch. 9.

*(Minor date discrepancies: Design 03 line 431 dates Borsuk's Conjecture as `1932–93`, whereas Ch. 6 line `3378` dates it `1933`. Also Ch. 4 line `2201` dates Breuil–Conrad–Diamond–Taylor's full Modularity proof as `1999`, whereas Ch. 7 lines `3955` and `3991` date it `2001` — preprint vs. journal publication year.)*

---

## Dimension 3: No Textbook Detours Audit

Monograph Design 02 (§4, line 86) forbids mini-textbooks explaining the technical machinery of elliptic curves, étale cohomology, or forcing, permitting specific technical detail only when it is itself the historical locus of an event (explicitly licensing Katz's Euler-system gap in Wiles 1993 and Scholze–Stix on Corollary 3.12).

**Assessment:** Overall compliance is **strong**. The manuscript cleanly avoids textbook detours on étale cohomology (`1058–1063`), Cohen's forcing (`3583–3592`), Ricci flow (`2476–2489`), and Navier–Stokes PDEs (`4201–4215`). The specific technical details in Wiles–Katz (`2564–2585`), Dehn's *Umschaltung* / Papakyriakopoulos's tower (`2629–2650`), Dulac's flat oscillatory term $e^{-1/x}\sin(e^{1/x})$ (`2668–2678`), Scholze–Stix on Corollary 3.12 (`2909–2922`), and Axiom Math's $\mathrm{PSL}_2(49)$ UGT repair (`3927–3941`) are all genuinely the historical locus of the episode.

Four brief passages edge close to mini-textbook exposition and warrant light trimming or plain-language decompression:

1. **Ch. 1 (`0417–0430`) — Elliptic-Curve Discriminant & Group Law:** States $y^2 = x^3 + Ax + B$, the non-singularity discriminant condition $4A^3 + 27B^2 \neq 0$, the point at infinity, the chord-and-tangent commutative group law, and Mordell's 1922 theorem. While BSD's EDSAC-2 prime product $\prod (N_p/p)$ is the historical locus, the explicit discriminant inequality $4A^3 + 27B^2 \neq 0$ and chord-and-tangent addition rule approach the exact elliptic-curve mini-textbook warned against in Design 02 line 86.
2. **Ch. 3 (`1684–1692`) — Mazur's Universal Deformation Ring:** Dense five-line burst (`"starting from a residual mod-$p$ symmetry $\bar{\rho}$, his universal complete local ring~$R$ parametrized simultaneously all compatible $p$-adic Galois liftings of $\bar{\rho}$, allowing them to be compared directly as whole rings against completed algebras~$\mathbb{T}$ of modular Hecke operators ($R \cong \mathbb{T}$)"`). Structural in intent, but reads like an algebraic number theory lecture note without plain-language scaffolding.
3. **Ch. 6 (`3335–3352`) — Shitov's Exponential Graph Construction:** Details $E_c(\Gamma)$, vertex set $\phi \colon V(\Gamma) \to \{1,\dots,c\}$, evaluation map $(x,\phi) \mapsto \phi(x)$, strong blowup $\Gamma = G \boxtimes K_q$, and $c = \lceil 3.1q \rceil$. Concise (18 lines) and tied to Shitov's 5-page refutation, yet more symbolically detailed than necessary to explain why Zhu's fractional theorem masked discrete pigeonhole collisions.
4. **Ch. 7 (`3797–3810`) — Mori's Minimal Model Program (MMP):** Packs `"blowing down"`, `"exceptional curves (copies of $\mathbb{P}^1$ with self-intersection $-1$)"`, `"terminal singularities"`, `"divisorial contractions"`, `"codimension-two surgical modifications called flips"`, `"numerically non-negative canonical class"`, and `"varieties of log general type"` into one dense paragraph. Reducing the jargon to the structural idea (excising degeneracies via controlled surgeries) would better serve Design 02's general reader.

---

## Dimension 4: Epistemic Tagging Audit

Monograph Design 02 (§4, line 89) requires a clear distinction among (a) formally verified mathematical facts, (b) documented historical consensus, and (c) active or contested 2026 debates.

**Assessment:** **Exemplary.** Across all ten chapters, the manuscript maintains sharp epistemic boundaries:
- **Verified Theorems vs. Heuristics:** Consistently distinguishes proved theorems (e.g., Maier 1985, Hensley–Richards 1974, Odlyzko–te Riele 1985, Lev–Matolcsi 2022, Bergfalk–Lambie-Hanson–Šaroch 2026) from probabilistic heuristics (Cramér, Granville, Mertens iterated-logarithm model at `3241–3243`).
- **Mochizuki / IUTT Deadlock (`2936–2950`):** Explicitly separates Kyoto school's internal citation practice, Kirti Joshi's 2025 sympathetic yet critical reconstruction, and international specialist consensus (*zbMATH*, Granville 2023, Scholze–Stix).
- **2026 AI & Institutional Controversies (`4197–4230`, `4522–4527`, `4557–4565`):** Explicitly separates corporate headlines from mathematical fact (inhomogeneous smooth-source vs. homogeneous Clay Navier–Stokes specification, unread status of the 166-page / 616,000-line artifact), tags Minzer's Sept 11 warnings as `"Rumors were circulating"` (`4522`), and explicitly notes OpenAI researcher Sébastien Bubeck's public dispute of Tristan Buckmaster's Sept 7 account (`4563–4565`).

**One minor epistemic/citation hygiene note:**
- **Ch. 8 (`4319–4323`):** `"as an October 2026 technical audit (\emph{Navier--Stokes Lost in Translation}) demonstrated, an AI-generated Lean certificate can type-check cleanly via an opportunistic algebraic detour while the accompanying natural-language manuscript contains mistranslated lemmas and false explanatory claims~\cite{DeDeoDuede2026}."` — Attributing an October 2026 technical audit solely to `\cite{DeDeoDuede2026}` (described at `4291` as `"early 2026"`) blurs the bibliography source of the October audit with DeDeo and Duede's conceptual framework. Adding a direct citation for *Navier–Stokes Lost in Translation* would tighten epistemic provenance.

---

## Dimension 5: Banned Hyperbole (Rule A) & Physics/Biology/Physical-Universe Metaphors (Rules B & C)

### 5A. Rule A (Zero Hyperbole) Audit

- **Narrator-voice violations:** **0.** None of Design 02's banned superlatives or sensational verbs (`mind-blowing`, `breathtaking`, `game-changer`, `seismic`, `revolutionary`, `earth-shattering`, `shatters`, `explodes`, `detonates`, `insane`, `staggering`, `jaw-dropping`, `paradigm-shattering`, `catastrophic`, `tidal wave`, `tsunami`, `race against time`) appear in narrator prose.
- **Verified Rule A Exemptions / Technical False Positives (2 inspected cases):**
  1. `1705:` `"or wild topological knotting without a collar"` — **Technical mathematical term** in geometric topology (*wild* vs. *tame* embedding, referencing Alexander's horned sphere), not journalistic hyperbole. Recommend quoting (`"wild" (non-tame) topological knotting`) so automated lexical checks do not false-positive on `wild`.
  2. `4575–4576:` `"Dubbed in press accounts the ``mathocalypse,'' the October~6 bulk release provoked immediate critical pushback"` — **Compliant with Rule A Exception** (inside quotation marks with explicit press attribution; note `apocalypse` root).
- **Minor tone note (non-banned):** `3192:` `"Far more dramatic---both in structural stakes and in numerical remoteness"` — slightly journalistic; `"Far more consequential"` better matches Design 02's preferred replacements.

### 5B. Rule B (Zero References to the Physical Universe, Physical Sciences, or Biology) — Hard Violations (25 Narrator Instances)

1. **`evolutionary` (VERBATIM Rule B banned word — 1 instance)**
   - `4968–4969:` `"with evolutionary program searchers discovering extremal constructions"` -> Replace with `"iterative program searchers"` or `"mutation-based program searchers"`.

2. **Astronomy analogies & metaphors (2 instances)**
   - `2268–2269:` `"Standard histories treat ``posing a conjecture'' as a single event on a timeline, analogous to sighting a comet."` *(Direct astronomy analogy explicitly barred by Rule B!)* -> Replace with `"analogous to signing a single deed"` or `"analogous to filing a patent."`
   - `4538:` `"two graduate students' multi-year thesis milestone might be eclipsed overnight by an unreviewed corporate repository drop"` -> Replace `"eclipsed"` with `"preempted"` or `"superseded"`.

3. **Comparisons to physical / empirical scientific laws (2 instances)**
   - `2375–2376:` `"the \emph{social compact}\metaphorcallback{social-compact} described in Chapter~4 operates quietly enough to pass for a natural law."` *(Direct comparison to natural/physical law barred by Rule B!)* -> Replace `"pass for a natural law"` with `"pass for an unwritten statute"` or `"go unexamined"`.
   - `3137–3139:` `"the conjecture that $\pi(x) < \operatorname{Li}(x)$ for all $x \ge 2$ possesses stronger tabular backing than almost any law in the empirical sciences."` *(Directly compares a conjecture to laws in the empirical/physical sciences!)* -> Replace with `"possesses stronger finite tabular backing than any manual ledger could ever inspect"`.

4. **Biology / Natural History / Zoology / Entomology metaphors (10 instances)**
   - `1118:` `"and that no further specimens exist anywhere in the axiomatic universe."` *(Double Rule B breach: biological `specimens` + physical-universe `axiomatic universe`!)* -> Replace with `"no further objects exist inside the axiomatic system"`.
   - `1192:` `"opened a decade-long specimen hunt yielding twenty-one additional sporadic groups"` -> Replace `"specimen hunt"` with `"classification search"` or `"archival search"`.
   - `3910:` `"directing swarms of dozens of AI formalization agents"` -> Replace `"swarms"` with `"coordinated cohorts"` or `"batches"`.
   - `4004:` `"steering swarms of automated agents"` -> Replace `"swarms"` with `"cohorts"`.
   - `4110:` `"steered agent swarms across a well-mapped literature"` -> Replace `"agent swarms"` with `"parallel agent cohorts"`.
   - `4710:` `"generated by humans, AI swarms, or both"` -> Replace `"AI swarms"` with `"parallel AI agents"`.
   - `4377:` `"introduces a genuinely new downstream phase into the natural history of conjectures."` -> Replace `"natural history"` with `"historical lifecycle"` or `"institutional history"`.
   - `4656:` `"the birth of \emph{Genre~V} in the natural history of conjecture collections"` -> Replace `"natural history"` with `"institutional history"`.
   - `2610:` `"sometimes leaving permanent terminological fossils behind."` *(Paleontology/biology metaphor)* -> Replace `"terminological fossils"` with `"archival relics"` or `"terminological artifacts"`.
   - `4618:` `"where every answered question immediately spawned three deeper ones"` -> Replace `"spawned"` with `"prompted"` or `"generated"`.

5. **Anatomy / Botany / Reproduction / Organism metaphors (10 instances)**
   - `3409:` `"No conjecture in modern mathematics displays the anatomy of a dimensional horizon"` -> Replace `"anatomy"` with `"structure"` or `"architecture"`.
   - `4383:` `"labor of dissecting a verified proof certificate"` -> Replace `"dissecting"` with `"auditing"`, `"unbundling"`, or `"analyzing"`.
   - `4829:` `"who dissects an opaque derivation"` -> Replace `"dissects"` with `"unbundles"` or `"analyzes"`.
   - `4986:` `"whether those definitions carve mathematical structure at its joints"` *(Anatomical idiom)* -> Replace with `"frame mathematical structure at its true joints"`.
   - `1749:` `"Its endurance rested on planting the probabilistic method in combinatorics"` -> Replace `"planting"` with `"establishing"`.
   - `1825:` `"only when partially grafted onto shared theoretical scaffolding"` -> Replace `"grafted onto"` with `"anchored to"` or `"joined to"`.
   - `1930:` `"quietly planting the seed of elliptic-curve modularity"` -> Replace `"planting the seed of"` with `"drafting the earliest premise of"`.
   - `4495:` `"whose proofs require months of conceptual gestation"` -> Replace `"conceptual gestation"` with `"conceptual development"` or `"prolonged drafting"`.
   - `2813:` `"Referee exhaustion had given birth to formal verification"` -> Replace `"given birth to"` with `"prompted the rise of"`.
   - `4831:` `"into the living body of human mathematical thought"` (cf. `5048:` `"living mathematics"`) -> Replace `"living body"` with `"working archive"` or `"shared repertoire"`.

*(Also note `1873:` `"recalling both classical terms of venery"` — hunting/zoology reference used to explain the collective noun `hazard`; consider reframing via documentary/legal usage to stay strictly inside Design 02's approved domains.)*

### 5C. Rule C (Zero Physics Metaphors — Mechanics, Electromagnetism, Thermodynamics, Wave Phenomena, Optics) — Hard Violations (19 Narrator Instances)

*(Note: None of the explicit high-profile Rule C clichés — `gravity`, `orbit`, `momentum`, `inertia`, `friction`, `force` as causal metaphor, `energy`, `trajectory`, `velocity`, `acceleration`, `shockwave`, `explosion`, `ripple`, `resonance`, `phase transition`, `critical mass`, `tipping point`, `collapse under its own weight`, `quantum leap`, `black hole`, `dark matter`, `tectonic shift`, `magnetic pull`, `catalyst`, `chain reaction` — appear in narrator prose. However, 19 physics/wave/optics/mechanics/thermodynamics metaphors remain and violate Rule C's general ban:)*

1. **Wave interference & optics metaphors (5 instances)**
   - `0553:` `"through an entirely different empirical lens."` *(Optics)* -> Replace `"empirical lens"` with `"empirical register"` or `"empirical test"`.
   - `3154:` `"requires hundreds of independent phases $\gamma_{k}\ln x$ to align constructively at once"` *(Wave interference)* -> Replace `"align constructively"` with `"add together with the same sign"`.
   - `3165:` `"locate a constructive phase alignment near $x \approx 1.39822 \times 10^{316}$"` *(Wave interference)* -> Replace with `"locate a simultaneous sign alignment"`.
   - `3245–3246:` `"attribute Skewes's and Mertens's mirages to the delicate phase interference of infinitely many zeta zeros"` *(Wave interference + optics `mirages`)* -> Replace `"phase interference"` with `"oscillatory cancellation and alignment"` (and `"mirages"` with `"scale illusions"`).
   - `3737:` `"pure complex exponential waves $e_{\lambda}(x) = e^{2\pi i \langle \lambda, x \rangle}$"` *(Wave phrasing)* -> Replace `"exponential waves"` with `"complex exponential functions"`.

2. **Thermodynamics / phase-change / scale-physics vocabulary (6 instances)**
   - `0393:` `"did not obscure the macroscopic regularity emerging from his columns"` -> Replace `"macroscopic"` with `"large-scale"` or `"global"`.
   - `0654:` `"guided by the macroscopic intuition that prime density $1/\ln x$ decreases steadily"` -> Replace `"macroscopic"` with `"global"` or `"average-density"`.
   - `0669:` `"empirical data and macroscopic averages propose rough regularities"` -> Replace `"macroscopic"` with `"global"`.
   - `1113:` `"A survey crystallizes into an entry in the \emph{unproven ledger}"` *(Condensed-matter/chemistry phase change)* -> Replace `"crystallizes"` with `"consolidates"` or `"formalizes"`.
   - `1719:` `"crystallized in two symmetric maxims"` -> Replace `"crystallized"` with `"stated"` or `"summarized"`.
   - `4387:` `"Grant Sanderson crystallized this inversion in an essay"` -> Replace `"crystallized"` with `"articulated"` or `"sharpened"`.

3. **Electromagnetism / polarity / mechanics metaphors (8 instances)**
   - `0243:` `"\section*{Definitions in Motion}"` *(Mechanics idiom)* -> Consider `"Definitions Under Revision"` or `"Provisional Definitions"`.
   - `1156:` `"repelling generation after generation of direct topological proof attempts"` *(Electromagnetic/mechanical repulsion)* -> Replace `"repelling"` with `"resisting"` or `"defeating"`.
   - `1730:` `"yet subfields tilt sharply toward one pole or the other."` *(Mechanics `tilt` + electromagnetism `pole`)* -> Replace with `"lean markedly toward one priority or the other"`.
   - `1694:` `"supplied the exact algebraic engine through which Wiles and Richard Taylor proved semistable Modularity"` *(Mechanics `engine`)* -> Replace `"engine"` with `"apparatus"` or `"machinery"`.
   - `2452:` `"his symmetry formula was the indispensable conceptual engine of the proof"` -> Replace `"engine"` with `"foundation"` or `"cornerstone"`.
   - `2585:` `"becoming the standard engine for modularity lifting across the Langlands Program"` -> Replace `"engine"` with `"instrument"` or `"framework"`.
   - `3950:` `"become a permanent, general-purpose engine generating new theorems"` -> Replace `"engine"` with `"workshop"` or `"instrument"`.
   - `4969:` `"numerical engines proposing continued-fraction identities"` -> Replace `"numerical engines"` with `"numerical search programs"`.

### 5D. Fluid, Weather, Geological, & Mechanical-Trigger Dead Metaphors (18 Moderate / Borderline Rule B–C Instances)

- **Fluid / water idioms (5):** `0441` (`"confidence flows backward across an implication"`), `2322` (`"drowning in speculative noise"`), `3851` (`"had run dry"`), `4459` (`"flood volunteer-run conjecture websites"`), `4590` (`"submission surge"`).
- **Weather / geology idioms (8):** `0167` (`"no hidden chasm"`), `0578` (`"an enormous chasm"`), `2180` (`"erupted into print"`), `2211` (`"glimpsed the right mountain range"`), `2889` (`"bridge that communicative chasm"`), `4443` (`"erodes the shared conceptual fabric"`), `4545` (`"altered climate of late 2026"`), `4752` (`"erosion of scholarly attribution"`).
- **Mechanical trigger dead metaphor (5):** `1209`, `1448`, `1492`, `3728`, `3983` (`"triggered"` / `"triggers"` -> prefer `"prompted"` or `"initiated"`).

### 5E. Verified Technical-Term & Scope-Discipline Exceptions (Non-Violations)

The following occurrences were audited and verified as **compliant** literal mathematics, factual historical context, or attributed quotations:
- **`entropy` (literal information-theoretic/combinatorial math terms):** `1822` (`"entropy-decrement"` — Tao's 2019 proof technique), `4135` (`"Shannon information entropy"`).
- **`equilibrium` (literal planar ODE terminology):** `2656` (`"equilibrium points connected by separatrices"`). *Note:* Because Design 02 line 44 specifies `"equilibrium (outside game theory)"`, replacing `"equilibrium points"` with `"singular points"` or `"stationary points"` is an easy precautionary edit for strict automated compliance.
- **`vector` (literal linear algebra / geometry):** `1022`, `1132`, `2114`, `3394`, `3413`, `4124`, `4203`. All literal and explicitly exempted by Design 02.
- **`universe` (technical set-theoretic terminology in Ch. 7):** `3586` (`"enlarged universe"`), `3599` (`"set-theoretic universes"`), `3636` (`"constructible universe $V = L$"`), `3672` (`"extensions of the universe"`). Distinct from Ch. 2 line `1118` (`"specimens exist anywhere in the axiomatic universe"`), which IS a Rule B breach.
- **`evolution equation` / `incompressible Euler equations` (Ch. 8 `4204`, `4213`):** Standard mathematical PDE names; zero physical-fluid digression (honors Rule B Scope Discipline).
- **Direct quote with biology term:** `4610` (`"an \texttt{OPEN->SOLVED} dopamine hit"` — attributed directly to Thomas Bloom, Oct 6, 2026).
- **Factual historical/biographical mentions of physics/astronomy (non-analogical):** `0368` (`"astronomer Johann Franz Encke"`), `2510` (`"international string-theory conference in Beijing"`), `2755` (Kepler's historical pamphlet title on snowflakes), `4781` (`"unshared physics announcements"` in AGMAI's Oct 2026 response).

---

## Dimension 6: Approved Figurative Domains, Collective Nouns, & Load-Bearing Metaphors

### 6A. Load-Bearing Metaphor (`\metaphoranchor` & `\metaphorcallback`) Chapter-Map Audit

Design 02 (§3, lines 70–76) assigns each of the five load-bearing metaphors an exact Prologue `\metaphoranchor{...}` and an authorized chapter schedule for `\metaphorcallback{...}`:

| Metaphor Key | Prologue Anchor | Design 02 Authorized Chapters | Actual Manuscript `\metaphorcallback` Locations (`tex` lines) | Unauthorized Chapter-Map Callbacks |
|---|---|---|---|---|
| `unproven-ledger` | `0112` (OK) | Prologue; Chs. 1, 2, 4, 6, 9; Epilogue | Ch. 1 (`0358`, `0531`, `0847`); Ch. 2 (`0885`, `1114`); **Ch. 3 (`1371`)**; Ch. 4 (`1865`, `2322`); **Ch. 5 (`2379`, `2593`, `2953`)**; Ch. 6 (`2983`); **Ch. 7 (`3504`)**; **Ch. 8 (`4357`)**; Ch. 9 (`4670`, `4823`); Epilogue (`4957`, `5077`) | **6** (`Ch. 3`, `Ch. 5` ×3, `Ch. 7`, `Ch. 8`) |
| `architectural-blueprint` | `0201` (OK) | Prologue; Chs. 2, 3; Epilogue | Ch. 2 (`0994`); Ch. 3 (`1480`); **Ch. 7 (`3947`)**; **Ch. 8 (`4152`, `4341`)**; Epilogue (`4962`) | **3** (`Ch. 7`, `Ch. 8` ×2) |
| `load-bearing-scaffolding` | `0205` (OK) | Prologue; Chs. 3, 7 | Ch. 3 (`1391`); **Ch. 5 (`2620`, `2855`)**; **Ch. 6 (`3211`)**; Ch. 7 (`3985`); **Ch. 9 (`4525`)**; **Epilogue (`4959`)** | **5** (`Ch. 5` ×2, `Ch. 6`, `Ch. 9`, `Epilogue`) |
| `social-compact` | `0213` (OK) | Prologue; Chs. 4, 5, 9 | **Ch. 2 (`1328`)**; **Ch. 3 (`1835`)**; Ch. 4 (`2292`); Ch. 5 (`2375`, `2949`); **Ch. 8 (`4444`)**; Ch. 9 (`4585`); **Epilogue (`5044`)** | **4** (`Ch. 2`, `Ch. 3`, `Ch. 8`, `Epilogue`) |
| `post-proof-excavation` | `0233` (OK) | Prologue; Chs. 7, 8, 9; Epilogue | Ch. 7 (`4014`); Ch. 8 (`4382`); Ch. 9 (`4806`); Epilogue (`5006`) | **0 (100% Compliant)** |

**Total Chapter-Map Discrepancies:** **18** `\metaphorcallback` calls occur in chapters omitted from Design 02's map.  
**Remedy:** Because many of these cross-chapter callbacks (e.g., `load-bearing-scaffolding` on Dehn's Lemma and *abc* in Ch. 5, `social-compact` in Epilogue) genuinely reinforce thematic unity, the cleanest resolution is either (a) stripping the `\metaphorcallback{...}` macro from off-schedule chapters while leaving plain prose, or (b) updating Design 02 lines 72–75 to match the manuscript's actual callback distribution — while definitely removing the premature Ch. 2 (`1328`) and Ch. 3 (`1835`) `social-compact` callbacks that precede Ch. 4's formal definition.

### 6B. Collective Nouns (`hazard`, `docket`, `prospectus`, `sheaf`) Audit

Design 02 (§3, lines 64–68) stipulates that the four collective nouns are `"Introduced Analytically in Chapter 4"`:
- **`hazard of conjectures`:** Properly defined at Ch. 4 `1871` (`\term{hazard of conjectures}`), echoed at Epilogue `4923`. **Compliant.**
- **`docket of conjectures`:** Defined at Ch. 4 `1876` (`\term{docket of conjectures}`), **VIOLATION** at Ch. 1 `0714`, `0740`, `0757` (used analytically three times prior to Ch. 4).
- **`prospectus of conjectures`:** Properly defined at Ch. 4 `1881` (`\term{prospectus of conjectures}`). **Compliant.**
- **`sheaf of conjectures`:** Defined and `\term{...}`-tagged early in Prologue `0180` (`\term{sheaf of conjectures}`), then explicitly cross-referenced in Ch. 4 `1885` (`"A \emph{sheaf of conjectures}---the overarching figure introduced in the Prologue"`), and echoed at Epilogue `5050`, `5078–5079`. Minor contract discrepancy against Design 02's `"Introduced Analytically in Chapter 4"` header; update Design 02 to note its Prologue introduction.

### 6C. Unauthorized Decorative Metaphors Outside the Three Approved Figurative Domains (21 Instances)

Design 02 (§3, lines 59–62) restricts figurative comparison strictly to **Architectural & Structural**, **Institutional & Legal**, and **Documentary & Archival** domains. Beyond the Rule B/C physics and biology metaphors listed in Dimension 5, the manuscript uses three recurring non-approved figurative clusters:

- **Metallurgy / Blacksmithing (9 instances):** `"forged"` (`0316`, `1080`, `1693`, `1829`, `2955`, `3960`, `4960`, `5063`) and `"like an anvil on which general-purpose mathematical tools are forged"` (`1509–1510`). -> Replace with architectural/documentary verbs (`"built"`, `"constructed"`, `"drafted"`, `"established"`).
- **Military / Warfare (5 instances):** `"Combinatorial Ambushes"` (`3251`), `"structural ambush"` (`3258`), `"ambush ordinary homological algebra"` (`3643`), `"ambush a naive census"` (`3790`), `"ambushed by scale counterexamples"` (`5067`). -> Replace with `"reversals"`, `"overturn"`, `"refute"`.
- **Medical / Surgical / Mortality (7 instances):** `"fatal flaw"` / `"fatal gap"` (`1528`, `2355`, `2591`, `2668`), `"archival scar"` (`2639`), `"surgical 46-vertex counterexample"` (`3275`), `"triage"` (`1495`, `3996`). *(Note: `"surgical"` in Ch. 5/7 for Ricci flow with surgery and Mori flips reflects literal mathematical usage; in Ch. 6 `3275` on Tutte's graph it is decorative.)*

---

## Prioritized Action Plan for Editorial Revision

1. **Immediate Lexical Scrub (Rule B & Rule C — Highest Priority):** Eliminate all 44 hard Rule B/C narrator metaphors, starting with verbatim `evolutionary` (`4968`), `analogous to sighting a comet` (`2269`), `pass for a natural law` (`2376`), `law in the empirical sciences` (`3138–3139`), `specimens ... axiomatic universe` (`1118`, `1192`), `swarms` (`3910`, `4004`, `4110`, `4710`), `natural history` (`4377`, `4656`), `crystallizes/crystallized` (`1113`, `1719`, `4387`), `phase interference` / `align constructively` (`3154`, `3165`, `3245`), `macroscopic` (`0393`, `0654`, `0669`), and `engine` (`1694`, `2452`, `2585`, `3950`, `4969`).
2. **Define-Before-Use Alignment:** Add concise plain-language glosses at first appearance for `conditional theorem` (`0206`), `axiomatic independence` (`0223`), `formal kernel` (`0230`), `proof certificate` (`0231`), `interactive theorem prover` (`0319`), `fractional relaxation` (`0513`), `manifold` (`1019`), and `dependent type theory` (`3917`); replace `docket` in Ch. 1 (`0714`, `0740`, `0757`); gloss `$\operatorname{Spec}(\mathbb{Z})$` (`1674`) and `$\mathsf{NP}$` (`1445`).
3. **Single-Home & Design 03 Reconciliation:** Trim the 4 oversized cross-chapter callbacks — Euler's Polyhedra in Prologue (`0255–0288`), CFSG in Ch. 2 (`1173–1207`), RH in Ch. 1 (`0539–0553`), and Whitehead in Epilogue (`4990–5003`) — to the one-sentence cap, and update Design 03 to add dedicated Primary Chapter rows for Ch. 3's Kummer/Mazur/Gowers case studies, Ch. 6's Pólya conjecture, and Ch. 8's Liquid Tensor Experiment.
4. **Synchronize `\metaphorcallback` Schedule:** Either prune the 18 off-map `\metaphorcallback` tags (especially premature Ch. 2–3 `social-compact` callbacks at `1328` and `1835`) or update Design 02's chapter schedule to reflect the finalized cross-chapter links.
