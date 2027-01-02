# Object-Oriented Programming — Written Practice 02 (code, output and design)

15 questions, **10 marks** each. [Written-01](written-01.md) asked for theory. This set asks you to **do** something: find the output, find the errors, write a class, or draw a design. Bangladesh Bank written papers ask this kind of question: "here is some Java code, which methods are overloaded, overridden and hidden?" (AP 2023), or "write an overdraft account class" (AP 2019).

**How to practise**
1. Write on paper. 12 minutes the first time, later **8 minutes**.
2. For output questions, write the output line by line **and** one reason per line. The reason earns most of the marks.
3. Then open the answer and mark yourself using the **marking points**. If you score below 7, try again after 3 days.

Every program and output below was compiled and run (Java 21, g++) before it was written here.

**Seen in** shows where the same concept (not the same question) has appeared. "Coaching list" means the coaching centre's top-100 OOP written list; "Bank IT common" means it is common in bank IT exams. **13 of 15 questions (87%)** cover concepts already seen in BB papers or the coaching list.

| Q | Topic | Priority | Seen in | Score 1 | Score 2 |
|---|---|---|---|---|---|
| 1 | Overloaded, overridden and hidden members: find the output | ★★★ | BB AP 2023 | | |
| 2 | Overdraft account that extends a bank account | ★★★ | BB AP 2019 | | |
| 3 | Order of static blocks, instance blocks and constructors; the missing `super(...)` error | ★★★ | Coaching list | | |
| 4 | Abstract class `Loan` with three loan types | ★★★ | Coaching list | | |
| 5 | Interface and polymorphism: fund-transfer channels | ★★★ | Coaching list | | |
| 6 | Encapsulation: fix an insecure ATM card class | ★★★ | Coaching list | | |
| 7 | Custom exceptions: checked or unchecked; a `finally` trace | ★★★ | Coaching list | | |
| 8 | Race condition on one account from two threads | ★★★ | Coaching list | | |
| 9 | Class diagram for a loan system: association, aggregation, composition | ★★★ | BB AP 2023, Coaching list | | |
| 10 | Find the six errors: overriding rules, abstract class, interface constant | ★★ | Coaching list | | |
| 11 | Refactor a design that breaks SOLID (SRP, OCP, ISP, DIP) | ★★ | Coaching list | | |
| 12 | `==` vs `equals()` output; write an immutable class | ★★ | Coaching list | | |
| 13 | Static counter, and Java's pass-by-value of references | ★★ | Coaching list, Bank IT common | | |
| 14 | C++: virtual vs non-virtual, destructor order, object slicing | ★ | Bank IT common | | |
| 15 | ATM with the State pattern | ★ | New (design patterns are rising in 2025–26 MCQs) | | |

---

## Q1. In the code below, name the overloaded, overridden and hidden members. Then give the output with a reason for each line.

```java
class Account {
    String type = "Account";
    static String bankName() { return "Account.bankName"; }
    double fee(double amount) { return 10; }
    double fee(int count) { return 20; }
    String describe() { return "Account.describe " + type; }
}
class Savings extends Account {
    String type = "Savings";
    static String bankName() { return "Savings.bankName"; }
    @Override
    double fee(double amount) { return 5; }
    String describe() { return "Savings.describe " + type; }
}
public class Main {
    public static void main(String[] args) {
        Account a = new Savings();
        System.out.println(a.type);
        System.out.println(a.bankName());
        System.out.println(a.describe());
        System.out.println(a.fee(100.0));
        System.out.println(a.fee(3));
        System.out.println(((Savings) a).type);
    }
}
```

Part (b): what does each call print?

```java
static void pay(Object o)  { System.out.println("Object"); }
static void pay(String s)  { System.out.println("String"); }
static void fee(long x)    { System.out.println("long"); }
static void fee(Integer x) { System.out.println("Integer"); }
static void fee(int... x)  { System.out.println("varargs"); }

pay(null);
pay((Object) "BB");
fee(5);
fee(5, 6);
```

<details><summary>Answer</summary>

**Classify the members**

| Member | Kind | Why |
|---|---|---|
| `fee(double)` and `fee(int)` in `Account` | **Overloaded** | Same name, different parameter lists, same class |
| `fee(double)` in `Savings` | **Overridden** | Same signature as the parent's instance method |
| `describe()` in `Savings` | **Overridden** | Same signature, instance method (`@Override` is optional) |
| `static bankName()` in `Savings` | **Hidden** (method hiding) | Static methods belong to the class, so they are not overridden |
| field `type` in `Savings` | **Hidden** (field hiding) | Fields are never overridden |

**Rule to remember:** the **object** decides which *overridden instance method* runs (run time). The **reference type** decides *fields, static methods and which overload* (compile time).

**Output**

```
Account
Account.bankName
Savings.describe Savings
5.0
20.0
Savings
```

| Line | Reason |
|---|---|
| `Account` | Field access uses the reference type `Account` |
| `Account.bankName` | Static method: chosen by reference type (method hiding) |
| `Savings.describe Savings` | Overridden: the object is `Savings`. Inside `Savings`, `type` means `Savings.type` |
| `5.0` | The compiler picks `fee(double)`; at run time the overriding version in `Savings` runs |
| `20.0` | The compiler picks `fee(int)`; `Savings` does not override it, so `Account`'s runs |
| `Savings` | After the cast, the reference type is `Savings`, so its field is used |

**Part (b)**

```
String
Object
long
varargs
```

- `pay(null)`: both fit, but `String` is **more specific** than `Object`, so `String` wins.
- `pay((Object) "BB")`: overloading uses the **declared** type, which is now `Object`.
- `fee(5)`: Java tries three phases in order: (1) widening `int → long`, (2) boxing `int → Integer`, (3) varargs. Widening comes first, so `long`.
- `fee(5, 6)`: only varargs accepts two ints.

See [06 overloading](../notes/06-overloading-static-binding.md) and [07 overriding](../notes/07-overriding-dynamic-binding.md).

**Marking points:** correct classification table 3 · six output lines 3 · a reason for each line 2 · part (b) with the widening → boxing → varargs order 2
</details>

## Q2. A bank offers overdraft accounts. Write a Java class `BankAccount` (account number, balance, deposit, withdraw) and a class `OverdraftAccount` that extends it. An overdraft account may go below zero up to a fixed limit, and pays interest on the negative balance. Trace your code for: opening balance 20,000, limit 50,000, withdraw 60,000, then withdraw 15,000, then the interest at 12% a year for 30 days.

<details><summary>Answer</summary>

```java
class BankAccount {
    private final String accountNo;
    protected double balance;

    BankAccount(String accountNo, double openingBalance) {
        this.accountNo = accountNo;
        this.balance = openingBalance;
    }

    public boolean deposit(double amount) {
        if (amount <= 0) return false;
        balance += amount;
        return true;
    }

    public boolean withdraw(double amount) {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }

    public double getBalance() { return balance; }
    public String getAccountNo() { return accountNo; }
}

class OverdraftAccount extends BankAccount {
    private final double overdraftLimit;

    OverdraftAccount(String accountNo, double openingBalance, double overdraftLimit) {
        super(accountNo, openingBalance);
        this.overdraftLimit = overdraftLimit;
    }

    @Override
    public boolean withdraw(double amount) {
        if (amount <= 0 || amount > balance + overdraftLimit) return false;
        balance -= amount;
        return true;
    }

    public double overdraftInterest(double annualRatePercent, int days) {
        if (balance >= 0) return 0;
        return -balance * annualRatePercent / 100 * days / 365;
    }
}
```

**Trace** (`BankAccount acc = new OverdraftAccount("OD-501", 20000, 50000);`)

| Step | Check | Result | Balance |
|---|---|---|---|
| withdraw 60,000 | 60,000 ≤ 20,000 + 50,000 = 70,000 | `true` | −40,000 |
| withdraw 15,000 | 15,000 ≤ −40,000 + 50,000 = 10,000? No | `false` | −40,000 |
| interest | 40,000 × 12/100 × 30/365 | **394.52** | — |

**Points to write:**
- `super(...)` is the first line of the child constructor and sets the inherited fields.
- `withdraw` is **overridden**. Because `acc` has the parent type but holds an `OverdraftAccount`, dynamic dispatch runs the overdraft rule.
- `balance` is `protected` so the child can change it; `accountNo` stays `private` and `final`.
- Each method checks its input (no negative amounts), which is encapsulation.

See [05 inheritance](../notes/05-inheritance.md) and [07 overriding](../notes/07-overriding-dynamic-binding.md).

**Marking points:** base class with private data and checks 3 · subclass with `super(...)` 2 · correct overridden `withdraw` 3 · trace with the 394.52 interest 2
</details>

## Q3. (a) Give the output of the program below and explain the order. (b) If `Savings(String no)` did not call `super(no)`, what would happen, and why?

```java
class Account {
    static { System.out.println("A: Account static block"); }
    { System.out.println("B: Account instance block"); }
    Account(String no) { System.out.println("C: Account(" + no + ")"); }
}
class Savings extends Account {
    static { System.out.println("D: Savings static block"); }
    { System.out.println("E: Savings instance block"); }
    Savings() { this("S-0"); System.out.println("F: Savings()"); }
    Savings(String no) { super(no); System.out.println("G: Savings(" + no + ")"); }
}
public class Main {
    public static void main(String[] args) {
        new Savings();
        System.out.println("---");
        new Savings("S-9");
    }
}
```

<details><summary>Answer</summary>

**(a) Output**

```
A: Account static block
D: Savings static block
B: Account instance block
C: Account(S-0)
E: Savings instance block
G: Savings(S-0)
F: Savings()
---
B: Account instance block
C: Account(S-9)
E: Savings instance block
G: Savings(S-9)
```

**The order:**
1. **Static blocks run once**, when the class is first loaded: parent first (A), then child (D). They do **not** run again for the second object.
2. For every object, the parent part is built first: the parent's instance block (B), then the parent's constructor (C).
3. Then the child's instance block (E), then the **body** of the child constructor.
4. `Savings()` calls `this("S-0")`. That constructor calls `super(...)`, so G prints before F. The instance block runs **only once** per object, in the constructor that calls `super`.

**(b)** It is a **compile error**: "constructor Account in class Account cannot be applied to given types; required: String".
- If a constructor does not start with `this(...)` or `super(...)`, the compiler inserts `super()`.
- `Account` has only `Account(String)`. Because a constructor was written, the compiler gives no default no-argument constructor.
- Fix: call `super(no)`, or add `Account() { }` to the parent.

See [02 constructors](../notes/02-constructor-destructor.md) and [10 static, this, super](../notes/10-static-final-this-super.md).

**Marking points:** static blocks once, parent first 2 · instance block → constructor, parent before child 3 · the `this(...)` chain order (G before F) 2 · part (b) error with reason and fix 3
</details>

## Q4. A commercial bank gives agricultural loans (4% a year), SME loans (11%) and personal loans (13%, plus a 1% processing fee on the principal). Write an abstract class `Loan` with abstract and concrete methods, and the three subclasses. Use simple (flat) interest. Show the total interest, total repayment and monthly instalment for: agri 2,00,000 for 2 years; SME 10,00,000 for 3 years; personal 3,00,000 for 2 years.

<details><summary>Answer</summary>

```java
abstract class Loan {
    protected final String loanId;
    protected final double principal;
    protected final int years;

    Loan(String loanId, double principal, int years) {
        this.loanId = loanId;
        this.principal = principal;
        this.years = years;
    }

    abstract double annualRate();

    double calculateInterest() {
        return principal * annualRate() / 100 * years;
    }

    double calculateTotalRepayment() {
        return principal + calculateInterest();
    }

    double monthlyInstallment() {
        return calculateTotalRepayment() / (years * 12);
    }
}

class AgriLoan extends Loan {
    AgriLoan(String id, double p, int y) { super(id, p, y); }
    double annualRate() { return 4; }
}

class SmeLoan extends Loan {
    SmeLoan(String id, double p, int y) { super(id, p, y); }
    double annualRate() { return 11; }
}

class PersonalLoan extends Loan {
    PersonalLoan(String id, double p, int y) { super(id, p, y); }
    double annualRate() { return 13; }

    @Override
    double calculateTotalRepayment() {
        double processingFee = principal * 0.01;
        return super.calculateTotalRepayment() + processingFee;
    }
}

public class Main {
    public static void main(String[] args) {
        Loan[] loans = {
            new AgriLoan("AG-1", 200000, 2),
            new SmeLoan("SM-1", 1000000, 3),
            new PersonalLoan("PL-1", 300000, 2)
        };
        for (Loan l : loans) {
            System.out.printf("%s interest=%.2f total=%.2f monthly=%.2f%n",
                l.loanId, l.calculateInterest(), l.calculateTotalRepayment(), l.monthlyInstallment());
        }
    }
}
```

**Output**

```
AG-1 interest=16000.00 total=216000.00 monthly=9000.00
SM-1 interest=330000.00 total=1330000.00 monthly=36944.44
PL-1 interest=78000.00 total=381000.00 monthly=15875.00
```

Check, personal loan: interest 3,00,000 × 13% × 2 = 78,000. Fee 3,000. Total 3,81,000 ÷ 24 = 15,875.

**Why an abstract class here (not an interface):**
- All loans **share state** (id, principal, years) and **share code** (interest, instalment). An abstract class can hold both.
- Only the rate differs, so `annualRate()` is abstract. This is the *template method* idea: the parent fixes the steps, the child fills one in.
- `PersonalLoan` overrides `calculateTotalRepayment()` and reuses the parent's version through `super`.
- `new Loan(...)` is not allowed; the array holds subclass objects through the parent type (polymorphism).

See [09 abstract class and interface](../notes/09-abstract-class-interface.md).

**Marking points:** abstract class with fields, constructor, abstract method 3 · three subclasses 3 · override with `super` for the fee 2 · loop with correct figures 2
</details>

## Q5. A bank app lets a customer send money through RTGS, BEFTN or NPSB. Each channel has its own limit and charge. For this question, assume: RTGS only for Tk 1,00,000 or more, charge Tk 100; BEFTN any amount, charge Tk 20; NPSB up to Tk 2,00,000, charge 0.1% of the amount. Design an interface `TransferChannel`, write the three classes, and write a method that picks the cheapest allowed channel. Show the result for Tk 15,000, Tk 1,50,000 and Tk 5,00,000. Why is this design better than one method full of `if (channel == "RTGS")`?

<details><summary>Answer</summary>

```java
interface TransferChannel {
    String name();
    boolean allows(double amount);
    double charge(double amount);
}

class Rtgs implements TransferChannel {
    public String name() { return "RTGS"; }
    public boolean allows(double amount) { return amount >= 100000; }
    public double charge(double amount) { return 100; }
}

class Beftn implements TransferChannel {
    public String name() { return "BEFTN"; }
    public boolean allows(double amount) { return amount > 0; }
    public double charge(double amount) { return 20; }
}

class Npsb implements TransferChannel {
    public String name() { return "NPSB"; }
    public boolean allows(double amount) { return amount > 0 && amount <= 200000; }
    public double charge(double amount) { return amount * 0.001; }
}

public class Main {
    static TransferChannel cheapest(TransferChannel[] channels, double amount) {
        TransferChannel best = null;
        for (TransferChannel c : channels) {
            if (!c.allows(amount)) continue;
            if (best == null || c.charge(amount) < best.charge(amount)) best = c;
        }
        return best;
    }

    public static void main(String[] args) {
        TransferChannel[] channels = { new Rtgs(), new Beftn(), new Npsb() };
        for (double amt : new double[] { 15000, 150000, 500000 }) {
            System.out.println(amt + " -> " + cheapest(channels, amt).name());
        }
    }
}
```

**Results**

| Amount | RTGS | BEFTN | NPSB | Cheapest |
|---|---|---|---|---|
| 15,000 | not allowed | 20 | 15 | **NPSB** |
| 1,50,000 | 100 | 20 | 150 | **BEFTN** |
| 5,00,000 | 100 | 20 | not allowed | **BEFTN** |

**Why the interface design is better:**
- **Polymorphism:** `cheapest()` calls `c.charge()` without knowing the class. Each object runs its own version.
- **Open/closed principle:** to add a new channel (say, a new instant-payment system), write one new class. `cheapest()` does not change. With an `if` chain you would edit tested code every time.
- **Loose coupling:** the caller depends on the interface, not on concrete classes, so a channel can be tested or replaced alone.
- An interface suits this case because the channels share **no state or code**, only a contract.

See [09 abstract class and interface](../notes/09-abstract-class-interface.md) and [18 SOLID](../notes/18-solid-design-principles.md).

**Marking points:** interface 2 · three classes 3 · loop/cheapest method 2 · result table 1 · why better than `if` chains 2
</details>

## Q6. The class below is used by an ATM. List the encapsulation problems, then rewrite it so that the PIN is never readable, a wrong PIN three times blocks the card, and a withdrawal needs the right PIN and enough balance.

```java
public class AtmCard {
    public String cardNo;
    public int pin;
    public double balance;

    public void withdraw(double amount) {
        balance -= amount;
    }
}
```

<details><summary>Answer</summary>

**Problems**
1. `pin` is public: any code can read it or set it (`card.pin = 0`).
2. `balance` is public: any code can set `card.balance = 1e9`.
3. `withdraw` checks nothing: no PIN, a negative amount adds money, and there is no balance check.
4. The full `cardNo` is exposed, though receipts and screens should show only the last 4 digits.
5. No limit on wrong PIN tries, so a thief can guess all 10,000 PINs.

**Rewritten class**

```java
class AtmCard {
    private static final int MAX_TRIES = 3;
    private final String cardNo;
    private int pin;
    private double balance;
    private int wrongTries = 0;
    private boolean blocked = false;

    AtmCard(String cardNo, int pin, double openingBalance) {
        this.cardNo = cardNo;
        this.pin = pin;
        this.balance = openingBalance;
    }

    private boolean verifyPin(int enteredPin) {
        if (blocked) return false;
        if (enteredPin == pin) { wrongTries = 0; return true; }
        wrongTries++;
        if (wrongTries >= MAX_TRIES) blocked = true;
        return false;
    }

    public boolean withdraw(int enteredPin, double amount) {
        if (!verifyPin(enteredPin)) return false;
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }

    public boolean changePin(int oldPin, int newPin) {
        if (!verifyPin(oldPin) || newPin < 1000 || newPin > 9999) return false;
        pin = newPin;
        return true;
    }

    public double getBalance(int enteredPin) {
        return verifyPin(enteredPin) ? balance : -1;
    }

    public String getMaskedCardNo() {
        return "**** **** **** " + cardNo.substring(cardNo.length() - 4);
    }

    public boolean isBlocked() { return blocked; }
}
```

**Test run** (PIN 2468, balance 10,000): withdraw 3,000 with the right PIN → `true`. Three wrong PINs → `false`, `false`, `false`, and the card is now blocked. Even the right PIN then returns `false`. The masked number prints as `**** **** **** 4444`.

**Points to write:**
- All data is `private`. There is **no getter for the PIN**; it can only be *checked* or *changed* through methods that verify it.
- `verifyPin` is `private`: a helper the outside world does not need.
- State changes happen only through methods that keep the rules (invariants): balance never negative, card blocked after 3 tries.
- This is **data hiding**: the object protects its own state. (In a real bank the PIN is never stored in plain form; it is checked by a hardware security module. Mention this for an extra point.)

See [03 encapsulation and abstraction](../notes/03-pillars-encapsulation-abstraction.md) and [04 access modifiers](../notes/04-access-modifiers.md).

**Marking points:** list of at least 4 problems 3 · private fields, no PIN getter 2 · 3-try block logic 2 · validated withdraw 2 · masked card number or HSM note 1
</details>

## Q7. (a) A bank system needs two exceptions: one when the balance is too low for a withdrawal, and one when an account number is not 13 digits. Which should be checked and which unchecked? Write both and use them. (b) Give the output of the code below.

```java
static int withdraw(int balance, int amount) {
    try {
        if (amount > balance) throw new IllegalArgumentException("Insufficient");
        balance -= amount;
        return balance;
    } catch (IllegalArgumentException ex) {
        System.out.println("catch: " + ex.getMessage());
        return -1;
    } finally {
        System.out.println("finally: " + balance);
        balance = 0;
    }
}
static int tricky() {
    try {
        return 1;
    } finally {
        return 2;
    }
}
// in main:
System.out.println(withdraw(1000, 300));
System.out.println(withdraw(1000, 3000));
System.out.println(tricky());
```

<details><summary>Answer</summary>

**(a) The choice**

| Exception | Type | Why |
|---|---|---|
| `InsufficientBalanceException` | **Checked** (extends `Exception`) | A normal business case that the caller **must** handle, e.g. show "insufficient balance" and print a receipt. The compiler forces a `try-catch` or `throws`. |
| `InvalidAccountNumberException` | **Unchecked** (extends `RuntimeException`) | A programming or input-validation error. It should be prevented before the call, so callers are not forced to catch it everywhere. |

```java
class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(double needed, double available) {
        super("Need " + needed + " but only " + available + " available");
    }
}

class InvalidAccountNumberException extends RuntimeException {
    InvalidAccountNumberException(String accNo) {
        super("Invalid account number: " + accNo);
    }
}

class Account {
    private final String accountNo;
    private double balance;

    Account(String accountNo, double balance) {
        if (accountNo == null || !accountNo.matches("\\d{13}"))
            throw new InvalidAccountNumberException(accountNo);
        this.accountNo = accountNo;
        this.balance = balance;
    }

    void withdraw(double amount) throws InsufficientBalanceException {
        if (amount > balance) throw new InsufficientBalanceException(amount, balance);
        balance -= amount;
    }
}

// use
try {
    Account acc = new Account("1234567890123", 5000);
    acc.withdraw(2000);
    acc.withdraw(4000);
    System.out.println("not printed");
} catch (InsufficientBalanceException e) {
    System.out.println("Declined: " + e.getMessage());
} finally {
    System.out.println("Receipt printed");
}
```

Output of the use: `Declined: Need 4000.0 but only 3000.0 available`, then `Receipt printed`. `new Account("12AB", 100)` throws `Invalid account number: 12AB` without any `throws` clause.

**(b) Output**

```
finally: 700
700
catch: Insufficient
finally: 1000
-1
2
```

- Call 1: `return balance` saves the value **700** first, then `finally` runs. Setting `balance = 0` in `finally` does **not** change the saved return value.
- Call 2: the exception jumps to `catch`, which prints and saves −1. `finally` prints 1000, because `balance` was never reduced.
- `tricky()`: a `return` inside `finally` **replaces** the `try`'s return, so 2. (It would also swallow an exception, so never return from `finally`.)

See [12 exception handling](../notes/12-exception-handling.md).

**Marking points:** checked vs unchecked choice with reasons 3 · both classes and `throw`/`throws` use 3 · output of (b) 2 · the "return value saved before finally" reason 2
</details>

## Q8. A customer's joint account has Tk 10,000. At the same moment, one holder withdraws Tk 7,000 at an ATM and the other withdraws Tk 7,000 in the app. Both succeed and the balance becomes −4,000. Explain why with code, and fix it.

<details><summary>Answer</summary>

**Why it happens: a race condition.** Withdraw is a *check-then-act* sequence: (1) read the balance, (2) check `amount <= balance`, (3) write the new balance. The two threads interleave:

| Time | ATM thread | App thread | Balance |
|---|---|---|---|
| t1 | reads 10,000; 7,000 ≤ 10,000 ✓ | | 10,000 |
| t2 | | reads 10,000; 7,000 ≤ 10,000 ✓ | 10,000 |
| t3 | writes 3,000 | | 3,000 |
| t4 | | writes 3,000 − 7,000 | **−4,000** |

Both passed the check before either one wrote. The shared balance is the **critical section**.

**Fixed code**

```java
class SharedAccount {
    private double balance = 10000;

    public synchronized boolean withdraw(String who, double amount) {
        if (amount > balance) {
            System.out.println(who + " declined");
            return false;
        }
        try { Thread.sleep(50); } catch (InterruptedException e) { }
        balance -= amount;
        System.out.println(who + " got " + amount);
        return true;
    }

    public synchronized double getBalance() { return balance; }
}

public class Main {
    public static void main(String[] args) throws InterruptedException {
        SharedAccount acc = new SharedAccount();
        Thread atm = new Thread(() -> acc.withdraw("ATM", 7000));
        Thread app = new Thread(() -> acc.withdraw("App", 7000));
        atm.start();
        app.start();
        atm.join();
        app.join();
        System.out.println("Final balance: " + acc.getBalance());
    }
}
```

The `sleep(50)` only widens the gap so the problem is easy to see. **Without** `synchronized`, every test run printed both "got 7000.0" lines and `Final balance: -4000.0`. **With** it:

```
ATM got 7000.0
App declined
Final balance: 3000.0
```

(Which thread wins can change from run to run; only one of them succeeds.)

**Points to write:**
- `synchronized` on an instance method locks **this object**. Only one thread at a time can run any synchronized method of the same account, so check and write become one **atomic** step.
- `start()` creates a new thread; calling `run()` directly would run both one after another on the main thread and hide the bug.
- `join()` makes `main` wait for both threads before printing.
- In a real bank the database does the same thing with row locks or `SELECT ... FOR UPDATE` inside a transaction.

See [17 Java threads](../notes/17-java-threads.md).

**Marking points:** race condition explained with interleaving 3 · synchronized code 3 · output before and after 2 · why `start()`/`join()`, DB lock note 2
</details>

## Q9. Draw a class diagram for a bank's loan system with these facts. A bank has branches; if the bank closes, its branches are gone. A branch serves customers, but a customer still exists if a branch closes. A customer can take many loans; each loan has one borrower. Each loan has an instalment schedule that is created with the loan and dies with it. A loan officer approves loans. `HomeLoan` and `SmeLoan` are kinds of loan. Name each relationship and show multiplicity. Then write Java showing the difference between composition and aggregation.

<details><summary>Answer</summary>

```
┌────────┐ 1      1..* ┌──────────┐ *      * ┌────────────┐
│  Bank  │◆────────────│  Branch  │◇─────────│  Customer  │
└────────┘ composition └──────────┘aggregation└────────────┘
                                                   │ 1
                                      association  │
                                                   │ 0..*
┌─────────────┐ 1   approves   0..* ┌──────────────┴─┐ 1     1..* ┌──────────────┐
│ LoanOfficer │─────────────────────│      Loan      │◆───────────│ Installment  │
└─────────────┘   association       │  {abstract}    │composition └──────────────┘
                                    └────────────────┘
                                          △ inheritance
                                  ┌───────┴────────┐
                             ┌──────────┐     ┌─────────┐
                             │ HomeLoan │     │ SmeLoan │
                             └──────────┘     └─────────┘
```

| Relationship | Kind | Symbol | Reason |
|---|---|---|---|
| Bank – Branch | **Composition** | filled diamond ◆ at Bank | A branch cannot exist without the bank (strong "has-a", same lifetime) |
| Branch – Customer | **Aggregation** | hollow diamond ◇ at Branch | Whole–part, but the customer lives on after the branch closes (weak "has-a") |
| Customer – Loan | **Association** 1 to 0..* | plain line | They use each other; neither owns the other |
| LoanOfficer – Loan | **Association** (approves) | plain line | A "uses" link only |
| Loan – Installment | **Composition** 1 to 1..* | ◆ at Loan | The schedule is created inside the loan and deleted with it |
| HomeLoan, SmeLoan – Loan | **Inheritance** (is-a) | hollow triangle △ at Loan | A home loan *is a* loan |

**Java: composition vs aggregation**

```java
class Customer {
    final String name;
    Customer(String name) { this.name = name; }
}

class Installment {
    final int number;
    final double amount;
    Installment(int number, double amount) { this.number = number; this.amount = amount; }
}

class Loan {
    final Customer borrower;                                   // association
    private final List<Installment> schedule = new ArrayList<>();

    Loan(Customer borrower, double total, int months) {
        this.borrower = borrower;
        for (int i = 1; i <= months; i++)                      // composition: the loan creates its parts
            schedule.add(new Installment(i, total / months));
    }
}

class Branch {
    private final List<Customer> customers = new ArrayList<>();
    void addCustomer(Customer c) { customers.add(c); }        // aggregation: the part comes from outside
    void close() { customers.clear(); }
}
```

After `branch.close()`, the `Customer` object is still used by the loan, so it lives on (aggregation). The `Installment` objects are created inside `Loan` and nobody else holds them, so they are collected with the loan (composition). A test run printed `Rahim still exists; installments = 12`.

**Tip:** the quick test is, "If the whole is deleted, is the part deleted too?" Yes → composition; no → aggregation; no whole–part at all → association.

See [05 inheritance (IS-A and HAS-A)](../notes/05-inheritance.md).

**Marking points:** diagram with all six classes 3 · correct symbols and multiplicity 3 · reason for each relationship 2 · Java showing the difference 2
</details>

## Q10. The code below has six compile errors. Find each one, say which rule it breaks, and correct the code.

```java
import java.io.IOException;

interface Rate {
    double BASE = 5.0;
    double rate();
}

abstract class Account implements Rate {
    public double fee() { return 10; }
    final void audit() { }
    void export() throws IOException { }
}

class Current extends Account {
    double rate() { return BASE + 1; }
    double fee() { return 20; }
    void audit() { }
    void export() throws Exception { }
}

public class Main {
    public static void main(String[] args) {
        Account a = new Account();
        Rate.BASE = 6.0;
    }
}
```

<details><summary>Answer</summary>

| # | Line | Error | Rule |
|---|---|---|---|
| 1 | `double rate()` in `Current` | Weaker access | Interface methods are implicitly `public`. An implementing method cannot reduce access, so it must be `public double rate()` |
| 2 | `double fee()` in `Current` | Weaker access | The parent's `fee()` is `public`; an override cannot be default (package) access. Use `public` |
| 3 | `void audit()` in `Current` | Overriding a `final` method | A `final` method cannot be overridden. Remove it, or remove `final` in the parent |
| 4 | `void export() throws Exception` | Broader checked exception | An override may throw the same, a narrower, or no checked exception, but not a broader one (`Exception` is wider than `IOException`) |
| 5 | `new Account()` | Instantiating an abstract class | An abstract class cannot be instantiated. Use `new Current()` |
| 6 | `Rate.BASE = 6.0` | Assigning to a constant | Interface fields are implicitly `public static final` |

**Corrected**

```java
class Current extends Account {
    public double rate() { return BASE + 1; }
    public double fee() { return 20; }
    void export() throws IOException { }
}

public class Main {
    public static void main(String[] args) {
        Account a = new Current();
        System.out.println(a.rate() + " " + a.fee());
    }
}
```

Output: `6.0 20.0`.

**Memory line for overriding rules:** same signature · return type same or a subtype · access same or **wider** · checked exceptions same or **narrower** · no `final`, `static` or `private` methods.

See [07 overriding](../notes/07-overriding-dynamic-binding.md) and [09 abstract class and interface](../notes/09-abstract-class-interface.md).

**Marking points:** each error found with its rule 1.5 × 6 = 9 · corrected code 1
</details>

## Q11. A developer wrote the design below for ATM and branch services. Name the SOLID principles it breaks and redesign it.

```java
interface BankTerminal {
    void withdrawCash(String acc, double amt);
    void depositCash(String acc, double amt);
    void approveLoan(String loanId);
}

class Atm implements BankTerminal {
    public void withdrawCash(String acc, double amt) {
        double fee;
        if (accountType(acc).equals("SAVINGS")) fee = 0;
        else if (accountType(acc).equals("CURRENT")) fee = 15;
        else fee = 5;
        MySqlDatabase db = new MySqlDatabase();
        db.update(acc, -(amt + fee));
        new SmsGateway().send(acc, "Debited " + (amt + fee));
    }
    public void depositCash(String acc, double amt) { /* ... */ }
    public void approveLoan(String loanId) {
        throw new UnsupportedOperationException();
    }
}
```

<details><summary>Answer</summary>

| Principle | How it is broken |
|---|---|
| **ISP** (interface segregation) | `Atm` is forced to implement `approveLoan()`, which it cannot do, so it throws. Clients should not depend on methods they do not use. |
| **LSP** (Liskov substitution) | Code that takes a `BankTerminal` and calls `approveLoan()` crashes when given an `Atm`. The subtype cannot replace the parent type. |
| **SRP** (single responsibility) | `withdrawCash` works out fees, writes to the database and sends SMS: three reasons to change. |
| **OCP** (open/closed) | A new account type (e.g. student) means editing the `if-else` chain. |
| **DIP** (dependency inversion) | `Atm` creates `MySqlDatabase` and `SmsGateway` itself: a high-level class depends on low-level details. |

**Redesign**

```java
interface CashWithdrawal { void withdrawCash(String acc, double amt); }
interface CashDeposit    { void depositCash(String acc, double amt); }
interface LoanApproval   { void approveLoan(String loanId); }

interface FeePolicy { double fee(double amount); }
class SavingsFee implements FeePolicy { public double fee(double a) { return 0; } }
class CurrentFee implements FeePolicy { public double fee(double a) { return 15; } }
class StudentFee implements FeePolicy { public double fee(double a) { return a > 5000 ? 5 : 0; } }

interface TransactionRepository { void save(String acc, double amt); }
interface Notifier { void send(String acc, String msg); }

class Atm implements CashWithdrawal, CashDeposit {
    private final FeePolicy feePolicy;
    private final TransactionRepository repo;
    private final Notifier notifier;

    Atm(FeePolicy feePolicy, TransactionRepository repo, Notifier notifier) {
        this.feePolicy = feePolicy;
        this.repo = repo;
        this.notifier = notifier;
    }

    public void withdrawCash(String acc, double amt) {
        double total = amt + feePolicy.fee(amt);
        repo.save(acc, -total);
        notifier.send(acc, "Debited " + total);
    }

    public void depositCash(String acc, double amt) {
        repo.save(acc, amt);
        notifier.send(acc, "Credited " + amt);
    }
}

class LoanOfficerDesk implements LoanApproval {
    public void approveLoan(String loanId) { System.out.println("Approved " + loanId); }
}
```

**What changed:**
- **ISP/LSP:** three small interfaces. `Atm` implements only what it can do; loans move to `LoanOfficerDesk`.
- **OCP:** each fee rule is a class (Strategy). The student fee was added as a new class, without editing `Atm`.
- **SRP:** `Atm` only coordinates. Storage and SMS are separate classes.
- **DIP:** `Atm` receives interfaces through its constructor (dependency injection), so MySQL can become Oracle, or SMS can become e-mail, with no change to `Atm`.

A test with `StudentFee` and a Tk 6,000 withdrawal saved −6,005 and sent "Debited 6005.0".

See [18 SOLID](../notes/18-solid-design-principles.md).

**Marking points:** five principles named with the exact fault 5 · redesigned interfaces 2 · fee strategy and injected dependencies 2 · explanation of what changed 1
</details>

## Q12. (a) Give the output and explain each line. (b) Write an immutable `Transaction` class (id, amount, list of approvers). Explain each rule you follow.

```java
String a = "BB101";
String b = "BB101";
String c = new String("BB101");
String d = "BB" + "101";
String part = "BB";
String e = part + "101";
System.out.println(a == b);
System.out.println(a == c);
System.out.println(a.equals(c));
System.out.println(a == d);
System.out.println(a == e);
System.out.println(a == e.intern());
String s = "Dhaka";
s.concat(" Branch");
System.out.println(s);
```

<details><summary>Answer</summary>

**(a) Output**

```
true
false
true
true
false
true
Dhaka
```

| Line | Reason |
|---|---|
| `a == b` true | Both literals point to the same object in the **string pool** |
| `a == c` false | `new String` always makes a new object on the heap; `==` compares references |
| `a.equals(c)` true | `equals()` compares the characters |
| `a == d` true | `"BB" + "101"` is two constants, joined at **compile time** into the pooled literal `"BB101"` |
| `a == e` false | `part` is a variable, so the join happens at **run time** and makes a new object |
| `a == e.intern()` true | `intern()` returns the pooled copy |
| `Dhaka` | Strings are **immutable**; `concat` returns a new string that was thrown away. Write `s = s.concat(...)` |

**Rule:** compare strings with `equals()`, never `==`.

**(b) Immutable class**

```java
final class Transaction {
    private final String txnId;
    private final double amount;
    private final List<String> approvers;

    Transaction(String txnId, double amount, List<String> approvers) {
        this.txnId = txnId;
        this.amount = amount;
        this.approvers = new ArrayList<>(approvers);
    }

    public String getTxnId() { return txnId; }
    public double getAmount() { return amount; }
    public List<String> getApprovers() { return Collections.unmodifiableList(approvers); }

    public Transaction withAmount(double newAmount) {
        return new Transaction(txnId, newAmount, approvers);
    }
}
```

| Rule | Why |
|---|---|
| Class is `final` | A subclass cannot add setters or override getters |
| All fields `private final` | Set once in the constructor, never changed |
| No setters | Nothing can change the state after creation |
| **Defensive copy** of the list in the constructor | If the caller later changes its own list, our object does not change |
| Getter returns an **unmodifiable view** | The caller cannot add to our list through the getter |
| "Change" returns a **new object** (`withAmount`) | Same idea as `String.concat` |

A test confirmed: adding "Hacker" to the caller's list after creation left the approvers as `[Maker]`, and `getApprovers().add(...)` threw `UnsupportedOperationException`.

**Why it matters in a bank:** a posted transaction must never change; immutable objects are also thread-safe without locks.

See [15 String and wrapper classes](../notes/15-string-wrapper-object.md).

**Marking points:** seven output lines 3 · reasons (pool, compile-time join, immutability) 3 · immutable class 2 · rules explained (especially the defensive copy) 2
</details>

## Q13. (a) Give the output and explain the difference between static, instance and local variables. (b) "Java is pass-by-reference for objects." Show with the second program why this is wrong.

```java
class Account {
    private static int counter = 1000;
    private final int accountNo;
    private int opened = 0;
    Account() {
        counter++;
        opened++;
        accountNo = counter;
    }
    static int getCounter() { return counter; }
    int getAccountNo() { return accountNo; }
    int getOpened() { return opened; }
}
// main
Account a = new Account();
Account b = new Account();
Account c = new Account();
System.out.println(a.getAccountNo() + " " + c.getAccountNo());
System.out.println(Account.getCounter());
System.out.println(c.getOpened());
```

```java
class Account {
    double balance;
    Account(double balance) { this.balance = balance; }
}
static void addBonus(Account acc) { acc.balance += 100; }
static void replace(Account acc) { acc = new Account(9999); acc.balance += 1; }
static void addInt(int amount) { amount += 100; }
static void swap(Account x, Account y) { Account t = x; x = y; y = t; }
// main
Account a = new Account(500);
Account b = new Account(200);
int fee = 10;
addBonus(a);
replace(a);
addInt(fee);
swap(a, b);
System.out.println(a.balance + " " + b.balance + " " + fee);
```

<details><summary>Answer</summary>

**(a) Output**

```
1001 1003
1003
1
```

- `counter` is **static**: one copy for the class, shared by all objects. It goes 1001, 1002, 1003, giving each account a unique number.
- `opened` is an **instance** variable: every object has its own copy that starts at 0, so each is 1.
- `accountNo` is `final`: set once in the constructor.

| | Static | Instance | Local |
|---|---|---|---|
| Declared | in class, with `static` | in class, no `static` | inside a method or block |
| Copies | one per class | one per object | one per method call |
| Memory | method area | heap (inside the object) | stack |
| Default value | yes | yes | **none**; must be set before use |
| Lifetime | while the class is loaded | while the object is reachable | until the method returns |

**(b) Output:** `600.0 200.0 10`

Java is **always pass-by-value**. For an object, the *value* that is copied is the **reference** (the address).

- `addBonus(a)`: the copy points to the same object, so changing `acc.balance` changes `a`: 500 → 600.
- `replace(a)`: `acc` is made to point to a **new** object. That changes only the local copy; `a` still points to the old one. The 9,999 object is lost.
- `addInt(fee)`: a copy of the int is changed; `fee` stays 10.
- `swap(a, b)`: only the local copies `x` and `y` are swapped, so `a` and `b` are unchanged. A true pass-by-reference language (C++ with `&`) *could* swap them.

See [10 static, final, this, super](../notes/10-static-final-this-super.md) and [01 OOP basics](../notes/01-oop-basics.md).

**Marking points:** (a) output 2 · static vs instance explained 2 · table 2 · (b) output 2 · pass-by-value of the reference explained with `replace` and `swap` 2
</details>

## Q14. (C++) Give the output and explain it. What is wrong with `delete p` here, and how do you fix it?

```cpp
#include <iostream>
using namespace std;

class Logger {
public:
    Logger()  { cout << "Logger+ "; }
    ~Logger() { cout << "Logger- "; }
};

class Account {
public:
    Account()  { cout << "Account+ "; }
    ~Account() { cout << "Account- "; }
    void show()         { cout << "Account::show\n"; }
    virtual void rate() { cout << "Account::rate\n"; }
};

class Savings : public Account {
    Logger log;
public:
    Savings()  { cout << "Savings+\n"; }
    ~Savings() { cout << "Savings- "; }
    void show() { cout << "Savings::show\n"; }
    void rate() { cout << "Savings::rate\n"; }
};

void byValue(Account a) { a.rate(); }

int main() {
    Account* p = new Savings();
    p->show();
    p->rate();
    byValue(*p);
    cout << "\n";
    delete p;
    cout << "\n---\n";
    {
        Savings s;
    }
    cout << "\n";
    return 0;
}
```

<details><summary>Answer</summary>

**Output** (g++)

```
Account+ Logger+ Savings+
Account::show
Savings::rate
Account::rate
Account- 
Account- 
---
Account+ Logger+ Savings+
Savings- Logger- Account-
```

| Output | Reason |
|---|---|
| `Account+ Logger+ Savings+` | Construction order: **base class → members → derived body** |
| `Account::show` | `show()` is **not virtual**, so static binding uses the pointer type `Account*` |
| `Savings::rate` | `rate()` is **virtual**; the vtable call finds the object's real type |
| `Account::rate` | **Object slicing**: passing by value copies only the `Account` part, so the copy *is* an `Account` |
| first `Account-` | The sliced copy inside `byValue` is destroyed when the function returns |
| second `Account-` | `delete p` runs only `~Account()`; see below |
| `Savings- Logger- Account-` | A normal stack object: destruction is the **exact reverse** of construction |

**The bug:** `~Account()` is not virtual. Deleting a `Savings` through an `Account*` is **undefined behaviour**. Here `~Savings()` and `~Logger()` never ran, so anything they free (files, memory, locks) leaks.

**Fix:**

```cpp
virtual ~Account() { cout << "Account- "; }
```

Now `delete p` prints `Savings- Logger- Account-`. **Rule:** a class that has virtual functions or is used as a base through pointers needs a **virtual destructor**.

**Avoid slicing:** take `const Account& a` or `Account* a`, so `a.rate()` calls `Savings::rate`.

See [08 virtual functions in C++](../notes/08-virtual-functions-cpp.md) and [02 constructors and destructors](../notes/02-constructor-destructor.md).

**Marking points:** construction and destruction order 3 · static vs virtual binding lines 2 · slicing 2 · virtual-destructor bug and fix 3
</details>

## Q15. An ATM behaves differently depending on whether no card is inserted, a card is inserted, or the PIN is verified. Implement it with the State pattern and show a test run. Why is it better than `if (state == ...)` checks in every method?

<details><summary>Answer</summary>

**Idea:** each state is a class that implements the same interface. The `Atm` keeps a reference to its current state object and **delegates** every action to it. A state object moves the ATM to the next state.

```
          insertCard              enterPin (correct)
[NoCard] ───────────▶ [CardInserted] ─────────────────▶ [Authenticated]
    ▲                     │ eject                             │ withdraw / eject
    └─────────────────────┴───────────────────────────────────┘
```

```java
interface AtmState {
    void insertCard(Atm atm);
    void enterPin(Atm atm, int pin);
    void withdraw(Atm atm, double amount);
    void eject(Atm atm);
}

class NoCardState implements AtmState {
    public void insertCard(Atm atm) { System.out.println("Card accepted"); atm.setState(new CardInsertedState()); }
    public void enterPin(Atm atm, int pin) { System.out.println("Insert card first"); }
    public void withdraw(Atm atm, double amount) { System.out.println("Insert card first"); }
    public void eject(Atm atm) { System.out.println("No card"); }
}

class CardInsertedState implements AtmState {
    public void insertCard(Atm atm) { System.out.println("Card already inside"); }
    public void enterPin(Atm atm, int pin) {
        if (pin == 1357) { System.out.println("PIN OK"); atm.setState(new AuthenticatedState()); }
        else System.out.println("Wrong PIN");
    }
    public void withdraw(Atm atm, double amount) { System.out.println("Enter PIN first"); }
    public void eject(Atm atm) { System.out.println("Card ejected"); atm.setState(new NoCardState()); }
}

class AuthenticatedState implements AtmState {
    public void insertCard(Atm atm) { System.out.println("Card already inside"); }
    public void enterPin(Atm atm, int pin) { System.out.println("PIN already verified"); }
    public void withdraw(Atm atm, double amount) {
        if (amount > atm.getCash()) { System.out.println("ATM has not enough cash"); return; }
        atm.reduceCash(amount);
        System.out.println("Dispensed " + amount);
        eject(atm);
    }
    public void eject(Atm atm) { System.out.println("Card ejected"); atm.setState(new NoCardState()); }
}

class Atm {
    private AtmState state = new NoCardState();
    private double cash;
    Atm(double cash) { this.cash = cash; }
    void setState(AtmState s) { state = s; }
    double getCash() { return cash; }
    void reduceCash(double a) { cash -= a; }
    void insertCard() { state.insertCard(this); }
    void enterPin(int pin) { state.enterPin(this, pin); }
    void withdraw(double a) { state.withdraw(this, a); }
}
```

**Test run** (cash 50,000; the PIN is hard-coded only to keep the example short):

| Call | Output |
|---|---|
| `withdraw(2000)` | Insert card first |
| `insertCard()` | Card accepted |
| `withdraw(2000)` | Enter PIN first |
| `enterPin(1111)` | Wrong PIN |
| `enterPin(1357)` | PIN OK |
| `withdraw(2000)` | Dispensed 2000.0, Card ejected |
| cash left | 48000.0 |

**Why better than `if` checks:**
- Without it, every method has `if (state == NO_CARD) ... else if (state == CARD_IN) ...`. A new state (e.g. "out of service") means editing every method; with the pattern it is **one new class** (open/closed).
- Each state's rules sit in one place, so they are easy to read and test.
- Illegal actions (withdraw before PIN) are blocked by design.

**State vs Strategy:** both delegate to an interface. In **State** the objects change the context's state themselves as events happen. In **Strategy** the client picks one algorithm (like the fee policy in Q11) and it usually stays fixed.

See [19 design patterns](../notes/19-design-patterns.md).

**Marking points:** state diagram 2 · interface and three state classes 4 · context class delegating 2 · why better, and State vs Strategy 2
</details>
