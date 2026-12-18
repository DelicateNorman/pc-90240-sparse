# Linear inverse estimate

Let $X$ be the real Hilbert space of real coefficients at levels divisible by six, $Y$ the dihedrally invariant real arrays in $\ell^2$. Use $X_2=\operatorname{Dom}H\cap X$, $Y_2=\operatorname{Dom}D\cap Y$. Set $U=U_u:Y\to X$ and $C=U^*$. By the symmetries $C$ is real projection of the analysis coefficients onto $Y$, and is the derivative of $\Gamma(u,u)/2$. Since $\sum D_p^{-2}<4$ by B3's shell count, B4–B6 give $|\Gamma(u,u)-e_0|_{\ell^1}<4\cdot10^{-6}$. Absolute row and column sums in the full synthesis Gram error then give
$\|U\|,\|(CU)^{-1}\|<1.01$.

For $v\in X,e\in Y_2$ consider
$$
 S\xi+Ub=v,\quad C\xi=e,\qquad (\xi,b)\in X_2\times Y.
$$
Put $\rho=\mathcal R(v,e)$, $l=\|\xi\|$, $a_1=\|\xi\|_H$. Projecting off the vacuum, where $H\ge13$ within $X$, gives
$$
 l\le(\|u\|a_1/\sqrt{13}+|e(0)|)/u_0\le.28a_1+.072\rho.
$$
Use $HW_p+W_pH=2(QW_pQ+PW_pP)+(D_p-1)W_p$ by conjugation. Pairing with $u,\xi$ gives $|CH\xi|\le|De|+5.1l+7.2a_1$. Apply $C$ in the first equation, then separately test against $\xi$:
$$
\begin{aligned}
 |b|&\le1.01(1.01\rho+(5.1+1.01\cdot2.4)l+7.2a_1),\\
 a_1^2&\le2.4l^2+l\rho+\rho|b|/14 .
\end{aligned}
$$
Here $\|S-H\|<2.4$, $|e|\le\rho/14$. Substitution at $a_1=1.5\rho$ for $\rho>0$ makes the second inequality impossible, and the upper bound divided by $a_1^2$ only decreases. The leading coefficient also settles zero data. Thus $a_1\le1.5\rho$, $|b|,\|H\xi\|\le19\rho$ by the first equation.
