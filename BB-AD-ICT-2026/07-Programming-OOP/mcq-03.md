# Programming & OOP — MCQ Set 03: Python, OOP principles, SOLID & design patterns

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which keyword is used to define a function in Python?
- a) func
- b) def
- c) function
- d) define

**2.** Which of the following is NOT one of the four pillars of object-oriented programming?
- a) Encapsulation
- b) Inheritance
- c) Compilation
- d) Polymorphism

**3.** Which built-in Python data type is immutable?
- a) list
- b) dict
- c) set
- d) tuple

**4.** Which of the following is NOT a programming language?
- a) HTML
- b) Python
- c) Java
- d) C

**5.** Which design pattern ensures that a class has only one instance and provides a global access point to it?
- a) Factory
- b) Observer
- c) Singleton
- d) Adapter

**6.** In SOLID, the letter "O" stands for:
- a) Object-Oriented principle
- b) Override principle
- c) Optional Dependency principle
- d) Open/Closed principle

**7.** In Python, a block of code (such as a loop body) is defined by:
- a) indentation
- b) curly braces { }
- c) begin and end keywords
- d) semicolons

**8.** Which design pattern defines a one-to-many dependency so that when one object changes state, all its dependents are notified automatically?
- a) Strategy
- b) Observer
- c) Decorator
- d) Singleton

**9.** Which translator converts an entire high-level source program into machine code before it is executed?
- a) Interpreter
- b) Linker
- c) Compiler
- d) Loader

**10.** MVC stands for:
- a) Module-View-Component
- b) Main-Variable-Class
- c) Model-Variable-Controller
- d) Model-View-Controller

**11.** Making the fields of a class `private` and exposing them only through public getter/setter methods is an example of:
- a) Encapsulation
- b) Inheritance
- c) Polymorphism
- d) Overloading

**12.** Which Python data structure stores data as key-value pairs?
- a) list
- b) tuple
- c) dict
- d) set

**13.** An ATM shows the customer only "Withdraw", "Deposit" and "Balance" while hiding how the bank's servers process them. This illustrates:
- a) Inheritance
- b) Abstraction
- c) Polymorphism
- d) Compilation

**14.** A `calculateDiscount()` method uses an if-else chain on customer type. Every time the bank introduces a new discount type, a developer must edit this method. Which SOLID principle does this design violate most directly?
- a) Single Responsibility
- b) Open/Closed
- c) Liskov Substitution
- d) Interface Segregation

**15.** `Square` extends `Rectangle`. Code that sets width = 5 and height = 4 and expects area 20 gets 16 when it is given a `Square` object. Which principle is violated?
- a) Single Responsibility
- b) Dependency Inversion
- c) Open/Closed
- d) Liskov Substitution

**16.** An interface `MultiFunctionDevice` declares `print()`, `scan()` and `fax()`. A simple `InkjetPrinter` class must implement all three and throws an exception for `scan()` and `fax()`. Which principle says this interface should be split into smaller ones?
- a) Single Responsibility
- b) Open/Closed
- c) Interface Segregation
- d) Dependency Inversion

**17.** `OrderService` creates `new MySQLRepository()` inside its own code, so switching to Oracle means editing `OrderService`. The recommended fix is to make `OrderService` depend on a `Repository` interface supplied from outside. Which principle is this?
- a) Dependency Inversion
- b) Liskov Substitution
- c) Interface Segregation
- d) Open/Closed

**18.** "A class should have only one reason to change" is the statement of the:
- a) Open/Closed principle
- b) Liskov Substitution principle
- c) Interface Segregation principle
- d) Single Responsibility principle

**19.** A loan module must switch between flat-rate, reducing-balance and fixed-EMI interest calculations at run time, each in its own interchangeable class. Which design pattern fits best?
- a) Singleton
- b) Observer
- c) Strategy
- d) Adapter

**20.** A new mobile app expects a `getBalance()` interface, but the legacy core-banking system only offers `fetchAcctBal()`. A wrapper class converts one interface into the other. This is the:
- a) Adapter pattern
- b) Decorator pattern
- c) Factory pattern
- d) Observer pattern

**21.** A basic `EmailNotifier` is wrapped at run time by an object that also sends an SMS, without changing the original class or creating a subclass for every combination. This is the:
- a) Adapter pattern
- b) Singleton pattern
- c) Factory pattern
- d) Decorator pattern

**22.** `AccountCreator.create("savings")` returns a `SavingsAccount` and `create("current")` returns a `CurrentAccount`; the caller never uses `new` on the concrete classes. This is the:
- a) Observer pattern
- b) Factory pattern
- c) Strategy pattern
- d) Decorator pattern

**23.** What is the output?
```python
s = "BANGLADESH"
print(s[2:6], s[-3:])
```
- a) ANGL ESH
- b) NGLAD SH
- c) NGLA ESH
- d) NGLA DESH

**24.** What is the output?
```python
total = 0
for i in range(1, 10, 3):
    total += i
print(total)
```
- a) 22
- b) 15
- c) 10
- d) 12

**25.** What is the output?
```python
a = [1, 2, 3]
b = a
b.append(4)
print(len(a), a[-1])
```
- a) 3 3
- b) 4 4
- c) 3 4
- d) 4 3

**26.** What is the output?
```python
print(7 // 2, -7 // 2, 2 ** 3)
```
- a) 3 -4 8
- b) 3 -3 8
- c) 3.5 -3.5 8
- d) 3 -4 6

**27.** What is the output?
```python
marks = {"rahim": 70, "karim": 85}
marks["rahim"] = 90
marks["salma"] = 75
print(len(marks), marks["rahim"])
```
- a) 2 90
- b) 3 70
- c) 3 90
- d) 2 70

**28.** What happens when this code runs?
```python
t = (1, 2, 3)
t[0] = 10
print(t)
```
- a) (10, 2, 3) is printed
- b) (1, 2, 3) is printed
- c) SyntaxError
- d) TypeError

**29.** What is the output?
```python
class Account:
    def rate(self):
        return 5

class Savings(Account):
    def rate(self):
        return super().rate() + 2

accounts = [Account(), Savings()]
print([acc.rate() for acc in accounts])
```
- a) [5, 5]
- b) [5, 7]
- c) [7, 7]
- d) AttributeError

**30.** The Java compiler (`javac`) translates `.java` source files into:
- a) bytecode
- b) native machine code for the CPU
- c) assembly language
- d) HTML

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Python functions are defined with `def name(...):` |
| 2 | c | The pillars are encapsulation, abstraction, inheritance, polymorphism; compilation is a translation step |
| 3 | d | Tuples cannot be changed after creation; list, dict, set are mutable |
| 4 | a | HTML is a markup language (structures content, has no logic/control flow) |
| 5 | c | Singleton = one instance + global access point |
| 6 | d | SOLID: Single Responsibility, Open/Closed, Liskov, Interface Segregation, Dependency Inversion |
| 7 | a | Python uses indentation instead of braces |
| 8 | b | Observer: subject notifies all registered observers on a state change |
| 9 | c | A compiler translates the whole program first; an interpreter works line by line |
| 10 | d | Model (data/logic), View (UI), Controller (handles input) |
| 11 | a | Data hiding via access modifiers is encapsulation |
| 12 | c | dict maps keys to values |
| 13 | b | Abstraction: expose essential features, hide implementation |
| 14 | b | Code should be open for extension (add a new class) but closed for modification (don't edit tested code) |
| 15 | d | A subclass object must be substitutable for its parent without breaking correct behaviour |
| 16 | c | Clients should not be forced to depend on methods they do not use |
| 17 | a | High-level modules should depend on abstractions, not concrete low-level classes |
| 18 | d | SRP: one responsibility, one reason to change |
| 19 | c | Strategy: a family of interchangeable algorithms selected at run time |
| 20 | a | Adapter converts one interface into another that the client expects |
| 21 | d | Decorator adds behaviour dynamically by wrapping an object |
| 22 | b | Factory creates objects without the caller naming the concrete class |
| 23 | c | Indices B0 A1 N2 G3 L4 A5 D6 E7 S8 H9: [2:6] = indices 2–5 = NGLA; [-3:] = last three = ESH |
| 24 | d | range(1, 10, 3) gives 1, 4, 7 (10 excluded); 1 + 4 + 7 = 12 |
| 25 | b | b is an alias of the same list, so a becomes [1, 2, 3, 4]: length 4, last item 4 |
| 26 | a | `//` is floor division: 7//2 = 3, −7//2 = floor(−3.5) = −4; 2**3 = 8. Trap: C's `/` would give −3 |
| 27 | c | Updating "rahim" changes 70 → 90; adding "salma" makes 3 keys |
| 28 | d | Tuples do not support item assignment → TypeError at run time (syntax is valid) |
| 29 | b | Account().rate() = 5; Savings().rate() = super's 5 + 2 = 7 (run-time polymorphism) |
| 30 | a | javac produces platform-independent bytecode (.class), which the JVM interprets/JIT-compiles |

</details>
