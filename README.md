# IML310 Library Fieldworks - AI-Assisted Knowledge Base (Google Antigravity Workspace)

## Overview

This workspace serves as an AI Agent knowledge base structured according to **Google Antigravity** specifications. It is configured to assist UiTM Diploma in Library Informatics (IM144) students in successfully completing their **IML310 Library Fieldworks** (industrial training/fieldworks).

### Student Context

- Student Name: Muhamad Nasrul Bin Hussain (Student ID: 2024620964)
- Institution: Universiti Teknologi MARA (UiTM) Cawangan Kedah (Kampus Sungai Petani/Merbok)
- Program: Diploma in Library Informatics (IM144) | Current CGPA: 3.64
- **Semester:** Semester 5 (Session 1, 2026/2027)
- **Course:** IML310 - Library Fieldworks (4 credit hours)
- **Faculty Coordinator:** Puan Anis Faradella binti Abdul Malik
- **Faculty Supervisor:** Dr. Noryana binti Ahmad Khusaini

### Internship Placement

- **Host Organization:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP)
- **Location:** JKR 2118, Jalan Perpustakaan, Seberang Jaya, 13700 Prai, Pulau Pinang
- **Duration:** 8 weeks (27 July 2026 – 18 September 2026)
- **Status:** Accepted (Confirmed by Puan Norma Binti Abdullah @ Omar, Pustakawan PPAPP)

## Antigravity Workspace Structure (SSOT Architecture)

The repository follows a clean Single-Source-of-Truth (SSOT) architecture organized by functional domains:

```
IML310/
├── README.md                              # Workspace overview & structural documentation
├── AGENTS.md                              # ★ Root AI Agent persona, tool scopes & system instructions
│
├── report/                                # [MASTER DELIVERABLE — SUBMISSION READY]
│   └── IML310-INTERN-REPORT.docx          # Strictly ONE master Word document (no copies elsewhere)
│
├── docs/                                  # [GITHUB PAGES WEB PREVIEW ONLY]
│   ├── .nojekyll                          # Disables Jekyll processing on GitHub Pages
│   └── index.html                         # Interactive web preview of the final report
│
├── logbooks/                              # [PRIMARY ACADEMIC EVIDENCE]
│   ├── week-01/ ... week-08/              # Authentic daily logs (Markdown only: YYYY-MM-DD-dayname.md)
│   ├── attendance/                        # 39 verified daily attendance records
│   ├── IML310-Complete-Logbook-Muhamad-Nasrul.docx # Complete compiled logbook
│   ├── IML310-Complete-Logbook-Muhamad-Nasrul.md
│   ├── tasks-todo.md                      # Outstanding action items & tasks
│   └── weekly-tracker.md                  # Weekly progress tracking & milestone tracker
│
├── media/                                 # [CENTRAL DIGITAL ASSET HUB]
│   ├── evidence/                          # Immutable daily training photos (day-01/ to day-36/)
│   ├── staff/                             # 151+ PPAPP staff portraits
│   ├── branding/                          # PPAPP client charter, logos & vector org charts
│   └── report-figures/                    # Figures, charts & QR cards used in the master report
│
├── special-project/                       # [DIGITAL INNOVATION DELIVERABLE]
│   └── README.md                          # PPAPP Branch Network 360° Virtual Tour Prototype guide
│
├── data/                                  # [CANONICAL DATA & SCHEMAS]
│   ├── course.json                        # Course structure, faculty mentors & grading rubrics
│   ├── report_payload.json                # Master report build dataset
│   ├── logbook_canonical.json             # Compiled 40-day logbook dataset
│   ├── media_manifest.json                # SHA-256 index, tags & report references for all 910 assets
│   ├── staff_index.json                   # Structured PPAPP staff directory
│   └── report_chapters/                   # Markdown chapter sources
│
├── admin/                                 # [OFFICIAL STATUTORY & UNIVERSITY LETTERS]
│   └── placement/                         # Offer letter, acceptance letter, student undertaking
│
├── references/                            # [UNIFIED REFERENCE LIBRARY]
│   ├── guidelines/                        # UiTM IML310 Student Guide & Practical Log Book PDF
│   ├── exemplars/                         # Senior internship report examples
│   ├── glossary.md                        # Library and Information Science glossary
│   └── useful-links.md                    # Official links, portals & catalog resources
│
├── knowledge-base/                        # [DOMAIN KNOWLEDGE BASE FOR MENTORING]
│   ├── course/                            # Course syllabus, rubrics, and learning outcomes
│   ├── institution/                       # UiTM system history & campus profile
│   ├── internship/                        # PPAPP organization, rotations, and student profile
│   ├── library-operations/                # Cataloging, RDA, MARC21, Koha, DDC, circulation
│   ├── logbook/                           # Logbook instructions and templates
│   ├── professional-development/          # Soft skills, ethics, and career pathways
│   └── report/                            # APA referencing, report structure, writing guides
│
├── templates/                             # [REUSABLE TEMPLATES]
│   ├── report-template.md                 # Chapter-by-chapter final report skeleton
│   ├── logbook-daily-template.md          # Single-day 3-column logbook template
│   ├── logbook-weekly-template.md         # Weekly logbook summary template
│   └── presentation-outline.md            # Final oral presentation slide structure
│
└── scripts/                               # [CONSOLIDATED PYTHON 3.13 TOOLING]
    ├── cli.py                             # Unified CLI: py -3.13 scripts/cli.py [audit|index-media]
    ├── core/                              # Centralized paths.py resolver
    ├── logbook/                           # Logbook compiler tooling
    ├── report/                            # Master report builder & OpenXML figure injectors
    ├── web/                               # Web preview builders
    ├── media/                             # SHA-256 media manifest generator
    └── audit/                             # SSOT validator & single-master-docx guard
```

## Tooling & Automation CLI

Run repository audit and asset management commands:
```bash
py -3.13 scripts/cli.py audit          # Enforce SSOT rules, zero root clutter, and master docx check
py -3.13 scripts/cli.py index-media    # Scan media/ and refresh data/media_manifest.json
```

## Agent Operational Integration

The Antigravity AI Agent executes tasks under strict isolation and scoping:

---

1. **System Persona & Scope:** Defined in `AGENTS.md` at root.
2. **Logbook Standard Enforcement:** Automatically governed by `knowledge-base/logbook/logbook-instructions.md`.
3. **Isolated Daily Logging:** Logs are created/edited per day (`logbooks/week-0N/YYYY-MM-DD-dayname.md`) without altering neighboring logs.
4. **Evidence Grounding:** All logs maintain dedicated media mapping to verifiable artifacts in `media/evidence/`.
5. **Single Master Deliverable:** Strictly one master report at `report/IML310-INTERN-REPORT.docx`.
