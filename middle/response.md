# First-order response at the triangle

Take $0\le t\le.17$. Use the fixed triangular constraints and $A_t$, $D_t$, $L$, $g_t=D_t^\dagger g$ on page 9. In the original number basis write $L=\bar\eta a^2+\eta(a^\dagger)^2$ for some $|\eta|=1$, so $g'_0=-\eta |2\rangle/\sqrt8$. Write $V(c)=\sum_z c_z W_z$, $\|v\|_H=\|H^{1/2}v\|$ and $\|v\|_-=\|H^{-1/2}v\|$.

The principal calculation is
$$
 \|-L v_1+V(j)g'_0\|_-<.185 .
$$
For clarity, the sum of six displacements of level two lives only at $n=2\bmod6$ since $j$ is invariant. The lowering contribution from $v_1$ lives only at $4\bmod6$. Use
$W_z|2\rangle=(a^\dagger-\bar z)^2 W_zg/\sqrt2$
and the coefficients on M2. At $n=2\bmod6$ the combined coefficient is $-\eta\sqrt{p_n}$ times
$$
 \frac{(n-h)^2-n}{4h}+
 \frac{n(n-1)}{2(n-2)h},
$$
omitting the second term at $n=2$. Divide its squared modulus by $2n+1$. For lowering from $n$ a positive multiple of six add $p_n(n-1)/(4n(2n-3))$. The total of both sums is below $.185^2$ by [orbit.py](orbit.py), with intervals and tails as on M2.

On $X$ also $\|L A^{-1}y\|_-\le.22\|y\|$. The output levels from distinct positive multiples of six are disjoint. The squared factor
$$
 \frac{1}{4n^2}\left(\frac{n(n-1)}{2n-3}+
 \frac{(n+1)(n+2)}{2n+5}\right)
$$
decreases for $n\ge6$ and is below $.22^2$ there.
