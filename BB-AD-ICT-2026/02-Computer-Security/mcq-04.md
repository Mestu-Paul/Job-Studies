# Computer Security — MCQ Set 04: Firewalls, IDS/IPS, VPN, Wi-Fi, tools, SSH & banking security

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** A stateless packet-filtering firewall makes its decisions based on:
- a) Source/destination IP address, port and protocol of each individual packet
- b) The full content of HTTP requests
- c) The user's Active Directory group
- d) The state of TCP sessions held in a connection table

**2.** Which firewall keeps a connection table and automatically allows return traffic for sessions started from the inside?
- a) Stateless packet filter
- b) Layer-2 switch
- c) Stateful inspection firewall
- d) Router with only static routes

**3.** Which firewall works at the application layer, terminates the client's connection and can inspect individual HTTP or FTP commands?
- a) Packet filter
- b) Proxy (application-level gateway)
- c) Stateful inspection firewall
- d) Layer-2 switch ACL

**4.** Which feature distinguishes a Next-Generation Firewall (NGFW) from a traditional stateful firewall?
- a) Filtering on IP addresses
- b) Filtering on port numbers
- c) An implicit deny rule at the end
- d) Application awareness with deep packet inspection and an integrated IPS

Questions 5 and 6 refer to this access list, applied to traffic coming in from the Internet:

```
10 permit tcp any host 10.0.0.10 eq 443
20 deny   tcp any host 10.0.0.10
30 permit ip  any any
```

**5.** A TCP packet from 203.0.113.5 to 10.0.0.10, destination port 22, arrives. What happens?
- a) Permitted by rule 10
- b) Denied by rule 20
- c) Permitted by rule 30
- d) Denied by the implicit deny

**6.** A UDP packet from 203.0.113.5 to 10.0.0.10, destination port 53, arrives. What happens?
- a) Denied by rule 20
- b) Permitted by rule 10
- c) Permitted by rule 30
- d) Denied by the implicit deny

**7.** A bank wants its public website reachable from the Internet but isolated from the core banking LAN. The web server should be placed in the:
- a) DMZ (screened subnet)
- b) Internal LAN, next to the database server
- c) Outside the firewall with no protection
- d) Management VLAN

**8.** What is the main difference between an IDS and an IPS?
- a) An IDS sits inline and blocks; an IPS only monitors
- b) An IDS works only on hosts, an IPS only on networks
- c) An IPS cannot use attack signatures
- d) An IPS sits inline and can block traffic; an IDS monitors a copy of traffic and alerts

**9.** During a real intrusion, the IDS raises no alert at all. This is a:
- a) False positive
- b) False negative
- c) True positive
- d) True negative

**10.** WEP uses a 24-bit initialization vector (IV). How many distinct IV values exist, which is why IVs repeat quickly on a busy network?
- a) 24
- b) 65,536
- c) 16,777,216
- d) 4,294,967,296

**11.** A decoy server holding fake data, with no production use, deployed to lure attackers and study their techniques, is a:
- a) Honeypot
- b) Bastion host
- c) Proxy server
- d) Jump server

**12.** Which IPsec protocol provides encryption of the payload?
- a) AH
- b) IKE
- c) ISAKMP
- d) ESP

**13.** For a site-to-site VPN between two branch gateways, where the entire original IP packet is encapsulated inside a new IP header, IPsec uses:
- a) Transport mode
- b) Tunnel mode
- c) Aggressive mode
- d) Main mode

**14.** The main advantage of an SSL/TLS VPN for remote staff is that it:
- a) Can work through a web browser over port 443, which usually passes through firewalls and NAT easily
- b) Operates at Layer 2 only
- c) Does not need encryption
- d) Requires a public IP address on every laptop

**15.** Which cipher does WEP use?
- a) AES-CCMP
- b) 3DES
- c) RC4
- d) Blowfish

**16.** WPA2-Personal protects data using:
- a) RC4 with a 24-bit IV
- b) DES
- c) No encryption, only authentication
- d) AES-CCMP

**17.** The key security improvement of WPA3-Personal over WPA2-Personal is:
- a) It reuses WEP keys for backward compatibility
- b) SAE replaces the PSK handshake, resisting offline dictionary attacks
- c) It removes encryption to improve speed
- d) It switches to TKIP

**18.** An attacker runs these commands near a branch office:

```
airodump-ng -c 6 --bssid AA:BB:CC:11:22:33 -w capture wlan0mon
aireplay-ng -0 5 -a AA:BB:CC:11:22:33 wlan0mon
aircrack-ng -w wordlist.txt capture-01.cap
```

What is the attacker doing?
- a) Forcing clients to reconnect to capture the WPA2 4-way handshake, then running an offline dictionary attack on the passphrase
- b) Scanning the access point for open TCP ports
- c) Performing SQL injection against the router's web page
- d) Poisoning the office's DNS server

**19.** A port scan of a server returns:

```
PORT     STATE   SERVICE
22/tcp   open    ssh
80/tcp   open    http
3389/tcp closed  ms-wbt-server
```

Which statement is correct?
- a) RDP is running and accepting connections
- b) Only HTTPS is accessible
- c) SSH and HTTP are listening; port 3389 is reachable but nothing is listening on it
- d) The host is down

**20.** Which tool is a GUI packet-capture and protocol analyser?
- a) Nmap
- b) Metasploit
- c) John the Ripper
- d) Wireshark

**21.** Which tool is primarily an exploitation framework used in penetration testing?
- a) Metasploit
- b) Wireshark
- c) Nmap
- d) tcpdump

**22.** An administrator wants to log in to a Linux server with SSH key-based authentication. Where must the administrator's public key be placed?
- a) /etc/shadow on the server
- b) ~/.ssh/known_hosts on the server
- c) ~/.ssh/authorized_keys of the target user on the server
- d) /etc/ssh/ssh_host_rsa_key on the server

**23.** After key-based login works, which `/etc/ssh/sshd_config` line disables password logins?
- a) `PermitRootLogin yes`
- b) `PasswordAuthentication no`
- c) `PubkeyAuthentication no`
- d) `X11Forwarding no`

**24.** Which statement about SFTP and FTPS is correct?
- a) They are two names for the same protocol
- b) SFTP is FTP secured with TLS
- c) FTPS runs inside SSH on port 22
- d) SFTP runs over SSH (port 22); FTPS is FTP secured with TLS

**25.** A fraudster convinces a mobile operator to issue a replacement SIM for a customer's number, then receives the bank's SMS OTPs. This is:
- a) Pharming
- b) An evil twin attack
- c) SIM swap fraud
- d) Credential stuffing

**26.** Tampering with an old block in a blockchain is easily detected because:
- a) Each block stores the hash of the previous block, so a change breaks every later link
- b) Every block is encrypted with AES
- c) A central bank verifies each block
- d) The chain is stored on only one server

**27.** Bitcoin mining uses which consensus mechanism and hash function?
- a) Proof of Stake with MD5
- b) PBFT with SHA-1
- c) Proof of Stake with SHA-3
- d) Proof of Work with SHA-256

**28.** A successful 51% attack on a proof-of-work blockchain allows the attacker to:
- a) Steal the private keys of all users
- b) Double-spend by rewriting recent blocks
- c) Decrypt all transactions
- d) Create coins beyond the protocol's supply limit

**29.** In WPA2-Enterprise (802.1X), which component verifies the user's credentials?
- a) Supplicant (the client device)
- b) Authenticator (the access point or switch)
- c) Authentication server (RADIUS)
- d) DHCP server

**30.** Why are EMV chip cards more resistant to cloning than magnetic-stripe cards?
- a) The chip stores the PIN in plaintext
- b) Chip cards do not need a terminal
- c) The chip sends the same static data every time
- d) The chip generates a dynamic cryptogram for each transaction

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | Stateless filter looks at header fields of each packet in isolation |
| 2 | c | Stateful inspection tracks sessions in a state table |
| 3 | b | Proxy/application gateway works at Layer 7 and understands the protocol |
| 4 | d | NGFW = stateful + DPI + application identification + IPS; a–c exist in old firewalls too |
| 5 | b | Rule 10 doesn't match (port 22 ≠ 443); rule 20 matches any TCP to 10.0.0.10 → deny. First match wins |
| 6 | c | Rules 10 and 20 match TCP only; UDP falls to rule 30 `permit ip any any` |
| 7 | a | Public-facing servers go in the DMZ, separated from the internal LAN |
| 8 | d | IPS inline = preventive; IDS out-of-band = detective |
| 9 | b | Attack missed = false negative (the more dangerous error) |
| 10 | c | 2²⁴ = 16,777,216; on a busy AP IVs repeat within hours, leaking the RC4 keystream |
| 11 | a | Honeypot = decoy; a bastion host is a real hardened server |
| 12 | d | ESP (protocol 50) encrypts; AH (protocol 51) gives integrity/authentication only |
| 13 | b | Tunnel mode wraps the whole packet; transport mode protects only the payload. Main/aggressive are IKE phase-1 modes |
| 14 | a | TLS VPN works over 443, often clientless via the browser |
| 15 | c | WEP = RC4 with a 24-bit IV and CRC-32 |
| 16 | d | WPA2 mandates CCMP, based on AES |
| 17 | b | SAE (Dragonfly) prevents capturing a handshake and cracking it offline; also gives forward secrecy |
| 18 | a | airodump-ng captures, aireplay-ng `-0` sends deauth frames, aircrack-ng `-w` runs the wordlist against the handshake |
| 19 | c | Nmap "closed" = host answered (RST) but no service listens; "filtered" would mean blocked |
| 20 | d | Wireshark = GUI protocol analyser; tcpdump is the CLI equivalent |
| 21 | a | Metasploit = exploit framework; Nmap scans, Wireshark/tcpdump capture |
| 22 | c | Server checks the client's key against `~/.ssh/authorized_keys`; `known_hosts` is the client's list of server keys |
| 23 | b | `PasswordAuthentication no` forces key-based login |
| 24 | d | SFTP = SSH File Transfer Protocol; FTPS = FTP + TLS (ports 21/990) |
| 25 | c | Hijacking the phone number to receive OTPs = SIM swap; app-based OTP or device binding reduces risk |
| 26 | a | Hash links make earlier changes visible in every following block |
| 27 | d | Bitcoin = PoW with double SHA-256 |
| 28 | b | Majority hash power can reorganise recent blocks → double spend; it cannot forge signatures or break supply rules |
| 29 | c | Supplicant asks, authenticator relays, RADIUS server decides |
| 30 | d | Each transaction's cryptogram is unique, so copied data can't be replayed; magstripe data is static |

</details>
