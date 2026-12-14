# Goldfish Pass M4 Audit Report — Part IV (Chapters 8–9 & Epilogue)

- **Auditor Role:** Clean-Room Technical, Mathematical, and Documentary Fact-Checker (Pass M4)
- **Manuscript Scope:** *Conjecture: How Unsolved Problems Begin, Endure, and End* by James F. Walters — Part IV (`slice_4_part4_epilogue.txt`, `conjecture_collated.tex` lines 4016–5092) and cited entries in `references_numbered.txt` (lines 5093–6042)
- **Temporal Anchor:** December 2026
- **Primary Sources Audited:** Allowlisted notebook sources (`3679ca0a-c467-4f3c-8bf8-3c146524bdfb`, via `source_get_content` strictly from `primary_sources_allowlist.txt`) supplemented by direct verification of primary arXiv/journal/official documentation.

---

## Executive Summary of Findings

| Severity Tier | Count | Finding IDs |
|---|---:|---|
| **CRITICAL** (Direct mathematical/factual falsehoods, misidentified people, inverted official specs) | **4** | C1, C2, C3, C4 |
| **MAJOR** (Chronological inversions, misattributed papers/quotes, major bibliographic errors, unsubstantiated statistics) | **7** | M1, M2, M3, M4, M5, M6, M7 |
| **MODERATE** (Institutional/acronym errors, mischaracterized benchmarks/theorems, secondary coinage presented as established sociology) | **7** | D1, D2, D3, D4, D5, D6, D7 |
| **MINOR / PRECISION** (Signatory/date/count nuances, author ordering, version dates) | **5** | P1, P2, P3, P4, P5 |
| **Total Discrepancies** | **23** | |

---

## 1. CRITICAL DISCREPANCIES

### [C1] False Claim That Human Specialists "Hard-Coded the Numerical Answer 2" into IMO 2024 Problem 6 for AlphaProof
- **Location:** `conjecture_collated.tex`, lines **4185–4188** (Chapter 8, *Search in a Type-Checked Arena and Sarnak's Test*)
- **Verbatim Manuscript Text:**
  > `and on Problem~$6$, human specialists had to translate the informal English question into Lean beforehand---including hard-coding the numerical answer~$2$ directly into the formal theorem statement for \textsc{AlphaProof} to verify~\cite{AlphaProof2024}.`
- **Primary Source Evidence & Refutation:**
  - **Notebook Source `c2ff1407-44de-432e-966a-ac488762a956`** (*"AI achieves silver-medal standard solving International Mathematical Olympiad problems" — LessWrong*) and **`4c122e97-ced2-45bd-843e-3360f1ceb552`** (*Overview of AlphaProof and AlphaGeometry 2*) quote DeepMind's official July 25, 2024 technical announcement verbatim:
    > `"AlphaProof solved two algebra problems and one number theory problem by determining the answer and proving it was correct."`
  - Moreover, `c2ff1407-44de-432e-966a-ac488762a956` explicitly documents that the claim that the answer `2` was hard-coded was a retracted Manifold rumor, directly refuted by IMO 2024 grader **W. T. Gowers** (`https://x.com/wtgowers/status/1816839783034843630`):
    > `"It wasn't told what to prove. To get round that difficulty, it generated several hundred guesses (many of which were equivalent to each other). Then it ruled out lots of them by finding simple counterexamples, before ending up with a small shortlist that it then worked on."`
- **Diagnosis & Required Correction:** Human specialists manually translated the English problem statements into Lean (which is true), but they did **not** hard-code the numerical answer `2` into Problem 6. AlphaProof autonomously generated candidate answers, eliminated false ones via counterexamples, and proved `2` was optimal. Delete the clause `"---including hard-coding the numerical answer~$2$ directly into the formal theorem statement for \textsc{AlphaProof} to verify"`.

---

### [C2] Misstatement of the Official Clay Millennium Prize Navier–Stokes Specification as "Homogeneous Source-Free"
- **Location:** `conjecture_collated.tex`, lines **4224–4228** (Chapter 8, *Search in a Type-Checked Arena and Sarnak's Test*)
- **Verbatim Manuscript Text:**
  > `Popular press outlets immediately ran headlines proclaiming that artificial intelligence had solved a million-dollar Clay Millennium Prize Problem outright~\cite{Gamburd2026}---glossing over both the mathematical distinction between inhomogeneous equations with external source terms and the homogeneous source-free Clay Millennium specification, and the fact that at the moment of announcement not a single human mathematician had read the $166$-page derivation or its $616{,}000$-line Lean file from beginning to end~\cite{Gamburd2026}.`
- **Primary Source Evidence & Refutation:**
  - **Charles Fefferman's official Clay Mathematics Institute Millennium Prize Problem statement** (*Existence and Smoothness of the Navier–Stokes Equation*, 2000/2006) explicitly lists **four** distinct statements—**(A)**, **(B)**, **(C)**, and **(D)**—proving *any one* of which satisfies the official prize condition. Only **(A)** and **(B)** (global existence and smoothness on $\mathbb{R}^3$ and $\mathbb{T}^3$) require zero external force ($f \equiv 0$). Statements **(C)** and **(D)** (breakdown / finite-time singularity on $\mathbb{R}^3$ and $\mathbb{T}^3$) **explicitly permit a smooth, rapidly decaying external forcing term $f(x,t)$**.
  - **Notebook Source `8ce6544b-0e0b-4874-a9b0-ee20d7384e36`** (*How Far Have AIs Solved Difficult Mathematical Problems? 2026 Achievements and Controversies in the Mathematical Community*, Oct 28, 2026) confirms this exact nuance regarding OpenAI's September 8, 2026 release:
    > `"Scope: The proof is for equations with a smooth external force (forcing term) added. While the Clay Mathematics Institute's official problem statement allows for this form, many experts consider the equation without external force to be the 'main target,' and OpenAI itself does not intend to claim the prize money."`
- **Diagnosis & Required Correction:** Calling the official Clay Millennium specification `"homogeneous source-free"` is mathematically false. Revise to distinguish between the **forced breakdown clauses (C)/(D)** formally permitted by Fefferman's official Clay specification and the **unforced ($f \equiv 0$) homogeneous equation** widely regarded by PDE analysts as the core physical and mathematical target (and note that OpenAI stated it would not claim the prize).

---

### [C3] Triple Factual Error on Alpöge, Buckmaster, & Coiculescu (2026): Wrong Release Date ("August 15, 2026"), Wrong Method ("Human Preprints"), and Wrong First Name ("Maria Coiculescu")
- **Location:** `conjecture_collated.tex`, lines **4210–4215** (Chapter 8); `references_numbered.txt`, lines **5128–5134** (`\bibitem{AlpogeBuckmaster2026}`)
- **Verbatim Manuscript Text:**
  > `and on August~15, 2026, Levent Alp\"oge and Tristan Buckmaster posted landmark human preprints extending that program to establish finite-time singularity formation with smooth right-hand-side source terms for the Boussinesq and incompressible three-dimensional Euler equations (alongside parallel porous-medium advances with Maria Coiculescu)~\cite{AlpogeBuckmaster2026,Gamburd2026}.`
  > (`references_numbered.txt`, line 5132: `preprints, Courant Institute of Mathematical Sciences, August 15, 2026`)
- **Primary Source Evidence & Refutation:**
  1. **Wrong coauthor first name (`Maria Coiculescu` $\to$ `Matei Coiculescu`):** The mathematician collaborating with Alpöge and Buckmaster on the incompressible porous media (IPM) blowup preprint is **Matei P. Coiculescu** (male mathematician), not "Maria Coiculescu."
  2. **Wrong public release date (`August 15, 2026` $\to$ `September 7–8, 2026`):** August 15, 2026 was when Alpöge and Buckmaster achieved their breakthrough and began formalizing; they did **not** post the preprints publicly on August 15. **Notebook Source `07ed0128-cea1-433a-a0f6-ef2fc4454d78`** (Wikipedia, *OpenAI bulk release of mathematical papers*, refs. 6 and 8) cites Tristan Buckmaster's own public announcement on **September 8, 2026** (approx. 12 hours before OpenAI's announcement):
     > `Buckmaster, Tristan (8 September 2026). "Today, Levent Alpöge and I have made public three results"`
     Indeed, the entire September 6–8 priority controversy (`conjecture_collated.tex` lines 4558–4565) arose precisely because their preprints were **not yet public** when leaked to OpenAI in early September!
  3. **Wrong characterization (`"landmark human preprints"`):** Levent Alpöge (an Anthropic researcher) and Tristan Buckmaster explicitly developed and Lean-formalized these three blowup proofs **with substantial AI assistance** (using Claude and Codex), not as unaided human proofs.
- **Diagnosis & Required Correction:** Correct `"Maria Coiculescu"` to `"Matei Coiculescu"`; distinguish the mid-August 2026 private breakthrough (August 15) from the public release of the three preprints on September 7–8, 2026; and accurately describe them as human-directed, AI-assisted (Claude/Codex) and Lean-formalized proofs rather than purely "human preprints." Update `\bibitem{AlpogeBuckmaster2026}` accordingly.

---

### [C4] Wrong Given Name for Ott-Heinrich Keller ("Ottokar Keller") in Text and Bibliography
- **Location:** `conjecture_collated.tex`, line **4041** (Chapter 8); `references_numbered.txt`, line **5525** (`\bibitem{Keller1930}`)
- **Verbatim Manuscript Text:**
  > `to the $200$-gigabyte Boolean unsatisfiability log closing Ottokar Keller's seventh dimension in 2019 (Chapter~6)` (line 4041)
  > `\bibitem{Keller1930}` / `Ottokar Keller,` / ```\"Uber die l\"uckenlose Erf\"ullung des Raumes mit W\"urfeln,''` (lines 5524–5526)
- **Primary Source Evidence & Refutation:**
  - The German mathematician who published *"Über die lückenlose Erfüllung des Raumes mit Würfeln"* in *Journal für die reine und angewandte Mathematik* 163 (1930), 231–248 (and later formulated the 1939 Jacobian conjecture) was **Ott-Heinrich Keller** (full name Eduard Ott-Heinrich Keller, 1906–1990), never "Ottokar Keller."
- **Diagnosis & Required Correction:** Replace `"Ottokar Keller"` with `"Ott-Heinrich Keller"` at line 4041, in `\bibitem{Keller1930}` (line 5525), and anywhere else in the monograph (e.g., Chapter 6).

---

## 2. MAJOR DISCREPANCIES

### [M1] Chronological Inversion of the Liquid Tensor Experiment Completion vs. Kevin Buzzard's ICM 2022 Plenary Lecture
- **Location:** `conjecture_collated.tex`, lines **4108–4115** (Chapter 8, *Small Kernels and Human Blueprints*)
- **Verbatim Manuscript Text:**
  > `Led by Johan Commelin in Lean, the Liquid Tensor Experiment verified the key analytic reduction within six months and completed the entire theorem in July 2022~\cite{CommelinScholze2022}. Weeks later, at the July 2022 International Congress of Mathematicians, Kevin Buzzard delivered a plenary address titled \emph{The Rise of Formalism in Mathematics}, arguing that interactive theorem provers were crossing from computer-science curiosities into routine instruments of pure mathematics`
- **Primary Source Evidence & Refutation:**
  - **Notebook Source `facfc529-95dc-4940-aa95-54e0a05eba8b`** (transcript of Kevin Buzzard's ICM 2022 plenary lecture, delivered **July 7, 2022**) records Buzzard explicitly telling the ICM audience that the Liquid Tensor Experiment was **still unfinished**:
    > `"this would have been the perfect time to announce that we'd finished ... you run it and it says you're not done you've got about 10 lemmas to go so we're not done but give us a couple of weeks we'll be done so we're on the verge of finishing it"`
  - The Liquid Tensor Experiment was completed on **July 14, 2022**—**one week AFTER** Buzzard's July 7 ICM plenary lecture, not "weeks before."
- **Diagnosis & Required Correction:** Invert the chronology: Buzzard delivered his ICM plenary address on July 7, 2022 while LTE had ~10 lemmas remaining, and the team completed the full formalization one week later on July 14, 2022.

---

### [M2] Double Misattribution Under `\cite{DeDeoDuede2026}`: (a) 2025 `miniF2F` Audit by Ospanov et al. Is Absent from DeDeo & Duede; (b) `arXiv:2610.08144` Is Authored by Bastounis, Circelli, & Hansen
- **Location:** `conjecture_collated.tex`, lines **4305–4308** and **4319–4323** (Chapter 8); `references_numbered.txt`, lines **5312–5316** (`\bibitem{DeDeoDuede2026}`)
- **Verbatim Manuscript Text:**
  > `Even on high-school Olympiad benchmarks such as \texttt{miniF2F}, audits in 2025 uncovered discrepancies between natural-language problem statements and formal specifications in more than half of the entries~\cite{DeDeoDuede2026}.` (lines 4305–4308)
  > `as an October 2026 technical audit (\emph{Navier--Stokes Lost in Translation}) demonstrated, an AI-generated Lean certificate can type-check cleanly via an opportunistic algebraic detour while the accompanying natural-language manuscript contains mistranslated lemmas and false explanatory claims~\cite{DeDeoDuede2026}.` (lines 4319–4323)
  > `\bibitem{DeDeoDuede2026} Simon DeDeo and Eamon Duede, ``A Correspondence Problem for Mathematical Proof,'' arXiv:2603.13680 (2026); see also ``Navier--Stokes Lost in Translation: Why Lean Verification of AI Autoformalisation Does Not Guarantee Correct Natural Language Proofs,'' arXiv:2610.08144 (2026).` (lines 5312–5316)
- **Primary Source Evidence & Refutation:**
  1. Full-text inspection of **Notebook Source `d86b63e2-ee2b-4c1a-b84c-2d998a9474c3`** (Simon DeDeo and Eamon Duede, *A correspondence problem for mathematical proof*, `arXiv:2603.13680`, bytes 0–60,468) confirms that **`miniF2F` does not appear anywhere in the paper**. The 2025 audit discovering formal-informal discrepancies in more than half of `miniF2F` is **Azim Ospanov, Farzan Farnia, and Roozbeh Yousefzadeh**, *"miniF2F-Lean Revisited: Reviewing Limitations and Charting a Path Forward"* (2025, cited in Notebook Source `462391a7-5946-4471-8104-e2839c577555`, Section 5.1).
  2. **`arXiv:2610.08144`** (*"Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs"*, October 2026) is authored by **Alexander Bastounis, Fabian Circelli, and Anders C. Hansen**, NOT Simon DeDeo and Eamon Duede. Listing it without authors inside `\bibitem{DeDeoDuede2026}` and citing `\cite{DeDeoDuede2026}` misattributes Bastounis–Circelli–Hansen's work to DeDeo & Duede.
- **Diagnosis & Required Correction:** Create distinct bibliography entries for **Ospanov, Farnia, & Yousefzadeh (2025)** (cited at line 4308) and **Bastounis, Circelli, & Hansen (2026), `arXiv:2610.08144`** (cited at line 4323), and remove the authorless `"see also"` clause from `\bibitem{DeDeoDuede2026}`.

---

### [M3] Misattribution of Poincaré's Chess-Bystander Analogy to *Science and Method* (1908) and `"L'invention mathématique"`
- **Location:** `conjecture_collated.tex`, lines **5013–5018** (Epilogue, *Conceptual Rooms and Re-Invention*); `references_numbered.txt`, lines **5780–5785** (`\bibitem{Poincare1908}`)
- **Verbatim Manuscript Text:**
  > `More than a century ago, in \emph{Science and Method} (1908), Henri Poincar\'e asked why a student can verify every syllogism of a long demonstration one line at a time and still feel that nothing has been understood~\cite{Poincare1908,Gamburd2026}. A reader who checks only local transitions resembles a bystander watching a chess game who confirms that every knight and bishop moves legally according to the rules while remaining blind to the player's plan~\cite{Poincare1908}.`
  > (`references_numbered.txt`, lines 5780–5785: `\bibitem{Poincare1908} Henri Poincar\'e, ``L'invention math\'ematique,'' in \emph{Science et m\'ethode}, Flammarion, Paris, 1908; English trans.\ by George Bruce Halsted in \emph{The Foundations of Science}, Science Press, New York, 1913, 383--394.`)
- **Primary Source Evidence & Refutation:**
  - The chess-bystander analogy—`"If you are present at a game of chess, it will not suffice, for the understanding of the game, to know the rules for moving the pieces. That will only enable you to recognize that each move has been made conformably to these rules, and this knowledge will truly have very little value. Yet this is what the reader of a book on mathematics would do if he were a logician only. To understand the game is wholly another matter; it is to know why the player moves this piece rather than that other..."`—is **NOT** in `"L'invention mathématique"` and **NOT** in *Science et méthode* (1908).
  - It comes from Chapter I, **`"L'intuition et la logique en mathématiques"`** (*Intuition and Logic in Mathematics*), of Poincaré's earlier book ***La Valeur de la science*** (*The Value of Science*, Flammarion, **1905**; originally his 1900 ICM Paris address; Halsted translation in *The Foundations of Science*, pp. 210–222). (By contrast, `"L'invention mathématique"` in *Science et méthode* discusses Poincaré's own poor memory for tactical calculation in chess, not the bystander-checking-legal-moves analogy.)
- **Diagnosis & Required Correction:** Cite ***The Value of Science*** (*La Valeur de la science*, 1905), Chapter I (*"Intuition and Logic in Mathematics"*), rather than *Science and Method* (1908) / `"L'invention mathématique"`. (Note: `"L'invention mathématique"` is still valid if cited elsewhere for subconscious invention, so add a dedicated `\bibitem{Poincare1905}` entry.)

---

### [M4] Author Surname Error (`Laurent Sifre` $\to$ `Laurent Sartran`) and Paper Conflation in `\bibitem{AlphaProof2024}`
- **Location:** `references_numbered.txt`, lines **5119–5126** (`\bibitem{AlphaProof2024}`)
- **Verbatim Manuscript Text:**
  > `\bibitem{AlphaProof2024}`
  > `Google DeepMind (\textsc{AlphaProof} and \textsc{AlphaGeometry} Teams; Trieu H. Trinh, Yuhuai Wu, Quoc V. Le, He He, Thang Luong, Thomas Hubert, Rishi Mehta, Laurent Sifre, et al.),`
  > ```AI Achieves Silver-Medal Standard Solving International Mathematical Olympiad Problems,''`
  > `Google DeepMind Technical Report, July 25, 2024; cf.\ \emph{Nature} \textbf{625} (2024), 476--482.`
- **Primary Source Evidence & Refutation:**
  1. **Wrong surname:** The third lead author of AlphaProof is **Laurent Sartran**, NOT "Laurent Sifre" (Laurent Sifre was an earlier DeepMind AlphaGo researcher). Confirmed verbatim in **Notebook Source `d86b63e2-ee2b-4c1a-b84c-2d998a9474c3`** (Bibliography entry `[HMS+ 25]`):
     > `Thomas Hubert, Rishi Mehta, Laurent Sartran, Miklós Z. Horváth, ... Olympiad-level formal mathematical reasoning with reinforcement learning. Nature, 2025.`
  2. **Wrong *Nature* citation:** *Nature* **625** (2024), 476–482 (January 2024) is the **AlphaGeometry 1** paper (*"Solving olympiad geometry without human demonstrations"*, Trinh, Wu, Le, He, Luong), published six months before IMO 2024. The IMO 2024 **AlphaProof** peer-reviewed paper appeared in *Nature* in **2025** (Hubert, Mehta, Sartran, et al.), and **AlphaGeometry 2** appeared in Chervonyi et al., `arXiv:2502.03544` (2025, confirmed in Notebook Source `462391a7-5946-4471-8104-e2839c577555`).
- **Diagnosis & Required Correction:** Correct `"Laurent Sifre"` to `"Laurent Sartran"`, and replace `cf. Nature 625 (2024), 476--482` with the 2025 AlphaProof *Nature* paper (Hubert, Mehta, Sartran et al.) and/or Chervonyi et al. (2025) for AlphaGeometry 2 (or label *Nature* 625 explicitly as the earlier AlphaGeometry 1 paper).

---

### [M5] Wrong Title, Wrong Volume, and Wrong Page Numbers in `\bibitem{Buzzard2022}`
- **Location:** `references_numbered.txt`, lines **5229–5233** (`\bibitem{Buzzard2022}`)
- **Verbatim Manuscript Text:**
  > `\bibitem{Buzzard2022}`
  > `Kevin Buzzard,`
  > ```The Rise of Formalism in Mathematics,''`
  > `in \emph{Proceedings of the International Congress of Mathematicians 2022},`
  > `vol.~1, EMS Press, Berlin, 2022, 549--569.`
- **Primary Source Evidence & Refutation:**
  - While `"The Rise of Formalism in Mathematics"` was the title of Buzzard's live ICM 2022 plenary lecture and slides (`facfc529-95dc-4940-aa95-54e0a05eba8b`, `ea60bc93-3bf7-4738-a906-1c7ae3bd6dea`), his published paper in the *Proceedings of the International Congress of Mathematicians 2022* (EMS Press, DOI `10.4171/ICM2022/166`) carries a completely different title, volume, and pagination:
    - **Published Title:** *"What is the point of computers? A question for pure mathematicians"*
    - **Volume:** **Volume 2** (Plenary Lectures), NOT `vol. 1`
    - **Pages:** **578–608**, NOT `549–569`
- **Diagnosis & Required Correction:** Cite the published ICM proceedings article accurately as *"What is the point of computers? A question for pure mathematicians,"* in *Proceedings of the International Congress of Mathematicians 2022*, vol. 2, EMS Press, Berlin, 2023 [conference 2022], 578–608 (and note `"The Rise of Formalism in Mathematics"` separately as the live July 7, 2022 plenary lecture title).

---

### [M6] Mathematical Imprecision in Ruzsa's (1999) Bound Over $\mathbb{F}_2^n$ (Subgroup Size vs. Coset Covering & Missing Factor of $2$)
- **Location:** `conjecture_collated.tex`, lines **4124–4128** (Chapter 8, *Small Kernels and Human Blueprints*)
- **Verbatim Manuscript Text:**
  > `Over the vector space $\mathbb{F}_{2}^{n}$ of binary $n$-tuples, Imre Ruzsa had proved in 1999 that $|A + A| \le K|A|$ implies $A$ can be covered by at most $f(K)$ translates of a subspace of size at most $|A|$, but with an exponential bound $f(K) = K^{2} 2^{K^{4}}$.`
- **Mathematical & Primary Source Analysis:**
  - In Imre Z. Ruzsa's 1999 paper (*"An analog of Freiman's theorem in groups,"* *Astérisque* **258**, 323–326), the theorem actually bounds the cardinality of a **single enclosing subgroup** $H \le G$: if $G$ has exponent $r$ and $|A+A| \le K|A|$, then $A \subseteq H$ for a subgroup $H$ with $|H| \le K^2 r^{K^4} |A|$ (so for $G = \mathbb{F}_2^n$, $r = 2$, $|H| \le K^2 2^{K^4} |A|$).
  - Converting single-subspace containment $A \subseteq H$ into Marton's covering formulation—covering $A$ by translates of a **subspace $H' \le H$ of size $|H'| \le |A|$**—requires picking $H'$ of dimension $\lfloor \log_2 |A| \rfloor$, so $|H'| > |A|/2$, which introduces an extra **factor of $2$**: $[H:H'] < 2|H|/|A| \le 2K^2 2^{K^4}$. (For example, if $|A|=3$ and $|H|=4$, any subspace $H'$ of size $\le 3$ has size $\le 2$, requiring $2$ cosets even though $|H|/|A| = 4/3$.)
- **Diagnosis & Required Correction:** Either state Ruzsa's 1999 result directly in its original enclosing-subspace form (`contained in a single subspace of size at most $K^2 2^{K^4}|A|$`), or write the converted coset-covering bound accurately with the factor of $2$ (`$f(K) = 2K^2 2^{K^4}$`, matching the $2K^{12}$ convention used six lines later at line 4133).

---

### [M7] Unsubstantiated *Kourovka Notebook* Count ("79 Human-Confirmed AI Solutions by November 2026") and Imprecise Timing ("That Same Week")
- **Location:** `conjecture_collated.tex`, lines **4640–4652** (Chapter 9, *Genre V: Quarantines, Type-Checked Dockets, and Human-Free Registries*)
- **Verbatim Manuscript Text:**
  > `That same week, Novosibirsk's sixty-one-year-old \emph{Kourovka Notebook} (Chapter~4) instituted a parallel procedural quarantine in its October and November 2026 updates to the twenty-first edition~\cite{KhukhroMazurov2026}. ... Specialists were invited to audit flagged items---either confirming the argument (promoting it into the permanent archive, where seventy-nine human-confirmed AI solutions were logged by November 2026) or identifying a flaw and deleting the claim outright~\cite{KhukhroMazurov2026}.`
- **Primary Source Evidence & Refutation:**
  1. **Unsubstantiated figure (`79`):** **Notebook Source `1be4e0a0-c7f4-4c97-99f2-afe3a8f7e192`** (the official *Kourovka Notebook* WordPress archive, including the Sep 30, Oct 6, and Nov 2, 2026 updates for the 21st edition) contains **no** statement that `"seventy-nine human-confirmed AI solutions were logged by November 2026"`. Independent indexing of the 21st edition (`isitsolved.com`, cataloging all 1,926 Kourovka problems) logs **43** problems with unconfirmed AI-proposed solutions ($\sharp$), 819 total solved (historical + recent), and 1,064 open—with no 79-confirmed-AI count. Unless the author can cite a specific verified audit of `21upd.pdf` establishing 79 confirmed AI solutions, this number should be removed or replaced with a verified figure.
  2. **Imprecise chronology (`"That same week"`):** Per `1be4e0a0-c7f4-4c97-99f2-afe3a8f7e192`, Khukhro and Mazurov's AI quarantine notice (`"Problems are marked with [sharp] in those cases where some Artificial Intelligence (AI) system proposed a solution that has not yet been confirmed by mathematicians. Such a problem should be regarded as unsolved."`) was first posted on **September 30, 2026** (`"October 2026 update for the 21st edition"`), **six days before** Bloom's October 6, 2026 overhaul—not `"That same week"` (though an updated `"October 2026 update-3"` was posted on October 6).
- **Diagnosis & Required Correction:** Replace `"That same week"` with `"That same season"` or `"Beginning on September 30, 2026 (and updated in October and November)"`, and remove or verify the unsupported `"seventy-nine human-confirmed AI solutions"` claim.

---

## 3. MODERATE DISCREPANCIES

### [D1] Wrong Expansion of ICARM Acronym ("Computer-Assisted" vs. "Computer-Aided")
- **Location:** `conjecture_collated.tex`, line **4693** (Chapter 9)
- **Verbatim Manuscript Text:**
  > `Carnegie Mellon University's Institute for Computer-Assisted Reasoning in Mathematics (ICARM)`
- **Primary Source Evidence:**
  - **Notebook Source `d7d96f58-8a6f-4e3e-a896-4dd397380b44`** (*News | Leiden Declaration*) and `icarm.io` give the official name verbatim:
    > `"ICARM, the Institute for Computer-Aided Reasoning in Mathematics hosted by Carnegie Mellon University"`
- **Required Correction:** Change `"Computer-Assisted"` to `"Computer-Aided"`.

---

### [D2] Mischaracterization of the *First Proof* Benchmark as "Ten Never-Before-Published Research Conjectures" and Invented Subtitle in Bibliography
- **Location:** `conjecture_collated.tex`, lines **4684–4688** (Chapter 9); `references_numbered.txt`, lines **5101–5105** (`\bibitem{AbouzaidFirstProof2026}`)
- **Verbatim Manuscript Text:**
  > `Meanwhile, to evaluate genuine research capability free of internet training contamination, Mohammed Abouzaid and collaborators launched the \emph{First Proof} benchmark in 2026, assembling ten never-before-published research conjectures contributed privately by active mathematicians~\cite{AbouzaidFirstProof2026}.`
  > (`references_numbered.txt`, lines 5101–5105: `Mohammed Abouzaid et al., ``First Proof: Evaluating Autonomous Mathematical Reasoning on Unpublished Research Problems,'' benchmark specification and technical report, 2026.`)
- **Primary Source Evidence:**
  - **Notebook Source `462391a7-5946-4471-8104-e2839c577555`** (arXiv:2607.07779v1, Sec. 4.4 & Refs) cites the exact arXiv record:
    > `M. Abouzaid, A. J. Blumberg, M. Hairer, J. Kileel, T. G. Kolda, P. D. Nelson, D. Spielman, N. Srivastava, R. Ward, S. Weinberger, and L. Williams, First proof. arXiv preprint arXiv:2602.05192.`
  - **Notebook Source `8ce6544b-0e0b-4874-a9b0-ee20d7384e36`** and `arXiv:2602.05192` clarify that the ten benchmark items were **unpublished research-level questions/lemmas that the authors had already proved themselves** (withheld prior to release to avoid data contamination), NOT open *conjectures*. Furthermore, the paper's actual title is simply **`"First Proof"`**, with no subtitle.
- **Required Correction:** Change `"research conjectures"` to `"unpublished research-level problems (lemmas already proved privately by the authors)"`, and fix `\bibitem{AbouzaidFirstProof2026}` to title `"First Proof"`, `arXiv:2602.05192 (February 2026)`.

---

### [D3] Misstatement of AGMAI's Founding Origin ("the Institute for Advanced Study in Princeton Convened")
- **Location:** `conjecture_collated.tex`, lines **4775–4777** (Chapter 9)
- **Verbatim Manuscript Text:**
  > `In late September 2026, the Institute for Advanced Study in Princeton convened the \emph{Advisory Group on Mathematics and Artificial Intelligence} (AGMAI), a panel of leading mathematicians informed by more than six hundred survey responses from the global research community~\cite{AGMAI2026}.`
- **Primary Source Evidence:**
  - **Notebook Source `0df5fe11-9815-48c2-9870-e2bb346d0db9`** (`agmai.org`, *"About AGMAI"*, Sep 22, 2026) and **`24de91d1-5346-4cce-9504-52939e4a5883`** (Terence Tao's blog, Sep 21, 2026) state verbatim:
    > `"This group came together after OpenAI approached some of its members about establishing an external advisory board. In agreement with OpenAI, they decided to instead create an independent group and invite the others to join."`
  - **Notebook Source `07ed0128-cea1-433a-a0f6-ef2fc4454d78`** similarly notes that the nine-member advisory group `"was hosted at the Princeton Institute for Advanced Study"`.
- **Required Correction:** Clarify that nine independent mathematicians formed AGMAI (after OpenAI initially approached some of them about an advisory board) and that the Institute for Advanced Study in Princeton **hosted** the group rather than unilaterally convening it.

---

### [D4] Mischaracterization of Graffiti's Raw 1980s Output as "7,500 True Graph Bounds"
- **Location:** `conjecture_collated.tex`, lines **4925–4928** (Epilogue, *Scarcity Inverted: From Answers to Questions*)
- **Verbatim Manuscript Text:**
  > `precisely as Siemion Fajtlowicz recognized in the 1980s when \textsc{Graffiti}'s raw enumeration of $7{,}500$ true graph bounds remained unusable until the Dalmatian heuristic pruned every candidate that failed to say something strictly sharper on a concrete example~\cite{LarsonVanCleemput2016}.`
- **Primary Source Evidence:**
  - When Siemion Fajtlowicz first ran **Graffiti** in the mid-1980s on a small database of ~40 graphs, it generated roughly **7,500 raw conjectures** (inequalities consistent with that small test database—many of which were false in general, trivial, or redundant), NOT 7,500 *true* graph bounds (proved theorems).
- **Required Correction:** Replace `"$7{,}500$ true graph bounds"` with `"$7{,}500$ raw graph-invariant conjectures (consistent with its small test database)"`.

---

### [D5] "Four-Way Split Model" Attributed to "Sociologists of the 2026 Transition" Without External Scholarly Provenance
- **Location:** `conjecture_collated.tex`, lines **4815–4833** (Chapter 9, *New Charters: Leiden, AGMAI, and the Four-Way Split of Credit*)
- **Verbatim Manuscript Text:**
  > `When deduction, formal verification, and conceptual explanation separate across humans and machines, credit reorganizes around what sociologists of the 2026 transition call the \term{Four-Way Split Model} of mathematical attribution:`
- **Documentary Verification:**
  - Searches of the 2026 literature show no external sociology-of-science paper or community consensus naming a `"Four-Way Split Model"` or `"Human Excavator"`. The exact heading and four-role taxonomy (`"The Re-conceptualization of Credit: The Four-Way Split Model"`, including `"The Human 'Excavator'"`) appears solely in an internal notebook synthesis document (**Notebook Source `499fae82-0a1b-4a4a-bf67-23bf8fb39e8f`**, *"The Epistemic Economy of Mathematical Conjectures..."*).
- **Required Correction:** Reframe this as the author's own analytical synthesis (e.g., `"credit reorganizes around a four-way split of mathematical attribution:"`) rather than attributing an unverified proper term to `"sociologists of the 2026 transition"`.

---

### [D6] Defective `\bibitem{Avigad2024}`: Key Year Mismatch (2024 vs. 2010) and Missing Publication Metadata
- **Location:** `references_numbered.txt`, lines **5160–5163** (`\bibitem{Avigad2024}`)
- **Verbatim Manuscript Text:**
  > `\bibitem{Avigad2024}`
  > `Jeremy Avigad,`
  > ```Understanding, Formal Verification, and the Philosophy of Mathematics,'' and ``Mathematical Understanding,''`
  > `Department of Philosophy, Carnegie Mellon University.`
- **Primary Source Evidence:**
  - **Notebook Source `cca59d12-38df-434c-bba1-96bcb1cf150f`** (*Understanding, formal verification, and the philosophy of mathematics*, CMU manuscript) is explicitly dated **August 23, 2010** (published in *Journal of the Indian Council of Philosophical Research* **25**, no. 3, 2008 [2010], 137–163). The entry omits publication dates, journals/volumes, and pagination entirely, while using the citation key `Avigad2024` (which conflicts with Avigad's actual 2024 *Bull. AMS* 61(2) essay *"Mathematics and the Formal Turn"*).
- **Required Correction:** Supply complete bibliographic details and accurate publication years (e.g., `Avigad2010` for the 2008/2010 JICPR paper, and—if citing Avigad's 2024 work—add `"Mathematics and the Formal Turn,"` *Bull. AMS* **61**, no. 2 (2024), 225–240).

---

### [D7] Oversimplification of Bergfalk, Lambie-Hanson, & Šaroch (2026) on Condensed Whitehead's Problem
- **Location:** `conjecture_collated.tex`, lines **4994–4999** (Epilogue, *Conceptual Rooms and Re-Invention*)
- **Verbatim Manuscript Text:**
  > `Half a century later, Dustin Clausen and Peter Scholze---followed by Jeffrey Bergfalk, Chris Lambie-Hanson, and Jan \v{S}aroch---showed that the undecidability diagnosed an impoverished ambient category instead: once discrete abelian groups were embedded into condensed abelian groups, Whitehead's question resolved affirmatively within ordinary $\mathsf{ZFC}$~\cite{ClausenScholze2020,Bergfalk2026}.`
- **Primary Source Evidence:**
  - **Notebook Source `bb6bc485-05a1-421f-a63b-0fdbdfb47897`** (Bergfalk, Lambie-Hanson, & Šaroch, `arXiv:2312.09122` / *JEMS* 2026) confirms that Clausen & Scholze proved the affirmative ZFC resolution in the category of (unrestricted) condensed abelian groups (and Bergfalk et al. gave two alternative proofs), **but** Bergfalk et al.'s other main theorem proves that in the category of **light condensed abelian groups**, the condensed Whitehead problem is **once again independent of ZFC**.
- **Required Correction:** Add a brief clause acknowledging that while embedding into full condensed abelian groups resolves the question affirmatively in ZFC, Bergfalk et al. showed that restricting to *light* condensed abelian groups restores ZFC-independence—underscoring how delicately the ambient category's size/cutoff parameters interact with set-theoretic independence.

---

## 4. MINOR / PRECISION DISCREPANCIES

### [P1] Initial vs. Expanded Signatory Count for *A Severe Misalignment of AI in Mathematics* (25 vs. 28 Fields Medalists)
- **Location:** `conjecture_collated.tex`, line **4552**; `references_numbered.txt`, line **5771**
- **Verbatim Manuscript Text:** `"On the same day Minzer received his first warning texts---September~11, 2026---twenty-eight Fields Medalists issued a joint public statement titled \emph{A Severe Misalignment of AI in Mathematics}"`
- **Primary Source Evidence:** **Notebook Source `13a1353d-a31b-46f3-82e4-9c1444f7d547`** (De Toffoli & Duede, *After Math*, Sep 12, 2026) and **`8ce6544b-0e0b-4874-a9b0-ee20d7384e36`** state that the statement was **initially signed by 25 Fields Medalists** on September 11, subsequently growing to **28 signatories** (`07ed0128-cea1-433a-a0f6-ef2fc4454d78`).
- **Recommendation:** Write `"a joint public statement (initially signed by twenty-five, and soon twenty-eight, Fields Medalists)"`.

### [P2] Exact Date of Tristan Buckmaster's Formal Statement ("September 7" vs. "September 8, 2026")
- **Location:** `conjecture_collated.tex`, line **4559**
- **Verbatim Manuscript Text:** `"when Courant Institute analyst Tristan Buckmaster published a formal statement on September~7 detailing two high-pressure telephone calls from OpenAI executives on September~6"`
- **Primary Source Evidence:** **Notebook Source `07ed0128-cea1-433a-a0f6-ef2fc4454d78`** (refs. 6 and 8) dates both Buckmaster's Mastodon thread and his Courant departmental PDF (`statement.pdf`) to **8 September 2026** (`"approximately 12 hours before OpenAI's announcement"`). (The difference likely reflects late evening EDT on Sep 7 vs. UTC Sep 8.)
- **Recommendation:** Write `"on September 7--8, 2026"` (matching the manuscript's own `"September~7--8, 2026"` at line 4417).

### [P3] OpenAI Oct 6, 2026 Topic Count (`377` vs. `372`), Immediate Retractions, and Omission of Unique Games Claim
- **Location:** `conjecture_collated.tex`, lines **4569–4576**
- **Verbatim Manuscript Text:** `"containing $722$ machine-generated mathematical manuscripts claiming $377$ distinct new results ... including a Lean-verified file on $2$-to-~$1$ games, a claimed resolution of Erd\H{o}s's \$5{,}000 Problem~3 ... Complexity theorist Dana Moshkovitz described the repository's Unique Games manuscript as..."`
- **Primary Source Evidence:**
  - Quanta (`59dc58a1-64be-47c2-ba12-7fae3b94e8d8`) reports `Unique Games + 376 other results = 377` on Oct 7, while Wikipedia (`07ed0128-cea1-433a-a0f6-ef2fc4454d78`) and `8ce6544b` report **`372` topics**, noting that **3 papers were retracted within a day and 14 revised**, and only **about half** were Lean-formalized.
  - Line 4572 mentions `"a Lean-verified file on 2-to-1 games"` (confirmed in `59dc58a1`), but omits mentioning that OpenAI **also** posted a Lean-verified claim of the **Unique Games Conjecture** itself (`07ed0128`, `59dc58a1`), creating an abrupt referent jump when Dana Moshkovitz's quote on line 4576 refers to `"the repository's Unique Games manuscript"`.
- **Recommendation:** Mention both the Unique Games Conjecture and the 2-to-1 games conjecture in lines 4571–4572, and optionally note the immediate day-one retractions/revisions (`3` retracted, `14` revised) and `~372–377` topic/result count.

### [P4] Appel & Haken Configuration Count in 1976 (`1,936` Initially vs. `1,482`/`1,476` in 1977)
- **Location:** `conjecture_collated.tex`, line **4039**
- **Verbatim Manuscript Text:** `"Kenneth Appel and Wolfgang Haken's $1{,}476$ reducible configurations in 1976"`
- **Primary Source Evidence:** Appel and Haken's June 1976 announcement used **1,936** configurations (`fb0e9533`), subsequently reduced to **1,482** (`dc9079ef`) / **1,476** in their 1977 *Illinois J. Math.* publication (with John Koch).
- **Recommendation:** Write `"1,476 reducible configurations (1976--1977)"` or `"1,936 (later trimmed to 1,476) reducible configurations"`.

### [P5] Minor Bibliographic Precision Items (`MinzerFeiWang2026` Author Order; `LeidenDeclaration2026` arXiv Date)
- **Location:** `references_numbered.txt`, lines **5723** and **5652**
- **Details:**
  1. `\bibitem{MinzerFeiWang2026}` (line 5723) orders the authors `Dor Minzer, Yumou Fei, and Shuo Wang`, whereas ECCC TR26-179 / `arXiv:2610.12378` lists them in standard TCS alphabetical order: **`Yumou Fei, Dor Minzer, and Shuo Wang`**.
  2. `\bibitem{LeidenDeclaration2026}` (line 5652) prints `June 2, 2026 (\texttt{leidendeclaration.ai}; arXiv:2609.35334)` without distinguishing that `arXiv:2609.35334` (`a3abaa37-a368-4baa-9409-d8c432529ac6`) was submitted on **September 28, 2026** (v2 Sep 30, 2026), nearly four months after the June 2 release.

---

## 5. Spot-Checked & Verified Accurate Claims

| Claim / Citation | Manuscript Line(s) | Verification Source(s) | Status |
|---|---|---|---|
| Keller's Conjecture 7D SAT proof: ~200 GB DRAT log in 2019 (Brakensiek, Heule, Mackey, Narváez, `arXiv:1910.03740`, IJCAR 2020) | 4040–4045, 5210–5214 | `7be7c9a4-4572-4ad9-932f-c9bcf1f5ef72` + primary SAT/CMU records | **Verified Accurate** (except Keller's first name, see C4) |
| Lean created by Leonardo de Moura (Microsoft Research, 2013); Lean 4 with Sebastian Ullrich (2021) | 4091–4094 | `b54f6360-67d2-4728-ab8f-2c672dcff4ac`, `462391a7-5946-4471-8104-e2839c577555` | **Verified Accurate** |
| Liquid Tensor Experiment: Scholze's Dec 2020 challenge, Johan Commelin lead, key analytic reduction verified in 6 months (June 2021), full theorem July 2022 | 4103–4110 | `facfc529-95dc-4940-aa95-54e0a05eba8b`, `ea60bc93-3bf7-4738-a906-1c7ae3bd6dea` | **Verified Accurate** (except ordering vs. Buzzard ICM talk, see M1) |
| PFR Conjecture (GGMT): Nov 9, 2023 preprint (23 pp.), $2K^{12}$ soon sharpened to $2K^{11}$ (Liao), launched 5 days later via `leanblueprint`, ~25 collaborators, 21 days, *Annals of Math.* 201(2) (2025), 515–549 | 4131–4150, 5420–5424 | `d86b63e2` ref `[GGMT25]` + arXiv `2311.05762` / `teorth/pfr` | **Verified Accurate** |
| AlphaProof + AlphaGeometry 2 at IMO 2024 (Bath): 4/6 problems solved, 28/42 points (1 shy of gold), P6 solved by 5/609 humans, both combinatorics problems unsolved | 4175–4185 | `c2ff1407`, `030e6dc4`, `4c122e97`, `462391a7` Table 5 | **Verified Accurate** (except P6 hard-coding error, see C1) |
| Axiom Math CFSG Lean 4 formalization: Oct 26, 2026, ~43.1M lines of Lean 4, 24 days, UGT gap & "Preservation of simple tops", all 6 named contributors in `\bibitem{AxiomCFSG2026}` | 4193–4195, 5165–5168 | `ea82364d-acc6-40be-a29d-7841645ac34c`, `fb0e9533-e898-438c-9525-8dfa1b7b000c` | **Verified Accurate** |
| OpenAI Sep 8, 2026 Navier–Stokes forced blowup release: ~10,000 agents, 88 hours, 166-page manuscript, ~616,000 lines of Lean 4 | 4217–4223 | `07ed0128`, `8ce6544b`, primary NYU/OpenAI reporting | **Verified Accurate** |
| Peter Sarnak's "AlphaZero Test": Jan 11, 2025 Infosys lecture (Bangalore); *Notices AMS* 73(7), Aug 2026, pp. 587–589 (DOI `10.1090/noti3373`); Ramanujan 1916 $|\tau(p)| \le 2p^{11/2}$, $\Delta(q) = q\prod_{n=1}^\infty (1-q^n)^{24}$; Deligne 1973/1974 | 4232–4259, 5851–5858 | Princeton / *Notices AMS* Aug 2026 + arXiv secondary verification | **Verified Accurate** |
| Alexander Gamburd, *"The Siren Call of Silicon Leviathan: Reflections on Blowup and Aufklärungsdämmerung"*, `arXiv:2609.28591` (Sep 2026) | 4261–4263, 5375–5379 | arXiv `2609.28591` | **Verified Accurate** |
| DeDeo & Duede (`arXiv:2603.13680`, 2026): "Standard View", "thin" guarantee, *Adequate Representation* and *Inferential Tracking* | 4290–4316 | `d86b63e2-ee2b-4c1a-b84c-2d998a9474c3` | **Verified Accurate** (except misattributed miniF2F & `2610.08144`, see M2) |
| Akshay Venkatesh, *"Some Thoughts on Automation and Mathematical Research,"* *Bull. AMS* 61(2) (2024), 203–210 | 4359–4362, 6001–6005 | *Bull. AMS* DOI `10.1090/bull/1834` | **Verified Accurate** |
| Silvia De Toffoli & Eamon Duede, *"After Math"* (Tao blog, Sep 12, 2026): *Deep Thought* / "42" analogy; Tao's distinction between "offers no understanding" vs. "has not yet been understood" | 4363–4373, 5937–5940 | `13a1353d-a31b-46f3-82e4-9c1444f7d547` | **Verified Accurate** |
| Grant Sanderson (Sep 18, 2026) verbatim epigraph (`"At the moment, every AI-generated proof is born an unsolved exposition problem."`), Timothy Chow (2008/2009, *Contemp. Math.* 479: 25–40) "open exposition problem", and Erdős Problem #1196 (`arXiv:2605.00301`: Price, Sothanaphan, Lichtman, Alexeev, Tao) | 4029–4030, 4387–4415, 5844–5849 | Tao blog Sep 18, 2026 + arXiv `2605.00301` | **Verified Accurate** |
| Tao's Sep 7–8 phone call with Buckmaster (`"a refreshing change from AI-based communication modalities"`); *The Observer* (Oct 23, 2026) & *Hard Fork* (Nov 27, 2026) "toxic waste" vs. "Big Math" / "first awful solution" | 4417–4449, 5942–5945 | `587a8a3d-b345-4521-8265-d800fc205c2f` + *Observer* Oct 23, 2026 + Mathstodon | **Verified Accurate** |
| May 2026 OpenAI disproof of Erdős's 1946 planar unit-distance conjecture (Problem #90); critiques by Wood, Ochigame, Martin | 4504–4515 | OpenAI May 20, 2026 announcement + `622becf0` | **Verified Accurate** |
| Minzer, Fei, & Wang ECCC TR26-179 (Sep 14, 2026, 95 pages, 4-to-1 games with perfect completeness): Sep 11 texts, 72-hour rush, exact front-page disclaimer, `"literally no connecting words"`, Ryan O'Donnell verbatim quote | 4517–4549, 5722–5726 | `59dc58a1-64be-47c2-ba12-7fae3b94e8d8` (Quanta Oct 7, 2026) | **Verified Accurate** (author order minor note, see P5) |
| OpenAI Oct 6, 2026 bulk release: 722 manuscripts, "mathocalypse", Erdős $5,000 Problem 3 (`ErdosReciprocal.lean`), Dana Moshkovitz verbatim quote, Hugo Duminil-Copin, Association for Human Mathematics (`"a demonstration of power"`) | 4567–4580 | `07ed0128-cea1-433a-a0f6-ef2fc4454d78`, `55c28fc3-a7f9-485f-80cc-bcc0d84481a5` | **Verified Accurate** (count/UGC nuances noted in P3) |
| Thomas Bloom's Oct 6, 2026 `erdosproblems.com` overhaul: launched May 2023, `"For Erdős, mathematics was a very human activity, best done out loud"`, `"OPEN->SOLVED dopamine hit"`, `"dystopian arcade of button-pressing"`, `"It is known that... --- an explanation of the proof is provided by X"`, removal of binary badges/tallies | 4473–4474, 4601–4638 | `716f8753-c202-4241-9994-9733f79fa78a` | **Verified Accurate** |
| DeepMind `formal-conjectures` repository: launched 2025, >5,100 Lean 4 statements over Mathlib, sources listed (Hilbert, Clay, Erdős, Guy, Green, Kourovka, OEIS, Graffiti *Written on the Wall II*), `answer(sorry)` & sanity theorems | 4661–4684 | `4e9a8245-81d7-4652-8244-147f434bbeeb` + GitHub `google-deepmind/formal-conjectures` | **Verified Accurate** |
| Palomar (`palomar-registry.org`, Aug 2026): Lean FRO + CMU ICARM, all 6 named advisory board members (Tao, Avigad, Kra, Morrison, Vakil, Venkatesh), verbatim `"No person reads an ordinary submission before the outcome, and no person signs it off"`, 1,000-line challenge file cap, whitelist (`Mathlib`, `CSlib`, `Tau Ceti`), Lean C++ kernel + `NanoDa` + `con-ron`, Kim Morrison caveat | 4690–4726, 5947–5952 | `549a5801-b224-4348-ba92-8e5daf39e7e1` + `palomar-registry.org` / Lean FRO docs | **Verified Accurate** (except ICARM expansion, see D1) |
| Leiden Declaration (June 2, 2026): Sep 2025 Lorentz Center workshop (~60 participants), 16-member working group convened by Jim Portegies (all 16 names in `\bibitem{LeidenDeclaration2026}` verified), IMU endorsement, 5 threats, authorship accountability; Gowers's July 26, 2026 blog quote (`"there is no corresponding community of human experts"`) | 4738–4772, 5646–5653 | `4b49e77c`, `a3abaa37`, `89054c43`, `f2b20fbc`, `622becf0` + Gowers July 26, 2026 blog | **Verified Accurate** (arXiv date note in P5) |
| AGMAI: >600 survey responses, Sep 29, 2026 General Guidelines, Oct 6 & Oct 26 responses, Pathway 2A and all 6 obligations of Pathway 2B | 4778–4807 | `0df5fe11-9815-48c2-9870-e2bb346d0db9`, `24de91d1-5346-4cce-9504-52939e4a5883` | **Verified Accurate** (except IAS convening origin, see D3) |
| Daniel Spielman verbatim quote (`"It's hard for me to consider something solved if no person has understood it"`, Sep 2026) | 4835–4837 | Spielman Substack (*AI the Big Red Dog*, Sep 2026) | **Verified Accurate** |
| Epilogue: Thurston (2010) MathOverflow Q 44213 epigraph; Yehuda Rav (1999) `Pythiagora` (*Phil. Math.* 7(1):5–41); Thurston (1994) `"units of standard theorems deduced"` & `"printout of the first 10,000 primes"`; Kontorovich (`arXiv:2510.15924`, *"The Shape of Math to Come"*) | 4860–4861, 4874–4878, 4918–4921, 4931, 5567–5570 | `91ea1db2`, `d085fde9`, `fcee80b1-b163-4dc4-af38-8980ae342bb0`, arXiv `2510.15924` | **Verified Accurate** |
