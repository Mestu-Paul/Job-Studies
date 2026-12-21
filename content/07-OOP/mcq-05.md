# Object-Oriented Programming — MCQ Set 05: SOLID, design principles and design patterns

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key.

**1.** "A class should have only one reason to change" is the statement of the:
- a) Open/Closed Principle
- b) Single Responsibility Principle
- c) Liskov Substitution Principle
- d) Interface Segregation Principle

**2.** A `processPayment()` method contains a `switch` on payment type (card, mobile wallet, cheque). Every new payment method means editing this `switch`. Which principle is violated?
- a) Open/Closed
- b) Interface Segregation
- c) Single Responsibility
- d) Liskov Substitution

**3.** `ReadOnlyAccount extends Account`, but its `withdraw()` throws `UnsupportedOperationException`, so code written for `Account` breaks when given a `ReadOnlyAccount`. Which principle is violated?
- a) Dependency Inversion
- b) Open/Closed
- c) Liskov Substitution
- d) Single Responsibility

**4.** An interface `BankEmployee` declares `approveLoan()`, `cashDeposit()` and `auditBranch()`. The `Teller` class must implement `approveLoan()` and `auditBranch()` with empty bodies. Which principle is violated?
- a) Single Responsibility
- b) Liskov Substitution
- c) Open/Closed
- d) Interface Segregation

**5.** `ReportService` creates `new OracleConnection()` inside its own code, so moving to PostgreSQL means editing `ReportService`. Which principle is violated?
- a) Interface Segregation
- b) Dependency Inversion
- c) Liskov Substitution
- d) Open/Closed

**6.** Which change best fixes the problem in the previous question?
- a) Make `ReportService` extend `OracleConnection`
- b) Make `OracleConnection` a Singleton
- c) Make `ReportService` depend on a `DbConnection` interface received through its constructor
- d) Copy the Oracle code into `ReportService`

**7.** The Open/Closed Principle says software entities should be:
- a) Open for modification, closed for extension
- b) Open for extension, closed for modification
- c) Open to all packages, closed to subclasses
- d) Public by default and private when finished

**8.** The Liskov Substitution Principle is named after:
- a) Barbara Liskov
- b) Robert C. Martin
- c) Bertrand Meyer
- d) Erich Gamma

**9.** A good modular design aims for:
- a) Low cohesion, high coupling
- b) High cohesion, high coupling
- c) Low cohesion, low coupling
- d) High cohesion, low coupling

**10.** Which type of coupling is considered the **best** (loosest)?
- a) Content coupling
- b) Common coupling
- c) Control coupling
- d) Data coupling

**11.** Which type of cohesion is considered the **worst**?
- a) Coincidental
- b) Functional
- c) Sequential
- d) Communicational

**12.** The design principle DRY stands for:
- a) Do Repeat Yourself
- b) Don't Repeat Yourself
- c) Don't Return Yet
- d) Design, Review, Yield

**13.** `customer.getAccount().getBranch().getManager().getName()` is a typical violation of:
- a) YAGNI
- b) KISS
- c) The Law of Demeter
- d) The Single Responsibility Principle

**14.** In Spring, the framework creates objects and supplies their dependencies, instead of the classes creating them. This idea is called:
- a) Inversion of Control
- b) Open/Closed
- c) Encapsulation
- d) Late binding

**15.** How many design patterns are described in the Gang of Four (GoF) book?
- a) 12
- b) 18
- c) 26
- d) 23

**16.** Which of these is a **creational** pattern?
- a) Adapter
- b) Observer
- c) Builder
- d) Decorator

**17.** Which of these is a **structural** pattern?
- a) Facade
- b) Singleton
- c) Strategy
- d) Command

**18.** Which of these is a **behavioural** pattern?
- a) Proxy
- b) Template Method
- c) Composite
- d) Prototype

**19.** What stops other classes from creating a Singleton object with `new`?
- a) A `final` class
- b) A static method
- c) An abstract method
- d) A private constructor

**20.** In double-checked-locking Singleton code, why is the instance field declared `volatile`?
- a) So that another thread never sees a partly constructed object through the field
- b) So that the object is garbage collected sooner
- c) To make the constructor private
- d) So that the class cannot be subclassed

**21.** Which Singleton implementation is safe against both reflection and serialization attacks?
- a) Lazy initialization without synchronization
- b) An `enum` with a single constant
- c) Eager initialization in a static field
- d) A synchronized `getInstance()` method

**22.** `new BufferedReader(new FileReader("ledger.txt"))` adds buffering by wrapping one reader in another. Which pattern is this?
- a) Adapter
- b) Composite
- c) Decorator
- d) Factory

**23.** A payment gateway SDK exposes `makeCharge(long paisa)`, but the application calls `pay(double taka)`. A class is written that implements `pay()` and calls `makeCharge()` inside. Which pattern is this?
- a) Adapter
- b) Bridge
- c) Proxy
- d) Facade

**24.** `TransferFacade.transfer()` hides calls to the fraud checker, ledger posting, limit checker and SMS sender behind one method. Which pattern is this?
- a) Mediator
- b) Facade
- c) Composite
- d) Decorator

**25.** When the policy rate changes, every registered module (loan pricing, deposit pricing, dashboard) is notified automatically. Which pattern fits?
- a) Strategy
- b) Command
- c) Iterator
- d) Observer

**26.** The user chooses at run time whether interest is calculated by flat rate, reducing balance or compound method; each method is a separate class behind one interface. Which pattern fits?
- a) Strategy
- b) Singleton
- c) Template Method
- d) Visitor

**27.** An app must create matching sets of UI widgets (button, text box, dialog) for either a light theme or a dark theme, without the code naming concrete classes. Which pattern fits best?
- a) Builder
- b) Prototype
- c) Abstract Factory
- d) Adapter

**28.** An object stands in front of the real `AccountService`, checks the user's role, and only then forwards each call. Which pattern is this?
- a) Decorator
- b) Facade
- c) Flyweight
- d) Proxy

**29.** A loan request goes to an officer; if the amount is above the officer's limit it passes to the manager, then to the director, until someone can approve it. Which pattern is this?
- a) Mediator
- b) Chain of Responsibility
- c) Observer
- d) State

**30.** Each teller action is stored as an object with `execute()` and `undo()` methods, so actions can be logged and reversed. Which pattern is this?
- a) Command
- b) Memento
- c) Strategy
- d) Iterator

**31.** A new loan product is made by copying an already configured product object and changing two fields. Which pattern is this?
- a) Builder
- b) Singleton
- c) Factory Method
- d) Prototype

**32.** Java's String pool and the `Integer` cache share objects to save memory. Which pattern does this reflect?
- a) Proxy
- b) Flyweight
- c) Composite
- d) Bridge

**33.** A menu contains menu items and sub-menus, and the code treats a single item and a whole sub-menu the same way. Which pattern is this?
- a) Composite
- b) Decorator
- c) Iterator
- d) Chain of Responsibility

**34.** In MVC, which component receives user input and updates the model?
- a) Model
- b) View
- c) Router
- d) Controller

**35.** A card object switches its own behaviour between Active, Blocked and Expired as its internal status changes. Which pattern is this?
- a) Strategy
- b) Observer
- c) State
- d) Memento

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | SRP: one job, one reason to change |
| 2 | a | Adding a type should mean adding a class, not editing tested code |
| 3 | c | A subclass must work wherever its parent is expected |
| 4 | d | Clients shouldn't be forced to implement methods they don't use |
| 5 | b | High-level `ReportService` depends directly on a low-level concrete class |
| 6 | c | Depend on an abstraction and inject it (dependency injection) |
| 7 | b | Bertrand Meyer's wording |
| 8 | a | Barbara Liskov, 1987. SOLID was collected by Robert C. Martin |
| 9 | d | Related things together (cohesion), few dependencies between modules (coupling) |
| 10 | d | Data coupling passes only the needed data; content coupling is the worst |
| 11 | a | Coincidental: parts grouped for no reason. Functional is the best |
| 12 | b | Each piece of knowledge in one place |
| 13 | c | Talk only to immediate friends; avoid long call chains |
| 14 | a | IoC: the framework controls creation and calls your code |
| 15 | d | 5 creational + 7 structural + 11 behavioural |
| 16 | c | Creational: Singleton, Factory Method, Abstract Factory, Builder, Prototype |
| 17 | a | Structural: Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| 18 | b | Proxy and Composite are structural; Prototype is creational |
| 19 | d | Private constructor + static instance + static `getInstance()` |
| 20 | a | Without volatile, instruction reordering can publish the reference before the constructor finishes |
| 21 | b | The JVM guarantees one instance per enum constant, even through reflection and deserialization |
| 22 | c | Same interface (Reader), extra behaviour by wrapping |
| 23 | a | Converts one interface into the one the client expects |
| 24 | b | One simple entry point to a complex subsystem |
| 25 | d | One-to-many notification (publish–subscribe) |
| 26 | a | Interchangeable algorithms chosen at run time |
| 27 | c | A family of related products from one factory |
| 28 | d | Controls access to the real object (protection proxy) |
| 29 | b | Passed along a chain of handlers until one handles it |
| 30 | a | A request as an object, which enables undo, queueing and logging |
| 31 | d | Create by cloning an existing object |
| 32 | b | Sharing many fine-grained objects |
| 33 | a | Part–whole trees treated uniformly |
| 34 | d | Controller handles input; Model holds data and logic; View displays |
| 35 | c | State: the object changes its own behaviour with its state. Strategy is chosen by the client |

</details>
