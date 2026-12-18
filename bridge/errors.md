# Perturbation and Taylor errors

Use $Y=1.51$, $y_0=.56$ as upper bounds on the two norms from B15 ($H$ form and Hilbert respectively). All numerical budgets on B16–B18 are tested in [margins.py](margins.py). The trial tail $v=u-u_L$ satisfies
$$
 \|v\|\le z=.000015,\qquad \|v\|_H\le.00009
$$
by absolute coefficients. First replace $E_*,T_d,b_d$ in B13 by $E,T_d^0,(B+d E)u_L$. As $|E_*-E|\le\epsilon$, the cost of changing $dE_* w$ in ordinary norm is at most
$$
 \sigma=.30(2.023\epsilon+1.023z).
$$
Use also B12's relative $.7\epsilon$ bound on the even vacuum complement. The resulting scalar and dual residual errors are at most
$$
 \begin{aligned}
 a&=(.5+.7Y^2+2(Y+1.1y_0))\epsilon+2y_0(1.1z+\sigma),\\
 b&=(.7Y+1+1.1/\sqrt5)\epsilon+.00009+1.1z/\sqrt5+\sigma.
 \end{aligned}
$$
Indeed $L$ has relative form norm one against $H$ by its real quadrature matrix. In the scalar test $\langle y,Lv\rangle=0$ since $v$ starts at level 48. In the residual, restrict the test vectors to $H\ge5$ for the bounded $P_\phi$ term.

Next take the output projection through level 158, addressed on B17, and Taylor-expand. On inputs through level 42 each displacement remainder in Hilbert norm is at most
$$
 (2\sqrt{54}/10)^{12}/12!<2.2\cdot10^{-7}
$$
by B5's generator argument ($\delta_p\le.1$). Thus the $\widehat T$ error after projection is below $a_T=5\cdot10^{-7}$ by multiplying by $1.09\cdot1.35+.6\cdot1.1$. For $\widehat b$ it is below $a_b=3\cdot10^{-7}$ using $\|u_L\|\le1.1$ and the angular potential norm estimated by its absolute coefficient sum.
