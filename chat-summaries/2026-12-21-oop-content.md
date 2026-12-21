# 2026-12-21 — OOP topic content

## What was done

- New topic folder `content/07-OOP/` in the content format (README checklist, one topic per note, MCQ sets, written practice, interactive quiz page).
- The user asked for **less detail than the OS notes**, since they already know some OOP, but **no syllabus term skipped**. They will ask for more detail where needed.
- 20 notes: basics, constructors/destructors, pillars, access modifiers, inheritance and class relationships, overloading, overriding, C++ virtual functions, abstract class vs interface, static/final/this/super, copy constructor/friend/operator overloading, exceptions, generics and templates, JVM and GC, String/wrapper/Object/pass-by-value, collections, Java threads, SOLID and design principles, design patterns (all 23 GoF + MVC), final revision.
- 5 MCQ sets × 35 = 175 original questions (many "find the output"), answer key with reasons. Each note's Practice section points to its question range.
- `written-01.md`: 19 ten-mark questions with model answers and marking points.
- `interactive/mcq-quiz.html` built with `python tools/build_quiz.py content/07-OOP`. Another session redesigned `tools/quiz_template.html` at the same time (commits 969085b, d1ae1c8); the OOP page was rebuilt with that template.
- Links updated: `Study-Plan/04-Topic-Wise-Syllabus.md` (section 2), `BB-AD-ICT-2026/00-Plan-and-Exam-Pattern.md`, a pointer at the top of the old `07-Programming-OOP/notes.md`, and the quiz section of `CLAUDE.md` (now covers every topic folder; the command is `python` on this PC).

## Standing preferences learned

- For topics the user already partly knows: shorter notes, but keep every term.

## Next

- C/C++ programming basics are still only in the old `BB-AD-ICT-2026/07-Programming-OOP/notes.md`; moving them to `content/` hasn't been decided.
