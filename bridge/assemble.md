# Checking the response on the full parameter box

Choose a polynomial
$$
 y=\sum_{k=0}^7 \sum_{j=-k-1,-k+1,\ldots,k+1} y_{kj}\,x^k\eta^j .
$$
Each coefficient is real in even number levels $2i$ with $1\le i\le21$, $i\equiv j\bmod3$. To find one, take $s=0$ and solve recursively in powers of $x$ for the compression of $\widehat T y$ to match $B u_L$ on levels $2$ through $42$ (only as a starting guess; the test uses the full $\widehat b$). Specifically invert the constant block there, and beyond order zero apply that inverse to the negative contribution of earlier orders. Keep dyadic midpoints after each order. The guarantees depend only on the subsequent checks, not the accuracy of this solve.

Sum coefficient norms to check $\|y\|<.56$ and $\|y\|_H<1.51$. Form the polynomials
$$
 R=\widehat T y-\widehat b,\qquad
 J=E/2+\Re\langle y,R-\widehat b\rangle .
$$
An upper bound $R_i$ on $\|R\|_-$ is the sum of dual norms of all its vector coefficients in $s,x,\eta$. At frequency $p$ only levels $2i\equiv2p\bmod6$ can occur. In the scalar $J$, only frequencies divisible by three occur; group opposite frequencies as coefficients of $\cos(p\phi)$. The maximum frequency is 16 or less, and the degrees in $x,s$ are at most 16 and 25.

For a lower bound $J_i$ first use $s=\pm z$, $0\le z\le1$. Convert both ordinary variables on the unit square to Bernstein form. In degree $n$ a monomial of degree $k$ contributes $\binom jk/\binom nk$ to coefficient $j$ for $j\ge k$ and zero otherwise. At every coefficient subtract from its constant angular term the sum of the absolute values of the remaining cosine coefficients. Take the minimum for both signs over the whole table. The Bernstein basis is nonnegative and sums to one.
