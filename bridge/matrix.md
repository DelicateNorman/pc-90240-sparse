# Explicit polynomial models

Use $x=d/.30\in[0,1]$ and the strip variable $s$ from B2. Write $u_L$ for $u$ through level 42. In $T^0_d$ and $(B+dE)u_L$, approximate every displacement by its degree 11 Taylor polynomial at $s=0$. Keep **all** resulting coefficients of $s$, including products with the trial data. Project the output onto even levels through 158, calling the models $\widehat T,\widehat b$. The input columns for $\widehat T$ are even levels through 42.

Here is the matrix construction in [shape.py](shape.py). For the shift indexed by $p$, let $r=|z_p|(105+2i)/40$, $\delta_p=|z_p|/40$. On the real axis its radial Taylor columns are
$$
 W_r\,(\delta_p(a^\dagger-a))^k|n\rangle/k!.
$$
For $k=0$ build columns starting from the displaced vacuum by applying $(a^\dagger-r)/\sqrt{n+1}$ to column $n$. Use input levels through $42+11$ and all output levels from 0 through 159 in this step. No higher output is needed as the raising recurrence only reads the current and previous rows. Successive Taylor orders combine adjacent input columns, costing one input level per order.

Restore directions using the factor $e^{i(m-n)\arg z_p}$ for output level $m$, input $n$. Dihedral orbits in $V(c)$ retain $m-n$ divisible by six, weighted by the orbit size times $\cos((m-n)\arg z_p)$. For $P_\phi$ the coefficient of $\eta$ retains $m-n\equiv2$ modulo six, with factor $-3.75 c_1$ on the nearest radial matrix. For $\bar\eta$ use $-2$ modulo six. The two harmonics also include the corresponding ladder terms of $L$.

In $\widehat T$ the powers in $(x,\eta)$ are $(0,0),(1,\pm1),(2,0)$; the degree in $s$ is at most 18. In $\widehat b$ use $(0,\pm1)$ from $B$ and $(1,0)$ from $dE$, with degree at most 25 in $s$.
