# Shared Lexical Contract & Editorial Standards

This contract unifies the editorial rules across all four volumes of the *Philosophy of Mathematics* tetralogy (*Conjecture*, *Theory Building*, *Intuition*, and *Steering*). Automated enforcement is implemented in [`tetralogy_lint.py`](./tetralogy_lint.py).

---

## 1. Voice, Audience & Core Expository Rules

1. **Analytical Register:** Sober, plain-English mathematical philosophy for a dual audience of working mathematicians and mathematically curious general readers. Volumes I–III are strictly **third-person**; first-person `0 AM` laboratory chronicles (`incommensurate-cut`) are reserved exclusively for Volume IV (*Steering*).
2. **Define-Before-Use in Plain Prose:** Every mathematical, logical, neurocognitive, or type-theoretic term (e.g., *manifold*, *cross-ratio*, *ternary notation*, *locally finite poset*, *Primitive Recursive Arithmetic*, *ultrametric*, *Einstellung*, *totalized division*) must be defined in clear English inside the exact sentence where it first appears—never deferred to detached glossary sidebars.
3. **Flint-Before-Thesis ("Lead to Water"):** Present the concrete mathematical proof, primary historical text, or controlled empirical measurement *before* drawing any philosophical lesson. Never preach ex cathedra.
4. **Professed Creed vs. Operational Reflex:** Never caricature practitioners as naive formalists or naive visualists; distinguish explicit philosophical creeds from measured operational reflexes under cognitive or formal load.
5. **Single-Home Case-Study Discipline:** Every mathematical episode, cognitive study, and `0 AM` benchmark owns a single Primary Home in [`SERIES_REGISTRY.md`](./SERIES_REGISTRY.md). Outside its Primary Home, cross-chapter callbacks are capped at **one sentence** (or the treaty cap explicitly recorded in `SERIES_REGISTRY.md`).
6. **Epistemic Candor:** Draw hard boundaries between formally proved theorems, empirical behavioral/neuroimaging findings (with sample sizes and caveats), and open philosophical or institutional questions.

---

## 2. Banned Vocabulary & Authorized Figurative Domains

### 2.1 Banned Journalistic Hyperbole (Error in Narrator Voice)
Never inflate mathematical proofs, historical crises, or `0 AM` developments with sensational adjectives or verbs:

- **Core Series Bans:** `seismic`, `revolutionary`, `breathtaking`, `paradigm-shattering`, `miraculous`, `mind-bending`, `shocking`, `earth-shattering`, `magical`, `unbelievable`, `staggering`, `devastating`, `wild`.
- **Extended Vol I / Vol II Bans:** `mind-blowing`, `game-changer`, `jaw-dropping`, `tidal wave`, `tsunami`, `race against time`, `insane`, `detonates`.
- **Advisory Watch (`WARN`):** Bare `shatter` / `shatters` / `shattered` (banned in Vol I; review carefully in Vols II–IV to ensure literal precision rather than journalistic sensationalism).
- **Preferred Plain Replacements:** `significant`, `substantial`, `unexpected`, `far-reaching`, `overturned`, `refuted`, `invalidated`, `abrupt`, `sharp`, `consequential`, `deceptive`, `discontinuous`.
- **Verbatim Quotation Exception:** Direct primary-source quotations inside quotation marks or `\epigraph{...}{...}` blocks (e.g., Lakatos's *"much more revolutionary"* in Vol II Ch. 4's epigraph) are exempt from narrator-voice hyperbole bans.

### 2.2 Banned Figurative Physics, Pop-Evolutionary & Biological Metaphors (Error in Narrator Voice)
Eliminate borrowed idioms from mechanics, thermodynamics, evolutionary pop-psychology, and biology:

- **Banned Physics / Mechanics Metaphors:** `momentum`, `trajectory`, `gravity`, `gravitational pull`, `friction`, `catalyst`, `shockwave`, `phase transition` (use *regime border* or *structural threshold*), `quantum leap`, `tectonic shift`, `critical mass`, `tipping point`, `ripple effect`, `black hole`, `dark matter`.
- **Banned Pop-Evolutionary & Biological Metaphors:** `ecosystem`, `megafauna`, `evolutionary fitness`, `caveman`, `primate brain`, `saving glucose`, `DNA`, `immune system`, `organ` (when used figuratively for institutions/theories; literal neuroanatomy terms like *cortex*, *parietal*, *hippocampus* are exempt when reporting empirical fMRI studies).
- **Preferred Plain Replacements:**
  - `trajectory` $\to$ *course, path, development, sequence*
  - `momentum` $\to$ *pace, adoption, expansion*
  - `friction` $\to$ *resistance, contention, procedural difficulty*
  - `gravity` / `gravitational pull` $\to$ *centrality, organizing role*
  - `catalyst` $\to$ *trigger, occasion, turning point*
  - `phase transition` $\to$ *regime border, structural threshold*
  - `ecosystem` $\to$ *landscape, archive, library, community*

### 2.3 Three Authorized Figurative Domains
Where plain prose benefits from a disciplined comparison, restrict imagery to three concrete human domains:

1. **Architectural, Cartographic & Drafting:** *blueprint, foundation, load-bearing beam, scaffolding, vault, quarry, survey, drafting table, elevation, projection, aperture, corridor, mansion, entrance.*
2. **Legal, Jurisdictional & Institutional:** *office, charter, warrant, jurisdiction, court of cross-examination, eviction, smuggler, border tariff, customs gate, deed, compact, docket, witness, audit.*
3. **Archival, Minting & Accounting:** *ledger, census, registry, balance sheet, watermark, counterfeit, seal, prospectus, sheaf, errata, margin note, wastebasket.*

---

## 3. Unified `BM` / `AM` (*Mathocalypse*) Chronology Standard

- **Canonical Spelling & Meaning:** *Mathocalypse* (from Greek *apokalypsis*, an unveiling rather than a destruction), anchored at **`0 AM` = Autumn 2026 CE**, when formal proof manufacturing decoupled from human comprehension.
- **Exact Conversion Arithmetic (Enforced by `tetralogy_lint.py`):**
  - **CE years ($1 \le Y < 2026$):** $\text{BM} = 2026 - Y$, so $\text{BM} + Y = 2026$.
    *(Examples: Descartes 1628 CE = `398 BM`; Kant 1781 CE = `245 BM`; Cantor 1877 CE = `149 BM`; Rota 1964 CE = `62 BM`; Wang–Zahl 2025 CE = `1 BM`.)*
  - **BCE years ($Y\text{ BCE}$, no year zero):** $\text{BM} = 2026 + Y - 1$, so $\text{BM} - Y = 2025$.
    *(Example: Euclid c. 300 BCE = c. `2325 BM`.)*
  - **Post-watershed years ($Y \ge 2026$):** $\text{AM} = Y - 2026$, so $Y - \text{AM} = 2026$.
    *(Examples: Autumn 2026 = `0 AM`; 2027 = `1 AM`; 2036 = `10 AM`.)*
- **Prose Calibration:** Use ordinary calendar dates (*in 1877*, *in 1964*) inside biographical narratives so prose reads smoothly; deploy `BM`/`AM` for cross-epochal spans and throughout Part IV.

---

## 4. Audio-Hardened Prose Hygiene (Dual Print / M4B Target)

1. **Ban Raw `"zero-sorry"`:** Never write `"zero-sorry"` in prose (neural TTS voices misread `"sorry"` as a conversational apology: *"two hundred fifteen zero... sorry, Lean four theorems"*). Always write **`"sorry-free"`** or **`"without unproved placeholders"`**.
2. **Anchor First-Occurrence `"0 AM"`:** On the first appearance of `0 AM` in any chapter or unit, anchor it to its calendrical/epochal gloss (*"Autumn 2026, or 0 AM"*, *"0 AM (Autumn 2026)"*, *"0 AM (Mathocalypse)"*) so listeners and readers never confuse it with midnight clock time. In TTS scripts, `0 AM` renders deterministically as `"zero A.M."`.
3. **Spoken Formula Integrity:** Every inline or display formula must sit cleanly inside natural prose syntax and pass through `shared/audiobook/tts_preprocess.py` with zero leaked digits (`[0-9]`) or raw LaTeX backslashes, honoring all locks in `shared/audiobook/phonetic_locks.json`.
