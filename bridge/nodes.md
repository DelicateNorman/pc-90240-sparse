# Checking the full residual at the nodes

[center.py](center.py) uses 512-bit balls at the 36 roots of the Chebyshev polynomial $T_{36}$ on each strip. At all these points it obtains
$$
 \|Su\|<3.8\cdot10^{-7},\qquad
 |D(\Gamma(u,u)-e_0)|_{l\le13}<4.4\cdot10^{-7}.
$$
The first norm includes all oscillator levels. Here are the identities used in the check.

Write $F_p=\langle u,W_p u\rangle$ and $G_p=\langle u,(HW_p+W_pH)u\rangle/2$. Both are real and constant on dihedral orbits by parity, rotation and conjugation. With $x=|\lambda_p|^2$ the matrix element in row $n+d$, column $n$ is
$$
 e^{-x/2}\lambda_p^d\sqrt{n!(n+d)!}
 \sum_{a=0}^n\frac{(-x)^a}{a!(d+a)!(n-a)!},
$$
by normal ordering. Here $d\ge0$ ranges over multiples of six. Pair with the transposed term when $d>0$ and weight by $2n+d+1$ for $G$. For each offset, the $1/(n-a)!$ sums are convolutions of reversed coefficient products with $1/j!$. The real angular factors are computed by powers in $\mathbb Z[\omega]$.

The Weyl law gives
$$
\begin{aligned}
 \|Su\|^2={}&\|(H-E)u\|^2+2\sum_p c_p(G_p-E F_p)\\
 &+\sum_{p,q}c_p c_q\cos\big(\tfrac{\sqrt3}2 h\,\det(p,q)\big)F_{p+q}.
\end{aligned}
$$
This squares the potential before any compression. The phase generally cannot be omitted. Every $p+q$ used here is within shell 8. The 547 points through shell 13 are enumerated by rotating and reflecting $(l-j,j)$ for $0\le j\le l/2$; the code checks disjointness and size.
