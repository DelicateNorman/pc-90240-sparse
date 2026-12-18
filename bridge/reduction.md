# Removing the quadratic zero

Write $\mathcal Q$ for the even vacuum complement and use $\|r\|_-=\|H^{-1/2}\mathcal Q r\|$ for its dual form norm (also writing $\mathcal Q$ for the projection). Since $S_*w=0$ and $w$ has only levels divisible by six, $\langle w,Bw\rangle=0$. The two harmonics of $B$ change the level by $2$ or $-2$ modulo six. Thus
$$
 T_d w=2d\,Bw+2d^2 E_*w.
$$
For the comparison we use a response $y\in\mathcal Q$ and need the scalar
$$
 \mathcal J=E_*/2+\langle y,T_d y\rangle
     -2\Re\langle y,Bw+dE_*w\rangle
$$
and dual residual for $T_d y-Bw-dE_*w$.

In detail, write any complex even vector as $a(w-2d y)+z$ with $z\in\mathcal Q$. This is possible because $w$ has nonzero vacuum component and $y$ has none. With $b_d=Bw+d E_*w$,
$$
 \begin{aligned}
 \langle w-2d y,T_d(w-2d y)\rangle &=4d^2\mathcal J,\\
 \mathcal Q T_d(w-2d y)&= -2d\,\mathcal Q(T_d y-b_d).
 \end{aligned}
$$
The term $d E_*w$ must be retained: we work off the vacuum, not off the exact ground line. For $\mathcal R_d=\|T_d y-b_d\|_-$, using B12 and completing the square with $.19H$ gives the lower bound for the form on the original vector
$$
 4d^2|a|^2(\mathcal J-\mathcal R_d^2/.19)+.01\|z\|_H^2.
$$

We will prove $\mathcal J-\mathcal R_d^2/.19>.00025$ and $\|y\|<.56$. This is a test involving an arbitrary finite response; we need not solve for the minimizing response exactly. There is no division by $d$ in this test, including at $d=0$.
