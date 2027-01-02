# Networking 2: Addressing and Subnetting

Subnetting feels hard only because it is usually taught with long binary tables. This note uses one small trick, the **block size**, and most questions then take under two minutes.

Priority: **★★★** very likely in the exam · **★★** likely · **★** only if time.

---

## 1. Three addresses: MAC, IP and port ★★★

### What happens

A courier brings a parcel to an office tower in Motijheel. To deliver it, three pieces of information are needed:

```
 Which building?        →  IP address     (which computer on which network)
 Which floor/desk here? →  MAC address    (which device on this local link)
 Which person?          →  Port number    (which program on that computer)
```

- **IP address**, for example `192.168.10.25`: a **logical** address given by the network admin or DHCP. It changes if the PC moves to another network. Routers use it to carry data across networks. **Layer 3.**
- **MAC address**, for example `3C:52:82:1A:9F:04`: a **physical** address burned into the network card (48 bits, written as 12 hex digits). Used only on the **local link**; switches use it. **Layer 2.**
- **Port number**, for example `443`: says **which program** on the computer should get the data. 16 bits, so 0–65535. **Layer 4.**

**How they meet: ARP.** A PC knows the IP of the printer but needs its MAC to build a frame. It shouts on the LAN: "Who has 192.168.10.40? Tell me your MAC." The printer replies with its MAC. This is **ARP (Address Resolution Protocol): IP → MAC.** In IPv6, ARP is replaced by **NDP (Neighbor Discovery Protocol)**.

**Well-known ports to memorise:**

| Port | Service | Port | Service |
|---|---|---|---|
| 20/21 | FTP (data/control) | 110 | POP3 |
| 22 | SSH | 143 | IMAP |
| 23 | Telnet | 161 | SNMP |
| 25 | SMTP | 443 | HTTPS |
| 53 | DNS | 3306 | MySQL |
| 67/68 | DHCP (server/client) | 3389 | RDP |
| 80 | HTTP | 1433 | MS SQL Server |

A **socket** = IP address + port, e.g. `203.0.113.10:443`.

### Key points

| | MAC | IP | Port |
|---|---|---|---|
| Identifies | Network card | Host on a network | Program/service |
| Layer | 2 | 3 | 4 |
| Size | 48 bits | 32 bits (IPv4), 128 (IPv6) | 16 bits |
| Used by | Switch | Router | Transport (TCP/UDP) |
| Changes? | Fixed (can be spoofed) | Changes with network | Fixed per service |

**Exam line:** "The MAC address identifies a device on the local link, the IP address identifies a host across networks, and the port number identifies the application; ARP maps an IP address to a MAC address."

---

## 2. IPv4 addresses ★★★

### What happens

An IPv4 address is **32 bits**, written as **4 numbers (octets)** of 8 bits each, separated by dots. Each octet is 0–255.

**Binary ↔ decimal, the fast way.** The 8 bit positions are worth:

```
 128   64   32   16    8    4    2    1
```

- `192` = 128 + 64 → `11000000`
- `168` = 128 + 32 + 8 → `10101000`
- `11100000` = 128 + 64 + 32 = `224`

Masks only ever use these octet values (ones from the left): **0, 128, 192, 224, 240, 248, 252, 254, 255**. Learn this line by heart.

**Classes (old system, still asked):**

| Class | First octet | Default mask | Use |
|---|---|---|---|
| A | 1 – 126 | 255.0.0.0 (/8) | Very large networks |
| B | 128 – 191 | 255.255.0.0 (/16) | Medium |
| C | 192 – 223 | 255.255.255.0 (/24) | Small |
| D | 224 – 239 | — | Multicast |
| E | 240 – 255 | — | Experimental |

127 is missing from class A because it is reserved for loopback.

**Private addresses (not routed on the Internet; used inside offices, need NAT to go out):**

| Class | Private range |
|---|---|
| A | 10.0.0.0 – 10.255.255.255 (10.0.0.0/8) |
| B | 172.16.0.0 – 172.31.255.255 (172.16.0.0/12) |
| C | 192.168.0.0 – 192.168.255.255 (192.168.0.0/16) |

**Special addresses:**

| Address | Meaning |
|---|---|
| 127.0.0.1 (127.x.x.x) | **Loopback**: "this computer itself" — test your own network stack |
| 0.0.0.0 | "Any / unknown address"; default route is 0.0.0.0/0 |
| 169.254.x.x | **APIPA**: the PC gave itself this because **DHCP failed** |
| 255.255.255.255 | Broadcast to everyone on the local network |
| Host part all 0s | The **network address** (name of the network) |
| Host part all 1s | The **broadcast address** of that network |

Exam trap: a PC shows `169.254.x.x` → it did not get an address from the DHCP server.

### Key points

- 32 bits, 4 octets; mask octets: 0, 128, 192, 224, 240, 248, 252, 254, 255.
- Private: 10/8, 172.16/12, 192.168/16. Loopback 127. APIPA 169.254 = DHCP failure.

**Exam line:** "IPv4 uses 32-bit addresses; the private ranges 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16 are used inside organisations and reach the Internet through NAT."

---

## 3. Subnet mask and CIDR ★★★

### What happens

Every IP address has two parts:

```
        192.168.10   .   25
       └──network──┘   └host┘
   "which street"       "which house on that street"
```

The **subnet mask** tells us where the split is. The mask has **1s for the network part** and **0s for the host part**.

```
 IP:    192.168.10.25   = 11000000.10101000.00001010.00011001
 Mask:  255.255.255.0   = 11111111.11111111.11111111.00000000
                          └────── network (24 bits) ──────┘└host┘
```

**CIDR notation** just counts the 1s in the mask: `255.255.255.0` has 24 ones → `/24`. So `192.168.10.25/24` means "the first 24 bits are the network".

**Two computers talk directly only if they are in the same network** (same network part). Otherwise the PC sends the data to its **default gateway** (router).

**How many hosts?** If there are *h* host bits: **hosts = 2ʰ − 2** (minus the network address and the broadcast address).

| CIDR | Mask | Host bits | Usable hosts |
|---|---|---|---|
| /24 | 255.255.255.0 | 8 | 254 |
| /25 | 255.255.255.128 | 7 | 126 |
| /26 | 255.255.255.192 | 6 | 62 |
| /27 | 255.255.255.224 | 5 | 30 |
| /28 | 255.255.255.240 | 4 | 14 |
| /29 | 255.255.255.248 | 3 | 6 |
| /30 | 255.255.255.252 | 2 | 2 (point-to-point links) |

### Key points

- Mask 1s = network, 0s = host. CIDR /n = number of 1s.
- Hosts = 2^(host bits) − 2.

**Exam line:** "A subnet mask separates the network and host portions of an IP address; with h host bits a subnet has 2ʰ − 2 usable host addresses."

---

## 4. Subnetting the easy way: the block size ★★★

### What happens

**The recipe (works for every /24 to /30 question):**

1. Find the **interesting octet**: the octet where the mask is not 255 or 0.
2. **Block size = 256 − (mask value in that octet).** Example: /26 → mask 192 → block = 256 − 192 = **64**.
3. Networks start at **multiples of the block**: 0, 64, 128, 192.
4. Find which block the IP falls in. That start = **network address**.
5. **Broadcast** = next network − 1.
6. **First host** = network + 1; **last host** = broadcast − 1.

Block sizes to remember: /25 → 128, /26 → 64, /27 → 32, /28 → 16, /29 → 8, /30 → 4.

**Example 1. Find everything for 192.168.20.77/26.**
- /26 → mask 255.255.255.192 → block = 256 − 192 = 64.
- Blocks: 0, 64, 128, 192. 77 lies between 64 and 127.
- Network = **192.168.20.64**
- Broadcast = 128 − 1 → **192.168.20.127**
- First host = **.65**, last host = **.126**
- Usable hosts = 2⁶ − 2 = **62**

```
 .0 ─────── .63 | .64 ───●77──── .127 | .128 ─────── .191 | .192 ─────── .255
                  ^network       ^broadcast
```

**Example 2. Divide 192.168.10.0/24 into 4 equal subnets.**
- 4 subnets need 2 extra bits (2² = 4) → /24 + 2 = **/26**, block 64.

| Subnet | Network | First host | Last host | Broadcast |
|---|---|---|---|---|
| 1 | 192.168.10.0/26 | .1 | .62 | .63 |
| 2 | 192.168.10.64/26 | .65 | .126 | .127 |
| 3 | 192.168.10.128/26 | .129 | .190 | .191 |
| 4 | 192.168.10.192/26 | .193 | .254 | .255 |

**Example 3. Usable hosts for /27, /28 and /30.**
- /27: 5 host bits → 2⁵ − 2 = **30**
- /28: 4 host bits → 2⁴ − 2 = **14**
- /30: 2 host bits → 2² − 2 = **2** (that is why /30 is used for a link between two routers)

**Example 4. A branch needs 50 hosts. Which mask?**
- Find the smallest h with 2ʰ − 2 ≥ 50: h = 5 gives 30 (too few); **h = 6 gives 62** ✓.
- Host bits 6 → prefix = 32 − 6 = **/26**, mask **255.255.255.192**.

### Key points

- Block = 256 − mask octet. Network = the block start; broadcast = next block − 1.
- Subnets needed → borrow n bits where 2ⁿ ≥ subnets. Hosts needed → h bits where 2ʰ − 2 ≥ hosts.

**Exam line:** "To subnet, find the block size as 256 minus the mask octet; the network address is the multiple of the block containing the host, and the broadcast address is one less than the next network."

---

## 5. VLSM: different sizes for different needs ★★

### What happens

**VLSM (Variable Length Subnet Masking)** means using **different masks** for different subnets, so no addresses are wasted. A two-router link needs only 2 addresses; giving it a whole /24 wastes 252.

**Bank example.** Address block 10.10.0.0/24. Needs: head office 100 hosts, branch A 50, branch B 20, and two router-to-router links.

**Rule: allocate the biggest first.**

| Need | Hosts needed | Mask chosen | Subnet | Usable range | Broadcast |
|---|---|---|---|---|---|
| Head office | 100 | /25 (126) | 10.10.0.0/25 | .1 – .126 | .127 |
| Branch A | 50 | /26 (62) | 10.10.0.128/26 | .129 – .190 | .191 |
| Branch B | 20 | /27 (30) | 10.10.0.192/27 | .193 – .222 | .223 |
| Link 1 | 2 | /30 (2) | 10.10.0.224/30 | .225 – .226 | .227 |
| Link 2 | 2 | /30 (2) | 10.10.0.228/30 | .229 – .230 | .231 |

Free for later: 10.10.0.232 – 10.10.0.255.

### Key points

- VLSM = different masks in one block; always assign the largest subnet first; /30 for point-to-point links.

**Exam line:** "VLSM allocates subnets of different sizes from one address block, largest first, to reduce address waste."

---

## 6. Supernetting and wildcard mask ★

### What happens

**Supernetting (route summarisation)** is the opposite of subnetting: join several small networks into one bigger route so routers keep fewer entries.

Example: 172.16.0.0/24, 172.16.1.0/24, 172.16.2.0/24, 172.16.3.0/24 → four /24s → 2 bits fewer → **172.16.0.0/22**.

**Wildcard mask** (used in ACLs and OSPF) = 255.255.255.255 − subnet mask. For /26: 255.255.255.255 − 255.255.255.192 = **0.0.0.63**.

**Exam line:** "Supernetting combines contiguous networks into one shorter-prefix route, for example four /24s into one /22."

---

## 7. IPv6 ★★

### What happens

**Why:** IPv4 has only about 4.3 billion addresses, and they ran out. IPv6 has **128-bit** addresses: about 3.4 × 10³⁸.

**Format:** 8 groups of 4 hex digits, separated by colons:

```
2001:0db8:0000:0000:0000:ff00:0042:8329
```

**Shortening rules:**
1. Drop **leading zeros** in each group: `0db8` → `db8`, `0042` → `42`, `0000` → `0`.
2. Replace **one** run of consecutive all-zero groups with `::` (**only once** per address).

Result: **`2001:db8::ff00:42:8329`**

**Address types:**
- **Unicast**: one device. Includes **global unicast** (public, like 2001:…) and **link-local** (`fe80::/10`, only on the local link, every interface has one).
- **Multicast**: a group (`ff00::/8`).
- **Anycast**: the nearest of several devices with the same address.
- **No broadcast** in IPv6; multicast does that job.

**Other changes:** no ARP → **NDP** (Neighbor Discovery) finds neighbours' MACs; **SLAAC** lets a device make its own address; simpler fixed header; IPsec support built in; no fragmentation by routers.

**Moving from IPv4 to IPv6 (transition):**
- **Dual stack**: devices run IPv4 and IPv6 together (most common).
- **Tunnelling**: IPv6 packets are carried inside IPv4 packets across IPv4-only parts.
- **Translation (NAT64)**: converts between IPv6-only and IPv4-only hosts.

### Key points

| | IPv4 | IPv6 |
|---|---|---|
| Size | 32 bits | 128 bits |
| Written as | Decimal, dots | Hex, colons |
| Broadcast | Yes | No (multicast) |
| IP → MAC | ARP | NDP |
| Auto-config | DHCP | SLAAC or DHCPv6 |

**Exam line:** "IPv6 uses 128-bit hexadecimal addresses, has no broadcast, replaces ARP with NDP, and coexists with IPv4 through dual stack, tunnelling and translation."

---

## 8. Practice ★★★

**P1.** Find the network, broadcast, first and last host for **10.1.5.200/28**.

<details><summary>Answer</summary>

- /28 → mask .240 → block 16. Multiples: …, 176, 192, 208. 200 is in the 192 block.
- Network **10.1.5.192**, broadcast **10.1.5.207**, hosts **.193 – .206** (14 hosts).

</details>

**P2.** 172.16.0.0/16 must be split into at least 6 subnets. What prefix? How many hosts per subnet? Write the first three subnets.

<details><summary>Answer</summary>

- 2³ = 8 ≥ 6 → borrow 3 bits → **/19** (8 subnets).
- Host bits = 32 − 19 = 13 → 2¹³ − 2 = **8190** hosts each.
- Interesting octet is the 3rd: /19 → mask 255.255.224.0 → block 256 − 224 = 32.
- Subnets: **172.16.0.0/19, 172.16.32.0/19, 172.16.64.0/19**, …

</details>

**P3.** Are 192.168.1.60/27 and 192.168.1.70/27 in the same subnet? Can they talk without a router?

<details><summary>Answer</summary>

- /27 → block 32: blocks 32–63 and 64–95.
- .60 is in **192.168.1.32/27**, .70 is in **192.168.1.64/27**. Different subnets → **no**, they need a router (default gateway).

</details>

**P4.** Shorten `fe80:0000:0000:0000:0202:b3ff:fe1e:8329`. What type of address is it?

<details><summary>Answer</summary>

- **`fe80::202:b3ff:fe1e:8329`**
- It starts with fe80, so it is a **link-local** unicast address (valid only on the local link).

</details>

---

## Quick revision

| Question | Answer |
|---|---|
| IP → MAC | ARP (IPv6: NDP) |
| MAC size / IPv4 / IPv6 / port | 48 / 32 / 128 / 16 bits |
| HTTPS, SSH, DNS, SMTP ports | 443, 22, 53, 25 |
| Private ranges | 10/8, 172.16/12, 192.168/16 |
| 169.254.x.x | DHCP failed (APIPA) |
| Loopback | 127.0.0.1 |
| Usable hosts | 2ʰ − 2 |
| Block size | 256 − mask octet |
| /26, /27, /28, /30 hosts | 62, 30, 14, 2 |
| 50 hosts need | /26 |
| Point-to-point link | /30 |
| VLSM rule | Largest subnet first |
| Four /24s summarise to | One /22 |
| IPv6 shortening | Drop leading zeros; `::` only once |
| IPv6 has no | Broadcast |
