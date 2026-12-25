"""Builds one public repo for each kit, in .repos/, from kits/ and repos/repos.json. The kits stay the only place to edit.

  python repos/repos.py            write the files
  python repos/repos.py --check    write them somewhere else and say if .repos is out of date
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = "mohanadbarakattt"
REPOS = json.loads((ROOT / "repos/repos.json").read_text(encoding="utf-8"))
SITE = "https://mbai-group.com/open-source"


def tables(kit):
    text = (ROOT / "kits" / kit / "README.md").read_text(encoding="utf-8")
    return re.findall(r"(?:^\|.*\n)+", text, re.M)


def needs(kit):
    m = re.search(r"^\*\*Needs:\*\* (.*)$", (ROOT / "kits" / kit / "README.md").read_text(encoding="utf-8"), re.M)
    return m[1] if m else "Nothing extra."


def readme(r, dest):
    name, repo = r["kit"] or r["repo"], r["repo"]
    skills = sorted(p.name for p in (dest / "skills").iterdir())
    agents = sorted(p.stem for p in (dest / "agents").glob("*.md")) if (dest / "agents").exists() else []
    if r["kit"]:
        table, need = "\n".join(t for t in tables(r["kit"])), needs(r["kit"])
    else:
        rows = [(s, re.search(r"^description:\s*(.*)$", (dest / "skills" / s / "SKILL.md").read_text(encoding="utf-8"), re.M)[1].strip('"')) for s in skills]
        table = "| Skill | When |\n|---|---|\n" + "".join(f"| `{s}` | {d} |\n" for s, d in rows)
        table += "\n**Prompts** to paste into any AI: " + ", ".join(f"[{p.stem.replace('-', ' ')}](prompts/{p.name})" for p in sorted((dest / "prompts").glob("*.md"))) + ".\n"
        need = "Nothing extra."
    both = f"| {'<br>'.join(r['before'])} | {'<br>'.join(r['after'])} |"
    one = "" if not r["kit"] else f"\n**ChatGPT, Gemini or any other AI:** give it [all-in-one.md](all-in-one.md), the whole kit in one file.\n"
    helper = f"\n`npx skills` adds the {'skill' if len(skills) == 1 else 'skills'} only. The plugin also adds the agents ({', '.join(agents)}).\n" if agents else ""
    others = " · ".join(f"[{o['title']}](https://github.com/{OWNER}/{o['repo']})" for o in REPOS if o["repo"] != repo)
    return f"""<h1 align="center">{r['title']}</h1>

<p align="center"><b>{r['promise']}</b></p>

<p align="center"><img src="assets/demo.gif" width="830" alt="Animation: someone asks &quot;{r['prompt']}&quot;, the skills run, and a before and after appears"></p>

```
npx skills add {OWNER}/{repo}
```

Then ask your AI:

> {r['prompt']}

Free, [MIT](LICENSE), no account.

## Before and after

{r['example']}

| Before | After |
|---|---|
{both}

{r['extra'] + chr(10) + chr(10) if r.get('extra') else ''}## What is inside

{r['how']}

{table}
**Needs:** {need}

## Install

**Any coding agent** (Claude Code, Codex, Cursor and others): `npx skills add {OWNER}/{repo}`

**Claude Code plugin:**

```
/plugin marketplace add {OWNER}/{repo}
/plugin install {name}@{repo}
```
{helper}{one}
**By hand:** copy the folders in `skills/` into your agent's skills folder. For Claude Code that is `~/.claude/skills/`.

## What it will not do

{chr(10).join('- ' + x for x in r['limits'])}

## More free kits

{others}

All of them, with pictures and an AI connector: [mbai-group.com/open-source]({SITE})

Did it help, or go wrong? [Open an issue](https://github.com/{OWNER}/{repo}/issues) and say what you asked and what came back.
"""


def build(out):
    toolkit = json.loads((ROOT / "repos/loose.json").read_text(encoding="utf-8"))
    for r in REPOS:
        dest, name = out / r["repo"], r["kit"] or r["repo"]
        for part in ("skills", "agents", "prompts", "tests", ".claude-plugin"):
            shutil.rmtree(dest / part, ignore_errors=True)
        dest.mkdir(parents=True, exist_ok=True)
        if r["kit"]:
            for part in ("skills", "agents", "tests"):
                if (ROOT / "kits" / r["kit"] / part).exists():
                    shutil.copytree(ROOT / "kits" / r["kit"] / part, dest / part, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            for e in toolkit:
                f = dest / (f"skills/{e['id']}/SKILL.md" if e["type"] == "skill" else f"prompts/{e['id']}.md")
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text((e["body"] if e["type"] == "skill" else f"# {e['title']}\n\n{e['text']}\n\n---\n\n{e['body']}").strip() + "\n", encoding="utf-8", newline="\n")

        def put(path, text):
            (dest / path).parent.mkdir(parents=True, exist_ok=True)
            (dest / path).write_text(text, encoding="utf-8", newline="\n")
        author = {"name": "Mohanad Barakat"}
        put(".claude-plugin/plugin.json", json.dumps({"name": name, "version": "1.0.0", "description": r["promise"], "author": author, "homepage": SITE, "repository": f"https://github.com/{OWNER}/{r['repo']}", "license": "MIT", "keywords": r["topics"]}, indent=2, ensure_ascii=False) + "\n")
        put(".claude-plugin/marketplace.json", json.dumps({"name": r["repo"], "owner": author, "description": r["promise"], "plugins": [{"name": name, "source": "./", "description": r["promise"]}]}, indent=2, ensure_ascii=False) + "\n")
        if r["kit"]:
            whole = (ROOT / "ready" / f"{r['kit']}.md").read_text(encoding="utf-8")
            put("all-in-one.md", whole)
        skills = sorted((dest / "skills").glob("*/SKILL.md"))
        put("AGENTS.md", agents_file(r, dest, skills))
        put("LICENSE", (ROOT / "LICENSE").read_text(encoding="utf-8"))
        put(".gitignore", "__pycache__/\n")
        put("CONTRIBUTING.md", f"# Contributing\n\nThe best help is a real result: what you asked, what came back, what you expected. Open an issue with those three.\n\nFor a change, open a pull request against the skill itself. Keep it short, in plain words, and say which real task it made better. Do not add keys, private data or text copied from someone else's skill.\n\nThis repo is built from [ai-kits](https://github.com/{OWNER}/ai-kits), so an accepted change is made there and appears here with the next build.\n")
        put("CHANGELOG.md", "# Changelog\n\n## 1.0.0 (2026-12-25)\n\nFirst release as its own repo.\n")
        put("README.md", readme(r, dest))


def agents_file(r, dest, skills):
    lines = []
    for s in skills:
        about = re.search(r"^description:\s*(.*)$", s.read_text(encoding="utf-8"), re.M)[1].strip('"')
        lines.append(f"- `{s.relative_to(dest).as_posix()}`: {about}\n")
    return f"# {r['title']}\n\n{r['promise']}\n\nRead only the skill the request needs, then follow it:\n\n" + "".join(lines)


def check():
    with tempfile.TemporaryDirectory() as t:
        build(Path(t))
        stale = [str(f.relative_to(t)) for f in Path(t).rglob("*") if f.is_file() and ((g := ROOT / ".repos" / f.relative_to(t)).read_bytes() if (ROOT / ".repos" / f.relative_to(t)).exists() else b"") != f.read_bytes()]
    print("Out of date:\n" + "\n".join(stale) if stale else "All repos match the kits.")
    return bool(stale)


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    build(ROOT / ".repos")
    print("\n".join(f"{r['repo']}: {len(list((ROOT / '.repos' / r['repo'] / 'skills').iterdir()))} skills" for r in REPOS))
