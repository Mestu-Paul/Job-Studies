# 17. Java Threads

The OS side of threads (what a thread shares, user vs kernel threads, mutex, semaphore, deadlock) is in the OS notes: [05 Thread](../../04-Operating-System-Linux/notes/05-thread.md) and [08 Synchronization](../../04-Operating-System-Linux/notes/08-synchronization.md). This note covers how Java does it.

## Understand first

### Creating a thread

**1. Extend `Thread`** and override `run()`:

```java
class Printer extends Thread {
    public void run() { System.out.println("Printing statement"); }
}
new Printer().start();
```

**2. Implement `Runnable`** and pass it to a `Thread` (preferred):

```java
Runnable job = () -> System.out.println("Sending SMS");
Thread t = new Thread(job);
t.start();
```

Why `Runnable` is preferred: Java has single class inheritance, so extending `Thread` uses up the one parent; `Runnable` separates the **task** from the **thread** and works with thread pools.

**3. Implement `Callable<V>`** with an `ExecutorService`: unlike `run()`, `call()` **returns a value** and **can throw checked exceptions**. The result comes back as a **`Future`**.

```java
ExecutorService pool = Executors.newFixedThreadPool(4);
Future<Double> result = pool.submit(() -> computeInterest());
double interest = result.get();
pool.shutdown();
```

`result.get()` waits until the task finishes.

### `start()` vs `run()`

- **`start()`** creates a **new thread**, which then calls `run()`.
- Calling **`run()` directly** is an ordinary method call: it runs in the **current** thread, no new thread.
- Calling `start()` **twice** on the same Thread throws **`IllegalThreadStateException`**.

### Thread states (`Thread.State`)

| State | Meaning |
|---|---|
| **NEW** | Created, `start()` not yet called |
| **RUNNABLE** | Running or ready to run (Java does not separate the two) |
| **BLOCKED** | Waiting to enter a `synchronized` block whose lock another thread holds |
| **WAITING** | Waiting with no time limit: `wait()`, `join()` |
| **TIMED_WAITING** | Waiting with a time limit: `sleep(ms)`, `wait(ms)`, `join(ms)` |
| **TERMINATED** | `run()` has finished |

### Useful methods

| Method | Does |
|---|---|
| `Thread.sleep(ms)` | Pauses the current thread; **keeps any locks** it holds |
| `t.join()` | Current thread waits until `t` finishes |
| `Thread.yield()` | Hint that the current thread is willing to give up the CPU |
| `t.setPriority(n)` | 1 (`MIN_PRIORITY`) to 10 (`MAX_PRIORITY`), default **5** (`NORM_PRIORITY`); only a hint to the scheduler |
| `t.setDaemon(true)` | Makes a **daemon** (background) thread; must be called before `start()`. The JVM exits when only daemon threads remain (the GC runs as a daemon) |
| `t.interrupt()` | Asks the thread to stop; a sleeping/waiting thread gets `InterruptedException` |

### Synchronization

When threads share data, a **race condition** can occur: the result depends on timing. `count++` is not atomic (read, add, write), so two threads can lose an update.

```java
class Account {
    private double balance;

    public synchronized void deposit(double amount) {
        balance += amount;
    }
}
```

- Every Java object has an **intrinsic lock** (a **monitor**). A **`synchronized`** instance method locks **`this`**; only one thread at a time can be inside any synchronized method of the same object.
- A **`static synchronized`** method locks the **Class object** (`Account.class`).
- A **synchronized block** locks a chosen object for a smaller section: `synchronized (lock) { ... }`.
- Java locks are **reentrant**: a thread that holds a lock can enter another block guarded by the same lock.
- **`volatile`** makes a variable's writes **visible** to all threads at once (no stale cached copy), but does **not** make `count++` atomic.
- **Atomic classes** (`AtomicInteger.incrementAndGet()`) give lock-free atomic updates.
- `java.util.concurrent.locks.ReentrantLock`: an explicit lock with `lock()`/`unlock()`, `tryLock()` and fairness options.
- **Deadlock:** two threads each hold one lock and wait for the other's. Avoid by always taking locks in the **same order**.

### wait, notify, notifyAll

Used for coordination (producer–consumer):
- Methods of **`Object`**, not `Thread`.
- Must be called **inside a synchronized** block/method on the same object, otherwise **`IllegalMonitorStateException`**.
- `wait()` **releases the lock** and sleeps until notified. `notify()` wakes **one** waiting thread; `notifyAll()` wakes **all**.
- Call `wait()` inside a `while` loop that re-checks the condition (spurious wake-ups).

### sleep vs wait

| | `sleep()` | `wait()` |
|---|---|---|
| Class | `Thread` (static) | `Object` |
| Lock | **Keeps** the lock | **Releases** the lock |
| Called from | Anywhere | Only inside `synchronized` |
| Wakes up | After the time, or interrupt | `notify()`/`notifyAll()`, time-out, or interrupt |
| Use | Pause | Wait for a condition |

### Thread pools

Creating a thread per task is costly. An **`ExecutorService`** keeps a pool of reusable threads: `Executors.newFixedThreadPool(n)`, `newCachedThreadPool()`, `newSingleThreadExecutor()`, `newScheduledThreadPool(n)`. Java 21 added **virtual threads** (very lightweight threads managed by the JVM).

Thread-safe collections: `ConcurrentHashMap`, `CopyOnWriteArrayList`, `BlockingQueue` (for producer–consumer).

C++11 has `std::thread`, `std::mutex`, `std::lock_guard`, `std::atomic`.

## Revision sheet

| Item | Remember |
|---|---|
| Two basic ways | Extend `Thread` / implement `Runnable` (preferred) |
| Callable vs Runnable | `call()` returns a value and can throw checked exceptions; `run()` neither |
| Result of Callable | `Future` |
| `run()` directly | No new thread |
| `start()` twice | IllegalThreadStateException |
| 6 states | NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED |
| Priority range | 1–10, default 5 |
| Daemon | Background; JVM doesn't wait for it; `setDaemon` before start |
| synchronized method locks | `this` (static: the Class object) |
| volatile | Visibility, not atomicity |
| wait/notify belong to | `Object`; call inside synchronized |
| sleep vs wait | Keeps lock / releases lock |
| wait outside synchronized | IllegalMonitorStateException |
| Thread pool | ExecutorService |

## Self-check (without looking)

- [ ] Give 3 ways to create a thread; why is Runnable preferred over extending Thread?
- [ ] What happens if you call `run()` instead of `start()`?
- [ ] Name the 6 Java thread states.
- [ ] What does `synchronized` lock in an instance method? In a static one?
- [ ] Does `volatile` make `count++` safe?
- [ ] sleep vs wait: 4 differences.
- [ ] Callable vs Runnable.

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 29–35
- [ ] Written: [written-01](../written/written-01.md) Q16

---

[← Java Collections](16-java-collections.md) · [Index](../README.md) · [SOLID and Design Principles →](18-solid-design-principles.md)
