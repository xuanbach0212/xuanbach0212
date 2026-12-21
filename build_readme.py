"""Rewrite the "Recent releases", "On my blog" and "TIL" columns."""
import json, os, pathlib, re, urllib.request

USER = "xuanbach0212"
ROOT = pathlib.Path(__file__).parent
README = ROOT / "README.md"


def api(url):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def version_key(tag):
    return [int(n) for n in re.findall(r"\d+", tag["name"])]


def releases():
    found = []
    base = "https://api.github.com"
    for repo in api(f"{base}/users/{USER}/repos?type=owner&per_page=100"):
        if repo["fork"] or repo["private"] or repo["name"] == USER:
            continue
        name, path = repo["name"], f"{base}/repos/{USER}/{repo['name']}"
        published = [r for r in api(path + "/releases?per_page=5") if not r["draft"]]
        for r in published:
            found.append((r["published_at"][:10], f"{name} {r['tag_name']}", r["html_url"]))
        if not published:  # no GitHub releases, so show the highest tag
            tags = api(path + "/tags?per_page=100")
            if tags:
                tag = max(tags, key=version_key)
                date = api(tag["commit"]["url"])["commit"]["committer"]["date"][:10]
                found.append((date, f"{name} {tag['name']}", f"{repo['html_url']}/tree/{tag['name']}"))
    return [f"[{title}]({url}) - {date}" for date, title, url in sorted(found, reverse=True)[:5]]


def notes(folder):
    """Files named <folder>/YYYY-MM-DD-topic.md whose first line is "# Title"."""
    entries = []
    for note in sorted((ROOT / folder).glob("????-??-??-*.md"), reverse=True)[:5]:
        lines = note.read_text(encoding="utf-8").strip().splitlines()
        title = lines[0].lstrip("# ").strip() if lines else note.stem[11:]
        entries.append(f"[{title}]({folder}/{note.name}) - {note.name[:10]}")
    return entries


def replace(text, key, entries):
    if not entries:
        return text
    return re.sub(rf"(<!-- {key} starts -->\n).*?(\n<!-- {key} ends -->)",
                  lambda m: m[1] + "\n\n".join(entries) + m[2], text, flags=re.DOTALL)


text = README.read_text(encoding="utf-8")
for key, entries in (("releases", releases()), ("blog", notes("blog")), ("til", notes("til"))):
    text = replace(text, key, entries)
README.write_text(text, encoding="utf-8")
