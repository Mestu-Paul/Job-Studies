# 15. String, Wrapper Classes, Object Class, Pass-by-Value

## Understand first

### String is immutable

A Java `String` object **cannot be changed** after it is created. Every "change" makes a **new** String.

```java
String s = "Bank";
s.concat(" Asia");
System.out.println(s);
s = s.concat(" Asia");
System.out.println(s);
```

Output:
```
Bank
Bank Asia
```

`concat` returned a new String; the first time nobody stored it, so `s` still referred to "Bank".

`String` is also a **`final` class**, so no subclass can break this.

Why immutable:
1. **String pool:** identical literals can safely share one object.
2. **Security:** file names, URLs, database user names and class names passed as Strings can't be changed after a check.
3. **Thread safety:** immutable objects can be shared between threads without locks.
4. **Hash code caching:** the hash is computed once, making String a fast `HashMap` key.

### String pool and `==` vs `equals()`

#### What the String pool is

A program often uses the same text many times: `"OK"`, `"Dhaka"`, `"error"`. If every use made its own String object, memory would fill with identical copies. So the JVM keeps a special area called the **String pool** (also called the **String constant pool** or **intern pool**). It is a table of String objects where **each distinct text is stored only once**.

How strings get into the pool:
- Every **string literal** (text written in double quotes in your code) is put into the pool when its class is loaded. If the same text is already in the pool, nothing new is created.
- When your code uses a literal, Java first looks in the pool. If the text is there, you get a reference to that existing object.

So `String a = "Dhaka";` and `String b = "Dhaka";` both point to the **same object** in the pool. This sharing is safe only because Strings are immutable: nobody can change `"Dhaka"` through `a` and surprise `b`.

Where it lives: since **Java 7** the pool is inside the normal **heap**, so pooled strings can be garbage-collected when nothing uses them. Before Java 7 it was in a separate fixed-size area called **PermGen**.

`new String("Dhaka")` skips the pool for the result: it **always creates a new object** in the ordinary heap, even though an identical `"Dhaka"` already sits in the pool.

#### What `intern()` does

`s.intern()` means "give me the pool's copy of this text". Step by step:
1. Java looks in the pool for a string with the **same characters** as `s` (it compares with `equals()`).
2. If one is found, `intern()` returns a reference to **that pooled object**. `s` itself is not changed.
3. If none is found, `s` is **added** to the pool, and that reference is returned.

So whatever you start with, the result of `intern()` is always the one shared pooled object for that text. Two strings with the same content give the same object after interning: `x.intern() == y.intern()` is true whenever `x.equals(y)` is true.

It is useful when a program creates many equal strings at run time (for example, reading the same city names from a big file): interning them keeps one copy of each instead of thousands.

#### Example

```java
String a = "Dhaka";
String b = "Dhaka";
String c = new String("Dhaka");

System.out.println(a == b);
System.out.println(a == c);
System.out.println(a.equals(c));
System.out.println(a == c.intern());
```

Output: `true`, `false`, `true`, `true`.

- `a` and `b` are the same pooled object, so `==` is true.
- `new String(...)` always creates a **new object on the heap**, so `a == c` is false.
- **`==` compares references** (same object?). **`equals()` compares contents** (same characters?). Always compare strings with `equals()`.
- `c.intern()` finds `"Dhaka"` already in the pool and returns that pooled object, which is the same one `a` points to, so `a == c.intern()` is true. `c` itself still points to its separate heap object.
- `new String("Dhaka")` creates **up to 2 objects**: the literal in the pool (if not there already) and the new heap object.
- Concatenating **compile-time constants** (`"Dha" + "ka"`) is done by the compiler, so the result is pooled. Concatenating at **run time** with a variable creates a new object.
- `equalsIgnoreCase()` ignores case; `compareTo()` gives the dictionary order (0 if equal).

### String vs StringBuilder vs StringBuffer

| | String | StringBuilder | StringBuffer |
|---|---|---|---|
| Mutable | **No** | Yes | Yes |
| Thread-safe | Yes (immutable) | **No** | **Yes** (synchronized methods) |
| Speed | Slow for repeated changes | **Fastest** | Slower than StringBuilder |
| Since | 1.0 | **Java 5** | 1.0 |
| Use | Fixed text | Building text in one thread (loops) | Building text shared across threads |

Concatenating with `+` inside a loop creates a new String each time; use `StringBuilder.append()`.

Useful String methods: `length()`, `charAt(i)`, `substring(begin, end)` (end excluded), `indexOf()`, `toUpperCase()`, `trim()`, `split()`, `replace()`, `contains()`, `isEmpty()`.

### Wrapper classes and autoboxing

Each primitive type has a **wrapper class** that holds it as an object (needed in collections and generics):

| Primitive | byte | short | int | long | float | double | char | boolean |
|---|---|---|---|---|---|---|---|---|
| Wrapper | Byte | Short | **Integer** | Long | Float | Double | **Character** | Boolean |

- **Autoboxing** (Java 5): primitive → wrapper automatically: `Integer x = 5;`
- **Unboxing:** wrapper → primitive: `int y = x;`. Unboxing a `null` wrapper throws **`NullPointerException`**.
- Wrappers are **immutable** and `final`.
- Parsing: `Integer.parseInt("42")` returns `int`; `Integer.valueOf("42")` returns `Integer`. Bad input → `NumberFormatException`.

**Integer cache trap:** `Integer.valueOf` (and autoboxing) reuses cached objects for values **−128 to 127**.

```java
Integer p = 127, q = 127;
Integer r = 128, s = 128;
System.out.println(p == q);
System.out.println(r == s);
System.out.println(r.equals(s));
```

Output: `true`, `false`, `true`. Compare wrappers with `equals()`.

### The `Object` class

Every class inherits these methods from `java.lang.Object`:

| Method | Does |
|---|---|
| `toString()` | Text form; default `ClassName@hexHashCode`. Called by `println(obj)` |
| `equals(Object o)` | Default compares **references** (same as `==`); override to compare contents |
| `hashCode()` | Integer used by hash tables |
| `getClass()` | Run-time class of the object (final) |
| `clone()` | Shallow copy; protected; needs `Cloneable` |
| `finalize()` | Deprecated GC hook |
| `wait()`, `notify()`, `notifyAll()` | Thread coordination (note 17); final |

**equals–hashCode contract:**
- If `a.equals(b)` is true, then `a.hashCode() == b.hashCode()` **must** be true.
- Equal hash codes do **not** mean the objects are equal (collisions are allowed).
- So **if you override `equals()`, override `hashCode()` too.** Otherwise two "equal" objects land in different `HashMap`/`HashSet` buckets, and the set keeps duplicates or `get` fails.
- `equals()` must be reflexive, symmetric, transitive, consistent, and `x.equals(null)` must be false.

### Java is always pass-by-value

Java passes a **copy of the value** of every argument. For an object, the value is the **reference**, so:
- the method **can change the object's fields** (both copies of the reference point to the same object),
- but **reassigning the parameter** does not affect the caller's variable.

```java
static void update(Account acc) {
    acc.balance = 1000;
    acc = new Account();
    acc.balance = 5;
}

Account mine = new Account();
update(mine);
System.out.println(mine.balance);
```

Output: `1000.0`. The field change reached the caller's object; the reassignment only changed the method's local copy. For the same reason, a `swap(a, b)` method in Java cannot swap the caller's variables.

C++ supports both: pass by value, by pointer, and by **reference** (`void f(Account& acc)`), where reassigning does affect the caller.

## Revision sheet

| Item | Remember |
|---|---|
| String | Immutable and final |
| Why immutable | Pool, security, thread safety, cached hash |
| `==` / `equals()` | Reference / content |
| Two equal literals | Same pooled object (`==` true) |
| `new String("x")` | New heap object (up to 2 objects) |
| StringBuilder | Mutable, not synchronized, fastest (Java 5) |
| StringBuffer | Mutable, synchronized, thread-safe |
| Autoboxing | `int` → `Integer` automatically (Java 5) |
| Unboxing null | NullPointerException |
| Integer cache | −128 to 127 (`==` true inside, false outside) |
| Object methods | toString, equals, hashCode, getClass, clone, finalize, wait, notify, notifyAll |
| Override equals | Also override hashCode |
| Equal hash codes | Doesn't mean equal objects |
| Java parameter passing | Always by value (value of the reference for objects) |

## Self-check (without looking)

- [ ] Give 4 reasons String is immutable.
- [ ] Predict `==` and `equals()` for two literals and for `new String`.
- [ ] How many objects does `new String("Dhaka")` create?
- [ ] StringBuilder vs StringBuffer: which is thread-safe, which is faster?
- [ ] Why is `Integer 127 == 127` true but `128 == 128` false?
- [ ] State the equals–hashCode contract and what breaks without it.
- [ ] Is Java pass-by-reference? Explain with the `update` example.

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 10–19
- [ ] Written: [written-01](../written/written-01.md) Q14

---

[← JDK, JRE, JVM and Garbage Collection](14-jvm-garbage-collection.md) · [Index](../README.md) · [Java Collections →](16-java-collections.md)
