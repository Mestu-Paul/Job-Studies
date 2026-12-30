# Open Banking, AI, Blockchain and CBDC (Bangladesh focus)

This note continues [Fintech and Payment Systems](01-payment-systems.md). It is made for reading: each section explains the idea with a story first, then lists the points an examiner looks for.

- Sections 1 to 3: open banking, e-KYC, AI in banking.
- Sections 4 to 8: blockchain.
- Sections 9 to 14: cryptocurrency, CBDC and the digital taka.

> Lines marked **(check latest)** can change. Look at the Bangladesh Bank website before the exam.

---

## 1. Open banking and APIs

### What happens

Rahim has accounts in three banks. To see his total balance he opens three apps. His banks hold his data, but no other service can use it, even if Rahim wants that.

In **open banking**, Rahim gives **consent**, and his banks share selected data or payment functions with a **licensed third party** through a secure **API**. Now one budgeting app can show all three balances. A lender can read six months of his transactions and decide a loan in minutes.

An **API** (application programming interface) is a fixed set of requests that one program may send to another. A waiter is a good picture: you order from the menu, the waiter carries the order to the kitchen and brings the food back. You never enter the kitchen. In the same way, the app never enters the bank's database.

```
Customer ── gives consent ──► Bank
   │                           │
   ▼                           ▼
Third-party app ── request ──► API gateway ──► Core banking
                ◄── data ────  (checks token, limits, logs)
```

The app never gets Rahim's password. The bank checks him on its own login page, then gives the app a **token** that allows only what he agreed to, for a limited time. This is the **OAuth 2.0** method.

### Key points

- Open banking = sharing bank data and services with licensed third parties, **with customer consent**, through **secure APIs**.
- **Two kinds of service:** *account information* (read balances and transactions) and *payment initiation* (start a payment from the customer's account).
- **API types:** *private* (inside the bank), *partner* (chosen companies), *public or open* (any registered developer).
- **Benefits:** more competition, new services, faster loans, better customer choice, inclusion.
- **Risks:** data privacy, weak APIs, fraud by fake apps, unclear liability when something goes wrong.
- **Controls:** OAuth 2.0 tokens, TLS, strong customer authentication, API gateway with rate limits, consent that can be withdrawn, audit logs, licensing of third parties.
- **World examples:** the UK's Open Banking programme and the EU's PSD2 rule made banks open their APIs.

---

## 2. e-KYC

### What happens

**KYC** (know your customer) means a bank must confirm who you are before it opens an account. On paper this needs forms, photos, NID copies and days of checking.

With **e-KYC**, you photograph your NID and take a selfie on your phone. The system reads the NID, checks it against the **Election Commission's NID database**, and compares your face or fingerprint. The account opens in minutes.

```
NID photo ─► OCR reads the data ─► NID database check ─► face or fingerprint match ─► account opens
```

### Key points

- e-KYC = digital identity verification using NID data and biometrics.
- **Benefits:** minutes instead of days, low cost, less paper, fewer fake accounts, and reach into villages without a branch.
- **Liveness detection** asks you to blink or turn your head, so a printed photo cannot pass.
- **Risks:** fake or stolen NIDs, deepfakes, biometric data leaks (a fingerprint cannot be changed like a password), and people without a smartphone.
- It supports **AML/CFT** rules, which fight money laundering and terrorist financing.

---

## 3. AI in banking

### 3.1 Credit scoring

A tea-stall owner has no salary slip and no loan history, so a traditional bank says no. An AI model looks at **alternative data**: her QR sales, wallet use, bill payments and mobile recharges. It finds that customers with this pattern usually repay, and offers a small loan.

The danger is **bias**. If the old data contains unfair decisions, the model learns them. A bank must also be able to **explain** why a loan was refused.

### 3.2 Fraud detection

Your card is normally used in Dhaka for amounts under Tk 5,000. At 3 am it is used abroad for Tk 90,000. The model compares this with your normal behaviour, gives a high **risk score**, and the bank blocks the payment or asks for an OTP. All this happens before the payment completes.

Two errors matter:
- **False positive:** a genuine payment is blocked. The customer is annoyed.
- **False negative:** a fraud passes. The bank loses money.

### 3.3 Chatbots

A chatbot uses **natural language processing (NLP)** to understand a question such as "why was my card declined?" It answers common questions at any hour and passes hard cases to a human.

### Key points

| Use | What AI does | Main risk |
|---|---|---|
| Credit scoring | Predicts repayment from history and alternative data | Bias, no explanation |
| Fraud detection | Finds unusual transactions in real time | False positives and negatives |
| Chatbot | Answers customers 24/7 using NLP | Wrong answers, data leakage |
| AML monitoring | Finds suspicious chains of transfers | Too many false alerts |

- **Safe use:** good data, human review of important decisions, explainable models, regular testing, privacy protection.

---

## 4. How a blockchain works

### What happens

Imagine a village where everyone keeps a copy of the same account book. When Karim pays Salma, it is announced to all and everyone writes it down. If Karim later changes his own book, the other books show that he is lying. No single headman is needed.

A **blockchain** is that shared book, kept by computers called **nodes**. Transactions are grouped into **blocks**, and each block stores the **hash** of the block before it.

A **hash** is a fixed-length fingerprint of data. Change one letter and the whole hash changes.

```
┌────────────┐      ┌────────────┐      ┌────────────┐
│ Block 1    │      │ Block 2    │      │ Block 3    │
│ Prev: 0000 │◄─────│ Prev: A1F3 │◄─────│ Prev: 7C9E │
│ Data       │      │ Data       │      │ Data       │
│ Hash: A1F3 │      │ Hash: 7C9E │      │ Hash: D204 │
└────────────┘      └────────────┘      └────────────┘
```

Suppose someone edits Block 1. Its hash is no longer A1F3, but Block 2 still says A1F3. The chain is visibly broken. The attacker would have to rebuild every later block, on most of the network, faster than the honest nodes. That is why old records are called **immutable**.

### Steps of one transaction

1. The sender creates a transaction and **signs it with a private key**.
2. It is broadcast to the nodes.
3. Nodes check the signature and the balance.
4. Valid transactions are grouped into a block.
5. The nodes agree on the block through a **consensus** method.
6. The block is linked to the chain by its hash, and every node updates its copy.

### Key points

- **Block contents:** previous hash, timestamp, transactions, **Merkle root** (one hash that summarises all transactions in the block), and a **nonce** in proof of work.
- **Features:** decentralised, distributed, immutable, transparent, secured by cryptography, consensus-based.
- A **51% attack** happens when one party controls most of the network's power and can rewrite recent blocks.
- Blockchain is one kind of **DLT** (distributed ledger technology).
- It protects data **after** entry. If false data is entered, it is stored forever: "garbage in, garbage out."

---

## 5. Blockchain and a centralised database

| Point | Blockchain | Centralised database |
|---|---|---|
| Control | Shared by many nodes | One organisation |
| Copies | Every full node keeps one | One main copy plus backups |
| Changing data | Add only; old data stays | Insert, update and delete |
| Trust | In the protocol and cryptography | In the administrator |
| Speed | Slower, because nodes must agree | Fast |
| Single point of failure | No | Yes, unless replicated |
| Best for | Parties who do not fully trust each other | One organisation's own records |

**Which one should a bank use?** Core banking needs high speed, privacy and corrections, so a centralised database fits. Trade finance involves banks, importers, ports and insurers who do not share one trusted owner, so a blockchain fits.

---

## 6. Public, private and consortium blockchains

| Point | Public | Private | Consortium |
|---|---|---|---|
| Who can join | Anyone | One organisation's users | A chosen group of organisations |
| Who validates | Any node that follows the rules | The owner | Selected member nodes |
| Speed | Slow | Fast | Fast |
| Privacy | Low; records are visible | High | High among members |
| Decentralised | Fully | Little | Partly |
| Example | Bitcoin, Ethereum | A bank's internal ledger | A trade-finance network of banks |

- Public = **permissionless**. Private and consortium = **permissioned**.
- Common permissioned platforms are **Hyperledger Fabric** and **R3 Corda**.
- For banks, a **consortium** chain is usually the best answer: members are known, data stays private, and no single bank controls it.

### Bangladesh examples

- **August 2020:** Standard Chartered issued the country's first blockchain **letter of credit**, for Viyellatex, on the Contour network.
- **November 2020:** HSBC completed the first **cross-border** one, for fuel oil imported from Singapore. The bank said processing fell from 5–10 days to under 24 hours.

These are strong lines to use in an answer about blockchain in banking.

---

## 7. Consensus: proof of work and proof of stake

### What happens

If there is no headman, who writes the next page of the book?

In **proof of work (PoW)**, computers called **miners** race to solve a puzzle: find a **nonce** that makes the block's hash start with enough zeros. It can only be done by trying billions of guesses, but anyone can check the answer at once. The winner adds the block and earns a reward. Cheating wastes huge amounts of electricity.

In **proof of stake (PoS)**, **validators** lock up their own coins as a deposit. The system picks one to propose the block, and others confirm it. A validator who cheats loses part of the deposit, which is called **slashing**.

### Key points

| Point | Proof of work | Proof of stake |
|---|---|---|
| Chosen by | Computing power | Coins locked as stake |
| Participants | Miners | Validators |
| Energy use | Very high | Very low |
| Hardware | Special machines | Ordinary server |
| Cost of cheating | Wasted electricity and hardware | Loss of the stake |
| To attack | 51% of computing power | A very large share of staked coins |
| Main worry | Energy, mining pools | The rich gain more influence |
| Example | Bitcoin | Ethereum, since September 2022 |

Permissioned chains do not need mining. Members are known, so they use voting methods such as **PBFT** or **Raft**.

---

## 8. Smart contracts

### What happens

A vending machine is a simple contract. Put in the right money and the drink comes out. Nobody has to approve it.

A **smart contract** is a program stored on a blockchain that runs **by itself** when its conditions are met. In import trade: *if the shipping document is verified and the date is before 30 June, release the payment to the exporter.*

### Key points

- Self-executing code on a blockchain: "**if** this happens, **then** do that."
- **Benefits:** speed, no middleman, fewer disputes, transparent rules.
- **Limits:** a bug is hard to fix once deployed; the law may not recognise it; it cannot see the outside world by itself.
- An **oracle** is a service that brings outside data, such as a delivery status or exchange rate, into the contract.
- **Banking uses:** letters of credit, insurance claims, loan instalments, conditional government subsidies.

---

## 9. Cryptocurrency, fiat money and CBDC

Three words are often mixed up. Ask one question: **who stands behind it?**

- **Fiat money:** the taka in your pocket. The state and the central bank stand behind it.
- **Cryptocurrency:** Bitcoin. No one stands behind it; the price depends on demand.
- **CBDC:** a digital taka. The **central bank** stands behind it, exactly like a banknote.

| Point | Fiat (cash) | Cryptocurrency | CBDC |
|---|---|---|---|
| Issuer | Government or central bank | No central issuer | Central bank |
| Form | Paper and coin | Digital | Digital |
| Legal tender | Yes | No in most countries | Yes, where the law says so |
| Value | Stable | Very volatile | Same as cash |
| Control | Centralised | Decentralised | Centralised |
| Technology | None | Public blockchain | Central database or permissioned ledger |
| Privacy | High | Pseudonymous | Depends on the design |
| Example | Taka note | Bitcoin, Ether | e-CNY, e-Rupee, Sand Dollar |

**How is a CBDC different from bKash money?** Wallet money is a claim on a **private provider**, kept safe by a bank trust account. A CBDC is a direct claim on the **central bank**, so it carries no credit risk. This difference is a favourite exam point.

**Stablecoin:** a private crypto token tied to a currency such as the dollar. It is steadier than Bitcoin but depends on the issuer's reserves. It is not a CBDC.

**Bangladesh's position on crypto:** it is not legal tender. Bangladesh Bank has repeatedly told people and institutions to refrain from dealing in virtual currencies, citing the Foreign Exchange Regulation Act, 1947. **(check latest)**

---

## 10. What a CBDC is and why it matters

A **Central Bank Digital Currency (CBDC)** is a digital form of a country's money, issued by the central bank as its **own liability**, in the national currency unit.

### Why countries want it

1. **Safety:** no credit risk, because the central bank itself owes the money.
2. **Inclusion:** people without a bank account can hold it.
3. **Lower cost:** less printing, carrying and guarding of cash.
4. **Faster payments,** including across borders.
5. **Traceability:** harder to launder money or avoid tax.
6. **Programmable payments:** a farm subsidy that can be spent only on seed and fertiliser.
7. **Monetary sovereignty:** a public alternative to private crypto and foreign payment platforms.

### Why some hesitate

1. **Bank disintermediation:** people may move deposits from banks to the central bank. Banks then have less to lend.
2. **Faster bank runs** in a crisis, because moving money takes one tap.
3. **Privacy:** the state could see every payment.
4. **Cyber risk:** one national target.
5. **Cost and overlap:** good digital payment systems may already exist.

---

## 11. Types of CBDC

### 11.1 Retail and wholesale

| Point | Retail CBDC | Wholesale CBDC |
|---|---|---|
| Users | The public and shops | Banks and financial institutions |
| Purpose | Daily payments, like digital cash | Interbank and securities settlement |
| Amount | Small, very many | Large, fewer |
| Similar to | Banknotes | Bank reserves at the central bank |
| Main benefit | Inclusion, less cash | Faster and safer settlement, cross-border |
| Main risk | Deposits leave banks; privacy | Integration with RTGS |
| Example | Sand Dollar, eNaira | Singapore's wholesale trials |

### 11.2 Token-based and account-based

- **Token-based** works like a banknote. The question is "**is this token genuine?**" Whoever holds the private key can spend it.
- **Account-based** works like a bank account. The question is "**are you the account owner?**" Identity must be proved.

| Point | Token-based | Account-based |
|---|---|---|
| Checks | The token | The person's identity |
| Privacy | Higher | Lower |
| Offline use | Easier | Harder |
| If the key or phone is lost | Money may be lost | Account can be recovered |
| AML control | Harder | Easier |

### 11.3 How it reaches people

| Model | Who issues | Who serves the customer |
|---|---|---|
| Direct (unilateral) | Central bank | Central bank |
| **Intermediated (two-tier)** | Central bank | Banks and payment companies |
| Synthetic | Private firms, backed by central-bank money | Private firms |

The **two-tier** model is the most practical: the central bank does not have to serve millions of customers, and banks keep their role. China's e-CNY uses it.

---

## 12. The world picture

- **Launched for the public:** the Bahamas' **Sand Dollar** (2020), Nigeria's **eNaira** (2021) and Jamaica's **JAM-DEX** (2022).
- **Large pilots:** China's **e-CNY** and India's **e-Rupee** (pilots from late 2022).
- **Preparing:** the **digital euro**, which is not issued yet. **(check latest)**
- **Lesson from Nigeria:** launching is easy, adoption is hard. Few people used the eNaira, because of low awareness and low trust.
- **Lesson from China:** people already happy with Alipay and WeChat Pay saw little extra value in the e-CNY.

---

## 13. Bangladesh and the digital taka

Read this section twice. The central bank has published a research paper on this topic: *CBDC: Concepts and Prospects in Bangladesh* (BB Working Paper 2601, **February 2026**). It gives the authors' views, not an official decision.

**The paper's position:** Bangladesh should **not rush** to issue a CBDC, because its digital payment systems are already strong. It should also **not be reluctant**. It should prepare a roadmap, do research and try a small pilot.

**The steps it suggests:**

1. Set a clear **vision** and research the need for a CBDC.
2. **Compare** its benefits with existing systems (MFS, NPSB, RTGS) and its cost.
3. Form a **technical team** to study interoperability, cyber security, digital ID and DLT, and build an **e-taka prototype**.
4. Review the **law**: legal tender, AML/CFT and monetary policy.
5. Run a wide **survey** of banks, non-banks and the public.
6. If the results are good, start a **small pilot** and expand it slowly.
7. Join **cross-border** work with other central banks, especially on wholesale CBDC.

**Useful figures from the paper:**

- About **145 million** mobile money accounts by June 2025, from 13 providers.
- ATMs per 100,000 adults rose from 8 in 2016 to 16 in 2024.
- Only about 9% of adults used internet banking in December 2024.

**Status:** research stage. No digital taka has been launched. **(check latest)**

**A balanced exam ending:** "Bangladesh should move step by step: research, legal reform, a limited two-tier pilot, and only then a wider launch, so that innovation does not weaken bank deposits or financial stability."

---

## 14. Threats to a CBDC and how to prevent them

| Threat | What can happen | Prevention |
|---|---|---|
| Cyber attack or DDoS | National payments stop | Redundant data centres, DDoS protection, 24/7 SOC, tested DR plan |
| Double spending | The same token is spent twice | Central or ledger validation, secure chips for offline use |
| Counterfeit tokens | Fake digital money | Digital signatures, keys in an HSM |
| Theft of keys or wallets | Users lose money | MFA, device binding, wallet recovery, awareness |
| Insider misuse | Unauthorised issue of money | Maker-checker, separation of duties, audit logs |
| Privacy breach | Spending habits exposed | Tiered privacy, encryption, data protection law |
| Deposits leaving banks | Banks lend less | **Holding limits**, no interest, two-tier model |
| Money laundering | Illegal transfers | e-KYC, transaction limits, AI monitoring |
| Future quantum attack | Today's signatures could be broken | Plan for post-quantum cryptography |

An **HSM** (hardware security module) is a tamper-resistant device that stores cryptographic keys. A **SOC** (security operations centre) is a team that watches systems day and night.

---

## Two-minute revision

- **Open banking** = consent + licensed third party + secure API. OAuth token, never the password.
- **e-KYC** = NID + biometric + liveness check.
- **AI** = credit scoring (bias), fraud detection (false positives), chatbots (NLP).
- **Blockchain** = blocks linked by hashes, copied to many nodes, agreed by consensus.
- Public = anyone. Private = one owner. **Consortium = best for banks.**
- **PoW** = computing power (Bitcoin). **PoS** = locked coins (Ethereum since 2022).
- **Smart contract** = code that runs by itself. **Oracle** = brings in outside data.
- **CBDC** = digital money that is the central bank's liability. Crypto has no issuer; wallet money is a private claim.
- **Retail** = public. **Wholesale** = banks. **Token** = is it genuine? **Account** = who are you?
- **Two-tier** = central bank issues, banks distribute.
- Launched: Sand Dollar, eNaira, JAM-DEX. Pilots: e-CNY, e-Rupee.
- **Bangladesh:** research first, then prototype, survey and small pilot.

## Think about these (no writing needed)

Try to answer in your head, then open the answers.

1. Why does changing one old block break the whole chain?
2. Why would a group of banks choose a consortium chain over a public one?
3. What is the difference between Tk 500 in a bKash wallet and Tk 500 in a CBDC?
4. Why do central banks set a limit on how much CBDC one person can hold?
5. In open banking, why does the third-party app get a token and not the password?

<details>
<summary>Answers</summary>

1. The block's hash changes, but the next block still stores the old hash, so the link no longer matches.
2. Members are known, data stays private, it is faster, it needs no mining, and no single bank controls it.
3. The wallet money is a claim on a private provider. The CBDC is a claim on the central bank, so it has no credit risk.
4. To stop large deposits moving out of commercial banks, which would reduce lending and could cause a bank run.
5. A token allows only what the customer agreed to, expires, and can be cancelled. A password gives full access.

</details>

## Sources

- Bangladesh Bank, [Working Paper 2601: CBDC, Concepts and Prospects in Bangladesh](https://www.bb.org.bd/pub/research/workingpaper/wp2601.pdf), February 2026.
- [Atlantic Council CBDC Tracker](https://www.atlanticcouncil.org/cbdctracker/).
- [First blockchain LC in Bangladesh](https://www.tbsnews.net/economy/banking/standard-chartered-bank-issues-countrys-first-blockchain-letter-credit-119776) and [first cross-border one](https://www.thedailystar.net/node/1987393).
- [Bangladesh Bank on virtual currencies](https://www.tbsnews.net/economy/banking/refrain-dealing-virtual-assets-currencies-bb-497086), 2022.

Next: [Big data and data security](03-big-data-data-security.md).
