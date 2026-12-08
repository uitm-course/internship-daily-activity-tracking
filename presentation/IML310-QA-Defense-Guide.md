# IML310 Individual Presentation — Q&A Defense Guide (20% Rubric)

> **Goal:** Earn **17–20 / 20** (*"Address all questions with relevant, correct info, extra effort and creativity"*).  
> **Rule of Thumb:** Answer in **3 steps** — (1) Direct Answer, (2) Concrete PPAPP Evidence/Metric, (3) Best-Practice Rationale.

---

## Category A: Library Management Issues & Best Practices (50% Core)

### Q1. You proposed SSD + RAM upgrades for legacy PCs instead of buying new computers. Why is that a better management practice for a public library?
- **Direct Answer:** Retrofitting existing Dell OptiPlex and Acer Veriton towers with 240GB/480GB SATA SSDs and 4GB–8GB DDR4 RAM delivers immediate Koha and browser responsiveness at a fraction of the cost of full workstation replacement.
- **PPAPP Evidence:** During Week 2 in BTM, we upgraded legacy towers using ADATA SU650 SSDs, 4GB RAM modules, and bare-metal Acronis PE images — restoring sluggish terminals to reliable daily service without waiting for new capital procurement cycles.
- **Best-Practice Link:** For state statutory bodies operating under fixed annual budgets, lifecycle extension frees funds for collection acquisition and public outreach while still meeting PPAPP's 3-minute borrowing and 10-minute registration KPIs.

### Q2. How do you ensure CopiBook digitization of newspaper clippings and Penang monographs does not violate Malaysian copyright law?
- **Direct Answer:** Digitization must distinguish between *preservation copying* and *open public redistribution*, enforcing access tiers inside Koha WebOPAC.
- **PPAPP Evidence:** During Week 3 at *Unit Rujukan*, we handled *Berita Harian* clipping folders (`BRG.02/3` and `BRG.02/5`) and observed strict copyright notices next to photocopiers/scanners, as well as closed-access retrieval rules.
- **Best-Practice Link:** Under fair-dealing and library preservation principles, master archival surrogates of fragile/out-of-print works protect physical spines from handling damage; public-domain or PPAPP-published materials can be linked openly via MARC tag `856`, whereas in-copyright clippings remain restricted to on-premise intranet viewing inside the Reference Room.

### Q3. You already had 18 years of library experience at UiTM PTAR. What was the hardest technical adjustment between academic (PTAR) and public (PPAPP) librarianship?
- **Direct Answer:** Shifting from **Library of Congress Classification (LCC)** in an academic research environment to **Dewey Decimal Classification (DDC 23rd ed.)** and community-oriented shelving in a public library.
- **PPAPP Evidence:** At PPAPP, materials include high-volume children's fiction, translated comics (e.g., multi-volume `CK 741.5` series), and color-coded junior collections. Using PPAPP's *Panduan untuk Mengkatalog Bahan (Buku)* manual and tag `090` Cutter checks under Puan Hasliza prevented misfiling across regional branches.
- **Best-Practice Link:** Academic libraries organize for subject-depth research; public libraries organize for rapid browsing by families and children. Understanding both mental models makes a library practitioner far more versatile.

### Q4. Why did single-person physical end-processing create bottlenecks at BPPK, and how much difference did batch division make?
- **Direct Answer:** End-processing involves four distinct micro-tasks with different tool setups (silver RFID insertion, thermal barcode pasting, price-tiered plastic jacketing, and 2.5 cm spine labeling). When one person switches tools on every book, setup-switching overhead slows down the entire batch.
- **PPAPP Evidence:** Across 1,300 inspected volumes (`BPPK.BRG.01/5`), splitting the steps into sequential stations under Encik Parmeswaran and reconciling cleared loads against branch pigeonholes and the *Buku Rekod Penghantaran* kept trolleys moving smoothly without missing barcodes or labels.

### Q5. How should PPAPP ensure the PC Audit Toolkit checks don't become a one-off exercise?
- **Direct Answer:** Embed the **PPAPP PC Audit Toolkit** into a recurring monthly preventive maintenance checklist per branch, integrated into BTM's MS ISO quality monitoring records.
- **PPAPP Evidence:** During Week 2 counter audits, we detected instances where Windows Defender had been disabled on public/counter terminals. Automated or standardized monthly logs catch disabled protection before malware incidents occur.

---

## Category B: Special Project — PPAPP 360-Degree Virtual Tour

### Q6. Why did you build the Virtual Tour using Photo Sphere Viewer v5 and native ES Modules instead of React, Vite, or a commercial SaaS tour platform?
- **Direct Answer:** Zero recurring subscription cost, zero vendor lock-in, and zero build-step complexity for BTM maintenance.
- **PPAPP Evidence:** Commercial 360 platforms charge annual SaaS fees and lock panoramas behind proprietary clouds. By using browser-native HTML5, CSS3, Three.js, and Photo Sphere Viewer v5 via an ES import map, any BTM officer (such as Encik Zairul Iftarsani, who received the GitHub repo) can edit a scene coordinate or add a new branch on standard GitHub Pages, Apache, or Windows IIS without installing Node.js or npm.
- **Scale Proof:** The architecture smoothly handles **422 scene nodes** (`5376 × 2688` equirectangular panoramas) and **594 custom markers** across 7 locations on both desktop and mobile browsers.

### Q7. How did you protect library patrons' privacy while photographing 7 active public branches?
- **Direct Answer:** We implemented a strict **blue automotive tape floor grid protocol** (`X` = planned stop, `/` = completed, `*` = temporarily skipped occupied seat) and conducted primary shoots early in the morning (e.g., 9.00–11.00 AM) before peak crowds.
- **PPAPP Evidence:** On Day 36 at Seberang Jaya HQ, when a patron remained seated at a study station, we marked the spot with `*` and deferred capture until the area cleared so no patron appeared without consent.

### Q8. How will PPAPP keep the 360-Degree Virtual Tour updated if a branch renovates or rearranges shelves?
- **Direct Answer:** Modular folder structure per branch, standardized scene-graph JSON/JS configuration, and direct repository handover.
- **PPAPP Evidence:** During our Week 8 Malaysia Day sprint, we organized equirectangular folders cleanly by location, documented the workflow, presented live to Encik Syariful Nahar and 9+ BTM officers on Day 38, and transferred full GitHub repository access (`aplikasi-perpustakaan`) directly to Encik Zairul Iftarsani.

---

## Category C: Professional Practice, Policy & Recommendations

### Q9. How did you handle frustrated patrons regarding overdue fines or expired memberships if interns cannot touch money?
- **Direct Answer:** Transparency, empathy, and strict adherence to financial accountability boundaries.
- **PPAPP Evidence:** Under PPAPP policy, interns are prohibited from handling cash or DuitNow QR payments. Whenever inquiries arose at the circulation counter, I verified due dates and family loan quotas calmly in Koha, explained the policy clearly to de-escalate frustration, and escorted/referred only the final fee payment to permanent PPAPP officers beside the desk.
- **Best-Practice Link:** That experience directly inspired our recommendation for a **Day-1 Intern Orientation Handbook** so future trainees know their exact authorization boundaries before stepping up to the counter.

### Q10. Why do you recommend extending IML310 from 8 weeks to 10 weeks for future UiTM CDIM144 cohorts?
- **Direct Answer:** Eight weeks across six divisions gives roughly one week per division, which leaves very little margin when public holidays or multi-branch deployments occur alongside a major special project.
- **PPAPP Evidence:** To finish coding and organizing all 422 nodes of the 360-Degree Virtual Tour on top of our daily field shoots, our team voluntarily ran a 10-hour sprint on the Malaysia Day public holiday (16 September 2026) at Butterworth Digital Library. Two additional weeks (10 weeks total) would give future interns comfortable depth for both operational mastery and project testing.

### Q11. If PPAPP could only implement ONE of your four recommendations tomorrow with minimal budget, which should they choose first and why?
- **Direct Answer:** **Link the completed 360-Degree Virtual Tour onto the official PPAPP portal/WebOPAC** alongside deploying the **Day-1 Intern Orientation Handbook** — both require **zero additional capital expenditure** because the Virtual Tour is already built and hosted on GitHub Pages, delivering immediate statewide visibility for 7 branches overnight.

### Q12. How will your PPAPP experience benefit your continuing work at UiTM PTAR?
- **Direct Answer:** First, I now bring cross-standard fluency across both LCC and DDC/Sears workflows. Second, I gained hands-on bare-metal imaging, hardware retrofit, and network troubleshooting skills useful for PTAR counter terminals. Third, the Photo Sphere Viewer v5 spatial tour framework can be replicated directly to create an interactive virtual orientation tour for new UiTM PTAR students.

### Q13. What published literature or external library benchmarks support your proposed best practices?
- **Direct Answer:** Every recommendation aligns with established LIS standards and Malaysian library research cited in my report rather than ad-hoc opinion.
- **Literature & Standards Anchors:**
  - *Cataloging & Pre-Deployment Labs:* **Sinnasamy & Edzan (2015)** highlight the theory-to-practice gap in Malaysian LIS industrial training, supporting hands-on **Koha Community (2024)**, **MARC21 (Library of Congress, 2020)**, **RDA (ALA, 2013)**, and **Dewey (2011)** DDC 23rd ed. labs prior to deployment.
  - *Workstation & Client KPI Governance:* **PPAPP (2023)** Client Charter KPIs (3-min loan, 10-min registration) require responsive Koha browser endpoints backed by routine IT security auditing.
  - *Heritage Digitization & Spatial Discovery:* **IFLA/OAIS** planetary non-destructive preservation standards combined with **MARC21 tag 856** WebOPAC linking mirror standard national/state library digital repository practice.
