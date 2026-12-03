# Computer Networks — Notes

## What recent exams ask

- **Models:** which OSI layer does routing / port (process) addressing / session management / encryption / flow & error control; PDU names; OSI ↔ TCP/IP layer mapping.
- **TCP vs UDP:** header sizes (20 vs 8 bytes), connection-oriented vs connectionless, which application uses which, 3-way handshake, SYN (half-open) scan results.
- **Port numbers:** straight recall (22, 23, 25/587, 53, 67/68, 80, 110, 143, 161, 443, 3389 …) and "which port must the firewall open" scenarios.
- **Application protocols:** DHCP DORA, DNS record types and the "can ping 8.8.8.8 but can't browse" scenario, SMTP vs POP3 vs IMAP, SNMP traps/MIB, HTTP methods and status codes, WebSocket, ICMP types/codes, ARP/RARP.
- **Addressing:** classes, default masks, private ranges, APIPA, loopback, binary/hex ↔ dotted decimal, public vs private, IPv6 size and address types (::1, FE80::/10, FC00::/7).
- **Subnetting (very frequent):** usable hosts per prefix, network/broadcast of a given IP, "need ≥ N hosts → which prefix", subnets when splitting a /24 or /16, total addresses in a /20, CIDR, summarisation, VLSM.
- **Infrastructure:** NAT/PAT, VLANs and trunking, STP, RIP vs OSPF vs BGP, reading a routing table, reading a Cisco extended ACL, QoS (LLQ for VoIP jitter).
- **Devices and LAN:** hub/repeater/switch/bridge/router/gateway/AP/PoE switch, counting collision and broadcast domains, CSMA/CD vs CSMA/CA, why twisted pair, Cat6/1000BASE-T 100 m, topologies and mesh link count.
- **Calculations:** transmission, propagation and queuing delay (Nth packet), throughput vs bandwidth.
- **Tools:** ping, tracert/traceroute, ipconfig/ifconfig/ip, nslookup/dig, netstat, nbtstat, arp, reading tcpdump filters and output, Wireshark filters, /etc/hosts.
- **Misc:** socket programming basics (client needs server IP + port), packet vs circuit switching.

---

## 1. OSI and TCP/IP models

| # | OSI layer | Job (exam keywords) | PDU | Devices | Protocols / examples |
|---|---|---|---|---|---|
| 7 | Application | network services to user apps | Data | Gateway, L7 firewall, proxy | HTTP, FTP, SMTP, DNS, DHCP, SNMP, SSH, Telnet |
| 6 | Presentation | **encryption, compression, translation** (syntax, ASCII/EBCDIC) | Data | — | TLS/SSL (often placed here), JPEG, MPEG, MIME |
| 5 | Session | **dialog control, session setup/teardown, synchronisation checkpoints** | Data | — | NetBIOS, RPC, PPTP, SQL sessions |
| 4 | Transport | **process-to-process delivery, port numbers**, segmentation, **flow + error control**, reliability | Segment (TCP) / Datagram (UDP) | L4 firewall, load balancer | TCP, UDP, SCTP |
| 3 | Network | **logical (IP) addressing, routing / path determination**, fragmentation | Packet | Router, L3 switch | IP, ICMP, IGMP, OSPF, RIP, IPsec |
| 2 | Data Link | **framing, MAC addressing, error detection (CRC), flow control**, media access | Frame | Switch, bridge, NIC, AP | Ethernet, PPP, HDLC, 802.11 MAC, ARP (L2/L3 boundary) |
| 1 | Physical | bits → signals, connectors, voltages, bit rate | Bit | Hub, repeater, modem, cable | RJ45, 10BASE-T, DSL, fibre |

- Mnemonic (7 → 1): **All People Seem To Need Data Processing**.
- Data Link sublayers: **LLC** (802.2, upper) and **MAC** (lower).
- **Flow control + error control → Data Link AND Transport** (hop-to-hop vs end-to-end). Classic two-layer question.
- Network layer = host-to-host. Transport layer = process-to-process. Data Link = node-to-node (hop).
- **Encapsulation going down:** Data → Segment → Packet → Frame → Bits. Decapsulation going up is the reverse.

| OSI | TCP/IP (4-layer, DoD) | TCP/IP (5-layer, Forouzan/Kurose) |
|---|---|---|
| Application + Presentation + Session | Application | Application |
| Transport | Transport (Host-to-Host) | Transport |
| Network | **Internet** | Network |
| Data Link + Physical | Network Access (Link / Host-to-Network) | Data Link + Physical |

---

## 2. TCP vs UDP

| Feature | TCP | UDP |
|---|---|---|
| Header | **20 bytes min, 60 max** | **8 bytes fixed** |
| Connection | Connection-oriented (3-way handshake) | Connectionless |
| Reliability | ACKs, retransmission, sequence numbers (per byte) | None — best effort |
| Ordering | In order | No ordering |
| Flow control | Yes — sliding window (receiver's advertised window) | No |
| Congestion control | Yes — cwnd, slow start | No |
| Unit | Byte stream / segment | Message / datagram |
| Speed / overhead | Slower, heavier | Faster, lighter |
| Broadcast / multicast | No | Yes |
| Typical apps | HTTP/HTTPS, FTP, SMTP, POP3, IMAP, SSH, Telnet, RDP, BGP | DNS queries, DHCP, SNMP, TFTP, NTP, RIP, VoIP/RTP, video streaming, online games, QUIC (HTTP/3) |

- IP protocol numbers: **ICMP 1 · TCP 6 · UDP 17 · GRE 47 · ESP 50 · AH 51 · OSPF 89**.
- UDP header fields: source port, destination port, length, checksum (4 × 2 bytes).
- TCP flags: **SYN** (open), **ACK**, **FIN** (graceful close), **RST** (abort), **PSH** (push now), **URG** (urgent pointer), plus ECE/CWR.
- **3-way handshake:** SYN → SYN-ACK → ACK. **Close:** FIN → ACK → FIN → ACK (4-way).
- Sequence numbers count **bytes**, not segments. ACK number = next byte expected.
- **Flow control** protects the receiver (rwnd). **Congestion control** protects the network (cwnd).

### Port scan results (nmap)

| Scan | Reply | Meaning |
|---|---|---|
| SYN (half-open, `-sS`) | SYN-ACK | **Open** → scanner sends **RST** (never completes handshake, so less logging) |
| SYN | RST / RST-ACK | **Closed** |
| SYN | No reply / ICMP unreachable (type 3, code 13) | **Filtered** (firewall) |
| Connect (`-sT`) | full handshake | open; noisier, logged by the app |
| UDP (`-sU`) | ICMP type 3 **code 3** | **Closed** (port unreachable) |

---

## 3. Port numbers

| Port | Protocol | Transport | Port | Protocol | Transport |
|---|---|---|---|---|---|
| 20 / 21 | FTP data / control | TCP | 143 | IMAP | TCP |
| 22 | SSH, SFTP, SCP | TCP | 161 / 162 | SNMP agent / **trap** | UDP |
| 23 | Telnet (plaintext) | TCP | 179 | BGP | TCP |
| 25 | SMTP (server-to-server relay) | TCP | 389 / 636 | LDAP / LDAPS | TCP |
| 53 | DNS | **UDP** (TCP for zone transfer, big replies) | 443 | HTTPS (also QUIC/HTTP3 on UDP 443) | TCP |
| 67 / 68 | DHCP server / client | UDP | 445 | SMB (file sharing) | TCP |
| 69 | TFTP | UDP | 465 | SMTPS (implicit TLS) | TCP |
| 80 | HTTP | TCP | **587** | **SMTP submission** (client → server, STARTTLS) | TCP |
| 88 | Kerberos | TCP/UDP | 514 | Syslog | UDP |
| 110 | POP3 | TCP | 520 | RIP | UDP |
| 123 | NTP | UDP | 993 / 995 | IMAPS / POP3S | TCP |
| 137–139 | NetBIOS name / datagram / session | UDP/UDP/TCP | 1433 | MS SQL Server | TCP |
| 3306 | MySQL | TCP | **3389** | **RDP** | TCP |
| 5432 | PostgreSQL | TCP | 5900 | VNC | TCP |
| 8080 | HTTP alternate / proxy | TCP | 853 | DNS over TLS | TCP |

- Port ranges: **well-known 0–1023** · registered 1024–49151 · dynamic/ephemeral/private 49152–65535. Clients use an ephemeral source port.
- Port field is 16 bits → 65,536 ports (0–65535).
- Email: **send = SMTP** (25 relay, 587 submission) · **receive = POP3 (110)** or **IMAP (143)**.
- Remember: **DNS, DHCP, SNMP, TFTP, NTP → UDP**. FTP, SSH, Telnet, SMTP, HTTP, RDP → TCP.

---

## 4. Application and support protocols

### DHCP (UDP 67 server / 68 client)

| Step | Message | From → To | Sent as |
|---|---|---|---|
| D | **Discover** | client (0.0.0.0) → 255.255.255.255 | Broadcast |
| O | **Offer** | server → client | Broadcast or unicast |
| R | **Request** | client → all servers (says which offer it accepts) | Broadcast |
| A | **Acknowledge** | server → client | Broadcast or unicast |

- Gives: IP, subnet mask, default gateway, DNS servers, lease time.
- Lease renewal at **T1 = 50%** (unicast to server), rebind at **T2 = 87.5%**. DHCPNAK = refused; DHCPRELEASE = give back; DHCPDECLINE = address already in use.
- Server in another subnet → router needs a **DHCP relay agent** (Cisco `ip helper-address`), because broadcasts don't cross routers.
- No DHCP reply → Windows self-assigns **APIPA 169.254.x.x/16**.
- Ancestors: RARP → BOOTP → DHCP.

### DNS (UDP 53; TCP 53 for zone transfers / large responses)

| Record | Maps | Record | Maps |
|---|---|---|---|
| **A** | name → IPv4 | **NS** | authoritative name server of zone |
| **AAAA** | name → IPv6 | **SOA** | start of authority (zone admin info, serial) |
| **CNAME** | alias → canonical name | **PTR** | IP → name (**reverse lookup**, in-addr.arpa) |
| **MX** | domain → mail server (with priority, lower = preferred) | **TXT** | text: SPF, DKIM, DMARC, verification |
| SRV | service → host:port | CAA | which CAs may issue certs |

- Hierarchy: root (.) → TLD (.com, .bd) → second-level (example.com) → host. 13 named root server identities (A–M).
- **Recursive** query: resolver does all the work for the client. **Iterative**: server returns a referral, asker follows it.
- Resolution order on a host: local cache → **hosts file** (`/etc/hosts`, `C:\Windows\System32\drivers\etc\hosts`) → configured DNS server (`/etc/resolv.conf` on Linux).
- Zone transfer = AXFR (full) / IXFR (incremental) — TCP.
- Secure variants: DNSSEC (signs records, integrity) · DoT port 853 · DoH port 443.
- **Scenario:** "can ping 8.8.8.8 but can't open any website by name" → **DNS problem** (wrong/unreachable DNS server). "Can't ping 8.8.8.8 either, but LAN works" → **default gateway / routing**.

### Email

| Protocol | Port | Direction | Key point |
|---|---|---|---|
| SMTP | 25 / 587 / 465 | **push** (client → server, server → server) | only sends |
| POP3 | 110 / 995 | pull | downloads, usually **deletes from server**; single device |
| IMAP | 143 / 993 | pull | mail **stays on server**, folders/read flags **synced across devices** |
| MIME | — | format | attachments, non-ASCII content in email |

### SNMP (UDP 161 queries, UDP 162 traps)

- **Manager** (NMS) polls **agents** on devices. Data is in the **MIB**, each object named by an **OID**.
- Operations: Get, GetNext, GetBulk (v2c), Set, **Trap** (unsolicited agent → manager alert, no ACK), Inform (acknowledged trap, v2c+).
- v1 / v2c: plaintext **community strings** ("public" = read, "private" = read-write). **v3**: authentication + encryption (USM).

### HTTP

| Method | Purpose | Safe | Idempotent |
|---|---|---|---|
| GET | read resource | Yes | Yes |
| HEAD | like GET, **headers only** | Yes | Yes |
| POST | create / submit (server picks URI) | No | **No** |
| PUT | **replace whole resource** at known URI | No | Yes |
| PATCH | partial update | No | Not guaranteed |
| DELETE | remove | No | Yes |
| OPTIONS | which methods allowed (CORS preflight) | Yes | Yes |
| CONNECT | tunnel through proxy (HTTPS via proxy) | No | No |
| TRACE | loop-back test | Yes | Yes |

- HTTP is **stateless** → state kept with **cookies**, session IDs, tokens (JWT).
- Versions: 1.0 (new TCP per request) · **1.1 persistent connections**, Host header · **2 binary, multiplexed streams, header compression** · **3 over QUIC (UDP)**.

| Code | Meaning | Code | Meaning |
|---|---|---|---|
| 100 | Continue | 400 | Bad Request |
| **101** | **Switching Protocols** (WebSocket upgrade) | **401** | **Unauthorized** = not authenticated / bad credentials |
| 200 | OK | **403** | **Forbidden** = authenticated but not allowed |
| 201 | Created | 404 | Not Found |
| 204 | No Content | 405 | Method Not Allowed |
| 301 | Moved Permanently | 408 | Request Timeout |
| 302 | Found (temporary redirect) | 429 | Too Many Requests |
| 304 | Not Modified (use cache) | **500** | **Internal Server Error** |
| 307 / 308 | Temporary / Permanent redirect, keep method | **502** | **Bad Gateway** — proxy got an invalid reply from upstream |
| | | 503 | Service Unavailable (overloaded / maintenance) |
| | | 504 | Gateway Timeout — upstream didn't answer in time |

Classes: 1xx info · 2xx success · 3xx redirect · 4xx client error · 5xx server error.

### WebSocket

- **Full-duplex, persistent** connection over **one TCP connection**; server can push at any time. Used for chat, live prices, dashboards, games.
- Starts as HTTP request with `Upgrade: websocket` → server answers **101 Switching Protocols**.
- `ws://` (port 80) and `wss://` (TLS, port 443). Alternatives: polling, long-polling, Server-Sent Events (one-way server → client).

### ICMP (IP protocol 1, Network layer)

| Type | Meaning | Notes |
|---|---|---|
| **0** | Echo Reply | ping answer |
| **3** | Destination Unreachable | codes: **0 network**, **1 host**, 2 protocol, **3 port**, 4 fragmentation needed but DF set, 13 administratively prohibited |
| 5 | Redirect | better gateway exists |
| **8** | Echo Request | ping sends this |
| **11** | Time Exceeded | TTL reached 0 (code 0) → **traceroute** depends on it |
| 12 | Parameter Problem | bad header |

- **ping:** Echo Request (8) → Echo Reply (0). "Request timed out" often = firewall dropping ICMP, not necessarily host down.
- **traceroute:** sends probes with TTL = 1, 2, 3 …; each router that drops one returns **Time Exceeded (11)**. Windows `tracert` probes with ICMP echo; Linux `traceroute` uses UDP by default (destination answers with type 3 code 3).
- ICMPv6 also carries NDP (types 133–137).

### ARP family

| Protocol | Resolves | Notes |
|---|---|---|
| **ARP** | IP → MAC | request **broadcast** (FF:FF:FF:FF:FF:FF), reply **unicast**; cached (`arp -a`) |
| **RARP** | MAC → IP | legacy, for diskless workstations; replaced by BOOTP/DHCP |
| Gratuitous ARP | announces own IP–MAC | detects duplicate IPs, updates neighbours' caches (failover) |
| Proxy ARP | router answers ARP for hosts on another network | |
| InARP | DLCI → IP | Frame Relay |

- ARP spoofing/poisoning → man-in-the-middle. Defence: Dynamic ARP Inspection, static entries.
- IPv6 has no ARP → **NDP** (Neighbor Solicitation / Advertisement over ICMPv6).

---

## 5. IPv4 addressing

- **32 bits**, 4 octets, dotted decimal. Total = 2^32 ≈ 4.29 billion. **MAC = 48 bits** (first 24 bits = OUI/vendor). IPv6 = 128 bits.
- Octet bit values: **128 64 32 16 8 4 2 1**.
- Mask octet values: 128 · 192 · 224 · 240 · 248 · 252 · 254 · 255 (= 1 to 8 ones from the left).

| Decimal | Binary | Decimal | Binary |
|---|---|---|---|
| 10 | 00001010 | 172 | 10101100 |
| 16 | 00010000 | 192 | 11000000 |
| 127 | 01111111 | 168 | 10101000 |
| 128 | 10000000 | 224 | 11100000 |
| 169 | 10101001 | 254 | 11111110 |

- Hex: each octet = 2 hex digits. C0 = 192, A8 = 168, AC = 172, 0A = 10, FF = 255.

### Classes (classful addressing)

| Class | Leading bits | First octet | Default mask | Networks | Usable hosts / network | Use |
|---|---|---|---|---|---|---|
| A | 0 | **1–126** (0 and 127 reserved) | /8 255.0.0.0 | 126 | **16,777,214** | large orgs |
| B | 10 | **128–191** | /16 255.255.0.0 | 16,384 | **65,534** | medium |
| C | 110 | **192–223** | /24 255.255.255.0 | 2,097,152 | **254** | small |
| D | 1110 | **224–239** | — | — | — | **multicast** |
| E | 1111 | **240–255** | — | — | — | experimental / reserved |

### Special and private addresses

| Range | Purpose |
|---|---|
| **10.0.0.0/8** | Private (RFC 1918) — class A |
| **172.16.0.0/12** = 172.16.0.0 – **172.31**.255.255 | Private — trap: 172.15 and 172.32 are **public** |
| **192.168.0.0/16** | Private — class C block |
| **127.0.0.0/8** (127.0.0.1) | Loopback — tests own TCP/IP stack |
| **169.254.0.0/16** | **APIPA** / link-local — DHCP failed; not routable; not RFC 1918 |
| 0.0.0.0 | "this host" / unspecified; **0.0.0.0/0 = default route** |
| **255.255.255.255** | Limited broadcast (never forwarded by routers) |
| Host bits all 1s (e.g. 192.168.1.255/24) | Directed broadcast of that subnet |
| 100.64.0.0/10 | Carrier-grade NAT shared space |
| 224.0.0.0/4 | Multicast (224.0.0.5/6 OSPF, 224.0.0.9 RIPv2) |
| 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 | Documentation examples |

- **Public** = globally routable, assigned by RIR/ISP (Asia-Pacific RIR is APNIC). **Private** = reused inside organisations, reaches the internet through **NAT**.
- Hosts on different IP networks need a **router (default gateway)** to talk, even on the same switch.

---

## 6. IPv6

- **128 bits** = 8 groups × 16 bits, written in hex: `2001:0db8:0000:0000:0000:ff00:0042:8329`.
- Compression: drop leading zeros in a group (`0db8 → db8`, `0042 → 42`); replace **one** run of all-zero groups with `::` → `2001:db8::ff00:42:8329`. **`::` may appear only once** (`2001:db8::1::5` is invalid).
- Total addresses 2^128. Standard LAN subnet is **/64** (64-bit prefix + 64-bit interface ID).

| Prefix | Type | IPv4 analogue |
|---|---|---|
| **::1/128** | Loopback | 127.0.0.1 |
| ::/128 | Unspecified | 0.0.0.0 |
| **FE80::/10** | **Link-local** — auto on every interface, never routed | 169.254.0.0/16 |
| **FC00::/7** (FD00::/8 in practice) | **Unique local** — private, routable inside org only | RFC 1918 |
| **2000::/3** | **Global unicast** (public) — starts with 2 or 3 | public |
| **FF00::/8** | Multicast (FF02::1 all nodes, FF02::2 all routers) | 224.0.0.0/4 |
| 2001:DB8::/32 | Documentation | 192.0.2.0/24 |
| ::FFFF:0:0/96 | IPv4-mapped | — |

- Address types: **unicast, multicast, anycast**. **No broadcast** in IPv6.
- Header: **fixed 40 bytes**, no header checksum, Hop Limit replaces TTL, Flow Label for QoS, extension headers via Next Header. Routers don't fragment (source does, using Path MTU discovery).
- **NDP** (ICMPv6 133 RS, 134 RA, 135 NS, 136 NA, 137 Redirect) replaces ARP and ICMP router discovery.
- **SLAAC**: host builds its own address from the router's advertised prefix + interface ID (EUI-64: MAC split, FFFE inserted, 7th bit flipped; or random). DHCPv6 is optional.
- IPsec support is mandatory to implement (optional to use).
- Transition: **dual stack** (both), **tunnelling** (6to4, Teredo, ISATAP), **translation** (NAT64/DNS64).

---

## 7. Subnetting and CIDR

### Formulas

| What | Formula |
|---|---|
| Host bits h | 32 − prefix |
| Total addresses in block | 2^h |
| **Usable hosts** | **2^h − 2** (minus network + broadcast) |
| Subnets created by borrowing s bits | 2^s |
| Block size (magic number) | 256 − mask value in the interesting octet |
| Network address | IP rounded **down** to a multiple of the block in the interesting octet; later octets → 0 |
| Broadcast | next network − 1 (interesting octet = network + block − 1; later octets → 255) |
| Usable range | network + 1 → broadcast − 1 |
| Wildcard mask | 255.255.255.255 − subnet mask |

### Prefix table

| Prefix | Mask | Wildcard | Addresses | Usable hosts |
|---|---|---|---|---|
| /8 | 255.0.0.0 | 0.255.255.255 | 16,777,216 | 16,777,214 |
| /16 | 255.255.0.0 | 0.0.255.255 | 65,536 | 65,534 |
| /17 | 255.255.128.0 | 0.0.127.255 | 32,768 | 32,766 |
| /18 | 255.255.192.0 | 0.0.63.255 | 16,384 | 16,382 |
| /19 | 255.255.224.0 | 0.0.31.255 | 8,192 | 8,190 |
| /20 | 255.255.240.0 | 0.0.15.255 | **4,096** | **4,094** |
| /21 | 255.255.248.0 | 0.0.7.255 | 2,048 | 2,046 |
| /22 | 255.255.252.0 | 0.0.3.255 | 1,024 | 1,022 |
| /23 | 255.255.254.0 | 0.0.1.255 | 512 | 510 |
| /24 | 255.255.255.0 | 0.0.0.255 | 256 | 254 |
| /25 | 255.255.255.128 | 0.0.0.127 | 128 | 126 |
| /26 | 255.255.255.192 | 0.0.0.63 | 64 | 62 |
| /27 | 255.255.255.224 | 0.0.0.31 | 32 | 30 |
| /28 | 255.255.255.240 | 0.0.0.15 | 16 | 14 |
| /29 | 255.255.255.248 | 0.0.0.7 | 8 | 6 |
| /30 | 255.255.255.252 | 0.0.0.3 | 4 | **2** (classic point-to-point link) |
| /31 | 255.255.255.254 | 0.0.0.1 | 2 | 2 (point-to-point only, RFC 3021) |
| /32 | 255.255.255.255 | 0.0.0.0 | 1 | 1 (host route) |

### "Need ≥ N hosts" → smallest prefix

| Hosts needed | Prefix | Hosts needed | Prefix |
|---|---|---|---|
| 2 | /30 | 127–254 | /24 |
| 3–6 | /29 | 255–510 | /23 |
| 7–14 | /28 | 511–1,022 | /22 |
| 15–30 | /27 | 1,023–2,046 | /21 |
| 31–62 | /26 | 2,047–4,094 | /20 |
| 63–126 | /25 | 4,095–8,190 | /19 |

### Splitting a block

| Start | New prefix | Subnets | Usable hosts each |
|---|---|---|---|
| /24 | /25 | 2 | 126 |
| /24 | /26 | 4 | 62 |
| /24 | /27 | 8 | 30 |
| /24 | /28 | 16 | 14 |
| /24 | /29 | 32 | 6 |
| /24 | /30 | 64 | 2 |
| /16 | /24 | 256 | 254 |
| /16 | /20 | 16 | 4,094 |

- Subnets = 2^(new prefix − old prefix). "Need at least N equal subnets" → borrow the smallest s with 2^s ≥ N (6 subnets → s = 3).

### Worked examples

- 192.168.16.10/24 → network 192.168.16.0, broadcast 192.168.16.255.
- 192.168.16.70/26 → block 64 → network **192.168.16.64**, broadcast **192.168.16.127**, hosts .65–.126.
- 10.50.130.7/21 → mask 255.255.248.0 → block **8 in 3rd octet** → 130 rounds down to 128 → network **10.50.128.0**, broadcast **10.50.135.255**, hosts 10.50.128.1 – 10.50.135.254.
- In a block bigger than /24, an address ending in .0 or .255 can be a **valid host** (e.g. 10.50.130.0 and 10.50.130.255 are hosts in 10.50.128.0/21).
- Same subnet? Compute both network addresses with the mask; equal → same subnet.

### Summarisation (supernetting) and VLSM

- **CIDR** (classless) removes class boundaries: any prefix length, route aggregation, less address waste.
- Summarise: write the networks in binary, keep the common leading bits. 172.16.8.0/24 … 172.16.15.0/24 (8 networks, starts on a multiple of 8) → **172.16.8.0/21**. Four consecutive /24s starting on a multiple of 4 → one /22.
- **VLSM:** different prefix lengths inside one block. Sort requirements **largest first**, allocate from the lowest free address, each block on its own boundary.
  - Example 10.0.0.0/24, needs 60, 28, 12, 2 hosts → 10.0.0.0/26 (0–63) · 10.0.0.64/27 (64–95) · 10.0.0.96/28 (96–111) · 10.0.0.112/30 (112–115).

---

## 8. NAT, VLANs, STP

### NAT

| Type | Mapping | Use |
|---|---|---|
| Static NAT | 1 private ↔ 1 public, permanent | publish an inside server |
| Dynamic NAT | private → one from a pool of public | |
| **PAT / NAT overload / NAPT** | **many private → 1 public, sessions told apart by port numbers** | home/office internet access |
| Port forwarding | public IP:port → inside host:port (static PAT) | expose one service |

- Purpose: conserve IPv4, hide inside addressing. Breaks true end-to-end connectivity.
- Cisco terms: **inside local** (host's private IP) · **inside global** (public IP representing it) · outside global (real remote IP) · outside local.

### VLAN

- A VLAN = a separate **broadcast domain** on the same physical switch (logical segmentation: security, less broadcast).
- **Access port** = one VLAN, untagged (to PCs). **Trunk port** = many VLANs, tagged (switch-to-switch, switch-to-router).
- **IEEE 802.1Q** inserts a **4-byte tag**, **12-bit VLAN ID** → 4096 IDs, 1–4094 usable. Native VLAN travels untagged. Default VLAN = 1. ISL = old Cisco-only.
- Different VLANs need **inter-VLAN routing**: router-on-a-stick (sub-interfaces on one trunk) or a **Layer-3 switch** (SVIs).
- VTP (Cisco) propagates VLAN definitions.

### STP

- **IEEE 802.1D Spanning Tree Protocol** — blocks redundant Layer-2 paths to prevent **loops, broadcast storms, MAC table thrashing**.
- **Root bridge = lowest Bridge ID** (priority, default 32768, then lowest MAC). Each non-root switch picks one **root port** (lowest cost to root); each segment one **designated port**; the rest **block**.
- Port states: Blocking → Listening → Learning → Forwarding (+ Disabled). Classic convergence 30–50 s.
- **RSTP 802.1w** (fast, seconds), **MSTP 802.1s** (instance per VLAN group). PortFast for edge ports. BPDUs carry STP info.

---

## 9. Routing

| Protocol | Type | Algorithm | Metric | AD | Notes |
|---|---|---|---|---|---|
| Static | manual | — | — | **1** | connected = 0 |
| **RIP v1/v2** | IGP, **distance vector** | **Bellman-Ford** | **hop count, max 15 (16 = unreachable)** | **120** | full table every 30 s, UDP 520; v2 classless, multicast 224.0.0.9 |
| **OSPF** | IGP, **link state** | **Dijkstra SPF** | **cost** (reference bandwidth ÷ interface bandwidth) | **110** | areas, **area 0 = backbone**, IP protocol 89, open standard |
| EIGRP | IGP, advanced DV / "hybrid" | **DUAL** | bandwidth + delay | **90** | Cisco origin |
| IS-IS | IGP, link state | Dijkstra | cost | 115 | ISP cores |
| **BGP** | **EGP, path vector** | best-path attributes (AS-path …) | policy | **eBGP 20 / iBGP 200** | **between autonomous systems, the internet's routing protocol, TCP 179** |

- **Distance vector:** routes by rumour — sends whole table to neighbours periodically; slow convergence; **count-to-infinity**, fixed by split horizon, route poisoning, poison reverse, hold-down timers, triggered updates.
- **Link state:** each router floods LSAs, builds the full topology map, runs SPF itself; fast convergence, more CPU/RAM.
- **IGP** inside one AS (RIP, OSPF, EIGRP, IS-IS). **EGP** between ASes (BGP).
- **Route selection order:** 1) **longest prefix match** → 2) lowest **administrative distance** (trust in the source) → 3) lowest metric.
- **Default route 0.0.0.0/0** = gateway of last resort (`S*` in Cisco table). Codes: C connected, L local, S static, R RIP, O OSPF, D EIGRP, B BGP.
- Host side: a PC's **default gateway** is its route to everything outside its subnet. Missing gateway → LAN works, internet doesn't.

---

## 10. ACLs (Cisco IOS)

| Type | Numbers | Matches on | Place it |
|---|---|---|---|
| **Standard** | 1–99, 1300–1999 | **source IP only** | **close to destination** |
| **Extended** | 100–199, 2000–2699 | source + destination IP, protocol, ports | **close to source** |
| Named | name | either | |

```
access-list 101 deny   tcp 192.168.1.0 0.0.0.255 host 10.0.0.10 eq 23
access-list 101 permit tcp any any eq 443
access-list 101 permit ip  any any
interface g0/0
 ip access-group 101 in
```

- Read as: action · protocol · **source + wildcard** · **destination + wildcard** · operator/port.
- `host 10.0.0.10` = `10.0.0.10 0.0.0.0`. `any` = `0.0.0.0 255.255.255.255`.
- Wildcard: 0 bit = must match, 1 bit = ignore. `192.168.1.0 0.0.0.255` = 192.168.1.0 – 192.168.1.255.
- Processed **top-down, first match wins**, then stops. **Implicit `deny any` at the end** → an ACL with only permits blocks everything else.
- One ACL per interface, per direction (in/out), per protocol. `eq` equal, `gt`, `lt`, `neq`, `range`.

---

## 11. QoS

- Problems: **latency** (delay), **jitter** (variation in delay), **packet loss**, low bandwidth. Voice targets: one-way delay ≤ 150 ms, jitter ≤ 30 ms, loss ≤ 1%.
- Steps: **classify → mark → queue/schedule → police/shape → drop (congestion avoidance)**.
- Marking: L2 **CoS** (802.1p, 3 bits in 802.1Q tag) · L3 **DSCP** (6 bits) — **EF (46) = voice**, AF classes = assured data, CS = class selector, 0 = best effort.

| Tool | What it does |
|---|---|
| FIFO | one queue, no priority |
| PQ (priority queuing) | strict priority, low queues can **starve** |
| WFQ | flow-based fair sharing |
| CBWFQ | guaranteed bandwidth per class, no strict priority |
| **LLQ** | **CBWFQ + a strict-priority queue** → **best for VoIP/video (cuts delay and jitter)** |
| WRED | drops early, randomly, before queue fills (avoids TCP global sync) |
| **Policing** | drops/re-marks excess, no buffering (sawtooth) |
| **Shaping** | buffers and delays excess to smooth rate |

---

## 12. Devices and domains

| Device | Layer | Forwards using | Collision domains | Broadcast domains |
|---|---|---|---|---|
| Repeater | 1 | regenerates signal (extends distance) | one shared | one |
| Hub (multiport repeater) | 1 | sends bits out all ports | **one shared** | one |
| Modem | 1 | modulates/demodulates digital ↔ analog | — | — |
| Bridge | 2 | MAC, filters between 2 segments | one per port | one |
| **Switch** (multiport bridge) | 2 | **MAC address (CAM) table** | **one per port** | **one** (per VLAN) |
| Access point | 2 | bridges Wi-Fi clients to wired LAN | — | same as wired LAN |
| **Router** | 3 | **IP + routing table** | one per port | **one per port** |
| L3 switch | 2 + 3 | switching + routing (inter-VLAN) | per port | per VLAN |
| **Gateway** | up to 7 | **translates between different protocols/architectures** | | |
| Firewall | 3–7 | rules/state | | |
| Brouter | 2 + 3 | bridges some, routes others | | |

- **Collision domain**: devices whose frames can collide. Every switch/bridge/router port starts a new one. A hub and everything on it = 1.
- **Broadcast domain**: devices that receive each other's broadcasts. Only **routers (and VLANs)** split it.
- Example: one switch, 3 hubs attached, 4 PCs per hub → **3 collision domains, 1 broadcast domain**.
- Switch learns source MAC → port; unknown destination or broadcast → **floods** all ports except the incoming one.
- Switching methods: store-and-forward (checks FCS), cut-through (reads dest MAC only, fastest), fragment-free (first 64 bytes).
- **PoE switch** powers APs, IP phones, IP cameras over Ethernet: 802.3af ≈ 15.4 W · 802.3at (PoE+) ≈ 30 W · 802.3bt ≈ 60–90 W.
- NIC: has the 48-bit MAC burned in.

---

## 13. Ethernet, cabling, topologies

| Standard | IEEE | Standard | IEEE |
|---|---|---|---|
| Ethernet (wired LAN) | **802.3** | Wi-Fi (WLAN) | **802.11** |
| LLC | 802.2 | Bluetooth (PAN) | 802.15.1 |
| VLAN tagging | **802.1Q** | Zigbee | 802.15.4 |
| STP | **802.1D** | WiMAX | 802.16 |
| Port-based auth (NAC) | **802.1X** | Token Ring | 802.5 |

- **CSMA/CD** (wired Ethernet, half-duplex): listen, send, **detect** collision, jam, random **binary exponential backoff**. Full-duplex switched Ethernet has no collisions.
- **CSMA/CA** (Wi-Fi): **avoid** collisions — wait (DIFS + random backoff), optional **RTS/CTS**, ACK for every frame. Radio can't hear collisions while transmitting, and **hidden stations** exist.
- **Twisted pair:** twisting **cancels EMI and crosstalk**. UTP (unshielded, common), STP (shielded).

| Cable / standard | Speed | Max length |
|---|---|---|
| 10BASE5 / 10BASE2 (coax) | 10 Mbps | 500 m / 185 m |
| 10BASE-T (Cat3) | 10 Mbps | 100 m |
| 100BASE-TX (Cat5) | 100 Mbps | 100 m |
| **1000BASE-T (Cat5e / Cat6)** | **1 Gbps** | **100 m** |
| 10GBASE-T | 10 Gbps | Cat6a: 100 m · Cat6: ~55 m |
| Multimode fibre (1000BASE-SX) | 1 Gbps | hundreds of metres (LED/VCSEL, thicker core) |
| **Single-mode fibre** (1000BASE-LX/ZX) | 1–100 Gbps | **kilometres** (laser, thin core); immune to EMI |

- Straight-through: **unlike** devices (PC–switch, router–switch). **Crossover**: **like** devices (PC–PC, switch–switch, PC–router). Auto-MDIX makes either work. Rollover = console cable.
- Ethernet frame: preamble 7 + SFD 1 | **dest MAC 6 | src MAC 6 | type/length 2 | payload 46–1500 | FCS 4 (CRC-32)**. Frame 64–1518 bytes (1522 with 802.1Q tag). **MTU = 1500**. Jumbo frames ≈ 9000.
- Wi-Fi generations: 802.11n = Wi-Fi 4 · 802.11ac = Wi-Fi 5 (5 GHz) · 802.11ax = Wi-Fi 6/6E · 802.11be = Wi-Fi 7.

| Topology | Shape | Plus | Minus |
|---|---|---|---|
| Bus | one backbone cable, terminators | cheap | one break kills all; collisions |
| **Star** | all to central hub/switch | easy to add/troubleshoot; one cable fault = one node | **central device = single point of failure** |
| Ring | each node to two neighbours (token) | ordered access | one break can stop ring (dual ring/FDDI fixes) |
| **Mesh (full)** | every node to every other | **max redundancy** | **links = n(n−1)/2, ports per node = n−1**; costly |
| Tree | hierarchy of stars | scalable | root failure |
| Hybrid | mix | flexible | complex |

- Mesh: 6 nodes → 15 links; 10 nodes → 45 links, 9 ports each.
- Network sizes: PAN < LAN < CAN < MAN < WAN.

---

## 14. Delay and throughput

| Quantity | Formula | Note |
|---|---|---|
| **Transmission delay** | **L / R** (bits ÷ bps) | time to push the bits onto the link; **convert bytes → bits (× 8)** |
| **Propagation delay** | **d / s** (distance ÷ signal speed) | s ≈ 2 × 10^8 m/s in copper/fibre, 3 × 10^8 in free space |
| Processing delay | — | header check, lookup (µs) |
| **Queuing delay** | waiting behind packets ahead | N packets arrive together on an empty link → **k-th packet waits (k − 1)·L/R**; average = (N − 1)·L/(2R) |
| Nodal delay | d_proc + d_queue + d_trans + d_prop | per hop |
| Store-and-forward, 1 packet, N links | N · L/R (+ propagation) | each router receives the whole packet first |
| P packets over N links | (N + P − 1) · L/R | pipelining |
| RTT | 2 × one-way delay (approx.) | |
| Bandwidth-delay product | R × d_prop | bits "in flight" on the link |

- **Bandwidth** = maximum capacity of the link. **Throughput** = actual data rate achieved (≤ bandwidth; limited by the bottleneck link, congestion, overhead). **Latency** = delay. **Goodput** = useful application data rate.
- Units: networking uses decimal — 1 Mbps = 10^6 bps, 1 KB = 1000 bytes in these questions unless told otherwise. 1 byte = 8 bits.
- Example: 1000-byte packet on 1 Mbps → 8000 / 10^6 = **8 ms**. 2000 km at 2 × 10^8 m/s → **10 ms**.

### Switching techniques

| | Circuit switching | Packet switching (datagram) | Virtual circuit | Message switching |
|---|---|---|---|---|
| Path | **dedicated, set up before data** | each packet routed independently | fixed path set up first, packets share links | whole message stored and forwarded |
| Resources | reserved for the whole call (wasted when idle) | shared on demand (statistical multiplexing) | shared | shared |
| Order | in order | may arrive out of order | in order | in order |
| Delay | constant after setup | variable (queuing) | variable | high |
| Example | **traditional telephone (PSTN)** | **Internet / IP** | ATM, Frame Relay, MPLS | old telegraph |

---

## 15. Tools and commands

| Command | Does |
|---|---|
| `ping host` | ICMP echo test of reachability + RTT; `-t` (Windows) continuous; `-n`/`-c` count |
| `tracert` (Win) / `traceroute` (Linux) | list hops (TTL trick + ICMP Time Exceeded) |
| `pathping` (Win) / `mtr` (Linux) | ping + traceroute with per-hop loss stats |
| `ipconfig /all` | full IP config: MAC, DHCP server, DNS, lease |
| `ipconfig /release` · `/renew` | drop / request a new DHCP lease |
| `ipconfig /flushdns` · `/displaydns` | clear / show local DNS resolver cache |
| `ifconfig` (old) / **`ip addr`**, `ip link`, `ip route` (iproute2) | Linux interface and route info |
| `nslookup name` · `dig name MX` · `host name` | query DNS (dig = Linux, detailed) |
| `netstat -an` | all connections and **listening ports**, numeric; `-r` routing table; `-o` PID (Win); `-b` program (Win) |
| `ss -tulpn` | modern Linux replacement for netstat |
| **`nbtstat`** (Win) | **NetBIOS over TCP/IP** stats and name tables: `-a name`, `-A IP`, `-c` cache, `-n` local, `-R` purge/reload |
| `arp -a` | show ARP cache (IP ↔ MAC) |
| `route print` (Win) / `ip route` | routing table |
| `getmac`, `hostname`, `whoami` | Windows basics |
| `telnet host port` / `nc -zv host port` / `Test-NetConnection -Port` | test whether a TCP port is open |
| `nmap` | port scanning (`-sS` SYN, `-sU` UDP, `-sV` versions) |
| `tcpdump` | CLI packet capture (BPF filters) |
| Wireshark | GUI packet capture and protocol analysis |
| `curl -I url` | fetch HTTP headers |

### tcpdump

```
tcpdump -i eth0 -nn 'src host 10.0.0.5 and tcp dst port 443'
tcpdump -i any port 53 -w dns.pcap
tcpdump -r dns.pcap -c 20
tcpdump 'tcp[tcpflags] & tcp-syn != 0'
```

- `-i` interface · `-n` don't resolve hostnames · `-nn` also don't resolve port names · `-w` write pcap · `-r` read pcap · `-c N` stop after N packets · `-v` verbose · `-X` hex + ASCII.
- Filter primitives: `host`, `src`, `dst`, `net 192.168.1.0/24`, `port`, `portrange`, `tcp`, `udp`, `icmp`, joined with `and` / `or` / `not`.
- Output: `IP 10.0.0.5.51514 > 10.0.0.9.22: Flags [S]` = source IP.port > destination IP.port.
- Flags: **[S] SYN** · **[S.] SYN-ACK** · [.] ACK · [P.] PUSH-ACK · [F.] FIN-ACK · **[R] RST**.

### Wireshark

- **Capture filter** = BPF syntax, before capture: `host 10.0.0.5`, `port 53`.
- **Display filter** = Wireshark syntax, after capture: `ip.addr == 10.0.0.5`, `tcp.port == 443`, `udp.port == 53`, `dns`, `http`, `tcp.flags.syn == 1 && tcp.flags.ack == 0`, `!arp`.
- "Follow TCP Stream" rebuilds a conversation; plaintext protocols (HTTP, FTP, Telnet) expose passwords.

### Troubleshooting ladder

1. `ping 127.0.0.1` → TCP/IP stack OK.
2. `ping <own IP>` → NIC/config OK.
3. `ping <default gateway>` → LAN OK.
4. `ping 8.8.8.8` (a public IP) → routing/internet OK.
5. `ping www.example.com` → **DNS OK**.

| Symptom | Likely cause |
|---|---|
| IP is 169.254.x.x | DHCP unreachable → `ipconfig /release` + `/renew` after fixing |
| LAN OK, nothing outside, even by IP | missing/wrong **default gateway** |
| Pings public IP, can't browse by name | **DNS** |
| Site works but ping "Request timed out" | ICMP blocked by firewall |
| Still reaches an old IP after DNS change | stale cache → `ipconfig /flushdns` |
| "Duplicate IP" warning | static IP clash; gratuitous ARP detected it |

- Hosts file: `/etc/hosts` (Linux) or `C:\Windows\System32\drivers\etc\hosts` — static name → IP, checked before DNS by default. `/etc/resolv.conf` lists DNS servers; `/etc/hostname` is the machine's own name.

---

## 16. Socket programming basics

- **Socket = IP address + port** (endpoint). A connection is identified by the **5-tuple**: protocol, source IP, source port, destination IP, destination port.
- **A client must know the server's IP address (or name → DNS) and port number.** The client's own port is usually ephemeral, chosen by the OS.
- `SOCK_STREAM` = TCP · `SOCK_DGRAM` = UDP · `AF_INET` = IPv4 · `AF_INET6` = IPv6.

| Role | Call sequence |
|---|---|
| TCP server | `socket()` → `bind()` → `listen()` → `accept()` (returns a **new socket per client**) → `recv()/send()` → `close()` |
| TCP client | `socket()` → `connect()` → `send()/recv()` → `close()` |
| UDP server | `socket()` → `bind()` → `recvfrom()/sendto()` (no listen/accept) |
| UDP client | `socket()` → `sendto()/recvfrom()` |

- `connect()` on TCP triggers the 3-way handshake. `bind()` attaches the socket to a local IP:port ("port binding" — Transport layer).

---

## Common traps

- 172.**15**.x.x and 172.**32**.x.x are **public**; private 172 is only 16–31.
- 169.254.x.x is APIPA, **not** an RFC 1918 private range.
- Usable hosts = 2^h − **2**; total addresses = 2^h. A /20 has 4,096 addresses but 4,094 hosts.
- Transmission delay depends on **packet size and bandwidth**, not distance. Propagation depends on **distance**, not packet size.
- 401 = not authenticated; 403 = authenticated but forbidden. 502 = bad reply from upstream; 504 = no reply in time.
- Switch: 1 broadcast domain, many collision domains. Hub: 1 of each. Router: splits both.
- POP3 downloads and deletes; IMAP keeps mail on the server and syncs.
- SNMP queries go to UDP **161**; traps go to UDP **162**.
- DNS is UDP 53 for queries but **TCP 53 for zone transfers**.
- RIP = hops (max 15), OSPF = cost + Dijkstra, BGP = path vector between ASes.
- Lower administrative distance wins between protocols; longest prefix wins before that.
- An ACL with only `permit` lines still **denies everything else** (implicit deny).
- `::` only once in an IPv6 address. IPv6 has **no broadcast**.
- Flow/error control = **Data Link and Transport**. Routing = **Network**. Ports = **Transport**. Encryption/compression = **Presentation**. Dialog/session control = **Session**.
