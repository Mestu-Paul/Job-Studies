# Fintech and Payment Systems (Bangladesh focus)

This note covers fintech basics and the payment systems that banks in Bangladesh use every day: cheque clearing, BEFTN, NPSB, RTGS, Binimoy, Bangla QR, MFS, cards and SWIFT. Bank IT written exams ask these as "explain" or "compare" questions, often set in a bank scenario ("a customer wants to send Tk 50 lakh today; which system?").

Read sections 1 to 9 to understand. Section 10 holds the exam answer templates. Open banking, AI, blockchain and CBDC are in [note 02](02-open-banking-ai-blockchain-cbdc.md); big data and data security are in [note 03](03-big-data-data-security.md).

> Figures such as limits, session times and launch dates come from public sources and can change. Lines marked **(check latest)** are worth a quick look at the Bangladesh Bank website before the exam.

---

## 1. What fintech is

### What happens

**Fintech** (financial technology) means using software, the Internet, mobile phones and data to deliver financial services. A traditional bank needs a branch, paper forms, a teller and office hours. A fintech service does the same job from a phone app at any hour.

Examples you already know:
- sending money with bKash or Nagad (mobile financial services);
- paying a shop by scanning a QR code;
- opening an account with e-KYC, using an NID photo and a selfie instead of paper forms;
- an online shop taking card payments through a payment gateway;
- an app that decides a small loan in minutes using your transaction history (digital lending, AI credit scoring).

Fintech is done by two kinds of players:
- **banks themselves**, through internet banking, apps and digital banks;
- **non-bank companies**: MFS providers, payment service providers (PSPs) and gateways. They work under Bangladesh Bank licences.

### Traditional banking, digital banking and fintech

| Point | Traditional banking | Digital banking | Fintech |
|---|---|---|---|
| Who provides it | A bank | A bank | A bank or a non-bank tech company |
| Channel | Branch, paper, teller | Internet banking, app, ATM, cards | App, API, QR, wallet |
| Hours | Office hours | 24/7 for most services | 24/7 |
| Cost per transaction | High (staff, building) | Lower | Lowest |
| Main aim | Deposits and loans | The same services, delivered digitally | New products and new ways to reach customers |

### Key points

- Fintech = technology + financial services. It covers payments, lending, insurance (InsurTech), investment (WealthTech) and regulation (RegTech).
- **Benefits:** speed, low cost, 24/7 access, **financial inclusion** (reaching people with no bank account), less cash handling, and data for better decisions.
- **Risks:** cyber attack and fraud, data privacy, digital illiteracy, system outages, and money laundering through fast transfers.
- In Bangladesh the regulator is **Bangladesh Bank**, through its Payment Systems Department. Non-bank payment companies need a **PSP** (payment service provider) or **PSO** (payment system operator) licence.

---

## 2. Payment, clearing and settlement

### What happens

When you pay someone in another bank, three steps happen. Many students mix them up, and examiners know it.

1. **Payment (initiation):** the payer gives the order. Examples: you write a cheque, press "send" in an app, or tap a card.
2. **Clearing:** the banks exchange the payment details and check them. Is the account valid? Is the signature or PIN right? Is there enough balance? They work out **who owes whom how much**. No money has moved yet.
3. **Settlement:** the money actually moves between the banks. In Bangladesh, every bank keeps a **current account at Bangladesh Bank**. Settlement means debiting the payer bank's account there and crediting the payee bank's account. After settlement the payment is **final**.

Example: you give your friend a cheque from Bank A, and they deposit it at Bank B.
- Payment: you sign and hand over the cheque.
- Clearing: Bank B sends the cheque image to the clearing house. Bank A checks it and accepts it.
- Settlement: Bangladesh Bank debits Bank A's account and credits Bank B's account. Bank B then credits your friend.

### Key points

- **Payment** = the instruction. **Clearing** = exchanging, checking and calculating. **Settlement** = the actual transfer of funds, which makes the payment final.
- Clearing can happen without settlement (a rejected cheque is cleared but never settled).
- **Settlement finality:** once settled, the payment cannot be reversed by the system. This matters most for high-value payments.

---

## 3. Gross settlement and net settlement

### What happens

Suppose during one day:
- Bank A must pay Bank B Tk 100 crore across many customer payments;
- Bank B must pay Bank A Tk 70 crore.

There are two ways to settle.

- **Gross settlement:** every payment is settled **one by one, in full**. Bank A sends 100 crore worth of payments and Bank B sends 70 crore worth, each moving at the moment it is made. If it happens immediately, it is **real-time gross settlement (RTGS)**.
- **Net settlement:** the system waits, adds up everything, and settles only the **difference** at fixed times. Here Bank A pays Bank B only **Tk 30 crore** at the end of the session. Since settlement is delayed until the session ends, it is called **deferred net settlement (DNS)**.

| Point | Gross (RTGS) | Net (DNS) |
|---|---|---|
| When money moves | Immediately, each payment alone | At the end of a session or cycle |
| Liquidity a bank needs | High: it needs the full amount now | Low: it needs only the net difference |
| Risk | Low: each payment is final at once | Higher: if one bank fails before settlement, others are affected (**settlement risk**, **systemic risk**) |
| Best for | Large, urgent payments | Many small, routine payments |
| Bangladesh examples | RTGS | BACPS, BEFTN, NPSB |

### Key points

- Gross = one by one, in full. Net = offset and pay the difference.
- Net saves liquidity but carries settlement risk until the session ends.
- RTGS is the only gross, real-time system in the Bangladesh list. The others settle on a net basis.

---

## 4. BACH: cheque clearing (BACPS) and electronic transfer (BEFTN)

**BACH** (Bangladesh Automated Clearing House) is run by Bangladesh Bank. It has two parts: **BACPS** for cheques and **BEFTN** for electronic transfers.

### 4.1 BACPS: Bangladesh Automated Cheque Processing System (2010)

#### What happens

Before BACPS, bank staff physically carried paper cheques to a clearing house and swapped them, which took days. BACPS uses **cheque truncation**: the paper cheque stops at the bank where it was deposited. That bank scans it and sends the **image plus the MICR data** to the clearing house. MICR is the magnetic-ink line at the bottom of the cheque, holding the cheque number, bank and branch codes, and account number. The paying bank checks the image and the signature on screen, and then accepts or returns the cheque.

#### Key points

- Launched in **October 2010**.
- **Image-based** clearing with MICR data. Cheque truncation means the paper does not travel.
- Separate sessions for **high-value** cheques (Tk 5 lakh and above) and **regular-value** cheques. **(check latest** for session times.)
- Settlement is **deferred net**, in the banks' accounts at Bangladesh Bank.
- Needs standard MICR cheques. Non-MICR cheques are not processed.

### 4.2 BEFTN: Bangladesh Electronic Funds Transfer Network (2011)

#### What happens

BEFTN moves money electronically from an account in one bank to an account in another. There is no cheque. Payments are collected into **batches** and processed in sessions several times a day, so the money arrives in **hours, not instantly**.

It handles two kinds of transfer:
- **Credit transfer**, where the payer pushes money. Examples: an employer paying salaries to staff in 20 banks; the government paying pensions; companies paying dividends and refunds.
- **Debit transfer**, where the payee pulls money with prior permission. Examples: a utility company collecting monthly bills; insurance premiums; loan instalments.

#### Key points

- Launched in **February 2011**.
- **Batch** processing, **deferred net** settlement. Not real time.
- Best for **bulk and recurring** payments such as salary, pension, dividend, remittance distribution and bill collection.
- Supports both **credit** and **debit** transfers.
- Cheaper than RTGS, with no minimum amount.

---

## 5. NPSB: National Payment Switch Bangladesh (2012)

### What happens

Imagine you hold a card from Bank A and use the ATM of Bank B. Bank B's ATM must ask Bank A, "Is this card valid, and is there money?" Without a central switch, every bank would need a separate link to every other bank. With 60 banks, that is about 1,770 links.

**NPSB** is a central **switch**: every bank connects once, to NPSB, and NPSB routes each request to the right bank in seconds. It started with **ATM** transactions, then added **POS** (card machines at shops), **internet banking fund transfer** between banks, and links with other channels.

For the customer, an NPSB transfer feels **real time**: money reaches the other bank's account in seconds. Between the banks, the totals are settled later on a **net** basis at Bangladesh Bank.

### Key points

- Launched in **December 2012**.
- An **interbank switch** for ATM, POS and online (internet or app) fund transfers.
- **Real time for the customer**, with deferred net settlement between banks.
- Per-transaction and daily limits apply. **(check latest)**
- Benefits: any card works at any bank's ATM, fewer bilateral links, lower cost and higher card use.

---

## 6. RTGS: Real-Time Gross Settlement (2015)

### What happens

Some payments are large and urgent. A company buying land, a bank lending to another bank overnight, a big import payment. These cannot wait for a batch, and the receiver wants certainty that the money is final.

In **RTGS**, each payment is settled **individually (gross)** and **immediately (real time)** in the banks' accounts at Bangladesh Bank. When the payee bank receives it, the money is **final and irrevocable**: settled in central-bank money and cannot be pulled back.

Because each payment needs the full amount at once, a bank short of balance can get temporary **intraday liquidity** from Bangladesh Bank. Otherwise its payments wait in a **queue** until funds arrive.

### Key points

- Launched on **29 October 2015**.
- **Minimum Tk 1 lakh** for BDT transfers; no minimum for government payments. **(check latest)**
- Also settles some **foreign currencies** (such as USD) for local transfers.
- Real time, gross, final and irrevocable. Lowest settlement risk.
- Used for **high-value and urgent** payments: interbank lending, securities settlement, large corporate payments, government payments.
- Works only within the business hours Bangladesh Bank sets. It is **not 24/7**. **(check latest)**

---

## 7. Binimoy and Bangla QR

### 7.1 Binimoy: Interoperable Digital Transaction Platform (2022)

#### What happens

Bank apps, MFS wallets and PSPs were separate islands. Sending money from a bKash wallet to a Nagad wallet, or from a wallet to some bank accounts, was hard or impossible. **Binimoy** (also called **IDTP**) is a common platform that connects banks, MFS and PSPs, so a user on one service can pay a user on another. It was built by the ICT Division with Bangladesh Bank and launched in **November 2022**.

#### Key points

- Goal: **interoperability**, meaning any account or wallet can pay any other.
- Connects **banks, MFS providers and PSPs**.
- Supports a cashless economy and financial inclusion.
- **Next step:** Bangladesh Bank plans an **Inclusive Instant Payment System (IIPS)** to join banks, MFS and other institutions on one real-time platform. It is based on the open-source Mojaloop software, with a target of **July 2027**. **(check latest)**

### 7.2 Bangla QR

#### What happens

Earlier, a shop needed a separate QR sticker for every provider: one for bKash, one for a bank app, one for a card network. **Bangla QR** is a **single national QR standard**. One sticker at the counter, and the customer can scan and pay with any bank, MFS or PSP app that supports it.

The shopkeeper's QR holds the merchant's ID and account details. The customer's app reads it, asks for the amount and the PIN, and sends the payment. The merchant gets a notification in seconds.

#### Key points

- Bangladesh Bank announced the standard in **2019**, piloted it with merchants in **January 2023** (Motijheel), and made a single Bangla QR **mandatory at merchant points from July 2026**. **(check latest)**
- **Interoperable:** one QR works for every provider.
- Benefits for small shops: no expensive POS machine, no cash handling, a digital sales record that later helps them get loans.
- The **merchant discount rate** (fee) is paid by the merchant, not the customer. **(check latest** for the rate.)

---

## 8. MFS and agent banking

### 8.1 Mobile Financial Services

#### What happens

**MFS** lets a person with only a basic mobile phone hold money and transfer it. Examples are bKash, Nagad and Rocket.

1. **Account:** you open a wallet with your NID and mobile number (e-KYC).
2. **Cash-in:** you give cash to an **agent**, a local shop, and the agent sends **e-money** to your wallet.
3. **Use:** you send money (P2P), pay merchants, pay bills, buy airtime, receive salary or government allowances, or receive foreign remittance.
4. **Cash-out:** an agent gives you cash and takes e-money from your wallet, for a fee.

Behind every taka of e-money, real money is kept in a **trust and settlement account at a bank**. So MFS money is backed one to one.

Bangladesh follows a **bank-led model**: an MFS must be a bank or a bank's subsidiary, licensed by Bangladesh Bank. Nagad is the exception, operating under the Bangladesh Post Office. **(check latest)**

#### Key points

- MFS = mobile wallet + agent network.
- Services: cash-in, cash-out, P2P, merchant payment, bill pay, salary and allowance disbursement, inward remittance.
- E-money is backed by the trust account at a bank.
- Main value: **financial inclusion** of the unbanked, especially rural people and garment workers.
- Risks: fraud calls and PIN sharing (social engineering), agent fraud, money laundering, and illegal hundi through MFS.

### 8.2 Agent banking

- A **bank** appoints a local shop or entrepreneur as its **agent**. The agent can open bank accounts, take deposits, give withdrawals, receive remittances and pay bills, all on behalf of the bank.
- Difference from MFS: agent banking gives a **full bank account**, while MFS gives a **mobile wallet** with limits.
- Aim: bank services in villages without opening costly branches.

---

## 9. Cards, payment gateways, NFC and SWIFT

### 9.1 Card payment flow and security terms

#### What happens

When you pay at a shop's POS machine with a card:
1. The POS reads the card and sends the request to the **acquirer**, the shop's bank.
2. The acquirer sends it through the **card network** (Visa, Mastercard, or NPSB for local cards) to the **issuer**, your bank.
3. The issuer checks the PIN, balance and fraud rules, then approves or declines in seconds.
4. The money is settled between the banks later.

#### Key points

- **Issuer** = the cardholder's bank. **Acquirer** = the merchant's bank.
- **EMV chip:** a chip card creates a one-time code for each transaction, so copying the magnetic stripe (**skimming**) is far less useful to a fraudster.
- **Tokenization:** the real card number is replaced by a **token**, a substitute number. A stolen token is useless elsewhere. Used in mobile wallets and saved cards online.
- **ISO 8583:** the message standard for card transactions between POS, ATM, switch and banks.
- **PCI DSS:** the security standard every organisation that stores or processes card data must follow.

### 9.2 Payment gateway

- A **payment gateway** connects an online shop's website to banks, card networks and MFS. The customer is redirected to the gateway's secure page, enters card or wallet details, and the gateway sends the request on.
- The shop never sees the full card number. This reduces its risk and its PCI DSS work.
- Security: HTTPS (TLS), **3-D Secure** (OTP from the issuing bank), tokenization and fraud scoring.
- An example in Bangladesh is SSLCommerz.

### 9.3 NFC (contactless payment)

- **NFC** (Near Field Communication) is a short-range radio link of a few centimetres (about 4 cm) at 13.56 MHz.
- A contactless card or a phone wallet is **tapped** on the POS terminal instead of inserted.
- Very short range makes eavesdropping hard. Small payments may skip the PIN, larger ones need it.

### 9.4 SWIFT and ISO 20022

#### What happens

**SWIFT** (Society for Worldwide Interbank Financial Telecommunication), based in Belgium, is a **secure messaging network** between more than 11,000 banks worldwide. SWIFT **does not hold or move money**. It carries the **payment instructions**. The money actually moves through accounts that banks keep with each other (**correspondent / nostro accounts**).

Every bank has a **BIC** (SWIFT code), 8 or 11 characters, for example `BBHOBDDH` for Bangladesh Bank.

Common old-style messages: **MT103** (a customer's cross-border payment) and **MT202** (a bank-to-bank transfer). The world is moving to **ISO 20022** ("MX" messages), which carry richer, structured data: full names, addresses and purpose codes. That helps anti-money-laundering checks and automation.

#### Key points

- SWIFT = messaging, not settlement.
- BIC identifies the bank. Nostro = our account in a foreign bank.
- ISO 20022 replaces MT messages with richer XML-based data.

### 9.5 The 2016 Bangladesh Bank heist (security case study)

#### What happens

- Attackers got into Bangladesh Bank's network months earlier, likely through phishing emails, and installed **malware** on the computers that ran its SWIFT software.
- On the night of **4 to 5 February 2016**, they sent **35 fake SWIFT messages** to the Federal Reserve Bank of New York, where Bangladesh Bank keeps reserves. The messages asked for about **US$951 million**.
- The malware also hid the confirmation messages and stopped the printer that printed them, so staff did not notice.
- The timing was chosen carefully. It fell on the Bangladesh weekend, then the US weekend, then the Lunar New Year holiday in the Philippines, so no one could stop it in time.
- **Five** payments went through, about **US$101 million**:
  - **US$20 million** to Sri Lanka was stopped, partly because of a spelling mistake ("fandation" instead of "foundation") that made a bank suspicious;
  - **US$81 million** went to accounts at a bank in the Philippines and was laundered through casinos. Only a small part was recovered.
- The US government later blamed a North Korea-linked hacking group (Lazarus).

#### Key points: lessons

- **Isolate** critical payment systems: a separate network segment, no Internet or email on SWIFT terminals.
- **Multi-factor authentication** and least privilege for payment operators.
- **Maker-checker** (dual control) for payment messages.
- **Monitoring**: SIEM, log review, and reconciliation of sent messages against the bank's records, in real time.
- Patch systems; use up-to-date antivirus and endpoint detection; train staff against phishing.
- After this attack, SWIFT launched its **Customer Security Programme (CSP)**, with mandatory controls for every member bank.

---

## 10. Exam answer templates

### 10.1 "Compare RTGS and BEFTN" (10 marks)

Write a one-line definition of each, then a table, then one line on when to use which.

| Point | RTGS | BEFTN |
|---|---|---|
| Full name | Real-Time Gross Settlement | Bangladesh Electronic Funds Transfer Network |
| Started | 2015 | 2011 |
| Settlement | Gross, one payment at a time | Deferred net, in batches |
| Speed | Real time (seconds) | Hours, in sessions |
| Amount | High value, minimum Tk 1 lakh | Any amount, mostly small and bulk |
| Finality | Immediate, irrevocable | After the session settles |
| Transfer types | Credit only | Credit and debit |
| Typical use | Interbank lending, large corporate payments | Salary, pension, dividend, bill collection |
| Settlement risk | Very low | Higher until settlement |
| Cost | Higher | Lower |

Closing line: "So a company paying a Tk 2 crore land price today should use RTGS, while the same company paying monthly salaries to 5,000 staff in many banks should use BEFTN."

### 10.2 Scenario: "Which system should be used?"

| Situation | System | Why |
|---|---|---|
| Tk 50 lakh to another bank, must arrive now | RTGS | High value, urgent, final |
| Salaries to 3,000 staff in 25 banks | BEFTN | Bulk credit, cheap |
| Monthly electricity bill auto-collected | BEFTN debit | Pull payment with permission |
| Tk 20,000 to a friend's other-bank account at 10 pm | NPSB (internet banking transfer) | Real time for the customer, small value |
| Card used at another bank's ATM | NPSB | Interbank switch |
| A cheque deposited from another bank | BACPS | Cheque clearing |
| Tea stall payment by phone | Bangla QR | Single interoperable QR |
| bKash wallet to a bank account in another network | Binimoy | Interoperability |
| Import payment to a supplier in China | SWIFT message, settled through a nostro account | Cross-border |

### 10.3 "Payment, clearing and settlement"

Define each in one line, give the cheque example from section 2, and end with: "Clearing decides who owes whom; settlement actually moves the money and makes it final."

---

## Revision sheet

- Fintech = technology for finance. Benefits: speed, low cost, inclusion. Risks: cyber fraud, privacy, outages.
- Payment = the instruction. Clearing = exchange, check and calculate. Settlement = the money moves; the payment is final.
- Gross = one by one, in full. Net = pay only the difference at fixed times.
- BACH = BACPS (cheques, 2010, image + MICR, truncation) + BEFTN (electronic batch, 2011, credit and debit).
- NPSB (2012) = the interbank switch for ATM, POS and online transfer. Real time for the customer, net settlement.
- RTGS (2015) = real-time, gross, final. Minimum Tk 1 lakh. High value and urgent.
- Binimoy (2022) = links banks, MFS and PSPs. Bangla QR = one QR for every app; mandatory at merchants from July 2026.
- MFS = wallet + agents. E-money is backed by a bank trust account. Bank-led model.
- Agent banking = a full bank account through a local agent.
- Cards: issuer, acquirer, EMV chip, tokenization, ISO 8583, PCI DSS.
- Payment gateway: connects online shops to banks; uses TLS and 3-D Secure.
- NFC: about 4 cm, 13.56 MHz, tap to pay.
- SWIFT = messages only; BIC; MT103 → ISO 20022.
- 2016 heist: malware + fake SWIFT messages; about US$81m lost through the Philippines. Lessons: isolation, MFA, maker-checker, monitoring.

## Self-check

1. A cheque bounces because of insufficient funds. Did clearing happen? Did settlement happen?
2. Bank A owes Bank B Tk 40 crore, and Bank B owes Bank A Tk 55 crore. Under net settlement, who pays whom and how much?
3. Why does RTGS need more liquidity than BEFTN?
4. An NPSB transfer reaches your friend in seconds. Why is it still not called real-time gross settlement?
5. Name one credit transfer and one debit transfer done through BEFTN.
6. Why does SWIFT alone not move money?
7. Give two technical controls that could have stopped the 2016 heist.
8. How does tokenization protect a card stored in a mobile wallet?

## Related

- [Secure network with a DMZ](../../10-Cyber-Security/notes/01-secure-network-dmz.md): the design that keeps payment servers away from the Internet.
- [Focus-writing kit](../../22-English/focus-writing-kit.md), section 4.1: cashless Bangladesh essay points.
- [Written plan](../../../Study-Plan/06-BB-Written-Plan.md), section 5.1.
