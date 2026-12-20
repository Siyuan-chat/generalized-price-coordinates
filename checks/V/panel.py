"""Seller-level check for Note 09. Raw third-party records stay outside Git."""
from pathlib import Path
import csv, io, hashlib, math, statistics, sys
from collections import defaultdict

SHA = "f3a21632e05f289b84c3e3e0cf21fbbb36dfa58a0e65632bf75638d504be040a"
def panel(filename):
    data = Path(filename).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("Expected the exact Data.csv described in phase5/README.md")
    bids, truth = defaultdict(list), defaultdict(set)
    for r in csv.DictReader(io.StringIO(data.decode())):
        if r['side'] != 'Seller' or r['type'] != 'Manual':
            continue
        if r['treatment'] not in {'BB', 'Full', 'Other', 'Same'}:
            continue
        k = r['treatment'], int(r['game']), int(r['id'])
        bids[k].append((int(r['round']), int(r['bid'])))
        truth[k].add(int(r['valuation']))
    assert all(len(v)==1 for v in truth.values())
    return bids, {k: next(iter(v)) for k,v in truth.items()}

def check(path):
    bids, y = panel(path)
    start = {k for k,l in bids.items() if min(t for t,_ in l)==1}
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow('cohort rounds markets sellers exact within1 within5 median_gap true_le100 upper_bid_le100 loomo_hit loomo_width_median'.split())
    for n in (1,2,3,5,8,10):
        for name, cohort in [('round1',start),('available',set(bids))]:
            u = {k:min(p for t,p in bids[k] if t<=n) for k in sorted(cohort) if any(t<=n for t,p in bids[k])}
            gaps = {k:v-y[k] for k,v in u.items()}
            assert min(gaps.values())>=0
            # One-sided calibration outside the entire held-out market.
            # The price grid is fixed by the baseline design.
            widths, hit = [],0
            for market in sorted({k[:2] for k in u}):
                train = sorted(v for k,v in gaps.items() if k[:2]!=market)
                radius = train[math.ceil(.9*len(train))-1]
                for k,upper in u.items():
                    if k[:2]!=market:
                        continue
                    lo,hi = max(73,upper-radius),min(118,upper)
                    hit += int(lo <= y[k] <= hi)
                    widths.append(max(0,hi-lo))
            out.writerow([name,n,len({k[:2] for k in u}),len(u),
                *[sum(g<=a for g in gaps.values()) for a in (0,1,5)],
                statistics.median(gaps.values()),sum(y[k]<=100 for k in u),
                sum(a<=100 for a in u.values()),hit,statistics.median(widths)])
if __name__=='__main__':
    check(sys.argv[1])
