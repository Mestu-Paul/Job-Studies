# Bangladesh Bank AD (ICT) — Exam Prep

**Exam:** 11 December 2026 · 1 hour · 50 MCQs (~40 technical, 5 math, 5 GK) · +1 correct, −0.25 wrong
**Source analysed:** it.jobqns.com — all 34 MCQ papers in "IT MCQ Job Solution" (2021–2026) plus the 2026 papers in "Latest Post" (Combined Bank AE/AP/ANE, BPDB AE, Multiple Ministry AME/AP). About **1,400 technical MCQs**, with 2025–2026 papers weighted highest.

## How to use this folder

Each topic has its own folder:

- `notes.md` — what recent exams ask + cram notes. Read this first.
- `mcq-01.md`, `mcq-02.md`, … — 30 original practice questions each, answer key folded at the bottom.

For each set: answer on the `My answers:` line → tell me "check <topic> set N" → I mark it and explain → add mistakes to the **Weak spots log** below.

## What the latest papers look like (2025–2026)

| | |
|---|---|
| Technical share | ~60–80% of the paper (BB AD 2025: ~80% technical, rest GK + math) |
| Recall questions (full forms, ports, "which is LIFO") | ~40% |
| Concept questions (which ACID property, which deadlock condition) | ~35% |
| Scenario / calculation (subnetting, scheduling, cache EAT, tcpdump/ACL reading, BST traversal) | ~25% |

### Change vs. older papers (2021–2023)

- **More practical admin scenarios:** Linux/Windows commands, Wireshark and tcpdump output, Cisco ACLs, QoS, Wi-Fi security, password attacks.
- **New modern topics:** LLMs and transformers, MCP, microservices, REST/gRPC, Docker, the CAP theorem, design patterns, SOLID.
- **AI/ML grew** from ~1.5% to ~4% of technical questions. Security grew from ~7% to ~12%.
- **Basic electronics still appears** even for CSE posts: rectifier, Zener diode, Ohm's law, power factor.
- **Bank context:** thermal or dot-matrix printers at counters, IP cameras, mobile banking security.

### 2026 written papers (topic tags show where examiners focus now)

Subnetting (in almost every 2026 paper) · RAID · virtualization · cloud · firewall/attacks · ACID · OS deadlock/process · Big Data, ML & AI · SQL · UML/SDLC · routing protocols · NAT.

## Topic priority (2025–26 share of technical MCQs)

| # | Folder | Share | Sets |
|---|---|---|---|
| 1 | `01-Computer-Networks` | ~20% | 6 |
| 2 | `02-Computer-Security` | ~12% | 4 |
| 3 | `03-Data-Structures-Algorithms` | ~12% | 4 |
| 4 | `05-Digital-Logic-Architecture` | ~10% | 4 |
| 5 | `../content/04-Operating-System-Linux` | ~9% | 4 |
| 6 | `06-DBMS-SQL` | ~8% | 3 |
| 7 | `07-Programming-OOP` (OOP now in `../content/07-OOP`, 5 sets) | ~7% | 3 |
| 8 | `08-AI-ML-BigData` | ~4% | 2 |
| 9 | `13-Electronics-Electrical` | ~3% | 2 |
| 10 | moved to `content/13-Software-Engineering` | ~3% | 2 |
| 11 | `09-Cloud-DataCenter` | ~3% | 2 |
| 12 | `12-Data-Communication` | ~2% | 2 |
| 13 | `11-Web-Technology` | ~2% | 1 |
| 14 | `14-Discrete-TOC-Compiler-Numerical` | ~2% | 2 |
| — | `15-Math-Aptitude` | non-tech | 2 |
| — | `16-General-Knowledge` | non-tech | 1 |
| — | `99-Mock-Tests` | full 50-question, 60-minute papers | 4 mocks |

Shares are approximate (keyword-classified).

## 8-day plan

| Day | Date | Topics | Done |
|---|---|---|---|
| 1 | Dec 3 | Networks (notes + sets 1–3) | ⬜ |
| 2 | Dec 4 | Networks sets 4–6 · Security | ⬜ |
| 3 | Dec 5 | DS & Algorithms · Discrete/TOC/Compiler | ⬜ |
| 4 | Dec 6 | OS & Linux · Cloud/Data Center | ⬜ |
| 5 | Dec 7 | Digital Logic & Architecture · Electronics | ⬜ |
| 6 | Dec 8 | DBMS & SQL · AI/ML | ⬜ |
| 7 | Dec 9 | Programming/OOP · Software Engineering · Web · Data Comm · **evening: mock-01** | ⬜ |
| 8 | Dec 10 | Math · GK · **mock-02 (morning), mock-03 (afternoon)** · weak spots from all mocks | ⬜ |
| — | spare | mock-04 — use it whenever you finish a day early, or skip it | ⬜ |

mock-01 and mock-02 match the real paper's mix (~10 calculation questions out of 40). mock-03 and mock-04 are **harder**: 15–19 calculation questions out of 40, so a lower score or running out of time on them is expected.

If time is short, keep the order and drop the last set of each topic, not whole topics.

## Mock scores

| Mock | Date | Score (C − 0.25W) / 50 | Time used | Weakest topics |
|---|---|---|---|---|
| mock-01 | | | | |
| mock-02 | | | | |
| mock-03 | | | | |
| mock-04 | | | | |

## Exam-day strategy (−0.25 per wrong answer)

- **A pure random guess still gains on average:** ¼ × 1 − ¾ × 0.25 = +0.06 marks. So negative marking is a reason to think, not a reason to leave blanks.
- **Eliminate one option → always answer** (⅓ × 1 − ⅔ × 0.25 = +0.17). Eliminate two → +0.38.
- Leave a question blank only if you'd be guessing between options you actually believe are wrong (trap-heavy questions).
- **Pace:** 50 questions in 60 minutes is 72 seconds each. Do one fast pass (recall questions, ~30 min), then a second pass for calculations, and keep 5 minutes to fill skipped ones.
- Don't sink 3 minutes into one subnetting or scheduling question on the first pass. Mark it and come back.

## Wrong answers on the site — don't memorise these

| Where | Question | Site says | Correct |
|---|---|---|---|
| BB topic-wise page, AD(ICT) 2025 | C code: `x=3, y=2; if (x==2) y=3; else y=2;` print x, y | 2, 3 | **3 2** |
| BB topic-wise page, AD(ICT) 2025 | Priority scheduling average TAT | 0 | **12** (the MCQ paper page has it right) |
| Combined Bank AP 2026 (BY24) | `x=0; for i=1..5 { if (i%2==0) continue; x=x+1; }` | 12 | **3** (none of the options match; if the real code was `x=x+i`, then 9) |

## Weak spots log

Add anything you got wrong here so the Dec 10 review covers it.

-
