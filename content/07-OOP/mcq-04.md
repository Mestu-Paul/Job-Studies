# Object-Oriented Programming — MCQ Set 04: JVM and GC, String and Object, collections, threads

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key.

**1.** The Java compiler `javac` translates `.java` source files into:
- a) Native machine code
- b) Bytecode (`.class` files)
- c) Assembly language
- d) C source code

**2.** Which of these is **platform-dependent**?
- a) Java source code
- b) Java bytecode
- c) The JVM
- d) A `.class` file

**3.** Which statement is TRUE?
- a) JRE = JDK + development tools
- b) JVM = JRE + class libraries
- c) JDK = JVM only
- d) JDK = JRE + development tools such as `javac`

**4.** What does the JIT compiler in the JVM do?
- a) Compiles frequently executed bytecode into native machine code at run time
- b) Converts `.java` files into `.class` files
- c) Removes unused objects from the heap
- d) Checks bytecode for security violations

**5.** Inside a method, `Account a = new Account();` runs. Where are the reference `a` and the object stored?
- a) Both on the heap
- b) Both on the stack
- c) `a` on the stack; the object on the heap
- d) `a` in the method area; the object on the stack

**6.** After these lines, how many objects are eligible for garbage collection?

```java
Account a = new Account();
Account b = new Account();
Account c = a;
a = null;
b = c;
```

- a) 0
- b) 1
- c) 2
- d) 3

**7.** What does calling `System.gc()` do?
- a) Immediately frees all unused objects
- b) Deletes all objects, used or not
- c) Throws an error if memory is low
- d) Only requests garbage collection; the JVM may ignore it

**8.** Which garbage collector is the **default** since Java 9?
- a) Serial
- b) CMS
- c) G1
- d) Parallel

**9.** Which class loader loads core Java classes such as `java.lang.String`?
- a) Bootstrap class loader
- b) Application class loader
- c) Platform class loader
- d) Custom class loader

**10.** What is the output?

```java
String s = "Bank";
s.concat("ing");
s.toUpperCase();
System.out.println(s);
```

- a) Banking
- b) BANKING
- c) BANK
- d) Bank

**11.** What is the output?

```java
String a = "ICT";
String b = "ICT";
String c = new String("ICT");
System.out.println((a == b) + " " + (a == c) + " " + a.equals(c));
```

- a) true true true
- b) true false true
- c) false false true
- d) true false false

**12.** Which class is **mutable** and **thread-safe**?
- a) String
- b) StringBuilder
- c) StringBuffer
- d) Integer

**13.** What is the output?

```java
Integer x = 100, y = 100;
Integer p = 200, q = 200;
System.out.println((x == y) + " " + (p == q));
```

- a) true false
- b) true true
- c) false false
- d) false true

**14.** The literal `"Asia"` is not yet in the string pool. How many objects can `new String("Asia")` create?
- a) 0
- b) 1
- c) 3
- d) 2

**15.** A class overrides `equals()` but not `hashCode()`. Two objects are equal by `equals()`. What is the likely result when both are added to a `HashSet`?
- a) Compile error
- b) The set may keep both, because they land in different buckets
- c) The second `add` throws an exception
- d) The set always keeps exactly one

**16.** What is the output?

```java
static void change(int[] arr, int n) {
    arr[0] = 99;
    n = 99;
}

int[] data = {1, 2};
int num = 1;
change(data, num);
System.out.println(data[0] + " " + num);
```

- a) 1 1
- b) 99 99
- c) 99 1
- d) 1 99

**17.** A class `Loan` does not override `toString()`. What does `System.out.println(new Loan());` print?
- a) The values of all its fields
- b) Something like `Loan@1b6d3586` (class name @ hash code in hex)
- c) An empty line
- d) Compile error

**18.** What happens?

```java
Integer amount = null;
int total = amount;
```

- a) NullPointerException at run time
- b) `total` becomes 0
- c) Compile error
- d) ClassCastException

**19.** Which method is **not** defined in the `Object` class?
- a) `hashCode()`
- b) `wait()`
- c) `toString()`
- d) `sleep()`

**20.** Which of these does **not** extend the `Collection` interface?
- a) List
- b) Set
- c) Map
- d) Queue

**21.** Which class is best for frequent random access by index, such as `get(i)`?
- a) ArrayList
- b) LinkedList
- c) PriorityQueue
- d) TreeSet

**22.** What is the output?

```java
Set<String> set = new HashSet<>();
set.add("A");
set.add("B");
set.add("A");
System.out.println(set.size());
```

- a) 3
- b) 1
- c) Run-time exception
- d) 2

**23.** Which `Map` keeps its keys in sorted order?
- a) HashMap
- b) TreeMap
- c) LinkedHashMap
- d) Hashtable

**24.** Which is TRUE about `HashMap`?
- a) It allows no null keys and no null values
- b) It is synchronized
- c) It allows one null key and any number of null values
- d) It keeps keys in insertion order

**25.** What is the output?

```java
Map<String, Integer> m = new HashMap<>();
m.put("x", 1);
m.put("y", 2);
m.put("x", 3);
System.out.println(m.size() + " " + m.get("x"));
```

- a) 3 1
- b) 3 3
- c) 2 1
- d) 2 3

**26.** An `ArrayList` is structurally modified with `list.remove()` while a for-each loop is iterating over it. Its fail-fast iterator then throws:
- a) ConcurrentModificationException
- b) IllegalStateException
- c) ArrayIndexOutOfBoundsException
- d) UnsupportedOperationException

**27.** Which interface, with the method `compare(T a, T b)`, lets you define several different sort orders **outside** the class being sorted?
- a) Comparable
- b) Iterable
- c) Comparator
- d) Cloneable

**28.** What is the output?

```java
PriorityQueue<Integer> pq = new PriorityQueue<>();
pq.add(30);
pq.add(10);
pq.add(20);
System.out.println(pq.poll() + " " + pq.poll());
```

- a) 30 10
- b) 10 20
- c) 30 20
- d) 20 10

**29.** What happens when a program calls `t.run()` instead of `t.start()` on a `Thread` object?
- a) A new thread is created and `run()` executes in it
- b) Compile error
- c) IllegalThreadStateException
- d) `run()` executes in the current thread; no new thread is created

**30.** Why is implementing `Runnable` usually preferred to extending `Thread`?
- a) Runnable threads run faster
- b) Java has single class inheritance, so the class can still extend another class
- c) Only Runnable threads can be synchronized
- d) Extending Thread is deprecated

**31.** `start()` is called twice on the same `Thread` object. What happens?
- a) IllegalThreadStateException
- b) Two threads run the same task
- c) The second call is silently ignored
- d) Compile error

**32.** Which statement is TRUE?
- a) `sleep()` releases the lock the thread holds
- b) `wait()` is a method of the `Thread` class
- c) `wait()` releases the lock and must be called inside a synchronized block or method
- d) `sleep()` must be called inside a synchronized block

**33.** A thread is waiting to enter a `synchronized` method whose lock another thread holds. Its state is:
- a) WAITING
- b) BLOCKED
- c) TIMED_WAITING
- d) NEW

**34.** Declaring a shared counter `volatile` guarantees:
- a) That `count++` is atomic
- b) That only one thread can access it
- c) Nothing; volatile is ignored by the JVM
- d) That a write by one thread is visible to other threads, but not that `count++` is atomic

**35.** How does `Callable` differ from `Runnable`?
- a) `Callable` cannot be run in a thread pool
- b) `Runnable.run()` returns a value
- c) `Callable.call()` returns a value and can throw checked exceptions
- d) There is no difference

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Bytecode runs on the JVM |
| 2 | c | Each OS needs its own JVM; the bytecode is the same everywhere |
| 3 | d | JDK ⊃ JRE ⊃ JVM |
| 4 | a | Just-In-Time compilation of "hot" code |
| 5 | c | Local references live in the stack frame; objects live on the heap |
| 6 | b | The first object is still reachable through `c` (and now `b`); the second object lost its only reference when `b = c` |
| 7 | d | It is only a request |
| 8 | c | G1 became the default in Java 9 |
| 9 | a | Bootstrap loads core classes; the application loader loads your classpath |
| 10 | d | Strings are immutable and the results were never assigned |
| 11 | b | Literals share the pooled object; `new` makes a separate one; contents are equal |
| 12 | c | StringBuffer is synchronized; StringBuilder is not; String is immutable |
| 13 | a | Integers −128 to 127 are cached; 200 creates two objects |
| 14 | d | One pooled literal plus one heap object |
| 15 | b | Equal objects must have equal hash codes; otherwise HashSet uses different buckets |
| 16 | c | The array is changed through the copied reference; the int copy doesn't affect `num` |
| 17 | b | Default `toString()` = `getClass().getName() + "@" + Integer.toHexString(hashCode())` |
| 18 | a | Unboxing null calls `amount.intValue()` on null |
| 19 | d | `sleep()` is a static method of Thread |
| 20 | c | Map is a separate hierarchy of key–value pairs |
| 21 | a | Array-backed: O(1) get |
| 22 | d | Sets ignore duplicates |
| 23 | b | TreeMap is a red-black tree sorted by key |
| 24 | c | Not synchronized, no order |
| 25 | d | A second `put` with the same key replaces the value |
| 26 | a | Fail-fast iterators detect the change. (Removing the second-to-last element is a known exception: the loop ends first) |
| 27 | c | Comparable gives one natural order via `compareTo` inside the class |
| 28 | b | Min-heap: smallest first |
| 29 | d | `run()` is then an ordinary method call |
| 30 | b | Extending Thread uses up the only parent class |
| 31 | a | A thread can be started only once |
| 32 | c | `wait` is in Object, releases the lock; `sleep` keeps it |
| 33 | b | BLOCKED = waiting for a monitor lock |
| 34 | d | Visibility only; use AtomicInteger or synchronized for atomic updates |
| 35 | c | `call()` returns V and declares `throws Exception` |

</details>
