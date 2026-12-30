# Big Data and Data Security (bank focus)

This note follows [Open Banking, AI, Blockchain and CBDC](02-open-banking-ai-blockchain-cbdc.md). It is made for reading: a short story first, then the points an examiner looks for.

- Sections 1 to 8: big data.
- Sections 9 to 14: data security.

> Lines marked **(check latest)** can change before the exam.

---

## 1. What big data is: the 5 Vs

### What happens

A mobile wallet company handles crores of transactions a day. It also has app clicks, call-centre recordings, NID photos, location data and complaints on social media. One ordinary database server cannot store and analyse all this in time. That is **big data**: data too large, too fast or too varied for traditional tools.

### Key points

| V | Meaning | Bank example |
|---|---|---|
| **Volume** | Huge amount | Years of transactions from millions of accounts |
| **Velocity** | Arrives very fast | Thousands of card payments a second |
| **Variety** | Many forms | Tables, JSON logs, voice calls, cheque images |
| **Veracity** | Can it be trusted? | Wrong phone numbers, duplicate customers |
| **Value** | Is it useful? | Finding fraud, reducing loan default |

- Older books give 3 Vs: volume, velocity and variety.
- **Uses in a bank:** fraud detection, credit scoring, customer segments, personal offers, default prediction, regulatory reports.
- **Challenges:** poor quality, privacy, cost, lack of skilled people, and data locked in separate departments (**silos**).

---

## 2. Structured, semi-structured and unstructured data

### What happens

Think of three things on a bank officer's desk. A filled table of accounts: every row has the same columns. An e-mail: it has fixed parts (from, to, date) but free text inside. A recorded phone call: no rows or fields at all.

### Key points

| Point | Structured | Semi-structured | Unstructured |
|---|---|---|---|
| Format | Fixed rows and columns | Tags or keys, flexible | No fixed form |
| Schema | Defined before storing | Carried inside the data | None |
| Storage | RDBMS | NoSQL, XML or JSON files | Data lake, object storage |
| Searching | Easy, with SQL | Medium | Hard; needs AI or text tools |
| Example | Account table | JSON from an API, XML, ISO 20022 message | Image, audio, video, PDF scan |

Most of the world's data is **unstructured**, which is why big data tools were needed.

---

## 3. The four types of analytics

### What happens

A bank sees that card use fell last month. Its questions go deeper one by one:

1. *What happened?* Card payments fell 12%. → **Descriptive**
2. *Why?* The app was down for two days in Chattogram. → **Diagnostic**
3. *What will happen?* If it repeats, 5,000 customers may leave. → **Predictive**
4. *What should we do?* Add a second server and offer cashback to these customers. → **Prescriptive**

### Key points

| Type | Question | Tools | Bank example |
|---|---|---|---|
| Descriptive | What happened? | Reports, dashboards | Monthly deposit report |
| Diagnostic | Why did it happen? | Drill-down, correlation | Why defaults rose in one district |
| Predictive | What will happen? | Machine learning, regression | Which borrower may default |
| Prescriptive | What should we do? | Optimisation, simulation | Best loan limit for each customer |

From top to bottom, both the difficulty and the value rise.

---

## 4. Hadoop

### What happens

You must count the votes in 1,000 boxes. One person needs weeks. Give 10 boxes each to 100 people, let everyone count at the same time, and add the results: it takes an hour.

**Hadoop** does this with computers. It splits big data across many cheap machines (a **cluster**), and sends the program to where the data is, instead of moving the data to the program.

### Key points

| Component | Job | In the vote story |
|---|---|---|
| **HDFS** | Stores files in blocks across machines | The boxes kept in many rooms |
| **MapReduce** | Processes data in parallel | Counting, then adding |
| **YARN** | Manages resources and schedules jobs | The officer who assigns work |
| **Hadoop Common** | Shared libraries | Pens and forms |

**HDFS details**

- **NameNode** (master) holds the metadata: which block is where. **DataNodes** (workers) hold the blocks.
- Default block size **128 MB**, replication factor **3**. If a machine dies, two copies remain.
- Example: a 500 MB file needs 4 blocks (128 + 128 + 128 + 116). With 3 copies, 12 blocks are stored, about 1,500 MB.

**Tools around Hadoop:** Hive (SQL-like queries), Pig (scripts), HBase (NoSQL database), Sqoop (moves data to and from an RDBMS), Flume (collects logs), ZooKeeper (coordination), Oozie (workflow).

---

## 5. MapReduce: the word-count example

This is the standard exam example. Follow it once slowly.

**Input:** two lines of text.

```
Line 1: bank loan bank
Line 2: loan card bank
```

**Step 1, Map.** Each mapper takes one line and writes (word, 1) for every word.

```
Mapper 1: (bank,1) (loan,1) (bank,1)
Mapper 2: (loan,1) (card,1) (bank,1)
```

**Step 2, Shuffle and sort.** The system brings the same words together.

```
bank → [1, 1, 1]
card → [1]
loan → [1, 1]
```

**Step 3, Reduce.** Each reducer adds the numbers.

```
bank 3
card 1
loan 2
```

The bank version is the same: replace the word with an account number and the 1 with an amount, and you get the total transactions of each account.

**Why Spark is often used instead:** MapReduce writes intermediate results to disk. **Spark** keeps them in memory, so it is much faster for repeated work such as machine learning, and it also handles streams.

---

## 6. Batch and stream processing

### What happens

Washing clothes once a week is **batch**: collect, then do all together. Washing each plate right after eating is **stream**: handle each item as it comes.

### Key points

| Point | Batch | Stream |
|---|---|---|
| Data | Collected first, then processed together | Processed as it arrives |
| Delay | Minutes to hours | Milliseconds to seconds |
| Data size | Large, fixed set | Endless flow of small events |
| Difficulty | Simpler | Harder (order, late data, failures) |
| Tools | Hadoop MapReduce, Spark | Kafka with Flink or Spark Streaming |
| Bank example | Interest calculation at night, monthly statement | Fraud alert, SMS after a transaction |

A bank needs **both**. Interest can wait until midnight; a fraud alert cannot.

---

## 7. Data warehouse and data lake

### What happens

A **data warehouse** is like bottled water: cleaned, labelled and ready to drink. A **data lake** is like the lake itself: everything flows in as it is, and you clean what you need later.

### Key points

| Point | Data warehouse | Data lake |
|---|---|---|
| Data | Cleaned, structured | Raw, every type |
| Schema | **On write** (decided before storing) | **On read** (decided when used) |
| Loading | ETL | ELT |
| Users | Managers, analysts | Data scientists, engineers |
| Cost of storage | Higher | Lower |
| Main use | Reports, dashboards | Machine learning, exploration |
| Risk | Slow to change | Becomes a **data swamp** without rules |
| Example | Branch performance report | Training a fraud model on logs and images |

- A **data mart** is a small part of a warehouse for one department, such as loans.
- A **lakehouse** joins both: cheap lake storage with warehouse-style tables and control.
- **OLTP and OLAP:** the core banking system is **OLTP** (many small daily transactions). The warehouse is **OLAP** (few, heavy analysis queries). They are kept apart so that reports do not slow down customers.

---

## 8. ETL and ELT

The letters are the same; the order changes.

- **ETL:** Extract → **Transform** → Load. Clean the data first, then store it.
- **ELT:** Extract → Load → **Transform**. Store it raw first, then clean it inside the target system.

| Point | ETL | ELT |
|---|---|---|
| Where data is cleaned | A separate server, before loading | Inside the warehouse or lake |
| Loading speed | Slower | Faster |
| Raw data kept | Usually no | Yes |
| Best for | Structured data, strict privacy rules | Big data, cloud platforms |
| Privacy | Sensitive fields can be masked before storing | Raw sensitive data enters first, so controls must be strong |

**Bank example of transform:** changing "M", "Male" and "1" into one form, removing duplicate customers, and converting dollars to taka.

---

## 9. Data at rest, in transit and in use

### What happens

Think of money. In the vault it is **at rest**. In the armoured van it is **in transit**. In the cashier's hand, being counted, it is **in use**. Each moment needs different protection.

### Key points

| State | Where | Threat | Protection |
|---|---|---|---|
| **At rest** | Disk, database, backup tape | Stolen disk, database theft | AES-256, disk or database encryption (TDE), access control |
| **In transit** | Network, API, e-mail | Sniffing, man in the middle | TLS, VPN (IPsec), certificates |
| **In use** | RAM, CPU, screen | Memory scraping, shoulder surfing | Access control, masking, secure enclaves |

- **In use** is the hardest, because data normally must be decrypted to be processed.
- Encryption is only as safe as its **keys**. Banks keep them in an **HSM**, not beside the data.

---

## 10. Masking, tokenization and encryption

### What happens

Your card number is 4539 1234 5678 9012.

- **Masking:** the receipt prints `**** **** **** 9012`. Part is hidden so that people cannot read it.
- **Tokenization:** the shop stores `8271 6604 3315 9012`, a random value. The real number stays in a secure **token vault**. If hackers rob the shop, they get useless numbers.
- **Encryption:** the number becomes scrambled text through a mathematical algorithm and a key. Anyone with the key can get it back.

### Key points

| Point | Masking | Tokenization | Encryption |
|---|---|---|---|
| Method | Hides or replaces characters | Random substitute value | Algorithm and key |
| Can it be reversed? | Usually no | Yes, only through the vault | Yes, with the key |
| Link to the original | None needed | Stored in the vault | Mathematical |
| Main use | Screens, receipts, test data | Card payments, mobile wallets | Storage and network |
| If stolen | Little value | Useless without the vault | Useless without the key |

- **Static masking** changes a copy permanently, for example to give developers test data. **Dynamic masking** hides data on the screen according to the user's role.
- Tokenization reduces the systems that fall under **PCI DSS**, the card security standard.

---

## 11. Full, incremental and differential backup

### What happens

A bank server takes a full backup on Friday. It fails on Tuesday morning.

- **Incremental:** Saturday copies Saturday's changes, Sunday copies Sunday's, Monday copies Monday's. Small and quick each night. To restore: Friday + Saturday + Sunday + Monday, in order.
- **Differential:** every night copies everything changed **since Friday**. It grows each day. To restore: Friday + Monday only.

### Key points

| Point | Full | Incremental | Differential |
|---|---|---|---|
| Copies | Everything | Changes since the last backup of any type | Changes since the last full |
| Backup time | Longest | Shortest | Medium, growing |
| Storage | Most | Least | Medium |
| Restore time | Fastest | Slowest | Medium |
| Restore needs | The full | Full + every incremental | Full + latest differential |

- **3-2-1 rule:** 3 copies, on 2 kinds of media, 1 off-site.
- Keep one **offline or immutable** copy, because ransomware also attacks backups.
- A backup is proven only by a **test restore**.

A longer worked example is in [Storage and Backup](../../../content-source/01-Data-Centre-Virtualization/notes/03-storage-backup.md).

---

## 12. BCP, DRP, RTO and RPO

### What happens

A flood stops a bank's main data centre at 4 pm. The last copy of the data was made at 3 pm. The service returns from the backup site at 6 pm.

```
3 pm              4 pm                      6 pm
last copy         flood                     service back
  │── 1 hour lost ──│──── 2 hours down ───────│
      (RPO looks at this)   (RTO looks at this)
```

- **RPO** (recovery point objective): how much data can we afford to lose? It decides **how often to copy data**.
- **RTO** (recovery time objective): how long can we be down? It decides **what kind of recovery site we need**.

If the bank's targets were RPO 15 minutes and RTO 1 hour, both were missed here.

### Key points

| Point | BCP | DRP |
|---|---|---|
| Full name | Business continuity plan | Disaster recovery plan |
| Aim | Keep the whole business running | Restore IT systems and data |
| Scope | People, branches, communication, suppliers, IT | IT only; one part of the BCP |
| When | Before, during and after the event | Mostly after the event |
| Example | Branches use manual slips and staff move to another office | Switch to the DR data centre |

- **BIA** (business impact analysis) comes first: it finds the critical services and sets their RTO and RPO.
- **Sites:** hot (ready now, costly), warm (partly ready), cold (space and power only, cheap).
- Core banking and payment systems need a very low RTO and RPO, so banks use data replication and a hot or near-hot site.
- A plan that is not **tested by drills** cannot be trusted.

---

## 13. Incident response

### What happens

At 11 pm the monitoring team sees one office PC sending large files abroad. What now? Panic makes it worse. A bank follows fixed stages.

| Stage | What is done | In this case |
|---|---|---|
| 1. Preparation | Team, tools, contacts, training, before any incident | The team and phone list already exist |
| 2. Identification | Detect and confirm the incident | Logs show malware on the PC |
| 3. Containment | Stop it from spreading | Disconnect the PC from the network, keep evidence |
| 4. Eradication | Remove the cause | Delete the malware, close the hole, change passwords |
| 5. Recovery | Return to normal safely | Restore from a clean backup and watch closely |
| 6. Lessons learned | Review and improve | Block USB drives, train staff |

- Memory aid: **P-I-C-E-R-L**.
- NIST's well-known version has four phases: preparation; detection and analysis; containment, eradication and recovery; post-incident activity. The content is the same.
- **Do not switch off the PC at once.** Evidence in memory would be lost. Isolate it from the network first.
- Report to management and to the regulator as the rules require.

---

## 14. VAPT

### What happens

You want to know whether your house is safe. One person walks around and lists every weak lock and open window. Another actually tries to get in through them, with your permission.

The first is a **vulnerability assessment (VA)**. The second is a **penetration test (PT)**. Together they are **VAPT**.

### Key points

| Point | Vulnerability assessment | Penetration testing |
|---|---|---|
| Question | What weaknesses exist? | Can they really be used, and how far? |
| Method | Mostly automatic scanning | Mostly manual attack by experts |
| Result | A list ranked by severity | Proof of a real attack path |
| Coverage | Wide | Deep |
| How often | Often, such as every quarter | Less often, such as yearly or after big changes |
| Tools | Nessus, OpenVAS | Metasploit, Burp Suite |

- **Steps:** scope and written permission → information gathering → scanning → exploitation → report → fix → **retest**.
- **Black box:** the tester knows nothing. **White box:** full information is given. **Grey box:** partial information.
- Without **written permission**, the same work is a crime.

---

## Law to mention

Bangladesh now has a **Personal Data Protection Act, 2026**, listed on the government's law portal as Act No. 63 of 2026. One line about it makes any answer on data security stronger. **(check latest)**

## Two-minute revision

- **5 Vs:** volume, velocity, variety, veracity, value.
- **Data:** structured = table, semi-structured = JSON or XML, unstructured = image or voice.
- **Analytics:** what → why → what next → what to do.
- **Hadoop:** HDFS stores, MapReduce processes, YARN manages. 128 MB blocks, 3 copies.
- **MapReduce:** map → shuffle and sort → reduce.
- **Batch** = interest at night. **Stream** = fraud alert.
- **Warehouse** = clean, schema on write. **Lake** = raw, schema on read.
- **ETL** cleans before loading. **ELT** cleans after loading.
- **At rest** AES, **in transit** TLS, **in use** access control and enclaves.
- **Masking** hides, **tokenization** substitutes, **encryption** scrambles with a key.
- **Incremental** = since any backup. **Differential** = since the last full.
- **RPO** = data loss. **RTO** = downtime. DRP is part of BCP.
- **Incident response:** P-I-C-E-R-L.
- **VA** finds. **PT** proves.

## Think about these (no writing needed)

Try to answer in your head, then open the answers.

1. A bank wants an SMS alert within two seconds of a suspicious payment. Batch or stream?
2. Call recordings and cheque images must be kept for future AI work. Warehouse or lake?
3. A developer needs realistic customer data for testing. What should the bank give?
4. Full backup on Friday, incremental every night, crash on Wednesday morning. How many backups are needed to restore?
5. A bank accepts at most 5 minutes of data loss. Is this RPO or RTO?
6. A 300 MB file is stored in HDFS with default settings. How many blocks, and how many with copies?

<details>
<summary>Answers</summary>

1. Stream processing.
2. Data lake, because the data is raw and unstructured.
3. A copy with static masking, never the real data.
4. Five: Friday's full plus Saturday, Sunday, Monday and Tuesday nights.
5. RPO.
6. Three blocks (128 + 128 + 44), so nine with 3 copies.

</details>

## Related

- [Disaster recovery, high availability and virtualization](../../../content-source/01-Data-Centre-Virtualization/notes/04-recovery-availability-virtualization.md)
- [AI, ML and big data short notes](../../../BB-AD-ICT-2026/08-AI-ML-BigData/notes.md)
- [Secure network with a DMZ](../../10-Cyber-Security/notes/01-secure-network-dmz.md)
- [Personal Data Protection Act, 2026](https://bdlaws.minlaw.gov.bd/act-1692.html) on the Bangladesh Laws portal
