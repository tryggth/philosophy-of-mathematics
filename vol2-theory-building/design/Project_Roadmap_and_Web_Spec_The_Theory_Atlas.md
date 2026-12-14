# Project Roadmap & Web Spec: *The Theory Atlas*

## 1. Master Project TODO List

- **[DONE] Design Suite Initialization:** Lock *Monograph Design 00-02*, *Technical Reference 01*, and *The Theory Atlas* web specification.
- **[TODO 1 — Cross-Book Patch]:** Apply the three surgical single-paragraph conjecture insertions from *Monograph Design 00* into *Conjecture* Chapters 5 and 7 (*Rota Excluded-Minor*, *Rota Log-Concavity*, *Kaplansky Automatic Continuity*).
- **[TODO 2 — Monograph Design 03 (Single-Home Matrix)]:** Map every historical episode, counterexample, and anchor-theory appearance across Prologue-Epilogue so no case study repeats across chapters.
- **[TODO 3 — Draft Prologue (`ch00_prologue.tex`)]:** Write *After the Proof* (~2,500 words) weaving together the five demographic censuses and introducing the `BM` / `AM` chronology.
- **[TODO 4 — Companion Website (*The Theory Atlas*)]:** Build an interactive web registry where Antigravity indexes all known mathematical theories, records their complete `CE` + `BM`/`AM` intellectual histories, and compiles every historical milestone onto formal operators, horizontal bridges, and 2-cells in $\mathbf{TB}$.

---

## 2. *The Theory Atlas* — Product Vision & Three-Layer Architecture

*The Theory Atlas* serves both as the public digital companion to *Theory Building* and as an empirical testbed verifying that the formal calculus $\mathbf{TB}$ compiles real mathematical history without ad hoc escape hatches.

### Layer 1: Universal Theory Census & Inspector
- **Ingestion Sources:**
  - Deep curated profiles for the 5 monograph anchor families and their historical precursors/descendants (~40 rich nodes in Phase 1).
  - Automated structural import from *Lean 4 Mathlib* (1,000+ typeclasses & coercion/instance DAG), *Isabelle afp-2026* (600+ entries), *Tao's Equational Theories Graph* (1,415 magma equivalence classes with inhabited vs. uninhabited overlay), *MSC2020* (6,022 leaf specialties), and *nLab*.
- **Per-Theory Inspector Card:** Displays ambient logic $\mathcal{L}$, signature $\Sigma$, stratified axioms ($\Gamma_0, \Gamma_1, \Gamma_2$), well-definedness gates $\mathcal{G}_{\text{gate}}$, interactive Cryptomorphic Entrance Wheel ($\kappa_{\text{ess}}$), canonical algorithms $\mathcal{A}_{\text{proc}}$, anchor models $\mathcal{M}_+$, and *Dalmatian Countermodel Matrix* $\mathcal{M}_-$ (clicking any axiom highlights the exact countermodel that survives when that axiom is removed).

### Layer 2: Dual-Calendar Historical Chronicle (`CE` + `BM`/`AM`)
Every theory features a complete, source-cited historical timeline toggleable between standard calendar dates (`1964 CE`) and Mathocalypse coordinates (`62 BM`, `0 AM`), linking precursor papers, motivating conjectures (cross-linked to *Conjecture*), refuting counterexamples, and modern formalizations.

### Layer 3: Formal $\mathbf{TB}$ History Compiler (Interactive Derivation DAG)
- **The Killer Feature:** Every historical event on a theory's timeline is bound to an explicit typed morphism or 2-cell in $\mathbf{TB}$:
  - Vertical nodes color-coded by operator (`Construct`, `Reify`, `Prune`, `AntiUnify_spec`, `Blend_3/2`, `Reduce`, `Complete`, `Relativize`, `Categorify`).
  - Horizontal edges for `View`, `Dualize`, `BimoduleSpan`, and `DoctrineShift` (displaying the exact border transfer tax $\mathcal{C}_{\text{transfer}}$).
  - Red dashed forks showing historical dead ends (`MonsterBar` decrees, premature quotients, unguarded swindles) paired with the green 2-cell reformation (`LemmaIncorp`, `Categorify`, finiteness guardrails) that resolved them.
  - Live $\mathcal{J}_{\text{TB}}$ sensitivity slider showing why removing a superfluous assumption raises net action while centipede axiom-deletion collapses $\kappa_{\text{ess}}$.

---

## 3. Canonical Data Schema for Antigravity (`TypeScript` / `JSON`)

```typescript
export type TBOperatorType =
  | "Construct"
  | "Reify"
  | "Prune"
  | "AntiUnify_spec"
  | "Blend_3_2"
  | "Reduce"
  | "Complete"
  | "Relativize"
  | "Categorify"
  | "View"
  | "Dualize"
  | "BimoduleSpan"
  | "DoctrineShift"
  | "MonsterBar"
  | "LemmaIncorp"
  | "CommutatorObstruction2Cell";

export interface DualDate {
  ceYear: number;          // Negative for BCE (e.g., -300 for 300 BCE)
  eraLabel: string;        // e.g., "62 BM", "0 AM", "2325 BM"
  displayCE: string;       // e.g., "1964 CE"
}

export interface CryptomorphicChart {
  id: string;
  name: string;            // e.g., "Basis Exchange Presentation", "Greedy Rank Presentation"
  primitiveSignature: string[];
  coreAxioms: string[];
  factorsThroughGamma2: boolean;
}

export interface DalmatianCountermodel {
  droppedAxiomId: string;
  modelName: string;       // e.g., "Directed Graph with Cycles (drops antisymmetry/local finiteness)"
  brokenGamma2Theorems: string[];
  survivingEntrances: number;
}

export interface TheoryNode {
  id: string;              // e.g., "incidence-algebra-lfp"
  title: string;
  msc2020Codes: string[];
  mathlibIdentifiers: string[];
  doctrine: "Equational" | "Coherent" | "IHOL_Topos" | "ZFC" | "HoTT";
  signatureSummary: string;
  gates: string[];         // G_gate proof obligations
  gamma1Axioms: { id: string; statement: string }[];
  gamma2Theorems: string[];
  cryptomorphicAtlas: CryptomorphicChart[];
  kappaEss: number;
  algorithms: string[];
  anchorModelsPlus: string[];
  dalmatianModelsMinus: DalmatianCountermodel[];
}

export interface HistoricalTBEvent {
  eventId: string;
  date: DualDate;
  actors: string[];
  citation: string;
  narrativeSummary: string; // Plain-English prose adhering to Monograph Design 02
  tbBinding: {
    operator: TBOperatorType;
    sourceTheoryIds: string[];
    targetTheoryId: string;
    dischargedGates?: string[];
    prunedHypotheses?: string[];
    reifiedObjects?: string[];
    transferTaxNote?: string;
    deltaKappaEss?: [number, number];
  };
}
```

---

## 4. Seed Worked Compilation: Incidence Algebras (`incidence-algebra-lfp`)

- **1832 CE (194 BM) — August Ferdinand Mobius:** Classical arithmetic inversion on positive integers under divisibility $(\mathbb{Z}_{\ge 1}, \mid)$ [Concrete precursor instance].
- **1935-1939 CE (91 BM - 87 BM) — Weisner, Hall, and Morgan Ward:** Generalization of Mobius functions to Dedekind structures and lattices [`AntiUnify_spec` over $(\mathbb{Z}_{\ge 1}, \mid)$ and subgroup lattices, carrying superfluous meet/join lattice axioms].
- **1964 CE (62 BM) — Gian-Carlo Rota (Foundations I):**
  - `Prune`: Strips global lattice meets/joins down to a *locally finite partially ordered set* $P$ (discharging $\mathcal{G}_{\text{gate}} : |[x,y]| < \infty$).
  - `Construct`: Forms convolution algebra $I(P, k)$ with $(f * g)(x,y) = \sum_{x \le z \le y} f(x,z)g(z,y)$.
  - `Reify`: Promotes summation $\sum_{x \le z \le y}$ into the internal unit-step element $\zeta(x,y) = 1$, turning Mobius inversion into two-sided inverse $\mu = \zeta^{-1}$ via associativity $(f * \zeta) * \mu = f * (\zeta * \mu) = f * \delta = f$.
- **1970 CE (56 BM) — Bender & Goldman (Prefabs) vs. Rota (ICM Nice):** Attempted quotient-level generating function assembly hits `CommutatorObstruction2Cell` (premature symmetry erasure); simultaneously Rota poses the *Log-Concavity Conjecture* on characteristic polynomials.
- **1979 CE (47 BM) — S. A. Joni & G.-C. Rota (Coalgebras and Bialgebras in Combinatorics):** `Dualize`: Contravariantly dualizes incidence convolution into comultiplication $\Delta[x,y] = \sum_{x \le z \le y} [x,z] \otimes [z,y]$ (foreshadowing Connes-Kreimer renormalization Hopf algebras in `28 BM`).
- **1981 CE (45 BM) — Andre Joyal (Une theorie combinatoire des series formelles):** `Categorify`: Replaces isomorphism-class quotients with functorial species $\mathbb{B} \to \mathsf{FinSet}$, resolving the Prefab 2-cell obstruction cleanly.
- **2015 CE (11 BM) — Karim Adiprasito, June Huh, and Eric Katz:** `BimoduleSpan / Synthetic Chow Ring`: Builds combinatorial Hodge theory for arbitrary matroid Chow rings, proving Rota's `56 BM` Log-Concavity Conjecture without an ambient algebraic variety.
