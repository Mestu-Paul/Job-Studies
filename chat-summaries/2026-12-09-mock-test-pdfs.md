# 2026-12-09 — Mock test PDF

Session id (শুধু এই PC-তে আছে): `869940c0-d2dc-46b1-b897-3afbd87d6dba`

## যা হয়েছে

- `99-Mock-Tests/mock-01..04.md` থেকে ৪টা PDF বানানো হয়েছে: `mock-01..04.pdf`। Size A4, প্রতিটা 14–15 পাতা।
- Markdown থেকে HTML (markdown-it-py দিয়ে), তারপর headless Chrome দিয়ে PDF।
- Answer sheet, answer key আর score table প্রতিটা নতুন পাতা থেকে শুরু হয়, তাই প্রশ্নের অংশ answer ছাড়া আলাদা print করা যায়।
- Markdown-এ answer key-র `<details>` ভাঁজ করা থাকে। PDF-এ সেটা পুরো খোলা অবস্থায় print হয়।
- Converter script ছিল ওই PC-র temp scratchpad-এ, repo-তে নেই।
- তখন PDF-গুলো commit করা হয়নি। 2026-12-12-এর session-এ commit করা হয়েছে।

## Open items

- Page break-গুলো PDF viewer-এ খুলে নিজের চোখে দেখা হয়নি।
