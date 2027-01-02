# Fintech, Payment Systems, CBDC and Big Data: Written Practice 01

15 questions, **10 marks** each (Q15 is practice for the 10-mark **focus writing** part). Answer in English, the way you will write in the exam.

**How to practise**
1. Write on paper. Give yourself 10 minutes the first time and **6 minutes** later on.
2. Then open the answer and mark yourself using the **marking points**.
3. If you score below 7, try again after 3 days.
4. Start with the ★★★ questions. If time is short, do only those.

**Pattern coverage.** Every question is built on a concept that appears in the coaching written list for this topic (fintech, payment systems, CBDC, big data, data security) or in the BB question bank. The wording and the numbers are new. The "Seen in" column shows where each concept appeared. One part of Q7 (the regulatory sandbox) is a likely gap and is marked New.

| Q | Topic | Priority | Seen in | Score 1 | Score 2 |
|---|---|---|---|---|---|
| 1 | Payment, clearing, settlement; gross vs net | ★★★ | Coaching list | | |
| 2 | BACPS, BEFTN, RTGS, NPSB: compare and choose | ★★★ | Coaching list | | |
| 3 | Scenario: NPSB transfer debited but not credited | ★★★ | Coaching list (NPSB working) | | |
| 4 | MFS working, e-money, agent banking, Binimoy | ★★★ | Coaching list | | |
| 5 | Bangla QR, NFC, payment gateway vs processor | ★★ | Coaching list; BB prelim MCQ (NFC) | | |
| 6 | e-KYC and AI: credit scoring, fraud detection for MFS | ★★★ | Coaching list | | |
| 7 | Open banking and APIs; regulatory sandbox | ★★ | Coaching list; sandbox New | | |
| 8 | Blockchain: working, vs database, types, consensus | ★★★ | Coaching list | | |
| 9 | CBDC: retail/wholesale, token/account, architecture | ★★★ | Coaching list | | |
| 10 | Scenario: risks of launching a digital taka | ★★★ | Coaching list (CBDC threats) | | |
| 11 | Big data: 5 Vs, analytics types, Hadoop, MapReduce | ★★★ | Coaching list | | |
| 12 | Warehouse, lake, lakehouse; ETL/ELT; batch vs stream | ★★ | Coaching list | | |
| 13 | Data protection: states of data, masking, tokenization, backup, RTO/RPO | ★★★ | Coaching list | | |
| 14 | SWIFT and the 2016 heist: incident response | ★★★ | Coaching list; Bank IT common | | |
| 15 | Focus writing: Cashless Bangladesh / AI in banking | ★★★ | BB written format | | |

---

## Q1. Define payment, clearing and settlement with an example. Differentiate gross settlement and net settlement. Three banks exchange the payments below in one day. Find the amount each bank must pay or receive under net settlement, and compare the liquidity needed under gross and net settlement.

| From | To | Amount (Tk lakh) |
|---|---|---|
| Bank A | Bank B | 50 |
| Bank B | Bank A | 30 |
| Bank B | Bank C | 20 |
| Bank C | Bank A | 10 |

<details><summary>Answer</summary>

**Definitions**
- **Payment:** the payer's instruction to transfer money to a payee, such as a cheque, a card swipe or an app transfer.
- **Clearing:** the exchange and checking of payment instructions between the banks, and the calculation of **who owes whom**.
- **Settlement:** the actual movement of money between the banks' accounts at the central bank. After settlement the payment is **final**.

**Example.** Karim gives Rahim a cheque drawn on Bank X. Rahim deposits it at Bank Y. Bank Y sends the cheque image to BACPS, and Bank X verifies and accepts it: this is **clearing**. At the end of the session, Bangladesh Bank debits Bank X's account and credits Bank Y's account: this is **settlement**.

**Gross vs net**

| Point | Gross settlement | Net settlement |
|---|---|---|
| How | Each payment settled separately | Payments added up; only the difference is settled |
| Time | Real time (as each payment arrives) | Deferred, at the end of a session |
| Liquidity needed | High | Low |
| Settlement risk | Very low; final at once | Higher until the session settles |
| Bangladesh example | RTGS | BACPS, BEFTN, NPSB (interbank) |

**Calculation** (Tk lakh)

- A: pays 50, receives 30 + 10 = 40, so **net −10 (pays 10)**
- B: receives 50, pays 30 + 20 = 50, so **net 0**
- C: receives 20, pays 10, so **net +10 (receives 10)**

Check: −10 + 0 + 10 = 0.

- **Gross settlement:** 4 transfers totalling 50 + 30 + 20 + 10 = **Tk 110 lakh** must move.
- **Net settlement:** one movement of **Tk 10 lakh** (A pays, C receives) settles the day.

So netting saves liquidity (10 against 110), but until the session settles, each bank carries the risk that another bank fails to pay.

**Marking points**
- The three definitions and one example: 3
- A gross vs net table with at least four points: 3
- Correct net positions, with the check that they sum to zero: 3
- A closing line on the liquidity-versus-risk trade-off: 1

See [01-payment-systems](../notes/01-payment-systems.md) §2–3.

</details>

---

## Q2. Compare BACPS, BEFTN, RTGS and NPSB. A company must (a) pay Tk 10 crore today to buy land, (b) pay monthly salaries to 4,000 staff who hold accounts in 30 banks, (c) collect electricity bills every month from customers' accounts, and (d) let its officer send Tk 15,000 at 11 pm to a colleague in another bank. Which system fits each, and why?

<details><summary>Answer</summary>

All four are run by Bangladesh Bank. BACPS and BEFTN are the two parts of **BACH** (Bangladesh Automated Clearing House).

| Point | BACPS | BEFTN | RTGS | NPSB |
|---|---|---|---|---|
| Full name | Bangladesh Automated Cheque Processing System | Bangladesh Electronic Funds Transfer Network | Real-Time Gross Settlement | National Payment Switch Bangladesh |
| Started | 2010 | 2011 | 2015 | 2012 |
| Instrument | Paper cheque (image + MICR data) | Electronic credit or debit | Electronic credit | Card, ATM, POS, internet or app transfer |
| Processing | Sessions, cheque truncation | Batches in sessions | One by one, immediately | Online, in seconds |
| Settlement | Deferred net | Deferred net | Gross, real time, final | Deferred net between banks |
| Amount | Any (separate high-value session) | Any; good for bulk | High value (minimum Tk 1 lakh for BDT) | Small; per-transaction limits |
| Hours | Business days | Business days | Bangladesh Bank business hours (not 24/7) | 24/7 for the customer |
| Typical use | Cheques | Salary, pension, dividend, bill collection | Large, urgent interbank and corporate payments | ATM sharing, POS, small interbank transfers |

*(Check the latest limits and hours on the Bangladesh Bank website before the exam.)*

**Choices**

| Case | System | Reason |
|---|---|---|
| (a) Tk 10 crore land payment today | **RTGS** | High value and urgent. Gross settlement makes it final and irrevocable at once, so the seller has certainty. It is far above the minimum. |
| (b) Salaries to 4,000 staff in 30 banks | **BEFTN (credit)** | A bulk, recurring payment. One file goes to many banks, and it is cheap. Arrival within hours is fine. |
| (c) Monthly electricity bills | **BEFTN (debit)** | A pull payment, made with the customer's prior mandate. RTGS and NPSB are push-only. |
| (d) Tk 15,000 at 11 pm | **NPSB** | A small amount outside RTGS hours. NPSB is real time for the customer. |

**Marking points**
- A comparison table with at least six points across the four systems: 5
- Four correct choices: 4
- A reason for each choice, especially "debit transfer" for (c) and "hours/finality" for (a): 1

See [01-payment-systems](../notes/01-payment-systems.md) §4–6 and §10.

</details>

---

## Q3. Scenario: A customer sends Tk 25,000 from her bank app to a friend's account in another bank through NPSB. Her account is debited, but after an hour the friend says nothing has arrived. Explain how an NPSB fund transfer flows, where it can fail, and how the case is resolved. Why is a central switch better than direct links between banks?

<details><summary>Answer</summary>

**Normal flow**
```
Customer app ──► Sender bank (checks PIN/OTP, debits account)
                       │ request
                       ▼
                     NPSB switch ──► Receiver bank (checks account, credits it)
                       ▲                   │
                       └──── response ─────┘
Sender bank ◄── success/fail ── NPSB
```
1. The sender bank authenticates the customer and **debits** her account. The money sits in a suspense (pending) state.
2. The request goes to **NPSB**, which routes it to the receiver bank.
3. The receiver bank checks that the account is valid, **credits** it and sends a response.
4. NPSB passes the response back. The sender bank marks the transfer successful.
5. Between the banks, the totals are settled later, **net**, at Bangladesh Bank.

**Where it can fail**

| Failure point | What happened |
|---|---|
| Timeout between the sender bank and NPSB | The request never reached the receiver |
| Receiver bank down, or account closed or mismatched | The receiver rejected it, but the reply was lost or delayed |
| Receiver credited, but the response was lost | The money arrived, but the sender's app still shows "pending" |
| Receiver's core banking delayed the posting | Credit will appear late |

**How it is resolved**
1. Both the sender bank and the receiver bank have the **transaction reference** (STAN/RRN). The customer gives it to her bank's call centre or branch.
2. Each day the banks **reconcile** their records with the NPSB settlement report. This shows whether the receiver accepted the transfer.
3. If the receiver **did not** credit the account, the sender bank **reverses** (refunds) the amount to the customer.
4. If the receiver **did** credit the account, the friend is asked to check again; the receiver bank traces it.
5. If the bank does not solve it within its service time, the customer can complain to **Bangladesh Bank's customer complaint channel**.

The key idea is that the system is designed so money is **never lost**. It is either credited to the receiver or returned to the sender after reconciliation.

**Why a central switch**
- With direct links, n banks need n(n−1)/2 links: **60 banks need 1,770 links**. With a switch, each bank needs **one** link, so 60 in total.
- One standard message format and one dispute process.
- Any card works at any bank's ATM or POS; costs fall and card use grows.

**Marking points**
- The flow, with a diagram and the debit → switch → credit → response steps: 3
- At least three failure points: 2
- Resolution: reference, reconciliation, reversal, complaint: 3
- Central switch vs direct links, with the link count: 2

See [01-payment-systems](../notes/01-payment-systems.md) §5.

</details>

---

## Q4. What is Mobile Financial Services (MFS)? Explain how it works, from cash-in to cash-out. What is e-money, and how is it kept safe? Differentiate MFS and agent banking. How does Binimoy solve the "separate islands" problem?

<details><summary>Answer</summary>

**MFS** lets a person with only a mobile phone keep money in a **wallet** and make payments. Bangladesh examples: bKash, Nagad, Rocket.

**Working**
1. **Open a wallet:** NID + mobile number, verified through **e-KYC**.
2. **Cash-in:** the customer gives cash to an **agent**; the agent sends the same amount of e-money to the wallet.
3. **Use:** send money (P2P), pay merchants, pay bills, buy airtime, receive salary, government allowances and inward remittance.
4. **Cash-out:** the agent takes e-money from the wallet and gives cash, for a fee.

**E-money** is a digital claim on the provider, stored in the wallet, equal to cash paid in. **Safety:** for every taka of e-money, real money is kept in a **trust and settlement account at a bank**, so it is backed one to one. Bangladesh uses a **bank-led model**, in which the MFS is licensed and supervised by Bangladesh Bank.

**MFS vs agent banking**

| Point | MFS | Agent banking |
|---|---|---|
| Run by | A licensed MFS provider (bank-led) | A bank, through appointed agents |
| Customer gets | A mobile wallet with limits | A full bank account |
| Services | Cash-in/out, P2P, bills, merchant payments | Deposit, withdrawal, account opening, remittance, loans via the bank |
| Device | Basic phone is enough | Agent's outlet with a biometric device |
| Aim | Fast, cheap payments for the unbanked | Bank services in villages without a branch |

**Binimoy (IDTP, 2022).** Earlier, banks, MFS wallets and payment service providers could not easily pay one another; each was an island. Binimoy is a common **interoperable platform** that connects **banks, MFS and PSPs**, so a user of one service can pay a user of another. Bangladesh Bank's planned **Inclusive Instant Payment System (IIPS)** continues this idea on a single real-time platform *(check the latest status)*.

**Risks to mention:** fraud calls and PIN sharing, agent fraud, money laundering and illegal *hundi* through wallets.

**Marking points**
- A definition and the four-step working: 3
- E-money and the trust account: 2
- An MFS vs agent banking table: 3
- Binimoy and interoperability: 2

See [01-payment-systems](../notes/01-payment-systems.md) §7–8.

</details>

---

## Q5. What is Bangla QR, and how does a QR payment work? What is NFC, and why is it used for contactless payment? Differentiate a payment gateway and a payment processor, showing the flow of an online card payment.

<details><summary>Answer</summary>

**Bangla QR** is a **single national QR standard**. One QR sticker at a shop works with every bank, MFS or PSP app that supports it (interoperable).

**QR payment steps**
1. The merchant's QR holds the merchant ID and account details.
2. The customer scans it with any supporting app and enters the amount.
3. The customer confirms with a PIN; the app sends the payment.
4. The money moves to the merchant's account; the merchant gets a notification in seconds.

**Benefits:** no POS machine needed, less cash handling, and a digital sales record that later helps small shops get loans.

**NFC (Near Field Communication)** is a short-range wireless technology that works only at a distance of a few centimetres. A contactless card or phone is tapped on the POS terminal.
- The short range makes it hard to capture from far away.
- The card or phone sends a **one-time cryptogram** (EMV contactless), so a copied transaction cannot be replayed.
- Phones use **tokenization**: the real card number is replaced by a token.
- Small payments may need no PIN; larger ones do.

**Payment gateway vs payment processor**

| Point | Payment gateway | Payment processor |
|---|---|---|
| Role | The secure "front door" of an online shop | The engine that moves the transaction between banks and networks |
| Does | Collects card data, encrypts it, passes it on, and returns approved/declined | Sends the authorisation to the card network and issuer, then handles clearing and settlement |
| Seen by | The customer, on the checkout page | Mostly hidden |
| Example in Bangladesh | Gateways used by e-commerce sites | Processors working for the acquiring bank |

**Online card payment flow**
```
Customer ─► Merchant website ─► Payment gateway ─► Acquirer / processor
                                                         │
                                       Card network (Visa, Mastercard)
                                                         │
                                                   Issuer bank (checks balance, OTP/3-D Secure)
Approval travels back the same way ◄─────────────────────┘
Settlement happens later: issuer → network → acquirer → merchant account
```

**Marking points**
- Bangla QR definition, steps and benefit: 3
- NFC: short range, cryptogram and tokenization: 2
- A gateway vs processor table: 3
- The card flow diagram with issuer, acquirer and network: 2

See [01-payment-systems](../notes/01-payment-systems.md) §7.2 and §9.

</details>

---

## Q6. What is e-KYC? How is AI used in banking for credit scoring and fraud detection? Scenario: an MFS provider is losing money to fake "your account is blocked, tell me the OTP" calls and to agent fraud. Design a fraud detection approach.

<details><summary>Answer</summary>

**e-KYC** is digital identity verification:
```
NID photo ─► OCR reads the data ─► check with the Election Commission NID database
          ─► face or fingerprint match (with liveness check) ─► account opens
```
It opens an account in minutes instead of days, reduces fake accounts and supports AML/CFT.

**AI in banking**
- **Credit scoring:** predicts repayment from history and **alternative data** (wallet use, QR sales, bill payments). This lets people without a salary slip get small loans. *Risks:* bias learnt from old data, and the need to explain a refusal.
- **Fraud detection:** learns each customer's normal behaviour and gives each transaction a **risk score** in real time. A high score leads to a block, a step-up OTP or a manual review.
- Errors: a **false positive** blocks a genuine payment (the customer is annoyed); a **false negative** lets a fraud through (money is lost).

**Fraud detection design for the MFS**

| Layer | What to do |
|---|---|
| 1. Data | Collect device ID, SIM change, location, time, amount, receiver, agent ID and the history of each wallet |
| 2. Rules (fast, simple) | Flag: a new device plus a large cash-out; a SIM swap in the last 24 hours; many small transfers to one new wallet; an agent with unusual cash-out volume at night |
| 3. ML model | Score each transaction against the customer's and the agent's normal pattern (anomaly detection); combine wallet links to catch **mule** wallets |
| 4. Action by score | Low: allow. Medium: extra verification (PIN + OTP, call-back). High: hold the transaction and freeze the receiving wallet for review |
| 5. Case handling | A fraud team reviews alerts; confirmed cases are fed back to retrain the model |
| 6. Prevention | Device binding, OTP messages that say "never share", awareness campaigns, transaction limits, agent KYC and audits |
| 7. Measure | Track the false-positive and false-negative rates; tune thresholds |

For social engineering, the key is that the **victim** authorises the transfer, so the model must watch the **receiver** side (new wallets, fast cash-out) and the device or SIM change, not only the sender's PIN.

**Marking points**
- The e-KYC steps, with liveness: 2
- Credit scoring and fraud detection, with risks: 3
- A layered design: data, rules, ML, actions, feedback: 4
- False positive vs false negative: 1

See [02-open-banking-ai-blockchain-cbdc](../notes/02-open-banking-ai-blockchain-cbdc.md) §2–3.

</details>

---

## Q7. What is open banking? Explain the role of APIs, with a diagram, and how customer data is protected. What is a regulatory sandbox, and why does a central bank use one for fintech?

<details><summary>Answer</summary>

**Open banking** lets a bank share selected customer data or payment functions with a **licensed third party**, **only with the customer's consent**, through secure **APIs**.

An **API** is a fixed set of requests one program may send to another. The third-party app never enters the bank's database or sees the customer's password.

```
Customer ── gives consent ──► Bank login page
Third-party app ── request + token ──► API gateway ──► Core banking
                ◄────── data ──────── (checks token, scope, rate limit, logs)
```

**Two services**
- **Account information:** read balances and transactions, for example in a budgeting app or for a quick loan decision.
- **Payment initiation:** start a payment from the customer's account.

**API types:** private (inside the bank), partner (selected companies) and public/open (any registered developer).

**Protection**
- **OAuth 2.0:** the customer logs in at the bank, and the app receives a limited, expiring **token**.
- **TLS** encryption in transit; strong customer authentication.
- An **API gateway** with rate limits, input checks and logging.
- Consent that the customer can see and **withdraw**.
- Licensing and audit of third parties.

**Benefits:** competition, new services, faster loans, inclusion. **Risks:** privacy, weak APIs, fake apps, unclear liability.

**Regulatory sandbox**
- A controlled test space set up by the regulator. A fintech firm can test a new product with **real customers**, but in a **limited number, for a limited time and under close supervision**, with some rules relaxed.
- **Why:** the regulator learns about the new technology before writing rules; innovation is not blocked; customers are protected by limits and a safe exit plan.
- Steps: apply → eligibility check → test with limits → report → exit (full licence, changes, or stop).
- Bangladesh Bank has taken fintech-innovation initiatives, including a sandbox approach *(check the latest guideline before the exam)*.

**Marking points**
- A definition with the words "consent" and "API": 2
- The diagram and the two services: 3
- At least four protection controls: 3
- Sandbox: definition, purpose, limits: 2

See [02-open-banking-ai-blockchain-cbdc](../notes/02-open-banking-ai-blockchain-cbdc.md) §1.

</details>

---

## Q8. What is blockchain? Explain how a transaction is added, with a diagram. Differentiate a blockchain and a centralised database. Briefly explain the types of blockchain and the PoW and PoS consensus mechanisms. Which type suits a group of banks sharing trade-finance documents?

<details><summary>Answer</summary>

**Blockchain** is a **distributed ledger**: many nodes hold the same copy of the records. Records are grouped into blocks, and each block stores the **hash of the previous block**, so changing an old record breaks every later link.

```
[Block 1]──►[Block 2]──►[Block 3]
 data        data        data
 prev hash   prev hash=H(B1) prev hash=H(B2)
 own hash    own hash    own hash
```

**Steps of one transaction**
1. The user creates a transaction and **signs** it with a private key.
2. It is **broadcast** to the nodes.
3. The nodes **validate** the signature and balance.
4. A miner or validator puts valid transactions into a new block.
5. The nodes reach agreement through **consensus**.
6. The block is linked to the chain, and every node updates its copy.

**Blockchain vs centralised database**

| Point | Blockchain | Centralised database |
|---|---|---|
| Control | Shared among nodes | One owner or administrator |
| Data change | Append-only; past records are practically immutable | Create, read, update and delete freely |
| Trust | Comes from cryptography and consensus | Comes from trusting the owner |
| Speed | Slower (consensus) | Fast |
| Single point of failure | No | Yes, unless replicated |
| Best for | Many parties who do not fully trust each other | One organisation's internal data |

**Types**
- **Public:** anyone can join and read (Bitcoin).
- **Private:** one organisation controls who joins.
- **Consortium:** a group of organisations shares control.
- **Hybrid:** some data public, some private.

**Consensus**
- **Proof of Work (PoW):** miners solve a hard hash puzzle; the first one adds the block. Very secure, but uses a lot of electricity.
- **Proof of Stake (PoS):** validators lock up ("stake") coins and are chosen in proportion to their stake; cheating loses the stake. Much less energy.

**Trade finance among banks:** a **consortium** blockchain. Each bank runs a node, only member banks join (so the data stays private), and no single bank controls the ledger. A letter of credit and its documents can be shared and checked by all, which reduces fraud such as the same document being used twice.

**Marking points**
- Definition and the hash chain diagram: 2
- Transaction steps: 2
- A comparison table with at least five points: 3
- Types and PoW/PoS: 2
- The consortium choice with a reason: 1

See [02-open-banking-ai-blockchain-cbdc](../notes/02-open-banking-ai-blockchain-cbdc.md) §4–8.

</details>

---

## Q9. What is a Central Bank Digital Currency (CBDC)? How is it different from cryptocurrency and from money in a bank account? Explain retail vs wholesale CBDC, token-based vs account-based CBDC, and the architecture models, with a diagram of the two-tier model.

<details><summary>Answer</summary>

A **CBDC** is a digital form of the national currency, issued by the **central bank as its own liability**. It is as safe as a banknote, but digital.

**Comparison**

| Point | CBDC | Cryptocurrency (e.g. Bitcoin) | Bank deposit |
|---|---|---|---|
| Issuer | Central bank | No issuer; the network | Commercial bank |
| Legal tender | Yes (if the law says so) | No | No, but a claim on a bank |
| Value | Stable, equal to cash | Very volatile | Stable |
| Credit risk | None | Market risk | Small (bank failure) |
| Control | Central | Decentralised | Bank |

**Retail vs wholesale**

| Point | Retail CBDC | Wholesale CBDC |
|---|---|---|
| Users | The public and shops | Banks and financial institutions |
| Use | Everyday payments | Interbank and securities settlement, cross-border |
| Similar to | Banknotes | Reserves at the central bank |

**Token-based vs account-based**
- **Token-based:** like a banknote. The system checks **whether the token is genuine**; whoever holds the key can spend it. Better privacy and offline use, but harder AML control, and money may be lost with the key.
- **Account-based:** like a bank account. The system checks **whether you are the owner**. Easier AML control and recovery, but less privacy.

**Architecture models**
- **Direct:** the central bank issues the CBDC and serves every customer itself. This is a heavy load for the central bank.
- **Two-tier (intermediated):** the central bank issues the CBDC; banks and PSPs provide the wallets and customer service. This is the most practical model (China's e-CNY uses it).
- **Hybrid:** intermediaries serve customers, but the central bank also keeps a record of retail holdings.
- **Synthetic:** private firms issue money backed by central-bank reserves.

**Two-tier model**
```
           Central bank (issues CBDC, keeps the core ledger, sets rules)
              │ issue / redeem
     ┌────────┼─────────┐
   Bank A   Bank B    MFS/PSP      ← KYC, wallets, customer service
     │        │          │
  Customers' wallets (phone app, card) ── pay ──► merchants
```

**Marking points**
- Definition and "central bank liability": 2
- Comparison with crypto and deposits: 2
- Retail vs wholesale: 2
- Token vs account: 2
- Architecture models with the diagram: 2

See [02-open-banking-ai-blockchain-cbdc](../notes/02-open-banking-ai-blockchain-cbdc.md) §9–11.

</details>

---

## Q10. Scenario: The government asks Bangladesh Bank to launch a retail digital taka next year. As an ICT officer, prepare a note on (a) the benefits, (b) the economic and cyber-security risks, with a control for each, and (c) your recommendation for Bangladesh.

<details><summary>Answer</summary>

**(a) Benefits**
1. Safe money with no credit risk.
2. Inclusion: people without a bank account can hold it.
3. Lower cost of printing and handling cash.
4. Fast payments, and possibly cheaper cross-border payments.
5. Traceability against money laundering and tax evasion.
6. **Programmable** payments, such as an allowance that can only be spent on seed and fertiliser.

**(b) Risks and controls**

| Risk | What can happen | Control |
|---|---|---|
| Bank disintermediation | Deposits move from banks to the CBDC; banks lend less | **Holding limits**, no interest, two-tier model |
| Fast bank run | In a crisis, people move money with one tap | Holding and transfer limits |
| DDoS or cyber attack | National payments stop | Redundant data centres, DDoS protection, 24/7 SOC, tested DR plan |
| Double spending / counterfeit | Fake or reused tokens | Ledger validation, digital signatures, keys in an **HSM** |
| Wallet or key theft | Users lose money | MFA, device binding, wallet recovery, awareness |
| Insider misuse | Unauthorised issue of money | Maker-checker, separation of duties, audit logs |
| Privacy breach | Spending habits exposed | Tiered privacy, encryption, data protection law |
| Money laundering | Illegal transfers | e-KYC, transaction limits, AI monitoring |
| Low adoption | People keep using MFS and cash (Nigeria's eNaira lesson) | Clear added value, work with MFS and banks |

**(c) Recommendation**

Bangladesh already has strong digital payment systems (MFS, NPSB, RTGS, Bangla QR), so a rushed launch adds cost and risk for little gain. Bangladesh Bank's own research on CBDC suggests preparing carefully rather than rushing *(check the latest)*. Recommended steps:
1. A clear vision and a study of the need.
2. Review the law: legal tender status, AML/CFT, data protection.
3. Build a prototype in a technical team: cyber security, interoperability, digital ID.
4. Run a **small, two-tier pilot** with holding limits.
5. Expand slowly, and take part in **wholesale** cross-border trials.

Closing line: "Bangladesh should move step by step, so that innovation does not weaken bank deposits or financial stability."

**Marking points**
- At least four benefits: 2
- At least five risks, each with a matching control: 5
- A balanced recommendation with steps: 3

See [02-open-banking-ai-blockchain-cbdc](../notes/02-open-banking-ai-blockchain-cbdc.md) §10, §13–14.

</details>

---

## Q11. What is big data? Explain the 5 Vs using a bank's data as the example. Explain the four types of analytics. What is Hadoop? Explain HDFS and show how MapReduce counts the words in: `loan card loan atm card loan`.

<details><summary>Answer</summary>

**Big data** is data so large, fast or varied that a normal database on one server cannot store or process it in time.

**5 Vs (bank example)**

| V | Meaning | Bank example |
|---|---|---|
| Volume | Very large size | Years of transactions of millions of customers |
| Velocity | Arrives fast | Card, NPSB and MFS transactions every second |
| Variety | Many forms | Tables, JSON API logs, cheque images, call recordings |
| Veracity | Trustworthiness | Duplicate or wrong customer records |
| Value | Useful result | Fraud detection, credit scoring, cross-selling |

**Four types of analytics**
- **Descriptive:** what happened? *(Monthly ATM withdrawals by branch.)*
- **Diagnostic:** why did it happen? *(Why did withdrawals fall? A network outage.)*
- **Predictive:** what will happen? *(Which customers may default on a loan.)*
- **Prescriptive:** what should we do? *(How much cash to load in each ATM before Eid.)*

**Hadoop** is an open-source framework that stores and processes big data on a **cluster of cheap computers**.
- **HDFS:** splits files into **blocks** (default 128 MB) and keeps **3 copies** of each on different DataNodes. The **NameNode** keeps the metadata (which block is where). If one node fails, the data is still safe.
- **MapReduce:** the processing model.
- **YARN:** manages the cluster's resources.

**MapReduce word count**
```
Input:   loan card loan atm card loan

Map     → (loan,1) (card,1) (loan,1) (atm,1) (card,1) (loan,1)
Shuffle → loan:[1,1,1]   card:[1,1]   atm:[1]
Reduce  → (loan,3) (card,2) (atm,1)
```
Map runs in parallel on each block; Reduce adds up the values for each key.

**Marking points**
- A definition and the 5 Vs with bank examples: 3
- The four analytics types with examples: 2
- Hadoop and HDFS (blocks, replication, NameNode): 2
- A correct MapReduce trace: 3

See [03-big-data-data-security](../notes/03-big-data-data-security.md) §1–5.

</details>

---

## Q12. Differentiate a data warehouse, a data lake and a data lakehouse. What are ETL and ELT? Explain batch and stream processing. For each of these bank tasks, say which processing fits: (a) blocking a suspicious card payment, (b) the monthly regulatory report, (c) a live dashboard of ATM cash levels.

<details><summary>Answer</summary>

**Storage**

| Point | Data warehouse | Data lake | Lakehouse |
|---|---|---|---|
| Data | Structured, cleaned | Any type, raw | Any type, with warehouse-style tables on top |
| Schema | On write (defined before loading) | On read (defined when used) | Both |
| Users | Managers, BI reports | Data scientists, ML | Both |
| Cost | Higher | Low-cost storage | Low storage cost with good query speed |
| Risk | Less flexible | Can become a "data swamp" | Newer; needs good governance |

**ETL vs ELT**
- **ETL (Extract, Transform, Load):** clean and transform the data first, then load it into the warehouse. Suits structured reporting.
- **ELT (Extract, Load, Transform):** load raw data into the lake first, and transform it later inside the platform when needed. Suits big data and cloud.

**Batch vs stream**

| Point | Batch | Stream |
|---|---|---|
| When | Collect data, process later in bulk | Process each event as it arrives |
| Delay | Minutes to hours | Milliseconds to seconds |
| Example tools | Hadoop MapReduce, Spark batch | Kafka, Spark Streaming, Flink |
| Bank example | End-of-day interest posting | Card fraud check |

**Tasks**
- (a) Blocking a suspicious card payment: **stream**. It must be decided before the payment completes.
- (b) Monthly regulatory report: **batch**, from the warehouse.
- (c) Live ATM cash dashboard: **stream** (near real time).

**Marking points**
- A warehouse/lake/lakehouse table: 3
- ETL vs ELT: 2
- A batch vs stream table: 3
- Three correct choices: 2

See [03-big-data-data-security](../notes/03-big-data-data-security.md) §6–8.

</details>

---

## Q13. Explain data at rest, in transit and in use, with a control for each. Differentiate masking, tokenization and encryption. A bank takes a full backup on Friday night and a backup every night after that. Its database fails on Tuesday at 3 pm. Which backups are needed to restore if the nightly backups are (a) incremental or (b) differential? What is the RPO here, and what is RTO?

<details><summary>Answer</summary>

**States of data**

| State | Meaning | Control |
|---|---|---|
| At rest | Stored on disk, in a database or on backup tape | Disk or database encryption (AES), access control |
| In transit | Moving over a network | TLS, VPN, SFTP |
| In use | Loaded in memory and being processed | Access control, least privilege, screen masking, secure enclaves |

**Masking, tokenization and encryption**

| Point | Masking | Tokenization | Encryption |
|---|---|---|---|
| What | Hides part of the value | Replaces the value with a random token; the real value is kept in a secure vault | Scrambles the value with a key |
| Reversible? | No (for display) | Only through the vault | Yes, with the key |
| Example | Card shown as `**** **** **** 4821` | A wallet stores a token instead of the card number | A customer database encrypted with AES |
| Use | Screens, test data | Payments (PCI DSS scope reduction) | Storage and transfer |

**Backup restore** (full on Friday; nightly backups on Saturday, Sunday and Monday nights; failure on Tuesday at 3 pm)
- **(a) Incremental:** each backup holds the changes since the **last backup of any kind**. Restore the **Friday full + Saturday + Sunday + Monday** incrementals, in order: 4 sets. Fast to take, slow to restore.
- **(b) Differential:** each backup holds all changes since the **last full** backup. Restore the **Friday full + Monday differential** only: 2 sets. Slower to take, faster to restore.

**RPO and RTO**
- **RPO (Recovery Point Objective):** the maximum data loss allowed, measured in time. Here the last backup was Monday night, so the work from Tuesday morning to 3 pm (**about 15 hours**) is lost unless the transaction logs are saved. A bank fixes this with log shipping or replication for a near-zero RPO.
- **RTO (Recovery Time Objective):** the maximum time allowed to bring the service back after the failure.

**Marking points**
- The three states, each with a control: 3
- A masking/tokenization/encryption table: 3
- Correct backup sets for (a) and (b): 2
- RPO/RTO definitions and the data loss here: 2

See [03-big-data-data-security](../notes/03-big-data-data-security.md) §9–12.

</details>

---

## Q14. What is SWIFT? Describe how the 2016 Bangladesh Bank cyber heist happened. Using the incident response life cycle, explain what the bank should do if a similar fake payment message is detected today, and list the controls that prevent it.

<details><summary>Answer</summary>

**SWIFT** (Society for Worldwide Interbank Financial Telecommunication) is a secure **messaging network** that banks use to send payment instructions across borders. SWIFT does not hold or move money itself; settlement happens through accounts between banks (nostro and vostro accounts). Messages are moving to the **ISO 20022** standard.

**The 2016 heist, briefly**
1. The attackers got in, likely through **phishing**, and stayed hidden for months.
2. They installed **malware** on the computers running the SWIFT software.
3. On the night of **4 to 5 February 2016**, they sent **35 fake messages** to the Federal Reserve Bank of New York asking for about **US$951 million**.
4. The malware hid the confirmations and stopped the printer, so staff did not notice.
5. The timing used weekends and holidays in Bangladesh, the US and the Philippines.
6. **Five** payments (about **US$101 million**) went through. US$20 million to Sri Lanka was stopped. **US$81 million** went to the Philippines and was laundered through casinos.

**Incident response (if a fake message is detected today)**

| Phase | Action |
|---|---|
| 1. Preparation | An IR plan, contact lists (SWIFT, correspondent banks, BGD e-GOV CIRT), tested drills, log monitoring |
| 2. Detection and analysis | Reconciliation shows a message not in the bank's records; SIEM alert; confirm it is fake |
| 3. Containment | Immediately ask the correspondent bank to **stop or recall** the payment; disconnect the affected SWIFT terminal; disable the stolen credentials |
| 4. Eradication | Find and remove the malware; patch; reset all keys and passwords |
| 5. Recovery | Restore from a clean build; bring SWIFT back under close monitoring; trace and recover funds with the receiving banks and law enforcement |
| 6. Lessons learned | Root-cause report, fix gaps, update the plan and training |

**Preventive controls**
- **Isolate** the SWIFT environment: a separate network segment, no Internet or email.
- **MFA** and least privilege for operators.
- **Maker-checker** for every payment message.
- **Real-time reconciliation** of sent messages against the bank's records, and 24/7 monitoring, including on holidays.
- Patching, EDR/antivirus, application allowlisting, and phishing awareness training.
- Follow the **SWIFT Customer Security Programme (CSP)** mandatory controls.

**Marking points**
- SWIFT definition (messaging, not settlement): 1
- The heist steps with the key numbers: 3
- Incident response phases applied to the case: 4
- At least four preventive controls: 2

See [01-payment-systems](../notes/01-payment-systems.md) §9.4–9.5 and [03-big-data-data-security](../notes/03-big-data-data-security.md) §13.

</details>

---

## Q15. Focus writing (about 250–300 words, 15 minutes). Write on **one** of these:
**(a) Cashless Bangladesh: prospects and challenges**
**(b) Artificial intelligence in banking: opportunity or risk?**

<details><summary>Answer</summary>

**Structure to use for any fintech focus topic**
1. **Introduction (2–3 sentences):** a specific then-and-now picture → a one-line definition → your main idea.
2. **Current scenario (3–4 sentences):** system names with years. These are safe facts; avoid exact statistics you are not sure of.
3. **Benefits or impact (4 points)**, with linking words: First, Second, Moreover, Perhaps the most important...
4. **Challenges (3 points).**
5. **Way forward (3 points)**, matching the challenges one to one.
6. **Conclusion (2 sentences):** restate the idea and look forward.

**Model answer for (a): Cashless Bangladesh: prospects and challenges**

A few years ago, a vegetable seller in Karwan Bazar handled only cash; today, many such sellers display a single QR code and receive payments within seconds. A cashless economy is one where most payments are made through digital channels instead of notes and coins. Bangladesh has built strong foundations for this shift, although important gaps remain.

Bangladesh Bank has introduced BEFTN, the National Payment Switch and RTGS over the last decade. Mobile financial services now reach millions of people, while Binimoy and the Bangla QR standard allow banks, wallets and merchants to pay one another.

The prospects are significant. First, digital payments reduce the cost and risk of carrying cash. Second, salaries, remittances and social allowances reach people directly, with fewer leakages. Moreover, every digital transaction is traceable, which helps to control corruption and tax evasion. Perhaps the most important benefit is the digital record it creates, which helps small traders obtain credit.

However, challenges remain. Fraud calls and PIN theft reduce public trust. Many users have low digital literacy, and rural areas still have weak internet coverage. Small merchants also worry about transaction fees.

To overcome these barriers, providers should strengthen real-time fraud monitoring and run regular awareness campaigns. Digital literacy should be taught through schools and community programmes. Finally, low-cost QR payments for small merchants and wider network coverage can make digital payment the easier choice.

A cashless Bangladesh is no longer a distant dream but a realistic goal. With trust, literacy and infrastructure in place, the country can move steadily towards an inclusive digital economy.

*(About 260 words.)*

**Outline for (b): AI in banking: opportunity or risk?**
- **Intro:** a loan that took two weeks is now decided in minutes by a model → a definition of AI → the main idea: it is a big opportunity **if** it is governed well.
- **Opportunities:** fraud detection in real time; credit scoring with alternative data for the unbanked; 24/7 chatbots; AML monitoring; better cash planning for ATMs.
- **Risks:** bias and unfair refusals; "black box" decisions that cannot be explained; privacy and data leaks; deepfakes in e-KYC; staff job changes.
- **Way forward:** explainable models and human review of key decisions; data protection law; regular testing for bias; staff reskilling; guidelines from Bangladesh Bank.
- **Conclusion:** "AI is neither a threat nor a cure by itself; its value depends on how responsibly banks use it."

**Marking points (focus writing)**
- Structure: intro, body, challenges, way forward, conclusion: 3
- Relevant, correct content with Bangladesh examples: 3
- Language: clear sentences, linking words, few errors: 3
- Length and a strong conclusion: 1

See [fintech-learning](../../../writing-practice/fintech-learning.md) for another full model piece.

</details>
