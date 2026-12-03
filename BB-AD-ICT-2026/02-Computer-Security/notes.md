# Computer Security — Notes

## What recent exams ask

- CIA triad and AAA; which goal a given control or attack targets (encryption → confidentiality, hash → integrity, DDoS → availability).
- Authentication vs authorization, and the HTTP codes that go with them (401 vs 403); 2FA/MFA factor types; non-repudiation; least privilege.
- Symmetric vs asymmetric: AES/DES/3DES vs RSA/ECC/Diffie-Hellman; key sizes; DH is vulnerable to MITM without authentication.
- Hashing: SHA-256 vs MD5 output sizes, salting, slow password hashes (bcrypt, scrypt, Argon2, PBKDF2).
- Digital signatures (sign with private key, verify with public key), certificates, CA, PKI, X.509.
- SSL/TLS, HTTPS = HTTP + TLS on port 443, email security (TLS in transit; PGP / S/MIME end-to-end).
- Attack identification from a scenario: DoS/DDoS, phishing, spear phishing, whaling, pharming, MITM, evil twin, CSRF, XSS, SQL injection, password spraying, dictionary, brute force, credential stuffing, ransomware, social engineering.
- Malware types: virus, worm, trojan, spyware, rootkit, keylogger, ransomware, adware, logic bomb, botnet.
- Firewall types (packet filter, stateful, proxy/application, NGFW), DMZ, IDS vs IPS, honeypot, VPN (IPsec, SSL VPN).
- Wi-Fi security (WEP, WPA/TKIP, WPA2/CCMP-AES, WPA3/SAE); tools: Aircrack-ng, Nmap, Wireshark, Metasploit.
- Control types (administrative/technical/physical × preventive/detective/corrective); threat vs vulnerability vs risk.
- Bank context: OTP, mobile banking risks (SIM swap, smishing, malicious apps), blockchain/cryptocurrency basics.
- Linux admin: SSH key-based authentication; secure file transfer (SFTP vs FTPS).

---

## 1. Core goals

| Term | Meaning | Typical control | Attack against it |
|---|---|---|---|
| Confidentiality | Only authorised parties can read | Encryption, access control | Eavesdropping, sniffing, data leak |
| Integrity | Data not altered undetected | Hash, MAC/HMAC, digital signature | Tampering, MITM modification |
| Availability | Service usable when needed | Redundancy, backups, RAID, anti-DDoS | DoS/DDoS, ransomware |
| Authenticity | Origin is genuine | Certificates, signatures | Spoofing |
| Non-repudiation | Sender cannot deny sending | **Digital signature** (private key only sender has) | — |

- Opposite of CIA = **DAD**: Disclosure, Alteration, Destruction/Denial.
- **AAA** = Authentication (who are you), Authorization (what may you do), Accounting/Auditing (what did you do — logs). Protocols: **RADIUS** (UDP 1812/1813, encrypts only password), **TACACS+** (TCP 49, Cisco, encrypts whole body, separates A/A/A).
- Order: Identification → Authentication → Authorization → Accounting.

### Authentication vs authorization

| | Authentication | Authorization |
|---|---|---|
| Question | Who are you? | What are you allowed to do? |
| Comes | First | After authentication |
| HTTP failure | **401 Unauthorized** (actually "unauthenticated" — send credentials) | **403 Forbidden** (known identity, no permission) |
| Example | Password, OTP, fingerprint | ACL, RBAC role, file permissions |

### Authentication factors

| Factor | Examples |
|---|---|
| Something you know | Password, PIN, security question |
| Something you have | OTP token, phone (SMS/app OTP), smart card |
| Something you are | Fingerprint, iris, face (biometric) |
| Somewhere you are / something you do | Location, typing pattern |

- **MFA/2FA = factors from different categories.** Password + PIN = still single-factor. Card + PIN at ATM = 2FA.
- **OTP**: HOTP (counter-based), TOTP (time-based, usually 30 s). SMS OTP is weakest (SIM swap, interception).
- Biometric errors: **FAR** (false accept — security risk), **FRR** (false reject — inconvenience); **CER/EER** where FAR = FRR, lower is better.
- **SSO**: one login, many systems (Kerberos, SAML, OpenID Connect). **OAuth 2.0** is for *authorization* (delegated access tokens); **OpenID Connect** adds authentication on top of OAuth 2.0.
- **Kerberos**: tickets, KDC (AS + TGS), needs time sync, default port 88.

### Access control models

| Model | Who decides | Example |
|---|---|---|
| DAC (Discretionary) | Owner of object | Linux file permissions, Windows NTFS sharing |
| MAC (Mandatory) | System, by labels/clearance | Military: Top Secret / Secret; SELinux |
| RBAC (Role-based) | Role of user | "Teller", "Branch Manager" in core banking |
| ABAC (Attribute-based) | Policy on attributes (time, location, dept) | "Allow only 9–5 from branch IP" |

- **Least privilege**: minimum rights needed for the job. **Need to know**: access only to data needed. **Separation of duties**: one person can't complete a sensitive task alone (maker–checker in banks). **Job rotation / mandatory vacation**: detect fraud.
- **Defense in depth**: multiple layers of controls.

## 2. Risk vocabulary

| Term | Meaning | Example |
|---|---|---|
| Asset | Thing of value | Customer database |
| Vulnerability | Weakness | Unpatched server, weak password |
| Threat | Potential cause of harm (actor/event) | Hacker, flood, insider |
| Exploit | Code/technique that uses a vulnerability | Metasploit module |
| Risk | Likelihood × Impact (threat exploiting vulnerability) | — |
| Zero-day | Vulnerability unknown to vendor / no patch yet | — |

- Risk treatment: **Avoid**, **Mitigate/Reduce**, **Transfer** (insurance, outsourcing), **Accept**.
- Quantitative: **SLE = Asset Value × Exposure Factor**; **ALE = SLE × ARO** (annual rate of occurrence).
  - e.g. AV 10 lakh, EF 40% → SLE 4 lakh; ARO 0.5 → ALE 2 lakh.
- **CVE** = ID of a public vulnerability; **CVSS** = severity score 0–10.

### Control types

| By nature | Examples |
|---|---|
| Administrative (managerial) | Policies, training, background checks, separation of duties |
| Technical (logical) | Firewall, encryption, ACL, IDS, antivirus |
| Physical | Locks, guards, CCTV, mantrap, fences |

| By function | Purpose | Examples |
|---|---|---|
| Preventive | Stop it happening | Firewall, lock, encryption, training |
| Detective | Find it during/after | IDS, CCTV recording, log review, audit |
| Corrective | Fix/limit after | Restore from backup, patching, antivirus quarantine |
| Deterrent | Discourage | Warning banner, visible guard |
| Compensating | Alternative when main control isn't possible | Extra monitoring when separation of duties isn't feasible |
| Recovery | Restore operations | DR site, backups |

- Trap: **CCTV** is detective (recording) and deterrent (visible camera); a **guard** is preventive/deterrent; **IPS** preventive, **IDS** detective.

## 3. Cryptography

### Symmetric vs asymmetric

| | Symmetric | Asymmetric (public key) |
|---|---|---|
| Keys | One shared secret key | Key pair: public + private |
| Speed | Fast — bulk data | Slow — key exchange, signatures |
| Problem | Key distribution | Performance, key authenticity (needs PKI) |
| Keys for n users | n(n−1)/2 | 2n |
| Examples | DES, 3DES, AES, Blowfish, Twofish, RC4, IDEA, ChaCha20 | RSA, ECC, Diffie-Hellman, ElGamal, DSA |

- 10 users: symmetric 10×9/2 = **45** keys; asymmetric 2×10 = **20** keys.

| Algorithm | Type | Key / block |
|---|---|---|
| DES | Symmetric block | 56-bit effective key (64 with parity), 64-bit block, 16 rounds, Feistel — broken by brute force |
| 3DES | Symmetric block | 168-bit (112 effective security), 64-bit block, 48 rounds, deprecated |
| AES (Rijndael) | Symmetric block | 128/192/256-bit key, **128-bit block**, 10/12/14 rounds, SPN (not Feistel) |
| Blowfish | Symmetric block | 32–448-bit key, 64-bit block |
| RC4 | Symmetric **stream** | Used in WEP and old TLS — broken |
| RSA | Asymmetric | Security from factoring large primes; 2048-bit typical |
| ECC | Asymmetric | Elliptic curves; 256-bit ECC ≈ 3072-bit RSA → small keys, good for mobile |
| Diffie-Hellman | Asymmetric **key exchange** | Discrete log; no authentication → **MITM possible**; fix by signing/certificates |
| DSA / ECDSA | Signature only | — |

- **Hybrid encryption** (TLS, PGP): asymmetric to exchange/encrypt a random session key, symmetric (AES) for data.
- **Encrypt** for confidentiality with **receiver's public key**; receiver decrypts with own **private key**.
- **Sign** with **sender's private key**; anyone verifies with **sender's public key**.
- Block cipher modes: **ECB** (same plaintext block → same ciphertext; leaks patterns — avoid), CBC (IV + chaining), CTR (turns block cipher into stream), **GCM** (CTR + authentication = AEAD; used in TLS 1.2/1.3, WPA3).
- Classical: Caesar (shift 3: A→D), substitution, transposition; **Vigenère** polyalphabetic. **Steganography** = hiding the existence of a message (inside an image).
- Kerckhoffs: security should depend only on the key, not on secrecy of the algorithm.
- RSA mini-maths: n = p×q, φ(n) = (p−1)(q−1), choose e coprime to φ, d = e⁻¹ mod φ. Encrypt c = mᵉ mod n; decrypt m = cᵈ mod n.
  - p=3, q=11 → n=33, φ=20, e=3 → d=7 (3×7=21≡1 mod 20). m=2 → c = 8.

### Hashing

| Hash | Output size | Status |
|---|---|---|
| MD5 | 128 bits (32 hex chars) | Broken — collisions; checksums only |
| SHA-1 | 160 bits (40 hex) | Broken — collisions (SHAttered 2017) |
| SHA-256 (SHA-2) | 256 bits (64 hex) | Secure; used in Bitcoin, TLS certificates |
| SHA-512 | 512 bits | Secure |
| SHA-3 (Keccak) | 224–512 | Secure, different design (sponge) |

- Hash properties: one-way (pre-image resistant), fixed output length, **avalanche effect**, collision resistant. **Not encryption** — no key, can't be reversed.
- Hash gives **integrity**, not confidentiality. **HMAC** = hash + secret key → integrity **and** authenticity (but not non-repudiation, since both sides hold the key).
- **Password storage**: never plain or plain-hash. Use **salt** (unique random per user; defeats **rainbow tables** and makes identical passwords hash differently) + **slow, adaptive KDF**: **bcrypt, scrypt, Argon2 (winner of Password Hashing Competition 2015), PBKDF2**. Fast hashes (MD5, SHA-256) are bad for passwords because GPUs try billions/sec.
- **Pepper** = secret added to all passwords, stored apart from the DB.

### Digital signature, certificates, PKI

- Signature process: hash the message → encrypt hash with **sender's private key** = signature. Verify: decrypt with sender's public key, compare to own hash of message.
- Gives **integrity + authentication + non-repudiation** (not confidentiality).
- **Digital certificate** (X.509) binds a **public key to an identity**, signed by a **CA**. Contains subject, issuer, public key, validity dates, serial number, CA's signature. Does **not** contain the private key.
- **PKI** parts: CA (issues/signs), **RA** (verifies identity before issue), certificate repository, **CRL** / **OCSP** (revocation check), end entities.
- Chain of trust: Root CA (self-signed, in browser/OS store) → Intermediate CA → server certificate.
- Certificate file formats: .pem/.crt (Base64), .der (binary), .pfx/.p12 (PKCS#12 — can include private key), CSR = PKCS#10.

### SSL/TLS and secure protocols

- SSL 2.0/3.0 and TLS 1.0/1.1 are deprecated; use **TLS 1.2 / 1.3**. TLS 1.3: 1-RTT handshake, only forward-secret (ephemeral DH) key exchange, removed RSA key transport, RC4, SHA-1, CBC suites.
- TLS handshake gives: server authentication by certificate, key agreement, then symmetric encryption + integrity.
- TLS sits between transport and application (works over TCP).
- **Forward secrecy** (PFS): ephemeral DH (DHE/ECDHE) → stealing the server's private key later can't decrypt old sessions.

| Secure protocol | Port | Notes |
|---|---|---|
| HTTPS | 443 | HTTP over TLS |
| SSH / SFTP / SCP | 22 | SFTP runs **inside SSH** (not FTP) |
| FTPS | 990 (implicit), 21 (explicit) | **FTP + TLS** |
| SMTPS / submission | 465 / 587 (STARTTLS) | Email sending |
| IMAPS / POP3S | 993 / 995 | Email retrieval |
| LDAPS | 636 | — |
| DNS over HTTPS / TLS | 443 / 853 | — |
| Telnet (insecure) | 23 | Plaintext — replace with SSH |
| RDP | 3389 | — |

- **Email security**: TLS/STARTTLS protects **in transit** hop by hop; **PGP/GPG** (web of trust) and **S/MIME** (X.509 certificates from CA) give **end-to-end** encryption and signing. **SPF, DKIM, DMARC** fight spoofing (DKIM = signature on email by sending domain).

## 4. Attacks

| Attack | Key clue in question |
|---|---|
| DoS | One source floods a service |
| DDoS | Many sources (botnet) flood a target |
| SYN flood | Half-open TCP connections exhaust table; defence: SYN cookies |
| Smurf | ICMP echo to broadcast with spoofed victim source |
| Ping of death | Oversized ICMP packet |
| Phishing | Fake email/site to steal credentials, mass-sent |
| Spear phishing | Targeted at a specific person/org with personal details |
| Whaling | Spear phishing aimed at executives (CEO, MD) |
| Vishing / Smishing | Voice call / SMS phishing |
| Pharming | Redirects users to fake site **even when they type the correct URL** — DNS poisoning or hosts-file change |
| MITM | Attacker relays/alters traffic between two parties (ARP spoofing, rogue AP, SSL stripping) |
| Evil twin | Rogue Wi-Fi AP with the same SSID as a legitimate one |
| Replay | Captured valid data re-sent later; defence: nonce, timestamp, OTP |
| Session hijacking | Stealing session cookie/ID |
| XSS | Attacker's **script runs in victim's browser** on a trusted site (stored, reflected, DOM-based); defence: output encoding, CSP, HttpOnly cookies |
| CSRF | Victim's **logged-in browser** is tricked into sending an unwanted request; defence: anti-CSRF token, SameSite cookies |
| SQL injection | Input like `' OR '1'='1` changes the query; defence: **parameterized queries / prepared statements**, least-privilege DB account, input validation |
| Command injection | Input passed to OS shell |
| Buffer overflow | Writing past buffer bounds → overwrite return address; defences: bounds checks, ASLR, DEP/NX, stack canaries |
| Directory traversal | `../../etc/passwd` |
| Clickjacking | Invisible frame tricks user into clicking; defence: X-Frame-Options / CSP frame-ancestors |
| ARP spoofing / poisoning | Fake ARP replies map attacker MAC to gateway IP (LAN MITM) |
| DNS spoofing / cache poisoning | Fake DNS answers; defence: DNSSEC |
| IP spoofing | Forged source IP |
| Zero-day | Exploit for unpatched unknown vulnerability |
| APT | Long-term stealthy targeted intrusion (often state-backed) |
| Watering hole | Infect a website the target group often visits |
| Typosquatting | Look-alike domains (e.g. a bank name with one letter changed) |

### Password attacks

| Attack | Pattern |
|---|---|
| Brute force | Try every combination for one account |
| Dictionary | Try words from a wordlist |
| Hybrid | Dictionary words + variations (Password1!) |
| **Password spraying** | **Few common passwords against many accounts** — stays under lockout threshold |
| **Credential stuffing** | **Username/password pairs leaked from another site** tried on this site (password reuse) |
| Rainbow table | Precomputed hash → password lookup; defeated by **salt** |
| Shoulder surfing | Watching someone type |
| Keylogger | Records keystrokes |

- Defences: MFA, account lockout / rate limiting (vs brute force), monitoring failed logins across many accounts (vs spraying), breached-password checks + MFA (vs stuffing), CAPTCHA.
- Brute-force search space = (charset size)^(length). 4-digit PIN: 10⁴ = 10,000. 8 lowercase letters: 26⁸ ≈ 2.09 × 10¹¹.

### Social engineering

- Pretexting (invented scenario, e.g. "I'm from IT support"), baiting (infected USB left in car park), tailgating/piggybacking (following someone through a secure door), quid pro quo (help in exchange for credentials), dumpster diving.
- Best defence: **security awareness training** (administrative control).

## 5. Malware

| Type | Key property |
|---|---|
| Virus | Attaches to a host file; **needs user action** to run/spread |
| Worm | **Self-replicates over network without user action/host file** (WannaCry, Morris, Conficker) |
| Trojan | Looks legitimate/useful, hides malicious function; **does not self-replicate** |
| RAT | Trojan giving remote control |
| Spyware | Secretly collects user info |
| Adware | Unwanted ads |
| Keylogger | Records keystrokes (passwords, card numbers) |
| Rootkit | Hides itself and gives privileged (root/kernel) access; hard to detect — may need OS reinstall |
| Bootkit | Rootkit infecting boot sector/MBR/UEFI |
| Ransomware | Encrypts data, demands payment (WannaCry, Petya); defence: **offline/immutable backups**, patching |
| Logic bomb | Triggers on a condition/date |
| Backdoor | Bypasses normal authentication |
| Botnet / zombie | Infected machines controlled via C&C server; used for DDoS, spam |
| Fileless malware | Runs in memory/PowerShell, no file on disk |
| Polymorphic / metamorphic | Changes its code/signature each infection to evade signature AV |
| Macro virus | In Office documents |
| Scareware | Fake "your PC is infected" warnings |

- Antivirus detection: **signature-based** (known patterns, misses zero-day), **heuristic/behaviour-based** (catches new variants, more false positives), sandboxing.
- **EDR** = endpoint detection & response.

## 6. Network security

### Firewalls

| Type | OSI layer | Notes |
|---|---|---|
| Packet filter (stateless) | 3–4 | Checks each packet's IP, port, protocol alone; fast; ACLs on routers |
| Stateful inspection | 3–4 (+state) | Tracks connection table; allows return traffic of established sessions |
| Circuit-level gateway | 5 (session) | Validates TCP handshake (SOCKS) |
| Proxy / application-level gateway | 7 | Understands app protocol (HTTP, FTP); hides internal hosts; slowest |
| NGFW | 3–7 | Stateful + DPI + app awareness + IPS + user identity + TLS inspection |
| WAF | 7 | Protects web apps from SQLi, XSS (OWASP Top 10) |

- Rules are processed **top-down, first match wins**; end with implicit **deny all**.
- **DMZ** (screened subnet): network segment between Internet and internal LAN for **public-facing servers** (web, mail, DNS). Internet → DMZ allowed; DMZ → internal LAN restricted.
- **Bastion host**: hardened host exposed to Internet.
- **NAT** hides internal addresses (not a security control on its own, but helpful).

### IDS / IPS / honeypot

| | IDS | IPS |
|---|---|---|
| Placement | Out of band (copy via SPAN/TAP) | **Inline** |
| Action | **Detects and alerts** | **Detects and blocks** |
| Control type | Detective | Preventive |
| Risk | Missed attack only alerts | False positive blocks real traffic |

- NIDS (network) vs HIDS (on host, e.g. file integrity monitoring).
- Detection methods: **signature/misuse** (known patterns, low false positives, misses zero-day) vs **anomaly/behaviour** (baseline deviation, catches new attacks, more false positives).
- Errors: **False positive** = alert on normal traffic; **false negative** = attack missed (more dangerous).
- Snort, Suricata = open-source IDS/IPS. Zeek (Bro) = network monitoring.
- **Honeypot**: decoy system to lure and study attackers; **honeynet** = network of honeypots. Should have no production value; any access is suspicious.
- **SIEM**: collects and correlates logs from many sources (Splunk, QRadar, Wazuh). **SOC** = team that monitors.

### VPN

| Type | Layer | Notes |
|---|---|---|
| IPsec | Network (3) | **AH** = integrity + authentication, **no encryption** (protocol 51); **ESP** = encryption + integrity (protocol 50); **IKE** key exchange on UDP 500 (NAT-T 4500). Modes: **transport** (protects payload, host-to-host) and **tunnel** (whole IP packet encapsulated, site-to-site gateways) |
| SSL/TLS VPN | Transport/app | Works through browser or client on 443; good for remote users (clientless) |
| PPTP | 2 | Old, insecure (MS-CHAPv2) |
| L2TP/IPsec | 2 + IPsec | L2TP itself has no encryption |
| WireGuard | 3 | Modern, UDP, ChaCha20 |
| OpenVPN | — | TLS-based |

- Site-to-site (branch ↔ head office) vs remote-access (employee laptop ↔ office).
- **Split tunnelling**: only office traffic goes through the tunnel (risk: user's Internet path not protected/inspected).

### Wi-Fi security

| Standard | Encryption | Integrity | Status |
|---|---|---|---|
| WEP | **RC4**, 24-bit IV, 40/104-bit key | CRC-32 | Broken in minutes (IV reuse) — Aircrack-ng |
| WPA | **TKIP** (still RC4) | MIC "Michael" | Interim fix, deprecated |
| WPA2 | **CCMP (AES)** | CBC-MAC | Standard (802.11i); PSK vulnerable to offline dictionary attack on 4-way handshake; KRACK |
| WPA3 | AES-GCMP / CCMP | — | **SAE** (Dragonfly) replaces PSK → resists offline dictionary; forward secrecy; 192-bit enterprise mode; OWE for open networks |

- **Personal (PSK)** vs **Enterprise (802.1X + RADIUS + EAP)** — enterprise gives per-user credentials.
- **WPS** PIN is brute-forceable — disable it. Hiding SSID and MAC filtering are weak (easily bypassed).
- **802.1X** = port-based network access control (supplicant, authenticator = switch/AP, authentication server = RADIUS).

### Tools

| Tool | Use |
|---|---|
| Nmap | Port scanning, host discovery, OS/service detection (`-sS` SYN scan, `-sV` versions, `-O` OS, `-p` ports) |
| Wireshark | GUI packet capture/analysis (protocol analyser) |
| tcpdump | CLI packet capture |
| Metasploit | Exploitation framework (penetration testing) |
| Aircrack-ng | Wi-Fi WEP/WPA-PSK cracking suite (airodump-ng capture, aireplay-ng deauth) |
| John the Ripper / Hashcat | Password hash cracking |
| Hydra | Online password brute forcing |
| Burp Suite / OWASP ZAP | Web app proxy/testing |
| sqlmap | Automated SQL injection |
| Nessus / OpenVAS | Vulnerability scanner |
| Netcat (nc) | "Swiss army knife" for TCP/UDP connections |
| Kali Linux | Pen-testing distro |

- Pen-test phases: reconnaissance → scanning → gaining access → maintaining access → covering tracks (and reporting).
- Black box (no info), white box (full info), grey box (partial).
- Hacker hats: white (ethical), black (malicious), grey (in between).

## 7. Linux / admin security

- **SSH key-based auth**: `ssh-keygen` creates a key pair (e.g. `~/.ssh/id_ed25519` private, `id_ed25519.pub` public). Public key goes into server's **`~/.ssh/authorized_keys`** (`ssh-copy-id user@host`). Private key stays on client (permission 600). Server trust of hosts is cached in client's `~/.ssh/known_hosts`.
- Hardening `/etc/ssh/sshd_config`: `PermitRootLogin no`, `PasswordAuthentication no`, change port optional, fail2ban vs brute force.
- File permissions: `chmod 600` (owner rw), `chmod 700` dir; `/etc/shadow` stores password hashes (readable only by root); `/etc/passwd` has accounts (`x` = password in shadow).
- `sudo` → least privilege instead of logging in as root.
- **SFTP** (SSH File Transfer Protocol, port 22, one connection) ≠ **FTPS** (FTP over TLS, ports 21/990 + data channel). Plain FTP (21) sends passwords in clear.

## 8. Banking & mobile security

- Bank OTP: TOTP/SMS for transactions; risks — **SIM swap** (attacker gets duplicate SIM → receives OTP), smishing, malicious apps, rooted/jailbroken phones, overlay attacks, public Wi-Fi.
- Mobile banking defences: device binding, app-based OTP/push, biometric login, root/jailbreak detection, certificate pinning, transaction limits, alerts.
- Card security: **EMV chip** (dynamic cryptogram, resists cloning) vs magnetic stripe (skimmable); **PCI DSS** = card-data security standard; **tokenization** replaces card number with a token.
- **3-D Secure** = extra authentication step for online card payments.
- ATM attacks: skimming (fake reader + camera for PIN), shoulder surfing, cash trapping, jackpotting (malware).
- ISO/IEC **27001** = ISMS standard; **27002** = control guidelines.

## 9. Blockchain & cryptocurrency

- Blockchain = distributed, append-only ledger; each block stores **hash of previous block** → tampering breaks the chain (immutability).
- Bitcoin: **SHA-256**, **Proof of Work** (mining), ~10-minute blocks, max supply 21 million, creator pseudonym Satoshi Nakamoto (2008 paper, 2009 launch); addresses from public keys; transactions signed with **ECDSA (secp256k1)**.
- Ethereum: smart contracts, Ether, moved from PoW to **Proof of Stake** (2022).
- Consensus: PoW (compute), PoS (stake), PBFT (permissioned).
- Public (permissionless) vs private/consortium (permissioned — Hyperledger Fabric for enterprises).
- **51% attack**: controlling majority of hash power → double spend.
- Wallet: private key controls funds; lose key = lose funds. Hot wallet (online) vs cold wallet (offline).
- Merkle tree: hash tree summarising all transactions in a block (Merkle root in block header).

## Remember / traps

- **401 = not authenticated**, **403 = authenticated but not allowed**.
- Password + security question = **one** factor (both "know").
- Encrypt → receiver's **public**; sign → sender's **private**.
- Hash ≠ encryption. MD5 = 128, SHA-1 = 160, SHA-256 = 256 bits.
- AES block is always **128 bits** regardless of key size.
- DES effective key **56** bits.
- **Salt** defeats rainbow tables; **slow hash** (bcrypt/Argon2) defeats fast offline guessing.
- Non-repudiation needs **asymmetric signature**, not HMAC.
- DH alone = key agreement **without authentication** → MITM.
- **Worm** needs no user action; **virus** needs host + action; **trojan** doesn't replicate.
- **Pharming** = correct URL, wrong site (DNS). **Phishing** = user clicks a fake link.
- **CSRF** abuses the site's trust in the browser; **XSS** abuses the user's trust in the site.
- **Spraying** = 1 password × many users; **stuffing** = leaked pairs; **brute force** = many passwords × 1 user.
- **IDS** detects (out-of-band), **IPS** blocks (inline).
- **AH** has no encryption; **ESP** does.
- WEP = RC4, WPA = TKIP, WPA2 = **AES-CCMP**, WPA3 = **SAE**.
- **SFTP** is SSH-based; **FTPS** is FTP + TLS.
- Firewall rules: first match wins; implicit deny at end.
- DMZ holds public servers, not the database of customer accounts.
