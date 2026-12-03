# Programming & OOP — MCQ Set 02: C++ and Java OOP (constructors, polymorphism, overloading, exceptions)

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** In C++, `cout` is an object of which class?
- a) istream
- b) streambuf
- c) fstream
- d) ostream

**2.** Which operator cannot be overloaded in C++?
- a) +
- b) []
- c) ::
- d) <<

**3.** Which of these operators can NOT be overloaded as a non-member (friend or global) function in C++?
- a) =
- b) +
- c) ==
- d) <<

**4.** Which statement about a C++ destructor is TRUE?
- a) It can be overloaded
- b) It can be declared static
- c) It must always be called explicitly
- d) It takes no arguments and has no return type

**5.** Which Java keyword is used by a class to inherit from another class?
- a) implements
- b) inherits
- c) extends
- d) super

**6.** Which Java keyword prevents a class from being subclassed?
- a) final
- b) static
- c) abstract
- d) const

**7.** In C++, members of a class declared with the keyword `class` are, by default:
- a) public
- b) protected
- c) private
- d) internal

**8.** In Java, the keyword `super` is used to:
- a) refer to the current object
- b) declare a static method
- c) declare an abstract class
- d) call the superclass constructor or access superclass members

**9.** Which of the following is a checked exception in Java?
- a) IOException
- b) ArithmeticException
- c) NullPointerException
- d) ArrayIndexOutOfBoundsException

**10.** In Java exception handling, which block always executes whether or not an exception is thrown?
- a) catch
- b) finally
- c) throw
- d) final

**11.** Every Java class implicitly inherits from:
- a) Class
- b) Main
- c) System
- d) Object

**12.** In C++, a member function declared as `virtual void draw() = 0;` is called a:
- a) inline function
- b) pure virtual function
- c) friend function
- d) static function

**13.** Which is an example of compile-time (static) polymorphism?
- a) Function overloading
- b) Overriding a virtual function
- c) Calling a method through a base-class pointer
- d) Implementing an abstract method in a subclass

**14.** Which statement is TRUE in Java?
- a) A class can extend more than one abstract class
- b) An interface can have constructors
- c) An abstract class cannot contain concrete (implemented) methods
- d) A class can implement more than one interface

**15.** What is the output?
```java
class Parent {
    static void show() { System.out.print("Parent "); }
    void greet() { System.out.print("P-greet "); }
}

class Child extends Parent {
    static void show() { System.out.print("Child "); }
    void greet() { System.out.print("C-greet "); }
}

public class Main {
    public static void main(String[] args) {
        Parent ref = new Child();
        ref.show();
        ref.greet();
    }
}
```
- a) Child C-greet
- b) Parent P-greet
- c) Parent C-greet
- d) Child P-greet

**16.** Method overriding in Java requires:
- a) the same name and the same parameter list, in a subclass
- b) the same name and a different parameter list, in the same class
- c) a different name and the same parameter list
- d) both methods to be static

**17.** What is the output?
```cpp
class A {
public:
    A()  { cout << "A"; }
    ~A() { cout << "a"; }
};

class B : public A {
public:
    B()  { cout << "B"; }
    ~B() { cout << "b"; }
};

int main() {
    B obj;
    return 0;
}
```
- a) ABab
- b) ABba
- c) BAba
- d) BAab

**18.** What is the output?
```cpp
class Shape {
public:
    virtual void name() { cout << "Shape "; }
    void id() { cout << "S "; }
};

class Circle : public Shape {
public:
    void name() { cout << "Circle "; }
    void id() { cout << "C "; }
};

int main() {
    Circle circle;
    Shape *ptr = &circle;
    ptr->name();
    ptr->id();
    return 0;
}
```
- a) Circle S
- b) Shape S
- c) Circle C
- d) Shape C

**19.** What is the output?
```cpp
int x = 10;
int &ref = x;
ref = ref + 5;
cout << x;
```
- a) 10
- b) 15
- c) 5
- d) the address of x

**20.** What is the output?
```java
public class Main {
    static void print(int n)    { System.out.print("int "); }
    static void print(long n)   { System.out.print("long "); }
    static void print(double d) { System.out.print("double "); }

    public static void main(String[] args) {
        print(5);
        print(5L);
        print(5.0f);
    }
}
```
- a) int long double
- b) int int double
- c) long long double
- d) Compilation error (ambiguous call)

**21.** What is the output?
```java
class Account {
    static int count = 0;
    int id;
    Account() {
        count++;
        id = count;
    }
}

public class Main {
    public static void main(String[] args) {
        Account a1 = new Account();
        Account a2 = new Account();
        Account a3 = new Account();
        System.out.print(a1.id + " " + Account.count);
    }
}
```
- a) 3 3
- b) 1 1
- c) 1 3
- d) 3 1

**22.** What happens when this Java code is compiled?
```java
final int rate = 5;
rate = 7;
```
- a) rate becomes 7
- b) A runtime exception is thrown
- c) A warning is shown and rate stays 5
- d) Compile-time error

**23.** What is the output?
```java
int a = 10, b = 0;
try {
    int result = a / b;
    System.out.print("A");
} catch (ArithmeticException e) {
    System.out.print("B");
} finally {
    System.out.print("C");
}
System.out.print("D");
```
- a) ABCD
- b) BCD
- c) BC
- d) ACD

**24.** What is printed by `new SportsCar();`?
```java
class Vehicle {
    Vehicle() { System.out.print("V"); }
}

class Car extends Vehicle {
    Car() { System.out.print("C"); }
}

class SportsCar extends Car {
    SportsCar() {
        super();
        System.out.print("S");
    }
}
```
- a) VCS
- b) SCV
- c) S
- d) CS

**25.** A `protected` member of a C++ base class can be accessed from:
- a) anywhere in the program
- b) only inside the base class
- c) the base class, its derived classes, and friends
- d) only `main()`

**26.** Variables declared inside a Java interface are implicitly:
- a) private
- b) public static final
- c) protected
- d) instance variables

**27.** What is the output?
```java
String a = "bank";
String b = new String("bank");
System.out.print((a == b) + " " + a.equals(b));
```
- a) true true
- b) true false
- c) false false
- d) false true

**28.** Inside `class Money`, which declaration correctly overloads the binary `+` operator as a member function?
- a) `Money operator+(const Money &left, const Money &right);`
- b) `Money +operator(const Money &other);`
- c) `Money operator+(const Money &other);`
- d) `operator+ Money(const Money &other);`

**29.** Which Java keyword is used inside a method body to actually raise an exception object?
- a) throws
- b) try
- c) throw
- d) catch

**30.** In C++, which member function is called by `Account b = a;` where `a` is an existing `Account` object?
- a) Default constructor
- b) Copy constructor
- c) Assignment operator
- d) Destructor

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | `cout` is an `ostream` object (`cin` is `istream`) |
| 2 | c | `::`, `.`, `.*`, `?:`, `sizeof` cannot be overloaded |
| 3 | a | `=`, `()`, `[]`, `->` must be member functions; `+`, `==`, `<<` can be friends/globals |
| 4 | d | Destructor `~Name()` has no parameters, no return type, and so cannot be overloaded |
| 5 | c | `extends` for class inheritance; `implements` for interfaces |
| 6 | a | A `final` class cannot be extended (e.g. `String`) |
| 7 | c | `class` default is private; trap: `struct` default is public |
| 8 | d | `super()` calls the parent constructor; `super.method()` reaches the parent's member |
| 9 | a | IOException must be caught or declared; the other three are RuntimeExceptions (unchecked) |
| 10 | b | `finally` runs in both cases; `final` is a different keyword |
| 11 | d | `java.lang.Object` is the root of every class |
| 12 | b | `= 0` makes it pure virtual and the class abstract |
| 13 | a | Overloading is resolved at compile time; the other three use run-time binding |
| 14 | d | Java allows one superclass but many interfaces |
| 15 | c | Static `show()` is hidden, so it is chosen by the reference type (Parent); instance `greet()` is overridden, so it is chosen by the object type (Child) |
| 16 | a | Overriding = same signature in a subclass; option b describes overloading |
| 17 | b | Construction base → derived (A, B); destruction reverse (b, a) → ABba |
| 18 | a | `name()` is virtual → Circle's version; `id()` is not virtual → chosen by pointer type (Shape) |
| 19 | b | `ref` is an alias of x, so x becomes 15 |
| 20 | a | 5 → exact int; 5L → exact long; 5.0f (float) widens to double |
| 21 | c | Three objects make count = 3 (shared static); a1 got id 1 when count was 1 |
| 22 | d | A `final` local variable cannot be reassigned; javac rejects it |
| 23 | b | `a / b` throws before "A"; catch prints B, finally prints C, then D runs normally |
| 24 | a | Constructor chaining runs top-down: Vehicle → Car → SportsCar |
| 25 | c | protected = class + derived classes + friends |
| 26 | b | Interface fields are constants: implicitly public static final |
| 27 | d | `==` compares references (different objects → false); `equals` compares content → true |
| 28 | c | A member binary operator takes one parameter (left operand is `this`); option a has two, which is the non-member form |
| 29 | c | `throw` raises an exception; `throws` only declares it in the method header |
| 30 | b | Initialising a new object from an existing one calls the copy constructor; `b = a;` on an existing `b` would call the assignment operator |

</details>
