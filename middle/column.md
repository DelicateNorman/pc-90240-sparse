# Projecting onto the nearest orbit

On the nonzero triangular lattice let $j$ have value $1/\sqrt6$ on the six shortest displacements and zero elsewhere (a unit normalization in this supplement). Write $P=I-jj^\top$ on the invariant arrays, $b_1=\langle j,b\rangle$, $q=e^{-h/2}$ and $\alpha=\sqrt6(h-1)q$.

Recall pages 2–5: $M_z=2(|z|^2-1)$, $f_z=e^{-|z|^2/2}$, $U b$ is $Vg$ projected off the vacuum by $\Pi$, $C=U^*$ in the real symmetry spaces, $B=M C A^{-1}$. Put
$$
 K=BU,\qquad v_1=A^{-1}Uj,\qquad d_1=\langle j,Kj\rangle .
$$
The needed estimates are
$$
 d_1>.997,\quad 2(h-1)\|v_1\|<1.12,\quad
 |PKj|<.02,\quad \|j^\top K P\|<.007.
$$
The last follows from the third: $M^{-1}K=CA^{-1}U$ is symmetric and the ratio $(h-1)/(|z|^2-1)$ is below $1/3$ off the first orbit since the next squared length is $3h$.

Define $p_n=6e^{-h}h^n/n!$. By sixfold symmetry the only surviving entries of $Uj$ are $\sqrt{p_n}$ for positive multiples of six. Thus
$$
 d_1=(h-1)\sum_{6\mid n,\,n>0} p_n/n,\qquad
 4(h-1)^2\|v_1\|^2=(h-1)^2\sum_{6\mid n,\,n>0} p_n/n^2 .
$$
[orbit.py](orbit.py) uses 3560 closed intervals of length $.002$ starting at $10.88$, including the final endpoint 18. It encloses $p_n$ by the recursion $p_n=p_{n-1}h/n$ from $p_0=6q^2$. Use $n<120$ here and on M9. Each omitted series is bounded by $\sum_{n\ge120}6\cdot18^n n^4/n!<10^{-20}$ (first term doubled).
