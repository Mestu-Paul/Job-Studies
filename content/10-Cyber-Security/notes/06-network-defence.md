# Network Defence: Firewall, IDS/IPS, TLS, VPN and Segmentation (bank focus)

This note covers the tools that protect a bank's network: firewalls, intrusion detection and prevention, HTTPS and TLS, VPNs, network segmentation, Wi-Fi security and logging. Written exams ask "what is a firewall; show it in a LAN diagram" (Assistant Programmer 2019), "design a secure network" (Bangladesh Bank AD 2025, see the [DMZ note](01-secure-network-dmz.md)), and scenarios such as "how can a customer check that a banking website is genuine?".

**Short on time? Read only the ★★★ sections.**

Priority marks: ★★★ = asked in past bank written papers or very likely; ★★ = likely; ★ = only if time.

---

## 1. Firewall ★★★

### What happens

A **firewall** sits at the boundary between two networks, usually the bank's internal network and the Internet, and **checks every packet or connection against a list of rules**. Traffic that matches an "allow" rule passes; everything else is dropped. A good firewall follows **default deny**: anything not explicitly allowed is blocked.

A rule usually looks at: source IP, destination IP, protocol (TCP/UDP), destination port, and direction.

**A firewall in a branch LAN:**

```
                 INTERNET
                    |
               [ Router ]            (connects to the ISP)
                    |
          +-------------------+
          |     FIREWALL      |      checks every packet against the rules
          +-------------------+
                    |
               [ Switch ]
        ____________|_______________________
       |            |            |          |
   [Teller PC]  [Teller PC]  [Manager PC]  [Printer]
                    |
            (link to head office core banking over VPN)
```

**Example rule table** (read top to bottom; the first match wins):

| No. | Source | Destination | Port / protocol | Action | Why |
|---|---|---|---|---|---|
| 1 | Branch LAN | Head office core banking | 443/TCP over VPN | Allow | Tellers use the core banking application |
| 2 | Branch LAN | Internet | 80, 443/TCP via proxy | Allow | Limited web browsing through the proxy |
| 3 | Branch LAN | Internet DNS server | 53/UDP | Allow | Name lookups |
| 4 | Internet | Branch LAN | Any | Deny | No inbound connections from outside |
| 5 | Any | Any | Any | Deny (and log) | Default deny |

**Types of firewall:**

1. **Packet-filtering firewall:** checks each packet's header (IPs, ports, protocol) on its own, with no memory of earlier packets. Fast and simple, but easily fooled; works at the network layer. A router's access control list (ACL) is a packet filter.
2. **Stateful inspection firewall:** remembers each **connection** in a state table. A reply coming back from the Internet is allowed only if it matches a connection that an inside PC opened. Most common today.
3. **Application-level gateway (proxy firewall):** the client talks to the proxy, and the proxy makes a separate connection to the server. It understands the application protocol (HTTP, FTP, SMTP), can block specific URLs or commands and hides internal addresses. Slower. A **reverse proxy** does the same on the server side: outsiders connect to the proxy, which forwards requests to the real web server kept hidden behind it (asked in the prelim MCQs).
4. **Next-generation firewall (NGFW):** stateful firewall plus deep packet inspection, application awareness ("allow WhatsApp web, block torrent"), built-in IPS and user identity.
5. **Web application firewall (WAF):** protects **web applications** (such as internet banking) by inspecting HTTP requests for attacks such as SQL injection and cross-site scripting. It sits in front of the web server.

Firewalls can also be **network-based** (a hardware box at the boundary) or **host-based** (software on each PC or server, such as Windows Defender Firewall).

**What a firewall cannot do:** stop attacks inside allowed traffic (malware in a permitted email attachment), stop insiders already inside, or stop users from giving away passwords. That is why it is only one layer in defence in depth.

### Key points

| Type | Looks at | Layer | Strength | Weakness |
|---|---|---|---|---|
| Packet filter | Header of each packet | Network (3–4) | Fast, cheap | No connection memory, easy to fool |
| Stateful | Connection state | Transport (4) | Allows only replies to inside requests | Does not see content |
| Proxy / application gateway | Full application data | Application (7) | Content filtering, hides inside hosts | Slower, one proxy per protocol |
| NGFW | State + content + application + user | 3–7 | All-in-one, includes IPS | Cost, complexity |
| WAF | HTTP requests to a web app | 7 | Blocks SQL injection, XSS | Protects only web apps |

- Default deny; rules read top to bottom; log denied traffic.
- For public servers, place them in a **DMZ** between two firewalls: see [the DMZ note](01-secure-network-dmz.md).

---

## 2. IDS and IPS ★★★

### What happens

A firewall decides by rules about addresses and ports. An **intrusion detection system (IDS)** and an **intrusion prevention system (IPS)** look deeper, at the **content and behaviour** of traffic, to spot attacks.

- **IDS:** gets a **copy** of the traffic (from a switch's mirror port), analyses it and **raises an alert** for the security team. It is **passive**: it does not block anything, so the attack may already have reached its target. Like a burglar alarm.
- **IPS:** sits **inline**, in the path of the traffic, so every packet passes through it. When it detects an attack it **blocks** the packet, drops the connection or blocks the source. Like a guard who stops the intruder at the door. Risk: a wrong detection (false positive) blocks genuine customers.

**Two ways of detecting:**
- **Signature-based:** compares traffic with a database of known attack patterns, like antivirus. Accurate for known attacks, useless against new (zero-day) attacks until the signature is updated.
- **Anomaly-based (behaviour-based):** learns what normal traffic looks like and alerts on unusual behaviour (for example, a teller PC suddenly sending gigabytes to an unknown foreign IP at 3 am). Can catch new attacks, but gives more false alarms.

**Network-based (NIDS/NIPS)** watch a network segment; **host-based (HIDS)** run on one server and watch its files, logs and processes.

### Key points

| Point | IDS | IPS |
|---|---|---|
| Position | Out of band (copy of traffic) | Inline (traffic passes through it) |
| Action | Detect and alert | Detect and block |
| Effect on traffic | None; no delay | Can add delay; can block genuine traffic |
| If it fails | Network keeps working, no alerts | Traffic may stop (unless fail-open) |
| Analogy | Alarm system | Guard at the gate |

| Detection | Catches | Weakness |
|---|---|---|
| Signature | Known attacks, few false alarms | Misses new attacks |
| Anomaly | New and unusual attacks | More false positives; needs a learning period |

---

## 3. SSL/TLS and HTTPS ★★★

### What happens

When a customer opens internet banking, the browser and the bank's server must:
1. make sure the customer is talking to the **real bank**, not a fake site;
2. **encrypt** everything, so no one on the network can read the password or balance;
3. detect any **change** to data in transit.

**TLS (Transport Layer Security)**, the successor of the older **SSL**, does this. **HTTPS = HTTP running inside TLS**, on port **443** (plain HTTP uses port 80).

**The TLS handshake in plain words:**
1. **Client hello:** the browser says which TLS versions and cipher suites it supports and sends a random number.
2. **Server hello and certificate:** the server picks the settings and sends its **digital certificate**, which contains the bank's domain name and public key, signed by a **certificate authority (CA)**.
3. **Certificate check:** the browser verifies the CA's signature using the CA certificates built into the browser, checks that the domain in the certificate matches the address bar, and that it has not expired or been revoked.
4. **Key exchange:** browser and server agree on a **shared session key** (in TLS 1.3, using ephemeral Diffie-Hellman). Only they know it.
5. **Secure session:** from now on all data is encrypted with the fast **symmetric** session key (for example AES), and each record carries an integrity check.

So asymmetric cryptography is used only at the start, to check identity and agree on a key; the bulk of the data uses symmetric encryption, because it is much faster.

**How a customer can check that a banking website is genuine:**
- The address starts with **https://** and the browser shows a padlock with no warning.
- The **domain name is exactly the bank's** (check spelling carefully: a phishing site may use "dutchbangla-bank-login.com" or replace a letter).
- Clicking the padlock shows a certificate **issued to the bank's name**, by a known CA, and not expired.
- Never proceed past a browser certificate warning.
- Type the address or use a saved bookmark instead of clicking links in SMS or email.

The padlock alone proves only that the connection is encrypted to **whoever owns that domain**. Phishing sites can get certificates too, which is why checking the domain name matters most.

### Key points

- TLS gives confidentiality (encryption), integrity and server authentication (certificate).
- HTTPS = HTTP over TLS, port 443.
- Handshake: hello → certificate → verify → key exchange → symmetric encrypted session.
- Use TLS 1.2 or 1.3; SSL and TLS 1.0/1.1 are obsolete.
- If the server's **private key** is stolen, the attacker can impersonate the site: the bank must **revoke** the certificate and issue a new key pair.

---

## 4. VPN ★★

### What happens

A **virtual private network (VPN)** builds an **encrypted tunnel** across a public network, so that traffic between two points is private, as if they were on the bank's own cable.

- **Site-to-site VPN:** connects two **networks**, for example a branch office LAN to the head office data centre. The VPN gateways (often the firewalls) at each end create the tunnel; staff PCs do nothing special.
- **Remote-access VPN:** connects one **user's device** to the office network, for example an IT officer working from home. The user runs VPN client software and must authenticate (preferably with MFA).

**Protocols:**
- **IPsec:** works at the network layer; common for site-to-site. Two modes: **transport** (encrypts the payload only) and **tunnel** (encrypts the whole original packet and adds a new header). Uses **AH** (authentication only) and **ESP** (encryption plus authentication).
- **SSL/TLS VPN:** works through a browser or a light client over port 443; convenient for remote users because it passes through most firewalls.
- PPTP is old and insecure; WireGuard and OpenVPN are modern alternatives.

### Key points

| Point | Site-to-site | Remote access |
|---|---|---|
| Connects | Network to network | One user to a network |
| Set up on | Gateways (firewalls/routers) | Client software on the user's device |
| Bank example | Branch to head office | IT staff working from home |
| Usual protocol | IPsec | SSL/TLS VPN or IPsec client |

---

## 5. Network segmentation ★★★

### What happens

**Segmentation** means dividing one big network into **separate zones**, with firewalls or access control lists controlling what may pass between them. A flat network, where every PC can reach every server, lets one infected PC reach everything.

A bank typically separates:
- **Core banking zone:** the database and application servers holding all accounts.
- **Payment zone:** SWIFT terminals, RTGS and card switch connections.
- **ATM network:** the ATMs and their controllers, which sit in public places and are physically exposed.
- **Office (user) zone:** staff PCs with email and web browsing, the most likely entry point for phishing and malware.
- **DMZ:** public-facing web, mail and DNS servers.
- **Management zone:** administrators' access to servers and network devices.
- **Guest Wi-Fi:** completely separate, with Internet only.

**Why this matters:**
- **Containment:** malware that infects a staff PC through a phishing email cannot move (this is called **lateral movement**) to the core banking or SWIFT servers.
- **Least privilege for networks:** each zone may talk only to the zones and ports it needs.
- **Easier monitoring:** unusual traffic between zones stands out.
- **Compliance:** card and payment rules (such as PCI DSS and SWIFT's Customer Security Programme) require critical systems to be isolated.

**Real case:** in the 2016 Bangladesh Bank heist, attackers who got into the network reached the computers running SWIFT and sent fraudulent payment messages. Isolating the SWIFT environment, with MFA and monitoring, was one of the main lessons. See [payment systems](../../17-Fintech/notes/01-payment-systems.md), section 9.5.

Segmentation is done with **VLANs** on switches (logical separation), firewalls between zones, and separate physical networks for the most critical systems.

### Key points

- Separate zones: core banking, payments/SWIFT, ATM, office, DMZ, management, guest.
- Stops lateral movement; limits damage from one infected PC.
- Tools: VLANs, internal firewalls, ACLs, separate physical links.

---

## 6. Wi-Fi security: WEP, WPA, WPA2, WPA3 ★★

### What happens

Wi-Fi traffic travels through the air, so anyone nearby can capture it. Wi-Fi security standards encrypt it and control who may join.

- **WEP (Wired Equivalent Privacy), 1997:** uses RC4 with short, reused initialisation vectors; its key can be cracked in minutes. **The least protected; never use it** (the prelim asked this).
- **WPA (2003):** a temporary fix using TKIP; also now broken.
- **WPA2 (2004):** uses **AES-CCMP**; strong for years. Weak points: a weak passphrase can be guessed offline after capturing the handshake; the KRACK attack (2017) showed flaws, later patched.
- **WPA3 (2018):** uses **SAE** (Simultaneous Authentication of Equals) instead of the pre-shared-key handshake, which resists offline password guessing; gives forward secrecy; adds encryption on open networks (OWE). **The strongest; use it.**

Both WPA2 and WPA3 have **Personal** mode (one shared passphrase, for homes) and **Enterprise** mode (each user logs in individually through a RADIUS server, 802.1X). Banks use **Enterprise** for staff Wi-Fi and keep guest Wi-Fi on a separate network.

### Key points

| Standard | Encryption | Status |
|---|---|---|
| WEP | RC4 | Broken, least secure |
| WPA | TKIP (RC4) | Broken |
| WPA2 | AES-CCMP | Acceptable with a strong passphrase |
| WPA3 | AES, SAE handshake | Strongest, recommended |

---

## 7. SIEM and logging ★★

### What happens

Every firewall, server, database and application produces **logs**: logins, failed logins, blocked connections, configuration changes, transactions. One device's logs rarely reveal an attack; the pattern across many devices does.

A **SIEM (Security Information and Event Management)** system:
1. **collects** logs from all devices into one place;
2. **normalises** them to a common format and keeps them safely (attackers try to delete logs);
3. **correlates** events from different sources using rules, for example: "10 failed logins on the core banking application, then a successful login from a new IP, then a large data export" raises one high-priority alert;
4. provides **dashboards, alerts and reports** for the **security operations centre (SOC)** team and for auditors.

Good logging practice: synchronise all clocks (NTP), protect logs from editing, keep them for the period regulators require, and actually review the alerts.

### Key points

- SIEM = collect + store + correlate + alert on logs from the whole network.
- Supports detection (detective control) and investigation (accounting in AAA).
- Only useful if alerts are monitored by people (a SOC).

---

## 8. SSH vs Telnet ★

### What happens

Administrators log in to servers and routers remotely. **Telnet** (port 23) sends everything, **including the password, as plain text**: anyone capturing the traffic can read it. **SSH (Secure Shell)** (port 22) encrypts the whole session, authenticates the server with a host key (so the admin notices if a fake server appears), and supports **key-based login** (public/private key pair) instead of passwords.

| Point | Telnet | SSH |
|---|---|---|
| Port | 23 | 22 |
| Encryption | None (plain text) | Full session encrypted |
| Server authentication | None | Host key |
| Login | Password in clear | Password or key pair |
| Use today | Should be disabled | Standard for remote administration |

---

## 9. Honeypot ★

### What happens

A **honeypot** is a **decoy** system that looks valuable and vulnerable (for example a fake "core banking test server") but holds no real data. Genuine users have no reason to touch it, so **any** connection to it is suspicious. It helps the security team:
- detect attackers who are already inside the network;
- study their tools and methods;
- waste the attacker's time, away from real systems.

A network of honeypots is a **honeynet**. A honeypot must be isolated so that an attacker cannot use it as a stepping stone.

---

## 10. How to write the answer in the exam

For "What is a firewall? Explain its types and show it in a LAN diagram" (10 marks):
1. Definition in two lines, with "default deny".
2. The LAN diagram: Internet → router → firewall → switch → PCs/servers. If public servers are involved, draw the DMZ (two firewalls).
3. A short rule table with 3–4 rules.
4. Types of firewall as a table (packet filter, stateful, proxy, NGFW, WAF).
5. One line on its limits and the need for IDS/IPS and other layers.

For "IDS vs IPS", "site-to-site vs remote-access VPN" or "WPA2 vs WPA3": always answer with a table of at least 5 rows, then one bank example.

---

## Revision sheet

- Firewall: rules on IP, port, protocol; default deny; first match wins.
- Types: packet filter (header), stateful (connection), proxy (application), NGFW (all + IPS), WAF (web apps, stops SQLi and XSS). Reverse proxy hides the real web server.
- IDS: passive, alerts. IPS: inline, blocks. Signature = known attacks; anomaly = unusual behaviour.
- HTTPS = HTTP over TLS, port 443. Handshake: hello, certificate, verify, key exchange, symmetric session.
- Customer check: https, exact domain name, certificate issued to the bank, no warnings.
- VPN: site-to-site (networks, IPsec), remote access (user, SSL VPN). IPsec modes: transport, tunnel; AH, ESP.
- Segmentation: separate core banking, SWIFT/payments, ATM, office, DMZ; stops lateral movement.
- Wi-Fi: WEP (worst) < WPA < WPA2 (AES) < WPA3 (SAE, best).
- SIEM: collect, correlate, alert on logs; run by a SOC.
- SSH (22, encrypted) replaces Telnet (23, plain text).
- Honeypot: decoy; any access to it is suspicious.

## Practice questions

1. Draw a branch LAN with a firewall, and write a rule table that lets tellers reach the head office core banking system but blocks all inbound Internet connections.
2. Differentiate packet-filtering, stateful and application-level firewalls.
3. A bank's IPS blocked many genuine customers during a salary-day rush. What probably happened, and what would you change?
4. A customer gets an SMS with a link to "update KYC" on a site showing a padlock. Is the site safe? How should the customer check?
5. A staff PC at a branch is infected through a phishing email. Explain how network segmentation limits the damage.
6. Why should a bank use WPA2/WPA3 Enterprise rather than WPA2 Personal for staff Wi-Fi?
7. Differentiate IDS and IPS, and say which detection method can catch a zero-day attack.

<details>
<summary>Model answers</summary>

**1.** Diagram: Internet → router → firewall → switch → teller PCs, manager PC; VPN tunnel from the firewall to head office.

| No. | Source | Destination | Port | Action |
|---|---|---|---|---|
| 1 | Branch LAN | Head office core banking server | 443/TCP (VPN) | Allow |
| 2 | Branch LAN | Internet (via proxy) | 80, 443 | Allow |
| 3 | Internet | Branch LAN | Any | Deny |
| 4 | Any | Any | Any | Deny and log |

**2.**

| Point | Packet filter | Stateful | Application gateway (proxy) |
|---|---|---|---|
| Checks | Each packet's header alone | Packets as part of tracked connections | Full application content |
| Memory | None | State table | Session at application level |
| OSI layer | 3 (and 4 ports) | 4 | 7 |
| Speed | Fastest | Fast | Slowest |
| Security | Lowest | Medium | Highest; can filter URLs and commands |
| Example | Router ACL | Typical office firewall | Web proxy, reverse proxy |

**3.** False positives: the IPS, probably using anomaly detection, treated the sudden surge of genuine traffic as an attack and blocked it inline. Changes: tune the baseline and thresholds for known peak days; whitelist known patterns; put new rules in detect-only (IDS) mode first; add capacity and load balancing so peaks look less abnormal.

**4.** Not necessarily. The padlock only means the connection to that domain is encrypted; phishing sites also get certificates. The customer should check that the domain is exactly the bank's official domain, view the certificate to see it is issued to the bank, and preferably ignore links in SMS and open the bank's app or type the known address. Banks do not ask for KYC updates through SMS links.

**5.** The office zone is separated from the core banking, SWIFT and ATM zones by internal firewalls that allow only specific traffic (for example, the core banking application on one port through an application server). The malware cannot scan or connect to the database or SWIFT terminals directly, so it stays contained in the office zone, where the IDS/SIEM can detect its unusual traffic and the PC can be isolated.

**6.** Personal mode uses one shared passphrase: if one employee leaves or the passphrase leaks, everyone is exposed and the passphrase can be attacked offline. Enterprise mode authenticates each user individually through RADIUS (802.1X), so access can be revoked per person, logins are logged per user, and each session gets its own keys.

**7.**

| Point | IDS | IPS |
|---|---|---|
| Position | Passive, copy of traffic | Inline |
| Action | Alert only | Block |
| Delay | None | Small |
| Risk | Attack may succeed before response | False positives block genuine users |

Anomaly-based detection can catch a zero-day attack, because it looks for unusual behaviour rather than a known signature.

</details>

## Related

- [Secure network with a DMZ](01-secure-network-dmz.md)
- [Security basics](02-security-basics.md)
- [Payment systems](../../17-Fintech/notes/01-payment-systems.md), section 9.5: the 2016 heist
