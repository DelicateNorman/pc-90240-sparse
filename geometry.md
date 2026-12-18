# Reduced strain and the moving vacuum

Choose a shortest nonzero lattice vector (necessarily primitive) and a positively oriented mate. Subtract multiples of the first, reflecting the lattice if needed, so the mate's projection is $\alpha$ times the first with $0\le\alpha\le1/2$. Number rotations implement rotations of displacements; conjugation of number coefficients implements reflection. Both preserve cost.

Let $T$ send the natural triangular basis to this reduced basis. Then $\det T=1$; define $t\ge0$ by the eigenvalues $e^{\pm t}$ of $T^\top T$. With $p=x/h$ the squared shortest length in units of $h$, the second squared length in those units is $p\alpha^2+3/(4p)\ge p$. Taking half the trace of $T^\top T$ gives the formula below for $\cosh t$. We have $p\le1$. In the remaining case $p>1-1.65/h\ge109/120$, we have $\alpha\ge\sqrt{1-3/(4p^2)}$ and
$$
 \cosh t=\tfrac23(p+p\alpha^2+3/(4p)-p\alpha)
 \le\tfrac23(2p-\sqrt{p^2-3/4})<1+.24^2/2.
$$
The last bound uses monotone decrease up to $p=1$. Thus $t<.24$. Among the three directions at multiples of $\pi/3$ there is a squared length at most $h(\cosh t-\tfrac12\sinh t)$. Hence
$$
 s=(h/2)\sinh t,\qquad
 s(1-2\tanh(t/2))\le h-x<1.65,\qquad s<2.2.
$$

Discard the left rotation by polar decomposition. In fixed principal axes write $T_\tau$ for the positive stretch with singular values $e^{\pm\tau/2}$, $0\le\tau\le t$. The unitary dilation $D_\tau$ gives
$$
 D_\tau W_z D_\tau^\dagger=W_{T_\tau z},\quad
 A_\tau=D_\tau^\dagger A D_\tau=\cosh\tau\,H+\sinh\tau\,L-1.
$$
In principal axes $D_\tau v(r)=e^{-\tau/4}v(e^{-\tau/2}r)$, $L=Q^2-P^2$. It preserves the oscillator form domain. Consequently the competitor has the fixed triangular constraints with energy $A_t/2$. The vacuum for $A_\tau$ is $g_\tau=D_\tau^\dagger g$.
