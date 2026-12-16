"""Partial identification from coarse Taiwan moments and a blinded unit auction check.
No order data are redistributed. Pass the pinned Data.csv path or use --fetch.
"""
from pathlib import Path
from collections import defaultdict,Counter
import csv, hashlib, io, sys, urllib.request
from fractions import Fraction as F
from statistics import median

BASE=Path(__file__).resolve().parent
URL="https://raw.githubusercontent.com/asikist/inverse_experimental_markets/e0eb05779abf52efcbfe95bf85b5c1bd32efcf69/data/Data.csv"
SHA="f3a21632e05f289b84c3e3e0cf21fbbb36dfa58a0e65632bf75638d504be040a"
def write(name,headers,rows):
    with (BASE/name).open('w',encoding='utf-8',newline='') as out:
        w=csv.writer(out)
        w.writerow(headers.split())
        w.writerows(rows)

def taiwan():
    # Tseng (2014), Taiwan Economic Review 42(4), table 2 sections 2 and 4.
    rows=[]
    for investor,T,S in [('retail',62256,56886),('institution',39107,44505)]:
        t,s=F(T,100000),F(S,100000)
        for rounding in (0,1):
            eps=F(rounding,200000)
            lo=max(0,t-eps+s-eps-1); hi=min(t+eps,s+eps)
            low=max(0,1-(1-t+eps)/(s-eps))
            high=min(1,(t+eps)/(s-eps))
            for ta,sa,x,tar in [(t-eps,s-eps,lo,low),(t+eps,s-eps,min(t+eps,s-eps),high)]:
                p=(x,ta-x,sa-x,1-ta-sa+x)
                assert min(p)>=0 and sum(p)==1 and x/sa==tar
            rows.append([investor,rounding,*map(float,(t,s,lo,hi,low,high))])
    write('taiwan.csv','group rounding T S lower_both upper_both lower_T_given_S upper_T_given_S',rows)
    print('Taiwan using two means:',rows)

def load(raw):
    assert hashlib.sha256(raw).hexdigest()==SHA, 'Data.csv does not match the locked revision'
    all_sellers=set()
    manual=defaultdict(list); values=defaultdict(set); status=Counter()
    rows=list(csv.DictReader(io.StringIO(raw.decode())))
    for r in rows:
        if r['side']!='Seller':continue
        key=r['treatment'],int(r['game']),int(r['round']),int(r['id'])
        all_sellers.add(key)
        if r['type']!='Manual':continue
        status[r['status']]+=1
        manual[key].append((int(r['time']),int(r['bid'])))
        values[key].add(int(r['valuation']))
    assert all(len(x)==1 for x in values.values())
    valid={}
    ties=0
    for key,items in manual.items():
        t=min(x[0] for x in items)
        first=[a for tt,a in items if tt==t]
        if len(first)>1:
            ties+=1
            continue
        valid[key]=(first[0],min(a for _,a in items))
    print('Rows, market count, seller-rounds, manual records, manual seller-rounds, tied, kept:',
          len(rows),len(set(k[:2] for k in valid)),len(all_sellers),sum(status.values()),len(manual),ties,len(valid))
    print(status)
    assert (len(rows),len(all_sellers),len(manual),ties,len(valid))==(86386,9495,9211,30,9181)
    return valid, {k:next(iter(x)) for k,x in values.items()}

def seats(summaries,grid):
    """No valuation supplied: four named baseline design cells only."""
    from itertools import combinations
    prices=list(range(73,119,5))
    sessions=defaultdict(list)
    for (tag,g,i),row in summaries.items():
        sessions[tag,g].append(row)
    assert len(sessions)==19
    bounds={}
    for stage in range(4):
        for key,rows in sessions.items():
            n=len(rows)
            caps=sorted(row[stage-1] if stage else 99999 for row in rows)
            B=[sum(p<=a for p in prices) for a in caps]
            assert all(j<=b for j,b in enumerate(B,1))
            right=[len(prices)+1]
            for b in reversed(B):right.append(min(b,right[-1]-1))
            high=[prices[j-1] for j in reversed(right[1:])]
            low=prices[:n]
            # Independently check by enumerating every feasible price subset.
            possible=[r for r in combinations(prices,n) if all(p<=a for p,a in zip(r,caps))]
            assert tuple(low) in possible and tuple(high) in possible
            assert all(all(lo<=z<=hi for lo,z,hi in zip(low,r,high)) for r in possible)
            for p in grid:
                bounds[stage,key,p]=(sum(v<=p for v in high),sum(v<=p for v in low))
    return bounds

def reveal_seats(bounds,allp,grid):
    groups=defaultdict(list)
    for (t,g,i),price in allp.items():groups[t,g].append(price)
    assert all(len(set(x))==len(x) and set(x)<=set(range(73,119,5)) for x in groups.values())
    table=[]
    for p in grid:
        for step,stage in enumerate(['seats','first','first_round_low','all_rounds_low']):
            lo=hi=t=point=0
            for k,row in groups.items():
                l,h=bounds[step,k,p]
                y=sum(v<=p for v in row)
                assert l<=y<=h
                lo+=l;hi+=h;t+=y;point+=int(l==h)
            table.append([p,stage,len(groups),len(allp),lo,hi,t,point])
            if p==100:print('Seat test',table[-1])
    write('seats.csv','p information markets sellers lower upper truth point_markets',table)

def audit(valid,values):
    # Prices-only summaries first. Restrict panel by literal treatment names.
    panel=defaultdict(list)
    for key,(a,b) in valid.items():
        t,g,r,i=key
        if t in {'BB','Full','Other','Same'}:panel[t,g,i].append((r,a,b))
    summaries={}
    for k,history in panel.items():
        _,a,b=min(history)
        summaries[k]=(a,b,min(item[2] for item in history))
    grid=(75,80,85,90,95,100,105,110,115,120)
    def lower(d):
        return {p:[sum(v[i]<=p for v in d.values()) for i in range(len(next(iter(d.values()))))] for p in grid}
    l1,l2=lower(valid),lower(summaries)
    bounds=seats(summaries,grid)
    # Reveal the withheld valuations only now. No imputation for Auto-only or tied rows.
    out=[]
    for label,flt in [('all',lambda t:True)]+[(tag,lambda t,s=tag:t.startswith(s)) for tag in ('BB','Full','Other','Same')]:
        ids=[k for k in valid if flt(k[0])]
        gap=[valid[k][0]-values[k] for k in ids]
        low=[valid[k][1]-values[k] for k in ids]
        out.append([label,len(ids),len(set(k[:2] for k in ids)),sum(x<0 for x in gap),gap.count(0),
                    sum(x>0 for x in gap),median(gap),low.count(0),median(low),sum(l<g for l,g in zip(low,gap))])
        assert min(low)>=0
    write('lab_summary.csv','prefix n market_count first_lt first_eq first_gt median_first_gap min_eq median_min_gap lowered',out)
    print(out)
    assert out[0][3:]==[0,165,9016,22,481,14,5155]
    allp={}
    for (t,g,i),history in panel.items():
        vs={values[t,g,r,i] for r,_,_ in history}
        assert len(vs)==1
        allp[t,g,i]=next(iter(vs))
    reveal_seats(bounds,allp,grid)
    rows=[]
    for p in grid:
        truth=sum(values[k]<=p for k in valid)
        truth2=sum(v<=p for v in allp.values())
        assert l1[p][-1]<=truth and l2[p][-1]<=truth2
        rows.append([p,len(valid),*l1[p],truth,len(allp),*l2[p],truth2])
    write('lab_bounds.csv','p N first_lb min_lb truth panel_N panel_first_lb panel_round_lb panel_all_lb panel_truth',rows)
    print('Panel sale rounds, unique treatment/game/id, starting in round 1:',
          sum(map(len,panel.values())),len(panel),sum(min(h)[0]==1 for h in panel.values()))
    print('100:',rows[5])
    assert rows[5]==[100,9181,2071,2981,6409,143,48,66,75,94]

def main():
    taiwan()
    if len(sys.argv)<2:
        print('Use python3 evidence.py /path/to/Data.csv or python3 evidence.py --fetch for the blinded check.')
        return
    raw=urllib.request.urlopen(URL,timeout=100).read() if sys.argv[1]=='--fetch' else Path(sys.argv[1]).read_bytes()
    audit(*load(raw))

if __name__=='__main__':main()
