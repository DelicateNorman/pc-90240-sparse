# Two shortest directions

Let $x$ be the squared length of a shortest vector. If $x\le h-2$ then $m(\Lambda)\ge1.56 h e^{-h}$. Indeed, use the page 8 vacuum bound for $x\le6$. For $6\le x\le h-2$ repeat the one-cosine Schur comparison on that page with $d=.7x e^{-x/2}$ and $E=.3x e^{-x}$. Then $d+E<.22$, so the even series with its Gaussian factor costs at most $(1/2+1/x)/(.89x)$. The Schur margin divided by $xe^{-x}$ is at least $.7-.3-.7^2(2/3)/.89>0$. Finally $.3(1-2/h)e^2>1.56$.

Suppose $x>h-2$. Write $z_1,z_2$ for the reduced basis, $x_1=x,\ x_2=|z_2|^2$, $\kappa=\Re(\bar z_1z_2)\in[0,x/2]$. With $p=x/h$, $v=x_2/h$, and mate projection $a\in[0,1/2]$, page 9 gives
$$
 .815<p\le1,\qquad p\le v=pa^2+3/(4p)<1.14 .
$$
Thus $8.88\le x_i\le22$. Add to $N$ the zero-expectation operator
$$
 J=\sum_{i=1}^2 d_i(W_{z_i}+W_{-z_i})/2,\qquad
 d_i=(x_i-1)e^{-x_i/2}.
$$
Here $d_i$ are the two cosine coefficients, unrelated to M2's scalar $d_1$. We have $d_1+d_2+1.56h e^{-h}<.3$. The odd block of $N+J-1.56h e^{-h}$ is positive. The even vacuum complement dominates $N-.3$ there. With
$$
 G(y)=e^{-y}\sum_{n\ge2,\, n\ {\rm even}}\frac{y^n}{n!(n-.3)}
$$
the corresponding diagonal Schur costs are $d_i^2 G(x_i)$, by the number expansion of $Jg$.
