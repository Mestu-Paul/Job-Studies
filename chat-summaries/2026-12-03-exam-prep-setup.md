# 2026-12-03 — Exam prep setup: pattern analysis, question bank, mocks, git

Session id (শুধু এই PC-তে আছে): `3608c449-c3f1-46da-92fe-e8104c026787`

## কী চাওয়া হয়েছিল

CSE background থেকে BB AD (ICT)-এর 1 ঘণ্টার MCQ exam (11 Dec)-এর শেষ মুহূর্তের প্রস্তুতি। Source হিসেবে ছিল it.jobqns.com-এর আগের প্রশ্ন।

## যা হয়েছে

1. **Site access:**
   - User একটা login cookie paste করেছিলেন, সেটা **ব্যবহার করা হয়নি**, আর logout বা password বদলাতে বলা হয়েছিল।
   - User নিজে built-in browser-এ login করেছেন। সেই login পরের session-গুলোতেও থাকে।
2. **Pattern analysis:**
   - Site-এর 34টা MCQ paper (2021–2026) আর নতুন 2026 paper থেকে মোট ~1,400 technical MCQ।
   - 2025–26-এর paper-কে সবচেয়ে বেশি গুরুত্ব দেওয়া হয়েছে।
   - পাওয়া গেছে: Security প্রায় দ্বিগুণ, AI/ML (LLM, transformer, MCP) বেড়েছে। Linux/Windows command, Wireshark, ACL, Wi-Fi-র মতো practical scenario বেশি আসছে। REST, Docker, microservice, SOLID নতুন। Subnetting প্রায় প্রতিটা paper-এ আছে। Basic electronics এখনো আসে।
3. **User feedback থেকে format ঠিক হয়েছে:** সব chat-এ না দিয়ে file-এ রাখতে হবে। শুধু latest AD exam না, সব IT exam দেখতে হবে। MCQ লাগবে অনেক বেশি পরিমাণে, প্রতি topic-এর জন্য আলাদা folder।
4. **Question bank:**
   - `BB-AD-ICT-2026/`-এ 16টা topic folder (`01-Computer-Networks` … `16-General-Knowledge`)।
   - প্রতিটা folder-এ `notes.md` আর `mcq-NN.md`। প্রতি set-এ 30টা প্রশ্ন, answer key ভাঁজ করা (folded)।
   - মোট **44টা set, 1,320টা original MCQ**।
5. **Verification:**
   - আলাদা checker subagent প্রতিটা প্রশ্ন key দেখার আগে নিজে solve করেছে।
   - Calculation Python-এ চালানো হয়েছে, C/C++ compile করে run করা হয়েছে। Java হাতে trace করা, কারণ JDK নেই।
   - কোনো key ভুল পাওয়া যায়নি। ৭টা ambiguous প্রশ্নের wording বদলানো হয়েছে।
6. **`00-Plan-and-Exam-Pattern.md`:** pattern analysis, topic priority, 8 দিনের plan, weak-spots log, site-এর ভুল answer-গুলোর list।
7. **Mock test:**
   - `99-Mock-Tests/mock-01..04.md`, প্রতিটায় 50টা প্রশ্ন, 60 মিনিট, ভুলে −0.25।
   - প্রতিটায় 40 technical + 5 math + 5 GK।
   - mock-03 আর mock-04 বেশি কঠিন, এগুলোতে calculation প্রায় দ্বিগুণ।
   - সব 200টা answer আলাদাভাবে verify করা হয়েছে।
   - Plan file-এ যোগ হয়েছে কোন mock কবে দিতে হবে, score table, আর −0.25 marking-এ guessing strategy।
8. **Git:** `C:\Random Studies`-এ `git init -b main`, remote `Mestu-Paul/Job-Studies`, প্রথম commit `def2a23`।

## Memory-তে যা রাখা হয়েছে

- Exam-এর তথ্য
- Study material-এর format: file-এ, অনেক MCQ
- jobqns-এর scraping notes
