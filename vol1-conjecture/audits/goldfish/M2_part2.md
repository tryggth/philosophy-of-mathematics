# Goldfish Pass M2 — Technical, Mathematical & Documentary Fact-Check Audit
**Scope:** Part II — Chapters 3–5 (*Endurance and Sociology: Why Some Conjectures Survive*) and cited Bibliography entries  
**Manuscript Slice:** `slice_2_part2.txt` (`conjecture_collated.tex` lines 1350–2964: Ch. 3 lines 1359–1838; Ch. 4 lines 1846–2359; Ch. 5 lines 2367–2964) & `references_numbered.txt` (lines 5093–6042)  
**Temporal Anchor:** December 2026  
**Verification Basis:** First-principles mathematics, stateless Python 3 numerical/combinatorial checks, allowlisted primary sources in notebook `3679ca0a-c467-4f3c-8bf8-3c146524bdfb`, and primary bibliographic records.

---

## Executive Summary

| Severity | Count | Findings |
|---|---:|---|
| **Critical** | 2 | **F1** (Non-smooth $e^{-1/x}\sin(e^{1/x})$ Dulac counterexample), **F2** (Scottish Book Problem 153: trivialized bilinear statement, false AP $\Leftrightarrow$ Schauder basis equivalence, reversed Warsaw travel) |
| **Major** | 3 | **F3** (GRH bound: "smallest prime" vs. "smallest primitive root"), **F4** (Non-existent OEIS `CONJ` field), **F5** (`Rekvenyi2020` wrong year/volume/pages/key) |
| **Moderate** | 12 | **F6**–**F17** (Ramsey $k \ge 3$ & 1935/1947 anachronism; `Tao2010Epsilon` wrong volume; Kirby 1978 40 vs. 80 pp.; `erdosproblems.com` 1,221 vs. 1,177 count & citation; Perelman refusal July vs. March 2010 + Yau/Yang Le 25% + Kleiner–Lott 269 pp.; Papakyriakopoulos 1957 PNAS missing Loop Theorem & tower case split; Appel–Haken 1,476 is 1989 not "shortly trimmed"; Hales 2005 *Annals* published without disclaimer + 121 pp.; *abc* joint 1985 origin not independent 1985/1988; anachronistic `Oesterle1988` citation for Elkies 1991; IUTT Tate vs. Frobenius parameter $q$; Mochizuki 2021 *PRIMS* 722 vs. 723/721 pp.) |
| **Minor / Typographical** | 8 | **F18**–**F25** (Analytic continuation of $\zeta, L$; Mazur 1959 vs. Brown 1960 Schoenflies; Fontaine–Mazur 1993 chronology; Serre vs. Birch–Swinnerton-Dyer conductor checks; Granville 2023 essay vs. *Quanta* title; Selberg ordered-pairs convention; Fermat-from-*abc* coprimality & effectivity; 8 LaTeX math-mode/spacing slips) |
| **Total** | **25** | |

---

## Critical Findings

### F1 — Non-Smooth Counterexample Function in Dulac's Problem (Ch. 5, lines 2674–2678)
- **Severity:** Critical (Mathematical Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2674–2678):**
  > `forgetting that real smooth maps (unlike complex analytic functions) can differ from their asymptotic series by ``flat'' oscillatory terms such as $e^{-1/x}\sin(e^{1/x})$, which vanish faster than every power of~$x$ at the origin while still crossing $y = x$ infinitely often~\cite{Ilyashenko1991}.`
- **Mathematical Proof of Error:**
  Let $f(x) = e^{-1/x}\sin(e^{1/x})$ for $x > 0$ and $f(0) = 0$. Differentiating for $x > 0$ yields:
  $$f'(x) = \frac{1}{x^2}e^{-1/x}\sin(e^{1/x}) + e^{-1/x}\cos(e^{1/x})\cdot\left(-\frac{1}{x^2}e^{1/x}\right) = \frac{1}{x^2}e^{-1/x}\sin(e^{1/x}) - \frac{1}{x^2}\cos(e^{1/x}).$$
  Because $e^{-1/x}\cdot e^{1/x} = 1$, the second term oscillates with unbounded amplitude $\sim x^{-2}$ as $x \to 0^+$. Direct numerical evaluation confirms the blow-up: $f'(0.2) \approx 18.03$, $f'(0.1) \approx 72.50$, $f'(0.05) \approx -366.5$. Hence $x + e^{-1/x}\sin(e^{1/x})$ is **not even $C^1$** at $0$, let alone a real smooth ($C^\infty$) map.
- **Recommended Correction:** Replace $e^{-1/x}\sin(e^{1/x})$ with the standard $C^\infty$ flat oscillatory function $e^{-1/x}\sin(1/x)$ (whose every derivative retains the exponential damping factor $e^{-1/x}$ and vanishes as $x \to 0^+$).

### F2 — Scottish Book Problem 153: Trivialized Bilinear Statement, False Equivalence to the Basis Problem, and Reversed Warsaw Travel (Ch. 4, lines 1977–1986)
- **Severity:** Critical (Two Mathematical Errors + Biographical Reversal)
- **Verbatim Quote (`conjecture_collated.tex`, lines 1977–1985):**
  > `Problem~$153$, posed by Mazur on November~6, 1936, asking whether every continuous two-variable function can be approximated uniformly by finite bilinear sums, equivalent to whether every separable Banach space possesses a Schauder basis---a live goose~\cite{Mauldin2015}. ... when the young Swedish mathematician Per Enflo constructed a counterexample to Problem~$153$ in 1972, Mazur traveled to Warsaw to present Enflo with the live goose in a televised ceremony~\cite{Mauldin2015}.`
- **Verification & Discrepancies:**
  1. **Trivialized mathematical statement:** Arbitrary finite bilinear sums $\sum_{k=1}^n g_k(x)h_k(y)$ (for instance, bivariate polynomials) trivially approximate *every* continuous function $f(x,y)$ on $[0,1]^2$ uniformly by the Stone–Weierstrass theorem. Mazur's actual Problem 153 asks a much sharper question: given continuous $f(x,y)$ on $[0,1]^2$ and $\varepsilon > 0$, do there exist scalars $c_1,\dots,c_n$ and points $a_k, b_k \in [0,1]$ such that $|f(x,y) - \sum_{k=1}^n c_k f(a_k, y) f(x, b_k)| \le \varepsilon$ for all $(x,y) \in [0,1]^2$ (bilinear combinations of *sections of $f$ itself*)?
  2. **False mathematical equivalence:** Alexander Grothendieck (1955, *Produits tensoriels topologiques et espaces nucléaires*) proved that Problem 153 is equivalent to whether every Banach space has the **Approximation Property (AP)**—**not** equivalent to whether every separable Banach space has a **Schauder basis** (the Basis Problem). While having a Schauder basis implies the (bounded) approximation property—so Enflo's 1972 construction of a separable reflexive Banach space without AP simultaneously refuted both Problem 153 and the Basis Problem—the **converse is false**: Stanisław Szarek (1987, *"A Banach space without a basis which has the bounded approximation property,"* *Acta Mathematica* 159, 81–98) constructed a separable Banach space possessing the bounded approximation property (and even a finite-dimensional decomposition) that has **no** Schauder basis.
  3. **Reversed travel biography:** Stanisław Mazur **lived and worked in Warsaw** (serving as Professor at the University of Warsaw from 1948 until his death in 1981). It was **Per Enflo** who traveled from Sweden to Warsaw in December 1972 to lecture on his counterexample and receive the live goose from Mazur.
- **Recommended Correction:** State Problem 153 accurately (uniform approximation on $[0,1]^2$ by finite linear combinations of products of one-variable sections $f(a_k, y)f(x, b_k)$), state that Grothendieck proved it equivalent to the **Approximation Property** (a weaker condition than having a Schauder basis, so Enflo's counterexample simultaneously resolved Banach's Basis Problem negatively), and write that **Enflo traveled to Warsaw**, where Mazur presented him with the live goose.

---

## Major Findings

### F3 — GRH Conditional Bound: "Smallest Prime" Is an Error for "Smallest Primitive Root" (Ch. 3, lines 1429–1431)
- **Severity:** Major (Mathematical Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 1429–1431):**
  > `Assuming GRH yields square-root error bounds on how evenly primes distribute across residue classes modulo~$q$, bounds the smallest prime or quadratic non-residue modulo~$p$ by a polynomial in $\ln p$,`
- **Mathematical Proof of Error:**
  "Smallest prime ... modulo $p$" is either ill-defined or mathematically false. The smallest prime congruent to $a \pmod p$ (with $\gcd(a,p)=1$) can exceed $p-1$ (for example, $a = p-1$, or trivially any prime $> p$); under GRH, the sharp conditional Linnik bound is $O(p^2 (\ln p)^2)$—which is **exponential** in $\ln p$ ($p^2 = e^{2\ln p}$), never polynomial in $\ln p$. The two celebrated polylogarithmic bounds conditional on GRH modulo a prime $p$ are for:
  - the smallest **quadratic non-residue** modulo $p$: $O((\ln p)^2)$ (Ankeny 1952; Bach 1990), and
  - the smallest **primitive root** modulo $p$: $O((\ln p)^6)$ (Wang 1959; Shoup 1992).
- **Recommended Correction:** Change `the smallest prime or quadratic non-residue modulo~$p$` to `the smallest primitive root or quadratic non-residue modulo~$p$`.

### F4 — OEIS Has No Dedicated `CONJ` Field (Ch. 4, lines 2030–2033)
- **Severity:** Major (Technical/Factual Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2030–2033):**
  > `Neil Sloane's On-Line Encyclopedia of Integer Sequences (OEIS, begun on file cards in 1964 and moved online in 1996) embeds dedicated \texttt{CONJ} fields directly beneath integer sequences, binding empirical formulas to exact sequence identifiers where counterexamples can be checked mechanically.`
- **Verification:**
  The OEIS internal format contains **no** `CONJ` field (its complete set of field prefix codes is `%I`, `%S/%T/%U`, `%N`, `%C` Comments, `%D` References, `%H` Links, `%F` Formula, `%Y` Crossrefs, `%A` Author, `%O` Offset, `%E` Extensions, `%e` Example, `%p` Maple, `%t` Mathematica, `%o` Prog, `%K` Keyword), nor does OEIS have an official `conj` keyword (proposals on OeisWiki/Seqfan to create a `conj` keyword were explicitly rejected). Conjectures are instead recorded in natural language inside the `COMMENTS` (`%C`) or `FORMULA` (`%F`) fields (often informally prefaced with `"Conjecture:"`).
- **Recommended Correction:** Revise to state that OEIS embeds conjectures directly within sequence `COMMENTS` and `FORMULA` entries (conventionally flagged with prose labels such as `"Conjecture:"`), binding empirical formulas to exact A-number identifiers.

### F5 — `Rekvenyi2020`: Wrong Year, Volume, Page Range, and Citation Key (Bibliography lines 5816–5820; cited 7× across Chs. 4–5)
- **Severity:** Major (Bibliographic Error)
- **Verbatim Quote (`references_numbered.txt`, lines 5816–5820):**
  > `\bibitem{Rekvenyi2020}`  
  > `Kamilla Rekv\'enyi,`  
  > ```Paul Erd\H{o}s's Mathematics as a Social Activity,''`  
  > `\emph{British Journal for the History of Mathematics} \textbf{35}, no.~2 (2020), 154--166.`
- **Primary-Source Proof (`2ac57c86-35d7-4391-807b-08c2aa130f15`):**
  The actual publication header in `2ac57c86-35d7-4391-807b-08c2aa130f15` reads:
  > `British Journal for the History of Mathematics, 2019, Vol. 34, No. 2, 134–142`  
  > `https://doi.org/10.1080/26375451.2019.1593036`  
  > `Paul Erdős’s mathematics as a social activity — Kamilla Rekvényi`
  The year (`2020` vs. `2019`), volume (`35` vs. `34`), page range (`154--166` vs. `134--142`), and citation key (`Rekvenyi2020`, cited at lines 2345, 2393, 2396, 2432, 2444, 2457, 2464) are all incorrect.
- **Recommended Correction:** Correct the entry to `\textbf{34}, no.~2 (2019), 134--142` and update the key to `Rekvenyi2019` (or retain key only if cross-chapter harmonization requires it, while fixing the metadata).

---

## Moderate Findings

### F6 — Ramsey Lower Bound $R(k) > 2^{k/2}$ Missing $k \ge 3$ and 1935/1947 Anachronism (Ch. 3, lines 1744–1747 & 1758–1760)
- **Severity:** Moderate (Mathematical & Chronological Error)
- **Verbatim Quotes (`conjecture_collated.tex`):**
  - Lines 1744–1747: `When Paul Erd\H{o}s proved in 1947 that the diagonal Ramsey number $R(k)$---the smallest vertex count~$N$ guaranteeing that any red--blue edge coloring of a complete graph contains a monochromatic $k$-clique---satisfies $R(k) > 2^{k/2}$`
  - Lines 1758–1760: `Since 1935, elementary pigeonhole arguments and Erd\H{o}s's random coloring had bracketed diagonal Ramsey numbers between $2^{k/2}$ and $4^{k}$.`
- **Proof:**
  1. Direct evaluation: $R(1) = 1 < \sqrt{2} = 2^{1/2}$ and $R(2) = 2 = 2^{2/2}$ (not strictly greater). Erdős's probabilistic calculation $\binom{\lfloor 2^{k/2}\rfloor}{k} 2^{1-\binom{k}{2}}$ equals $2.0$ at $k=1$, $1.0$ at $k=2$, and $< 1$ strictly for all $k \ge 3$. Primary source `28388774-4ef5-4036-b280-ad1ff49d6992` (Gowers 2000, p. 5) states the weaker inequality $R(k) \ge 2^{k/2}$ (which still requires $k \ge 2$).
  2. Chronology: Erdős and Szekeres proved the upper bound $R(k) \le \binom{2k-2}{k-1} < 4^k$ in **1935**, whereas Erdős's probabilistic lower bound $2^{k/2}$ was proved twelve years later in **1947**. The two-sided bracket $[2^{k/2}, 4^k]$ existed only from **1947** onward, not "Since 1935."
- **Recommended Correction:** Qualify $R(k) > 2^{k/2}$ with `for all $k \ge 3$` (or use $R(k) \ge 2^{k/2}$ for $k \ge 2$), and revise line 1758 to `Since 1935 and 1947, respectively, elementary pigeonhole arguments and Erd\H{o}s's random coloring had bracketed...` (or `Since 1947, ...`).

### F7 — `Tao2010Epsilon` Cites Volume I Instead of Volume II for Mazur's Swindle (Bibliography lines 5931–5935; cited 5× in Ch. 3 lines 1648–1670)
- **Severity:** Moderate (Bibliographic Error)
- **Verbatim Quote (`references_numbered.txt`, lines 5931–5935):**
  > `\bibitem{Tao2010Epsilon}`  
  > `Terence Tao,`  
  > `\emph{An Epsilon of Room, I: Real Analysis},`  
  > `Graduate Studies in Mathematics, vol.~117, American Mathematical Society, Providence, RI, 2010.`
- **Primary-Source Proof:**
  - `6b94acbf-0058-45eb-ba86-9ebb7b599f6e` (Tao, *An Epsilon of Room, I: Real Analysis*, GSM 117): The complete Table of Contents spans only Chapter 1 (*Real analysis*) and Chapter 2 (*Related articles*) and contains **no** section on Mazur's swindle.
  - `e5202767-d6ef-4d1c-aa5f-9a9e2cbaaf12` (Tao, combined blog preprint *An epsilon of room: pages from year three of a mathematical blog*): `"3.13. Mazur's swindle"` appears on page 505—which was published in **Volume II**: Terence Tao, *An Epsilon of Room, II: Pages from Year Three of a Mathematical Blog* (American Mathematical Society, Providence, RI, 2010, §1.13).
- **Recommended Correction:** Update `Tao2010Epsilon` (or add `Tao2010EpsilonII`) to cite *An Epsilon of Room, II: Pages from Year Three of a Mathematical Blog* (AMS, 2010) for the five Ch. 3 citations (lines 1648, 1650, 1658, 1666, 1670).

### F8 — Kirby's 1978 Problem List Page Count Doubled (40 Pages vs. 80 Pages) (Ch. 4, lines 2005–2008)
- **Severity:** Moderate (Documentary/Bibliographic Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2005–2008):**
  > `Robion Kirby's 1978 problem list in low-dimensional topology (which grew from an eighty-page conference compilation into a $380$-page annotated ledger by 1995)`
- **Verification:**
  Robion C. Kirby's original 1978 paper, *"Problems in low dimensional manifold theory"* (*Algebraic and Geometric Topology*, Proc. Symp. Pure Math., Vol. 32, Part 2, AMS, 1978, pp. 273–312), was **40 pages** long (`312 - 273 + 1 = 40`), not 80 pages (the manuscript appears to conflate the ~80 problems collected at the 1976 Stanford conference with the page count). Note also that the published edition cited in `Kirby1997` (bib lines 5556–5560, pp. `35--473`) spans **439 pages** (380 pages was the 1995 preprint length).
- **Recommended Correction:** Change `an eighty-page conference compilation` to `a forty-page conference compilation` (and optionally note `into a $380$-page 1995 preprint—$439$ pages in its 1997 published edition`).

### F9 — `erdosproblems.com` Count Outdated as of Dec 2026 Anchor & Mismatched Citation (Ch. 4, lines 2017–2018)
- **Severity:** Moderate (Contemporary 2026 Accuracy + Citation Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2017–2018):**
  > `and later indexed across roughly $1{,}177$ entries on Thomas Bloom's digital platform \texttt{erdosproblems.com}~\cite{ChungGraham1998}.`
- **Primary-Source Proof:**
  - `716f8753-c202-4241-9994-9733f79fa78a` (Thomas Bloom guest post on Terence Tao's blog, Oct. 6, 2026): `"The site now hosts 1221 problems"`.
  - `fbe85a1e-367c-4ac2-9c71-4a17e809fd08` (Plasma AI, Oct. 8, 2026): `"grown the catalog to 1,221 problems"`.
  - Furthermore, citing `\cite{ChungGraham1998}` for `erdosproblems.com` is chronologically mismatched (Chung & Graham's book predates Bloom's website by ~25 years; `\cite{Bloom2026}` already exists in the monograph's bibliography).
- **Recommended Correction:** Update `$1{,}177$` to `over $1{,}200$` (or `$1{,}221$` as of October 2026) and cite `\cite{Bloom2026}` alongside `\cite{ChungGraham1998}`.

### F10 — Perelman's Millennium Prize Refusal Date, Yau "25%" Attribution, and Kleiner–Lott Length (Ch. 5, lines 2499–2527)
- **Severity:** Moderate (Three Documentary/Chronological Conflations)
- **Verbatim Quotes (`conjecture_collated.tex`):**
  1. Lines 2524–2527: `four years later, in March 2010, after the Clay Mathematics Institute ruled that the refereed expositions by Kleiner--Lott and Morgan--Tian satisfied its publication statute, Perelman refused the one-million-dollar Millennium Prize as well~\cite{Krantz2011}.`
  2. Lines 2508–2514: `Yet in June 2006, at an international string-theory conference in Beijing, the geometer Shing-Tung Yau---chief editor of the \emph{Asian Journal of Mathematics} and mentor to Cao and Zhu---publicly suggested that Perelman had contributed merely a rough programmatic sketch (estimating Perelman's share of Geometrization at twenty-five percent) while Cao and Zhu had achieved ``the first complete and detailed proof''~\cite{NasarGruber2006}.`
  3. Lines 2499–2501: `Bruce Kleiner and John Lott (posting notes iteratively from 2003 onward, reaching nearly two hundred pages before publication in 2008)`
- **Verification:**
  1. **Refusal Date:** The Clay Mathematics Institute **announced the award** to Perelman on **March 18, 2010** (note also that CMI's official award citation credited all three verification teams—Kleiner–Lott, Morgan–Tian, *and* Cao–Zhu—not only the first two). Perelman formally **declined** the prize over three months later, announced by CMI on **July 1, 2010**.
  2. **"25%" Attribution & Venue:** The famous percentage split (>50% Hamilton, 25% Perelman, ~30% Chinese mathematicians—summing to >100%) was announced at a **June 3, 2006** press conference at the Morningside Center of Mathematics in Beijing by mathematician **Yang Le** (and reported via Xinhua), **not** uttered directly by Yau at the late-June *Strings 2006* conference in Beijing (where Yau promoted Cao and Zhu's paper as the crowning completion of the proof).
  3. **Kleiner–Lott Page Count:** Bibliography entry `MorganTian2007` (line 5739) itself lists Kleiner & Lott's published 2008 paper in *Geometry & Topology* 12, no. 5 (2008), pp. `2587--2855`—which is **269 pages** (`2855 - 2587 + 1 = 269`), not "nearly two hundred pages" (~192 pages was the May 2006 arXiv v1 preprint `math/0605667`).
- **Recommended Correction:** Distinguish CMI's March 2010 award announcement from Perelman's July 2010 formal refusal; attribute the 25% breakdown accurately to the June 3, 2006 Morningside Center press conference (Yang Le / Chinese press reports) while keeping Yau's *Strings 2006* promotion of Cao–Zhu distinct; and update Kleiner–Lott's published length to `$269$ pages` (from ~192 pages in the 2006 preprint).

### F11 — Papakyriakopoulos (1957) PNAS Paper Does Not Contain the Loop Theorem & Tower Proof Oversimplification (Ch. 5, lines 2640–2650)
- **Severity:** Moderate (Documentary & Mathematical Precision Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2640–2650):**
  > `Only in November 1956 (published in 1957) did Christos Papakyriakopoulos, working in quiet isolation at the Institute for Advanced Study, genuinely prove Dehn's Lemma (alongside the Loop and Sphere Theorems)~\cite{Papakyriakopoulos1957}. Rather than attempting Dehn's surgery directly inside the original $3$-manifold~$M$, Papakyriakopoulos invented the \emph{tower construction}: alternately taking regular prismatic neighborhoods of the singular disk and lifting them to universal covering spaces, unwrapping the ambient fundamental group layer by layer until a finite height of the tower yielded disjoint preimage double curves on which Dehn's 1910 switching cut could at last be executed safely without creating new singularities~\cite{Papakyriakopoulos1957}.`
- **Primary-Source Proof (`c4b2f5a6-d8f3-4ce9-ba02-182b5848c14d`, C. D. Papakyriakopoulos, *PNAS* 43, no. 1, Jan. 15, 1957, pp. 169–172; communicated Nov. 15, 1956):**
  1. **Loop Theorem absent from the cited paper:** `c4b2f5a6-d8f3-4ce9-ba02-182b5848c14d` announces and proves **Dehn's Lemma** (Theorem 1), the **Sphere Theorem** (Theorem 2), the asphericity of knots and unsplit links (Theorem 3), and Hopf's conjecture (Theorem 4). It does **not** prove (or mention) the **Loop Theorem**, which Papakyriakopoulos proved in a *separate* 1957 paper, *"On solid tori,"* *Proc. London Math. Soc.* (3) 7 (1957), 281–299.
  2. **Tower construction two-case split:** In `c4b2f5a6-d8f3-4ce9-ba02-182b5848c14d` (p. 171), reaching the top of a tower (where $V_n$ is simply connected) does **not** automatically yield disjoint preimage double curves for Dehn's cut. Rather, it splits into two cases depending on the complexity $(t(D), d(D))$:
     - **Case (1) ($d(D_n) > 0$):** One does *not* perform Dehn's cut at all; by Seifert's theorem, $\partial V_n$ consists of $2$-spheres, and taking a $2$-cell on a boundary $2$-sphere projects to a singular disk in $M$ of strictly smaller complexity.
     - **Case (2) ($d(D_n) = 0$):** Only here do the preimage curves become simple closed curves permitting Dehn's cut. Moreover, a single tower only strictly reduces $(t(D), d(D))$ by one step and must be iterated inductively.
- **Recommended Correction:** Remove `Loop and` from the parenthetical tied to `Papakyriakopoulos1957` (or note that he proved the Loop Theorem in a companion 1957 paper *"On solid tori"*), and refine the tower description to note that each tower reduces the singularity complexity (via boundary $2$-spheres at the top of the tower or Dehn cuts once triple points vanish) by finite induction.

### F12 — Appel & Haken Unavoidable Set Count: "1,936 ... shortly trimmed to 1,476" Conflates 1976–1977 with 1989 (Ch. 5, lines 2713–2715)
- **Severity:** Moderate (Chronological/Documentary Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2713–2715):**
  > `they constructed an \emph{unavoidable set} of $1{,}936$ planar ring configurations (shortly trimmed to $1{,}476$),`
- **Primary-Source Proof (`e3016453-d787-4149-b086-878d2fd817d2`, Tymoczko 1979, pp. 67–69; plus Appel & Haken 1977, 1989):**
  - The July 1976 announcement had **1,936** configurations.
  - The published 1977 *Illinois Journal of Mathematics* papers (`AppelHaken1977`) listed **1,834** configurations (noting 1,482 were needed, and later trimming 429 to leave 1,405; Tymoczko 1979, `e3016453-d787-4149-b086-878d2fd817d2`, p. 68–69).
  - The exact count **1,476** comes from Appel and Haken's **1989** book *Every Planar Map is Four Colorable* (*Contemporary Mathematics*, vol. 98, AMS, 1989)—**twelve to thirteen years later**, not "shortly trimmed."
- **Recommended Correction:** Change `(shortly trimmed to $1{,}476$)` to `(trimmed to $1{,}834$ in their 1977 journal publication and to $1{,}476$ in their 1989 monograph)`.

### F13 — Hales (2005) *Annals of Mathematics* Published *Without* the Proposed Editorial Disclaimer (+ 121-Page Fencepost) (Ch. 5, lines 2790–2795)
- **Severity:** Moderate (Documentary Error + Fencepost Count)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2790–2795):**
  > `the \emph{Annals of Mathematics} published the $120$-page human-readable core of Hales's paper in 2005 (relegating the computational parts to \emph{Discrete \& Computational Geometry}) accompanied by an explicit editorial disclaimer stating that for computer-assisted papers, human referees check the conceptual framework and plausibility of the method without guaranteeing the absence of software bugs~\cite{Hales2005}.`
- **Verification:**
  1. **Disclaimer was dropped:** Although *Annals* editor Robert MacPherson and the board initially **planned** to attach a cautionary disclaimer to Hales's paper, mathematician **John Conway** (among others) objected strongly that a flagship journal should not publish a theorem with an asterisked caveat. The *Annals* editors **dropped the attached disclaimer**, publishing Hales's 2005 paper *without* a disclaimer on the article itself (instead issuing a separate general editorial policy statement on computer-assisted proofs).
  2. **Page count fencepost:** Bibliography line 5450 cites `Hales2005` as pp. `1065--1185`, which is **121 pages** (`1185 - 1065 + 1 = 121`), not 120 pages.
- **Recommended Correction:** State that the *Annals* initially proposed an explicit disclaimer on Hales's 121-page paper (before dropping the attached disclaimer after objections from Conway and others, while adopting a separate general editorial policy on computer-assisted papers).

### F14 — Origin of the *abc* Conjecture Misstated as "Independently" in 1985 and 1988 (Ch. 5, lines 2831–2832)
- **Severity:** Moderate (Historical/Attribution Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2831–2832):**
  > `the \emph{abc} conjecture, formulated independently by David Masser in 1985 and Joseph Oesterl\'e in 1988~\cite{Oesterle1988}.`
- **Primary-Source Proof (`172d221f-5696-4bf4-b48b-d41d55acb559`, Wikipedia *abc conjecture*):**
  > `"The abc conjecture (also known as the Oesterlé–Masser conjecture) is a conjecture in number theory that arose out of a discussion of Joseph Oesterlé and David Masser in 1985."`
  Oesterlé and Masser did **not** formulate the conjecture independently three years apart: Oesterlé first raised the question in a **1985** discussion with Masser (motivated by Szpiro's conjecture), and Masser sharpened it into the modern $\varepsilon$-formulation in **1985** at Imperial College (by analogy with the Mason–Stothers theorem). **1988** is solely the publication year of Oesterlé's *Séminaire Bourbaki* exposition (`Oesterle1988`, Exp. 694).
- **Recommended Correction:** Change `formulated independently by David Masser in 1985 and Joseph Oesterl\'e in 1988` to `formulated in 1985 by Joseph Oesterl\'e and David Masser (and popularized in Oesterl\'e's 1988 S\'eminaire Bourbaki exposition)`.

### F15 — Anachronistic Citation of `Oesterle1988` for Noam Elkies's 1991 Theorem (Ch. 5, lines 2861–2862)
- **Severity:** Moderate (Bibliographic/Chronological Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2860–2862):**
  > `alongside sweeping generalizations of Klaus Roth's theorem on rational approximations and Noam Elkies's deduction of Gerd Faltings's finiteness theorem for rational points on higher-genus curves~\cite{Oesterle1988}.`
- **Verification:**
  Noam D. Elkies proved that the *abc* conjecture implies Mordell's Conjecture / Faltings's Theorem (indeed, an effective version of it) in **1991**: *"ABC implies Mordell,"* *International Mathematics Research Notices* (IMRN) **1991**, no. 7, pp. 99–109. A 1988 Bourbaki report (`Oesterle1988`) cannot support a 1991 theorem.
- **Recommended Correction:** Add a bibliography entry for Elkies (1991) (or remove `Oesterle1988` from covering Elkies's deduction and cite Elkies 1991 directly).

### F16 — IUTT $\Theta$-Link Parameter Misidentified as "$p$-adic Frobenius Parameter" Instead of Local Tate Parameter (Ch. 5, lines 2911–2913)
- **Severity:** Moderate (Mathematical Terminology Error)
- **Verbatim Quote (`conjecture_collated.tex`, lines 2910–2914):**
  > `by passing data across a ``$\Theta$-link'' relating two incompatible arithmetic theaters (roughly, scaling local $p$-adic Frobenius parameters quadratically by $q \mapsto q^{j^{2}}$ for $j = 1, \dots, (\ell-1)/2$)`
- **Verification:**
  In Mochizuki's IUTT and Scholze–Stix's 2018 report (*Why abc Is Still a Conjecture*), the local quantity $q$ (or $q_v$) being raised to powers $q^{j^2}$ (actually $q^{j^2/2\ell}$ in the theta-pilot normalization) is the **local Tate parameter** (the multiplicative period uniformizer of a Tate elliptic curve at a $p$-adic place $v$ of bad multiplicative reduction), **not** a "$p$-adic Frobenius parameter." The manuscript conflates the Tate parameter $q$ with Mochizuki's categorical terminology ("Frobenioids" / "Frobenius-like" objects).
- **Recommended Correction:** Replace `local $p$-adic Frobenius parameters` with `local $p$-adic Tate parameters` (or `local multiplicative Tate parameters $q_v$`).

### F17 — Mochizuki 2021 *PRIMS* Page Count Fencepost Error: 722 vs. 723 / 721 (Ch. 5, line 2934 vs. bib line 5732)
- **Severity:** Moderate (Internal Contradiction / Fencepost Arithmetic Error)
- **Verbatim Quotes:**
  - Ch. 5, line 2934: `published all four IUTT monographs across a $722$-page special issue~\cite{Mochizuki2021}.`
  - Bibliography, line 5732: `\emph{Publications of the Research Institute for Mathematical Sciences} \textbf{57}, no.~1--2 (2021), 1--723.`
- **Proof:**
  An inclusive page span `1--723` contains $723 - 1 + 1 = \mathbf{723}$ **pages** (not 722; a textbook `723 - 1 = 722` fencepost slip). More precisely, *PRIMS* Vol. 57, no. 1–2 consists of a 2-page editorial foreword (pp. 1–2) followed by Mochizuki's four IUTT papers on pp. 3–207, 209–401, 403–626, and 627–723 (**721 pages** of IUTT text within a **723-page** special issue).
- **Recommended Correction:** Change `$722$-page special issue` to `$723$-page special issue` (or `$721$ pages across a $723$-page special issue`).

---

## Minor & Typographical Findings

### F18 — Analytic Continuation Omitted When Defining $\zeta(s)$ and $L(s, \chi)$ on the Critical Strip (Ch. 3, lines 1415–1425)
- **Severity:** Minor (Mathematical Precision)
- **Verbatim Quote (lines 1415–1425):**
  > `Whereas Bernhard Riemann's 1859 hypothesis concerned the single series $\zeta(s) = \sum_{n=1}^{\infty} n^{-s}$ ... Attaching each character $\chi$ to its own Dirichlet $L$-series $L(s, \chi) = \sum_{n=1}^{\infty} \chi(n)n^{-s}$, GRH asserts that for every Dirichlet character ... every nontrivial zero of $L(s, \chi)$ inside the critical strip $0 < \operatorname{Re}(s) < 1$ lies on the vertical line $\operatorname{Re}(s) = 1/2$.`
- **Issue:** The Dirichlet series $\sum_{n=1}^{\infty} n^{-s}$ diverges everywhere on $\operatorname{Re}(s) \le 1$ (including the entire critical strip $0 < \operatorname{Re}(s) < 1$), and $L(s,\chi)$ for principal characters likewise diverges there. Zeros in the critical strip belong to the **analytic continuation** of $\zeta(s)$ and $L(s,\chi)$.
- **Fix:** Add `(analytically continued to the complex plane)` when introducing $\zeta(s)$ and $L(s,\chi)$.

### F19 — Generalized Schoenflies Theorem: Mazur (1959) Required Extra Regularity Hypothesis Removed by Morton Brown (1960) (Ch. 3, lines 1645–1648)
- **Severity:** Minor (Historical/Mathematical Nuance)
- **Verbatim Quote (lines 1645–1648):**
  > `requiring a local ``collar'' thickening hypothesis around the embedded sphere~\cite{Darmon2022}. To prove that collared embeddings are topologically standard, Mazur introduced an infinite cancellation maneuver that instantly entered topological folklore as \emph{Mazur's swindle}~\cite{Mazur1959,Tao2010Epsilon}.`
- **Issue:** Mazur's 1959 paper did not prove the full theorem for *all* bicollared embeddings; his proof required an additional local regularity ("niceness") condition at a point. **Morton Brown (1960)** removed that extra hypothesis to establish the full bicollared Generalized Schoenflies Theorem, for which Mazur and Brown jointly received the 1966 AMS Veblen Prize.
- **Fix:** Briefly note that Mazur (1959) proved the theorem under a mild local regularity hypothesis, which Morton Brown removed in 1960.

### F20 — Fontaine–Mazur Conjecture Chronology Compressed into 1989 (Ch. 3, lines 1681–1695)
- **Severity:** Minor (Chronological Precision)
- **Verbatim Quote (lines 1681–1695):**
  > `and in 1989 introduced the universal \term{deformation ring} $R$ of a Galois representation ... Paired with the Fontaine--Mazur Conjecture characterizing which global $p$-adic Galois representations arise from algebraic geometry, Galois deformation theory was forged while flagship conjectures remained open---and within five years supplied the exact algebraic engine through which Wiles and Richard Taylor proved semistable Modularity~\cite{Darmon2022}.`
- **Issue:** Mazur's deformation theory dates to **1989** (five years before 1994), whereas the **Fontaine–Mazur Conjecture** was formulated in **1993** (published 1995), contemporaneous with Wiles's announcement rather than five years before it.
- **Fix:** Insert `(1993)` after `Fontaine--Mazur Conjecture` or separate its mention from the `within five years` clause.

### F21 — Taniyama–Shimura–Weil: Immediate Conductor Checks Attributed to Birch & Swinnerton-Dyer Instead of Serre (Ch. 4, lines 2254–2256)
- **Severity:** Minor (Source Attribution Precision)
- **Verbatim Quote (lines 2254–2256):**
  > `Bryan Birch, Peter Swinnerton-Dyer, Weil, and others immediately checked small conductors by hand and machine, finding exact matches every time~\cite{Harris2020}.`
- **Primary-Source Check (`644fa6bc-54cd-45ee-ab2d-049215f6da80`, Harris 2020):**
  In `Harris2020`, the person explicitly quoted as immediately verifying small conductors (e.g., $N < 11$, $N=16$) within hours after Weil explained his conductor criterion in a Quartier Latin coffeehouse (summer 1966) is **Jean-Pierre Serre**—not Birch and Swinnerton-Dyer (who are discussed for their BSD computations and later Antwerp elliptic-curve tables).
- **Fix:** Include **Serre** first among those who immediately checked small conductors (`Serre, Weil, and shortly thereafter computational tabulators such as Birch and Swinnerton-Dyer...`).

### F22 — Granville (2023) Essay vs. *Quanta* Interview Title Conflation (Ch. 4, lines 2299–2301)
- **Severity:** Minor (Documentary Precision)
- **Verbatim Quote (lines 2299–2301):**
  > `In a 2023 essay and interview titled \emph{Why Mathematical Proof Is a Social Compact}, the number theorist Andrew Granville argued the opposite`
- **Primary-Source Proof:**
  - `30b725d5-f7c0-481d-86cc-7334e74c091a`: *"Why Mathematical Proof Is a Social Compact"* is the title of Jordana Cepelewicz's August 31, 2023 *Quanta Magazine* **interview** with Granville.
  - `c5c0eefe-edfe-4638-9d25-2e6e3464b746` (*Annals of Mathematics and Philosophy*, Vol. 1, No. 2, 2023, pp. 25–90): Granville's 2023 **essay** itself is titled *"Accepted proofs: Objective truth, or culturally robust?"*.
- **Fix:** Revise to `In a 2023 essay and accompanying \emph{Quanta Magazine} interview (\emph{Why Mathematical Proof Is a Social Compact}), the number theorist Andrew Granville argued...`

### F23 — Selberg's Fundamental Formula: Implicit Ordered-Pairs Convention (Ch. 5, lines 2416–2418)
- **Severity:** Minor (Mathematical Clarity)
- **Verbatim Quote (lines 2416–2418):**
  > `\[\sum_{p \le x} (\ln p)^{2} + \sum_{pq \le x} (\ln p)(\ln q) = 2x \ln x + O(x)\]`
- **Verification:** Stateless Python 3 evaluation at $x = 10^3, 10^4, 5 \times 10^4$ confirms that $(\text{LHS} - 2x\ln x)/x \approx -4.65 = O(1)$ **if and only if** the second sum runs over **ordered pairs** $(p,q)$ of primes with $pq \le x$ (summing over unordered pairs $p \le q$ yields $\frac{3}{2}x\ln x + O(x)$ instead of $2x\ln x + O(x)$). While standard in analytic number theory, stating `(summed over ordered prime pairs $p, q$)` prevents misreading by broader audiences.

### F24 — Fermat-from-*abc* Proof: Implicit Coprimality Hypothesis & Overstated Effectivity Requirement (Ch. 5, lines 2856–2860)
- **Severity:** Minor (Mathematical Precision)
- **Verbatim Quote (lines 2856–2860):**
  > `Assuming an effective constant $K_{\varepsilon}$ yields a three-line proof of Fermat's Last Theorem for large exponents (if $x^{n} + y^{n} = z^{n}$, then $\operatorname{rad}(x^{n}y^{n}z^{n}) \le xyz < z^{3}$, requiring $z^{n} < K_{\varepsilon} z^{3(1+\varepsilon)}$, which bounds~$n$ outright)`
- **Issue:**
  1. Applying the *abc* inequality to $(x^n, y^n, z^n)$ requires reducing first to a primitive solution with **$\gcd(x, y, z) = 1$** (and $x, y, z \in \mathbb{Z}_{>0}$, ensuring $z \ge 2$).
  2. Any constant $K_\varepsilon$—even an **ineffective** one—already bounds $n$ for sufficiently large exponents ($2^{n - 3(1+\varepsilon)} \le z^{n - 3(1+\varepsilon)} < K_\varepsilon \implies n < 3(1+\varepsilon) + \log_2 K_\varepsilon$). An **effective** constant is needed specifically to make the exponent bound *explicitly computable* (so that finitely many remaining exponents can be checked directly).
- **Fix:** State `for a coprime positive solution $x^{n} + y^{n} = z^{n}$` and clarify that *abc* bounds $n$ outright (with an effective $K_\varepsilon$ making the threshold explicitly computable).

### F25 — LaTeX Math-Mode & Typographical Slips Across Chapters 3–5 (8 Locations)
- **Severity:** Minor (Typographical)
- **Exact Locations (`conjecture_collated.tex`):**
  1. **Line 1517:** `(K, f) and (L, g)` in plain text $\rightarrow$ `$(K, f)$ and $(L, g)$`.
  2. **Line 1642:** `(n-1)-dimensional` in plain text $\rightarrow$ `$(n-1)$-dimensional`.
  3. **Line 1686:** `mod-~$p$` inserts an unwanted non-breaking space after the hyphen (`mod- p`) $\rightarrow$ `mod-$p$`.
  4. **Line 1798:** `(4, 2, 1)` in plain text $\rightarrow$ `$(4, 2, 1)$`.
  5. **Line 1803:** `(4, 2, 1)` in plain text $\rightarrow$ `$(4, 2, 1)$`.
  6. **Line 2187:** `weight-~$2$` inserts an unwanted space after the hyphen (`weight- 2`) $\rightarrow$ `weight-$2$`.
  7. **Line 2847:** `(a, b, c)` in plain text $\rightarrow$ `$(a, b, c)$`.
  8. **Line 2893:** `Papers~$I$ and~II` mixes italic math `$I$` with roman `II` $\rightarrow$ `Papers~I and~II`.

---

## Spot-Checked & Verified Accurate Claims

The following substantive mathematical, historical, and documentary claims across Chapters 3–5 were actively verified against first principles, Python 3 calculations, and allowlisted primary sources and found **accurate**:

| Ch. / Lines | Claim Verified | Verification Source / Method |
|---|---|---|
| Ch. 3, 1362 | Jaffe & Quinn (1993) epigraph on "speculative mathematics" | Primary bibliographic check (`JaffeQuinn1993`) |
| Ch. 3, 1434–1442 | Miller (1976) ERH deterministic poly-time primality test; 26 yrs later AKS (2002, pub. 2004) unconditional test in $\mathsf{P}$ | Primary bibliographic check (`AgrawalKayalSaxena2004`) |
| Ch. 3, 1458–1477 | Frey curve $y^2 = x(x-a^p)(x+b^p)$, Oberwolfach 1984; Serre $\varepsilon$-conjecture; Ribet summer 1986 proof | First principles + `644fa6bc-54cd-45ee-ab2d-049215f6da80` |
| Ch. 3, 1524–1571 | *Hauptvermutung*: Steinitz & Tietze 1908; Alexander 1915 simplicial approx.; Seifert–Threlfall 1934; Radó 1925; Moise 1952; Milnor 1961 polyhedral counterexample in dim $\ge 6$; Kirby–Siebenmann 1969–70 dim $m \ge 5$, $\kappa(M) \in H^4(M;\mathbb{Z}/2\mathbb{Z})$, $H^3(M;\mathbb{Z}/2\mathbb{Z})$ | `442feb74-ff62-4c40-af68-e749e5af7c9c` (Ranicki) |
| Ch. 3, 1595–1636 | $x^p+y^p = \prod_{k=0}^{p-1}(x+\zeta_p^k y)$ for odd prime $p$; Lamé March 1, 1847 Paris Academy & Liouville objection; Kummer UFD failure at $p=23$; ideal numbers 1846–47; irregular primes $<100$ are exactly $\{37, 59, 67\}$; Dedekind 1871 ideals | Python Bernoulli-number verification ($p \mid \operatorname{num}(B_{2k})$ gives $\{37,59,67\}$) + historical check |
| Ch. 3, 1639–1690 | Barry Mazur born 1937 (age 21 in 1958–59); Mazur–Wiles 1984 Iwasawa Main Conjecture over $\mathbb{Q}$; 15 rational torsion subgroups (1977) via Eisenstein ideal; universal deformation ring $R \cong \mathbb{T}$ (1989) | `37fb3b1b-88e2-4d7b-9fc9-aa65de05f7fb` (Darmon 2022) |
| Ch. 3, 1716–1784 | Gowers (2000) two verbatim maxims; Atiyah 1984 interview; Milman/Dvoretzky; Szemerédi Regularity Lemma; Campos–Griffiths–Morris–Sahasrabudhe 2023 breaking $4^k$; Calegari (Dec. 2012) Ribet 1976 lemma & Deligne 1973/74 tensor power trick | `28388774-4ef5-4036-b280-ad1ff49d6992` (Gowers 2000) & `09159f78-b06c-475c-bd26-9b4ed0352ced` (Calegari 2012) |
| Ch. 3, 1792–1824 | Collatz 1937: $n=7 \to$ peak $52$, $16$ steps to $1$; $n=27 \to$ peak $9{,}232$, $111$ steps to $1$; verified past $2^{68}$; Conway 1972 undecidability; Tao 2019 (pub. 2022) almost all orbits (logarithmic density) | Stateless Python 3 trajectory verification |
| Ch. 4, 1849–1910 | Hilbert epigraph verbatim; Wednesday Aug. 8, 1900 Sorbonne Paris ICM; 10 problems aloud / 23 published; Gergonne quote; Weyl "honors class" | `750c5d44-4525-48e7-872f-ac5903f671be` (Hilbert 1900) |
| Ch. 4, 1912–1963 | Landau 1912 four problems; Taniyama Sept. 1955 Tokyo–Nikkō 36 problems (Problems 12 & 13, suicide Nov. 1958 age 31); Smale 18 problems (1998); Clay Millennium 7 problems (May 2000, $1M, 2-yr rule); DARPA 23 challenges (2007) | `644fa6bc-54cd-45ee-ab2d-049215f6da80`, `e02bd654-4ba0-4f5c-a793-db3d8ad673a1` |
| Ch. 4, 1964–2012 | Scottish Book 1935–1941 Lwów, 193 problems, Łucja Banach, Ulam 1957 Los Alamos; Kourovka Notebook Feb. 16, 1965 ski base near Sverdlovsk, Kargapolov & Merzljakov, 21st ed. 2026 Khukhro & Mazurov, >500 authors; Thurston 1982 24 questions (22 resolved); Arnold 1956–2003; Guy *UPNT* 1981 / 3rd ed. 2004 (6 sections); LMFDB 2007 | `1be4e0a0-c7f4-4c97-99f2-afe3a8f7e192` (Kourovka 21st ed. 2026) |
| Ch. 4, 2050–2170 | Merton 1957; Stigler's Law 1980; Pell's equation misattribution; Klein/Poincaré Fuchsian & Kleinian groups; Beppo Levi 1908 Rome ICM / Ogg conjecture; Serre *FAC* March 1955 p. 243 (`on ignore`) quote; Grothendieck Feb. 1955 letter; Serre 1958 Dubreil splitting theorem; Quillen–Suslin 1976 | `a115dc1b-39f8-4db3-bec4-1b52096aaa92` (Asok 2024), `37fb3b1b-88e2-4d7b-9fc9-aa65de05f7fb` (Darmon 2022) |
| Ch. 4, 2172–2286 | Lang Nov. 1995 *Notices AMS*; Weil 1967 *Math. Ann.* conductor $N$ & quote; Shimura 1964 IAS; Breuil–Conrad–Diamond–Taylor 1999 (pub. 2001) Modularity Theorem | `644fa6bc-54cd-45ee-ab2d-049215f6da80` (Harris 2020), `e02bd654-4ba0-4f5c-a793-db3d8ad673a1` (Harris 2016) |
| Ch. 4, 2308–2338 | Descartes triangle reference in Granville *Quanta* interview; René Thom 1994 *Bull. AMS* 30(2) pp. 203–204 ethical norm | `30b725d5-f7c0-481d-86cc-7334e74c091a` (Granville 2023), `fcee80b1-b163-4dc4-af38-8980ae342bb0` (Thurston 1994) |
| Ch. 5, 2370–2468 | Tymoczko 1979 epigraph verbatim; Hardy 1921 Copenhagen; Selberg spring 1948 IAS & Turán/Erdős July 1948; Hermann Weyl mediation; Selberg *Annals* 1949, Erdős withdrew from *Bull. AMS* & pub. *PNAS* 1949; Fields 1950, Cole 1951 | `e3016453-d787-4149-b086-878d2fd817d2` (Tymoczko 1979), `2ac57c86-35d7-4391-807b-08c2aa130f15` (Rekvényi 2019) |
| Ch. 5, 2483–2523 | Perelman Nov. 2002–July 2003 3 arXiv preprints = 68 pp. (39+22+7); Morgan–Tian 2007 = 473 pp.; Cao–Zhu June 2006 = 328 pp. & Dec. 2006 erratum; Madrid Aug. 2006 Fields Medal refusal | Primary bibliographic verification |
| Ch. 5, 2550–2639 | Wiles June 23, 1993 Cambridge; *Inventiones* 6 chapters / 6 referees; Katz & Illusie Ch. 3; late Aug. 1993 Euler-system gap; Dec. 1993 statement; Sept. 1994 fix; May 1995 *Annals*; Kempe 1879 / Heawood 1890 (11 yrs / 86 yrs); Dehn 1910 / Kneser 1929 (19 yrs / 28 yrs to 1957); Dulac 1923 (144 pp.) / Ilyashenko 1981 (58 yrs) / Ilyashenko 1991 & Écalle 1992 | `c4b2f5a6-d8f3-4ce9-ba02-182b5848c14d`, `37fb3b1b-88e2-4d7b-9fc9-aa65de05f7fb`, `e3016453-d787-4149-b086-878d2fd817d2` |
| Ch. 5, 2701–2813 | Appel–Haken–Koch July 1976, 1,200 hrs IBM 370; RSST 1996 (633 configs); Gonthier–Werner Dec. 2004 Coq / 2008 *Notices*; Kepler 1611, $\pi/\sqrt{18} \approx 0.74048$, Gauss 1831, 387 yrs to Aug. 1998; L. Fejes Tóth 1953; G. Fejes Tóth 12 referees / 4 yrs / 2003 "99%"; Flyspeck Jan. 2003–Aug. 2014, Hales + 21 collaborators (`Hales2017` = 22 authors) | Python check ($\pi/\sqrt{18} = 0.74048049$, 22 authors in `Hales2017`) + `9cce7224-bc8d-4ccf-9b97-90b75d968e25` |
| Ch. 5, 2834–2950 | *abc* examples ($\operatorname{rad}(16)=2$, $\operatorname{rad}(72)=6$, $1+8=9$, $3+125=128$); Mochizuki Aug. 2012 (4 preprints >500 pp.); Oxford Dec. 2015, Kyoto July 2016; Scholze–Stix March 2018 visit & Sept. 2018 10-page report on Cor. 3.12 / Thm. 3.11; March 2021 *PRIMS*; Joshi 2025 (`arXiv:2505.10568`) assessment | `172d221f-5696-4bf4-b48b-d41d55acb559` (Wikipedia *abc*), `d72cc1e3-fa6b-428f-b9d7-d6ceb0e32c36` (Joshi 2025) |
