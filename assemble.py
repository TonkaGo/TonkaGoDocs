"""Assemble public Markdown only. No executable code is loaded from sources."""
import json, re, subprocess, sys, posixpath
from pathlib import Path
from urllib.parse import quote

local = "--local" in sys.argv
sources = json.loads(Path("sources.json").read_text())
screens = json.loads(Path("screens.json").read_text())
figures = json.loads(Path("figures.json").read_text())


def illustrate(text, page):
    sections = figures.get(page, {})
    if not sections:
        return text
    # Match only headings outside fenced template and code examples.
    pending = set(sections)
    result = []
    inside = False
    for line in text.splitlines(keepends=True):
        result.append(line)
        if line.lstrip().startswith(("```", "~~~")):
            inside = not inside
        heading = line[3:].strip()
        if inside or not line.startswith("## ") or heading not in pending:
            continue
        pending.remove(heading)
        for figure in sections[heading]:
            file = figure["file"]
            if not (Path("static/screens") / file).is_file():
                raise ValueError(f"Missing screenshot {file}")
            caption = figure["caption"]
            result.append(f"\n{caption}\n\n![{caption}](/screens/{file})\n")
    if pending:
        raise ValueError(f"Missing headings in {page} {sorted(pending)}")
    return "".join(result)


target = Path("docs")
target.mkdir(exist_ok=True)
for f in target.glob("*/*.md"):
    f.unlink()
(target / "intro.md").write_text(Path("intro.md").read_text())
for section, (repo, folder) in sources.items():
    src = Path("..") / folder if local else Path("sources") / repo
    if not local and src.exists():
        raise SystemExit("Use a fresh build directory or --local")
    if not local:
        subprocess.run(["git","clone","--quiet","--depth","1",f"https://github.com/TonkaGo/{repo}.git",src], check=True)
    def git(*args):
        return subprocess.check_output(["git","-C",str(src),*args],text=True).strip()
    sha = git("rev-parse","HEAD")
    root = f"https://github.com/TonkaGo/{repo}/blob/{sha}/"
    dest = target / section
    dest.mkdir(exist_ok=True)
    files = {"README.md":"guide.md"}
    for file in git("ls-tree","-r","--name-only","HEAD","docs").splitlines():
        if re.fullmatch(r"docs/[A-Za-z0-9_-]+[.]md",file) and file!="docs/README.md":
            files[file]=Path(file).name
    for name, path in files.items():
        text = git("show","HEAD:"+name)
        def link(match):
            label,url=match.groups()
            if label.startswith("!"):
                image = posixpath.normpath((Path(name).parent / url).as_posix())
                if re.fullmatch(r"docs/images/[a-zA-Z0-9_-]+[.]png",image):
                    git("cat-file", "-e", "HEAD:"+image)
                    return label+"(https://raw.githubusercontent.com/TonkaGo/"+repo+"/"+sha+"/"+image+")"
                if re.fullmatch(r"https://raw[.]githubusercontent[.]com/TonkaGo/[a-zA-Z0-9_-]+/(?:[a-f0-9]{40}|main)/docs/images/[a-zA-Z0-9_-]+[.]png",url):
                    return match.group()
                return "> Screenshot pending — "+label[2:-1]
            if url.startswith(("http:", "https:", "#","mailto:")):
                return match.group()
            part,sep,fragment=url.partition("#")
            source=posixpath.normpath((Path(name).parent / part).as_posix())
            resolved=files.get(source,root+quote(source))
            return label+"("+resolved+sep+fragment+")"
        # Process prose only. Preserve Markdown inline and fenced code examples.
        lines=[]
        fence=None
        for line in text.splitlines(keepends=True):
            block=re.match(r"^ {0,3}(`{3,}|~{3,})",line)
            if block:
                if not fence:
                    fence=block[1]
                elif block[1].startswith(fence):
                    fence=None
            elif not fence:
                def inline(m):
                    if m[1]:
                        return link(m)
                    if m[0].lower().startswith("<img"):
                        return ""  # logo of a README
                    return m[0]
                line=re.sub(r"`[^`\n]+`|(!?\[[^\]\n]*\])\(([^()\s]+)\)|<img\b[^>]*>",inline,line,flags=re.I)
            lines.append(line)
        text="".join(lines)
        if name=="docs/editables.md":
            assert text.count("<img")==git("show","HEAD:"+name).count("<img"),"Missing HTML example"
        page = section + "/" + Path(path).stem
        text = illustrate(text, page)
        slot = screens.get(page)
        if slot:
            image = Path("static/screens") / (section + "-" + Path(path).stem + ".png")
            if image.is_file():
                figure = f"![{slot}](/screens/{image.name})"
                # Insert after the introduction, before the first section.
                intro, heading, rest = text.partition("\n## ")
                text = intro.rstrip() + "\n\n" + figure + "\n" + heading + rest
            else:
                text+="\n\n> Screenshot pending — "+slot
        text+="\n\n[Source · "+repo+" · "+sha[:7]+"]("+root+name+")\n"
        if path == "guide.md":
            text = "---\nsidebar_position: 0\n---\n\n" + text
        (dest/path).write_text(text)
# Every server compares its versions with this list. The Go tag appears after
# the images, so a listed version can always be installed.
if not local:
    releases = {}
    for repo in sorted({repo for repo, _ in sources.values()} - {"skeleton", "TonkaGoBricks"}):
        refs = subprocess.check_output(["git","ls-remote","--tags",f"https://github.com/TonkaGo/{repo}.git"],text=True)
        found = re.findall(r"refs/tags/v1[.](20[0-9]{2})([0-9]{2})[.]([0-9]+)$",refs,re.M)
        if not found:
            raise SystemExit(f"No release of {repo}")
        year, month, number = max(tuple(map(int, version)) for version in found)
        releases[repo.removeprefix("TonkaGo").lower()] = f"{year}.{month}.{number}"
    Path("static/releases.json").write_text(json.dumps(releases,indent=2)+"\n")
# The address of a section alone opens its guide.
for section in sources:
    page = Path("static") / section / "index.html"
    page.parent.mkdir(exist_ok=True)
    page.write_text(f'<!doctype html><meta charset="utf-8"><title>{section}</title><meta http-equiv="refresh" content="0;url=guide/"><a href="guide/">{section}</a>\n')
# Pages that moved keep their old address.
for old, new in {"Skeleton/frontend": "Core/frontend"}.items():
    assert (target/(new+".md")).exists(), new
    page = Path("static") / old / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(f'<!doctype html><meta charset="utf-8"><title>{new}</title><link rel="canonical" href="/{new}/"><meta http-equiv="refresh" content="0;url=/{new}/"><a href="/{new}/">{new}</a>\n')
for slot in set(screens) | set(figures):
    assert (target/(slot+".md")).exists(),slot
print(len(list(target.rglob("*.md"))),"manual pages")
