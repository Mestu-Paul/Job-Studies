# Computer Networks — MCQ Set 03: Subnetting, CIDR & VLSM

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** What is the network address of 172.20.5.9/20?
- a) 172.20.5.0
- b) 172.20.0.0
- c) 172.20.16.0
- d) 172.16.0.0

**2.** How many usable host addresses does a /27 subnet provide?
- a) 32
- b) 62
- c) 30
- d) 14

**3.** What is the dotted-decimal subnet mask for /26?
- a) 255.255.255.192
- b) 255.255.255.224
- c) 255.255.255.128
- d) 255.255.255.240

**4.** How many usable hosts does a /29 subnet provide?
- a) 8
- b) 4
- c) 2
- d) 6

**5.** How many usable hosts does a /22 subnet provide?
- a) 1,024
- b) 1,022
- c) 510
- d) 2,046

**6.** How many IP addresses in total (including network and broadcast) does a /20 block contain?
- a) 4,094
- b) 2,048
- c) 4,096
- d) 1,024

**7.** What is the network address of the host 192.168.10.77/27?
- a) 192.168.10.64
- b) 192.168.10.72
- c) 192.168.10.96
- d) 192.168.10.32

**8.** What is the broadcast address of the subnet containing 10.1.1.130/25?
- a) 10.1.1.127
- b) 10.1.1.128
- c) 10.1.1.254
- d) 10.1.1.255

**9.** What is the broadcast address of the subnet containing 172.16.45.10/22?
- a) 172.16.45.255
- b) 172.16.44.255
- c) 172.16.47.255
- d) 172.16.63.255

**10.** A department needs at least 50 host addresses in one subnet. Which is the smallest prefix that works?
- a) /27
- b) /26
- c) /25
- d) /28

**11.** Each subnet must support at least 500 hosts. Which is the smallest prefix that works?
- a) /24
- b) /22
- c) /25
- d) /23

**12.** Using the usual 2^h − 2 rule, which mask is the most efficient for a point-to-point WAN link between two router interfaces?
- a) /30
- b) /29
- c) /28
- d) /32

**13.** 192.168.1.0/24 is divided into /27 subnets. How many subnets result, and how many usable hosts does each have?
- a) 4 subnets, 62 hosts each
- b) 16 subnets, 14 hosts each
- c) 8 subnets, 30 hosts each
- d) 8 subnets, 32 hosts each

**14.** 172.16.0.0/16 is divided into /24 subnets. Counting subnet zero and the all-ones subnet (usable on all modern routers), how many subnets result?
- a) 254
- b) 256
- c) 128
- d) 65,536

**15.** A /24 must be split into at least 6 equal subnets, keeping as many hosts per subnet as possible. Which mask should be used?
- a) 255.255.255.192
- b) 255.255.255.240
- c) 255.255.255.248
- d) 255.255.255.224

**16.** When 192.168.5.0/24 is subnetted with /26, the address 192.168.5.63 is:
- a) A usable host address
- b) A network address
- c) A broadcast address
- d) The first usable address of the second subnet

**17.** What is the last usable host address in 192.168.1.96/28?
- a) 192.168.1.110
- b) 192.168.1.111
- c) 192.168.1.112
- d) 192.168.1.126

**18.** What is the first usable host address in the subnet that 10.10.10.203/29 belongs to?
- a) 10.10.10.200
- b) 10.10.10.201
- c) 10.10.10.204
- d) 10.10.10.193

**19.** What is the dotted-decimal mask for /21?
- a) 255.255.240.0
- b) 255.255.252.0
- c) 255.255.254.0
- d) 255.255.248.0

**20.** What is the wildcard mask (used in ACLs and OSPF) for a /26 network?
- a) 0.0.0.63
- b) 0.0.0.64
- c) 0.0.0.192
- d) 0.0.0.31

**21.** Which single route summarises 192.168.0.0/24, 192.168.1.0/24, 192.168.2.0/24 and 192.168.3.0/24, and nothing else?
- a) 192.168.0.0/23
- b) 192.168.0.0/16
- c) 192.168.0.0/22
- d) 192.168.0.0/21

**22.** Are 10.0.5.10/22 and 10.0.6.20/22 in the same subnet?
- a) Yes, both are in 10.0.4.0/22
- b) No, because the third octets 5 and 6 differ
- c) Yes, both are in 10.0.0.0/22
- d) No, because 10.0.6.20 is a broadcast address

**23.** Using VLSM on 192.168.10.0/24, three LANs need 100, 50 and 20 hosts. Subnets are allocated largest first, starting from the lowest address. Which subnet does the 20-host LAN get?
- a) 192.168.10.128/27
- b) 192.168.10.160/27
- c) 192.168.10.96/27
- d) 192.168.10.192/27

**24.** The mask 255.255.255.240 written in CIDR notation is:
- a) /27
- b) /28
- c) /29
- d) /26

**25.** How many host bits are there in a /19 network?
- a) 19
- b) 11
- c) 13
- d) 12

**26.** A Class C network (default /24) is subnetted with mask 255.255.255.248. How many subnets are created, and how many usable hosts per subnet?
- a) 32 subnets, 6 hosts
- b) 8 subnets, 30 hosts
- c) 64 subnets, 2 hosts
- d) 16 subnets, 14 hosts

**27.** Which of these is a valid usable host address in 172.16.32.0/20?
- a) 172.16.31.255
- b) 172.16.48.1
- c) 172.16.47.255
- d) 172.16.40.0

**28.** A router's LAN interface (the default gateway) is 192.168.20.33/28. Which address can a PC on that LAN be given?
- a) 192.168.20.30
- b) 192.168.20.47
- c) 192.168.20.45
- d) 192.168.20.48

**29.** What is the main benefit of CIDR?
- a) It doubles the length of IPv4 addresses
- b) It drops classful boundaries, so blocks can use any prefix length and routes can be aggregated
- c) It removes the need for subnet masks
- d) It converts private addresses to public ones

**30.** How many /30 subnets fit inside one /26?
- a) 4
- b) 8
- c) 64
- d) 16

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | /20 → mask 255.255.240.0 → block 16 in the 3rd octet. 5 rounds down to 0 → 172.20.0.0. |
| 2 | c | 32 − 27 = 5 host bits → 2^5 − 2 = 30. |
| 3 | a | 26 = 24 + 2 bits → last octet 11000000 = 192. |
| 4 | d | 3 host bits → 2^3 − 2 = 6. |
| 5 | b | 10 host bits → 2^10 − 2 = 1,022. |
| 6 | c | 12 host bits → 2^12 = 4,096 addresses (4,094 usable — the trap). |
| 7 | a | /27 → block 32: 0, 32, 64, 96. 77 falls in 64–95 → network .64. |
| 8 | d | /25 → block 128. 130 is in 128–255 → broadcast .255. |
| 9 | c | /22 → mask 255.255.252.0, block 4 in 3rd octet: 44–47. Broadcast 172.16.47.255. |
| 10 | b | /26 gives 62 hosts ≥ 50; /27 gives only 30. |
| 11 | d | /23 gives 2^9 − 2 = 510 ≥ 500; /24 gives only 254. |
| 12 | a | /30 → 2^2 − 2 = 2 usable, exactly the two router interfaces. (/31 also works on modern routers but is outside the classic rule.) |
| 13 | c | Borrow 3 bits → 2^3 = 8 subnets; 5 host bits → 30 hosts. (d) forgets to subtract 2. |
| 14 | b | 24 − 16 = 8 borrowed bits → 2^8 = 256. (254 is the obsolete 2^n − 2 rule that discarded subnet zero and the all-ones subnet.) |
| 15 | d | Need 2^s ≥ 6 → s = 3 → /27 = 255.255.255.224 (8 subnets × 30 hosts). /26 makes only 4 subnets. |
| 16 | c | /26 subnets: 0–63, 64–127 … → .63 is the broadcast of the first subnet. |
| 17 | a | /28 → block 16: 96–111. Broadcast .111, last usable .110. |
| 18 | b | /29 → block 8: 200–207. Network .200, first usable .201. |
| 19 | d | 21 = 16 + 5 bits → third octet 11111000 = 248. |
| 20 | a | 255.255.255.255 − 255.255.255.192 = 0.0.0.63. |
| 21 | c | Four /24s starting at a multiple of 4 → borrow back 2 bits → /22 covers .0 – .3 exactly. /21 would also include .4 – .7. |
| 22 | a | /22 → block 4 in 3rd octet; 5 and 6 both round down to 4 → network 10.0.4.0 for both. |
| 23 | d | 100 hosts → /25 = .0–.127; 50 hosts → /26 = .128–.191; 20 hosts → /27 = .192–.223. |
| 24 | b | 240 = 11110000 → 24 + 4 = /28. |
| 25 | c | 32 − 19 = 13. |
| 26 | a | .248 = /29 → 5 borrowed bits → 32 subnets; 3 host bits → 6 hosts. |
| 27 | d | /20 → block 16: 172.16.32.0 – 172.16.47.255. 172.16.40.0 lies inside and is neither network nor broadcast. (a) and (b) are outside; (c) is the broadcast. |
| 28 | c | /28 → block 16: 32–47; usable .33 – .46. .45 is usable; .30 is another subnet, .47 is broadcast, .48 is the next network. |
| 29 | b | Classless Inter-Domain Routing: variable-length prefixes and route aggregation (supernetting). |
| 30 | d | 30 − 26 = 4 bits → 2^4 = 16 (64 addresses ÷ 4). |

</details>
