# 14. JDK, JRE, JVM and Garbage Collection

## Understand first

### How a Java program runs

```
Bank.java --javac--> Bank.class (bytecode) --JVM--> machine code on this CPU
```

1. **`javac`** (the compiler) turns source code `.java` into **bytecode** `.class`. Bytecode is not machine code for any real CPU; it is the instruction set of the JVM.
2. The **JVM** loads the `.class` file, checks it, and runs it: first by **interpreting** the bytecode, then compiling frequently used parts ("hot spots") to native machine code with the **JIT** (Just-In-Time) compiler.

Because every platform has its own JVM that understands the same bytecode, the same `.class` file runs on Windows, Linux and macOS: **"Write Once, Run Anywhere" (WORA)**. **Java is platform-independent; the JVM is platform-dependent.**

Java is therefore both compiled (to bytecode) and interpreted/JIT-compiled (by the JVM).

### JDK vs JRE vs JVM

```
JDK = JRE + development tools (javac, java, javadoc, jar, jdb, javap)
JRE = JVM + core class libraries (java.lang, java.util, ...)
JVM = the engine that loads, verifies and executes bytecode
```

| | Contains | Who needs it |
|---|---|---|
| **JDK** (Java Development Kit) | JRE + compiler and tools | Developers (to write and compile) |
| **JRE** (Java Runtime Environment) | JVM + libraries | Users (to run Java programs) |
| **JVM** (Java Virtual Machine) | Class loader, memory areas, execution engine | Runs bytecode |

Since Java 11, Oracle ships no separate JRE download; you use the JDK or build a custom runtime with `jlink`. The concept is still asked.

### Inside the JVM

**Class loader subsystem** loads classes when first needed:
- **Loading:** the **bootstrap** loader (core classes like `java.lang.String`), then the **platform/extension** loader, then the **application (system)** loader (your classpath). Each loader asks its parent first (**delegation model**).
- **Linking:** **verify** (the **bytecode verifier** checks the code is safe and valid), **prepare** (allocate static variables with default values), **resolve** (symbolic references → real addresses).
- **Initialization:** static variables get their real values and static blocks run.

**Runtime data areas (memory):**

| Area | Per | Holds |
|---|---|---|
| **Heap** | Shared by all threads | **All objects** and arrays; managed by the garbage collector |
| **Stack** (JVM stack) | Each thread | One **frame** per method call: local variables, parameters, partial results, return address |
| **Method area** (Metaspace since Java 8) | Shared | Class-level data: class structure, method code, constant pool |
| **PC register** | Each thread | Address of the current bytecode instruction |
| **Native method stack** | Each thread | For native (C/C++) methods called through JNI |

- `Account a = new Account();`: the reference `a` is a local variable on the **stack**; the object is on the **heap**.
- Too-deep recursion fills the stack → **`StackOverflowError`**. Too many live objects fill the heap → **`OutOfMemoryError`**.
- Java 8 replaced **PermGen** (fixed size, inside the heap) with **Metaspace** (native memory, grows as needed).

**Execution engine:** interpreter + **JIT compiler** + **garbage collector**.

### Garbage collection (GC)

The **garbage collector** automatically frees heap memory used by objects that the program can no longer reach. There is no `delete` or `free()` in Java, so there are no dangling pointers and fewer leaks.

An object becomes **eligible for GC** when no live reference can reach it. **GC roots** are local variables on stacks, static variables and active threads; anything not reachable from a root is garbage.

Ways an object becomes unreachable:
1. **Nulling the reference:** `acc = null;`
2. **Reassigning the reference:** `acc = new Account();` (the old object is unreachable).
3. **Object created inside a method**, once the method returns (its local reference is gone).
4. **Island of isolation:** objects that refer only to each other but are not reachable from any root.

```java
Account a = new Account();
Account b = new Account();
a = b;
b = null;
```

After this, **1** object is eligible: the first one (nothing refers to it). The second is still reachable through `a`.

- `System.gc()` or `Runtime.getRuntime().gc()` only **requests** GC; the JVM may ignore it.
- `finalize()` was called before collection; unreliable and deprecated (note 02).
- Memory leaks are still possible in Java: objects kept reachable by mistake (for example in a static `List` that is never cleared).

**How it works:**
- **Mark and sweep:** mark everything reachable from the roots; sweep (free) the rest. **Mark-compact** also slides live objects together to remove fragmentation. **Copying** collectors copy live objects to an empty area.
- Java uses **tracing** (reachability). **Reference counting** (used by Python, along with a cycle detector) frees an object when its count reaches 0, but cannot free cycles by itself.
- **Generational heap:** most objects die young.
  - **Young generation:** **Eden** (new objects) + two **Survivor** spaces (S0, S1). Collected often by a fast **minor GC**.
  - **Old (tenured) generation:** objects that survived several minor GCs are **promoted** here. Collected by a **major/full GC**, which is slower.
- **Stop-the-world:** application threads pause during some GC phases.
- **Collectors:** Serial, Parallel (throughput), CMS (removed in Java 14), **G1** (**default since Java 9**), ZGC and Shenandoah (very short pauses).

**Reference types** (`java.lang.ref`): **strong** (normal; never collected while reachable), **soft** (collected only when memory is low; caches), **weak** (collected at next GC; `WeakHashMap`), **phantom** (for clean-up after collection).

## Revision sheet

| Item | Remember |
|---|---|
| `javac` produces | Bytecode (`.class`) |
| Bytecode runs on | JVM |
| WORA | Bytecode is the same everywhere; each OS has its own JVM |
| Platform-dependent part | JVM (and JRE, JDK) |
| JDK = | JRE + tools (javac, javadoc, jar, jdb) |
| JRE = | JVM + libraries |
| JIT | Compiles hot bytecode to native code at run time |
| Class loaders | Bootstrap → platform (extension) → application; parent delegation |
| Bytecode verifier | Linking step; safety check |
| Objects live in | Heap (shared) |
| Locals and references live in | Stack (per thread) |
| Class metadata | Method area / Metaspace (Java 8+, replaced PermGen) |
| Errors | Stack full → StackOverflowError; heap full → OutOfMemoryError |
| GC eligible | Unreachable from GC roots |
| `System.gc()` | Only a request |
| Young / old generation | Eden + survivors, minor GC / tenured, major GC |
| Default collector | G1 (Java 9+) |
| Weak vs soft reference | Next GC / only when memory is low |

## Self-check (without looking)

- [ ] Draw JDK ⊃ JRE ⊃ JVM and list what each adds.
- [ ] Why is Java platform-independent while the JVM is not?
- [ ] What is the JIT compiler for?
- [ ] Name the 5 JVM memory areas; which are per thread?
- [ ] Give 4 ways an object becomes eligible for GC.
- [ ] Count the eligible objects in the `a = b; b = null;` example.
- [ ] Explain the young and old generations.

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 1–9
- [ ] Written: [written-01](../written/written-01.md) Q13

---

[← Generics and Templates](13-generics-templates.md) · [Index](../README.md) · [String, Wrapper Classes, Object Class →](15-string-wrapper-object.md)
