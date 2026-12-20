"""Compare independently generated data to numbers in the frozen TeX."""
import csv
import json
import re
from pathlib import Path
import numpy as np

def check(n, case, log, out):
    tex=(Path(__file__).resolve().parents[1]/'papers'/n/'paper.tex').read_text()
    if case=='figure_data':
        data=json.loads((out/'figure_data.json').read_text())
        curves=[data['face'], *[np.array(data['gap'])[:,[0,i]] for i in (2,1)],
                data['duopoly']['data'], *[data['regular'][i]['data'] for i in ('3','4')]]
        plots=[]
        for group in re.findall(r'coordinates\s*\{([^{}]+)\}',tex):
            pairs=re.findall(r'\(([-.\de+]+),([-.\de+]+)\)',group)
            if len(pairs)>3:
                plots.append(np.array(pairs,float))
        for curve in curves:
            assert any(p.shape==np.shape(curve) and np.allclose(p,curve,atol=1e-13,rtol=6e-8)
                       for p in plots), str(curve[0])
    if case=='check_cross_impact':
        cols=json.loads(log)['price_space']
        lines=[l.replace('$','').rstrip(chr(92)).split(' & ') for l in tex.splitlines()
               if l.startswith(('0.01000 &','0.00500 &','0.00250 &','0.00125 &','Limit &'))]
        assert len(lines)==5
        for i,line in enumerate(lines):
            if i<4:
                assert all(float(line[0])==col['scaled_costs'][i][0] for col in cols)
            vals=[c['limit'] if i==4 else c['scaled_costs'][i][1] for c in cols]
            np.testing.assert_allclose(vals,list(map(float,line[1:])),rtol=0,atol=5.1e-6)
    if case in ('figure','region'):
        header,*rows=log.strip().splitlines()
        assert header=={'figure':'gap small critical large','region':'fraction x3 y3 x4 y4'}[case]
        table=tex.split(header+'\n',1)[1].split('}',1)[0].strip().splitlines()
        assert len(rows)==len(table)==(91 if case=='figure' else 25)
        np.testing.assert_allclose(np.loadtxt(rows),np.loadtxt(table),rtol=0,
                                   atol=1e-7 if case=='figure' else 1e-8)
    if case=='gpc_execution_checks':
        turn,h=map(float,re.search(r'turning point ([.\d]+), h_max ([.\d]+)',log).groups())
        assert f'({turn:.9f},{h:.6f})' in tex
        ledger=list(csv.DictReader((out/'fills.csv').read_text().splitlines()))
        assert len({r['path'] for r in ledger})==3
        for row in ledger:
            p,x,c,e,L,s=map(float,[row[k] for k in ('price','inventory','net_cash','equity','limit','margin_slack')])
            assert abs(c+p*x-e)<1e-9 and abs(L*e-p*x-s)<1e-9
