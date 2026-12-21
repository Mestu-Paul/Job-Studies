# Chat Summaries

Claude Code-এর conversation-এর summary। অন্য PC থেকে কাজ চালিয়ে যেতে চাইলে নতুন session-এ বলুন:

> `chat-summaries/README.md` আর সবচেয়ে নতুন summary file পড়ো, তারপর সেখান থেকে continue করো।

প্রতিটা session-এর জন্য একটা file: `YYYY-MM-DD-<topic>.md`। সবচেয়ে নতুনটা list-এর উপরে।

## Standing context (এই PC-র Claude memory থেকে কপি করা)

- **Repo:** `Mestu-Paul/Job-Studies`। সবসময় সরাসরি `main`-এ commit ও push করতে হবে, branch লাগবে না।
- **Exam:** Bangladesh Bank Assistant Director (ICT), 1 ঘণ্টার MCQ, হয়েছে **11 December 2026**। 50টা প্রশ্ন (~40 technical, 5 math, 5 GK), ভুল উত্তরে −0.25। MCQ result আর written date এখনো বাকি।
- **পরের লক্ষ্য:** BB AD written আর Combined Bank Senior Officer (IT)। 12 সপ্তাহের plan চলছে, 13 Dec 2026 থেকে 6 Mar 2027 পর্যন্ত, written practice আগে। দেখুন `Study-Plan/`।
- **Format:** study material chat-এ না, file-এ রাখতে হবে। Practice MCQ লাগবে অনেক বেশি পরিমাণে।
- **Language:** study note (`content/` folder-এর notes, README, written) সব **English-এ** লিখতে হবে, যাতে term-গুলো শেখা হয় আর written exam-এ কাজে লাগে (14 Dec 2026 থেকে)। User কোনো নির্দিষ্ট জিনিস Banglish-এ বুঝিয়ে দিতে বললে তখন chat-এ Banglish-এ বোঝাতে হবে: grammar বাংলায়, technical শব্দ English-এ, খাঁটি বাংলা প্রতিশব্দ (ঠিকানা ইত্যাদি) নয়।
- **Past paper source:** it.jobqns.com (user-এর paid subscription)। User নিজে browser-এ login করে, pasted cookie কখনো ব্যবহার করা যাবে না। নিজের লেখা original MCQ বানাতে হবে, site থেকে কপি না।

## Folder layout

| Folder | কী আছে |
|---|---|
| `Study-Plan/` | Govt IT job-এর জন্য, কোনো একটা exam ধরে না: `01` exam pattern ও syllabus (application-এর তালিকা সহ), `02` 12 সপ্তাহের plan, `03` book list, `04` topic-wise syllabus |
| `content/` | নতুন format-এর topic folder: `README.md` (progress checklist), `notes/NN-<topic>.md` (একটা note-এ একটাই topic), `mcq-NN.md`, `written-NN.md`। Topics so far: `04-Operating-System-Linux`, `07-OOP` (each with `interactive/mcq-quiz.html`) |
| `BB-AD-ICT-2026/` | পুরনো format-এর বাকি topic folder (`notes.md` + `mcq-NN.md`), `00-Plan-and-Exam-Pattern.md`, `98-Question-Bank/` (exam-এর প্রশ্ন, `raw/batch-NN.md` + `unique-questions.md`), `99-Mock-Tests/` (৪টা mock, `.md` + `.pdf`) |
| `chat-summaries/` | এই file আর প্রতিটা session-এর summary |

এখন পর্যন্ত শুধু OS topic-টা `content/`-এ সরানো হয়েছে (commit `d9ca02e`, 13 Dec 2026)। বাকি topic-গুলোও এভাবে সরানো হবে কিনা, সেটা ঠিক হয়নি, user-কে জিজ্ঞেস করুন। কোনো topic সরালে `BB-AD-ICT-2026/00-Plan-and-Exam-Pattern.md` আর `Study-Plan/04-Topic-Wise-Syllabus.md`-এর link-ও ঠিক করতে হবে।

**Update 21 Dec 2026:** OOP is now in `content/07-OOP` (20 notes, 5 MCQ sets, written-01); C and Python basics stay in `BB-AD-ICT-2026/07-Programming-OOP/notes.md`. The user asked for OOP with less detail than OS, but every syllabus term kept.

`d9ca02e` এই PC-র কোনো session-এ হয়নি, তাই তার summary এখানে নেই। সেই session-এর summary থাকলে এখানে যোগ করুন।

## Sessions

- [2026-12-21 — OOP topic content](2026-12-21-oop-content.md)
- [2026-12-16 — Completing the OS notes](2026-12-16-os-notes-completion.md)
- [2026-12-12 — Exam question bank & mock overlap](2026-12-12-exam-question-bank.md)
- [2026-12-09 — Mock test PDF](2026-12-09-mock-test-pdfs.md)
- [2026-12-03 → 12-09 — Subnetting আর security explainer](2026-12-03-subnetting-and-security-explainers.md)
- [2026-12-03 — Exam prep setup: analysis, question bank, mocks, git](2026-12-03-exam-prep-setup.md)
