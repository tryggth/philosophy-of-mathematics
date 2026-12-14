# Monograph Design 00: Cross-Book Continuity Memo for *Conjecture*

## 1. Purpose & Editorial Guardrails

This memo coordinates cross-book continuity between *Conjecture* and its companion monograph on mathematical theory building (*Theory Building*). Our goal is to ensure that the driving open problems and historical conjectures behind *Theory Building*'s five recurring anchor theories already appear organically inside *Conjecture*, creating a quiet structural bridge between the two books without violating *Conjecture*'s editorial charter:

- **Single-Home Case-Study Discipline:** Each added conjecture is assigned a single primary chapter home in *Conjecture* (with at most a one-sentence callback elsewhere).
- **Plain-English Define-Before-Use:** Every technical term is defined in plain prose on first appearance.
- **Lexical Contract:** Sober, analytical register; architectural, institutional, and archival metaphors only; zero journalistic hyperbole or physics/biological cliches.

---

## 2. Audit of Existing Coverage in *Conjecture*

Two of *Theory Building*'s five anchor families are already load-bearing in *Conjecture* and require **no** new additions:

- **Anchor 4 (Schemes & the Langlands Program):** Already anchored in *Conjecture* Chapter 2 (*Analogies, Classifications, and Margins*) via the **Weil Conjectures (1949)** and Chapter 3 (*Load-Bearing Scaffolding and Productive Failure*) via the **Langlands Program (1967)**.
- **Anchor 5 (Synthetic Differential Geometry & ZFC Set Theory):** Already anchored in *Conjecture* Chapter 4 (*Lists, Names, and the Social Compact*) and Chapter 7 (*Independence, Reframing, and the Morning After*) via **Cantor's Continuum Hypothesis (1878)** and **Paul Cohen's forcing method (1963)**.

---

## 3. Three Surgical Single-Paragraph Insertions for *Conjecture*

### Insertion A — Matroids -> *Conjecture* Chapter 5 (`ch05_disputes_deadlocks.tex`)

- **Target Section:** Section on human-written structural classification proofs that outgrow traditional journal refereeing (alongside Robertson-Seymour and the Classification of Finite Simple Groups).
- **Driving Conjecture:** **Rota's Excluded-Minor Conjecture (1971).**
- **Terms Defined at First Use:** *Matroid* (an abstract finite structure capturing the shared rules of linear independence in matrices and cycle-free forests in graphs), *minor* (a smaller matroid obtained by deleting or contracting elements), *finite-field representability*.
- **Draft Calibration Paragraph:**

> A parallel refereeing bottleneck arose in combinatorics around Gian-Carlo Rota's 1971 Excluded-Minor Conjecture. In 1935, Hassler Whitney introduced *matroids*—abstract finite structures that isolate the shared rules governing linearly independent columns in a matrix and cycle-free edge sets in a network. Smaller matroids obtained by deleting or contracting elements are called *minors*. Rota conjectured that for any fixed finite field of arithmetic, whether a matroid can be realized by matrix columns over that field is determined entirely by the absence of a finite list of forbidden minors. In 2014, after fifteen years of collaboration, Jim Geelen, Bert Gerards, and Geoff Whittle announced a complete proof modeled on the graph-minors project of Neil Robertson and Paul Seymour. More than a decade after that announcement, however, the underlying structural decomposition spans thousands of pages of unfinished manuscripts, leaving a landmark conjecture suspended between specialist conviction and formal publication.

---

### Insertion B — Incidence Algebras -> *Conjecture* Chapter 7 (`ch07_independence_aftermath.tex`)

- **Target Section:** Section contrasting conjectures whose proofs close an isolated census against proofs that build cross-disciplinary trade routes (*"A proved census closes a ledger; a proved bridge opens a trade"*).
- **Driving Conjecture:** **Rota's Characteristic Polynomial / Log-Concavity Conjecture (1970)** (extending Read 1968, refined by Heron 1972 and Welsh 1976).
- **Terms Defined at First Use:** *Partially ordered set*, *incidence algebra* and *Mobius function* (the generalized inclusion-exclusion weights attached to intervals of an order), *characteristic polynomial*, *log-concavity*.
- **Draft Calibration Paragraph:**

> At the 1970 International Congress of Mathematicians, Gian-Carlo Rota posed a conjecture that appeared purely combinatorial yet refused every elementary counting argument for forty-five years. Given any finite geometric lattice or matroid, one can form its *characteristic polynomial* by summing the generalized inclusion-exclusion weights—known as the *Mobius function* of its incidence algebra—across its ranked levels. Rota conjectured that the magnitudes of these polynomial coefficients always rise smoothly to a peak and fall without internal dips, satisfying the inequality $a_{k-1} a_{k+1} \le a_k^2$ known as *log-concavity*. Whenever the combinatorial object happened to arise from an algebraic geometry space, geometers could deduce the inequality from deep positivity laws called the Hodge-Riemann relations; for the vast majority of matroids, however, no corresponding geometric space exists. In 2015, Karim Adiprasito, June Huh, and Eric Katz resolved the conjecture in full by constructing a synthetic algebraic ring directly from combinatorial data and proving that Hodge-Riemann positivity holds even without an underlying geometric space—opening an enduring trade route called combinatorial Hodge theory.

---

### Insertion C — Commutative Banach Algebras & Locales -> *Conjecture* Chapter 7 (`ch07_independence_aftermath.tex`)

- **Target Section:** Section on ZFC independence outside set theory, immediately following Cohen's forcing results on the Continuum Hypothesis.
- **Driving Conjecture:** **Kaplansky's Automatic Continuity Conjecture (1949).**
- **Terms Defined at First Use:** *Banach algebra* (an algebra of functions or operators equipped with a complete norm measuring size and convergence), *algebra homomorphism*, *automatic continuity*.
- **Draft Calibration Paragraph:**

> Independence from the standard Zermelo-Fraenkel axioms with Choice (ZFC) soon crossed from infinite set theory into mainstream functional analysis. In 1949, Irving Kaplansky asked whether every structure-preserving map—or *algebra homomorphism*—from the commutative *Banach algebra* $C(X)$ of continuous complex-valued functions on a compact space $X$ into another Banach algebra must be automatically continuous, meaning that small changes in input functions cannot produce unbounded jumps in output size. For nearly three decades analysts sought either an explicit discontinuous construction or an unconditional proof of continuity. Instead, in 1976 and 1977, H. Garth Dales and Jean Esterle proved that assuming Cantor's Continuum Hypothesis allows one to build discontinuous homomorphisms on every infinite compact space, whereas Robert Solovay and W. Hugh Woodin showed that an alternative set-theoretic axiom compatible with ZFC forces every such homomorphism to be continuous. What looked like a concrete question about continuous functions turned out to hinge on arbitrary set-theoretic choices about pathological points—a deadlock that later encouraged point-free reconstructions of topology in which spaces are defined by lattices of regions rather than sets of points.
