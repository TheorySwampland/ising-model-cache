# Two moving endpoints do not fix the signed potential

Status: an exact two-walk representation, an averaged collision bound, and an exact finite-Ising obstruction to a universal sign after averaging. None gives the critical lower bound (N18) in [the stopped-scale lemma](stopped-scale-response.md). The auxiliary walks represent the original same-source kernel; they are not random currents.

## 1. Move both endpoints while preserving the far source

Keep exactly the same nonnegative far magnetic source \(M\), responses \(F_x\), normalized DSS kernel \(K_{xy}\), transition matrix \(P\), and off-diagonal forcing \(J_{xy}\) as in (N1), (N3), and (N7) of the stopped-scale lemma. In particular
\[
(I-P)_xK_{xy}=J_{xy}\quad(x\ne y),\qquad K_{xx}=1,
\]
\[
J_{xy}=-\frac{\operatorname{Cov}(B_x\sigma_y,M^2)}{2F_xF_y},
\qquad m_x=F_x\sum_{z\sim x}F_z,\quad c_{xz}=F_xF_z.
\tag{T1}
\]
All sites used before stopping lie outside \(\operatorname{supp}M\).

Let \(X_t,Y_t\) be independent continuous-time walks, each with jump rate one and jump matrix \(P\). For a finite near domain \(\Omega\), stop at
\[
\tau=\inf\{t\ge0:X_t=Y_t\text{ or }X_t\notin\Omega\text{ or }Y_t\notin\Omega\}.
\tag{T2}
\]
Off the diagonal, their joint nonnegative generator applied to \(K\) is
\[
[(I-P)_x+(I-P)_y]K_{xy}=J_{xy}+J_{yx}.
\tag{T3}
\]
The bounded stopped recurrence, or Dynkin's formula followed by finite-domain absorption, gives
\[
K_{xy}=H_2(x,y)+A_2(x,y)+N_2(x,y),
\tag{T4}
\]
where
\[
\begin{split}
H_2(x,y)&=\mathbb P_{x,y}(X_\tau=Y_\tau),\\
A_2(x,y)&=E_{x,y}[K_{X_\tau,Y_\tau};X_\tau\ne Y_\tau],\\
N_2(x,y)&=E_{x,y}\int_0^\tau[J_{X_t,Y_t}+J_{Y_t,X_t}]\,dt.
\end{split}
\tag{T5}
\]
At an initially equal pair, \(H_2=1\) and \(A_2=N_2=0\); there is no unaccounted repeated-site insertion. Simultaneous jumps have probability zero, so an exit does not simultaneously create an exterior collision.

Average all three terms under \(\mu\otimes\mu\). With \(D(\mu)=\sum\mu_x\mu_yK_{xy}\), one gets
\[
D(\mu)=\mathcal H_2+\mathcal A_2+\mathcal N_2.
\tag{T6}
\]
If \(1-\mathcal H_2>0\), the positive exit-weighted response
\[
\eta_{\rm exit}^{(2)}=\frac{1-\mathcal H_2-\mathcal A_2}{1-\mathcal H_2}\in[0,1]
\]
satisfies the exact same-source relation
\[
\eta_{\rm in}=(1-\mathcal H_2)\eta_{\rm exit}^{(2)}-\mathcal N_2,
\qquad \eta_{\rm in}=1-D(\mu).
\tag{T7}
\]
This identity has no extra factor two: each endpoint jumps at rate one, and both forcings occur in (T5).

## 2. The moving collision still costs only \(O(1/r)\)

Assume on all edges meeting \(\Omega\) that
\[
ah^2\le c_{xz}\le bh^2,
\qquad \mu\ge0,\quad\sum_x\mu_x=1,\quad\|\mu\|_\infty\le Ar^{-3}.
\tag{T8}
\]
Then
\[
\boxed{\mathcal H_2\le C(b/a)(1+A)/r.}
\tag{T9}
\]
Here \(h\) cancels, and no pointwise heat-kernel theorem is needed.

For the proof, first kill the two independent walks only when either leaves \(\Omega\); do not yet stop on meeting. Let \(S_t=e^{-tL_D}\) be the killed single-walk semigroup, where
\(L_D=I-P_\Omega=m^{-1}L_c\). Put \(f_x=\mu_x/m_x\). Reversibility gives the surviving one-walk probability
\[
q_t(z)=\sum_x\mu_xS_t(x,z)=m_z(S_tf)(z).
\]
The expected collision local time before either exit is
\[
I=\int_0^\infty\sum_zq_t(z)^2\,dt.
\]
At a first meeting, both walks remain at that site until the next jump. This holding time has mean \(1/2\), including if the next jump exits. The strong Markov property therefore gives \(\mathcal H_2\le2I\). This also covers a meeting at time zero.

Since \(m_z\le6bh^2=:m_{\max}\), self-adjointness and the spectral integral imply
\[
\begin{split}
I&\le m_{\max}\int_0^\infty\|S_tf\|_{\ell^2(m)}^2\,dt\\
&=\frac{m_{\max}}2\langle f,L_D^{-1}f\rangle_{\ell^2(m)}
 =\frac{m_{\max}}2\langle\mu,L_c^{-1}\mu\rangle.
\end{split}
\]
Consequently
\[
\mathcal H_2\le6bh^2\langle\mu,L_c^{-1}\mu\rangle
\le6(b/a)\langle\mu,L_0^{-1}\mu\rangle,
\tag{T10}
\]
where the final inverse is the killed unit-conductance inverse. Its quadratic form is bounded by the whole-space three-dimensional Green form. The low/high-frequency split at \(|k|=r^{-1}\), using \(|\widehat\mu|\le1\) and \(\sum\mu_x^2\le Ar^{-3}\), gives
\(\langle\mu,L_0^{-1}\mu\rangle\le C(1+A)/r\), exactly as in [the single-target contact proof](contact-bound.md). This proves (T9).

On the actual critical SQ geometry the inherited comparison \(F_x\asymp h_R\) supplies (T8), so collision vanishes for \(r=\rho R\). This pays only the contact contribution. It gives neither the sign nor a positive lower bound for \(\mathcal N_2\).

## 3. A precise geometric loss

Unlike the original one-moving-endpoint construction, stopping when either endpoint leaves the concentric \(3r\)-cube does **not** force the output pair into the \([r+1,2r]\) shell. The other endpoint may first move close to the same boundary, leaving output separation as small as one. Thus (T7) alone is not a doubling comparison of pair separation.

Stopping instead when the relative displacement reaches a prescribed larger radius would fix this part of the geometry, but the pair center could leave the near observation window before that event. Controlling this additional escape, while retaining the same far readout and normalization, is a separate estimate. No such estimate is used or claimed here. The original stopped-scale lemma retains its deterministic shell advantage.

## 4. Positive averaging does not restore a universal sign

The following calculation uses the exact finite Ising graph from [the residual-sign counterexample](residual-sign.md): vertices
\[
(u,v,0),\quad u,v\in\{0,1,2\},
\]
numbered \(3u+v\), and three additional leaves
\((3,1,0),(2,1,1),(2,1,-1)\), each adjacent only to vertex \(7\). Include all nearest-neighbor edges of this induced subgraph, with common \(t=\tanh\beta=1/5\), free boundary, and zero field. The root \(7\) has degree six.

For this calculation change the common far readout to
\[
M=\sigma_3+\sigma_4,
\qquad x=7=(2,1,0),\quad y=6=(2,0,0),
\qquad\Omega=\{6,7\}.
\tag{T11}
\]
The coordinate plane \(u=3/2\) separates both near points from the two source sites. This is a finite local diagnostic, not a fixed-ratio critical scaling example.

Exact spin summation yields
\[
F_x=\frac{183762}{614425},\qquad F_y=\frac{35802}{122885},
\qquad K_{xy}=\frac{2638651}{4685931},
\]
\[
J_{xy}=-\frac{202706000}{1036951232967}<0,
\qquad J_{yx}=0.
\tag{T12}
\]
The zero is structural. Vertex \(y=6\) has degree two. Its conditional mean is exactly
\(\tanh(\beta(\sigma_3+\sigma_7))
=t(\sigma_3+\sigma_7)/(1+t^2)\).
The same coefficient equals \(F_y/(F_3+F_7)\), so \(B_y=0\) and hence \(J_{yx}=0\).

For any strictly positive product starting weight \(\mu\otimes\mu\) on these two vertices, a distinct initial pair is absorbed at the first jump: that jump either creates a collision or leaves \(\Omega\). Its holding time has mean \(1/2\). The two ordered distinct pairs together have probability \(2\mu_x\mu_y\). Therefore
\[
\boxed{\mathcal N_2
=\mu_x\mu_y(J_{xy}+J_{yx})<0.}
\tag{T13}
\]
This conclusion includes positive weights derived from a reversible measure or a positive Dirichlet eigenvector. Merely changing to these weights cannot change the sign in this example.

For the uniform law, the exact values are
\[
\begin{split}
\mathcal N_2&=-\frac{50676500}{1036951232967},\\
\eta_{\rm in}&=\frac{1023640}{4685931},\\
\mathcal H_2&=\frac{1038613409}{1760585892},\\
\mathcal A_2&=\frac{31006083901643}{161764392342852}.
\end{split}
\tag{T14}
\]
They obey \(D=\mathcal H_2+\mathcal A_2+\mathcal N_2\) and
\(0\le\mathcal A_2\le1-\mathcal H_2\). To reproduce the arithmetic, sum all \(2^{12}\) configurations with the integer weight
\(w(\sigma)=\prod_{\{i,j\}}(5+\sigma_i\sigma_j)\).
For each site compute \(F_i=\sum w\sigma_iM/\sum w\), then
\[
K_{ij}=1-\frac{\langle\sigma_i\sigma_jM^2\rangle-
\langle\sigma_i\sigma_j\rangle\langle M^2\rangle}{2F_iF_j},
\quad
J_{ij}=K_{ij}-\sum_{z\sim i}\frac{F_z}{\sum_{w\sim i}F_w}K_{zj}.
\]
No numerical approximation enters (T12)–(T14). The separate [exact two-walk verifier](../script/verify_two_walk.py) evaluates the displayed quantities using integer sums and `Fraction`, checks every fraction in (T12)–(T14), verifies the stopped relation by the explicit first-jump law, and checks the stochastic and reversible normalization of \(P\). It also reuses the existing local-equation verifier to check both forcings independently through their conditional-spin covariances. Running `uv run python script/verify_two_walk.py` passed. The existing verifier was not changed.

This disproves a **universal averaged sign** obtained merely by symmetrizing the local equation and moving both endpoints. It does not disprove a critical macroscopic inequality on a thick buffered cube; the domain in (T11) is microscopic, and (T14)'s collision probability is not small. Any proposed extension must use an additional global critical estimate.

## 5. What a reversible heat average actually cancels

For comparison, take a finite near domain \(V\) and form a reflecting version \(\widehat P\) of \(P\): keep transitions between vertices of \(V\) and put the missing probability into a self-loop. This preserves the reversible weights \(m_x\). Let
\(\widehat L=I-\widehat P\), \(S_t=e^{-t\widehat L}\), and \(Z_m=\sum_{x\in V}m_x\). Define actual unit-gain positive sources
\[
U_t(x)=\sum_{y\in V}S_t(x,y)\sigma_y/F_y,
\qquad \langle U_t(x)M\rangle=1.
\]
The stationary average of their normalized even response is
\[
\eta_{
\rm heat}(t)=1-\frac1{Z_m}\sum_xm_x\left\|\sum_yS_t(x,y)v_y\right\|^2.
\tag{T15}
\]
Self-adjointness gives
\[
\eta'_{\rm heat}(t)
=\frac2{Z_m}\sum_{\{x,z\}\subset V}c_{xz}
 \|(S_tv)_x-(S_tv)_z\|^2\ge0.
\tag{T16}
\]
Equivalently, the two endpoints have joint law
\(\Pi_t(x,y)=m_xS_{2t}(x,y)/Z_m\), obtained by two independent heat walks from a common stationary start. This correlated pair law is not the product law of a cell average.

Equation (T16) is a genuine cancellation of the total signed derivative. It follows for **any** positive semidefinite Gram kernel and any reversible Markov chain; it supplies no additional Ising control. Replacing \(\widehat L\) by the native local equation also introduces the omitted boundary-edge terms, and diagonal terms include the exact repeated-site correction. Their separate signs do not follow from (T16).

Writing the nonnegative spectral weights of the Hilbert-valued vector field as \(p_\lambda\), normalized by \(Z_m\), gives
\[
\eta_{\rm heat}(t)=\sum_\lambda p_\lambda(1-e^{-2t\lambda}),
\qquad \sum_\lambda p_\lambda=1.
\]
The scale quotient, for \(\eta_{\rm heat}(t)>0\), is exactly
\[
\frac{\eta_{\rm heat}(4t)-\eta_{\rm heat}(t)}{\eta_{\rm heat}(t)}
=\mathbb E_{\nu_t}[e^{-2t\lambda}+e^{-4t\lambda}+e^{-6t\lambda}],
\quad
\nu_t(\lambda)=\frac{p_\lambda(1-e^{-2t\lambda})}{\eta_{\rm heat}(t)}.
\tag{T17}
\]
Uniform comparability of the native conductances controls the heat operator, but not the placement of these kernel-dependent weights. Mass at \(t\lambda\gg1\) makes (T17) small. The same missing quantitative spectral localization survives the use of native reversible weights. Consequently neither (T16) nor the two-walk representation provides the strictly positive multiple of \(\eta_{\rm in}\) required by (N18).
