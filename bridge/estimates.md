# Correlation and synthesis bounds

Use $g=|0\rangle$, $g_z=W_z g$, $F_v(z)=|\langle g_z,v\rangle|$ and $d\nu=d^2z/\pi$. The coefficients of $g_z$ are $e^{-|z|^2/2}z^n/\sqrt{n!}$. Angular integration gives the coherent resolution of identity; weighting the squared transform by $|z|^{2j}$ gives entries $(n+j)!/n!$.

On shell $l=\max(|i|,|j|,|i+j|)$ there are $6l$ points for $l\ge1$, with $3hl^2/4\le|\lambda_p|^2\le hl^2$. The coherent synthesis Gram matrix has absolute row sum below $1.25$: use $1+6e^{-h/2}+24e^{-3h/2}$ (the tail starting at two has ratio below $1/2$). By the Weyl product this holds at any coherent center. Resolving an arbitrary window and using Cauchy–Schwarz with weight $3+|z|^2$ gives
$$
 \|U_v\|^2\le 1.25\left(\int F_v\,d\nu\right)^2
 \le 1.25\sum_n B_n|v_n|^2,\quad
 B_n=\frac{9+6(n+1)+(n+1)(n+2)}3.
$$
In particular $\|U_v\|\le2.7\|Hv\|$.

For $B(z)=4+|z|^2$, $\sum_p B(z+\lambda_p)^{-2}<.42^2$. The maximum is at zero by integrating the Poisson formula for Gaussians against $s e^{-4s}\,ds$ (all Fourier coefficients nonnegative). Use $1/16+6/(4+h)^2+1.5/(3h/4)^2$ there. As in [our previous estimates](https://github.com/DelicateNorman/pc-90240-sparse/blob/555ab9154c61347cd69ec041a78a9989f0fcdb18/quadratic.md), this gives
$$
 |\Gamma(v,w)|\le.42\|(N+5)^{1/2}v\|\|(N+5)^{1/2}w\|.
$$
Indeed integrate the sequence correlation of the two sampled $F$ over a lattice cell. Apply Young with exponents $(4/3,4/3)$, Hölder $\|F\|_{4/3}\le\sqrt{.42}\|\sqrt B F\|_2$ on each sequence and Cauchy–Schwarz in the cell. Thus $V$ is defined by form convergence.
