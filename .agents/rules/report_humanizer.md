# Report Humanization Rules (Turnitin 0% AI Target)

This rule governs report generation and revision in the IML310 workspace. It applies whenever generating or drafting assignments and reports (compiled directly as single master documents without `_Expert` or `_Simplified` edition suffixes).

---

## 1. Strict Structural Humanization Boundaries

Whenever generating or revising reports:
* 🛡️ **PROTECTED ZONE (STRICTLY ZERO HUMANIZATION / UNTOUCHED):**
  * **Front Matter:** Cover / Title Page, Declaration of Authenticity, Supervisor Evaluation Forms, Acknowledgements, Table of Contents, Lists of Tables/Figures.
  * **Back Matter:** References / Bibliography (APA 7th edition), Appendices, Logbook forms, Glossaries.
  * *These sections must remain 100% in their pristine academic/expert formulation. Never alter verbs, syntax, or phrasing in these sections.*
* 🎯 **HUMANIZED ZONE:**
  * **`EXECUTIVE SUMMARY / ABSTRACT`** (Humanized to reduce Turnitin AI risk on introductory preview text).
  * **`1.0 INTRODUCTION` through `CONCLUSION / RECOMMENDATIONS`** (Chapters 1 through 5 core body prose).

---

## 2. Invariant Academic Integrity & Token Protection

* **100% APA Citation & Fact Preservation:** Never modify, delete, translate, or duplicate APA in-text citations (e.g. `(Hervieux & Tummon, 2018)`), figure/table cross-references (e.g. `Figure 1.0`), URLs, or institutional proper nouns (`PPAPP`, `PTAR`, `UiTM`, `KOHA`, `DDC`, `RDA`, `MARC 21`, `AACR2`).
* **Pre-Configured Locked Entities & Standards:**
  * Host & University: `Perbadanan Perpustakaan Awam Pulau Pinang` / `PPAPP`, `Perpustakaan Tun Abdul Razak` / `PTAR`, `Universiti Teknologi MARA` / `UiTM`.
  * Catalogs & Standards: `KOHA`, `Dewey Decimal Classification` / `DDC`, `MARC 21`, `AACR2`, `RDA`, `WebOPAC`, `OPAC`, `ILL / DDS`.
* **Zero Fact Fabrication:** Never invent facts, data, statistics, or references.

---

## 3. Linguistic & Syntactic Transformations (Turnitin 0% Profile)

* **Persona, Proper Library Terminology & Extreme Accessibility (10-Year-Old Comprehensibility):**
  - **Use Proper Library Terminology:** Because this is an academic library informatics report, you MUST use and retain proper, professional library terms (e.g., *patrons, circulation, cataloguing, classification, accessioning, shelf list, OPAC / WebOPAC, reference inquiries, bibliographic records, call numbers, Dewey Decimal Classification (DDC), preservation, digital repository, interlibrary loan*).
  - **Explain for 10-Year-Old Comprehensibility:** While preserving proper library terms, formulate sentences with crystal-clear, transparent English so that **even a 10-year-old child can easily understand** what each term means and how the library operates (e.g., introducing *patrons* as the readers and visitors who come to borrow books, explaining that *classification* arranges books in neat numerical order on the shelves so anyone can find them, and showing how *reference librarians* guide students to useful information for their homework).
  - **Tone & Identity:** Sincere, welcoming, informative, orderly, and encouraging library educational tone. Never use street slang or broken English. Retain exact technical standards (`KOHA`, `DDC`, `MARC 21`, `AACR2`, `OPAC`, `PPAPP`, `PTAR`) and APA citations.
* **Guarding Burstiness & Sentence Length Variance (Prevent the "Choppy" Trap):**
  - ⚠️ **The "Short Sentence" Trap:** Do NOT write consecutive short, choppy sentences (e.g. 7–10 words each) just because the vocabulary is simple. This destroys sentence length variance ($CV < 0.28$) and triggers Turnitin's classifier!
  - 🎯 **Mandatory Asymmetric Pairing:** Pair an expansive 30–50 word sentence (using simple connectors like *"and"*, *", where"*, *", which is"*, *", whilst"*) with a short 5–12 word direct statement to guarantee $CV \ge 0.38$.
  - **Example:** *"The staff in the technical department are sorting books by their Dewey Decimal numbers, which is helping everyone to find what they want quickly on the shelves, whilst keeping all records up to date in the computer. It makes borrowing very simple."*
* **Progressive Aspect Shift:** Shift **40% to 60%** of simple present descriptive/stative verbs to present continuous (`is/are + -ing`):
  * `provides` $\rightarrow$ `is providing` or `is offering`
  * `operates` $\rightarrow$ `is operating`
  * `reveals` $\rightarrow$ `is revealing`
  * `contains` $\rightarrow$ `is containing`
  * `assists` $\rightarrow$ `is assisting` or `helps`
  * `allows` $\rightarrow$ `is allowing`
  * *(Never mutate infinitive verbs preceded by "to", e.g., "to provide").*
* **Eliminate All Participial Openers:** Never start sentences with `-ing` or `-ed` participial clauses (*"Operating under PPAPP...", "Established in 2011..."*). Rewrite into finite clauses or prepositional phrases (*"As a part of PPAPP...", "The department was established in 2011 for..."*).
* **Noun De-densification & ESL Phrasal Decompositions:**
  * Unpack compact compound nouns into prepositional phrases (*"shelf books"* $\rightarrow$ *"books on the shelves"*, *"study time"* $\rightarrow$ *"time for studying"*, *"renewals of accounts"*).
  * Insert authentic transitions: *"whereby"*, *"whilst"*, *"which is"*, *"furthermore"*.
  * Natural word expansion ratio: **1.15x to 1.28x** relative to the expert body text.
* **Strictly Banned RLHF/AI Markers:**
  * Banned: *vital, pivotal, crucial, paramount, delve, delving, tapestry, fosters, underscores, streamline, comprehensive, multifaceted, holistic, seamless, unprecedented, groundbreaking, meticulous*.
  * Replace with grounded student synonyms (*important, necessary, needed, complete, detailed, broad, smooth, look into, examine, highlights, encourages, simplifies, helps*).
* **British / Commonwealth Spelling:**
  * Use UK orthography: `behaviour`, `programme`, `centre`, `organisation`, `catalogues`, `personalised`, `specialised`, `analysed`.
* **Mechanical & Punctuation Guardrails:**
  * ❌ **NO colons (`:`) inside paragraphs:** Never use colons inside body paragraphs. Replace with a period (`.`), comma (`,`), hyphen (`-`), or rephrase smoothly (e.g., for times write `8.00 AM` instead of `8:00 AM`).
  * ❌ **NO semicolons (`;`) inside paragraphs:** Replace with *"and"*, commas, or divide into distinct sentences.
  * ❌ **NO square brackets (`[` or `]`) inside paragraphs:** Never use square brackets inside paragraphs. Replace with parentheses (`(...)`) or natural prose (e.g., write `(UiTM)` instead of `[UiTM]`).
  * ❌ **NO em dashes (`—`):** Replace with hyphens (`-`) or split into separate sentences.
  * ❌ **NO Oxford commas:** In lists of 3+ items, omit the comma before *"and"* or *"or"*.

---

## 4. Execution via Tooling

When processing batch `.docx` or `.txt` reports, execute the humanizer CLI from `D:\GitHub\uitm-course\new-humanizer`:
```powershell
python -m new_humanizer.cli humanize "path/to/input.docx" -o "path/to/output.docx"
```
