# Computer Networks — MCQ Set 06: Routing, NAT, ACLs, QoS, tools & troubleshooting, sockets

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** What metric does RIP use, and what is its maximum usable value?
- a) Hop count; 15 (16 means unreachable)
- b) Bandwidth; 100 Mbps
- c) Delay; 255
- d) Cost; 65,535

**2.** Which algorithm does OSPF use to compute its routes?
- a) Bellman-Ford
- b) DUAL
- c) Dijkstra's shortest path first
- d) Path vector

**3.** Which routing protocol exchanges routes between autonomous systems on the internet?
- a) OSPF
- b) BGP
- c) RIP
- d) EIGRP

**4.** Which statement describes distance-vector routing?
- a) Every router floods link-state advertisements and computes the full topology map
- b) It uses only manually configured routes
- c) It works only with IPv6
- d) Each router periodically sends its routing table to its neighbours, and it can suffer from count-to-infinity

**5.** A router learns 10.5.0.0/16 from both OSPF and RIP, with default settings. Which route is installed in the routing table?
- a) The OSPF route, because its administrative distance (110) is lower than RIP's (120)
- b) The RIP route, because it has fewer hops
- c) Both, load-balanced equally
- d) Whichever route was learned first

**6.** A router has this routing table:

```
S    10.0.0.0/8      via 192.168.1.1
S    10.1.0.0/16     via 192.168.1.2
S    10.1.1.0/24     via 192.168.1.3
S*   0.0.0.0/0       via 192.168.1.4
```

Which next hop is used for a packet to 10.1.2.5?
- a) 192.168.1.1
- b) 192.168.1.2
- c) 192.168.1.3
- d) 192.168.1.4

**7.** A PC (192.168.1.20/24) can reach every host in 192.168.1.0/24 but nothing outside it — not even `ping 8.8.8.8`. What is the most likely cause?
- a) Wrong DNS server
- b) Missing or wrong default gateway
- c) The PC has an APIPA address
- d) Duplicate MAC address on another LAN

**8.** What is the main purpose of NAT?
- a) Encrypt traffic leaving the LAN
- b) Hand out IP addresses dynamically
- c) Translate private addresses to public ones so many hosts can share few public IPv4 addresses
- d) Prevent routing loops

**9.** PAT (NAT overload) lets many inside hosts share one public IP address. How does the router tell their sessions apart?
- a) By port numbers
- b) By MAC addresses
- c) By VLAN IDs
- d) By TTL values

**10.** This ACL is applied inbound on the router interface that connects to the 192.168.10.0/24 LAN:

```
access-list 110 deny   tcp 192.168.10.0 0.0.0.255 any eq 23
access-list 110 permit ip any any
```

What is the effect?
- a) Blocks all traffic coming from 192.168.10.0/24
- b) Permits only Telnet from 192.168.10.0/24
- c) Blocks Telnet from outside hosts into 192.168.10.0/24
- d) Blocks Telnet from hosts in 192.168.10.0/24 to any destination, and allows everything else

**11.** A router interface has only this ACL applied inbound:

```
access-list 10 permit 192.168.1.0 0.0.0.255
```

A packet from 10.0.0.5 arrives on that interface. What happens?
- a) It is permitted, because there is no deny statement
- b) It is permitted and logged
- c) It is denied by the implicit "deny any" at the end of the ACL
- d) It is forwarded to the default route without checking

**12.** Standard IP ACLs (numbered 1–99) filter traffic based on:
- a) Source IP address only
- b) Destination IP address only
- c) Source and destination IP plus port numbers
- d) MAC addresses

**13.** Where is an extended ACL normally placed?
- a) As close to the destination as possible
- b) As close to the source as possible
- c) Only on the core switch
- d) On the DNS server

**14.** In an ACL, `172.16.5.0 0.0.0.255` matches which addresses?
- a) Only 172.16.5.0
- b) 172.16.0.0 – 172.16.255.255
- c) 172.16.5.0 – 172.16.5.127
- d) 172.16.5.0 – 172.16.5.255

**15.** Voice calls over the WAN become choppy (high jitter) whenever large file transfers run. Which queuing method best fixes this?
- a) FIFO
- b) WRED
- c) LLQ — a strict-priority queue for voice on top of CBWFQ
- d) Policing all traffic to the same rate

**16.** Which DSCP marking is standard for VoIP voice (bearer) traffic?
- a) EF (46)
- b) AF11
- c) CS1
- d) Default / best effort (0)

**17.** An admin can open a server's website normally, but `ping` to the same server always shows "Request timed out". What is the most likely explanation?
- a) The server is powered off
- b) DNS is failing
- c) The subnet mask on the admin's PC is wrong
- d) A firewall is blocking ICMP echo requests/replies

**18.** Which Windows command lists each router hop on the path to a destination?
- a) `ping -t`
- b) `tracert`
- c) `netstat -r`
- d) `nslookup`

**19.** After the DNS record of an internal website was changed to a new IP, one Windows PC still goes to the old IP. Which command clears the PC's local DNS cache?
- a) `ipconfig /release`
- b) `ipconfig /renew`
- c) `ipconfig /flushdns`
- d) `arp -d`

**20.** A laptop kept a 169.254.x.x address after a DHCP server outage was fixed. Which commands get it a fresh lease?
- a) `nbtstat -R`
- b) `netstat -an`
- c) `route print`
- d) `ipconfig /release` then `ipconfig /renew`

**21.** Which tool queries a DNS server to show which IP address a domain name resolves to?
- a) `nslookup`
- b) `netstat`
- c) `arp`
- d) `tracert`

**22.** Which command lists active TCP connections and listening ports on both Windows and Linux?
- a) `nslookup`
- b) `ipconfig`
- c) `netstat -an`
- d) `hostname`

**23.** The Windows command `nbtstat` is used to view:
- a) The IP routing table
- b) NetBIOS over TCP/IP name tables and name cache
- c) DNS zone transfers
- d) The ARP cache

**24.** What does this command capture?

```
tcpdump -i eth0 -nn 'src host 10.0.0.5 and tcp dst port 443'
```

- a) All traffic on eth0 except traffic from 10.0.0.5
- b) UDP traffic from any host to 10.0.0.5 port 443
- c) TCP traffic to 10.0.0.5 port 443, with hostnames resolved
- d) TCP packets sent by 10.0.0.5 to destination port 443, without resolving hostnames or port names

**25.** tcpdump prints this line:

```
IP 10.0.0.5.51514 > 10.0.0.9.22: Flags [S], seq 1000, win 64240
```

What is happening?
- a) 10.0.0.5 is starting a TCP connection to the SSH service on 10.0.0.9
- b) 10.0.0.9 is closing an SSH session
- c) 10.0.0.5 is replying with SYN-ACK
- d) A UDP datagram is being sent to a DNS server

**26.** A Linux host must resolve `intranet.bank.local` to 10.10.1.5 without asking any DNS server. Which file should be edited?
- a) `/etc/resolv.conf`
- b) `/etc/passwd`
- c) `/etc/hosts`
- d) `/etc/hostname`

**27.** Which is a valid Wireshark display filter (not a capture filter) for traffic on UDP port 53?
- a) `port 53`
- b) `udp.port == 53`
- c) `udp port = 53`
- d) `filter dns:53`

**28.** To open a TCP connection to a server, what must a socket client know about the server?
- a) Its MAC address and subnet mask
- b) The client's own hostname
- c) The default gateway's port number
- d) The server's IP address and port number

**29.** What is the correct order of calls on a TCP server socket?
- a) `connect()` → `bind()` → `listen()` → `accept()`
- b) `bind()` → `connect()` → `send()`
- c) `socket()` → `bind()` → `listen()` → `accept()`
- d) `socket()` → `accept()` → `bind()` → `listen()`

**30.** On modern Linux, which command replaces `ifconfig` for showing interface IP addresses?
- a) `ip addr show`
- b) `ipconfig /all`
- c) `netsh`
- d) `route -n`

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | RIP counts hops; 15 is the maximum, 16 = infinity/unreachable. |
| 2 | c | OSPF is link-state and runs Dijkstra's SPF. Bellman-Ford = RIP, DUAL = EIGRP, path vector = BGP. |
| 3 | b | BGP (path vector, TCP 179) is the exterior gateway protocol of the internet. The others are IGPs. |
| 4 | d | Distance vector = "routing by rumour": periodic full-table updates to neighbours; slow convergence and count-to-infinity. (a) describes link-state. |
| 5 | a | Between different protocols the lower administrative distance wins: OSPF 110 < RIP 120. Metrics of different protocols aren't compared. |
| 6 | b | Longest prefix match: 10.1.2.5 is not in 10.1.1.0/24 but is in 10.1.0.0/16 (longer than /8 and the default). |
| 7 | b | Local subnet works but nothing off-subnet, even by IP → the PC has no working route out = default gateway. DNS wouldn't stop a ping to an IP. |
| 8 | c | NAT conserves public IPv4 addresses and hides inside addressing. DHCP hands out addresses; NAT doesn't encrypt. |
| 9 | a | PAT maps each inside IP:port to a unique public-IP:port. |
| 10 | d | Line 1 denies TCP port 23 (Telnet) from 192.168.10.0/24 to any destination; line 2 permits all other IP traffic. Applied inbound on the LAN side, it sees traffic leaving that LAN. |
| 11 | c | Every ACL ends with an implicit deny any; 10.0.0.5 doesn't match the permit. |
| 12 | a | Standard ACLs check the source address only; extended ACLs (100–199) add destination, protocol and ports. |
| 13 | b | Extended ACLs are specific, so drop unwanted traffic near the source. Standard ACLs go near the destination. |
| 14 | d | Wildcard 0.0.0.255 = first three octets must match, last octet any → 172.16.5.0 – 172.16.5.255. |
| 15 | c | LLQ serves voice from a strict-priority queue first, cutting delay and jitter; CBWFQ shares the rest. |
| 16 | a | Expedited Forwarding (DSCP 46) is the standard voice marking. |
| 17 | d | The server is clearly up and reachable by TCP; ICMP echo being filtered is the usual reason ping fails. |
| 18 | b | `tracert` (Windows) / `traceroute` (Linux) list each hop using TTL expiry. |
| 19 | c | `/flushdns` empties the resolver cache; `/release` and `/renew` act on the DHCP lease. |
| 20 | d | Release drops the old (APIPA) address; renew runs DHCP again. `nbtstat -R` reloads the NetBIOS name cache. |
| 21 | a | `nslookup` (or `dig`/`host` on Linux) queries DNS. |
| 22 | c | `netstat -a` shows all connections and listening ports; `-n` keeps addresses and ports numeric. |
| 23 | b | nbtstat = NetBIOS over TCP/IP statistics, name tables (-a/-A/-n) and cache (-c, -R). |
| 24 | d | `src host 10.0.0.5` + `tcp dst port 443`; `-nn` disables both hostname and port-name resolution. |
| 25 | a | Flags [S] = SYN only, source 10.0.0.5 high port → destination port 22 (SSH): the first step of the handshake. SYN-ACK would show [S.]. |
| 26 | c | /etc/hosts holds static name → IP entries checked before DNS. resolv.conf only lists DNS servers; /etc/hostname is the machine's own name. |
| 27 | b | Display filters use field syntax (`udp.port == 53`). `port 53` is BPF capture-filter syntax. |
| 28 | d | A socket endpoint is IP + port; the client's own port is chosen automatically. |
| 29 | c | Server: socket → bind → listen → accept (then recv/send). `connect()` is the client call. |
| 30 | a | iproute2 `ip addr` (`ip a`) replaces the deprecated net-tools `ifconfig`. |

</details>
