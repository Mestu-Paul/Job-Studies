# Computer Networks — MCQ Set 01: OSI/TCP-IP models, TCP vs UDP, port numbers

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which OSI layer is responsible for process-to-process (end-to-end) delivery using port numbers?
- a) Network
- b) Transport
- c) Data Link
- d) Session

**2.** A mail server relays a message to another mail server using SMTP. Which destination port does it normally connect to?
- a) 21
- b) 23
- c) 110
- d) 25

**3.** Encryption, compression and character-code translation are functions of which OSI layer?
- a) Application
- b) Session
- c) Presentation
- d) Transport

**4.** Which of these normally runs over UDP?
- a) A DNS name query
- b) An HTTP page request
- c) An FTP file transfer
- d) An SMTP mail relay

**5.** Path determination (routing) between different networks takes place at which OSI layer?
- a) Data Link
- b) Transport
- c) Network
- d) Physical

**6.** The protocol data unit (PDU) at the Data Link layer is called a:
- a) Frame
- b) Packet
- c) Segment
- d) Bit

**7.** Dialog control, and inserting synchronisation checkpoints so that an interrupted long transfer can resume, is the job of the:
- a) Session layer
- b) Transport layer
- c) Network layer
- d) Presentation layer

**8.** Flow control and error control are both provided at which two OSI layers?
- a) Network and Transport
- b) Data Link and Transport
- c) Physical and Data Link
- d) Session and Presentation

**9.** In the 4-layer TCP/IP model, the OSI Network layer corresponds to the:
- a) Network Access layer
- b) Transport layer
- c) Application layer
- d) Internet layer

**10.** Which TCP/IP layer covers the work of the OSI Application, Presentation and Session layers?
- a) Application
- b) Transport
- c) Internet
- d) Network Access

**11.** What is the size of a UDP header?
- a) 16 bytes
- b) 20 bytes
- c) 8 bytes
- d) 32 bytes

**12.** What is the minimum size of a TCP header (no options)?
- a) 8 bytes
- b) 20 bytes
- c) 40 bytes
- d) 60 bytes

**13.** Which statement about UDP is TRUE?
- a) It guarantees in-order delivery
- b) It sets up a connection with a 3-way handshake
- c) It is connectionless and does not retransmit lost datagrams
- d) It numbers every byte with a sequence number

**14.** What is the correct order of the TCP 3-way handshake?
- a) SYN → ACK → SYN-ACK
- b) SYN → SYN-ACK → ACK
- c) SYN-ACK → SYN → ACK
- d) ACK → SYN → FIN

**15.** Which TCP flag immediately aborts a connection without the normal closing exchange?
- a) FIN
- b) PSH
- c) URG
- d) RST

**16.** An nmap SYN (half-open) scan sends a SYN to TCP port 22 and receives a SYN-ACK. What does the scanner conclude, and what does it send next?
- a) Port closed; it sends FIN
- b) Port open; it sends RST instead of completing the handshake
- c) Port filtered; it sends ACK
- d) Port open; it sends ACK and opens an SSH session

**17.** During a SYN scan, the target answers a SYN with RST-ACK. The port is:
- a) Open
- b) Filtered by a firewall
- c) Closed
- d) Open but rate-limited

**18.** Which application is best suited to UDP rather than TCP?
- a) Downloading a software installer
- b) A live VoIP call
- c) Sending an email
- d) Logging in to internet banking

**19.** An administrator must allow encrypted remote command-line logins to Linux servers through the firewall. Which port should be opened?
- a) 22
- b) 23
- c) 21
- d) 3389

**20.** What is the default port of Microsoft Remote Desktop Protocol (RDP)?
- a) 22
- b) 5900
- c) 3389
- d) 445

**21.** What is the default port for unencrypted IMAP?
- a) 110
- b) 143
- c) 993
- d) 25

**22.** DHCP uses which transport and ports?
- a) TCP 67 and 68
- b) UDP 53
- c) TCP 20 and 21
- d) UDP 67 (server) and 68 (client)

**23.** An SNMP agent running on a switch listens for the manager's Get/Set requests on:
- a) UDP 161
- b) TCP 161
- c) UDP 162
- d) TCP 179

**24.** Port 587 is mainly used for:
- a) POP3 over TLS
- b) SMTP mail submission from email clients
- c) IMAP over TLS
- d) LDAP over TLS

**25.** Ports 0–1023 are known as:
- a) Dynamic (private) ports
- b) Registered ports
- c) Ephemeral ports
- d) Well-known ports

**26.** In active-mode FTP, what travels over port 20?
- a) Login commands such as USER and PASS
- b) The server's welcome banner
- c) DNS lookups for the server name
- d) The actual file data

**27.** A branch firewall permits outbound traffic only to TCP 80 and TCP 443 (nothing else). Which of these connections will still succeed?
- a) A mail client sending directly to a mail server on port 25
- b) `ssh admin@10.1.1.1`
- c) Opening `https://203.0.113.10` in a browser
- d) `telnet 10.1.1.1`

**28.** When data moves down the stack at the sender, what is the correct order of PDUs?
- a) Data → Segment → Packet → Frame → Bits
- b) Data → Packet → Segment → Frame → Bits
- c) Data → Frame → Packet → Segment → Bits
- d) Bits → Frame → Packet → Segment → Data

**29.** Which TCP mechanism stops a fast sender from overflowing a slow receiver's buffer?
- a) Congestion window
- b) Header checksum
- c) Time to live (TTL)
- d) Receiver-advertised window (flow control)

**30.** `netstat -n` on a PC shows this line:

```
TCP    192.168.1.10:52344    203.0.113.25:443    ESTABLISHED
```

What does it tell you?
- a) The PC is running a web server on port 443
- b) The connection uses UDP
- c) The connection is half-open
- d) The PC is a client, using ephemeral port 52344, connected to a remote HTTPS server

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Transport uses port numbers to reach a specific process; Network only gets the packet to the host. |
| 2 | d | SMTP relay = TCP 25. 21 FTP, 23 Telnet, 110 POP3. |
| 3 | c | Presentation = encryption, compression, translation. |
| 4 | a | DNS queries use UDP 53 (TCP only for zone transfers / large replies). HTTP, FTP, SMTP use TCP. |
| 5 | c | Routing and logical (IP) addressing are Network-layer jobs. |
| 6 | a | Data Link PDU = frame. Packet = Network, segment = Transport, bit = Physical. |
| 7 | a | Session layer: dialog control, session setup/teardown, synchronisation points. |
| 8 | b | Data Link (hop-to-hop) and Transport (end-to-end) both do flow and error control. |
| 9 | d | TCP/IP Internet layer = OSI Network layer (IP, ICMP). |
| 10 | a | TCP/IP Application layer merges OSI layers 5, 6 and 7. |
| 11 | c | UDP header is fixed 8 bytes: source port, destination port, length, checksum. |
| 12 | b | TCP header is 20 bytes minimum, up to 60 with options. |
| 13 | c | UDP is connectionless, best-effort, no ACKs, no retransmission, no ordering. |
| 14 | b | Client SYN → server SYN-ACK → client ACK. |
| 15 | d | RST resets/aborts. FIN is the graceful close. |
| 16 | b | SYN-ACK = open. A half-open scan replies RST so the connection is never completed. |
| 17 | c | RST in reply to SYN = closed. No reply (or ICMP unreachable) = filtered. |
| 18 | b | Real-time voice prefers low delay over retransmission; a late packet is useless. Downloads, email and banking need reliability (TCP). |
| 19 | a | SSH = TCP 22. 23 Telnet (plaintext), 21 FTP, 3389 RDP (not a Linux CLI login). |
| 20 | c | RDP = TCP 3389. 5900 VNC, 445 SMB, 22 SSH. |
| 21 | b | IMAP 143; IMAPS 993; POP3 110; SMTP 25. |
| 22 | d | DHCP: UDP 67 server, UDP 68 client. |
| 23 | a | Agent receives requests on UDP 161; traps are sent to the manager on UDP 162. |
| 24 | b | 587 = SMTP submission (client → server, usually STARTTLS). POP3S 995, IMAPS 993, LDAPS 636. |
| 25 | d | 0–1023 well-known; 1024–49151 registered; 49152–65535 dynamic/ephemeral. |
| 26 | d | Port 21 = control channel (commands, banner); port 20 = data channel in active mode. |
| 27 | c | HTTPS is TCP 443 and the URL uses an IP, so no DNS lookup is needed. SMTP 25, SSH 22 and Telnet 23 are blocked. |
| 28 | a | Application data → Transport segment → Network packet → Data Link frame → Physical bits. |
| 29 | d | Flow control uses the receive window the receiver advertises. The congestion window protects the network, not the receiver. |
| 30 | d | Local high port to remote :443 = this PC is the client of an HTTPS server; netstat shows TCP and the state is fully ESTABLISHED. |

</details>
