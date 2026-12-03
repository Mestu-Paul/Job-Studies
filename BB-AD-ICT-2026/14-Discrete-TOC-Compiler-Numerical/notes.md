# Discrete Math, Theory of Computation, Compiler Design & Numerical Methods — Notes

## What recent exams ask

- Propositional logic: contrapositive / converse / inverse of an implication, when p → q is false, equivalences (p → q ≡ ¬p ∨ q, De Morgan), tautologies, negating quantifiers, what counts as a proposition.
- Relations: test a small relation for reflexive / symmetric / antisymmetric / transitive; equivalence relation vs partial order; number of relations on a set.
- Counting and probability: number of binary strings of length n (2ⁿ), strings with exactly k ones, permutations with repeated letters, committee selections, pigeonhole, inclusion-exclusion, probability that every bit of a random string is 1.
- Graph theory: degree sum, odd-degree vertices, trees, bipartite graphs (chromatic index = max degree), Euler path/circuit vs Hamiltonian cycle, planar graphs, Euler's formula, four-colour theorem.
- Theory of computation: DFA ≡ NFA (subset construction, up to 2ⁿ states), regular expressions, minimum DFA states, PDA ≡ CFG, Turing machine, Chomsky hierarchy, which languages are regular / context-free, pumping lemma, halting problem.
- Compiler design: phases in order and the output of each (lexical → tokens, syntax → parse tree, semantic → type checking, intermediate code, optimisation, code generation), lexeme vs token, counting tokens, optimisation techniques (constant folding, dead-code elimination, common subexpression elimination, loop optimisations — and which ones do not remove redundancy), LL vs LR parsers, YACC.
- Numerical methods: bisection (bracketing, iterative halving), Newton-Raphson (formula, quadratic convergence), Newton forward vs backward interpolation (backward is used near the end of the table), gradient descent is first-order, power method for the dominant eigenvalue, trapezoidal and Simpson's rules, error types.

---

## 1. Propositional logic

| Statement | Form | Equivalent to original? |
|---|---|---|
| Implication | p → q | — |
| **Contrapositive** | ¬q → ¬p | **Yes** |
| Converse | q → p | No |
| Inverse | ¬p → ¬q | No (but equivalent to the converse) |
| Negation | p ∧ ¬q | opposite truth value |

| p | q | p → q | p ↔ q |
|---|---|---|---|
| T | T | T | T |
| T | F | **F** | F |
| F | T | T | F |
| F | F | T | T |

- p → q is false **only** when p is true and q is false. False premise ⇒ implication true ("vacuously").
- p → q ≡ ¬p ∨ q. p ↔ q ≡ (p → q) ∧ (q → p).
- De Morgan: ¬(p ∧ q) ≡ ¬p ∨ ¬q; ¬(p ∨ q) ≡ ¬p ∧ ¬q.
- Quantifiers: ¬∀x P(x) ≡ ∃x ¬P(x); ¬∃x P(x) ≡ ∀x ¬P(x).
- **Tautology**: always true (p ∨ ¬p). **Contradiction**: always false (p ∧ ¬p). **Contingency**: neither.
- A **proposition** is a declarative sentence that is either true or false. Questions, commands and open sentences with free variables ("x + 2 = 5") are not propositions.

## 2. Sets, relations, functions

| Property of R on set A | Condition |
|---|---|
| Reflexive | (a, a) ∈ R for every a ∈ A |
| Irreflexive | no (a, a) |
| Symmetric | (a, b) ∈ R ⇒ (b, a) ∈ R |
| Antisymmetric | (a, b) and (b, a) ∈ R ⇒ a = b |
| Transitive | (a, b) and (b, c) ∈ R ⇒ (a, c) ∈ R |

| Type | Properties |
|---|---|
| **Equivalence relation** | reflexive + symmetric + transitive (splits A into equivalence classes) |
| Partial order | reflexive + **anti**symmetric + transitive (e.g. ≤, divides, ⊆) |
| Total order | partial order where every pair is comparable |

| Count (A has n elements, B has m) | Formula |
|---|---|
| Subsets of A (power set) | 2ⁿ |
| Relations on A | 2^(n²) |
| Reflexive relations on A | 2^(n² − n) |
| Symmetric relations on A | 2^(n(n+1)/2) |
| Functions A → B | mⁿ |
| One-to-one functions A → B (n ≤ m) | m!/(m − n)! |

- Trap: a relation can be both symmetric and antisymmetric (e.g. only diagonal pairs), and can be neither.

## 3. Counting and probability

| Rule | Formula / example |
|---|---|
| Binary strings of length n | 2ⁿ (8 bits → 256, 10 bits → 1024) |
| Strings with exactly k ones | C(n, k) |
| Permutations nPr | n!/(n − r)! |
| Combinations nCr | n!/(r!(n − r)!) |
| Arrangements with repeats | n!/(n₁! n₂! …) — "LETTER" = 6!/(2!·2!) = 180 |
| Inclusion-exclusion | n(A ∪ B) = n(A) + n(B) − n(A ∩ B) |
| Pigeonhole | n + 1 objects in n boxes ⇒ some box has ≥ 2; ⌈N/k⌉ in some box |
| Probability (equally likely) | favourable / total; all 10 bits = 1 → 1/2¹⁰ = 1/1024 |

## 4. Graph theory

| Fact | Value |
|---|---|
| Handshaking lemma | Σ degrees = 2E |
| Odd-degree vertices | always an **even** number of them |
| Tree with n vertices | n − 1 edges, connected, acyclic; ≥ 2 leaves if n ≥ 2 |
| Kₙ edges | n(n − 1)/2; chromatic number n |
| K_{m,n} edges | m × n |
| Bipartite graph | no odd cycle; chromatic number 2 (if any edge); **chromatic index = Δ (max degree)** — König |
| General graph chromatic index | Δ or Δ + 1 (Vizing) |
| Planar connected graph | **V − E + F = 2** (Euler); E ≤ 3V − 6 |
| Non-planar basics | K₅ and K₃,₃ (Kuratowski) |
| Four-colour theorem | every planar map/graph needs ≤ 4 colours |

| Walk type | Visits | Exists when (connected graph) |
|---|---|---|
| Euler circuit | every **edge** once, returns to start | **all** vertices even degree |
| Euler path (not circuit) | every edge once | **exactly 2** odd-degree vertices (start and end there) |
| Hamiltonian cycle | every **vertex** once, returns to start | no simple test (NP-complete) |

---

## 5. Theory of computation

### Chomsky hierarchy

| Type | Grammar | Language | Machine |
|---|---|---|---|
| 3 | Regular | Regular | Finite automaton (DFA = NFA = ε-NFA) |
| 2 | Context-free | Context-free | Pushdown automaton (PDA) |
| 1 | Context-sensitive | Context-sensitive | Linear bounded automaton (LBA) |
| 0 | Unrestricted | Recursively enumerable | Turing machine |

- Each class strictly contains the one above it: Regular ⊂ CFL ⊂ CSL ⊂ RE.
- **DFA ≡ NFA** in power. Subset construction: NFA with n states → DFA with at most **2ⁿ** states.
- **PDA ≡ CFG** (nondeterministic PDA). Deterministic PDA is weaker than nondeterministic PDA.
- Turing machine = most powerful standard model; multi-tape / nondeterministic TMs are no more powerful.

| Language | Class |
|---|---|
| (a + b)*, strings ending in 01, number of 1s divisible by 3 | Regular |
| aⁿbⁿ, balanced parentheses, palindromes | Context-free, **not** regular |
| aⁿbⁿcⁿ, ww | Context-sensitive, **not** context-free |
| Halting problem | **Undecidable** (RE but not recursive) |

- **Pumping lemma** is used to prove a language is **not** regular (or not context-free). It cannot prove regularity.
- Minimum DFA for "number of 1s ≡ 0 (mod k)" has k states; for "ends in a given string of length L" usually L + 1 states.

### Regular expressions

| Regex | Meaning |
|---|---|
| a* | zero or more a |
| a⁺ = aa* | one or more a |
| a + b (also written with a vertical bar) | a or b |
| (0 + 1)*1 | binary strings ending in 1 |
| (a + b)*abb | strings ending in abb |
| (0 + 1)*00(0 + 1)* | strings containing 00 |

---

## 6. Compiler design

| Phase | Input → Output | Key job |
|---|---|---|
| Lexical analysis (scanner) | characters → **tokens** | removes whitespace/comments, enters identifiers in symbol table |
| Syntax analysis (parser) | tokens → **parse tree / syntax tree** | checks grammar |
| Semantic analysis | syntax tree → annotated tree | **type checking**, declarations, scope |
| Intermediate code generation | → three-address code / quadruples | machine-independent form |
| Code optimisation | IR → better IR | faster/smaller code |
| Code generation | IR → target/assembly code | register allocation, instruction selection |

- Symbol table and error handler are used by all phases. Front end = lexical → intermediate code; back end = optimisation + code generation.
- **Lexeme** = the actual character sequence (`count`); **token** = its class (identifier); **pattern** = the rule describing the class.
- Counting tokens: every keyword, identifier, constant, operator and punctuation symbol is one token. `count = count + 1;` → 6 tokens.

### Optimisation techniques

| Technique | Example | Removes redundancy? |
|---|---|---|
| Constant folding | `x = 3 * 4` → `x = 12` | evaluates at compile time |
| Constant propagation | replace a variable with its known constant | |
| Common subexpression elimination | compute `b * c` once, reuse it | **Yes** |
| Dead-code elimination | remove unreachable code or unused results | **Yes** |
| Loop-invariant code motion | move `t = a * b` out of a loop when a, b do not change | **Yes** |
| Partial redundancy elimination | removes computations redundant on some paths | **Yes** |
| Strength reduction | `i * 4` → repeated `+ 4`, `x * 2` → `x << 1` | **No** — makes an operation cheaper |
| Loop unrolling | repeat body to cut loop-control overhead | **No** — trades size for speed |
| Peephole optimisation | small window of target code | |

### Parsers

| Type | Direction | Derivation | Examples |
|---|---|---|---|
| Top-down | root → leaves | **leftmost** | recursive descent, LL(1) — need left recursion removed and left factoring |
| Bottom-up (shift-reduce) | leaves → root | **rightmost in reverse** | LR(0) < SLR(1) < LALR(1) < canonical LR(1) in power |

- **YACC / Bison generate LALR(1) parsers**. Lex / Flex generate lexical analysers.
- Every LL(1) grammar is LR(1); LR parsers handle a larger class of grammars.

---

## 7. Numerical methods

| Method | Use | Key formula / fact | Convergence |
|---|---|---|---|
| Bisection | root of f(x) = 0 | needs f(a)·f(b) < 0; c = (a + b)/2; keep the half where the sign changes | linear, always converges (bracketing) |
| Regula falsi (false position) | root | bracketing, straight-line chord | linear |
| Newton-Raphson | root | xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ) | **quadratic (order 2)**; fails if f′ ≈ 0 |
| Secant | root | two previous points, no derivative | ≈ 1.618 |
| Newton forward interpolation | equally spaced data | Δ (forward differences) | best near the **start** of the table |
| Newton backward interpolation | equally spaced data | ∇ (backward differences) | best near the **end** of the table |
| Lagrange interpolation | unequally spaced data | | |
| Trapezoidal rule | integration | (h/2)[y₀ + 2(y₁ + … + yₙ₋₁) + yₙ] | exact for straight lines |
| Simpson's 1/3 rule | integration | (h/3)[y₀ + 4(odd) + 2(even) + yₙ] | needs an **even** number of intervals; exact up to cubics |
| Simpson's 3/8 rule | integration | (3h/8)[…] | intervals a multiple of 3 |
| Gauss elimination / Gauss-Jordan | linear systems | direct methods | |
| Jacobi / Gauss-Seidel | linear systems | iterative; Seidel uses newest values | Seidel usually faster |
| Power method | eigenvalues | repeated multiplication Ax | finds the **dominant** (largest-magnitude) eigenvalue |
| Gradient descent | optimisation | x ← x − η ∇f(x) | **first-order** (uses only the gradient); Newton's method for optimisation is second-order (Hessian) |
| Euler / Runge-Kutta | ODEs | RK4 is fourth order | |

| Error type | Cause |
|---|---|
| Round-off error | finite digits in storing numbers |
| Truncation error | cutting off an infinite process (series terms, finite step size) |
| Absolute error | absolute value of (true − approximate) |
| Relative error | absolute error ÷ absolute value of true value |
| Percentage error | relative error × 100 |

- Bisection example: f(x) = x² − 5 on [2, 3]: f(2) = −1, f(3) = 4 → c = 2.5, f(2.5) = 1.25 > 0 → new interval [2, 2.5].
- Newton-Raphson example: f(x) = x² − 2, x₀ = 1 → x₁ = 1 − (−1)/2 = 1.5.
