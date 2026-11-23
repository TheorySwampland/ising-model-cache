# A relative finite-tilt bound fails without the remote deficit

Status: an exact obstruction in connected, homogeneous, nearest-neighbor finite Ising laws. It rules out bounding the finite-tilt mixed deficit solely by its initial mixed fourth cumulant. It does not rule out an estimate retaining the fourth deficit of a common positive outer source, or an estimate using additional properties of the full critical state.

Use the frozen-source convention of [quadratic-tilt-response, (Q1)–(Q8)](quadratic-tilt-response.md). In particular,
\[
v=\langle M^2\rangle_0,\quad F_X=\langle XM\rangle_0,\quad
\langle f\rangle_s=\frac{\langle f e^{sM^2/2}\rangle_0}
{\langle e^{sM^2/2}\rangle_0},\quad \lambda=sv\in(0,1),
\]
\[
E_s(X,Y)=G_{XY}(0)+\frac{sF_XF_Y}{1-sv}-G_{XY}(s),
\qquad Q_0(X,Y)=-\kappa_{4,0}(X,Y,M,M).
\tag{R1}
\]
The first derivative is \(E'_0=Q_0(X,Y)/2\). The natural comparison to the initial response is therefore \(E_s/s\), although the example below also excludes a relative upper bound on \(E_s\) itself.

## 1. A connected path with the same remote source

Fix \(t=\tanh\beta\in(0,1)\), integers \(L\ge2\), \(R\ge1\), and the induced subgraph of \(\mathbb Z^3\)
\[
\{(0,k,0),(L,k,0):0\le k\le R\}
\ \cup\ \{(j,R,0):1\le j\le L-1\}.
\tag{R2}
\]
It is a U-shaped path. Every edge has the same coupling \(\beta\), and the boundary is free. Label
\[
x=(0,0,0),\quad a=(0,R,0),\quad b=(L,R,0),\quad y=(L,0,0),
\qquad X=\sigma_x,\quad Y=\sigma_y,\quad M=\sigma_a+\sigma_b.
\]
The three successive path lengths are \(R,L,R\). Thus the near separation is \(L\), and both far spins have distance at least \(R\) from the near set. One may fix any rational \(\rho\in(0,1)\) and take integer multiples with \(L/R=\rho\).

Put \(p=t^R\), \(c=t^L\). Independent bond variables on a zero-field free path give
\[
\mathbb P(\sigma_a=\alpha,\sigma_b=\gamma)=\frac{1+c\alpha\gamma}{4},
\quad E[X\mid\sigma_a,\sigma_b]=p\sigma_a,
\quad E[Y\mid\sigma_a,\sigma_b]=p\sigma_b.
\tag{R3}
\]
The two arms are conditionally independent given \(\sigma_a,\sigma_b\). Hence
\[
F_X=F_Y=p(1+c),\quad v=2(1+c),\quad G_{XY}(0)=p^2c,
\quad \operatorname{Cov}_0(XY,M^2)=2p^2(1-c^2).
\]
In particular,
\[
\frac{Q_0(X,Y)}2=2p^2c(1+c),\qquad
K_0:=\frac{Q_0(X,Y)}{2F_XF_Y}=\frac{2c}{1+c}.
\tag{R4}
\]
These are exact identity-subtracted covariances; no unsubtracted near-pair expectation is being treated as the even response.

Since \(M^2/2=1+\sigma_a\sigma_b\), the tilt adds the ferromagnetic coupling \(s\) between the same two far spins and changes no arm conditional law. With \(u=\tanh s\),
\[
c_s=\frac{c+u}{1+cu},\qquad
G_{XY}(s)=p^2c_s,\qquad F_X(s)=F_Y(s)=p(1+c_s).
\tag{R5}
\]
No normalizing gain or source coefficient is recomputed in (R1).

## 2. The finite deficit has a positive floor absent initially

Fix one \(\lambda\in(0,1)\) throughout the sequence and set
\(s=s_L=\lambda/[2(1+c)]\). Substitution into (R1) gives
\[
\frac{E_s(X,Y)}{p^2}
=\frac{s(1+c)^2}{1-\lambda}
-\frac{(1-c^2)\tanh s}{1+c\tanh s}.
\tag{R6}
\]
The normalized finite Gram entry is consequently
\[
\boxed{\displaystyle
K^{(\lambda)}
:=\frac{(1-\lambda)E_s(X,Y)}{sF_XF_Y}
=1-(1-\lambda)\frac{1-c}{1+c}
\frac{\tanh s}{s(1+c\tanh s)}
>\lambda+(1-\lambda)K_0.}
\tag{R7}
\]
The strict inequality uses only \(0<\tanh s<s\), \(c>0\), and (R4). In particular \(K^{(\lambda)}>\lambda\), while \(K_0\to0\) as \(L\to\infty\). More quantitatively,
\[
\frac{E_s(X,Y)}{s\,Q_0(X,Y)/2}
>\frac{\lambda(1+c)}{2c(1-\lambda)},\qquad
\frac{E_s(X,Y)}{Q_0(X,Y)/2}
>\frac{\lambda^2}{4c(1-\lambda)}.
\tag{R8}
\]
Both ratios diverge, independently of the arm length. Thus no finite constant depending only on \(\lambda\) can give either proposed relative upper bound on all such ferromagnetic laws. This uses connected graphs with one common nearest-neighbor coupling, not a zero coupling between artificially independent components.

## 3. The leading missing term is a remote fourth response

The exact formula has a transparent limit after dividing by \(p^2\). First send \(c=t^L\to0\) at fixed \(\lambda\); then expand as \(\lambda\downarrow0\). It gives
\[
\begin{split}
\lim_{c\to0}\frac{E_s(X,Y)}{p^2}
&=\frac{\lambda}{2(1-\lambda)}-\tanh(\lambda/2)
=\frac{\lambda^2}{2}+\frac{13\lambda^3}{24}+O(\lambda^4),\\
\lim_{c\to0}K^{(\lambda)}
&=1-(1-\lambda)\frac{\tanh(\lambda/2)}{\lambda/2}
=\lambda+\frac{\lambda^2}{12}+O(\lambda^3).
\end{split}
\tag{R9}
\]
At \(c=0\) in the reduced endpoint law, \(\sigma_a,\sigma_b\) are independent signs, so
\[
\kappa_4(M)=8-3\cdot2^2=-4,\quad
\kappa_4(X,Y,M,M)=0,\quad
\kappa_4(X,M,M,M)=\kappa_4(Y,M,M,M)=-2p.
\tag{R10}
\]
The last identities follow from (R3) and multilinearity. Also
\(\kappa_6(X,Y,M,M,M,M)=0\): after expanding the four copies of \(M\), each cumulant contains spins from both independent endpoint groups.

For completeness, expanding the six-point moment in (Q10) into its even cumulant partitions gives the exact initial identity
\[
\begin{split}
E''_0(X,Y)={}&-\tfrac14\kappa_6(X,Y,M,M,M,M)
-v\kappa_4(X,Y,M,M)\\
&-F_Y\kappa_4(X,M,M,M)-F_X\kappa_4(Y,M,M,M).
\end{split}
\tag{R11}
\]
Indeed \(\operatorname{Cov}(XY,M^4)\) consists of the six-cumulant, six terms
\(v\kappa_4(X,Y,M,M)\), four terms of each mixed fourth cumulant times the remaining gain, and twelve terms \(F_XF_Yv\). Subtracting \(2v\operatorname{Cov}(XY,M^2)\) and dividing by four yields (Q10); subtracting that derivative from the rank-one update proves (R11).

By (R10), (R11) equals \(4p^2=-p^2\kappa_4(M)\) in the reduced independent-endpoint law. Therefore
\[
E_s(X,Y)=-\tfrac12p^2\kappa_4(M)s^2+O(p^2s^3)
=2p^2s^2+O(p^2s^3).
\tag{R12}
\]
The initial mixed fourth deficit has vanished, but the remote fourth deficit and its mixed responses have not. The normalized finite entry is accordingly of order \(\lambda\). A relative estimate involving only \(Q_0(X,Y)\) discards this real contribution. In particular the additive perturbation budget in the previous lemma cannot be removed by such an estimate merely by applying positive-polynomial inequalities more sharply.

## 4. The macroscopic physical weight vanishes in this example

Let \(N=2R+L+1\) be the number of vertices. Choose a fixed smooth nonnegative outer profile \(g\) equal to one on \([-1,1]^3\), and put
\(X_{L,R}^{\rm outer}=\sum_z g(z/(L+R))\sigma_z=\sum_z\sigma_z\).
The exact path two-point function gives
\[
V_{L,R}:=\operatorname{Var}(X_{L,R}^{\rm outer})
=N+2\sum_{d=1}^{N-1}(N-d)t^d,
\qquad N\le V_{L,R}\le N\frac{1+t}{1-t}.
\tag{R13}
\]
The positive coefficient arrays of \(X,Y,M\) are each dominated by this outer plateau array. Nevertheless their actual crossed Wick weight obeys
\[
\boxed{\displaystyle
\frac{2F_XF_Y}{V_{L,R}^2}
=\frac{2t^{2R}(1+t^L)^2}{V_{L,R}^2}
\le\frac{8t^{2R}}{(2R+L+1)^2}\longrightarrow0.}
\tag{R14}
\]
This holds also with \(L/R=\rho>0\) fixed. A common deterministic normalization of all coefficient arrays leaves this ratio unchanged. The finite normalized deficit in (R7) is thus supported on a vanishing physical Wick weight.

The graph has one-dimensional volume growth and exponential correlation decay at every fixed finite \(\beta\). Setting its coupling parameter equal to the exact \(\beta_c(\mathbb Z^3)\) does not make it the critical infinite-volume three-dimensional free state. The critical SQ gain and density comparisons are absent. There is no contradiction with the sought non-Gaussian subsequence or with a possible stronger estimate using the original critical outer-envelope Binder.

Within each comparison the remote source is exactly the same \(M\), and \(\lambda\) is fixed before the large-length limit. No simultaneous-dilation identity, near-fusion iteration, numerical exponent, or CFT input is used. The obstruction is specifically to a universal finite-law bound based on the single initial mixed entry \(Q_0(X,Y)\).

## Verification

Run `uv run python script/verify_relative_tilt.py`. It enumerates three actual induced U-shaped path laws with \(t=1/5\), tilts them using integer weights with \(\tanh s=1/10\), and checks (R3)–(R5), the initial mixed cumulant, and the exact outer variance. It also certifies a positive lower bound on the finite deficit using \(s>1/10\). It never identifies \(s\) with a rational number; the fixed-\(\lambda\) divergence and the all-size physical-weight estimate are the analytic statements (R7)–(R14).
