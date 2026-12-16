"""Execute from the unzipped directory. Use --figures to also rebuild chart PDFs."""
from pathlib import Path
import sys, os, subprocess
root=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
scripts=['ledger','crossing','distribution','finite','average','rank','scale']
if '--figures' in sys.argv: scripts.append('plots')
with (root/'results.txt').open('w',encoding='utf-8') as log:
    for script in scripts:
        print('Running',script,flush=True)
        res=subprocess.run([sys.executable,'-B',script+'.py'],cwd=root,env=env,check=True,stdout=subprocess.PIPE,text=True)
        log.write('['+script+']\n'+res.stdout+'\n')
        print(res.stdout,end='')
