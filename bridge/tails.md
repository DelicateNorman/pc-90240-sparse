# Infinite tail and data norm

For $l\ge14$, put $x_l=3hl^2/4$ and $p_*=138$. In the B4 matrix element, the term $a=n$ has modulus at most
$e^{-x_l/2}x_l^{p_*}/p_*!$: for $x\ge x_l>2p_*$ the two level factors $x^{k/2}/\sqrt{k!}$ increase up to $p_*$, and the entire majorant decreases in $x$. Terms $j$ steps back cost at most $(p_*^2/x_l)^j/j!$ relative to the last. The absolute sum of trial coefficients is below $1.1$. Therefore each shell's weighted sequence norm is at most
$$
 6l\cdot1.1^2(1+2hl^2)e^{-x_l/2+p_*^2/x_l}x_l^{p_*}/p_*!.
$$
The code uses $h=6.76$ in $x_l$ and $10.89$ in the weight. Ratios are bounded above by
$\exp((2p_*+3)/l-3\cdot6.76(2l+1)/8)<1/2$.
Twice the first bound is below $10^{-15}$.

Use the data norm
$$
 \mathcal R(v,e)=\|v\|+|De|+14|e(0)|.
$$
Here $e(0)$ is a scalar, not the unit array. By summing absolute polynomial coefficients, [center.py](center.py) also verifies
$$
\begin{gathered}
 |\|u\|^2-1|<10^{-9},\quad u_0>.999,\quad |E|<1.023,\quad
 \sum |c_p|<1.35,\\
 \|U_{Hu}\|<5.1,\quad
 \left\|\binom{U_{Qu}}{U_{Pu}}\right\|<3.6 .
\end{gathered}
$$
For the last two use B3 with weights $(2n+1)^2B_n$ and $nB_{n-1}+(n+1)B_{n+1}$. Combining the bounds gives
$$
 \mathcal R(Su,(\Gamma(u,u)-e_0)/2)<2.5\cdot10^{-6}.
$$
