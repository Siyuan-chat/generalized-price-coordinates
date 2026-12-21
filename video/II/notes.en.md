# GPC II · Critical Recovery Rates under Cross-Impact

[简体中文](notes.md) · [Bilingual player](../../site/index.html#films-ii) · [Read online](../../site/read-II.html) · [Numerical checks](../../checks/II/check_cross_impact.py)

The course follows the [paper source](../../papers/II/paper.tex) at private main revision 8214756. Each language has its own timing, narration and graphics. LaTeX supplies the equations. Mandarin uses Kokoro Xiaoyi. English retains the Heart and Sarah blend from GPC I and IV.

| Lesson | Paper | Question |
|---|---|---|
| 01 | §§ 1–2 | What closes when shares balance? What changes with the reference center? |
| 02 | § 3.1 | Where does the factor of four in the local infimum come from? |
| 03 | §§ 3.2–3.3 | How can time spent in different directions reverse the sign of cost? |
| 04 | § 4 | Which quote loops can be traversed under the speed cap? |
| 05 | § 5 | How can storage test safety when quotes conceal memory? |
| 06 | §§ 6–7 | How can rotations and the inventory correction fit before a deadline? |

## Three distinct endpoints

The opening illustration uses one asset with unit impact and unit recovery. The dealer trades at rates $1,0,-1$ for one time unit each. When inventory returns to zero, price displacement is $(1+(1-e^{-1})e^{-1})e^{-1}-1<0$. The quote returned to its opening level earlier, with shares left over. With memory, equal quotes need not imply equal internal states either.

Write $x=S-s_0$ and $A=G^{-1}$. Once shares balance, the value of net trades at the reference price vanishes. Cash cost becomes

$$C=\int x^{\mathsf T}A\,dS+\rho\int x^{\mathsf T}Ax\,dt.$$

The first term depends on orientation. The second is nonnegative when the symmetric part of the inverse response is positive definite. With a fixed center on a convex domain and no common trading speed cap, safety is equivalent to closedness of the relative cost form. In two dimensions, testing three noncollinear centers forces the inverse response to be the Hessian of a strictly convex potential.

## The critical rate and the angular clock

For two assets, identity response at the center and Euclidean speed cap $V$, the local critical infimum is $V\|\nabla k(0)\|/4$ on any prescribed positive horizon. Above it a safe ball exists. Below it arbitrarily small negative-cost share loops exist. Equality requires a separate test.

Take $\lambda=V=\rho=1$ and trade in directions $(-\sin\phi,\cos\phi)$ and $(\sin\phi,\cos\phi)$ on successive legs. Both adjusted legs use the same clock while keeping trading speed at one.

$$dt=\epsilon[1-2\epsilon(\phi-\pi+3\sin\phi)]\,d\phi.$$

| Perturbation | Scale | Time per angle | Scaled cost $C/\epsilon^5$ |
|---:|---:|---|---:|
| 1 | 0.00125 | Uniform | 214.83083 |
| 1 | 0.00125 | Adjusted | −75.00456 |
| 0.01 | 0.00250 | Adjusted | 0.02863 |
| 0.01 | 0.00125 | Adjusted | −0.36094 |

These values from § 7 must be multiplied by the fifth power of scale to recover cash cost. Each leg lasts $2\pi\epsilon$. The second cancels the inventory left by the first. The unperturbed family is safe at equality. For any positive perturbation the adjusted pair has leading cost $-24\pi\eta\epsilon^5$.

## Horizon matters

Sections 4 and 5 allow all finite horizons, leaving time for passive recovery followed by a slow unwind. Section 4 retains loops with positive maximum speed almost everywhere and finite travel time. Section 5 assumes passive convergence and local stability, and permits a lower semicontinuous storage function that may be infinite at some states.

Section 6 fixes the deadline again. For the matrix mixture under the stated quadratic bound, regularity and quarter-turn asymptotics on a plane, safety is equivalent to $\rho\ge\kappa V$. Equality is safe here. At $T=V=\kappa=1$ with 128 turns, recovery rates 0.8, 1 and 1.2 give $\nu^2 C$ of −0.64633, 0.00194 and 0.65021. The middle value tends to zero.

**Lesson 02.** With $a=-b=\lambda$, the residual is $\lambda R$, where $\|R(x)\|=\|x\|^2$. At unit distance with $\lambda=2$, the two lengths are 2 and 1 respectively. The critical infimum uses $\lambda V$.

### What each test holds fixed

Lesson 1 separates a return of quotes from a return of positions. The two differences between three noncollinear centers share one origin. In lesson 3 the first comparison changes timing. The second holds the weaker perturbation fixed and halves the scale. At the critical rate the model of lesson 6 is safe, while the perturbed model of lesson 3 can fail.

Reversing a retained loop in lesson 4 changes the sign of circulation. Recompute feasible speed in the new direction. Recovery cost remains nonnegative. In lesson 5 the two-stock example gives 2 × 3 + 1 × (−2) = 4 per unit time. The storage criterion uses an infimum over candidates, which need not be attained.
