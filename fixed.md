# An exact solution for the infinite alphabet

Solve $y+Ub=v,\ By=e$. Since $BU$ is invertible the solution exists uniquely. With $v=0$, use $(BU)^{-1}$ and $\|U\|\le1.014$. With $e=0$, $|Cy|\le.5\|y\|$, so $|\langle y,Ub\rangle|\le.51\|y\|\|Ub\|$. Completing squares bounds each summand in $v$ by $\|v\|/\sqrt{1-.51^2}$. Hence
$$
 \max(\|y\|,|b|)\le1.2(\|v\|+|e|).
$$
Use this inverse as a fixed point map with the following right sides evaluated at the old $(y,b)$:
$$
 \begin{aligned}
 u&=A^{-1}y,\qquad \mu=\langle g,V(b)(g+u)\rangle,\\
 v&=\mu u-\Pi V(b)u,\qquad
 e=-M(f+\Gamma(u,u))/2 .
 \end{aligned}
$$
The symmetries give real $\mu$ and data in $X\times Y$. At a fixed point these equations give precisely the eigenvector and zero conditions since $M$ has no zero entries.

On the closed maximum-norm ball of radius $r=.19$ we have $\|u\|\le r/12$ and $|\mu|\le(.011+1.014r/12)r<.006$. Hence
$$
 \|v\|\le.47r^2,\quad |e|\le.106+.80r^2.
$$
The Lipschitz constants are at most $.94r$ and $1.60r$: for $v$ use twice each quadratic coefficient and three times the cubic coefficient, giving
$$
 2\cdot.46r+2\cdot.011r/12+3\cdot1.014r^2/144.
$$
The image radius is at most $1.2(.106+1.27r^2)<r$ and the Lipschitz constant at most $1.2\cdot2.54r<.58$. The contraction theorem supplies the exact solution.
