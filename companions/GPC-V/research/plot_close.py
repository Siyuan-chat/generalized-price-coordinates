"""Render the two analytic benchmarks and one paired finite state from verify_close."""
from pathlib import Path
import numpy as np
from scipy.special import gamma, hyp1f1
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
from verify_close import d, dynamics, price_map, stationary_mu

pro, fifo = dynamics()  # same seed, same shocks, n=60, both starting at zero
mu = (stationary_mu(4096, 0)+stationary_mu(4096, 1))/2
w = 1-d/mu
r = 65536
chi = .001/r
j = np.arange(1, r//2+1)
wing = np.cumprod((r//2+1-j)/(r//2+j))
weights = np.r_[wing[::-1], 1., wing]
weights /= weights.sum()
S = np.arange(-r, r+1, 2)
k = np.unique(np.rint(2**np.arange(0, 14.1, .5))).astype(int)


def signed(x):
    P = price_map(x)
    return np.array([.5*np.sum(weights*(P(chi*(S+i))-P(chi*(S-i))))
                     for i in k])/np.sqrt(k*chi)


ink, blue, red = '#182A3A', '#006492', '#AC430E'
mpl.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 8.5, 'pdf.fonttype': 42,
                     'text.color': ink, 'axes.edgecolor': ink, 'axes.labelcolor': ink,
                     'xtick.color': ink, 'ytick.color': ink, 'axes.linewidth': .6,
                     'xtick.labelsize': 8.2, 'ytick.labelsize': 8.2})
fig, (a, b) = plt.subplots(1, 2, figsize=(6.25, 2.55))
fig.subplots_adjust(left=.115, right=.988, bottom=.22, top=.85, wspace=.42)
for ax, title in zip((a, b), ['A   Local depth', 'B   Mean signed impact']):
    ax.set_title(title, loc='left', size=9.5, weight='bold', pad=7)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.spines[['top', 'right']].set_visible(False)
    ax.tick_params(length=2.4, width=.6, pad=3)
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_minor_locator(NullLocator())
    ax.grid(color='#DDE4E9', linewidth=.5)
    ax.set_axisbelow(True)

p = np.geomspace(.0001, .05, 20)
z = np.geomspace(k[0]/np.sqrt(r), k[-1]/np.sqrt(r), 320)
H = gamma(.25)/(2**1.25*np.sqrt(np.pi))*np.sqrt(z)*hyp1f1(.25, 1.5, -.5*z**2)
for x, col, sym, depth, impact in [(pro, blue, 'o', p**2, H),
                                    (fifo, red, 's', w*p, np.sqrt(z*chi*np.sqrt(r))/w)]:
    a.plot(p, depth, color=col, lw=1.12)
    b.plot(z, impact, color=col, lw=1.12)
    dots = dict(marker=sym, ls='none', color=col, ms=3.1, mec=col, mfc='white', mew=.85)
    a.plot(p, [np.maximum(v-x, 0.).mean() for v in p], **dots)
    b.plot(k/np.sqrt(r), signed(x), **dots)

a.set(xlabel=r'Price displacement  $p$', ylabel=r'Depth  $D_N(p)$',
      xlim=(.00008, .067), ylim=(3e-9, .063), xticks=[1e-4, 1e-3, 1e-2],
      yticks=[1e-8, 1e-6, 1e-4, 1e-2])
b.set(xlabel=r'Task size  $k/\sqrt{r}$', ylabel=r'$\mathcal{I}_N(q)/\sqrt{q}$',
      xlim=(.0028, 90), ylim=(8e-5, 2.1), xticks=[.01, .1, 1, 10],
      yticks=[1e-4, 1e-3, 1e-2, 1e-1, 1])
a.text(.00012, .0011, r'FIFO   $wp$', color=red)
a.text(.002, 2.6e-7, r'Pro rata   $p^2$', color=blue)
b.text(.005, .32, 'Pro rata', color=blue)
b.text(.43, .00068, 'FIFO', color=red)
fig.savefig(Path(__file__).with_name('priority.pdf'),
            metadata={'Title': 'Local depth and mean signed impact', 'CreationDate': None})
