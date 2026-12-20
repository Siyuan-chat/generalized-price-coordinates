"""Run each paper in fresh isolation. Retain evidence from failures. 逐篇独立复验，保留失败记录。"""
import argparse, csv, json, math, os, subprocess, sys, tempfile, time
from pathlib import Path
from importlib.metadata import version

import printed
HERE = Path(__file__).resolve().parent
CASES = {
    'I': ['run', 'check_refinements', 'figure_data'],
    'II': ['check_cross_impact'],
    'III': ['check_equilibrium','check_many_buyers','check_capacity','check_boundary','check_entry_blocks','figure','region'],
    'IV': ['gpc_execution_checks'],
    'V': ['verify_close','verify_stability','verify_ab','verify_cd','verify_e','verify_f',
          'verify_audit','verify','compare_e','compare_impact','plot_close','plot_stability','verify_gh'],
}
OPTIONS = {'run':['--output','.'], 'figure_data':['--output','figure_data.json'],
           'check_refinements':['--output','refinements.json'], 'gpc_execution_checks':['--ledger','fills.csv']}
TABLES = {'verify':'execution.csv','compare_impact':'impact-comparison.csv','panel':'panel.csv'}

def compare(rows, expected):
    assert len(rows)==len(expected)>1
    for i,(a,b) in enumerate(zip(rows,expected)):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            if x != y:
                assert i and ('.' in y or 'e-' in y), (i,x,y)
                assert math.isclose(float(x),float(y),rel_tol=2e-8,abs_tol=1.1e-6), (i,x,y)

def validate(n,case,log,out):
    printed.check(n,case,log,out)
    if case in ("figure","region"):
        return
    if case in TABLES:
        rows = list(csv.reader(log.splitlines()))
        compare(rows,list(csv.reader((HERE/n/TABLES[case]).read_text().splitlines())))
        if case=='compare_impact':
            tex=(HERE.parent/'papers/V/paper.tex').read_text()
            for start in [1,7,10]:
                row=rows[start:start+3]
                expected_row=' & '.join([row[0][2]]+[format(float(r[5]),'.4f') for r in row])
                assert expected_row in tex, expected_row
    if case=='verify_close':
        line=next(l for l in log.splitlines() if l.startswith('mu_grid'))
        assert [f'{float(x):.6f}' for x in line.split()[1:3]]==['0.123276','0.123427']
    if case=='run':
        assert json.loads((out/'checks.json').read_text())['status']=='PASS'
        assert len(list(out.glob('*.csv')))==7
    if case=='gpc_execution_checks':
        assert len((out/'fills.csv').read_text().splitlines())>1
    if case in ('plot_close','plot_stability'):
        pdf=out/('priority.pdf' if case=='plot_close' else 'stability.pdf')
        assert pdf.read_bytes().startswith(b'%PDF-') and pdf.stat().st_size>5000
    if n in ('II','III') or case=='revision':
        assert json.loads(log,parse_constant=reject)
    if case in ('run','check_refinements','figure_data'):
        filename={'run':'checks','check_refinements':'refinements','figure_data':'figure_data'}[case]
        assert json.loads((out/(filename+'.json')).read_text(),parse_constant=reject)
    if case=='compare_e':
        assert len((out/'bins-e.csv').read_text().splitlines())==21

def reject(value):
    raise ValueError('Non-finite number '+value)

def output_name(n,case):
    if case in ('figure','region'):
        return case+'.txt'
    extension='.json' if n in ('II','III') or case=='revision' else '.log'
    return TABLES.get(case,case+extension)

def main():
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        sys.exit('Enable assertions. Remove -O and PYTHONOPTIMIZE.')
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--paper',choices=CASES,help='Choose one paper / 指定单篇论文')
    group.add_argument('--all',action='store_true',help='Run all five papers / 复验全部五篇论文')
    parser.add_argument('--panel',type=Path,help='additional archived Note 09 check with original Data.csv / 指定原始数据以增加历史面板复验')
    parser.add_argument('--output',type=Path,default=HERE.parent/'results',help='Evidence directory / 证据输出目录')
    args=parser.parse_args()
    if args.panel and args.paper not in ('V',None):
        parser.error('--panel requires V or all papers / 仅第五篇或全部复验可用此参数')
    args.output.mkdir(exist_ok=True,parents=True)
    root=Path(tempfile.mkdtemp(prefix='gpc-',dir=args.output)).resolve()
    print('Evidence:',root,flush=True)
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
             VECLIB_MAXIMUM_THREADS='1',MPLCONFIGDIR=str(root/'.mpl'),MPLBACKEND='Agg',PYTHONHASHSEED='0')
    report={'python':sys.version,'packages':{p:version(p) for p in ('numpy','scipy','sympy','mpmath','matplotlib')},
            'papers':{},'status':'RUNNING'}
    for n in ([args.paper] if args.paper else CASES):
        out=root/n
        out.mkdir()
        records=report['papers'][n]=[]
        for case in CASES[n]+(['revision'] if n!='V' else (['panel'] if args.panel else [])):
            cmd=[sys.executable,'-B',HERE/n/(case+'.py'),*OPTIONS.get(case,[])]
            if case in ("figure","region"):
                cmd=[sys.executable,"-B",HERE/n/"check_many_buyers.py","--"+case]
            if case=='revision':
                cmd=[sys.executable,'-B',HERE/'revision.py',n]
            if case=='panel':
                cmd.append(args.panel.resolve())
            start=time.monotonic()
            record={'name':case,'status':'FAIL'}
            records.append(record)
            try:
                proc=subprocess.run(cmd,cwd=out,env=env,text=True,capture_output=True,timeout=1200)
                file=out/output_name(n,case)
                file.write_text(proc.stdout)
                if proc.stderr:
                    (out/(case+'.stderr')).write_text(proc.stderr)
                if proc.returncode:
                    raise RuntimeError(proc.stderr[-1100:] or proc.stdout[-500:] or proc.returncode)
                validate(n,case,proc.stdout,out)
                record['status']='PASS'
            except Exception as exc:
                import traceback
                (out/(case+'.failure.txt')).write_text(traceback.format_exc())
                record['error']=repr(exc)
            record['seconds']=round(time.monotonic()-start,2)
            print(n,case,record['status'],record['seconds'],record.get('error',''),flush=True)
            (root/'summary.json').write_text(json.dumps(report,indent=2))
    ok=all(r['status']=='PASS' for group in report['papers'].values() for r in group)
    report['status']='PASS' if ok else 'FAIL'
    (root/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    return int(not ok)

if __name__=='__main__':
    sys.exit(main())
