# Software Engineering — MCQ Set 02: Testing, metrics, design quality, maintenance & process maturity

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which testing level focuses on the interfaces and interaction between modules after they are combined?
- a) Unit testing
- b) Integration testing
- c) System testing
- d) Acceptance testing

**2.** Testing carried out by the customer to decide whether to accept the delivered system is called:
- a) unit testing
- b) integration testing
- c) regression testing
- d) acceptance testing

**3.** Testing a system using only its specifications, without any knowledge of its internal code, is called:
- a) black-box testing
- b) white-box testing
- c) glass-box testing
- d) path testing

**4.** Beta testing is performed:
- a) by developers at the developer's site
- b) by the test team while reading the source code
- c) by real users in their own environment before general release
- d) automatically by the compiler

**5.** Fixing a bug that users reported after the software was delivered is which type of maintenance?
- a) Adaptive
- b) Corrective
- c) Perfective
- d) Preventive

**6.** What is the highest maturity level in CMMI?
- a) Defined
- b) Managed
- c) Quantitatively Managed
- d) Optimizing

**7.** McCabe's cyclomatic complexity of a flow graph is calculated as:
- a) V(G) = E + N − 2P
- b) V(G) = E − N + 2P
- c) V(G) = N − E + 2P
- d) V(G) = E − N + P

**8.** Basic COCOMO classifies software projects into which three modes?
- a) Organic, semi-detached, embedded
- b) Small, medium, large
- c) Simple, average, complex
- d) Initial, managed, optimizing

**9.** UX stands for:
- a) User Exchange
- b) Universal Experience
- c) User Execution
- d) User Experience

**10.** "Are we building the right product?" is the question answered by:
- a) verification
- b) debugging
- c) validation
- d) inspection

**11.** A quick, shallow test run on every new build to check that its most critical functions work before deeper testing begins is called:
- a) smoke testing
- b) regression testing
- c) stress testing
- d) beta testing

**12.** After a bug fix in the fund-transfer module, the team re-runs earlier test cases to make sure existing features still work. This is:
- a) smoke testing
- b) alpha testing
- c) regression testing
- d) unit testing

**13.** A well-designed software module should have:
- a) high coupling and high cohesion
- b) low coupling and high cohesion
- c) high coupling and low cohesion
- d) low coupling and low cohesion

**14.** Which type of coupling is considered the BEST (most desirable)?
- a) Content coupling
- b) Common coupling
- c) Data coupling
- d) Control coupling

**15.** Which type of cohesion is considered the WORST (least desirable)?
- a) Coincidental cohesion
- b) Functional cohesion
- c) Sequential cohesion
- d) Communicational cohesion

**16.** Users request a new "download e-statement" feature and faster report generation in an existing banking app. Implementing these is which type of maintenance?
- a) Corrective
- b) Adaptive
- c) Preventive
- d) Perfective

**17.** During a code review, the team finds a latent fault that has not yet caused any failure and fixes it so that it never does. Under the IEEE classification this is:
- a) corrective maintenance
- b) preventive maintenance
- c) adaptive maintenance
- d) perfective maintenance

**18.** Analysing an old COBOL system that has no documentation in order to recover its design and specifications is called:
- a) forward engineering
- b) re-engineering
- c) reverse engineering
- d) refactoring

**19.** Software re-engineering is best described as:
- a) reverse engineering followed by restructuring and forward engineering
- b) writing a brand-new system with no reference to the old one
- c) only translating the source code into a new language
- d) only fixing bugs in the existing system

**20.** Which of the following is a white-box testing technique?
- a) Equivalence partitioning
- b) Boundary value analysis
- c) Basis path testing
- d) Decision table testing

**21.** Which is an advantage of a microservices architecture over a monolithic one?
- a) All components are deployed together as a single unit
- b) There is no network latency between components
- c) A single shared database makes transactions simpler
- d) Each service can be deployed and scaled independently

**22.** Function Point Analysis measures the size of software based on:
- a) the number of lines of code
- b) the functionality delivered to the user (inputs, outputs, inquiries, internal files, external interfaces)
- c) the number of developers on the team
- d) the execution time of the program

**23.** The ease with which software can be moved from one operating system or hardware platform to another is the quality attribute called:
- a) reliability
- b) usability
- c) portability
- d) efficiency

**24.** A project risk has a probability of 0.3 and, if it occurs, will cause a loss of Tk 200,000. What is its risk exposure?
- a) Tk 60,000
- b) Tk 200,000
- c) Tk 600,000
- d) Tk 140,000

**25.** A program's control flow graph has 9 edges and 7 nodes, and forms a single connected component. What is its cyclomatic complexity?
- a) 2
- b) 4
- c) 3
- d) 5

**26.** What is the cyclomatic complexity of this pseudo-code? (All conditions are simple, with no `AND`/`OR`.)
```
read(amount)
if (amount <= 0)
    reject()
else
    while (pending > 0)
        if (pending > limit)
            split()
        pending = pending - limit
if (vip)
    notify()
```
- a) 4
- b) 6
- c) 3
- d) 5

**27.** An input field accepts an integer age from 18 to 60 (inclusive). Which set of test values does boundary value analysis select?
- a) 17, 18, 60, 61
- b) 18, 39, 60
- c) 0, 50, 100
- d) 20, 30, 40, 50

**28.** For the same age field (integers 18 to 60 inclusive), how many equivalence classes are there, counting both valid and invalid classes for numeric input?
- a) 1
- b) 2
- c) 3
- d) 4

**29.** A 50 KLOC system had 5 KLOC added and 2.5 KLOC modified during the year. Its development effort was 600 person-months. Using Boehm's model, what is the annual maintenance effort?
- a) 0.15 person-months
- b) 60 person-months
- c) 7.5 person-months
- d) 90 person-months

**30.** A bank's core application must be modified to run on a newer database version and operating system because the old versions have reached end of support. No features change. This is:
- a) adaptive maintenance
- b) corrective maintenance
- c) perfective maintenance
- d) preventive maintenance

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Integration testing checks interfaces between combined modules |
| 2 | d | Acceptance testing (UAT) is done by the customer to accept the system |
| 3 | a | Black-box tests behaviour against the specification only |
| 4 | c | Beta = real users at their own site; alpha = at the developer's site |
| 5 | b | Corrective maintenance fixes faults found after delivery |
| 6 | d | CMMI: 1 Initial, 2 Managed, 3 Defined, 4 Quantitatively Managed, 5 Optimizing |
| 7 | b | V(G) = E − N + 2P (P = connected components) |
| 8 | a | Organic, semi-detached, embedded (Boehm, 1981) |
| 9 | d | UX = User Experience; UI = User Interface |
| 10 | c | Validation = right product (user needs); verification = product built right (spec) |
| 11 | a | Smoke (build verification) test checks critical functions on a new build |
| 12 | c | Regression testing ensures changes did not break existing features |
| 13 | b | Good design = low coupling between modules, high cohesion within a module |
| 14 | c | Coupling best → worst: data, stamp, control, external, common, content |
| 15 | a | Cohesion best → worst: functional ... coincidental (unrelated parts grouped together) |
| 16 | d | New features and performance improvements on user request = perfective |
| 17 | b | IEEE preventive: fix latent faults before they become failures. Trap: corrective is for faults that have already been reported/failed |
| 18 | c | Reverse engineering recovers design/specs from existing code |
| 19 | a | Re-engineering = reverse engineer + restructure + forward engineer |
| 20 | c | Basis path testing uses the code's control flow; the others are black-box |
| 21 | d | Independent deployment and scaling; options a–c describe monoliths |
| 22 | b | FP counts EI, EO, EQ, ILF, EIF — independent of programming language |
| 23 | c | Portability = ease of transfer to another environment |
| 24 | a | RE = probability × loss = 0.3 × 200,000 = 60,000 |
| 25 | b | V(G) = E − N + 2P = 9 − 7 + 2(1) = 4 |
| 26 | d | Predicates: if amount, while, if pending, if vip = 4 → V(G) = 4 + 1 = 5 |
| 27 | a | BVA tests at and just outside each boundary: 17, 18 and 60, 61 |
| 28 | c | < 18 (invalid), 18–60 (valid), > 60 (invalid) = 3 classes |
| 29 | d | ACT = (5 + 2.5) ÷ 50 = 0.15; maintenance effort = ACT × development effort = 0.15 × 600 = 90 PM |
| 30 | a | Change of environment (OS/DBMS) with no new features = adaptive |

</details>
