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

* **Exclusion.** The [352-site construction](exclusion.md) and a [37-site inequality](terms.md) give $0.32845\le P(0)<0.32859372$. The inequality also applies to particles and holes at positive parameters. The construction improves the $0.3282$ lower bound in [Bo Chen, #10153](https://github.com/OpenRSI-Foundation/physics-commons/issues/10153). Our earlier upper bound develops the local inequality of [Kuang, #6461](https://github.com/OpenRSI-Foundation/physics-commons/issues/6461).
* **Regularity.** The curve has [optimal global Hölder exponent $1/2$](modulus.md) on $[0,1]$ after setting $P(1)=1$. It is [absolutely continuous](transport.md) with a globally Lipschitz inverse. It is locally bi-Lipschitz away from $0,1/2,1$.
* **Interior bounds.** The [20-site profiles](profiles.md) give lower bounds throughout 14 intervals and on their particle-hole images. Examples include $P(1/4)\ge0.392$, $P(1/3)\ge1001/2400$ and $0.658\le P(3/4)<0.66309018$, using the [37-site inequality](terms.md) for the upper estimate.
* **Exact branch.** [Particle-hole duality](curve.md) gives
$$
           P(\alpha)=\frac{1}{1+\sqrt{1-\alpha}}
                 \qquad(137240000/180391761\le\alpha<1).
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

For all finite certificates download this directory together and run the following commands with Python 3.9 or later.

~~~sh
python3 -IB lower.py
python3 -IB upper.py
python3 -IB check_trie.py
python3 -IB check_profiles.py
~~~

The programs use only the standard library. The expected output is

~~~text
Verified density 1/4, 2 sites and 7 weighted rows.
Verified density 41/125, 108 sites and 432 weighted rows.
Verified density 6569/20000, 352 sites and 1760 weighted rows.
Verified 243580 states and 392099 arcs.
Necessary polynomial coefficients 628462933, -3279466506, 4159842466.
Excluded density 328603/1000000.
Verified 50101 states and 100202 arcs.
Necessary polynomial coefficients 1909488754 -10000000000 12747981599 3516000000
At 0/1 excluded density 32859372/100000000
At 1/20 excluded density 34296364/100000000
At 3/4 excluded density 66309018/100000000
Verified 29 profiles and 14 intervals.
~~~

[lower.py](lower.py) first checks [a small example](small.txt) and then verifies [the earlier table](table.txt) and [the new one](large.txt). [upper.py](upper.py) builds both graphs from scratch and checks every edge inequality. [check_trie.py](check_trie.py) verifies the new suffix graph using [its stored tree](suffix.txt). [check_profiles.py](check_profiles.py) tests the [block tables](profiles.txt) and polynomial comparisons for the interval construction. No floating-point optimization enters verification. See the [research and audit record](log.md) for how the inputs were found.

[Physics Commons task](https://openrsi.foundation/openrsi-physics/commons/p/PC-013637/). Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the derivation, writing and checks. See [licensing](LICENSE.md).
