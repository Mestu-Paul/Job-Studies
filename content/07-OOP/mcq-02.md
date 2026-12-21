# Object-Oriented Programming — MCQ Set 02: overloading, overriding, virtual functions, abstract class and interface

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key.

**1.** Method overloading is resolved at:
- a) Run time
- b) Compile time
- c) Class-load time
- d) Link time

**2.** Which pair of Java methods (in one class) is a **valid** overload?
- a) `int get(int a)` and `double get(int a)`
- b) `void f(int x)` and `void f(int y)`
- c) `void pay(int a, String b)` and `void pay(String b, int a)`
- d) `public void pay(int a, String b)` and `private void pay(int a, String b)`

**3.** What is the output?

```java
static void show(double x)  { System.out.println("double"); }
static void show(Integer x) { System.out.println("Integer"); }

public static void main(String[] args) {
    show(10);
}
```

- a) double
- b) Integer
- c) Compile error: ambiguous call
- d) Run-time error

**4.** What is the output?

```java
static void print(Object o) { System.out.println("Object"); }
static void print(String s) { System.out.println("String"); }

public static void main(String[] args) {
    print(null);
}
```

- a) Object
- b) Compile error: ambiguous call
- c) NullPointerException
- d) String

**5.** Which is an example of **compile-time** polymorphism?
- a) Method overriding
- b) Virtual function call
- c) Operator overloading
- d) Dynamic dispatch

**6.** Which statement about Java is TRUE?
- a) User-defined `operator+`
- b) Overloading via annotations
- c) No user-defined overloading
- d) Only `==` can be overloaded

**7.** Generics in Java and templates in C++ are examples of which kind of polymorphism?
- a) Ad hoc
- b) Subtype (inclusion)
- c) Coercion
- d) Parametric

**8.** Which call is bound at **compile time** in Java?
- a) An overridden instance method
- b) A `static` method
- c) An interface method
- d) An overridden default method

**9.** Method overriding is an example of:
- a) Run-time polymorphism
- b) Compile-time polymorphism
- c) Encapsulation
- d) Static binding

**10.** What is the output?

```java
class Bank {
    double rate() { return 5.0; }
}
class SBank extends Bank {
    double rate() { return 7.5; }
}

Bank b = new SBank();
System.out.println(b.rate());
```

- a) 5.0
- b) 7.5
- c) Compile error
- d) 12.5

**11.** A parent class has `protected Number amount() throws IOException`. Which overriding method in a subclass compiles?
- a) `private Number amount() throws IOException`
- b) `public Integer amount() throws FileNotFoundException`
- c) `protected Number amount() throws Exception`
- d) `public Object amount() throws FileNotFoundException`

**12.** What is the output?

```java
class P {
    static String id() { return "P"; }
    String name()      { return "P"; }
}
class C extends P {
    static String id() { return "C"; }
    String name()      { return "C"; }
}

P obj = new C();
System.out.println(obj.id() + obj.name());
```

- a) CC
- b) PP
- c) CP
- d) PC

**13.** What is the output?

```java
class P { int v = 1; }
class C extends P { int v = 2; }

P obj = new C();
System.out.println(obj.v + " " + ((C) obj).v);
```

- a) 1 2
- b) 2 2
- c) 1 1
- d) 2 1

**14.** What happens?

```java
class Account { void deposit() { } }
class Savings extends Account { void addInterest() { } }

Account a = new Savings();
a.addInterest();
```

- a) Runs normally
- b) ClassCastException
- c) Compile error
- d) NullPointerException

**15.** What happens? (`Savings extends Account`)

```java
Account a = new Account();
Savings s = (Savings) a;
```

- a) Compile error
- b) Works fine
- c) NullPointerException
- d) ClassCastException

**16.** What is the output of `new Child();`?

```java
class Parent {
    Parent() { show(); }
    void show() { System.out.print("P "); }
}
class Child extends Parent {
    String name = "Rahim";
    void show() { System.out.print(name + " "); }
}
```

- a) P
- b) Rahim
- c) null
- d) Compile error

**17.** Which method **cannot** be overridden in Java?
- a) A protected method
- b) A public method
- c) A method inherited from an abstract class
- d) A final method

**18.** A covariant return type means:
- a) Override returns a subtype
- b) Overloads differ by return only
- c) Both return `void`
- d) Any return type is allowed

**19.** What is the main purpose of the `@Override` annotation?
- a) Faster method calls
- b) Compile-time override check
- c) Makes the method final
- d) Required to override

**20.** What is the output?

```cpp
class A {
public:
    void f()         { cout << "A"; }
    virtual void g() { cout << "a"; }
};
class B : public A {
public:
    void f() { cout << "B"; }
    void g() { cout << "b"; }
};

A* p = new B();
p->f();
p->g();
```

- a) AB
- b) Ab
- c) Bb
- d) Aa

**21.** A C++ class becomes an abstract class when:
- a) One pure virtual function
- b) A private constructor
- c) A virtual destructor
- d) The `abstract` keyword

**22.** Which of these **cannot** be virtual in C++?
- a) A destructor
- b) A const function
- c) A constructor
- d) A void function

**23.** `Base* p = new Derived(); delete p;` where `Base` has a **non-virtual** destructor. What is the result?
- a) Both run, Derived first
- b) Compile error
- c) Only Derived's runs
- d) Undefined; Derived leaks

**24.** In a typical C++ implementation, the hidden **vptr** is stored:
- a) Once per class
- b) Once per object
- c) Once per virtual function
- d) Once per program

**25.** What is the output?

```cpp
class Shape {
public:
    virtual void draw() { cout << "Shape"; }
};
class Circle : public Shape {
public:
    void draw() override { cout << "Circle"; }
};

void render(Shape s) { s.draw(); }

int main() {
    Circle c;
    render(c);
}
```

- a) Shape
- b) Circle
- c) Compile error
- d) ShapeCircle

**26.** In C++, `dynamic_cast<Derived*>(basePtr)` fails because the object is not a `Derived`. What does it return?
- a) Throws `std::bad_cast`
- b) The original pointer
- c) `nullptr`
- d) Compile error

**27.** Which C++11 specifier makes the compiler check that a member function really overrides a base-class virtual function?
- a) `virtual`
- b) `final`
- c) `explicit`
- d) `override`

**28.** Which statement about a Java abstract class is TRUE?
- a) It can't have a constructor
- b) It can have a constructor
- c) All methods must be abstract
- d) `new` works if none are abstract

**29.** What happens when this code is compiled?

```java
interface Limits {
    int MAX = 100;
}
class Test implements Limits {
    void change() { MAX = 200; }
}
```

- a) Compiles; `MAX` becomes 200
- b) Runtime exception
- c) Compile error
- d) Only `Test`'s copy changes

**30.** Java 8 added which kinds of methods to interfaces?
- a) `default` and `static`
- b) `private` and `protected`
- c) Constructors and fields
- d) `final` and `synchronized`

**31.** A Java class can extend ____ abstract class(es) and implement ____ interface(s).
- a) many; one
- b) one; one
- c) many; many
- d) one; many

**32.** Which Java declaration is **illegal**?
- a) An abstract class with no abstract methods
- b) `abstract final class Ledger { }`
- c) An abstract class with a constructor
- d) An abstract class with a static method

**33.** Which of these is a **functional interface** (exactly one abstract method)?
- a) Serializable
- b) Cloneable
- c) Runnable
- d) Remote

**34.** An interface with no methods, used only to tag a class (such as `Cloneable`), is called a:
- a) Functional interface
- b) Sealed interface
- c) Nested interface
- d) Marker interface

**35.** What happens when this code is compiled?

```java
interface A { default void hello() { System.out.println("A"); } }
interface B { default void hello() { System.out.println("B"); } }
class C implements A, B { }
```

- a) Compile error
- b) Prints A
- c) Prints B
- d) Prints AB

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | The compiler picks the overload from the argument types |
| 2 | c | The order of parameter types differs. Return type alone (a), parameter names (b) or access (d) do not make an overload |
| 3 | a | Widening (int → double) is tried before boxing (int → Integer) |
| 4 | d | Both accept `null`; the most specific type (String is a subtype of Object) wins |
| 5 | c | Overloading of methods and operators is compile-time; the others are run-time |
| 6 | c | Java has no user-defined operator overloading |
| 7 | d | One code body works for any type = parametric polymorphism |
| 8 | b | Static, private and final methods (and fields) are bound at compile time |
| 9 | a | Overriding is resolved by the object's type at run time |
| 10 | b | Dynamic dispatch: the object is an SBank |
| 11 | b | Wider access, covariant return (Integer is a Number), narrower checked exception. (a) narrows access, (c) throws a broader exception, (d) Object is not a subtype of Number |
| 12 | d | Static method → reference type (P); instance method → object type (C) |
| 13 | a | Fields use the reference type: P's v is 1; after the cast, C's v is 2 |
| 14 | c | Only methods declared in the reference type (Account) can be called, so the compiler rejects `addInterest()` |
| 15 | d | The cast compiles (Savings is a subtype), but the object is only an Account, so it throws ClassCastException at run time |
| 16 | c | Parent's constructor calls Child's `show()` before Child's field initializer runs, so `name` is still null |
| 17 | d | final methods cannot be overridden (static/private are hidden, not overridden) |
| 18 | a | Java 5+: the override may return a subtype |
| 19 | b | It is optional; it only adds a compile-time check |
| 20 | b | `f` is not virtual → pointer type (A); `g` is virtual → object type (b) |
| 21 | a | C++ has no `abstract` keyword; one pure virtual function (`= 0`) is enough |
| 22 | c | The vptr is set by the constructor, so a constructor can't be virtual |
| 23 | d | Without a virtual destructor, deleting via a base pointer is undefined behaviour; typically only Base's destructor runs and Derived's resources leak |
| 24 | b | The vtable is per class; the vptr is per object (of a class that has virtual functions) |
| 25 | a | Pass-by-value copies only the Shape part (object slicing), so `Shape::draw` runs |
| 26 | c | Pointer cast → nullptr; reference cast → throws `std::bad_cast` |
| 27 | d | `override` checks; `final` stops further overriding |
| 28 | b | Abstract classes have constructors; they run as part of building the subclass object |
| 29 | c | Interface fields are `public static final`, so assigning to `MAX` is a compile error |
| 30 | a | Java 8: default and static; Java 9: private |
| 31 | d | Single class inheritance, multiple interfaces |
| 32 | b | final forbids subclassing, abstract needs it: contradictory |
| 33 | c | `run()` is its only abstract method; the others are marker interfaces |
| 34 | d | Marker (tagging) interface: Serializable, Cloneable, Remote |
| 35 | a | Two unrelated defaults clash, so it does not compile until C overrides `hello()` (it may call `A.super.hello()`) |

</details>
