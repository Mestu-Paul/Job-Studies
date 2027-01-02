# Computer Networks: reading guide

Networking feels hard because there are many names. It becomes easy once you see that every name answers one of four questions:
1. **Who** is the receiver? That is the **address** (MAC, IP, port).
2. **Which road** does the data take? That is **routing**.
3. **How do we make sure it arrives whole?** That is **TCP** (or we don't care: UDP).
4. **What is the conversation about?** That is the **application protocol** (DNS, HTTP, SMTP…).

Read the notes in order. Each one starts with a picture of a real bank situation before any terms appear.

## Priorities

They come from:
- the Bangladesh Bank past written papers (see the [written plan](../../Study-Plan/06-BB-Written-Plan.md), section 2a):
  - **AD 2025:** the email flow with SMTP over TCP; the **delay and RTT maths** between two cities; a bank network with a DMZ and firewalls;
  - **AP 2023:** which layer does end-to-end encryption;
  - **AP 2019:** which two layers do flow control; a firewall in a LAN diagram; SOAP;
- the prelim MCQs (`BB-AD-ICT-2026/98-Question-Bank/`): ARP (asked 3 times), link LED not blinking points to the physical layer, a site that opens by IP but not by name points to DNS, telnet to test a port, Wireshark, UTP, HTTP PUT and 429, WEP.

**The pattern: symptom → which layer or protocol → fix, plus one calculation.**

Marks: **★★★** very likely (learn to write it) · **★★** likely (know the table) · **★** only if time.

## Notes and reading order

| # | Note | Main ★★★ items | Time |
|---|---|---|---|
| 1 | [01-layers-and-devices.md](notes/01-layers-and-devices.md) | Encapsulation, OSI and TCP/IP, **"which layer does X"**, hub/switch/router, collision/broadcast domains, troubleshooting bottom-up | 60 min |
| 2 | [05-delay-and-performance-maths.md](notes/05-delay-and-performance-maths.md) | **Transmission vs propagation delay, multi-router RTT** (the AD 2025 question), throughput, bottleneck | 50 min |
| 3 | [04-application-protocols.md](notes/04-application-protocols.md) | DNS, DHCP, ARP, **the email flow model answer**, HTTP methods and status codes, the whole "open the bank website" sequence | 70 min |
| 4 | [03-transport-tcp-udp.md](notes/03-transport-tcp-udp.md) | TCP vs UDP, handshake, **flow vs congestion control**, port numbers | 45 min |
| 5 | [02-addressing-and-subnetting.md](notes/02-addressing-and-subnetting.md) | IPv4 classes and private ranges, **subnetting by block size**, VLSM, IPv6 basics | 60 min |
| 6 | [06-routing-switching-vlan.md](notes/06-routing-switching-vlan.md) | Distance vector vs link state, RIP/OSPF/BGP, **VLAN**, a bank branch network diagram | 45 min |
| 7 | [written-01.md](written-01.md) | Eight bank-style questions with model answers: do them after the notes | 45 min |

The delay maths comes second on purpose: it was asked word for word in AD 2025, and it is pure marks once the two formulas are clear.

**Short on time?** Read notes 1, 2 and 3 fully, then only the ★★★ sections of 4–6.

## The ten most likely networking questions

1. Delay maths: transmission, propagation, processing, queuing, then RTT, on a Bangladesh Bank link. → 05
2. Email from sender to receiver: protocols at each hop, application and transport layer, with a diagram. → 04
3. Which OSI layer does X (flow control, encryption, routing, error control), with the device and PDU. → 01
4. A troubleshooting scenario: no link light / APIPA address / opens by IP but not by name / port blocked. → 01, 04
5. Subnetting: network, broadcast and host range for an IP; divide a block for branches (VLSM). → 02
6. TCP vs UDP with examples; the three-way handshake. → 03
7. Design a bank or branch network: VLANs, router, firewall, DMZ, WAN link to head office and DR site. → 06 (and the [DMZ note](../10-Cyber-Security/notes/01-secure-network-dmz.md))
8. DNS resolution steps; DHCP DORA; ARP. → 04
9. Hub vs switch vs router; collision and broadcast domains. → 01
10. Distance vector vs link state; RIP vs OSPF vs BGP. → 06

## Related

- Firewall, IDS/IPS, TLS, segmentation: [network defence](../10-Cyber-Security/notes/06-network-defence.md).
- Older short notes, subnetting walkthrough and MCQs: `BB-AD-ICT-2026/01-Computer-Networks/`.
- Data communication formulas (Nyquist, Shannon, multiplexing) are Tier C: `BB-AD-ICT-2026/12-Data-Communication/`.
