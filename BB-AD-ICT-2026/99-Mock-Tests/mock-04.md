# Mock Test 04 — BB AD (ICT) style

> **50 questions · 60 minutes · +1 correct, −0.25 wrong, 0 blank**
> Start a 60-minute timer. No notes. Fill the answer sheet at the bottom, then open the key.

**1.** What is the minimum number of states in a DFA over {0, 1} that accepts exactly the strings ending in `01`?
- a) 4
- b) 2
- c) 5
- d) 3

**2.** A link uses 3-bit sequence numbers (0–7). What is the maximum sender window for Go-Back-N and for Selective Repeat?
- a) Go-Back-N 4, Selective Repeat 7
- b) Go-Back-N 7, Selective Repeat 4
- c) Go-Back-N 8, Selective Repeat 8
- d) Go-Back-N 7, Selective Repeat 7

**3.** Which IPv6 base-header field does the job of IPv4's TTL?
- a) Hop Limit
- b) Traffic Class
- c) Flow Label
- d) Next Header

**4.** A little-endian CPU stores the 32-bit value `0x12345678` at byte address 2000. Which byte is at address 2001?
- a) `0x12`
- b) `0x78`
- c) `0x56`
- d) `0x34`

**5.** Which Wi-Fi router feature should be disabled because its 8-digit PIN is checked in two halves and can be brute-forced in at most about 11,000 guesses?
- a) 802.1X/EAP authentication
- b) Protected Management Frames
- c) WPS (Wi-Fi Protected Setup)
- d) WPA3-SAE

**6.** A stack (zero-address) machine runs `PUSH A`, `PUSH B`, `ADD`, `PUSH C`, `MUL`, `POP X`. What does X hold?
- a) (A + B) × C
- b) A × C + B
- c) A + B × C
- d) A × B + C

**7.** Using the Optimal page-replacement algorithm with 3 frames (initially empty), how many page faults occur for this reference string?

```
2 3 4 2 1 3 7 5 4 3 2 3
```
- a) 7
- b) 9
- c) 10
- d) 6

**8.** How does eBGP prevent routing loops between autonomous systems?
- a) Recomputing an SPF tree for each area
- b) A maximum hop count of 15
- c) Split horizon with poison reverse
- d) A router rejects any route whose AS_PATH already contains its own AS number

**9.** Using the dynamic-programming LCS table, what is the length of the longest common subsequence of `BANKING` and `BAKING`?
- a) 5
- b) 4
- c) 6
- d) 7

**10.** A `LoanApplicationService.apply()` method gives the mobile app one simple call, while internally it talks to the credit-check, KYC, document-storage and core-banking subsystems. Which design pattern is this?
- a) Prototype
- b) Proxy
- c) Builder
- d) Facade

**11.** A password is 8 characters, each chosen from 62 symbols (a–z, A–Z, 0–9). An offline attacker with stolen fast hashes tries 10¹⁰ guesses per second. About how long does it take to try every possible password?
- a) About 6 hours
- b) About 7 years
- c) About 25 days
- d) About 6 minutes

**12.** A JK flip-flop starts with Q = 0. Four clock edges arrive with (J, K) = (1, 0), (1, 1), (0, 0), (1, 1). What is Q after each edge?
- a) 1, 1, 1, 0
- b) 1, 0, 0, 1
- c) 1, 0, 1, 0
- d) 0, 1, 1, 0

**13.** A bank's cloud team writes its networks, VMs and load balancers as declarative code files kept in Git, and a tool such as Terraform creates or updates them to match. This practice is called:
- a) Configuration drift
- b) Platform as a Service (PaaS)
- c) Serverless computing
- d) Infrastructure as Code (IaC)

**14.** At the end of each sprint, a Scrum team meets to inspect how it worked — people, tools, process — and agree on improvements for the next sprint. This event is the:
- a) Sprint Review
- b) Sprint Retrospective
- c) Sprint Planning
- d) Daily Scrum

**15.** Activities (start, finish): A(1, 3), B(2, 5), C(4, 6), D(6, 8), E(5, 9), F(8, 10), G(9, 12), H(11, 13). An activity may start at the moment the previous one finishes. How many activities does the greedy earliest-finish-time method select?
- a) 4
- b) 3
- c) 6
- d) 5

**16.** An IEEE 802.1Q trunk between two switches carries VLANs 10, 20 and 99, and VLAN 99 is configured as the native VLAN on both ends. Which frames cross the trunk **without** a VLAN tag?
- a) Frames of VLAN 99
- b) None — every frame on a trunk is tagged
- c) All frames — only access ports add tags
- d) Frames of VLAN 1, always

**17.** What is the output?

```python
def add(item, bucket=[]):
    bucket.append(item)
    return bucket

add(1)
add(2)
print(add(3))
```
- a) `[3]`
- b) A `TypeError` is raised
- c) `[1, 2, 3]`
- d) `[1, 3]`

**18.** A logged-in customer opens `https://ibank.example/statement?acct=100234`, edits the URL to `acct=100235`, and sees another customer's statement. What is the vulnerability?
- a) Session fixation
- b) Insecure direct object reference (broken access control)
- c) Reflected cross-site scripting
- d) SQL injection

**19.** A user reports intermittent slowness to the head-office server. Which single Windows command traces the route and then reports packet-loss percentages for each hop over a sampling period?
- a) `nslookup`
- b) `tracert`
- c) `pathping`
- d) `ping -t`

**20.** Alice and Bob use Diffie-Hellman with p = 23 and g = 5. Alice's secret is a = 6 and Bob's is b = 15. What shared key do they compute?
- a) 19
- b) 14
- c) 2
- d) 8

**21.** Which REST endpoint design best fetches all transactions of account 42?
- a) `GET /accounts/42/transactions`
- b) `DELETE /accounts/42/transactions`
- c) `POST /getTransactions?account=42`
- d) `GET /getAllTransactionsForAccount/42`

**22.** A bank officer pastes three examples of 'complaint → category' into a chatbot prompt, followed by a new complaint, and the LLM classifies it correctly without any retraining. This is called:
- a) Reinforcement learning
- b) Transfer learning by retraining the last layer
- c) Fine-tuning
- d) Few-shot (in-context) learning

**23.** An 8-bit ALU computes `0x35 − 0x4A` by two's complement addition. What is the 8-bit result?
- a) `0x15`
- b) `0x95`
- c) `0xEA`
- d) `0xEB`

**24.** What does the call `p(13)` print?

```c
void p(int n) {
    if (n == 0) return;
    p(n / 2);
    printf("%d", n % 2);
}
```
- a) `0110`
- b) `1011`
- c) `1101`
- d) `13`

**25.** What is the output?

```c
#include <stdio.h>
int counter(void) {
    static int c = 5;
    return c--;
}
int main(void) {
    int a = counter();
    int b = counter();
    printf("%d %d %d", a, b, counter());
    return 0;
}
```
- a) `4 3 2`
- b) `5 4 3`
- c) `5 4 4`
- d) `5 5 5`

**26.** This ACL is applied inbound on the router interface facing the 192.168.5.0/24 LAN:

```
access-list 120 permit tcp 192.168.5.0 0.0.0.255 host 10.1.1.10 eq 443
access-list 120 deny   ip  192.168.5.0 0.0.0.255 host 10.1.1.10
access-list 120 permit ip  192.168.5.0 0.0.0.255 any
```

Which packet from host 192.168.5.20 is **dropped**?
- a) HTTPS (TCP 443) to 10.1.1.10
- b) HTTP (TCP 80) to 10.1.1.11
- c) SSH (TCP 22) to 10.1.1.10
- d) DNS (UDP 53) to 8.8.8.8

**27.** A hash table has 11 slots (0–10), h(k) = k mod 11, and quadratic probing (h + i²) mod 11 for i = 0, 1, 2, … The keys 22, 33, 44, 55 are inserted in that order into the empty table. Where does 55 go?
- a) Slot 9
- b) Slot 3
- c) Slot 4
- d) Slot 2

**28.** An admin runs `chmod 4755 /usr/local/bin/backup`. What does `ls -l` show as its permission string?
- a) `-rwxr-xr-t`
- b) `-rwxr-sr-x`
- c) `-rwsr-xr-x`
- d) `-rwSr-xr-x`

**29.** R(A, B, C, D, E) has the functional dependencies A → C, CD → E and E → B. Which is a candidate key?
- a) AD
- b) DE
- c) ACD
- d) A

**30.** A host is 172.20.77.200/19. Which of these addresses is in the **same** subnet?
- a) 172.20.95.10
- b) 172.20.63.250
- c) 172.21.77.200
- d) 172.20.96.1

**31.** Two identical lamps rated 100 W, 230 V are connected in series across a 230 V supply. Assuming each filament's resistance stays constant, what total power do they draw?
- a) 25 W
- b) 50 W
- c) 100 W
- d) 200 W

**32.** A remote officer's VPN client sends only traffic for the bank's 10.0.0.0/8 networks through the IPsec tunnel, while web browsing goes straight out through the home ISP. This setup is called:
- a) NAT traversal
- b) IPsec transport mode
- c) Full tunnelling
- d) Split tunnelling

**33.** On a systemd-based Linux server, what does `sudo systemctl enable --now nginx` do?
- a) Starts nginx immediately and also sets it to start automatically at every boot
- b) Reloads nginx's configuration without restarting it
- c) Only sets nginx to start at boot; it is not started now
- d) Only starts nginx now; it will not start after a reboot

**34.** A bank's transaction table has grown too big for one server, so its rows are split by `branch_id` across several database servers, each holding a different set of rows. This is called:
- a) Master–slave replication
- b) Vertical partitioning
- c) Sharding (horizontal partitioning)
- d) Denormalisation

**35.** An undirected graph has these edges: A–B 4, A–C 3, B–C 1, B–D 2, C–D 4, C–E 6, D–E 5, A–E 8. Which of these edges is **not** in its minimum spanning tree?
- a) A–C
- b) B–D
- c) D–E
- d) C–E

**36.** A TCP connection uses a 65,535-byte receive window (no window scaling) over a path with a 40 ms round-trip time. What is the maximum throughput?
- a) About 26.2 Mbps
- b) About 13.1 Mbps
- c) About 104.9 Mbps
- d) About 1.6 Mbps

**37.** `Customer` has ids 1, 2, 3. `Loan(cust_id, type)` has rows (1, HOME), (1, CAR), (2, CAR). How many rows does this query return?

```sql
SELECT c.id, l.type
FROM Customer c
LEFT JOIN Loan l ON c.id = l.cust_id
WHERE l.type = 'CAR';
```
- a) 4
- b) 2
- c) 1
- d) 3

**38.** One-dimensional points {1, 3, 5, 10, 12, 20} are clustered with k-means (k = 2), starting from centroids 3 and 12. What are the centroids after the first update step?
- a) 4.5 and 16
- b) 3 and 12
- c) 3 and 11
- d) 3 and 14

**39.** Two threads share semaphores S and Q, both initialised to 1:

```
T1: wait(S); wait(Q); transfer(); signal(Q); signal(S);
T2: wait(Q); wait(S); audit();    signal(S); signal(Q);
```

What can go wrong, and what is the usual fix?
- a) Deadlock if T1 holds S while T2 holds Q; make both threads acquire S before Q
- b) Starvation of T2 only; give T2 a higher priority
- c) Busy waiting; add sleep() between the two waits
- d) A race on S; turn S into a counting semaphore of 2

**40.** The ISP drops anything above 50 Mbps on a branch's WAN link. The branch router should smooth its own outbound traffic to 50 Mbps by buffering bursts instead of letting the ISP drop them. Which QoS tool is this?
- a) Traffic policing
- b) Low-latency queuing (LLQ)
- c) WRED
- d) Traffic shaping

**41.** Two numbers are in the ratio 5 : 7. If 6 is subtracted from each, the ratio becomes 2 : 3. What is the larger number?
- a) 35
- b) 42
- c) 28
- d) 49

**42.** The average age of 30 staff members is 35 years. When the manager's age is included, the average rises by 1 year. What is the manager's age?
- a) 66
- b) 36
- c) 65
- d) 70

**43.** A bag holds 3 red and 5 blue balls. One ball is drawn, put back, and a second ball is drawn. What is the probability that both are the same colour?
- a) 1/2
- b) 17/32
- c) 15/32
- d) 13/28

**44.** An article sold at a 10% loss would have given a 5% gain if it had been sold for Tk 90 more. What is its cost price?
- a) Tk 450
- b) Tk 750
- c) Tk 600
- d) Tk 900

**45.** Find the next term: 4, 9, 25, 49, 121, ?
- a) 225
- b) 169
- c) 144
- d) 196

**46.** The World Economic Outlook report is published by the:
- a) OECD
- b) World Trade Organization
- c) International Monetary Fund (IMF)
- d) World Bank

**47.** Tanguar Haor, a Ramsar-listed wetland, is in which district?
- a) Sylhet
- b) Sunamganj
- c) Netrokona
- d) Moulvibazar

**48.** UNESCO is headquartered in:
- a) New York
- b) Rome
- c) Paris
- d) Geneva

**49.** The ruins of Paharpur (Somapura Mahavihara), a UNESCO World Heritage Site, are in which district?
- a) Dinajpur
- b) Bogura
- c) Joypurhat
- d) Naogaon

**50.** The International Court of Justice (ICJ) sits in:
- a) The Hague
- b) New York
- c) Geneva
- d) Brussels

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
| 1 | d | 14 Discrete/TOC/Numerical | The DFA must remember: no useful suffix, last symbol 0, last two symbols 01 (accepting) — 3 states |
| 2 | b | 12 Data Comm | With m-bit numbers: Go-Back-N ≤ 2ᵐ − 1 = 7; Selective Repeat ≤ 2ᵐ⁻¹ = 4, so old and new frames cannot be confused |
| 3 | a | 01 Networks | Each router decrements Hop Limit and drops the packet at 0. Next Header replaces Protocol; Traffic Class replaces ToS |
| 4 | c | 05 Digital Logic & Arch | Little-endian puts the least significant byte first: 2000 = 78, 2001 = 56, 2002 = 34, 2003 = 12 |
| 5 | c | 02 Security | The 8th PIN digit is a checksum and the router confirms the first 4 digits separately: 10⁴ + 10³ = 11,000 tries |
| 6 | a | 05 Digital Logic & Arch | ADD pops B and A and pushes A + B; MUL pops C and (A + B) and pushes the product; POP X stores it |
| 7 | a | 04 OS & Linux | 2, 3, 4 fault; 2 hit; 1 evicts 2 (used furthest ahead); 3 hit; 7 evicts 1; 5 evicts 7; 4, 3 hit; 2 evicts 5 or 4 (neither is used again); 3 hit → 7 faults. FIFO gives 9, LRU 10 |
| 8 | d | 01 Networks | BGP is path-vector: the AS_PATH lists every AS the route has crossed. Hop count 15 is RIP; SPF areas are OSPF |
| 9 | c | 03 DS & Algo | BAKING is itself a subsequence of B-A-(N)-K-I-N-G, so the LCS is the whole of BAKING = 6 |
| 10 | d | 07 Programming & OOP | A facade offers a single simplified interface over a complex set of subsystems; a proxy stands in for one object with the same interface |
| 11 | a | 02 Security | 62⁸ ≈ 2.18 × 10¹⁴; ÷ 10¹⁰ ≈ 21,800 s ≈ 6 hours — why fast hashes such as plain MD5/SHA are unsafe for passwords |
| 12 | b | 05 Digital Logic & Arch | (1,0) set → 1; (1,1) toggle → 0; (0,0) hold → 0; (1,1) toggle → 1 |
| 13 | d | 09 Cloud | IaC makes infrastructure repeatable, reviewable and version-controlled; configuration drift is the problem it prevents |
| 14 | b | 10 Software Eng | The Retrospective improves the way of working; the Sprint Review inspects the product increment with stakeholders |
| 15 | d | 03 DS & Algo | Sorted by finish: A(3) → C(4–6) → D(6–8) → F(8–10) → H(11–13); B, E, G overlap. Earliest-finish greedy is optimal here |
| 16 | a | 01 Networks | 802.1Q sends the native VLAN untagged; it is VLAN 1 only by default, and here it was changed to 99 |
| 17 | c | 07 Programming & OOP | The default list is created once, when the function is defined, so every call that omits bucket appends to the same list |
| 18 | b | 02 Security | The server trusts the account number in the request without checking that it belongs to the logged-in user |
| 19 | c | 01 Networks | pathping = tracert + repeated pings to every hop with per-hop loss statistics; tracert shows only the hops and three RTTs |
| 20 | c | 02 Security | A = 5⁶ mod 23 = 8; B = 5¹⁵ mod 23 = 19; key = 19⁶ mod 23 = 8¹⁵ mod 23 = 2. (8 and 19 are the public values) |
| 21 | a | 11 Web | REST uses nouns for resources in the URI and the HTTP method for the action; GET is the safe read method |
| 22 | d | 08 AI/ML | Examples in the prompt guide the model at inference time; no weights change. Fine-tuning updates weights |
| 23 | d | 05 Digital Logic & Arch | 53 − 74 = −21; two's complement of 21 (0x15) is 0xEB. 0xEA is the one's complement; 0x95 is −21 in sign-magnitude |
| 24 | c | 03 DS & Algo | Calls go 13 → 6 → 3 → 1 → 0; printing happens on the way back: 1 (from 1), 1 (from 3), 0 (from 6), 1 (from 13) — 13 in binary |
| 25 | b | 07 Programming & OOP | The static c is initialised once and keeps its value; post-decrement returns the old value: 5, then 4, then 3 |
| 26 | c | 01 Networks | ACLs stop at the first match: HTTPS to .10 matches line 1 (permit); any other traffic to .10 matches line 2 (deny); everything else matches line 3 (permit) |
| 27 | a | 03 DS & Algo | All hash to 0. 22 → 0; 33 → 1; 44 → 0, 1 taken → 4; 55 → 0, 1, 4 taken → 0 + 9 = 9. Linear probing would give 3 |
| 28 | c | 04 OS & Linux | The leading 4 is setuid: s in the owner's execute position. 2 would be setgid (group s), 1 the sticky bit (t). Capital S means setuid without execute |
| 29 | a | 06 DBMS & SQL | A and D never appear on a right side, so both are in every key. (AD)⁺ = A, D, C, E, B = all. ACD is a super key but not minimal |
| 30 | a | 01 Networks | /19 → block size 32 in the third octet: 64–95. Subnet 172.20.64.0 – 172.20.95.255 |
| 31 | b | 13 Electronics | Each R = 230² / 100 = 529 Ω; in series 1,058 Ω; P = 230² / 1,058 = 50 W (each lamp 25 W) |
| 32 | d | 02 Security | Split tunnelling saves bandwidth but leaves Internet traffic outside the bank's inspection; full tunnelling sends everything through the VPN |
| 33 | a | 04 OS & Linux | `enable` creates the boot-time links and `--now` also starts the unit; `start` alone does not survive a reboot |
| 34 | c | 06 DBMS & SQL | Each shard holds different rows; replication keeps full copies of the same rows; vertical partitioning splits columns |
| 35 | d | 03 DS & Algo | Kruskal: B–C 1, B–D 2, A–C 3, (A–B 4 and C–D 4 make cycles), D–E 5 → total 11. C–E 6 would close a cycle |
| 36 | b | 01 Networks | At most one window per RTT: 65,535 × 8 bits ÷ 0.040 s ≈ 13.1 Mbps. 1.6 is the figure in MB/s, 26.2 wrongly uses a 20 ms one-way delay |
| 37 | b | 06 DBMS & SQL | The LEFT JOIN gives 4 rows (1 HOME, 1 CAR, 2 CAR, 3 NULL), then WHERE drops HOME and the NULL row → 2. Putting the filter in the ON clause instead would keep customer 3 → 3 rows |
| 38 | d | 08 AI/ML | Assign to nearest: {1, 3, 5} → 3, {10, 12, 20} → 12. New means: 9/3 = 3 and 42/3 = 14 |
| 39 | a | 04 OS & Linux | Opposite lock order creates circular wait. A single global lock order removes the circular-wait condition |
| 40 | d | 01 Networks | Shaping queues the excess and sends it later; policing (what the ISP does) drops or re-marks it |
| 41 | b | 15 Math | (5x − 6) : (7x − 6) = 2 : 3 → 15x − 18 = 14x − 12 → x = 6; numbers 30 and 42 |
| 42 | a | 15 Math | 31 × 36 − 30 × 35 = 1,116 − 1,050 = 66 |
| 43 | b | 15 Math | (3/8)² + (5/8)² = 9/64 + 25/64 = 34/64 = 17/32. 13/28 is the answer without replacement |
| 44 | c | 15 Math | The gap between −10% and +5% is 15% of cost = Tk 90 → cost = Tk 600 |
| 45 | b | 15 Math | Squares of consecutive primes: 2², 3², 5², 7², 11², so next is 13² = 169 |
| 46 | c | 16 GK | The IMF publishes the World Economic Outlook twice a year; the World Bank publishes Global Economic Prospects |
| 47 | b | 16 GK | Tanguar Haor lies in Sunamganj and became Bangladesh's second Ramsar site in 2000 |
| 48 | c | 16 GK | UNESCO = Paris; WHO = Geneva; UN = New York; FAO = Rome |
| 49 | d | 16 GK | Somapura Mahavihara is at Paharpur in Badalgachhi upazila, Naogaon |
| 50 | a | 16 GK | The ICJ, the UN's principal judicial organ, sits in the Peace Palace in The Hague, Netherlands |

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
