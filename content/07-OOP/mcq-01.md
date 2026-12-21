# Object-Oriented Programming — MCQ Set 01: basics, constructors, pillars, access, inheritance

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key.

**1.** A class is best described as:
- a) An object stored on the heap
- b) A blueprint that defines the data and behaviour of its objects
- c) A block of memory reserved for one variable
- d) A function that returns an object

**2.** Which language is generally considered the **first** object-oriented language?
- a) Smalltalk
- b) C++
- c) Simula 67
- d) Java

**3.** Which statement is TRUE?
- a) An object is an instance of a class and occupies memory for its fields
- b) A class occupies memory for each field value even when no object exists
- c) One class can be used to create only one object
- d) In Java, an object can exist without any class

**4.** In a dynamically typed language such as Python, the type of a variable is determined:
- a) At compile time
- b) At link time
- c) At run time
- d) By the operating system loader

**5.** How many `Account` objects exist after this code runs?

```java
Account a = new Account();
Account b = a;
Account c = new Account();
Account d;
```

- a) 4
- b) 3
- c) 2
- d) 1

**6.** Java is not considered a **pure** object-oriented language mainly because:
- a) It has no classes
- b) It does not support inheritance
- c) It is compiled to bytecode
- d) It has primitive types such as `int` and `double`

**7.** Which of the following is **NOT** a way to create an object in Java?
- a) The `new` keyword
- b) Calling `clone()` on an existing object
- c) Deserialization
- d) The `instanceof` operator

**8.** Which statement about a Java constructor is **FALSE**?
- a) It has the same name as the class
- b) It can be overloaded
- c) Its return type is `void`
- d) It runs automatically when an object is created

**9.** What happens when this code is compiled?

```java
class Loan {
    int amount;
    Loan(int amount) { this.amount = amount; }
}
public class Test {
    public static void main(String[] args) {
        Loan l = new Loan();
    }
}
```

- a) It compiles; `l.amount` is 0
- b) Compile error: no constructor `Loan()` exists
- c) It compiles but throws an exception at run time
- d) It compiles; `l.amount` holds a garbage value

**10.** What is the output?

```java
class A {
    A() { System.out.print("1"); }
    { System.out.print("2"); }
    static { System.out.print("3"); }
}
class B extends A {
    B() { System.out.print("4"); }
    static { System.out.print("5"); }
}
public class Main {
    public static void main(String[] args) {
        new B();
        new B();
    }
}
```

- a) 35214214
- b) 3521435214
- c) 21435214
- d) 53214214

**11.** Which is TRUE about `this(...)` and `super(...)` inside a Java constructor?
- a) Both can be used in any order
- b) Whichever is used must be the first statement, so a constructor cannot call both
- c) `super(...)` must be the last statement
- d) `this(...)` calls the parent class constructor

**12.** Which statement about a C++ destructor is TRUE?
- a) It can take parameters
- b) It can be overloaded
- c) A class has exactly one destructor, and it takes no arguments
- d) Its return type is `int`

**13.** What is the output?

```cpp
class Base {
public:
    Base()  { cout << "B"; }
    ~Base() { cout << "b"; }
};
class Derived : public Base {
public:
    Derived()  { cout << "D"; }
    ~Derived() { cout << "d"; }
};
int main() {
    Derived obj;
    return 0;
}
```

- a) DBdb
- b) BDbd
- c) DBbd
- d) BDdb

**14.** A C++ class has a member `const int limit;`. Where must `limit` be given its value?
- a) In the constructor's member initializer list
- b) Inside the constructor body
- c) In the destructor
- d) In any member function

**15.** Which statement about Java's `finalize()` is TRUE?
- a) It is Java's destructor and is guaranteed to run when an object goes out of scope
- b) It is deprecated (since Java 9); resources should be closed with `close()` / try-with-resources
- c) It must be called by the programmer after using every object
- d) It runs immediately when a reference is set to `null`

**16.** Which of the following is **NOT** one of the four pillars of OOP?
- a) Abstraction
- b) Polymorphism
- c) Encapsulation
- d) Interpretation

**17.** A `Loan` class keeps `interestRate` private and lets outside code change it only through `setInterestRate()`, which rejects negative values. This is an example of:
- a) Encapsulation (data hiding)
- b) Inheritance
- c) Run-time polymorphism
- d) Multiple inheritance

**18.** Abstraction mainly means:
- a) Showing how an operation is implemented step by step
- b) Showing what an object does while hiding how it does it
- c) Reusing the code of a parent class
- d) One method name with many parameter lists

**19.** Which pairing is correct?
- a) Abstraction: implementation level; encapsulation: design level
- b) Abstraction: design level; encapsulation: implementation level
- c) Both are achieved only by inheritance
- d) Both are decided only at run time

**20.** Code **reusability** is most closely associated with which OOP concept?
- a) Encapsulation
- b) Abstraction
- c) Inheritance
- d) Message passing

**21.** A method that changes the value of a private field is called a(n):
- a) Accessor
- b) Mutator
- c) Constructor
- d) Destructor

**22.** Before Java 8, which construct provided **100%** abstraction?
- a) Interface
- b) Abstract class
- c) Final class
- d) Static nested class

**23.** Which access modifier makes a superclass member **not** directly accessible in its subclass?
- a) public
- b) protected
- c) default
- d) private

**24.** In Java, a member declared with **no** access modifier is accessible from:
- a) Every class in every package
- b) Its own class only
- c) Classes in the same package only
- d) Subclasses in any package only

**25.** Which Java modifier allows access from the same package **and** from subclasses in other packages, but not from unrelated classes in other packages?
- a) protected
- b) default
- c) private
- d) public

**26.** In C++, the default access of members declared in a `struct` and in a `class` is, respectively:
- a) private, public
- b) public, private
- c) private, private
- d) public, public

**27.** In C++, `class D : private B { ... };`. A **public** member of `B` becomes, inside `D`:
- a) public
- b) protected
- c) private
- d) inaccessible

**28.** Which top-level Java class declaration is **invalid**?
- a) `public class Bank { }`
- b) `class Bank { }`
- c) `private class Bank { }`
- d) `final class Bank { }`

**29.** Which type of inheritance is **NOT** supported by Java classes?
- a) Multiple
- b) Single
- c) Multilevel
- d) Hierarchical

**30.** How can a Java class get behaviour from more than one type?
- a) `class C extends A, B`
- b) By implementing several interfaces
- c) By virtual inheritance
- d) By declaring a friend class

**31.** In C++, the diamond problem (two copies of a common base class) is solved by:
- a) Pure virtual functions
- b) Friend classes
- c) Private inheritance
- d) Virtual inheritance

**32.** Which of the following is **NOT** inherited by a Java subclass?
- a) Public methods
- b) Protected fields
- c) Constructors
- d) Public static methods

**33.** A `House` contains `Room` objects, and a room cannot exist without its house. This relationship is:
- a) Composition
- b) Aggregation
- c) Association
- d) Dependency

**34.** In a UML class diagram, a **hollow** diamond at the "whole" end of a line means:
- a) Composition
- b) Inheritance
- c) Realization
- d) Aggregation

**35.** What is the output of `new Student();`?

```java
class Account {
    Account() { System.out.print("Account "); }
}
class Savings extends Account {
    Savings() { System.out.print("Savings "); }
}
class Student extends Savings {
    Student() { System.out.print("Student "); }
}
```

- a) Student Savings Account
- b) Account Savings Student
- c) Student
- d) Compile error: no `super()` call

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Class = blueprint/template; an object is an instance of it |
| 2 | c | Simula 67 (Dahl and Nygaard). Smalltalk coined the term and is "pure" OOP, but came later |
| 3 | a | Objects occupy memory; one class can create any number of objects |
| 4 | c | Dynamic typing = type checked at run time (Python, JavaScript) |
| 5 | c | `new` runs twice. `b` refers to the same object as `a`; `d` refers to nothing |
| 6 | d | Primitives (and static members) are not objects; Smalltalk/Ruby are pure |
| 7 | d | `instanceof` only tests a type. new, reflection, clone, deserialization, factory methods create objects |
| 8 | c | A constructor has no return type at all; `void Loan()` would be an ordinary method |
| 9 | b | Writing any constructor stops the compiler from adding the default one |
| 10 | a | Static blocks once on load, parent first (3, 5). Each object: A's instance block (2), A's constructor (1), B's constructor (4) → 35 + 214 + 214 |
| 11 | b | Both must be first, so only one is allowed; `this()` calls the same class, `super()` the parent |
| 12 | c | No parameters and no return type, so it cannot be overloaded |
| 13 | d | Construction base → derived (B D); destruction reverse (d b) |
| 14 | a | `const` and reference members can only be initialized in the initializer list |
| 15 | b | No guarantee when or if finalize runs; deprecated since Java 9 |
| 16 | d | The pillars are encapsulation, abstraction, inheritance, polymorphism |
| 17 | a | Private data + controlled public methods = encapsulation / data hiding |
| 18 | b | Abstraction: what, not how |
| 19 | b | Abstraction is a design-level idea; encapsulation implements the hiding |
| 20 | c | Inheritance reuses the parent's code |
| 21 | b | Mutator = setter; accessor = getter |
| 22 | a | Interfaces had only abstract methods before Java 8 default/static methods |
| 23 | d | Private members are not accessible in subclasses |
| 24 | c | Default = package-private |
| 25 | a | protected = package + subclasses anywhere |
| 26 | b | struct → public, class → private (members and inheritance) |
| 27 | c | Private inheritance turns public and protected base members into private |
| 28 | c | A top-level class can only be public or default (final is allowed) |
| 29 | a | Java has no multiple inheritance of classes |
| 30 | b | `class C implements I1, I2`; `extends A, B` is a compile error |
| 31 | d | `class B : virtual public A` gives one shared A |
| 32 | c | Constructors are never inherited; each class's constructor calls `super()` |
| 33 | a | Part dies with the whole = composition |
| 34 | d | Hollow diamond = aggregation; filled = composition |
| 35 | b | Each constructor implicitly calls `super()` first, so the top parent prints first |

</details>
