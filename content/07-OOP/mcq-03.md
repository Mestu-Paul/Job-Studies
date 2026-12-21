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
- a) It can't use `this`
- b) It can be overridden
- c) It needs an object first
- d) It reads instance fields directly

**3.** What happens when this code is compiled?

```java
public class Test {
    int x = 10;
    public static void main(String[] args) {
        System.out.println(x);
    }
}
```

- a) Prints 10
- b) Prints 0
- c) Runtime exception
- d) Compile error

**4.** What happens when this code is compiled?

```java
public static void main(String[] args) {
    int total;
    System.out.println(total);
}
```

- a) Prints 0
- b) Compile error
- c) Garbage value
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
- a) Final methods can't be overloaded
- b) Finals must be set at declaration
- c) Final classes can't be extended
- d) Final methods become static

**7.** Why is Java's `main` method declared `static`?
- a) So it can be overridden
- b) No object is needed to call it
- c) So it runs faster
- d) So it can return a value

**8.** A method `Account deposit(double amt) { balance += amt; return this; }` returns `this`. This mainly allows:
- a) Method chaining
- b) Calling the parent constructor
- c) Copying the object
- d) Making it static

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
- c) Compile error
- d) Savings-Account

**10.** In C++, why must a copy constructor take its parameter by reference (`const X&`)?
- a) By-value would recurse forever
- b) References suit small objects
- c) Pointers are forbidden
- d) To delete the original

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
- a) Constructor, destructor, friend
- b) Copy ctor, move ctor, virtual dtor
- c) Default ctor, copy ctor, assignment
- d) Destructor, copy ctor, copy assignment

**15.** Which statement about a C++ friend function is TRUE?
- a) Reads privates; not a member
- b) A member that gets `this`
- c) Inherited by subclasses
- d) Friendship is mutual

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

- a) Prints E if file missing
- b) Prints IO if file missing
- c) Compile error
- d) Prints E and IO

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
- a) Garbage collection
- b) Destructors (RAII)
- c) They leak
- d) Inserted `finalize()` calls

**29.** What happens with `List<int> ids = new ArrayList<>();` in Java?
- a) Compile error
- b) Works; autoboxed
- c) Runtime exception
- d) Makes an int array

**30.** Java's **type erasure** means:
- a) Kept in bytecode, checked at run time
- b) Unused classes are removed
- c) Checked at compile time, then removed
- d) Lost after garbage collection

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
- a) Compiles (Integer is a Number)
- b) Compile error
- c) Warning only
- d) ArrayStoreException

**33.** A method must **read** numbers from a `List<Integer>`, a `List<Double>` or a `List<Number>`. Which parameter type fits?
- a) `List<Number>`
- b) `List<? super Number>`
- c) `List<? extends Number>`
- d) `List<Object>`

**34.** How are C++ templates turned into code?
- a) One shared version (erasure)
- b) A copy per type, at compile time
- c) Chosen at run time (vtable)
- d) Turned into macros by the linker

**35.** What happens?

```java
Object[] arr = new String[2];
arr[0] = 10;
```

- a) Compile error
- b) Works; `arr[0]` is 10
- c) ArrayStoreException
- d) ClassCastException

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
| 3 | d | Compile error: `x` is an instance variable and `main` is static, so there is no object to read it from |
| 4 | b | Compile error: local variables get no default value, so `total` might not have been initialized |
| 5 | c | A final reference can't be re-pointed; the list itself can still change |
| 6 | c | A final class (String, Integer) can't be extended. Final methods can be overloaded; a blank final can be set in a constructor |
| 7 | b | The JVM calls `main` before any object exists |
| 8 | a | Each call returns the same object, so the next call can follow |
| 9 | d | `super.type()` calls the parent's version, so it prints Savings-Account. `super` can call any inherited method |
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
| 22 | c | Compile error: a superclass catch (Exception) before its subclass (IOException) makes the second catch unreachable |
| 23 | d | `System.exit()` stops the JVM; otherwise finally always runs |
| 24 | a | `throws` declares; `throw` raises an object |
| 25 | c | Floating-point division by zero gives Infinity; only integer ÷ 0 throws |
| 26 | b | Each call adds a stack frame until the thread's stack is full |
| 27 | d | AutoCloseable (Closeable extends it) |
| 28 | b | RAII: the destructors of local objects run during stack unwinding, releasing their resources. C++ has no garbage collector or finalize |
| 29 | a | Compile error: generics need reference types; use `List<Integer>` |
| 30 | c | Erasure: compile-time checks, then generic types are removed |
| 31 | d | After erasure both are `ArrayList` |
| 32 | b | Compile error: generics are invariant, so `List<Integer>` is not a `List<Number>` even though Integer is a Number |
| 33 | c | PECS: a producer you read from uses `? extends` |
| 34 | b | Template instantiation per type (can cause code bloat) |
| 35 | c | Arrays are covariant, so it compiles; the run-time check rejects an Integer in a String[] with ArrayStoreException |

</details>
