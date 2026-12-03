# Computer Networks — MCQ Set 05: Devices, Ethernet/LAN, VLAN & STP, delays and switching

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which device separates broadcast domains?
- a) Hub
- b) Switch
- c) Router
- d) Repeater

**2.** How many links are needed to connect 6 nodes in a full mesh?
- a) 15
- b) 12
- c) 30
- d) 36

**3.** What is the transmission delay of a 1000-byte packet on a 1 Mbps link?
- a) 1 ms
- b) 0.8 ms
- c) 80 ms
- d) 8 ms

**4.** A hub operates at which OSI layer?
- a) Data Link
- b) Physical
- c) Network
- d) Transport

**5.** A switch decides where to forward a frame using:
- a) The destination MAC address and its MAC address (CAM) table
- b) The destination IP address and a routing table
- c) The TCP port number
- d) Nothing — it sends every frame out of every port

**6.** A 24-port switch has a PC on every port and no VLANs configured. How many collision domains and broadcast domains are there?
- a) 1 collision, 1 broadcast
- b) 1 collision, 24 broadcast
- c) 24 collision, 1 broadcast
- d) 24 collision, 24 broadcast

**7.** One switch (no VLANs) has three hubs connected to it, and each hub has 4 PCs. How many collision domains and broadcast domains are there?
- a) 12 collision, 1 broadcast
- b) 3 collision, 1 broadcast
- c) 3 collision, 3 broadcast
- d) 1 collision, 1 broadcast

**8.** Which device only regenerates and amplifies a signal to extend a cable run, without looking at addresses?
- a) Bridge
- b) Router
- c) Gateway
- d) Repeater

**9.** Which device connects networks that use entirely different protocols or architectures, translating between them, and can work up to the application layer?
- a) Gateway
- b) Hub
- c) Bridge
- d) Repeater

**10.** A bank branch wants IP cameras and Wi-Fi access points mounted on ceilings where there are no power outlets. Which switch should it buy?
- a) Unmanaged desktop switch
- b) Layer-3 switch without PoE
- c) PoE switch
- d) KVM switch

**11.** What is the main role of a wireless access point?
- a) Route traffic between ISPs
- b) Connect wireless clients to the wired LAN
- c) Assign public IP addresses
- d) Translate domain names to IP addresses

**12.** Why does Wi-Fi (802.11) use CSMA/CA instead of CSMA/CD?
- a) CSMA/CA gives a higher data rate
- b) Wi-Fi stations have no MAC address
- c) CSMA/CD works only over fibre
- d) A radio cannot reliably detect a collision while transmitting (and hidden stations exist), so it tries to avoid collisions instead

**13.** What is the main reason the wire pairs in UTP cable are twisted?
- a) To reduce crosstalk and electromagnetic interference
- b) To increase the cable's tensile strength
- c) To allow Power over Ethernet
- d) To make the cable easier to bend

**14.** What is the maximum segment length for 1000BASE-T over Cat5e/Cat6 cable?
- a) 185 m
- b) 500 m
- c) 100 m
- d) 2 km

**15.** Two PCs are connected directly with a copper cable. Their NICs do not support Auto-MDIX. Which cable is needed?
- a) Straight-through
- b) Crossover
- c) Rollover (console)
- d) Coaxial

**16.** In which topology does failure of the central device bring down the whole network, while a single cable fault affects only one node?
- a) Bus
- b) Ring
- c) Mesh
- d) Star

**17.** Ten devices are connected in a full mesh. How many ports does each device need, and how many links are there in total?
- a) 9 ports each, 45 links
- b) 10 ports each, 100 links
- c) 9 ports each, 90 links
- d) 10 ports each, 45 links

**18.** What is the maximum payload (MTU) of a standard Ethernet frame?
- a) 1518 bytes
- b) 1500 bytes
- c) 1024 bytes
- d) 9000 bytes

**19.** Configuring VLANs on a switch mainly:
- a) Increases the speed of each port
- b) Removes the need for any router
- c) Splits one physical switch into several separate broadcast domains
- d) Prevents Layer-2 loops

**20.** Which IEEE standard inserts a 4-byte tag carrying the VLAN ID into frames on trunk links?
- a) 802.3
- b) 802.11
- c) 802.1D
- d) 802.1Q

**21.** PCs in VLAN 10 and VLAN 20 on the same switch must talk to each other. What is required?
- a) A router or Layer-3 switch (inter-VLAN routing)
- b) A hub between the VLANs
- c) A crossover cable between two access ports
- d) A repeater

**22.** What is the main purpose of the Spanning Tree Protocol?
- a) Encrypt frames between switches
- b) Prevent Layer-2 loops and broadcast storms when redundant links exist
- c) Assign VLAN IDs automatically
- d) Load-balance traffic across routers

**23.** How is the STP root bridge chosen?
- a) Highest MAC address
- b) Most ports
- c) Lowest bridge ID (priority first, then MAC address)
- d) Fastest uplink

**24.** A signal travels 2000 km through a link at 2 × 10^8 m/s. What is the propagation delay?
- a) 1 ms
- b) 100 ms
- c) 0.1 ms
- d) 10 ms

**25.** Five 1500-byte packets arrive at the same instant at an empty router output link of 12 Mbps. What is the queuing delay of the fifth packet (time it waits before its own transmission starts)?
- a) 5 ms
- b) 4 ms
- c) 1 ms
- d) 12 ms

**26.** A 50 MB file takes 8 seconds to download over a 100 Mbps link (1 MB = 10^6 bytes). What is the actual throughput?
- a) 50 Mbps
- b) 100 Mbps
- c) 6.25 Mbps
- d) 400 Mbps

**27.** Which is a characteristic of circuit switching?
- a) Data is split into packets that are routed independently
- b) There is no connection-setup phase
- c) A dedicated path with reserved bandwidth is held for the whole call
- d) Each node stores and forwards whole packets

**28.** A 10,000-bit packet travels from Host A through one store-and-forward router to Host B. Both links are 1 Mbps. Ignoring propagation, processing and queuing delay, what is the end-to-end delay?
- a) 10 ms
- b) 5 ms
- c) 1 ms
- d) 20 ms

**29.** How does a bridge differ from a hub?
- a) A bridge only amplifies the signal
- b) A bridge filters and forwards frames between segments using MAC addresses
- c) A bridge routes packets using IP addresses
- d) A bridge works at the Network layer

**30.** Which medium is best for a multi-kilometre campus backbone that must be immune to electromagnetic interference?
- a) Cat6 UTP
- b) Coaxial cable
- c) Single-mode fibre
- d) Shielded twisted pair

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | Routers don't forward broadcasts, so each router interface is its own broadcast domain. |
| 2 | a | n(n − 1)/2 = 6 × 5 / 2 = 15. |
| 3 | d | 1000 × 8 = 8000 bits ÷ 1,000,000 bps = 0.008 s = 8 ms. |
| 4 | b | A hub is a multiport repeater — Physical layer. |
| 5 | a | Switches learn source MACs and forward by destination MAC; unknown destinations are flooded. |
| 6 | c | Each switch port = one collision domain (24); without VLANs or a router, one broadcast domain. |
| 7 | b | Each hub and its PCs share one collision domain (3 hubs → 3); the switch doesn't split broadcasts → 1. |
| 8 | d | Repeater = Layer 1 signal regeneration. |
| 9 | a | A gateway translates between dissimilar protocols/architectures, up to Layer 7. |
| 10 | c | Power over Ethernet delivers power and data on the same cable to cameras, APs and IP phones. |
| 11 | b | An AP bridges 802.11 clients onto the wired Ethernet LAN (Layer 2). |
| 12 | d | Collision detection is impractical on radio (own signal drowns others; hidden nodes), so 802.11 uses collision avoidance with backoff, ACKs and optional RTS/CTS. |
| 13 | a | Twisting cancels induced noise (EMI) and crosstalk between pairs. |
| 14 | c | Twisted-pair Ethernet (10BASE-T to 1000BASE-T) is limited to 100 m. 185 m and 500 m are old coax limits. |
| 15 | b | Like devices (PC–PC, switch–switch) need a crossover cable unless Auto-MDIX is present. |
| 16 | d | Star: hub/switch is a single point of failure; each node has its own cable. |
| 17 | a | Ports = n − 1 = 9; links = 10 × 9 / 2 = 45. |
| 18 | b | Payload 46–1500 bytes; 1518 is the whole frame (header + FCS); 9000 is a jumbo frame. |
| 19 | c | Each VLAN is its own broadcast domain. Loops are STP's job; VLANs still need routing to talk. |
| 20 | d | 802.1Q tagging (12-bit VLAN ID). 802.3 Ethernet, 802.11 Wi-Fi, 802.1D STP. |
| 21 | a | Different VLANs are different IP subnets; a Layer-3 device must route between them. |
| 22 | b | STP blocks redundant paths so frames can't loop forever. |
| 23 | c | Lowest bridge ID wins: priority (default 32768) compared first, then lowest MAC. |
| 24 | d | 2 × 10^6 m ÷ 2 × 10^8 m/s = 0.01 s = 10 ms. |
| 25 | b | Each packet takes 1500 × 8 / 12 × 10^6 = 1 ms to transmit. The 5th waits for 4 packets ahead → 4 ms. |
| 26 | a | 50 MB × 8 = 400 Mb ÷ 8 s = 50 Mbps (bandwidth is 100 Mbps, throughput is what was achieved). |
| 27 | c | Circuit switching (classic telephone) reserves an end-to-end path after a setup phase. |
| 28 | d | Store-and-forward: each link takes 10,000 / 10^6 = 10 ms; two links → 20 ms. |
| 29 | b | A bridge is Layer 2: learns MACs and filters traffic between segments; a hub just repeats bits. |
| 30 | c | Single-mode fibre carries light over many kilometres and is immune to EMI. Copper twisted pair is limited to 100 m. |

</details>
