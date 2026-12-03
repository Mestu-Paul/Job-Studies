# Mock Test 02 — BB AD (ICT) style

> **50 questions · 60 minutes · +1 correct, −0.25 wrong, 0 blank**
> Start a 60-minute timer. No notes. Fill the answer sheet at the bottom, then open the key.

**1.** A PC is 10.8.4.25/24 with default gateway 10.8.4.1, and its ARP cache is empty. A user opens a connection to 1.1.1.1. The PC first sends an ARP request asking for the MAC address of:
- a) 1.1.1.1
- b) 10.8.4.1
- c) 10.8.4.255
- d) 10.8.4.25 (a gratuitous ARP)

**2.** Evaluate the prefix expression `- * 4 + 2 3 / 8 2`.
- a) 12
- b) 4
- c) 18
- d) 16

**3.** A developer stores customer passwords in the database as Base64 strings and says they are "encrypted". What is the main problem?
- a) Base64 is only an encoding; anyone can decode it without a key
- b) Base64 is a one-way hash, so the password can never be checked at login
- c) Base64 output is too long to fit in a database column
- d) Base64 is symmetric encryption, so the key must be rotated every month

**4.** Non-preemptive SJF scheduling is used. What is the average waiting time?

| Process | Arrival (ms) | Burst (ms) |
|---|---|---|
| P1 | 0 | 6 |
| P2 | 1 | 8 |
| P3 | 2 | 3 |
| P4 | 3 | 2 |

- a) 7.75 ms
- b) 4.25 ms
- c) 4.75 ms
- d) 5.50 ms

**5.** A 3-input XOR gate (output = A ⊕ B ⊕ C) gives 1 when:
- a) exactly two inputs are 1
- b) exactly one input is 1, and in no other case
- c) an odd number of inputs are 1
- d) all three inputs are equal

**6.** A company's DNS resolver has nothing cached for `www.example.org`. It asks a root server, which refers it to the `.org` servers, which refer it to the authoritative server for `example.org`. The queries the resolver sends to these three servers are:
- a) iterative queries
- b) recursive queries
- c) reverse lookups
- d) zone transfers

**7.** What is the output?
```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket

add_item("pen")
add_item("ink")
print(len(add_item("pad")))
```
- a) 1
- b) An error is raised
- c) 0
- d) 3

**8.** In standard SQL, how many rows does this query return?
```
Customer        Blacklist
id              cust_id
--              -------
1               2
2               NULL
3
4
```
```sql
SELECT id
FROM Customer
WHERE id NOT IN (SELECT cust_id FROM Blacklist);
```
- a) 3 rows: 1, 3, 4
- b) No rows
- c) 4 rows: 1, 2, 3, 4
- d) 1 row: 2

**9.** A technician configures a PC with IP 192.168.50.130, mask 255.255.255.128 and default gateway 192.168.50.1. Which statement is true?
- a) The gateway 192.168.50.1 is not in the PC's subnet, so the PC cannot use it
- b) 192.168.50.130 is the broadcast address of its subnet
- c) 192.168.50.130 is the network address of its subnet
- d) The PC's subnet is 192.168.50.0/25, so the settings are valid

**10.** During gradient-descent training, the loss jumps around and grows larger with every epoch instead of falling. What is the most likely cause?
- a) The training set has too many examples
- b) The learning rate is too small
- c) The model has too few input features
- d) The learning rate is too large

**11.** Which control mainly protects **integrity**, rather than confidentiality or availability?
- a) Encrypting backup tapes with AES before sending them off-site
- b) Mirroring the core banking server's disks with RAID 1
- c) Comparing a file's SHA-256 digest with a stored value to detect changes
- d) Adding a second Internet link from a different ISP

**12.** A binary search tree is searched for the key 55. Which sequence of keys **cannot** be the sequence of nodes examined?
- a) 90, 30, 70, 50, 55
- b) 30, 70, 40, 75, 55
- c) 20, 80, 60, 40, 55
- d) 10, 75, 64, 43, 60, 57, 55

**13.** An unfiltered full-wave rectifier with ideal diodes produces a pulsating output with a peak of 20 V. What is its average (DC) output voltage?
- a) 6.4 V
- b) 14.1 V
- c) 20 V
- d) 12.7 V

**14.** A system uses 16-bit logical addresses and 1 KB pages. For the logical address 0x2C5A, what are the page number and offset (in decimal)?
- a) Page 11, offset 90
- b) Page 44, offset 90
- c) Page 11, offset 602
- d) Page 2, offset 3162

**15.** Which item is matched to the **wrong** OSI layer?
- a) Hub — Physical layer
- b) MAC address — Network layer
- c) Router — Network layer
- d) Layer-2 switch — Data Link layer

**16.** What is 11011.101₂ in decimal?
- a) 27.5
- b) 26.625
- c) 27.625
- d) 27.375

**17.** What is the output?
```c
#include <stdio.h>

int main(void) {
    int x = 12, y = 10;
    printf("%d %d %d\n", x & y, x | y, x ^ y);
    return 0;
}
```
- a) `1 1 0`
- b) `14 8 6`
- c) `8 14 2`
- d) `8 14 6`

**18.** Which device sits in front of an internet banking application, inspects each HTTP/HTTPS request, and blocks attack patterns such as SQL injection and cross-site scripting?
- a) Web Application Firewall (WAF)
- b) Stateless packet-filtering router
- c) Network load balancer
- d) VPN concentrator

**19.** Starting from an empty queue, these operations run in order: enqueue 5, enqueue 8, dequeue, enqueue 3, enqueue 9, dequeue, enqueue 4. Which elements are now at the front and at the rear?
- a) Front 9, rear 4
- b) Front 4, rear 3
- c) Front 3, rear 4
- d) Front 5, rear 4

**20.** A web application issues a signed JSON Web Token (JWT) to a user after login. Which statement is correct?
- a) The payload is encrypted, so it is safe to put the user's password inside it
- b) The payload is only Base64url-encoded; the signature lets the server detect any change to it
- c) The token must be stored in a server-side session table for every user
- d) A JWT cannot carry an expiry time once it is issued

**21.** Branch servers synchronise their clocks with the head-office time server using NTP. Which port must the firewall allow?
- a) TCP 123
- b) UDP 161
- c) UDP 69
- d) UDP 123

**22.** A distributed transaction updates databases at two sites using two-phase commit. In the prepare (voting) phase, one participant votes NO. What does the coordinator do?
- a) Sends a global ABORT to all participants
- b) Commits at the sites that voted YES only
- c) Repeats the vote until every participant says YES
- d) Commits everywhere and logs the failure for later

**23.** An OS is allowed to take resources (for example, memory frames) away from a waiting process and give them to another process. Which necessary condition for deadlock does this deny?
- a) Mutual exclusion
- b) Hold and wait
- c) No preemption
- d) Circular wait

**24.** A cache has a hit time of 10 ns and a miss penalty of 100 ns, and AMAT = hit time + miss rate × miss penalty. What hit ratio is needed for an average memory access time of 15 ns?
- a) 0.90
- b) 0.95
- c) 0.85
- d) 0.99

**25.** A developer has half-finished, uncommitted changes on a feature branch. An urgent hotfix means she must switch to `main` now, without committing or losing that work. Which command should she run first?
- a) `git stash`
- b) `git reset --hard`
- c) `git revert HEAD`
- d) `git clone`

**26.** In distance-vector routing, which rule stops a router from advertising a route back out of the same interface on which it learned that route?
- a) Route poisoning
- b) Hold-down timer
- c) Triggered update
- d) Split horizon

**27.** An attacker registers `exmaplebank.com` (two letters swapped) so that customers who mistype the real domain `examplebank.com` land on a fake login page. This technique is:
- a) Pharming
- b) Typosquatting
- c) Vishing
- d) Session hijacking

**28.** The array `[3, 9, 2, 1, 4, 5]` (root at index 0) is turned into a max-heap with bottom-up heapify (sift-down from the last non-leaf node back to the root). What is the resulting array?
- a) `[9, 5, 4, 3, 2, 1]`
- b) `[9, 3, 5, 1, 4, 2]`
- c) `[9, 4, 5, 1, 3, 2]`
- d) `[9, 4, 5, 3, 1, 2]`

**29.** What is the maximum throughput (channel efficiency) of slotted ALOHA?
- a) 18.4%
- b) 50%
- c) 100%
- d) 36.8%

**30.** In Java, a class member declared with **no** access modifier can be accessed:
- a) only from classes in the same package
- b) from any class anywhere
- c) only from inside the same class
- d) only from subclasses, in any package

**31.** Path MTU discovery sends IPv4 packets with the Don't Fragment (DF) bit set. When a packet is too large for the next link, the router drops it and returns which ICMP message?
- a) Time Exceeded (Type 11)
- b) Echo Reply (Type 0)
- c) Destination Unreachable — Fragmentation Needed and DF Set (Type 3, Code 4)
- d) Source Quench (Type 4)

**32.** For a large language model, the "context window" is:
- a) the number of layers in the neural network
- b) the maximum number of tokens the model can take into account at once, prompt and output together
- c) the chat screen in which the user types prompts
- d) the date range covered by the training data

**33.** Which command shows the last 50 lines of `/var/log/syslog` and then keeps printing new lines as they are written?
- a) `tail -n 50 -f /var/log/syslog`
- b) `head -n 50 /var/log/syslog`
- c) `cat -n 50 /var/log/syslog`
- d) `less +50 /var/log/syslog`

**34.** A hypervisor feature moves a running virtual machine from one physical host to another with no noticeable downtime for its users. This is called:
- a) Snapshot
- b) Cloning
- c) P2V conversion
- d) Live migration

**35.** Remote staff log in to the bank's VPN with a password and an OTP. The RADIUS server then places each user in VLAN 30, which reaches only the loan system, and records session start and stop times. Placing the user in VLAN 30 is an example of:
- a) Authentication
- b) Authorization
- c) Accounting
- d) Identification

**36.** Several PCs in a branch received 192.168.0.x addresses and lost network access after an employee plugged a home Wi-Fi router into a LAN port. Which switch feature prevents this?
- a) Port mirroring (SPAN)
- b) Spanning Tree Protocol
- c) DHCP snooping
- d) Link aggregation (LACP)

**37.** In a typical modern multicore processor, which cache level is shared by all the cores?
- a) L3 cache
- b) L1 instruction cache
- c) L1 data cache
- d) The register file

**38.** In relational algebra, which operation picks out the tuples (rows) that satisfy a condition?
- a) Projection (π)
- b) Union (∪)
- c) Cartesian product (×)
- d) Selection (σ)

**39.** Two sorted lists of 5 and 7 elements are merged into one sorted list (as in merge sort). What is the maximum number of comparisons needed?
- a) 12
- b) 35
- c) 11
- d) 7

**40.** The regula falsi (false position) method is applied to f(x) = x² − 3 on the interval [1, 2]. What is the first approximation to the root?
- a) 1.500
- b) 1.667
- c) 1.750
- d) 1.732

**41.** A sells an article to B at a 20% profit. B sells it to C at a 10% loss. C pays Tk 5,400. What did the article cost A?
- a) Tk 4,500
- b) Tk 5,200
- c) Tk 4,860
- d) Tk 5,000

**42.** The ages of a mother and her daughter add up to 50 years. Five years ago, the mother was 7 times as old as the daughter. What is the mother's present age?
- a) 35 years
- b) 45 years
- c) 40 years
- d) 42 years

**43.** The HCF of two numbers is 12 and their LCM is 360. One number is 72. What is the other?
- a) 60
- b) 48
- c) 72
- d) 30

**44.** How many three-digit numbers with all digits different can be formed from the digits 0, 1, 2, 3, 4, 5?
- a) 120
- b) 100
- c) 180
- d) 60

**45.** A train passes a man standing on the platform in 9 seconds and passes the whole 180 m platform in 21 seconds. How long is the train?
- a) 120 m
- b) 150 m
- c) 180 m
- d) 135 m

**46.** Victory Day of Bangladesh is observed on:
- a) 16 December
- b) 26 March
- c) 21 February
- d) 17 April

**47.** The national fruit of Bangladesh is the:
- a) Mango
- b) Litchi
- c) Jackfruit
- d) Banana

**48.** The headquarters of OPEC is in:
- a) Riyadh
- b) Vienna
- c) Geneva
- d) Kuwait City

**49.** The Bank for International Settlements (BIS), often called the "central bank of central banks", is headquartered in:
- a) Washington, D.C.
- b) Frankfurt
- c) London
- d) Basel

**50.** The Shat Gambuj (Sixty Dome) Mosque, a UNESCO World Heritage Site, is in:
- a) Bagerhat
- b) Bogura
- c) Sylhet
- d) Rajshahi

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
| 1 | b | 01 Networks | 1.1.1.1 is off-subnet, so the frame goes to the default gateway: the PC ARPs for 10.8.4.1. A host never ARPs for a remote IP. |
| 2 | d | 03 DS & Algo | Scan right to left: / 8 2 = 4; + 2 3 = 5; * 4 5 = 20; − 20 4 = 16. |
| 3 | a | 02 Security | Base64 is a reversible encoding with no key, so it offers no secrecy. Passwords should be salted and hashed with a slow function (bcrypt/Argon2). |
| 4 | c | 04 OS & Linux | At t = 0 only P1 → runs 0–6. At 6 the shortest are P4 (2) → 6–8, P3 (3) → 8–11, P2 → 11–19. Waits 0, 10, 6, 3 → 19/4 = 4.75 ms. (FCFS gives 7.75; preemptive SRTF gives 4.25.) |
| 5 | c | 05 Digital Logic & Arch | XOR of several inputs = odd-parity detector: 1 when one or three inputs are 1 (1 ⊕ 1 ⊕ 1 = 1). |
| 6 | a | 01 Networks | The resolver walks the hierarchy itself, receiving referrals = iterative queries. The client's query to the resolver is the recursive one. |
| 7 | d | 07 Programming & OOP | A default argument is created once, when the function is defined, so the same list keeps growing: ["pen", "ink", "pad"] → 3. |
| 8 | b | 06 DBMS & SQL | `id NOT IN (2, NULL)` means id ≠ 2 AND id ≠ NULL; the second test is UNKNOWN for every row, so no row qualifies. Use NOT EXISTS, or filter out NULLs. |
| 9 | a | 01 Networks | Mask .128 = /25, which splits the /24 into .0–.127 and .128–.255. The PC is in 192.168.50.128/25 (network .128, broadcast .255), but the gateway .1 is in the other half, so the PC cannot reach it directly. |
| 10 | d | 08 AI/ML | Too large a step overshoots the minimum, so the loss oscillates or diverges. Too small a step only makes training slow. |
| 11 | c | 02 Security | Hash comparison detects modification = integrity. AES = confidentiality; RAID 1 and a backup ISP link = availability. |
| 12 | b | 03 DS & Algo | After visiting 70 and turning left (55 < 70), every later key must be < 70; 75 breaks this. The other sequences keep each key inside the narrowing bounds. |
| 13 | d | 13 Electronics | Full-wave V_dc = 2V_m/π = 40/3.1416 ≈ 12.7 V. Half-wave would be V_m/π ≈ 6.4 V; 14.1 V is the RMS value. |
| 14 | a | 04 OS & Linux | 1 KB = 2¹⁰ → 10 offset bits, 6 page bits. 0x2C5A = 11354 = 11 × 1024 + 90 → page 11, offset 90. |
| 15 | b | 01 Networks | A MAC address is a Layer 2 (Data Link) address; the IP address is the Layer 3 one. |
| 16 | c | 05 Digital Logic & Arch | 11011 = 16 + 8 + 2 + 1 = 27; .101 = 0.5 + 0.125 = 0.625 → 27.625. |
| 17 | d | 07 Programming & OOP | 12 = 1100, 10 = 1010. AND = 1000 = 8; OR = 1110 = 14; XOR = 0110 = 6. |
| 18 | a | 02 Security | A WAF works at Layer 7 on HTTP content (OWASP rules). Packet filters see only addresses and ports; a load balancer and a VPN concentrator do not inspect for attacks. |
| 19 | c | 03 DS & Algo | FIFO: [5] → [5,8] → remove 5 → [8] → [8,3] → [8,3,9] → remove 8 → [3,9] → [3,9,4]. Front 3, rear 4. |
| 20 | b | 11 Web | A JWS is header.payload.signature, each part Base64url — readable by anyone. The signature gives integrity, not secrecy. JWTs are stateless and normally carry an `exp` claim. |
| 21 | d | 01 Networks | NTP uses UDP 123. 161 = SNMP, 69 = TFTP. |
| 22 | a | 06 DBMS & SQL | 2PC is all-or-nothing: a single NO (or a timeout) makes the coordinator send global ABORT, and every participant rolls back. |
| 23 | c | 04 OS & Linux | Forcibly taking resources back removes the "no preemption" condition. |
| 24 | b | 05 Digital Logic & Arch | 15 = 10 + m × 100 → miss rate m = 0.05 → hit ratio 0.95. |
| 25 | a | 10 Software Eng | `git stash` saves the uncommitted changes and cleans the working tree; `git stash pop` brings them back later. `reset --hard` would throw them away. |
| 26 | d | 01 Networks | Split horizon. Route poisoning advertises a failed route with an infinite metric; hold-down ignores updates for a while. |
| 27 | b | 02 Security | Registering misspelled look-alike domains to catch typing mistakes = typosquatting. Pharming redirects the correct name through DNS or hosts-file poisoning. |
| 28 | c | 03 DS & Algo | i = 2: 2 < 5, swap → [3,9,5,1,4,2]. i = 1: 9 is larger than 1 and 4, no change. i = 0: swap with 9 → [9,3,5,1,4,2], then sift 3 down: swap with 4 → [9,4,5,1,3,2]. |
| 29 | d | 12 Data Comm | Slotted ALOHA: S_max = 1/e ≈ 36.8% at G = 1. Pure ALOHA: 1/(2e) ≈ 18.4%. |
| 30 | a | 07 Programming & OOP | No modifier = default (package-private): visible only inside the same package. `protected` adds subclasses in other packages. |
| 31 | c | 01 Networks | ICMP Type 3 Code 4 tells the sender the next-hop MTU, so it can shrink its packets. Blocking all ICMP breaks PMTUD ("black-hole" connections). |
| 32 | b | 08 AI/ML | The context window is the token limit for the input plus the generated output that the model attends to in one call. |
| 33 | a | 04 OS & Linux | `tail -n 50` prints the last 50 lines; `-f` follows the file as it grows. |
| 34 | d | 09 Cloud | Live migration (for example VMware vMotion) copies memory pages while the VM runs, then switches over in milliseconds. |
| 35 | b | 02 Security | Password + OTP = authentication; deciding what the user can reach (VLAN 30) = authorization; logging session times = accounting. |
| 36 | c | 01 Networks | DHCP snooping trusts DHCP offers only on uplink ports and drops them from access ports, blocking rogue DHCP servers. |
| 37 | a | 05 Digital Logic & Arch | L1 (and usually L2) are private to each core; the larger, slower L3 (last-level cache) is shared. |
| 38 | d | 06 DBMS & SQL | σ selects rows; π projects (picks) columns. |
| 39 | c | 03 DS & Algo | Each comparison places one element; in the worst case the last element is placed without a comparison → 5 + 7 − 1 = 11. |
| 40 | b | 14 Discrete/TOC/Numerical | f(1) = −2, f(2) = 1. x = [a·f(b) − b·f(a)] / [f(b) − f(a)] = [1 − (−4)] / 3 = 5/3 ≈ 1.667. (Bisection would give 1.5; the true root is √3 ≈ 1.732.) |
| 41 | d | 15 Math | Cost × 1.2 × 0.9 = 5400 → cost = 5400 / 1.08 = Tk 5,000. |
| 42 | c | 15 Math | M + D = 50 and M − 5 = 7(D − 5) → M = 7D − 30 → 8D = 80 → D = 10, M = 40. |
| 43 | a | 15 Math | Product of the numbers = HCF × LCM = 12 × 360 = 4320 → 4320 / 72 = 60. Check: HCF(72, 60) = 12, LCM = 360. |
| 44 | b | 15 Math | Hundreds digit: 5 choices (not 0); tens: 5 left; units: 4 left → 5 × 5 × 4 = 100. |
| 45 | d | 15 Math | Length L = 9v and L + 180 = 21v → 12v = 180 → v = 15 m/s → L = 135 m. |
| 46 | a | 16 GK | Pakistani forces surrendered in Dhaka on 16 December 1971. 26 March = Independence Day; 21 February = Language Martyrs' Day; 17 April = Mujibnagar government's oath. |
| 47 | c | 16 GK | Jackfruit is the national fruit; the mango tree is the national tree. |
| 48 | b | 16 GK | OPEC (founded in Baghdad, 1960) has been headquartered in Vienna, Austria, since 1965. |
| 49 | d | 16 GK | The BIS (1930) is in Basel, Switzerland; the Basel Committee on Banking Supervision is hosted there. |
| 50 | a | 16 GK | Built by Khan Jahan Ali in the 15th century; part of the "Historic Mosque City of Bagerhat", inscribed in 1985. |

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
