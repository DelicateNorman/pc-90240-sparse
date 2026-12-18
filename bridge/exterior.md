# Excluding the noncompact end

For $d\ge.30$ the squared shortest length $x$ is at most $.661 h$. Otherwise the trace on B10 is at most $(2/3)(p+.75/p)$ on $[.661,1]$, strictly below $1.09/.91$ by testing both endpoints of this convex function.

Set $f=e^{-.661 h/2}$, $a_0=2.5f$, $e=1.25 f^2$. Rotate the shortest displacement to $\sqrt x$. In laboratory coordinates compare against
$$
 N+a_0(W_{\sqrt x}+W_{-\sqrt x})/2-e .
$$
The cosine has zero expectation on feasible probes. Since $a_0+e<.3$, the odd block is positive and the even vacuum complement dominates $N-.3$. The off-diagonal vacuum column at even $n\ge2$ has entry $a_0 e^{-x/2} x^{n/2}/\sqrt{n!}$. Complete the square there. The remaining scalar lower bound is
$$
 a_0 e^{-x/2}-e-a_0^2 G(x),\qquad
 G(x)=e^{-x}\sum_{n\ge2,\ n\ {\rm even}}\frac{x^n}{n!(n-.3)} .
$$
We use $G(x)\le.2$ on $[0,22]$, already verified in [M8](../middle/far.md) by [far.py](../middle/far.py) and independently in [M14](../middle/audit.md) by [rational.py](../middle/rational.py). This suffices since $.661h<22$. The scalar is at least $(2.5-1.25-.2\cdot2.5^2) f^2=0$.

Consequently $m(\Lambda)\ge e$. On strip $i$, bound $e$ from below at $h=((106+2i)/40)^2$. Bound $m_*$ above by $(\overline E_i+\epsilon-1)/2$, where $\overline E_i$ is the absolute coefficient sum for $E$. [margins.py](margins.py) obtains
$$
 m(\Lambda)-m_*>.0005
$$
throughout this region.
