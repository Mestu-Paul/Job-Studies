# Computer Networks: written practice 01

These are bank-style questions in the format of recent exams: a situation, then "which layer / which protocol / calculate / draw". Try each on paper first, then open the model answer. The **marking points** show what an examiner looks for.

All numbers are original and checked by script.

---

## Q1. An email's journey ★★★ (10 marks)

An officer at Bangladesh Bank uses Outlook to send an email to a customer at `customer@gmail.com`. The customer reads it in the Gmail **phone app**, and later in a **web browser** on a laptop.

(a) Name the protocol used at each hop, and the transport protocol under each.
(b) Draw the flow.
(c) Why does the phone use IMAP rather than POP3?

<details><summary>Model answer</summary>

**(a)**

| Hop | Application protocol | Port | Transport |
|---|---|---|---|
| Outlook → bank's mail server | **SMTP** (submission, with authentication and TLS) | 587 | TCP |
| Bank's mail server finds Gmail's server | **DNS** (an MX record lookup for gmail.com) | 53 | UDP (TCP for large replies) |
| Bank's mail server → Gmail's mail server | **SMTP** (server to server) | 25 | TCP |
| Gmail server → phone app | **IMAP** over TLS | 993 | TCP |
| Gmail server → laptop browser | **HTTPS** (webmail) | 443 | TCP |

**(b)**

```
[Officer: Outlook] --SMTP 587/TCP--> [BB mail server] --DNS: MX of gmail.com?--> [DNS]
                                           |
                                           +--SMTP 25/TCP--> [Gmail mail server]
                                                                 |        |
                                                  IMAP 993/TCP --+        +-- HTTPS 443/TCP
                                                                 v                 v
                                                        [Phone app]     [Laptop browser]
```

**(c)**
- IMAP **keeps the mail on the server** and syncs its state (read, folders) across devices. So the phone and the laptop show the same inbox.
- POP3 usually **downloads and deletes**, so the mail would sit on one device only.

**Marking points:**
- SMTP to send and between servers.
- IMAP/POP3 (or HTTPS) to read.
- **All over TCP**, with the reason: email must arrive whole.
- The DNS MX lookup.
- A clear diagram.

</details>

---

## Q2. A branch PC cannot work ★★★ (10 marks)

A teller in a branch says "the core banking system does not open". You check step by step and find a different problem each morning. For each case, name the layer or protocol at fault, and the fix.

(a) The network port's link light is off.
(b) `ipconfig` shows the address 169.254.12.7.
(c) `ping 10.20.1.5` (the core-banking server) works, but `http://cbs.bank.local` says "server not found".
(d) The name resolves, but `Test-NetConnection cbs.bank.local -Port 443` fails, while ping works.
(e) The page opens but the browser warns "certificate not trusted".

<details><summary>Model answer</summary>

| Case | Fault | Layer | Fix |
|---|---|---|---|
| (a) No link light | Cable, port or NIC | **Physical (1)** | Reseat or replace the cable; try another switch port; check the NIC |
| (b) 169.254.x.x | No reply from the **DHCP** server, so Windows gave itself an APIPA address | Application protocol, with the effect at the network layer | Check the DHCP server, its scope (free addresses), the DHCP relay on the router, and the PC's VLAN |
| (c) IP works, name does not | **DNS** | Application (7) | Check the PC's DNS server setting, the DNS record for `cbs`, and the DNS server itself; `nslookup cbs.bank.local` |
| (d) Ping works, port 443 fails | Port blocked, or the service is down | **Transport (4)** | Check the firewall / ACL rules for TCP 443, and whether the web service is running on the server |
| (e) Certificate warning | The certificate has expired, the name does not match, or it was issued by an untrusted internal CA | Presentation/TLS | Renew the certificate, fix the name, or install the bank's internal root CA on the PCs through policy. **Never** tell users to click through the warning: it could be a MITM |

**Method to state:** troubleshoot **bottom-up**. Physical, then IP address, then reachability (ping), then name (DNS), then port (telnet / Test-NetConnection), then the application.

**Marking points:**
- The correct layer for each case.
- A concrete fix for each.
- Naming the tools.
- The bottom-up method.

</details>

---

## Q3. Delay on a Dhaka–Khulna link ★★★ (10 marks)

Bangladesh Bank's Dhaka head office sends a **1000-byte** packet to the Khulna office. The path has **2 routers**, so there are **3 links**.
- Total fibre length: **330 km**.
- Every link: **20 Mbps**.
- Signal speed: 2 × 10⁸ m/s.
- Each router: **0.2 ms** processing and **0.3 ms** queuing.

(a) Find the transmission, propagation, processing and queuing delays, and the one-way delay.
(b) Find the RTT if Khulna replies with a packet of the same size over the same path.
(c) Find the RTT if the reply is a tiny ACK whose transmission time can be ignored.

<details><summary>Model answer</summary>

**Given:**
- L = 1000 × 8 = 8,000 bits
- R = 20 × 10⁶ bps
- d = 330,000 m
- s = 2 × 10⁸ m/s

**(a)**
- **Transmission per link** = L / R = 8,000 / 20,000,000 = 0.4 ms.
  - Store-and-forward sends the packet onto **each** of the 3 links, so the total is 3 × 0.4 = **1.2 ms**.
- **Propagation** = d / s = 330,000 / 200,000,000 = **1.65 ms**. The whole distance is covered once.
- **Processing** = 2 routers × 0.2 = **0.4 ms**.
- **Queuing** = 2 × 0.3 = **0.6 ms**.
- **One-way delay** = 1.2 + 1.65 + 0.4 + 0.6 = **3.85 ms**.

**(b)** With a same-size reply over the same path, RTT = 2 × 3.85 = **7.7 ms**.

**(c)** With a tiny ACK:
- ACK one-way = 1.65 + 0.4 + 0.6 = 2.65 ms (no transmission time).
- RTT = 3.85 + 2.65 = **6.5 ms**.

**Marking points:**
- Bytes converted to bits.
- Transmission counted **per link**.
- Propagation over the total distance.
- Router delays counted per router.
- RTT built correctly.
- Units in ms.

</details>

---

## Q4. Subnetting a branch ★★★ (10 marks)

A branch gets the block **172.16.40.0/24**. It needs **4 departments** (tellers, loans, admin, ATM/CCTV), each with up to **25 devices**, and each in its own subnet.

(a) Which prefix length suits them? How many usable hosts does each subnet get?
(b) List the first four subnets: network address, first host, last host, broadcast.
(c) A device has the address 172.16.40.77/27. Which subnet and department is it in?

<details><summary>Model answer</summary>

**(a)**
- 25 hosts need 5 host bits, since 2⁵ − 2 = 30 ≥ 25.
- That leaves 32 − 5 = **/27** (mask 255.255.255.224).
- Block size = 256 − 224 = **32**, giving **30 usable hosts** per subnet.

**(b)**

| Department | Network | First host | Last host | Broadcast |
|---|---|---|---|---|
| Tellers | 172.16.40.0/27 | .1 | .30 | .31 |
| Loans | 172.16.40.32/27 | .33 | .62 | .63 |
| Admin | 172.16.40.64/27 | .65 | .94 | .95 |
| ATM/CCTV | 172.16.40.96/27 | .97 | .126 | .127 |

**(c)**
- The subnets start at multiples of 32: 0, 32, **64**, 96. And 77 lies between 64 and 95.
- So it is in **172.16.40.64/27**, the **admin** subnet, whose broadcast is .95.

**Also write:** each subnet should be its own **VLAN**, with firewall or ACL rules between them. For example, ATM/CCTV devices must not reach the teller PCs.

**Marking points:**
- The correct host-bit reasoning (subtract 2).
- The mask and block size.
- A correct table.
- Correct placement of .77.

</details>

---

## Q5. Which layer? ★★★ (8 marks)

Answer in one line each, naming the OSI layer:
(a) Which two layers perform flow control?
(b) Which layer provides end-to-end encryption?
(c) Which layer chooses the path across routers?
(d) Which layer uses MAC addresses and detects bad frames?
(e) At which layer do a hub, a switch and a router each work?
(f) Which layer adds port numbers?

<details><summary>Model answer</summary>

- **(a)** **Data link** (hop to hop, between neighbours) and **transport** (end to end, for example TCP's window).
- **(b)** The **presentation layer** in the OSI model: it handles encryption, compression and format.
  - Nuance worth one line: in practice TLS runs between transport and application, and IPsec gives encryption at the network layer.
- **(c)** **Network** layer (routing, IP addresses; the device is a router).
- **(d)** **Data link** layer (MAC addresses and a CRC in the frame trailer).
- **(e)** Hub at **physical** (1), switch at **data link** (2), router at **network** (3).
- **(f)** **Transport** layer (TCP/UDP ports identify the application).

**Marking points:** the layer name **and** a one-phrase reason each.

</details>

---

## Q6. TCP or UDP? ★★ (6 marks)

For each service, choose TCP or UDP and give the reason:
(a) an RTGS payment message;
(b) the branch's CCTV live stream to head office;
(c) a DNS query;
(d) internet banking;
(e) IP phones (VoIP) between branches.

<details><summary>Model answer</summary>

| Service | Choice | Reason |
|---|---|---|
| (a) RTGS message | **TCP** | Every byte must arrive, in order. A lost or duplicated payment is unacceptable |
| (b) CCTV live | **UDP** | Speed matters more than perfection. A lost frame is better than a delayed one |
| (c) DNS query | **UDP** | One small question and one small answer; no handshake is needed, so it is fast. TCP is used for large replies and zone transfers |
| (d) Internet banking | **TCP** | HTTPS runs on TCP: reliable and ordered, needed for TLS |
| (e) VoIP | **UDP** | Real-time. A retransmitted word would arrive too late to be useful |

**Marking points:** the right choice, with **reliability vs speed** as the reason.

</details>

---

## Q7. Design a branch network ★★★ (10 marks)

Draw the network for a new branch. It has teller PCs, loan officers, ATMs, CCTV and guest Wi-Fi. It connects to head office (which has a DMZ) and to the DR site. Explain the security choices.

<details><summary>Model answer</summary>

```
                         Head office                                DR site
                  ┌────────────────────────┐                  ┌───────────┐
 Internet ──[Firewall]── DMZ (web, mail, DNS)                 │  Core DR  │
                  │     [Internal firewall]── Core banking    └─────▲─────┘
                  └─────────────▲──────────┘                        │
                                │ MPLS (primary)                    │
                                │ + IPsec VPN over Internet (backup)│
                        ┌───────┴────────┐──────────────────────────┘
                        │ Branch router  │
                        │ + firewall     │
                        └───────┬────────┘
                                │ trunk (802.1Q)
                        ┌───────┴────────┐
                        │ Branch switch  │
                        └─┬────┬────┬────┬─┘
                VLAN 10   20   30   40   50
                Teller  Loan  ATM  CCTV  Guest Wi-Fi (Internet only, isolated)
```

**Security choices:**
- **VLANs** separate the groups, with **ACLs / firewall rules** between them (**segmentation**).
  - ATMs talk only to the ATM switch at head office.
  - CCTV talks only to the video server.
  - Guest Wi-Fi reaches only the Internet and never the bank's internal network.
- **Two WAN links:** MPLS as the primary and an encrypted IPsec VPN as the backup. This removes a single point of failure, and the backup still protects the data.
- **Public services** (web, mail, DNS) live only in the head-office **DMZ**, behind two firewalls. The branch does not expose anything to the Internet.
- Switch ports: 802.1X or port security, and unused ports disabled.
- Central logging and monitoring; NTP for correct log times.

**Marking points:**
- A clear diagram.
- VLAN segmentation with rules.
- A redundant WAN.
- DMZ at head office.
- Guest isolation.
- At least two extra controls.

</details>

---

## Q8. Open the bank's website ★★ (8 marks)

A customer types `https://www.examplebank.com.bd` and presses Enter on a laptop that has just joined home Wi-Fi. List, in order, the protocols that run before the page appears, with one line each.

<details><summary>Model answer</summary>

1. **DHCP:** the laptop gets its IP address, mask, gateway and DNS server (Discover, Offer, Request, Ack).
2. **ARP:** the laptop finds the gateway router's MAC address, so it can send frames to it.
3. **DNS:** it asks for the IP address of `www.examplebank.com.bd` (over UDP 53). The resolver goes root → `.bd` → `com.bd` → the bank's name server.
4. **TCP three-way handshake** with that IP on port 443: SYN, SYN-ACK, ACK.
5. **TLS handshake:**
   - the server sends its **certificate**, and the browser checks the CA signature, the name and the expiry date;
   - the two sides agree a session key (with an ephemeral Diffie-Hellman exchange);
   - everything after this is encrypted.
6. **HTTP GET /** inside TLS. The server replies **200 OK** with the page, then the browser fetches images, CSS and scripts.
7. Along the way, **IP** routes every packet hop by hop and **NAT** on the home router rewrites the private source address to the public one.

**Marking points:**
- The correct order.
- DNS before TCP.
- TLS with the certificate check.
- HTTP over TLS.
- Mentioning ARP and NAT gives full marks.

</details>
