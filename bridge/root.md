# Exact solution and its support

Solve for $w=u+\xi$ and $b$ by applying the inverse in B7 to the negative trial defects minus
$$
 (V(b)\xi,\ \Gamma(\xi,\xi)/2).
$$
Use the maximum norm of $\|H\xi\|,|b|$. The real symmetric polarization of the quadratic term has norm at most $2.7+7+7=16.7$; take 17. Use B3 and B8 with the zero term of the correlation bounded separately by the Hilbert inner product. On the closed ball of radius $\epsilon=.00005$,
$$
 19(2.5\cdot10^{-6}+17\epsilon^2)<\epsilon,\qquad 19\cdot34\epsilon<.036 .
$$
Thus a contraction gives
$$
 \Gamma(w,w)=e_0,\qquad (S+V(b))w=0,\qquad
 \|H(w-u)\|, |b|\le\epsilon .
$$

Write $b_0=b(0)$ and $E_*=E-b_0$. The form $S_*=S+V(b)$ is Hermitian and strictly positive on the full complex form domain orthogonal to $g$: there $H\ge3$ and $N+5\le2H$, so
$$
 S_*\ge(1-2.4/3-.84\epsilon)H .
$$
Since $\langle g,w\rangle\ge.999-\epsilon$, subtracting a multiple of $w$ reduces any form vector to this complement without changing the form value. Thus $S_*\ge0$, with kernel exactly the line of $w$.

Every feasible unit probe has potential expectation $b_0$ for $V(c)+V(b)$ by finite truncation followed by form convergence. Hence $E_*=1+2m_*$, with $w$ the unique optimum up to phase. The same supporting inequality would apply to any feasible density of finite energy by summing over its spectral vectors; the shape comparison below only needs unit probes.
