"""Rewrite the "Recent updates" and "TIL" columns."""
import json, pathlib, re, urllib.request

USER = "xuanbach0212"
path = pathlib.Path(__file__).parent / "README.md"
url = f"https://api.github.com/users/{USER}/repos?type=owner&sort=pushed&per_page=30"
with urllib.request.urlopen(url, timeout=30) as response:
    repos = json.load(response)
picked = [r for r in repos if not r["fork"] and not r["private"] and r["name"] != USER][:5]
chunk = "\n\n".join(f"[{r['name']}]({r['html_url']}) - {r['pushed_at'][:10]}" for r in picked)
if chunk:
    text = path.read_text(encoding="utf-8")
    new = re.sub(r"(<!-- recent starts -->\n).*?(\n<!-- recent ends -->)",
                 lambda m: m[1] + chunk + m[2], text, flags=re.DOTALL)
    path.write_text(new, encoding="utf-8")

# TIL notes are files named til/YYYY-MM-DD-topic.md whose first line is "# Title".
notes = sorted((path.parent / "til").glob("????-??-??-*.md"), reverse=True)[:5]
entries = []
for note in notes:
    lines = note.read_text(encoding="utf-8").strip().splitlines()
    title = lines[0].lstrip("# ").strip() if lines else note.stem[11:]
    entries.append(f"[{title}](til/{note.name}) - {note.name[:10]}")
if entries:
    text = path.read_text(encoding="utf-8")
    new = re.sub(r"(<!-- til starts -->\n).*?(\n<!-- til ends -->)",
                 lambda m: m[1] + "\n\n".join(entries) + m[2], text, flags=re.DOTALL)
    path.write_text(new, encoding="utf-8")
