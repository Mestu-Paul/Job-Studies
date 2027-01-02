# 4. Application Protocols: DNS, DHCP, ARP, NAT, ICMP, Email, HTTP

These are the protocols that make everyday things work: typing a website name, getting an IP address, sending an email. Each section starts with what you see as a user, then shows what happens underneath.

Priority marks: **★★★** very likely, **★★** likely, **★** only if time.

**Which layer?** DNS, DHCP, SMTP, POP3, IMAP and HTTP are **application layer** (layer 7). ARP sits between layers 2 and 3. ICMP and NAT work at the **network layer** (layer 3). They are grouped here because exam questions mix them in one scenario.

---

## 1. DNS: turning names into IP addresses ★★★

### What happens

**Picture:** an officer types `www.examplebank.com.bd`. Computers cannot reach a name; they need an **IP address** such as `203.0.113.25`. **DNS (Domain Name System)** is the Internet's phone book: you give it a name, and it gives back the number.

DNS is **not one big server**. It is a tree, and each level knows only about the level below it:

```
                    . (root)
          ┌─────────┼─────────┐
         .com      .bd       .org        ← TLD (top-level domain) servers
                    │
                  .com.bd
                    │
             examplebank.com.bd         ← authoritative server (the bank's own)
                    │
          www.examplebank.com.bd → 203.0.113.25
```

**Step by step: the first time anyone in the office asks.**

```
 PC          Local resolver         Root      .bd TLD     Bank's DNS
  │ ① www.examplebank.com.bd?        │          │            │
  │ ───────────► │                   │          │            │
  │              │ ② ask root ──────►│          │            │
  │              │ ◄── "ask .bd" ─── │          │            │
  │              │ ③ ask .bd ──────────────────►│            │
  │              │ ◄── "ask the bank's DNS" ─── │            │
  │              │ ④ ask bank's DNS ────────────────────────►│
  │              │ ◄────────────── "203.0.113.25" ────────── │
  │ ◄── ⑤ 203.0.113.25 (and cached) │          │            │
```

1. The PC first checks its **own cache** and the `hosts` file. If not found, it asks the **local resolver** (the DNS server given by DHCP, usually the office's or ISP's).
2. The resolver asks a **root server**, which replies "I don't know, but ask the `.bd` servers."
3. The **TLD server** for `.bd` replies "ask `examplebank.com.bd`'s authoritative server."
4. The **authoritative server**, which holds the bank's real records, gives the IP.
5. The resolver returns the answer to the PC, and **both cache it** for a time called the **TTL** (time to live). Next time, the answer comes straight from the cache.

The PC asks one question and waits for the final answer: a **recursive** query. The resolver asks each server in turn and gets referrals: **iterative** queries. DNS uses **UDP port 53** for normal queries, and TCP 53 for large replies and zone transfers.

**Record types:**

| Record | Holds | Example |
|---|---|---|
| **A** | Name → IPv4 address | www → 203.0.113.25 |
| **AAAA** | Name → IPv6 address | www → 2001:db8::25 |
| **CNAME** | Alias → another name | ib.examplebank.com.bd → www.examplebank.com.bd |
| **MX** | The domain's **mail server** | examplebank.com.bd → mail.examplebank.com.bd |
| **NS** | Which servers are authoritative for the domain | ns1.examplebank.com.bd |
| **PTR** | IP → name (reverse lookup) | 203.0.113.25 → www... |
| **TXT** | Free text; used for **SPF, DKIM and DMARC** email security | "v=spf1 ..." |

**Scenario (prelim MCQ type):** *a website opens when you type its IP address, but not when you type its name.* The network, routing and web server all work, because the IP works. The **name lookup fails**, so the problem is **DNS**.
- Check the PC's DNS server setting.
- Run `nslookup www.examplebank.com.bd` to see whether any answer comes back.
- Try another DNS server.
- Clear a stale cache (`ipconfig /flushdns`).

**Link to security:** **DNS spoofing** or cache poisoning puts a false IP into a cache, sending users to a fake bank site. DNSSEC signs DNS answers to prevent this.

### Key points

- DNS maps names to IPs. Order: **cache → resolver → root → TLD → authoritative**.
- Answers are cached for the TTL.
- UDP 53 for queries, TCP 53 for zone transfers.
- "Works by IP, not by name" = a DNS problem.
- MX finds mail servers; TXT holds SPF/DKIM/DMARC.

**Exam line:** "DNS resolves a domain name to an IP address by querying, in turn, the root, TLD and authoritative name servers, with results cached for their TTL; it normally uses UDP port 53."

---

## 2. DHCP: getting an IP address automatically ★★★

### What happens

**Picture:** a new laptop is plugged into a branch network. It has **no IP address** and knows no server. Yet within seconds it has an IP, a gateway and a DNS server. **DHCP (Dynamic Host Configuration Protocol)** did that.

The four messages are remembered as **DORA**:

```
 New laptop (no IP yet)                        DHCP server
      │ ① DISCOVER  (broadcast)                      │
      │   "Is there any DHCP server out there?"      │
      │ ───────────────────────────────────────────► │
      │ ② OFFER                                      │
      │   "You can have 192.168.10.57"               │
      │ ◄─────────────────────────────────────────── │
      │ ③ REQUEST  (broadcast)                       │
      │   "I'd like 192.168.10.57, please."          │
      │ ───────────────────────────────────────────► │
      │ ④ ACK                                        │
      │   "It's yours for 8 hours. Gateway .1,       │
      │    DNS 192.168.10.2, mask 255.255.255.0"     │
      │ ◄─────────────────────────────────────────── │
```

- **Discover** is a **broadcast** (sent to everyone), because the laptop does not know the server's address.
- **Request** is also broadcast, so that any **other** DHCP servers that made offers learn they were not chosen.
- The address is given on a **lease** (a loan for a fixed time). The laptop renews it halfway through.
- DHCP uses **UDP**: **server port 67, client port 68**. It must use UDP because the laptop has no IP yet and cannot open a TCP connection.
- DHCP gives four things: **IP address, subnet mask, default gateway, DNS server**.

**Scenario:** *a branch PC shows an IP address of `169.254.x.x` and cannot reach anything.* That range is **APIPA** (Automatic Private IP Addressing). Windows gives itself this address when **no DHCP server answered**. So check:
- the cable or the switch port;
- whether the DHCP server is running and its pool has free addresses;
- whether a **DHCP relay** is configured, if the server is on another subnet (routers do not forward broadcasts).

### Key points

- **DORA**: Discover, Offer, Request, Acknowledge.
- UDP 67 (server) and 68 (client); Discover and Request are broadcasts.
- It gives the IP, mask, gateway and DNS, on a lease.
- **169.254.x.x = no DHCP reply.**
- Security note: a **rogue DHCP server** can hand out a fake gateway (MITM). Switches use **DHCP snooping** to block it.

**Exam line:** "DHCP assigns IP configuration automatically through the DORA exchange (Discover, Offer, Request, Acknowledge) over UDP ports 67 and 68; a 169.254.x.x address shows that no DHCP server responded."

---

## 3. ARP: finding the MAC address ★★★

### What happens

**Picture:** a PC knows the IP of its gateway (the router), `192.168.10.1`. But on a local Ethernet network, frames are delivered by **MAC address** (the 48-bit hardware address burned into each network card, such as `3C:52:82:1A:9F:04`), not by IP. So before sending, the PC must learn: **which MAC address belongs to 192.168.10.1?**

**ARP (Address Resolution Protocol)** finds it:

```
 PC 192.168.10.57                                  Router 192.168.10.1
   │ ① ARP Request (BROADCAST to all on the LAN)         │
   │   "Who has 192.168.10.1? Tell 192.168.10.57."       │
   │ ──────────────────────────────────────────────────► │ (every PC hears it;
   │                                                      │  only the owner replies)
   │ ② ARP Reply (UNICAST, only to the PC)               │
   │   "192.168.10.1 is at 3C:52:82:1A:9F:04."           │
   │ ◄────────────────────────────────────────────────── │
   │ PC stores it in its ARP cache                        │
```

- The answer is kept in the **ARP cache** for a few minutes, so ARP is not repeated for every packet. You can view it with `arp -a`.
- **Important:** to reach a server **on another network** (e.g. the Internet), the PC does **not** ARP for the server's IP. It ARPs for the **gateway's** MAC and sends the frame to the gateway, which forwards it.
- **RARP** was the old reverse (MAC → IP). DHCP replaced it.
- **IPv6 has no ARP.** It uses **NDP (Neighbor Discovery Protocol)**, built on ICMPv6, for the same job.

**Link to security:** **ARP spoofing**. ARP has no authentication, so an attacker on the LAN can reply "I am 192.168.10.1". The victims then send all their traffic to the attacker: a man-in-the-middle attack. Defences are **Dynamic ARP Inspection** on switches, static ARP entries for key devices, and encryption (TLS) so that stolen traffic cannot be read.

### Key points

- ARP: **IP → MAC** on the local network. Request = broadcast; reply = unicast.
- Results are cached (`arp -a`).
- For a remote destination, ARP resolves the **gateway's** MAC.
- IPv6 uses NDP instead of ARP.

**Exam line:** "ARP resolves a known IPv4 address to a MAC address on the local network by broadcasting a request and receiving a unicast reply, which is cached; IPv6 uses Neighbor Discovery instead."

---

## 4. NAT and PAT: many private PCs, one public IP ★★

### What happens

**Picture:** a bank branch has 40 PCs with **private** addresses (`192.168.10.x`). Private addresses are not allowed on the Internet. The branch has just **one public IP** from its ISP, `203.0.113.9`. How do all 40 PCs reach the Internet?

The router does **NAT (Network Address Translation)**. It **rewrites the source address** of each outgoing packet to its own public IP, and remembers who sent what.

When many PCs share one public IP, the router also changes the **port number** to tell them apart. This is **PAT (Port Address Translation)**, also called NAT overload. It is what nearly every office and home router does.

```
Inside (private)                Router (PAT)                Internet
192.168.10.21:51000 ──►  rewrites to 203.0.113.9:40001 ──► server
192.168.10.35:51000 ──►  rewrites to 203.0.113.9:40002 ──► server
```

The router's **translation table**:

| Inside address : port | Outside (public) address : port | Destination |
|---|---|---|
| 192.168.10.21 : 51000 | 203.0.113.9 : 40001 | 198.51.100.7 : 443 |
| 192.168.10.35 : 51000 | 203.0.113.9 : 40002 | 198.51.100.7 : 443 |

When the reply comes back to `203.0.113.9:40002`, the router looks up the table and forwards it to `192.168.10.35:51000`.

**Private IPv4 ranges** (RFC 1918):
- `10.0.0.0/8`
- `172.16.0.0/12` (172.16 to 172.31)
- `192.168.0.0/16`

**Types:**
- **Static NAT:** one private IP ↔ one fixed public IP. Used to publish a server, for example the bank's web server in the DMZ.
- **Dynamic NAT:** private IPs take public IPs from a pool.
- **PAT:** many private IPs share one public IP, separated by port.

**Side benefits and costs.**
- *Benefits:*
  - saves public IPv4 addresses;
  - hides the internal addressing;
  - outsiders cannot start a connection to an inside PC unless a rule allows it.
- *Costs:* it breaks some protocols that carry IP addresses inside their data, and it makes end-to-end tracing harder.

### Key points

- NAT rewrites private ↔ public addresses at the border router.
- PAT also rewrites ports, so many hosts share one public IP.
- Static NAT is used to publish servers.
- NAT is not a firewall, but it hides internal hosts.

**Exam line:** "NAT translates private internal addresses to a public address at the network border; PAT additionally uses port numbers so that many hosts can share a single public IP, tracked in a translation table."

---

## 5. ICMP: ping and traceroute ★★

### What happens

**ICMP (Internet Control Message Protocol)** carries **error and test messages** for IP. It is the network's way of saying "cannot reach", "too many hops", or "yes, I'm here". It works at layer 3 and has **no port numbers**.

**Ping:** sends an ICMP **Echo Request**; the target answers with an **Echo Reply**. It shows:
- whether the host is reachable at the IP level;
- the **round-trip time** (RTT);
- packet loss.

If ping fails, the host may be down, the route may be broken, or a firewall may be blocking ICMP. Many servers block ping, so **"no ping" does not always mean "down"**.

**Traceroute** (`tracert` on Windows) shows **every router on the path**. It uses a clever trick with the **TTL** (time to live) field:
- Every IP packet carries a TTL number. Each router **subtracts 1**.
- When TTL reaches 0, the router **drops** the packet and sends back an ICMP **"Time Exceeded"** message, which reveals the router's address.

```
Send TTL=1 → Router 1 drops it → "Time Exceeded from R1"   (hop 1 found)
Send TTL=2 → R1 passes, R2 drops → "Time Exceeded from R2" (hop 2 found)
Send TTL=3 → ... reaches the server → reply                (done)
```

So traceroute sends packets with TTL 1, 2, 3, … and learns one hop each time. Where the replies stop, or times suddenly jump, is where the problem is.

**Troubleshooting order (bottom-up):**
1. Cable and link light: layer 1.
2. `ipconfig`: did I get an IP (not 169.254)?
3. Ping the gateway, then a remote IP.
4. `nslookup` the name: DNS.
5. `telnet host 443`: is the port open?
6. Check the application itself.

### Key points

- ICMP = error and diagnostic messages for IP; no ports.
- Ping = echo request/reply: reachability and RTT.
- Traceroute = increasing TTL + "Time Exceeded" replies map the path.
- ICMP is often rate-limited or blocked (also a defence against ICMP floods).

**Exam line:** "ICMP carries IP error and diagnostic messages; ping uses echo request and reply to test reachability and RTT, and traceroute sends packets with increasing TTL so that each router returns a Time Exceeded message, revealing the path."

---

## 6. Email from end to end ★★★ (asked in AD 2025)

### What happens

**Story:** Rahim (`rahim@examplebank.com.bd`) sends an email to Karim (`karim@mailprovider.com`). Karim reads it later on his phone.

Three different protocols carry it at different stages, and **all of them run over TCP**:
- **SMTP (Simple Mail Transfer Protocol)** is for **sending and forwarding**: it **pushes** mail.
- **POP3 or IMAP** are for the receiver **fetching** mail from their mailbox: they **pull** mail.

```
  Rahim's mail app          Bank's mail server                    Karim's provider             Karim's phone
  (client)                  (sender's server)                     mail server                  (client)
       │                           │                                   │                           │
       │ ① SMTP, TCP 587          │                                   │                           │
       │  (with login + TLS)       │                                   │                           │
       │ ─────────────────────────►│                                   │                           │
       │                           │ ② DNS: MX record of               │                           │
       │                           │    mailprovider.com? (UDP 53)     │                           │
       │                           │ ③ SMTP, TCP 25                    │                           │
       │                           │ ─────────────────────────────────►│                           │
       │                           │                                   │ stores in Karim's mailbox │
       │                           │                                   │ ④ IMAP (TCP 143/993)      │
       │                           │                                   │   or POP3 (TCP 110/995)   │
       │                           │                                   │ ◄──────────────────────── │
       │                           │                                   │ ─────── message ────────► │
```

1. Rahim's mail client **submits** the message to his own bank's mail server with **SMTP** on **TCP port 587** (or 465), after logging in, over TLS.
2. The bank's server looks up the **MX record** of `mailprovider.com` in **DNS** to find the receiving mail server.
3. The bank's server forwards the mail to that server with **SMTP** on **TCP port 25** (server to server).
4. The mail waits in Karim's **mailbox**. Karim's phone **retrieves** it with **IMAP** (TCP 143, or 993 secured) or **POP3** (TCP 110, or 995 secured).

**If either person uses webmail** (reading mail in a browser), the browser talks **HTTPS (TCP 443)** to the webmail server. The servers still use SMTP between themselves.

**Why TCP?** Email must arrive **complete and exact**. A missing part of a letter or attachment is not acceptable, so it needs TCP's reliable, ordered delivery.

**POP3 vs IMAP:**

| | POP3 | IMAP |
|---|---|---|
| Idea | **Download** mail to the device, usually deleting it from the server | **Read on the server**; the device keeps a synced view |
| Multiple devices | Poor: mail ends up on one device | Good: phone, laptop and web all see the same folders |
| Folders, read/unread flags | Not synced | Synced |
| Server storage | Low | Higher |
| Ports | 110, secure **995** | 143, secure **993** |

> **Model answer box (AD 2025 style):** *"A person sends an email. Which application-layer and transport-layer protocols are used? Show the flow."*
>
> - **Application layer:** SMTP to send. The client submits to its server on port 587, and server forwards to server on port 25. DNS finds the receiver's mail server (MX record). POP3 or IMAP lets the receiver retrieve the mail (110/143, or 995/993 over TLS). HTTPS is used if webmail is involved.
> - **Transport layer:** **TCP** for SMTP, POP3, IMAP and HTTPS, because email needs reliable, ordered, error-free delivery. DNS lookups use UDP 53.
> - **Flow:** sender client →(SMTP/TCP 587)→ sender's mail server →(DNS MX lookup)→ (SMTP/TCP 25) → receiver's mail server (mailbox) →(IMAP or POP3/TCP)→ receiver client.
> - **Security (extra marks):** TLS on each hop (STARTTLS, or 465/993/995); SPF, DKIM and DMARC verify that the sending server may send for the domain.
> - Draw the four boxes with labelled arrows, as above.

### Key points

- **SMTP = push** (client → server, and server → server). **POP3/IMAP = pull** (mailbox → client).
- All of them run over **TCP**. DNS MX lookup uses UDP 53.
- Ports: 25 (server-server), 587/465 (submission), 110/995 POP3, 143/993 IMAP.
- IMAP syncs across devices; POP3 downloads.

**Exam line:** "Email is sent with SMTP (client to server on 587, server to server on 25) after a DNS MX lookup, and is retrieved by the receiver with POP3 or IMAP; all these application protocols use TCP for reliable delivery."

---

## 7. HTTP and HTTPS ★★★

### What happens

**HTTP (HyperText Transfer Protocol)** is how a browser or app asks a web server for something and gets an answer. It is a simple **request → response** conversation over TCP.

```
Browser                                              Bank web server
   │  GET /accounts/balance HTTP/1.1                        │
   │  Host: ib.examplebank.com.bd                           │
   │  Cookie: session=ab12cd...                             │
   │ ──────────────────────────────────────────────────────►│
   │                                                        │
   │  HTTP/1.1 200 OK                                       │
   │  Content-Type: application/json                        │
   │  {"balance": 52340.75}                                 │
   │ ◄──────────────────────────────────────────────────────│
```

**Methods (the verb of the request):**

| Method | Meaning | Bank example |
|---|---|---|
| **GET** | Read data; should not change anything | View the balance |
| **POST** | **Create** something new / submit | Submit a new fund transfer |
| **PUT** | **Update or replace** a whole resource | Replace the full beneficiary record |
| **PATCH** | Update **part** of a resource | Change only the beneficiary's nickname |
| **DELETE** | Remove | Delete a saved beneficiary |

**Status codes (the server's answer), by first digit:**
- **1xx** information;
- **2xx** success;
- **3xx** go somewhere else;
- **4xx** the **client** made a mistake;
- **5xx** the **server** failed.

| Code | Meaning | When you see it |
|---|---|---|
| 200 OK | Success | Page or data returned |
| 201 Created | New resource made | After a POST creates a transfer |
| 301 Moved Permanently | Permanent redirect | http:// always sent to https:// |
| 302 Found | Temporary redirect | After login, go to the dashboard |
| 400 Bad Request | Request is malformed | Missing or invalid field |
| 401 Unauthorized | **Not logged in** / bad credentials | Session expired |
| 403 Forbidden | Logged in, but **not allowed** | A teller opens an admin page |
| 404 Not Found | No such resource | Wrong URL |
| **429 Too Many Requests** | **Rate limit** hit | Too many OTP requests in a minute |
| 500 Internal Server Error | Bug or crash on the server | Unhandled exception |
| 503 Service Unavailable | Server overloaded or in maintenance | Salary-day overload, DDoS |

Remember the trap: **401 = who are you?** (authentication); **403 = I know you, but no** (authorization).

**Stateless + cookies.** HTTP is **stateless**: every request stands alone, and the server does not remember the last one by itself. To keep you logged in, the server gives the browser a **session cookie** after login, and the browser sends it back with every request. This is why cookies must be protected (`Secure`, `HttpOnly`, `SameSite` flags): a stolen session cookie lets an attacker act as you.

**HTTPS = HTTP over TLS** (port **443**).
- TLS first sets up an encrypted, authenticated channel. The server proves its identity with a **digital certificate**, and both sides agree on a session key.
- HTTP then runs inside that channel.
- HTTPS gives **confidentiality** (no one can read it), **integrity** (no one can change it) and **server authentication** (it is the real bank).
- Plain HTTP (port 80) sends everything, including passwords, as readable text.

### Key points

- HTTP: request/response over TCP; methods GET/POST/PUT/PATCH/DELETE.
- 2xx success, 3xx redirect, 4xx client error, 5xx server error. 401 ≠ 403; 429 = rate limit.
- Stateless; sessions use cookies.
- HTTPS = HTTP + TLS on port 443.

**Exam line:** "HTTP is a stateless request-response application protocol over TCP in which methods such as GET, POST and PUT act on resources and status codes report the result; HTTPS runs HTTP inside TLS on port 443 for confidentiality, integrity and server authentication."

---

## 8. Other protocols in one line each ★★

| Protocol | Port | One line | Note |
|---|---|---|---|
| **FTP** | TCP 20/21 | Transfers files; sends passwords as plain text | Avoid in banks |
| **SFTP** | TCP 22 | File transfer inside SSH; encrypted | Use for bank file exchange (e.g. BEFTN files) |
| **FTPS** | TCP 990 | FTP with TLS | Different from SFTP |
| **Telnet** | TCP 23 | Remote command line, **unencrypted** | Still useful to **test whether a port is open** |
| **SSH** | TCP 22 | Remote command line, **encrypted**, key or password login | Replaces Telnet for administration |
| **SNMP** | UDP 161 (traps 162) | Monitors and manages routers, switches and servers (CPU, bandwidth, alerts) | Use v3, which adds encryption and authentication |
| **NTP** | UDP 123 | Synchronises clocks across all systems | See below |
| **LDAP** | TCP 389 (LDAPS 636) | Queries a user directory such as Active Directory | Central login for staff |
| **RDP** | TCP 3389 | Windows remote desktop | Never expose directly to the Internet |

**Why NTP matters in a bank:**
- Every transaction, log entry and audit record carries a **timestamp**. If server clocks differ, an investigator cannot put events in the right order during an incident.
- Time-limited OTPs and TLS certificate checks fail.
- Settlement cut-off times become disputed.

**SOAP vs REST** (SOAP was asked in Assistant Programmer 2019). Both are ways for programs to call each other's services over the web.

| | SOAP | REST |
|---|---|---|
| What it is | A **protocol** with strict rules | An **architectural style** |
| Message format | **XML only**, inside a SOAP envelope | Usually JSON (also XML, text) |
| Contract | Formal **WSDL** file describes the service | Usually an OpenAPI document; less strict |
| Transport | HTTP, SMTP and others | HTTP |
| Operations | Named operations (e.g. `TransferFunds`) | HTTP methods on resources (`POST /transfers`) |
| Security | Built-in **WS-Security** standards | HTTPS, OAuth, tokens |
| Weight | Heavier, slower | Lighter, faster |
| Typical use | Older banking and enterprise integrations, where strict contracts are required | Mobile apps, modern web APIs, open banking |

### Key points

- Secure replacements: Telnet → SSH, FTP → SFTP, HTTP → HTTPS, SNMPv1/2 → SNMPv3.
- NTP keeps logs and transactions correctly ordered in time.
- SOAP = strict XML protocol with WSDL; REST = lightweight style using HTTP methods and JSON.

**Exam line:** "SOAP is an XML-based messaging protocol with a formal WSDL contract and built-in WS-Security, while REST is a lighter architectural style that uses HTTP methods on resources, usually with JSON."

---

## 9. Putting it together: opening the bank's website ★★★

### What happens

**Story:** an officer arrives at a branch, switches on a PC and opens `https://ib.examplebank.com.bd`. Here is everything that happens, in order. This one picture uses every section above.

```
 PC                 DHCP srv   DNS resolver   Gateway router        Bank web server
  │                    │            │               │                      │
  │ ① DHCP: DORA       │            │               │                      │
  │ ◄════════════════► │            │               │                      │
  │   got IP, mask, gateway, DNS    │               │                      │
  │                                 │               │                      │
  │ ② ARP: "who has the gateway IP?" ─────────────► │                      │
  │ ◄──────────────── gateway's MAC ─────────────── │                      │
  │                                 │               │                      │
  │ ③ DNS: ib.examplebank.com.bd? ─►│ (root → TLD → authoritative)        │
  │ ◄──────── 203.0.113.25 ──────── │               │                      │
  │                                                 │                      │
  │ ④ TCP handshake to 203.0.113.25:443  ──── via gateway, NAT ──────────► │
  │    SYN → SYN-ACK → ACK                                                 │
  │                                                                        │
  │ ⑤ TLS handshake: server sends its certificate; PC verifies it;         │
  │    both agree on a session key                                         │
  │ ◄════════════════════════════════════════════════════════════════════► │
  │                                                                        │
  │ ⑥ HTTP GET / (inside TLS)  ──────────────────────────────────────────► │
  │ ◄───────────────────── 200 OK + login page ─────────────────────────── │
```

| Step | Protocol | Layer | What it solves |
|---|---|---|---|
| 1 | DHCP (UDP 67/68) | Application | "What is my IP, gateway and DNS?" |
| 2 | ARP | Link / network | "What is my gateway's MAC?" |
| 3 | DNS (UDP 53) | Application | "What is the site's IP?" |
| 4 | TCP handshake | Transport | "Open a reliable connection to port 443" |
| – | NAT at the router | Network | "Use the branch's public IP outside" |
| 5 | TLS | Between transport and application (session/presentation) | "Is this the real bank? Encrypt everything" |
| 6 | HTTP | Application | "Give me the page" |

**Using it to troubleshoot:** each step can fail, and each failure has its own symptom.

| Symptom | Step that failed |
|---|---|
| IP is 169.254.x.x | DHCP |
| Cannot ping the gateway | Cable, switch, or ARP/LAN |
| Works by IP, not by name | DNS |
| "Connection refused" or timeout on 443 | TCP: the service is down, or a firewall blocks it |
| Browser certificate warning | TLS: wrong or expired certificate, or an attacker in the middle |
| 404 / 500 / 503 | HTTP: an application or server problem |

### Key points

- Order: **DHCP → ARP → DNS → TCP → TLS → HTTP**.
- Troubleshoot bottom-up and match the symptom to the step.

**Exam line:** "When a user opens a secure website, the host obtains its configuration by DHCP, resolves the gateway's MAC by ARP and the site's IP by DNS, opens a TCP connection with a three-way handshake, establishes TLS using the server's certificate, and then exchanges HTTP requests inside the encrypted channel."

---

## Quick revision

| Topic | One line |
|---|---|
| DNS | Name → IP; cache → resolver → root → TLD → authoritative; UDP 53 |
| DNS records | A, AAAA, CNAME, MX (mail), NS, PTR (reverse), TXT (SPF/DKIM/DMARC) |
| "IP works, name doesn't" | DNS problem |
| DHCP | DORA; UDP 67/68; gives IP, mask, gateway, DNS |
| 169.254.x.x | No DHCP reply (APIPA) |
| ARP | IP → MAC on the LAN; broadcast request, unicast reply; IPv6 uses NDP |
| NAT / PAT | Private ↔ public; PAT adds ports so many share one IP |
| ICMP | Ping (echo) and traceroute (TTL + Time Exceeded); no ports |
| Email | SMTP push (587 client, 25 server); POP3/IMAP pull; all TCP |
| POP3 vs IMAP | Download vs synced on the server; 110/995 vs 143/993 |
| HTTP methods | GET read, POST create, PUT replace, PATCH partial, DELETE |
| Status codes | 401 not logged in, 403 not allowed, 429 rate limit, 503 overloaded |
| HTTPS | HTTP inside TLS, port 443 |
| Secure versions | SSH for Telnet, SFTP for FTP, SNMPv3, HTTPS |
| SOAP vs REST | Strict XML + WSDL vs light HTTP + JSON |
| Opening a site | DHCP → ARP → DNS → TCP → TLS → HTTP |
