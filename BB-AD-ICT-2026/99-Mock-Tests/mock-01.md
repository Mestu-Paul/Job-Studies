# Mock Test 01 — BB AD (ICT) style

> **50 questions · 60 minutes · +1 correct, −0.25 wrong, 0 blank**
> Start a 60-minute timer. No notes. Fill the answer sheet at the bottom, then open the key.

**1.** A bank's mail gateway checks the SPF policy of a sender's domain to catch spoofed email. In which DNS record type does a domain publish its SPF policy?
- a) MX
- b) PTR
- c) TXT
- d) SOA

**2.** What is the postfix form of `(A + B) * (C - D) / E`?
- a) `A B + C D - E / *`
- b) `A B + C D - * E /`
- c) `A B C D + - * E /`
- d) `A B + * C D - E /`

**3.** While a salary file travels from the HR system to the payment server, an attacker changes one employee's beneficiary account number. The file still arrives on time and nobody else sees its contents. Which security goal has been violated?
- a) Confidentiality
- b) Availability
- c) Non-repudiation
- d) Integrity

**4.** Four processes are scheduled with FCFS. What is the average turnaround time?

| Process | Arrival (ms) | Burst (ms) |
|---|---|---|
| P1 | 0 | 5 |
| P2 | 1 | 3 |
| P3 | 2 | 8 |
| P4 | 3 | 6 |

- a) 5.75 ms
- b) 11.25 ms
- c) 12.75 ms
- d) 10.50 ms

**5.** Convert 237₈ to hexadecimal.
- a) 9F
- b) 9E
- c) 8F
- d) A7

**6.** A bank's internet banking server has the private address 10.20.1.15. It must always be reachable from the Internet at the public address 203.0.113.25, and no other host shares that public address. Which NAT type fits?
- a) PAT (NAT overload)
- b) Dynamic NAT from an address pool
- c) Static NAT (fixed one-to-one mapping)
- d) NAT64

**7.** What is the output?
```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(len(a | b), sorted(a - b), a & b == {3, 4})
```
- a) `5 [1, 2] True`
- b) `7 [1, 2] True`
- c) `5 [1, 2, 5] False`
- d) `5 [5] True`

**8.** A table `Enrollment(StudentID, CourseID, CourseTitle, CourseFee)` holds course details in every enrolment row. Only one student is enrolled in "Cyber Law". When that student's row is deleted, the title and fee of Cyber Law disappear from the database too. This is:
- a) an insertion anomaly
- b) an update anomaly
- c) a lost update
- d) a deletion anomaly

**9.** What is the broadcast address of the subnet containing 10.45.77.200/21?
- a) 10.45.77.255
- b) 10.45.79.255
- c) 10.45.72.255
- d) 10.45.95.255

**10.** The `temperature` setting of an LLM chatbot is raised from 0.2 to 1.2. What is the most likely effect?
- a) It answers faster because it generates fewer tokens
- b) It can read longer documents in a single prompt
- c) Its word choices become more varied and less predictable
- d) Its training data is updated with newer facts

**11.** Which statement correctly contrasts hashing with encryption?
- a) Hashing is one-way and gives a fixed-length output; encryption can be reversed with the right key
- b) Hashing needs a secret key; encryption does not
- c) Both can be reversed, but hashing is faster
- d) Encryption always gives a fixed-length output, whatever the input size

**12.** The keys 40, 20, 60, 10, 30, 50, 70, 25 are inserted in that order into an empty binary search tree. At which level is 25? (The root is at level 0.)
- a) 1
- b) 2
- c) 4
- d) 3

**13.** A 5.1 V Zener diode voltage regulator is fed from a 12 V DC supply through a 230 Ω series resistor. While the Zener is regulating, what current flows through the series resistor?
- a) 52 mA
- b) 30 mA
- c) 22 mA
- d) 69 mA

**14.** A Linux server's crontab contains this line. When does the script run?
```
30 2 * * 1-5 /opt/scripts/eod_backup.sh
```
- a) At 02:30 every day of the month
- b) At 02:00 on the 30th of every month
- c) At 02:30 every Monday to Friday
- d) Every 30 minutes between 01:00 and 05:00

**15.** Linux `traceroute` sends its probes as UDP datagrams to high, unused port numbers. How does it know a probe has reached the destination host itself?
- a) The destination returns ICMP Time Exceeded
- b) The destination returns ICMP Echo Reply
- c) The destination returns ICMP Redirect
- d) The destination returns ICMP Destination Unreachable (Port Unreachable)

**16.** A program running on a direct-mapped cache keeps alternating between two memory blocks that map to the same cache line, so each access evicts the other, even though most of the cache is empty. What kind of misses are these?
- a) Conflict misses
- b) Compulsory (cold) misses
- c) Capacity misses
- d) Coherence misses

**17.** What is the output?
```c
#include <stdio.h>

int main(void) {
    int a[] = {5, 10, 15, 20, 25};
    int *p = a;
    p += 2;
    *p += *(p - 1);
    p++;
    printf("%d %d\n", *p, a[2]);
    return 0;
}
```
- a) `15 25`
- b) `25 20`
- c) `20 25`
- d) `20 15`

**18.** A bank's public web server sits in the DMZ. It must read customer data from a Microsoft SQL Server database (TCP 1433) on the internal LAN. Which firewall policy is best?
- a) Allow all traffic from the DMZ to the internal LAN, because the DMZ belongs to the bank
- b) Allow only TCP 1433 from the web server's IP to the database server's IP; deny all other DMZ-to-internal traffic
- c) Move the database server into the DMZ and allow any Internet host to reach it on TCP 1433
- d) Allow TCP 1433 from the Internet directly to the database server

**19.** A queue is built from two stacks: enqueue pushes onto S1; dequeue pops from S2, and only when S2 is empty are all items moved from S1 to S2 first. Over a long sequence of operations, what is the amortised cost per operation?
- a) O(n)
- b) O(log n)
- c) O(n log n)
- d) O(1)

**20.** JavaScript on `https://app.bank.example` calls an API at `https://api.bank.example`, and the browser reports a CORS error. Which response header must the API send to allow the page to read the response?
- a) `Access-Control-Allow-Origin: https://app.bank.example`
- b) `Content-Security-Policy: default-src 'self'`
- c) `Strict-Transport-Security: max-age=31536000`
- d) `X-Frame-Options: DENY`

**21.** Application servers must reach a MySQL database server through a firewall. Which port should be opened, assuming MySQL's default?
- a) TCP 1433
- b) TCP 3306
- c) TCP 5432
- d) TCP 1521

**22.** How many rows does the query return?
```
Loan
branch | amount
-------+-------
Dhaka  | 500
Dhaka  | 300
Ctg    | 200
Ctg    | 900
Sylhet | 400
Dhaka  | 100
Sylhet | 50
```
```sql
SELECT branch, SUM(amount)
FROM Loan
WHERE amount >= 100
GROUP BY branch
HAVING SUM(amount) >= 450;
```
- a) 1
- b) 3
- c) 2
- d) 7

**23.** A system has 10 instances of one resource type. Using the Banker's algorithm, which is a safe sequence for this state?

| Process | Max need | Allocated |
|---|---|---|
| P1 | 7 | 3 |
| P2 | 4 | 2 |
| P3 | 6 | 3 |

- a) P2, P3, P1
- b) P1, P2, P3
- c) P3, P2, P1
- d) No safe sequence exists; the state is unsafe

**24.** By De Morgan's theorem, a 2-input NAND gate is equivalent to:
- a) an AND gate followed by a buffer
- b) a NOR gate with both inputs inverted
- c) an AND gate with both inputs inverted
- d) an OR gate with both inputs inverted

**25.** A library follows semantic versioning and is at version 2.4.1. The next release removes a public function that existing clients call. What should the new version number be?
- a) 2.4.2
- b) 2.5.0
- c) 3.0.0
- d) 2.4.1-patch

**26.** Which metric does OSPF use to choose the best path?
- a) Hop count, with a maximum of 15
- b) Cost, derived from interface bandwidth
- c) Delay and reliability only
- d) AS-path length

**27.** An officer receives an email that is an exact copy of a genuine notification she got yesterday from a vendor — same wording, same layout — except that the link now points to a fake site, with the note "Resending with the updated link". This attack is:
- a) Clone phishing
- b) Whaling
- c) Vishing
- d) Pharming

**28.** In a binary min-heap of n elements, which operation takes O(1) time?
- a) Inserting a new key
- b) Deleting the minimum key
- c) Searching for an arbitrary key
- d) Reading the minimum key

**29.** The data bits 1101 are sent with a CRC using the generator polynomial x³ + x + 1 (1011). What remainder (CRC bits) is appended?
- a) 011
- b) 001
- c) 100
- d) 110

**30.** What is the output?
```java
public class Main {
    static void update(int[] balances, int bonus) {
        balances[0] += bonus;
        bonus = 0;
    }

    public static void main(String[] args) {
        int[] balances = {100, 200};
        int bonus = 50;
        update(balances, bonus);
        System.out.println(balances[0] + " " + bonus);
    }
}
```
- a) `100 50`
- b) `150 0`
- c) `150 50`
- d) `100 0`

**31.** Which OSI layer adds a trailer containing the Frame Check Sequence (FCS), used to detect bit errors on a link?
- a) Data Link
- b) Network
- c) Transport
- d) Physical

**32.** In k-means clustering, the "elbow method" is used to:
- a) pick the initial centroids at random
- b) measure accuracy against labelled data
- c) speed up the distance calculations
- d) choose a suitable number of clusters, k

**33.** An inverted page table has:
- a) one entry for every virtual page of every process
- b) one entry for every page in the swap area
- c) one entry for every physical frame of memory
- d) exactly one entry per process

**34.** What does the `-p 8080:80` option mean in `docker run -d -p 8080:80 nginx`?
- a) Container port 8080 is published on host port 80
- b) Requests to port 8080 on the host are forwarded to port 80 inside the container
- c) The container may use 8080 MB of memory and 80% of the CPU
- d) Nginx starts 80 worker processes on port 8080

**35.** In the AAA framework, in which order are the functions normally carried out when a user connects?
- a) Authentication → Authorization → Accounting
- b) Authorization → Authentication → Accounting
- c) Accounting → Authentication → Authorization
- d) Authentication → Accounting → Authorization

**36.** A PC gets a DHCP lease of 8 hours. If nothing goes wrong, how long after getting the lease does it first try to renew it with the same server (the T1 timer)?
- a) 1 hour
- b) 7 hours
- c) 8 hours
- d) 4 hours

**37.** A memory chip is organised as 2K × 8. How many address lines and data lines does it have?
- a) 8 address, 11 data
- b) 11 address, 8 data
- c) 2 address, 8 data
- d) 16 address, 8 data

**38.** Which join returns every row from both tables, filling the columns with NULL where a row has no match on the other side?
- a) INNER JOIN
- b) LEFT OUTER JOIN
- c) FULL OUTER JOIN
- d) CROSS JOIN

**39.** Which sorting algorithm guarantees O(n log n) worst-case time while sorting in place with O(1) extra memory?
- a) Heap sort
- b) Merge sort
- c) Quicksort
- d) Insertion sort

**40.** A DFA over {0, 1} has start state q0 and the single accepting state q2. Which string does it accept?

| State | on 0 | on 1 |
|---|---|---|
| q0 (start) | q1 | q0 |
| q1 | q1 | q2 |
| q2 (accept) | q1 | q0 |

- a) 0110
- b) 1010
- c) 0011
- d) 1101

**41.** A shop cuts the price of a product by 20%, and the number of units sold rises by 30%. What happens to the shop's revenue from that product?
- a) 10% increase
- b) 4% decrease
- c) 4% increase
- d) 6% increase

**42.** A and B together can finish a job in 12 days. A alone can finish it in 20 days. How many days would B alone take?
- a) 30
- b) 8
- c) 32
- d) 24

**43.** Find the next term: 2, 5, 10, 17, 26, ?
- a) 35
- b) 37
- c) 36
- d) 39

**44.** Two fair dice are thrown. What is the probability of getting at least one six?
- a) 1/6
- b) 1/3
- c) 10/36
- d) 11/36

**45.** Three bells ring at intervals of 6, 8 and 12 minutes. They ring together at 9:00 AM. When will they next ring together?
- a) 9:24 AM
- b) 9:26 AM
- c) 9:48 AM
- d) 9:36 AM

**46.** The SAARC Secretariat is located in:
- a) Dhaka
- b) Kathmandu
- c) New Delhi
- d) Colombo

**47.** In which year was the Bangladesh part of the Sundarbans inscribed as a UNESCO World Heritage Site?
- a) 1987
- b) 2001
- c) 1997
- d) 1992

**48.** The central bank of the United States is the:
- a) Bank of America
- b) US Department of the Treasury
- c) World Bank
- d) Federal Reserve System

**49.** The World Trade Organization (WTO) is headquartered in:
- a) New York
- b) Geneva
- c) Paris
- d) Brussels

**50.** The boundary drawn in 1947 to partition British India, including the border of East Bengal (now Bangladesh), is known as the:
- a) Durand Line
- b) McMahon Line
- c) Radcliffe Line
- d) Maginot Line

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
| 1 | c | 01 Networks | SPF (and DKIM/DMARC) policies are published as TXT records. MX = mail exchanger, PTR = reverse lookup, SOA = zone authority. |
| 2 | b | 03 DS & Algo | ((A+B)*(C−D))/E → `A B +`, `C D -`, `*`, then `E /`. Same-precedence `*` and `/` go left to right. |
| 3 | d | 02 Security | Unauthorised modification of data = loss of integrity. Nobody read it (confidentiality intact) and it arrived on time (availability intact). |
| 4 | b | 04 OS & Linux | Completions 5, 8, 16, 22. TAT = 5−0, 8−1, 16−2, 22−3 = 5, 7, 14, 19 → 45/4 = 11.25 ms. (5.75 is the average waiting time; 12.75 ignores arrival times.) |
| 5 | a | 05 Digital Logic & Arch | 2 3 7 → 010 011 111 = 1001 1111 = 9F. Check: 2×64 + 3×8 + 7 = 159 = 9×16 + 15. |
| 6 | c | 01 Networks | A permanent one-to-one private↔public mapping so outside hosts can start connections = static NAT. PAT shares one address by port; dynamic NAT gives no fixed address. |
| 7 | a | 07 Programming & OOP | a ∣ b = {1,2,3,4,5} → 5; a − b = {1,2}; a & b = {3,4} so the comparison is True. |
| 8 | d | 06 DBMS & SQL | Losing unrelated facts (the course's details) when a row is deleted = deletion anomaly; fix by moving course data to its own table. |
| 9 | b | 01 Networks | /21 → mask 255.255.248.0, block size 8 in the 3rd octet. 77 lies in 72–79, so the subnet is 10.45.72.0 and the broadcast is 10.45.79.255. |
| 10 | c | 08 AI/ML | Temperature scales the sampling randomness: higher → flatter probabilities → more varied, less deterministic text. Context length and training data are unaffected. |
| 11 | a | 02 Security | Hash: one-way, fixed-size digest, no key. Encryption: reversible with the key, ciphertext size grows with plaintext. |
| 12 | d | 03 DS & Algo | Path 40 → 20 (25 < 40) → 30 (25 > 20) → left child of 30. Levels 0, 1, 2, 3. |
| 13 | b | 13 Electronics | Resistor voltage = 12 − 5.1 = 6.9 V; I = 6.9 / 230 = 0.030 A = 30 mA. |
| 14 | c | 04 OS & Linux | Fields: minute 30, hour 2, any day-of-month, any month, day-of-week 1–5 (0 or 7 = Sunday) → 02:30 Mon–Fri. |
| 15 | d | 01 Networks | Routers on the way reply Time Exceeded (TTL expiry); the destination has no process on the high UDP port, so it answers ICMP Type 3 Code 3, Port Unreachable. |
| 16 | a | 05 Digital Logic & Arch | Misses caused by blocks competing for the same line/set while space exists elsewhere = conflict misses (the 3 Cs: compulsory, capacity, conflict). |
| 17 | c | 07 Programming & OOP | p → a[2]; a[2] = 15 + a[1] (10) = 25; p++ → a[3] = 20. Prints `20 25`. |
| 18 | b | 02 Security | Least privilege across zones: allow only the one host-to-host port needed, deny the rest. The DMZ is semi-trusted, and the database must never face the Internet. |
| 19 | d | 03 DS & Algo | Each element is pushed and popped at most twice in total (once per stack), so n operations cost O(n) → O(1) amortised, although one dequeue can cost O(n). |
| 20 | a | 11 Web | The server allows a cross-origin read with `Access-Control-Allow-Origin`. CSP, HSTS and X-Frame-Options are other security headers. |
| 21 | b | 01 Networks | MySQL 3306. 1433 = MS SQL Server, 5432 = PostgreSQL, 1521 = Oracle. |
| 22 | c | 06 DBMS & SQL | WHERE runs first and removes Sylhet 50. Sums: Dhaka 900, Ctg 1100, Sylhet 400 → HAVING ≥ 450 keeps 2 rows. (Without the WHERE, Sylhet would be 450 and pass.) |
| 23 | a | 04 OS & Linux | Available = 10 − 8 = 2. Needs: P1 4, P2 2, P3 3. P2 runs (2 ≤ 2) → available 4; P3 (3 ≤ 4) → 7; P1 (4 ≤ 7) → done. P1 or P3 cannot go first. |
| 24 | d | 05 Digital Logic & Arch | (AB)' = A' + B' → an OR gate with inverted inputs ("bubbled OR"). An AND with inverted inputs gives A'B' = NOR. |
| 25 | c | 10 Software Eng | SemVer MAJOR.MINOR.PATCH: a breaking (backward-incompatible) change bumps MAJOR and resets the others → 3.0.0. |
| 26 | b | 01 Networks | OSPF cost = reference bandwidth ÷ interface bandwidth. Hop count ≤ 15 = RIP; AS-path = BGP. |
| 27 | a | 02 Security | Re-sending a copy of a real, previously received message with a malicious link or attachment swapped in = clone phishing. |
| 28 | d | 03 DS & Algo | The minimum is always at the root (index 0) → O(1). Insert and delete-min are O(log n); search is O(n). |
| 29 | b | 12 Data Comm | Append 3 zeros: 1101000 ÷ 1011 (XOR): 1101→110, 1100→111, 1110→101, 1010→001. Remainder 001; frame sent 1101001. |
| 30 | c | 07 Programming & OOP | Java passes copies: the copied array reference still points to the same array, so balances[0] becomes 150; changing the int copy leaves bonus at 50. |
| 31 | a | 01 Networks | The Data Link layer frames data with a header and an FCS/CRC trailer; the receiver drops frames whose FCS does not match. |
| 32 | d | 08 AI/ML | Plot within-cluster error against k; the "elbow" where improvement levels off suggests k. |
| 33 | c | 04 OS & Linux | An inverted page table has one entry per physical frame (holding process ID and page), so its size depends on RAM, not on the virtual address spaces. |
| 34 | b | 09 Cloud | `-p HOST:CONTAINER` publishes container port 80 on host port 8080. |
| 35 | a | 02 Security | First prove who you are (authentication), then get rights (authorization), while usage is logged (accounting). |
| 36 | d | 01 Networks | T1 = 50% of the lease (4 h): unicast renew to the same server. T2 = 87.5% (7 h): broadcast rebind to any server. |
| 37 | b | 05 Digital Logic & Arch | 2K = 2048 = 2¹¹ locations → 11 address lines; 8 bits per location → 8 data lines. |
| 38 | c | 06 DBMS & SQL | FULL OUTER JOIN keeps unmatched rows from both sides. LEFT keeps only the left side's; CROSS pairs every row with every row. |
| 39 | a | 03 DS & Algo | Heap sort: O(n log n) in every case, in place. Merge sort needs O(n) extra; quicksort's worst case is O(n²); insertion sort's worst case is O(n²). |
| 40 | d | 14 Discrete/TOC/Numerical | The DFA accepts strings ending in "01". 1101: q0 →1 q0 →1 q0 →0 q1 →1 q2, accept. The others end in q1, q1, q0. |
| 41 | c | 15 Math | Revenue factor = 0.8 × 1.3 = 1.04 → 4% increase. |
| 42 | a | 15 Math | B's daily rate = 1/12 − 1/20 = (5 − 3)/60 = 1/30 → 30 days. |
| 43 | b | 15 Math | Terms are n² + 1: 1²+1, 2²+1, …, 5²+1 = 26, so next is 6² + 1 = 37 (differences 3, 5, 7, 9, 11). |
| 44 | d | 15 Math | 1 − P(no six) = 1 − (5/6)² = 1 − 25/36 = 11/36. (1/3 double-counts the double six.) |
| 45 | a | 15 Math | LCM(6, 8, 12) = 24 minutes → 9:24 AM. |
| 46 | b | 16 GK | SAARC (founded in Dhaka, 1985) has its Secretariat in Kathmandu, Nepal. |
| 47 | c | 16 GK | The Bangladesh Sundarbans was inscribed in 1997; the Indian Sundarbans National Park was inscribed in 1987. |
| 48 | d | 16 GK | The Federal Reserve System ("the Fed") is the US central bank; the Treasury is a government department. |
| 49 | b | 16 GK | The WTO (1995, successor to GATT) is headquartered in Geneva, Switzerland. |
| 50 | c | 16 GK | Drawn by Sir Cyril Radcliffe in 1947. Durand Line = Afghanistan–Pakistan; McMahon Line = India–China; Maginot Line = French WWII fortifications. |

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
