# Topic-Wise Syllabus — সব Govt IT Job-এর জন্য

কোনো একটা exam ধরে না, subject ধরে সাজানো। Bank, Petrobangla, power sector, BPSC, ministry সবখানে এই topic-গুলোই ঘুরেফিরে আসে।

- ⭐ = আগে শেষ করুন · 🧮 = হাতে calculation, trace বা code practice লাগবে
- Topic **শেষ** মানে 3টা কাজ: notes পড়া, MCQ দেওয়া, না দেখে কাগজে লিখতে বা solve করতে পারা। তারপর tick দিন।
- 📁 = repo-তে notes + MCQ আছে (`../BB-AD-ICT-2026/`, আর `content/` লেখা থাকলে `../content/`)। সেখানে list-এর সব topic নাও থাকতে পারে, তখন [textbook](03-Book-List.md) দেখুন।

**পড়ার order:** Programming → OOP → DSA → DBMS → OS → Networking → Data Communication → Security → Digital Logic → Architecture → Software Engineering → Web → Cloud → AI/Big Data → Fintech → Discrete/TOC/Compiler → Electronics। Math, English, Bangla, GK প্রতিদিন অল্প করে পাশাপাশি।

---

# Part A — Technical

## 1. Programming (C/C++) 📁 `07-Programming-OOP`

- [ ] Data types, size, type conversion
- [ ] ⭐🧮 Operators, precedence, `++`/`--`
- [ ] ⭐🧮 if-else, switch, loop, break/continue
- [ ] ⭐ Function, call by value, call by reference
- [ ] ⭐🧮 Recursion
- [ ] ⭐🧮 Array, 2D array, string
- [ ] ⭐🧮 Pointer, pointer arithmetic, pointer ও array
- [ ] Structure, union, enum
- [ ] Storage class: auto, static, extern, register
- [ ] Dynamic memory: malloc, calloc, realloc, free, memory leak
- [ ] File handling
- [ ] Preprocessor, macro
- [ ] ⭐🧮 Output prediction
- [ ] ⭐🧮 কাগজে program: prime, factorial, Fibonacci, GCD/LCM, palindrome, reverse, pattern, matrix, array-র common element
- [ ] Compiler, interpreter, assembler, linker, loader
- [ ] Python basics: list, tuple, dict, set, slicing

## 2. OOP (Java/C++) 📁 `content/07-OOP`

- [ ] ⭐ Class, object, constructor, destructor
- [ ] ⭐ Encapsulation, abstraction, inheritance, polymorphism
- [ ] ⭐ Access modifier: public, private, protected, default
- [ ] ⭐ Types of inheritance, diamond problem
- [ ] ⭐🧮 Overloading, overriding, method hiding
- [ ] Static ও dynamic binding, virtual function
- [ ] ⭐ Abstract class বনাম interface
- [ ] static, final, this, super
- [ ] Copy constructor, shallow ও deep copy, friend function, operator overloading
- [ ] Exception handling, checked ও unchecked
- [ ] Java: JVM, JRE, JDK, garbage collection, collections, String immutability
- [ ] Thread basics
- [ ] Generics, template
- [ ] ⭐ SOLID principles
- [ ] Design pattern: Singleton, Factory, Observer, Strategy, Adapter, MVC

## 3. Data Structures 📁 `03-Data-Structures-Algorithms`

- [ ] Array, address calculation 🧮
- [ ] Linked list: singly, doubly, circular
- [ ] ⭐🧮 Stack: infix, prefix, postfix
- [ ] ⭐ Queue, circular queue, deque, priority queue
- [ ] ⭐🧮 Binary tree, traversal, traversal থেকে tree বানানো
- [ ] ⭐🧮 BST: insert, delete, search
- [ ] 🧮 AVL tree, rotation; Red-Black tree-র basic
- [ ] B-tree, B+ tree
- [ ] ⭐🧮 Heap: min, max, heapify
- [ ] ⭐🧮 Hashing: chaining, linear/quadratic probing, double hashing, load factor
- [ ] Graph representation: adjacency matrix, list
- [ ] Trie, disjoint set

## 4. Algorithms 📁 `03-Data-Structures-Algorithms`

- [ ] ⭐🧮 Time ও space complexity, Big-O, Ω, Θ
- [ ] 🧮 Recurrence, Master theorem
- [ ] ⭐🧮 Linear search, binary search
- [ ] ⭐🧮 Sorting: bubble, selection, insertion, merge, quick, heap, counting, radix; stable ও in-place
- [ ] ⭐🧮 BFS, DFS
- [ ] ⭐🧮 MST: Kruskal, Prim
- [ ] ⭐🧮 Shortest path: Dijkstra, Bellman-Ford, Floyd-Warshall
- [ ] Topological sort
- [ ] Divide and conquer, greedy, dynamic programming, backtracking, branch and bound
- [ ] 🧮 Knapsack, LCS, matrix chain, coin change
- [ ] 🧮 Huffman coding
- [ ] P, NP, NP-complete, NP-hard
- [ ] String matching: naive, KMP

## 5. DBMS & SQL 📁 `06-DBMS-SQL`

- [ ] DBMS বনাম file system, three-schema architecture, data independence
- [ ] ⭐ Keys: super, candidate, primary, alternate, foreign, composite
- [ ] ⭐🧮 ER diagram, cardinality, weak entity, ER থেকে table
- [ ] 🧮 Relational algebra
- [ ] ⭐🧮 Functional dependency, closure, candidate key বের করা
- [ ] ⭐🧮 Normalization: 1NF, 2NF, 3NF, BCNF, 4NF, 5NF; lossless decomposition
- [ ] ⭐ DDL, DML, DCL, TCL; DELETE, TRUNCATE, DROP
- [ ] ⭐🧮 SELECT, WHERE, ORDER BY, LIKE, BETWEEN, NULL
- [ ] ⭐🧮 Aggregate, GROUP BY, HAVING
- [ ] ⭐🧮 JOIN: inner, left, right, full, self, cross
- [ ] ⭐🧮 Subquery, correlated subquery, EXISTS, nth highest salary
- [ ] UNION, INTERSECT, EXCEPT; constraints
- [ ] View, stored procedure, function, trigger, cursor
- [ ] Indexing: clustered, non-clustered, B+ tree, hash
- [ ] ⭐ Transaction, ACID, transaction states
- [ ] 🧮 Schedule, serializability, precedence graph
- [ ] Locking, 2PL, deadlock, timestamp, isolation levels
- [ ] Recovery: log, checkpoint, undo/redo
- [ ] Distributed database, replication, sharding
- [ ] NoSQL types, CAP theorem
- [ ] Data warehouse, OLTP বনাম OLAP, ETL, star ও snowflake schema
- [ ] Query optimization, backup ও restore

## 6. Operating System 📁 `content/04-Operating-System-Linux`

- [ ] OS types, kernel types, system call, booting, BIOS/UEFI
- [ ] ⭐ Process, process state, PCB, context switch
- [ ] ⭐ Process বনাম thread, user ও kernel thread
- [ ] 🧮 fork()
- [ ] IPC: pipe, shared memory, message queue
- [ ] ⭐🧮 CPU scheduling: FCFS, SJF, SRTF, Round Robin, Priority, MLFQ
- [ ] ⭐ Critical section, race condition, mutex, semaphore, monitor
- [ ] Classic problems: producer-consumer, readers-writers, dining philosophers
- [ ] ⭐ Deadlock: 4 conditions, prevention, avoidance, detection, recovery
- [ ] ⭐🧮 Banker's algorithm
- [ ] 🧮 Memory allocation: first, best, worst fit; fragmentation
- [ ] ⭐🧮 Paging, segmentation, page table, TLB, EAT
- [ ] ⭐🧮 Page replacement: FIFO, LRU, Optimal, Belady's anomaly
- [ ] Virtual memory, demand paging, thrashing
- [ ] 🧮 Disk scheduling: FCFS, SSTF, SCAN, C-SCAN, LOOK
- [ ] File system: FAT, NTFS, ext4, inode, allocation methods
- [ ] Spooling, buffering, interrupt, DMA

## 7. Linux & System Administration 📁 `content/04-Operating-System-Linux`

- [ ] Directory structure, important files
- [ ] ⭐ File command: ls, cp, mv, rm, find, grep, cat, tail
- [ ] ⭐🧮 Permission: chmod, chown, umask
- [ ] User ও group management
- [ ] Process: ps, top, kill, nice, systemctl
- [ ] Network: ip, ping, ss/netstat, traceroute, nslookup/dig, ssh, scp
- [ ] Pipe, redirection, cron, package manager
- [ ] Shell script basics
- [ ] Windows: ipconfig, Active Directory, Group Policy, domain বনাম workgroup

## 8. Computer Networking 📁 `01-Computer-Networks`

- [ ] LAN, MAN, WAN, topology
- [ ] ⭐ OSI ও TCP/IP model, প্রতি layer-এর protocol, device, PDU
- [ ] Device: hub, switch, router, bridge, gateway, repeater; collision ও broadcast domain
- [ ] ⭐ MAC address, IP address, port number
- [ ] ⭐ IPv4 class, private, public, special address
- [ ] ⭐🧮 Subnetting, CIDR
- [ ] ⭐🧮 VLSM, supernetting, wildcard mask
- [ ] IPv6: format, types, transition
- [ ] 🧮 IPv4 header, fragmentation, MTU
- [ ] ⭐ TCP বনাম UDP, 3-way handshake, connection termination, header
- [ ] Flow control, congestion control
- [ ] ⭐ ARP, RARP, ICMP, DHCP, DNS, NAT/PAT
- [ ] ⭐ HTTP/HTTPS, FTP, SMTP, POP3, IMAP, SNMP, Telnet, SSH, NTP
- [ ] ⭐ Routing: static, dynamic, distance vector, link state
- [ ] ⭐ RIP, OSPF, EIGRP, BGP
- [ ] Switching, VLAN, trunking, STP
- [ ] ACL, QoS, MPLS
- [ ] 🧮 Delay: transmission, propagation, processing, queuing; throughput
- [ ] Ethernet, CSMA/CD, CSMA/CA
- [ ] Wi-Fi standards, SSID, channel
- [ ] Network design diagram
- [ ] Troubleshooting, Wireshark, tcpdump, nmap

## 9. Data Communication 📁 `12-Data-Communication`

- [ ] Analog ও digital signal, simplex, half ও full duplex
- [ ] Serial, parallel, synchronous, asynchronous
- [ ] ⭐ Transmission media: twisted pair, coaxial, fiber, wireless
- [ ] Attenuation, distortion, noise, SNR, decibel 🧮
- [ ] ⭐🧮 Bandwidth, bit rate, baud rate, Nyquist, Shannon
- [ ] 🧮 Line coding: NRZ, RZ, Manchester
- [ ] 🧮 PCM, sampling, quantization
- [ ] Modulation: AM, FM, PM, ASK, FSK, PSK, QAM
- [ ] Multiplexing: FDM, TDM, WDM, CDM
- [ ] Switching: circuit, packet, message
- [ ] ⭐🧮 Error detection ও correction: parity, checksum, CRC, Hamming code
- [ ] 🧮 Stop-and-wait, Go-Back-N, Selective Repeat
- [ ] Mobile: 2G থেকে 5G, satellite, Bluetooth, NFC, RFID

## 10. Cyber Security 📁 `02-Computer-Security`

- [ ] ⭐ CIA triad, authentication, authorization, accounting, non-repudiation
- [ ] Threat, vulnerability, risk, control
- [ ] Access control: DAC, MAC, RBAC; MFA; zero trust
- [ ] 🧮 Classical cipher: Caesar, Vigenere, Playfair
- [ ] ⭐ Symmetric: DES, 3DES, AES; block ও stream cipher, modes
- [ ] ⭐🧮 Asymmetric: RSA, ECC
- [ ] ⭐🧮 Diffie-Hellman ও man-in-the-middle
- [ ] ⭐ Hashing: MD5, SHA; salt, HMAC
- [ ] ⭐ Digital signature, certificate, PKI, CA
- [ ] SSL/TLS, IPsec, SSH, PGP, Kerberos
- [ ] ⭐ Malware: virus, worm, trojan, ransomware, spyware, rootkit
- [ ] ⭐ Attack: phishing, DoS/DDoS, spoofing, sniffing, brute force, replay, zero-day
- [ ] ⭐ Web attack: SQL injection, XSS, CSRF; OWASP Top 10
- [ ] ⭐ Firewall types, DMZ, IDS/IPS, VPN, honeypot, proxy
- [ ] Wi-Fi security: WEP, WPA, WPA2, WPA3
- [ ] Secure programming: input validation, least privilege, buffer overflow
- [ ] Vulnerability assessment, penetration testing, SIEM, SOC, incident response
- [ ] ISO 27001, PCI DSS
- [ ] Bangladesh-এর cyber security আইন, BGD e-GOV CIRT (এখনকার version দেখে নিন)

## 11. Digital Logic 📁 `05-Digital-Logic-Architecture`

- [ ] ⭐🧮 Number system conversion ও arithmetic
- [ ] ⭐🧮 1's ও 2's complement, overflow
- [ ] 🧮 BCD, Excess-3, Gray code, ASCII, parity
- [ ] ⭐ Logic gate, universal gate
- [ ] ⭐🧮 Boolean algebra, De Morgan, SOP, POS
- [ ] ⭐🧮 K-map, don't care
- [ ] 🧮 Adder, subtractor, comparator
- [ ] ⭐🧮 Multiplexer, demultiplexer, encoder, decoder
- [ ] ⭐ Latch, flip-flop: SR, JK, D, T; excitation table
- [ ] 🧮 Register, shift register, counter
- [ ] State diagram, Mealy ও Moore
- [ ] ADC, DAC, PLA, PAL, FPGA

## 12. Computer Architecture & Microprocessor 📁 `05-Digital-Logic-Architecture`

- [ ] Computer generation, types, input/output device, printer
- [ ] ⭐ CPU, ALU, control unit, register, bus
- [ ] ⭐ Von Neumann বনাম Harvard, RISC বনাম CISC
- [ ] Instruction cycle, format, addressing mode
- [ ] 🧮 IEEE 754 floating point
- [ ] ⭐ Memory hierarchy: RAM, ROM, SRAM, DRAM, flash
- [ ] ⭐🧮 Cache: mapping, hit ratio, average access time, write policy
- [ ] ⭐🧮 Pipelining, speedup, hazard
- [ ] 🧮 CPI, MIPS, Amdahl's law
- [ ] Interrupt, DMA, memory-mapped I/O
- [ ] Flynn's taxonomy, multicore, GPU
- [ ] 8085 ও 8086: architecture, register, segment, pin, basic assembly

## 13. Software Engineering 📁 `content/13-Software-Engineering`

- [ ] ⭐ SDLC phases
- [ ] ⭐ Model: waterfall, V, incremental, prototype, spiral, RAD
- [ ] ⭐ Agile, Scrum, Kanban, XP
- [ ] Requirement: functional, non-functional, SRS, feasibility
- [ ] DFD, context diagram 🧮
- [ ] ⭐🧮 UML: use case, class, sequence, activity, state
- [ ] ⭐ Cohesion, coupling
- [ ] ⭐ Testing level: unit, integration, system, acceptance, alpha, beta
- [ ] ⭐🧮 Black-box ও white-box, boundary value, equivalence class, test case লেখা
- [ ] 🧮 Cyclomatic complexity
- [ ] Verification বনাম validation, QA বনাম QC
- [ ] Maintenance types
- [ ] 🧮 COCOMO, function point, LOC
- [ ] 🧮 PERT, CPM, Gantt chart; risk management
- [ ] CMMI, ISO quality
- [ ] Git, CI/CD, DevOps

## 14. Web Technology 📁 `11-Web-Technology`

- [ ] HTML, CSS, JavaScript basics
- [ ] ⭐ Client-server, 2-tier, 3-tier, n-tier
- [ ] ⭐ HTTP method, status code, header
- [ ] ⭐ Cookie, session, token, JWT, OAuth
- [ ] GET বনাম POST
- [ ] ⭐ REST, SOAP, GraphQL, gRPC, WebSocket
- [ ] JSON বনাম XML, AJAX
- [ ] MVC, monolith বনাম microservices
- [ ] Web server, application server, reverse proxy, CDN, caching
- [ ] URL, domain, hosting, search engine, SEO
- [ ] PHP, ASP.NET, Node basics

## 15. Cloud, Data Centre & Virtualization 📁 `09-Cloud-DataCenter`

- [ ] ⭐ IaaS, PaaS, SaaS
- [ ] ⭐ Public, private, hybrid, community cloud
- [ ] ⭐ Virtualization, hypervisor Type 1 ও 2
- [ ] ⭐ VM বনাম container, Docker, Kubernetes
- [ ] ⭐🧮 RAID 0, 1, 5, 6, 10
- [ ] DAS, NAS, SAN, object storage
- [ ] ⭐ Backup: full, incremental, differential; 3-2-1 rule
- [ ] ⭐ RPO, RTO, hot/warm/cold site, BCP
- [ ] 🧮 Availability, MTBF, MTTR
- [ ] Load balancing, clustering, high availability, scaling
- [ ] Data centre tier, cooling, UPS, PUE
- [ ] Ansible, Terraform, monitoring tool

## 16. AI, ML, Big Data & Emerging Tech 📁 `08-AI-ML-BigData`

- [ ] ⭐ AI, ML, deep learning-এর পার্থক্য
- [ ] ⭐ Supervised, unsupervised, reinforcement learning
- [ ] Regression, decision tree, KNN, SVM, Naive Bayes, K-means, random forest
- [ ] Overfitting, underfitting, cross validation
- [ ] ⭐🧮 Confusion matrix, precision, recall, F1
- [ ] Neural network, activation function, CNN, RNN
- [ ] ⭐ Transformer, LLM, prompt, RAG, hallucination, vector DB, MCP
- [ ] 🧮 Search: BFS, DFS, A*, minimax
- [ ] ⭐ Big Data-র V গুলো, Hadoop, MapReduce, Spark, Kafka
- [ ] Data mining, association rule
- [ ] ⭐ IoT, edge computing, AR/VR, quantum computing, robotics
- [ ] ⭐ Short note: banking ও cyber security-তে AI

## 17. Fintech, Payment Systems & CBDC (repo-তে নেই)

- [ ] ⭐ Fintech, digital banking, core banking system
- [ ] ⭐ BACH, BEFTN, NPSB, RTGS
- [ ] ⭐ MFS, agent banking, Bangla QR, PSP, PSO
- [ ] ATM, POS, card, EMV, NFC, tokenization
- [ ] SWIFT, ISO 20022, ISO 8583
- [ ] ⭐ CBDC: retail, wholesale, সুবিধা ও ঝুঁকি
- [ ] ⭐ Blockchain, consensus, smart contract, cryptocurrency বনাম CBDC
- [ ] Open banking, API, e-KYC, AML, fraud detection, RegTech
- [ ] Payment security, Bangladesh Bank heist-এর শিক্ষা

## 18. Discrete Math, TOC, Compiler & Numerical 📁 `14-Discrete-TOC-Compiler-Numerical`

- [ ] 🧮 Logic, truth table, quantifier
- [ ] 🧮 Set, relation, function
- [ ] 🧮 Counting, permutation, combination, pigeonhole
- [ ] Graph theory: Euler, Hamiltonian, coloring, planar
- [ ] 🧮 DFA, NFA, regular expression
- [ ] CFG, PDA, Turing machine, Chomsky hierarchy
- [ ] ⭐ Compiler phases
- [ ] 🧮 Parse tree, ambiguity, FIRST ও FOLLOW, LL, LR
- [ ] Numerical: bisection, Newton-Raphson, trapezoidal, Simpson

## 19. Electronics & Electrical 📁 `13-Electronics-Electrical`

- [ ] ⭐🧮 Ohm's law, KCL, KVL, series ও parallel
- [ ] Resistor, capacitor, inductor, color code
- [ ] 🧮 AC: RMS, frequency, impedance, power factor
- [ ] ⭐ Semiconductor, P ও N type, PN junction
- [ ] ⭐ Diode, Zener, LED, rectifier
- [ ] ⭐ BJT, FET, MOSFET
- [ ] Op-amp, transformer, UPS, IPS, earthing

---

# Part B — General

## 20. Math & IQ 📁 `15-Math-Aptitude`

- [ ] ⭐ Percentage
- [ ] ⭐ Profit, loss, discount
- [ ] ⭐ Simple ও compound interest
- [ ] ⭐ Ratio, proportion, partnership, mixture
- [ ] ⭐ Average, age
- [ ] ⭐ Work and time, pipe and cistern
- [ ] ⭐ Speed, distance, train, boat
- [ ] Number, LCM, GCD, fraction
- [ ] ⭐ Algebra: সূত্র, equation, inequality, index, logarithm
- [ ] Series, AP, GP
- [ ] Set, Venn diagram
- [ ] Geometry: angle, triangle, circle, area, volume
- [ ] Trigonometry basics
- [ ] Permutation, combination, probability
- [ ] ⭐ IQ: number series, analogy, coding, clock, calendar, direction, blood relation, data sufficiency

## 21. Statistics (repo-তে নেই)

- [ ] Data types, frequency table, graph
- [ ] ⭐🧮 Mean, median, mode, GM, HM
- [ ] ⭐🧮 Range, quartile, variance, standard deviation, CV
- [ ] Skewness, kurtosis
- [ ] ⭐🧮 Correlation, regression
- [ ] 🧮 Probability, conditional, Bayes
- [ ] 🧮 Binomial, Poisson, normal distribution
- [ ] Sampling, hypothesis testing-এর basic

## 22. English (repo-তে নেই)

- [ ] ⭐ Parts of speech, tense, subject-verb agreement
- [ ] ⭐ Preposition, article, conditional
- [ ] Voice, narration, transformation
- [ ] ⭐ Sentence correction
- [ ] ⭐ Synonym, antonym, analogy, one-word substitution
- [ ] Idiom, phrase, spelling
- [ ] Reading comprehension
- [ ] ⭐ Focus writing, essay, letter, application
- [ ] ⭐ Translation: Bangla → English, English → Bangla
- [ ] English literature (BPSC)

## 23. বাংলা (repo-তে নেই)

- [ ] ধ্বনি, বর্ণ, উচ্চারণ
- [ ] ⭐ সন্ধি, সমাস, কারক ও বিভক্তি
- [ ] উপসর্গ, প্রত্যয়, শব্দের উৎস
- [ ] ⭐ বানান ও বাক্য শুদ্ধি
- [ ] ⭐ সমার্থক, বিপরীত শব্দ, এক কথায় প্রকাশ, বাগধারা
- [ ] প্রাচীন ও মধ্যযুগ: চর্যাপদ, মঙ্গলকাব্য, বৈষ্ণব পদাবলি
- [ ] ⭐ আধুনিক যুগ: রবীন্দ্রনাথ, নজরুল, বঙ্কিম, শরৎচন্দ্র, জীবনানন্দ ও অন্যান্য
- [ ] মুক্তিযুদ্ধভিত্তিক সাহিত্য, ছদ্মনাম, পত্রিকা
- [ ] ⭐ Focus writing, রচনা, সারাংশ, ভাবসম্প্রসারণ

## 24. General Knowledge 📁 `16-General-Knowledge`

- [ ] ⭐ ভাষা আন্দোলন থেকে মুক্তিযুদ্ধ
- [ ] ⭐ Constitution, government structure
- [ ] Bangladesh-এর geography, river, district, GI product, heritage
- [ ] ⭐ Economy: budget, GDP, export, remittance
- [ ] ⭐ Bangladesh Bank, monetary policy, banking terms
- [ ] Energy ও power sector (Petrobangla ও power job-এর জন্য)
- [ ] ⭐ Bangladesh-এর ICT: a2i, BCC, BTRC, satellite, submarine cable, e-governance
- [ ] International organisation: UN, IMF, World Bank, ADB, SAARC, BRICS
- [ ] World geography, capital, currency
- [ ] ⭐ Current affairs: award, sports, summit, appointment
- [ ] Daily science

---

## Progress

| # | Subject | শুরু | শেষ | Revision 1 | Revision 2 | দুর্বল topic |
|---|---|---|---|---|---|---|
| 1 | Programming | | | | | |
| 2 | OOP | | | | | |
| 3 | Data Structures | | | | | |
| 4 | Algorithms | | | | | |
| 5 | DBMS & SQL | | | | | |
| 6 | Operating System | | | | | |
| 7 | Linux & System Administration | | | | | |
| 8 | Computer Networking | | | | | |
| 9 | Data Communication | | | | | |
| 10 | Cyber Security | | | | | |
| 11 | Digital Logic | | | | | |
| 12 | Computer Architecture & Microprocessor | | | | | |
| 13 | Software Engineering | | | | | |
| 14 | Web Technology | | | | | |
| 15 | Cloud, Data Centre & Virtualization | | | | | |
| 16 | AI, ML, Big Data & Emerging Tech | | | | | |
| 17 | Fintech, Payment Systems & CBDC | | | | | |
| 18 | Discrete Math, TOC, Compiler & Numerical | | | | | |
| 19 | Electronics & Electrical | | | | | |
| 20 | Math & IQ | | | | | |
| 21 | Statistics | | | | | |
| 22 | English | | | | | |
| 23 | বাংলা | | | | | |
| 24 | General Knowledge | | | | | |
