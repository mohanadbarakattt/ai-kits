"""Joins each kit into one file in ready/, to give to any AI that cannot install plugins. Run: python build.py [--check]"""
import re
import sys
from pathlib import Path

root = Path(__file__).parent
stale = []
for kit in sorted((root / "kits").iterdir()):
    title, intro = re.match(r"# (.+)\n\n(.+)\n", (kit / "README.md").read_text(encoding="utf-8")).groups()
    parts = [f"# {title}\n\n{intro}\n\nYou have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another."]
    for kind, files in (("Skill", sorted(kit.glob("skills/*/SKILL.md"))), ("Role", sorted(kit.glob("agents/*.md")))):
        for f in files:
            meta, body = re.match(r"---\n(.*?)\n---\n+(.*)", f.read_text(encoding="utf-8"), re.S).groups()
            name, when = re.search(r"name: (.+)", meta)[1], re.search(r"description: (.+)", meta)[1]
            parts.append(f"---\n\n# {kind}: {name}\n\n*{when}*\n\n" + re.sub(r"^(#+) ", r"#\1 ", body.strip(), flags=re.M))
            for extra in sorted(f.parent.glob("references/*.md")) if kind == "Skill" else ():
                parts.append(f"## From `references/{extra.name}`\n\n" + re.sub(r"^(#+) ", r"##\1 ", extra.read_text(encoding="utf-8").strip(), flags=re.M))
    text, out = "\n\n".join(parts) + "\n", root / "ready" / f"{kit.name}.md"
    if "--check" in sys.argv:
        if not out.exists() or out.read_text(encoding="utf-8") != text:
            stale.append(out.name)
    else:
        out.parent.mkdir(exist_ok=True)
        out.write_text(text, encoding="utf-8", newline="\n")
        print(out.name, len(text.split()), "words")
if stale:
    sys.exit("Out of date, run python build.py: " + ", ".join(stale))
