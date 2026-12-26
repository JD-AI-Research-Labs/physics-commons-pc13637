# PC-13637 · Terminal density on the line

**Partial solution with exact results on a parameter interval and at the central cusp.** Write $P(\alpha)$ for the largest density $p$ of a stationary binary sequence with
$$
     \mathbb E X_0X_j=
         \begin{cases}
           \alpha p^2 & |j|=1,\\
           p^2 & |j|\ge2.
         \end{cases}
$$
We treat $0\le\alpha<1$. The constructions improve the explicit lower bounds in [Caglioti, Infusino and Kuna, (10)](https://arxiv.org/pdf/1510.02954#page=6) throughout this range except at the solved point $1/2$.

* **Exclusion.** [Two certificates](exclusion.md) give $0.328\le P(0)<0.328603$. The lower bound uses a stationary process built from 108-site blocks. The upper bound extends the local inequality of [Kuang, #6461](https://github.com/OpenRSI-Foundation/physics-commons/issues/6461) by retaining longer histories after transitions with zero residual cost.
* **Exact branch.** [Particle-hole duality](curve.md) gives
$$
           P(\alpha)=\frac{1}{1+\sqrt{1-\alpha}}
                 \qquad(5375/7056\le\alpha<1).
$$
  More precisely, this formula holds exactly for $\alpha\ge1-(P(0)/(1-P(0)))^2$. The proofs also reduce the entire right half of the curve to the left half.
* **At one half.** [A renewal construction and a height estimate](dimers.md) determine both slopes. For $h\downarrow0$,
$$
  P(1/2-h)=1/2-h+O(h^{7/6}),\qquad
  P(1/2+h)=1/2+h/3+O(h^{7/6}).
$$
* **Structure factor.** [A two-frequency estimate](gap.md) gives a quantitative gap below $1/(3-2\alpha)$ for every $\alpha\ne1/2$, including all exceptional parameters at which interval-count integrality permits equality.
* **Computability.** [Finite windows](windows.md) give the whole curve as a uniform limit of explicitly computable finite functions with error at most $1/\lfloor N/2\rfloor$ at window size $N\ge4$. The finite systems grow rapidly. We do not obtain a closed form for $P(0)$ or for the whole remaining branch.

## Reproduction

The proofs other than the two exclusion certificates can be checked directly. For the certificates, download this directory together and run both commands from it with Python 3.9 or later.

~~~sh
python3 -IB lower.py
python3 -IB upper.py
~~~

Both programs use only the standard library. The expected output is

~~~text
Verified density 1/4, 2 sites and 7 weighted rows.
Verified density 41/125, 108 sites and 432 weighted rows.
Verified 243580 states and 392099 arcs.
Necessary polynomial coefficients 628462933, -3279466506, 4159842466.
Excluded density 328603/1000000.
~~~

[lower.py](lower.py) first checks [a small example](small.txt) and then verifies [the rational witness](table.txt). [upper.py](upper.py) builds both graphs from scratch and checks every edge inequality. No floating-point optimization enters either verification. See the [research and audit record](log.md) for how the inputs were found.

[Physics Commons task](https://openrsi.foundation/openrsi-physics/commons/p/PC-013637/). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the derivation, writing and checks. See [licensing](LICENSE.md).
