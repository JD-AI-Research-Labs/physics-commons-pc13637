# The two slopes at one half

For the terminal density $P(\alpha)=\bar\rho(\alpha)$, as $h\downarrow0$ we obtain
$$
 \begin{aligned}
 P(1/2-h)&=1/2-h+O(h^{7/6}),\\
 P(1/2+h)&=1/2+h/3+O(h^{7/6}).                              \tag{D1}
 \end{aligned}
$$
In particular the derivatives from the left and right are $1$ and $1/3$. The construction uses random tilings by monomers and dimers. The upper estimate uses the arithmetic of the two height lattices for the centered occupation sums.

## 1. A renewal construction

For $0<p\le1/2$ put $a=p/(1-p)$. Use independent tiles with these probabilities,
$$
  0\quad(1-a),\qquad 10\quad(a(1-p)),\qquad 01\quad(ap).
$$
Here $0$ has length one and the other tiles have length two. To get a stationary law on the integers, choose the tile containing zero with probabilities biased by its length and place zero uniformly in that tile. Extend independently to both sides by the original law. Indeed each tile and each specific offset in it has probability equal to its original tile probability divided by $1+a$. Moving forward one step preserves these probabilities within the tiles. The total probability of moving from a tile end to a new tile start is $1/(1+a)$, and the old tile conditional on such an end has the original law, as required for the fresh past.

In a fresh concatenation starting at a tile boundary, **every** site has mean $p$. At the first site the mean is $a(1-p)=p$. For the second site the mean given the first tile length is $p$ in either case. All subsequent positions satisfy the same statement about their unconditional mean by induction after removing the first tile. The stationary density is also $a/(1+a)=p$.

Given the tile containing zero and the offset, site $j\ge2$ lies in a fresh concatenation at a known index. Hence $\mathbb E X_0X_j=p^2$. Both neighbors 0 and 1 can be occupied only when zero is the final site of a tile $01$, an event of probability $ap/(1+a)=p^2$. Given this event the next site has mean $p$. The adjacent product moment is therefore $p^3$, giving
$$
                 P(\alpha)\ge\alpha\qquad(0\le\alpha\le1/2).   \tag{D2}
$$
At zero the empty law suffices. Complementing the occupations preserves covariances. Thus for $1/2\le\alpha<1$ we also have
$$
 P(\alpha)\ge 1-p,\qquad
           \alpha=1-\frac{p^2}{1-p},\quad 0<p\le1/2.          \tag{D3}
$$
The parameter runs over the stated range since $p^2/(1-p)$ increases from zero to $1/2$. Its derivative at $p=1/2$ is 3. Thus (D2) and (D3) already supply the two lower estimates in (D1) with error $O(h^2)$.

## 2. A height almost on a half-integer lattice

Now let $X_i$ be *any* stationary process with the required moments. Write
$$
 e=|1-2p|,\qquad A=(1-\alpha)p^2,\qquad
 \Delta=p(1-p)-2A.
$$
We will show, uniformly as $e\downarrow0$,
$$
                   \Delta\ge e/4-O(e^{7/6}).                  \tag{D4}
$$
The variance of a sum of $n\ge1$ consecutive occupations is $2A+n\Delta$, so $\Delta\ge0$ and $A\le1/8$. It suffices to treat $0<e\ll1$ and $\Delta\le e/4$.

Define heights $B_j=\sum_{i=1}^{j}(X_i-1/2)$ for $j\ge0$. They are integers on even indices, half-integers in $\mathbb Z+1/2$ on odd indices. For $r=|i-j|\ge1$,
$$
 \mathbb E(B_i-B_j)^2=2A+r\Delta+r^2e^2/4
       =1/4+(r-1)\Delta+(r^2-1)e^2/4.                         \tag{D5}
$$
Take any $m$ consecutive heights starting at an even index, $m$ even. Denote the averages on even and odd indices by $u,v$, and the overall average by $M=(u+v)/2$. The paired differences whose average is $v-u$ are single increments at distance at least two from each other. Hence
$$
               \mathbb E|u-v|\le e/2+1/\sqrt{2m}.             \tag{D6}
$$

For a fixed height sample let $Q$ be the average squared difference over all even-odd pairs in this block. A distribution on integers with mean $x$ has variance at least $f(x)=\{x\}(1-\{x\})$, since the product of the distances with signs from the two consecutive bracketing integers is nonnegative. Taking the two empirical distributions independently gives
$$
 Q\ge f(u)+f(v-1/2)+(u-v)^2
    \ge f(M)+f(M-1/2)-|u-v|.
$$
The second step uses that the periodic function $f$ is 1-Lipschitz. With $\delta(x)=\operatorname{dist}(x,\tfrac12\mathbb Z)$ we have
$$
 f(M)+f(M-1/2)=1/4+\delta(M)-2\delta(M)^2
                         \ge1/4+\delta(M)/2.
$$
By (D5), $\mathbb E Q\le1/4+m\Delta+m^2e^2/4$. Thus (D6) gives
$$
           \mathbb E\delta(M)
                =O(me+m^2e^2+e+m^{-1/2})=O(e^{1/3})           \tag{D7}
$$
on taking $m$ even and comparable to $e^{-2/3}$.

## 3. Comparing two blocks

Take a second block shifted by an even $R$ comparable to $e^{-5/6}$, so $R>m$ for small $e$. Let $D$ be its average minus the first average. Then $|\mathbb E D|=eR/2$ and
$$
          \operatorname{Var} D\le 2A/m+\Delta R.               \tag{D8}
$$
Indeed, the variance of a linear combination with coefficients $b_i$ summing to zero equals $-\tfrac12\sum_{i,j} b_i b_j\operatorname{Var}(B_i-B_j)$. Use $b_i=\pm1/m$ on the two blocks. The constant $2A$ off the diagonal contributes $2A/m$. The $\Delta|i-j|$ part contributes at most $\Delta R$, since within-block terms have negative sign and the mean between-block distance is $R$.

The inequality
$$
          x^2\ge |x|/2-\delta(x)/2
$$
is immediate for $|x|\ge1/2$ and follows from $|x|(1/2-|x|)\le\delta(x)/2$ otherwise. Both block averages satisfy (D7), so the triangle inequality gives $\mathbb E\delta(D)=O(e^{1/3})$. Using (D8),
$$
      eR/4\le \mathbb E D^2+O(e^{1/3})
            \le 2A/m+\Delta R+e^2R^2/4+O(e^{1/3}).
$$
Division by $R$ proves (D4).

## 4. Applying the estimate

At $\alpha=1/2-h$ the structure bound $P(\alpha)\le1/(2+2h)$ and (D2) place $p=P(\alpha)$ at $1/2-d$ with $0<d\le h$. Substitution gives $\Delta=d-h/2+O(h^2)$. By (D4) this is at least $d/2-O(h^{7/6})$, yielding $d\ge h-O(h^{7/6})$.

At $\alpha=1/2+h$ the structure bound $1/(2-2h)$ and (D3) give $p=1/2+d$ with $0<d=O(h)$. Now $\Delta=h/2-d+O(h^2)$ and (D4) gives $d\le h/3+O(h^{7/6})$. This completes (D1).
