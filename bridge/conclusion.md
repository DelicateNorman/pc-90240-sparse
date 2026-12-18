# Uniform shape gap

Combine B15–B17. Using the notation there,
$$
 a+a_T y_0^2+2a_b y_0 < .0004,\qquad
 b+b_{\rm out}+a_T y_0+a_b<.0022 .
$$
Thus our sufficient lower bound for the coefficient in B13 is
$$
 \mathcal J-\mathcal R_d^2/.19
 \ \ge\ J_i-.0004-(R_i+.0022)^2/.19 .
$$
[shape.py](shape.py) certifies the right side above $.00025$ on all 14 strips; the smallest certified value is above $.00045$. This bound includes every angle, every $s\in[-1,1]$ and $0\le d\le.30$.

Consequently on even vectors the lower bound in B13 is at least
$$
 .001d^2|a'|^2+.01\|z\|_H^2
 \ge .00025 d^2\|a'(w-2d y)+z\|^2
$$
where $a'$ denotes the scalar in that decomposition. Use $\|w-2dy\|\le1+.6\cdot.56$. The same operator lower bound holds on the odd sector by B12. For any feasible probe of photon cost $M$ we conclude
$$
 2(1-d^2)(M-m_*)\ge .00025d^2 .
$$
Since $t=2\operatorname{arctanh}d\le2d/(1-.30^2)<2.20d$ for positive $d$ in this range, and $h^2e^{-h}$ is decreasing, this implies B1. At $d=0$ there is no division and the minima agree. For $d\ge.30$ use B11 and $.0004he^{-h}<.0005$.

The gap excludes equality of costs at all $t>0$. When $t=0$ the reduced transformation is orthogonal, and a reflected copy of the triangular lattice is a rotation of it. Together with B9 this proves both uniqueness claims.
