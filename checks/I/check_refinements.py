"""Check the two envelope identities, the ATM lift and two-buyer asymptotics."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

from figure_data import duo


def envelopes():
    t, s, ref, lam, a, b = sp.symbols("t s S0 lambda alpha beta", positive=True)
    x, y = sp.symbols("x y")
    u = sp.Function("u")(t, s)
    V = -1 - sp.log(s / ref) - lam * u
    W = sp.Function("potential")(s) - u
    L = a + b * s
    for coord, potential, factor, denominator in [(y, V, 1, s), (x, W, b, L)]:
        F = (coord + factor * potential) / denominator
        z = potential.diff(s)
        location = denominator * z - factor * potential
        assert sp.simplify(F.diff(s) - factor * (location - coord) / denominator**2) == 0
        assert sp.simplify(F.subs(coord, location) - z) == 0
        rate = lam if coord == y else b
        assert sp.simplify(F.diff(t) + rate * u.diff(t) / denominator) == 0
    return {"derivative_sign_factor": True, "value": True, "fixed_price_time_derivative": True}


def atm_lift():
    """Integrate the original strike mixture at unit strike, retaining 55 digits."""
    rows = []
    with mp.workdps(55):
        def Phi(x):
            return mp.erfc(-x / mp.sqrt(2)) / 2

        for v in map(mp.mpf, ["0.08", "0.2", "0.5"]):
            target = mp.exp(-v**2 / 8) / (6 * v * mp.sqrt(2 * mp.pi))
            bs = 2 * Phi(v / 2) - 1
            previous = None
            for c in map(mp.mpf, ["1e-3", "1e-4", "1e-5"]):
                def integrand(k):
                    d = -mp.log(k) / v
                    return (Phi(d + v/2) - k * Phi(d - v/2)) / (c * k * (1 + k))

                lifted = mp.quad(integrand, [mp.exp(-c), 1, mp.exp(c)])
                estimate = (lifted - bs) / c**2
                error = abs(estimate / target - 1)
                assert 0 < error < 9 * c**2
                if previous is not None:
                    assert 99.9 < previous / error < 100.1
                previous = error
                at_expiry = mp.quad(lambda k: (1-k)/(c*k*(1+k)), [mp.exp(-c), 1])
                assert mp.almosteq(at_expiry, 2 * mp.log(mp.cosh(c/2)) / c, abs_eps=mp.mpf("1e-45"))
                rows.append(dict(v=float(v), c=float(c), target=float(target),
                                 estimate=float(estimate), relative_error=float(error)))
    return rows


def two_buyers():
    u, du, a1, a2 = sp.symbols("u du a1 a2")
    weighted = a1*u*(1-u+du) + a2*(1-u)*(u-du)
    correction = (a1*u - a2*(1-u))*du
    assert sp.expand(weighted - correction - (a1+a2)*u*(1-u)) == 0

    # On a symmetric branch, h' = A(q/2)/q and g = h - h'.
    L, qb, Y, a, d, k, ell = sp.symbols("L qb Y a d k ell", positive=True)
    q = qb * sp.exp(-L)
    h = Y/qb + a*L/2 + d*(qb-q)/4
    assert sp.simplify(h.diff(L) - (a*q/2 + d*q**2/4)/q) == 0
    g = h - h.diff(L)
    limit = sp.limit(g - a*L/2, L, sp.oo)
    assert sp.simplify(limit - (Y/qb - a/2 + d*qb/4)) == 0

    # Here ell = log(2*x_star/qb). Only the leading logarithm is universal.
    h = Y/qb + a*L/2 + k*sp.log(1+L/ell)/2
    assert h.subs(L, 0) == Y/qb
    assert sp.simplify(h.diff(L) - a/2 - k/(2*(L+ell))) == 0
    residual = h - h.diff(L) - a*L/2
    assert sp.limit(residual, L, sp.oo) == sp.oo
    offset = sp.limit(residual - k*sp.log(L)/2, L, sp.oo)
    assert sp.simplify(offset - (Y/qb - a/2 - k*sp.log(ell)/2)) == 0

    # Compare the plotted residual at finite L, using two truncations.
    samples = {}
    for cutoff in (180, 240):
        slope, _, g_at = duo(cutoff)
        assert abs(slope - 0.55) < 1e-14
        samples[cutoff] = {L0: float(g_at(L0) - slope * L0) for L0 in (100, 150)}
    delta = samples[180][150] - samples[180][100]
    assert abs(delta) < 3e-5 and round(samples[180][150], 5) == 6.11779
    assert max(abs(samples[180][j] - samples[240][j]) for j in (100, 150)) < 1e-8
    return {"allocation_identity": True, "quadratic_loss_intercept": "Y/qb-a/2+d*qb/4",
            "C1_log_log_coefficient": "kappa/2", "figure_residual_by_cutoff": samples,
            "residual_change": delta}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("results/refinements.json"))
    out = parser.parse_args().output
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions.")
    result = {"envelopes": envelopes(), "atm_lift": atm_lift(), "two_buyers": two_buyers()}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print("Envelope identities, ATM lift and two-buyer checks passed.", out)
