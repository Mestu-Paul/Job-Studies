# Software Engineering — MCQ Set 01: SDLC, process models, Agile/Scrum, Git, requirements & UML

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which SDLC phase identifies and documents what the users need from the system?
- a) Design
- b) Requirements analysis
- c) Testing
- d) Maintenance

**2.** The waterfall model is best described as:
- a) iterative and risk-driven
- b) incremental
- c) linear sequential
- d) evolutionary prototyping

**3.** The spiral model, proposed by Barry Boehm, places its main emphasis on:
- a) risk analysis
- b) pair programming
- c) code reuse only
- d) freezing requirements at the start

**4.** In Scrum, who owns and prioritises the product backlog?
- a) Product Owner
- b) Scrum Master
- c) Development team
- d) Project sponsor

**5.** In Scrum, a time-boxed iteration of one month or less in which a usable increment is produced is called a:
- a) epic
- b) release
- c) milestone
- d) sprint

**6.** Which Git command creates a local copy of an existing remote repository?
- a) git init
- b) git clone
- c) git pull
- d) git fork

**7.** Which UML diagram shows actors and the system functions they interact with?
- a) Class diagram
- b) Sequence diagram
- c) Use case diagram
- d) Deployment diagram

**8.** RAD stands for:
- a) Rapid Application Design
- b) Reusable Application Development
- c) Requirement Analysis and Design
- d) Rapid Application Development

**9.** Which UML diagram shows the messages exchanged between objects arranged in time order along lifelines?
- a) Class diagram
- b) State machine diagram
- c) Component diagram
- d) Sequence diagram

**10.** According to the Agile Manifesto, which of the following is valued MORE?
- a) Comprehensive documentation
- b) Customer collaboration
- c) Contract negotiation
- d) Following a plan

**11.** In Scrum, who coaches the team on Scrum practices and removes impediments that block its progress?
- a) Product Owner
- b) Stakeholder
- c) Scrum Master
- d) Business analyst

**12.** The key practice that Kanban uses to improve flow is:
- a) fixed-length sprints
- b) limiting work in progress (WIP)
- c) a mandatory daily stand-up of 15 minutes
- d) mandatory story-point estimation

**13.** The major drawback of the waterfall model is that:
- a) it is difficult to accommodate changes once a phase is complete
- b) it requires too many iterations
- c) it needs the customer on site every day
- d) it produces no documentation

**14.** In the V-model, which test level is paired with the requirements analysis phase?
- a) Unit testing
- b) Integration testing
- c) System testing
- d) Acceptance testing

**15.** The prototyping model is most suitable when:
- a) the requirements are fixed and fully documented
- b) the project is a small change to an existing system
- c) the customer's requirements are unclear or incomplete
- d) there is no customer involvement

**16.** Which model delivers the system as a series of releases, each adding functionality to the previous one, so that users get a working core early?
- a) Waterfall
- b) Incremental
- c) Big-bang
- d) V-model

**17.** Which of the following is a functional requirement for an internet banking system?
- a) The system shall respond to any request within 2 seconds
- b) The system shall allow a customer to transfer funds between their own accounts
- c) The system shall be available 99.9% of the time
- d) All stored passwords shall be hashed

**18.** "The system must support 5,000 concurrent users" is an example of a:
- a) non-functional (performance/scalability) requirement
- b) functional requirement
- c) domain requirement
- d) user story acceptance test

**19.** At the end of a sprint, the sum of all product backlog items completed during that sprint and all previous sprints, in usable condition, is called the:
- a) product backlog
- b) sprint goal
- c) increment
- d) burndown chart

**20.** The set of product backlog items selected for the current sprint, together with the plan for delivering them, is called the:
- a) release plan
- b) product backlog
- c) product vision
- d) sprint backlog

**21.** The command `git pull` is equivalent to:
- a) git fetch followed by git merge
- b) git push followed by git commit
- c) git clone followed by git init
- d) git add followed by git commit

**22.** How does Continuous Deployment differ from Continuous Delivery?
- a) Continuous Deployment does not run automated tests
- b) Continuous Delivery skips the build stage
- c) In Continuous Deployment, every change that passes the automated pipeline is released to production automatically, without a manual approval step
- d) They are two names for exactly the same practice

**23.** In a UML class diagram, a line ending in a filled (solid) diamond represents:
- a) aggregation
- b) composition
- c) generalisation
- d) dependency

**24.** A bank wants to model how an ATM card moves between the states Active, Blocked, Expired and Cancelled in response to events. Which UML diagram is most appropriate?
- a) Deployment diagram
- b) Use case diagram
- c) Class diagram
- d) State machine diagram

**25.** A developer has made three commits on her local branch and now wants to upload them to the shared remote repository. Which command should she use?
- a) git push
- b) git fetch
- c) git clone
- d) git init

**26.** Which command creates a new branch named `feature-login` and switches to it in one step?
- a) git branch feature-login --go
- b) git checkout -b feature-login
- c) git merge feature-login
- d) git commit -b feature-login

**27.** A bank plans a large, expensive core-banking replacement using unfamiliar technology, where technical and schedule risks are high and must be evaluated at every cycle. Which process model fits best?
- a) Waterfall
- b) Prototype (throw-away)
- c) Spiral
- d) Code-and-fix

**28.** A small team must build a regulatory report generator whose format is fixed by the central bank, fully documented and not expected to change. Which model is simplest and adequate?
- a) Waterfall
- b) Spiral
- c) Prototype
- d) Scrum with weekly sprints

**29.** An analyst needs to model the workflow of a loan approval process, including decision points and steps that run in parallel, using swimlanes for each department. Which UML diagram should she use?
- a) Class diagram
- b) Sequence diagram
- c) Activity diagram
- d) Object diagram

**30.** Which UML diagram shows the physical nodes (application server, database server, ATM terminals) and the software artifacts deployed on them?
- a) Use case diagram
- b) Activity diagram
- c) Sequence diagram
- d) Deployment diagram

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Requirements analysis captures user needs and produces the SRS |
| 2 | c | Waterfall = linear sequential; each phase finishes before the next begins |
| 3 | a | Spiral is risk-driven; every loop has a risk-analysis quadrant |
| 4 | a | The Product Owner owns and orders the product backlog |
| 5 | d | A sprint is a time-box of one month or less |
| 6 | b | `git clone` copies a remote repo; `git init` creates an empty one; "fork" is a hosting-site feature, not a Git command |
| 7 | c | Use case diagram = actors + use cases (functional view of the user) |
| 8 | d | Rapid Application Development |
| 9 | d | Sequence diagrams show time-ordered messages along lifelines |
| 10 | b | Manifesto: customer collaboration over contract negotiation (the other three are the less-valued sides) |
| 11 | c | The Scrum Master is a servant-leader who removes impediments |
| 12 | b | Kanban limits WIP on a visual board; sprints and story points belong to Scrum |
| 13 | a | Waterfall is inflexible: going back to an earlier phase is costly |
| 14 | d | V-model: requirements ↔ acceptance, system design ↔ system test, architecture ↔ integration, module design ↔ unit |
| 15 | c | A prototype helps users clarify requirements they cannot state up front |
| 16 | b | Incremental model delivers working parts in successive increments |
| 17 | b | Fund transfer is a function; response time, availability and password hashing are non-functional (performance, availability, security) |
| 18 | a | Number of concurrent users is a performance/scalability quality, i.e. non-functional |
| 19 | c | The increment is the cumulative, usable result at sprint end |
| 20 | d | Sprint backlog = selected items + delivery plan for this sprint |
| 21 | a | pull = fetch (download) + merge into the current branch |
| 22 | c | Continuous Delivery keeps every change releasable but needs a manual go-ahead; Continuous Deployment releases automatically |
| 23 | b | Filled diamond = composition (part cannot exist without the whole); hollow diamond = aggregation |
| 24 | d | A state machine diagram models one object's states and event-driven transitions |
| 25 | a | `git push` sends local commits to the remote; commits stay local until pushed |
| 26 | b | `git checkout -b <name>` (or `git switch -c <name>`) creates and switches |
| 27 | c | High risk + large budget + new technology → risk-driven spiral |
| 28 | a | Fixed, well-understood requirements suit the simple linear waterfall |
| 29 | c | Activity diagrams model workflows with decisions, forks/joins (parallel) and swimlanes |
| 30 | d | Deployment diagrams show hardware nodes and the artifacts deployed on them |

</details>
