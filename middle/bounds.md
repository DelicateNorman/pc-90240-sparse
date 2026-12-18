# Bounds for the exact nonlinear solution

Put $y=Au$, $v=\mu u-\Pi V u$ and $\Gamma(r,s)_z=\langle W_z r,s\rangle$ (indices exclude zero). At the fixed point,
$$
 y+Ub=v,\qquad Kb=Bv+Mf/2+M\Gamma(u,u)/2 .
$$
We use $\|B\|\le1.52$, $\|K-I\|<.14$ and $\|U\|\le1.014$. The estimate on page 5 implies $r=\max(\|y\|,\beta)\le1.014\beta+.47r^2$, $r\le.19$. Thus $r\le1.12\beta$ and $\beta>0$ because the vacuum is infeasible. Let $b_*,s,Y,D$ be upper bounds on
$$
 \beta,\quad |Pb|/\beta,\quad\|y\|/\beta,\quad
 \max(\|v\|,\|Vu\|)/\beta^2
$$
respectively. Start with $.19,1,1.12,.6$, by $\|Vu\|\le.46\|y\|\beta$ and the page 5 estimate for $v$.

For a closed strip $l\le h\le r_+$ (now $l$ is the strip endpoint), compute
$$
 Z=1.014s+D b_*,\qquad U_0=.56/(l-1)+Z/12 .
$$
Indeed $\|A(u+b_1 v_1)\|\le Z\beta$ by the first equation and $\|u\|\le U_0\beta$ by M2 since $A\ge12$ on the positive multiples of six. Refine in order, keeping the minimum with each previous bound:
$$
 D\leftarrow2.45U_0+.46Ys+.003,\qquad
 Y\leftarrow1.014+D b_* .
$$
For $Vu$ use the absolute coefficient sum $\sqrt6 |b_1|$ on the nearest orbit and page 2 synthesis on the rest. For the additional $\mu u$ term, $|\mu|/\beta\le.011+1.014\cdot.19/12$ and $\|u\|/\beta\le1.12/12$ suffice. The $Y$ update follows again from the first equation.
