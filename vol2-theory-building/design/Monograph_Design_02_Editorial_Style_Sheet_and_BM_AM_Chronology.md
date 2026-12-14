# Monograph Design 02: Editorial Style Sheet & BM/AM Chronology

## 1. Voice, Register, and Audience

- **Target Reader:** Mathematically and scientifically literate general readers, working mathematicians, computer scientists, and historians/philosophers of science—requiring zero specialist background in category theory, algebraic geometry, or functional analysis.
- **Tone:** Sober, analytical, plain-English mathematical philosophy modeled directly on *Conjecture*. Let concrete historical episodes, sharp structural contrasts, and empirical census numbers carry the weight of the argument.
- **Pacing:** Motivate transitions via Socratic objections and architectural tensions rather than numbered listicles or textbook Definition-Theorem-Proof blocks.

---

## 2. Four Core Expository Rules

- **Define-Before-Use in Plain Prose:** Every mathematical, logical, or institutional term (*partially ordered set*, *ideal*, *nilpotent*, *law of excluded middle*, *typeclass*) must be defined in clear English at the exact sentence where the argument first requires it—never in front-loaded glossary paragraphs.
- **Structural Role Over Textbook Detour:** Never turn a chapter into a specialist calculation tutorial. Explain *what architectural problem* a definition solves, *what well-definedness gate* makes it legal, and *what theorem collapses* once it is in place.
- **Strict Stealth Discipline (Chapters 0-8):** Never use internal $\mathbf{TB}$ symbols ($\Gamma_2$, $\kappa_{\text{ess}}$, $\mathsf{Blend}_{3/2}$, $\mathcal{J}_{\text{TB}}$, *double category*, *fibration*) prior to Chapter 9. Use natural architectural prose (*load-bearing entrances*, *pruning*, *reification*, *border tariff*) so Chapter 9 lands as an earned revelation.
- **Single-Home Case-Study Discipline:** Each major historical episode owns a single primary chapter section; cross-chapter callbacks are capped at one sentence.

---

## 3. Lexical Contract

- **Banned Journalistic Hyperbole:** Strip *seismic*, *revolutionary*, *breathtaking*, *paradigm-shattering*, *miraculous*, *mind-bending*, *shocking*.
- **Banned Physics & Biological Metaphors:** Strip *momentum*, *trajectory*, *gravity*, *friction*, *catalyst*, *shockwave*, *phase transition* (except in internal technical specs), *ecosystem*, *megafauna*, *evolutionary fitness*, *DNA*.
- **Three Authorized Figurative Domains:**
  - **Architectural & Civil Engineering:** *Blueprint, foundation, load-bearing beam, ornamental molding, entrance, vault, scaffolding, quarry, survey.*
  - **Legal, Institutional & Customs:** *Charter, deed, legal personhood, zoning map, jurisdiction, eviction, border tariff, customs duty, audit.*
  - **Archival & Accounting:** *Ledger, census, registry, balance sheet, margin note, errata.*

---

## 4. The `BM` / `AM` (*Mathocalypse*) Chronology Charter

- **Canonical Spelling:** *Mathocalypse* (*math* + *apocalypse*, dropping the duplicate *a*).
- **Etymological Anchor:** Greek *apokalypsis* literally means *unveiling* or *lifting a veil*, not destruction—capturing Autumn 2026 (`0 AM`) as the moment formal proof manufacturing separated from human comprehension without invalidating any prior theorem.
- **Prologue Calibration Passage:**

> Within the profession, the autumn of 2026 acquired the half-ironic label of the "Mathocalypse"—fittingly in the literal Greek sense of an unveiling rather than a catastrophe, since no previously proved theorem was undone. Because that autumn divides the long history of deductive scarcity from the era of formal abundance, this book marks epochal spans relative to that watershed as *BM* (*Before Mathocalypse*) and *AM* (*After Mathocalypse*).

- **Conversion Arithmetic:**
  - Autumn 2026 CE = `0 AM`.
  - Modern CE years ($1 \le Y < 2026$): $(2026 - Y)\text{ BM}$ (e.g., Lobachevsky `1829 CE` = `197 BM`; Whitney `1935 CE` = `91 BM`; Rota `1964 CE` = `62 BM`; Tao's magma census `2025 CE` = `1 BM`).
  - Historical BCE years ($Y\text{ BCE}$, astronomical $1 - Y$): $(2026 + Y - 1)\text{ BM}$ (e.g., Euclid c. `300 BCE` = c. `2325 BM`).
  - Post-inflection years ($Y \ge 2026$): $(Y - 2026)\text{ AM}$ (`0 AM` for Autumn 2026, `1 AM` for 2027, `10 AM` for 2036).
- **Usage Calibration:** Retain standard calendar years (*in 1964*) inside ordinary biographical prose so historical chapters read effortlessly; deploy `BM / AM` when measuring cross-epochal spans (*"Across the sixty-two years before the Mathocalypse (62 BM to 0 AM)..."*, *"From 2325 BM to 197 BM..."*) and throughout Part IV.

---

## 5. Pre-Lock Four-Point Chapter Audit Gate

Before any drafted `.tex` or `.md` chapter is locked:

1. **Define-Before-Use Check:** Every technical term is glossed plainly on first use.
2. **Stealth Check (Chs. 0-8):** Zero formal $\mathbf{TB}$ notation leaks prematurely.
3. **Single-Home Check:** No multi-paragraph repetition of another chapter's primary case study.
4. **Lexical & Chronology Scan:** Zero banned metaphors/hyperbole; consistent `BM` / `AM` arithmetic.
