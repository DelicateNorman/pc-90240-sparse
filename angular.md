# Six shortest directions

Write $q=e^{-h/2}$. In the close range put $s=(h/2)\sinh t$, $c=(h/2)(\cosh t-1)$. For any axis the six values of $|Tz|^2/h$ on the nearest orbit are $\cosh t+d_j\sinh t$, where $d_j$ are cosines of three angles differing by $2\pi/3$, each twice. Their mean is zero and their mean square is $1/2$. We claim
$$
 \frac16\sum_{\rm near} e^{-|Tz|^2/2}
 \ \ge\ q(1+.11s^2).
$$

For $d\in[-1,1]$ minorize $e^{-sd}$ by the quadratic interpolating at $-1/2$ (double) and $1$ (simple). The Hermite remainder has the sign of $(-s)^3(d+1/2)^2(d-1)$, nonnegative. The quadratic has the same mean as for the triple $-1/2,-1/2,1$, by the two moments. Also $c=s\tanh(t/2)\le s^2/h$. Thus it suffices that for $0\le s\le2.2$,
$$
 \frac{2e^{s/2}+e^{-s}}3\ge(1+.11s^2)e^{s^2/18}.
$$

[angular.py](angular.py) takes the degree 11 Taylor lower bounds on the left (including the negative argument). On the right put $y=s^2/18$, sum through degree 7 in $y$ and add $y^8/(8!(1-2.2^2/162))$, by the term ratios. Divide the resulting difference by $s^2$ after canceling its zero constant and linear terms. For this polynomial $\sum a_j s^j$ of degree at most 16, all 17 Bernstein coefficients
$$
 \sum_{j=0}^i a_j\,2.2^j\,\binom{i}{j}/\binom{16}{j}
$$
are above $.003$. The basis polynomials on the rescaled unit interval are nonnegative and sum to one, proving the inequality including the limit at zero.
