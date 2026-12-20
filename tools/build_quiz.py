#!/usr/bin/env python3
"""Build an interactive quiz page from the mcq-NN.md files of one topic folder.

Usage: python3 tools/build_quiz.py content/04-Operating-System-Linux
Writes <folder>/interactive/mcq-quiz.html. Run it again after editing any mcq file.

Expected markdown format (as in the repo's mcq files):
  **N.** question text (may continue with paragraphs, tables or ``` code blocks)
  - a) option ... - d) option
  ## Answer key ... | N | letter | explanation |
"""
import glob, html, json, os, re, sys

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "quiz_template.html")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    return s


def cells(row):
    r = row.strip()
    if r.startswith("|"):
        r = r[1:]
    if r.endswith("|") and not r.endswith("\\|"):
        r = r[:-1]
    return [p.replace("\\|", "|").strip() for p in re.split(r"(?<!\\)\|", r)]


def block_md(lines):
    """Render question body lines (paragraphs, tables, code fences) to HTML."""
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1
            code = []
            while j < len(lines) and not lines[j].startswith("```"):
                code.append(lines[j]); j += 1
            out.append("<pre><code>" + html.escape("\n".join(code), quote=False) + "</code></pre>")
            i = j + 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i]); i += 1
            head, body = cells(rows[0]), [cells(r) for r in rows[1:] if not re.match(r"^\|[\s:|-]+\|?$", r)]
            t = "<div class='scroll'><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table></div>")
        elif l.strip():
            para = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("```", "|")):
                para.append(lines[i].strip()); i += 1
            out.append("<p>" + inline(" ".join(para)) + "</p>")
        else:
            i += 1
    return "".join(out)


def parse(path):
    text = open(path, encoding="utf-8").read()
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    title = re.sub(r"^MCQ Set \d+:\s*", "", title.split("—", 1)[-1].strip())
    qpart, _, kpart = text.partition("## Answer key")
    keys = {}
    for m in re.finditer(r"^\|\s*(\d+)\s*\|\s*([a-eA-E])\s*\|(.*)$", kpart, re.M):
        why = re.sub(r"(?<!\\)\|\s*$", "", m.group(3)).replace("\\|", "|").strip()
        keys[int(m.group(1))] = (m.group(2).lower(), inline(why))
    L = qpart.split("\n")
    qs, i = [], 0
    while i < len(L):
        m = re.match(r"^\*\*(\d+)\.\*\*\s*(.*)$", L[i])
        if not m:
            i += 1; continue
        n, body = int(m.group(1)), [m.group(2)]
        i += 1
        while i < len(L) and not re.match(r"^- a\) ", L[i]):
            body.append(L[i]); i += 1
        opts = []
        while i < len(L) and re.match(r"^- [a-e]\) ", L[i]):
            opts.append(inline(L[i][5:].strip())); i += 1
        ans, why = keys[n]
        qs.append({"n": n, "q": block_md(body), "o": opts, "a": "abcde".index(ans), "w": why})
    assert len(qs) == len(keys), f"{path}: {len(qs)} questions but {len(keys)} keys"
    return {"id": os.path.splitext(os.path.basename(path))[0], "title": title, "qs": qs}


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "content/04-Operating-System-Linux"
    files = sorted(glob.glob(os.path.join(folder, "mcq-*.md")))
    sets = [parse(f) for f in files]
    first = open(files[0], encoding="utf-8").read()
    topic = re.search(r"^# (.+?)\s+—", first, re.M).group(1).strip()
    page = open(TEMPLATE, encoding="utf-8").read()
    page = page.replace("__TOPIC__", html.escape(topic)).replace("__DATA__", json.dumps(sets, ensure_ascii=False).replace("</", "<\\/"))
    out = os.path.join(folder, "interactive", "mcq-quiz.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)
    print(f"Wrote {out}: {len(sets)} sets, {sum(len(s['qs']) for s in sets)} questions")


if __name__ == "__main__":
    main()
