# Moving windows and the remaining shells

Write $y_z(\tau)=|T_\tau z|^2$ for the stretch at $0\le\tau\le t$. We have $y_z\ge .84 |z|^2$, $|y'_z|\le y_z$, $y''_z=y_z$. For shells $l\ge2$ put $Y_l=.63hl^2\le y_z$. As on page 11, bound $|(e^{-y_z/2})''|$ by $Y_l^2e^{-Y_l/2}$. The sum of the majorants with multiplicity $6l$ is below $.11\alpha$. Indeed ratios are below $.001$ even replacing the square by the fourth power, and the first term divided by $\alpha$ decreases in $h$.

Let $F(t)=\langle g_t,Vg_t\rangle=\sum b_z e^{-y_z(t)/2}$. Each orbit's first derivative vanishes at zero by symmetry. M6 and M10 therefore give
$$
 F(t)-F(0)\ge(.303-.015)\beta^2 t^2.
$$
The first term uses $.11s_t^2 q\sqrt6 b_1$ and $.11\cdot.92 h^2/(4(h-1))>.303$. The error uses $|b_z|\le.162\beta$ off the nearest orbit, $\alpha\le1.51\beta$ and Taylor's factor $1/2$.

For synthesis on the deformed lattice, the windows $|0\rangle, |4\rangle$ have norms below $1.04,1.80$ respectively. At zero strain the level-two synthesis norm is below $1.50$. Use the absolute Gram row sum from page 2. The diagonal expectations at level $n$ are $e^{-y/2} L_n(y)$ with the Laguerre polynomials given there. For $n=0$ use $y\ge9.12$, for $n=2$ use $y\ge10.88$ at zero strain (decreasing), and for $n=4$ bound the absolute expectation by $.30$ on $[9.12,27.4]$ by width $.001$ intervals. Above $27.4$ use $|L_4(y)|\le y^4/24$ by alternating terms. For the remote sums use $1,Y_l^2/2,Y_l^4/24$ times $e^{-Y_l/2}$, respectively in level order. See [motion.py](motion.py).
