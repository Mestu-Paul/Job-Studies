# 6. Routing, Switching and VLANs

This note follows one idea. **Switches** move data **inside** a building (one LAN). **Routers** move data **between** networks (branch to head office, bank to Internet). VLANs split one physical switch into several separate networks. The note ends with a full bank branch design, the kind of diagram exams ask you to draw.

Priority marks: **★★★** must do · **★★** likely · **★** only if time.

---

## 1. What a router does ★★★

### What happens

A teller PC in the **Chattogram branch** wants the core-banking server at **HQ in Dhaka**. The PC is not on the same network as the server, so it hands the packet to its **default gateway**, the branch router. The router must decide **where to send it next**.

The router decides using its **routing table**: a list of "to reach this network, send it to that next router, out of this port".

**Branch router's routing table (simplified):**

| Destination network | Next hop | Out of interface | Meaning |
|---|---|---|---|
| 10.20.1.0/24 | directly connected | LAN port | The branch's own PCs |
| 10.10.0.0/16 | 172.16.0.1 | WAN port 1 | All HQ networks |
| 10.10.5.0/24 | 172.16.0.5 | WAN port 2 | HQ core-banking servers (a dedicated, faster link) |
| 0.0.0.0/0 | 203.0.113.1 | Internet port (via firewall) | **Default route**: everything else |

**Longest prefix match.** A packet for **10.10.5.20** matches **two** rows: 10.10.0.0/16 and 10.10.5.0/24.
- The router picks the **more specific** one, the one with the **longest prefix**: /24 beats /16.
- So the packet goes out WAN port 2.
- A packet for 10.10.9.7 matches only the /16 row, so it goes out WAN port 1.

**Default route (0.0.0.0/0).** It matches **every** address, but with prefix length 0, the shortest possible. So it is used only when nothing else matches: "if you don't know, send it here". Without a default route, a packet to an unknown network is **dropped**.

```
 Teller PC ──► Branch router ──(checks table)──► WAN port 2 ──► ... ──► HQ server 10.10.5.20
   10.20.1.15      "10.10.5.20? /24 row wins"
```

### Key points

- A router joins **different networks** and forwards packets using its routing table.
- **Longest prefix match:** the most specific matching route wins.
- **Default route 0.0.0.0/0:** the last resort, the "gateway of last resort".
- Routers work at **OSI layer 3** and look at **IP addresses**.

**Exam line:** "A router forwards each packet by looking up the destination IP in its routing table, choosing the longest matching prefix, and using the default route when no other route matches."

---

## 2. Static vs dynamic routing ★★

### What happens

How do rows get into the routing table?

- **Static routing:** an engineer **types** each route by hand.
  - It is simple, predictable and secure.
  - It does **not adapt**: if a link fails, traffic keeps going to the dead link until someone changes the route.
  - It suits a small branch with one link to HQ.
- **Dynamic routing:** routers run a **routing protocol** (RIP, OSPF, EIGRP, BGP).
  - They **talk to each other**, learn routes automatically, and **re-route around failures** on their own.
  - It suits a bank's HQ–DR–branch network with many links.

### Key points

| | Static | Dynamic |
|---|---|---|
| Who adds routes | Administrator, by hand | Routers, by protocol |
| Reacts to failure | No | Yes, automatically |
| Router CPU/bandwidth use | None | Some (update messages) |
| Best for | Small, stable networks; a default route | Large networks with redundant paths |

**Exam line:** "Static routes are configured manually and do not adapt to failures; dynamic routing protocols exchange information so routers learn routes and converge around failures automatically."

---

## 3. Distance vector vs link state ★★★

### What happens

Dynamic protocols learn routes in one of two ways. Use this network of four routers (the numbers are link costs):

```
        1          1
   A ─────── B ─────── C
   │                   │
   │ 5                 │ 1
   │                   │
   └──────── D ────────┘
```

**Distance vector ("routing by rumour"):**
- Each router tells **only its neighbours** its **whole table**: "I can reach X at cost N".
- It does **not** know the network's shape, only what neighbours tell it.
- In the example, A hears from B: "I reach D at cost 2 (via C)". So A's cost via B = 1 + 2 = **3**, better than the direct link of **5**, and A sends D's traffic through B.
- Updates are sent periodically. Learning is slow.
- Problem: **count-to-infinity**. After a failure, routers can keep telling each other wrong, ever-growing costs for a long time. Fixes include a maximum hop count, split horizon and route poisoning.
- Examples: **RIP**; EIGRP is "advanced distance vector".

**Link state ("everyone gets the map"):**
- Each router tells **every** router about **its own links only**: "I am A; I connect to B (cost 1) and D (cost 5)".
- Every router then holds the **full map** of the network, and runs **Dijkstra's shortest-path algorithm** itself.
- A calculates A→B→C→D = 1 + 1 + 1 = **3**, and picks that path.
- It reacts fast to changes, because only the change is flooded. It needs more memory and CPU.
- Example: **OSPF** (also IS-IS).

### Key points

| | Distance vector | Link state |
|---|---|---|
| What is shared | Whole routing table | Only own links (link-state advertisements) |
| Shared with | Neighbours only | All routers in the area |
| Knows full map? | No | Yes |
| Algorithm | Bellman-Ford | Dijkstra (SPF) |
| Convergence | Slow; count-to-infinity | Fast |
| Example | RIP | OSPF |

**Exam line:** "Distance-vector routers share their whole tables with neighbours and use Bellman-Ford, converging slowly; link-state routers flood their own link information to all routers, build a full map, and run Dijkstra."

---

## 4. RIP, OSPF, EIGRP and BGP ★★★

### What happens

- **Inside** one organisation (the bank's own network), routers use an **IGP** (Interior Gateway Protocol): RIP, OSPF or EIGRP.
- **Between** organisations, for example between the bank's ISP and other ISPs on the Internet, they use an **EGP**: **BGP**.
- An organisation's network under one routing policy is called an **Autonomous System (AS)** and has an AS number.

```
   ┌──────── Bank (AS 64500) ────────┐              ┌──── ISP (AS 64510) ────┐
   │ HQ ─OSPF─ DR ─OSPF─ Branches    │ ════ BGP ═══ │  ISP routers           │ ═══ BGP ═══ Internet
   └─────────────────────────────────┘              └────────────────────────┘
        IGP inside                                      EGP between
```

### Key points

| Protocol | Type | Metric (what "best" means) | IGP / EGP | One-liner |
|---|---|---|---|---|
| **RIP** | Distance vector | **Hop count** (max 15; 16 = unreachable) | IGP | Simple, old, for small networks; updates every 30 s; UDP 520 |
| **OSPF** | Link state | **Cost**, based on bandwidth | IGP | Open standard, fast, scales with **areas** (area 0 = backbone); uses Dijkstra |
| **EIGRP** | Advanced distance vector (hybrid) | Composite: bandwidth + delay | IGP | Originally Cisco-only; fast convergence with the DUAL algorithm |
| **BGP** | **Path vector** | Path attributes and policy (AS path) | **EGP** | Routes **between autonomous systems**: the protocol of the Internet; TCP 179 |

**Administrative distance (AD)** decides which source a router trusts when two protocols offer the same route. **Lower is more trusted.**

| Source | Connected | Static | eBGP | EIGRP | OSPF | RIP |
|---|---|---|---|---|---|---|
| AD | 0 | 1 | 20 | 90 | 110 | 120 |

**Exam line:** "RIP (hop count) and OSPF (cost, link state) are interior gateway protocols used within an organisation, while BGP is the path-vector exterior protocol that routes between autonomous systems on the Internet."

---

## 5. How a switch works; CSMA/CD and CSMA/CA ★★

### What happens

A **switch** connects the devices in one LAN: tellers' PCs, printers, the branch router. It works at **OSI layer 2** and forwards **frames** using **MAC addresses**, the fixed hardware address of each network card.

**The switch learns by watching.** It starts with an empty **MAC address table**.

```
          ┌───────────── Switch ─────────────┐
 port 1   port 2         port 3        port 4
  PC-A     PC-B          Printer       Router
```

| Step | What happens | MAC table after |
|---|---|---|
| 1 | PC-A (port 1) sends a frame to the Printer | Learns **A → port 1**. Printer unknown, so it **floods**: sends the frame out every port except port 1 |
| 2 | The Printer replies to PC-A | Learns **Printer → port 3**. A is known, so it sends **only out port 1** (unicast) |
| 3 | PC-A sends to the Printer again | Both known, so it goes only out port 3; nobody else sees it |

- **Flooding:** when the destination is unknown, or for broadcasts, the frame goes out every port.
- **Unicast forwarding:** once the destination is known, the frame goes out only that one port.
- This is why a switch is better than a **hub**. A hub repeats every frame to every port, always.

**Sharing the medium:**
- **CSMA/CD** (Carrier Sense Multiple Access / Collision **Detection**): old shared Ethernet.
  - Listen first, then send; if two devices collide, **detect** it, send a jam signal, wait a random time, and retry.
  - Modern full-duplex switched Ethernet has no collisions, so CSMA/CD is mostly historical.
- **CSMA/CA** (Collision **Avoidance**): Wi-Fi.
  - A radio cannot detect a collision while transmitting, so it tries to **avoid** one: listen, wait a random backoff, optionally reserve with RTS/CTS, and expect an **ACK** for every frame.

### Key points

- A switch learns source MACs, floods unknown destinations, and unicasts known ones.
- Each switch port is its own **collision domain**. All ports of one switch (one VLAN) form one **broadcast domain**.
- CSMA/CD is wired Ethernet (detect); CSMA/CA is Wi-Fi (avoid).

**Exam line:** "A switch builds a MAC address table from the source addresses of incoming frames, forwards frames only to the port of the destination MAC, and floods when the destination is unknown."

---

## 6. VLAN: several networks on one switch ★★★

### What happens

A branch has one 48-port switch, but very different devices use it:
- **teller PCs**, which reach core banking;
- **ATMs**, which must reach only the ATM switch at HQ;
- **CCTV cameras**;
- **guest Wi-Fi** for customers.

If they all sit in one LAN, a virus on a guest phone can **see and attack** the teller PCs, and every broadcast reaches every device.

A **VLAN (Virtual LAN)** splits one physical switch into **separate logical networks**. Devices in different VLANs cannot talk **directly**, just as if they were on different switches.

```
           ┌──────────────── One physical switch ────────────────┐
 VLAN 10   │ Teller 1  Teller 2  Teller 3                        │  10.20.10.0/24
 VLAN 20   │ ATM 1     ATM 2                                     │  10.20.20.0/24
 VLAN 30   │ CCTV 1    CCTV 2    NVR                             │  10.20.30.0/24
 VLAN 99   │ Guest Wi-Fi AP                                      │  10.20.99.0/24
           └───────────────────────┬─────────────────────────────┘
                                   │ TRUNK (carries all VLANs, tagged 802.1Q)
                             Router / firewall  ← inter-VLAN routing + rules
```

**Access port vs trunk port:**
- **Access port:** belongs to **one** VLAN. It connects an end device, like a teller PC, which does not know VLANs exist.
- **Trunk port:** carries **many** VLANs over one cable, usually between switches or from a switch to the router. Each frame gets a small **802.1Q tag** (4 bytes) holding its VLAN number, so the other end knows which VLAN it belongs to.

**Inter-VLAN routing.** If tellers genuinely need the printer in another VLAN, the traffic must go through a **router or layer-3 switch**, or better, a **firewall**. There the bank writes **rules**: "VLAN 10 may reach the printer; VLAN 99 (guests) may reach only the Internet".

**This is network segmentation** (see the security notes): an attacker who gets into guest Wi-Fi is stuck in VLAN 99.

### Key points

- VLAN = logical separation on shared switches, with each VLAN its own **broadcast domain** and its own **subnet**.
- Access port: one VLAN, untagged, for end devices. Trunk: many VLANs, **802.1Q-tagged**.
- VLANs talk to each other only through a layer-3 device, where **ACLs/firewall rules** control access.
- Benefits: **security** (segmentation), less broadcast traffic, easy moves (change a port's VLAN, not the cabling).

**Exam line:** "VLANs divide one physical switched network into separate broadcast domains, so a bank can isolate teller, ATM, CCTV and guest traffic; trunk links carry several VLANs using 802.1Q tags, and traffic between VLANs must pass a router or firewall."

---

## 7. STP: stopping switching loops ★★

### What happens

For reliability, a bank connects its switches with **two paths**, so if one cable fails the other still works. But redundant paths create a **loop**:

```
        Switch 1
        /      \
  Switch 2 ─── Switch 3        A broadcast goes round and round forever
```

- Ethernet frames have **no "time to live"** field, so a broadcast frame circles the loop **forever**, and gets copied at every switch.
- Within seconds the links are full of copies: a **broadcast storm**. The MAC tables keep changing and the whole LAN stops.

**STP (Spanning Tree Protocol, IEEE 802.1D)** fixes this:
1. The switches elect a **root bridge**: the one with the lowest bridge ID.
2. Every switch finds its **best path to the root**.
3. Ports that would complete a loop are put into a **blocking** state. They carry no data.
4. If an active link fails, STP **unblocks** the backup port.

You get redundancy **without** the loop. **RSTP (802.1w)** does the same, but recovers in seconds instead of 30–50 seconds.

### Key points

- Redundant switch links create loops, which cause a broadcast storm.
- STP blocks redundant ports, keeping one loop-free tree, and re-opens them on failure.
- Root bridge = lowest bridge ID. RSTP = the fast version.

**Exam line:** "Spanning Tree Protocol prevents layer-2 loops and broadcast storms by electing a root bridge and blocking redundant switch ports, which it re-enables if an active link fails."

---

## 8. Design: a bank branch network ★★★

### What happens

Exams ask you to "draw a secure network for Bangladesh Bank" or "design a branch network". This diagram puts sections 1–7 and the security notes together. Learn to draw it in about 5 minutes.

```
                         INTERNET
                            │
                     ┌──────┴──────┐
                     │  Perimeter  │   HEAD OFFICE (Dhaka)
                     │  firewall   │
                     └──┬───────┬──┘
                        │       │
                 ┌──────┴──┐    │
                 │   DMZ   │    │  web server, mail gateway, public DNS
                 └─────────┘    │
                         ┌──────┴──────┐
                         │  Internal   │
                         │  firewall   │
                         └──────┬──────┘
                  ┌─────────────┼─────────────────┐
           Core banking DB   App servers      HQ user VLANs
                                │
               Core router (OSPF) ═══ WAN: MPLS (primary) + IPsec VPN over Internet (backup)
                                │                           ║
                                │                     DR SITE (another city, replicated)
        ════════════════════════╪════════════════════════════════════════
                                │
                      BRANCH (Chattogram)
                     ┌──────────┴──────────┐
                     │ Branch router +     │  default route → HQ; ACLs
                     │ firewall            │
                     └──────────┬──────────┘
                                │ trunk (802.1Q)
                     ┌──────────┴──────────┐
                     │   Access switch     │  STP on uplinks
                     └─┬──────┬──────┬───┬─┘
                  VLAN 10  VLAN 20 VLAN 30 VLAN 99
                  Tellers   ATMs    CCTV   Guest Wi-Fi (Internet only)
```

**Points to write beside the diagram:**
1. **Two firewalls with a DMZ** at HQ. Public-facing servers sit in the DMZ, and the core-banking database is never directly reachable from the Internet.
2. **Branch VLANs** separate tellers, ATMs, CCTV and guests. Rules between them live on the branch firewall.
3. **WAN redundancy:** MPLS as the primary link, and an encrypted **IPsec VPN** over the Internet as backup. Dynamic routing (OSPF) fails over automatically.
4. A **DR site** in another city with replicated data.
5. Monitoring (IDS/IPS, logs to a SIEM), and management access only from an admin VLAN.

Full DMZ reasoning: [secure network and DMZ](../../10-Cyber-Security/notes/01-secure-network-dmz.md).

### Key points

- Layers: **Internet → firewall → DMZ → firewall → internal servers**; branches connect over private WAN or VPN.
- Segment with VLANs; control inter-VLAN traffic with firewall or ACL rules.
- Redundancy everywhere it matters: two WAN links, a DR site, STP-protected switch uplinks.

**Exam line:** "A bank network places public servers in a DMZ between two firewalls, keeps core systems on internal segments, separates branch traffic into VLANs, and connects branches to head office and the DR site over redundant MPLS and VPN links."

---

## 9. ACL, QoS, MPLS vs VPN ★

### What happens

- **ACL (Access Control List):** an ordered list of permit/deny rules on a router or switch, checked top to bottom. The first match wins, and there is an **implicit "deny all"** at the end.
  - Example: "permit VLAN 20 (ATMs) to the ATM switch at 10.10.7.5 on port 443; deny everything else".
  - A **standard ACL** checks only the source IP. An **extended ACL** checks source, destination, protocol and port.
- **QoS (Quality of Service):** when a link is busy, some traffic must go first.
  - The bank marks **card and payment transactions** and **voice calls** as high priority, and puts backups and software updates in low priority.
  - So a large download cannot delay a customer's transfer.
- **MPLS vs VPN over the Internet:**

| | MPLS (from a telecom provider) | IPsec VPN over the Internet |
|---|---|---|
| Path | Provider's private network | Public Internet, inside an encrypted tunnel |
| Performance | Predictable, with an SLA and QoS | Varies with Internet conditions |
| Security | Separated, but **not encrypted by default** | **Encrypted** end to end |
| Cost | Higher | Lower |
| Typical bank use | Primary branch–HQ link | Backup link, or small sites |

### Key points

- ACL: ordered rules, first match, implicit deny at the end.
- QoS: prioritise transactions and voice over bulk traffic.
- MPLS gives a predictable private path; a VPN gives cheap encrypted transport. Banks often use **both**.

**Exam line:** "ACLs filter traffic with ordered permit/deny rules, QoS prioritises critical traffic like transactions, and banks commonly use MPLS as the primary WAN with an encrypted IPsec VPN as backup."

---

## Quick revision

| Topic | Remember this |
|---|---|
| Router | Layer 3, IP addresses, routing table, **longest prefix match**, default route 0.0.0.0/0 |
| Static vs dynamic | By hand, no failover vs learned by protocol, automatic failover |
| Distance vector | Whole table to neighbours, Bellman-Ford, slow, count-to-infinity, **RIP** |
| Link state | Own links to all, full map, **Dijkstra**, fast, **OSPF** |
| RIP / OSPF / EIGRP | IGPs: hop count (max 15) / cost from bandwidth / bandwidth + delay |
| BGP | Path-vector **EGP** between autonomous systems; TCP 179 |
| AD | Connected 0, static 1, eBGP 20, EIGRP 90, OSPF 110, RIP 120 |
| Switch | Layer 2, MAC table, learns source, floods unknown, unicasts known |
| CSMA/CD vs CA | Wired Ethernet detects collisions; Wi-Fi avoids them |
| VLAN | Separate broadcast domains on one switch; access vs trunk (802.1Q tag) |
| Inter-VLAN | Only through a router, layer-3 switch or firewall, with rules |
| STP | Blocks redundant ports to stop broadcast storms; root bridge = lowest ID |
| Branch design | Firewall–DMZ–firewall at HQ, VLANs at the branch, MPLS + VPN, DR site |
| ACL / QoS | First match plus implicit deny / prioritise transactions and voice |
