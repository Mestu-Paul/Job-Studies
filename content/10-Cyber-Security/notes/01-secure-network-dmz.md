# Secure Network with a DMZ (bank example)

This note explains how an organisation, here a bank, arranges its network so that customers can reach its website from the Internet, while hackers still cannot reach the database of customer accounts. The same design applies to any organisation with public servers. It is a common written question in bank and other govt IT exams; for example, Bangladesh Bank AD (ICT) 2025 asked for a secure network with web, mail and DNS servers, a DMZ and firewalls.

Read sections 1 to 5 to understand the idea. Section 6 is the exam answer you write in the hall.

---

## 1. The problem a DMZ solves

### What happens

A bank has two kinds of servers:

- **Public servers** that outsiders must reach. Examples:
  - the internet-banking website, which customers open;
  - the mail server, which receives email from the whole world;
  - the DNS server, which tells the world the IP address of the bank's website.
- **Private servers** that outsiders must never reach. Examples:
  - the core banking database (account balances, customer details);
  - the application servers that run the banking logic;
  - staff computers.

Suppose all of these sat on one internal network. Opening the website to the Internet would then also open a path towards the database. If a hacker broke into the web server, the next machine they could touch would be the database.

The fix is to put the public servers in their **own separate zone**. This zone sits between the Internet and the private network, and it is guarded on both sides. That zone is the **DMZ**.

### Key points

- **DMZ** stands for "demilitarized zone". It is also called a **screened subnet** or **perimeter network**.
- The DMZ holds **only public-facing servers**: web, mail, DNS, and sometimes a reverse proxy or VPN gateway.
- The database and internal systems **never** go in the DMZ.
- The aim: even if a public server is hacked, the attacker is stuck in the DMZ and cannot walk into the internal network.

---

## 2. The diagram

This is the standard **two-firewall (dual-firewall) design**. Learn to draw this one.

```
                         INTERNET
                (customers, other mail servers, hackers)
                             |
                        [ Router ]
                             |
               +-----------------------------+
               |  PERIMETER FIREWALL         |   (outer firewall, Firewall 1)
               +-----------------------------+
                             |
     ================== DMZ (screened subnet) ==================
     |                       |                       |
 [ Web Server ]        [ Mail Server ]         [ DNS Server ]
 internet banking      (email relay)           (public DNS)
     ===========================================================
                             |
               +-----------------------------+
               |  INTERNAL FIREWALL          |   (inner firewall, Firewall 2)
               +-----------------------------+
                             |
     ================= INTERNAL NETWORK (LAN) ==================
     |                    |                       |
 [ Application     [ Database Server ]     [ Staff PCs /
   Server ]        (core banking data)       internal mail ]
     ===========================================================
```

Draw an IDS/IPS box next to each firewall if you have time. It earns extra marks. Section 5 explains it.

---

## 3. Why each part is there

| Part | Where | Why it is there |
|---|---|---|
| **Router** | Edge, facing the ISP | Connects the bank to the Internet and forwards packets towards the firewall. |
| **Perimeter firewall** | Between the Internet and the DMZ | Lets in **only** the traffic public services need (HTTPS on 443, mail on 25, DNS on 53) and blocks everything else from the Internet. |
| **DMZ** | Between the two firewalls | A separate zone for public servers, so a hacked public server cannot directly reach internal systems. |
| **Web server** | DMZ | Serves the internet-banking website to customers. It holds **no** account data itself; it asks the application server. |
| **Mail server** | DMZ | Receives email from outside, scans it for malware and spam, then passes it to the internal mail system. |
| **DNS server** | DMZ | Answers the public question "what is the IP address of the bank's website?". It holds only public records. |
| **Internal firewall** | Between the DMZ and the LAN | The second wall. It allows **only** specific DMZ servers to talk to specific internal servers on specific ports, and blocks everything else. |
| **Application server** | Internal LAN | Runs the banking logic (transfer, balance check). It is the only machine allowed to talk to the database. |
| **Database server** | Internal LAN, deepest point | Stores account and customer data. It is the most valuable asset, so it is the furthest from the Internet. |
| **Staff PCs** | Internal LAN | Bank employees work here. They are kept away from the Internet-facing zone. |

---

## 4. How traffic actually flows

### What happens when a customer checks their balance

1. The customer's browser asks the **DNS server** (in the DMZ) for the website's IP address.
2. The browser connects to the **web server** on HTTPS (port 443). The **perimeter firewall** allows this, because port 443 to the web server is permitted.
3. The web server cannot read the database itself. It sends a request to the **application server** inside the LAN. The **internal firewall** allows this, because it is one specific server talking to one specific server on one specific port.
4. The application server queries the **database**, gets the balance, and sends it back the same way.
5. The customer sees the balance. The customer's packets never touched the database directly.

### What happens when a hacker breaks into the web server

1. The hacker finds a bug in the website and takes control of the web server.
2. The hacker tries to connect from the web server to the database. The **internal firewall** blocks it, because the rule allows the web server to reach only the application server on its one port, not the database.
3. The hacker tries to scan the internal network. The internal firewall blocks this too, and the **IDS** raises an alert.
4. The damage stays limited to the DMZ. The security team restores the web server from a clean backup.

### Key points

- Traffic is always allowed **one zone at a time**: Internet to DMZ, DMZ to LAN. It is never allowed from the Internet straight to the LAN.
- **Least privilege:** each firewall rule opens only one exact source, destination and port. Everything else is denied by default ("deny all, then allow only what is needed").
- The internal network may start connections **outwards** to the DMZ, for example staff fetching mail. The DMZ may start connections **inwards** only for the few rules allowed.

### Example firewall rules (good for extra marks)

| Firewall | Source | Destination | Port | Action |
|---|---|---|---|---|
| Perimeter | Internet | Web server | 443 (HTTPS) | Allow |
| Perimeter | Internet | Mail server | 25 (SMTP) | Allow |
| Perimeter | Internet | DNS server | 53 (DNS) | Allow |
| Perimeter | Internet | Anything else | Any | **Deny** |
| Internal | Web server | Application server | One app port | Allow |
| Internal | Mail server | Internal mail server | 25 | Allow |
| Internal | DMZ | Database server | Any | **Deny** |
| Internal | Anything else | Anything else | Any | **Deny** |

---

## 5. Extra security parts you can add

Add these to the diagram if time allows. Each one is a quick extra mark.

| Part | Where | What it does |
|---|---|---|
| **IDS / IPS** | Behind each firewall | IDS (intrusion detection) **detects** and alerts; IPS (intrusion prevention) **detects and blocks** attacks the firewall lets through. |
| **WAF** (web application firewall) | In front of the web server | Blocks web attacks like SQL injection and XSS, which an ordinary firewall cannot understand. |
| **Reverse proxy / load balancer** | DMZ, in front of the web servers | Hides the real web servers and spreads customer load across several of them. |
| **VPN gateway** | DMZ | Lets staff working outside connect securely into the internal network. |
| **Separate zones inside the LAN** | Internal | ATM network, core banking and office PCs are kept in separate segments, so malware on an office PC cannot reach ATMs. |
| **SIEM / logging** | Internal | Collects logs from all firewalls and servers so attacks can be investigated. |

### Single-firewall design (know it exists)

A cheaper design uses **one firewall with three network ports**, called a **three-legged firewall**. One port goes to the Internet, one to the DMZ, and one to the internal LAN. It works, but if that single firewall is broken, everything is exposed. The **two-firewall design is more secure**, ideally with firewalls from two different vendors. Then one bug cannot defeat both walls. This is **defense in depth**.

---

## 6. Exam answer template (write this in the hall)

> **Q. Bangladesh Bank has web, mail and DNS servers and internal database servers. Design a secure network and explain it.**

1. **One-line idea:** "I will use a two-firewall DMZ architecture, so that public servers are isolated from the internal network and the database is never reachable from the Internet."
2. **Draw the diagram** from section 2. Label every box and both firewalls.
3. **Explain each component** in one line, using the table in section 3. Write at least the perimeter firewall, DMZ, web, mail, DNS, internal firewall, application server and database.
4. **Show one traffic flow**: the customer checking a balance, from section 4.
5. **Security features**, as short points:
   - default-deny firewall rules (least privilege);
   - HTTPS/TLS for customer traffic;
   - IDS/IPS and a WAF;
   - separate zones for ATM, core banking and office;
   - logging and monitoring.
6. **Conclusion:** "Even if a public server is compromised, the internal firewall stops the attacker from reaching the core banking database. This is defense in depth."

---

## Revision sheet

- **DMZ** = a separate zone between two firewalls for public servers only (web, mail, DNS).
- **Perimeter firewall** = Internet to DMZ; opens only 443, 25 and 53.
- **Internal firewall** = DMZ to LAN; opens only specific server-to-server ports; database blocked from the DMZ.
- **Database** = deepest inside; reachable only from the application server.
- **Principles** = least privilege, default deny, defense in depth, segmentation.
- **Extras** = IDS/IPS, WAF, reverse proxy, VPN gateway, SIEM.

## Self-check (without looking)

1. Why is the database never put in the DMZ?
2. Which ports does the perimeter firewall open, and for which servers?
3. If the web server is hacked, what stops the attacker from reaching the database?
4. What is the difference between an IDS and an IPS?
5. Why are two firewalls safer than one three-legged firewall?
6. Trace a customer's balance check from the browser to the database and back.

## Related
- [Security revision notes](../../../BB-AD-ICT-2026/02-Computer-Security/notes.md): firewall types, IDS/IPS, VPN.
- Plan: `Study-Plan/06-BB-Written-Plan.md` section 2a (past-paper pattern).
