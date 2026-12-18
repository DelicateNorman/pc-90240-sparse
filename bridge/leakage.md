# No oscillator cutoff in the residual

The output projection on B16 leaves the scalar test unchanged. In the residual, the first omitted level is 160 by parity. No ladder or identity term on $y,u_L$ reaches it.

For a nearest shift $W_\lambda$, $x=|\lambda|^2\le11$, and $n\le42$,
$$
 \langle W_\lambda n,2^N W_\lambda n\rangle
 =e^x 2^n \sum_{k=0}^n \binom nk (x/2)^k/k!
 \le \exp(x+n\log2+2\sqrt{nx/2}).
$$
Here $n$ inside the inner product denotes the number state. To see the identity, use the Bargmann representation with orthonormal monomials $Z^n/\sqrt{n!}$. The displaced vector is $e^{-x/2+\lambda Z}(Z-\bar\lambda)^n/\sqrt{n!}$. Apply $2^{N/2}$ by $Z\mapsto\sqrt2 Z$ and translate back by $-\sqrt2\lambda$, giving $e^{x/2}(\sqrt2 Z+\bar\lambda)^n/\sqrt{n!}$. Squaring gives the formula. Bound the sum by the square of the exponential series at $\sqrt{nx/2}$.

Thus the operator norm from levels through 42 to those at or above 160 is at most
$$
 \gamma=\sqrt{43\exp(11+2\sqrt{42\cdot11/2}-118\log2)}
 <2\cdot10^{-8}
$$
by summing the squared column bounds. For the non-nearest part use unitarity and the coefficient sum below $.05$ verified in [shape.py](shape.py). Divide by $\sqrt{321}$ for the dual norm. The entire output error is bounded by
$$
 b_{\rm out}=\frac{1.09\cdot.05y_0+
 \gamma((1.09\cdot1.35+.6\cdot1.1)y_0+1.1\cdot1.1)}{\sqrt{321}}.
$$
