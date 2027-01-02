# Networking 1: Layers and Devices

This note explains how data travels across a network, in simple steps. Read it slowly once. After that, the tables are enough for revision.

Priority: **★★★** very likely in the exam · **★★** likely · **★** only if time.

---

## 1. The big picture: one journey ★★★

### What happens

A customer in Rajshahi types `www.examplebank.com.bd` into a phone browser. One second later the login page appears. Many small jobs had to happen in that second:

```
 Customer's phone (Rajshahi)                         Bank web server (Dhaka)
 ┌──────────────┐                                    ┌──────────────┐
 │   Browser    │                                    │  Web server  │
 └──────┬───────┘                                    └──────▲───────┘
        │  1. "What is the number of this name?"  (DNS)     │
        │  2. Open a reliable connection          (TCP)     │
        │  3. Put the server's address on it      (IP)      │
        │  4. Hand it to the next box nearby      (Wi-Fi / Ethernet)
        │  5. Turn it into signals                (radio, light, electricity)
        ▼                                                   │
   Wi-Fi router ──► ISP ──► many routers across the country ─┘
```

Think of the five jobs like this:

| Job | Plain question it answers | Who does it |
|---|---|---|
| **Name** | "The customer typed a name; what is the address?" | DNS |
| **Reliable delivery** | "Did every piece arrive, in order, with nothing missing?" | TCP |
| **Address and route** | "Which computer in the world, and which way to go?" | IP and routers |
| **Next hop** | "Which device on *this* cable or Wi-Fi gets it next?" | Ethernet / Wi-Fi, MAC address, switch |
| **Signal** | "How do 0s and 1s travel over the wire or the air?" | Cable, fibre, radio |

No single program does all of this. Each job is done by a different **layer**. That is the whole idea of networking models.

### Key points

- Sending data needs many separate jobs: naming, reliable delivery, addressing, the next hop, and signals.
- Each job is handled by its own layer and its own protocols.

**Exam line:** "Network communication is divided into layers, each solving one part of the problem — naming, reliable delivery, addressing and routing, local delivery, and physical transmission."

---

## 2. Why layers, and encapsulation ★★★

### What happens

**Why layers?**
- **Divide the work:** each layer does one job and trusts the layer below for the rest.
- **Change one part without touching others:** you can switch from Wi-Fi to fibre and the browser does not care.
- **Different companies can build different parts** and still work together, because the interface between layers is standard.
- **Easier troubleshooting:** you check one layer at a time.

**Encapsulation** means: going **down** the layers on the sender, each layer **adds its own header** (a small label with its information) in front of the data. Going **up** on the receiver, each layer **reads and removes** its own header. The removing is called **decapsulation**.

It is like putting a letter in an envelope, then that envelope in a courier bag, then the bag in a truck. Each wrapper has its own label for its own handler.

```
SENDER (going down)                                    Name of the unit (PDU)

Application   [            DATA              ]          Data / message
Transport     [TCP hdr][      DATA           ]          Segment
Network       [IP hdr][TCP hdr][   DATA      ]          Packet
Data link     [Eth hdr][IP hdr][TCP hdr][DATA][FCS]     Frame
Physical      0101110010101011100101...                 Bits

RECEIVER (going up): each layer reads its own header, removes it, passes the rest up.
```

- **TCP header** has the **port numbers** (which program) and sequence numbers (ordering).
- **IP header** has the **source and destination IP addresses** (which computer).
- **Ethernet header** has the **source and destination MAC addresses** (which device on this local link). The **FCS** trailer is a checksum to detect errors.

Routers in the middle open only up to the IP header; switches open only up to the Ethernet header.

### Key points

| Layer | PDU name | Header contains |
|---|---|---|
| Application | Data | Request, e.g. "GET /login" |
| Transport | **Segment** (TCP) / datagram (UDP) | Port numbers, sequence numbers |
| Network | **Packet** | IP addresses |
| Data link | **Frame** | MAC addresses, FCS trailer |
| Physical | **Bits** | — |

**Exam line:** "Encapsulation is the process in which each layer adds its own header to the data from the layer above — segment, packet, frame, bits — and the receiver removes them in reverse order."

---

## 3. The OSI model: seven layers ★★★

### What happens

OSI (Open Systems Interconnection) is a **reference model** with 7 layers. It is used for teaching and troubleshooting; the real Internet runs on TCP/IP (section 4), but exams ask OSI all the time.

**Mnemonic, top to bottom (7 → 1):** **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing
(Application, Presentation, Session, Transport, Network, Data link, Physical)

Bottom to top (1 → 7): **P**lease **D**o **N**ot **T**ouch **S**teve's **P**et **A**lligator.

Now each layer in one plain sentence.

**7. Application — "the service the user wants."**
Gives network services to programs: web, email, file transfer, names.
- Protocols: HTTP/HTTPS, SMTP, POP3, IMAP, FTP, DNS, DHCP, SNMP, SSH, Telnet.
- Symptom when it breaks: the network works, but one service fails (for example, the email app cannot log in).

**6. Presentation — "make the data readable by both sides."**
Translates formats, compresses, and **encrypts/decrypts**.
- Examples: character encoding (ASCII, Unicode), JPEG, MP3, encryption (classic OSI answer for SSL/TLS).
- Symptom: data arrives but looks garbled, wrong characters, or cannot be decrypted.

**5. Session — "open, keep and close the conversation."**
Sets up, manages and ends sessions; adds **checkpoints** so a long transfer can resume from the last checkpoint.
- Examples: NetBIOS, RPC, session tokens in concept.
- Symptom: you are logged out in the middle of work; a long transfer restarts from zero.

**4. Transport — "deliver the whole message, reliably, to the right program."**
End-to-end delivery between two hosts: splits data into segments, numbers them, **port numbers** pick the program, **flow control** (do not flood the receiver), **error control** and retransmission.
- Protocols: **TCP** (reliable, connection-based), **UDP** (fast, no guarantee).
- Symptom: slow or broken transfers, a port is blocked, "connection refused".

**3. Network — "find the path across many networks."**
**Logical addressing (IP)** and **routing** between different networks.
- Protocols: IP, ICMP (ping), routing protocols (RIP, OSPF, BGP). Device: **router**.
- Symptom: you can reach local PCs but not other branches or the Internet (wrong gateway, route missing).

**2. Data link — "deliver to the next device on the same link."**
Builds **frames**, uses **MAC addresses**, detects errors (FCS/CRC), **flow control on the link**, and controls who may send on a shared medium.
- Protocols: Ethernet, Wi-Fi (802.11), PPP, ARP is often placed here (it links layer 3 to layer 2). Devices: **switch**, bridge.
- Symptom: link LED on, but no communication with the PC next door; duplicate MAC; a switch port problem.

**1. Physical — "send the bits as signals."**
Cables, connectors, voltages, light, radio, bit timing.
- Examples: UTP cable (Ethernet), fibre, RJ-45, Wi-Fi radio. Devices: **hub, repeater**, cable, NIC's physical part.
- Symptom: **link LED not blinking**, cable unplugged, cut fibre, bad connector.

### Key points

| # | Layer | Job in one line | Protocols / examples | Device | PDU |
|---|---|---|---|---|---|
| 7 | Application | Network services for programs | HTTP, SMTP, DNS, FTP, DHCP | Gateway, proxy | Data |
| 6 | Presentation | Format, compress, encrypt | ASCII, JPEG, TLS (classic answer) | — | Data |
| 5 | Session | Open, manage, close sessions; checkpoints | NetBIOS, RPC | — | Data |
| 4 | Transport | End-to-end delivery, ports, reliability | TCP, UDP | Firewall (L4) | Segment |
| 3 | Network | IP addressing, routing | IP, ICMP, OSPF | **Router** | Packet |
| 2 | Data link | Framing, MAC, link errors | Ethernet, Wi-Fi, PPP | **Switch**, bridge | Frame |
| 1 | Physical | Bits as signals | UTP, fibre, radio | **Hub**, repeater | Bits |

**Exam line:** "The OSI model has seven layers — physical, data link, network, transport, session, presentation and application — each providing a service to the layer above."

---

## 4. The TCP/IP model ★★★

### What happens

TCP/IP is the model the Internet actually uses. It merges some OSI layers, so it has **4 layers** (some books show 5 by splitting the bottom one).

```
        OSI (7)                     TCP/IP (4)
 ┌──────────────────┐
 │ 7 Application    │
 │ 6 Presentation   │  ───────►  Application      HTTP, SMTP, DNS, FTP, TLS
 │ 5 Session        │
 ├──────────────────┤
 │ 4 Transport      │  ───────►  Transport        TCP, UDP
 ├──────────────────┤
 │ 3 Network        │  ───────►  Internet         IP, ICMP, ARP*
 ├──────────────────┤
 │ 2 Data link      │  ───────►  Network access   Ethernet, Wi-Fi
 │ 1 Physical       │            (link)
 └──────────────────┘
```

\*ARP sits on the border between Internet and link layers; books differ.

### Key points

| Point | OSI | TCP/IP |
|---|---|---|
| Layers | 7 | 4 (or 5) |
| Nature | Reference model, theory first | Practical, protocols came first |
| Session and presentation | Separate layers | Inside the application layer |
| Used on the Internet | No | Yes |

**Exam line:** "TCP/IP has four layers — application, transport, internet and network access — and combines OSI's top three layers into one application layer and its bottom two into the network access layer."

---

## 5. "Which layer does X?" ★★★

### What happens

Bangladesh Bank has asked exactly this type of question: *which layers do flow control* (2019) and *which layer does end-to-end encryption* (2023). Learn this table.

| Function | Expected exam answer | Why / note |
|---|---|---|
| **Flow control** | **Data link (2)** and **Transport (4)** | Data link: between two neighbouring devices (hop to hop). Transport: between the two end hosts (TCP window). |
| **Error control** | Data link (2) and Transport (4) | Data link detects with CRC/FCS; TCP retransmits lost segments |
| **End-to-end encryption** | **Presentation (6)** in the classic OSI answer | See the nuance below |
| Compression, format translation | Presentation (6) | |
| Checkpoints, dialog control | Session (5) | |
| Port numbers, segmentation | Transport (4) | |
| End-to-end (process to process) delivery | Transport (4) | Network layer is host to host |
| Routing, logical (IP) address | Network (3) | |
| Fragmentation of packets | Network (3) | |
| MAC address, framing | Data link (2) | |
| Access control on shared medium (CSMA/CD, CSMA/CA) | Data link (2), MAC sublayer | |
| Voltages, cables, bit timing | Physical (1) | |

**The encryption nuance (write both lines for full marks):**
- In **OSI theory**, encryption and decryption belong to the **presentation layer**, so "end-to-end encryption = presentation layer" is the expected answer.
- In **practice**, TLS (used by HTTPS) runs **above TCP and below the application** — it does not map neatly to one OSI layer. IPsec encrypts at the **network layer**, and Wi-Fi WPA2/WPA3 encrypts at the **data link layer** (but only over the wireless hop, so that is *not* end-to-end).

### Key points

- Flow control: **layer 2 and layer 4**. Error control: also 2 and 4.
- Encryption (exam answer): **layer 6**; TLS practically between 4 and 7; IPsec at 3.

**Exam line:** "Flow control is performed at the data link layer (hop to hop) and the transport layer (end to end); in the OSI model, encryption for end-to-end security belongs to the presentation layer, though TLS in practice operates between transport and application."

---

## 6. Network devices ★★★

### What happens

Picture a bank branch: 10 PCs, a printer, a Wi-Fi point for staff laptops, and one link to head office. Which box does what?

| Device | What it looks at | Layer | What it does, in plain words |
|---|---|---|---|
| **Repeater** | Nothing, only the signal | 1 | Makes a weak signal strong again for a longer cable |
| **Hub** | Nothing | 1 | Copies every bit to **all** ports. Everyone hears everything. Old. |
| **Bridge** | MAC address | 2 | Joins two LAN segments, forwards only if needed |
| **Switch** | **MAC address** | 2 | Learns which PC is on which port; sends a frame **only to the right port** |
| **Access point** | MAC address | 2 | Connects Wi-Fi devices to the wired LAN |
| **Router** | **IP address** | 3 | Connects **different networks**; chooses the path |
| **Firewall** | IP, port, sometimes content | 3–7 | Allows or blocks traffic by rules |
| **Gateway** | Whole message | up to 7 | Translates between different protocols or systems |

A **Layer 3 switch** is a switch that can also route between VLANs.

**Collision domain and broadcast domain** — the classic counting question.

- **Collision domain:** a group of devices where, if two send at the same time, their signals crash. A **hub** puts everything into one collision domain. **Each switch port** is its own collision domain. Routers also separate them.
- **Broadcast domain:** a group that receives a broadcast ("hello everyone"). Switches **forward** broadcasts; **routers stop them**. So each **router interface** is a separate broadcast domain (and so is each VLAN).

**Counted example:**

```
        PC1  PC2  PC3  PC4                 PC5  PC6  PC7
         │    │    │    │                   │    │    │
        ┌┴────┴────┴────┴┐                 ┌┴────┴────┴┐
        │     SWITCH     │                 │    HUB    │
        └───────┬────────┘                 └─────┬─────┘
                │                                │
                └──────────┐          ┌──────────┘
                         ┌─┴──────────┴─┐
                         │    ROUTER    │
                         └──────────────┘
```

- Collision domains: the switch has 5 used ports (4 PCs + the link to the router) = **5**. The hub and everything on it (3 PCs + its link to the router) = **1**. Total = **6**.
- Broadcast domains: the router has 2 interfaces in use = **2**.

### Key points

- Hub = layer 1, all one collision domain. Switch = layer 2, one collision domain per port. Router = layer 3, one broadcast domain per interface.
- Switch uses **MAC**; router uses **IP**.

**Exam line:** "A switch forwards frames by MAC address and separates collision domains per port, while a router forwards packets by IP address between networks and separates broadcast domains."

---

## 7. LAN, MAN, WAN and topologies ★

### What happens

| Type | Area | Bank example |
|---|---|---|
| **PAN** | A few metres | Bluetooth headset |
| **LAN** | One building | A branch office network |
| **MAN** | One city | Branches across Dhaka linked by fibre |
| **WAN** | Country or world | Head office linked to branches in all districts |

**Topologies:**

```
 Bus:   ──●────●────●────●──       one cable; one break stops all
 Star:      ●   ●                  all to a central switch; most common LAN
             \ /
          ●──[SW]──●
 Ring:   ●──●──●──●──(back)        data goes around; one break can stop all
 Mesh:   every node linked to many others; very reliable, costly (bank WAN core)
```

### Key points

- Star is the normal LAN today (central switch). Mesh gives redundancy for critical links.

**Exam line:** "A LAN covers a building, a MAN a city and a WAN a country or more; star topology is standard for LANs and mesh is used where high reliability is needed."

---

## 8. Troubleshooting from the bottom up ★★★

### What happens

When "the network is down", check from **layer 1 upwards**. Lower layers must work before higher ones can.

| Layer | Symptom | What to check | Tool |
|---|---|---|---|
| 1 Physical | **Link LED not blinking**, "cable unplugged" | Cable, connector, port, power | Eyes, cable tester |
| 2 Data link | LED on, but cannot reach the PC next to you | Switch port, VLAN, duplicate MAC | `arp -a`, switch port status |
| 3 Network | Can reach local PCs, not other branches / Internet | IP address, mask, **default gateway**, routes | `ipconfig`, `ping <gateway>`, `tracert` |
| 4 Transport | Server answers ping, but the service does not open | Is the **port** open or blocked by a firewall? | `telnet host 443`, `Test-NetConnection host -Port 443` |
| 7 Application | **Site opens by IP, not by name** | **DNS** settings or DNS server | `nslookup name` |
| Any | Need to see the actual traffic | Packets on the wire | **Wireshark**, tcpdump |

**Prelim scenarios to know (all were asked):**
- Ethernet cable connected, but the link LED does not blink → check the **physical layer** first.
- A website opens by IP address but not by domain name → the problem is **DNS**.
- Ping to a server works, but you must test whether a particular **port** is open → **telnet** (or Test-NetConnection).
- You need to capture and analyse live network traffic → **Wireshark**.
- You know the IP, you need the MAC → **ARP**.

**Useful commands in one line each:**
- `ping`: is the host reachable? (uses ICMP echo)
- `tracert` / `traceroute`: which routers does the path go through, and where does it stop?
- `ipconfig /all` (Windows) or `ip a` (Linux): my IP, mask, gateway, DNS, MAC.
- `nslookup` / `dig`: what IP does this name resolve to?
- `netstat -an` / `ss`: which ports are open or connected on this machine?

### Key points

- Always start at layer 1 and move up.
- LED → physical; gateway → network; port → transport; name → DNS.

**Exam line:** "Troubleshooting follows the OSI model bottom-up: confirm physical connectivity, then local link, then IP and gateway with ping and tracert, then the port with telnet, and finally name resolution with nslookup."

---

## Quick revision

| Question | Answer |
|---|---|
| OSI layers, 7 → 1 | Application, Presentation, Session, Transport, Network, Data link, Physical |
| TCP/IP layers | Application, Transport, Internet, Network access |
| PDUs | Data → segment → packet → frame → bits |
| Flow control layers | Data link and transport |
| Encryption layer (OSI answer) | Presentation; TLS practically between transport and application |
| Port numbers live in | Transport layer (TCP/UDP header) |
| Switch vs router | Switch: MAC, layer 2; router: IP, layer 3 |
| Hub | Layer 1, one collision domain |
| Routers separate | Broadcast domains |
| LED not blinking | Physical layer |
| Opens by IP, not name | DNS |
| Test a port | telnet / Test-NetConnection |
| Capture traffic | Wireshark |
| IP → MAC | ARP |
