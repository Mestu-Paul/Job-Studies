# Classical Ciphers: Quick-Mark Calculations

Written papers often include a short cipher calculation: encrypt a word with Caesar, Vigenère, rail fence or a columnar transposition, or explain why such a cipher is easy to break. These are fast, sure marks once you know the method. Every example here was checked with a script.

> **Short on time? Read only the ★★★ sections.**
> ★★★ very likely or asked before · ★★ likely · ★ only if time

**Letter numbers used throughout (A = 0 to Z = 25):**

| A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

| N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |

There are two families:
- **Substitution ciphers** replace each letter with another (Caesar, Vigenère, Playfair).
- **Transposition ciphers** keep the same letters but change their order (rail fence, columnar).

---

## 1. Caesar cipher ★★★

### What happens

Shift every letter forward by a fixed number **k** (the key), wrapping from Z back to A.

- **Encrypt:** C = (P + k) mod 26
- **Decrypt:** P = (C − k) mod 26 (add 26 if the result is negative)

Spaces are usually dropped or kept as they are; say which you do.

### Worked example: encrypt "MEET AT THE BRANCH" with k = 4

| Plain | M | E | E | T | A | T | T | H | E | B | R | A | N | C | H |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P | 12 | 4 | 4 | 19 | 0 | 19 | 19 | 7 | 4 | 1 | 17 | 0 | 13 | 2 | 7 |
| P + 4 mod 26 | 16 | 8 | 8 | 23 | 4 | 23 | 23 | 11 | 8 | 5 | 21 | 4 | 17 | 6 | 11 |
| Cipher | Q | I | I | X | E | X | X | L | I | F | V | E | R | G | L |

**Ciphertext: QIIX EX XLI FVERGL**

Wrap-around example: Y (24) + 4 = 28 → 28 mod 26 = 2 → **C**.

### Decrypt "WIGYVI PSERW" with k = 4

Subtract 4 from each letter: W→S, I→E, G→C, Y→U, V→R, I→E, P→L, S→O, E→A, R→N, W→S.
**Plaintext: SECURE LOANS**

### Breaking it

There are only **25 useful keys** (k = 1 to 25). An attacker simply tries all 25 and reads which result makes sense: a **brute-force attack** done by hand in minutes. **Frequency analysis** works too: the most common ciphertext letter probably stands for E.

---

## 2. Vigenère cipher ★★★

### What happens

Caesar with a **different shift for each letter**. The key is a word; each key letter gives a shift (A = 0, B = 1, ... Z = 25). Write the key repeatedly under the plaintext.

- **Encrypt:** Cᵢ = (Pᵢ + Kᵢ) mod 26
- **Decrypt:** Pᵢ = (Cᵢ − Kᵢ) mod 26

Because the same plaintext letter can turn into different ciphertext letters, simple frequency analysis fails. It is a **polyalphabetic** cipher; Caesar is **monoalphabetic**.

### Worked example: encrypt "TRANSFER" with key "CASH"

| # | Plain | P | Key | K | P + K | mod 26 | Cipher |
|---|---|---|---|---|---|---|---|
| 1 | T | 19 | C | 2 | 21 | 21 | V |
| 2 | R | 17 | A | 0 | 17 | 17 | R |
| 3 | A | 0 | S | 18 | 18 | 18 | S |
| 4 | N | 13 | H | 7 | 20 | 20 | U |
| 5 | S | 18 | C | 2 | 20 | 20 | U |
| 6 | F | 5 | A | 0 | 5 | 5 | F |
| 7 | E | 4 | S | 18 | 22 | 22 | W |
| 8 | R | 17 | H | 7 | 24 | 24 | Y |

**Ciphertext: VRSUUFWY**

Notice: the two R's became R and Y, while two different letters, N and S, both became U. One plaintext letter does not always map to the same ciphertext letter.

**Decrypt check:** V (21) − C (2) = 19 = T; R − A = R; S (18) − S (18) = 0 = A; ... gives TRANSFER back.

### Breaking it

With a key of length L there are 26^L keys (26³ = 17,576 for a 3-letter key, still tiny for a computer). The **Kasiski test** finds L from repeated patterns in the ciphertext; then each position is just a Caesar cipher and falls to frequency analysis. A short, repeating key is the weakness.

---

## 3. Rail fence cipher ★★★

### What happens

A **transposition** cipher. Write the plaintext in a **zig-zag** down and up across a number of rows (the **depth**, or number of rails), then read the rows left to right, top row first.

### Depth 2: encrypt "ATTACK AT NOON"

Drop the spaces: ATTACKATNOON (12 letters). Zig-zag over 2 rails:

```
Rail 1:  A . T . C . A . N . O .
Rail 2:  . T . A . K . T . O . N
```

Read rail 1 then rail 2: ATCANO + TAKTON
**Ciphertext: ATCANOTAKTON**

### Depth 3: encrypt "SECURE THE SERVER"

Drop the spaces: SECURETHESERVER (15 letters).

```
Rail 1:  S . . . R . . . E . . . V . .
Rail 2:  . E . U . E . H . S . R . E .
Rail 3:  . . C . . . T . . . E . . . R
```

Rail 1 = SREV, rail 2 = EUEHSRE, rail 3 = CTER.
**Ciphertext: SREVEUEHSRECTER**

### Decrypting (depth 3, "SREVEUEHSRECTER")

1. Draw the zig-zag pattern for 15 letters with 3 rails and count the places on each rail: **4, 7, 4**.
2. Cut the ciphertext into pieces of those sizes: **SREV | EUEHSRE | CTER**.
3. Put each piece on its rail, left to right.
4. Read the zig-zag from the start: S, E, C, U, R, E, T, H, E, S, E, R, V, E, R.

**Plaintext: SECURETHESERVER.**

### Breaking it

The only key is the depth, from 2 to n − 1. For a 15-letter message that is at most **13 keys**; an attacker tries each depth and keeps the one that reads as a sentence. Very weak.

---

## 4. Row-column (columnar) transposition ★★

### What happens

1. Write the plaintext in rows of width k (the key length). Pad the last row with X.
2. The key is a number order, for example **3 1 4 2**: column 1 is read third, column 2 first, column 3 fourth, column 4 second.
3. Read the columns **top to bottom in key order**.

### Worked example: encrypt "PAYMENT DUE FRIDAY" with key 3 1 4 2

Drop the spaces: PAYMENTDUEFRIDAY (16 letters, fits 4 × 4).

| Key | 3 | 1 | 4 | 2 |
|---|---|---|---|---|
| Row 1 | P | A | Y | M |
| Row 2 | E | N | T | D |
| Row 3 | U | E | F | R |
| Row 4 | I | D | A | Y |

Read the column marked 1 (A N E D), then 2 (M D R Y), then 3 (P E U I), then 4 (Y T F A).
**Ciphertext: ANED MDRY PEUI YTFA**

**Decrypt:** the receiver knows there are 4 columns of 4 letters. Cut the ciphertext into 4 groups, put group 1 under key 1, group 2 under key 2, and so on, then read across the rows.

### Breaking it

The key is an ordering of k columns, so there are **k!** keys: 4! = 24, 5! = 120. An attacker tries the orders and looks for readable rows (and common letter pairs such as TH). Applying it twice (**double transposition**) is much stronger.

---

## 5. Playfair cipher ★

### What happens

Encrypts **pairs of letters** (digraphs) using a **5 × 5 square** built from a keyword.

**Build the square:** write the keyword letters without repeats, then the rest of the alphabet; I and J share one cell. Keyword **BANKING**:

```
B A N K I
G C D E F
H L M O P
Q R S T U
V W X Y Z
```

**Prepare the plaintext:** split into pairs; if a pair has the same letter twice, insert X between them; if one letter is left at the end, add X.

**Rules for each pair:**
1. **Same row:** take the letter to the **right** of each (wrap round).
2. **Same column:** take the letter **below** each (wrap round).
3. **Rectangle:** take the letter in the **same row** but in the **other letter's column**.

### Worked example: encrypt "SEND CASH"

Pairs: SE | ND | CA | SH

| Pair | Positions | Rule | Cipher |
|---|---|---|---|
| SE | S row 4 col 3; E row 2 col 4 | Rectangle: S's row, E's column = T; E's row, S's column = D | **TD** |
| ND | N row 1 col 3; D row 2 col 3 | Same column: below N = D, below D = M | **DM** |
| CA | C row 2 col 2; A row 1 col 2 | Same column: below C = L, below A = C | **LC** |
| SH | S row 4 col 3; H row 3 col 1 | Rectangle: S's row, H's column = Q; H's row, S's column = M | **QM** |

**Ciphertext: TDDMLCQM**

### Breaking it

Stronger than Caesar because it hides single-letter frequencies, but the **digraph** (letter-pair) frequencies of the language still show through, and a long enough ciphertext can be broken with them.

---

## 6. Why classical ciphers are weak ★★

| Cipher | Type | Number of keys | How it is broken |
|---|---|---|---|
| Caesar | Substitution, monoalphabetic | 25 | Try all 25; frequency analysis |
| Vigenère (key length L) | Substitution, polyalphabetic | 26^L | Kasiski test finds L, then frequency analysis per column |
| Rail fence | Transposition | n − 2 (depths 2 to n − 1) | Try every depth |
| Columnar (k columns) | Transposition | k! | Try column orders, look for readable rows |
| Playfair | Digraph substitution | about 25! squares | Digraph frequency analysis |

Modern ciphers such as AES combine both ideas, **substitution (confusion)** and **transposition (diffusion)**, over many rounds with a 128-bit or longer key, so neither brute force nor frequency analysis works. See [cryptography](04-cryptography.md), section 4.

---

## 7. How to write the answer in the exam

1. State the method and the key: "Caesar cipher, k = 4, C = (P + k) mod 26."
2. Draw the table (letter, number, key, sum, mod 26, cipher) or the zig-zag / grid.
3. Write the ciphertext clearly, in capitals.
4. If there is time, decrypt it back to show it is correct.
5. One line on weakness: "Only 25 keys, so it falls to brute force."

---

## Revision sheet

- Caesar: C = (P + k) mod 26; 25 keys.
- Vigenère: Cᵢ = (Pᵢ + Kᵢ) mod 26 with the key repeated; polyalphabetic; Kasiski breaks it.
- Rail fence: zig-zag over d rails, read row by row; decrypt by counting letters per rail.
- Columnar: rows of width k, read columns in key order; k! keys.
- Playfair: 5 × 5 square, pairs; same row → right, same column → below, rectangle → swap columns.
- Substitution changes letters; transposition changes order.

## Practice problems

1. Encrypt "LOCKER CODE" with a Caesar cipher, k = 3. Then decrypt "HQWHU SLQ" (k = 3).
2. Encrypt "DEPOSIT" with the Vigenère key "BANK". Show the table.
3. Encrypt "LOAN APPROVED" with the Vigenère key "RATE".
4. Encrypt "BACKUP DAILY" with a rail fence of depth 3. Draw the zig-zag.
5. Decrypt the rail fence ciphertext "COEOTLSPRS" (depth 2).
6. Encrypt "SEND THE REPORT" with a columnar transposition, key 2 4 1 3 (pad with X).
7. How many keys must an attacker try, at most, to break (a) a Caesar cipher, (b) a Vigenère cipher with a 3-letter key, (c) a 5-column transposition?

<details>
<summary>Answers</summary>

**1.** LOCKER CODE → **ORFNHU FRGH**. HQWHU SLQ → **ENTER PIN**.

**2.**

| Plain | D | E | P | O | S | I | T |
|---|---|---|---|---|---|---|---|
| P | 3 | 4 | 15 | 14 | 18 | 8 | 19 |
| Key | B | A | N | K | B | A | N |
| K | 1 | 0 | 13 | 10 | 1 | 0 | 13 |
| Sum mod 26 | 4 | 4 | 2 | 24 | 19 | 8 | 6 |
| Cipher | E | E | C | Y | T | I | G |

**EECYTIG**

**3.** LOANAPPROVED with RATERATERATE → **COTRRPIVFVXH**.

**4.** BACKUPDAILY (11 letters):
```
B . . . U . . . I . .
. A . K . P . A . L .
. . C . . . D . . . Y
```
Rails: BUI, AKPAL, CDY → **BUIAKPALCDY**.

**5.** 10 letters over 2 rails → 5 and 5: COEOT | LSPRS. Zig-zag: C L O S E P O R T S → **CLOSEPORTS** ("CLOSE PORTS").

**6.** Rows of 4: SEND / THER / EPOR / TXXX. Key 2 4 1 3: column 3 is read first (N E O X), then column 1 (S T E T), then column 4 (D R R X), then column 2 (E H P X).
**NEOX STET DRRX EHPX**.

**7.** (a) 25. (b) 26³ = 17,576. (c) 5! = 120.

</details>
