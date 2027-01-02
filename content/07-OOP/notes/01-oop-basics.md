# 01. OOP Basics: Paradigm, Class, Object

## Understand first

### Procedural vs object-oriented

A **programming paradigm** is a style of organising a program.

- **Procedural** (C, Pascal, FORTRAN): the program is a list of **functions** that work on data. Data is usually global or passed around, so any function can change it. Design goes **top-down**: split the big task into smaller functions.
- **Object-oriented** (Java, C++, C#, Python): the program is a set of **objects**. Each object keeps its own data and the functions that work on that data together. Design goes **bottom-up**: build small objects first, then combine them.
- **Functional** (Haskell, Lisp, Scala): the program is built from pure functions with no shared changing state.
- **Logic** (Prolog): the program is a set of facts and rules; the system finds answers.

| | Procedural | Object-oriented |
|---|---|---|
| Unit of program | Function | Object (class) |
| Focus | Steps (algorithm) | Data and what can be done to it |
| Design | Top-down | Bottom-up |
| Data | Shared, easy to change by mistake | Hidden inside objects |
| Reuse | Copy functions | Inheritance, composition |
| Example | C | Java, C++ |

### Class and object

A **class** is a **blueprint** (template) that says what data and behaviour its objects will have. An **object** is an **instance** of a class: a real thing in memory built from that blueprint.

```java
class Account {
    String accountNo;
    double balance;

    void deposit(double amount) { balance += amount; }
}

Account a1 = new Account();
Account a2 = new Account();
```

`Account` is the class. `a1` and `a2` are two separate objects, each with its own `accountNo` and `balance`.

- **Fields** (attributes, data members, instance variables) hold the object's data.
- **Methods** (member functions) are what the object can do.
- Fields and methods together are the class's **members**.
- **Instantiation** means creating an object from a class. In Java and C++ the keyword is `new`.

Every object has three things:
- **State:** the current values of its fields (`balance = 5000`).
- **Behaviour:** its methods (`deposit()`).
- **Identity:** what makes it a separate object, even if another object has the same state (its address/reference).

A class is a logical idea and takes no memory for field values. An object takes memory (on the **heap** in Java). In Java, `a1` itself is a **reference variable** that holds where the object is, not the object.

`Account a3;` only declares a reference; no object exists yet. `a3 = a1;` makes both names refer to **the same object**.

### Basic concepts of OOP (textbook list)

Objects, classes, **data abstraction**, **encapsulation**, **inheritance**, **polymorphism**, **dynamic binding** and **message passing**. The first four ideas after class/object are the **four pillars** (note 03).

- **Message passing:** objects talk by calling each other's methods: `a1.deposit(500)` sends the message "deposit 500" to `a1`.
- **Dynamic binding:** which method body runs is decided at run time (note 07).

### Ways to create an object in Java

1. `new Account()`
2. Reflection: `Account.class.getDeclaredConstructor().newInstance()`
3. `clone()` of an existing object
4. **Deserialization** (reading an object back from a byte stream)
5. A factory method, such as `Calendar.getInstance()` (it uses one of the above inside)

### Typing

- **Static typing:** variable types are checked at **compile time** (Java, C, C++, C#).
- **Dynamic typing:** types are checked at **run time**; a variable can hold values of any type (Python, JavaScript, Ruby, PHP).
- **Strong typing:** no silent conversion between unrelated types (`"5" + 1` is an error in Python).
- **Weak typing:** the language converts silently (`"5" - 1` is `4` in JavaScript).
- **Duck typing:** "if it walks like a duck and quacks like a duck, it is a duck": any object with the right method works, whatever its class (Python).

### History and languages

| Language | Fact |
|---|---|
| **Simula 67** | First OOP language (Dahl and Nygaard, Norway) |
| **Smalltalk** | Alan Kay, Xerox PARC; coined "object-oriented"; a **pure** OOP language |
| **C++** | Bjarne Stroustrup, Bell Labs, 1979 as "C with Classes", renamed 1983. **Hybrid**: you can write C++ without any class |
| **Java** | James Gosling, Sun Microsystems, 1995 (now Oracle). Not 100% pure: it has **primitive types** (`int`, `double`) and `static` members |
| **C#** | Microsoft (Anders Hejlsberg), 2000, .NET |
| **Python** | Guido van Rossum, 1991; everything is an object, but OOP is optional |

A **pure** OOP language treats everything, even numbers, as objects (Smalltalk, Ruby).

### Advantages of OOP

Reusability (inheritance, composition), modularity, easier maintenance, data security through hiding, models the real world, easier to extend (polymorphism). Disadvantages: larger programs, slower than plain procedural code in some cases, more design effort.

## Revision sheet

| Term | Meaning |
|---|---|
| Class | Blueprint/template; logical; no memory for field values |
| Object | Instance of a class; physical; occupies memory |
| Instantiation | Creating an object (`new`) |
| State / behaviour / identity | Field values / methods / unique existence |
| Reference variable | Holds the address of an object (`Account a1`) |
| Message passing | Calling a method of another object |
| Static vs dynamic typing | Type checked at compile time vs run time |
| First OOP language | Simula 67 |
| Pure OOP | Smalltalk, Ruby |
| Java not pure because | Primitive types and static members |
| C++ | Hybrid (procedural + OOP) |

## Self-check (without looking)

- [ ] Give 4 differences between procedural and object-oriented programming.
- [ ] Class vs object: which one takes memory for field values?
- [ ] What are an object's state, behaviour and identity?
- [ ] After `Account a3 = a1;`, how many objects exist?
- [ ] Name 5 ways to create an object in Java.
- [ ] Python is dynamically typed. When is a variable's type checked?
- [ ] Why is Java not a pure OOP language?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 1–7
- [ ] Written: [written-01](../written/written-01.md) Q1

---

[Index](../README.md) · [Constructor and Destructor →](02-constructor-destructor.md)
