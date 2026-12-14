# Goldfish Pass M3 — Technical, Mathematical & Documentary Audit Report
**Scope:** Part III — Chapter 6 (*Counterexamples and the Treachery of Small Numbers*, `conjecture_collated.tex` lines 2965–3482), Chapter 7 (*Independence, Reframing, and the Morning After*, lines 3483–4015), and cited entries in `references.tex` (lines 5093–6042).  
**Temporal Anchor:** December 2026 (2025–2026 events audited as contemporary history).

---

## Executive Summary

| Severity | Count | Key Issues |
|---|---:|---|
| **CRITICAL** | 5 | Offset $\operatorname{Li}(x)$ falsity at $x\in\{2,3,4,5,7\}$ + $10^{19}$ misattribution; Odlyzko–te Riele $y_0$ "$10^{65}$ digits" (exponential error) + hardware swap; Hedetniemi unproved "bounded away from zero" ratio + chronology/inverted ceiling; Keller graph $G_{d,s}$ vertex count $s^d$ vs. $(2s)^d$; Whitehead's problem conflation of light vs. $\kappa$-condensed/strongly compact cardinals + "constructive" misnomer. |
| **MAJOR** | 7 | "Ottokar Keller" instead of Ott-Heinrich Keller (text + bib); Greenfeld–Lev (2017) overclaimed for general 3D convex bodies (contradicted by Lev–Matolcsi 2022 abstract); Tait 38-vertex minimality proof misattributed to Lederberg/Barnette/"Jürgen" Bosák (Juraj Bosák; Holton–McKay 1988); Mertens $|M(x)|/\sqrt{x}$ past $10^{16}$ exceeds $0.58$ ($0.585768$); Moser circle "chord segments correspond to pairs"; hyperbolic triangle angle sum "vary inversely with area"; `KhareWintenberger2009` bibliography adds Shepherd-Barron as coauthor of CHT (2008) *IHÉS* & omits Barnet-Lamb–Geraghty–Harris–Taylor (2011). |
| **MODERATE** | 6 | Planar map dualization vs. vertex splitting for Tait's Conjecture; Kahn–Kalai (1993) "four-page paper" vs. 3 pages (`60--62`) + hyperplane dimension $\binom{m}{2}-1=1325$; Borsuk $d=3$ (Perkal 1947 before Eggleston 1955) & coauthors (Richter, Brouwer); Cantor's diagonal argument (1891) anachronistically placed before 1878; Cohen forcing "almost any higher regular cardinal" vs. every regular uncountable cardinal (and singular cardinals of uncountable cofinality); `AxiomCFSG2026` companion paper title. |
| **MINOR / TYPO** | 4 | Four missing LaTeX math-mode delimiters (`-x`, `(u, v)`, `(d-1)` ×2, `[0, 1]`). |
| **Total** | **22** | |

---

## Detailed Findings

### CRITICAL Findings (Mathematical / Logical Falsities)

#### M3-01 [CRITICAL] — Offset $\operatorname{Li}(x)$ vs. $\operatorname{li}(x)$ Falsity for $x \in \{2,3,4,5,7\}$, Methodological Error ("Exhaustive Prime Tables"), and Anachronistic Citation (`BaysHudson2000`)
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3131–3136 (and line 3138).
- **Verbatim Quote:**
  > `his logarithmic integral $\operatorname{Li}(x) = \int_{2}^{x} dt/\ln t$ slightly \emph{overestimated} the true prime count $\pi(x)$~\cite{Tschinkel2006}. Bernhard Riemann noticed the same persistent inequality $\pi(x) < \operatorname{Li}(x)$ in 1859, and modern exhaustive prime tables have confirmed that $\pi(x) < \operatorname{Li}(x)$ holds without a single exception for every integer $2 \le x \le 10^{19}$~\cite{BaysHudson2000}.`
- **Mathematical & Documentary Proof of Discrepancy:**
  1. **Mathematical falsity under the text's own definition:** The text explicitly defines the *offset* logarithmic integral $\operatorname{Li}(x) = \int_2^x dt/\ln t$. Direct numerical evaluation yields:
     - $x = 2$: $\pi(2) = 1$, $\operatorname{Li}(2) = 0 \implies \pi(2) > \operatorname{Li}(2)$ (**FALSE**).
     - $x = 3$: $\pi(3) = 2$, $\operatorname{Li}(3) \approx 1.1184 \implies \pi(3) > \operatorname{Li}(3)$ (**FALSE**).
     - $x = 4$: $\pi(4) = 2$, $\operatorname{Li}(4) \approx 1.9224 \implies \pi(4) > \operatorname{Li}(4)$ (**FALSE**).
     - $x = 5$: $\pi(5) = 3$, $\operatorname{Li}(5) \approx 2.5894 \implies \pi(5) > \operatorname{Li}(5)$ (**FALSE**).
     - $x = 7$: $\pi(7) = 4$, $\operatorname{Li}(7) \approx 3.7119 \implies \pi(7) > \operatorname{Li}(7)$ (**FALSE**).
     Only for $x \ge 8$ does $\pi(x) < \operatorname{Li}(x)$ hold up to $10^{19}$. The inequality holds for **all** $2 \le x \le 10^{19}$ only for the Eulerian (non-offset) logarithmic integral $\operatorname{li}(x) = \mathrm{PV}\int_0^x dt/\ln t = \operatorname{Li}(x) + \operatorname{li}(2)$ (where $\operatorname{li}(2) \approx 1.04516378 > 1 = \pi(2)$), which is in fact the function used in `BaysHudson2000` (line 5172) and `Skewes1955` (line 5907).
  2. **Methodological error:** No "exhaustive prime tables" exist up to $10^{19}$. The proof that $\pi(x) < \operatorname{li}(x)$ for all $2 \le x \le 10^{19}$ is due to **Jan Büthe** (*"An analytic method for bounding $\psi(x)$," Math. Comp.* **87**, no. 312 (2018), 1991–2009), who proved it *analytically* using explicit bounds on Chebyshev's $\psi(x)$ derived from verified zeros of $\zeta(s)$.
  3. **Anachronistic citation:** `BaysHudson2000` (published in 2000, eighteen years before Büthe 2018) did not verify $\pi(x) < \operatorname{li}(x)$ to $10^{19}$.
- **Proposed Fix:** Either switch to $\operatorname{li}(x) = \mathrm{PV}\int_0^x dt/\ln t$ (noting $\operatorname{Li}(x) = \operatorname{li}(x) - \operatorname{li}(2)$ satisfies $\pi(x) < \operatorname{Li}(x)$ for $8 \le x \le 10^{19}$), replace "modern exhaustive prime tables have confirmed" with "analytic bounds from verified zeta zeros (Büthe 2018) have proved," and add/cite Büthe (2018) rather than `BaysHudson2000` for the $10^{19}$ lower bound.

---

#### M3-02 [CRITICAL] — Odlyzko & te Riele (1985): "$y_0$ with $10^{65}$ digits" (Exponential Error) and Swapped Hardware Attribution
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3225–3228.
- **Verbatim Quote:**
  > `they deployed the newly invented Lenstra--Lenstra--Lov\'asz (LLL) polynomial-time lattice basis-reduction algorithm on $100$-decimal-place zero tables computed on a Cray-1 supercomputer, producing a rigorous $y_{0}$ with $10^{65}$ digits at which the finite kernel sum exceeded $1.06$~\cite{OdlyzkoTeRiele1985}.`
- **Mathematical & Documentary Proof of Discrepancy:**
  1. **Exponential magnitude error on $y_0$:** Line 3221 defines $y = \ln x$. In Odlyzko & te Riele (1985), the parameter $y_0$ found by LLL has magnitude on the order of $10^{64}$–$10^{65}$ — meaning **$y_0$ has roughly 65 decimal digits**, NOT "$10^{65}$ digits"! It is $x_0 = e^{y_0} \approx \exp(10^{65})$ (corresponding to Pintz's 1987 effective bound $x < \exp(3.21 \times 10^{64}) \approx 10^{1.39 \times 10^{64}}$) that has $\sim 10^{65}$ digits. Stating that $y_0$ itself has $10^{65}$ digits makes $x_0 = e^{y_0} \approx \exp(10^{10^{65}})$, wrong by an entire exponential level.
  2. **Swapped hardware attribution:** Odlyzko & te Riele (1985) computed the $100$-decimal-place tables of the first $2{,}000$ zeta zeros on a **CDC CYBER 750** computer at SARA in Amsterdam (~40 CPU hours), and executed the **LLL lattice basis-reduction computations** on a **Cray-1** supercomputer at AT&T Bell Laboratories (~10 CPU hours). The text erroneously says the zero tables were computed on the Cray-1.
- **Proposed Fix:** Revise to: `...they ran the newly invented Lenstra--Lenstra--Lov\'asz (LLL) lattice basis-reduction algorithm on a Cray-1 supercomputer using $100$-decimal-place zero tables computed on a CDC CYBER~750, producing a rigorous $65$-digit value $y_{0} \approx 10^{65}$ (corresponding to $x_{0} = e^{y_{0}}$ having roughly $10^{65}$ digits) at which the finite kernel sum exceeded $1.06$...`

---

#### M3-03 [CRITICAL] — Hedetniemi's Conjecture: False "Bounded Away from Zero" Asymptotic Ratio Claim, Chronology ("Within Months"), and Inverted Ceiling Wording
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3352–3358.
- **Verbatim Quote:**
  > `Within months, Claude Tardif, Xuding Zhu, Marcin Wrochna, and Shitov tightened the parameters to show that the asymptotic ratio $\chi(G \times H)/\min\{\chi(G), \chi(H)\}$ need not even stay bounded away from zero and produced counterexamples down to $c = 4$ (meaning two $5$-chromatic graphs whose product is $4$-chromatic), leaving El-Zahar and Sauer's $1985$ result for $\min \le 4$ as the exact ceiling where the conjecture fails.`
- **Mathematical & Documentary Proof of Discrepancy:**
  1. **False mathematical claim ("need not even stay bounded away from zero"):** Let $f(n) = \min\{\chi(G \times H) : \chi(G) = \chi(H) = n\}$ be the Poljak–Rödl function. Following Shitov (May 2019), He & Wigderson (2020) proved $f(n)/n \le 1 - \varepsilon$ (bounded away from **1**, not zero), and **Xuding Zhu (2021)** proved $\limsup_{n\to\infty} f(n)/n \le \frac{1}{2}$ (i.e., $f(n) \le (\frac{1}{2} + o(1))n$). Nobody has proved that $f(n)/n \to 0$ (i.e., that the ratio need not stay bounded away from **zero**); indeed, whether $\liminf_{n\to\infty} f(n)/n = 0$ (or whether $f(n)$ is bounded by a constant vs. tending to infinity) remains a major **open problem**.
  2. **Chronological error ("Within months"):** Counterexamples down to $c = 4$ (two $5$-chromatic graphs whose product is $4$-chromatic) were **not** achieved "within months" of Shitov's May 2019 preprint. The timeline spanned over **three years**: Zhu (2020/2021) lowered $c$ to $125$; Tardif (2020) lowered it to $14$ and $13$; **Marcin Wrochna** (arXiv:2012.13558, Dec. 2020) lowered it to $c = 5$ (two $6$-chromatic graphs with a $5$-colorable product); and **Claude Tardif** finally achieved $c = 4$ in late 2022 (*"The chromatic number of the product of 5-chromatic graphs can be 4," Combinatorica* **43** (2023), 1075–1080).
  3. **Inverted logical phrasing:** `leaving El-Zahar and Sauer's 1985 result for $\min \le 4$ as the exact ceiling where the conjecture fails.` Actually $\min \le 4$ is the exact ceiling where the conjecture **holds** (it *fails* for all $\min \ge 5$).
- **Proposed Fix:** Replace with: `Over the next three years, Xuding Zhu, Claude Tardif, Marcin Wrochna, Xiaoyu He, Yuval Wigderson, and Shitov tightened the parameters to show that the asymptotic ratio $\chi(G \times H)/\min\{\chi(G), \chi(H)\}$ drops at least to $1/2$ (leaving open whether it can approach zero) and—culminating in Tardif's 2022--2023 construction—produced counterexamples down to $c = 4$ (two $5$-chromatic graphs whose product is $4$-chromatic), leaving El-Zahar and Sauer's 1985 theorem for $\min \le 4$ as the exact ceiling where the conjecture holds.`

---

#### M3-04 [CRITICAL] — Keller Graph $G_{d,s}$ Vertex Count Error ($s^d$ vs. $(2s)^d$) and Internal Contradiction
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3433–3434 (contradicting line 3453).
- **Verbatim Quote (lines 3433–3434):**
  > `a finite ``Keller graph'' $G_{d,s}$ (with $s^{d}$ vertices in $\{0, 1, \dots, 2s-1\}^{d}$, joining two vertices when they differ by~$s$ mod~$2s$ in one coordinate and disagree in at least one other coordinate)`
- **Mathematical Proof of Discrepancy:** The set $\{0, 1, \dots, 2s-1\}$ has cardinality **$2s$**, so $\{0, 1, \dots, 2s-1\}^d$ has **$(2s)^d$ vertices**, NOT $s^d$ vertices. (If $G_{d,s}$ had only $s^d$ vertices, then $G_{10,2}$ at line 3438 would have only $2^{10} = 1{,}024$ vertices, making a $1{,}024$-clique impossible since $G_{10,2}$ is not a complete graph; in fact $G_{10,2}$ has $4^{10} = 1{,}048{,}576$ vertices.) Moreover, line 3453 directly contradicts line 3433 by writing `$G_{7,6}$ (the largest having $12^{7} = 35{,}831{,}808$ vertices)`, which is $(2 \cdot 6)^7 = (2s)^d$ (not $6^7 = 279{,}936$).
- **Proposed Fix:** Change `$s^{d}$ vertices` at line 3433 to `$(2s)^{d}$ vertices`.

---

#### M3-05 [CRITICAL] — Whitehead's Problem in Condensed Mathematics: Conflation of Light vs. $\kappa$-Condensed / Strongly Compact Cardinals and "Constructive" Misnomer
- **Location:** Ch. 7, `conjecture_collated.tex` lines 3660–3662 and 3677–3680.
- **Verbatim Quotes:**
  > Lines 3660–3662: `Clausen and Scholze proved---and Jeffrey Bergfalk, Chris Lambie-Hanson, and Jan \v{S}aroch subsequently illuminated with two constructive set-theoretic proofs in 2026---`  
  > Lines 3677–3680: `(whereas restricting to smaller ``light'' condensed categories strips away uncountable test spaces and causes $\mathsf{ZFC}$ independence to reappear unless strongly compact cardinals exist)~\cite{Bergfalk2026}.`
- **Primary Source Proof (`bb6bc485-05a1-421f-a63b-0fdbdfb47897`, Bergfalk, Lambie-Hanson, & Šaroch 2026, arXiv:2312.09122, abstract verbatim):**
  > `"We record two alternative proofs of this result, as well as several original variations on it... We show also that when interpreted within the category of light condensed abelian groups, Whitehead's problem is again independent of the \mathsf{ZFC} axioms. In fact we show that it is consistent that Whitehead's problem has a negative solution within the category of \kappa-condensed abelian groups for every uncountable cardinal \kappa, but that this scenario, in turn, is inconsistent with the existence of a strongly compact cardinal."`
- **Proof of Discrepancy:**
  1. **Conflated theorem statement:** The existence of a strongly compact cardinal does **not** eliminate $\mathsf{ZFC}$ independence in the category of *light* condensed abelian groups (which restricts test spaces to sequential/metrizable profinite sets, i.e., $\kappa = \aleph_1$). Rather, Bergfalk, Lambie-Hanson, and Šaroch prove two distinct theorems: (i) in *light* condensed abelian groups, Whitehead's problem is independent of $\mathsf{ZFC}$; and (ii) while it is consistent with $\mathsf{ZFC}$ that Whitehead's problem has a negative solution in $\kappa$-condensed abelian groups simultaneously for *every* uncountable cardinal $\kappa$, *that* universal negative scenario is inconsistent with the existence of a strongly compact cardinal (because at a strongly compact cardinal $\kappa$, the $\kappa$-condensed problem has a positive answer).
  2. **Misleading term "constructive":** The paper describes them as **"two alternative proofs"** — they are classical $\mathsf{ZFC}$ / forcing proofs, not "constructive" proofs in the logical/intuitionistic sense (they rely essentially on $\mathsf{ZFC}$ and set-theoretic forcing).
- **Proposed Fix:** Replace `two constructive set-theoretic proofs` with `two alternative set-theoretic proofs`, and revise the parenthetical at lines 3677–3680 to: `(whereas restricting to ``light'' condensed abelian groups strips away uncountable test spaces and causes $\mathsf{ZFC}$ independence to reappear; indeed, it is consistent with $\mathsf{ZFC}$ that Whitehead's problem fails in $\kappa$-condensed abelian groups for every uncountable cardinal $\kappa$, though that scenario is ruled out if a strongly compact cardinal exists)`.

---

### MAJOR Findings (Factual, Historical, Attribution, and Domain Errors)

#### M3-06 [MAJOR] — Wrong Given Name Throughout Text and Bibliography: "Ottokar Keller" instead of Ott-Heinrich Keller
- **Location:** Ch. 6, `conjecture_collated.tex` line 3411; `references.tex` line 5525 (`Keller1930`).
- **Verbatim Quotes:**
  > Line 3411: `Ottokar Keller's 1930 cube-tiling conjecture~\cite{Keller1930,Brakensiek2020}.`  
  > Line 5525: `Ottokar Keller, ``\"Uber die l\"uckenlose Erf\"ullung des Raumes mit W\"urfeln,''`
- **Proof of Discrepancy:** The German mathematician who formulated Keller's Conjecture in *J. Reine Angew. Math.* **163** (1930), 231–248 was **Ott-Heinrich Keller** (1906–1990; published as O.-H. Keller), NOT "Ottokar Keller."
- **Proposed Fix:** Replace `Ottokar Keller` with `Ott-Heinrich Keller` at both lines 3411 and 5525.

---

#### M3-07 [MAJOR] — Overclaimed Scope for Greenfeld & Lev (2017) on 3D Fuglede Conjecture (Contradicted Verbatim by Primary Source)
- **Location:** Ch. 7, `conjecture_collated.tex` lines 3771–3772.
- **Verbatim Quote:**
  > `and Rachel Greenfeld and Nir Lev proved it for three-dimensional convex polyhedra and bodies in 2017.`
- **Primary Source Proof (`86fc23db-1380-4543-8184-481ab637bcaa`, Lev & Matolcsi 2022, *Acta Math.* 228(2), arXiv:1904.12262, abstract verbatim):**
  > `"To the contrary, the 'spectral implies tiling' direction of the conjecture for convex bodies was proved only in \mathbb{R}^2, and also in \mathbb{R}^3 under the a priori assumption that \Omega is a convex polytope."`
- **Proof of Discrepancy:** Greenfeld & Lev (2017) proved Fuglede's conjecture in $\mathbb{R}^3$ **only for convex polytopes (polyhedra)**, NOT for general three-dimensional convex bodies (smooth or non-polyhedral 3D convex bodies remained open until Lev & Matolcsi 2019/2022).
- **Proposed Fix:** Delete `and bodies`, changing the clause to `and Rachel Greenfeld and Nir Lev proved it for three-dimensional convex polytopes (polyhedra) in 2017.`

---

#### M3-08 [MAJOR] — Tait's Conjecture: Misattribution of 38-Vertex Minimality Proof and Misspelled First Name ("Jürgen Bosák" vs. Juraj Bosák)
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3283–3286 (also note 1884 vs. 1880 at lines 3258, 3269).
- **Verbatim Quote:**
  > `Later work by Joshua Lederberg, David Barnette, and J\"urgen Bos\'ak proved that $38$ vertices is the exact minimum size of a counterexample to Tait's Conjecture`
- **Proof of Discrepancy:**
  1. **Misattributed minimality proof:** Joshua Lederberg (1965), Juraj Bosák (1967), and David Barnette independently **discovered $38$-vertex counterexamples** (the Barnette–Bosák–Lederberg graph), establishing only an *upper bound* of $38$. That $38$ is the **exact minimum** size of a non-Hamiltonian $3$-connected cubic planar graph was proved two decades later by **Derek A. Holton and Brendan D. McKay** (*"The smallest non-Hamiltonian 3-connected cubic planar graphs have 38 vertices," J. Combin. Theory Ser. B* **45** (1988), 305–319).
  2. **Wrong given name:** The Slovak mathematician's name is **Juraj Bosák** (1933–1987), NOT "Jürgen Bosák."
  3. *(Secondary historical note on lines 3258, 3269):* Tait first stated his conjecture in **1880** (*"Remarks on the colouring of maps," Proc. Roy. Soc. Edinburgh* **10**, 729) and restated it in **1884** (*"Listing's Topologie," Phil. Mag.* **17**, 30–46); writing `1880--1884` or `1880` is more accurate than `1884` alone.
- **Proposed Fix:** Revise to: `Later work by Joshua Lederberg, Juraj Bos\'ak, and David Barnette found $38$-vertex counterexamples, and Derek Holton and Brendan McKay proved in 1988 that $38$ vertices is the exact minimum size of a counterexample to Tait's Conjecture...`

---

#### M3-09 [MAJOR] — False Empirical Claim on Mertens Ratio $|M(x)|/\sqrt{x}$ Past $10^{16}$ ("Still Hover Below $0.58$")
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3238–3239.
- **Verbatim Quote:**
  > `while numerical records past $10^{16}$ still hover below $0.58$.`
- **Mathematical & Documentary Proof of Discrepancy:** While exhaustive computation up to $x = 10^{16}$ (Hurst 2018) found $\max_{x \le 10^{16}} |M(x)|/\sqrt{x} \approx 0.570591$ (attained at $x = 7{,}766{,}842{,}813$, Cohen & Dress 1979), targeted numerical records **past $10^{16}$** exceed $0.58$: **Eugene Kuznetsov (2011)** computed $M(11{,}609{,}864{,}264{,}058{,}592{,}345) = -1{,}995{,}900{,}927$ (at $x \approx 1.161 \times 10^{19}$), giving
  $$\frac{|M(x)|}{\sqrt{x}} = \frac{1{,}995{,}900{,}927}{\sqrt{11{,}609{,}864{,}264{,}058{,}592{,}345}} \approx \mathbf{0.585768} > 0.58.$$
- **Proposed Fix:** Change to `while exhaustive searches up to $10^{16}$ stay below $0.58$ (and targeted searches past $10^{19}$ still stay below $0.59$).`

---

#### M3-10 [MAJOR] — Mathematical Error in Moser's Circle Euler-Formula Derivation ("Chord Segments Correspond to Pairs")
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3021–3026.
- **Verbatim Quote:**
  > `Euler's planar graph formula $V - E + F = 2$ from the Prologue explains why: interior chord intersections correspond to quadruples of boundary points, and chord segments correspond to pairs, yielding the quartic polynomial $R(n) = \binom{n}{0} + \binom{n}{2} + \binom{n}{4}$.`
- **Mathematical Proof of Discrepancy:** **Whole chords** (not chord segments) correspond to pairs $\binom{n}{2}$. Each interior intersection splits two chords, adding $2$ segments, so the number of interior **chord segments** is $\binom{n}{2} + 2\binom{n}{4}$, and including the $n$ boundary arcs gives $E = n + \binom{n}{2} + 2\binom{n}{4}$ while $V = n + \binom{n}{4}$. Then $R(n) = F - 1 = E - V + 1 = 1 + \binom{n}{2} + \binom{n}{4}$. If chord segments merely corresponded to pairs ($E = n + \binom{n}{2}$), Euler's formula would give $1 + \binom{n}{2} - \binom{n}{4}$ (wrong!).
- **Proposed Fix:** Revise to: `interior chord intersections correspond to quadruples of boundary points (giving $V = n + \binom{n}{4}$), and each of the $\binom{n}{2}$ chords splits at every crossing to yield $E = n + \binom{n}{2} + 2\binom{n}{4}$ edges (including the $n$ boundary arcs), so $R(n) = F - 1 = E - V + 1 = \binom{n}{0} + \binom{n}{2} + \binom{n}{4}$.`

---

#### M3-11 [MAJOR] — Mathematical Precision Error: Hyperbolic Triangle Angle Sums "Vary Inversely with Area"
- **Location:** Ch. 7, `conjecture_collated.tex` lines 3535–3536.
- **Verbatim Quote:**
  > `(triangles whose angle sums fall strictly below $180$ degrees and vary inversely with area)`
- **Mathematical Proof of Discrepancy:** By Lambert's / Gauss–Bonnet's theorem in hyperbolic geometry of constant curvature $-1/k$ ($k > 0$), $\mathrm{Area}(\triangle) = k\bigl(\pi - (\alpha + \beta + \gamma)\bigr)$, so
  $$\alpha + \beta + \gamma = \pi - \frac{\mathrm{Area}(\triangle)}{k}.$$
  The angle sum decreases **linearly** with area (equivalently, the *angular defect* $180^\circ - (\alpha+\beta+\gamma)$ is directly proportional to area). "Vary inversely with area" mathematically means $\propto 1/\mathrm{Area}$, which is false (it diverges as $\mathrm{Area} \to 0$).
- **Proposed Fix:** Change `and vary inversely with area` to `by an angular defect directly proportional to area` (or `and decrease linearly with area`).

---

#### M3-12 [MAJOR] — Wrong Author List in Bibliography (`KhareWintenberger2009`) and Omitted 2011 Sato–Tate Authors in Body Text
- **Location:** Ch. 7, `conjecture_collated.tex` lines 3965–3969; `references.tex` lines 5536–5539.
- **Verbatim Quotes:**
  > Lines 5536–5539 (`references.tex`): `and Laurent Clozel, Michael Harris, Nicholas Shepherd-Barron, and Richard Taylor, ``Automorphy for Some $l$-Adic Lifts of Automorphic Mod~$l$ Galois Representations,'' \emph{Publications Math\'ematiques de l'IH\'ES} \textbf{108} (2008), 1--181.`  
  > Lines 3965–3969 (Ch. 7): `while Laurent Clozel, Michael Harris, Nicholas Shepherd-Barron, and Richard Taylor (2008--2011) developed \emph{potential modularity} across higher-dimensional unitary groups to prove the Sato--Tate Conjecture`
- **Documentary Proof of Discrepancy:**
  1. **False coauthor in `references.tex`:** *"Automorphy for some $l$-adic lifts of automorphic mod $l$ Galois representations," Publ. Math. IHÉS* **108** (2008), 1–181 was authored by **Laurent Clozel, Michael Harris, and Richard Taylor** ONLY — **Nicholas Shepherd-Barron is NOT an author of that paper!** Shepherd-Barron coauthored the companion potential-automorphy paper with Harris and Taylor (*"A family of Calabi–Yau varieties and potential automorphy," Ann. of Math.* **171** (2010), 779–813).
  2. **Omitted 2011 authors in body text:** The 2008–2010 papers by Clozel–Harris–Taylor, Taylor, and Harris–Shepherd-Barron–Taylor proved Sato–Tate for elliptic curves with *non-integral $j$-invariant*; the full 2011 completion for all non-CM elliptic curves over totally real fields was proved by **Thomas Barnet-Lamb, David Geraghty, Michael Harris, and Richard Taylor** (*Publ. Math. IHÉS* **113**, 2011).
- **Proposed Fix:** Remove `Nicholas Shepherd-Barron` from the 2008 *IHÉS* citation in `KhareWintenberger2009` (and optionally add Harris–Shepherd-Barron–Taylor 2010 and Barnet-Lamb–Geraghty–Harris–Taylor 2011), and mention Barnet-Lamb and Geraghty alongside Clozel, Harris, Shepherd-Barron, and Taylor for 2008–2011 in the body text.

---

### MODERATE Findings (Technical Precision, Chronology, and Bibliographic Details)

#### M3-13 [MODERATE] — Imprecise Planar Map Reduction for Tait's Conjecture ("Dualization and Vertex Splitting" & Unqualified "Coloring")
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3259–3267.
- **Verbatim Quote:**
  > `four-coloring the faces of a planar map reduces via dualization and vertex splitting to coloring a $3$-connected cubic planar graph... if such a cubic planar graph possesses a \emph{Hamiltonian cycle}... then the cycle slices the plane into an inside and an outside whose faces can each be two-colored alternately, yielding a four-coloring immediately`
- **Proof of Discrepancy:** Reducing **face-coloring** of a general planar map to **face-coloring** of a $3$-connected cubic planar map uses **vertex splitting** (replacing vertices of degree $\ge 4$ by small faces), NOT dualization — dualization converts faces into vertices (giving a triangulation whose *vertices* are colored). Furthermore, saying `to coloring a $3$-connected cubic planar graph` omits the word **face-coloring** (unqualified "coloring" of a cubic graph means vertex-coloring, which is trivially $\le 3$ by Brooks's theorem for any cubic graph other than $K_4$).
- **Proposed Fix:** Change `reduces via dualization and vertex splitting to coloring a $3$-connected cubic planar graph` to `reduces via vertex splitting (replacing vertices of degree $\ge 4$ by small faces) to face-coloring a $3$-connected cubic planar map` (or explain that dualization turns it into vertex-coloring a triangulation, whose dual is a cubic map).

---

#### M3-14 [MODERATE] — Kahn & Kalai (1993): "Four-Page Paper" Contradicts Bibliography (`60--62`, 3 Pages) and Dimension $d = \binom{m}{2}$ vs. $\binom{m}{2}-1$
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3392, 3395, 3403; `references.tex` line 5522 (`KahnKalai1993`).
- **Verbatim Quotes:**
  > Line 3392: `in a concise four-page paper`  
  > Line 3395: `in dimension $d = \binom{m}{2}$`  
  > Line 3403: `fail at $d = 1{,}325$`  
  > Line 5522 (`references.tex`): `\emph{Bulletin of the American Mathematical Society (N.S.)} \textbf{29}, no.~1 (1993), 60--62.`
- **Proof of Discrepancy:**
  1. **Internal contradiction on length:** Pages 60–62 inclusive is a **three-page** paper, not a four-page paper.
  2. **Hyperplane dimension subtlety:** For prime power $q = 13$ and $m = 4q = 52$, $\binom{52}{2} = 1{,}326$; the counterexample lies in dimension $d = \mathbf{1{,}325}$ specifically because all points have constant coordinate sum and therefore lie in an affine hyperplane of dimension $\binom{m}{2} - 1 = 1{,}325$.
  3. *(Minor note on line 3402):* Kahn & Kalai's main theorem is stated as $(1.2)^{\sqrt{d}}$ for large $d$; $(1.203)^{\sqrt{d}}$ is a slightly sharpened asymptotic constant derived from their bound.
- **Proposed Fix:** Change `four-page` to `three-page`, and note `in a hyperplane of dimension $d = \binom{m}{2} - 1$` (so $m = 52$ gives $d = 1{,}325$ cleanly).

---

#### M3-15 [MODERATE] — Borsuk's Conjecture Attribution Gaps ($d = 3$ Perkal 1947; Coauthors Richter & Brouwer)
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3385 and 3404–3405.
- **Verbatim Quotes:**
  > Line 3385: `proved for $d = 3$ by H.~G. Eggleston in 1955`  
  > Lines 3404–3405: `(subsequently lowered by Hinrichs, Bondarenko, and Thomas Jenrich to $d \ge 64$)`
- **Proof of Discrepancy:**
  1. **Julian Perkal** first proved Borsuk's conjecture for $d = 3$ in **1947** (eight years before Eggleston's 1955 independent proof).
  2. Hinrichs's 2003 bound ($d \ge 298$) was joint with **Christian Richter** (Hinrichs & Richter 2003), and Jenrich's 2013 preprint lowering Bondarenko's $d \ge 65$ (2013/2014) to $d \ge 64$ was published jointly with **Andries E. Brouwer** (Jenrich & Brouwer 2014).
- **Proposed Fix:** Mention Julian Perkal (1947) alongside Eggleston (1955), and cite `Hinrichs and Richter, Bondarenko, and Jenrich and Brouwer`.

---

#### M3-16 [MODERATE] — Chronological Slippage: Cantor's Diagonal Argument (1891) Implied to Precede 1878 CH Formulation
- **Location:** Ch. 7, `conjecture_collated.tex` lines 3562–3568.
- **Verbatim Quote:**
  > `Formulated by Georg Cantor in 1878 and placed by David Hilbert at the very head of his 1900 Paris prospectus as Problem~$1$ (Chapter~4), the Continuum Hypothesis asks the most elementary counting question possible about infinite sets~\cite{Hilbert1900,Cohen1963}. Cantor had proved by his diagonal argument that the infinite cardinality $\aleph_{0}$ of the countable positive integers $\{1, 2, 3, \dots\}$ is strictly smaller than the cardinality $2^{\aleph_{0}}$ of the continuous line~$\mathbb{R}$ of real numbers`
- **Proof of Discrepancy:** Cantor proved the uncountability of $\mathbb{R}$ in **1874** via nested intervals (before formulating CH in **1878**); he did not publish his **diagonal argument** until **1891** (nor introduce the $\aleph_0$ notation until the 1890s). The pluperfect "Cantor had proved by his diagonal argument" directly following "Formulated by Georg Cantor in 1878" reverses the chronology of 1878 and 1891.
- **Proposed Fix:** Revise to: `Cantor had proved in 1874 (and later re-proved via his famous 1891 diagonal argument) that the countable infinity $\aleph_{0}$ of the positive integers...`

---

#### M3-17 [MODERATE] — Loose Cardinal Quantifier in Cohen Forcing ("Almost Any Higher Regular Cardinal")
- **Location:** Ch. 7, `conjecture_collated.tex` lines 3590–3591.
- **Verbatim Quote:**
  > `Cohen constructed consistent models of $\mathsf{ZFC}$ in which $2^{\aleph_{0}} = \aleph_{2}$ (or almost any higher regular cardinal)`
- **Mathematical Proof of Discrepancy:** By König's theorem, $\operatorname{cf}(2^{\aleph_0}) > \aleph_0$, which rules out only *singular* cardinals of countable cofinality (such as $\aleph_\omega$). By Cohen (1963) and Easton (1970), $2^{\aleph_0}$ can consistently equal **every** regular uncountable cardinal (not merely "almost any"), as well as any singular cardinal of uncountable cofinality (such as $\aleph_{\omega_1}$).
- **Proposed Fix:** Change `(or almost any higher regular cardinal)` to `(or any higher regular cardinal—indeed, any cardinal of uncountable cofinality)`.

---

#### M3-18 [MODERATE] — `AxiomCFSG2026` Bibliography Companion Paper Title Discrepancy
- **Location:** `references.tex` lines 5165–5168.
- **Verbatim Quote:**
  > `Axiom Math (Dean Cureton, Vasily Ilin, Letong Hong, Bhavik Mehta, Ken Ono, Niels Voss, et al.), ``Formalizing the Enormous Theorem,'' Axiom Math Research Report and Lean~4 Repository, October 26, 2026; and ``Preservation of Simple Tops and the Unbalanced Group Theorem'' (2026).`
- **Documentary Proof of Discrepancy:** The companion October 2026 Axiom Math paper (coauthored by Colin Defant and Ken Ono) is titled ***"The Unbalanced Group Theorem"*** (containing Theorem 2.3, *"Preservation of simple tops"*), not `"Preservation of Simple Tops and the Unbalanced Group Theorem"`.
- **Proposed Fix:** Update to `and Colin Defant and Ken Ono (Axiom Math), ``The Unbalanced Group Theorem'' (October 2026).`

---

### MINOR / TYPOGRAPHICAL Findings (Missing LaTeX Math Mode)

#### M3-19 [MINOR] — Unformatted `-x` Missing Math Mode
- **Location:** Ch. 6, `conjecture_collated.tex` line 3072.
- **Verbatim Quote:** `merely substitute -x or $x^{p^{k}}$ without altering`
- **Fix:** Replace `-x` with `$-x$`. *(Also note minor mathematical tightness: repeated prime powers $p^k$ substitute $x^{p^{k-1}}$, not $x^{p^k}$.)*

#### M3-20 [MINOR] — Unformatted `(u, v)` Missing Math Mode
- **Location:** Ch. 6, `conjecture_collated.tex` line 3298.
- **Verbatim Quote:** `assigning each pair (u, v) the color of its first coordinate~$u$`
- **Fix:** Replace `(u, v)` with `$(u, v)$`.

#### M3-21 [MINOR] — Unformatted `(d-1)` Missing Math Mode (Two Occurrences)
- **Location:** Ch. 6, `conjecture_collated.tex` lines 3421 and 3424.
- **Verbatim Quotes:** `sharing a full (d-1)-dimensional facet` (line 3421); `sharing a complete (d-1)-dimensional facet` (line 3424).
- **Fix:** Replace `(d-1)` with `$(d-1)$` in both lines.

#### M3-22 [MINOR] — Unformatted `[0, 1]` Missing Math Mode
- **Location:** Ch. 7, `conjecture_collated.tex` line 3740.
- **Verbatim Quote:** `classical series on the unit interval [0, 1]~\cite{Fuglede1974}.`
- **Fix:** Replace `[0, 1]` with `$[0, 1]$`.

---

## Spot-Checked & Verified Accurate Claims

| Line(s) | Claim / Formula / Attribution | Verification Method & Outcome |
|---|---|---|
| 2978 | Guy (1988) epigraph: *"There are not enough small numbers to meet the many demands made upon them."* | Verified verbatim against Guy (1988), *Amer. Math. Monthly* **95**(8), 697–712 (and cross-checked with `39b4a105-0210-47fc-a703-b73084bfaafe`). |
| 3016–3031 | Moser circle $R(1..6) = 1, 2, 4, 8, 16, 31$; $\binom{n}{0}+\binom{n}{2}+\binom{n}{4}$ matches $2^{n-1}$ for $n \le 5$ and drops $\binom{6}{6}=1$ at $n=6$. | Verified by Python computation. |
| 3050–3069 | $\Phi_1, \Phi_2, \Phi_3, \Phi_4, \Phi_6, \Phi_{12}$ formulas; all coeffs $\in \{-1,0,1\}$ for $n \le 104$; $\deg(\Phi_{105}) = 48$; exact terms $-2x^7, -2x^{41}$ (Migotti 1883); Schur proof communicated by Emma Lehmer (1936, *Bull. AMS* 42(6), 389–392); $3\cdot 5\cdot 7 = 105$. | Verified exhaustively by Python polynomial division for $1 \le n \le 105$ and bibliographic verification. |
| 3081–3114 | Euler (1769); Lander–Parkin (1966, *Bull. AMS* 72(6), 1079, CDC 6600, two sentences + one equation): $27^5+84^5+110^5+133^5 = 144^5$; Elkies (1986, pub. 1988): $2{,}682{,}440^4+15{,}365{,}639^4+18{,}796{,}760^4 = 20{,}615{,}673^4$ (gcd $=1$); Frye: $95{,}800^4+217{,}519^4+414{,}560^4 = 422{,}481^4$ (gcd $=1$). | All three Diophantine identities and coprimality verified exactly in Python; dates/venues verified. |
| 3158–3168 | Littlewood (1914); Skewes (1933) $e^{e^{e^{79}}} = 10^{10^{10^{33.947}}} \approx 10^{10^{10^{34}}}$; Skewes (1955) $10^{10^{10^{964}}}$; Lehman (1966), te Riele (1987), Bays & Hudson (2000) $1.39822\times 10^{316}$ with $> 10^{153}$ consecutive integers. | Exponential tower verified in Python; historical bounds verified. |
| 3179–3190 | Pólya (1919) up to $1{,}500$, later $600{,}000$; Haselgrove (1958, EDSAC-1 & Manchester Mark 1); Lehman (1960, $9.06 \times 10^8$, specifically $906{,}180{,}359$); Tanaka (1980, exact minimum $906{,}150{,}257$). | Verified against literature. |
| 3201–3243 | Littlewood (1912) equivalence of RH to $M(x) = O(x^{1/2+\varepsilon})$; Stieltjes (1885 letter to Hermite); Mertens (1897, table to $10{,}000$); up to $10^{10}$, $|M(x)|/\sqrt{x} \le 0.570591 < 0.60$; Odlyzko–te Riele (1985) $\limsup > 1.06$, $\liminf < -1.009$; Pintz (1987) & Kotnik–te Riele (2006) $\exp(1.59\times 10^{40})$; Gonek/Ng model $(\ln\ln\ln x)^{5/4}$. | Verified numerically in Python and against literature. |
| 3274–3282 | Tutte (1946) $46$-vertex counterexample to Tait's Conjecture from three $15$-vertex fragments + $1$ central vertex ($3\times 15+1=46$). | Verified mathematically and against `Tutte1946`. |
| 3340–3352 | Hedetniemi (1966); El-Zahar & Sauer (1985, $\min \le 4$); Zhu (2011, $\chi_f(G\times H) = \min\{\chi_f(G), \chi_f(H)\}$); Shitov (May 2019, 5 pages, *Annals of Math.* 190(2), 663–667, girth $>6$/$\ge 6$, $G \boxtimes K_q$, $c = \lceil 3.1q \rceil$, $c^{q|V(G)|}$ vertices). | Verified against Shitov (2019) and literature. |
| 3378–3403 | Borsuk (1933, *Fund. Math.* 20, 177–190); Hadwiger (1946) smooth boundaries; Kahn–Kalai (1993) $d = 1{,}325$ and all $d > 2{,}014$, exponential in $\sqrt{d}$. | Verified against Kahn–Kalai (1993) and Borsuk (1933). |
| 3426–3467 | Minkowski (1907) lattice tilings; Perron (1940, $d \le 6$); Corrádi–Szabó (1990); Lagarias–Shor (1992, $G_{10,2}$, $1{,}024$-clique); Mackey (2002, $G_{8,2}$, $256$-clique); Debroni et al. (2011, $G_{7,2}$ max clique $124 < 128$); Brakensiek–Heule–Mackey–Narváez (Oct. 2019 / IJCAR 2020, `7be7c9a4-4572-4ad9-932f-c9bcf1f5ef72`: $G_{7,3}, G_{7,4}, G_{7,6}$, $12^7 = 35{,}831{,}808$, ~200 GB SAT proofs, Coq/ACL2 verified checkers). | Verified against `7be7c9a4-4572-4ad9-932f-c9bcf1f5ef72` and Python ($12^7 = 35{,}831{,}808$). |
| 3494–3721 | Lakatos (1963) epigraph *"Conjectures ignore dislike and suspicion, but they cannot ignore counterexamples."* (Teacher's reply to Gamma); hollow cube $V-E+F=4$; Kepler's small stellated dodecahedron $V-E+F = 12-30+12 = -6$. | Verified verbatim and arithmetically. |
| 3574–3676 | Gödel (1931; 1938/1940 inner model $L$); Cohen (1963 forcing); Whitehead (~1950); Stein (1951 countable case); Shelah (1974, $V=L$ vs. $\mathsf{MA}+\neg\mathsf{CH}$); Clausen–Scholze (2019–2020 condensed mathematics, $\mathsf{ZFC}$ affirmative answer); Bergfalk–Lambie-Hanson–Šaroch (2026, `bb6bc485-05a1-421f-a63b-0fdbdfb47897`, forcing-name interpretation across all set-forcing extensions). | Verified against `bb6bc485-05a1-421f-a63b-0fdbdfb47897` and primary literature. |
| 3731–3787 | Fuglede (1974); Tao (2004, $\mathbb{Z}_3^5$, $6$-element set, $6 \nmid 243$, $d \ge 5$); Matolcsi, Kolountzakis, Farkas, Móra (2006, both directions false in $d \ge 3$); Iosevich–Katz–Tao (2003, $d=2$ convex); Lev & Matolcsi (2019 preprint, 2022 *Acta Math.* 228(2), 385–420, `86fc23db-1380-4543-8184-481ab637bcaa`, weak tiling + Venkov–McMullen, convex domains in all $d \ge 1$). | Verified against `86fc23db-1380-4543-8184-481ab637bcaa` and literature. |
| 3797–3812 | Castelnuovo–Enriques surface classification; Mori MMP (1980s); Birkar–Cascini–Hacon–McKernan (2010, *JAMS* 23(2), 405–468); flip termination & Abundance Conjecture open. | Verified. |
| 3832–3900 | Thurston (1971–1976 foliations, 1970 Amsterdam symposium, 1994 *Bull. AMS* "cleaning it out" / "killing the field", 1,200-person lecture-notes mailing list). | Verified verbatim against Thurston (1994). |
| 3870–3943 | CFSG (~15,000 pages, >500 articles, ~100 authors, Mason 800-page typescript, Aschbacher & Smith 2004 1,221 pages in 2 vols, Aschbacher 2005 *"the probability of an error in the proof is one"*, Harada & Solomon 2008 $M_{22}$ gap in *J. Algebra* 319(2), GLS 10 vols by 2023 toward 12); Axiom Math Oct. 26, 2026 formalization (1.2M lines Qiuzhen-CFSG, 108 milestones, ~380 tasks, 24 days, 43.1M lines Lean 4, 34 deviations, $\mathrm{SL}_2(5)$ 1 vs. 2, Walter 1986 UGT $\mathrm{PSL}_2(49)$ field involution centralizer $\mathrm{PGL}_2(7)$ with simple core $\mathrm{PSL}_2(7)$ and Mersenne prime $7$, Solomon 1976 maximal 2-components, Theorem 2.3 "Preservation of simple tops"). | Verified algebraically ($\mathrm{PSL}_2(49)$ centralizer $= \mathrm{PGL}_2(7)$) and against October 2026 primary reports. |
| 3953–3980 | Wiles & Taylor (1995); Breuil–Conrad–Diamond–Taylor (2001, $p=3$); Khare & Wintenberger (2009, Serre's 1987 conjecture); Perelman (2002–2003); Brendle & Schoen (2007–2009 Differentiable Sphere Theorem). | Verified. |
