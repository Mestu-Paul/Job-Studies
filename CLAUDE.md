# Job-Studies

Personal study repo for Govt IT job exams (Bangladesh Bank AD ICT, Combined Bank IT). GitHub: `Mestu-Paul/Job-Studies`.

## Git

- **After every change, commit and push** — don't wait to be asked. One commit per logical change, with a message that says what changed and why.
- Work straight on `main`: commit on `main`, `git pull --rebase origin main`, then `git push origin main`. No branches, no pull requests.
- Never commit secrets: no cookies, passwords or personal email addresses, even inside notes or chat summaries.

## Context

To pick up where the last session stopped, read `chat-summaries/README.md` (folder layout, standing preferences) and the newest summary in `chat-summaries/`.

## Study time

A SessionStart hook (`.claude/settings.json`) runs `tools/study_time.py`, which estimates study time from chat message times and rewrites `Study-Plan/05-Study-Time-Log.md` and `Study-Plan/study-time-data.json`. If those two files show as changed at the start of a session, commit and push them ("Update study time log"). Rough estimate only.

## MCQ quiz page

`content/04-Operating-System-Linux/interactive/mcq-quiz.html` is generated from that folder's `mcq-*.md` files by `python3 tools/build_quiz.py content/04-Operating-System-Linux` (template: `tools/quiz_template.html`). After editing an OS mcq file, rerun it and commit the page with the change.
