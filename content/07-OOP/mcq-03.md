# Object-Oriented Programming — MCQ Set 03: static/final/this/super, copying and operators, exceptions, generics

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key.

**1.** What is the output?

```java
class Counter {
    static int count = 0;
    int id;
    Counter() { count++; id = count; }
}

Counter a = new Counter();
Counter b = new Counter();
Counter c = new Counter();
System.out.println(a.id + " " + Counter.count);
```

- a) 1 1
- b) 3 3
- c) 1 3
- d) 0 3

**2.** Which statement about a Java `static` method is TRUE?
- a) It cannot use `this` or `super`
- b) It can be overridden by a subclass
- c) It can only be called after creating an object
- d) It can directly read any instance variable of the class

**3.** What happens when this code is compiled?

```java
public class Test {
    int x = 10;
    public static void main(String[] args) {
        System.out.println(x);
    }
}
```

- a) It prints 10
- b) It prints 0
- c) It compiles but throws an exception
- d) Compile error: non-static variable `x` cannot be referenced from a static context

**4.** What happens when this code is compiled?

```java
public static void main(String[] args) {
    int total;
    System.out.println(total);
}
```

- a) It prints 0
- b) Compile error: variable `total` might not have been initialized
- c) It prints a garbage value
- d) NullPointerException

**5.** Which line causes a compile error?

```java
final List<String> names = new ArrayList<>();   // line 1
names.add("Karim");                             // line 2
names = new ArrayList<>();                      // line 3
```

- a) Line 1
- b) Line 2
- c) Line 3
- d) No line; it compiles

**6.** Which statement about `final` in Java is TRUE?
- a) A final method cannot be overloaded
- b) A final variable can only be initialized on the line where it is declared
- c) A final class cannot be subclassed
- d) `final` makes a method static

**7.** Why is Java's `main` method declared `static`?
- a) So it can be overridden
- b) So the JVM can call it without creating an object
- c) So it runs faster
- d) So it can return a value

**8.** A method `Account deposit(double amt) { balance += amt; return this; }` returns `this`. This mainly allows:
- a) Method chaining, such as `acc.deposit(100).deposit(50)`
- b) Calling the parent constructor
- c) Creating a copy of the object
- d) Making the method static

**9.** What is the output?

```java
class Account {
    String type() { return "Account"; }
}
class Savings extends Account {
    String type() { return "Savings-" + super.type(); }
}

System.out.println(new Savings().type());
```

- a) Savings-Savings
- b) Account
- c) Compile error: `super` cannot call a method
- d) Savings-Account

**10.** In C++, why must a copy constructor take its parameter by reference (`const X&`)?
- a) Passing by value would call the copy constructor again, recursively, without end
- b) References are faster for small objects only
- c) The C++ standard forbids pointers in constructors
- d) So that the original object is deleted

**11.** `a` and `b` are existing `Account` objects in C++. Which statement calls the **copy constructor**?
- a) `b = a;`
- b) `Account c = a;`
- c) `a.balance = b.balance;`
- d) `Account* p = &a;`

**12.** What is the output?

```cpp
class Wallet {
public:
    int* amount;
    Wallet(int a) { amount = new int(a); }
};

int main() {
    Wallet w1(100);
    Wallet w2 = w1;
    *w2.amount = 500;
    cout << *w1.amount;
}
```

- a) 100
- b) 0
- c) 500
- d) Compile error

**13.** A Java class overrides `clone()` and calls `super.clone()`, but does **not** implement `Cloneable`. What happens when `clone()` is called?
- a) A deep copy is made
- b) `CloneNotSupportedException` is thrown
- c) A shallow copy is made
- d) Compile error

**14.** The C++ "rule of three" says that if a class needs one of these, it probably needs all three:
- a) Constructor, destructor, friend function
- b) Copy constructor, move constructor, virtual destructor
- c) Default constructor, copy constructor, assignment operator
- d) Destructor, copy constructor, copy assignment operator

**15.** Which statement about a C++ friend function is TRUE?
- a) It can access the private members of the class, though it is not a member function
- b) It is a member function and receives `this`
- c) It is inherited by derived classes
- d) If class A declares B a friend, A automatically becomes B's friend

**16.** Which of these C++ operators **can** be overloaded?
- a) `::`
- b) `sizeof`
- c) `.`
- d) `[]`

**17.** A binary `operator-` is overloaded in C++ as a **friend** (non-member) function. How many parameters does it take?
- a) 0
- b) 2
- c) 1
- d) 3

**18.** Which C++ declaration overloads the **postfix** `++` operator as a member?
- a) `Counter operator++();`
- b) `Counter operator++(Counter c);`
- c) `Counter operator++(int);`
- d) `Counter ++operator();`

**19.** Which of these is a **checked** exception in Java?
- a) NullPointerException
- b) ArithmeticException
- c) ClassCastException
- d) FileNotFoundException

**20.** What is the output?

```java
try {
    int[] a = new int[3];
    a[3] = 10;
    System.out.print("A");
} catch (ArrayIndexOutOfBoundsException e) {
    System.out.print("B");
} finally {
    System.out.print("C");
}
System.out.print("D");
```

- a) BCD
- b) ABCD
- c) BD
- d) ACD

**21.** What does `test()` return?

```java
static int test() {
    try {
        return 1;
    } finally {
        return 2;
    }
}
```

- a) 1
- b) 2
- c) Compile error
- d) 3

**22.** What happens when this code is compiled?

```java
try {
    new FileReader("a.txt");
} catch (Exception e) {
    System.out.println("E");
} catch (IOException e) {
    System.out.println("IO");
}
```

- a) It prints E when the file is missing
- b) It prints IO when the file is missing
- c) Compile error: `IOException` has already been caught
- d) It prints E and IO

**23.** In which case does a Java `finally` block **not** run?
- a) The try block executes `return`
- b) The catch block throws a new exception
- c) No exception occurs
- d) The try block calls `System.exit(0)`

**24.** Which keyword, written in a method **header**, declares the exceptions that the method may pass to its caller?
- a) throws
- b) throw
- c) catch
- d) finally

**25.** What is the output of `System.out.println(5.0 / 0);`?
- a) ArithmeticException
- b) 0.0
- c) Infinity
- d) NaN

**26.** A Java method calls itself with no stopping condition. What is eventually thrown?
- a) OutOfMemoryError
- b) StackOverflowError
- c) ArithmeticException
- d) IllegalStateException

**27.** A resource used in Java's try-with-resources must implement:
- a) Serializable
- b) Cloneable
- c) Runnable
- d) AutoCloseable

**28.** C++ has no `finally` block. How are resources released when an exception is thrown?
- a) The garbage collector frees them
- b) Destructors of local objects run during stack unwinding (RAII)
- c) They are never released
- d) The compiler inserts `finalize()` calls

**29.** What happens with `List<int> ids = new ArrayList<>();` in Java?
- a) Compile error: type arguments must be reference types such as `Integer`
- b) It works; `int` is boxed automatically
- c) It compiles but throws at run time
- d) It creates an array of int

**30.** Java's **type erasure** means:
- a) Generic types are kept and checked at run time
- b) Unused classes are removed from the JAR
- c) Generic type information is checked at compile time and removed from the compiled code
- d) Variables lose their type after garbage collection

**31.** What is the output?

```java
List<String> a = new ArrayList<>();
List<Integer> b = new ArrayList<>();
System.out.println(a.getClass() == b.getClass());
```

- a) false
- b) Compile error
- c) ClassCastException
- d) true

**32.** What happens with `List<Number> nums = new ArrayList<Integer>();`?
- a) It compiles, because Integer is a subtype of Number
- b) Compile error: incompatible types
- c) It compiles with a warning only
- d) ArrayStoreException at run time

**33.** A method must **read** numbers from a `List<Integer>`, a `List<Double>` or a `List<Number>`. Which parameter type fits?
- a) `List<Number>`
- b) `List<? super Number>`
- c) `List<? extends Number>`
- d) `List<Object>`

**34.** How are C++ templates turned into code?
- a) One shared version handles all types through type erasure
- b) The compiler generates a separate version for each type used, at compile time
- c) The type is chosen at run time through the vtable
- d) The linker converts them to macros

**35.** What happens?

```java
Object[] arr = new String[2];
arr[0] = 10;
```

- a) Compile error
- b) It works; `arr[0]` is 10
- c) It compiles, but throws ArrayStoreException at run time
- d) It compiles, but throws ClassCastException at run time

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | `count` is shared and reaches 3; `a.id` was set to 1 when `a` was created |
| 2 | a | No current object in a static method; static methods are hidden, not overridden |
| 3 | d | `x` is an instance variable; `main` is static and has no object |
| 4 | b | Local variables get no default value |
| 5 | c | A final reference can't be re-pointed; the list itself can still change |
| 6 | c | A final class (String, Integer) can't be extended. Final methods can be overloaded; a blank final can be set in a constructor |
| 7 | b | The JVM calls `main` before any object exists |
| 8 | a | Each call returns the same object, so the next call can follow |
| 9 | d | `super.type()` calls the parent's version |
| 10 | a | A by-value parameter is itself a copy, which would need the copy constructor |
| 11 | b | Creating `c` from `a` = copy constructor; `b = a` (existing object) = assignment operator |
| 12 | c | The default copy is shallow: both pointers refer to the same int |
| 13 | b | `Cloneable` is a marker; without it `Object.clone()` throws |
| 14 | d | They all manage the same owned resource |
| 15 | a | Not a member, not inherited, not mutual, not transitive |
| 16 | d | `::`, `sizeof`, `.`, `?:`, `.*` and `typeid` can't be overloaded; `[]` can (as a member) |
| 17 | b | Friend: both operands are parameters. A member version takes 1 |
| 18 | c | The dummy `int` marks postfix; `operator++()` is prefix |
| 19 | d | FileNotFoundException is an IOException (checked); the rest are RuntimeExceptions |
| 20 | a | Index 3 is out of range, so "A" is skipped; catch → B, finally → C, then D |
| 21 | b | A return in finally overrides the try's return |
| 22 | c | A superclass catch before its subclass makes the subclass catch unreachable |
| 23 | d | `System.exit()` stops the JVM; otherwise finally always runs |
| 24 | a | `throws` declares; `throw` raises an object |
| 25 | c | Floating-point division by zero gives Infinity; only integer ÷ 0 throws |
| 26 | b | Each call adds a stack frame until the thread's stack is full |
| 27 | d | AutoCloseable (Closeable extends it) |
| 28 | b | RAII: the destructor releases the resource whenever the object goes out of scope |
| 29 | a | Generics need reference types; use `List<Integer>` |
| 30 | c | Erasure: compile-time checks, then generic types are removed |
| 31 | d | After erasure both are `ArrayList` |
| 32 | b | Generics are invariant |
| 33 | c | PECS: a producer you read from uses `? extends` |
| 34 | b | Template instantiation per type (can cause code bloat) |
| 35 | c | Arrays are covariant, so it compiles; the run-time check rejects an Integer in a String[] |

</details>
