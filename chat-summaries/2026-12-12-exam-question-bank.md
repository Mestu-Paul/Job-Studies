# 2026-12-12 — Exam question bank & mock overlap

## কী চাওয়া হয়েছিল

11 Dec 2026-এর BB AD (ICT) exam-এর প্রশ্ন বিভিন্ন জায়গা থেকে মনে করে লেখা হয়েছে (প্রতিটা batch আলাদা source থেকে)। User চেয়েছিলেন:

1. প্রতিটা batch **হুবহু, আলাদা নতুন file-এ** রাখতে হবে। আগের কোনো file-এ কিছু যোগ করা যাবে না।
2. সব batch মিলিয়ে **unique প্রশ্নের list** বানাতে হবে।
3. দেখতে হবে **mock test-এর কোনো প্রশ্ন exam-এ এসেছে কিনা**।

## যা তৈরি হয়েছে

- `BB-AD-ICT-2026/98-Question-Bank/raw/batch-01.md` … `batch-04.md`: হুবহু paste করা text, মোট 151টা line। Batch-04-এর নম্বর source-এর মতোই রাখা: 34 দুইবার আছে, 38–39 নেই।
- `BB-AD-ICT-2026/98-Question-Bank/unique-questions.md`: **72টা unique প্রশ্ন**, topic অনুযায়ী table-এ সাজানো।
  - প্রতিটা table-এর column: Question / Answer / Seen in (`B3-12` = batch-03-এর Q12) / কয়টা batch-এ এসেছে।
  - Math-এর working আলাদা section-এ, আর একটা Discrepancies section আছে।
  - ⚠️ = অমিল বা দেওয়া answer ভুল। 🔎 = 2026-এর current affairs, verify করা হয়নি (#1 youngest WGM, #3 Oxford WOTY, #8 One Citizen One ID)।

## উল্লেখযোগ্য অমিল (unique-questions.md-তে বিস্তারিত)

- **Pipe problem:** unit একেক source-এ একেক রকম (hour / minutes / 1/12 hour)।
- **Selling price:** 655→675 (বেশিরভাগ source) বনাম 624→634।
- **Data sufficiency, Statement II:** "even" বনাম "positive"।
- **Batch-01-এর "RAP":** ভুল, ঠিক answer ARP।
- **Pointer প্রশ্ন:** option-গুলো সম্ভবত ভুল মনে রাখা।

## Mock overlap (চ্যাটে দেওয়া হয়েছিল, file-এ যোগ করা হয়নি)

৪টা mock (`99-Mock-Tests/mock-01..04.md`, প্রতিটায় 50টা প্রশ্ন) মিলিয়ে দেখা হয়েছে। নিচে `#` মানে unique-questions.md-এর প্রশ্ন নম্বর।

- **হুবহু একই:** #17 (429 rate limit) = Mock-03 Q19।
- **একই pattern, সংখ্যা আলাদা (~15টা):**
  - #59 pipe ↔ M3-Q42 (একই সংখ্যা 6 আর 12)
  - #65 clocks LCM ↔ M1-Q45
  - #63 SP/CP %-point ↔ M4-Q44
  - #71 age ↔ M2-Q42
  - #58 successive % ↔ M1-Q41, M3-Q41
  - #62 series ↔ M1-Q43, M4-Q45
  - #54 BST depth ↔ M1-Q12
  - #55 postfix ↔ M1-Q2, M2-Q2
  - #47 pointer ↔ M3-Q3
  - #38 chmod ↔ M3-Q8, M4-Q28
  - #30 CIA ↔ M1-Q3, M2-Q11
  - #13 temperature ↔ M1-Q10
  - #33 deadlock ↔ M2-Q23, M3-Q23
  - #53 MST ↔ M4-Q35
  - #48 access modifier ↔ M2-Q30
- **শুধু একই topic (~15টা):**
  - ARP, Kubernetes, Docker, Transformer, digital signature
  - Wireshark, Wi-Fi security, REST, normal form, scheduling
  - hypervisor, firewall, binding, probability, design pattern, troubleshooting command
- **Mock-এ ছিল না:**
  - AI current affairs: Qwen, vector DB, MCP, hallucination, ReLU
  - Bangladesh GK
  - TRUNCATE, RAID 6, 4NF, Spiral model, beta testing
  - x⁵ + 1/x⁵, MTBF, 2⁶⁴, cube

## Open items

- Mock overlap-এর mapping `unique-questions.md`-তে একটা section হিসেবে যোগ করা হবে কিনা, user এখনো জানাননি।
- 🔎 চিহ্নিত current-affairs answer-গুলো verify করা হয়নি।
- আরও batch আসলে `raw/batch-05.md` হিসেবে রেখে `unique-questions.md` update করতে হবে (Seen in আর × column দুটোই)।

## এই session-এ commit করা অন্য জিনিস

- `02-Computer-Security/mcq-01.md`: user নিজে practice করে উত্তরে ✔️ mark দিয়েছেন।
- `99-Mock-Tests/mock-01..04.pdf`: mock test-গুলোর PDF version।
