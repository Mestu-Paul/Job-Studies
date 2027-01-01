# Security Basics: CIA, Risk, Authentication and Access Control (bank focus)

This note covers the ideas every security answer is built on: the CIA triad, threat, vulnerability and risk, authentication and MFA, and the rules for who may do what in a system. Written exams ask them directly ("explain the CIA triad with examples", Assistant Programmer 2023) and inside scenarios ("a bank customer lost money after a SIM swap; what failed and how do you prevent it?").

**Short on time? Read only the ★★★ sections.**

Priority marks: ★★★ = asked in past bank written papers or very likely; ★★ = likely; ★ = only if time.

---

## 1. The CIA triad ★★★

### What happens

Every security control in a bank exists to protect one or more of three properties of information. Together they are called the **CIA triad**.

**Confidentiality:** only the right people can **see** the information.
- Bank example: a customer's account balance, NID number and transaction history must be visible only to that customer and to authorised staff.
- Broken by: a hacker stealing the customer database; an employee looking up a celebrity's account out of curiosity; someone reading an unencrypted message on public Wi-Fi.
- Protected by: encryption, access control, login passwords and MFA, data masking (showing only the last 4 digits of a card number).

**Integrity:** the information is **correct and has not been changed** by anyone who should not change it.
- Bank example: a transfer of Tk 5,000 must arrive as Tk 5,000 to the right account, not Tk 50,000 to a different account.
- Broken by: an attacker altering a payment message in transit (man-in-the-middle); malware changing the beneficiary account number; a staff member editing a balance without approval.
- Protected by: hash functions and digital signatures (any change is detected), maker-checker approval, audit logs, database constraints.

**Availability:** the system and data are **there when needed**.
- Bank example: internet banking, ATMs and the core banking system must work on salary day, at Eid, at 2 am.
- Broken by: a DDoS attack flooding the internet-banking server; ransomware locking the servers; a power failure or flood in the data centre.
- Protected by: backups, redundant servers and links, a disaster recovery site, DDoS protection, UPS and generators.

The three often pull against each other. Very strict confidentiality (five passwords to see your balance) hurts availability for genuine users. A good design balances them.

### Key points

| Property | Question it answers | Bank example | Typical attack | Typical control |
|---|---|---|---|---|
| Confidentiality | Who can see it? | Account balance, NID | Data theft, sniffing | Encryption, access control |
| Integrity | Is it correct and unchanged? | Transfer amount, beneficiary | MITM, tampering malware | Hash, digital signature, maker-checker |
| Availability | Is it there when needed? | ATM, internet banking | DoS/DDoS, ransomware | Backup, redundancy, DR site |

- Ransomware hits **availability** (files locked) and often **confidentiality** too (data stolen before encryption).
- Some books add **authenticity** and **non-repudiation** to make five goals (section 7).

---

## 2. Threat, vulnerability and risk ★★

### What happens

These three words are used loosely in daily speech, but in security they mean different things.

- **Vulnerability:** a **weakness** in the system. Example: the internet-banking server runs old software with a known security hole.
- **Threat:** **something that could exploit** a weakness and cause harm. Example: a hacking group scanning banks for that exact hole. Threats can be people (hackers, dishonest insiders), software (malware), or events (flood, fire).
- **Risk:** the **chance that the threat exploits the vulnerability, combined with how bad the damage would be.**

**Risk = Likelihood × Impact**

If the old server is reachable from the Internet (high likelihood) and holds all customer data (high impact), the risk is high. If the same old software runs on an isolated training PC with no real data, the risk is low, even though the vulnerability is identical.

- An **exploit** is the actual method or code used to take advantage of a vulnerability.
- An **asset** is anything of value being protected: data, servers, money, reputation.

**Ways to handle a risk:**
1. **Mitigate (reduce):** patch the server, add a firewall.
2. **Transfer:** buy cyber insurance, or outsource to a provider who carries the risk.
3. **Avoid:** stop offering the risky service.
4. **Accept:** if the cost of fixing is higher than the expected loss, document it and accept it.

### Key points

| Term | Meaning | Bank example | Can the bank control it? |
|---|---|---|---|
| Vulnerability | A weakness | Unpatched server, weak password policy | Yes: fix it |
| Threat | Something that may exploit the weakness | Hacker group, malware, flood | Mostly no: only prepare |
| Risk | Likelihood × impact of the threat using the weakness | Customer data leak from the unpatched server | Yes: reduce, transfer, avoid or accept |

**Memory line:** a threat **uses** a vulnerability, and risk **measures** how much that matters.

---

## 3. AAA: authentication, authorisation, accounting ★★

### What happens

When an officer logs in to the core banking system, three separate checks happen.

1. **Authentication: who are you?** The system checks identity, for example user ID plus password plus a token code.
2. **Authorisation: what are you allowed to do?** The system checks permissions. A teller can post deposits up to a limit; only a manager can approve a large withdrawal; nobody at a branch can change interest rates.
3. **Accounting (auditing): what did you do?** The system records actions in logs: who logged in, when, from which terminal, which transactions they posted. Auditors and investigators use these logs later.

Authentication always comes **before** authorisation: the system must know who you are before it can decide what you may do.

In networks, **RADIUS** and **TACACS+** servers provide AAA for routers, VPNs and Wi-Fi logins.

### Key points

| Step | Question | Example | Fails when |
|---|---|---|---|
| Authentication | Who are you? | Password + OTP | Stolen password, no MFA |
| Authorisation | What may you do? | Teller limit Tk 5 lakh | Too many permissions given |
| Accounting | What did you do? | Audit log of every posting | Logs disabled or not reviewed |

---

## 4. Authentication factors and MFA ★★★

### What happens

There are three kinds of proof (**factors**) a person can give:

| Factor | Meaning | Examples |
|---|---|---|
| Something you **know** | Knowledge | Password, PIN, security question |
| Something you **have** | Possession | Bank card, phone receiving an OTP, hardware token, authenticator app |
| Something you **are** | Inherence (biometrics) | Fingerprint, face, iris |

Sometimes **somewhere you are** (location, IP address) and **something you do** (typing rhythm) are added as extra signals.

**Multi-factor authentication (MFA)** requires proofs from **at least two different categories**. An ATM withdrawal is MFA: the card (have) plus the PIN (know). A password plus a security question is **not** MFA, because both are "know".

**Why MFA matters:** passwords leak through phishing, reuse and data breaches. With MFA, a stolen password alone is not enough; the attacker also needs the phone or the fingerprint.

**Why OTP by SMS is the weakest second factor:**
- **SIM swap:** the fraudster convinces (or bribes) a mobile operator's agent to issue a new SIM for the victim's number, using fake or stolen ID. The victim's phone loses signal, and every OTP now goes to the fraudster, who resets the banking password and empties the account.
- **Social engineering:** fraudsters call pretending to be the bank and ask the customer to "read out the code we just sent" (common in MFS fraud).
- SMS can also be intercepted through weaknesses in the phone network.

**Stronger options:** an authenticator app that generates time-based codes on the device (TOTP), push approval inside the bank's own app with **device binding** (the account works only on a registered phone), hardware tokens, biometrics on the registered device. Banks also add alerts when a SIM is changed and a cooling-off period before large transfers from a new device.

### Key points

- Three factors: know, have, are. MFA = two or more **different** factors.
- Card + PIN = MFA. Password + secret question = single factor.
- SMS OTP can be defeated by SIM swap and by customers being tricked into sharing it.
- Better: authenticator app (TOTP), in-app push with device binding, hardware token, biometrics.

---

## 5. Least privilege, separation of duties, need-to-know, maker-checker ★★

### What happens

These principles limit the damage one account or one person can do.

- **Least privilege:** give every user, program and service **only the permissions it needs to do its job, and nothing more**. A teller's account cannot install software; the web server's database account can read customer balances but cannot drop tables. If that account is hacked, the attacker gets only those small rights.
- **Need-to-know:** even among people with the right clearance, data is shown only if the job requires it. A loan officer sees the credit history of applicants they handle, not of every customer.
- **Separation of duties:** one sensitive task is split so that **no single person can complete it alone**. The person who creates a vendor in the system is not the person who approves payments to vendors. Fraud then needs two people to collude.
- **Maker-checker (four-eyes principle):** a banking form of separation of duties. One officer **makes** (enters) a transaction; a second officer **checks** and authorises it before it takes effect. Used for large transfers, changes to customer details and SWIFT messages.
- **Job rotation and mandatory leave:** staff move between desks and must take leave, so hidden fraud that needs daily attention is exposed.

#### Job rotation and mandatory leave, in more detail

**The problem they solve.** Many insider frauds cannot run on their own. The fraudster has to **touch them every day** to keep them hidden:

- moving money out of a dormant account a little at a time and fixing the statement so nobody notices;
- "rolling" a fake loan: paying the old fake loan's instalment from a new fake loan, again and again;
- clearing a suspense or reconciliation entry by hand each morning so it never shows as unmatched;
- replying personally to a customer who complains, so the complaint never reaches anyone else.

While the same person sits at the same desk every day, they can keep covering. Separation of duties and maker-checker help, but a checker often approves what the maker shows without digging. A long-serving officer can also win the checker's trust, or find the one gap in the process.

**Mandatory leave.** Staff in sensitive roles (cash, treasury, SWIFT, loan disbursement, IT administrators) **must take a continuous block of leave**, typically 1 to 2 weeks at a time, once a year. During the leave:

- someone else does the job, with the same screens and the same queue;
- the person on leave **must not log in** or be contacted for work, and their access is often disabled for that period;
- the stand-in or an auditor reviews the accounts and work left behind.

If a fraud needs daily attention, it breaks during those days: an instalment is not paid, a reconciliation does not match, a customer's complaint reaches the stand-in. The hidden problem **surfaces**.

**Job rotation.** Staff are **moved to a different desk or branch** after a fixed period, for example every 2 to 3 years. The new person takes over the old work with fresh eyes. Rotation gives the same detection effect as leave, but permanently. It also has side benefits:

- more than one person knows each job, so the bank does not depend on a single key person (a **single point of failure** in people);
- it is harder to build long-term collusion with a customer or vendor;
- staff learn more of the bank's operations.

**Deterrent as well as detection.** A person who knows their desk will be handed to someone else soon has far less reason to start a fraud that cannot survive a handover.

**Real case to remember.** Nick Leeson at Barings Bank (1995) ran both trading and the back office that recorded the trades. He hid huge losses in a secret error account for about three years and rarely took leave. A separation of duties and enforced leave would likely have exposed it early; the losses were large enough to collapse the bank.

**Scenario (exam style).** *A branch officer has managed the same loan desk for seven years and never takes more than two days of leave. An audit finds nothing wrong on paper. What control would you recommend, and why?*

Answer outline: enforce mandatory block leave of at least two weeks with access disabled, have another officer run the desk and reconcile all the loans during that time, and rotate the officer to a different desk on a fixed schedule. Reason: frauds that need daily covering cannot survive someone else doing the work; long tenure without leave is a known red flag. Add that this supports, and does not replace, maker-checker and separation of duties.

**Limits.** These are **detective and deterrent administrative controls**, not technical ones. They cost some efficiency (handover, training) and do not catch fraud that runs without daily input, such as a single large one-off transfer. That is what maker-checker and transaction monitoring are for.

### Key points

| Principle | One-line meaning | Bank example |
|---|---|---|
| Least privilege | Minimum rights needed | Teller cannot change interest rates |
| Need-to-know | See only what the job needs | Loan officer sees only their applicants |
| Separation of duties | No one completes a sensitive task alone | Vendor creation and payment approval by different people |
| Maker-checker | One enters, another approves | SWIFT payment entered by one officer, released by another |
| Job rotation / mandatory leave | Someone else must do your job sometimes | Loan officer on 2-week block leave, stand-in reconciles the loans |

---

## 6. Access control models: DAC, MAC, RBAC ★★

### What happens

An access control model is the rule system that decides who may access which resource.

**DAC: Discretionary Access Control.** The **owner** of a resource decides who may use it. Example: an officer creates a shared folder and gives read access to a colleague. Windows and Linux file permissions work this way. Flexible, but a careless owner can share sensitive data.

**MAC: Mandatory Access Control.** A **central authority** sets labels (for example Public, Internal, Confidential, Secret) on data and clearances on users; the system enforces the rule, and owners cannot override it. Example: documents about a confidential bank investigation are labelled Secret and can be opened only by staff with Secret clearance. Used in military and high-security systems. Strict, but rigid.

**RBAC: Role-Based Access Control.** Permissions are attached to **roles**, and users are assigned roles. Example: the role "Teller" can post deposits and withdrawals up to Tk 5 lakh; "Branch Manager" can approve above that; "Auditor" can read everything but change nothing. When an officer is transferred from teller to loans, the administrator just changes the role. This is the model most banking software uses.

**ABAC (attribute-based)**, for reference: decisions use attributes such as time, location and device ("allow only from the office network during working hours").

### Key points

| Point | DAC | MAC | RBAC |
|---|---|---|---|
| Who decides access | Resource owner | Central authority (labels and clearances) | Administrator, through roles |
| Flexibility | High | Low | Medium |
| Security | Lowest (owners make mistakes) | Highest | High, easy to manage |
| Example | Shared folder permissions | Secret investigation files | Teller, manager, auditor roles in core banking |

---

## 7. Non-repudiation ★★

### What happens

**Repudiation** means denying that you did something: "I never sent that payment instruction." **Non-repudiation** means the system holds proof strong enough that the person **cannot credibly deny** the action.

How it is achieved:
- **Digital signature:** the sender signs with their **private key**, which only they hold. Anyone can verify it with their public key. If the signature verifies, the sender must have signed it. (The prelim MCQs asked three times what a digital signature ensures: **authentication, integrity and non-repudiation**.)
- **Digital certificate** issued by a trusted CA, linking the public key to the real person or bank.
- **Audit logs** with trusted timestamps, protected from editing.
- **Transaction receipts** and confirmation messages.

Bank example: a corporate client uploads a bulk salary file signed with their digital certificate. Later they claim the file was wrong and not theirs. The bank shows the signature verifies with the client's certificate, so the client cannot deny sending it.

A password alone does **not** give non-repudiation: the user can claim someone else learned the password.

### Key points

- Non-repudiation = proof of origin that the sender cannot deny.
- Main tool: digital signature (private key), supported by certificates, logs and timestamps.
- A digital signature gives authentication + integrity + non-repudiation (not confidentiality).

---

## 8. Defence in depth ★★

### What happens

No single control is perfect, so a bank puts **several independent layers** between an attacker and the asset. If one layer fails, the next one still stands.

Layers for the core banking database, from outside in:
1. **Physical:** locked data centre, guards, CCTV, biometric door access.
2. **Perimeter:** firewall, DDoS protection, DMZ for public servers.
3. **Network:** segmentation (separate zones for ATM, core banking, office), IDS/IPS.
4. **Host:** patched OS, antivirus/EDR, hardened configuration.
5. **Application:** input validation, secure coding, WAF.
6. **Data:** encryption at rest, masking, backups.
7. **People and process:** training, least privilege, maker-checker, monitoring of logs.

A phishing email that gets past the mail filter (layer 2) may still be stopped by the user's training (layer 7), by antivirus (layer 4), or by the fact that the user's account has no access to the database (least privilege).

### Key points

- Many independent layers; no single point of failure.
- Combine physical, technical and administrative controls.

---

## 9. Types of security control ★

### What happens

Controls are grouped in two ways.

**By what they do:**
- **Preventive:** stop an incident before it happens. Firewall, MFA, locked doors, input validation.
- **Detective:** notice an incident while or after it happens. IDS, log monitoring (SIEM), CCTV, reconciliation of accounts.
- **Corrective:** limit damage and restore after an incident. Restoring from backup, patching, removing malware.
- (Also **deterrent**, such as warning banners and visible cameras, and **compensating**, a substitute control when the normal one is not possible.)

**By how they are implemented:**
- **Administrative (managerial):** policies, procedures, training, background checks.
- **Technical (logical):** firewalls, encryption, access control lists, antivirus.
- **Physical:** locks, guards, fences, fire suppression, UPS.

### Key points

| | Preventive | Detective | Corrective |
|---|---|---|---|
| Administrative | Security policy, training | Audit review | Incident response plan |
| Technical | Firewall, MFA | IDS, SIEM alerts | Restore from backup, patch |
| Physical | Door lock, guard | CCTV | Fire suppression, repair |

---

## 10. How to write the answer in the exam

For "Explain the CIA triad with examples" (10 marks):
1. One-line definition: "The CIA triad is the model of the three core goals of information security: confidentiality, integrity and availability."
2. A triangle diagram with C, I and A at the corners.
3. One paragraph or numbered block for each property: meaning, a **bank example**, one attack that breaks it, two controls that protect it.
4. The summary table from section 1.
5. Closing line: "A bank's controls are chosen to balance all three; for example, MFA protects confidentiality without making internet banking unavailable to genuine customers."

For scenario questions (for example a SIM-swap fraud): name the property broken, name the weakness (SMS OTP, no device binding), then give preventive, detective and corrective controls.

---

## Revision sheet

- C = only authorised people see it; I = correct and unchanged; A = there when needed.
- DoS hits availability; MITM tampering hits integrity; data theft hits confidentiality.
- Vulnerability = weakness; threat = what may exploit it; risk = likelihood × impact.
- Risk handling: mitigate, transfer, avoid, accept.
- AAA: authentication (who), authorisation (what), accounting (record).
- Factors: know, have, are. MFA = two different factors. Card + PIN = MFA.
- SMS OTP weak: SIM swap, social engineering. Better: TOTP app, device binding, push approval.
- Least privilege, need-to-know, separation of duties, maker-checker.
- DAC = owner decides; MAC = labels by central authority; RBAC = roles (most banks).
- Non-repudiation = cannot deny; digital signature gives authentication + integrity + non-repudiation.
- Defence in depth = many layers.
- Controls: preventive, detective, corrective; administrative, technical, physical.

## Practice questions

1. A DDoS attack stops a bank's internet banking for six hours. Which CIA property is hit? Give two controls that would have reduced the impact.
2. Differentiate threat, vulnerability and risk, using a bank ATM as the example.
3. Is "password plus security question" multi-factor authentication? Explain.
4. A customer loses Tk 2 lakh after a SIM swap. Explain how the attack worked and suggest three controls for the bank.
5. A teller enters a Tk 50 lakh transfer and the same teller approves it. Which principle is broken? How should it be fixed?
6. Which access control model suits a bank's core banking system, and why?
7. Why does a digital signature provide non-repudiation while a password does not?

<details>
<summary>Model answers</summary>

**1.** Availability. Controls: DDoS protection service or upstream scrubbing; rate limiting and load balancing across redundant servers; (also a standby site and an incident response plan).

**2.**

| Term | ATM example |
|---|---|
| Vulnerability | The ATM runs an old, unpatched Windows version; card slot can take a skimmer |
| Threat | A gang installing skimmers, or malware that makes the ATM dispense cash ("jackpotting") |
| Risk | Likelihood of the gang attacking this ATM × the loss (cash and customer card data). A busy ATM in an unguarded place is high risk |

**3.** No. Both are "something you know", so it is a single factor used twice. MFA needs factors from different categories, for example a password plus an OTP from a registered device.

**4.** The fraudster obtains a replacement SIM for the customer's number from the operator using fake ID. The customer's phone goes dead; the fraudster receives the OTPs, resets the internet-banking password and transfers money. Controls: device binding (login allowed only from the registered phone, with strong re-verification for a new device); an alert and a cooling-off period (for example 24 hours) for large transfers after a SIM change or new device; use in-app push approval or an authenticator app instead of SMS OTP; transaction limits and fraud monitoring for unusual transfers.

**5.** Separation of duties (maker-checker). Fix: configure the system so the maker cannot authorise their own transaction; a second officer (checker) with the right role must approve it, and both actions are logged.

**6.** RBAC. Bank staff fall into clear job roles (teller, officer, manager, auditor), each with well-defined permissions. Assigning roles is easy to manage when staff join, move or leave, and it supports least privilege and separation of duties.

**7.** A digital signature is created with the sender's private key, which only the sender holds; anyone can verify it with the public key, so it proves who signed. A password is a shared secret that the system also knows and others could learn, so the user can claim someone else used it.

</details>

## Related

- [Secure network with a DMZ](01-secure-network-dmz.md)
- [Network defence](06-network-defence.md)
- [Payment systems](../../17-Fintech/notes/01-payment-systems.md), section 9.5: the 2016 Bangladesh Bank heist
