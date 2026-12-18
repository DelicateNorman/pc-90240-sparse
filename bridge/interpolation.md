# Between the nodes

Interpolate the vector $Su$ itself and the finite array $D(\Gamma(u,u)-e_0)$ through shell 13, not their norms. The Chebyshev interpolation operator has supremum norm below four. Indeed, with $n=36$, $\theta_i=(i+1/2)\pi/n$ and $s=\cos\theta$, the absolute cardinal functions are
$$
 \frac{|\cos(n\theta)|\sin\theta_i}{n|\cos\theta-\cos\theta_i|}.
$$
At nodes use the removable limits. The sum has Lipschitz constant in $\theta$ at most $\sqrt{2\sum_{k=1}^{35}k^2}$: use the cardinal expansion
$(1+2\sum_{k=1}^{35}\cos(k\theta_i)\cos(k\theta))/36$
and discrete cosine orthogonality, followed by Cauchy–Schwarz. The code checks the midpoints of 1024 equal intervals in $[0,\pi]$ with this allowance.

The vector interpolation error is at most $2^{1-n}$ times the supremum of the norm of the $n$th derivative divided by $n!$, by testing scalar real linear functionals and using the monic nodal polynomial. To bound the derivative, majorize coefficients in a local increment $X$ about any $s$. In $u,c$ take absolute coefficient sums over levels or lattice points and substitute $1+X$ for $s$, obtaining $U(X),V(X)$ respectively.

For the displacement part use the generating function
$$
 J_m(X)=\exp(2\sqrt{138+n}\,m X/40)
$$
when $|z_p|\le m$. Indeed the generator $z_pa^\dagger-\bar z_p a$ on levels through $k$ costs at most $2m\sqrt{k+1}$, raising the support by at most one per derivative. The other factor is a unitary displacement along the same ray. Thus for $Su$ use $[X^n]J_4 UV$; the remaining polynomial part has degree below $n$. For the weighted finite array use
$$
 \sqrt{547}\,[X^n]J_{13}U^2
 \left(1+2\cdot13^2((132+X)/40)^2\right).
$$
After multiplication by $2^{1-n}$ both errors are below $10^{-9}$.
