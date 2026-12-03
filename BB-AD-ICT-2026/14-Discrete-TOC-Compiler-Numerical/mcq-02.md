# Discrete Math, TOC, Compiler & Numerical — MCQ Set 02: Automata, compiler phases & numerical methods

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** How do deterministic finite automata (DFA) and nondeterministic finite automata (NFA) compare in the languages they can accept?
- a) NFAs accept more languages than DFAs
- b) They accept exactly the same class of languages
- c) DFAs accept more languages than NFAs
- d) Their language classes are incomparable

**2.** An NFA has 4 states. Using subset construction, the equivalent DFA has at most how many states?
- a) 4
- b) 8
- c) 16
- d) 24

**3.** Pushdown automata (nondeterministic) are equivalent in power to:
- a) context-free grammars
- b) regular grammars
- c) context-sensitive grammars
- d) unrestricted grammars

**4.** The class of languages accepted by Turing machines is the class of:
- a) regular languages only
- b) context-free languages only
- c) recursively enumerable languages
- d) finite languages only

**5.** In the Chomsky hierarchy, a linear bounded automaton accepts exactly the:
- a) regular languages
- b) context-free languages
- c) recursively enumerable languages
- d) context-sensitive languages

**6.** The language L = { aⁿbⁿ | n ≥ 0 } is:
- a) regular
- b) context-free but not regular
- c) not context-free
- d) finite

**7.** The language L = { aⁿbⁿcⁿ | n ≥ 1 } is:
- a) regular
- b) context-free
- c) context-sensitive but not context-free
- d) not accepted by any Turing machine

**8.** Which string is matched by the regular expression `(a|b)*abb`?
- a) abba
- b) abab
- c) bbab
- d) babb

**9.** Which regular expression describes exactly the binary strings that end in 1?
- a) (0 + 1)*1
- b) 1(0 + 1)*
- c) (0 + 1)1*
- d) 0*1

**10.** What is the minimum number of states in a DFA that accepts binary strings whose number of 1s is divisible by 3?
- a) 2
- b) 3
- c) 4
- d) 8

**11.** The halting problem for Turing machines is:
- a) decidable
- b) undecidable
- c) regular
- d) solvable by a pushdown automaton

**12.** The pumping lemma for regular languages is mainly used to:
- a) show that a language is not regular
- b) prove that a language is regular
- c) minimise a DFA
- d) convert an NFA into a DFA

**13.** What does the lexical analysis phase of a compiler produce?
- a) A parse tree
- b) A stream of tokens
- c) Three-address code
- d) Machine code

**14.** What does the syntax analysis phase of a compiler produce?
- a) Tokens
- b) Object code
- c) A parse tree (syntax tree)
- d) Only the symbol table

**15.** In which compiler phase is type checking performed?
- a) Lexical analysis
- b) Syntax analysis
- c) Code generation
- d) Semantic analysis

**16.** How many tokens are in the following C statement?

```c
count = count + 1;
```

- a) 4
- b) 5
- c) 6
- d) 7

**17.** In the statement `total = price * 2;`, the character sequence `price` is a ______, and "identifier" is its ______.
- a) token; lexeme
- b) lexeme; token
- c) pattern; lexeme
- d) lexeme; grammar

**18.** A compiler replaces `x = 3 * 4;` with `x = 12;` at compile time. Which optimisation is this?
- a) Constant folding
- b) Dead-code elimination
- c) Loop unrolling
- d) Strength reduction

**19.** The compiler removes the last line of this function. Which optimisation is applied?

```c
int f(void) {
    int x = 5;
    return x;
    x = x + 1;
}
```

- a) Common subexpression elimination
- b) Constant folding
- c) Dead (unreachable) code elimination
- d) Loop fusion

**20.** Which of the following optimisations does NOT work by eliminating redundant computation?
- a) Common subexpression elimination
- b) Loop-invariant code motion
- c) Partial redundancy elimination
- d) Strength reduction

**21.** An LR (shift-reduce) parser builds:
- a) a rightmost derivation in reverse, bottom-up
- b) a leftmost derivation, top-down
- c) no derivation at all
- d) a leftmost derivation in reverse, top-down

**22.** The parser generator YACC (and Bison) produces which type of parser by default?
- a) LL(1)
- b) LALR(1)
- c) LR(0)
- d) Recursive descent

**23.** The bisection method is applied to f(x) = x² − 5 on the interval [2, 3]. After the first iteration, the root lies in which interval?
- a) [2.5, 3]
- b) [2, 2.5]
- c) [2.25, 2.5]
- d) [2, 3]

**24.** Newton-Raphson is used to solve f(x) = x² − 2 = 0 starting from x₀ = 1. What is x₁?
- a) 1.5
- b) 2
- c) 1.414
- d) 1.25

**25.** Near a simple root, the Newton-Raphson method converges with order:
- a) 1 (linear)
- b) 3 (cubic)
- c) 2 (quadratic)
- d) 0.5

**26.** Newton's backward difference interpolation formula is most suitable for estimating values:
- a) near the beginning of the table
- b) for unequally spaced data
- c) at the centre of the table only
- d) near the end of the table

**27.** Gradient descent is classed as which type of optimisation method?
- a) First-order (uses only the gradient)
- b) Second-order (uses the Hessian)
- c) Zero-order (uses no derivatives)
- d) Third-order

**28.** The power method is used to find:
- a) all eigenvalues of a matrix at once
- b) the smallest eigenvalue of a matrix
- c) the dominant (largest-magnitude) eigenvalue of a matrix
- d) the determinant of a matrix

**29.** Using the trapezoidal rule with step h = 1, what is the approximate value of ∫₀² x² dx?
- a) 2
- b) 8/3
- c) 4
- d) 3

**30.** Approximating eˣ by only the first few terms of its infinite Taylor series introduces mainly:
- a) truncation error
- b) round-off error
- c) blunder (human) error
- d) inherent error in the input data

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Every NFA can be converted to an equivalent DFA (subset construction); both accept the regular languages. |
| 2 | c | Each DFA state is a subset of NFA states: at most 2⁴ = 16. |
| 3 | a | PDA ≡ CFG (Type 2). |
| 4 | c | Turing machines accept the recursively enumerable (Type 0) languages. |
| 5 | d | LBA ↔ context-sensitive (Type 1). |
| 6 | b | Needs unbounded counting (a stack), so not regular; the grammar S → aSb, S → ε generates it. |
| 7 | c | Needs two matched counts; pumping lemma for CFLs shows it is not context-free, but an LBA accepts it. |
| 8 | d | The expression matches any string ending in abb; only "babb" does. |
| 9 | a | Anything, then a final 1. b = starts with 1; c = one symbol then only 1s (rejects 101); d = only 0s then 1. |
| 10 | b | Track the count of 1s mod 3: remainders 0, 1, 2 → 3 states. |
| 11 | b | Turing proved no algorithm decides halting for all machine/input pairs. |
| 12 | a | A language that fails the pumping property is not regular; passing it proves nothing. |
| 13 | b | Scanner groups characters into tokens (and fills the symbol table). |
| 14 | c | Parser checks grammar and builds the parse/syntax tree. |
| 15 | d | Semantic analysis checks types, declarations and scope. |
| 16 | c | count, =, count, +, 1, ; → 6. |
| 17 | b | Lexeme = actual text; token = its class (identifier). |
| 18 | a | Constant expressions are evaluated at compile time. |
| 19 | c | Code after return can never run, so it is removed. |
| 20 | d | Strength reduction replaces an expensive operation with a cheaper one (e.g. multiply → add/shift); it does not remove repeated computation. The other three do. |
| 21 | a | LR = Left-to-right scan, Rightmost derivation (in reverse), building bottom-up. |
| 22 | b | YACC/Bison build LALR(1) tables. |
| 23 | b | f(2) = −1, f(3) = 4; c = 2.5, f(2.5) = 1.25 > 0; sign change is between 2 and 2.5. |
| 24 | a | x₁ = 1 − f(1)/f′(1) = 1 − (−1)/2 = 1.5. |
| 25 | c | Error roughly squares each step (quadratic) for a simple root. |
| 26 | d | Backward differences use the last tabulated points. Forward is for the start; both need equal spacing (use Lagrange for unequal). |
| 27 | a | It uses only ∇f; Newton's method for optimisation is second-order. |
| 28 | c | Repeated multiplication by A amplifies the dominant eigenvector; the inverse power method finds the smallest. |
| 29 | d | (h/2)[f(0) + 2f(1) + f(2)] = 0.5 × (0 + 2 + 4) = 3. Exact value is 8/3; Simpson's 1/3 rule would give 8/3. |
| 30 | a | Cutting off an infinite process = truncation error; round-off comes from finite digits. |

</details>
