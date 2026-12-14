# Five-Pass Red-Team Audit Report — *Theory Building*

**Work Audited:** *Theory Building: Architecture, Sight, and the Craft of Mathematics* (James F. Walters, 2026)  
**Companion Volume Reference:** *Conjecture: How Unsolved Problems Begin, Endure, and End*  
**Source Notebook:** NotebookLM `"Theory building"` (`f2426f5a-f2f1-4492-a0a6-84acce68e02c`) — 17/17 sources collated  
**Audit Pipeline:** Deterministic reconstruction, revision, and six-gate verification (`scripts/reconstruct_and_revise.py`, `scripts/verify_chronology.py`, `scripts/verify_monograph.py`, `Makefile`)

---

## Executive Summary & Final Build Metrics

All 17 sources from the NotebookLM `"Theory building"` notebook—six design/technical specifications (`Monograph Design 00` through `03`, `Technical Reference 01: The Formal Calculus TB`, and `Project Roadmap & Web Spec: The Theory Atlas`) and eleven manuscript units (`ch00_prologue` through `ch10_epilogue`)—were retrieved verbatim into `raw_nlm/`, collated into clean Markdown (`specs/`, `manuscript_md/`, `Theory_Building_Monograph.md`), audited across all five red-team passes, surgically revised while preserving the sober *Conjecture* register and depth, and compiled into a Royal Octavo publication PDF (`Theory_Building.pdf`) and pure 7-bit ASCII LaTeX bundle (`src/*.tex`, `theory_building_collated.tex`).

### Final Production Metrics

| Metric | Verified Value |
| :--- | :--- |
| NotebookLM sources collated | **17 / 17** (6 specs + 11 manuscript units; 0 truncations) |
| Unified Markdown edition (`Theory_Building_Monograph.md`) | **42,231** prose words (45,410 alphanumeric tokens across 11 units; 296 KB) |
| Publication PDF (`Theory_Building.pdf`) | **165 pages** (Royal Octavo `6.14in x 9.21in`, `11pt,twoside,openright`, 600,657 bytes / 587 KB) |
| Collated LaTeX source (`theory_building_collated.tex`) | **323,319 characters**, strictly 7-bit ASCII (`0` non-ASCII bytes) |
| First-use concept index entries (`\term{...}`) | **119** unique indexed definitions |
| Primary bibliography entries (`src/references.tex`) | **80** `\bibitem` entries |
| Paired `CE/BCE <-> BM/AM` chronology audit | **83 / 83** paired dates verified, **0 discrepancies** |
| Stealth-thesis leaks (Prologue through Ch. 8) | **0** across 14 formal-calculus regex guards |
| Banned lexical contract hits (outside verbatim epigraphs) | **0** across all 21 hyperbole/physics/biology stems |
| LaTeX compilation & layout checks | **0** errors, **0** undefined refs, **0** overfull `\hbox` > 1.0pt, **0** `hyperref`/`fancyhdr` warnings |

### Six-Gate Automated Audit Readout (`make all`)

```text
[CHRONOLOGY AUDIT] PASS: 0 discrepancies across 83 paired CE/BCE <-> BM/AM dates.
[Gate 1] Strict 7-Bit ASCII (.tex): PASS (violations=0)
[Gate 2] Artifact, Delimiter & Quote Integrity (.tex & .md): PASS (issues=0)
[Gate 3] Stealth-Thesis Guardrail (Chs. 0-8): PASS (leaks=0)
[Gate 4] Lexical Contract (Design 02): PASS (hits=0)
[Gate 5] BM/AM Chronology Charter: PASS ([CHRONOLOGY AUDIT] PASS: 0 discrepancies across 83 paired CE/BCE <-> BM/AM dates.)
[Gate 6] LaTeX Log & Typesetting Audit: PASS (pages=165, errors=0, undef_refs=0, overfull_hbox_gt_1pt=0, hyperref_warns=0, fancyhdr_warns=0)
```

---

## Collation & Epigraph/Epigram Verification (`Monograph Design 01`)

NotebookLM's `source_get_content` endpoint serializes inline italicized and math spans with `\n\n` breaks and display math blocks with `\n\n\n` breaks. `scripts/reconstruct_and_revise.py` deterministically reassembles inline spans, display math environments, section headings, balanced quotation marks, and list blocks, asserting exact matches on every revision rule (`assert old in text`).

Every manuscript unit's opening historical epigraph, italicized authorial epigram, and closing paragraph were cross-checked verbatim against `specs/Monograph_Design_01.md` (§4). **Zero paragraphs, equations, epigraphs, or epigrams were truncated during retrieval.**

| Unit | Title | Historical Epigraph Attribution | Authorial Epigram Verified | Tokens |
| :--- | :--- | :--- | :--- | ---: |
| `ch00_prologue` | Prologue: After the Proof | Gian-Carlo Rota (1997) | *"A proof certifies that a claim is true..."* — **Exact** | 2,568 |
| `ch01_more_than_axioms` | Ch. 1: More Than a List of Axioms | Alfred Adler (1972) | *"A list of axioms is a bare deed..."* — **Exact** | 4,062 |
| `ch02_rooms_entrances_centipedes` | Ch. 2: Rooms, Entrances, and Centipedes | Saunders Mac Lane (1971) | *"Remove an ornamental molding..."* — **Exact** | 4,927 |
| `ch03_chiseling_and_naming` | Ch. 3: Chiseling the Stone and Naming the Ghost | Henri Poincaré (1908) | *"Abstraction strips away every premise..."* — **Exact** | 5,088 |
| `ch04_algorithms_in_search_of_a_law` | Ch. 4: Algorithms in Search of a Law | Imre Lakatos (1976) | *"To bar a counterexample by decree..."* — **Exact** | 4,966 |
| `ch05_premature_quotients_swindles` | Ch. 5: Premature Quotients and Collapse Swindles | John C. Baez & James Dolan (1998) | *"Erase a symmetry before the walls..."* — **Exact** | 4,092 |
| `ch06_rising_sea_unfinished_vault` | Ch. 6: The Rising Sea and the Unfinished Vault | Alexander Grothendieck (1985–1987) | *"Instead of battering a locked gate..."* — **Exact** | 4,259 |
| `ch07_evicting_landlord_tariff` | Ch. 7: Evicting the Landlord and Paying the Tariff | John L. Bell | *"Every synthetic jurisdiction pays..."* — **Exact** | 4,672 |
| `ch08_unquarried_mountain` | Ch. 8: The Unquarried Mountain | Richard DeMillo & Richard Lipton (November 2026) | *"When formal proofs can be mined..."* — **Exact** | 3,680 |
| `ch09_calculus_of_sight` | Ch. 9: A Calculus of Sight | Nicolas Bourbaki (1950) | *"What generations mistook for private..."* — **Exact** | 4,812 |
| `ch10_epilogue` | Epilogue: The Disappearing Scaffold | Alfred North Whitehead (1911) | *"The highest triumph of a mathematical..."* — **Exact** | 2,284 |

---

## Pass 1: Mathematical & Historical Precision Audit

Thirteen substantive mathematical, countermodel, formal-calculus, or historical precision errors were identified across the raw draft and surgically corrected (`[P1-1]` through `[P1-13]`):

### `[P1-1]` `ch00_prologue` — Equational Theories Project Arithmetic & Gauss FTA Century
- **Finding 1:** The draft wrote `$4,694 \times 4,693 = 22,033,636$ directed yes-or-no implications`. In fact, $4,694 \times 4,693 = 22,028,942$, whereas $22,033,636 = 4,694^2$ (the full $4,694 \times 4,694$ implication matrix including reflexive diagonal entries).
- **Fix:** Replaced with: `all $4,694^2 = 22,033,636$ ordered pairs of equations ($4,694 \times 4,693 = 22,028,942$ distinct directed implications)`.
- **Finding 2:** Described Gauss's Fundamental Theorem of Algebra (1799 doctoral dissertation) as *"a celebrated nineteenth-century fact... at the close of the eighteenth century"*.
- **Fix:** Revised to *"a classic milestone of modern algebra: the Fundamental Theorem of Algebra, first established with substantial rigor by Carl Friedrich Gauss in 1799 at the close of the eighteenth century"*.

### `[P1-2]` `ch01_more_than_axioms` — Modular Exponentiation Scratchpad Self-Correction
- **Finding:** Contained an unedited drafting scratchpad inside the prose (`"test 3^1 = 3 against 3^{13} = 1,594,323 on a five-hour clock (3^1 ≡ 3 (mod 5), whereas 3^{13} ≡ 3 (mod 5), wait—test 3^5 = 243 ≡ 3, while 3^6 = 729 ≡ 4 ≠ 3^1 modulo 5!)"`).
- **Fix:** Replaced with a clean, single-pass witness on the 12-hour clock: $1 \equiv 13 \pmod{12}$, yet $2^1 = 2$ lands on hour $2$ while $2^{13} = 8,192 = 12 \times 682 + 8 \equiv 8 \pmod{12}$ lands on hour $8$ ($2^1 \not\equiv 2^{13} \pmod{12}$), demonstrating immediately why naive exponentiation on $\mathbb{Z}/12\mathbb{Z}$ fails the representative-independence gate.

### `[P1-3]` `ch01_more_than_axioms` — False ZFC von Neumann / Kuratowski Set-Intersection Claim
- **Finding:** Claimed `"the intersection of the number 2 with Kuratowski's ordered pair (0, 0) equals the number 1"`. Under von Neumann ordinals ($0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$) and Kuratowski pairs ($(a,b) = \{\{a\}, \{a, b\}\}$), we have $(0,0) = \{\{0\}\} = \{1\}$, so $2 \cap (0,0) = \{0,1\} \cap \{1\} = \{1\} \neq 1 = \{0\}$.
- **Fix:** Replaced with exact, verified encoding leaks: *"that the number $1$ is the sole member of Kuratowski's ordered pair $(0, 0) = \{1\}$, and that the number $2$ is a member of the ordered pair $(0, 1) = \{1, 2\}$."*

### `[P1-4]` `ch01_more_than_axioms` — Antisymmetry Boundary Countermodel
- **Finding:** Cited a directed graph with a cycle $a \to b \to a$ plus an ad hoc path-length bound to keep intervals finite, which weakens the witness as an unpatched preorder countermodel.
- **Fix:** Sharpened to a minimal two-element preorder with $a \le b$ and $b \le a$: every closed interval $[x,y]$ automatically has cardinality $\le 2$ with zero ad hoc cutoffs, yet convolution reduces to $2 \times 2$ matrix multiplication and $\zeta = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & 1 \end{smallmatrix}\bigr)$ has determinant $0$, destroying Möbius invertibility over every nonzero ring.

### `[P1-5]` `ch02_rooms_entrances_centipedes` — Four-Element vs. Three-Element Broken Matroid Scratchpad
- **Finding:** Contained a mid-paragraph revision note (`"Take a four-element ground set E = {a, b, c, d}... (Note that d sits in no allowed set at all, or drop d so E = {a, b, c}.)"`).
- **Fix:** Started cleanly with $E = \{a, b, c\}$, realized concretely as the three edges of a path $a\text{---}c\text{---}b$ under the non-adjacent-edge rule, giving $\mathcal{B}_{\text{broken}} = \{\{a,b\}, \{c\}\}$ and $\mathcal{I}_{\text{broken}} = \{\emptyset, \{a\}, \{b\}, \{c\}, \{a,b\}\}$ directly.

### `[P1-6]` `ch02_rooms_entrances_centipedes` — False Idempotence Failure Claim for Broken Matroid Closure
- **Finding:** Claimed that on $\mathcal{I}_{\text{broken}}$, $\operatorname{cl}(\{c\}) = \{a,b,c\}$ proves `"closure is no longer even idempotent!"`. That is mathematically false: $\operatorname{cl}(\{a,b,c\}) = \{a,b,c\}$, so $\operatorname{cl}(\operatorname{cl}(\{c\})) = \operatorname{cl}(\{c\})$ *is* idempotent!
- **Fix:** Replaced with the two actual closure-operator failures on $\mathcal{I}_{\text{broken}}$:
  1. **Rank preservation fails:** $r(\operatorname{cl}(\{c\})) = r(\{a,b,c\}) = 2 \neq 1 = r(\{c\})$.
  2. **Monotonicity fails:** $\{c\} \subseteq \{a,c\}$, yet $\operatorname{cl}(\{c\}) = \{a,b,c\} \not\subseteq \{a,c\} = \operatorname{cl}(\{a,c\})$ (since $r(\{a,c\}) = 1$ while $r(\{a,b,c\}) = 2$, so $b \notin \operatorname{cl}(\{a,c\})$).

### `[P1-7]` `ch03_chiseling_and_naming` — Missing Hypothesis in Weisner's Theorem
- **Finding:** Stated $\sum_{x \vee a = y} \mu(0, x) = 0$ on geometric lattices without restricting $a > 0$; at $a = 0, y = 0$, the sum evaluates to $\mu(0, 0) = 1 \neq 0$.
- **Fix:** Added the required condition `(for $a > 0$)`.

### `[P1-8]` `ch03_chiseling_and_naming` — Missing $m \ge 2$ Condition in Bernoulli Umbral Identity
- **Finding:** Wrote $(B + 1)^m - B^m = 0$ and $L((z+1)^m - z^m) = 0$ without restricting $m \ge 2$; at $m = 1$, $(z+1)^1 - z^1 = 1$, giving $L(1) = B_0 = 1 \neq 0$.
- **Fix:** Added `(for $m \ge 2$, anchored by $B_0 = 1$)` in prose and `(m \ge 2)` in the display equation.

### `[P1-9]` `ch04_algorithms_in_search_of_a_law` — Subscript & Weight Function Typo in Edmonds's Converse Proof
- **Finding:** Wrote `if $g_i < opt_i$ at the earliest mismatch $j$` (comparing raw ground-set elements rather than weights, and mismatching index $i$ against $j$).
- **Fix:** Corrected to `if $w(g_j) < w(\mathrm{opt}_j)$ at the earliest index $j$ where domination fails`, yielding an element $\mathrm{opt}_r$ with $w(\mathrm{opt}_r) \ge w(\mathrm{opt}_j) > w(g_j)$ via (I3).

### `[P1-10]` `ch05_premature_quotients_swindles` — Historical Attribution of 1999 Knot-Polynomial Categorification
- **Finding:** Attributed the 1999 (`27 BM`) lifting of knot polynomials into homology groups to `"Vladimir Drinfeld and Mikhail Khovanov"`.
- **Fix:** Corrected to `"Mikhail Khovanov (following Louis Crane and Igor Frenkel)"` (Crane and Frenkel 1994 proposed the categorification program; Khovanov 1999/2000 constructed categorified Jones homology).

### `[P1-11]` `ch07_evicting_landlord_tariff` — Kock–Lawvere Scratchpad & Langlands Dual Group Precision
- **Finding 1:** The proof that Excluded Middle contradicts the Kock–Lawvere Axiom contained an unedited draft aside (`"Wait—in a field (or if every nonzero element of R is invertible, or even without inverses via a discontinuous step function!)... Check below!"`).
- **Fix 1:** Rewrote into a clean, self-contained two-step proof valid over *any* nontrivial ring $R$ ($1 \neq 0$): Step 1 defines the indicator map $h : R \to R$ ($h(0)=1$, $h(x)=0$ for $x \neq 0$) to force $D = \{0\}$ via $d_0^2 = 0$; Step 2 applies uniqueness of slope on $D = \{0\}$ to the zero map $g(d) = 0$ to force $0 = 1$.
- **Finding 2:** Identified ${}^L G$ loosely with the complex dual group without distinguishing the connected component $\widehat{G}$ from the full semidirect product $L$-group ${}^L G = \widehat{G} \rtimes \operatorname{Gal}(\overline{F}/F)$.
- **Fix 2:** Clarified that *"its complex dual group $\widehat{G}$, forming the connected core of the Langlands dual group ${}^L G$"* yields the three split test cases ($\widehat{\mathrm{GL}}_n = \mathrm{GL}_n(\mathbb{C})$, $\widehat{\mathrm{SO}}_{2n+1} = \mathrm{Sp}_{2n}(\mathbb{C})$, $\widehat{\mathrm{Sp}}_{2n} = \mathrm{SO}_{2n+1}(\mathbb{C})$).

### `[P1-12]` `ch09_calculus_of_sight` — Full Reconciliation of Formal $\mathbf{TB}$ Calculus Against `Technical Reference 01`
Every formal symbol in Chapter 9—the 7-tuple $(\Sigma, \Gamma_0, \Gamma_1, \Gamma_2, \mathcal{G}_{\text{gate}}, \mathcal{A}_{\text{proc}}, \mathfrak{M})$, all 9 vertical operators ($\mathsf{Prune}, \mathsf{Reify}, \mathsf{Construct}, \mathsf{Blend}_{3/2}, \mathsf{Reduce}, \mathsf{LemmaIncorp} = \mathsf{Reify}\circ\mathsf{Prune}$ vs. $\mathsf{MonsterBar}, \mathsf{Categorify}, \mathsf{Complete}_{\mathcal{G}}, \mathsf{Relativize}_{/S}$), all 4 horizontal morphisms (Interpretations, Forgetful/Free Adjunctions, Cryptomorphic Equivalences + Dualities, $\mathsf{BimoduleSpan}$), 2-cell commutator obstructions, and the variational objective $\mathcal{J}_{\text{TB}}$—was audited line by line against `specs/Technical_Reference_01_The_Formal_Calculus_TB.md`. Four discrepancies were fixed:
1. **`[P1-12a]` Dalmatian Boundary Countermodels Framing:** Explicitly introduced *"what we may christen Dalmatian boundary countermodels ($\mathcal{M}_-$)—giving a formal name here to the boundary countermodels introduced in Chapters 1 and 2"* so the newly coined label connects seamlessly back to Part I without pretending it had been named earlier.
2. **`[P1-12b]` 2-Cell Symbol & Product Alignment:** Renamed the Prefab/species laxator 2-cell from $\alpha$ to $\Theta$ and aligned the species product to $\cdot$ (`\Theta : \pi_0(F \cdot G) \Longrightarrow \pi_0(F) \cdot_{\text{quot}} \pi_0(G)`), matching Chapter 5 and `Tech Ref 01` §4.1 while eliminating symbol collision with the weight $\alpha$ in $\mathcal{J}_{\text{TB}}$.
3. **`[P1-12c]` $\mathcal{J}_{\text{TB}}$ Weights & Sign Fix:** Aligned the five positive weights from $(w_1, w_2, w_3, \lambda, \mu)$ to `Tech Ref 01` §5.2's $(\alpha, \beta, \gamma, \lambda, \mu > 0)$, separated the cost/tariff term labels cleanly from their negative signs, and fixed the double-negative sign error (`-\lambda \Delta\operatorname{Cost} shrinks by a sliver` $\to$ `\lambda \operatorname{Cost}(\Gamma_1) drops by a sliver, yielding only a negligible saving -\lambda \Delta\operatorname{Cost} > 0`).
4. **`[P1-12d]` Arrow Composition Order & Font Consistency:** Standardized Anchor 1's composite vertical derivation to right-to-left composition (`\mathsf{Reify}(\zeta, \mu) \circ \mathsf{Construct}_{|[x,y]|<\infty} \circ \mathsf{Prune}(\text{meets/joins})`), consistent with $\mathsf{LemmaIncorp} = \mathsf{Reify} \circ \mathsf{Prune}$, and set `\mathsf{Dualize}` in matching sans-serif operator font.

### `[P1-13]` `ch10_epilogue` — Cambridge Analytical Society Chronology
- **Finding:** Wrote *"By the 1820s, young Cambridge reformers Charles Babbage, George Peacock, and John Herschel..."*; the Analytical Society was founded in 1812 (`214 BM`) and published its Lacroix translation in 1816 (`210 BM`).
- **Fix:** Revised to *"In the 1810s and 1820s, young Cambridge reformers Charles Babbage, George Peacock, and John Herschel..."*.

---

## Pass 2: Automated `BM` / `AM` Chronology Verification

Per `Monograph Design 02`, all dates follow the Mathocalypse anchor (**Autumn 2026 CE = `0 AM`**):
- $1 \le Y < 2026 \implies (2026 - Y)\text{ BM}$
- $Y\text{ BCE} \implies (2026 + Y - 1)\text{ BM}$ (accounting for no Year Zero)
- $Y \ge 2026 \implies (Y - 2026)\text{ AM}$

`scripts/verify_chronology.py` scans all 11 manuscript units for every paired `CE/BCE <-> BM/AM` citation (single years, ranges, and both orderings). Five pairing/range ambiguities were caught and corrected:

| ID | Unit | Raw Text | Corrected Text | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `[P2-1]` | `ch07` | `in 1960–1966 [60 BM]` | `in 1960–1966 (66 BM to 60 BM)` | $2026-1960=66$, $2026-1966=60$ |
| `[P2-2]` | `ch02` | `In the 1930s and 1940s (90 BM to 85 BM)` | `Between 1934 and 1941 (92 BM to 85 BM)` | Covers Pontryagin (1934 = `92 BM`) through Gelfand (1941 = `85 BM`) |
| `[P2-3]` | `ch04` | `1963–1964 dialogues later collected as *Proofs and Refutations* (50 BM)` | `1963–1964 (63 BM to 62 BM) dialogues, later collected in 1976 (50 BM) as *Proofs and Refutations*` | Disambiguates journal dates (`63–62 BM`) from posthumous book (`50 BM`) |
| `[P2-4]` | `ch03` | `In the 1970s (56 BM to 48 BM)` | `Between 1970 and 1978 (56 BM to 48 BM)` | Matches exact endpoints $1970 \leftrightarrow 56\text{ BM}$, $1978 \leftrightarrow 48\text{ BM}$ |
| `[P2-5]` | `ch06` | `in the 1990s (30 BM)` | `in the 1990s (around 1996 / 30 BM)` | Explicit anchor $2026 - 1996 = 30\text{ BM}$ |

**Spec Reconciliation Applied:** `Monograph Design 01` §2 originally contained a one-off typo (`~300 BCE / 2326 BM`) and base-category label `\mathsf{Syn}`, whereas `Monograph Design 02` (`(2026 + 300 - 1) BM = 2325 BM`) and all manuscript occurrences (`ch00`, `ch07`, `ch08`, `ch09`) use `2325 BM` and `\mathsf{Doc}`. All four affected spec files (`specs/Monograph_Design_00.md`, `specs/Monograph_Design_01.md`, `specs/Monograph_Design_03.md`, and `specs/Technical_Reference_01_The_Formal_Calculus_TB.md`) have now been reconciled and reformatted into clean Markdown alongside the manuscript.

**Final Script Output (`scripts/verify_chronology.py`):**
`PASS: 0 discrepancies across 83 paired CE/BCE <-> BM/AM dates.`

---

## Pass 3: Stealth-Thesis, Single-Home & Define-Before-Use Continuity Audit

### 3.1 Stealth-Thesis Guardrail (`Monograph Design 01`, Prologue–Chapter 8)
All 9 pre-reveal units (`ch00` through `ch08`) were audited automatically against 14 forbidden formal-calculus patterns (`\mathbf{TB}`, `\Gamma_0/\Gamma_1/\Gamma_2`, `\mathcal{G}_{\text{gate}}`, `\kappa_{\text{ess}}`, `\mathsf{Blend}`, `\mathcal{J}_{\text{TB}}`, *double category*, *fibration*, *Dalmatian*, *transfer tax functional*, `MonsterBar`, `LemmaIncorp`, `BimoduleSpan`, `AntiUnify`).

- **`[P3-1]` (`ch07_evicting_landlord_tariff`):** Detected one premature leak—`via geometric Hitchin fibrations`. Replaced with `via geometric Hitchin moduli families`.
- **Gate 3 Result:** **0 stealth leaks** across Prologue through Chapter 8; all formal $\mathbf{TB}$ machinery debuts cleanly in Chapter 9.

### 3.2 Single-Home Case-Study Discipline (`Monograph Design 03`)
Three premature case-study elaborations outside their Primary Homes were trimmed to single-clause forward pointers:
- **`[P3-2]` (`ch01_more_than_axioms`):** Trimmed the explicit recursive formula $\mu(x,x)=1,\; \mu(x,y)=-\sum_{x \le z < y}\mu(x,z)$ out of Chapter 1 into a one-clause description (`bottom-up interval recursion`), holding the full derivation for Primary Home A in Chapter 3.
- **`[P3-3]` (`ch02_rooms_entrances_centipedes`):** Removed the premature weight witness ($w(a)=2, w(b)=2, w(c)=3$) from Chapter 2's broken-door bullet, holding Edmonds's greedy theorem and weight construction for Primary Home C in Chapter 4.
- **`[P3-4]` (`ch02_rooms_entrances_centipedes`):** Trimmed the premature 17-page Weil letter anecdote and dual-group details from Chapter 2 into a single-sentence preview pointing to Primary Home B in Chapter 7.

### 3.3 Define-Before-Use Continuity (`[P3-5]`)
Plain-English first-appearance glosses were added wherever technical terminology appeared before its formal discussion, while streamlining later redundant re-definitions:
- **`ch00`:** Glossed *Banach spaces* (`complete normed spaces of functions or vectors`).
- **`ch01`:** Glossed *sheaf* (`a consistent assignment of local data across overlapping patches that glues uniquely into a global whole`) and *non-isomorphic* (`structurally non-equivalent`).
- **`ch02`:** Replaced an unglossed passing reference to *ultrafilters* with *directed nets* (holding *ultrafilters* for its first glossed appearance in Chapter 7); glossed *homomorphism* (`multiplication-preserving map`) and *compact Hausdorff spaces* (`spaces bounded against escape to infinity whose distinct points sit inside disjoint neighborhoods`).
- **`ch03`:** Glossed *Cauchy sequence* (`every sequence whose terms cluster arbitrarily close together`), *abelian* (`commutative`), and *Zorn's Lemma* (`a standard set-theoretic maximality principle`).
- **`ch06`:** Glossed *cohomology* (`dual linear invariants measuring global obstructions to patching local data`); streamlined redundant finite-field re-explanation.
- **`ch07`:** Glossed *ultrafilters* (`maximal consistent voting schemes deciding which infinite subsets of indices count as "almost everywhere"`) and *profinite* (`inverse-limit ... built from finite root permutations`); streamlined *algebra homomorphism* already introduced in Chapter 2.

---

## Pass 4: Lexical Contract & Copyediting Audit (`Monograph Design 02`)

### 4.1 Banned Hyperbole & Physics/Biology Metaphors (20 Replacements)
All banned journalistic hyperbole (*seismic, revolutionary, breathtaking, paradigm-shattering, miraculous/miracle, mind-bending, shocking, dizzying, shatter*) and physics/biology metaphors (*momentum, trajectory, gravity, friction, catalyst, shockwave/shock, ecosystem, megafauna, evolutionary, fitness, DNA*, plus radiology/seismic imagery) were replaced with sober architectural, legal/institutional, or archival/accounting phrasing. Imre Lakatos's verbatim 1976 epigraph in Chapter 4 (*"much more revolutionary than that"*) is preserved untouched per rules.

| ID | Unit | Original Term / Phrase | Replacement |
| :--- | :--- | :--- | :--- |
| `[L-1]` | `ch00` | `miraculously describe` | `unexpectedly describe` |
| `[L-2]` | `ch01` | `without friction` | `without clerical overhead` |
| `[L-3]` | `ch02` | `Submodularity shatters on contact` | `Submodularity fails on contact` |
| `[L-4]` | `ch03` | `interact miraculously with the norm` | `interlock cleanly with the norm` |
| `[L-5]` | `ch04` | `faces that shattered $V - E + F = 2$` | `faces that violated $V - E + F = 2$` |
| `[L-6]` | `ch05` | `compose without friction` | `compose without obstruction` |
| `[L-7]` | `ch06` | `an elementary miracle of ring theory` | `a foundational charter property of ring theory` |
| `[L-8]` | `ch06` | `pure motives was breathtaking` | `pure motives was magisterial` |
| `[L-9]` | `ch06` | `revolutionary redrawing of points` | `sweeping redrawing of points` |
| `[L-10]` | `ch07` | `the dizzying height` | `the vaulted height` |
| `[L-11a]` | `ch07` | `set-theoretic independence shocks` | `set-theoretic independence deadlocks` |
| `[L-11b]` | `ch07` | `Kaplansky's Shock` (section title) | `Kaplansky's Deadlock` |
| `[L-11c]` | `ch07` | `rough shock waves` | `discontinuous weak solutions` |
| `[L-12]` | `ch07` | `breathtakingly simple constitutive rule` | `disarmingly compact constitutive rule` |
| `[L-13]` | `ch07` | `one miraculous one-dimensional footbridge` | `one narrow one-dimensional footbridge` |
| `[L-14]` | `ch08` | `coordinate lines shatter on contact!` | `coordinate lines buckle on contact.` |
| `[L-15a]` | `ch08` | `structural geologist looking at a seismic scan!` | `structural surveyor inspecting a core sample.` |
| `[L-15b]` | `ch08` | `x-ray crystallography` / `diffraction pattern` | `a core-drilling survey` / `structural cross-section` |
| `[L-16]` | `ch09` | `miracles of private intuition` | `inscrutable feats of private intuition` |
| `[L-17]` | `ch09` | `Evolutionary steps` / `evolving vertically` | `Constructive steps` / `advancing vertically` |
| `[L-18]` | `ch10` | `two more revolutions suffer the exact same glorious fate` | `two more foundational reconstructions meet the exact same quiet fate` |
| `[L-19]` | `ch10` | `dizzying "abstract nonsense"` | `austere "abstract nonsense"` |

*(22 token substitutions across 20 numbered lexical items; Gate 4 confirms **0** residual hits across all 21 banned stems.)*

### 4.2 Copyediting, Spacing, Diacritics & Register Fixes
- **Typos & Spacing:** `allwhole` $\to$ `all whole` (`ch01`); `universal universal-repair` $\to$ `universal repair` (`ch01`); `theinherited` $\to$ `the inherited` (`ch03`); `a algebraic` $\to$ `an algebraic` (`ch03`); `lies two` $\to$ `lie two` (`ch04`); `tiny—Specifically` $\to$ `tiny—specifically` (`ch04`); `*every*commutative` $\to$ `*every* commutative` (`ch06`); `An nonzero` $\to$ `A nonzero` (`ch06`); `Cech coverings` $\to$ `Čech coverings` (`ch06`); `fields-medal` $\to$ `Fields Medal-winning` (`ch07`); `Watching celebrates hail` $\to$ `Watching celebrants hail` (`ch08`); `an unital ring` $\to$ `a unital ring` (`ch08`).
- **Math Operators:** Replaced raw ASCII `!=` in math spans (`ch04`, `ch08`) with proper `\neq` (verified by Gate 2).
- **Paragraph & Lead-In Structure:** Split run-on numbered items 3 and 4 in Chapter 2's collapsed-doors walkthrough into standalone bold-led paragraphs; harmonized bold lead-ins in Chapter 9's vertical/horizontal arrow definitions.
- **Sober *Conjecture* Register:** Expanded informal contractions (`can't` $\to$ `cannot`, `couldn't` $\to$ `could not`, `doesn't` $\to$ `does not`, `weren't` $\to$ `were not`, `hadn't` $\to$ `had not`) and calmed conversational prose exclamation marks (`!` $\to$ `.`, `?!` $\to$ `?`) while programmatically shielding all mathematical factorials (`$n!$`, `$(n-1)!$`, `$3! = 6$`) inside `$...$` and `$$...$$`.

---

## Pass 5: Royal Octavo Typesetting, Cross-Reference & LaTeX Audit

`src/main.tex` mirrors *Conjecture*'s exact Royal Octavo book design (`6.14in x 9.21in`, `11pt,twoside,openright`, `mathpazo` Palatino with `\linespread{1.06}`, `inner=0.85in`, `outer=0.75in`, `top=0.85in`, `bottom=0.90in`, `headheight=14pt`, `0.78\textwidth` epigraph and authorial epigram blocks, `fancyhdr` small-caps running headers, `makeidx`, and `hyperref`). Five typesetting engineering issues encountered during compilation were resolved cleanly:

1. **Strict 7-Bit ASCII & Vietnamese Diacritics (`Gate 1`):** All Unicode punctuation and accents (including Ngô Bảo Châu's hook-above accent `ả`, rendered via a zero-dependency `\hookabove{a}` TeX macro) convert deterministically to pure 7-bit ASCII LaTeX (`0` non-ASCII bytes in `theory_building_collated.tex`).
2. **Running Header Overflow (`fancyhdr`):** Long section titles initially triggered 9 `fancyhdr` headheight warnings on Royal Octavo running headers. Defining `\secwithmark{Short}{Full}`—suppressing `\section`'s default `\firstmark` before issuing a concise `\sectionmark{Short}`—eliminated all 9 warnings without altering Table of Contents entries.
3. **PDF Outline Cleanliness (`hyperref`):** Stripped raw underscore tokens from the plain-text fallback branch of `\texorpdfstring` in Chapter 9 section headings, eliminating all `hyperref` bookmark warnings (`0` warnings).
4. **TeX Live `makeindex` Path Safety:** TeX Live's `openout_any = p` refuses absolute output paths in `makeindex`. Updating `Makefile` to run `cd $(BUILD) && makeindex $(JOB).idx` builds the 119-entry concept index cleanly.
5. **Eliminating All Overfull `\hbox`es > 1.0pt (`microtype` Expansion Root Cause):** Four paragraphs containing wide `mathpazo` inline math symbols initially produced 1.4pt–2.1pt Overfull `\hbox`es that persisted even under high `\tolerance` and `\emergencystretch`. Diagnostic `\tracingparagraphs=1` proved that `microtype`'s default font expansion (`stretch=20, shrink=20`) allowed TeX's `@firstpass` to accept tight lines (`b=88 <= \pretolerance=100`) while unshrinkable `mathpazo` math glyphs (`\OMS/zplm`, `\U/fplmbb`) packed wider than estimated. Switching to `\usepackage[expansion=false]{microtype}`—retaining optical margin protrusion—eliminated every single overfull line across all 165 pages (`overfull_hbox_gt_1pt=0`) without resorting to `sloppypar`.

---

## Adoption & Synchronization Addendum

- **Spec Suite Reconciliation:** Adopted all spec-level audit notes across `specs/Monograph_Design_00.md` (`shock` $\to$ `deadlock`), `specs/Monograph_Design_01.md` (`2326 BM` $\to$ `2325 BM`, `\mathsf{Syn}` $\to$ `\mathsf{Doc}`, exact $4,694^2 = 22,033,636$ vs. $22,028,942$ count, clean Markdown tables), `specs/Monograph_Design_03.md` (cleaned tables and replaced `miracle`/`shock`/`revolutionary`), and `specs/Technical_Reference_01_The_Formal_Calculus_TB.md` (restored `\alpha`-equivalence, rejoined split subscripts, labeled $\Theta$ on the Prefab 2-cell).
- **Chapter 9 Lead-In Formatting:** Harmonized bold Markdown/LaTeX lead-ins on the five $\mathcal{J}_{\text{TB}}$ balance-sheet items in `ch09_calculus_of_sight` and verified zero overfull `\hbox` regressions across all 6 gates.
- **NotebookLM Synchronization Architecture:** Engineered a repeatable, lossless Markdown synchronization scheme (`docs/NLM_SYNC_SCHEME.md`, `scripts/nlm_sync.py`, pre-seeded `nlm_sync_manifest.json`, and `Makefile` targets `make nlm-status`, `make nlm-stage`, `make nlm-prune`) ready to push revised chapters into NotebookLM (`f2426f5a-f2f1-4492-a0a6-84acce68e02c`) on demand without losing formatting or deleting superseded sources prematurely.
