# A 37-site inequality for particles and holes

For density $p$ and adjacent moment $m$ define
$$
 H(p,m)=1909488754-10000000000p+12747981599p^2+3516000000m .
$$
For every stationary binary sequence with product moment $p^2$ at all lags at least two,
$$
      H(p,m)\ge0,\qquad H(1-p,1-2p+m)\ge0 .                  \tag{R9}
$$
In particular
$$
 P(0)<0.32859372,\qquad P(1/20)<0.34296364,\qquad
 P(3/4)<0.66309018 .                                        \tag{R10}
$$
These improve [the earlier exclusion bound](exclusion.md) and [the 14-site bounds in Physics Commons #6461](https://github.com/OpenRSI-Foundation/physics-commons/issues/6461) at the indicated parameters. Here the same finite graph suffices for arbitrary adjacent moments.

## 1. Suffix graph

Run [check_trie.py](check_trie.py) with [suffix.txt](suffix.txt) alongside, using Python 3.9 or later.

~~~sh
python3 -IB check_trie.py
~~~

The first line of the data file contains integer coefficients $c_0,\ldots,c_{36}$. Concatenate the remaining lines, read the hexadecimal integer in binary starting with its leading one, and read a full binary tree in preorder. One means internal node and zero means leaf. Visit child zero first. A path from the root specifies the bits of the past **newest first**. A leaf specifies one state, recording between one and 36 previous bits. The tree is complete so every past reaches a unique leaf. In the program a sentinel one at position $l$ flags a word of length $l$, with the newest bit least significant.

To append a symbol $x$ put it at the front of the path, and find the leaf reached by the new bits in that order. The program checks that the new symbol and the $l$ known bits suffice in every case. This gives exactly the evolution of the suffix state in any binary sequence.

## 2. A safe cost at every leaf

Set $G=3470971607$ and consider at site $i$ the quantity
$$
  F_i=c_0+c_1 X_i+G X_i X_{i-1}
            +X_i\sum_{j=2}^{36}c_j X_{i-j}.
$$
Write $x=X_i$, $y_j=X_{i-j}$ and let $l$ be the length at the leaf just before the append. For $j=36,35,\ldots,2$ compute
$$
 T_j=\min(T_{j+1},c_j+T_{j+2}),\qquad T_{37}=T_{38}=0.
$$
This is the minimum tail sum on positions $j$ through 36 when successive ones are forbidden, by considering the first bit. Set the arc cost to
$$
 W_i=c_0+c_1 x+Gxy_1+
      x\left(\sum_{j=2}^l c_j y_j+T_{l+1+y_l}\right).
$$

To see why this also works when adjacent ones occur, replace each unseen bit $y_j$, $j>l$, by $y_j(1-y_{j-1})$, using the **original** bits on the right. The replacement bits cannot have successive ones and the first must vanish if $y_l=1$. Their sum with the indicated weights is therefore at least $T_{l+1+y_l}$. Removing any one can raise the cost by at most the negative part of its coefficient. Since $0\le x\le1$,
$$
                  W_i\le F_i+\sum_{j=2}^{36}(-c_j)_+ y_{j-1}y_j .
$$
Here we enlarged the nonnegative correction from the unseen positions to all positions, so no independence from the random leaf length is needed.

## 3. Verification

The program initializes all potentials at zero and decreases the destination value on violated arcs. Its final check is the integer inequality $W+h(s)-h(s')\ge0$ on **every** arc $s\to s'$. By stationarity the two expected potential terms cancel. Thus
$$
 0\le E W_i\le c_0+c_1p+p^2\sum_{j=2}^{36}c_j+
                  m\left(G+\sum_{j=2}^{36}(-c_j)_+\right)=H(p,m).
$$
Applying this to the holes proves (R9). The checker substitutes each candidate $p$ and $m=\alpha p^2$ using the particle inequality for the first two bounds and the hole inequality for the third. Strict negativity excludes the candidate. [Thinning and attainment](windows.md) give the strict upper bounds in (R10). The expected output is

~~~text
Verified 50101 states and 100202 arcs.
Necessary polynomial coefficients 1909488754 -10000000000 12747981599 3516000000
At 0/1 excluded density 32859372/100000000
At 1/20 excluded density 34296364/100000000
At 3/4 excluded density 66309018/100000000
~~~
