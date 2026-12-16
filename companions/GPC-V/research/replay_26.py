"""Reproduce frozen GPC V outputs in a temporary directory. Inputs are not overwritten."""
import hashlib, os, platform, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy, scipy

src = Path(__file__).resolve().parent
def digest(data):
    return hashlib.sha256(data).hexdigest()

def check(work, name):
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    def run(py):
        return subprocess.check_output([sys.executable, "-B", py], cwd=work, env=env)
    if name=="j":
        out=b"".join(f"== {p} ==\n".encode()+run(p) for p in
             ["verify_j.py","carry_j.py","ledger_j.py","j_tree.py"])
        ref="checks-j.txt"
    elif name=="comparison":
        out=run("compare_impact.py")
        ref="impact-comparison.csv"
    elif name=="bins":
        run("compare_e.py")
        ref="bins-e.csv"
        out=(work/ref).read_bytes()
    else:
        out=run(f"verify_{name}.py")
        ref=f"checks-{name}.txt"
    target=(src/ref).read_bytes()
    return ref, "MATCH" if target==out else "DIFFERENT", len(out), digest(out), digest(target)

def main():
    print("Python",platform.python_version(),"NumPy",numpy.__version__,"SciPy",scipy.__version__)
    for name in ("GPC_V_Impact","GPC_V_GH","GPC_V_J"):
        for ext in (".tex",".pdf"):
            b=(src/(name+ext)).read_bytes()
            print("SOURCE",name+ext,len(b),digest(b))
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)
        work=path/"research"
        work.mkdir()
        (path/"history").mkdir()
        for f in list(src.glob("*.py"))+[src/"regimes.csv"]:
            shutil.copy2(f, work/f.name)
        filename="GPC_Crossover_Test_reproduction.zip"
        shutil.copy2(src.parent/"history"/filename, path/"history"/filename)
        with ThreadPoolExecutor(max_workers=3) as pool:
            rows=list(pool.map(lambda name:check(work,name),
                            "ab cd e f close stability audit gh j bins comparison".split()))
    print("file status bytes SHA256-regenerated SHA256-frozen")
    for row in rows: print(*row)
    if any(row[1]!="MATCH" for row in rows):
        raise SystemExit("Differences found. Inspect the numerical precision before interpreting.")
if __name__=="__main__":
    main()
