# Angular gain

Write $s_t=h\sinh(t)/2$, $c_t=h(\cosh(t)-1)/2$. Then
$$
 0\le s_t<1.54,\qquad 0\le c_t=s_t\tanh(t/2)
 \le \min\{s_t^2/10.88,.085s_t\}.
$$
We use the analogue of page 10
$$
 \frac{1}{6}\sum_{\rm nearest} e^{-|Tz|^2/2}\ \ge\ q(1+.11s_t^2).
$$
Here $T$ is the final stretch including any left rotation. Dividing through by $q e^{-c_t}$, the left side becomes the mean of $e^{-s_t d_i}$ for the direction cosines $d_i=\cos(\theta+2\pi i/3)$, $0\le\theta\le\pi/3$, $i=0,1,2$. This covers all axes by permutation and reflection.

[near.py](near.py) uses 256 equal closed cells in each of the two variables, angle and $s=s_t$. On a cell $l\le s\le r$ put
$$
 k=\min(1/10.88,.085/l),\qquad p=k r^2
$$
with the second entry omitted at $l=0$. Thus $c_t\le ks^2$. Cancel the exact linear sum and divide by $s^2$, using limits at zero. It suffices that
$$
 \frac13\sum_i d_i^2 R(-sd_i)>.11 e^p+k(e^p-1)/p,\qquad
 R(x)=\frac{e^x-1-x}{x^2}.
$$
Use monotonicity of $(e^p-1)/p$ and of $R(x)=\int_0^1(1-v)e^{vx}\,dv$. For the latter take the lower endpoint of the argument, using $e^{-10^{-12}}/2$ when its magnitude is below $10^{-12}$. All interval boxes pass. For an independent polynomial verification see M14.
