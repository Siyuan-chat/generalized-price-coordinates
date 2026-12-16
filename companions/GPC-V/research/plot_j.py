"""Two scale comparisons for GPC V, Theorem J. Run with Python 3 and verify_j.py."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np
from verify_j import solve, QMAX

INK, MUTED, GRID = "#142D40", "#486171", "#D5E0E3"
COLORS = [INK, "#5053A2", "#637888", "#AD4825", "#00736F"]


def exponent(i, x):
    """Secant of log premium against log quantity, at p and 4p."""
    _, _, p, D, power, _ = solve(i, 60001)
    if i == 2:
        assert x[0] >= 1.e-7  # Avoid subtracting two nearly equal positive-part areas.
    assert x[0] >= p[1] and x[-1] * 4 < p[-1]
    q, q4 = np.interp(x, p, D), np.interp(4*x, p, D)
    assert np.all((0 < q) & (q < q4) & (q4 <= QMAX))
    return np.log(4.)/np.log(q4/q), 1/power


def plot():
    mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":8,"pdf.fonttype":42,
                         "axes.edgecolor":"#80949C","axes.linewidth":.5,"text.color":INK,
                         "axes.labelcolor":INK,"ytick.color":MUTED,"xtick.color":MUTED,
                         "lines.solid_capstyle":"round","mathtext.fontset":"dejavusans"})
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.5, 2.86), dpi=160)
    fig.subplots_adjust(left=.101, bottom=.194, right=.971, top=.869, wspace=.268)
    for ax, title, ticks in [
        (a, "A   Five customer call rules", [-7,-6,-5,-4,-3,-2]),
        (b, "B   Two caps with equal slope at zero", [-20,-16,-12,-8,-4])]:
        ax.set_xscale("log")
        ax.set_xticks(10.**np.array(ticks))
        ax.set_xlim(10.**ticks[0], 10.**ticks[-1])
        ax.set_title(title, loc="left", fontsize=8.7, fontweight="bold", pad=8)
        ax.set_xlabel(r"Price premium $p$", labelpad=2.5)
        ax.tick_params(length=2.6, width=.5, pad=3)
        ax.xaxis.set_minor_locator(NullLocator())
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(linewidth=.4, color=GRID)
        ax.set_axisbelow(True)
    a.set(ylim=(.29,1.045), yticks=[.3,.4,.5,.6,.7,.8,.9,1.],
          ylabel="Impact exponent over $[p,4p]$")
    b.set(ylim=(.656,.722), yticks=[.66,.67,.68,.69,.70,.71,.72])
    x1 = np.geomspace(1.e-7, 1.e-2, 601)
    x2 = np.geomspace(1.e-20, 1.e-4, 801)
    for i, color in enumerate(COLORS):
        y, target = exponent(i, x1)
        a.plot(x1, y, color=color, lw=1.55)
        if i >= 3:
            y, target = exponent(i, x2)
            b.axhline(target, color=color, lw=.85, ls=(0,(3,2.5)), alpha=.85)
            b.plot(x2, y, color=color, lw=1.65)
        assert abs(y[0]-target) < .001
    clear = dict(facecolor="white", edgecolor="none", pad=.25)
    for i, txt, level in [(0, "No cap", .948), (1, r"$h(L)=L$", .55),
                          (2, r"$h(L)=L^2$", .377), (3, r"$h(L)=2L/(1+L)$", .634),
                          (4, r"$h(L)=2L$", .761)]:
        a.text(1.62e-7, level, txt, color=COLORS[i], va="center", bbox=clear)
    b.text(2.75e-20,.7148,r"$h(L)=2L$", color=COLORS[4], va="center", bbox=clear)
    b.text(2.75e-20,.6746,r"$h(L)=2L/(1+L)$", color=COLORS[3], va="center", bbox=clear)
    b.text(4e-5,.7147,r"$1/\sqrt{2}$", color=COLORS[4], va="center", ha="right", bbox=clear)
    b.text(4e-5,.6620,r"$2/3$", color=COLORS[3], va="center", ha="right", bbox=clear)
    fig.savefig(Path(__file__).with_name("j-impact.pdf"),
                metadata={"Title":"Customer fill limits and equilibrium price impact",
                          "CreationDate":None})
    plt.close(fig)


if __name__ == "__main__":
    plot()
