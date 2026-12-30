# Hashing (written-exam focus)

Hashing finds a record in a large table in about one step, instead of searching item by item. Written exams ask you to **insert keys into a hash table and show the table**: Assistant Programmer 2023 asked linear probing with mod 13. This note explains the idea, works examples, and ends with exam-style problems.

---

## 1. The problem hashing solves

### What happens

A bank keeps a million accounts. To find account 70,412:
- searching an unsorted list checks items one by one: up to a million comparisons, O(n);
- binary search on a sorted list takes about 20 comparisons, O(log n), but inserting new accounts keeps shifting the list.

**Hashing** turns the key itself into the position. A **hash function** computes a slot number from the key, and the record is stored in that slot of an array (the **hash table**). To search, compute the same function and look straight at that slot: about **one step, O(1)** on average.

The most common hash function in exams is the **division method**:

**h(k) = k mod m**, where m is the table size.

Example, m = 13: key 41 → 41 mod 13 = 2 → store in slot 2. Later, searching 41 computes 2 again and looks only there.

### Key points

- Hash table = array of m slots. Hash function = key → slot number.
- Choose m as a **prime** not close to a power of 2. Keys with a common pattern (all even, all ending in 00) then spread out evenly.
- A good hash function is fast, uses the whole key, and spreads keys uniformly.
- Other methods: **mid-square** (square the key and take the middle digits), **folding** (split the key into parts and add them), **multiplication** (h(k) = ⌊m × frac(k × A)⌋, with 0 < A < 1).

---

## 2. Collisions

### What happens

Two different keys can produce the same slot: with m = 13, 18 mod 13 = 5 and 44 mod 13 = 5. This is a **collision**. Collisions cannot be avoided completely, because there are far more possible keys than slots, so every hash table needs a **collision resolution** method.

There are two families:
1. **Separate chaining:** the slot holds a list, and colliding keys go into the list.
2. **Open addressing:** every key stays inside the table; on a collision you search (**probe**) for another empty slot. Linear probing, quadratic probing and double hashing are the three ways to choose the next slot.

---

## 3. Separate chaining

### What happens

Each slot holds the head of a **linked list**. A new key is added to the list in its slot. Searching computes the slot and walks that slot's list.

Example: m = 13, keys 18, 41, 22, 44, 59, 32, 31, 73.

| Key | k mod 13 |
|---|---|
| 18 | 5 |
| 41 | 2 |
| 22 | 9 |
| 44 | 5 |
| 59 | 7 |
| 32 | 6 |
| 31 | 5 |
| 73 | 8 |

```
slot 0  : —
slot 1  : —
slot 2  : 41
slot 3  : —
slot 4  : —
slot 5  : 18 → 44 → 31
slot 6  : 32
slot 7  : 59
slot 8  : 73
slot 9  : 22
slot 10 : —
slot 11 : —
slot 12 : —
```

(Adding at the end of the list is shown; adding at the front is also accepted if you say so.)

### Key points

- Simple; the table never becomes "full"; deletion is easy (remove from the list).
- The load factor can be **greater than 1**.
- Cost: extra memory for pointers; a long list makes search slow (worst case O(n) if all keys land in one slot).

---

## 4. Open addressing

All keys live in the array itself. On a collision, the probe sequence for key k is h(k, i) for i = 0, 1, 2, ... until an empty slot is found.

### 4.1 Linear probing

**h(k, i) = (h(k) + i) mod m.** Try the home slot, then the next slot, then the next, wrapping from the last slot back to 0.

**Worked example** (the same keys, m = 13):

| Key | Home slot | Probes | Placed at |
|---|---|---|---|
| 18 | 5 | 5 empty | **5** |
| 41 | 2 | 2 empty | **2** |
| 22 | 9 | 9 empty | **9** |
| 44 | 5 | 5 full → 6 empty | **6** |
| 59 | 7 | 7 empty | **7** |
| 32 | 6 | 6 full → 7 full → 8 empty | **8** |
| 31 | 5 | 5 → 6 → 7 → 8 → 9 full → 10 empty | **10** |
| 73 | 8 | 8 → 9 → 10 full → 11 empty | **11** |

Final table:

| Slot | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Key | — | — | 41 | — | — | 18 | 44 | 59 | 32 | 22 | 31 | 73 | — |

- Load factor α = 8 / 13 = **0.615**.
- Key 31 needed **6 probes** (slots 5 to 10).
- **Unsuccessful search** for 70: 70 mod 13 = 5 → check 5, 6, 7, 8, 9, 10, 11 → slot 12 is **empty**, so the search stops there: 70 is not in the table. A search stops at the first empty slot.

**Primary clustering.** Look at slots 5–11: one long run of full slots. Any key that hashes anywhere into this run must walk to its end, and then the run grows by one. Long runs grow faster and faster. This is the main weakness of linear probing.

### 4.2 Quadratic probing

**h(k, i) = (h(k) + i²) mod m.** Jumps of 1, 4, 9, 16, ... away from the home slot, so it breaks up primary clustering.

Example, m = 11, keys 20, 31, 42, 9 (all have home slot 9):
- 20 → 9 → slot **9**
- 31 → 9 full → 9 + 1 = **10**
- 42 → 9 full → 10 full → 9 + 4 = 13 mod 11 = **2**
- 9 → 9, 10, 2 full → 9 + 9 = 18 mod 11 = **7**

Weakness: keys with the **same home slot** still follow the **same** probe sequence (**secondary clustering**). Quadratic probing may also fail to find an empty slot even when one exists, unless m is prime and α ≤ 0.5.

### 4.3 Double hashing

**h(k, i) = (h₁(k) + i × h₂(k)) mod m.** A second hash function gives the **step size**, so keys with the same home slot still take different paths. h₂(k) must never be 0. A common choice is h₂(k) = R − (k mod R), with R a prime smaller than m.

Example, m = 11, h₁(k) = k mod 11, h₂(k) = 7 − (k mod 7), keys 20, 31, 42:
- 20 → h₁ = 9 → slot **9**
- 31 → h₁ = 9, full. h₂ = 7 − (31 mod 7) = 7 − 3 = 4 → 9 + 4 = 13 mod 11 = **2**
- 42 → h₁ = 9, full. h₂ = 7 − (42 mod 7) = 7 − 0 = 7 → 9 + 7 = 16 mod 11 = **5**

Double hashing gives the least clustering of the three.

### 4.4 Deleting from an open-addressing table

You **cannot simply empty** a slot. In the linear-probing table above, delete 44 (slot 6) by emptying it, then search 31: home slot 5 is full, slot 6 is now empty, so the search stops and wrongly says "not found", although 31 sits in slot 10.

The fix is a **tombstone**: mark the slot "deleted". A search skips over deleted slots and keeps probing; an insert may reuse a deleted slot.

### Key points

| Method | Next slot | Clustering | Notes |
|---|---|---|---|
| Linear probing | h + i | Primary | Simple, cache-friendly |
| Quadratic probing | h + i² | Secondary | May miss free slots if α > 0.5 |
| Double hashing | h₁ + i × h₂ | Least | Needs a second function; h₂ ≠ 0 |

---

## 5. Load factor and rehashing

**Load factor α = n / m** (keys stored ÷ number of slots).

- Open addressing: α ≤ 1 always; performance drops sharply above about **0.7**.
- Separate chaining: α can exceed 1; the average list length is α.
- Expected probes for a successful search with linear probing ≈ ½(1 + 1/(1 − α)); at α = 0.5 that is 1.5, at α = 0.9 it is 5.5.

**Rehashing:** when α passes a limit (for example 0.7), create a table about **twice as large** (the next prime), and insert every key again with the new m. The old positions are no longer valid, because k mod m changes with m.

---

## 6. Chaining vs open addressing

| Point | Separate chaining | Open addressing |
|---|---|---|
| Where colliding keys go | A linked list outside the array | Another slot inside the array |
| Load factor | Can be > 1 | Must be ≤ 1 |
| Extra memory | Pointers for every node | None |
| Deletion | Easy | Needs tombstones |
| Clustering | None | Yes (depends on probing) |
| Cache performance | Poor (nodes scattered) | Good (array) |
| Best when | Number of keys unknown, frequent deletes | Number of keys known, memory tight |

**Complexity:** average O(1) for insert, search and delete with a good function and low α; worst case O(n).

**Where hashing is used:** database indexes (hash index), symbol tables in compilers, caches, password storage (cryptographic hashes such as SHA-256, a different but related idea), duplicate detection, and HashMap / dictionary in programming languages.

---

## 7. How to write the answer in the exam

1. Write the hash function and the method: "h(k) = k mod 13, collision resolution by linear probing."
2. Make a table: key, home slot, probe sequence, final slot.
3. Draw the final table with all slot numbers 0 to m − 1, including empty ones.
4. If asked, give the load factor and the number of collisions or probes.
5. One closing line: "Primary clustering is visible in slots 5–11; double hashing would reduce it."

---

## Practice problems

1. m = 11, h(k) = k mod 11, linear probing. Insert 22, 1, 13, 11, 24, 33, 18, 42, 31. Show the final table and the number of collisions.
2. The same keys with separate chaining (insert at the end of the list). Draw the table.
3. m = 7, quadratic probing. Insert 76, 93, 40, 47, 10, 55.
4. m = 13, h₁(k) = k mod 13, h₂(k) = 7 − (k mod 7), double hashing. Insert 14, 27, 40, 53.
5. In problem 1, which keys are found with exactly one probe? Where does an unsuccessful search for 44 stop?
6. A hash table of size 13 holds 10 keys with linear probing. What is α? Should the bank rehash it? If yes, what new size is a good choice?

<details>
<summary>Answers</summary>

**1.** Home slots: 22→0, 1→1, 13→2, 11→0, 24→2, 33→0, 18→7, 42→9, 31→9.
- 22 → 0
- 1 → 1
- 13 → 2
- 11 → 0 full, 1 full, 2 full → **3**
- 24 → 2 full, 3 full → **4**
- 33 → 0, 1, 2, 3, 4 full → **5**
- 18 → **7**
- 42 → **9**
- 31 → 9 full → **10**

| Slot | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Key | 22 | 1 | 13 | 11 | 24 | 33 | — | 18 | — | 42 | 31 |

Keys that did not get their home slot: 11, 24, 33 and 31, so **4 keys** collided. Counting every full slot hit: 11 hit 3, 24 hit 2, 33 hit 5 and 31 hit 1, so **11 collisions** in total. Say which way you count in the answer.

**2.**
```
0 : 22 → 11 → 33
1 : 1
2 : 13 → 24
7 : 18
9 : 42 → 31
(other slots empty)
```

**3.** Home slots (mod 7): 76→6, 93→2, 40→5, 47→5, 10→3, 55→6.
- 76 → **6**; 93 → **2**; 40 → **5**
- 47 → 5 full → 5 + 1 = **6** full → 5 + 4 = 9 mod 7 = **2** full → 5 + 9 = 14 mod 7 = **0**
- 10 → **3**
- 55 → 6 full → 6 + 1 = 7 mod 7 = **0** full → 6 + 4 = 10 mod 7 = **3** full → 6 + 9 = 15 mod 7 = **1**

Final: 0:47, 1:55, 2:93, 3:10, 5:40, 6:76 (slot 4 empty).

**4.** Home slot of all four keys: 14 mod 13 = 1, 27 mod 13 = 1, 40 mod 13 = 1, 53 mod 13 = 1.
- 14 → **1**
- 27 → h₂ = 7 − (27 mod 7) = 7 − 6 = 1 → 1 + 1 = **2**
- 40 → h₂ = 7 − (40 mod 7) = 7 − 5 = 2 → 1 + 2 = **3**
- 53 → h₂ = 7 − (53 mod 7) = 7 − 4 = 3 → 1 + 3 = **4**

With linear probing, 53 would have needed 4 probes; with double hashing each key found a free slot on its second probe, because each key used a different step size.

**5.** One probe (found in the home slot): 22, 1, 13, 18, 42. Search 44: 44 mod 11 = 0 → slots 0, 1, 2, 3, 4, 5 are full → slot **6** is empty, so the search stops there.

**6.** α = 10/13 ≈ 0.77. It is above 0.7, so rehash. A good new size is a prime near twice 13, such as **29** (or 23/31), and every key must be reinserted with the new m.

</details>
