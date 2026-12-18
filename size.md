# Size and sign of the supporting coefficients

Henceforth $h\ge18$. Write $q=e^{-h/2}$, $a_0=(h-1)q$, $\beta=|b|$, and let $j$ be the indicator of the six nearest points. We need quantitative alignment with $j$.

The page 2 majorant on shells $l\ge2$ for $\sum(x-1)f_z$ is at most $96h e^{-3h/2}<.00003q<.00001a_0$. Hence $|f|\le2.45q$, $|Mf|/2\le2.45a_0$ and the Gram deviations used on page 2 are at most $.00075,.0127$ respectively. For the norm estimates, use the maximum times the sum to bound the squared norm. Thus
$$
\begin{gathered}
 \|U\|\le1.001,\quad \|C_1\|\le1.007,\quad |f|<.00031,\\
 \|BU-I\|\le 2(.00075)+.00031^2+1.007(.064\cdot1.001+.00031)<.067 .
\end{gathered}
$$

The page 5 map preserves the smaller ball of radius $.007$ by
$1.2(2.45a_0+1.27\cdot.007^2)<.007$. Set $r=\max(\|Au\|,\beta)$. The first equation then gives
$r\le1.001\beta+.47r^2$, so $r\le1.02\beta$. In particular $\beta>0$ since the vacuum has no zeros. Using $BUb=Bv-e$ and $\|B\|\le1.52$ gives
$$
 |b-Mf/2|\le .067\beta+(1.52\cdot.47+.80)(1.02\beta)^2<.079\beta .
$$
Thus $\sqrt6 a_0\le1.079\beta$ and the remote tail gives
$$
 |b-a_0 j|\le.08\beta,\quad
 \frac{\sqrt6 a_0}{1.08}\le\beta\le2.67 a_0<.006,\quad
 (h-1)\beta<.1.
$$
In particular $a_0\langle b,j\rangle\ge.92\beta^2$ and the six equal nearest coefficients are positive. All scalar comparisons use monotone upper bounds at $h=18$; see [scalars.py](scalars.py).
