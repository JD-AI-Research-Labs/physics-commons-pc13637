# Particle-hole duality and the exact high-parameter branch

Use the notation $P(\alpha)=\bar\rho(\alpha)$, $p_0=P(0)$ and
$$
   C(\alpha)=\frac{1}{1+\sqrt{1-\alpha}},\qquad
   \alpha_*=1-\left(\frac{p_0}{1-p_0}\right)^2 .
$$
Then the **exact** range of equality in the elementary two-hole bound is
$$
    P(\alpha)\le C(\alpha),\qquad
    P(\alpha)=C(\alpha)\quad\Longleftrightarrow\quad
                          \alpha\ge\alpha_* .                \tag{C1}
$$
In particular [the exclusion certificates](exclusion.md) give
$$
  1-\left(\frac{8214843}{16785157}\right)^2
                  <\alpha_*\le\frac{137240000}{180391761}.
$$
Thus the formula is explicit for all $137240000/180391761\le\alpha<1$. The numerical location of the transition is between $0.76047$ and $0.76079$.

## 1. Proof and reduction to the left half

If $X$ has density $p$, its holes $1-X$ have density $q=1-p$ and the same covariances. Thus
$$
              0\le \Pr(X_0=X_1=0)=q^2-(1-\alpha)p^2 .
$$
This gives $p\le C(\alpha)$, with equality precisely when the holes form an exclusion process with the required zero covariances at larger distances. A hole process of that density exists exactly when $1-C(\alpha)\le p_0$, by attainment and thinning. This rearranges to (C1).

For the remaining parameters on the right, no separate unknown function is needed. Given $1/2<\alpha<1$, let $L$ be the solution in $(1/2,1)$ of
$$
                       (1-L)^2=(1-\alpha)L.
$$
This is the attainable density in [the renewal bound (D3)](dimers.md). Then
$$
  P(\alpha)=\max\left\{p\in[L,C(\alpha)]:
         1-p\le P\left(1-(1-\alpha)\frac{p^2}{(1-p)^2}\right)
                 \right\}.                                   \tag{C2}
$$
Indeed, the argument of $P$ is the parameter of the holes. It decreases from $1-L<1/2$ at $L$ to zero at $C(\alpha)$. For every candidate $p$ in this interval, complementing a law is reversible, so the inequality in braces is both necessary and sufficient. The maximum exists by [compactness](windows.md).

## 2. Interpolating from exclusion

Another lower bound valid on the entire parameter interval is
$$
           P(\alpha)\ \ge\ \frac{6569}{6569+13431\sqrt{1-\alpha}}.    \tag{C3}
$$
Start with the $6569/20000$ exclusion witness and fill each vacancy independently with a common probability chosen to raise the density to $p\ge6569/20000$. This independently thins the holes by the factor $(1-p)/(13431/20000)$. The nearest-neighbor covariance becomes $-(6569/13431)^2(1-p)^2$ and all more distant covariances remain zero. Equating it to $-(1-\alpha)p^2$ proves (C3). In conjunction with (D2), (D3) and (C1) these are explicit constructions at every parameter.


## 3. Comparison with the earlier explicit bounds

In particular the lower estimates improve [Caglioti, Infusino and Kuna, (10)](https://arxiv.org/pdf/1510.02954#page=6) at every $0\le\alpha<1$ other than $1/2$. For $\alpha<1/2$, set $t=\sqrt{1-\alpha}$. Then (C3) exceeds $1/(1+t)^2$ since $6569(2+t)>13431$. For $\alpha>1/2$, (D3) gives density $L$ with $(1-L)^2=(1-\alpha)L$. We have
$$
     L(1+\sqrt{2(1-\alpha)})=L+(1-L)\sqrt{2L}>1.
$$
This beats the earlier independent-pair bound $1/(1+\sqrt{2(1-\alpha)})$.

The same lower estimates $p$ give density $p^d$ in the nearest-neighbor model on $\mathbb Z^d$ by the construction of [Caglioti, Infusino and Kuna, §2](https://arxiv.org/pdf/1510.02954#page=3). Put independent copies of the line process on all coordinate lines, taking the product of the $d$ occupation bits at each site. A neighbor pair shares exactly one line at lag one. Any more distant distinct pair shares at most one line, then at lag greater than one, giving product moment $p^{2d}$. No claim about optimality in higher dimensions is made.
