# 2026-12-03 → 12-09 — Notes পড়ার উপায়, subnetting আর security explainer

Session id (শুধু এই PC-তে আছে): `122dadf7-a899-4c8c-8ea5-927282477ef6`। এই session `56f8b7a0-4565-419f-a60b-97bf425d9848`-এ continue হয়েছে।

## যা হয়েছে

1. **`01-Computer-Networks/notes.md` কীভাবে পড়তে হবে:**
   - Table-গুলো lookup sheet, গল্পের মতো পড়ার জিনিস না।
   - প্রতি section-এ 4টা step: আগে table-এর নিচের bullet পড়া, শুধু bold cell দেখা, একটা column ঢেকে নিজেকে recall করানো, তারপর MCQ দেওয়া।
2. **`01-Computer-Networks/subnetting-explained.md`:**
   - User কয়েকবার বলেছেন বুঝতে পারছেন না, তাই একদম গোড়া থেকে লেখা।
   - শুরু: IP address মানে device-এর নম্বর, `/24` মানে প্রথম 3টা number fixed।
   - তারপর free bit → block size, network আর broadcast address, host range।
   - এরপর VLSM, summarisation, wildcard, আর 15টা practice problem।
   - Commit `23c04eb`।
3. **Git workflow ঠিক হয়েছে:**
   - প্রথমে আলাদা branch-এ push করা হয়েছিল। User বললেন "branching-এর দরকার নেই"।
   - সেই branch `main`-এ merge করে local আর GitHub দুই জায়গা থেকে delete করা হয়েছে।
   - এখন থেকে নিয়ম: সরাসরি `main`-এ commit করতে হবে।
4. **Banglish fix:**
   - User-এর অনুরোধে খাঁটি বাংলা শব্দের জায়গায় English term বসানো হয়েছে। যেমন kata number → interesting octet, gocha → range, gun-fol → multiple, laf → jump।
   - Commit `a48c30b`।
   - এই নিয়মটা memory-তে রাখা হয়েছে।
5. **`02-Computer-Security/security-explained.md`:**
   - User বলেছিলেন `notes.md` "keyword only, কোনো story নেই"।
   - তাই notes-এর §2–§9-এর প্রতিটা table-এর পেছনের গল্প লেখা হয়েছে, একটা কাল্পনিক bank-এর IT officer Rina আর এক hacker-কে দিয়ে।
   - Commit `ab84da0`।
   - **Usage limit শেষ হয়ে গিয়েছিল**, তাই নিচের কাজগুলো বাকি থেকে গেছে।

## Open items (তখন যা বাকি ছিল)

- `security-explained.md`-এ আর কোনো ভাঙা বা ভুল character আছে কিনা, শেষ check-টা চালানো হয়নি।
- Story-র facts `mcq` আর `notes.md`-এর সাথে মিলিয়ে দেখা হয়নি।
- `02-Computer-Security/mcq-01.md`-এ user-এর নিজের uncommitted ✔️ mark ছিল। এগুলো 2026-12-12-এর session-এ commit করা হয়েছে।
