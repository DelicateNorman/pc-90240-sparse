# The cross term and the strain region

The real cross contribution to the subtracted Schur cost is at most
$$
 2d_1d_2 e^{-(x_1+x_2-2\kappa)/2}G(\kappa).
$$
Indeed insert $1/(n-.3)=\int_0^1 r^{n-.3-1}dr$ into the even series beginning at two, and use $\Re\cosh(r\bar z_1z_2)-1\le\cosh(r\kappa)-1$. This only bounds the real part from above, which suffices since $d_i>0$.

[far.py](far.py) gives $G\le.2$ on $[0,22]$ and $(1-1/y)(1-(y-1)G(y))>.411$ on $[8.88,22]$. Use cells of length $.001$, exponential at the left and powers through 98 at the right, with tail $2\cdot22^{100}/100!<10^{-22}$. As $x_1+x_2-2\kappa\ge x_2$, use $2d_1d_2\le d_1^2+d_2^2$. The cross cost is below $.017\sum_i x_i e^{-x_i}$ since $.2(y-1)^2 e^{-y/2}/y$ decreases here. Thus the vacuum entry of $N+J$ less the entire cost exceeds $.394\sum_i x_i e^{-x_i}$.

For $t\ge.17$ the trace formula on page 9 gives $\cosh t\le(2/3)(p+.75/p)\le7/6$, so $t<.57$. The reduced order means $x_1,x_2,|z_1-z_2|^2$ are increasing. Sorting the three doubled-angle cosines therefore gives some $\theta\in[0,\pi/3]$ with
$$
 (p,v)=\cosh t\,(1,1)-\sinh t\,(\cos\theta,\cos(2\pi/3-\theta)).
$$
Thus $p<.93$ by convexity of $\cosh t-\sinh(t)/2$. The sum $p e^{h(1-p)}+v e^{h(1-v)}$ increases with $h$: its derivative is at least $.815\cdot.07-1.14/(eh)>0$. At $h=10.88$ the program covers the rectangle in $(t,\theta)$ recursively, testing the sum above $3.97$ or excluding $p<.815$ or $v>1.14$. Since $.394\cdot3.97>1.56$, this proves the required Schur comparison.
