# Price of the triangular probe

For $s<1$ put $d=.997\sqrt{1-s^2}-L_*$. If $d>0$ then $b_1>0$: a nonpositive coefficient would give $|\alpha-d_1 b_1|\ge d_1 |b_1|>\beta L_*$. Thus
$$
 \alpha/\beta\ge d,\qquad b_1/\beta\ge\sqrt{1-s^2}.
$$
Replace $b_*$ by the smaller of itself and $2.45(l-1)e^{-l/2}/d$. If $d\le0$ skip this last replacement. These are successive enclosures of the same infinite-dimensional solution, not approximations to a truncated solution.

[bootstrap.py](bootstrap.py) applies 25 passes of M4–M6 to 712 strips of length $.01$, directed outwards. The final estimates, using the last $U_0,Z$ already computed, are
$$
\begin{gathered}
 \beta<.113,\quad s<.162,\quad Y<1.045,\quad D<.26,\\
 Z<.194,\qquad U_0<.073,\qquad
 d>.935,\qquad \alpha b_1/\beta^2>.92.
\end{gathered}
$$

Write $m_*=m(\Delta_h)$. Feasibility gives $\langle w,Vw\rangle=0$ and the vacuum component of the ground equation gives $4m_*=2\mu=\langle b,f\rangle-\langle u,Vu\rangle$. Since $|f|\le 2.45 q$ by the page 2 sum ($6+96he^{-h}/(h-1)<2.45^2$), we get on each strip with $k=2.45/d$
$$
 \frac{m_*}{he^{-h}}
 \le\frac14\left[2.45 k(1-1/r_+)+D U_0 k^3
 \frac{(l-1)^3}{l}e^{-l/2}\right]<1.50 .
$$
Here $\beta\le k(h-1)q$ and the cubic factor with exponential is decreasing. The upper bounds were also recalculated with six different strips and rational arithmetic (M14).
