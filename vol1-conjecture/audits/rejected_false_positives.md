# Quarantined False Positives, Already-Resolved Items & Stylistic Overreaches

**Audit Phase:** Phase 2 — Stateful Elephant Adjudication  
**Manuscript Baseline:** `conjecture_collated.tex` (6,045 lines, 100% byte-synced with `src/*.tex`)  
**Prior Audit Ledger:** `critical_editorial_audit_conjecture.md` (referenced in task brief as `conjecture_editorial_audit_ledger.md`)  
**Total Quarantined Entries:** **15** (3 from `critical_editorial_audit_conjecture.md`; 12 from Phase-1 Goldfish passes)

Every item below was independently checked against `conjecture_collated.tex`, mathematical first principles, and primary sources in `notebooks/3679ca0a-c467-4f3c-8bf8-3c146524bdfb` and excluded from the actionable edit queue (`edit_queue.json`).

---

## A. Rejected / Already-Resolved Items from `critical_editorial_audit_conjecture.md` (3)

### `RFP-01` — Prior Ledger `[T1-3]`: Alleged Date & Target Conflation on William Timothy Gowers's July 26, 2026 Non-Signer Remarks
- **Source:** `critical_editorial_audit_conjecture.md` `[T1-3]` (L61–66).
- **Original Claim:** Claimed that `conjecture_collated.tex` L4766–4772 erroneously dated Gowers's remarks to July 26, 2026 and attached them to the Leiden Declaration, whereas Gowers's non-signer essay (*"Why I didn't sign the Fields medallists' letter"*) was published on September 17, 2026 in response to the September 11 Fields Medalists' open letter.
- **Primary-Source Adjudication:** **FALSE POSITIVE.** Primary sources in the notebook prove Gowers published **two separate** non-signer blog posts in 2026:
  1. **July 26, 2026 — *"Thoughts about the Leiden Declaration"*** (*Gowers's Weblog*), documented verbatim in Alexander Gamburd's *Overture* (`7097e809-710f-4500-ac06-756b453d0357`, Footnote 103): *"T. Gowers, 'Thoughts about the Leiden Declaration,' Gowers's Weblog, 26 July 2026, where he attended the Leiden workshop and explains why he did not sign: he fears 'the possible destruction of mathematical culture,' a state in which 'there is no corresponding community of human experts'; imagines the mathematician's future role as curation... sees no practical way to slow the development; and proposes crediting those who explain and integrate machine results over those who generate them."*
  2. **September 17, 2026 — *"Why I didn't sign the Fields medallists' letter"*** (`cd1bd980-3a95-4eaf-84a2-f3323c446a75`), in which Gowers explicitly refers back to his earlier Leiden post: *"Instead, it seemed better to do what I did with the Leiden Declaration and set out my own position in a blog post."*
- **Disposition:** Rejected. `conjecture_collated.tex` L4766–4772 is factually accurate (corroborated independently by Goldfish Pass `M4`). Only a tiny stylistic polish of the dangling participial phrase (`"declined to sign the text while attending the Leiden workshop"` $\to$ `"having attended the Leiden workshop, explained on July 26, 2026, why he had declined to sign"`) is optionally folded into Tier 3 copy-editing.

### `RFP-02` — Prior Ledger `[T1-5]` (Core Mathematical Claim): Alleged Inner-Involution Error in Walter's Unbalanced Group Theorem (`\mathrm{PSL}_2(49)`)
- **Source:** `critical_editorial_audit_conjecture.md` `[T1-5]` (L79–85).
- **Original Claim:** Claimed that `ch07_independence_aftermath.tex` wrote *"an involution in $\mathrm{PSL}_2(49)$ whose centralizer $\mathrm{PGL}_2(7)$ fell outside the claimed target family,"* falsely calling the outer field automorphism an inner involution.
- **Manuscript Adjudication:** **ALREADY FIXED IN `conjecture_collated.tex`.** Exact inspection of `conjecture_collated.tex` L3931–3935 shows the collated text already reads:
  > `Formalizing Walter's argument revealed that a key closure assumption failed for the projective group $\mathrm{PSL}_{2}(49)$: its field involution (induced by the order-two automorphism of the finite field $\mathbb{F}_{49}$) has centralizer $\mathrm{PGL}_{2}(7)$, whose simple core $\mathrm{PSL}_{2}(7)$ was explicitly excluded from Walter's target family because $7$ is a Mersenne prime`
  This matches Axiom Math's primary report (`ea82364d-acc6-40be-a29d-7841645ac34c`) verbatim.
- **Disposition:** Core bug claim quarantined as already resolved in `conjecture_collated.tex`. Only the secondary enrichment proposed in `[T1-5]` (noting Remark 9.5's subsequent human shortcut bypassing `AxiomProver`'s Theorem 2.3) is retained in the queue as `E-T1-19`.

### `RFP-03` — Prior Ledger `[T3-3]` (Specific Discrepancy Claim): Alleged `1949` Date for Weil's Epigraph (*"Nothing is more fruitful..."*) in `Monograph Design 01`
- **Source:** `critical_editorial_audit_conjecture.md` `[T3-3]` (L180–183).
- **Original Claim:** Claimed that `Monograph Design 01` dates André Weil's Chapter 2 epigraph (*"Nothing is more fruitful—all mathematicians know it—than those obscure analogies..."*) to `1949`, conflicting with `ch02_analogies_margins.tex` (`Weil1967`).
- **Source Adjudication:** **FALSE POSITIVE.** Direct export of `Monograph Design 01` (`dfe015f0-ec18-4a8c-a2da-9260ac833d67`, lines 292–298) reads verbatim:
  > `"On certain theoretical grounds one may with reasonable certainty suspect..." — André Weil (1967)`
  There is no `1949` date or *"Nothing is more fruitful..."* quote in `Monograph Design 01`; both `Monograph Design 01` and `ch02_analogies_margins.tex` L872–873 already agree verbatim on Weil (1967).
- **Disposition:** Rejected. *(Separately, Goldfish Pass `A1` identified a genuine macro-structural defect: Weil's 1967 Modularity epigraph is unaddressed in Chapter 2 and belongs in Chapter 4 §4.3 — tracked as `E-T2-04`, with downstream Design 01 sync tracked in `E-T3-08`.)*

---

## B. Rejected False Positives & Stylistic Overreaches from Phase-1 Goldfish Passes (12)

### `RFP-04` — `M4-P4`: Claim That Appel & Haken's `1,476` Configuration Count Appeared in Their 1977 *Illinois J. Math.* Paper
- **Source:** `M4_part4.md` `[P4]` (L271–275).
- **Original Claim:** Stated that Appel & Haken's 1976 count of `1,936` configurations was reduced to `1,476` in their 1977 *Illinois J. Math.* paper.
- **Primary-Source Adjudication:** Verified against Tymoczko (1979, `e3016453-d787-4149-b086-878d2fd817d2`, pp. 67–69) and Appel & Haken (1977, 1989): the 1977 *Illinois J. Math.* papers contained **1,834** configurations (noting 1,482 were needed), while **1,476** is the count in Appel & Haken's **1989** AMS monograph (*Contemporary Mathematics*, vol. 98).
- **Disposition:** `M4-P4`'s 1977 attribution is rejected in favor of `M2-F12`'s exact chronology (1,936 in 1976 $\to$ 1,834 in 1977 $\to$ 1,476 in 1989), which is applied to both Ch. 5 L2714 and Ch. 8 L4039 under `E-T1-10` / `E-T3-05`.

### `RFP-05` — `M1-m7`: Omission of the Tits Group ${}^2F_4(2)'$ from the "18 Infinite Families and 26 Sporadic Groups" Summary
- **Source:** `M1_part1.md` `[m7]` (L219–226).
- **Original Claim:** Flagged `"18 infinite families and 26 sporadic groups"` (L1199) for omitting the Tits group ${}^2F_4(2)'$.
- **Mathematical Adjudication:** Standard authoritative expositions of CFSG (including Gorenstein 1982 and `930802b3`) routinely summarize the classification as 18 infinite families and 26 sporadic groups by subsuming the Tits group into the twisted Ree family ${}^2F_4(2^{2n+1})$. Not an error in a general-audience monograph.
- **Disposition:** Quarantined as non-error (optional footnote at author's discretion).

### `RFP-06` — `M2-F23`: Implicit Ordered-Pairs Convention in Selberg's Fundamental Formula
- **Source:** `M2_part2.md` `[F23]` (L242–246).
- **Original Claim:** Flagged $\sum_{pq \le x} (\ln p)(\ln q)$ (L2416–2418) for not stating explicitly that $(p, q)$ runs over ordered pairs of primes.
- **Mathematical Adjudication:** In analytic number theory (Selberg 1949, Erdős 1949, Hardy–Wright), $\sum_{pq \le x} (\ln p)(\ln q)$ universally denotes the sum over ordered pairs $(p, q)$. The displayed equation is mathematically exact as written.
- **Disposition:** Quarantined from Tier 1 factual errors; a 4-word reader gloss (`where $p, q$ range over ordered pairs of primes`) is optionally noted in Tier 4 (`E-T4-06`).

### `RFP-07` — `M3-14` (Secondary Note): Kahn–Kalai Constant $(1.203)^{\sqrt{d}}$ vs. $(1.2)^{\sqrt{d}}$
- **Source:** `M3_part3.md` `[M3-14]` note 3 (L185).
- **Adjudication:** Both $(1.2)^{\sqrt{d}}$ (Kahn–Kalai's headline bound) and $(1.203)^{\sqrt{d}}$ (the sharper asymptotic constant from their exact construction) are valid; L3402's `(1.203)^{\sqrt{d}}` is mathematically sound. (The genuine 3-page vs. 4-page and hyperplane $\binom{m}{2}-1$ fixes from `M3-14` ARE retained in `E-T1-15`.)
- **Disposition:** Secondary constant nitpick quarantined.

### `RFP-08` — `C1` Dim 5C: Flagging Prologue Heading `\section*{Definitions in Motion}` (L0243) as a Banned Physics/Mechanics Metaphor
- **Source:** `C1_contract_compliance.md` §5C.3 (L308).
- **Adjudication:** Over-literal policing of Rule C. `"Definitions in Motion"` is standard literary/philosophical English denoting evolving definitions (not a mechanics idiom like *momentum*, *inertia*, *velocity*, or *friction*), and serves as an evocative section title anchored in Design 01.
- **Disposition:** Rejected as stylistic overreach.

### `RFP-09` — `C1` Dim 5B/5C: Over-Literal Flagging of Platonic Idiom (`carve ... at its joints`), Humanistic Idiom (`living body/mathematics`), `dissecting`, and Literal Complex-Analysis `phase` / `complex exponential waves`
- **Source:** `C1_contract_compliance.md` §§5B.5 & 5C.1 (L276–278, L284, L294–295, L297).
- **Adjudication:**
  - `"carve mathematical structure at its joints"` (L4986) is Plato's classic philosophical phrase (*Phaedrus* 265e), not a biology analogy.
  - `"living mathematics"` (L5048) is standard humanistic prose.
  - `"phases $\gamma_k \ln x$"` (L3154, L3165) refers literally to the complex argument $\arg(x^{i\gamma_k}) = \gamma_k \ln x$ in Riemann's explicit formula (whereas `"delicate phase interference"` at L3245 *is* a wave-physics metaphor and IS retained in `E-T3-03`).
- **Disposition:** Over-literal entries quarantined; the ~35 genuine narrator Rule B/C violations (`evolutionary`, `comet`, `natural law`, `law in the empirical sciences`, `specimens ... axiomatic universe`, `swarms`, `natural history`, `fossils`, `crystallizes`, `phase interference`, `macroscopic`, `engine`, etc.) ARE retained in `E-T3-03`.

### `RFP-10` — `C1` Dim 6C: Flagging Standard English Verbs/Adjectives (`forged`, `fatal flaw/gap`) as Unauthorized Decorative Metaphors
- **Source:** `C1_contract_compliance.md` §6C (L365, L367).
- **Adjudication:** `"forged"` (×8) and `"fatal flaw/gap"` (×4) are neutral academic English, not decorative blacksmithing or medical metaphors (unlike `"like an anvil"` at L1509, `"Combinatorial Ambushes"` / `"ambush"` ×5, and `"archival scar"` at L2639, which ARE genuinely figurative and retained in `E-T3-03`).
- **Disposition:** Quarantined as stylistic overreach.

### `RFP-11` — `C1` Dim 6A: Treating All 18 Off-Map `\metaphorcallback` Tags as Violations Requiring Stripping
- **Source:** `C1_contract_compliance.md` §6A (L340–351).
- **Adjudication:** `verify_book.py` Gate 4 passes 100%, and thematic callbacks such as `load-bearing-scaffolding` on Dehn's Lemma / *abc* (Ch. 5) or `social-compact` in the Epilogue genuinely strengthen structural cohesion. Only the two *premature* `social-compact` callbacks in Ch. 2 (L1328) and Ch. 3 (L1835) preceding Ch. 4's formal definition are genuine defects (retained in `E-T3-05`); the remaining schedule mismatches belong to Design 02 metadata sync (`E-T3-08`).
- **Disposition:** Blanket stripping recommendation rejected.

### `RFP-12` — `C1` Dim 2A: Recommending Gutting Euler's Polyhedra in Prologue (`L0255–0288`) to One Sentence
- **Source:** `C1_contract_compliance.md` §2A.1 (L155–158).
- **Adjudication:** `Definitions in Motion` (Prologue §3) deliberately uses Euler's $V - E + F = 2$ as the book's signature opening demonstration of Lakatosian concept-formation (and `R1` rated it one of the most lucid, effective sections in the book). Cutting it to one sentence would hollow out the Prologue; the proper fix is harmonizing Design 03's primary-home table (`E-T3-08`) and trimming Ch. 7's repetition of the exact hollow-cube calculation (`E-T3-04`).
- **Disposition:** Prologue-gutting remedy rejected.

### `RFP-13` — `A1` Part 1 (Ch. 6 §6.2): Suggested Reordering of Pólya Ahead of Skewes for Numerical Monotonicity
- **Source:** `A1_macro_architecture.md` (L155).
- **Adjudication:** Moving Pólya ($9 \times 10^8$, Haselgrove 1958) ahead of Skewes ($10^{316}$, Littlewood 1914) breaks strict mathematical causality: Littlewood (1914) invented the non-constructive zeta-zero disproof paradigm that Ingham (1942) and Haselgrove (1958) subsequently adapted to Pólya's conjecture.
- **Disposition:** Chronological order (Littlewood/Skewes $\to$ Pólya/Haselgrove $\to$ Mertens/Odlyzko–te Riele) retained.

### `RFP-14` — `R2-PT07`: Suggestion to Retitle Chapter 5 §5.1 (*Communal versus Solitary Priority*)
- **Source:** `R2_part2.md` `[PT-07]` (L309–313).
- **Adjudication:** The heading accurately covers both halves of the section (Erdős's communal network vs. Selberg's solitary authorship, followed by Perelman's solitary deposit clashing with institutional credit/publication machinery). A brief 1-sentence framing transition at L2470 suffices without retitling the section.
- **Disposition:** Section retitling rejected.

### `RFP-15` — `R3-CP10`: Claim That Mertens's Conjecture Is a "Weak/Mismatched Example" of Post-Refutation Triage (L3994–4000)
- **Source:** `R3_part3.md` `[CP-10]` (L288–294).
- **Adjudication:** `conjecture_collated.tex` L3997–4000 uses Mertens precisely as an illustrative example of replacing an overly strong refuted hypothesis ($|M(x)| < \sqrt{x}$) with weaker unconditional zero-free regions or conditional RH bounds $O(x^{1/2+\varepsilon})$, which is accurate and clear in context.
- **Disposition:** Rejected as minor stylistic preference.
