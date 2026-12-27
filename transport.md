# Locally Lipschitz terminal density away from the central cusp

In addition to the [optimal global exponent](modulus.md) one has
$$
          P\ \text{is locally Lipschitz on }(0,1/2)\cup(1/2,1).        \tag{R2}
$$
This result follows from a transformation of the stationary law that lowers the parameter at strictly positive speed. It uses no finite-memory assumption. We write
$$
  p=E X_0,\quad m=E X_0X_1,\quad
  \alpha=m/p^2,\quad K_j=E X_0X_j-p^2\ (j\ge2),\quad
  \Delta=p-3p^2+2m .
$$
Throughout §§1–3 take an admissible law with $0<p<1$, $0<\alpha<1$, $\alpha\ne1/2$, so $K_j=0$ and $\Delta>0$ by [the strict gap](gap.md). At $p=1/2$ the strict sign follows directly from $\alpha\ne1/2$ and $\Delta\ge0$.

## 1. Local moves and moment equations

Use birth events at rate one per empty site and ensure that each occupied site is killed at total rate $v$, a sufficiently large constant. Some kills occur in birth events, and the rest will be individual deaths. Each birth is centered at a zero. The following descriptions specify rates averaged over the current law and unit length, also called masses. Write
$$
 q=\Pr(000),\qquad r=\Pr(101).
$$

* Between two occupied neighbors kill both on mass $T\le r$.
* With two empty neighbors the birth still occurs at rate one. One may additionally kill a closest occupied site. Write $t_j$ for the mass doing so at distance $j\ge2$, splitting ties fairly.
* On every remaining birth with at least one occupied neighbor, kill exactly one occupied neighbor. One may additionally kill the site at distance $j\ge2$ in the opposite direction if occupied. Write $w_j$ for this mass.

Use at most one extra kill per birth and a bounded range. The masses are chosen so that
$$
      \sum_{j\ge2}t_j=T,\qquad
      w_j=\sum_{k>j}t_k .                                     \tag{R3}
$$
Given the configuration, add individual deaths at each occupied site to reach the prescribed total rate $v$. This is possible for $v$ greater than twice the range of the moves.

Write a dot for the change per unit time obtained by summing event rates times increments of an observable, then taking expectation. We justify the time evolution using only finite steps in §4. The single-site drift is $1-(1+v)X_i$. Thus
$$
       \dot p=1-(1+v)p,\qquad
       \dot m=-2vm+r-T,\qquad
       \dot\alpha=-\frac{2m(1-p)/p-r+T}{p^2}.                  \tag{R4}
$$
In fact no adjacent occupied pair is killed at both ends by one event. The only new adjacent pair arises on the mass $r-T$. By stationarity a contribution counted once per birth center equals the rate per site of creation of such oriented pairs, with the smaller site written first.

For $K_j$, the single-site terms contribute $-2(1+v)K_j$. The extra product of the two increments contributes positively on two deaths and negatively on a birth and a death. At distance two the additional term is $T-t_2-w_2$, and at every distance $j>2$ it is $w_{j-1}-t_j-w_j$. Thus
$$
                        \dot K_j=-2(1+v)K_j .                  \tag{R5}
$$
The moves counted by $w_j$ carry a positive contribution from distance $j$ to $j+1$, allowing the other moves to cancel it at a distance where they have room.

## 2. Choosing $T$ and the closest-site kills

Expansion of the three-site probabilities gives
$$
  q=1-3p+p^2+2m-\Pr(111),\quad r=p^2-\Pr(111),\quad
  q-r+2m(1-p)/p=\Delta/p.                                    \tag{R6}
$$
Put $e=|1-2p|$. A convenient threshold is
$$
  \kappa=
   \begin{cases}
     (1/p-1/4)\Delta,& p<1/3,\\
     3\Delta/2,& 1/3\le p<2/3,\\
     3\Delta/4,& p\ge2/3 .
   \end{cases}
$$
Take $T=\min(r,(q-\kappa)_+)$. The numerator in (R4), before the minus sign, is at least $\min(2m(1-p)/p,\Delta/p-\kappa)>0$. If $T=0$, all $w_j,t_j$ are zero. This happens for $p\ge2/3$ since $q\le\Pr(00)=(1-p)(2-3p)/2+\Delta/2$. It also happens at $p=1/2$ since $q\le e^2+\Delta$ by (R6).

If $T>0$, spend this mass at the closest distances first among the centers with two empty neighbors. Specifically, let $a_j$ be the probability of $2j+1$ consecutive zeros, so $a_1=q$. Use mass $t_j$ from $a_{j-1}-a_j$ in increasing order of $j$, using a random fraction at the last distance if needed. If $a_b\le\kappa$ we need only distances $2,\ldots,b$, because $q-a_b\ge T$. Then the only possible $w_j$ are for $2\le j<b$.

For $p<1/3$ one has $a_2<\kappa$. Indeed for the four-site count $C$,
$$
  2 a_2\le E[(C-1)(C-2)]=(5p-2)(3p-1)+3\Delta .
$$
Use $\Delta\ge p(1-3p)$ to get $a_2\le(1/p-1)\Delta$. In particular no $w_j$ are needed in this case.

For $1/3\le p<2/3$, $p\ne1/2$, choose an even $n=2b\ge4$ with $|n-1/e|\le1$. This exists since $e\le1/3$. Let $C$ now count the ones on $n$ sites. Set $k=b-1$ for $p<1/2$ and $k=b$ otherwise. Using $\operatorname{Var} C=p(1-p)+(n-1)\Delta$ gives
$$
 \begin{aligned}
 k(k+1)a_b
   &\le E[(C-k)(C-k-1)]\\
   &=(n-1)\Delta+\tfrac14((ne-1)^2-e^2)
     \le(n-1)\Delta.                                          \tag{R7}
 \end{aligned}
$$
The first inequality uses integrality and the event that the $n+1$ sites are all zero. Since $(2b-1)/(b(b-1))\le3/2$, it follows that $a_b\le\kappa$.

## 3. Assigning the transfers

The cases still requiring any transfers have $b\ge3$, $e\le1/5$ and $T>0$. By (R6), $T\le e^2-\Delta/2$. Since $b-1\le(1/e-1)/2$, the total rate to be allocated satisfies
$$
 T+\sum_{j=2}^{b-1}w_j
    \le(b-1)T
    \le e(1-e)/2-\Delta/2
    <(1-e^2)/8-\Delta/2=p^2-m.                              \tag{R8}
$$
First set aside the double kills on a random fraction of the $101$ configurations, with total mass $T$. Then assign the $w_j$ one at a time. For a transfer at distance $j$, it suffices to have
$$
                        X_{-1}=1,\quad X_0=0,\quad X_j=1.
$$
This has probability at least $p^2-m$ since the two occupied sites are at distance $j+1$. It is disjoint from the closest-site categories, and at most $T+\sum_{i\ne j} w_i$ has previously been used at this center. By (R8) one can select a random fraction of the remaining eligible centers and kill sites $-1$ and $j$ on the selected births. This also applies if site 1 is occupied, in which case that neighbor survives. At centers with occupied neighbors still unassigned, kill just one adjacent particle, breaking ties fairly. These prescriptions refer to probabilities at a single center in a finite neighborhood.

## 4. Realization by finite steps

We give details to ensure that the local rates really yield admissible laws at smaller parameters. Fix a closed interval $[a,b]$ in either component of $(0,1)\setminus\{1/2\}$. For the starting laws with $\alpha\in[a,b]$ and $p=P(\alpha)$, the densities lie in a compact subinterval of $(0,1)$ by [the constructions (D2) and (D3)](dimers.md) and [the hole bound](curve.md). Choose closed intervals for $p$ and $\alpha$ in $(0,1)$ and $(0,1)\setminus\{1/2\}$ respectively, containing these ranges in their interiors. Let $\mathcal K$ be the compact set of stationary laws in these two intervals with all $K_j=0$, in the topology of convergence of finite words.

Around each law in $\mathcal K$ one can keep fixed event rules with (R3) and strictly negative $\dot\alpha$ throughout a neighborhood of stationary laws, including laws with nonzero $K_j$. More precisely, keep the same target masses after shrinking $T,t_j,w_j$ by a common factor sufficiently close to one. This preserves the strict sign in (R4), and each positive allocation to a nearest-distance category or to double kills now fits strictly. The transfer bounds in §3 are strict as well. These comparisons depend only on finitely many word probabilities, so the same masses are realizable by adjusting the random fractions throughout an open neighborhood. If $T=0$, just retain the zero allocations. Equations (R4) and (R5) follow from the moves themselves throughout these neighborhoods, without using (R6). A finite subcover gives a common range bound $R$, a common death rate $v>2R$ and a common $c>0$ with $\dot\alpha\le-c$ on the union of the neighborhoods, shrinking them around their respective laws before taking the subcover if needed. The sign and size of $\dot\alpha$ do not depend on $v$.

Take a small step $h>0$ and choose one of the applicable rules. Fix an integer $M>2R+2$. Choose a uniform residue modulo $M$ and allow only centers in that residue to act. Given the starting configuration and residue, use independent decisions across these centers, with probabilities $Mh$ times the prescribed event rates, including the supplementary single deaths. For sufficiently small $h$ the probabilities at each center sum to at most one. All rates use the configuration before the step and the affected intervals are disjoint. This procedure preserves stationarity.

Every one-site or two-site expectation changes by $h$ times its indicated rate plus $O(h^2)$, uniformly in the distance. Indeed at most two centers in the chosen residue can affect the tested sites, and the chance that both act is $O(h^2)$. Averaging over the residue restores the factor $h$ for each individual center. The same expansion holds for $\alpha$ and $K_j$ by bounded second derivatives on a slightly enlarged density interval. In particular at every step
$$
     K_j^{\rm new}=(1-2(1+v)h)K_j+O(h^2),\qquad
     \alpha^{\rm new}\le\alpha-ch+O(h^2).
$$
All constants here are uniform.

There is a fixed $t_0>0$ such that these steps can be iterated up to time $t_0$ for all sufficiently small $h$, from any of the stated starting laws. Indeed the bounded rates keep the densities and parameters inside their chosen intervals for that duration. Equation (R5) gives $|K_j|=O(h)$ starting at zero. If any first exit from the neighborhood union occurred along $h\downarrow0$, a subsequential limit of the exit laws would belong to $\mathcal K$, contradicting openness.

For $0<\delta\le ct_0/4$ take $\lceil 2\delta/(ch)\rceil$ steps and pass to a subsequential limit as $h\downarrow0$. This gives a stationary law with all $K_j=0$, parameter at most $\alpha-\delta$ and density at least $P(\alpha)-C\delta$ with a uniform finite constant $C$. Mixing with the independent Bernoulli law of the same density raises the parameter to $\alpha-\delta$ if necessary. Thus $P(\alpha)-P(\alpha-\delta)\le C\delta$. Subdivision proves (R2).

## 5. Absolute continuity and an inverse bound

In fact $P$ is absolutely continuous on $[0,1]$. It is continuous and nondecreasing there by [(R1)](modulus.md), and is locally Lipschitz outside the three points $0,1/2,1$ by (R2). Its Stieltjes measure is therefore absolutely continuous away from these three points by a countable cover by compact subintervals, and gives the three points no mass.

For $0\le\beta<\alpha<1$ put $p=P(\beta)$. As in [the interpolation from exclusion](curve.md), thin the holes independently, here starting at $\beta$. For a new density $s\ge p$ the magnitude of the neighboring covariance becomes $(1-\beta)p^2((1-s)/(1-p))^2$ and all more distant covariances remain zero. Equating this magnitude to $(1-\alpha)s^2$ gives
$$
             P(\alpha)\ge s=
             \frac{p}{p+(1-p)\sqrt{(1-\alpha)/(1-\beta)}}.
$$
This proves strict increase. Differentiating the lower comparison in $\alpha$ at its point of equality $\alpha=\beta$ from the right, we obtain almost everywhere
$$
   P'(\beta)\ge\frac{P(\beta)(1-P(\beta))}{2(1-\beta)}
                  \ge \frac{P(0)(1-P(0))}{2}>0.11.             \tag{R11}
$$
Indeed, for $p\le1/2$ use monotonicity of $p(1-p)$ there. For $p>1/2$ use $1-p\ge p\sqrt{1-\beta}$ to bound the middle expression below by $p^2/(2\sqrt{1-\beta})\ge1/8$. The final numerical inequality already follows from $P(0)\ge0.328$ and $P(0)<1/2$.

Integration gives a globally Lipschitz inverse on $[P(0),1]$, with constant at most $2/[P(0)(1-P(0))]$. Thus $P$ is locally bi-Lipschitz on each of the two open intervals in (R2).
