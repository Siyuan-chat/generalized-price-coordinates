"""Run with lake env python3 audit.py after lake build."""
from pathlib import Path
import collections
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
ORDER = ["I", "IV", "II", "III", "V"]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}

def require(ok, message):
    if not ok:
        sys.exit(message)

def main():
    version = subprocess.check_output(["lean", "--version"], text=True).strip()
    pin = (ROOT/"lean-toolchain").read_text().strip().split(":v")[-1]
    require("version " + pin + "," in version, version)
    modules = [ROOT/"GPC"/(n+".lean") for n in ORDER]
    files = set((ROOT/"GPC").rglob("*.lean")) | set(ROOT.glob("*.lean"))
    require(files == set(modules+[ROOT/"GPC.lean",ROOT/"GPC/Base.lean"]), "Unexpected Lean source list")
    names = []
    for p in sorted(files):
        source = p.read_text()
        require(not re.search(r"\b(sorry|sorryAx|admit|axiom|native_decide|unsafe|implemented_by)\b",source),
                "Untrusted declaration in " + p.name)
        if p in modules:
            declared = re.findall(r"^theorem (\w+)\b",source,re.M)
            require(declared and len(declared)==source.count("theorem "), "Review declarations in "+p.name)
            names.extend("GPC."+p.stem+"."+x for x in declared)
    table = (ROOT/"THEOREMS.md").read_text()
    mapped = re.findall(r"`(GPC\.[IV]+\.\w+)`",table)
    require(collections.Counter(names)==collections.Counter(mapped), "Theorem table mismatch")
    for n in ORDER:
        tex=(ROOT.parent/"papers"/n/"paper.tex").read_text()
        rows=[s for s in table.splitlines() if "`GPC."+n+"." in s]
        for row in rows:
            prefix = re.escape(f"../papers/{n}/paper.tex#L")
            labels = re.findall(r"\[([^\]]+)\]\(" + prefix + r"(\d+)\)",row)
            require(labels, "Missing manuscript anchor "+row)
            for label,line in labels:
                require(1 <= int(line) <= len(tex.splitlines()) and
                        "\\label{"+label+"}" in tex.splitlines()[int(line)-1],
                        "Stale manuscript label "+label)
    query = "import GPC\n" + "".join("#print axioms "+name+"\n" for name in names)
    r = subprocess.run(["lean","-DwarningAsError=true","--stdin"],input=query,cwd=ROOT,
                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    require(r.returncode==0,r.stdout)
    results = re.findall(r"'(GPC\.[^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",r.stdout)
    require([n for n,_ in results]==names, "Incomplete axiom report\n"+r.stdout)
    for name,body in results:
        extra={s.strip() for s in body.split(",") if s.strip()}-ALLOWED
        require(not extra, name+" uses "+str(extra))
    print(version)
    print(r.stdout.strip())
    print("PASS",len(names),"theorems across five papers, all manuscript anchors checked")

if __name__ == "__main__":
    main()
