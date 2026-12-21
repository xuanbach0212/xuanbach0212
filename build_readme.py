"""Rewrite the "Recent updates" column from public repository data."""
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
