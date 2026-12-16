"""Recreate all CSVs in a temporary folder and compare to the archived tables."""
import argparse
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

root = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
source = parser.add_mutually_exclusive_group()
source.add_argument("--data", type=pathlib.Path, help="local pinned Data.csv for the optional auction check")
source.add_argument("--fetch", action="store_true", help="download and hash-check the pinned public auction data")
args = parser.parse_args()
data = ["--fetch"] if args.fetch else [str(args.data.resolve())] if args.data else []
tasks = [("audit.py", []), ("rechecks/p4/check.py", []), ("rechecks/p5/bounds.py", []),
         ("rechecks/p5/evidence.py", data), ("rechecks/p6/check.py", [])]
with tempfile.TemporaryDirectory() as temp:
    run = pathlib.Path(temp)
    for path, options in tasks:
        script = run / path
        script.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / path, script)
        subprocess.run([sys.executable, "-B", str(script), *options], cwd=script.parent, check=True,
                       env={**os.environ, "OPENBLAS_NUM_THREADS": "1", "PYTHONOPTIMIZE": "0"})
    outputs = sorted(p.relative_to(run) for p in run.rglob("*.csv"))
    expected = {p.relative_to(root) for p in root.rglob("*.csv")}
    if not data:
        expected -= {pathlib.Path("rechecks/p5") / f for f in ("lab_bounds.csv","lab_summary.csv","seats.csv")}
        print("Skipped three auction tables. Use --data or --fetch to include them.")
    if set(outputs) != expected:
        raise RuntimeError(f"CSV names differ: {set(outputs) ^ expected}")
    for name in outputs:
        if (root/name).read_bytes() != (run/name).read_bytes():
            raise RuntimeError(f"CSV differs: {name}")
    print(f"Verified {len(outputs)} CSV files byte for byte.")
