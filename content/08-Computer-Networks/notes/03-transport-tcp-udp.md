# 3. Transport Layer: Ports, TCP and UDP

The transport layer is layer 4 of the OSI model. It answers one question: **how do data get from one program on one computer to the right program on another computer, whole and in order?**

Priority marks: **★★★** very likely, **★★** likely, **★** only if time.

---

## 1. Why a transport layer: ports and multiplexing ★★★

### What happens

**Picture:** one server in the bank's data centre has a single IP address, `10.10.5.20`. On that one machine, three programs are running:
- a web server for internet banking;
- a mail server;
- a database.

A packet arrives at `10.10.5.20`. **Which program should get it?**

The IP address only brings the packet to the **right computer**. To reach the **right program**, we need a second number: the **port number**.

- **IP address** = which computer (like the building's address).
- **Port number** = which program on that computer (like the room or counter number inside the building).
- **IP + port together** = a **socket**, for example `10.10.5.20:443`.

```
                 Bank server 10.10.5.20
              ┌───────────────────────────┐
packet to ──► │ port 443 → web server     │
10.10.5.20    │ port 25  → mail server    │
              │ port 3306→ database       │
              └───────────────────────────┘
```

The port numbers:
- **0–1023: well-known ports**, for standard services (80 HTTP, 443 HTTPS, 25 SMTP);
- **1024–49151: registered ports** (3306 MySQL, 3389 Remote Desktop);
- **49152–65535: dynamic or ephemeral ports**, picked at random by the **client** for its own side of a connection.

**Multiplexing and demultiplexing.**
- On the way **out**, many programs on your PC (browser, email app, banking app) send data through one network card. The transport layer labels each piece with its port. This is **multiplexing**.
- On the way **in**, it reads the port and hands each piece to the right program. This is **demultiplexing**.

So you can have 10 browser tabs open, and each reply still reaches the right tab, because each tab's connection uses a different client port.

### Key points

| Term | Plain meaning |
|---|---|
| Port | A 16-bit number (0–65535) that names a program on a computer |
| Socket | IP address + port, e.g. `10.10.5.20:443` |
| Well-known port | 0–1023, standard servers |
| Ephemeral port | A temporary client port, e.g. 52341 |
| Multiplexing | Many programs share one network connection, each labelled by port |

The transport layer gives **process-to-process** (end-to-end) delivery. The network layer (IP) gives only **host-to-host** delivery.

**Exam line:** "The transport layer delivers data from a process on one host to a process on another, using port numbers to multiplex and demultiplex many applications over one IP address."

---

## 2. TCP vs UDP ★★★

### What happens

The transport layer has two main protocols. They make very different promises.

**TCP (Transmission Control Protocol).** Think of a **registered letter with a receipt**.
- Before sending, both sides first agree to talk: a **connection** is opened.
- Every piece is numbered, and the receiver **confirms** what it got.
- Anything lost is **sent again**.
- Data arrive **complete and in order**.
- This costs time and extra messages.

**UDP (User Datagram Protocol).** Think of a **flyer dropped in a letterbox**.
- No connection, no confirmation, no resending.
- Each message (a **datagram**) is sent on its own.
- Some may be lost or arrive out of order, and UDP does not care.
- In return it is **fast and light**.

| Point | TCP | UDP |
|---|---|---|
| Connection | **Connection-oriented** (handshake first) | **Connectionless** |
| Reliability | Reliable: ACKs and retransmission | Unreliable: no ACK, no resend |
| Order | Delivered in order | May arrive out of order |
| Flow and congestion control | Yes | No |
| Header size | 20–60 bytes | **8 bytes** |
| Speed | Slower, more overhead | Faster, less overhead |
| Unit of data | Segment | Datagram |
| Broadcast / multicast | No | Yes |
| Used by | HTTP/HTTPS, SMTP, IMAP, POP3, FTP, SSH, database connections | DNS queries, DHCP, VoIP, live video, online games, SNMP, NTP |

**Why each app chooses what it chooses:**
- **Internet banking, fund transfer, email: TCP.** One missing byte in "Tk 50,000" is a disaster. Correct data matters more than speed.
- **DNS query: UDP.** One small question and one small answer. If the answer does not come, the client just asks again. Setting up a TCP connection first would double the time. (DNS switches to TCP for large replies and for zone transfers between DNS servers.)
- **Voice call (VoIP) and live video: UDP.** A voice packet that arrives late is useless; the moment has passed. It is better to skip it and keep talking than to wait for a resend, which would cause pauses.
- **DHCP: UDP.** A new PC has no IP address yet, so it cannot open a TCP connection. It must **broadcast**, and only UDP can broadcast.

### Key points

- TCP = **reliable, ordered, connection-oriented**; UDP = **fast, connectionless, best-effort**.
- Pick TCP when **every byte must be correct**, and UDP when **speed or real-time** matters more than a lost packet.
- UDP header: only 8 bytes (source port, destination port, length, checksum).

**Exam line:** "TCP is a connection-oriented, reliable protocol that guarantees ordered delivery through acknowledgements and retransmission, suitable for banking and email; UDP is connectionless and faster with no delivery guarantee, suitable for DNS queries, VoIP and streaming."

---

## 3. The three-way handshake and closing a connection ★★★

### What happens

Before TCP sends any data, the two sides **agree to talk and agree on starting numbers**. This takes three messages, so it is called the **three-way handshake**.

**Story:** a customer's phone (client) opens the bank's app, which connects to the bank server on port 443.

**Why numbers?** TCP numbers every byte it sends. Each side picks a random **starting number** called the **Initial Sequence Number (ISN)**. It is random so that an attacker cannot guess it. The other side must learn this starting number so it can put bytes in order and confirm them.

```
   Client (phone)                                 Bank server
        │                                              │
        │ ① SYN, seq = 1000                            │
        │   "I want to talk. My numbers start at 1000."│
        │ ───────────────────────────────────────────► │
        │                                              │
        │ ② SYN + ACK, seq = 5000, ack = 1001          │
        │   "OK. My numbers start at 5000.             │
        │    I got your 1000; I expect 1001 next."     │
        │ ◄─────────────────────────────────────────── │
        │                                              │
        │ ③ ACK, seq = 1001, ack = 5001                │
        │   "Got your 5000; I expect 5001 next."       │
        │ ───────────────────────────────────────────► │
        │                                              │
        │ ====== connection ESTABLISHED: data flows ====│
```

**How to read "ack":** `ack = 1001` means "I have received everything up to 1000; **send me 1001 next**." An ACK number is always **the next number expected**. The SYN itself counts as one number, which is why 1000 becomes 1001.

**What each flag means:**
- **SYN** = synchronize: "here is my starting number."
- **ACK** = acknowledge: "I received yours."
- **FIN** = finish: "I have nothing more to send."
- **RST** = reset: "abort this connection now."

**Closing: the four-way termination.** TCP is **full-duplex**: both sides can send at the same time. So each side closes **its own direction** separately.

```
   Client                                   Server
     │ ① FIN     "I am done sending."         │
     │ ─────────────────────────────────────► │
     │ ② ACK     "OK, noted."                 │
     │ ◄───────────────────────────────────── │
     │        (server may still send data)    │
     │ ③ FIN     "I am done too."             │
     │ ◄───────────────────────────────────── │
     │ ④ ACK     "OK. Goodbye."               │
     │ ─────────────────────────────────────► │
   (client waits in TIME_WAIT, then closes)
```

Steps ② and ③ are often separate because the server may still have data to finish sending.

**Link to security:** a **SYN flood** attack sends millions of step-① messages and never sends step ③. The server keeps waiting on thousands of half-open connections until its table is full. See [attacks, section 4](../../10-Cyber-Security/notes/03-attacks.md).

### Key points

| Step | Sent by | Flags | Meaning |
|---|---|---|---|
| 1 | Client | SYN | My starting number is x |
| 2 | Server | SYN, ACK | Mine is y; I expect x+1 |
| 3 | Client | ACK | I expect y+1; let's go |
| Close | Each side | FIN, then ACK | Four messages, one pair per direction |

**Exam line:** "TCP opens a connection with a three-way handshake (SYN, SYN-ACK, ACK) in which both sides exchange and acknowledge initial sequence numbers, and closes it with a four-way FIN/ACK exchange because each direction is closed separately."

---

## 4. Reliability: sequence numbers, ACKs and retransmission ★★

### What happens

**Story:** the bank's server sends a customer's statement, 3,000 bytes, in three segments of 1,000 bytes each. The middle one is lost on the way.

```
  Server                                          Client
    │ seg 1: bytes 1–1000     ─────────────────────► │ got it
    │                          ◄──── ACK 1001 ────── │ "send 1001 next"
    │ seg 2: bytes 1001–2000  ───────X (lost)        │
    │ seg 3: bytes 2001–3000  ─────────────────────► │ got it, but a gap!
    │                          ◄──── ACK 1001 ────── │ "I still need 1001"
    │                                                │
    │  ...timer for seg 2 runs out (timeout)...      │
    │ seg 2 again: 1001–2000  ─────────────────────► │ gap filled
    │                          ◄──── ACK 3001 ────── │ "all up to 3000 received"
```

The four tools TCP uses:
1. **Sequence numbers:** every byte has a number, so the receiver can put segments **in order** and spot **gaps**.
2. **Acknowledgements (ACK):** the receiver keeps telling the sender the next byte it expects. One ACK can confirm many segments at once (**cumulative ACK**).
3. **Retransmission timer:** the sender starts a timer for each segment. If no ACK arrives before it runs out (**timeout**), it sends the segment again.
4. **Fast retransmit:** if the sender gets **three duplicate ACKs** (the same "I still need 1001" three extra times), it resends at once without waiting for the timer.

Also, a **checksum** in every segment detects data damaged on the way. A damaged segment is thrown away and later resent.

### Key points

- Lost segment → no ACK → **timeout** or **3 duplicate ACKs** → resend.
- Out-of-order segments are held and put back in order by sequence number.
- Duplicates are recognised by sequence number and dropped.

**Exam line:** "TCP achieves reliability using sequence numbers, cumulative acknowledgements, checksums and retransmission after a timeout or three duplicate ACKs."

---

## 5. Flow control vs congestion control ★★★

Students often mix these two up. They solve **different problems**.

| | Flow control | Congestion control |
|---|---|---|
| Protects | The **receiver** | The **network** (routers, links in between) |
| Problem | Sender is faster than the receiver can process | Too much traffic for the routers; packets are dropped |
| Who sets the limit | Receiver tells the sender (**receive window, rwnd**) | Sender guesses from losses (**congestion window, cwnd**) |

The sender may send at most **min(rwnd, cwnd)** bytes without waiting for an ACK.

### What happens: flow control

**Story:** the bank's powerful server sends a large report to an old branch PC. The PC's memory buffer fills up faster than it can save the data. Without control, new data would overflow and be lost.

**Sliding window:** in every ACK, the receiver also says **how much free buffer space** it has (the window size).

```
Receiver buffer: [■■■■■■□□□□]  → "window = 4 KB free"
Sender may send up to 4 KB, then must wait for the next ACK.

Buffer full:     [■■■■■■■■■■]  → "window = 0"  → sender STOPS
Receiver saves data, frees space → "window = 6 KB" → sender continues
```

As ACKs arrive, the allowed range **slides forward** over the data, which gives the method its name.

**Which layers do flow control?** (asked in Assistant Programmer 2019)
- **Data link layer (layer 2):** between **two neighbouring devices on one link**, hop to hop. Examples: stop-and-wait, sliding-window protocols on a link.
- **Transport layer (layer 4):** between the **two end computers**, end to end. Example: TCP's receive window.

```
PC ──link── Switch ──link── Router ──link── Server
 └─ L2 flow control on EACH link (hop to hop) ─┘
 └────── L4 flow control: PC ↔ Server (end to end) ──────┘
```

### What happens: congestion control

**Story:** on salary day, thousands of customers use the app. A router on the way has a full queue and starts **dropping packets**. If every sender just keeps resending at full speed, the jam gets worse.

TCP's answer: every sender **slows down when it sees loss**, then speeds up slowly.

1. **Slow start:** begin with a small congestion window (cwnd), such as 1 segment. **Double it** every round trip: 1, 2, 4, 8, … This is fast growth, despite the name.
2. When cwnd reaches a limit called the **threshold (ssthresh)**, switch to **congestion avoidance**: grow by only **1 segment per round trip**. This is slow, careful growth.
3. **On packet loss:**
   - after **3 duplicate ACKs** (mild congestion): halve cwnd and continue with linear growth (**fast recovery**);
   - after a **timeout** (serious congestion): drop cwnd back to 1 and do slow start again.

This pattern is called **AIMD: Additive Increase, Multiplicative Decrease**. Grow by adding 1; on loss, cut by half.

```
cwnd
 │              ╱│        ╱│
 │            ╱  │      ╱  │      ← add 1 per round trip (linear)
 │          ╱    │    ╱    │
 │        ╱      │  ╱      │
 │   ___╱  loss→ │╱  loss→ │ halve
 │  ╱  ← doubling (slow start)
 └──────────────────────────────► time
```

### Key points

- **Flow control** = do not flood the **receiver**; the receiver advertises its window.
- **Congestion control** = do not flood the **network**; the sender adjusts cwnd.
- Flow control works at the **data link layer (hop-to-hop)** and the **transport layer (end-to-end)**.
- Congestion control phases: slow start (doubling), congestion avoidance (+1), halve on loss (AIMD).

**Exam line:** "Flow control prevents a fast sender from overwhelming a slow receiver and is done at the data link layer hop-to-hop and at the transport layer end-to-end; congestion control prevents senders from overloading the network, using slow start, congestion avoidance and AIMD in TCP."

---

## 6. TCP and UDP headers ★

### What happens

A header is the **label** stuck on the front of the data. Know the main fields and what each is for.

| TCP header field | Size | What it is for |
|---|---|---|
| Source port, destination port | 16 bits each | Which programs on each side |
| Sequence number | 32 bits | Number of the first byte in this segment |
| Acknowledgement number | 32 bits | Next byte expected from the other side |
| Header length | 4 bits | Header is 20 to 60 bytes |
| Flags | SYN, ACK, FIN, RST, PSH, URG | Control the connection |
| Window size | 16 bits | Receive window, for **flow control** |
| Checksum | 16 bits | Detects damaged data |
| Urgent pointer | 16 bits | Marks urgent data (rarely used) |
| Options | 0–40 bytes | E.g. maximum segment size |

| UDP header field (8 bytes total) | Size |
|---|---|
| Source port | 16 bits |
| Destination port | 16 bits |
| Length | 16 bits |
| Checksum | 16 bits |

### Key points

- TCP header: **20 bytes minimum**, 60 maximum. UDP header: **always 8 bytes**.
- Port fields are 16 bits, so ports go up to 2¹⁶ − 1 = **65,535**.

**Exam line:** "The TCP header (20–60 bytes) carries ports, sequence and acknowledgement numbers, flags, window size and checksum; the UDP header is only 8 bytes: ports, length and checksum."

---

## 7. Common port numbers ★★★

### What happens

MCQs and short questions often ask "which port?", and written questions ask "which protocol and port?" Learn this table.

| Port | Protocol | TCP/UDP | Used for |
|---|---|---|---|
| 20, 21 | FTP | TCP | File transfer (20 data, 21 control) |
| 22 | SSH, SFTP | TCP | Secure remote login and file transfer |
| 23 | Telnet | TCP | Remote login, **not encrypted** |
| 25 | SMTP | TCP | Mail server to mail server |
| 465 / 587 | SMTPS / SMTP submission | TCP | Mail client sending to its own server (secure) |
| 53 | DNS | **UDP** (and TCP) | Name to IP lookup |
| 67 / 68 | DHCP | UDP | Server 67, client 68: gives out IP addresses |
| 80 | HTTP | TCP | Web, not encrypted |
| 110 | POP3 | TCP | Download mail |
| 123 | NTP | UDP | Time sync |
| 143 | IMAP | TCP | Read mail on the server |
| 161 | SNMP | UDP | Monitor network devices |
| 443 | HTTPS | TCP | Secure web |
| 993 / 995 | IMAPS / POP3S | TCP | Secure IMAP / secure POP3 |
| 3306 | MySQL | TCP | Database |
| 3389 | RDP | TCP | Windows Remote Desktop |

**Memory tips:**
- **21-22-23-25** go in order: FTP, SSH, Telnet, SMTP. Think "File, Secure, Telnet, Send mail".
- **53 = DNS**: "5-3, name-to-IP in a flash."
- **80 → 443**: plain web becomes secure web.
- **110 POP, 143 IMAP**; their secure versions end in 5 and 3: **995 POP3S, 993 IMAPS**.
- **67/68**: DHCP server and client, next to each other.
- **161 SNMP, 123 NTP**: both UDP management services.

**Prelim-style scenario:** *a server answers ping, but the web app does not load. How do you check whether port 443 is open?* Use `telnet server-ip 443` (or `nc -zv server-ip 443`, or `Test-NetConnection` on Windows). If the connection opens, the port is listening; if it is refused or times out, the service is down or a firewall blocks it. Ping only proves layer 3 (IP) works; a port test checks layer 4.

### Key points

- The well-known ports are 0–1023.
- Secure versions often move: 80→443, 110→995, 143→993, 23→22.
- DNS, DHCP, SNMP and NTP use **UDP**; web, mail, FTP, SSH and databases use **TCP**.

**Exam line:** "Common ports: FTP 20/21, SSH 22, Telnet 23, SMTP 25 (587 for submission), DNS 53, DHCP 67/68, HTTP 80, POP3 110, IMAP 143, HTTPS 443, with secure mail on 993 and 995."

---

## Quick revision

| Topic | One line |
|---|---|
| Transport layer job | Process-to-process delivery using ports |
| Socket | IP + port |
| TCP | Connection-oriented, reliable, ordered, flow and congestion control |
| UDP | Connectionless, fast, 8-byte header, no guarantee |
| Handshake | SYN → SYN-ACK → ACK |
| ACK number | The **next** byte expected |
| Closing | FIN/ACK from each side: four messages |
| Lost segment | Timeout or 3 duplicate ACKs → retransmit |
| Flow control | Protects the receiver; layers 2 (hop) and 4 (end-to-end) |
| Congestion control | Protects the network; slow start, avoidance, AIMD |
| Sender's limit | min(receive window, congestion window) |
| DNS, DHCP, VoIP | UDP |
| Web, email, banking | TCP |
