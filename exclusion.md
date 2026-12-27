# Two finite certificates for nearest-neighbor exclusion

The updated bounds are
$$
      6569/20000\le\bar\rho(0)<32859372/10^8.
$$
The lower bound follows from the second large table in §1. The upper bound follows from the [37-site inequality](terms.md). For comparison, the original certificates below prove
$$
             41/125\ \le\ \bar\rho(0)\ <\ 328603/10^6.         \tag{E1}
$$
Run [lower.py](lower.py) for §1 and [upper.py](upper.py) for §§2–3. The lower proof uses a rational table. The upper proof uses two integer potential calculations. Both are exact. No optimizer is needed for either check.

## 1. Independent blocks with a shared boundary bit

Use blocks of $n$ consecutive sites in $\mathbb Z$ with a uniform shift modulo $n$. Flip independent fair coins on the seams. Each allows just one of the two neighboring endpoints at its seam to be occupied. Write $a,b$ for the left and right permission bits of a block. Given the coins, draw the occupancy word of each block independently from a law $P_{ab}$ on $\{0,1\}^n$.

The following finite conditions suffice at density $p$.

* Each $P_{ab}$ is normalized, forbids neighboring ones and assigns zero occupation to any forbidden endpoint. Its endpoint means are $2pa,2pb$.
* For every interior site, conditioning on either permission bit alone gives mean $p$, averaging over the other bit.
* For each $2\le k<n$,
$$
      \frac14\sum_{a,b}\mathbb E_{ab}
                \sum_{i=0}^{n-1-k}X_i X_{i+k}=(n-k)p^2.         \tag{E2}
$$

The uniform shift gives stationarity, and the unconditional mean of every site within a block is $p$. There are no neighboring occupied sites. Two distinct blocks are independent before the random shift unless consecutive. Consecutive blocks are conditionally independent given their shared coin. In each, only the mean at the endpoint touching that coin depends on it. Hence a pair from different blocks at separation at least two has product moment $p^2$, even with the phase fixed. For $2\le k<n$ these pairs account for $k$ out of $n$ phases, and (E2) supplies the remaining contribution. At $k\ge n$ all pairs are in different blocks. Thus the construction works at every lag.

The new witness [large.txt](large.txt) uses $n=352$, $p=6569/20000$ and 1,760 weighted rows. The earlier witness [table.txt](table.txt) uses $n=108$, $p=41/125$ and 432 rows. In both tables each row, after the header, gives $a,b$, the $n$ bits of one word, and its positive integer weight. Divide by the common denominator from the header to obtain its conditional probability given $a,b$. The header begins with $n,p$. The checker sums the weights with integer counters and verifies each displayed or listed condition. [A two-site table](small.txt) illustrates the convention at $p=1/4$. For example, with both permissions set, its two possible outputs are $01$ and $10$, each of probability $1/2$.

## 2. A local cost and its zero edges

Suppose now that *any* stationary law meets the target at density $p$ for $\alpha=0$. Almost surely every finite word has no adjacent ones. For a coefficient vector $c=(c_0,\ldots,c_k)$ define the cost of the new symbol at site $i$ by
$$
    F_c(i)=c_0+c_1 X_i+\sum_{j=2}^k c_j X_i X_{i-j}.
$$
By assumption its mean is $c_0+c_1p+p^2\sum_{j\ge2}c_j$.

Take the first coefficients from the [prior finite inequality in Physics Commons #6461](https://github.com/OpenRSI-Foundation/physics-commons/issues/6461), omitting the adjacent-pair term which vanishes here,
$$
      b=(28,-146,44,38,28,21,18,12,8,7,4,2,2,1).
$$
Use as state the preceding 13 bits, oldest first. On appending a bit, drop the oldest. We verify an integer potential $H$ such that all transitions $s\to s'$ have
$$
         D_i=F_b(i)+H(s)-H(s')\ \ge\ 0.                        \tag{E3}
$$
This first test alone implies $28-146p+185p^2\ge0$. At equality all observed transitions must have $D_i=0$. Near equality they are mostly zero. The idea is to keep a longer history where these zero transitions persist. The restricted collection of words allows a second cost with negative mean even at the smaller root of the preceding quadratic. At each failure of the local test to give zero we pay a price proportional to $D_i$ to compensate for the lost history.

## 3. Extending the memory at zero cost

Use $c$ equal to the 33 integers named **LONG** in [upper.py](upper.py). Our state is a suffix of the past of length $m\in\{13,\ldots,32\}$. Start at length 13 before the first step, containing the actual preceding 13 bits. For each new bit $x=X_i$, compute (E3), then proceed as follows.

* If $D_i>0$, keep just the latest 13 bits including $x$.
* If $D_i=0$, append $x$ and keep the latest $\min(m+1,32)$ bits.

The state graph starts with all allowed 13-bit words. Its $(m+1)$-bit states for $m<32$ are all one-step zero extensions of its $m$-bit states. The transition at the cap of 32 also stays in this graph, since the latest 19 transitions defining the new state all gave zero. This last assertion is also checked implicitly when looking up every destination.

For a lower bound on $F_c(i)$, retain all known terms and bound the unknown ones by minimizing on the unseen older bits. Specifically, set $L_{33}=L_{34}=0$ and compute for $j=32,31,\ldots,14$
$$
                L_j=\min(L_{j+1},c_j+L_{j+2}).
$$
This is the minimum weighted sum on bits at lags $j,\ldots,32$ with consecutive ones forbidden, by considering the first bit. If the oldest known bit $X_{i-m}$ is one, lag $m+1$ must be zero. Thus on each arc the following integer cost is at most $F_c(i)+22\,000\,000\,D_i$:
$$
    W=c_0+c_1 x+x\sum_{j=2}^{m} c_j X_{i-j}
             + x L_{m+1+X_{i-m}} +22\,000\,000\, D_i.          \tag{E4}
$$
The second finite verification gives an integer potential $G$ on all 243580 states with $W+G(s)-G(s')\ge0$ on all 392099 transitions. Both potential computations initialize the potential at zero and decrease values at destinations using the edge inequalities. Once the queue empties the checker tests every inequality directly. Words are encoded with the newest bit least significant. A leading sentinel bit distinguishes lengths for the second graph.

Sum these inequalities over a stretch of $n$ new symbols. The $G$ contribution telescopes to a uniformly bounded endpoint difference even though we initialized with a short history. Take expectations, divide by $n$ and let $n\to\infty$. The $H$ contribution in (E3) cancels by stationarity. Using the upper estimate on $W$ gives
$$
 0\le \mathbb E F_c(i)+22\,000\,000\,\mathbb E F_b(i)
       =628462933-3279466506p+4159842466p^2 .
$$
The right side is strictly negative at $328603/10^6$, as verified by integer arithmetic. Independent thinning excludes every greater density and compactness rules out that density as a supremum, proving (E1).
