# 11. Copy Constructor, Shallow and Deep Copy, Friend, Operator Overloading

## Understand first

### Copy constructor (C++)

A **copy constructor** creates a new object as a copy of an existing object of the same class.

```cpp
class Account {
public:
    int balance;
    Account(int b) : balance(b) { }
    Account(const Account& other) : balance(other.balance) { }
};
```

- Signature: `ClassName(const ClassName& other)`.
- The parameter **must be a reference**. If it were passed by value, making that copy would call the copy constructor again, forever (infinite recursion); the compiler rejects it.
- `const` lets you copy from const objects and temporaries.

It is called when:
1. An object is **initialized** from another: `Account b = a;` or `Account b(a);`
2. An object is **passed by value** to a function.
3. An object is **returned by value** (often removed by the compiler: copy elision / RVO).

**Copy constructor vs assignment operator:**
- `Account b = a;` → **copy constructor** (b is being created).
- `b = a;` where b already exists → **copy assignment operator** `operator=`.

If you don't write one, the compiler generates a default copy constructor that copies **member by member** (a shallow copy).

### Shallow copy vs deep copy

```cpp
class Statement {
public:
    int* entries;
    int size;
    Statement(int n) : entries(new int[n]), size(n) { }
    ~Statement() { delete[] entries; }
};
```

- **Shallow copy** (the default): copies the pointer value, so both objects point to the **same** array. Changing one changes the other, and when both destructors run, the array is deleted twice (**double free**, crash). A pointer left pointing to freed memory is a **dangling pointer**.
- **Deep copy:** allocates a **new** array and copies the contents, so each object owns its own data.

```cpp
Statement(const Statement& other) : entries(new int[other.size]), size(other.size) {
    for (int i = 0; i < size; i++) entries[i] = other.entries[i];
}
```

| | Shallow copy | Deep copy |
|---|---|---|
| Copies | Field values (pointers/references as they are) | Field values **and** the objects they point to |
| Sharing | Copies share referenced data | Fully independent |
| Speed | Fast | Slower |
| Default in | C++ default copy constructor, Java `Object.clone()` | Must be written by hand |
| Risk | Double free, unexpected shared changes | None of those |

**Rule of three:** if a class needs a custom **destructor**, **copy constructor** or **copy assignment operator**, it almost certainly needs all three (it owns a resource). **Rule of five** (C++11) adds the **move constructor** and **move assignment operator**, which transfer the resource instead of copying it. **Rule of zero:** prefer members that manage themselves (`std::vector`, `std::string`, smart pointers) and write none of them.

### Copying in Java

- Java has **no built-in copy constructor**; you write one: `Account(Account other)`.
- `Object.clone()` makes a **shallow** copy. To use it, the class must implement the **`Cloneable`** marker interface, otherwise `clone()` throws **`CloneNotSupportedException`**. `clone()` is `protected` in `Object`, so you override it as `public`.
- For a deep copy, clone the referenced objects inside your `clone()` too, or use a copy constructor (usually preferred).
- `Account b = a;` in Java copies only the **reference**: no new object at all.

### Friend function and friend class (C++)

A **friend** is a non-member function or another class that is allowed to access a class's **private and protected** members.

```cpp
class Account {
    int balance;
public:
    Account(int b) : balance(b) { }
    friend void audit(const Account& a);
    friend class Auditor;
};

void audit(const Account& a) {
    cout << a.balance;
}
```

- Declared inside the class with `friend`, but it is **not a member**: no `this`, called as `audit(acc)`, not `acc.audit()`.
- Can be declared in any section (private or public); it makes no difference.
- Friendship is **not inherited**, **not transitive** (a friend of a friend is not a friend), and **not mutual** (if A says B is a friend, A is not B's friend).
- It weakens encapsulation, so use it sparingly. Common use: overloading `<<` and `>>` for streams.
- Java has no `friend`; the closest is **default (package) access**.

### Operator overloading (C++)

Giving an operator a meaning for your own class, by writing a function named `operator` + symbol.

```cpp
class Money {
public:
    int taka;
    Money(int t) : taka(t) { }
    Money operator+(const Money& other) const {
        return Money(taka + other.taka);
    }
    friend ostream& operator<<(ostream& out, const Money& m) {
        return out << m.taka << " Tk";
    }
};

Money a(100), b(250);
cout << a + b;
```

Output: `350 Tk`.

- As a **member** function, a binary operator takes **1** parameter (the left operand is `this`); a unary operator takes **0**.
- As a **friend/non-member**, a binary operator takes **2** parameters; a unary takes **1**.
- `<<` and `>>` for streams are usually **friends**, because the left operand is `ostream`/`istream`, not your class.
- Prefix vs postfix `++`: `operator++()` is prefix; `operator++(int)` is postfix (the `int` is a dummy parameter to tell them apart).

Rules:
- **Cannot be overloaded:** `::` (scope), `.` (member access), `.*` (pointer-to-member), `?:` (ternary), `sizeof`, `typeid`, and the cast keywords (`static_cast` etc.).
- **Must be member functions:** `=` (assignment), `()` (function call), `[]` (subscript), `->` (member access through pointer).
- You **cannot** create new operators (like `**`), change **precedence**, **associativity** or the **number of operands**.
- At least one operand must be a user-defined type (you can't redefine `int + int`).
- `&&`, `||` and `,` can be overloaded but then lose short-circuit evaluation; avoid it.

Python uses special methods: `__add__` for `+`, `__eq__` for `==`, `__str__` for printing. Java does not allow it (note 06).

## Revision sheet

| Item | Remember |
|---|---|
| Copy constructor signature | `X(const X& other)` |
| Why a reference | By-value parameter would call the copy constructor recursively |
| `X b = a;` | Copy constructor |
| `b = a;` (b exists) | Copy assignment operator |
| Default copy | Member-wise = **shallow** |
| Shallow copy problem | Shared data, double free, dangling pointer |
| Rule of three | Destructor + copy constructor + copy assignment |
| Rule of five | + move constructor + move assignment |
| Java `clone()` | Shallow; needs `Cloneable` else `CloneNotSupportedException` |
| Friend | Not a member; accesses private; not inherited, not transitive, not mutual |
| Can't overload | `::` `.` `.*` `?:` `sizeof` `typeid` |
| Member only | `=` `()` `[]` `->` |
| Binary operator parameters | Member: 1 · friend: 2 |
| Postfix `++` | `operator++(int)` |
| Can't change | Precedence, associativity, arity; can't invent operators |

## Self-check (without looking)

- [ ] Why must the copy constructor take its parameter by reference?
- [ ] `Account b = a;` vs `b = a;`: which function runs in each?
- [ ] Explain shallow vs deep copy with a pointer member; what crash can shallow copy cause?
- [ ] State the rule of three.
- [ ] Is a friend function a member? Is friendship inherited?
- [ ] List 5 operators that cannot be overloaded and 4 that must be members.
- [ ] How many parameters does a member `operator+` take? A friend one?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 10–18
- [ ] Written: [written-01](../written/written-01.md) Q10

---

[← static, final, this, super](10-static-final-this-super.md) · [Index](../README.md) · [Exception Handling →](12-exception-handling.md)
