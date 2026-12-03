# Mock Test 03 — BB AD (ICT) style

> **50 questions · 60 minutes · +1 correct, −0.25 wrong, 0 blank**
> Start a 60-minute timer. No notes. Fill the answer sheet at the bottom, then open the key.

**1.** Why is the switch-mode power supply (SMPS) inside a PC much smaller and lighter than a linear power supply of the same wattage?
- a) It needs no rectifier, because PC components run on AC
- b) It uses a 50 Hz transformer, so it needs no heat sink
- c) It gives one unregulated voltage, so it needs no control circuit
- d) It switches at tens of kHz, so its transformer and filters can be much smaller

**2.** On a Linux server an admin runs `sudo ip route add 10.50.0.0/16 via 192.168.1.254`. What is the effect?
- a) Traffic from 10.50.0.0/16 arriving via 192.168.1.254 is blocked
- b) Packets for 10.50.0.0/16 are sent to the next-hop router 192.168.1.254 (until reboot, unless saved in the network config)
- c) 10.50.0.0/16 is added as a second IP address on the interface
- d) 192.168.1.254 becomes the default gateway for all traffic

**3.** What is the output?

```c
#include <stdio.h>
int main(void) {
    int a[] = {10, 20, 30, 40};
    int *p = a;
    printf("%d ", *p++);
    printf("%d ", *++p);
    printf("%d", ++*p);
    return 0;
}
```
- a) `10 30 31`
- b) `10 20 21`
- c) `11 30 31`
- d) `20 30 31`

**4.** Table `Score` holds Rahim 90, Karim 85, Salma 85, Nipa 80. For Nipa, what do `RANK() OVER (ORDER BY score DESC)` and `DENSE_RANK() OVER (ORDER BY score DESC)` return?
- a) RANK 3, DENSE_RANK 4
- b) RANK 3, DENSE_RANK 3
- c) RANK 4, DENSE_RANK 3
- d) RANK 4, DENSE_RANK 4

**5.** A bank wants its IDS to flag brand-new (zero-day) attacks for which no signature exists yet. Which detection method fits, and what is its main drawback?
- a) Signature-based; it raises more false positives
- b) Anomaly-based; it can only detect attacks the vendor has published signatures for
- c) Signature-based; it needs a baseline of normal traffic
- d) Anomaly-based; it raises more false positives

**6.** Relation R(A, B, C) has the functional dependencies AB → C and C → B. What is the highest normal form R satisfies?
- a) 2NF but not 3NF
- b) 1NF but not 2NF
- c) 3NF but not BCNF
- d) BCNF

**7.** Which 8-bit two's complement addition sets the signed overflow (V) flag?
- a) `0xFF + 0x01`
- b) `0x80 + 0x7F`
- c) `0x7F + 0x01`
- d) `0x40 + 0x30`

**8.** `ls -l` shows `report.txt` as `-rw-r-----` (640). The admin runs `chmod g+w,o+r report.txt`. What is the mode now?
- a) 664 (`-rw-rw-r--`)
- b) 666 (`-rw-rw-rw-`)
- c) 660 (`-rw-rw----`)
- d) 646 (`-rw-r--rw-`)

**9.** A directed graph has these adjacency lists (neighbours are visited in the order listed):

```
A: B, D
B: C, E
C: F
D: E
E: F
F: -
```

What is the breadth-first search (BFS) order starting from A?
- a) A, D, E, F, B, C
- b) A, B, C, E, D, F
- c) A, B, C, F, E, D
- d) A, B, D, C, E, F

**10.** Simplify F(A, B, C, D) = Σm(0, 2, 5, 7, 8, 10, 13, 15) with a K-map.
- a) B'D' + BD
- b) B'D + BD'
- c) A'B'D' + BD
- d) BD + A'D'

**11.** In Wireshark, what does the display filter `tcp.flags.syn == 1 && tcp.flags.ack == 0` show?
- a) Only TCP resets sent for refused connections
- b) Only the first packet of each TCP three-way handshake (new connection attempts)
- c) Only the SYN-ACK replies sent by servers
- d) Every packet of established TCP sessions

**12.** In the Transformer's scaled dot-product attention, softmax(QKᵀ / √d_k)·V, why are the scores divided by √d_k?
- a) To reduce the number of attention heads needed
- b) To normalise every output vector to unit length
- c) Large dot products would push softmax into regions with tiny gradients, so scaling keeps training stable
- d) To stop each token from attending to future tokens

**13.** A pipelined CPU has one memory port shared by instruction fetch and data access. A LOAD in its memory stage and a later instruction's fetch both need memory in the same clock cycle. This conflict is a:
- a) Control (branch) hazard
- b) Structural hazard
- c) Cache coherence miss
- d) Data (RAW) hazard

**14.** The block 10.10.0.0/24 is divided with VLSM, largest requirement first, starting from the lowest address: a LAN needing 120 hosts, a LAN needing 60 hosts, then two point-to-point router links. Which subnet does the **second** point-to-point link get?
- a) 10.10.0.196/29
- b) 10.10.0.196/30
- c) 10.10.0.192/30
- d) 10.10.0.200/30

**15.** Dijkstra's algorithm is run from S on this undirected graph: S–A 4, S–B 1, A–B 2, A–C 1, B–C 5, C–D 3, B–D 8. In what order are the vertices finalised, and what is the shortest distance from S to D?
- a) S, A, B, C, D; distance 8
- b) S, B, C, A, D; distance 9
- c) S, B, A, C, D; distance 7
- d) S, B, A, C, D; distance 8

**16.** After taking over one Windows workstation, an attacker dumps a domain admin's NTLM hash and uses that hash directly to log in to the file server, without ever learning the plaintext password. This is:
- a) Credential stuffing
- b) A rainbow-table attack
- c) Pass-the-hash
- d) Password spraying

**17.** What is the output?

```cpp
class Base {
public:
    virtual ~Base() {}
    virtual void show() { cout << "B"; }
    void hello() { cout << "b"; }
};
class Derived : public Base {
public:
    void show() { cout << "D"; }
    void hello() { cout << "d"; }
};

int main() {
    Base *ptr = new Derived;
    ptr->show();
    ptr->hello();
    delete ptr;
}
```
- a) `Bb`
- b) `Bd`
- c) `Dd`
- d) `Db`

**18.** OSPF routers send their Hello packets to which multicast address, which reaches all OSPF routers on the segment?
- a) 224.0.0.10
- b) 224.0.0.5
- c) 224.0.0.9
- d) 224.0.0.6

**19.** A bank's public API limits each client to 100 requests per minute. A client exceeds the limit. Which HTTP status code should the API return?
- a) 403 Forbidden
- b) 413 Payload Too Large
- c) 503 Service Unavailable
- d) 429 Too Many Requests

**20.** Rapid Spanning Tree (IEEE 802.1w) folds classic STP's disabled, blocking and listening states into a single port state. What is it called?
- a) Discarding
- b) Learning
- c) Backup
- d) Alternate

**21.** Two processes share a semaphore `s` initialised to 0 and start at the same time:

```
P1:  print("A");          P2:  wait(s);
     signal(s);                print("C");
     print("B");
```

Which output is possible?
- a) BAC
- b) CBA
- c) CAB
- d) ACB

**22.** Router R1 knows the eight networks 172.16.32.0/24 through 172.16.39.0/24. Which single summary route covers exactly these eight and nothing else?
- a) 172.16.32.0/20
- b) 172.16.0.0/18
- c) 172.16.32.0/21
- d) 172.16.32.0/22

**23.** Two teller threads each deposit Tk 100 into a shared balance of Tk 1,000 by reading the balance, adding 100 and writing it back, with no locking. Sometimes the final balance is Tk 1,100. What is the cause and the standard fix?
- a) A race condition; make the read-add-write a critical section protected by a mutex
- b) Thrashing; add more RAM
- c) A deadlock; start a third thread to break it
- d) Starvation; give one thread a higher priority

**24.** What does `f(5)` return?

```c
int f(int n) {
    if (n <= 1) return 1;
    return f(n - 1) + 2 * f(n - 2);
}
```
- a) 11
- b) 15
- c) 43
- d) 21

**25.** A Kubernetes Deployment specifies `replicas: 3`. The node running one of its pods crashes. What does Kubernetes do?
- a) Its controller sees only 2 running pods and schedules a replacement pod on a healthy node
- b) Nothing until an administrator redeploys the application
- c) It permanently lowers the Deployment to 2 replicas
- d) It reboots the crashed node automatically

**26.** Alice's RSA key pair uses n = 51 (p = 3, q = 17), e = 5 and d = 13. She signs the hash value h = 5 and sends the signature s to Bob. Which key does she sign with, and what is s?
- a) Her private key; s = 5⁵ mod 51 = 14
- b) Her private key; s = 5¹³ mod 51 = 20
- c) Bob's public key; s = 5⁵ mod 51 = 14
- d) Her public key; s = 5⁵ mod 51 = 14

**27.** Using Simpson's 1/3 rule with h = 1, what is the approximate value of ∫₀² 1/(1 + x) dx?
- a) 1.167
- b) 1.099
- c) 1.111
- d) 1.000

**28.** What is the output?

```java
public class Main {
    static int test() {
        int x = 1;
        try {
            return x;
        } finally {
            x = 5;
            System.out.print("F");
        }
    }
    public static void main(String[] args) {
        System.out.print(test());
    }
}
```
- a) `F5`
- b) `1`
- c) `1F`
- d) `F1`

**29.** Using FIFO page replacement with **4** frames (initially empty), how many page faults occur for this reference string?

```
1 2 3 4 2 5 1 6 2 3 7 6
```
- a) 10
- b) 7
- c) 11
- d) 9

**30.** In a microservices banking app, the Payments service calls a Fraud-Check service that has become very slow, and Payments threads are piling up. The fix is to stop calling Fraud-Check for a while after repeated failures, fail fast, and retry later. Which pattern is this?
- a) Circuit breaker
- b) API gateway
- c) Service discovery
- d) Saga

**31.** Classic 10 Mbps Ethernet uses Manchester encoding. What is the maximum signal (baud) rate on the cable?
- a) 10 Mbaud
- b) 5 Mbaud
- c) 40 Mbaud
- d) 20 Mbaud

**32.** Table `Emp(name, dept, salary)` holds: Anis IT 50000, Bina IT 70000, Chayan IT 60000, Dipa HR 40000, Emon HR 30000, Farah HR 50000. Which names does this query return?

```sql
SELECT e.name
FROM Emp e
WHERE e.salary > (SELECT AVG(x.salary)
                  FROM Emp x
                  WHERE x.dept = e.dept);
```
- a) Bina and Chayan
- b) Bina and Farah
- c) Bina only
- d) Bina, Chayan and Farah

**33.** A web server log shows:

```
GET /statement?acct=1043 UNION SELECT username, password_hash FROM staff-- HTTP/1.1
```

What is the attacker attempting?
- a) LDAP injection
- b) UNION-based SQL injection
- c) OS command injection
- d) Blind time-based SQL injection

**34.** In the instruction `LOAD R1, 12(R2)`, the operand is read from memory address R2 + 12. Which addressing mode is this?
- a) Immediate
- b) Direct (absolute)
- c) Register indirect
- d) Base (register + displacement)

**35.** Which technique fine-tunes a large language model to follow human preferences by training a reward model on human-ranked answers and then optimising the LLM against that reward?
- a) RLHF (reinforcement learning from human feedback)
- b) Quantization
- c) RAG (retrieval-augmented generation)
- d) Knowledge distillation

**36.** A knapsack holds weight 12. Items: P (weight 8, value 40), Q (weight 6, value 27), R (weight 6, value 27). Items must be taken whole. What total value does the greedy method (highest value/weight first) get, and what is the optimum found by dynamic programming?
- a) Greedy 54, optimum 54
- b) Greedy 40, optimum 40
- c) Greedy 40, optimum 54
- d) Greedy 40, optimum 67

**37.** A 100 Mbps link to a DR site has a one-way propagation delay of 25 ms. What is the bandwidth-delay product, i.e. how many bits can be on the link at once in one direction?
- a) 4 million bits
- b) 25 million bits
- c) 250,000 bits
- d) 2.5 million bits

**38.** On café Wi-Fi, an attacker intercepts a customer's plain `http://` request to the bank and keeps the victim on HTTP while talking HTTPS to the bank (SSL stripping). Which server-side measure stops this for customers who have visited the site before?
- a) Sending the `Strict-Transport-Security` (HSTS) header
- b) Switching to a 4096-bit RSA certificate
- c) Adding an `Access-Control-Allow-Origin` header
- d) Setting the HttpOnly flag on the session cookie

**39.** A hash table has 11 slots (0–10) and uses double hashing: h1(k) = k mod 11, h2(k) = 7 − (k mod 7), probe i = (h1 + i·h2) mod 11. The keys 25, 47 and 124 are inserted in that order into the empty table. In which slot does 124 end up?
- a) 7
- b) 9
- c) 5
- d) 4

**40.** An interface with MAC address 00:1A:2B:3C:4D:5E builds its IPv6 interface ID with modified EUI-64. What is the interface ID?
- a) `021a:2b3c:4d5e:fffe`
- b) `001a:2bff:fe3c:4d5e`
- c) `021a:2bfe:ff3c:4d5e`
- d) `021a:2bff:fe3c:4d5e`

**41.** A shop gives two successive discounts of 20% and 15% on a product. What single discount is equivalent?
- a) 35%
- b) 30%
- c) 32%
- d) 33%

**42.** A can finish a job in 6 days and B in 12 days. Working together they finish it and are paid Tk 9,000, shared in proportion to the work done. What is A's share?
- a) Tk 5,400
- b) Tk 3,000
- c) Tk 6,000
- d) Tk 4,500

**43.** A sum of money doubles in 5 years at compound interest. In how many years will it become 8 times itself at the same rate?
- a) 40 years
- b) 15 years
- c) 35 years
- d) 20 years

**44.** At what annual compound interest rate does Tk 6,250 become Tk 7,290 in 2 years?
- a) 8.32%
- b) 8%
- c) 9%
- d) 7%

**45.** If 40% of x equals 25% of y, what is x : y?
- a) 5 : 8
- b) 5 : 2
- c) 2 : 5
- d) 8 : 5

**46.** Which river forms part of the border between Bangladesh and Myanmar?
- a) Matamuhuri
- b) Naf
- c) Sangu
- d) Karnaphuli

**47.** Mahasthangarh, one of the oldest archaeological sites in Bangladesh, is in which district?
- a) Bogura
- b) Rajshahi
- c) Naogaon
- d) Dinajpur

**48.** What is the currency of Bhutan?
- a) Rufiyaa
- b) Ngultrum
- c) Kyat
- d) Rupee

**49.** The Food and Agriculture Organization (FAO) of the UN is headquartered in:
- a) Paris
- b) Geneva
- c) Rome
- d) Vienna

**50.** The Hardinge Bridge at Paksey, opened in 1915, spans which river?
- a) Teesta
- b) Jamuna
- c) Padma
- d) Meghna

---

## Answer sheet

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ans | | | | | | | | | | |

| Q | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ans | | | | | | | | | | |

| Q | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ans | | | | | | | | | | |

| Q | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ans | | | | | | | | | | |

| Q | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ans | | | | | | | | | | |

**Time used:** ___ min

---

## Answer key

<details>
<summary>Open only after the timer ends</summary>

| Q | Ans | Topic | Why |
|---|---|---|---|
| 1 | d | 13 Electronics | Transformer size falls as frequency rises; the switching element is either fully on or fully off, so efficiency is high (often 80–90%+) compared with a linear regulator |
| 2 | b | 01 Networks | `ip route add <prefix> via <gateway>` adds a static route; the default route would be `ip route add default via ...` |
| 3 | a | 07 Programming & OOP | `*p++` prints a[0] = 10, then p → a[1]; `*++p` moves to a[2] and prints 30; `++*p` increments a[2] to 31 |
| 4 | c | 06 DBMS & SQL | Ranks: 90 → 1, 85 → 2, 85 → 2. RANK skips a number after a tie (next is 4); DENSE_RANK does not (next is 3) |
| 5 | d | 02 Security | Anomaly detection flags deviations from a learned baseline, so it can catch unknown attacks but also flags unusual legitimate traffic |
| 6 | c | 06 DBMS & SQL | Candidate keys AB and AC, so every attribute is prime → 3NF holds. C → B has a determinant C that is not a super key → not BCNF |
| 7 | c | 05 Digital Logic & Arch | 127 + 1 = 128, outside −128…127 (two positives give a negative). −1 + 1 = 0 (carry out but no overflow); −128 + 127 = −1; 64 + 48 = 112 |
| 8 | a | 04 OS & Linux | Group 4 + 2 = 6, others 0 + 4 = 4, owner unchanged 6 → 664 |
| 9 | d | 03 DS & Algo | Queue: A → B, D → (from B) C, E → (from D) E already queued → (from C) F. A, B, C, F, E, D is the DFS order |
| 10 | a | 05 Digital Logic & Arch | 0, 2, 8, 10 are the four corners → B'D'; 5, 7, 13, 15 form the centre square → BD. (F = B XNOR D) |
| 11 | b | 01 Networks | SYN set and ACK clear exists only in the client's opening SYN; the server's reply has both SYN and ACK set |
| 12 | c | 08 AI/ML | Dot-product magnitude grows with dimension d_k; dividing by √d_k keeps the softmax inputs moderate. Future-masking is done with a separate mask |
| 13 | b | 05 Digital Logic & Arch | Two instructions competing for the same hardware unit = structural hazard; separate instruction and data caches remove it |
| 14 | b | 01 Networks | 120 hosts → /25 = .0–.127; 60 → /26 = .128–.191; link 1 → .192/30 (.192–.195); link 2 → .196/30 |
| 15 | c | 03 DS & Algo | S(0) → B(1) → A(3 via B) → C(4 via A) → D(7 via C). Path S-B-A-C-D = 1+2+1+3; S-A-C-D is 8, S-B-D is 9 |
| 16 | c | 02 Security | NTLM accepts the hash itself as proof of identity, so the stolen hash is replayed; nothing is cracked |
| 17 | d | 07 Programming & OOP | show() is virtual → dynamic binding to Derived::show; hello() is not virtual → static binding to the pointer type Base |
| 18 | b | 01 Networks | 224.0.0.5 = AllSPFRouters; 224.0.0.6 = DR/BDR only; .9 = RIPv2; .10 = EIGRP |
| 19 | d | 11 Web | 429 is the rate-limit code, usually with a Retry-After header; 503 means the server itself is unavailable |
| 20 | a | 01 Networks | RSTP states: discarding, learning, forwarding. Alternate and backup are port **roles**, not states |
| 21 | d | 04 OS & Linux | C can print only after signal(s), which comes after A; B always follows A in P1. Possible outputs: ABC and ACB |
| 22 | c | 01 Networks | 8 networks = 2³ → 3 bits fewer than /24 = /21; 32 is a multiple of 8 so the block starts at .32. /20 would reach .47, /22 only .35 |
| 23 | a | 04 OS & Linux | Both threads read 1,000 before either writes, so one update is lost. A mutex makes the read-modify-write atomic |
| 24 | d | 03 DS & Algo | f(0) = f(1) = 1, f(2) = 1 + 2 = 3, f(3) = 3 + 2 = 5, f(4) = 5 + 6 = 11, f(5) = 11 + 10 = 21 |
| 25 | a | 09 Cloud | Controllers keep actual state equal to desired state (self-healing); Kubernetes does not power-cycle nodes |
| 26 | b | 02 Security | Signing uses the signer's private exponent: 5¹³ mod 51 = 20. Bob verifies with Alice's public key: 20⁵ mod 51 = 5 = h |
| 27 | c | 14 Discrete/TOC/Numerical | (h/3)[f(0) + 4f(1) + f(2)] = (1/3)(1 + 2 + 0.333) = 1.111. 1.167 is the trapezoidal value; 1.099 = ln 3 is the exact value |
| 28 | d | 07 Programming & OOP | The return value (1) is saved when `return x` runs; finally then executes and prints F, but changing x cannot change the saved value; main prints 1 last |
| 29 | a | 04 OS & Linux | 1,2,3,4 = 4 faults; 2 hit; 5 evicts 1, 1 evicts 2, 6 evicts 3, 2 evicts 4, 3 evicts 5, 7 evicts 1 (6 more); 6 hit → 10. (LRU gives 9, Optimal 7, FIFO with 3 frames 11) |
| 30 | a | 10 Software Eng | A circuit breaker opens after a failure threshold, fails fast, then half-opens to test recovery; a saga manages distributed transactions |
| 31 | d | 12 Data Comm | Manchester puts a transition in the middle of every bit, so up to 2 signal elements per bit → 2 × 10 = 20 Mbaud |
| 32 | b | 06 DBMS & SQL | Correlated subquery: each row is compared with its own department's average. IT average 60000 → Bina; HR average 40000 → Farah. Bina and Chayan is the answer against the overall average 50000 |
| 33 | b | 02 Security | UNION SELECT appends rows from another table to the page's own query result; time-based blind SQLi uses delays such as SLEEP() |
| 34 | d | 05 Digital Logic & Arch | Effective address = base register + constant displacement. Register indirect would be just (R2); immediate puts the value itself in the instruction |
| 35 | a | 08 AI/ML | RLHF = human rankings → reward model → reinforcement learning (e.g. PPO). RAG adds retrieved text to the prompt without changing weights |
| 36 | c | 03 DS & Algo | Ratios P 5, Q 4.5, R 4.5. Greedy takes P (8), and neither weight-6 item fits in the 4 left → 40. Q + R = weight 12, value 54. P + Q = weight 14 does not fit |
| 37 | d | 01 Networks | 100 × 10⁶ bit/s × 0.025 s = 2.5 × 10⁶ bits |
| 38 | a | 02 Security | HSTS makes the browser use HTTPS only for that domain for max-age seconds, so it never sends the strippable http:// request |
| 39 | a | 03 DS & Algo | 25 → 3. 47: h1 = 3 (taken), h2 = 7 − 5 = 2 → 5. 124: h1 = 3 (taken), h2 = 7 − 5 = 2 → 5 (taken) → 7. Linear probing would give 5 |
| 40 | d | 01 Networks | Split the MAC 001a2b / 3c4d5e, insert FFFE in the middle, then flip the 7th (U/L) bit of the first byte: 00 → 02 |
| 41 | c | 15 Math | 0.80 × 0.85 = 0.68 of the price is paid → 32% off, not 20 + 15 |
| 42 | c | 15 Math | Daily work A : B = 1/6 : 1/12 = 2 : 1, and they work the same days → A gets 2/3 × 9,000 = 6,000 |
| 43 | b | 15 Math | 8 = 2³, so three doubling periods → 3 × 5 = 15 years. (35 is the simple-interest answer: rate 20%, 1 + 0.2t = 8; 40 wrongly multiplies 8 × 5) |
| 44 | b | 15 Math | (1 + r)² = 7290/6250 = 1.1664 → 1 + r = 1.08. 8.32% is the simple-interest rate (1,040 ÷ 6,250 ÷ 2) |
| 45 | a | 15 Math | 0.4x = 0.25y → x/y = 0.25/0.4 = 5/8 |
| 46 | b | 16 GK | The Naf separates Teknaf (Cox's Bazar) from Myanmar's Rakhine State |
| 47 | a | 16 GK | Mahasthangarh (ancient Pundranagar) is on the Karatoya river in Bogura |
| 48 | b | 16 GK | Ngultrum (pegged to the Indian rupee); kyat = Myanmar, rufiyaa = Maldives |
| 49 | c | 16 GK | FAO is in Rome; WHO is in Geneva, UNESCO in Paris, IAEA in Vienna |
| 50 | c | 16 GK | The Hardinge railway bridge crosses the Padma (Ganges) between Pabna and Kushtia |

</details>

## Score

- Correct (C): ___  Wrong (W): ___  Blank (B): ___
- **Score = C − 0.25 × W = ___ / 50**

| Topic | Qs | Wrong |
|---|---|---|
| 01 Networks | 8 | |
| 02 Security | 5 | |
| 03 DS & Algo | 5 | |
| 04 OS & Linux | 4 | |
| 05 Digital Logic & Arch | 4 | |
| 06 DBMS & SQL | 3 | |
| 07 Programming & OOP | 3 | |
| 08 AI/ML | 2 | |
| 09–14 Others | 6 | |
| 15 Math | 5 | |
| 16 GK | 5 | |

Copy every wrong question's topic into the **Weak spots log** in `00-Plan-and-Exam-Pattern.md`.
