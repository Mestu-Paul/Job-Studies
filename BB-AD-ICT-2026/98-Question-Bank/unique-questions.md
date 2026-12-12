# Unique Questions — BB AD (ICT) Exam, 11 December 2026

Source: `raw/batch-01.md` … `raw/batch-04.md`। মোট ~151টা line থেকে **72টা unique প্রশ্ন**।

- **Seen in** column-এ `B3-12` মানে batch-03-এর ১২ নম্বর প্রশ্ন। Batch-04-এর নম্বরগুলো source-এর মতোই রাখা (34 দুইবার আছে, তাই `34a`/`34b`)।
- **×** = কয়টা batch-এ এসেছে। ৪ মানে চারটা source-এই আছে, তাই প্রশ্নটা পরীক্ষায় আসা প্রায় নিশ্চিত।
- ⚠️ = source-গুলোর মধ্যে অমিল, অথবা কোনো source-এ দেওয়া answer ভুল। নিচে [Discrepancies](#discrepancies) section দেখুন।
- 🔎 = 2026-এর current affairs। Source-এর answer রাখা আছে, কিন্তু আমি নিজে verify করতে পারিনি।

## Current Affairs & GK

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 1 | Youngest-ever Woman Grandmaster (October 2026)? | Bodhana Sivanandan 🔎 | B1-1, B3-11, B4-2 | 3 |
| 2 | Old/ancient name of Barishal? | Chandradwip (চন্দ্রদ্বীপ) | B1-2, B3-9, B4-4 | 3 |
| 3 | Oxford Word of the Year 2026? | Slopaganda 🔎 | B1-5, B3-10, B4-6 | 3 |
| 4 | GI-tagged Khirshapat (ক্ষীরশাপাতি) mango belongs to which district? | Chapainawabganj | B1-12, B3-17, B4-27 | 3 |
| 5 | Which country has the most time zones? | France (12, overseas territories সহ) | B2-1, B3-31, B4-63 | 3 |
| 6 | Which AI model has Alibaba released? | Qwen | B1-23, B3-2, B4-1 | 3 |
| 7 | Which planet has the most moons? | Saturn | B2-3 | 1 |
| 8 | "One Citizen, One ID" project is being done with which country's assistance? | — (কোনো source-এ answer নেই) 🔎 | B4-16 | 1 |
| 9 | Who works on eGov? (options: BB / BRTC / BBS) | — (option-গুলো অস্পষ্ট) ⚠️ | B4-35 | 1 |

## AI / ML

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 10 | Modern LLMs (e.g. ChatGPT) are based on which architecture? | Transformer | B1-3, B3-14, B4-15 | 3 |
| 11 | Which is a (popular) vector database? | Pinecone | B1-4, B3-15, B4-10 | 3 |
| 12 | Which protocol do MCP (Model Context Protocol) servers use? | JSON-RPC 2.0 | B1-6, B3-16, B4-45 | 3 |
| 13 | Which temperature setting gives consistent/deterministic output? (0.0 / 0.5 / 1.0) | 0 | B1-24, B3-21, B4-29 ⚠️ | 3 |
| 14 | An LLM confidently generates incorrect information — called? | Hallucination | B2-19, B3-22, B4-21 | 3 |
| 15 | Activation function commonly used in hidden layers? | ReLU | B2-20, B3-3, B4-59 | 3 |

## Computer Networks & Web

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 16 | Which HTTP method is used to update an item/resource? | PUT | B1-8, B3-4, B4-55 | 3 |
| 17 | HTTP status code for rate limiting? | 429 (Too Many Requests) | B1-9, B3-1, B4-17 | 3 |
| 18 | IP address দেওয়া আছে — MAC address বের করতে কোন protocol? | ARP ⚠️ | B1-10, B3-23, B4-42 | 3 |
| 19 | IPv6-এ ARP-এর কাজ কোনটা করে? | NDP (Neighbor Discovery Protocol) | B4-8 | 1 |
| 20 | Ethernet cable connected, কিন্তু link LED blink করছে না — কোন layer আগে check করবেন? | Physical Layer | B1-11, B3-24, B4-58 | 3 |
| 21 | Website IP address দিয়ে খোলে, domain name দিয়ে খোলে না — সমস্যা কোথায়? | DNS | B1-21, B3-29, B4-51 | 3 |
| 22 | Cable used for Ethernet networking? | UTP | B3-25 | 1 |
| 23 | Ping করে দেখা গেল server কাজ করছে না — কোন port-এ সমস্যা বের করতে কী use করবেন? (telnet / nslookup / traceroute) | telnet | B4-41 | 1 |
| 24 | Real-time (network) data analyze করতে কী ব্যবহার হয়? | Wireshark | B4-32 | 1 |
| 25 | Which Wi-Fi security standard is least protected? | WEP | B4-49 | 1 |
| 26 | Contactless payment-এ কোনটা ব্যবহার হয়? | NFC | B4-48 | 1 |
| 27 | Load balancing algorithm নিয়ে প্রশ্ন | — (details নেই) | B4-11 | 1 |
| 28 | Firewall নিয়ে প্রশ্ন | Reverse proxy (details নেই) | B4-20 | 1 |

## Computer Security

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 29 | What does a digital signature ensure? | Authentication, Integrity, Non-repudiation | B1-19, B3-27, B4-52 | 3 |
| 30 | Eavesdropping-এ CIA triad-এর কোনটা violate হয়? | Confidentiality | B2-8, B4-34a | 2 |

## DBMS / SQL

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 31 | Table না মুছে সব data delete করার SQL command? | TRUNCATE | B1-18, B3-5, B4-56 | 3 |
| 32 | Multivalued dependency কোন normal form solve করে? | 4NF | B1-26, B4-33 | 2 |

## Operating System & Linux

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 33 | Which is NOT a necessary condition for deadlock? | Race condition | B1-22, B4-14 | 2 |
| 34 | Which scheduling algorithm is non-preemptive? | FCFS | B2-10, B4-37 | 2 |
| 35 | Starvation কীভাবে দূর করবেন? | Aging | B4-40 | 1 |
| 36 | Which RAID level tolerates two disk failures (double fault tolerance)? | RAID 6 | B1-20, B3-8, B4-36 | 3 |
| 37 | Which backup type needs the least disk space? | Incremental backup | B2-11, B4-43 | 2 |
| 38 | User = rwx, group = r, others = x দিতে command কী? | `chmod 741` | B4-47 | 1 |
| 39 | Type-1 hypervisor-এর আরেক নাম? | Bare-metal hypervisor | B4-12 | 1 |

## Cloud / DevOps

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 40 | Which is a configuration management tool? | Ansible / Puppet ⚠️ | B2-5, B4-44 | 2 |
| 41 | What is the role of a Docker volume? | Persistent data storage | B2-6, B4-34b ⚠️ | 2 |
| 42 | Which is a container orchestration tool? | Kubernetes | B2-9, B4-22 | 2 |

## Software Engineering

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 43 | In SDLC, which model is risk-driven? | Spiral Model | B2-2 | 1 |
| 44 | Mass release-এর আগে real data/user দিয়ে testing-কে কী বলে? | Beta Testing | B2-7 | 1 |
| 45 | একটা software modify করা হয়েছে — এটা কোন maintenance? | Corrective ⚠️ | B4-9 | 1 |
| 46 | Design Principle থেকে কয়েকটা প্রশ্ন | — (details নেই) | B4-13 | 1 |

## Programming & OOP

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 47 | Which pointer expression does NOT increment the pointed value by 1? (P++, P+=1, \*P=\*P+1, \*P++) | `*P++` ⚠️ | B2-4 | 1 |
| 48 | Superclass member যা subclass সরাসরি access করতে পারে না — কোন access modifier? | private | B2-13, B3-35 | 2 |
| 49 | Method/function overloading কখন resolve হয় (কোন polymorphism)? | Compile time | B2-17, B3-32, B4-18 | 3 |
| 50 | Dynamic language-এ variable type কখন check/determine হয়? | Runtime ⚠️ | B2-18, B3-33, B4-19 | 3 |
| 51 | Java class-এ কোন inheritance support করে না? | Multiple inheritance | B1-27, B3-34, B4-50 | 3 |
| 52 | Code reusability কোন OOP concept-এর সাথে যুক্ত? | Inheritance | B3-28, B4-64 | 2 |

## Data Structures & Algorithms

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 53 | Minimum Spanning Tree বের করার algorithm? | Kruskal (Prim-ও হয়) | B1-25, B3-13, B4-60 | 3 |
| 54 | BST-তে 3, 6, 5, 4, 7, 2, 1 insert করলে কোন node সবচেয়ে গভীরে থাকে? | Node 4 (depth 3, root = 0) | B4-53 | 1 |
| 55 | Evaluate postfix: `2 3 4 * - 5 +` | −5 | B4-54 | 1 |

## Electronics

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 56 | Amplification-এর (এবং switch-এর) জন্য কোন semiconductor device? | Transistor | B1-17, B3-26, B4-57 | 3 |

## Math & Aptitude

| # | Question | Answer | Seen in | × |
|---|----------|--------|---------|---|
| 57 | If x + 1/x = 3, find x⁵ + 1/x⁵ | 123 | B1-15, B2-21, B3-6, B4-26 | **4** |
| 58 | Population: Q1-এ +10%, Q2-এ −10%, Q3-এ +20%; এখন 59,400। শুরুতে কত ছিল? | 50,000 | B1-7, B3-30, B4-25 | 3 |
| 59 | দুটো pipe একটা tank 6 আর 12 (unit)-এ ভরে — একসাথে কত সময়? | 4 (একই unit-এ) ⚠️ | B1-14, B3-19, B4-23 | 3 |
| 60 | Positive integer x বের করুন। I: x² = 16, II: x is even/positive। কোন statement যথেষ্ট? | Only I ⚠️ | B1-16, B3-20 | 2 |
| 61 | Island : Ocean :: Oasis : ? | Desert | B1-13, B3-18, B4-5 | 3 |
| 62 | Next number: 1, 2, 6, 15, 31, 56, ? | 92 | B2-22, B3-7 | 2 |
| 63 | Selling price Tk. 655 থেকে Tk. 675 হলো, profit 8 percentage point বাড়ল — cost price কত? | Tk. 250 ⚠️ | B2-14, B3-36, B4-24 | 3 |
| 64 | Simple interest Tk. 1,000, rate 12.5%, time 10 years — principal কত? | Tk. 800 | B2-15, B3-37, B4-28 | 3 |
| 65 | তিনটা ঘড়ি 8, 10, 15 মিনিট পরপর বাজে; সকাল 10টায় একসাথে বেজেছে — আবার কখন একসাথে বাজবে? | 12 PM | B2-16, B3-38, B4-62 | 3 |
| 66 | Queue-তে একটা মেয়ে সামনে থেকে 13তম, পেছন থেকে 17তম — মোট কতজন? | 29 | B2-12, B3-39, B4-61 | 3 |
| 67 | 1 থেকে 50-এর মধ্যে একটা সংখ্যা নিলে সেটা 3 ও 4 দুটো দিয়েই বিভাজ্য হওয়ার probability? | 2/25 | B3-12, B4-30 | 2 |
| 68 | Non-leap year-এ 1 January Monday হলে 1 March কী বার? | Thursday | B2-23 | 1 |
| 69 | MTBF = 90, MTTR = 10 — availability কত? | 90% | B4-3 | 1 |
| 70 | 2⁶⁴-এ কয়টা digit? | 20 | B4-7 | 1 |
| 71 | A-এর বয়স B-এর দ্বিগুণ; 3 বছর আগে তিনগুণ ছিল — B-এর বর্তমান বয়স? | 6 | B4-46 | 1 |
| 72 | একটা cube রং করে 64টা ছোট cube-এ কাটা (exact প্রশ্ন জানা নেই) | 3 face রঙিন: 8, 2 face: 24, 1 face: 24, রংহীন: 8 | B4-31 | 1 |

## Working for computed answers

- **57:** x² + 1/x² = 3² − 2 = 7; x³ + 1/x³ = 3³ − 3·3 = 18; x⁵ + 1/x⁵ = 7·18 − 3 = **123**।
- **58:** P × 1.1 × 0.9 × 1.2 = 1.188P = 59,400 → P = **50,000**।
- **59:** 1/6 + 1/12 = 3/12 = 1/4 → **4**।
- **60:** x positive integer আর x² = 16 → x = 4, তাই I একাই যথেষ্ট। II দিয়ে একটা নির্দিষ্ট মান পাওয়া যায় না।
- **62:** পরপর পার্থক্য 1, 4, 9, 16, 25 (perfect square) → পরেরটা 36 → 56 + 36 = **92**।
- **63:** SP বাড়ল 20 = CP-এর 8% → CP = **250**।
- **64:** P = (1000 × 100) / (12.5 × 10) = **800**।
- **65:** LCM(8, 10, 15) = 120 মিনিট = 2 ঘণ্টা → **12 PM**।
- **66:** 13 + 17 − 1 = **29**।
- **67:** 3 ও 4 দুটো দিয়েই বিভাজ্য মানে 12 দিয়ে বিভাজ্য: 12, 24, 36, 48 → 4/50 = **2/25**।
- **68:** 31 + 28 = 59 দিন পরে; 59 mod 7 = 3 → Monday + 3 = **Thursday**।
- **69:** MTBF / (MTBF + MTTR) = 90/100 = **90%**।
- **70:** ⌊64 × log₁₀2⌋ + 1 = ⌊19.27⌋ + 1 = **20** (2⁶⁴ = 18,446,744,073,709,551,616)।
- **71:** A = 2B; 2B − 3 = 3(B − 3) → **B = 6**।
- **72:** 4×4×4 cube: corner = 8 (3 face), edge = 12 × 2 = 24 (2 face), face-center = 6 × 4 = 24 (1 face), ভেতরের = 2³ = 8 (রংহীন)।
- **54:** 3 root; 6 → 3-এর right; 5 → 6-এর left; 4 → 5-এর left (depth 3); 7 → 6-এর right; 2 → 3-এর left; 1 → 2-এর left (depth 2)। সবচেয়ে গভীরে node **4**।
- **55:** 3 × 4 = 12 → 2 − 12 = −10 → −10 + 5 = **−5**।

## Discrepancies

- **#18:** B1-এ answer লেখা "RAP" — এটা typo/ভুল। ঠিক answer **ARP** (RARP উল্টো কাজ করে: MAC থেকে IP)।
- **#59 (pipes):** unit একেক source-এ একেক রকম। B1: "1/12 hour আর 1/6 hour", B3: 6 আর 12 **hours**, B4: 6 আর 12 **minutes**। B1-এর মান ধরে হিসাব করলে 4 আসে না (উত্তর হয় 1/18 hour), তাই B1-এর wording সম্ভবত ভুল মনে রাখা। যে unit-ই হোক, 6 আর 12 → 4।
- **#60:** Statement II-এর wording নিয়ে অমিল। B1 বলছে "x is even", B3 বলছে "x is positive"। দুটো ক্ষেত্রেই answer **Only I**।
- **#63:** B4-এ মান **624 → 634** (পার্থক্য 10, তাই CP = 125)। B2 আর B3 দুটোতেই **655 → 675** (CP = 250)। বেশিরভাগ source-এ যেহেতু 655 → 675, সেটাকেই মূল প্রশ্ন ধরেছি।
- **#13:** B4-29-এ শুধু লেখা "কোনটা বেটার predict করতে পারবে? (0.0, 0.5, 1.0)"। Option-গুলো দেখে মনে হয় এটা temperature-এর প্রশ্নই, তাই এখানে merge করেছি।
- **#40:** B2-তে answer Ansible, B4-তে Puppet। দুটোই configuration management tool, তাই সম্ভবত একই প্রশ্ন, শুধু option আলাদা মনে আছে।
- **#41:** B4-34b-তে শুধু "Docker file নিয়ে প্রশ্ন" — এটা Docker volume-এর প্রশ্নই কিনা নিশ্চিত না।
- **#47:** দেওয়া option অনুযায়ী P++, P+=1, \*P++ — তিনটাই pointed **value** না বাড়িয়ে pointer সরায়। শুধু `*P = *P + 1` value বাড়ায়। তাই option সম্ভবত ভুল মনে রাখা। আসল option হয়তো ছিল (\*P)++, ++\*P, \*P+=1, \*P++ — সেক্ষেত্রে answer **\*P++**।
- **#50:** B3 নিজেই বলেছে "question wording uncertain"। Dynamic typing-এ type **runtime**-এ check হয়।
- **#45:** "Modify" বললে context ছাড়া বোঝা যায় না। Bug fix হলে Corrective, নতুন environment-এ মানাতে হলে Adaptive, নতুন feature হলে Perfective। Source-এর answer Corrective।
- **#9:** Option-এ "BRTC" সম্ভবত BTRC। e-Government-এর মূল কাজ করে BCC (Bangladesh Computer Council) / a2i। দেওয়া option থেকে নিশ্চিত answer বলা যাচ্ছে না।
- **#29:** B1-এ answer কাটা পড়েছে ("repro...")। সম্ভবত **non-repudiation**।
- **#1, #3, #8:** 2026-এর ঘটনা। Answer source থেকে নেওয়া, verify করে নেবেন।
