# Object-Oriented Programming — Written Practice 01

19 questions, **10 marks** each. Answer in English, the way you will write in the exam.

**How to practise**
1. Write on paper. 10 minutes the first time, later **6 minutes**.
2. Then open the answer and mark yourself using the **marking points**.
3. If you score below 7, try again after 3 days.

Code in your answer only needs to be correct and readable; short class and method names are fine on paper. If something is unclear, open that topic's note from the [README](../README.md).

| Q | Topic | Score 1 | Score 2 |
|---|---|---|---|
| 1 | OOP and the four pillars | | |
| 2 | Constructors | | |
| 3 | Encapsulation vs abstraction | | |
| 4 | Access modifiers | | |
| 5 | Inheritance, diamond problem | | |
| 6 | Overloading vs overriding | | |
| 7 | Abstract class vs interface | | |
| 8 | Virtual functions (C++) | | |
| 9 | static, final, this, super | | |
| 10 | Copy constructor, shallow vs deep copy | | |
| 11 | Exception handling | | |
| 12 | Generics and templates | | |
| 13 | JDK, JRE, JVM, garbage collection | | |
| 14 | String, StringBuilder, StringBuffer | | |
| 15 | Collections, HashMap | | |
| 16 | Java threads | | |
| 17 | SOLID | | |
| 18 | Design patterns, Singleton | | |
| 19 | MVC | | |

---

## Q1. What is object-oriented programming? Explain its four pillars with a banking example. How is it different from procedural programming?

<details><summary>Answer</summary>

**Object-oriented programming (OOP)** is a programming paradigm that organises a program as a set of **objects**. Each object combines data (fields) and the operations on that data (methods). A **class** is the blueprint; an **object** is an instance of it.

```java
abstract class Account {
    private double balance;
    public double getBalance() { return balance; }
    public void deposit(double amount) { if (amount > 0) balance += amount; }
    public abstract double interestRate();
}

class Savings extends Account {
    public double interestRate() { return 0.06; }
}

class Current extends Account {
    public double interestRate() { return 0.0; }
}

Account acc = new Savings();
acc.interestRate();
```

| Pillar | Meaning | In the example |
|---|---|---|
| **Encapsulation** | Data and methods bundled in a class; data hidden and changed only through methods | `balance` is private; `deposit()` checks the amount |
| **Abstraction** | Show what an object does, hide how | `Account` declares `interestRate()` without saying how it is computed |
| **Inheritance** | A class reuses and extends another ("is-a") | `Savings` and `Current` reuse `deposit()` from `Account` |
| **Polymorphism** | One interface, many forms | `acc.interestRate()` runs Savings' or Current's version depending on the object |

**Procedural vs OOP:**

| Procedural | Object-oriented |
|---|---|
| Program = functions | Program = objects |
| Top-down design | Bottom-up design |
| Data often global, any function can change it | Data hidden inside objects |
| Reuse by copying functions | Reuse by inheritance and composition |
| Example: C | Example: Java, C++ |

**Marking:** definition 1 · four pillars with example 6 · differences 3
</details>

## Q2. What is a constructor? Explain its types. Write a Java class that shows constructor overloading and constructor chaining. When does the compiler supply a default constructor?

<details><summary>Answer</summary>

A **constructor** is a special method that runs automatically when an object is created and initializes it. It has the **same name as the class** and **no return type** (not even `void`). It can be overloaded but is not inherited.

| Type | Description |
|---|---|
| Default | No arguments; added by the compiler only if the class has no constructor |
| No-argument | Written by the programmer, takes no arguments |
| Parameterized | Takes arguments to set fields |
| Copy | Builds an object from another of the same class (`Account(Account other)` in Java; built in for C++) |

```java
class Account {
    private String accountNo;
    private String holder;
    private double balance;

    Account() {
        this("NEW", "Unknown", 0);
    }

    Account(String accountNo, String holder) {
        this(accountNo, holder, 500);
    }

    Account(String accountNo, String holder, double balance) {
        this.accountNo = accountNo;
        this.holder = holder;
        this.balance = balance;
    }
}
```

- **Overloading:** three constructors with different parameter lists.
- **Chaining:** the first two call the third with `this(...)`, which must be the first statement. A subclass constructor chains to its parent with `super(...)`; if neither is written, `super()` is inserted automatically.

**Default constructor:** supplied only when the class defines **no** constructor. Once any constructor is written, `new Account()` works only if a no-argument constructor is written too.

**Marking:** definition and rules 2 · types 3 · code 4 · default constructor rule 1
</details>

## Q3. Differentiate encapsulation and abstraction with examples. How does Java achieve each?

<details><summary>Answer</summary>

**Encapsulation** is wrapping data and the methods that operate on it into one unit (a class) and restricting direct access to the data (**data hiding**).

**Abstraction** is showing only the essential features of an object and hiding the implementation details: the user knows **what** it does, not **how**.

| | Abstraction | Encapsulation |
|---|---|---|
| Hides | Implementation complexity | Internal data (state) |
| Level | Design | Implementation |
| Question answered | What does it do? | How is access to the data controlled? |
| Java tools | Abstract classes, interfaces | `private` fields, public getters/setters, access modifiers |
| ATM example | Customer sees only Withdraw / Deposit / Balance | Balance is a private field changed only by validated methods |

```java
interface Payment {
    void pay(double amount);
}

class Wallet {
    private double balance;
    public void withdraw(double amount) {
        if (amount <= 0 || amount > balance) throw new IllegalArgumentException();
        balance -= amount;
    }
}
```

`Payment` is abstraction: callers know only `pay()`. `Wallet` is encapsulation: `balance` can't be changed except through `withdraw()`, which enforces the rules.

They work together: abstraction decides what to expose; encapsulation enforces the hiding.

**Marking:** both definitions 2 · five differences 5 · example code 3
</details>

## Q4. Explain the access modifiers of Java and C++. Which member of a superclass cannot be accessed by its subclass?

<details><summary>Answer</summary>

**Java:**

| Modifier | Same class | Same package | Subclass in other package | Everywhere |
|---|---|---|---|---|
| public | ✔ | ✔ | ✔ | ✔ |
| protected | ✔ | ✔ | ✔ | ✘ |
| default (none) | ✔ | ✔ | ✘ | ✘ |
| private | ✔ | ✘ | ✘ | ✘ |

A top-level class can only be `public` or default. An overriding method cannot have narrower access.

**C++:**

| Specifier | Same class | Derived class | Outside |
|---|---|---|---|
| public | ✔ | ✔ | ✔ |
| protected | ✔ | ✔ | ✘ |
| private | ✔ | ✘ | ✘ |

Default access is **private** for `class` and **public** for `struct`. A `friend` can access private members.

C++ inheritance mode changes the visibility of inherited members: with `public` inheritance they keep their access; with `protected`, public becomes protected; with `private`, public and protected become private. Private base members are never accessible in the derived class.

**Answer:** **private** members of a superclass cannot be accessed directly by a subclass (they exist in the object but can be reached only through the parent's public/protected methods).

**Marking:** Java table 4 · C++ table and defaults 3 · inheritance modes 2 · answer 1
</details>

## Q5. What are the types of inheritance? Why does Java not support multiple inheritance through classes? Explain the diamond problem and how C++ and Java handle it.

<details><summary>Answer</summary>

| Type | Shape |
|---|---|
| Single | A → B |
| Multilevel | A → B → C |
| Hierarchical | A → B, A → C |
| Multiple | A, B → C |
| Hybrid | Combination, e.g. the diamond |

Java classes support single, multilevel and hierarchical inheritance. Multiple (and so hybrid) inheritance is possible only through **interfaces**.

**Diamond problem:**

```
      A
     / \
    B   C
     \ /
      D
```

If B and C both inherit A and both override `show()`, then D, inheriting from both, has **two copies** of A's members and an **ambiguous** call `d.show()`.

**Why Java avoids it:** to keep the language simple and to avoid ambiguity and duplicated state. A class extends only one class.

**C++ solution: virtual inheritance.**

```cpp
class A { public: int id; };
class B : virtual public A { };
class C : virtual public A { };
class D : public B, public C { };
```

D now contains **one shared** A, so `d.id` is not ambiguous.

**Java with interfaces:** if two interfaces give the same `default` method, the class must override it and may choose one:

```java
class D implements B, C {
    public void show() { B.super.show(); }
}
```

**Marking:** five types 3 · reason for Java 2 · diamond explanation 2 · C++ and Java solutions 3
</details>

## Q6. Differentiate method overloading and method overriding. What is dynamic method dispatch? Give the output of the code below with reasons.

```java
class Account {
    double interest(double amount) { return amount * 0.02; }
    double interest(double amount, int years) { return amount * 0.02 * years; }
}
class Savings extends Account {
    @Override
    double interest(double amount) { return amount * 0.05; }
}

Account a = new Savings();
System.out.println(a.interest(1000));
System.out.println(a.interest(1000, 2));
```

<details><summary>Answer</summary>

| | Overloading | Overriding |
|---|---|---|
| Definition | Same name, different parameter list | Subclass redefines an inherited method with the same signature |
| Where | Same class | Parent and child |
| Parameters | Must differ | Must be the same |
| Return type | Any | Same or covariant |
| Access | Any | Same or wider |
| Binding | Compile time (static) | Run time (dynamic) |
| Polymorphism | Compile-time | Run-time |
| static/final/private | Can be overloaded | Cannot be overridden |

**Dynamic method dispatch:** when an overridden method is called through a parent reference, the JVM decides at **run time** which version to run, based on the **actual object**.

**Output:**
```
50.0
40.0
```
- `a.interest(1000)`: the compiler picks the one-parameter overload; at run time the object is a `Savings`, so the overriding version runs: 1000 × 0.05 = 50.0.
- `a.interest(1000, 2)`: the two-parameter method is not overridden, so `Account`'s runs: 1000 × 0.02 × 2 = 40.0.

**Marking:** differences 5 · output with reasons 3 · dynamic dispatch 2
</details>

## Q7. Differentiate an abstract class and an interface in Java. When would you use each? What changed in Java 8 and 9?

<details><summary>Answer</summary>

| | Abstract class | Interface |
|---|---|---|
| Keyword | `abstract class`, `extends` | `interface`, `implements` |
| Methods | Abstract and concrete | Abstract; `default`/`static` (Java 8), `private` (Java 9) |
| Variables | Any kind | Only `public static final` constants |
| Constructor | Yes | No |
| Inheritance | A class extends only one | A class implements many |
| Member access | Any | Public (except private methods) |
| Instantiation | No | No |
| Relationship | is-a, with shared state and code | can-do capability, a contract |

**When to use:**
- **Abstract class** when related classes share state and code: `abstract class Account` with `balance` and `applyFee()`, and `abstract double monthlyFee()`.
- **Interface** to give a capability to unrelated classes, or when a class needs more than one type: `Transferable`, `Comparable`.

**Java 8:** `default` methods (methods with a body, so new methods can be added to an interface without breaking existing implementations) and `static` methods. **Java 9:** `private` methods, to share code between default methods.

```java
interface Transferable {
    void transfer(String to, double amount);
    default boolean withinLimit(double amount) { return amount <= 500000; }
}
```

**Marking:** differences 5 · when to use 2 · Java 8/9 changes 2 · example 1
</details>

## Q8. What is a virtual function in C++? How does it work internally? What is a pure virtual function? Why should a base-class destructor be virtual?

<details><summary>Answer</summary>

A **virtual function** is a member function declared with `virtual` in a base class, which a derived class can override. When it is called through a **base pointer or reference**, the version of the **actual object** runs (run-time polymorphism). Without `virtual`, the pointer's type decides (static binding).

**How it works:** each class with virtual functions has a **vtable**, a table of pointers to its versions of the virtual functions. Each object has a hidden **vptr** pointing to its class's vtable, set by the constructor. A virtual call follows object → vptr → vtable → function.

**Pure virtual function:** `virtual void pay(double) = 0;`. It has no implementation in the base class. A class with at least one pure virtual function is **abstract**: no objects of it can be created, but pointers and references to it are allowed. A derived class must override all pure virtual functions to be concrete.

**Virtual destructor:**

```cpp
class Base {
public:
    virtual ~Base() { cout << "~Base "; }
};
class Derived : public Base {
    int* data = new int[100];
public:
    ~Derived() { delete[] data; cout << "~Derived "; }
};

Base* p = new Derived();
delete p;
```

Output: `~Derived ~Base`. If `~Base()` were not virtual, `delete p` would be undefined behaviour; typically only `~Base` runs and `data` leaks. So any class used as a polymorphic base needs a virtual destructor. (Constructors cannot be virtual.)

**Marking:** virtual function and binding 3 · vtable/vptr 2 · pure virtual and abstract class 2 · virtual destructor with code 3
</details>

## Q9. Explain `static`, `final`, `this` and `super` in Java with examples. Differentiate `final`, `finally` and `finalize`.

<details><summary>Answer</summary>

**static:** belongs to the class, one copy shared by all objects.
```java
class Account {
    static int count;
    Account() { count++; }
    static int getCount() { return count; }
}
```
A static method can't use `this`/`super` or access instance members directly; static methods are hidden, not overridden. A static block runs once when the class loads. `main` is static so the JVM can call it without an object.

**final:** variable → assigned once; method → can't be overridden; class → can't be extended (`String`). A final reference can't be re-pointed, but the object can still change.

**this:** the current object. Uses: `this.balance = balance;` (field vs parameter), `this(...)` (call another constructor), passing or returning the current object (`return this;` for chaining).

**super:** the parent part. Uses: `super(...)` (parent constructor, first statement), `super.method()` (parent's version of an overridden method), `super.field` (hidden parent field).
```java
class Savings extends Account {
    Savings() { super(); }
    double interest() { return super.interest() + 2; }
}
```

| final | finally | finalize |
|---|---|---|
| Keyword: constant, no override, no subclass | Block after try/catch that always runs | `Object` method called by GC before collection; deprecated since Java 9 |

**Marking:** static 3 · final 2 · this 2 · super 2 · comparison 1
</details>

## Q10. What is a copy constructor? Explain shallow and deep copy with a C++ example. What is the rule of three?

<details><summary>Answer</summary>

A **copy constructor** creates a new object as a copy of an existing one: `ClassName(const ClassName& other)`. The parameter must be a **reference**; passing by value would itself need a copy, causing infinite recursion. It is called when an object is initialized from another (`X b = a;`), passed by value, or returned by value. `b = a;` on an existing object calls the **assignment operator** instead.

**Shallow copy** copies the fields as they are, so pointer members point to the **same** memory. **Deep copy** allocates new memory and copies the data.

```cpp
class Statement {
public:
    int* entries;
    int size;
    Statement(int n) : entries(new int[n]), size(n) { }
    Statement(const Statement& other) : entries(new int[other.size]), size(other.size) {
        for (int i = 0; i < size; i++) entries[i] = other.entries[i];
    }
    ~Statement() { delete[] entries; }
};
```

Without the written copy constructor, the compiler's default (shallow) copy would make two objects share `entries`: a change through one appears in the other, and both destructors `delete[]` the same array (**double free**).

| Shallow | Deep |
|---|---|
| Copies pointers/references | Copies the pointed-to data |
| Shared data | Independent objects |
| Fast | Slower |
| Default (C++ copy constructor, Java `clone()`) | Written by hand |

**Rule of three:** a class that needs a custom destructor, copy constructor or copy assignment operator needs all three, because it manages a resource. C++11's **rule of five** adds the move constructor and move assignment.

**Marking:** copy constructor and when called 3 · shallow vs deep with code 5 · rule of three 2
</details>

## Q11. Explain Java exception handling: the hierarchy, checked vs unchecked exceptions, try–catch–finally, throw vs throws. Write a custom exception for a withdrawal with insufficient balance.

<details><summary>Answer</summary>

An **exception** is an event that disrupts normal flow. **Hierarchy:** `Throwable` → `Error` (JVM problems: `OutOfMemoryError`, `StackOverflowError`) and `Exception` → `RuntimeException` (unchecked) and other subclasses (checked).

| Checked | Unchecked |
|---|---|
| Checked by the compiler; must be caught or declared | Not checked at compile time |
| `IOException`, `SQLException`, `ClassNotFoundException` | `NullPointerException`, `ArithmeticException`, `ArrayIndexOutOfBoundsException` |

- `try`: code that may throw. `catch`: handles a matching type; subclass catches before superclass. `finally`: always runs (clean-up), except when the JVM stops (`System.exit`).
- `throw` raises one exception object inside a method; `throws` in the header declares exceptions the method may pass on.

```java
class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(String message) { super(message); }
}

class Account {
    private double balance;

    void withdraw(double amount) throws InsufficientBalanceException {
        if (amount > balance) {
            throw new InsufficientBalanceException("Balance " + balance + " is less than " + amount);
        }
        balance -= amount;
    }
}

try {
    account.withdraw(10000);
} catch (InsufficientBalanceException e) {
    System.out.println(e.getMessage());
} finally {
    System.out.println("Transaction ended");
}
```

**Marking:** hierarchy 2 · checked vs unchecked 2 · try/catch/finally 2 · throw vs throws 1 · custom exception code 3
</details>

## Q12. What are generics? Why are they used? Explain type erasure and bounded types. Compare Java generics with C++ templates.

<details><summary>Answer</summary>

**Generics** let a class or method take a **type parameter**, so one piece of code works with many types while keeping **compile-time type safety**: `List<String>` accepts only Strings, so mistakes are caught by the compiler and no casts are needed. They are **parametric polymorphism**.

```java
class Box<T> {
    private T value;
    void set(T value) { this.value = value; }
    T get() { return value; }
}

static <T extends Number> double total(List<T> items) {
    double sum = 0;
    for (T item : items) sum += item.doubleValue();
    return sum;
}
```

**Bounded type:** `<T extends Number>` restricts T to Number and its subclasses, so Number's methods can be used. **Wildcards:** `? extends T` for reading, `? super T` for writing (PECS).

**Type erasure:** the compiler checks generic types, then removes them; at run time `List<String>` and `List<Integer>` are the same `List` class. So primitives can't be type arguments, and `new T()` and `instanceof List<String>` are not allowed.

| Java generics | C++ templates |
|---|---|
| Type erasure, one compiled class | Separate code generated per type |
| No primitives | Primitives allowed |
| Type info erased at run time | Full type known |
| No specialization | Full and partial specialization |
| No non-type parameters | `template<int N>` allowed |
| No code bloat | Possible code bloat |

**Marking:** definition and benefits 3 · type erasure 2 · bounded types/wildcards 2 · comparison 3
</details>

## Q13. Differentiate JDK, JRE and JVM. Explain how a Java program executes and why Java is platform-independent. What is garbage collection, and when is an object eligible for it?

<details><summary>Answer</summary>

- **JVM:** runs bytecode; contains the class loader, memory areas (heap, stacks, method area, PC registers) and the execution engine (interpreter, JIT, GC).
- **JRE:** JVM + core libraries; needed to **run** Java programs.
- **JDK:** JRE + development tools (`javac`, `jar`, `javadoc`, debugger); needed to **develop**.

**Execution:** `javac` compiles `.java` into platform-neutral **bytecode** (`.class`). The JVM's class loader loads it, the bytecode verifier checks it, and the execution engine interprets it, with the **JIT** compiler turning hot code into native machine code.

**Platform independence:** the same bytecode runs on any OS that has a JVM ("Write Once, Run Anywhere"). The JVM itself is platform-dependent.

**Garbage collection** automatically frees heap memory of objects that are no longer reachable from any GC root (stack references, static fields, active threads). An object becomes eligible when:
1. its reference is set to `null`,
2. its reference is reassigned to another object,
3. it was created inside a method that has returned,
4. it belongs to an island of isolation (objects referring only to each other).

The heap is generational: new objects in the **young generation** (Eden, survivor spaces, frequent minor GC); long-lived objects promoted to the **old generation** (major GC). `System.gc()` is only a request. G1 is the default collector since Java 9.

**Marking:** JDK/JRE/JVM 3 · execution and platform independence 3 · GC and eligibility 4
</details>

## Q14. Why is `String` immutable in Java? Differentiate `String`, `StringBuilder` and `StringBuffer`. Explain `==` vs `equals()` with the string pool.

<details><summary>Answer</summary>

**Why immutable:**
1. **String pool:** identical literals share one object safely.
2. **Security:** file paths, URLs, user names can't change after validation.
3. **Thread safety:** can be shared without synchronization.
4. **Cached hash code:** fast and reliable as a `HashMap` key.

| | String | StringBuilder | StringBuffer |
|---|---|---|---|
| Mutable | No | Yes | Yes |
| Thread-safe | Yes (immutable) | No | Yes (synchronized) |
| Speed for many changes | Slow (new object each time) | Fastest | Slower than StringBuilder |
| Since | 1.0 | 1.5 | 1.0 |

```java
String a = "Dhaka";
String b = "Dhaka";
String c = new String("Dhaka");
System.out.println(a == b);
System.out.println(a == c);
System.out.println(a.equals(c));
```

Output: `true`, `false`, `true`. `==` compares **references**: `a` and `b` are the same pooled literal; `new` creates a separate heap object. `equals()` compares **contents**. Strings should always be compared with `equals()`.

**Marking:** reasons for immutability 3 · comparison table 4 · `==` vs `equals()` with example 3
</details>

## Q15. Differentiate ArrayList and LinkedList, and HashMap and Hashtable. Explain how HashMap works internally.

<details><summary>Answer</summary>

| ArrayList | LinkedList |
|---|---|
| Dynamic array | Doubly linked list |
| `get(i)` O(1) | `get(i)` O(n) |
| Insert/delete in middle O(n) (shifting) | O(1) at a known node / ends |
| Less memory per element | Extra memory for links |
| Implements List | Implements List and Deque |

| HashMap | Hashtable |
|---|---|
| Not synchronized | Synchronized (legacy) |
| One null key, many null values | No null key or value |
| Faster | Slower |
| Fail-fast iterator | Enumerator (legacy) |
| Java 1.2 | Java 1.0 |

For thread safety today, `ConcurrentHashMap` is preferred to Hashtable.

**HashMap internals:**
1. It holds an array of **buckets** (default capacity 16).
2. `put(key, value)`: computes `key.hashCode()`, spreads the bits, and maps it to a bucket index (`hash & (capacity − 1)`).
3. If the bucket is empty, the entry is stored. If not (a **collision**), it walks the entries: if one has an **equal key** (`equals()`), its value is replaced; otherwise the new entry is added to the bucket's list. Since Java 8, a bucket with more than 8 entries becomes a **red-black tree** (O(log n)).
4. When size exceeds capacity × **load factor (0.75)**, the array doubles and entries are **rehashed**.
5. `get(key)` repeats the hash → bucket → `equals()` search: O(1) on average.

That is why keys must override `equals()` and `hashCode()` consistently, and should be immutable.

**Marking:** ArrayList vs LinkedList 3 · HashMap vs Hashtable 3 · internal working 4
</details>

## Q16. How can a thread be created in Java? Differentiate `start()` and `run()`, and `sleep()` and `wait()`. Explain the thread life cycle and synchronization with a bank account example.

<details><summary>Answer</summary>

**Creating:** (1) extend `Thread` and override `run()`; (2) implement `Runnable` and pass it to `new Thread(r)` (preferred, since Java allows one parent class); (3) implement `Callable` and submit it to an `ExecutorService`, getting a `Future` result.

**start() vs run():** `start()` creates a new thread that calls `run()`; calling `run()` directly runs it in the current thread like a normal method. `start()` twice throws `IllegalThreadStateException`.

**Life cycle:** NEW → (`start()`) → RUNNABLE ⇄ BLOCKED (waiting for a lock) / WAITING (`wait()`, `join()`) / TIMED_WAITING (`sleep(ms)`) → TERMINATED (when `run()` ends).

**Synchronization:** two threads depositing into the same account at once can lose an update, because `balance += amount` is read–add–write (a **race condition**). `synchronized` lets only one thread at a time hold the object's lock:

```java
class Account {
    private double balance;
    public synchronized void deposit(double amount) { balance += amount; }
    public synchronized double getBalance() { return balance; }
}

Account shared = new Account();
Thread t1 = new Thread(() -> { for (int i = 0; i < 1000; i++) shared.deposit(1); });
Thread t2 = new Thread(() -> { for (int i = 0; i < 1000; i++) shared.deposit(1); });
t1.start(); t2.start();
t1.join(); t2.join();
System.out.println(shared.getBalance());
```

With `synchronized`, the result is always 2000.0; without it, it may be less.

| sleep() | wait() |
|---|---|
| `Thread` static method | `Object` method |
| Keeps the lock | Releases the lock |
| Can be called anywhere | Only inside synchronized |
| Wakes after time | Wakes on `notify()`/`notifyAll()` or time-out |

**Marking:** ways to create 2 · start vs run 1 · life cycle 2 · synchronization with code 3 · sleep vs wait 2
</details>

## Q17. Explain the SOLID principles. Give a violation and a fix for each.

<details><summary>Answer</summary>

SOLID, collected by Robert C. Martin, makes object-oriented code easier to change and test.

| Principle | Statement | Violation | Fix |
|---|---|---|---|
| **S**ingle Responsibility | A class should have only one reason to change | `Invoice` calculates totals, saves to DB, prints PDF and emails | Separate `Invoice`, `InvoiceRepository`, `InvoicePrinter`, `InvoiceMailer` |
| **O**pen/Closed | Open for extension, closed for modification | `if (type == "REGULAR") … else if (type == "STAFF") …` edited for every new customer type | `DiscountPolicy` interface; one class per type |
| **L**iskov Substitution | A subclass must be usable wherever its parent is | `Square extends Rectangle`: setting width and height separately gives the wrong area | Don't inherit; both implement a `Shape` interface |
| **I**nterface Segregation | Clients shouldn't depend on methods they don't use | `Machine { print(); scan(); fax(); }` forces a simple printer to implement `fax()` | Separate `Printer`, `Scanner`, `Fax` interfaces |
| **D**ependency Inversion | Depend on abstractions, not concrete classes | `LoanService` does `new MySQLLoanRepository()` | `LoanService(LoanRepository repo)`: constructor injection |

```java
interface DiscountPolicy { double rate(); }
class StaffDiscount implements DiscountPolicy { public double rate() { return 0.20; } }

class LoanService {
    private final LoanRepository repo;
    LoanService(LoanRepository repo) { this.repo = repo; }
}
```

Overall goal: **high cohesion and low coupling**.

**Marking:** 2 per principle (statement 1, violation and fix 1)
</details>

## Q18. What is a design pattern? Classify the GoF patterns. Write a thread-safe Singleton in Java, and explain the Factory and Observer patterns with banking examples.

<details><summary>Answer</summary>

A **design pattern** is a proven, reusable solution to a recurring design problem. The Gang of Four (1994) listed **23**:
- **Creational (5):** Singleton, Factory Method, Abstract Factory, Builder, Prototype.
- **Structural (7):** Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy.
- **Behavioural (11):** Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor.

**Singleton** (one instance, global access), thread-safe with double-checked locking:

```java
public class ConfigManager {
    private static volatile ConfigManager instance;

    private ConfigManager() { }

    public static ConfigManager getInstance() {
        if (instance == null) {
            synchronized (ConfigManager.class) {
                if (instance == null) {
                    instance = new ConfigManager();
                }
            }
        }
        return instance;
    }
}
```

The private constructor blocks `new`; the second null check stops two threads from creating two objects; `volatile` stops a thread seeing a half-built object. (`enum ConfigManager { INSTANCE; }` is the simplest safe alternative.)

**Factory:** the caller asks for an object by type without naming the concrete class: `AccountFactory.create("savings")` returns a `SavingsAccount`, `create("current")` a `CurrentAccount`. New account types change only the factory, and callers depend only on the `Account` interface.

**Observer:** a **subject** keeps a list of **observers** and notifies all of them when its state changes. Example: when the exchange rate changes, the `ExchangeRateService` calls `onRateChange()` on the remittance module, the dashboard and the SMS alert service, without knowing their classes.

**Marking:** definition and classification 3 · Singleton code and explanation 4 · Factory 1.5 · Observer 1.5
</details>

## Q19. Explain the MVC architecture with a diagram, using an internet-banking fund-transfer example. What are its advantages?

<details><summary>Answer</summary>

**MVC (Model–View–Controller)** separates an application into three parts:

```
   User
    |  1. clicks "Transfer"
    v
+------------+  2. calls   +-----------+
| Controller | ----------> |   Model   |  account data, transfer rules, database
+------------+             +-----------+
    |  4. selects view          |  3. result / updated state
    v                           |
+------------+ <----------------+
|    View    |  5. shows "Transfer successful" and the new balance
+------------+
```

- **Model:** data and business logic: `Account`, balance, limit checks, posting the transfer to the database.
- **View:** the user interface: the transfer form and the confirmation page. It only displays data.
- **Controller:** receives the request (`POST /transfer`), validates input, calls the model (`transferService.transfer(from, to, amount)`), and chooses which view to show.

**Flow:** the user submits the form → the controller reads account numbers and amount → the model checks balance and daily limit, debits and credits → the controller passes the result to the view → the view shows success or an error.

**Advantages:**
1. **Separation of concerns:** UI, input handling and business logic are independent.
2. Several views (web, mobile) can reuse one model.
3. Easier testing: the model can be tested without the UI.
4. Parallel development: designers work on views, developers on models.
5. Easier maintenance: changing the page layout doesn't touch business rules.

Used by Spring MVC, ASP.NET MVC, Ruby on Rails and Django (as MVT). Related patterns: MVP, MVVM.

**Marking:** diagram 3 · roles of M, V, C 3 · fund-transfer flow 2 · advantages 2
</details>
