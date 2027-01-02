# Bangladesh Bank AD (ICT) — Written Exam Plan

Written exam: **Friday 15 January 2027**. Preliminary passed. 17 study days (29 Dec 2026 to 14 Jan 2027).

This plan does not try to cover everything. It covers the parts of each topic that come up again and again across the question sets. Anything not listed here is lower priority. Skip it unless you have time left.

## 1. What the written paper contains (200 marks)

| Part | Marks | Daily time |
|---|---|---|
| ICT | 150 | most of the day |
| Focus writing (English) | 10 | 20 min |
| Bangla to English translation | 10 | 10 min |
| Fundamentals of statistics | 10 | 15 min |
| General math problems | 20 | 20 min |

ICT topics named in the notice (Bangladesh Bank HR-1, notice 95/2026, 3 Dec 2026):
- Data structures; digital logic and algorithms
- Software engineering
- Structured and object-oriented programming
- DBMS
- Client-server architecture and web programming; secure programming
- Internet, web technology and cybersecurity
- Data communication, networking and operating systems
- Emerging technologies
- Fintech, payment systems, big data, data security, CBDC
- Data centre, cloud computing and virtualization

**Not in the notice:** microprocessors and computer architecture (8085/8086). Skip the "Microprocessor and CA written" file. The only exception is the cache and memory hierarchy, which belongs to OS.

## 2. Where the question sets are

The coaching PDFs are in `drive-pdfs/` in this repo. They are kept on this computer only and are git-ignored, so they never go to GitHub. "Q" numbers below refer to those files.

| Short name | File |
|---|---|
| FIN | `Top Most Important 60 Question on Fintech Payment System CBDC Big Data and Data Security.pdf` |
| SEC | `Top Most 70 from security.pdf` |
| WEB | `Top most 40 written Question from Web programming secure programming client server architecture.pdf` |
| DBMS | `DBMS Written Note (1).pdf` |
| OOP | `Top Most 100 Wriiten Question From oop java.pdf` |
| C | `Top Most Important 100 C Programming.pdf` |
| DS | `DS Written Note.pdf` |
| DLD | `Top Most 100 Wriiten Question From Digital Logic Design.pdf` |
| OS | `Top Most 100 Written Question From OSMM.pdf` |
| CLOUD | `Top Most 50 Important Question On cloud computing.pdf` |
| DC | `Top Most Important 70 Question From Data Communication (4).pdf` |
| PRAC | `25_Practical_Solved.pdf` (HTML, JavaScript, PHP and SQL programs) |

## 2a. What Bangladesh Bank actually asked in past written papers

I checked three past Bangladesh Bank written papers on it.jobqns.com on 29 Dec 2026. The list below summarises their question **types** in my own words; it does not copy the questions.

**AD (ICT) 2025** (exam 7 Feb 2025): eight ICT written questions, every one applied, none "define X".
1. Build a **min-heap** from a given array, showing each swap.
2. Write a **program** in any language that prints the elements two arrays have in common and counts them.
3. Draw the **truth table** for a given Boolean expression.
4. **Banker's algorithm** with 4 resource types and 5 processes: find the Need matrix and the safe sequence.
5. A person sends an email. Name the **application-layer and transport-layer protocols** (SMTP, TCP) and draw the flow.
6. Decompose a **bank schema** (branch and account columns) and give the **primary and foreign keys** of each table, with the normal form.
7. A Bangladesh Bank link between two cities: calculate **propagation delay, transmission delay, router delay and RTT**.
8. Draw a **secure network architecture** for Bangladesh Bank, with clients, web, mail and DNS servers, a **DMZ** and **firewalls**.

The non-technical part had a definite integral, word-problem maths, translation and short notes.

**Assistant Programmer 2023:**
- Hashing with **linear probing** (mod 13).
- **MITM attack on Diffie-Hellman**.
- The CIA triad.
- An **LCM program**.
- Identifying **overloaded, overridden and hidden methods** in Java code.
- A **complete binary tree** given as an adjacency list, converted to an array.
- Finding keys in a table.
- **Which OSI layer handles end-to-end encryption**.
- A class diagram for a network.
- Focus writing: *the growing use of technology in the financial services industry*.
- Translation in both directions.

**Assistant Programmer 2019:**
- A C program to find the maximum of 20 prices.
- A probability problem on 10 random bits.
- How to protect a computer from malware.
- The duties of a DBA.
- Converting decimal to octal.
- **The two OSI layers that do flow control**.
- **Firewall: how it works, plus a LAN diagram showing where it sits**.
- SOAP.
- A **Java overdraft-account class** that extends a bank account.

**What this means for you:**
- **Bangladesh Bank asks short, applied questions in a bank setting.** Expect "Bangladesh Bank wants to...", then a calculation, a diagram or a small program. Practise *doing* things (trace, calculate, draw, code) more than writing long theory.
- **Repeated areas.** Make sure you can do each of these by hand:
  - building a heap;
  - hashing with collisions;
  - Banker's algorithm;
  - placing protocols in OSI/TCP-IP layers;
  - a network diagram with a firewall and DMZ;
  - database keys and normalization;
  - a simple array or number program;
  - a Java bank-account class using inheritance and overriding;
  - Diffie-Hellman and the CIA triad;
  - network delay maths.
- **Fintech, payment systems and CBDC** did not appear in these papers, but the 2026 notice names them explicitly for the first time. Expect 1–2 questions there, probably scenario-based, for example "compare RTGS and BEFTN for a payment" or "should Bangladesh Bank issue a CBDC?".
- The paper had only about 8 ICT questions. That suggests 150 marks across roughly 8–10 questions, each with several parts.

## 3. Priority order

Bangladesh Bank is a bank, so bank-flavoured ICT gets the most weight. These topics also feed the focus-writing paragraph.

| Tier | Topics | Why |
|---|---|---|
| **A: must do** | Fintech, payment systems, CBDC, big data, data security; cybersecurity and cryptography; networking; DBMS and SQL; OOP (Java); C programs; data structures and algorithms | Named in the notice, bank-related, or certain to have a program or query to write |
| **B: do the core** | OS (mainly the maths, **Banker's algorithm first**); cloud, virtualization, data centre; client-server, web and secure programming; software engineering; **network performance maths** (delays, RTT, throughput) | Named in the notice; Bangladesh Bank has asked Banker's algorithm and delay maths before |
| **C: quick marks only** | Digital logic (conversions, truth tables, K-map, flip-flops); the rest of data communication (formulas only); emerging technologies (short definitions) | Answers are fast if you know the method; low theory load |

## 4. Day-by-day plan

Hours follow your usual schedule: 3 hours Sunday to Thursday, 7 hours Friday and Saturday. Every day also has the **daily English and math block** in section 6. On 3-hour days, that block takes about 45 min.

**Alternating plan (changed on 30 Dec).** A day on a topic you already know is followed by a day on a less-known topic, so confidence stays up and no stretch gets boring. On 7-hour days you do one of each. Known: data structures, C, OOP, DBMS, OS, algorithms. Less known: security, networking, fintech, cloud, web, software engineering, digital logic.

| Date | Day | Hours | Known topic (confidence) | Less-known topic | Also |
|---|---|---|---|---|---|
| 29 Dec | Tue | ~1 | — | Read this plan and the focus-writing kit | Practice paragraph |
| 30 Dec | Wed | 3 | — | **Fintech and payment systems** (done) | Daily block |
| 31 Dec | Thu | 3 | **Data structures**: heap, hashing (linear probing), tree to array, stack/queue, BST | — | Daily block |
| 1 Jan | Fri | 7 | **C programs** (30 listed): arrays, LCM/GCD, max, common elements, strings | **Cybersecurity and cryptography** (SEC list) | Focus-writing piece (timed) |
| 2 Jan | Sat | 7 | **OOP Java**: overloading/overriding/hiding, abstract vs interface, exceptions, bank account class | **Networking** and **delay/RTT maths** (DC formulas) | Focus-writing piece, statistics revision |
| 3 Jan | Sun | 3 | **DBMS theory**: keys, normalization, schema decomposition, ACID, indexing | — | Daily block |
| 4 Jan | Mon | 3 | — | **Fintech rest**: blockchain, CBDC, big data (skim list), open banking | Daily block |
| 5 Jan | Tue | 3 | **DBMS SQL**: queries, joins, GROUP BY, trigger, procedure | — | Daily block |
| 6 Jan | Wed | 3 | — | **Cloud, virtualization, data centre** (CLOUD list) | Daily block |
| 7 Jan | Thu | 3 | **OS**: Banker's algorithm, scheduling, paging maths, deadlock | — | Daily block |
| 8 Jan | Fri | 7 | **Algorithms**: sorting, graphs, greedy, DP, complexity | **Client-server, web, secure programming** (WEB list); skim PRAC | Focus-writing piece |
| 9 Jan | Sat | 7 | Quick review of all known topics | **Mock 1** (3 h, timed) | Mark the mock honestly |
| 10 Jan | Sun | 3 | — | **Software engineering** and **emerging technologies** | Daily block |
| 11 Jan | Mon | 3 | Fix Mock 1 weak spots | — | Daily block |
| 12 Jan | Tue | 3 | — | **Digital logic** (truth table, K-map, conversions) and remaining data comm formulas | Daily block |
| 13 Jan | Wed | 3 | **Mock 2** (full, timed) and fixing weak spots | | — |
| 14 Jan | Thu | 3 | Revision only: must-know lists, formula sheet, focus-writing phrases. Sleep early. | | — |
| 15 Jan | Fri | — | **Exam** | | — |

If you fall behind, drop the C-tier topics first and keep the mocks.

## 5. Must-know list for each topic

Do these questions and nothing else on the first pass. For each one, be able to write a definition, a diagram or table, and one example.

### 5.1 Fintech, payment systems, CBDC, big data, data security (FIN) — Tier A

Notes, one per part of the list below:

- [01 Fintech and payment systems](../content/17-Fintech/notes/01-payment-systems.md): fintech basics (Q1, Q2, Q16) and payments.
- [02 Open banking, AI, blockchain and CBDC](../content/17-Fintech/notes/02-open-banking-ai-blockchain-cbdc.md): Q13, Q15, blockchain and CBDC.
- [03 Big data and data security](../content/17-Fintech/notes/03-big-data-data-security.md): big data and data security.

- **Fintech basics:**
  - Q1: what fintech is, its components and its uses in banking.
  - Q2: digital banking vs traditional banking vs fintech.
  - Q13: open banking and APIs.
  - Q15: eKYC, and AI in credit scoring, fraud detection and chatbots.
  - Q16: MFS and how it works.
- **Payments:**
  - Q17: payment vs clearing vs settlement.
  - Q19: gross vs net settlement.
  - Q20: payment gateway.
  - Q21–Q23: BACH, BACPS, BEFTN, RTGS and NPSB, with the comparison table. **This one is very likely.**
  - Q24: Bangla QR.
  - Q26: SWIFT.
  - Q25: NFC.
- **Blockchain:**
  - Q3: how blockchain works.
  - Q5: blockchain vs a centralised database.
  - Q6: public vs private vs consortium blockchains.
  - Q8: PoW vs PoS.
  - Q9: smart contracts.
- **CBDC:**
  - Q10: cryptocurrency vs fiat vs CBDC.
  - Q29: what a CBDC is and why it matters.
  - Q30: retail vs wholesale.
  - Q31: token-based vs account-based.
  - Q37: threats to a CBDC and how to prevent them.
- **Big data:**
  - Q38: the 5 Vs.
  - Q40: structured vs semi-structured vs unstructured data.
  - Q41: the four types of analytics.
  - Q43: Hadoop's components.
  - Q46: MapReduce word-count example.
  - Q48: batch vs stream processing.
  - Q49: data warehouse vs data lake.
  - Q50: ETL vs ELT.
- **Data security:**
  - Q51: data at rest, in transit and in use.
  - Q52: masking vs tokenization.
  - Q54: full, incremental and differential backup.
  - Q55–Q56: DRP, BCP, RTO and RPO.
  - Q58: the stages of incident response.
  - Q60: VAPT.

### 5.2 Cybersecurity and cryptography (SEC) — Tier A

Notes, with ★★★/★★/★ priority on every section and a reading order: [cyber security reading guide](../content/10-Cyber-Security/README.md).

- **Basics:**
  - Q1: the CIA triad.
  - Q2: threat vs vulnerability vs risk.
  - Q5: AAA.
  - Q3: least privilege.
  - Q4: non-repudiation.
- **Attacks (definition, example and prevention for each):**
  - Q6–Q7: malware types and a ransomware case.
  - Q8–Q9: DoS vs DDoS.
  - Q10: phishing and brute force.
  - Q11: MITM and spoofing.
  - Q12: zero-day.
  - Q13: SQL injection.
  - Q14: XSS.
  - Q15: CSRF.
- **Cryptography:**
  - Q22: symmetric vs asymmetric.
  - Q23: digital signature.
  - Q24–Q25: certificates, CAs and PKI.
  - Q27: Diffie-Hellman.
  - Q38: block vs stream ciphers.
  - Q42: DES vs 3DES vs AES.
  - Q43: RSA with a small numeric example.
  - Q45: hash functions.
  - Q54: hashing vs encryption.
- **Quick-mark cipher calculations:**
  - Q30: Vigenère.
  - Q31: Caesar.
  - Q34: rail fence.
  - Q32: Playfair. Learn this one only if time allows.
- **Defence:**
  - Q47: MFA.
  - Q55: firewall types.
  - Q57–Q58: IDS vs IPS.
  - Q60: DAC, MAC and RBAC.
  - Q61 and Q68: HTTPS and the TLS handshake.
  - Q65: VPN.
- **Banking cases:**
  - Q62: SIM swap fraud.
  - Q63: session timeout, device binding and account lockout.
  - Q69: why ATM, core banking and office networks are kept separate.
  - Q70: data exfiltration.

### 5.3 Networking (repo `BB-AD-ICT-2026/01-Computer-Networks/`) — Tier A

Notes in simple language, with ★★★/★★/★ priority, delay maths and bank-style practice: [networking reading guide](../content/08-Computer-Networks/README.md).

- OSI vs TCP/IP models, with the job of each layer and the devices that work at it.
- TCP vs UDP; the three-way handshake; common port numbers.
- IPv4 classes and private ranges; **subnetting and CIDR maths** (see `subnetting-explained.md`); IPv4 vs IPv6.
- How DNS resolves a name; DHCP's DORA steps; ARP; NAT.
- Hub vs switch vs router; VLAN; routing protocols (RIP, OSPF, BGP) in one line each.
- **Past-paper items:**
  - which protocol works at which layer for email (SMTP, POP3, IMAP over TCP) and for the web;
  - which layers do flow control (data link and transport);
  - which layer does end-to-end encryption;
  - **delay maths**: propagation = distance / speed, transmission = bits / bandwidth, plus router delay, then RTT;
  - **draw a bank network with a DMZ**: Internet, perimeter firewall, DMZ (web, mail, DNS), internal firewall, then the app and DB servers.

### 5.4 Data communication (DC) — Tier C: formulas and short definitions only
- Q1–Q3 and Q6: multiplexing (FDM, TDM, WDM). Q7: FDM bandwidth with guard bands.
- Q21–Q25: **Nyquist (`2B log2 L`) and Shannon (`B log2(1+SNR)`)**, and converting dB to a ratio.
- Q27–Q30: noise, attenuation and distortion. Q31: dB gain and loss maths.
- Q33–Q35: throughput and RTT.
- Q36–Q39: multiple access vs multiplexing; FDMA, TDMA and CDMA.
- Q53: the sampling theorem. Q57–Q58: PCM. Q65: ASK, FSK and PSK. Q68: line coding (NRZ, Manchester).

### 5.5 DBMS (DBMS) — Tier A
- **Theory:**
  - Q1 and Q89: super, candidate, primary and foreign keys.
  - Q27: unique key vs primary key.
  - Q2 and Q26: referential integrity and ON DELETE CASCADE / SET NULL.
  - Q13: ACID.
  - Q7 and Q75: transaction states.
  - Q28 and Q18: 3NF, and why BCNF is stricter.
  - Q5 and Q51: weak entity.
  - Q11 and Q49: views.
  - Q22: clustered vs non-clustered index.
  - Q30: database deadlock.
  - Q77: OLTP vs OLAP.
  - Q82: lost update, dirty read, non-repeatable read.
  - Q79: conflict serializability.
- **SQL to write:**
  - Q3: WHERE vs HAVING.
  - Q4: DELETE vs DROP vs TRUNCATE.
  - Q14: UNION vs UNION ALL.
  - Q19: CREATE TABLE.
  - Q20: stored procedure.
  - Q21 and Q36: audit trigger.
  - Q42: blocking a negative balance.
  - Q60: GRANT and REVOKE.
  - Joins, GROUP BY, and the second-highest salary.
- **Design:**
  - Q47 or Q74: an ER diagram and schema, such as a banking system.
  - Q53 and Q69: atomicity scenarios such as ATM and payment.

### 5.6 OOP in Java (OOP and repo `content/07-OOP/`) — Tier A
- **Concepts:**
  - Q1: OOP features.
  - Q2: POP vs OOP.
  - Q3–Q4: platform independence and the JVM.
  - Q11–Q13: constructors, and constructor vs method.
  - Q20: access modifiers.
- **The four pillars:**
  - Q24: inheritance types.
  - Q28–Q29: polymorphism, overloading vs overriding.
  - Q34: can static, private or final methods be overridden.
  - Q42–Q44: abstract class vs interface.
  - Q54 and Q56: encapsulation vs abstraction.
- **Relationships:** Q59–Q60, association vs aggregation vs composition.
- **Exceptions:**
  - Q64: error vs exception.
  - Q65: checked vs unchecked.
  - Q67: final, finally, finalize.
  - Q69: throw vs throws.
  - Q70: custom exception.
- **Threads:**
  - Q72–Q73: Thread vs Runnable.
  - Q75: race condition when booking.
  - Q79: thread life cycle.
  - Q98: synchronized.
- **Others:** Q77, String vs StringBuilder vs StringBuffer; Q96, garbage collection.
- **Programs to practise:**
  - Q17 and Q53: BankAccount with validation and encapsulation.
  - Q36: a common pay() for bKash, card and cash on delivery.
  - Q47: Loan as an abstract class.
  - Q49: interface segregation.

### 5.7 C programs (C and repo `content/01-Programming/`) — Tier A
Write each one once by hand: 1, 2, 7, 11, 13, 14, 15, 17, 18, 34, 36, 38, 41, 42, 43, 44, 45, 54, 57, 58, 59, 62, 63, 67, 72, 77, 81, 83, 87, 97.
That covers factorial, GCD/LCM, palindrome, Fibonacci, Armstrong, primes, swap, base conversion, arrays, searches, sorts, matrix multiplication, string functions without the library, structs, files, recursion and malloc.

### 5.8 Data structures and algorithms (DS) — Tier A

Quick reminder of every algorithm below, one idea each: [algorithm recall sheet](../content/03-Data-Structures/notes/06-algorithm-recall.md).

- **Data structures:**
  - Q1–Q3: linear vs non-linear structures; array vs linked list; the types of linked list.
  - Q7–Q8 and Q10: stack and queue algorithms, and stack vs queue.
  - Q12–Q13: infix and postfix conversion.
  - Q14: a queue built from two stacks.
  - Q83: checking balanced brackets.
- **Sorting:**
  - Q16, Q20 and Q21: bubble, insertion and selection traces.
  - Q23: merge sort.
  - Q26: quick sort. Note: [quick sort](../content/03-Data-Structures/notes/05-quick-sort.md).
  - Q100: merge sort vs quick sort (section 7 of the same note).
  - the second Q26: building a heap.
- **Searching and trees:**
  - Q32: binary search.
  - Q37: BST and traversals.
  - Q40 and Q88: rebuilding a tree from its traversals.
  - Q84: tree types.
- **Graphs:**
  - Q35: BFS and DFS.
  - Q41: MST (Kruskal and Prim).
  - Q42: Dijkstra.
  - Q43: why Bellman-Ford. Note: [Bellman-Ford](../content/03-Data-Structures/notes/08-bellman-ford.md), section 6.
- **Greedy and DP:**
  - Q49: job sequencing.
  - Q51: Huffman coding. Note: [Huffman coding](../content/03-Data-Structures/notes/07-huffman-coding.md).
  - Q63–Q64: 0/1 vs fractional knapsack.
- **Hashing:**
  - Q54–Q55: chaining and linear probing.
  - Q57: load factor.
- **Theory:**
  - Q71: Big-O, Big-Ω and Big-Θ.
  - Q79: P, NP, NP-hard and NP-complete.
  - Q60: B+ trees, if time allows.

### 5.9 Digital logic (DLD) — Tier C
- Q2–Q8: number conversions, BCD, Gray code and Excess-3.
- Q9, Q11 and Q12: gates and the universal gates.
- Q13 and Q16: canonical SOP and POS.
- Q17–Q18: half adder and full adder.
- Q22–Q29: four K-maps, including one with don't-cares.
- Q35–Q37: encoder, decoder and MUX.
- Q64–Q65: 2's complement and overflow.
- Q46–Q49: SR, D, JK and T flip-flops.
- Q50: race-around condition.
- Q55: latch vs flip-flop.
- Q57: synchronous vs asynchronous counters.
- Q63: combinational vs sequential circuits.

### 5.10 Operating systems (OS and repo `content/04-Operating-System-Linux/`) — Tier B
- **Theory:**
  - Q1: OS types.
  - Q2: user mode vs kernel mode.
  - Q4: multiprogramming vs multitasking vs multiprocessing vs multithreading.
  - Q5: PCB.
  - Q6: context switching.
  - Q7: preemptive vs non-preemptive scheduling.
  - Q9: kernel types.
  - Q18: the Coffman conditions.
  - Q25–Q27: critical section, race condition and semaphores.
  - Q31: mutex vs semaphore.
  - Q42: fragmentation.
  - Q59: virtual memory.
  - Q61: paging vs segmentation.
  - Q90: thrashing.
  - Q93: Belady's anomaly.
- **Maths (most marks are here):**
  - Q11–Q17: scheduling (FCFS, SJF, SRTF, RR, priority).
  - Q24: Banker's algorithm.
  - Q38 and Q40: paging addresses.
  - Q43: first, best and worst fit.
  - Q46: FIFO, LRU and optimal page replacement.
  - Q51: TLB effective access time.
  - Q69–Q74: disk scheduling.
  - Q83–Q84: cache bits and EAT.
- **Storage:**
  - Q63: HDD vs SSD.
  - Q75: cache levels.
  - Q85 and Q100: RAID levels.

### 5.11 Cloud, virtualization, data centre (CLOUD and repo `content-source/01-Data-Centre-Virtualization/`) — Tier B

Notes, with ★★★/★★/★ priority, a formula sheet and bank-style practice: [cloud and data centre reading guide](../content/15-Cloud-DataCenter/README.md).

- **Cloud:**
  - Q1: what cloud computing is.
  - Q5–Q6: IaaS vs PaaS vs SaaS.
  - Q7: public, private, hybrid and community cloud.
  - Q8: serverless.
  - Q16: elasticity vs scalability.
  - Q19: SLA.
  - Q12: a bank's cloud outage.
- **Disaster recovery:**
  - Q22–Q25: what DR is; RTO and RPO; backup vs DR; DR strategies.
  - Q28: MTBF and MTTR.
- **Virtualization:**
  - Q29: virtualization types.
  - Q31: hypervisor Type 1 vs Type 2.
  - Q32: full virtualization vs paravirtualization.
  - Q35: server consolidation case.
- **Data centre:**
  - Q37: components.
  - Q38: tiers I–IV.
  - Q39: DAS, NAS and SAN.
  - Q44: N, N+1 and 2N redundancy.
  - Q46 and Q49: PUE and DCiE maths.

### 5.12 Client-server, web, secure programming (WEB and PRAC) — Tier B
- **Architecture:**
  - Q1–Q2: client-server, and 1-, 2-, 3- and N-tier.
  - Q3: client-server vs P2P.
  - Q6: stateful vs stateless.
  - Q9: forward vs reverse proxy.
  - Q10: load balancing.
  - Q23: MVC.
- **Web:**
  - Q17: HTTP methods; know the status codes too.
  - Q18: REST vs SOAP.
  - Q19: JSON vs XML.
  - Q21–Q22: cookies, sessions and local storage.
  - Q16: AJAX.
- **Secure programming:**
  - Q26–Q27: what secure programming is, and secure design principles.
  - Q28: validation, sanitization and output encoding.
  - Q29: SAST vs DAST.
  - Q30: OWASP Top 10.
  - Q32: salting and JWT.
  - Q33: session-based vs token-based authentication.
  - Q36: prepared statements.
  - Q38: OAuth 2.0.
  - Q40: cookie flags.
- **Practical (PRAC):** an HTML form, JavaScript form validation, and a PHP insert into MySQL.

### 5.13 Software engineering — Tier B (no written set in the folder; use [the SE notes](../content/13-Software-Engineering/notes/01-software-engineering.md))
- **SDLC models:**
  - SDLC phases.
  - Waterfall vs incremental vs spiral vs V-model vs agile (Scrum).
  - When to choose each model.
- **Requirements:** functional vs non-functional.
- **Testing:**
  - Verification vs validation.
  - Black-box vs white-box testing.
  - Unit, integration, system and acceptance testing.
  - Regression testing.
- **Design:**
  - UML: use case, class, sequence and activity diagrams.
  - Coupling and cohesion.
  - SOLID.
  - Design patterns: Singleton, Factory, Observer.
- **Maths:** cyclomatic complexity, and basic COCOMO.

### 5.14 Emerging technologies — Tier C (also used in focus writing)
Learn a 3-line definition and one banking use for each:
- AI and ML
- Generative AI and LLMs
- IoT
- Blockchain
- 5G
- Edge computing
- RPA
- Quantum computing (threat to RSA)
- AR/VR
- Digital twin

## 6. Daily English and math block

| Part | Time | What to do |
|---|---|---|
| Focus writing | 20 min | Mon/Wed/Fri: write a full piece in 15 min, then check it against the kit. Other days: learn 10 phrases and outline one topic. |
| Translation | 10 min | Translate one short Bangla news paragraph (a banking or economy story) into English. |
| Statistics | 15 min | Class 7–10 textbook level first: frequency table from raw data, mean (short-cut method), median, mode, histogram, pie chart, frequency polygon, ogive. Then range, variance, SD and CV; quartiles; basic probability; correlation and regression basics. Notes: [statistics course](../content/21-Statistics/README.md); start with [chapter 2](../content/21-Statistics/notes/02-organising-and-presenting-data.md) and [chapter 3](../content/21-Statistics/notes/03-central-tendency.md) for the school level. |
| General math | 20 min | Percentage, profit and loss, simple and compound interest, ratio, average, time and work (pipes and cisterns), speed and distance, ages, simple algebra, series, **basic integration and differentiation** (the 2025 paper had a definite integral), and simple probability. Do 5 problems a day. |

Focus-writing technique, word choice and topic facts are in [the focus-writing kit](../content/22-English/focus-writing-kit.md).

## 7. How to write a 10-mark ICT answer

1. **Definition** in 1–2 lines, in your own words.
2. **A diagram or table.** Examiners give marks for these quickly. Use a table for every "differentiate" question, with at least 5 rows.
3. **Explanation** in numbered points, not long paragraphs.
4. **One example**, a banking one if possible (ATM, RTGS, core banking, MFS).
5. **One closing line**: an advantage, a use, or "therefore...".

For maths, write the formula first, then put in the values, then give the answer with units. Formula and method earn marks even if the final number is wrong.

For code, add a comment line above the key logic, and show sample input and output.

## 8. Exam day
- Answer your strongest questions first. Number them exactly as the paper does.
- Keep time per question roughly in line with its marks.
- Leave the focus writing and translation for a fixed slot near the end, about 25 minutes together. Do not skip them; they are 20 easy marks.
