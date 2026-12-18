# Infinite-dimensional solvability

Here are details of the compactness argument from [the interval proof](https://github.com/DelicateNorman/pc-90240-interval/blob/d1b0c0dc33a1328a49a70da840300f088dcde91e/onto.md), with the estimates needed in the present range.

First $\Gamma$ maps $\operatorname{Dom}H$ pairs boundedly into the weighted sequence space:
$$
 |D\Gamma(v,w)|\le14\|Hv\|\|Hw\|.
$$
In the B7 identity, the two $H$ terms each cost $2.7$ in this estimate by synthesis and reversing the shift if necessary. For the quadrature terms use B3. The sum of the squared $(N+5)^{1/2}$ norms of $Qv,Pv$ has entries $n(n+4)+(n+1)(n+6)\le6(2n+1)^2$. Including the unweighted term gives $2\cdot2.7+.42(12+5)<14$. Thus $DC:X_2\to Y$ is bounded.

The map $H^{-1}U-UD^{-1}:Y\to X_2$ is compact. Indeed, with $R=(Q,P)$, $d_p=\sqrt2(\Re\lambda_p,\Im\lambda_p)$, we have
$$
 HU D^{-1}-U=U_{(H-1)u}D^{-1}+
 2\sum_j U_{R_j u}\operatorname{diag}(d_{p,j}/D_p).
$$
Use displacement conjugation first for finite arrays and then closedness. The diagonal entries tend to zero and the synthesis operators are bounded on ambient spaces.

Also $DCUD^{-1}-CU$ is compact. On the full Gram diagonal $p-q=k$ the change multiplies each entry by $D_{q+k}/D_q-1$, tending to zero as $|q|\to\infty$. The resulting compact diagonals sum in norm by the Gaussian times polynomial decay of trial correlations. Projection onto $Y$ commutes with $D$.

Replacing $S$ by $H$ changes the block map by a compact operator since $X_2$ embeds compactly into $X$. Eliminate $\xi$ and identify $Y_2$ with $Y$ via $D$. The remaining map up to sign is $DCH^{-1}U=CU+$ compact. Thus the block map has index zero and B7 proves surjectivity.
