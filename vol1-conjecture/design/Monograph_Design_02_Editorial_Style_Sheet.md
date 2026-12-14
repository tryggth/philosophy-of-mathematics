Monograph Design 02: Editorial Style Sheet & Lexical Contract

This document governs every draft chapter, summary, companion essay, and audio script produced for Conjecture. All contributors and editing passes must enforce these rules strictly.

--------------------------------------------------------------------------------

1. Voice, Register, and Audience

Target Reader:
Scientifically and mathematically literate general readers, working mathematicians, historians of science, and computer scientists who want philosophical and historical rigor without requiring specialist prerequisites in algebraic geometry or analytic number theory.

Tone:
Sober, analytical, essayistic, and historically grounded mathematical philosophy. State disputes, proofs, errors, and institutional changes plainly and accurately. Let the concrete historical facts carry the weight of the narrative.

Pacing:
Establish the central thesis and the reader's overarching journey early in the work. Use earned Socratic objections to motivate conceptual transitions rather than glossary dumps or numbered listicles. Avoid rhetorical wind-ups, promotional openings, or dramatic cliffhangers between chapters.

--------------------------------------------------------------------------------

2. Strict Prohibition Rules

Rule A: Zero Hyperbole
Never inflate historical events, mathematical results, or 2026 developments with journalistic superlatives or sensational verbs.

Banned Terms (non-exhaustive):
mind-blowing, breathtaking, game-changer, seismic, revolutionary, earth-shattering, shatters, explodes, detonates, wild, insane, staggering, jaw-dropping, paradigm-shattering, catastrophic, apocalypse, tidal wave, tsunami, race against time.

Preferred Replacements:
significant, substantial, unexpected, far-reaching, overturned, refuted, invalidated, rapid, abrupt, widespread, disputed, consequential.

Exception:
Direct quotations from primary historical sources or 2026 public statements (e.g., if a source title contains a colloquial term) may appear only inside quotation marks with explicit attribution, and never as the narrator's own voice.

Rule B: Zero References to the Physical Universe or Physical Sciences
Do not frame mathematics as a mirror of the cosmos, do not compare conjectures to physical laws, and do not draw analogies from astronomy, cosmology, thermodynamics, fluid mechanics, chemistry, particle physics, or biology (including megafauna, species, ecosystem, evolutionary).

Scope Discipline:
Even when mentioning Millennium Prize Problems or historical figures who also worked in physics, discuss them strictly as mathematical statements, institutional benchmarks, or archival case studies. Avoid digressions into physical interpretations of differential equations or quantum field theory.

Rule C: Zero Physics Metaphors
Eliminate all idioms and analogies borrowed from mechanics, electromagnetism, thermodynamics, relativity, or wave phenomena—including dead metaphors common in academic prose.

Banned Metaphor List:
gravity, gravitational pull, orbit, momentum, inertia, friction, force (as a causal metaphor), energy, entropy, trajectory, velocity, acceleration, shockwave, explosion, implosion, ripple effect, resonance, phase transition, critical mass, tipping point, collapse under its own weight, quantum leap, black hole, dark matter, tectonic shift, magnetic pull, catalyst, chain reaction, vector (outside literal linear algebra), equilibrium (outside game theory).

Preferred Replacements:
Instead of trajectory -> course, sequence, history, path, development.
Instead of momentum or acceleration -> increased pace, growing adoption, rapid expansion.
Instead of friction -> disagreement, procedural difficulty, resistance, contention.
Instead of shockwave or ripple effect -> consequence, downstream effect, institutional disruption.
Instead of collapse under its own weight -> invalidation, breakdown, loss of validity.
Instead of gravitational pull -> organizing role, focal status, centrality.
Instead of forces mathematicians to... -> compels, requires, prompts mathematicians to....

--------------------------------------------------------------------------------

3. Approved Figurative Domains, Collective Nouns, & Load-Bearing Metaphors

Where literal mathematical prose benefits from a concrete comparison, restrict imagery to three grounded human domains:
- Architectural & Structural: foundation, blueprint, scaffolding, load-bearing pillar, frame, bridge, cornerstone, excavation.
- Institutional & Legal: contract, compact, charter, zoning map, deed, ledger, docket, audit, jurisdiction, registry, tribunal, credential.
- Documentary & Archival: manuscript, catalogue, prospectus, sheaf, index, margin note, archive, edition, errata, record.

Collective Nouns for Conjectures (Introduced Analytically in Chapter 4):
- A hazard of conjectures: An uncurated, unfiltered pile of empirical guesses prior to structural pruning.
- A docket of conjectures: A numbered institutional register of pending open problems awaiting proof, refutation, or independence (Kourovka Notebook, Guy's compendium, erdosproblems.com, formal-conjectures).
- A prospectus of conjectures: A coordinated strategic agenda or blueprint recruiting generational labor toward an unbuilt program (Hilbert's 23 Problems, the Weil Conjectures, the Langlands Program).
- A sheaf of conjectures: Both an archival bundle of working papers and a family of local claims across neighboring domains awaiting global gluing.

Pedagogically Load-Bearing Metaphors:
Decorative, one-off metaphors are avoided, whereas pedagogically load-bearing metaphors—explicitly introduced in the Prologue and called back via \metaphoranchor{...} and \metaphorcallback{...}—organize philosophical distinctions across the book:
- unproven-ledger — The unofficial working record of open conjectures alongside the official deductivist ledger of axioms and proved theorems (Prologue; Chs. 1, 2, 4, 6, 9; Epilogue).
- architectural-blueprint — Structural conjectures projecting cross-domain bridges before the target machinery exists (Prologue; Chs. 2, 3; Epilogue).
- load-bearing-scaffolding — Conjectures supporting extensive networks of conditional theorems prior to proof (Prologue; Chs. 3, 7).
- social-compact — The communal audit of surveyable proof, attribution, and curated registries (Prologue; Chs. 4, 5, 9).
- post-proof-excavation — The human work of extracting conceptual understanding and motivated exposition from opaque formal proof certificates (Prologue; Chs. 7, 8, 9; Epilogue).

--------------------------------------------------------------------------------

4. Expository & Scholarly Standards

Define Before Use:
Every technical mathematical, logical, or sociological term (e.g., conditional theorem, axiomatic independence, surveyability, eponymy, formal kernel, de Bruijn criterion, Strong Law of Small Numbers) must be defined in plain language at first appearance (\term{...}) before being used analytically.

No Textbook Detours:
Do not write mini-textbooks explaining the technical machinery of elliptic curves, étale cohomology, or forcing. Explain only the structural role each method plays in the lifecycle of the conjecture under discussion, unless a specific technical point is itself the historical locus of an event (e.g., Nick Katz identifying the Euler-system gap in Wiles's 1993 manuscript; Scholze and Stix isolating Corollary 3.12 in Mochizuki's IUTT).

Epistemic Tagging:
Clearly distinguish between (a) formally verified mathematical facts, (b) documented historical consensus, and (c) active or contested 2026 debates.

Single-Home Case Study Discipline:
Each major historical or 2026 case study has one designated primary chapter (tracked in Monograph Design 03). Other chapters may reference it briefly in one sentence for continuity, but must not re-narrate its backstory.

Audit Gate:
Before finalizing any chapter draft, run a dedicated lexical audit scanning specifically for banned hyperbole, physics/biology metaphors, undefined specialist terms, pure 7-bit ASCII compliance in .tex modules, and unattributed claims.


--------------------------------------------------------------------------------
POST-AUDIT CONTRACT SYNCHRONIZATION (December 6, 2026)

1. Load-Bearing Metaphor Callback Map (Verified on Final src/*.tex):
   - All 5 anchors reside exclusively in Prologue (ch00_prologue.tex): unproven-ledger, architectural-blueprint, load-bearing-scaffolding, social-compact, post-proof-excavation.
   - Premature social-compact callbacks in Ch. 2 and Ch. 3 have been removed; social-compact callbacks now appear exclusively from Ch. 4 onward (Ch. 4: 1, Ch. 5: 2, Ch. 9: 1, Epilogue: 1; total = 5).
   - Downstream callback totals verified via verify_book.py: unproven-ledger (17), architectural-blueprint (6), load-bearing-scaffolding (7), social-compact (5), post-proof-excavation (4).
2. Collective Noun Governance:
   - "Sheaf" is anchored in Prologue and Epilogue with an explicit plain-English mathematical gloss (local data gluing consistently into a global whole).
   - "Docket" is reserved for Chapter 4 onward (removed from premature Ch. 1 uses).
3. Lexical Scrub Verification (Rules A, B, C & Decorative Metaphors):
   - Zero Gate-5 banned terms and zero unquoted narrator-voice physics/biology/astronomy/decorative metaphors (e.g., swarms, evolutionary, macroscopic, crystallized, natural history, ambush, anvil, specimen, gestation) across ch00-ch10.
