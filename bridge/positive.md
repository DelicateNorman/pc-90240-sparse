# Positivity off the vacuum for bounded strains

For $d\le D=.30$ let $c_1$ be the common nearest coefficient of $c$ and put
$$
 P_\phi=-1.25 c_1\sum_{|z_p|=1}\cos(2\arg z_p-\phi) W_p,\qquad B=L+P_\phi .
$$
The absolute cosine sum is at most four: the three doubled-angle cosines sum to zero, so their absolute sum is at most two, with each counted twice. [shape.py](shape.py) checks $0<c_1<.22$, so $\|P_\phi\|\le1.1$. Consider
$$
 T_d=(1+d^2)S_*+2d B+2d^2 E_*.
$$
Its expectation on any pulled-back feasible unit probe is $(1-d^2)(\langle H_d\rangle-E_*)$. Let $T^0_d$ replace $S_*,E_*$ by $S,E$. For $(1+d^2)V(c)+2d P_\phi$ the nearest coefficients stay positive and their sum is unchanged by the angular term. Thus
$$
 T^0_d\ge (1-d^2)H_d-J,\qquad J=1.09\cdot1.35+1.023.
$$

On the even vacuum complement, $H_d\ge1+4\sqrt{1-d^2}$ in form sense. The even spectrum starts at 1 and 5, and the ground vector here is the squeezed vacuum $U^\dagger g$, whose squared overlap with $g$ is $1/\cosh(t/2)=\sqrt{1-d^2}$ by Gaussian integration. Also $(1-d^2)H_d\ge.49 H$. On this complement $N+5\le(7/5)H$, so B3 gives $|T_d-T^0_d|\le.7\epsilon H$ in form sense. Therefore
$$
 T_d\ge\left[.49\left(1-\frac J{.91(1+4\sqrt{.91})}\right)-.7\epsilon\right]H
 \ge.20 H .
$$
On the odd sector use $H_d\ge3$ and $H\le (1-d^2)H_d/.49$ with $N+5\le2H$; this gives $T_d\ge[3\cdot.91(1-(2\cdot1.09\cdot.42+.18)\epsilon/.49)-J]I\ge.20I$. All forms preserve parity.
