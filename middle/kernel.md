# The rest of the first column

For $z\in\Delta_h$, $|z|^2=mh$, $\theta=\arg z$, the coefficient of $Kj$ is
$$
 F_m(h,\theta)=\sqrt6(mh-1)e^{-(m+1)h/2}
 \sum_{6\mid n,\,n>0}\frac{(h\sqrt m)^n\cos(n\theta)}{n!\,n}.
$$
Indeed this is $M_z$ times the real part of the coherent overlap with $v_1$. Removing $j$ leaves the second shell, with six points each of $m=3,4$, and all higher shells. For $m=3$ the cosines are $(-1)^{n/6}$ and for $m=4$ they are one.

To avoid cancellation errors on the second shell, evaluate at each interval midpoint through $n=174$. The tail starting at 180 is below $2\cdot200\cdot36^{180}/180!<10^{-20}$. On each interval
$$
 |F'_m|\le2.5|F_m|+.09 .
$$
Indeed the logarithmic derivative of the prefactor has absolute value at most $2.5$. Differentiating the sum cancels $n$ and divides by $h$. The series after cancellation is the real part of the average of six exponentials with arguments $h\sqrt m e^{i(\theta+k\pi/3)}$, minus one. Their real exponents are at most $3h/2$ or $2h$ respectively. Thus this contribution is bounded by $8\sqrt6 e^{-h/2}<.09$. The mean value theorem bounds the supremum by the midpoint absolute bound plus $.00009$, all divided by $.9975$.

On shell $l\ge3$ the absolute exponential series and $n\ge6$ give a bound for that shell's sequence norm:
$$
 \frac{\sqrt{6l}}{\sqrt6}hl^2 \exp[-h(\sqrt{.75}\,l-1)^2/2].
$$
Each bound decreases in $h$, their ratios are below $.01$ and their sum at $10.88$ is below $.0002$. Combining with the second shell in [orbit.py](orbit.py) gives $|PKj|<.02$.
