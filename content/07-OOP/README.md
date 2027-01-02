# Object-Oriented Programming (Java / C++)

Each note is short and covers one topic. Finish one, tick it, then move to the next. These notes are shorter than the OS notes, but every term on the syllabus is there; ask for more detail on anything that is too brief.

**Finishing a note means 4 steps:** read → "Self-check" → MCQ → written.

C basics (data types, operators, pointers, storage classes, output tracing) and Python basics are still in the old [Programming & OOP notes](../../BB-AD-ICT-2026/07-Programming-OOP/notes.md), sections 1–6, 9 and 13.

## Progress (20 notes)

### Day 1: basics

- [ ] [01. OOP Basics: Paradigm, Class, Object](notes/01-oop-basics.md) — 7 MCQs, written Q1
- [ ] [02. Constructor and Destructor](notes/02-constructor-destructor.md) — 8 MCQs, written Q2
- [ ] [03. Four Pillars, Encapsulation, Abstraction](notes/03-pillars-encapsulation-abstraction.md) — 7 MCQs, written Q1, Q3
- [ ] [04. Access Modifiers](notes/04-access-modifiers.md) — 6 MCQs, written Q4
- [ ] [05. Inheritance and Class Relationships](notes/05-inheritance.md) — 7 MCQs, written Q5

### Day 2: polymorphism

- [ ] [06. Polymorphism 1: Overloading and Static Binding](notes/06-overloading-static-binding.md) — 8 MCQs, written Q6
- [ ] [07. Polymorphism 2: Overriding and Dynamic Binding](notes/07-overriding-dynamic-binding.md) — 11 MCQs, written Q6
- [ ] [08. Virtual Functions in C++](notes/08-virtual-functions-cpp.md) — 8 MCQs, written Q8
- [ ] [09. Abstract Class vs Interface](notes/09-abstract-class-interface.md) — 8 MCQs, written Q7

### Day 3: keywords, copying, exceptions, generics

- [ ] [10. static, final, this, super](notes/10-static-final-this-super.md) — 9 MCQs, written Q9
- [ ] [11. Copy Constructor, Shallow and Deep Copy, Friend, Operator Overloading](notes/11-copy-friend-operator-overloading.md) — 9 MCQs, written Q10
- [ ] [12. Exception Handling](notes/12-exception-handling.md) — 10 MCQs, written Q11
- [ ] [13. Generics and Templates](notes/13-generics-templates.md) — 7 MCQs, written Q12

### Day 4: Java platform

- [ ] [14. JDK, JRE, JVM and Garbage Collection](notes/14-jvm-garbage-collection.md) — 9 MCQs, written Q13
- [ ] [15. String, Wrapper Classes, Object Class, Pass-by-Value](notes/15-string-wrapper-object.md) — 10 MCQs, written Q14
- [ ] [16. Java Collections](notes/16-java-collections.md) — 9 MCQs, written Q15
- [ ] [17. Java Threads](notes/17-java-threads.md) — 7 MCQs, written Q16

### Day 5: design

- [ ] [18. SOLID and Design Principles](notes/18-solid-design-principles.md) — 14 MCQs, written Q17
- [ ] [19. Design Patterns](notes/19-design-patterns.md) — 21 MCQs, written Q18, Q19
- [ ] [20. Final Revision](notes/20-final-revision.md)

## Practice file

- [Interactive quiz](interactive/mcq-quiz.html): all 5 sets below on one page, scored with −0.25 negative marking. Open it in a browser. It is generated from the `mcq-*.md` files by `python tools/build_quiz.py content/07-OOP`.
- [mcq-01](mcq-01.md): basics, constructors, pillars, access modifiers, inheritance (35 questions)
- [mcq-02](mcq-02.md): overloading, overriding, virtual functions, abstract class and interface (35 questions)
- [mcq-03](mcq-03.md): static/final/this/super, copy and operators, exceptions, generics (35 questions)
- [mcq-04](mcq-04.md): JVM and GC, String and Object, collections, threads (35 questions)
- [mcq-05](mcq-05.md): SOLID, design principles, design patterns (35 questions)
- [written-01](written/written-01.md): 19 written questions with model answers
- [written-02](written/written-02.md): 15 code, output and design questions (find the output, find the errors, bank classes, UML, SOLID refactor)

## What the exam asks

- The four pillars ("compilation" is **not** one); which concept gives code **reusability** (inheritance); class vs object; static vs dynamic typing (a dynamic language checks types at **run time**).
- Access modifiers: which superclass member a subclass **cannot** access (**private**); Java's four levels; C++ `class` vs `struct` defaults.
- Inheritance types; Java has **no multiple inheritance of classes** (interfaces instead); diamond problem and virtual inheritance.
- Overloading is **compile-time** polymorphism, overriding is **run-time**; overloading vs overriding vs hiding; "find the output" with a parent reference to a child object.
- C++: constructors/destructors and their order, copy constructor, virtual and pure virtual functions, virtual destructor, friend, operator overloading rules (which operators can't be overloaded).
- Java: abstract class vs interface, `static`/`final`/`this`/`super`, exceptions (checked vs unchecked, `finally`, `throw` vs `throws`), JDK/JRE/JVM, garbage collection, String immutability and `==` vs `equals()`, collections, threads.
- SOLID with scenarios (an if-else chain edited for every new type breaks Open/Closed); recent papers also had "design principle" questions. Design patterns: Singleton, Factory, Observer, Strategy, Adapter, Decorator, MVC.
- Written: explain the pillars with an example, abstract class vs interface, overloading vs overriding with code, exception handling with a custom exception, Singleton code, SOLID, MVC.
