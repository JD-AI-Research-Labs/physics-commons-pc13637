# An explicit lower curve from 20-site blocks

The following pairs $(p,\alpha)$ are attainable. So are **all points on the straight segments between successive rows**. In the table both coordinates are multiplied by 1000.

| $1000p$ | $1000\alpha$ |
|---:|---:|
|335|45|
|340|65|
|350|105|
|360|150|
|370|190|
|380|225|
|390|245|
|400|270|
|410|305|
|420|345|
|430|370|
|440|390|
|450|405|
|460|435|
|470|467|

For example $P(1/4)\ge0.392$ and $P(1/3)\ge1001/2400$. Throughout this parameter interval the lower curve is strictly above [the renewal bound (D2)](dimers.md) and [the exclusion interpolation (C3)](curve.md), even allowing the true exclusion endpoint in that interpolation.

Write $f(p)$ for the parameter in this table with linear interpolation. The holes give the further lower curve
$$
      P\left(1-(1-f(p))\frac{p^2}{(1-p)^2}\right)\ge1-p
          \qquad(0.335\le p\le0.470).                         \tag{R12}
$$
For example $f(0.342)=0.073$ gives a parameter below $3/4$, hence $P(3/4)\ge0.658$ by monotonicity.

## 1. The certificate format

Use [the shared permission coins](exclusion.md#1-independent-blocks-with-a-shared-boundary-bit) on blocks of length $n=20$. In this construction adjacent ones **within** a block are allowed. A joint distribution on the left and right permissions $l,r$ and the word $X$ is used as follows. Its permission marginal is the product of two fair bits. Given the seam coins, use the corresponding conditional distribution in each block, with independent choices. As before each seam permits exactly one adjacent endpoint. Use a uniform random phase.

The file [profiles.txt](profiles.txt) gives 29 joint distributions after its first line, which specifies $n$. The first two integers on each row are labels $1000x,1000y$, with $x=y$ a density in the table or $x<y$ two successive densities. The rest are pairs of nonnegative integer codes and positive weights. Bits 0 through 19 give the block in left-to-right order, with bit 0 least significant. Bits 20 and 21 give $l,r$ respectively. Count each term both as written and reflected, reversing the word and interchanging the permissions. Normalize by the total resulting weight.

At label $(x,y)$ the checker verifies the permission marginal and these properties, with $\mu=(x+y)/2$.

* Each site has mean $\mu$. The left endpoint vanishes unless $l=1$, and the right endpoint unless $r=1$.
* Conditioning on $l$ alone leaves every mean except the first unchanged. Conditioning on $r$ alone leaves every mean except the last unchanged.
* For every $2\le k<n$,
$$
            E\sum_{i=0}^{n-1-k} X_i X_{i+k}=(n-k)xy .
$$

Write $m_{xy}=n^{-1}E\sum_{i=0}^{n-2} X_i X_{i+1}$. These finite profiles are intermediate data. In particular at $x<y$ the target within the block for the distant pairs is $xy$, which differs from $\mu^2$.

## 2. Interpolating inside the block

For successive densities $x<y$ and $0\le t\le1$, put $s=1-t$ and $p=sx+ty$. Use the mixture of the **joint block distributions** at $(x,x),(x,y),(y,y)$ with respective weights $s^2,2st,t^2$. The permission marginal stays fixed. The resulting block has mean $p$ at each site with the specified single-permission conditions, and distant pair sums $(n-k)p^2$ by the binomial identity. At lag at least two pairs in different blocks have product moment $p^2$ by conditional independence at a shared coin or independence at larger separations. Averaging over the phase now gives exactly $p^2$ at every such lag.

Pairs crossing a seam at distance one have product zero. Hence the adjacent moment is
$$
                  m=s^2m_{xx}+2st m_{xy}+t^2m_{yy}.
$$
For $a=f(x)$ and $b=f(y)$ the checker verifies
$$
 \begin{aligned}
 m_{xx}&\le a x^2,&m_{yy}&\le b y^2,\\
 m_{xx}+2m_{xy}&\le b x^2+2a xy,&
 m_{yy}+2m_{xy}&\le a y^2+2b xy .
 \end{aligned}
$$
These are precisely coefficientwise comparisons in $(s+t)m\le(sa+tb)(sx+ty)^2$. Thus $m\le f(p)p^2$. A final mixture with the independent Bernoulli process at density $p$ attains the claimed parameter exactly.

## 3. Comparison and checks

By [the upper inequality (R10)](terms.md), $P(0)<u=0.328594$. The checker compares $f(p)$ at every knot to
$$
               p,\qquad 1-\left(\frac{u(1-p)}{(1-u)p}\right)^2 .
$$
Both are strictly larger there and concave on the interval, so both comparisons hold everywhere on it. Solving each inequality for $p$ gives the strict improvements claimed above.

The parameter in (R12) is strictly decreasing. On a segment $[x,y]$ the checker verifies $(b-a)y(1-y)<2(1-b)(y-x)$, so $f'(p)p(1-p)<2(1-f(p))$ in its interior. Also $f(p)<p$ gives a strict improvement over the corresponding renewal bound (D3) at that parameter since the parameter in (R12) is smaller than $1-p^2/(1-p)$.

Run [check_profiles.py](check_profiles.py) next to [the profiles](profiles.txt), with Python 3.9 or later.

~~~sh
python3 -IB check_profiles.py
~~~

The expected output is `Verified 29 profiles and 14 intervals.`
