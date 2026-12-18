# Strain and angular variables

A shortest nonzero lattice vector is primitive, so complete it to a positively oriented basis. Subtract multiples of the first vector, reflecting if needed, to put the mate's projection between zero and half the first length. Number rotations and conjugation implement rotations and reflections and preserve energy.

Let $T$ map the natural triangular basis to this reduced basis. Then $\det T=1$. Write $e^{\pm t}$ for the eigenvalues of $T^\top T$, $t\ge0$, and
$$
 d=\tanh(t/2),\qquad
 T^\top T=\frac{(1+d^2)I+2d
 \begin{pmatrix}\cos\phi&\sin\phi\\\sin\phi&-\cos\phi\end{pmatrix}}{1-d^2}.
$$
If $p$ is the squared shortest length in units of $h$ and $\alpha\in[0,1/2]$ the projection fraction, the second squared length in these units is $p\alpha^2+3/(4p)\ge p$, so $p\le1$. Taking half the trace gives
$$
 \frac{1+d^2}{1-d^2}=\frac23\left(p+p\alpha^2-p\alpha+\frac{3}{4p}\right).
$$

Discard the left rotation of $T$ by polar decomposition. The stretch is implemented by a unitary $U$ with $UW_zU^\dagger=W_{Tz}$ and $U^\dagger (Q,P)^\top U=T(Q,P)^\top$. In principal axes take $U v(x)=e^{-t/4}v(e^{-t/2}x)$. Thus competing probes pull back to the fixed triangular constraints with
$$
 H_d=U^\dagger H U=\frac{(1+d^2)H+2dL}{1-d^2},\qquad
 L=\bar\eta a^2+\eta(a^\dagger)^2,\quad \eta=e^{i\phi}.
$$
The form domains agree. We treat $d\ge.30$ first using only the shortest vector. For $0\le d\le.30$ we will compare quadratic forms, uniformly over the **whole** circle of $\phi$, without imposing the reduction inequalities again.
