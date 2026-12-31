# Huffman Coding (from zero, written-exam focus)

This note assumes you remember nothing. Sections 1 to 4 hold the whole idea. The rest is the algorithm, short facts and exam answers.

The exam usually gives **letters with frequencies** and asks for three things: **draw the tree, write the codes, count the bits**.

---

## 1. The idea in one story

You send this 12-letter message, and every bit costs money:

```
A B A C A B A D A B A C          A = 6 times, B = 3, C = 2, D = 1
```

**Plan 1: the same length for every letter.** Four letters need 2 bits each: A = 00, B = 01, C = 10, D = 11.
Cost: 12 letters × 2 bits = **24 bits**.

But A comes 6 times and D only once. Why should both cost the same?

**Plan 2: short codes for common letters, long codes for rare ones.** A = 0, B = 10, D = 110, C = 111.

| Letter | Times | Code | Bits per letter | Total |
|---|---|---|---|---|
| A | 6 | 0 | 1 | 6 |
| B | 3 | 10 | 2 | 6 |
| C | 2 | 111 | 3 | 6 |
| D | 1 | 110 | 3 | 3 |
| | | | | **21 bits** |

C and D became longer, but they are rare, so we still win. Huffman coding is the method that finds the **best** codes of this kind.

**The one sentence to remember:** *join the two smallest, put the result back, repeat.*

---

## 2. Why not just use any short codes?

Suppose A = 0, B = 1, C = 01. Very short. Now the receiver gets:

```
01      →  is it "AB" or "C"?
```

Nobody can tell. The problem: the code of A (0) is the **beginning** of the code of C (01).

**Prefix code:** no code is the beginning of another code. Then the receiver never has to guess.

**How the tree guarantees it:** letters are placed only at the **leaves**. Going left means 0 and going right means 1. The path from the root to a letter is its code. A path stops at a leaf, so no letter can be on the way to another letter.

---

## 3. Building the tree: the small example

Letters: **A 6, B 3, C 2, D 1**.

### The rule

1. Write every letter as a box with its frequency.
2. Take the **two smallest** boxes and join them. The new box holds their **sum**.
3. **Put the new box back in the list.**
4. Repeat until one box is left.

In this note the smaller box always goes to the **left (0)** and the larger to the **right (1)**.

**Start.** The list: D 1, C 2, B 3, A 6

**Join 1.** The two smallest are D 1 and C 2 → 3.

```
   (3)
   / \
 D 1  C 2                     list now: B 3, (3), A 6
```

**Join 2.** The two smallest are B 3 and (3) → 6. They are equal, so either one may go left (section 8). I put the letter on the left.

```
    (6)
    / \
 B 3   (3)
       / \
     D 1  C 2                 list now: A 6, (6)
```

**Join 3.** Only two are left: A 6 and (6) → 12. This is the root.

```
        (12)
       0/  \1
     A 6    (6)
           0/  \1
         B 3    (3)
               0/  \1
             D 1    C 2
```

**Read the codes from the root down:**

| Letter | Path | Code |
|---|---|---|
| A | left | **0** |
| B | right, left | **10** |
| D | right, right, left | **110** |
| C | right, right, right | **111** |

**Check:** the root must equal the total number of letters: 6 + 3 + 2 + 1 = 12 ✓. If it does not, you lost a box somewhere.

---

## 4. The exam example: six letters

Letters: **A 45, B 13, C 12, D 16, E 9, F 5** (100 letters in total). This is the most common textbook question.

**Warning about the small example.** There the tree grew like one chain, so it looks as if you always add the next letter to the same tree. **That is wrong.** Always look at the whole list again and take the two smallest boxes, wherever they are. Watch join 2 here.

| Join | The list, sorted | Two smallest | New box |
|---|---|---|---|
| 1 | **F 5, E 9**, C 12, B 13, D 16, A 45 | F 5 + E 9 | (14) |
| 2 | **C 12, B 13**, (14), D 16, A 45 | C 12 + B 13 | (25) |
| 3 | **(14), D 16**, (25), A 45 | (14) + D 16 | (30) |
| 4 | **(25), (30)**, A 45 | (25) + (30) | (55) |
| 5 | **A 45, (55)** | A 45 + (55) | (100) |

In join 2 the box (14) waits, because 12 and 13 are both smaller. So **two separate trees** grow, and they meet later:

```
After join 2:

    (14)              (25)
    /  \              /  \
  F 5   E 9        C 12   B 13          D 16     A 45


After join 3:

        (30)               (25)
        /  \               /  \
     (14)   D 16        C 12   B 13              A 45
     /  \
   F 5   E 9


After join 4:

               (55)
            /        \
        (25)          (30)
        /  \          /  \
     C 12   B 13   (14)   D 16                   A 45
                   /  \
                 F 5   E 9


After join 5, finished:

             (100)
            0/   \1
         A 45     (55)
               0/      \1
            (25)        (30)
           0/  \1      0/  \1
         C 12  B 13  (14)   D 16
                    0/  \1
                  F 5    E 9
```

### Codes and bits

| Letter | Frequency | Code | Length | Frequency × length |
|---|---|---|---|---|
| A | 45 | 0 | 1 | 45 |
| B | 13 | 101 | 3 | 39 |
| C | 12 | 100 | 3 | 36 |
| D | 16 | 111 | 3 | 48 |
| E | 9 | 1101 | 4 | 36 |
| F | 5 | 1100 | 4 | 20 |
| | | | **Total** | **224 bits** |

### The other numbers they may ask

- **Fixed length:** 6 letters need 3 bits (2 bits give only 4 codes). 100 × 3 = **300 bits**.
- **Saved:** 300 − 224 = 76 bits, and 76 ÷ 300 = **25.3%**.
- **Average code length:** 224 ÷ 100 = **2.24 bits per letter**.

### A fast check of the total

**Add all the joined boxes:** 14 + 25 + 30 + 55 + 100 = **224** ✓

It works because each join puts one more bit in front of every letter inside the new box. In the small example: 3 + 6 + 12 = 21 ✓. If this sum and your table differ, there is a mistake in one of them.

---

## 5. Encoding and decoding

**Encode:** replace each letter by its code. With the codes of section 4:

```
F     A   C     E
1100  0   100   1101      →   110001001101
```

**Decode:** start at the root and follow the bits. At a leaf, write the letter and **go back to the root**.

Decode **1010111**:

- 1, 0, 1 → right, left, right → leaf **B**. Back to the root.
- 0 → left → leaf **A**. Back to the root.
- 1, 1, 1 → right, right, right → leaf **D**.

Answer: **BAD**. No spaces were needed between the codes, because it is a prefix code.

The receiver needs the tree (or the frequency table) too, so it is sent with the message. For a very short message this can cost more than the saving.

---

## 6. The algorithm and code

A **min-heap** (priority queue) gives the two smallest boxes quickly.

```
HUFFMAN(letters, frequency)
    Q = min-priority queue holding one node for each letter
    n = number of letters
    repeat n - 1 times
        x = EXTRACT-MIN(Q)
        y = EXTRACT-MIN(Q)
        z = new node
        z.left  = x
        z.right = y
        z.frequency = x.frequency + y.frequency
        INSERT(Q, z)
    return EXTRACT-MIN(Q)          the root of the tree
```

**Time: O(n log n)**, where n is the number of **different** letters. There are n − 1 joins, and each does three heap operations of O(log n). **Space: O(n)**.

This pseudocode is normally enough. If they ask for a program:

```cpp
#include <iostream>
#include <queue>
#include <string>
#include <vector>
using namespace std;

struct Node {
    char letter;
    int frequency;
    Node *left;
    Node *right;
};

struct SmallestFirst {
    bool operator()(const Node *first, const Node *second) const {
        return first->frequency > second->frequency;
    }
};

void printCodes(const Node *node, const string &code) {
    if (node->left == nullptr) {
        cout << node->letter << " = " << code << "\n";
        return;
    }
    printCodes(node->left, code + "0");
    printCodes(node->right, code + "1");
}

int main() {
    vector<char> letters = {'A', 'B', 'C', 'D', 'E', 'F'};
    vector<int> frequencies = {45, 13, 12, 16, 9, 5};

    priority_queue<Node *, vector<Node *>, SmallestFirst> boxes;
    for (size_t i = 0; i < letters.size(); i++)
        boxes.push(new Node{letters[i], frequencies[i], nullptr, nullptr});

    int totalBits = 0;
    while (boxes.size() > 1) {
        Node *smallest = boxes.top();
        boxes.pop();
        Node *secondSmallest = boxes.top();
        boxes.pop();
        int sum = smallest->frequency + secondSmallest->frequency;
        totalBits += sum;
        boxes.push(new Node{'*', sum, smallest, secondSmallest});
    }

    printCodes(boxes.top(), "");
    cout << "Total bits = " << totalBits << "\n";
    return 0;
}
```

Output:

```
A = 0
C = 100
B = 101
F = 1100
E = 1101
D = 111
Total bits = 224
```

The comparison uses `>` because a C++ priority queue gives the **largest** first. `>` turns it into a min-heap.

---

## 7. Why it is greedy, and why it works

**Greedy:** at each step it takes the two smallest boxes now and never changes that choice.

**Why that is right:** the deepest leaves have the longest codes, so the rarest letters should be there. Suppose a common letter is deep and a rare one is near the root. Swap them, and the total gets smaller. In the small example, giving A the 3-bit code and D the 1-bit code costs 18 + 6 + 6 + 1 = 31 bits instead of 21.

So the two rarest letters can always sit together at the bottom. That is exactly what the first join does. After it, the same argument works on the shorter list.

---

## 8. When frequencies are equal (ties)

Take **A 2, B 2, C 1, D 1**. First C + D = (2). Now there are three boxes of 2, and you may join any two of them.

| Choice | Code lengths A, B, C, D | Total |
|---|---|---|
| Join A and B | 2, 2, 2, 2 | 4 + 4 + 2 + 2 = **12** |
| Join B and (2) | 1, 2, 3, 3 | 2 + 4 + 3 + 3 = **12** |

**The codes can differ, but the total is always the same.** So your answer can look different from the book and still be correct. Changing left and right also changes the codes but not their lengths.

**In the exam:** write one line, "I put the smaller frequency on the left (0) and the larger on the right (1)". Then the examiner can follow your codes.

---

## 9. Short facts

| Point | Answer |
|---|---|
| Method | Greedy |
| Data structure | Min-heap (priority queue) and a binary tree |
| Time | O(n log n), n = number of different letters |
| Joins for n letters | n − 1 |
| Nodes in the tree | 2n − 1 (n leaves and n − 1 joined boxes) |
| Children of each joined box | Always exactly 2 |
| Longest possible code | n − 1 bits, when the tree is one chain |
| Lossy or lossless? | **Lossless**: the original comes back exactly |
| No saving when | All letters are equally frequent and n is a power of 2 (8 equal letters → 3 bits each) |
| Used in | ZIP and PNG (inside DEFLATE), JPEG, MP3 |

| Fixed-length code (such as ASCII) | Huffman code |
|---|---|
| Same number of bits for every letter | Common letters get fewer bits |
| Easy to encode and to jump to letter number k | You must read from the start |
| No table to send | The tree or the table must be sent |
| Larger | Smaller when frequencies differ |

### Common mistakes

- Forgetting to put the joined box **back into the list**.
- Always adding the next letter to the same tree (see section 4).
- Counting the bits as the sum of the code lengths. You must **multiply by the frequency**.
- Putting a letter on a joined box. Letters are only at the leaves.

---

## 10. How to write the answer

1. **Define it:** "Huffman coding is a greedy, lossless compression method that gives shorter prefix codes to more frequent characters."
2. State your rule: smaller on the left (0), larger on the right (1).
3. Show the **join table** from section 4, one row for each join.
4. Draw the **final tree** with 0 and 1 on the edges.
5. Write the code table with frequency × length and the total.
6. Compare with fixed length: bits, and % saved.
7. End with the complexity, O(n log n).

---

## Two-minute revision

- Common letter → short code. Rare letter → long code.
- Join the **two smallest**, put the sum back, repeat n − 1 times.
- Left 0, right 1. The path from the root is the code. Letters only at the leaves.
- Prefix code: no code is the beginning of another, so decoding is never unclear.
- Total bits = sum of frequency × length = **sum of all joined boxes**.
- Average length = total bits ÷ total frequency.
- Ties: codes may differ, the total does not.
- Greedy, min-heap, O(n log n), lossless.

## Practice

1. Build the codes for A 10, B 15, C 30, D 16, E 29. Find the total bits and the saving against fixed length.
2. With your codes from question 1, decode **0111001000**.
3. How many bits does **MISSISSIPPI** need with Huffman coding?
4. The probabilities are A 0.4, B 0.3, C 0.2, D 0.1. What is the average code length?
5. Which of these are prefix codes? (a) 0, 10, 110, 111 (b) 0, 01, 11
6. Can Huffman coding give three letters the codes 0, 10 and 110?
7. The frequencies are 1, 1, 2, 3, 5, 8. How long is the longest code?

<details>
<summary>Answers</summary>

**1.**

| Join | The list, sorted | New box |
|---|---|---|
| 1 | **A 10, B 15**, D 16, E 29, C 30 | (25) |
| 2 | **D 16, (25)**, E 29, C 30 | (41) |
| 3 | **E 29, C 30**, (41) | (59) |
| 4 | **(41), (59)** | (100) |

```
              (100)
           0/       \1
        (41)          (59)
       0/  \1        0/  \1
    D 16   (25)   E 29    C 30
          0/  \1
       A 10    B 15
```

D = 00, A = 010, B = 011, E = 10, C = 11.
Total = 10×3 + 15×3 + 30×2 + 16×2 + 29×2 = 30 + 45 + 60 + 32 + 58 = **225 bits**. Check: 25 + 41 + 59 + 100 = 225 ✓
Five letters need 3 bits at fixed length: 300 bits. Saved: 75 ÷ 300 = **25%**.

**2.** 011 → B, 10 → E, 010 → A, 00 → D: **BEAD**. If you put the larger frequency on the left, your codes differ and this bit string does not fit them.

**3.** M 1, P 2, I 4, S 4. Joins: 1 + 2 = 3, 3 + 4 = 7, 4 + 7 = 11. Total = 3 + 7 + 11 = **21 bits**. Fixed length needs 11 × 2 = 22.

**4.** 0.1 + 0.2 = 0.3, 0.3 + 0.3 = 0.6, 0.4 + 0.6 = 1.0. Lengths: A 1, B 2, C 3, D 3. Average = 0.4 + 0.6 + 0.6 + 0.3 = **1.9 bits**. Check: 0.3 + 0.6 + 1.0 = 1.9 ✓

**5.** (a) is a prefix code. (b) is not, because 0 is the beginning of 01.

**6.** No. It is a prefix code, but 110 has no partner 111, so one box would have only one child. In a Huffman tree every joined box has two. The third code would be 11, not 110.

**7.** Joins: 1 + 1 = 2, 2 + 2 = 4, 3 + 4 = 7, 5 + 7 = 12, 8 + 12 = 20. The tree is one chain, so the longest code has n − 1 = **5 bits**.

</details>

## Related

- [Algorithm recall sheet](06-algorithm-recall.md), entry 19
- [Heap and heap sort](04-heap-heapsort.md), for how a min-heap gives the smallest element
