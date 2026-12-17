"""Regenerate Figures 2, 5 and 6 from the archived experiments and model formulas.

Figures 1, 3 and 4 use the analytic formulas and event timing in TeX.

Run 'python3 make_figures.py --check' in the directory containing research/. Requires
NumPy, SciPy and Matplotlib (imported by the original transition routines).
No rendering or external data files are needed when compiling the manuscript.
"""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

import numpy as np
from scipy.special import gamma, hyp1f1


def load_module(path):
    spec = spec_from_file_location(path.stem, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def path_points(x, y, *, tol=None, logy=True):
    """Keep all markers. Thin analytic curves to a fixed screen-space error.

    Error is measured vertically in log10 units or in elasticity units, at
    every original mesh point. The final segments are straight in axis space.
    """
    x, y = np.asarray(x), np.asarray(y)
    assert np.all(np.diff(x) > 0) and np.all(x > 0) and np.all(y > 0)
    if tol is not None:
        a, b = np.log10(x), np.log10(y) if logy else y
        keep = {0, len(x) - 1}
        todo = [(0, len(x) - 1)]
        while todo:
            i, j = todo.pop()
            if j <= i + 1:
                continue
            z = slice(i+1, j)
            chord = b[i] + (b[j]-b[i]) * (a[z]-a[i]) / (a[j]-a[i])
            err = np.abs(b[z] - chord)
            k = i + 1 + np.argmax(err)
            if err.max() > tol:
                keep.add(k)
                todo.extend([(i, k), (k, j)])
        ix = sorted(keep)
        assert np.max(np.abs(np.interp(a, a[ix], b[ix]) - b)) <= tol
        x, y = x[ix], y[ix]
    pts = [f'({u:.8g},{v:.8g})' for u, v in zip(x, y)]
    return '\n  '.join(' '.join(pts[i:i+4]) for i in range(0, len(pts), 4))


def priority(close):
    """Use the same paired states, exact binomial weights and grid as plot_close."""
    pro, fifo = close.dynamics()
    assert close.N == 65536 and close.burn + close.keep == 60
    mu = (close.stationary_mu(4096, 0) + close.stationary_mu(4096, 1)) / 2
    w = 1 - close.d / mu
    p = np.geomspace(.0001, .05, 20)
    r = 65536
    chi = .001 / r
    j = np.arange(1, r//2 + 1)
    wing = np.cumprod((r//2 + 1 - j) / (r//2 + j))
    weights = np.r_[wing[::-1], 1., wing]
    weights /= weights.sum()
    s = np.arange(-r, r+1, 2)
    k = np.unique(np.rint(2**np.arange(0, 14.1, .5))).astype(int)
    z = np.geomspace(k[0]/np.sqrt(r), k[-1]/np.sqrt(r), 320)
    root = gamma(.25) / (2**1.25*np.sqrt(np.pi))
    h = root * np.sqrt(z) * hyp1f1(.25, 1.5, -.5*z**2)

    def signed(state):
        price = close.price_map(state)
        return np.array([.5 * np.sum(weights * (price(chi*(s+i)) - price(chi*(s-i))))
                         for i in k]) / np.sqrt(k*chi)

    result = PRIORITY
    for name, state, depth, impact in [
            ('pro', pro, p**2, h), ('fifo', fifo, w*p, np.sqrt(z*chi*np.sqrt(r))/w)]:
        observed = [np.maximum(v-state, 0.).mean() for v in p]
        for key, data in [
                ('depth', path_points(p, depth, tol=.001)),
                ('impact', path_points(z, impact, tol=.001)),
                ('obsdepth', path_points(p, observed)),
                ('obsimpact', path_points(k/np.sqrt(r), signed(state)))]:
            result = result.replace(f'@{name}_{key}@', data)
    return result


def stability(stable):
    """Resolve both tails and include the risk-floor boundary exactly."""
    x = np.unique(np.r_[np.geomspace(1e-5, 1e5, 2500), 1.])
    e = np.geomspace(1e-6, .01, 550)
    result = STABILITY
    for j in (1, 2, 3):
        v, depth = stable.transition(x, j)
        q = depth / stable.transition(1., j)[1]
        elasticity = depth / (v*x)
        # Clip in the coordinates of the semilogarithmic axis before thinning.
        u = np.r_[1.e-5, q[(q > 1.e-5) & (q < 1.e5)], 1.e5]
        f = np.interp(np.log(u), np.log(q), elasticity)
        count = 1.e6 * stable.reference(e, j)[2]
        result = result.replace(f'@curve{j}@', path_points(u, f, tol=.00018, logy=False))
        result = result.replace(f'@count{j}@', path_points(e, count, tol=.001))
    return result


STABILITY = r"""\begin{figure}[htbp]
\centering
\definecolor{gpcburnt}{HTML}{A54212}
\definecolor{gpctea}{HTML}{00725D}
\tikzset{resetcurve/.style={gpcburnt,line width=1pt},
  penaltycurve/.style={deepblue,line width=1.1pt,dash pattern=on 4pt off 1.7pt},
  floorcurve/.style={gpctea,line width=1.15pt,line cap=round,dash pattern=on .8pt off 2pt}}
\pgfplotsset{transitionplot/.style={paperplot,scale only axis,width=.358\linewidth,
  height=3.95cm,minor tick style={draw=none},major grid style={black!11,thin},
  ymajorgrids=true,xticklabel style={font=\footnotesize}}}
\begin{tikzpicture}[baseline=(current axis.south)]
\begin{axis}[transitionplot,xmode=log,title={(a) Local impact elasticity},
  xlabel={Order size \(q/q_*\)},ylabel={\(D_e(p)/(pH_e(p))\)},
  xmin=1e-5,xmax=1e5,ymin=.30,ymax=.70,
  xtick={1e-4,1e-2,1,1e2,1e4},xticklabels={$10^{-4}$,$10^{-2}$,$1$,$10^2$,$10^4$},
  ytick={.33333333,.5,.66666667},yticklabels={$1/3$,$1/2$,$2/3$}]
\draw[black!40,thin] (axis cs:1,.30) -- (axis cs:1,.70);
\addplot[resetcurve,no marks] coordinates {
  @curve1@};
\addplot[penaltycurve,no marks] coordinates {
  @curve2@};
\addplot[floorcurve,no marks] coordinates {
  @curve3@};
\end{axis}
\end{tikzpicture}\hfill
\begin{tikzpicture}[baseline=(current axis.south)]
\begin{axis}[transitionplot,xmode=log,title={(b) Active accounts at transition},
  xlabel={Perturbation size \(e\)},ylabel={\(NH_e(p_*)\)},ymode=log,
  xmin=1e-6,xmax=1e-2,ymin=1e-5,ymax=1e6,
  xtick={1e-6,1e-5,1e-4,1e-3,1e-2},ytick={1e-4,1e-2,1,1e2,1e4,1e6},
  yticklabels={$10^{-4}$,$10^{-2}$,$1$,$10^2$,$10^4$,$10^6$}]
\fill[black,opacity=.045] (axis cs:1e-6,1e-5) rectangle (axis cs:1e-2,1);
\draw[black!40,thin] (axis cs:1e-6,1) -- (axis cs:1e-2,1);
\addplot[resetcurve,no marks] coordinates {
  @count1@};
\addplot[penaltycurve,no marks] coordinates {
  @count2@};
\addplot[floorcurve,no marks] coordinates {
  @count3@};
\node[font=\scriptsize,align=center] at (axis cs:.0009,.0007)
  {Fewer than one\\in expectation};
\end{axis}
\end{tikzpicture}\par\smallskip
{\footnotesize
\tikz[baseline=-.5ex]\draw[resetcurve] (0,0)--(.63,0);\enspace Full reset\qquad
\tikz[baseline=-.5ex]\draw[penaltycurve] (0,0)--(.63,0);\enspace Quadratic penalty\qquad
\tikz[baseline=-.5ex]\draw[floorcurve] (0,0)--(.63,0);\enspace Risk floor\par}
\caption{Three perturbations of the square-root law. Panel (a) shows the limiting elasticity at fixed \(q/q_*\) as \(e\downarrow0\). Panel (b) gives the expected number of active accounts at \(p_*\) for \(N=10^6\) and \(\eta=0.05\).}\label{fig:stability}
\end{figure}
"""

PRIORITY = r"""\begin{figure}[htbp]
\centering
\definecolor{gpcburnt}{HTML}{A54212}
\pgfplotsset{pairedplot/.style={paperplot,scale only axis,width=.37\linewidth,
  height=3.95cm,minor tick style={draw=none},
  major grid style={black!11,thin},ymajorgrids=true},
  promarks/.style={only marks,deepblue,mark=*,mark size=1.55pt,
    mark options={fill=white,line width=.7pt}},
  fifomarks/.style={only marks,gpcburnt,mark=square*,mark size=1.32pt,
    mark options={fill=white,line width=.7pt}}}
\begin{tikzpicture}[baseline=(current axis.south)]
\begin{axis}[pairedplot,xmode=log,ymode=log,title={(a) Local depth},
  xlabel={Price displacement \(p\)},ylabel={\(D_N(p)\)},
  xmin=8e-5,xmax=.067,ymin=3e-9,ymax=.063,
  xtick={1e-4,1e-3,1e-2},ytick={1e-8,1e-6,1e-4,1e-2}]
\addplot[deepblue,thick,no marks] coordinates {
  @pro_depth@};
\addplot[gpcburnt,thick,no marks] coordinates {
  @fifo_depth@};
\addplot[promarks] coordinates {
  @pro_obsdepth@};
\addplot[fifomarks] coordinates {
  @fifo_obsdepth@};
\node[gpcburnt,font=\footnotesize,anchor=west] at (axis cs:.000105,.0035) {FIFO \(wp\)};
\node[deepblue,font=\footnotesize,anchor=west] at (axis cs:.002,2.6e-7) {Pro rata \(p^2\)};
\end{axis}
\end{tikzpicture}\hfill
\begin{tikzpicture}[baseline=(current axis.south)]
\begin{axis}[pairedplot,xmode=log,ymode=log,title={(b) Mean signed impact},
  xlabel={Task size \(z=k/\sqrt r\)},ylabel={\(J_N(q,\sigma)/\sqrt q\)},
  xmin=.0028,xmax=90,ymin=8e-5,ymax=2.1,
  xtick={1e-2,1e-1,1,10},xticklabels={$10^{-2}$,$10^{-1}$,$1$,$10$},
  ytick={1e-4,1e-3,1e-2,1e-1,1},yticklabels={$10^{-4}$,$10^{-3}$,$10^{-2}$,$10^{-1}$,$1$}]
\addplot[deepblue,thick,no marks] coordinates {
  @pro_impact@};
\addplot[gpcburnt,thick,no marks] coordinates {
  @fifo_impact@};
\addplot[promarks] coordinates {
  @pro_obsimpact@};
\addplot[fifomarks] coordinates {
  @fifo_obsimpact@};
\node[deepblue,font=\footnotesize,anchor=west] at (axis cs:.004,.5) {Pro rata};
\node[gpcburnt,font=\footnotesize,anchor=west] at (axis cs:.46,.00065) {FIFO};
\end{axis}
\end{tikzpicture}
\caption{Pro rata (circles) and fixed FIFO (squares) use the same \(65{,}536\) accounts, 60 rounds of common shocks and zero initial shortage. In (a) the lines show \(p^2\) and \(wp\). In (b) the points average over the exact binomial background with \(r=65{,}536\), \(\chi=10^{-3}/r\) and \(1\le k\le16{,}384\). The model lines show \(F_{1/2}(z)/\sqrt z\) for pro rata and \(\sqrt q/w\) for FIFO.}\label{fig:compare}
\end{figure}
"""


def profiles(_):
    """Normalize q by sigma and y by K sigma^delta. Match the endpoint prices."""
    root = gamma(.25) / (2**1.25*np.sqrt(np.pi))
    def average(x):
        return root*x*hyp1f1(.25, 1.5, -.5*x**2)
    def coords(x,y):
        xy = [f'({a:.8g},{b:.8g})' for a,b in zip(x,y)]
        return '\n  '.join(' '.join(xy[i:i+4]) for i in range(0,len(xy),4))

    q = np.arange(0., 6.01, .0625)
    marks = np.array([.25, 4.])
    match = average(marks)
    d1, d2 = np.linalg.solve(np.column_stack([match, match**2]), marks)
    f = average(q)
    y = 2*q/(d1+np.sqrt(d1*d1+4*d2*q))
    assert d1 > 0 and d2 > 0
    assert np.allclose(y[[4,64]],match)
    assert np.all(f[5:64] > y[5:64]) and np.all(f[65:] < y[65:])
    ratio = np.r_[1/root,q[1:]/f[1:]]
    assert np.all(np.diff(np.diff(ratio)/np.diff(f)) > 0)
    values = {'gauss':coords(q,f),'mixed':coords(q,y),'marks':coords(marks,match),
              'curve':coords(f,ratio),'chord':coords([0,2.5],[d1,d1+2.5*d2]),
              'chordmarks':coords(match,marks/match)}
    result = PROFILES
    for k,v in values.items():
        result = result.replace('@'+k+'@',v)
    return result


PROFILES = r"""\begin{figure}[htbp]
\centering
\pgfplotsset{twosizes/.style={paperplot,scale only axis,width=.37\linewidth,
  height=3.85cm,major grid style={black!10},ymajorgrids=true}}
\tikzset{flowavg/.style={deepblue,very thick,no marks},
 volmix/.style={rust,thick,dashed,no marks},
 matched/.style={only marks,mark=*,mark size=2pt,mark options={fill=white,draw=black,line width=.85pt}}}
\begin{tikzpicture}[baseline=(current axis.south)]
\begin{axis}[twosizes,title={(a) Two matched orders},xlabel={Size \(q\)},
 ylabel={Impact \(y\)},xmin=0,xmax=6.35,ymin=0,ymax=2.86,
 xtick={0,1,2,3,4,5,6},ytick={0,1,2},
 legend style={at={(.015,.985)},anchor=north west,font=\scriptsize,draw=none,fill=none}]
\addplot[flowavg] coordinates {
  @gauss@};
\addlegendentry{Background orders}
\addplot[volmix] coordinates {
  @mixed@};
\addlegendentry{Two supply terms}
\addplot[matched] coordinates {
  @marks@};
\end{axis}
\end{tikzpicture}\hfill
\begin{tikzpicture}[baseline=(current axis.south)]
\begin{axis}[twosizes,title={(b) Supply per unit of impact},
 xlabel={Impact \(y\)},ylabel={\(q/y\)},
 xmin=0,xmax=2.6,ymin=.96,ymax=2.62,
 xtick={0,.5,1,1.5,2,2.5},ytick={1,1.5,2,2.5}]
\addplot[flowavg] coordinates {
  @curve@};
\addplot[volmix] coordinates {
  @chord@};
\addplot[matched] coordinates {
  @chordmarks@};
\end{axis}
\end{tikzpicture}
\caption{Separating two transitions to a square root. The circles
match $F_{1/2}(q)$ and the inverse of $q=d_1y+d_2y^2$ at
$q=1/4$ and $4$ in normalized units. At $q=2$, averaging predicts
$1.344$ and the two supply terms give $1.214$. In price coordinates
the averaged response gives a strictly convex curve through the
two circles.}\label{fig:shape}
\end{figure}
"""



if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--research', type=Path, default=Path('research'))
    parser.add_argument('--out', type=Path, default=Path('.'))
    parser.add_argument('--check', action='store_true',
                        help='compare all three figures with the paper without writing files')
    args = parser.parse_args()
    if args.check:
        paper = (Path(__file__).resolve().parent / 'GPC_V_Price_Impact.tex').read_text(encoding='utf-8')
    sys.dont_write_bytecode = True
    if not args.check:
        args.out.mkdir(parents=True, exist_ok=True)
    for name, func, src in [('stability', stability, 'plot_stability.py'),
                            ('priority', priority, 'verify_close.py'),
                            ('profiles', profiles, None)]:
        tex = func(load_module(args.research / src) if src else None)
        assert '@' not in tex and '\0' not in tex
        if args.check:
            if paper.count(tex.strip()) != 1:
                raise SystemExit(f'{name} does not match the embedded figure')
            print(f'{name} matches the embedded figure')
        else:
            (args.out / (name + '.tex')).write_text(tex, encoding='utf-8')
