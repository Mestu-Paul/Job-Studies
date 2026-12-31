# Software Engineering — Notes

## What recent exams ask

- SDLC phases and which phase does what (requirements analysis identifies user needs).
- Process models: waterfall (linear sequential; main drawback = inflexibility), V-model, incremental, spiral (risk-driven), prototype, RAD — usually "which model suits this situation".
- Agile Manifesto values/principles; Scrum roles, events and artifacts (sprint, product/sprint backlog, product owner, scrum master, daily stand-up, increment); Kanban.
- DevOps and CI/CD; Git commands (clone, commit, push, pull, branch, merge).
- Functional vs non-functional requirements (security, performance = non-functional).
- UML diagrams: use case, class, sequence, activity, state, deployment — "which diagram shows ...".
- Testing: levels (unit, integration = interfaces between modules, system, acceptance = customer accepts), black-box vs white-box, equivalence partitioning, boundary value analysis, regression, smoke, alpha/beta, verification vs validation.
- Calculations: cyclomatic complexity V(G) = E − N + 2P, risk exposure, Boehm's ACT, COCOMO, function points.
- Design quality: coupling and cohesion (aim for high cohesion, low coupling).
- Maintenance types (corrective, adaptive = environment change, perfective, preventive); forward vs reverse engineering vs re-engineering.
- CMMI levels, software quality attributes, risk management, microservices vs monolith, full forms (UX, UI, SRS, RAD ...).

---

## 1. SDLC phases

| # | Phase | Output | Remember |
|---|---|---|---|
| 1 | Feasibility study | feasibility report | technical, economic, operational, legal, schedule feasibility |
| 2 | **Requirements analysis** | **SRS** (Software Requirements Specification) | identifies and documents **user needs** ("what") |
| 3 | Design | SDD (architecture, HLD, LLD) | "how" |
| 4 | Implementation / coding | source code | unit testing usually done here |
| 5 | Testing | test reports | integration, system, acceptance |
| 6 | Deployment | installed system | |
| 7 | Maintenance | updated releases | **costliest phase** over the life of the software (often quoted 60–70%+) |

---

## 2. Process models

| Model | Key idea | Use when | Drawback |
|---|---|---|---|
| **Waterfall** (classic life cycle, Royce) | **linear sequential**; each phase completes before the next | requirements fixed and well understood, small/stable project | **inflexible** — hard to go back for changes; working software only at the end; late testing |
| **V-model** | waterfall + a test level paired with each development phase (verification & validation) | safety-critical, clear requirements | still rigid |
| **Incremental** | system delivered in increments; each adds functionality | early partial delivery needed; core requirements known | needs good up-front architecture |
| **Iterative** | repeat cycles refining the whole system | requirements evolve | |
| **Spiral** (Boehm, 1986) | **risk-driven**; 4 quadrants per loop: objectives → **risk analysis** → engineering → evaluation/planning | large, high-risk, expensive projects | complex, needs risk expertise, costly |
| **Prototype** | build a quick throw-away/evolutionary model to clarify requirements | **requirements unclear**; user unsure of what they want | customer may mistake prototype for product |
| **RAD** (Rapid Application Development) | component reuse, time-boxed (60–90 days), parallel teams | modular system, tight deadline | needs skilled teams; not for high technical risk |
| **Agile** | iterative + incremental, customer collaboration, frequent delivery | changing requirements | less documentation, needs active customer |

### V-model pairing
| Development side | ↔ | Testing side |
|---|---|---|
| Requirements analysis | ↔ | **Acceptance testing** |
| System design / specification | ↔ | System testing |
| Architectural (high-level) design | ↔ | Integration testing |
| Module (detailed) design | ↔ | **Unit testing** |
| Coding (bottom of the V) | | |

---

## 3. Agile, Scrum, Kanban

### Agile Manifesto (2001) — 4 values (left side valued more)
| Valued more | over |
|---|---|
| Individuals and interactions | processes and tools |
| **Working software** | comprehensive documentation |
| **Customer collaboration** | contract negotiation |
| **Responding to change** | following a plan |

Key principles (12 total): highest priority is customer satisfaction through early and continuous delivery · welcome changing requirements, even late · deliver working software frequently (weeks rather than months) · business people and developers work together daily · face-to-face conversation is most effective · **working software is the primary measure of progress** · sustainable pace · simplicity (maximising work not done) · self-organising teams · regular reflection and adjustment.

### Scrum
| Type | Item | Fact |
|---|---|---|
| Role | **Product Owner** | owns and **prioritises the product backlog**; maximises value |
| Role | **Scrum Master** | servant-leader; coaches Scrum, **removes impediments** |
| Role | Developers (dev team) | self-organising, cross-functional; build the increment |
| Event | **Sprint** | time-box of **≤ 1 month** (typically 2–4 weeks) |
| Event | Sprint planning | ≤ 8 h for a 1-month sprint; selects work → sprint backlog |
| Event | **Daily Scrum (stand-up)** | **15 minutes**, same time/place; plan next 24 h |
| Event | Sprint review | ≤ 4 h; demo increment to stakeholders |
| Event | Sprint retrospective | ≤ 3 h; improve the process |
| Artifact | **Product backlog** | ordered list of everything the product needs |
| Artifact | **Sprint backlog** | items selected for this sprint + plan to deliver them |
| Artifact | **Increment** | sum of all completed, usable items at sprint end (meets Definition of Done) |
| Other | User story | "As a <role>, I want <goal> so that <benefit>" |
| Other | Velocity | story points completed per sprint |
| Other | Burndown chart | remaining work vs time |

### Kanban vs Scrum
| | Kanban | Scrum |
|---|---|---|
| Cadence | continuous flow | fixed-length sprints |
| Key practice | visual board + **limit WIP (work in progress)** | time-boxed sprints |
| Roles | none mandatory | PO, SM, developers |
| Changes | any time | normally between sprints |
| Metric | lead time / cycle time | velocity |

Other agile methods: **XP** (Extreme Programming: pair programming, TDD, continuous integration, small releases), FDD, DSDM, Crystal, Lean.

---

## 4. DevOps & CI/CD

| Term | Meaning |
|---|---|
| DevOps | culture/practice joining **Dev**elopment and **Op**eration**s**; automation, fast feedback |
| **CI** — Continuous Integration | developers merge to the shared branch often; each merge triggers automated build + tests |
| **Continuous Delivery** | every change is kept releasable; production release needs a **manual approval** |
| **Continuous Deployment** | every change that passes the pipeline goes to production **automatically** |
| Pipeline | build → test → package → deploy |
| Tools | Jenkins, GitHub Actions, GitLab CI (CI/CD); Docker (containers); Kubernetes (orchestration); Ansible/Terraform (IaC) |
| IaC | Infrastructure as Code |

---

## 5. Git

| Command | Does |
|---|---|
| `git init` | create a new local repository |
| `git clone <url>` | copy a remote repository to the local machine |
| `git status` | show changed/staged files |
| `git add <file>` | stage changes |
| `git commit -m "msg"` | save staged changes to **local** history |
| `git push` | send local commits to the **remote** |
| `git fetch` | download remote changes, do not merge |
| `git pull` | **fetch + merge** |
| `git branch <name>` | create branch |
| `git checkout -b <name>` / `git switch -c <name>` | create **and** switch to branch |
| `git merge <branch>` | merge branch into the current branch |
| `git rebase` | replay commits on top of another base |
| `git log` | commit history |
| `git diff` | show unstaged differences |
| `git stash` | shelve uncommitted changes |
| `git revert <commit>` | new commit that undoes a commit (safe for shared history) |
| `git reset` | move branch pointer / unstage |

Git = **distributed** VCS (Linus Torvalds, 2005). SVN, CVS = centralised. GitHub/GitLab = hosting services, not Git itself. Merge conflict = same lines changed on both branches.

---

## 6. Requirements

| Functional (FR) | Non-functional (NFR) |
|---|---|
| **what** the system does | **how well** it does it (quality/constraints) |
| "System shall transfer funds between accounts" | performance ("respond within 2 s"), **security** (encryption, authentication), reliability, availability ("99.9% uptime"), scalability ("5,000 concurrent users"), usability, maintainability, portability |
| verified by functional tests | verified by performance/security/load tests |

- Elicitation techniques: interviews, questionnaires, observation, workshops (JAD), brainstorming, prototyping, use cases.
- SRS qualities (IEEE 830): correct, unambiguous, complete, consistent, ranked, verifiable, modifiable, traceable.
- Domain requirements come from the application domain (e.g. banking regulations).

---

## 7. UML (2.x has 14 diagrams: 7 structural, 7 behavioural)

| Diagram | Type | Shows | Exam cue |
|---|---|---|---|
| **Use case** | behavioural | actors and the functions (use cases) they use | "user's view", "actors", "requirements capture" |
| **Class** | structural | classes, attributes, methods, relationships | "static structure" |
| Object | structural | snapshot of instances | |
| Component | structural | software components and interfaces | |
| **Deployment** | structural | **physical nodes** (servers, devices) and artifacts deployed on them | "hardware topology" |
| Package | structural | grouping of model elements | |
| **Sequence** | behavioural (interaction) | messages between objects **in time order** | "lifelines", "time" |
| Communication (collaboration) | interaction | messages + object links | |
| **Activity** | behavioural | **workflow**, decisions, parallel flows (like a flowchart) | "business process", "swimlanes" |
| **State machine** | behavioural | states of one object and transitions on events | "life cycle of an object" |
| Timing | interaction | state changes over time | |

### Class diagram relationships
| Relationship | Notation | Meaning |
|---|---|---|
| Association | plain line | uses/knows |
| Aggregation | **hollow diamond** | "has-a", parts can exist independently (Bank–Customer) |
| Composition | **filled diamond** | strong "owns", part dies with whole (House–Room) |
| Generalisation (inheritance) | solid line, **hollow triangle** | "is-a" |
| Realisation | dashed line, hollow triangle | class implements interface |
| Dependency | dashed arrow | temporary use |

Visibility: `+` public, `-` private, `#` protected, `~` package.
Use case relationships: `<<include>>` (always called), `<<extend>>` (optional/conditional).

---

## 8. Testing

### Levels
| Level | Tests | Done by |
|---|---|---|
| **Unit** | individual module/function | developers (white-box mostly) |
| **Integration** | **interfaces between modules** (top-down with **stubs**, bottom-up with **drivers**, big-bang, sandwich) | developers/testers |
| **System** | complete integrated system vs SRS (functional + non-functional) | independent test team |
| **Acceptance** | whether the **customer accepts** the system (UAT) | customer/users |

### Black-box vs white-box
| Black-box (functional/behavioural) | White-box (structural/glass-box) |
|---|---|
| no knowledge of code; based on specs | based on internal code/logic |
| **Equivalence partitioning**, **boundary value analysis**, decision table, cause-effect graph, state transition | statement coverage, branch/decision coverage, condition coverage, **basis path testing**, loop testing, data-flow testing |
| testers/users | developers |

Grey-box = partial knowledge.

### Technique rules
- **Equivalence partitioning:** divide inputs into classes that behave the same; one test per class. Range 18–60 → 3 classes: < 18 (invalid), 18–60 (valid), > 60 (invalid).
- **Boundary value analysis:** test at and just beyond the edges: 17, 18, 60, 61 (often also 19, 59). Errors cluster at boundaries.

### Types
| Type | Purpose |
|---|---|
| **Regression** | re-run tests after a change to make sure old features still work |
| **Smoke** (build verification) | quick, shallow check that a new build's critical functions work before deeper testing |
| Sanity | narrow check that a specific fix/feature works |
| **Alpha** | by users/internal testers **at the developer's site**, controlled environment |
| **Beta** | by real users **at their own site**, before general release |
| Load | behaviour under expected load |
| Stress | beyond limits until failure |
| Performance | response time, throughput |
| Security / penetration | vulnerabilities |
| Usability | ease of use |
| Mutation | inject small faults to check test-suite quality |
| Static testing | reviews, walkthroughs, inspections (no execution) |

### Verification vs validation (Boehm)
| Verification | Validation |
|---|---|
| "**Are we building the product right?**" | "**Are we building the right product?**" |
| conforms to specification | meets user's actual needs |
| static: reviews, inspections, walkthroughs | dynamic: executing tests, acceptance |

Error (human mistake) → fault/defect/bug (in code) → failure (observed wrong behaviour).

---

## 9. Cyclomatic complexity (McCabe)

| Formula | Terms |
|---|---|
| **V(G) = E − N + 2P** | E = edges, N = nodes, P = connected components (1 for a single program) |
| V(G) = P + 1 | P = number of **predicate (decision) nodes** (`if`, `while`, `for`, each `case`) — simple conditions only |
| V(G) = number of regions | regions of the planar flow graph, including the outer region |

- V(G) = number of **independent paths** = minimum number of test cases for basis path testing.
- A compound condition `if (a && b)` counts as 2 predicates.
- Guide: 1–10 simple · 11–20 moderate · 21–50 complex · > 50 untestable.

---

## 10. Design quality: coupling & cohesion

**Goal: high cohesion, low coupling.**

| Coupling (best → worst) | Meaning |
|---|---|
| **Data** (best) | pass only needed simple data |
| Stamp | pass a whole data structure, use part of it |
| Control | pass a flag that controls the other module's logic |
| External | share externally imposed format/device |
| Common | share global data |
| **Content** (worst) | one module modifies/jumps into another's internals |

| Cohesion (best → worst) | Meaning |
|---|---|
| **Functional** (best) | everything does one well-defined task |
| Sequential | output of one part is input to next |
| Communicational | parts work on the same data |
| Procedural | parts follow a sequence of control |
| Temporal | parts run at the same time (e.g. initialisation) |
| Logical | parts do logically similar things chosen by a flag |
| **Coincidental** (worst) | parts unrelated |

Mnemonics — coupling: **D**ata **S**tamp **C**ontrol **E**xternal **C**ommon **C**ontent; cohesion: **F**unctional **S**equential **C**ommunicational **P**rocedural **T**emporal **L**ogical **C**oincidental.

---

## 11. Maintenance & re-engineering

| Type | Trigger | Example |
|---|---|---|
| **Corrective** | fix faults found after delivery | bug in interest calculation reported by users |
| **Adaptive** | **environment changes** (OS, DBMS, hardware, platform, external rules) | port to a new OS/DB version |
| **Perfective** | new/changed user requirements; improve performance or features | add e-statement download |
| **Preventive** | prevent future problems (IEEE: fix latent faults before they cause failures); improve maintainability | fix a fault found in code review before it ever fails |

Perfective is usually the largest share of maintenance effort.

### Boehm's maintenance effort
- **ACT (Annual Change Traffic)** = (KLOC added + KLOC modified in a year) ÷ total KLOC.
- **Annual maintenance effort (AME) = ACT × SDE** (SDE = development effort, person-months).
- Example: 50 KLOC system, 5 KLOC added + 2.5 KLOC modified → ACT = 0.15; SDE 600 PM → AME = 90 PM/year.

| Term | Direction |
|---|---|
| **Forward engineering** | requirements → design → code (normal development) |
| **Reverse engineering** | code → design/specification (recover lost design/documentation) |
| Restructuring / refactoring | improve internal structure, same behaviour |
| **Re-engineering** | reverse engineering + restructuring + forward engineering (rebuild a legacy system) |

Lehman's laws: software must keep changing or become less useful; complexity grows unless work is done to reduce it.

---

## 12. Estimation

### Basic COCOMO (Boehm, 1981) — E = a(KLOC)^b PM, TDEV = c(E)^d months
| Mode | Project | a | b | c | d |
|---|---|---|---|---|---|
| **Organic** | small team, familiar, flexible requirements | 2.4 | 1.05 | 2.5 | 0.38 |
| **Semi-detached** | medium, mixed experience | 3.0 | 1.12 | 2.5 | 0.35 |
| **Embedded** | tight hardware/real-time constraints | 3.6 | 1.20 | 2.5 | 0.32 |

Staff = E ÷ TDEV. Intermediate COCOMO adds 15 cost drivers (EAF); COCOMO II uses object points/FP.

### Function points (Albrecht, 1979)
- Measures size by **functionality delivered to the user**, independent of language.
- 5 components: External Inputs (EI), External Outputs (EO), External Inquiries (EQ), Internal Logical Files (ILF), External Interface Files (EIF).
- **FP = UFP × VAF**, **VAF = 0.65 + 0.01 × ΣFi** (14 general system characteristics, each 0–5) → VAF range 0.65–1.35.

Other: LOC (KLOC), Putnam (SLIM), Delphi / expert judgement, PERT expected time = (O + 4M + P) / 6.

---

## 13. Process maturity, quality, risk

### CMMI (SEI, Carnegie Mellon) maturity levels
| Level | Name | Key |
|---|---|---|
| 1 | Initial | ad hoc, chaotic |
| 2 | Managed | project-level planning and tracking (CMM: "Repeatable") |
| 3 | Defined | organisation-wide standard process |
| 4 | Quantitatively Managed | measured with statistics (CMM: "Managed") |
| 5 | **Optimizing** | continuous process improvement |

### Quality attributes (ISO/IEC 25010; McCall)
| Attribute | Means |
|---|---|
| Functional suitability / correctness | does what is specified |
| Reliability | works without failure over time (MTBF) |
| Availability | MTBF ÷ (MTBF + MTTR) |
| Performance efficiency | response time, resource use |
| Usability | easy to learn and use |
| Security | confidentiality, integrity, authentication |
| Maintainability | easy to change/fix |
| **Portability** | easy to move to another environment (OS/hardware) |
| Compatibility / interoperability | works with other systems |
| Scalability | handles growth |

SQA = Software Quality Assurance (process-focused, prevents defects); QC = Quality Control (product-focused, finds defects).

### Risk management
- **Risk exposure (RE) = Probability × Loss (impact).** e.g. 0.3 × Tk 200,000 = Tk 60,000.
- Steps: identify → analyse (probability, impact) → plan (avoid, mitigate, transfer, accept) → monitor.
- **RMMM** = Risk Mitigation, Monitoring and Management (Pressman).
- Reactive (fix after it happens) vs proactive (plan before).
- Types: project risks (schedule, staff), technical risks, business risks.

---

## 14. Architecture & full forms

| Monolith | Microservices |
|---|---|
| one deployable unit, one codebase | many small services, each **independently deployable and scalable** |
| usually one shared database | database per service |
| in-process calls (fast) | network calls (REST/gRPC/messaging) → latency |
| simple to start, harder to scale parts | fault isolation, tech diversity, complex ops (needs API gateway, service discovery, monitoring) |

| Abbreviation | Full form |
|---|---|
| SDLC | Software Development Life Cycle |
| SRS | Software Requirements Specification |
| UML | Unified Modeling Language |
| **UX** | **User Experience** (overall feel and journey) |
| **UI** | **User Interface** (screens, buttons, layout) |
| RAD | Rapid Application Development |
| CASE | Computer-Aided Software Engineering |
| CMMI | Capability Maturity Model Integration |
| COCOMO | Constructive Cost Model |
| CI/CD | Continuous Integration / Continuous Delivery (or Deployment) |
| UAT | User Acceptance Testing |
| TDD / BDD | Test-Driven / Behaviour-Driven Development |
| MVP | Minimum Viable Product |
| KLOC | Thousand Lines of Code |
| MTBF / MTTR | Mean Time Between Failures / Mean Time To Repair |

---

## Common traps

- Requirements analysis (not design) identifies user needs.
- Spiral = risk; prototype = unclear requirements; waterfall = fixed requirements.
- Integration testing targets **interfaces**; acceptance testing is about the **customer accepting**.
- Verification = built right (spec); validation = right product (user needs).
- Equivalence partitioning and BVA are **black-box**; basis path is **white-box**.
- Adaptive maintenance = environment change, not new features (that is perfective).
- Data coupling best, content coupling worst; functional cohesion best, coincidental worst.
- `git pull` = fetch + merge; `git commit` is local until `git push`.
- Filled diamond = composition; hollow diamond = aggregation.
- Security and performance are non-functional.
