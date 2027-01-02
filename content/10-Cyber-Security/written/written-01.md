# Cyber Security and Cryptography: Written Practice 01

16 questions, **10 marks** each. Answer in English, the way you will write in the exam.

**How to practise**
1. Write on paper. Give yourself 10 minutes the first time and **7 minutes** later.
2. Open the answer and mark yourself against the **marking points**.
3. If you score below 7, try again after 3 days.
4. In scenario questions, always answer in the order **identify → explain → immediate fix → long-term prevention**.

**How these questions were chosen.** The concepts come from four places:
- the Bangladesh Bank past written papers: AD (ICT) 2025, Assistant Programmer (AP) 2023 and AP 2019;
- the prelim MCQs in `BB-AD-ICT-2026/98-Question-Bank/`;
- the written-question lists of the coaching material;
- questions that are common in bank IT exams.

For each question, the concept and the question type match a past or listed question, but the data and the wording are new. The "Seen in" column shows where the concept came from. **New** means a likely gap that has not been asked yet.

| Q | Topic | Type | Seen in | Priority | Score 1 | Score 2 |
|---|---|---|---|---|---|---|
| 1 | CIA triad, which attack breaks which goal | Theory + examples | AP 2023, prelim MCQ ×2, coaching list | ★★★ | | |
| 2 | Secure bank network with DMZ and two firewalls | Draw and explain | AD 2025, AP 2019, coaching list | ★★★ | | |
| 3 | Firewall types, IDS vs IPS | Compare + placement | AP 2019, prelim MCQ, coaching list | ★★★ | | |
| 4 | Ransomware from an email attachment | Scenario | AP 2019 (malware), coaching list | ★★★ | | |
| 5 | Salary-day outage: DDoS or not? | Scenario | Coaching list | ★★★ | | |
| 6 | Fake emails from the bank's own domain | Scenario | Coaching list (phishing) + **New** (SPF/DKIM/DMARC) | ★★ | | |
| 7 | SQL injection and XSS on an internet-banking portal | Scenario + code | Coaching list | ★★★ | | |
| 8 | Insider fraud and data leak over HTTPS | Scenario | Coaching list, bank IT common | ★★ | | |
| 9 | SIM swap and OTP theft in mobile banking; MFA | Scenario | Coaching list | ★★ | | |
| 10 | Symmetric vs asymmetric; DES, 3DES, AES | Compare | Coaching list, prelim MCQ | ★★★ | | |
| 11 | RSA with small numbers | Numeric | Coaching list | ★★★ | | |
| 12 | Diffie-Hellman with numbers and the MITM attack | Numeric + scenario | AP 2023, coaching list | ★★★ | | |
| 13 | Hash functions, hashing vs encryption, storing passwords | Theory + applied | AP 2023, coaching list | ★★★ | | |
| 14 | Digital signature, certificate and PKI | Process + diagram | Prelim MCQ ×3, coaching list | ★★★ | | |
| 15 | Which OSI layer encrypts; how TLS works | Theory | AP 2023, coaching list | ★★ | | |
| 16 | Caesar, Vigenère and rail fence | Numeric | Coaching list | ★★ | | |

**Pattern coverage:**
- **15 of 16 questions (94%)** are on a concept and question type that was asked in a Bangladesh Bank paper, asked in the prelim, or appears on the coaching lists.
- One part is a deliberate gap: SPF/DKIM/DMARC in Q6.

Notes: [README](../README.md).

---

## Q1. Explain the CIA triad with banking examples. For each of the following, state which goal is violated and why: (a) an attacker captures Wi-Fi traffic in a branch; (b) a customer's loan amount is changed in the database; (c) the internet-banking site is flooded on the last working day of the month; (d) a teller views a celebrity's account statement out of curiosity.

<details><summary>Answer</summary>

The **CIA triad** names the three goals of information security. Every security control protects at least one of them.

| Goal | Meaning | Bank example | Typical controls |
|---|---|---|---|
| **Confidentiality** | Only authorised people can read the data | Account balance, card number and PIN are hidden from others | Encryption, access control, MFA, data masking |
| **Integrity** | Data is not changed without authorisation, and any change can be detected | A BDT 10,000 transfer must not become BDT 100,000 | Hashing, digital signatures, maker-checker, audit logs |
| **Availability** | Authorised users can use the system when they need it | ATMs and internet banking work 24/7 | Redundancy, backups, DR site, DDoS protection, UPS |

**The four cases:**

| Case | Goal violated | Why |
|---|---|---|
| (a) Wi-Fi traffic captured (eavesdropping, sniffing) | **Confidentiality** | The attacker reads data. Nothing is changed or stopped. |
| (b) Loan amount changed | **Integrity** | The data was modified without authorisation. |
| (c) Site flooded (DDoS) | **Availability** | Genuine customers cannot use the service. |
| (d) Teller views an account out of curiosity | **Confidentiality** | A user who has a login still has no need-to-know for this account. This is an insider breach, and least privilege plus audit logs prevent it. |

**Trade-off:** the three goals can pull against each other. Very strict access (for confidentiality) can slow staff down (availability). A bank balances them by risk.

Many texts add **authenticity** and **non-repudiation**; a digital signature gives both.

**Marking points:** the three definitions (3); a bank example and controls for each (3); four cases correct with reasons (4).

Note: [02-security-basics §1](../notes/02-security-basics.md)
</details>

---

## Q2. A bank wants to host its internet-banking web server, a public email gateway and a DNS server, while keeping its core banking database fully protected from the Internet. Design the network with a diagram. Explain the role of each part and how a customer's request flows.

<details><summary>Answer</summary>

**Design idea:** put every server that the public must reach into a **DMZ** (demilitarised zone). The DMZ is a separate network between two firewalls. The internal network, where the core banking database lives, is never reachable directly from the Internet.

```
   Internet
      |
  [Router] ── ISP link 1 / ISP link 2 (redundancy)
      |
 [External firewall]  allows only 443 (HTTPS), 25 (SMTP), 53 (DNS) to the DMZ
      |
 ┌────┴──────────── DMZ ─────────────────┐
 │ Web/app server   Mail gateway   DNS  │   + WAF in front of the web server
 └────┬──────────────────────────────────┘
      |
 [Internal firewall]  allows only app server → DB on port 1521/1433; denies all else
      |
 ┌────┴──────── Internal LAN (VLANs) ───────────┐
 │ Core banking DB │ Staff PCs │ ATM switch │ Admin │
 └───────────────────────────────────────────────┘
      IDS/IPS sensors on both firewall links; logs go to a SIEM
```

**Role of each part:**
- **External firewall:** allows only the needed public ports into the DMZ and blocks everything else (default deny).
- **DMZ servers:** they are exposed to the public. If one is hacked, the attacker is still outside the internal network.
- **Internal firewall:** the second wall. Only the web/app server may talk to the database, and only on the database port. DMZ hosts can never start a connection to staff PCs.
- **Database:** in the internal zone, with no Internet route at all.
- **Segmentation (VLANs):** ATM, core banking, staff and admin networks are kept apart, so a virus on a staff PC cannot reach the ATM switch.
- **IDS/IPS, WAF, SIEM:**
  - the IDS/IPS detects or blocks attack traffic;
  - the WAF stops SQL injection and XSS;
  - the SIEM collects logs for the SOC.
- **Using two different firewall vendors** is defence in depth: one bug cannot open both walls.

**Flow of a request:**
1. The customer's browser opens HTTPS (port 443) to the bank's public IP.
2. The external firewall allows it to the web server in the DMZ.
3. The web/app server needs the balance, so it sends a query through the internal firewall to the database (the only allowed path).
4. The database answers the app server. The app server builds the page and sends it back to the customer.
5. At no point does the customer touch the database.

**Marking points:** a correct diagram with two firewalls and the zones (4); the role of each component (3); the flow of a request (2); extras such as a WAF, IDS, segmentation or redundancy (1).

Note: [01-secure-network-dmz](../notes/01-secure-network-dmz.md), [06-network-defence §1, §5](../notes/06-network-defence.md)
</details>

---

## Q3. What is a firewall? Explain packet-filtering, stateful-inspection, application-level (proxy) and next-generation firewalls. Differentiate IDS and IPS, and show where each sits in a branch network.

<details><summary>Answer</summary>

A **firewall** is a hardware or software system that allows or blocks traffic between networks according to a **rule set**. Its default rule should be **deny all**, with only the needed traffic allowed.

| Type | Works at | What it checks | Strength / weakness |
|---|---|---|---|
| **Packet filter** | Layer 3–4 | Each packet alone: source/destination IP, port, protocol | Fast and cheap; does not remember connections and does not see content |
| **Stateful inspection** | Layer 3–4 + a state table | Whether a packet belongs to a connection that started correctly (it tracks the SYN, SYN-ACK, ACK handshake) | Blocks fake "reply" packets; still blind to content |
| **Application / proxy** | Layer 7 | The real content (HTTP commands, URLs). The client talks to the proxy, and the proxy talks to the server | Deep checking and hides internal hosts; slower. A **reverse proxy** sits in front of the bank's web servers |
| **Next-generation (NGFW)** | Layers 3–7 | Stateful inspection plus application awareness, a built-in IPS, user identity and TLS inspection | Most complete; costly |

**IDS vs IPS:**

| Point | IDS (intrusion detection) | IPS (intrusion prevention) |
|---|---|---|
| Action | Detects and **alerts** | Detects and **blocks** |
| Placement | Out of band: gets a **copy** of the traffic (SPAN or mirror port) | **Inline**: the traffic passes through it |
| If it fails | The network still works | It can cut traffic (so it is set to fail-open or fail-closed) |
| Risk of a false positive | Only a false alarm | Genuine traffic gets blocked |
| Detection methods | Signature-based (known attacks) and anomaly-based (unusual behaviour; can catch zero-days) | Same |

**Branch placement:**
```
Internet/WAN ── [Firewall] ── [IPS inline] ── [Core switch] ── PCs, servers
                                                   │ SPAN port
                                                 [IDS]
```

**Marking points:** the definition and default deny (1); the four types with their layer (4); five or more IDS vs IPS differences (3); a placement diagram (2).

Note: [06-network-defence §1–2](../notes/06-network-defence.md)
</details>

---

## Q4. Scenario: At 9:40 am an officer in a branch opens an email attachment named `Statement_Dec.pdf.exe`. Within 20 minutes, files on his PC and on a shared drive change to `.locked`, and a note demands payment in Bitcoin. (a) Identify the attack and how it got in. (b) Give the immediate response steps in order. (c) How should the bank prevent a repeat?

<details><summary>Answer</summary>

**(a) Identification:**
- This is **ransomware**. It encrypts files and demands a ransom for the key.
- It came in by **phishing**. The double extension `.pdf.exe` hid an executable, because Windows hides known extensions, so the officer saw only "Statement_Dec.pdf".
- It spread to the shared drive because the officer's account had **write access** to that drive.

**(b) Immediate response, in order:**
1. **Isolate:** unplug the PC from the LAN and Wi-Fi at once. Do not switch it off, because memory may hold evidence or the key. Disable the officer's account and the shared-drive access.
2. **Contain:** find other infected hosts through EDR or antivirus alerts and network logs. Block the malware's command-and-control IPs and the sender's address at the firewall and the mail gateway. Remove the email from every mailbox.
3. **Escalate:** inform the IT security team and the CISO, start the incident response plan, and report to Bangladesh Bank / BGD e-GOV CIRT as the rules require.
4. **Preserve evidence:** keep the logs, the ransom note, the email and a disk image.
5. **Eradicate:** wipe and rebuild the infected machines from clean images, and patch the hole the malware used.
6. **Recover:** restore the files from the **last clean offline backup**. Check the backup first, then watch the network closely.
7. **Do not pay:** paying does not guarantee the key, it funds crime, and it marks the bank as a payer.
8. **Lessons learned:** write a report and update the controls.

**(c) Prevention:**
- Email filtering and sandboxing; block executable attachments; show file extensions.
- Staff **awareness training** and phishing drills.
- **Least privilege** on shares, so one user cannot encrypt everything.
- **3-2-1 backups** with an offline or immutable copy, tested regularly.
- Patching, EDR or antivirus, application whitelisting, and network segmentation.

**Marking points:** identification and entry route (2); ordered response steps with the "why" (5); prevention (3).

Note: [03-attacks §1–3](../notes/03-attacks.md)
</details>

---

## Q5. Scenario: On salary day, from 10 am, customers report that internet banking is "very slow" or "times out". The server team says CPU and database locks are normal, but the Internet link is at 100% and the firewall's connection table is full. Most traffic comes from thousands of foreign IPs sending SYN packets that never complete. (a) Diagnose the problem. Could it simply be heavy salary-day load or a database deadlock? (b) Explain the attack. (c) Give the immediate and long-term fixes.

<details><summary>Answer</summary>

**(a) Diagnosis:**
- It is a **DDoS attack**, specifically a **SYN flood** that fills the connection table, plus a volumetric flood that fills the link.
- **Not a database deadlock:** a deadlock shows up as locks waiting on each other and blocked transactions in the database, with the link normal. Here the locks are normal.
- **Not genuine load:**
  - genuine salary-day users come from local IPs and complete their logins;
  - here thousands of foreign IPs send half-open connections that never finish the handshake.
- Symptom summary: link full + state table full + incomplete handshakes + unusual sources = DDoS.

**(b) How a SYN flood works:**
```
Normal:  Client ─SYN─► Server ─SYN-ACK─► Client ─ACK─► (connection open)
Attack:  Bot ─SYN (fake IP)─► Server ─SYN-ACK─► nowhere ... waits ... slot held
```
- Each fake SYN makes the server or firewall reserve a slot and wait for the final ACK, which never comes.
- Thousands per second fill the table, so genuine customers get no slot.
- **DDoS** means the traffic comes from many machines (a **botnet**), so blocking one IP does not help.
- DoS vs DDoS: one source vs many sources. DDoS is harder to block and larger.

**(c) Fixes:**

*Immediate:*
- Call the ISP or the DDoS scrubbing service to filter upstream. The bank's own link is already full, so the filtering has to happen before the traffic reaches the bank.
- Turn on **SYN cookies** (the server keeps no state until the ACK arrives), lower the SYN timeout, and rate-limit per IP.
- Temporarily geo-block or filter the attack sources; give priority to local and known customer traffic.
- Tell customers about other channels (ATM, app, branch).

*Long-term:*
- Contract an always-on DDoS protection or CDN service; keep spare bandwidth and two ISPs.
- Put load balancers in front of several web servers; use a WAF against HTTP floods.
- Set up SIEM monitoring with a traffic baseline, so spikes are caught early.
- Keep a DDoS runbook and test it before predictable peaks such as salary day and Eid.

**Marking points:** correct diagnosis with a reason for ruling out deadlock and load (3); the SYN flood explained with a diagram (3); immediate fixes (2); long-term fixes (2).

Note: [03-attacks §4](../notes/03-attacks.md)
</details>

---

## Q6. Scenario: Customers of a bank receive emails that show the sender as `alert@bank-name.com.bd`, the bank's real domain. The emails ask them to "re-verify" their card at a link, and several customers lose money. The bank never sent these emails. (a) What attack is this, and why did the emails look genuine? (b) Explain how SPF, DKIM and DMARC stop it. (c) What else should the bank do?

<details><summary>Answer</summary>

**(a) The attack:**
- This is **phishing with email (domain) spoofing**.
- SMTP, the mail protocol, does **not check** the "From" address. Anyone can write any sender address, just as anyone can write any return address on a paper envelope.
- The bank's domain had no published email-authentication policy. So receiving mail servers had no way to tell that these messages were fake, and they delivered them.

**(b) The three checks:**

| Record | Question it answers | How |
|---|---|---|
| **SPF** (Sender Policy Framework) | Is this **server** allowed to send mail for the domain? | The bank publishes a DNS TXT record listing its real mail servers' IPs. The receiver checks the sending IP against the list. |
| **DKIM** (DomainKeys Identified Mail) | Was the mail really signed by the domain, and was it **changed** on the way? | The bank's mail server signs each mail with a **private key**. The public key is in DNS. The receiver verifies the signature. |
| **DMARC** | What should the receiver **do** if SPF or DKIM fails, and does the visible "From" domain match? | A DNS policy: `p=none` (only report), `p=quarantine` (spam folder), or `p=reject` (refuse). The receiver also sends reports back to the bank. |

```
Fake mail from attacker's server
   → receiver checks SPF: IP not in the bank's list → FAIL
   → checks DKIM: no valid bank signature → FAIL
   → checks DMARC of bank-name.com.bd: p=reject → mail refused
```

Start with `p=none` to see the reports, then move to `reject`.

**(c) Other steps:**
- Take down the fake site with the hosting provider or registrar, and block the link.
- Block the affected cards and reverse what can still be reversed.
- Warn customers by SMS and on the website: "The bank never asks for card details, PIN or OTP by email."
- Watch for look-alike domains (e.g. `bank-narne.com`) and register the common ones.
- Enforce MFA and transaction alerts; report the case to the regulator and the CIRT.

**Marking points:** identification and why SMTP allows it (2); SPF, DKIM and DMARC, each correct (6); other steps (2).

Note: [03-attacks §3, §10](../notes/03-attacks.md)
</details>

---

## Q7. Scenario: A penetration tester types `' OR '1'='1' --` in the username box of a bank's internet-banking login and gets in without a password. Later, a customer's "nickname" field containing `<script>` code runs in the browser of a call-centre agent who opens that profile. (a) Identify the two attacks and explain why each works. (b) Show the vulnerable code for the login, and fix it. (c) List the prevention steps for both.

<details><summary>Answer</summary>

**(a) The two attacks:**
1. **SQL injection (SQLi):** user input is joined straight into an SQL string, so the input changes the **meaning of the query**.
2. **Stored (persistent) XSS:** the application saves the script in the database and later shows it in a page without encoding it. The agent's browser runs it. The script can steal the agent's session cookie or act as the agent.

**Why the login breaks:**
```sql
-- built by code:  "SELECT * FROM users WHERE username='" + u + "' AND password='" + p + "'"
SELECT * FROM users WHERE username='' OR '1'='1' --' AND password='anything'
```
`'1'='1'` is always true, and `--` turns the password check into a comment. The query returns every row, so the login succeeds as the first user, often the admin.

**(b) Vulnerable code and the fix (Java):**
```java
// Vulnerable
String q = "SELECT * FROM users WHERE username='" + u + "' AND pass_hash='" + h + "'";
ResultSet rs = stmt.executeQuery(q);

// Fixed: parameterised query (prepared statement)
PreparedStatement ps = con.prepareStatement(
        "SELECT * FROM users WHERE username = ? AND pass_hash = ?");
ps.setString(1, u);
ps.setString(2, h);
ResultSet rs = ps.executeQuery();
```
The query shape is fixed first. Input is sent only as **data**, so `' OR '1'='1'` is treated as a strange username, not as SQL.

**(c) Prevention:**

| SQL injection | XSS |
|---|---|
| Prepared statements or stored procedures | **Output encoding**: `<` becomes `&lt;` when the value is shown |
| Whitelist input validation (length, type) | Input validation; allow only safe characters in a nickname |
| Least-privilege DB account (no DROP, no access to other schemas) | Content-Security-Policy header |
| No detailed DB errors shown to users | `HttpOnly` and `Secure` cookies, so a script cannot read them |
| A WAF in front; regular VAPT | A WAF; use a framework that escapes by default |

**Marking points:** both attacks named and explained (3); the injected query explained (2); a correct prepared-statement fix (3); prevention lists (2).

Note: [03-attacks §6–7](../notes/03-attacks.md)
</details>

---

## Q8. Scenario: An audit finds that a loan officer approved 14 fake small loans over 18 months and was also the person who disbursed them. In the same month, the SIEM shows a staff PC uploading 6 GB of customer data over HTTPS to a personal cloud-storage site after office hours. (a) What kinds of threat are these? Why did the firewall not stop the upload? (b) Which controls would have prevented or detected each? (c) Explain job rotation and mandatory leave.

<details><summary>Answer</summary>

**(a) Identification:**
- Both are **insider threats**: attacks by people who already have legitimate access.
- Case 1 is **fraud** caused by **no separation of duties**. One person both made and approved the same transaction.
- Case 2 is **data exfiltration**.
- The firewall allowed it because HTTPS on port 443 is normal traffic and the content is **encrypted**. A port-based firewall sees only "allowed traffic to a web site", and it cannot read what is inside.

**(b) Controls:**

| Case | Prevent | Detect |
|---|---|---|
| Fake loans | **Separation of duties** and **maker-checker** (one person enters, another approves); **least privilege**; limits that need a second approval | Audit trails; exception reports (the same user makes and approves, many loans just under the approval limit); **job rotation** and **mandatory leave** |
| Data upload | **DLP** (data loss prevention); block personal cloud storage with a web proxy or URL filtering; **TLS inspection** at an NGFW; disable USB; give access to customer data only on need-to-know; encrypt data at rest | SIEM/**UEBA** alert on a large upload, an unusual destination or after-hours activity; database activity monitoring |

**(c) Job rotation and mandatory leave:**
- Many frauds need the fraudster to be present **every day**, to hide entries, roll over fake loans or answer queries.
- **Mandatory leave:** the officer must take, say, 10 days of leave in a row. During that time another person handles the desk, and the hidden entries come to the surface.
- **Job rotation:** staff are moved to other desks periodically. A new person reviews the old work with fresh eyes, and collusion is harder to keep going.
- The Barings Bank collapse in 1995 happened partly because one trader controlled both trading and settlement, and no one reviewed his books.

**Marking points:** insider threats identified, and why HTTPS passed the firewall (2); prevent and detect controls for each case (5); job rotation and mandatory leave (3).

Note: [03-attacks §14](../notes/03-attacks.md), [02-security-basics §5](../notes/02-security-basics.md)
</details>

---

## Q9. Scenario: A mobile-banking customer's phone suddenly shows "No service". Within an hour, BDT 80,000 is transferred from the account using OTPs sent by SMS. (a) Identify the attack and explain the steps the attacker took. (b) What is MFA? Why is SMS-OTP a weak second factor? (c) How does TOTP work, and what controls should the bank add?

<details><summary>Answer</summary>

**(a) A SIM swap attack:**
1. The attacker collects the victim's details (name, NID number, phone number) through phishing, social media or a leaked database.
2. The attacker goes to the mobile operator with a fake NID or a bribed insider and gets a **new SIM for the victim's number**.
3. The victim's old SIM stops working, which is why the phone showed "No service".
4. All SMS, including the **bank OTPs**, now go to the attacker. With the PIN or password (already stolen by phishing), the attacker logs in and transfers the money.

**(b) MFA:** logging in needs two or more factors from **different categories**:
- something you **know** (PIN, password);
- something you **have** (phone, token, card);
- something you **are** (fingerprint, face).

A password plus a security question is still one factor, because both are "know".

SMS-OTP is weak because it depends on the phone number, not the device. It can be stolen by:
- a SIM swap;
- SS7 network attacks;
- SMS-reading malware;
- social engineering ("tell me the OTP I just sent").

**(c) TOTP (time-based one-time password):**
- The app and the server share a **secret key** when the device is registered.
- Every 30 seconds both compute `code = HMAC(secret, current_time / 30)` and cut it to 6 digits.
- The codes match without anything being sent, so a SIM swap does not help the attacker: the secret is in the app on the real phone.

**Bank controls:**
- **Device binding:** the app works only on the registered phone; a new device needs branch or video verification.
- A **cooling period**: low limits for 24–48 hours after a SIM change or a new device. The bank can get the SIM-change flag from the operator.
- Transaction limits, alerts and velocity checks (many transfers in a short time).
- Session timeout and account lockout after failed attempts.
- Customer awareness: never share an OTP or PIN.

**Marking points:** SIM swap named with its steps (3); MFA factors and the weakness of SMS-OTP (3); TOTP mechanism (2); bank controls (2).

Note: [03-attacks §13](../notes/03-attacks.md), [02-security-basics §4](../notes/02-security-basics.md)
</details>

---

## Q10. Differentiate symmetric and asymmetric key cryptography. Why do real systems use both together? Compare DES, 3DES and AES, and explain why DES is vulnerable to a brute-force attack.

<details><summary>Answer</summary>

| Point | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared secret key | A key pair: public and private |
| Speed | Very fast | 100–1,000 times slower |
| Key distribution | Hard: the key must reach the other side secretly | Easy: the public key can be published |
| Keys for n users | n(n−1)/2 (50 users → 1,225) | 2n (50 users → 100) |
| Gives | Confidentiality | Confidentiality, key exchange, **digital signatures** |
| Examples | DES, 3DES, AES, RC4 | RSA, ECC, Diffie-Hellman, DSA |

**Hybrid use:**
- Asymmetric crypto is too slow for bulk data, and symmetric crypto cannot share its key safely. So real systems do both:
  1. they use asymmetric crypto (RSA or ECDHE) to agree a random **session key**;
  2. then they use AES with that key for the actual data.
- HTTPS, VPNs and PGP all work this way.

**DES, 3DES and AES:**

| Point | DES | 3DES | AES |
|---|---|---|---|
| Year | 1977 | 1998 | 2001 (Rijndael) |
| Block size | 64 bits | 64 bits | 128 bits |
| Key | 56 bits | 112 or 168 bits | 128, 192 or 256 bits |
| Structure | Feistel, 16 rounds | DES three times (encrypt–decrypt–encrypt) | Substitution–permutation, 10/12/14 rounds |
| Speed | Fast | Three times slower than DES | Fast, with hardware support (AES-NI) |
| Status | Broken | Retired (phased out) | Current standard |

**Why DES falls to brute force:**
- A 56-bit key has 2⁵⁶ ≈ 7.2 × 10¹⁶ possible keys.
- Special hardware broke DES in less than a day as early as 1998–99.
- AES-128 has 2¹²⁸ ≈ 3.4 × 10³⁸ keys, which is 2⁷² times more work. That is far beyond any computer.
- Every extra bit of key doubles the brute-force work.

**Marking points:** the symmetric vs asymmetric table (4); the hybrid explanation (2); the DES/3DES/AES comparison (3); the brute-force reason with numbers (1).

Note: [04-cryptography §2, §4](../notes/04-cryptography.md)
</details>

---

## Q11. In RSA, p = 7, q = 17 and e = 5. (a) Find n, φ(n) and the private key d. (b) Encrypt M = 10. (c) Decrypt the ciphertext and show that you get 10 back. (d) Why is RSA safe in practice even though the algorithm is public?

<details><summary>Answer</summary>

**(a) Keys:**
- n = p × q = 7 × 17 = **119**
- φ(n) = (p − 1)(q − 1) = 6 × 16 = **96** (Euler's totient)
- Check e: gcd(5, 96) = 1 ✓
- d must satisfy e × d ≡ 1 (mod 96). Try k × 96 + 1 until it is divisible by 5:

| k | k × 96 + 1 | ÷ 5? |
|---|---|---|
| 1 | 97 | no |
| 2 | 193 | no |
| 3 | 289 | no |
| 4 | 385 | yes: 385 ÷ 5 = **77** |

So **d = 77**. Check: 5 × 77 = 385 = 4 × 96 + 1 ✓

Public key = (5, 119); private key = (77, 119).

**(b) Encryption:** C = Mᵉ mod n = 10⁵ mod 119.
- 10² = 100
- 10⁴ = 100² = 10000 → 10000 − 84 × 119 = 10000 − 9996 = 4
- 10⁵ = 4 × 10 = 40

**C = 40**

**(c) Decryption:** M = 40⁷⁷ mod 119. Since 77 = 64 + 8 + 4 + 1, square repeatedly:

| Power | Value mod 119 |
|---|---|
| 40¹ | 40 |
| 40² | 1600 → 53 |
| 40⁴ | 53² = 2809 → 72 |
| 40⁸ | 72² = 5184 → 67 |
| 40¹⁶ | 67² = 4489 → 86 |
| 40³² | 86² = 7396 → 18 |
| 40⁶⁴ | 18² = 324 → 86 |

Multiply the needed powers: 40⁶⁴ × 40⁸ × 40⁴ × 40¹ = 86 × 67 × 72 × 40
- 86 × 67 = 5762 → 50
- 50 × 72 = 3600 → 30
- 30 × 40 = 1200 → **10** ✓

**(d) Why it is safe:**
- To find d, the attacker needs φ(n), and for that they need p and q, so they must **factor n**.
- Factoring 119 is easy, but a real n is 2048 bits (over 600 digits). No known method can factor it in practical time.
- So security rests on key length, not on a secret algorithm (Kerckhoffs's principle).
- Keys shorter than 2048 bits are no longer accepted.

**Marking points:** n and φ (2); d with working (3); encryption (2); decryption shown (2); the factoring reason (1).

Note: [04-cryptography §5](../notes/04-cryptography.md)
</details>

---

## Q12. Two bank officers use Diffie-Hellman with p = 31 and g = 3. Officer A picks the secret a = 4 and officer B picks b = 9. (a) Compute the public values and the shared key. (b) An attacker on the network path picks her own secret m = 5 and replaces the public values. Show with numbers the keys she shares with each officer, and explain why neither officer notices. (c) How is this attack prevented?

<details><summary>Answer</summary>

**(a) Normal exchange:**
- A = gᵃ mod p = 3⁴ mod 31 = 81 mod 31 = **19**
- B = gᵇ mod p = 3⁹ mod 31. Working: 3⁴ = 19, 3⁸ = 19² = 361 → 20, and 3⁹ = 20 × 3 = 60 → **29**
- Officer A: K = Bᵃ = 29⁴ mod 31. Since 29 ≡ −2, (−2)⁴ = **16**
- Officer B: K = Aᵇ = 19⁹ mod 31. Working: 19² → 20, 19⁴ → 28, 19⁸ → 9, and 19⁹ = 9 × 19 = 171 → **16** ✓
- The shared key is **16**. The values 4, 9 and 16 never crossed the network.
- An eavesdropper sees 31, 3, 19 and 29. To get the key they would have to solve 3ˣ ≡ 19 (mod 31). This is the **discrete logarithm problem**, which is infeasible for large p.

**(b) Man-in-the-middle:** the attacker computes M = 3⁵ mod 31 = **26**.

```
Officer A ── sends 19 ──►  ATTACKER  ── sends 26 ──► Officer B
Officer A ◄── gets 26 ──   ATTACKER  ◄── sends 29 ── Officer B
```

| Link | Attacker computes | Officer computes | Key |
|---|---|---|---|
| A ↔ attacker | 19⁵ mod 31 = 5 | A: 26⁴ mod 31 = 5 | **5** |
| attacker ↔ B | 29⁵ mod 31 = 30 | B: 26⁹ mod 31 = 30 | **30** |

- Each officer finishes the protocol normally and gets a working key, so nothing looks wrong.
- The attacker decrypts each message from A with key 5, reads or changes it, and re-encrypts it with key 30 for B (and the other way round).
- The root cause: plain Diffie-Hellman has **no authentication**. A has no proof that 26 came from B.

**(c) Prevention:**
- **Authenticate** the public values. Each side **digitally signs** its value with its private key, and the other side verifies the signature with a public key from a **CA certificate**. The attacker cannot sign 26 as B.
- This is authenticated DH, as used in TLS (ECDHE plus a certificate), IPsec IKE and SSH host keys.
- Other options: pre-shared keys, or comparing key fingerprints over a separate channel.

**Marking points:** A, B and K correct with working (4); MITM numbers and diagram (4); authentication as the fix (2).

Note: [04-cryptography §6–7](../notes/04-cryptography.md)
</details>

---

## Q13. What is a cryptographic hash function? State its properties. Differentiate hashing and encryption. A bank stores customer passwords as plain SHA-256 hashes: what is wrong with this, and what is the correct method?

<details><summary>Answer</summary>

A **cryptographic hash function** turns input of any size into a **fixed-size digest**: SHA-256 always gives 256 bits. It is a one-way "fingerprint" of the data.

**Properties:**
1. **Deterministic:** the same input always gives the same hash.
2. **Fixed output size**, whatever the input size.
3. **Pre-image resistance (one-way):** from a hash you cannot find the input.
4. **Second pre-image resistance:** given one input, you cannot find another input with the same hash.
5. **Collision resistance:** you cannot find any two inputs with the same hash.
6. **Avalanche effect:** a tiny change gives a completely different hash. SHA-256, first 16 hex digits:
   - `Pay BDT 1000 to A/C 1234` → `6aeaa7f82f7aa4fb…`
   - `Pay BDT 9000 to A/C 1234` → `c16c07e69b6205f1…`

Algorithms: MD5 (128-bit, broken), SHA-1 (160-bit, broken), **SHA-256 / SHA-3** (current).

Uses: checking integrity of files and messages, digital signatures, password storage, blockchain.

**Hashing vs encryption:**

| Point | Hashing | Encryption |
|---|---|---|
| Direction | One-way | Two-way (it can be decrypted) |
| Key | None | Needs a key |
| Output size | Fixed | About the size of the input |
| Goal | **Integrity** | **Confidentiality** |
| Example | SHA-256 of a file | AES-encrypted file |

**Problems with plain SHA-256 passwords:**
- **No salt**, so two customers with the same password have the **same hash**. Cracking one cracks all of them.
- **Rainbow tables:** precomputed hash → password lists reverse common passwords instantly.
- SHA-256 is **fast**: a GPU can try billions of guesses per second, which makes brute force and dictionary attacks cheap.

**Correct method:**
- Add a unique random **salt** (e.g. 16 bytes) for each user.
- Use a deliberately **slow, adaptive** password hash: **bcrypt, scrypt, Argon2 or PBKDF2**, with a work factor.
- Store `salt + hash`. At login, recompute the hash with the stored salt and compare.
- Optionally add a **pepper**: a secret kept outside the database, e.g. in an HSM.
- Never store passwords encrypted with a reversible key.

**Marking points:** the definition (1); five or more properties (3); hashing vs encryption (3); the problem and the correct salted slow hash (3).

Note: [04-cryptography §8](../notes/04-cryptography.md)
</details>

---

## Q14. A branch sends a daily signed payment file to the head office. (a) Explain with a diagram how the digital signature is created and verified. Which security goals does it provide? (b) How does the head office know that the public key really belongs to the branch? Explain the digital certificate, the CA and PKI. (c) If the branch's private key is stolen, what can the attacker do, and what must the bank do?

<details><summary>Answer</summary>

**(a) Signing and verifying:**
```
BRANCH (sender)                                  HEAD OFFICE (receiver)
file ──► SHA-256 ──► H1                          file' ──► SHA-256 ──► H2
               │                                                          │
      encrypt H1 with branch PRIVATE key         decrypt signature with    │
               ▼                                 branch PUBLIC key ─► H1   │
          signature ───── file + signature ─────►            compare H1 = H2 ?
```
- H1 = H2: the file is genuine and unchanged.
- H1 ≠ H2: it was altered, or it was not signed by the branch, so reject it.

The signature gives:
- **Authentication:** only the branch holds the private key.
- **Integrity:** any change alters the hash.
- **Non-repudiation:** the branch cannot later deny sending the file.

It does **not** give confidentiality. For that, also encrypt the file, e.g. with the head office's public key or with AES.

**(b) Certificate, CA and PKI:**
- A **digital certificate** (X.509) is an electronic document that binds a **public key to an identity**. It contains the owner's name, the public key, the validity dates, the serial number and the issuer, and it is **signed by a Certificate Authority**.
- A **CA** is a trusted third party. It checks the identity of whoever asks for a certificate (who sends a CSR, a certificate signing request) and signs the certificate. Receivers trust the CA's own key, which is already stored (a root certificate).
- **PKI** (public key infrastructure) is the whole system:
  - the CA;
  - the **RA** (registration authority, which checks identity);
  - certificates;
  - the repository;
  - revocation through a **CRL** or **OCSP**;
  - the policies.
- In Bangladesh the **CCA** (Controller of Certifying Authorities) licenses the CAs.
- The verification chain: root CA → intermediate CA → branch certificate. The head office checks each signature, the dates and the revocation status, and only then uses the branch's public key.

| Digital signature | Digital certificate |
|---|---|
| Proves who signed this document | Proves whose public key this is |
| Made by the sender with their private key | Issued by a CA |
| Different for each document | One per key pair, valid for 1–2 years |

**(c) Stolen private key:**
- The attacker can **sign fake payment files** that verify as genuine.
- On a TLS server, they could impersonate the server. If the server does not use forward secrecy, they could also decrypt recorded traffic.
- The bank must:
  1. **revoke** the certificate at once (CRL/OCSP);
  2. generate a new key pair and get a new certificate;
  3. investigate how the key leaked and review recently signed files;
  4. keep private keys in an **HSM** or smart card from then on.

**Marking points:** the signature diagram and steps (3); the goals provided (1); certificate, CA and PKI with the chain (3); the stolen-key impact and response (3).

Note: [04-cryptography §9–10](../notes/04-cryptography.md)
</details>

---

## Q15. At which OSI layer is encryption performed? Explain link encryption and end-to-end encryption, and give protocols at each layer. How does TLS set up a secure connection, and how can a customer check that a banking website is genuine?

<details><summary>Answer</summary>

**The layer:**
- In the OSI model, encryption and decryption are the job of the **presentation layer (Layer 6)**, along with compression and translation. This is the textbook answer.
- In practice, encryption can be done at several layers:

| Layer | Protocol | Protects |
|---|---|---|
| 7 Application / 6 Presentation | PGP, S/MIME, **TLS** (HTTPS, between the application and TCP) | Data from one application to the other |
| 4 Transport | TLS over TCP, DTLS | One connection |
| 3 Network | **IPsec** (VPN) | All IP traffic between two networks or hosts |
| 2 Data link | WPA2/WPA3, MACsec | A single link (one hop) |

**Link vs end-to-end encryption:**
- **Link encryption:** each link is encrypted separately. Data is **decrypted at every node** (router, switch) and encrypted again. Headers are hidden too, but every node sees plaintext.
- **End-to-end encryption:** data is encrypted at the source application and decrypted **only at the destination**. Middle nodes see only ciphertext. It is done at the upper layers (6/7).

**TLS handshake (simplified, TLS 1.2/1.3):**
```
Client ── ClientHello (TLS version, cipher suites, random) ───────────► Server
Client ◄── ServerHello + certificate + key-share (ECDHE) ─────────────── Server
Client: verify certificate chain, name, dates; compute shared secret
Client ── key-share, Finished (encrypted) ────────────────────────────► Server
Both derive the same AES session key → application data encrypted (AES-GCM)
```
- The certificate proves the server's identity. ECDHE gives the key exchange with **forward secrecy**. AES encrypts the data. A MAC or AEAD gives integrity.

**Checking the banking site:**
- The URL starts with `https://`, and the **padlock** is shown with no warning.
- The **domain is spelled exactly right** (not a look-alike).
- Clicking the padlock shows a certificate issued to the bank by a known CA, and still valid.
- The customer types the address or uses a bookmark, never a link from an SMS or email.

**Marking points:** Layer 6, plus layers in practice with protocols (3); link vs end-to-end (2); TLS steps (3); customer checks (2).

Note: [06-network-defence §3](../notes/06-network-defence.md), [04-cryptography §11](../notes/04-cryptography.md)
</details>

---

## Q16. (a) Encrypt "AUDIT AT NOON" with a Caesar cipher, key = 7, and decrypt "ZLJBYL AOL CHBSA" (key = 7). (b) Encrypt "TRANSFER FUNDS" with the Vigenère key "CASH"; show the table. (c) Encrypt "KEEP BACKUP OFFLINE" with a rail fence of depth 3. (d) How many keys must a brute-force attacker try for each of (a), (b) and (c)?

<details><summary>Answer</summary>

Letters are numbered A = 0, B = 1, …, Z = 25.

**(a) Caesar:** C = (P + 7) mod 26.
- Encrypt: A→H, U→B, D→K, I→P, T→A | A→H, T→A | N→U, O→V, O→V, N→U
  - "AUDIT AT NOON" → **HBKPA HA UVVU**
- Decrypt, P = (C − 7) mod 26: Z→S, L→E, J→C, B→U, Y→R, L→E | A→T, O→H, L→E | C→V, H→A, B→U, S→L, A→T
  - → **SECURE THE VAULT**

**(b) Vigenère:** C = (P + K) mod 26, with the key repeated.

| Plain | T | R | A | N | S | F | E | R | F | U | N | D | S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P | 19 | 17 | 0 | 13 | 18 | 5 | 4 | 17 | 5 | 20 | 13 | 3 | 18 |
| Key | C | A | S | H | C | A | S | H | C | A | S | H | C |
| K | 2 | 0 | 18 | 7 | 2 | 0 | 18 | 7 | 2 | 0 | 18 | 7 | 2 |
| Sum mod 26 | 21 | 17 | 18 | 20 | 20 | 5 | 22 | 24 | 7 | 20 | 5 | 10 | 20 |
| Cipher | V | R | S | U | U | F | W | Y | H | U | F | K | U |

**VRSUUFWYHUFKU**

Note that the two N's became U and F, and the four U's in the ciphertext come from N, S, U and S. This is why Vigenère hides letter frequencies better than Caesar.

**(c) Rail fence, depth 3:** "KEEPBACKUPOFFLINE" has 17 letters.
```
K . . . B . . . U . . . F . . . E
. E . P . A . K . P . F . L . N .
. . E . . . C . . . O . . . I . .
```
Read row by row: KBUFE + EPAKPFLN + ECOI → **KBUFEEPAKPFLNECOI**

**(d) Brute-force key space:**
- Caesar: **25** useful keys.
- Vigenère with a 4-letter key: 26⁴ = **456,976** (and fewer if the key length is found first, by the Kasiski method).
- Rail fence: only the depth needs to be tried. For 17 letters that is depths 2 to 16, so **15** tries.

All three are trivial for a computer, which is why modern systems use AES.

**Marking points:** Caesar encrypt and decrypt (3); the Vigenère table (3); the rail fence zig-zag (2); key counts (2).

Note: [05-classical-ciphers](../notes/05-classical-ciphers.md)
</details>
