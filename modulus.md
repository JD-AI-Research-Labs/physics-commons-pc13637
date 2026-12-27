# The optimal global Hölder exponent

Let $P(1)=1$. On the full parameter interval,
$$
 0\le P(\alpha)-P(\beta)\le 35\sqrt{\alpha-\beta}
       \qquad(0\le\beta\le\alpha\le1).                          \tag{R1}
$$
This strengthens the $1/4$ exponent in [Physics Commons contribution #10153, Part II](https://github.com/bochencs/pc13637-1d-lattice-gas-terminal-density/blob/587ec4dc538a7d13a2d2bed9a7d1c40baeae5148/REGULARITY.md). Its idea of removing all adjacent pairs with a small probability is useful here too. We repair the changed moments with an independent deletion mask whose pair probabilities we can choose separately. The exponent in (R1) is optimal since [the hole bound](curve.md) gives
$$
     1-P(1-x)\ge\frac{\sqrt x}{1+\sqrt x}.
$$

## Proof

Monotonicity follows by mixing at fixed density with the Bernoulli process. Take $\delta=\alpha-\beta>0$, $z=\sqrt\delta$. We can assume $z\le1/32$, since otherwise the upper bound is trivial. Take a word of length $n=\lfloor 1/(8z)\rfloor\ge4$ with the required moments at $\alpha$ and density $p>0$. Use a single coin of probability $\delta/\alpha$. On success set to zero all the ones belonging to an occupied adjacent pair in the word.

Now neighboring product moments are exactly $\beta p^2$. The loss $\ell_i$ in a single-site mean is at most $2\delta p^2$. The loss $e_{ij}$ for a nonadjacent product is at most $4\delta p^2$, by union bounds. Put $e_{ij}=0$ at adjacent sites, where the desired parameter change has already occurred.

Independently of the resulting word we will draw a deletion set with the following marginal and joint inclusion probabilities, where $h=3z$ and $t=1-h$,
$$
 d_i=1-\frac{tp}{p-\ell_i},\qquad
 d_{ij}=d_i+d_j-1+\frac{t^2p^2}{p^2-e_{ij}}.
$$
Indeed $h-3\delta\le d_i\le h$, since $h-d_i=t\ell_i/(p-\ell_i)$. Thus
$$
        0<h^2-6\delta\le d_{ij}
           \le h^2+\frac{4\delta}{1-4\delta}\le14\delta .
$$
We have $\sum_{j\ne i}d_{ij}\le14\delta n\le7z/4\le d_i$ and $\sum_i d_i\le 3/8$. Assign mass $d_{ij}$ to each two-site set, mass $d_i-\sum_{j\ne i}d_{ij}$ to singleton $i$, and the remaining nonnegative probability to the empty set.

Set the selected positions to zero. The survival probabilities $1-d_i$ and $1-d_i-d_j+d_{ij}$ give exactly the moments at density $tp$ and parameter $\beta$, including the case $\beta=0$. Consequently the finite functions in [the window estimates](windows.md) satisfy
$$
                 U_n(\beta)\ge(1-3z)U_n(\alpha).
$$
Use (W1), noting $\lfloor n/2\rfloor=\lfloor1/(16z)\rfloor\ge1/(32z)$. The total density cost is at most $3z+32z$, as claimed.
