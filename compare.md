# A comparison vector that moves only the vacuum

Let
$$
 S_t=A_t+V-\mu,\qquad w_t=g_t+u .
$$
We use $w_t$ as a reference direction, not as a feasible trial. At zero $S_0w=0$. From $A_tg_t=0$,
$$
 \langle w_t,S_t w_t\rangle=
 F(t)-F(0)+\langle u,(A_t-A)u\rangle
 +2\Re\langle (V-\mu)u,g_t-g\rangle .
$$
The middle term is nonnegative: $L$ on page 9 changes number by two, and $u$ has only levels divisible by six.

The vector $(V-\mu)u$ is in the same rotation sector as $g$. It has norm at most $.47\beta^2$ by pages 3, 7 and 8. Its vacuum coefficient has modulus at most $\|U_g b\|\|u\|\le.087\beta^2$. The generator acting on $g$ in principal axes is $(a^2-(a^\dagger)^2)/4$. Hence $g'_0$ is in level two, $g''_0$ has only levels zero and four with vacuum coefficient $-1/8$, and $\|g'''_\tau\|=\sqrt{14^2\cdot2+720}/64<.53$. Changing axes preserves the level supports and norms. The cross term in the display therefore costs at most
$$
 (.087/8+.47\cdot.53\cdot.24/3)\beta^2t^2<.035\beta^2t^2.
$$

For an even vector $v\perp g$ we have $\|v\|\le\|v\|_H/\sqrt5$. Use
$$
 S_t w_t=(A_t-A)u+(V-\mu)(g_t-g)
$$
and the relative form bound $e^t-1\le1.14t$ for $A_t-A$ against $H$, directly from the two principal coefficients. Page 11 and $\|g_t-g\|\le t/\sqrt8$ give
$$
 |\langle v,S_t w_t\rangle|\le
 \left(1.14\cdot.189+\frac{1.25+.001}{\sqrt{40}}\right)\beta t\|v\|_H
 \le.415\beta t\|v\|_H .
$$
