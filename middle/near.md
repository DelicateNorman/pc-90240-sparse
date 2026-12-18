# Recovering the small-strain margin

Set $S_t=A_t+V-\mu$, $w_t=g_t+u$ as on page 12. From M6, $\|u\|_H\le\sqrt{13}\|Au\|/12<.315\beta$ and $|\mu|\le(.011+1.014\cdot.073\cdot.113)\beta<.02\beta$. We estimate the residual in dual form norm, testing against even vectors orthogonal to the vacuum. It is
$$
 S_t w_t=(A_t-A)u+(V-\mu)(g_t-g).
$$

* For $t(Lu+Vg'_0)$, first substitute $u=-b_1 v_1$ and $V=b_1V(j)$, costing $.185\beta t$ by M9. The errors cost at most $.22\cdot.194\beta t$ from M4, M6 and M9 and $1.50\cdot.162\beta t/\sqrt{40}$ from M11. The linear $\mu$ term costs at most $.02\beta t/\sqrt{40}$. We use $H\ge5$ in the test space and $\|g'_0\|=1/\sqrt8$.
* The relative form bound against $H$ of $A_t-A-tL$ is at most $e^t-1-t$, so this error costs at most $.029\beta t$.
* For the remaining vacuum change integrate $g''_\tau=D_\tau^\dagger g''_0$. In principal axes $g''_0=(-2g+\sqrt{24}|4\rangle)/16$. Its norm is below $.331$. Thus by M11 and unitary conjugation the error costs at most
$$
 \frac{\beta t^2}{2\sqrt5}
 (1.04/8+.307\cdot1.80+.02\cdot.331).
$$
One can first integrate for finite arrays and use synthesis and form convergence. Summing gives
$$
 |\langle v,S_t w_t\rangle|\le .33\beta t\|v\|_H
 \qquad (v\text{ even},\ v\perp g).
$$
