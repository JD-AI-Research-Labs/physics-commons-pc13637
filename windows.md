# Finite formulas with a uniform error

Write $P(\alpha)=\bar\rho(\alpha)$ for the terminal density in the question. At any fixed $\alpha\in[0,1)$ the feasible densities form a closed interval. Independent thinning of every occupied site gives all smaller densities, since it scales the means and pair moments with powers one and two. Closedness follows by taking a subsequence of all finite-word probabilities and passing to their consistent stationary limit.

## 1. A two-sided approximation

Let $U_N(\alpha)$ be the largest $p\in[0,1]$ for which a probability vector $(q_w)$ on all length-$N$ binary words satisfies
$$
 \sum_w q_w w_i=p,\qquad
 \sum_w q_w w_iw_j =
 \begin{cases}
  \alpha p^2 & j=i+1,\\
  p^2 & j\ge i+2
 \end{cases}
 \quad (1\le i<j\le N).
$$
Impose the mean condition for **every** $1\le i\le N$. There are no further consistency requirements on translated subwords. Existence of the maximum follows by compactness, and again feasibility is downward closed in $p$.

For all $N\ge4$,
$$
  \left(1-\frac1{\lfloor N/2\rfloor}\right) U_N(\alpha)
       \ \le\ P(\alpha)\ \le\ U_N(\alpha).                    \tag{W1}
$$
In particular this gives an expression for the whole curve as a uniform limit of finite functions, with a prescribed accuracy at a finite stage. The size of these finite systems grows exponentially in $N$.

Restriction gives the upper bound. For the other direction, take any feasible vector at $p$ and let $L=\lfloor N/2\rfloor+1$, $s=1/(L-1)$. Partition the integers into blocks of length $L$ with uniform random phase. Independently in each block, mark all sites with probability $s^2$ and otherwise mark a single uniformly chosen site. The chance a given site is marked is $s^2+(1-s^2)/L=s$. Two different sites are both marked with probability $s^2$, even in the same block.

Set marked sites to zero. Every run of unmarked sites has length at most $2L-2\le N$. Given the marks, fill each such run independently with a prefix of a fresh sample from the finite probability vector. These rules are translation invariant in distribution. Each unmarked site has conditional mean $p$, and two consecutive unmarked sites belong to the same run. Any other pair of unmarked sites has conditional product moment $p^2$, whether in one run or two. Since distinct sites are both unmarked with probability $(1-s)^2$, the output has exactly the desired moments at density $(1-s)p$. This proves (W1).

## 2. Computing the values

For rational $\alpha,p$ the test is a finite rational linear feasibility problem. Thus rational bisection and (W1) give certified absolute errors. For an exact finite expression, eliminate the $q_w$ by linear inequality elimination, for instance by pairing all upper and lower bounds on each variable. The coefficients on the variables being eliminated are integers independent of $\alpha,p$. The resulting list has the form
$$
                 a+bp+(c+d\alpha)p^2\ge0
$$
with rational coefficients. Intersect their solution sets with $[0,1]$ and take the largest point. This also covers algebraic parameters by real algebraic arithmetic.

For clarity, the construction works as a convergent algorithm given even just successively accurate rational enclosures of a real $\alpha$. Each $U_N$ is nondecreasing in $\alpha$, by mixing at fixed density with an independent Bernoulli word. Compactness makes it right continuous. For left continuity at $\alpha>0$, set $\gamma=\alpha'/\alpha$ with $\alpha/2\le\alpha'<\alpha$ and multiply the word sitewise by an independent mask of density
$$
                  r=1/(1+\sqrt{2(1-\gamma)}).
$$
The mask has neighboring product moment $\gamma r^2$ and other product moments $r^2$. To see this, group the integers into pairs with uniform random phase and use independent pairs with probabilities $1-r,1-r,2r-1$ on $10,01,11$ respectively. The neighboring product moment is $(2r-1+r^2)/2=\gamma r^2$. This is the period-two construction of [Kuna, Lebowitz and Speer, (A.7)](https://arxiv.org/pdf/math-ph/0612075#page=25). It gives $U_N(\alpha')\ge r U_N(\alpha)$ and $r\to1$. Hence rational brackets for $\alpha$ can be refined until the computed upper and lower endpoint values of $U_N$ are as close as desired, also at zero. Choose $N$ first using (W1). This proves computability and, by uniform convergence, continuity of $P$.

## 3. Small example

For $N=4$ and $\alpha=0$, a word has at most two ones. The necessary masses of the two-particle words on positions $13,14,24$ are all $p^2$. The remaining singletons have masses $p-2p^2,p-p^2,p-p^2,p-2p^2$ and the vacuum has mass $1-4p+3p^2$. Nonnegativity gives $U_4(0)=1/3$. The purpose of (W1) is its certified convergence. The more efficient [exclusion witness](exclusion.md) uses only lag-averaged pair constraints and handles the block boundary by a separate coin.
