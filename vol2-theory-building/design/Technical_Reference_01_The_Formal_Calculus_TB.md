# Technical Reference 01: The Formal Calculus $\mathbf{TB}$

> **Confidentiality / Exposition Note:** This document specifies the formal mathematical meta-theory underlying *Theory Building* and powering *The Theory Atlas* companion platform. In the monograph prose, these formal symbols remain strictly subterranean through Chapter 8 and are unveiled at a high conceptual level in Chapter 9 (*A Calculus of Sight*).

---

## 1. Fibrational Double-Category Architecture

Theory building takes place in a framed double category fibered over ambient logical doctrines:

$$\pi : \mathbf{TB} \twoheadrightarrow \mathsf{Doc}$$

- **Base Category $\mathsf{Doc}$:** Ambient logical doctrines $\mathcal{L}$ (e.g., equational/algebraic logic, coherent/geometric logic, intuitionistic higher-order topos logic $\mathcal{L}_{\text{IHOL}}$, classical ZFC set theory $\mathcal{L}_{\text{ZFC}}$, dependent/homotopy type theory $\mathcal{L}_{\text{HoTT}}$).
- **0-Cells (Objects):** Rich mathematical theories $\mathbb{T}$.
- **Vertical 1-Morphisms ($\mathbb{T} \to_v \mathbb{T}'$):** Developmental theory-building operators (construction, abstraction, pruning, completion, categorification).
- **Horizontal 1-Morphisms ($\mathbb{T}_1 \nrightarrow \mathbb{T}_2$):** Cross-theory interpretations, dualities, bimodule spans, and doctrine shifts.
- **2-Cells ($\Theta : (F_2 \circ_v F_1) \Rightarrow (G_2 \circ_v G_1)$):** Natural comparisons, refactorings, and *commutator obstructions* witnessing when two developmental orders fail to commute (e.g., quotienting before vs. after monoidal product).

---

## 2. Anatomy of a Rich Theory Object $\mathbb{T}$

Unlike Tarski's unstructured deductive closure $\operatorname{Cn}(\Gamma)$, an object of $\mathbf{TB}$ is a 7-tuple:

$$\mathbb{T} = \bigl(\mathcal{L},\; \Sigma,\; \Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2,\; \mathcal{G}_{\text{gate}},\; \mathcal{K}_{\text{atlas}},\; \mathcal{A}_{\text{proc}},\; \mathcal{M}_+ \sqcup \mathcal{M}_-\bigr)$$

- **$\mathcal{L} \in \mathsf{Doc}$:** Ambient logical doctrine and equality discipline.
- **$\Sigma$:** Multi-sorted type/carrier signature and notation bindings (supporting process-object duality, e.g., $f * \zeta$).
- **Stratified Laws ($\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$):**
  - $\Gamma_0$: Structural typing and definitional bookkeeping axioms.
  - $\Gamma_1$: Core operational/equational axioms (e.g., basis exchange, local finiteness, nilpotency $d^2 = 0$).
  - $\Gamma_2$: Emergent non-trivial theorem stratum ($\Gamma_0, \Gamma_1 \vdash_{\mathcal{L}} \Gamma_2$ with super-linear proof compression relative to raw syntax).
- **$\mathcal{G}_{\text{gate}}$ (Well-Definedness Gates):** Proof obligations required before operations in $\Sigma$ type-check (e.g., finiteness of $[x,y]$ making convolution $(f*g)(x,y) = \sum_{x \le z \le y} f(x,z)g(z,y)$ finite without topology; representative-independence on quotients).
- **$\mathcal{K}_{\text{atlas}}$ & $\kappa_{\text{ess}}(\mathbb{T})$ (Essential Cryptomorphic Atlas):** Equivalence classes of presentations $\{(\Sigma_i, \Gamma_{1,i})\}$ modulo syntactic renaming ($\alpha$-equivalence and trivial De Morgan/complement duals) whose mutual equivalence proofs factor genuinely through $\Gamma_2$. The integer invariant $\kappa_{\text{ess}}(\mathbb{T}) = \lvert \mathcal{K}_{\text{atlas}} / \sim_{\Gamma_0} \rvert$ measures *load-bearing entrances* (e.g., $\kappa_{\text{ess}}(\text{Matroid}) \ge 12$, dropping to $\kappa_{\text{ess}} = 1$ when exchange is deleted).
- **$\mathcal{A}_{\text{proc}}$ (Canonical Algorithmic Suite):** Native computational procedures validated by $\Gamma_1 \cup \Gamma_2$ (Möbius recursion, greedy optimization, sheafification, Gröbner reduction).
- **$\mathcal{M}_+ \sqcup \mathcal{M}_-$ (Polar Witness Suite):**
  - $\mathcal{M}_+$: Non-isomorphic anchor models spanning distinct mathematical domains.
  - $\mathcal{M}_-$: Dalmatian boundary countermodels—for each axiom $\gamma \in \Gamma_1$, an explicit model $M_\gamma \models (\Gamma_1 \setminus \{\gamma\}) \cup \{\neg \gamma\}$ witnessing strict irredundancy and blocking $\Gamma_2$.

---

## 3. The Nine Vertical Theory-Building Operators

1. **$\mathsf{Construct}(\mathbb{T}, \phi, \sim)$:** Forms internal subobjects, quotients, convolution rings, or ideal spectra subject to discharging $\mathcal{G}_{\text{gate}}$ (e.g., $\operatorname{MaxSpec}(A)$ in Gelfand theory; $I(P)$ over a locally finite poset).
2. **$\mathsf{Reify}(\mathbb{T}, \mathcal{P})$:** Defunctionalizes a recurring meta-level operation or proof pattern $\mathcal{P}$ into a first-class carrier element or internal hom (e.g., $\sum_{x \le y}$ becomes $\zeta \in I(P)$; umbral index-lowering $a_n \leftrightarrow x^n$ becomes a linear functional $L \in k[x]^*$).
3. **$\mathsf{Prune}(\mathbb{T}, \pi \vdash \varphi)$:** Dependency-core extraction (proof-mining) along target theorem proofs $\pi$, deleting every hypothesis in $\Gamma_1$ unused by $\mathcal{G}_{\text{gate}}$ or $\pi$ (e.g., Ward's Dedekind lattices $\to$ Rota's locally finite posets; spatial points $\to$ locales for constructive Tychonoff).
4. **$\mathsf{AntiUnify}_{\text{spec}}(\mathbb{T}_1, \dots, \mathbb{T}_k)$:** Higher-order relational anti-unification extracting the tightest common theory of heterogeneous concrete domains while preserving $\kappa_{\text{ess}} > 1$ (e.g., matrix column independence + graphic forests $\to$ Whitney's Matroids).
5. **$\mathsf{Blend}_{3/2}(\mathbb{T}_1 \leftarrow \mathbb{T}_0 \rightarrow \mathbb{T}_2)$:** Partial colimit / pushout amalgamating two theories across a shared middle signature $\mathbb{T}_0$, gated by non-collapse ($\mathcal{M}_+ \neq \emptyset$) and compatibility laws (e.g., Banach spaces + commutative rings $\to$ Commutative Banach Algebras).
6. **$\mathsf{Reduce}(\alpha \in \mathcal{A}_{\text{proc}})$:** Inverse operational synthesis—computes the weakest axiomatic precondition $\Gamma_1$ under which algorithm $\alpha$ is universally sound and optimal (e.g., Edmonds: greedy optimality for all positive weights $\iff$ matroid axioms; O'Hearn–Reynolds: local Frame Rule soundness $\iff$ Separation Logic $*$).
7. **$\mathsf{Complete}_{\mathcal{F}}(\mathbb{T})$:** Adjoins formal inverses, limits/colimits, or group completions *restricted to a finiteness/size guardrail $\mathcal{F}$* so universal absorption cannot annihilate the theory (e.g., Grothendieck $K_0$ restricted to *finitely generated* projectives to block the Eilenberg–Mazur swindle $P \oplus \bigoplus_\infty P \cong \bigoplus_\infty P \implies [P]=0$).
8. **$\mathsf{Relativize}(\mathbb{T}, S)$:** Slice shift $\mathbb{T} \mapsto \mathbb{T}/S$ turning absolute objects into morphisms $X \to S$ so properties (smoothness, properness, base change $X \times_S S'$) become fibral invariants (Grothendieck schemes over $\operatorname{Spec}(\mathbb{Z})$).
9. **$\mathsf{Categorify}(\mathbb{T})$:** Lifts propositional equality ($=$) and premature set quotients to coherent isomorphism ($\simeq$) in groupoids/stacks before applying monoidal operations (e.g., Bender–Goldman Prefabs $\to$ Joyal's combinatorial species $\mathbb{B} \to \mathsf{FinSet}$; schemes $\to$ algebraic stacks).

---

## 4. Horizontal Bridges, Counterexample Repairs & 2-Cell Obstructions

### Horizontal 1-Morphisms
- **$\mathsf{View} : \mathbb{T}_1 \to \mathbb{T}_2$:** Signature/axiom-preserving interpretation transporting $\Gamma_2$ theorems for free.
- **$\mathsf{Dualize} : \mathbb{T}_1 \simeq \mathbb{T}_2^{\mathrm{op}}$:** Contravariant equivalence (Stone, Gelfand, Pontryagin, Joni–Rota incidence coalgebras).
- **$\mathsf{BimoduleSpan} : \mathbb{T}_1 \leftarrow \mathcal{B} \rightarrow \mathbb{T}_2$:** Correspondences linking incommensurable worlds via dualizing objects or $L$-groups (Langlands automorphic–Galois correspondence after replacing $\mathrm{GL}_n$ with $G \leftrightarrow {}^L G$).
- **$\Delta_{\mathcal{L} \to \mathcal{L}'}$ (*Doctrine Shift & Transfer Tax*):** Changing ambient logic (e.g., classical manifolds $\hookrightarrow$ well-adapted smooth topos $\mathcal{E}$ in SDG) incurs a measurable *transfer tax* $\mathcal{C}_{\text{transfer}}(\varphi)$ characterizing which syntactic shape of sentences (e.g., geometric implications, $\Pi^0_2$ bounds) descend back across the border without Excluded Middle.

### Lakatosian Repair Bifurcation (When $M_{\text{bad}} \models \Gamma_1 \land \neg \varphi$)
- **Degenerate $\mathsf{MonsterBar}$:** Appends $\neg \psi_{M_{\text{bad}}}$ directly to $\Gamma_1$, shrinking $\mathcal{M}_+$ while adding zero new $\Gamma_2$ compression or $\kappa_{\text{ess}}$.
- **Generative $\mathsf{LemmaIncorp}$ (Reformation):** Runs $\mathsf{Prune}$ on the broken sub-lemma + $\mathsf{Reify}$ on the hidden uniformity/boundary defect ($\mathsf{LemmaIncorp} = \mathsf{Reify} \circ \mathsf{Prune}$), birthing a deeper theory (Cauchy's false sum-of-continuous-functions proof $\to$ Seidel/Weierstrass uniform convergence; Euler's $V - E + F = 2$ $\to$ Poincaré homology; Zariski failure of implicit function theorem $\to$ Grothendieck étale topology).

### Canonical Non-Commuting 2-Cell
$$\Theta : \pi_0(F \cdot G) \;\Longrightarrow\; \pi_0(F) \cdot_{\text{quot}} \pi_0(G), \qquad \pi_0(F \cdot G) \not\cong \pi_0(F) \cdot_{\text{quot}} \pi_0(G)$$

Decategorifying (taking isomorphism classes $\pi_0$) *before* monoidal Day convolution destroys automorphism stabilizers ($\lvert\operatorname{Aut}(x)\rvert$), forcing ad hoc synthesis rules in Prefabs (`1970 CE` / `56 BM`) that vanish once $\mathsf{Categorify}$ precedes convolution in Joyal Species (`1981 CE` / `45 BM`).

---

## 5. Variational Selection Functional $\mathcal{J}_{\text{TB}}$ (The Anti-Centipede Law)

Why are `<2%` of syntactically valid axiom systems inhabited while fertile theories sit on knife-edge boundaries? Define the net structural action (with positive domain weights $\alpha, \beta, \gamma, \lambda, \mu > 0$):

$$\mathcal{J}_{\text{TB}}(\mathbb{T}) = \alpha \cdot \operatorname{Comp}(\Gamma_2 \mid \Gamma_1) + \beta \cdot \log \kappa_{\text{ess}}(\mathbb{T}) + \gamma \cdot \operatorname{Sharp}(\mathcal{M}_+, \mathcal{M}_-) - \lambda \cdot \operatorname{Cost}(\Sigma, \Gamma_1, \mathcal{G}_{\text{gate}}) - \mu \cdot \mathcal{C}_{\text{transfer}}(\mathcal{L})$$

- **Pruning Superfluous Structure ($\Delta \mathcal{J}_{\text{TB}} > 0$):** Rota's move from lattices to locally finite posets drops $\operatorname{Cost}(\Sigma, \Gamma_1)$ and expands $\mathcal{M}_+$ while preserving $\operatorname{Comp}(\Gamma_2 \mid \Gamma_1)$.
- **Centipede Mathematics ($\Delta \mathcal{J}_{\text{TB}} \ll 0$):** Deleting a load-bearing axiom (such as matroid exchange) slightly lowers $\operatorname{Cost}(\Gamma_1)$ by 1 bit, but collapses $\log \kappa_{\text{ess}}$ ($\log 12 \to \log 1 = 0$) and destroys $\Gamma_2$ compression. Fertile mathematical theories are strict local maxima (critical ridges) of $\mathcal{J}_{\text{TB}}$.
