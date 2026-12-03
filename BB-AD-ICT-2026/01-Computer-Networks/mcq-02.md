# Computer Networks — MCQ Set 02: IPv4 addressing, classes & IPv6

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which of these is a private IPv4 address?
- a) 172.32.1.1
- b) 172.15.0.1
- c) 11.0.0.1
- d) 172.31.200.5

**2.** How many bits long is an IPv6 address?
- a) 32
- b) 64
- c) 128
- d) 256

**3.** How many bits long is an Ethernet MAC address?
- a) 32
- b) 48
- c) 64
- d) 128

**4.** Under classful addressing, 191.200.10.1 belongs to which class?
- a) Class A
- b) Class B
- c) Class C
- d) Class D

**5.** What is the default subnet mask of a Class C network?
- a) 255.0.0.0
- b) 255.255.0.0
- c) 255.255.255.0
- d) 255.255.255.255

**6.** Class D addresses (224–239) are reserved for:
- a) Multicast
- b) Broadcast
- c) Experimental use
- d) Loopback

**7.** The address 127.0.0.1 is the:
- a) APIPA address
- b) Limited broadcast address
- c) Loopback address
- d) Default gateway address

**8.** A Windows PC's `ipconfig` shows IPv4 address 169.254.37.12, mask 255.255.0.0. What most likely happened?
- a) The PC received a public IP from the ISP
- b) The PC could not reach a DHCP server and assigned itself an APIPA address
- c) The PC's static IP conflicts with the router
- d) The DNS server is down

**9.** Which is the correct binary form of 192.168.1.10?
- a) 11000000.10101100.00000001.00001010
- b) 11000000.10101000.00000001.00001100
- c) 10100000.10101000.00000001.00001010
- d) 11000000.10101000.00000001.00001010

**10.** Convert `10101100.00010000.00000101.11111111` to dotted decimal.
- a) 172.16.5.255
- b) 172.32.5.255
- c) 168.16.5.255
- d) 172.16.10.255

**11.** How many usable host addresses does one default (classful) Class B network have?
- a) 65,536
- b) 65,534
- c) 16,777,214
- d) 254

**12.** Excluding the reserved values 0 and 127, what is the first-octet range of Class A?
- a) 1–126
- b) 0–127
- c) 128–191
- d) 1–127

**13.** The first bits of every Class C address are:
- a) 0
- b) 10
- c) 110
- d) 1110

**14.** Which is the limited broadcast address, never forwarded by routers?
- a) 0.0.0.0
- b) 127.255.255.255
- c) 255.255.255.255
- d) 224.0.0.1

**15.** A laptop with address 192.168.1.20 opens public websites without problems. What lets a private address reach the internet?
- a) DNS
- b) NAT on the edge router
- c) ARP
- d) STP

**16.** What is the IPv6 loopback address?
- a) ::1
- b) FE80::1
- c) 127::1
- d) FF02::1

**17.** IPv6 link-local addresses, created automatically on every interface and never routed, use which prefix?
- a) FC00::/7
- b) 2000::/3
- c) FF00::/8
- d) FE80::/10

**18.** Which IPv6 range is the unique local (private-like) range, routable only inside an organisation?
- a) FE80::/10
- b) FC00::/7
- c) 2001:DB8::/32
- d) ::/128

**19.** Which address type does IPv6 NOT have?
- a) Unicast
- b) Anycast
- c) Multicast
- d) Broadcast

**20.** Which is a valid compressed form of `2001:0db8:0000:0000:0000:ff00:0042:8329`?
- a) 2001:db8:::ff00:42:8329
- b) 2001:db8::ff00::42:8329
- c) 2001:db8::ff00:42:8329
- d) 2001:db8:0:ff00:42:8329

**21.** Which of these is NOT a valid IPv6 address?
- a) fe80::1
- b) ::1
- c) fd00:abcd::10
- d) 2001:db8::1::5

**22.** In IPv6, the job ARP does in IPv4 is performed by:
- a) Neighbor Discovery Protocol (over ICMPv6)
- b) DHCPv6
- c) RARP
- d) IGMP

**23.** What is the size of the IPv6 base header?
- a) 20 bytes
- b) 40 bytes (fixed)
- c) 60 bytes
- d) Variable, 20–60 bytes

**24.** Which of these is an IPv6 global unicast (public) address?
- a) fe80::a1
- b) fd12:3456::1
- c) 2405:7600::10
- d) ff02::2

**25.** Which of these is a public (globally routable) IPv4 address?
- a) 10.20.30.40
- b) 192.168.0.1
- c) 172.20.1.1
- d) 103.48.16.5

**26.** How many addresses exist in the whole IPv4 address space?
- a) 2^32
- b) 2^16
- c) 2^64
- d) 2^128

**27.** Which of these is NOT one of the RFC 1918 private ranges?
- a) 10.0.0.0/8
- b) 172.16.0.0/12
- c) 192.168.0.0/16
- d) 169.254.0.0/16

**28.** PC-A is 192.168.1.10/24 and PC-B is 192.168.2.10/24. Both are plugged into the same switch, in the same VLAN, with no router. Can PC-A ping PC-B?
- a) Yes, because they share a switch
- b) No — they are on different IP networks, and traffic between networks needs a router
- c) Yes, because both addresses are private
- d) No, because switches always block ICMP

**29.** The IPv4 address written in hex as `C0A80001` is:
- a) 192.168.0.1
- b) 192.168.1.0
- c) 172.168.0.1
- d) 192.160.0.1

**30.** Which IPv6 feature lets a host build its own global address from the prefix advertised by the router, without any DHCP server?
- a) SLAAC
- b) APIPA
- c) NAT64
- d) RARP

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | Private 172 block is 172.16.0.0 – 172.31.255.255 only; 172.15, 172.32 and 11.x are public. |
| 2 | c | IPv6 = 128 bits (IPv4 = 32). |
| 3 | b | MAC = 48 bits (24-bit OUI + 24-bit device part). |
| 4 | b | Class B first octet is 128–191. |
| 5 | c | Class C default mask = /24 = 255.255.255.0. |
| 6 | a | Class D = multicast; Class E = experimental. |
| 7 | c | 127.0.0.0/8 is loopback; 127.0.0.1 tests the local TCP/IP stack. |
| 8 | b | 169.254.0.0/16 is APIPA, self-assigned when no DHCP reply arrives. |
| 9 | d | 192 = 11000000, 168 = 10101000, 1 = 00000001, 10 = 00001010. (a) has 172 in octet 2, (b) has 12 in octet 4, (c) has 160 in octet 1. |
| 10 | a | 10101100 = 128+32+8+4 = 172; 00010000 = 16; 00000101 = 5; 11111111 = 255. |
| 11 | b | 16 host bits → 2^16 − 2 = 65,534. |
| 12 | a | Class A is 0–127 in theory; 0 (this network) and 127 (loopback) are reserved, leaving 1–126. |
| 13 | c | A = 0, B = 10, C = 110, D = 1110, E = 1111. |
| 14 | c | 255.255.255.255 = limited broadcast on the local segment only. |
| 15 | b | NAT/PAT on the edge router swaps the private source for a public address. |
| 16 | a | ::1/128 is IPv6 loopback. |
| 17 | d | FE80::/10 = link-local. |
| 18 | b | FC00::/7 = unique local (FD00::/8 used in practice). |
| 19 | d | IPv6 has unicast, multicast, anycast; broadcast is replaced by multicast. |
| 20 | c | Leading zeros dropped and the three zero groups replaced by one `::`. (a) has `:::`, (b) uses `::` twice, (d) has only 6 groups. |
| 21 | d | `::` may appear only once, otherwise the number of zero groups is ambiguous. |
| 22 | a | NDP (Neighbor Solicitation/Advertisement, ICMPv6) replaces ARP. |
| 23 | b | IPv6 base header is fixed at 40 bytes; IPv4 is 20–60. |
| 24 | c | Global unicast is 2000::/3 (starts with 2 or 3). fe80 = link-local, fd = unique local, ff = multicast. |
| 25 | d | 10/8, 192.168/16 and 172.16/12 are private; 103.x.x.x is public space. |
| 26 | a | 32 bits → 2^32 ≈ 4.29 billion addresses. |
| 27 | d | 169.254.0.0/16 is APIPA / link-local, not an RFC 1918 private range. |
| 28 | b | Each PC sees the other as off-subnet and sends to a default gateway; with no router, the ping fails. |
| 29 | a | C0 = 192, A8 = 168, 00 = 0, 01 = 1. |
| 30 | a | SLAAC = Stateless Address Autoconfiguration using Router Advertisements. |

</details>
