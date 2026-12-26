# A uniform strict structure-factor gap

Let $X_i$ have the required moments with $0\le\alpha<1$, $0<p<1$ and put
$$
 A=(1-\alpha)p^2,\qquad
 \Delta=p(1-p)-2A,\qquad S=1/(3-2\alpha).
$$
The variance of the count on $n\ge1$ consecutive sites is $2A+n\Delta$, so $\Delta\ge0$, $A\le1/8$ and $p\le S$. Write $\|x\|$ for distance to the nearest integer and $\tau=\min(\|p\|,\|2p\|)$.

We prove
$$
             \Delta>10^{-5}\tau\qquad (p\ne1/2).             \tag{G1}
$$
In particular the terminal density is strictly below $S$ whenever $\alpha\ne1/2$. This includes the sequence $\alpha=(k\pm1)/(2k)<1$ singled out by [Kuna, Lebowitz and Speer, Appendix A](https://arxiv.org/pdf/math-ph/0612075#page=24), where interval-count integrality alone misses the gap. A quantitative form is
$$
   S-p\ \ge\ \frac{10^{-5}}{1+2\cdot10^{-5}}\min(\|S\|,\|2S\|).
$$
Indeed $p(S-p)/S=\Delta$ and the minimum of the two distances is 2-Lipschitz. This estimate does not try to optimize the constant.

## 1. A two-frequency minorant

For every real $z$,
$$
 z^2+\frac{z\sin(2\pi z)}{\pi}
       \ \ge\ \frac{\sin^2(\pi z)}4+
                    \frac{\sin^2(2\pi z)}{12\pi^2}.           \tag{G2}
$$
It suffices by periodicity of the right side and evenness to minimize the left side among $z=r+n$, $0\le r\le1/2$, $n\in\mathbb Z$. The minimum is at $n=0$, since
$0\le r+\sin(2\pi r)/(2\pi)\le1/2$
by $\sin(2\pi r)\le\pi-2\pi r$. Now set $x=\pi r$. For $0<x<\pi/2$ multiply by $\pi^2/\sin^2 x$. The required inequality becomes
$$
    F(x)=x^2/\sin^2 x+2x\cot x
                   \ \ge\ \pi^2/4+\cos^2 x/3.
$$
At $\pi/2$ we have equality. The derivative of $F$ with respect to $\cos^2 x$ is $(x^2-\sin^2 x)/\sin^4 x\ge1/3$, using $\arcsin s\ge s+s^3/6$ on $[0,1]$ by integrating its derivative bound. This proves (G2), with endpoints by continuity.

## 2. Centering the heights

Use $N$ heights $H_j=\sum_{i=1}^{j}(X_i-p)$ for $0\le j<N$. Subtract their sample average to get $z_j=H_j-\overline H$. The covariance matrix of $(z_j)$ equals that obtained by the same centering of
$$
          V_j=U_j+\sum_{i=1}^j W_i,
$$
where all the auxiliary variables are independent, centered and have variances $A$ for $U_j$ and $\Delta$ for $W_i$. In fact both vectors before centering have the same second moments of differences, $2A+\Delta |j-k|$ for $j\ne k$. Double centering this matrix and multiplying by $-1/2$ gives the centered covariance. We only use this second-moment identity.

Averaging the squared differences gives
$$
 \mathbb E\,N^{-1}\sum_j z_j^2
   = A(1-1/N)+\Delta (N^2-1)/(6N)
   \le 1/8+\Delta N/6.                                      \tag{G3}
$$
For $w_j=\exp(-2\pi\mathrm i jp)$, we also have
$$
      \mathbb E\left|\sum_j z_jw_j\right|^2
           \le N(A+\Delta/\tau^2).                           \tag{G4}
$$
Indeed the $U$ contribution uses $\sum|w_j-\overline w|^2\le N$ with $\overline w$ the sample average. For each increment $W_i$ the coefficient is a suffix sum of $w_j-\overline w$. Its modulus is at most $1/\tau$ since every interval sum of the $w_j$ has modulus at most $1/(2\|p\|)$ by the geometric series.

## 3. Comparing the two sides

Integrality fixes the phase $\exp(2\pi\mathrm i z_j)=\exp(-2\pi\mathrm i\overline H)w_j$. The common random factor has modulus one. Thus (G4) and Cauchy–Schwarz bound the absolute mean contribution of the sine term on the left of (G2) by
$$
                  \frac1\pi\sqrt{\frac{A+\Delta/\tau^2}{N}}.
$$
Both frequencies on the right have interval averages of complex exponentials of modulus at most $1/(2N\tau)$. Combining (G2)–(G4) gives
$$
 \frac18+\frac{\Delta N}{6}
      +\frac1\pi\sqrt{\frac{A+\Delta/\tau^2}{N}}
   \ge
 \left(\frac18+\frac1{24\pi^2}\right)
                 \left(1-\frac1{2N\tau}\right).               \tag{G5}
$$
Take $N=\lceil1024/\tau\rceil$. Since $0<\tau\le1/3$, if $\Delta\le10^{-5}\tau$ the left side is at most
$$
   \frac18+\frac{1025\cdot10^{-5}}6
          +\frac1{32\pi}\sqrt{1/24+10^{-5}}<0.12875.
$$
The right side exceeds $0.1291$, a contradiction.
