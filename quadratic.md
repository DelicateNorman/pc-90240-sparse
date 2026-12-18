# The cost of a quadratic correlation

For the full lattice and $B(y)=4+|y|^2$,
$$
 \sup_y\sum_{z\in\Lambda} B(y+z)^{-2}<.34^2 .
$$
The maximum is at zero: use $\int_0^\infty s e^{-4s-s|y|^2}\,ds$ and Poisson summation of each Gaussian, whose Fourier coefficients are nonnegative. At zero use
$$
 1/16+6/(4+h)^2+6(3h/4)^{-2}\sum_{l\ge2}l^{-3},
$$
with the last sum at most $1/4$ by comparison with the integral after the first term.

As a result
$$
 |\Gamma(v,w)|\le .34\|(N+5)^{1/2}v\|\|(N+5)^{1/2}w\|.
$$
Indeed at a fixed base point of a lattice cell correlate the samples of $F_v,F_w$ there; integrating this correlation bounds each absolute coefficient by the coherent resolution. Apply sequence Young with $(4/3,4/3)$, using $\|F\|_{4/3}\le\sqrt{.34}\|\sqrt B F\|_2$ on each sampled sequence by Hölder. Cauchy–Schwarz in the cell and angular integration give the claim. This defines $V(b)$ as a form for square-summable coefficients.

Now take $v$ supported on $n\ge6$. Put $Q=(a+a^\dagger)/\sqrt2$, $P=(a-a^\dagger)/(i\sqrt2)$. By displacement conjugation,
$$
 AW_z+W_z A=M_z W_z+2(QW_z Q+PW_z P).
$$
Consequently
$$
 |M\Gamma(v,v)|/2\le(.46+.34)\|Av\|^2.
$$
The terms with $A$ each cost at most $.46\|Av\|^2$ before averaging, using synthesis and conjugation at $-z$. For the remaining two terms the sum of the squared weighted norms has entries $n(n+4)+(n+1)(n+6)\le(2n)^2$ for $n\ge6$. The same bound holds for real symmetric polarization with the product of the norms, by the parallelogram identity on equal-norm arguments and rescaling.
