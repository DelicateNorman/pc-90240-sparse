# Center cost and short-vector exclusion

Use $\|v\|_H^2=\langle v,Hv\rangle$. From $\langle w,V(b)w\rangle=0$ and the vacuum equation,
$$
 2\mu=\langle b,f\rangle-\langle u,V(b)u\rangle,\qquad
 |\langle u,V(b)u\rangle|\le .46(1.02\beta)^2\beta/12 <.04\beta^3 .
$$
Here $V(b)$ preserves real number coefficients. Thus
$$
 m_*=\mu/2\le(2.67\cdot2.45/4+.01\cdot2.67^3 h^2 q)h e^{-h}
 <1.66\,h e^{-h}.
$$
Likewise $\mu\le.001\beta$ and $\mu\le.55\beta^2/(h-1)$ by page 7. Since $\langle u,Au\rangle=\mu(1+\|u\|^2)$ and $H\le(13/12)A$ on $X$, we obtain $\|u\|_H\le.189\beta$.

## A competing lattice with a short vector

Let $x$ now be the squared shortest length. We show $m(\Lambda)\ge1.85\,h e^{-h}$ when $x\le h-1.65$. For $x\le12$ the trace distance to the vacuum gives $\langle N\rangle\ge e^{-x}/4$ (the trace norm distance of the two pure projectors is at most $2\sqrt{\langle N\rangle}$).

Otherwise rotate the shift to $\sqrt x$. Add $d(W_{\sqrt x}+W_{-\sqrt x})/2$ to $N$, with $d=.85x e^{-x/2}$. Put $E=.4x e^{-x}$. Since $d+E<.03$, positivity after subtracting $E$ holds on odd levels. On even levels complete the square off the vacuum as in [#2490](https://github.com/OpenRSI-Foundation/physics-commons/issues/2490). The even vacuum complement has lower bound $N-d-E$, and the vacuum column there has entries $d e^{-x/2} x^{n/2}/\sqrt{n!}$. Thus the vacuum Schur lower bound is
$$
 d e^{-x/2}-E-d^2 e^{-x}\sum_{n\ge2,\ n\ {\rm even}}
 \frac{x^n}{n!(n-d-E)}.
$$
The sum including $e^{-x}$ is bounded by $1.02(1/2+1/x)/x$, using $1/n\le 1/(n+1)+2/((n+1)(n+2))$ and summing with $\sinh x,\cosh x-1$. So the bound is positive. Finally $E\ge.4(h-1.65)e^{1.65-h}>1.85h e^{-h}$.
