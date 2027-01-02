# 12. Exception Handling

## Understand first

An **exception** is an event during execution that breaks the normal flow: dividing by zero, a missing file, a null reference. **Exception handling** lets the program catch it and respond, instead of crashing, and keeps error-handling code apart from normal code.

### Java hierarchy

```
                Throwable
               /         \
           Error          Exception
   (OutOfMemoryError,     /        \
    StackOverflowError) IOException  RuntimeException
                        SQLException   (NullPointerException,
                        ...            ArithmeticException, ...)
```

- **`Throwable`** is the root. Only Throwable objects can be thrown.
- **`Error`**: serious problems in the JVM/environment the program should not try to handle: `OutOfMemoryError`, `StackOverflowError` (deep/infinite recursion), `VirtualMachineError`.
- **`Exception`**: problems a program can handle.

### Checked vs unchecked

| | Checked | Unchecked |
|---|---|---|
| Which | `Exception` and its subclasses **except** `RuntimeException` | `RuntimeException` and its subclasses, plus all `Error`s |
| Checked by | **Compiler**: must be caught or declared with `throws`, else compile error | Not checked at compile time |
| Cause | Outside the program's control (file, network, database) | Usually a programming bug |
| Examples | `IOException`, `FileNotFoundException`, `SQLException`, `ClassNotFoundException`, `InterruptedException`, `CloneNotSupportedException` | `NullPointerException`, `ArithmeticException` (integer ÷ 0), `ArrayIndexOutOfBoundsException`, `ClassCastException`, `IllegalArgumentException`, `NumberFormatException`, `IllegalStateException`, `ConcurrentModificationException` |

`NumberFormatException` (`Integer.parseInt("abc")`) is a subclass of `IllegalArgumentException`. Floating-point division by zero gives `Infinity` or `NaN`, **no exception**.

### try, catch, finally

```java
try {
    int result = 100 / divisor;
    System.out.println(result);
} catch (ArithmeticException e) {
    System.out.println("Cannot divide by zero");
} finally {
    System.out.println("Done");
}
```

- **`try`**: code that may throw.
- **`catch`**: handles a matching exception type. Several catch blocks can follow one try; the **first matching** one runs.
- **Order matters:** a catch for a **subclass must come before** its superclass. `catch (Exception e)` before `catch (IOException e)` makes the second one unreachable → **compile error**.
- **Multi-catch** (Java 7): `catch (IOException | SQLException e)`. The types must not be parent and child of each other; `e` is implicitly final.
- **`finally`**: **always runs**, whether an exception occurred or not, and even if the try or catch block executes `return`. Used for clean-up (closing files and connections).
  - It does **not** run if the JVM stops: `System.exit()`, a JVM crash or the thread being killed.
  - If `finally` itself has a `return`, it **overrides** the return value (and swallows any exception) from try/catch. Avoid it.
- A `try` must be followed by at least one `catch` **or** a `finally` (or be a try-with-resources).

### throw vs throws

| `throw` | `throws` |
|---|---|
| Inside a method body | In the method header |
| Actually raises **one** exception object | **Declares** exceptions the method might throw |
| `throw new IllegalArgumentException("Negative");` | `void read() throws IOException, SQLException` |
| Followed by an instance | Followed by class names |

### Custom exception

```java
class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(String message) { super(message); }
}

void withdraw(double amount) throws InsufficientBalanceException {
    if (amount > balance) {
        throw new InsufficientBalanceException("Balance too low");
    }
    balance -= amount;
}
```

- Extend **`Exception`** for a checked exception; extend **`RuntimeException`** for an unchecked one.
- `e.getMessage()` returns the message; `e.printStackTrace()` prints the call stack.
- **Exception chaining:** wrap a low-level cause in a higher-level exception: `throw new ServiceException("Transfer failed", e);` and read it back with `getCause()`.

### try-with-resources (Java 7)

```java
try (BufferedReader reader = new BufferedReader(new FileReader("ledger.txt"))) {
    System.out.println(reader.readLine());
} catch (IOException e) {
    System.out.println("Read failed");
}
```

Any resource whose class implements **`AutoCloseable`** (or `Closeable`) is **closed automatically** at the end, even on an exception, in reverse order of opening. No `finally` needed.

### Propagation

If a method does not catch an exception, it passes **up the call stack** to its caller, and so on. If nobody catches it, the thread ends and the JVM prints the stack trace. While the stack unwinds, `finally` blocks on the way run.

### C++ exceptions

- `try { ... } catch (const std::exception& e) { ... }`; `throw` can throw **any type** (an int, a string, an object).
- `catch (...)` catches **everything** (catch-all); it must be the last catch.
- **No `finally`** in C++. Clean-up is done by **destructors** through **RAII** (Resource Acquisition Is Initialization): during **stack unwinding**, the destructors of all local objects run.
- `std::exception` is the standard base class; `what()` returns the message. Subclasses: `std::runtime_error`, `std::logic_error`, `std::bad_alloc` (failed `new`), `std::out_of_range`, `std::bad_cast`.
- An uncaught exception calls `std::terminate()`. `noexcept` marks a function that promises not to throw.
- C++ has no checked exceptions.

Python: `try` / `except` / `else` (runs if no exception) / `finally`, and `raise`.

## Revision sheet

| Item | Remember |
|---|---|
| Root class | `Throwable` → `Error`, `Exception` |
| Unchecked | `RuntimeException` subclasses + `Error` |
| Checked | Other `Exception` subclasses; compiler forces catch or `throws` |
| Integer ÷ 0 / float ÷ 0 | `ArithmeticException` / `Infinity` |
| Deep recursion | `StackOverflowError` |
| Catch order | Subclass before superclass, else compile error |
| finally | Always runs, except `System.exit()` / JVM crash |
| return in finally | Overrides try/catch return |
| try needs | catch or finally (or resources) |
| throw / throws | Raise one / declare in header |
| Custom checked / unchecked | extends `Exception` / `RuntimeException` |
| try-with-resources | Java 7; `AutoCloseable`; auto close |
| C++ catch-all | `catch (...)` |
| C++ finally | None; RAII + destructors during stack unwinding |

## Self-check (without looking)

- [ ] Draw the Java exception hierarchy with 3 examples under each branch.
- [ ] Checked vs unchecked: who checks, and give 4 examples of each.
- [ ] When does `finally` not run?
- [ ] What does a method return if both try and finally have `return`?
- [ ] throw vs throws.
- [ ] Write a custom `InsufficientBalanceException` and use it.
- [ ] How does C++ clean up without `finally`?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 19–28
- [ ] Written: [written-01](../written/written-01.md) Q11

---

[← Copy, Friend, Operator Overloading](11-copy-friend-operator-overloading.md) · [Index](../README.md) · [Generics and Templates →](13-generics-templates.md)
