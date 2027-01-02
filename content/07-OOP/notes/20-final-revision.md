# 20. Final Revision

Do this after finishing the other notes. If you get stuck on a point, go back to that note.

## Can you say these without looking?

- [ ] Procedural vs OOP; class vs object; state, behaviour, identity (01)
- [ ] Static vs dynamic typing; why Java isn't pure OOP; first OOP language (01)
- [ ] Constructor rules; when the default constructor is added; `this()`/`super()` rule (02)
- [ ] Static block / instance block / constructor order for parent and child (02)
- [ ] Destructor rules; destruction order (02)
- [ ] The 4 pillars and how each is achieved; encapsulation vs abstraction (03)
- [ ] Java access table (4 × 4); C++ `class` vs `struct`; C++ inheritance modes (04)
- [ ] 5 types of inheritance; which Java supports; diamond problem and fixes (05)
- [ ] Association vs aggregation vs composition; UML symbols (05)
- [ ] Overloading rules; Java's overload phases; overloading vs overriding table (06, 07)
- [ ] Overriding rules: return, access, exceptions; what can't be overridden (07)
- [ ] `Parent p = new Child()`: instance method, static method, field (07)
- [ ] vtable/vptr; pure virtual; virtual destructor; object slicing (08)
- [ ] Abstract class vs interface (8 points); Java 8/9 interface additions (09)
- [ ] static, final, this, super: every use; final vs finally vs finalize (10)
- [ ] Copy constructor; shallow vs deep copy; rule of three; friend; operator overloading rules (11)
- [ ] Exception hierarchy; checked vs unchecked; finally edge cases; throw vs throws (12)
- [ ] Generics benefits; type erasure; wildcards and PECS; templates (13)
- [ ] JDK/JRE/JVM; JVM memory areas; GC eligibility and generations (14)
- [ ] String immutability and pool; String/StringBuilder/StringBuffer; Integer cache; equals/hashCode; pass-by-value (15)
- [ ] Collection hierarchy; ArrayList/LinkedList; HashMap/Hashtable/TreeMap; HashMap internals (16)
- [ ] Thread creation; start vs run; 6 states; synchronized; sleep vs wait (17)
- [ ] SOLID with a violation and fix for each; cohesion and coupling (18)
- [ ] 23 GoF patterns by group; Singleton code; MVC (19)

## Common traps

- **Compilation** is not an OOP pillar. **Reusability** → inheritance.
- **Overloading** = compile time; **overriding** = run time.
- Return type alone **cannot** overload a method.
- A constructor with `void` is just a method. Constructors are **not inherited**.
- Writing any constructor removes the compiler's default constructor.
- `private` members are in the child object but not accessible by name.
- Java classes: **no multiple inheritance**; interfaces: yes.
- C++ `class` default is private; `struct` default is public.
- Top-level Java class: only `public` or default.
- `Parent p = new Child()`: instance method → **Child**; static method and field → **Parent**.
- Child-only method through a parent reference → **compile error**; bad downcast → **ClassCastException**.
- Overridden method called from a Java parent constructor sees child fields as **0/null**. In C++ the **base** version runs.
- Overriding can't **narrow access** or throw **broader checked** exceptions.
- `final`, `static`, `private` methods and constructors are not overridden.
- C++ dynamic binding needs `virtual` **and** a pointer/reference. Constructors can't be virtual; destructors should be.
- Abstract classes **have constructors**; interfaces don't. Interface fields are `public static final`.
- `abstract final` is illegal.
- Static methods can't use `this`. Local variables have **no default value**.
- A `final` reference can't be re-pointed, but the object can change.
- Copy constructor parameter must be a **reference**. `X b = a;` = copy constructor; `b = a;` = assignment.
- `::`, `.`, `?:`, `sizeof` can't be overloaded; `=`, `[]`, `()`, `->` must be members.
- Subclass `catch` **before** superclass. `return` in `finally` overrides. `finally` skipped only by `System.exit()`.
- `10 / 0` → ArithmeticException; `10.0 / 0` → Infinity.
- `List<int>` is illegal; `List<Integer>` is not a `List<Number>`.
- String is immutable: `s.concat("x")` without assignment changes nothing.
- `==` compares references; `equals()` compares contents. `Integer` cache −128 to 127.
- Override `equals()` → override `hashCode()`.
- Java is **always pass-by-value**.
- `Map` is not a `Collection`. HashMap: one null key; Hashtable: no nulls; TreeMap: no null key.
- Calling `run()` doesn't start a thread; `start()` twice → IllegalThreadStateException.
- `sleep()` keeps the lock; `wait()` releases it (and needs `synchronized`).
- GoF = 23 patterns: 5 creational, 7 structural, 11 behavioural.
- Editing an if-else chain for every new type breaks **Open/Closed**. `new MySQLRepository()` inside a service breaks **Dependency Inversion**.

## Practice

- [ ] All 5 MCQ sets in the [interactive quiz](../interactive/mcq-quiz.html), aiming for 30+/35 each
- [ ] [written-01](../written/written-01.md): every question at least once, 6 minutes each

---

[← Design Patterns](19-design-patterns.md) · [Index](../README.md)
