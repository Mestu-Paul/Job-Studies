# 5. Delay and Performance Maths

This is the networking topic Bangladesh Bank asked in AD (ICT) 2025: a Bangladesh Bank link between two cities, and you calculate the **propagation delay, transmission delay, router delay and RTT**. It is pure method. Learn the four delays and the unit traps, do the examples once, and these marks are safe.

Priority marks: **★★★** must do · **★★** likely · **★** only if time.

---

## 1. The four delays ★★★

### What happens

A bank server in **Dhaka** sends one packet to a branch in **Chattogram**. Between leaving and arriving, the packet loses time in **four** places.

```
 Dhaka server                                                Chattogram branch
 ┌────────┐   (1) push bits     (2) travel along the fibre    ┌────────┐
 │ packet │ ──► onto the link ════════════════════════════► │ router │ (3) read header
 └────────┘   TRANSMISSION          PROPAGATION               └────────┘ (4) wait in line
                                                              PROCESSING   QUEUING
```

**(1) Transmission delay: the time to push all the bits onto the wire.**
- A link can only put a fixed number of bits on the wire each second. That number is its **bandwidth** (R), for example 10 Mbps.
- A packet of L bits needs **L ÷ R** seconds to leave completely.
- It depends on **packet size and bandwidth**. Distance does not matter at all.

**(2) Propagation delay: the time for one bit to travel the distance.**
- Once a bit is on the wire, it moves at the **signal speed** (s). In fibre or copper that is about 2 × 10⁸ m/s, two-thirds of the speed of light.
- Travel time = **distance ÷ speed** = d ÷ s.
- It depends on **distance and medium**. Packet size and bandwidth do not matter at all.

**(3) Processing delay: the router reads the packet.**
- The router checks the header, checks for errors, and looks up the routing table to choose the next link.
- It is usually given in the question, for example "each router takes 0.5 ms".

**(4) Queuing delay: the packet waits for its turn.**
- If other packets are already waiting to leave on the same link, this packet waits behind them.
- It is zero on an empty link and large when the network is busy. It is also usually given, or "ignored".

**Total delay for one link** = transmission + propagation + processing + queuing.

### Transmission is not propagation: a clear contrast

| Case | Transmission (L/R) | Propagation (d/s) | Which one is big? |
|---|---|---|---|
| A 1 MB file (8,000,000 bits) on a 1 Gbps cable **10 m** long | 8,000,000 ÷ 10⁹ = **8 ms** | 10 ÷ (2 × 10⁸) = **0.05 µs** | Transmission: big data, short cable |
| A 100-byte packet (800 bits) at 1 Mbps to a **satellite** 36,000 km away | 800 ÷ 10⁶ = **0.8 ms** | 36,000,000 ÷ (3 × 10⁸) = **120 ms** | Propagation: small data, huge distance |

Picture a long line of armoured cars leaving a bank gate.
- **Transmission** is how long it takes the whole line to get out of the gate. More cars, or a narrower gate, means more time.
- **Propagation** is how long one car takes to drive to the other city. A longer road means more time.
- The two are **separate**. A wider gate does not shorten the road.

### Key points

| Delay | Formula | Depends on | Does NOT depend on |
|---|---|---|---|
| Transmission | L ÷ R | packet size, bandwidth | distance |
| Propagation | d ÷ s | distance, medium | packet size, bandwidth |
| Processing | given | router speed | — |
| Queuing | given | traffic load | — |

**Exam line:** "Transmission delay is the time to put all the bits of a packet onto the link (L/R), while propagation delay is the time for a bit to travel the link's length (d/s); the first depends on bandwidth, the second on distance."

---

## 2. Formula box and unit traps ★★★

### What happens

Most wrong answers in this topic are **unit mistakes**, not formula mistakes. Convert everything to **bits, metres and seconds** first, then calculate.

```
┌────────────────────────────────────────────────────────────────┐
│ Transmission   Tt = L / R          L in bits, R in bits/second │
│ Propagation    Tp = d / s          d in metres, s in m/s       │
│ One link       T  = Tt + Tp + Tproc + Tqueue                   │
│ n links, (n−1) routers, store-and-forward, same bandwidth:     │
│                T  = n·Tt + Tp(total) + (n−1)·Tproc + queuing   │
│ RTT            = one-way time there + one-way time back        │
│ Throughput     = data actually delivered / time taken          │
│ Efficiency     = throughput / bandwidth × 100                  │
│ BDP            = bandwidth × delay (bits "in flight")          │
│ Stop-and-wait  U = Tt / (Tt + 2·Tp)                            │
└────────────────────────────────────────────────────────────────┘
```

### Key points: the unit traps

| Trap | Rule | Example |
|---|---|---|
| Bytes vs bits | **B = byte, b = bit; 1 byte = 8 bits** | 1500 bytes = 12,000 bits; 5 MB = 40 Mb |
| "Kilo" in networking | kbps, Mbps, Gbps use **1000**, not 1024 | 10 Mbps = 10,000,000 bits/s |
| Distance | km × 1000 = metres | 250 km = 250,000 m |
| Signal speed | Fibre or copper ≈ **2 × 10⁸ m/s**; air or space (radio, satellite) ≈ **3 × 10⁸ m/s** | Use the value the question gives; if none, state your assumption |
| Time | 1 s = 1,000 ms = 1,000,000 µs | 0.0012 s = 1.2 ms |
| File sizes | If unclear, say "taking 1 MB = 1000 KB" (or 1024) in your answer | Examiners accept either if you state it |

**Exam line:** "Convert sizes to bits, distance to metres and bandwidth to bits per second before using Tt = L/R and Tp = d/s."

---

## 3. Worked example 1: one link, Dhaka to Chattogram ★★★

### What happens

**Question.** Bangladesh Bank's Dhaka office sends a **1500-byte** packet to its Chattogram office over a **250 km** fibre link of **10 Mbps**. Signal speed is 2 × 10⁸ m/s. The receiving router takes 0.05 ms to process the packet, and the packet waits 0.3 ms in its queue. Find each delay and the total.

**Answer, set out the way an examiner likes it:**

*Given:*
- L = 1500 bytes = 1500 × 8 = **12,000 bits**
- R = 10 Mbps = **10⁷ bits/s**
- d = 250 km = **2.5 × 10⁵ m**
- s = 2 × 10⁸ m/s

*Transmission delay:* Tt = L ÷ R = 12,000 ÷ 10⁷ = 0.0012 s = **1.2 ms**

*Propagation delay:* Tp = d ÷ s = 2.5 × 10⁵ ÷ 2 × 10⁸ = 0.00125 s = **1.25 ms**

*Processing delay:* **0.05 ms** (given)

*Queuing delay:* **0.3 ms** (given)

*Total:* 1.2 + 1.25 + 0.05 + 0.3 = **2.8 ms**

### Key points

- Write the **Given** list with converted units first. Half the marks are there.
- Show each formula before putting the numbers in.
- Give the final answer in **ms**, which is easy to read.

**Exam line:** "Total delay = transmission (1.2 ms) + propagation (1.25 ms) + processing (0.05 ms) + queuing (0.3 ms) = 2.8 ms."

---

## 4. Worked example 2: several routers, then RTT ★★★

### What happens

Real links pass through routers. Routers work by **store-and-forward**:
- a router must **receive the whole packet** before it can send it on;
- so the packet is **transmitted again on every link**.

With 3 routers there are **4 links**, so the transmission delay counts **4 times**. Propagation is simply the **total distance** ÷ speed.

```
 HQ ──link 1── R1 ──link 2── R2 ──link 3── R3 ──link 4── Branch
    20 km         100 km        100 km        20 km
 Tt happens on all 4 links · Tproc at R1, R2, R3 (3 routers)
```

**Question.** A packet of **1250 bytes** goes from Bangladesh Bank HQ in Dhaka to the Chattogram office through **3 routers** (4 links). The total fibre length is **240 km**. Every link is **100 Mbps**; s = 2 × 10⁸ m/s. Each router takes **0.5 ms** to process the packet; ignore queuing.
(a) Find the one-way delay.
(b) Find the RTT if the office replies with a packet of the same size.
(c) Find the RTT if the reply is only a **40-byte** acknowledgement.

**Answer.**

*Given:* L = 1250 × 8 = **10,000 bits**; R = **10⁸ bits/s**; d = **2.4 × 10⁵ m**; 4 links; 3 routers.

*Transmission per link:* 10,000 ÷ 10⁸ = 0.0001 s = **0.1 ms**. For 4 links: 4 × 0.1 = **0.4 ms**

*Propagation (whole path):* 2.4 × 10⁵ ÷ 2 × 10⁸ = 0.0012 s = **1.2 ms**

*Router (processing) delay:* 3 × 0.5 = **1.5 ms**

**(a) One-way delay** = 0.4 + 1.2 + 1.5 = **3.1 ms**

**(b) RTT with a same-size reply.** The reply takes exactly the same path and time, so RTT = 3.1 + 3.1 = **6.2 ms**.

**(c) RTT with a tiny 40-byte ACK.**
- ACK transmission per link = 320 ÷ 10⁸ = 0.0032 ms; for 4 links that is 0.0128 ms, which is **negligible**.
- Return trip ≈ propagation 1.2 + routers 1.5 = 2.7 ms.
- RTT ≈ 3.1 + 2.7 = **5.8 ms** (5.81 ms exactly).

### Key points

- Count **links = routers + 1**. Transmission is multiplied by the number of links, processing by the number of routers.
- Propagation uses the **total** distance, once.
- RTT = there + back. If the reply is tiny, say "**transmission of the ACK is negligible**" and keep only propagation and router delay on the way back.
- If a question gives a **different bandwidth on each link**, calculate Tt separately for each link and add them.

**Exam line:** "With store-and-forward routers, a packet is transmitted once per link, so one-way delay = n·Tt + total Tp + (n−1)·Tproc; RTT adds the return trip."

---

## 5. RTT and what ping shows ★★

### What happens

**RTT (round-trip time)** is the time from sending a request until the reply comes back.

When a bank engineer types `ping 10.20.1.1`, the computer sends a small ICMP echo request, and the target sends an echo reply. Ping prints the RTT:

```
Reply from 10.20.1.1: bytes=32 time=18ms TTL=60
```

`time=18ms` is the **round trip**, not one way. One way is roughly 9 ms if both directions are similar.

**An RTT-style question.** A customer's request takes **35 ms** to reach the bank's server. The server takes **10 ms** to prepare the answer, and the reply takes **35 ms** to come back.
- Network RTT = 35 + 35 = **70 ms**.
- The time the customer waits (response time) = 35 + 10 + 35 = **80 ms**.
- Read the question carefully: does it want the network round trip, or the total including server time?

**Why RTT matters:**
- Each TCP connection needs one RTT for the handshake before data flows.
- HTTPS adds more RTTs for the TLS handshake.
- A high RTT (long distance, satellite) makes every step slower, even on a fast link.

### Key points

- Ping's `time=` value is the RTT.
- RTT = request time + reply time (+ server processing if the question includes it).
- The handshake costs 1 RTT before any data; high RTT means slow start-up.

**Exam line:** "RTT is the time for a request to reach the destination and the reply to return; ping reports it directly."

---

## 6. Throughput, bandwidth and the bottleneck ★★★

### What happens

- **Bandwidth** is the **maximum** rate a link can carry, as on the contract: "100 Mbps".
- **Throughput** is what you **actually get**. It is lower because of congestion, packet loss, retransmissions, and protocol headers.

**Throughput from a real transfer.** A branch downloads a **400 MB** report in **40 s** over a 100 Mbps link.
- Data = 400 × 8 = 3,200 Mb.
- Throughput = 3,200 ÷ 40 = **80 Mbps**.
- Efficiency = 80 ÷ 100 × 100 = **80%**.

**Transfer time.** A **2 GB** backup (taking 1 GB = 1000 MB) goes over a 50 Mbps link that gives only 80% efficiency.
- Effective rate = 0.8 × 50 = 40 Mbps.
- Data = 2,000 × 8 = 16,000 Mb.
- Time = 16,000 ÷ 40 = **400 s** (6 min 40 s).

**The bottleneck.** Data crosses several links in a row. The end-to-end rate can be **no faster than the slowest link**.

```
 Branch PC ──1 Gbps LAN── Branch router ──20 Mbps WAN── HQ router ──1 Gbps── Server
                                         ▲ bottleneck
 End-to-end throughput ≤ min(1000, 20, 1000) = 20 Mbps
```

Upgrading the branch LAN to 10 Gbps would change **nothing**. Only the 20 Mbps WAN link matters.

### Key points

| Term | Meaning |
|---|---|
| Bandwidth | Maximum possible rate (the link's rating) |
| Throughput | Actual delivered rate = data ÷ time |
| Efficiency | Throughput ÷ bandwidth × 100 |
| Bottleneck | The slowest link; end-to-end rate = minimum of the links |

**Exam line:** "Throughput is the actual data rate achieved and is always at most the bandwidth; over a path, it is limited by the slowest (bottleneck) link."

---

## 7. Bandwidth-delay product and stop-and-wait ★★

### What happens

**Bandwidth-delay product (BDP)** = bandwidth × delay. It tells you **how many bits are "in flight"**: sent but not yet acknowledged.

**Example.** A 100 Mbps link with RTT 20 ms:
- BDP = 10⁸ × 0.02 = **2,000,000 bits = 250 KB**.
- To keep this link full, the sender must be allowed to send **250 KB before the first acknowledgement returns**.
- If the TCP window is smaller, the link sits partly idle. This is why long, fast links need large windows.

**Stop-and-wait** is the simplest protocol: send one frame, then **wait for its ACK** before sending the next. The link is busy only while the frame is being pushed out, and idle while the frame and its ACK travel.

```
 Sender busy ▓▓▓▓ (Tt) ......................... (waiting 2·Tp) ▓▓▓▓ next frame
```

Utilization U = Tt ÷ (Tt + 2·Tp)

**Example.**
- Frame = 1000 bytes = 8,000 bits; R = 1 Mbps, so Tt = **8 ms**.
- Tp = **20 ms**.
- U = 8 ÷ (8 + 40) = **0.1667, about 16.7%**.
- The link is idle 83% of the time. **Sliding window** protocols (Go-Back-N, Selective Repeat) fix this by sending many frames before waiting.

### Key points

- BDP = the amount of data the "pipe" holds. The window size should be at least the BDP.
- Stop-and-wait wastes a long or fast link; U = Tt / (Tt + 2Tp).
- The bigger Tp is compared with Tt, the worse stop-and-wait performs.

**Exam line:** "The bandwidth-delay product is the number of bits in transit on a link; stop-and-wait uses only Tt/(Tt + 2Tp) of the link, so sliding-window protocols are used instead."

---

## 8. Practice questions ★★★

Try each one on paper first. Use the Given → formula → numbers → answer layout.

**P1. Satellite link.** A remote branch connects through a geostationary satellite. The signal goes up 36,000 km and down 36,000 km at 3 × 10⁸ m/s. A 1000-byte packet is sent at 2 Mbps. Find the one-way delay, and the RTT with a tiny ACK. (Ignore processing at the satellite.)

<details><summary>Answer</summary>

- Tp = 72,000,000 m ÷ 3 × 10⁸ = 0.24 s = **240 ms**
- Tt = 8,000 bits ÷ 2 × 10⁶ = **4 ms**
- One-way = 240 + 4 = **244 ms**
- RTT ≈ 244 + 240 (the ACK's transmission is negligible) = **484 ms**. Almost half a second, which is why satellite links feel slow for online banking.

</details>

**P2. Office LAN.** A 1500-byte frame crosses a 100 m cable at 1 Gbps, s = 2 × 10⁸ m/s. Find Tt and Tp. Which dominates?

<details><summary>Answer</summary>

- Tt = 12,000 ÷ 10⁹ = **12 µs**
- Tp = 100 ÷ 2 × 10⁸ = **0.5 µs**
- Total = 12.5 µs. **Transmission dominates**: in a LAN the distance is tiny.

</details>

**P3. File download.** A 750 MB statement archive is downloaded over a 25 Mbps link. (a) What is the ideal time? (b) It actually took 5 minutes. What was the throughput and the efficiency?

<details><summary>Answer</summary>

- (a) 750 × 8 = 6,000 Mb; 6,000 ÷ 25 = **240 s (4 min)**
- (b) Throughput = 6,000 ÷ 300 = **20 Mbps**; efficiency = 20 ÷ 25 = **80%**

</details>

**P4. Multi-hop.** A Dhaka–Sylhet path is **240 km** long with **2 routers** (3 links), each link **8 Mbps**. A **2000-byte** packet is sent; s = 2 × 10⁸ m/s. Each router has **1 ms** processing and **0.5 ms** queuing. Find the one-way delay, and the RTT for a same-size reply.

<details><summary>Answer</summary>

- L = 16,000 bits; Tt per link = 16,000 ÷ 8 × 10⁶ = 2 ms; 3 links = **6 ms**
- Tp = 240,000 ÷ 2 × 10⁸ = **1.2 ms**
- Processing = 2 × 1 = **2 ms**; queuing = 2 × 0.5 = **1 ms**
- One-way = 6 + 1.2 + 2 + 1 = **10.2 ms**
- RTT = 2 × 10.2 = **20.4 ms**

</details>

**P5. Throughput and the bottleneck.** (a) A nightly backup of 1.4 GB (1 GB = 1000 MB) runs over a 100 Mbps link at 70% efficiency. How long does it take? (b) The path is 1 Gbps → 50 Mbps → 100 Mbps. What is the maximum end-to-end throughput?

<details><summary>Answer</summary>

- (a) Data = 1,400 × 8 = 11,200 Mb; rate = 70 Mbps; time = 11,200 ÷ 70 = **160 s** (2 min 40 s)
- (b) The bottleneck is the slowest link, so **50 Mbps**.

</details>

---

## Quick revision

| Item | Formula or rule |
|---|---|
| Transmission delay | Tt = L / R (bits ÷ bits per second) |
| Propagation delay | Tp = d / s (metres ÷ m/s); fibre ≈ 2 × 10⁸, radio ≈ 3 × 10⁸ |
| One link | Tt + Tp + processing + queuing |
| n links, n−1 routers | n·Tt + Tp(total distance) + (n−1)·Tproc + queuing |
| RTT | there + back; tiny ACK ⇒ its Tt is negligible |
| Ping `time=` | the RTT |
| Throughput | data delivered ÷ time (≤ bandwidth) |
| Efficiency | throughput ÷ bandwidth × 100 |
| Bottleneck | end-to-end rate = slowest link |
| BDP | bandwidth × delay = bits in flight |
| Stop-and-wait | U = Tt / (Tt + 2Tp) |
| Units | 1 byte = 8 bits; kbps/Mbps use 1000; km × 1000 = m; 1 s = 1000 ms |
