"""Assemble public Markdown only. No executable code is loaded from sources."""
import json, re, subprocess, sys
from pathlib import Path
from urllib.parse import quote

local = "--local" in sys.argv
sources = json.loads(Path("sources.json").read_text())
screens = json.loads(Path("screens.json").read_text())
target = Path("docs")
target.mkdir(exist_ok=True)
for f in target.glob("*/*.md"):
    f.unlink()
(target / "intro.md").write_text(Path("intro.md").read_text())
(target / "Shop").mkdir(exist_ok=True)
(target / "Shop/guide.md").write_text(Path("shop.md").read_text())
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
                return "> Screenshot pending — "+label[2:-1]
            if url.startswith(("http:", "https:", "#","mailto:")):
                return match.group()
            part,sep,fragment=url.partition("#")
            source=(Path(name).parent / part).as_posix()
            resolved=files.get(source,root+quote(source))
            return label+"("+resolved+sep+fragment+")"
        # Process prose only. Preserve Markdown inline and fenced code examples.
        parts = re.split(r"(```[^\n]*\n[\s\S]*?\n```|~~~[^\n]*\n[\s\S]*?\n~~~|`[^`\n]+`)", text)
        for i in range(0,len(parts),2):
            value=re.sub(r"(!?\[[^\]\n]*\])\(([^()\s]+)\)",link,parts[i])
            parts[i]=re.sub(r"<img\b[^>]*>","> Screenshot pending",value,flags=re.I)
        text="".join(parts)
        if name=="docs/editables.md":
            assert text.count("<img")==git("show","HEAD:"+name).count("<img"),"Missing HTML example"
        slot=screens.get(section+"/"+Path(path).stem)
        if slot:
            text+="\n\n> Screenshot pending — "+slot
        text+="\n\n[Source · "+repo+" · "+sha[:7]+"]("+root+name+")\n"
        (dest/path).write_text(text)
for slot in screens:
    assert (target/(slot+".md")).exists(),slot
print(len(list(target.rglob("*.md"))),"manual pages")
