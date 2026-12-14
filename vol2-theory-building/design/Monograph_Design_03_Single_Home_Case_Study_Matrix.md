# Monograph Design 03: Single-Home Case-Study Matrix

## 1. Purpose & Structural Discipline

In an eleven-unit essayistic monograph (~40,000 words), recurring anchor theories give the non-specialist reader durable landmarks across combinatorics, optimization, analysis, arithmetic geometry, and foundations. However, without strict territorial zoning, recurring examples invite repetitive throat-clearing—re-explaining what a locally finite poset, a matroid basis, or a nilpotent element is every two chapters.

To maintain the analytical pacing of *Conjecture*, this matrix enforces the **Single-Home Rule**:

- **One Primary Expository Home (or Two Split-Facet Homes):** Every historical case study, mathematical theory, and `0 AM` formalization milestone is assigned an explicit *Primary Home* where its history, motivating problem, definitions, and structural drama are narrated in full. Where an anchor family spans two distinct scales of architecture (e.g., Gelfand's 1941 Banach algebra spectrum vs. Johnstone's 1981 point-free locales), its facets are cleanly partitioned across two non-overlapping primary homes.
- **The One-Sentence Callback Ceiling:** Outside its Primary Home(s), any reference to a case study is strictly capped at *one sentence* (or a brief subordinate clause) pointing back to an already-established structural feature—never re-deriving definitions, recounting biographical context, or repeating formulas.
- **Stealth-Thesis Guardrail:** Across Prologue through Chapter 8, every case study is narrated purely in our plain-English architectural, institutional, and archival register. The underlying $\mathbf{TB}$ operator assignments recorded in the rightmost column below remain strictly invisible until the trapdoor opens in Chapter 9 (*A Calculus of Sight*).

---

## 2. Master Allocation Matrix: The Five Anchor Cast Families

### Anchor 1: Incidence Algebras & Combinatorial Species
- **Span:** `87 BM` (Ward, 1939) $\to$ `62 BM` (Rota, 1964) $\to$ `56 BM` (Bender–Goldman, 1970) $\to$ `45 BM` (Joyal, 1981) $\to$ `11 BM` (Adiprasito–Huh–Katz, 2015).
- **Cross-Book Link to *Conjecture*:** Rota's Characteristic Polynomial / Log-Concavity Conjecture (`56 BM` / 1970) planted in *Conjecture* Ch. 7.

| Unit | Role | Permitted Scope & Strict Boundary | Hidden $\mathbf{TB}$ Primitive (Held for Ch. 9) |
| :--- | :--- | :--- | :--- |
| Ch. 1 | Introductory Seed | Introduce finite partially ordered sets and interval summation solely to illustrate *carrier signatures*, *dual process/object notation* ($*$ convolution vs. matrix multiplication), and *hidden well-definedness gates* (why infinite intervals fail to converge without local finiteness). **Do not** narrate Ward's lattices or Rota's 1964 pruning yet. | Rich theory tuple $(\mathcal{L}, \Sigma, \Gamma, \mathcal{G}_{\text{gate}})$; local finiteness gate |
| Ch. 3 | **PRIMARY HOME A** | **Full historical exposition:** Morgan Ward's overspecified `87 BM` (1939) lattice-bound Möbius inversion; Gian-Carlo Rota's `62 BM` (1964) *Foundations I* chiseling away lattice meets/joins down to locally finite posets; reifying the zeta ($\zeta$) and Möbius ($\mu$) functions so three scattered counting tricks collapse into $g = f * \zeta \iff f = g * \mu$; pairing with Rota's umbral calculus (`Reify` of index-lowering into linear functionals). | $\mathsf{Prune}$ (lattice $\to$ locally finite poset) + $\mathsf{Reify}$ ($\zeta, \mu$, umbral functionals) |
| Ch. 5 | **PRIMARY HOME B** | **Full historical exposition (The Symmetry Branch):** Why Rota-era Bender–Goldman *Prefabs* (`56 BM` / 1970) stalled by taking isomorphism quotients too early, and how André Joyal's *Combinatorial Species* (`45 BM` / 1981) fixed composition by lifting sets to finite groupoids before passing to generating series. | Non-commutativity of $\mathsf{Reduce}$ (quotient) and $\mathsf{Construct}$; $\mathsf{Categorify}$ |
| Ch. 9 | Thesis Synthesis | One-paragraph formal compilation mapping Rota's `62 BM` move and Joyal's `45 BM` lift onto explicit vertical operators and 2-cell commutator obstructions. | Explicit $\mathbf{TB}$ derivation DAG |
| Epilogue | Closing Echo | One-sentence callback to Rota's "enlightenment" and Möbius inversion sinking into undergraduate notation. | $\mathcal{J}_{\text{TB}}$ compression equilibrium |

### Anchor 2: Matroids & Submodular Optimization
- **Span:** `91 BM` (Whitney, 1935) $\to$ `55 BM` (Edmonds, 1971; Rota's Excluded-Minor Conjecture) $\to$ `12 BM` (Geelen–Gerards–Whittle, 2014).
- **Cross-Book Link to *Conjecture*:** Rota's Excluded-Minor Conjecture (`55 BM` / 1971) planted in *Conjecture* Ch. 5.

| Unit | Role | Permitted Scope & Strict Boundary | Hidden $\mathbf{TB}$ Primitive (Held for Ch. 9) |
| :--- | :--- | :--- | :--- |
| Ch. 2 | **PRIMARY HOME A** | **Full structural exposition:** Hassler Whitney's `91 BM` (1935) abstraction unifying linear independence and cycle/forest graph theory; the convergence of twelve+ independent entrances (bases, circuits, rank, closure, flats, hyperplanes, etc.); the *centipede test*—showing what happens the instant the basis-exchange axiom is weakened (twelve entrances collapse into one); matroid duality ($M^*$). **Hold Edmonds's greedy algorithm for Ch. 4.** | $\Gamma_2$-essential cryptomorphisms ($\kappa_{\text{ess}}$); Dalmatian countermodels ($\mathcal{M}_-$); anti-centipede drop in $\mathcal{J}_{\text{TB}}$ |
| Ch. 4 | **PRIMARY HOME B** | **Full algorithmic exposition:** Jack Edmonds's `55 BM` (1971) reverse-engineering of matroid axioms as the *exact domain of validity* where the greedy algorithm optimizes every positive weight function—contrasting "axioms extracted from working algorithms" with arbitrary rule-inventing. Brief nod to Geelen–Gerards–Whittle (`12 BM`) on how minor-closed structural theorems outgrow human refereeing. | $\mathsf{AntiUnify}_{\text{spec}}$ / algorithmic precondition extraction ($\Gamma_1 \leftrightarrow \mathcal{A}_{\text{alg}}$) |
| Ch. 9 | Thesis Synthesis | Formalizing *why* matroids represent a local maximum of mathematical fertility: high $\lvert\kappa_{\text{ess}}\rvert$ paired with tight Dalmatian witnesses ($\mathcal{M}_-$) along every axiom boundary. | Variational optimality of $\mathcal{J}_{\text{TB}}$ |

### Anchor 3: Commutative Banach Algebras & Point-Free Locales
- **Span:** `94 BM` (Wiener, 1932) $\to$ `85 BM` (Gelfand, 1941) $\to$ `77 BM` (Kaplansky, 1949) $\to$ `50–45 BM` (Dales–Esterle, 1976; Johnstone, 1981).
- **Cross-Book Link to *Conjecture*:** Kaplansky's Automatic Continuity Conjecture (`77 BM` / 1949) and its ZFC independence planted in *Conjecture* Ch. 7.

| Unit | Role | Permitted Scope & Strict Boundary | Hidden $\mathbf{TB}$ Primitive (Held for Ch. 9) |
| :--- | :--- | :--- | :--- |
| Ch. 3 | **PRIMARY HOME A** | **Full analytic exposition:** Norbert Wiener's `94 BM` (1932) hard Fourier-series lemma on non-vanishing $1/f$ via classical estimates vs. Israel Gelfand's `85 BM` (1941) construction of the maximal ideal space, turning a multi-page analytical grind into a five-line inspection of characters. | $\mathsf{Construct}$ + $\mathsf{Reify}$ (maximal ideals as spatial points) + outbound `View` |
| Ch. 7 | **PRIMARY HOME B** | **Full foundational exposition:** When points become liabilities—Kaplansky's Automatic Continuity independence deadlock (`50 BM` / 1976) and Tychonoff's reliance on the Axiom of Choice; Peter Johnstone's *Pointless Topology / Locales* (`45 BM` / 1981) dropping points to keep open-set lattices constructive, and measuring what constructive compactness buys across toposes. | $\mathsf{Prune}$ of spatial points + ambient doctrine shift ($\mathcal{L}_{\text{ZFC}} \to \mathcal{L}_{\text{Loc}/\text{Topos}}$) |
| Ch. 9 | Thesis Synthesis | One-sentence callback contrasting Gelfand's *addition* of ideal points (Ch. 3) with Johnstone's *eviction* of points (Ch. 7) as dual optima under changing ambient constraints. | Doctrine-indexed $\mathcal{J}_{\text{TB}}(\mathcal{L})$ |

### Anchor 4: Schemes, Motives & the Langlands Bridge
- **Span:** `77 BM` (Weil, 1949) $\to$ `66 BM` (Grothendieck EGA/SGA, 1960) $\to$ `59 BM` (Langlands, 1967) $\to$ `53 BM` (Deligne, 1973) $\to$ `0 AM` (Geometric/Arithmetic Langlands frontiers).
- **Cross-Book Link to *Conjecture*:** Weil Conjectures and Langlands Program already anchor *Conjecture* Chs. 2–3.

| Unit | Role | Permitted Scope & Strict Boundary | Hidden $\mathbf{TB}$ Primitive (Held for Ch. 9) |
| :--- | :--- | :--- | :--- |
| Ch. 2 | Bridge Seed | Brief structural contrast (max 1 paragraph) introducing *clean outbound bridges* vs. insular theories, using modular forms / Galois representations strictly as a preview of cross-border trade without unpacking schemes or dual groups. | Horizontal morphism preview (`BimoduleSpan`) |
| Ch. 6 | **PRIMARY HOME A** | **Full architectural exposition (Grothendieck):** Why classical varieties blinded geometry to arithmetic multiplicity; *un-barring* nilpotent "errors" ($x^2 = 0$) in commutative rings; shifting from isolated spaces to *relative morphisms* over $\operatorname{Spec}(\mathbb{Z})$; replacing Zariski open sets with étale coverings; hitting the boundary between verified cathedrals (schemes/étale cohomology) and *conjectural shells* (Grothendieck's pure motives resting on the unproved Standard Conjectures). | Monster-unbarring + $\mathsf{Relativize}$ ($/\operatorname{Spec}\mathbb{Z}$) + conjectural well-definedness gate ($\mathcal{G}_{\text{gate}}$ unverified) |
| Ch. 7 | **PRIMARY HOME B** | **Full cross-jurisdiction exposition (Langlands):** How Robert Langlands (`59 BM` / 1967) bridged automorphic analysis and Galois arithmetic—highlighting the crucial escape from $\mathrm{GL}_n$'s accidental self-duality (${}^L\mathrm{GL}_n \cong \mathrm{GL}_n(\mathbb{C})$) to the Langlands dual group ${}^L G$, where hidden symmetry only appears once an accidental coincidence is broken. | Horizontal `BimoduleSpan` + symmetry-unfolding via $\mathsf{AntiUnify}_{\text{spec}}$ ($G \neq {}^L G$) |
| Ch. 9 | Thesis Synthesis | One-sentence callback distinguishing verified vertical towers (`Relativize`) from horizontal `BimoduleSpan` bridges and unverified conjectural gates. | Double-category square in $\mathbf{TB}$ |

### Anchor 5: Synthetic Differential Geometry (SDG) & ZFC Set Theory
- **Span:** `118 BM` (Zermelo, 1908) $\to$ `62 BM` (Lawvere's ETCS, 1964) $\to$ `47–45 BM` (Kock / Dubuc, 1979–1981).
- **Cross-Book Link to *Conjecture*:** Continuum Hypothesis and independence already anchor *Conjecture* Chs. 4 & 7.

| Unit | Role | Permitted Scope & Strict Boundary | Hidden $\mathbf{TB}$ Primitive (Held for Ch. 9) |
| :--- | :--- | :--- | :--- |
| Ch. 1 | Encapsulation Seed | Use ZFC's Kuratowski/von Neumann encoding leak ($1 \in 2$, $\emptyset \in \{\emptyset\}$) vs. structuralist interfaces (2 paragraphs max) to show why working mathematicians treat theories through *typed interfaces* rather than raw set-membership accidents. | Signature encapsulation vs. untyped implementation leak |
| Ch. 7 | **PRIMARY HOME** | **Full ambient-eviction exposition:** The 300-year dream of nilpotent infinitesimals ($d^2 = 0$) where every curve is locally straight (Kock–Lawvere axiom); why classical logic forces $d = 0$ via the Law of Excluded Middle; *evicting the landlord* by moving into a smooth topos (Dubuc's well-adapted models, `47 BM`); calculating the exact *border customs tariff* required to export synthetic proofs back to classical smooth manifolds and PDEs; contrasting ZFC's universal encoding warehouse with Lawvere's structural set theory (ETCS). | Base-change along $\pi: \mathbf{TB} \twoheadrightarrow \mathsf{Doc}$ ($\mathcal{L}_{\text{Class}} \to \mathcal{L}_{\text{Int}}$) + border transfer tax ($\mathcal{C}_{\text{transfer}}$) |
| Ch. 9 | Thesis Synthesis | Formalizing border tariffs ($\mathcal{C}_{\text{transfer}}$) in the net-action ledger: why evicting Excluded Middle is profitable inside differential geometry yet costly across classical analytical borders. | $\mathcal{C}_{\text{transfer}}$ penalty term in $\mathcal{J}_{\text{TB}}$ |

---

## 3. Secondary Supporting Vignettes & `0 AM` Case Studies (Strictly Single-Home)

To prevent secondary historical or contemporary examples from drifting across chapters, each supporting case study belongs exclusively to a single chapter:

| Supporting Case Study | Exclusive Home | Specific Analytical Duty in That Unit |
| :--- | :--- | :--- |
| **The Four-Census Demography** (2,200-yr Euclidean baseline; MSC2020's 6,022 leaves; *Mathlib*'s 1,000+ typeclasses & mixin refactor; AFP/Mizar power laws; Tao's `1 BM` / 2025 magma census of 1,415 theories vs. `<24` inhabited) | Prologue | Establish empirical gravity and the extreme selectivity of human theory-building; introduce `BM` / `AM` (*Before / After Mathocalypse*) dating. (Ch. 2 & Ch. 9 may make 1-sentence callbacks to the magma desert.) |
| **Groups vs. Semigroups / Magmas ("Centipede Mathematics")** | Chapter 2 | Illustrate Saunders Mac Lane's "right generality" and why stripping inverses/associativity destroys canonical representations and normal-subgroup quotients. |
| **Cauchy's Continuity Error, Seidel's Uniform Convergence (`179 BM` / 1847), Euler's Polyhedra ($V - E + F = 2$), and Poincaré's Homology** | Chapter 4 | Contrast Lakatosian *monster-barring* (banning pathological series or star-polyhedra by decree) with *lemma-incorporation* (discovering uniform convergence and homology). |
| **Reynolds & O'Hearn's Separation Logic (`25 BM` / 2001)** | Chapter 4 | Pair with Edmonds's matroids as a modern computer-science exemplar of extracting a new logical connective ($P * Q$, separating conjunction) from an algorithmic frame rule. |
| **Grothendieck's $K_0$ Group Completion vs. the Eilenberg–Mazur Infinite Swindle (`67 BM` / 1959) & Russell's Paradox (`125 BM` / 1901)** | Chapter 5 | Demonstrate why universal completions collapse to $0 = 1$ or inconsistency unless guarded by finiteness gates (finitely generated projectives; stratified universes). |
| **Weierstrass/$\epsilon$-$\delta$ Rigorization vs. Robinson's Nonstandard Analysis (`66 BM`–`60 BM` / 1960–1966)** | Chapter 7 | Brief contrast (2 paragraphs) against SDG: keeping classical Excluded Middle via ultrafilters at the cost of non-constructive existence vs. SDG's eviction of Excluded Middle. |
| **The `0 AM` Formalization Quarry** (13M-line FLT milestone; 17M-line $\to$ 76k-line machine proof compression; *Mathlib* unused-hypothesis linter audits; DeMillo–Lipton's Nov `0 AM` "Industrialization of Noise" critique; the convex-hull vs. semigroup debate) | Chapter 8 | Diagnose the decoupling of formal verification from human comprehension, framing incompressible knots in machine proofs as quarry markers for missing concepts. |
| **Automated Theory Excavation** ($\mathsf{Blend}_{3/2}$, Collatz/3-adic dynamical shells, machine-proposed intermediate typeclasses) | Chapter 9 | Concrete post-`0 AM` forecast showing how human-AI teams apply the explicit grammar of theory-building once deduction is cheap. |
| **Arabic Positional Numerals, Viète/Descartes Symbolic Algebra, & Leibniz's $dy/dx$ Notation** | Epilogue | Illustrate Whitehead's law and *The Disappearing Scaffold*: yesterday's foundational theoretical architectures become today's effortless elementary syntax. |

---

## 4. Pre-Drafting Continuity Audit Checklist

Before any chapter manuscript is marked locked, run this three-point check against the matrix above:

1. **Zero Re-Introduction:** Does this chapter re-define a mathematical object whose Primary Home occurred earlier? *(If yes, cut the definition to a single-clause reminder.)*
2. **Zero Premature Spoiler:** Does an early chapter (Prologue–Ch. 2) steal historical drama assigned to Ch. 3–Ch. 7 (e.g., explaining Ward's 1939 lattice paper in Ch. 1 instead of Ch. 3, or Edmonds's greedy theorem in Ch. 2 instead of Ch. 4)? *(If yes, trim to the structural boundary specified in Section 2.)*
3. **Zero Jargon Leak Before Chapter 9:** Does any sentence prior to Ch. 9 expose internal $\mathbf{TB}$ nomenclature (*double category*, *cryptomorphism count*, *Dalmatian model*, $\mathsf{Blend}_{3/2}$, *transfer tax functional*) instead of its plain-English architectural counterpart? *(If yes, translate back into the Style Sheet register from Monograph Design 02.)*
