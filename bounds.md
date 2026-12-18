# Uniform bounds on the lattice

Throughout pages 2–6 take $h\ge10.88$ and $\Lambda=\Delta_h$. Write $f_z=e^{-x/2}$ and $M_z=2(x-1)$. We use
$$
 \sum (x-1)f_z<.26,\quad
 \sum \sqrt{x/h}\,f_z<.0265,\quad |f|<.011,\quad |Mf|/2<.106.
$$
At shell $l=\max(|i|,|j|,|i+j|)$ in lattice coordinates there are $6l$ points with $3hl^2/4\le x\le hl^2$. The nearest six have $x=h$. Bound the first sum by
$$
 6(h-1)e^{-h/2}+\sum_{l\ge2}6hl^3 e^{-3hl^2/8}.
$$
The terms decrease in $h$ on this range; successive terms of the sum have ratio below $1/2$. Now $\sqrt{x/h}\le(x-1)/(h-1)$, and the two squared norms follow by bounding one factor by the maximum at $h$. See [check.py](check.py) for rational margins.

For $g_z=W_z g$, the number coefficients are $f_z z^n/\sqrt{n!}$ by $W_z=e^{-x/2}e^{za^\dagger}e^{-\bar z a}$. The same formula gives number-state expectations $f_z\sum_{j=0}^n\binom nj(-x)^j/j!$. For synthesis on any subset of the full lattice, including the origin if desired,
$$
 \|U_g\|\le1.014,\qquad \|U_{|1\rangle}\|\le1.123.
$$
Indeed the Gram deviations from identity have absolute row and column sums bounded by $.0265,.26$ respectively, since the first excited state has expectation $(1-x)f_z$. Displacement phases do not change these bounds.

Use $d\nu(y)=d^2y/\pi$, $F_v(y)=|\langle g_y,v\rangle|$. The coherent resolution of identity follows from angular integration. For $v$ supported on $n\ge6$,
$$
 \|U_v\|\le1.014\int F_v\,d\nu\le .46\|Av\|.
$$
The first inequality integrates coherent synthesis, which has the same Gram bound at every center. For the second use Cauchy–Schwarz with weight $7+|y|^2$. Its reciprocal has squared integral $1/7$, and the weighted squared norm of $F_v$ has entries $49+14(n+1)+(n+1)(n+2)$. Dividing by $7(2n)^2$ gives at most $29/144$.
