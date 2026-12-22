# Electrostatic source transport to actual line and point records

Date: 2026-10-28 (America/Los_Angeles). Eleventh exploration batch, starting from main f3af2a10360d98855dff441eec50ba8e9c18fbc2. The complete root guide, unit ENTRY.md, and both input documents were read. This is a forward author derivation, without an independent review or a historical-priority claim. Other units and frozen Phase 1 remain read-only.

## 1. Outcome

The original positive-source experiment can be carried by a periodic collection of lines, or by isolated retained lattice sites, with a quantitative error. The new ingredient is the energy of a deterministic flow from an entire transverse cell to its retained corner. In transverse dimension \(k=1,2,3\), the paid energy coefficient is
\[
\mathfrak e_1(m)=m^2,\qquad
\mathfrak e_2(m)=m^2\log(2m),\qquad
\mathfrak e_3(m)=m^3.
\tag{SP1}
\]
The logarithm for lines and the volume factor for points come from the discrete Neumann Green function. These orders are optimal for the uniform cell-confined quadratic flow inequality used here.

For the prescribed infinite critical free Ising state, let
\[
w_x=b f((x-c)/R),\quad X=W_w,\quad
V=E X^2,\quad K=-\kappa_4(X),\quad B=K/V^2,
\tag{SP2}
\]
where \(f\) is a fixed nonzero nonnegative \(C^1\) profile with
\[
|f(u)|+|\nabla f(u)|\le C_f(1+|u|)^{-\eta},\qquad \eta>3.
\tag{SP3}
\]
The amplitude \(b>0\) and real center \(c\) are arbitrary. Define a positive source \(Z=W_{\mathcal A_{m,k}w}\) on
\[
Q_{m,k}=(m\mathbb Z)^k\times\mathbb Z^{3-k}.
\tag{SP4}
\]
For \(k=2\) these are parallel lines; for \(k=3\) they are isolated grid points. The precise map is given below. Put
\[
\delta_{R,m,k}=C_f\mathfrak e_k(m)R^{-4/3},\qquad
\epsilon=C_fm/R.
\tag{SP5}
\]
The consequences include
\[
\left|\frac{\operatorname{Var}Z}{V}-1\right|
\le C(\epsilon+\delta_{R,m,k}),
\tag{SP6}
\]
and, under the explicitly adopted signed covariance input,
\[
\boxed{\ 
\sup_{t>0}\left|\frac{H_Z(t)}{H_X(t)}-1\right|
\le C\left(\epsilon+\frac{\delta_{R,m,k}}B\right),\qquad
H_Y(t)=\tfrac12t^2\operatorname{Var}Y-\log Ee^{tY}.
\ }
\tag{SP7}
\]
The same relative bound holds after normalization by the two actual variances. It controls the fourth deficit and all complete \(2<p<4\) pressure-Mellin budgets. All fixed normalized moments and connected scalar responses on bounded real strength intervals have the smaller absolute error \(O_{f,n,T}(\epsilon+\delta_{R,m,k})\).

The retained record can be exactly the spins in \(Q_{m,k}\); no separator faces or auxiliary block moments are needed for these statements. Its actual conditional kernel is retained, however. For lines and points the deleted set has a connected macroscopic component, so no product of finite-cell Ising kernels or local retained action is asserted.

For the original variance-one source \(U=X/\sqrt V\) and the positive retained source \(Y=Z/\sqrt V\), their full-spin tilt laws satisfy the additional all-strength bound
\[
\boxed{\ 
D(\mu_{tU}\Vert\mu_{tY})+
D(\mu_{tY}\Vert\mu_{tU})\le t^2\delta_{R,m,k},
\qquad t\in\mathbb R.
\ }
\tag{SP8}
\]
Thus the actual point-record source experiment has a source-independent zero-field reconstruction kernel with paid relative-entropy loss. This is an averaged statement in the original law; it is not a uniform bound over all point records.

The same information bound also pays the **true conditional predictor** \(M=E[X\mid\mathcal Q_{m,k}]\). The companion generic information-projection theorem in [retained-response-10.md](retained-response-10.md), WS42--WS49, gives whole-strength and complete Mellin retention with error \(O(\delta_{R,m,k}/B)\), without the \(m/R\) shape term. Its proof uses the actual retained kernel and requires no uniform mixing of the connected deleted graph. Section 6 states the exact application.

## 2. Adopted input and provenance

The finite-cell flow estimate and its line/point application are derived here. The following earlier inputs are adopted, with their different roles kept explicit.

* Session 2, [retained-interaction-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/f3af2a10360d98855dff441eec50ba8e9c18fbc2/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/retained-interaction-response.md), blob 44a7316fb9d6aa932db680209e0cf7133264e0c5: Sections 2--4, including RI7, give the original Gaussian edge-flow domination, the existing one-direction plane map, and its source-law transfer. RI48--RI50 give the positive-core cover using translations preserving that plane set and the exact offset average. The relevant sections were read. Those plane constructions are not new here.
* [normalization-08.md](normalization-08.md), OC4--OC12 and OC34--OC43, gives the finite-family compensated Taylor argument for pressure, variance, and laws. Its proof applies to an arbitrary finite number of sources and introduces no factor counting that number. The present application changes the actual retained set and pays its different flow cost.
* [normalization-07.md](normalization-07.md), RS6--RS22, gives the positive-core envelope, actual pressure sublevel gauge, and the separate Lee--Yang differentiation estimate. The signed positive-field covariance order used by that gauge and by (SP8) is the frozen Phase-1 input attributed in [provenance-01.md](provenance-01.md). Public entrywise arbitrary-field comparison is not substituted for it.
* The original broad-profile variance bound \(V\ge c_fb^2R^{13/3}\) is the already adopted source estimate OC30, with its session-2 boundary-load provenance. The inherited original-model Binder growth, for the Gaussian, Poisson, and nonzero positive compact smooth profile classes, is OC31 / PC51--PC55:
\[
\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty.
\tag{SP9}
\]
It is used only to pay the explicit nonlinear-response scale windows in Section 7. The finite-source theorem does not prove that input anew.

The Gaussian edge-flow input, in the normalization needed here, is
\[
E_\mu\exp\!\left(t\sum_e F_e
              (\sigma_{e^-}-\sigma_{e^+})\right)
\le \exp\!\left(C_{\beta_c}t^2\sum_eF_e^2\right).
\tag{SP10}
\]
Initially \(F\) has finite support. Square-summable flows obtained below are extended by source truncation. This is a theorem about the original homogeneous state. It is not applied to an arbitrary conditional or weakened graph.

## 3. A cell-confined flow with the correct transverse cost

Let \(C_m^{(k)}=\{0,\ldots,m-1\}^k\), \(n=m^k\), and let \(L\) be its nearest-neighbor graph Laplacian with free boundary, so each unoriented edge is counted once in its Dirichlet form. For a real coefficient array \(q\), put \(Q=\sum_xq_x\) and
\[
p=q-Q\delta_0.
\tag{SP11}
\]
Its sum is zero. The gradient flow \(F=\nabla L^+p\), where \(L^+\) is the inverse on constants' orthogonal complement, has divergence \(p\) and energy
\[
\sum_eF_e^2=\langle p,L^+p\rangle.
\tag{SP12}
\]
This also minimizes the energy among flows with this divergence: any other flow differs by a divergence-free flow, orthogonal to gradients.

Write \(q^\perp=q-(Q/n)\mathbf1\) and \(d=\delta_0-\mathbf1/n\). Then
\[
\langle p,L^+p\rangle
\le 2\lambda_1(L)^{-1}\|q^\perp\|_2^2
    +2Q^2\langle d,L^+d\rangle.
\tag{SP13}
\]
The first nonzero eigenvalue is at least \(c/m^2\). To pay the second term, use the explicit path eigenvectors and their tensor products:
\[
\lambda_\ell=4\sum_{j=1}^k
 \sin^2\!\left(\frac{\pi\ell_j}{2m}\right),\qquad
0\le\ell_j<m,
\tag{SP14}
\]
\[
|\varphi_\ell(0)|^2\le 2^k m^{-k},\qquad
\lambda_\ell\ge c|\ell|^2/m^2\quad(\ell\ne0).
\]
Consequently
\[
\langle d,L^+d\rangle
=\sum_{\ell\ne0}\frac{|\varphi_\ell(0)|^2}{\lambda_\ell}
\le C_km^{2-k}\sum_{0<|\ell|\le\sqrt{k}m}|\ell|^{-2}
\le C_k\begin{cases}
m,&k=1,\\
\log(2m),&k=2,\\
1,&k=3.
\end{cases}
\tag{SP15}
\]
The lattice sums follow by counting shells of unit width: their summands have order \(r^{k-3}\). Since \(Q^2\le n\|q\|_2^2\), (SP13)--(SP15) give
\[
\boxed{\ 
\sum_eF_e^2\le C_k\mathfrak e_k(m)\sum_{x\in C_m^{(k)}}q_x^2.
\ }
\tag{SP16}
\]
This includes signed arrays and requires no smoothness.

For completeness, these orders are not an artifact of the splitting in (SP13). Take \(q\equiv1\). Its minimum energy is exactly \(n^2\langle d,L^+d\rangle\). In (SP15), restrict each mode to \(0\le\ell_j\le m/2\); there the nonconstant one-dimensional eigenvectors at the corner have squared size bounded below by \(c/m\), and \(\lambda_\ell\le C|\ell|^2/m^2\). This gives matching lower bounds \(cm,c\log(2m),c\) for the three Green diagonals. Dividing the energy by \(\|q\|_2^2=n\) proves the corresponding lower orders in (SP16), for \(m\ge2\). No optimality among all possible retained geometries is claimed.

## 4. Actual positive line and point sources

For \(z\in Q_{m,k}\), set
\[
C_z=z+\{0,\ldots,m-1\}^k\times\{0\}^{3-k},
\qquad
(\mathcal A_{m,k}q)_z=\sum_{x\in C_z}q_x,
\tag{SP17}
\]
and set the other coefficients to zero. These cells partition \(\mathbb Z^3\). The map is positive, preserves total coefficient mass, and is exactly nested:
\[
\mathcal A_{M,k}\mathcal A_{m,k}
=\mathcal A_{m,k}\mathcal A_{M,k}
=\mathcal A_{M,k}\qquad(m\mid M).
\tag{SP18}
\]
The first equality follows because an aligned \(M\)-cell is a union of \(m\)-cells. The other composition fixes coefficients already on the coarser grid.

Use (SP16) in each transverse cell. Its edges are disjoint from those of other cells, and the resulting original-lattice flow has divergence \(q-\mathcal A_{m,k}q\). Thus
\[
\sum_eF_e^2\le C_k\mathfrak e_k(m)\|q\|_2^2.
\]
Applying (SP10), with constants absorbed into \(D_0\), gives
\[
\boxed{\ 
E e^{t(X-Z)}\le e^{D_0t^2/2},\qquad
D_0=C_{\beta_c,k}\mathfrak e_k(m)\sum_xw_x^2
\le C_f b^2R^3\mathfrak e_k(m).
\ }
\tag{SP19}
\]
The same statement holds for any fixed offset of the grid, with one constant. In particular every fixed residual \(L^p\) norm is at most \(C_p\sqrt{D_0}\).

To justify the infinite source, first keep finitely many complete cells. Their residual is exactly represented by the finite flow. The coefficient arrays converge in \(\ell^1\), the flow energy is uniformly bounded by the summable right side, and bounded spins give convergence of the exponential expectations at every fixed real strength. This proves (SP19) in the prescribed infinite state.

At the original pure-power amplitude \(b=cR^{-(3-\Delta)}\),
\[
\|X-Z\|_{L^p}\le
C_{p,f}c\,R^{\Delta-3/2}\sqrt{\mathfrak e_k(m)}.
\tag{SP20}
\]
No choice of a variance-dependent normalizer is required for this formula. If an original field limit is supplied, (SP20) transfers its law whenever the displayed error tends to zero; moment transfer additionally uses the corresponding original uniform moment bounds.

## 5. Offset compensation without a number-of-offsets loss

Let \(\mathcal R_{m,k}=\{0,\ldots,m-1\}^k\times\{0\}^{3-k}\) and
\[
v^{(r)}=T_r\mathcal A_{m,k}T_{-r}w,\quad
\bar v=m^{-k}\sum_{r\in\mathcal R_{m,k}}v^{(r)}.
\]
At each lattice site exactly one offset has that site as an anchor. Therefore the exact identity is
\[
\boxed{\ 
\bar v=m^{-k}\sum_{u\in\mathcal R_{m,k}}T_{-u}w.
\ }
\tag{SP21}
\]
It is a positive bulk convolution. The translations preserving the retained set form the group \(\Gamma_{m,k}=Q_{m,k}\).

The positive-core covering proof of RI48 extends with this group: every physical vector can be rounded to \(\Gamma_{m,k}/R\) with error at most \(C m/R\). Cover the derivative envelope of \(f\) by translates of one ball where \(f\) has a positive lower bound. Its summable coefficients can be normalized into a probability \(\pi\), supported on \(\Gamma_{m,k}\). For every offset,
\[
|T_{-r}w-w|\le\epsilon\,\pi*w,\quad
|\mathcal A_{m,k}T_{-r}w-v|\le\epsilon\,\pi*v,\quad
|\bar v-w|\le\epsilon\,\pi*w.
\tag{SP22}
\]
The second assertion follows from positivity of the map and its commutation with the group's translations. Constants are uniform in the real center, amplitude, and offset. This supplies the same small comparisons for every adopted positive-source gauge; it does not supply a small envelope for \(|v-w|\).

Let
\[
D=m^{-k}\sum_r V(v^{(r)}-\bar v).
\]
The exact Hilbert-space identity and (SP19) give
\[
D=m^{-k}\sum_r V(v^{(r)}-w)-V(\bar v-w)\le D_0.
\tag{SP23}
\]
There is no factor \(m^k\) because these are normalized averages. Every source on a segment from \(\bar v\) to \(v^{(r)}\) has variance at most
\[
S_*=(\sqrt V+\sqrt{D_0})^2.
\tag{SP24}
\]

For reference, the adopted covariance estimate used in the nonlinear step is
\[
0\le V(z)-\operatorname{Var}_{tW_q}W_z
\le (1-e^{-t^2V(q)})V(z),
\qquad q\ge0,\quad z\text{ signed}.
\tag{SP25}
\]
Its lower sign uses the inherited signed positive-field order. Taylor expansion in the coefficient source, followed by \(\sum_r(v^{(r)}-\bar v)=0\), yields the exact OC6 identity and hence
\[
0\le m^{-k}\sum_rH_{v^{(r)}}(t)-H_{\bar v}(t)
\le \tfrac12Dt^2(1-e^{-S_*t^2}).
\tag{SP26}
\]
The original scalar Lee--Yang lower bound gives the uniform relative error \(12DS_*/K\). Combining it with (SP22) and the actual pressure sublevel gauges gives (SP7) with \(D_0/V\) in place of \(\delta_{R,m,k}\). The broad-profile variance lower bound in Section 2 then pays
\[
D_0/V\le C_f\mathfrak e_k(m)R^{-4/3}=\delta_{R,m,k}.
\tag{SP27}
\]
The variance identity in (SP23) gives (SP6) in exactly the same way, using only the variance gauge.

The variance-normalization correction has relative size \(O(\epsilon+\delta_{R,m,k})\). The original Lee--Yang radial elasticity lies between two and four, and \(B\le2\), so it is absorbed by (SP7). Taking the fourth-order coefficient and integrating against the positive complete Mellin weight prove the asserted fourth and fractional conclusions. The separately paid fourth-derivative estimate RS20--RS22 also gives the whole-strength scalar covariance-deficit error
\[
\sup_{t>0}\left|
\frac{1-\operatorname{Var}_{tZ/\sqrt{\operatorname{Var}Z}}
                     (Z/\sqrt{\operatorname{Var}Z})}
     {1-\operatorname{Var}_{tX/\sqrt V}(X/\sqrt V)}
-1\right|
\le C\left(\epsilon+\frac{\delta_{R,m,k}}B\right)^{1/2}.
\tag{SP28}
\]
This last step uses the original positive linear sources on both sides.

For fixed moments and connected responses, the vector first variation in the offset average again cancels before taking expectations. The quadratic remainder has expectation bounded by \(D_0\) times uniform original-source moments. The residuals in (SP19), their averages, and the positive envelopes in (SP22) have the required uniform exponential moments after variance normalization. The OC34--OC43 proof therefore gives
\[
|E(Y_0^n)-E(U^n)|
+\sup_{|t|\le T}|\partial_t^j\log Ee^{tY_0}
                    -\partial_t^j\log Ee^{tU}|
\le C_{f,n,j,T}(\epsilon+\delta_{R,m,k}),
\tag{SP29}
\]
where \(U=X/\sqrt V\), and \(Y_0\) may be \(Z/\sqrt V\) or \(Z/\sqrt{\operatorname{Var}Z}\). The same proof applies to fixed finite lists of profiles with a common reference normalization; use the same offset in each slot. No bound uniform in a growing number of arbitrary probes is asserted.

## 6. Actual information loss on the sparse spin record

Let \(\mathcal Q_{m,k}=\sigma(\sigma_x:x\in Q_{m,k})\), and let \(K_0(s,d\sigma)\) be the original zero-field regular conditional law given this record. Such a kernel exists on the countable spin configuration space. It is not replaced by independent cells.

For \(U=X/\sqrt V\), \(Y=Z/\sqrt V\), and fixed real \(t\), consider the actual interpolating full-spin laws with exponent
\[
t[(1-u)U+uY],\qquad 0\le u\le1.
\]
For \(t\ge0\) their coefficient fields are nonnegative. The adopted signed covariance comparison therefore gives, for their log partition function \(\psi\),
\[
0\le\psi''(u)
=t^2\operatorname{Var}_u(Y-U)
\le t^2 E(Y-U)^2\le t^2D_0/V.
\tag{SP30}
\]
Negative \(t\) follows by global spin flip. Each relative entropy is one of the two Bregman remainders of \(\psi\), so
\[
D(\mu_{tU}\Vert\mu_{tY})\le \tfrac12t^2D_0/V,\quad
D(\mu_{tY}\Vert\mu_{tU})\le \tfrac12t^2D_0/V.
\tag{SP31}
\]
This proves (SP8), including all real strengths. It does not assert a small bound at strengths growing faster than \((D_0/V)^{-1/2}\).

Because \(Y\) is record-measurable, \(\mu_{tY}=\nu_{tY}K_0\), where \(\nu_{tY}\) is its actual sparse-record marginal. If \(\nu_{tU}\) is the record marginal of the original source tilt, the exact chain rule gives
\[
\begin{split}
D(\mu_{tU}\Vert\mu_{tY})
={}&D(\nu_{tU}\Vert\nu_{tY})\\
&+\int D(\mu_{tU}(\,\cdot\,|s)\Vert K_0(s,\cdot))
                                      \,\nu_{tU}(ds).
\end{split}
\tag{SP32}
\]
Each nonnegative term is consequently at most \(\tfrac12t^2D_0/V\). In particular the reconstruction \(\widehat\mu_{tU}=\nu_{tU}K_0\), which uses the exact original tilted record but the zero-field backward kernel, obeys
\[
\boxed{\ 
D(\mu_{tU}\Vert\widehat\mu_{tU})
\le\tfrac12t^2D_0/V.
\ }
\tag{SP33}
\]
No reverse-entropy assertion for this last reconstruction is inferred. Pinsker gives total variation at most \(|t|\sqrt{D_0/V}/2\), using the supremum-over-events convention.

The true conditional predictor on the same sparse record is also controlled in ordinary norm. Put \(M=E[X|\mathcal Q_{m,k}]\). Since \(Z\) is measurable on that record,
\[
E(X-M)^2\le E(X-Z)^2\le D_0,\qquad
\|X-M\|_p\le2\|X-Z\|_p\le C_p\sqrt{D_0}.
\tag{SP34}
\]
The second inequality is conditional Jensen and the triangle inequality. These averaged estimates do not give the record-uniform conditional pressure bound used for finite separator interiors in retained-response-10. The following different argument uses the actual source-tilt information already paid here.

For \(m\mid M\), the spin records are nested and \(E[E[X|\mathcal Q_{m,k}]|\mathcal Q_{M,k}]=E[X|\mathcal Q_{M,k}]\). Both the source and predictor comparisons can be made directly with the terminal record; no sum over the number of intermediate levels is necessary.

### 6.1 Whole-strength transfer to the true sparse predictor

The companion [retained-response-10.md](retained-response-10.md), WS42--WS49, proves a generic theorem from an unconditional residual proxy and a reverse source-tilt entropy bound. Its key exact identity is
\[
D(\mu_{tZ}\Vert\mu_{tX})
=D(\mu_{tZ}\Vert\mu_{tM})+P_X(t)-P_M(t).
\]
Indeed a record-measurable tilt leaves the original conditional kernel unchanged, hence \(E_{tZ}(X-M)=0\). Applying the unstandardized version of (SP31) bounds the pressure gap by \(D_0t^2/2\). Conditional Jensen and Hölder also give the residual \(X-M=(X-Z)-E[X-Z\mid\mathcal Q_{m,k}]\) an unconditional sub-Gaussian proxy \(4D_0\).

The existing compensated-pressure theorem T28 of normalization-05, together with the sharper original Lee--Yang denominator proved in WS28--WS31, then gives, whenever \(4D_0\le V\),
\[
\boxed{\ 
\sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
\le (49152e+\sqrt{24})\frac{D_0V}{K}
\le C_f\frac{\delta_{R,m,k}}B.
\ }
\tag{SP35}
\]
The generic theorem and its full derivation were read. They do not require the spatial construction in this note; the application uses only (SP19), (SP27), and (SP31), so the two manuscripts have no circular proof dependency. Its Mellin and own-variance conclusions apply here as well. The condition \(4D_0\le V\) holds eventually when the displayed error tends to zero, since \(K\le2V^2\).

Consequently the line and point windows in the next section carry both their positive linear source and their actual nonlinear predictor. The latter comparison has no \(m/R\) term. No forward-entropy estimate for the nonlinear predictor, finite-range backward kernel, or uniform conditional covariance bound is inferred from this reverse-entropy argument.

## 7. Paid original-model scale and record size

For the profile classes with (SP9), define \(g_R=\inf_c R^{3/4}\log(2+R)B_{R,c}\), so \(g_R\to\infty\). Then
\[
\frac{\delta_{R,m,k}}{B_{R,c}}
\le C_f\,\frac{\mathfrak e_k(m)R^{-7/12}\log(2+R)}{g_R}.
\tag{SP36}
\]
The following sufficient endpoints all make (SP7) tend to zero, uniformly in real centers and original amplitudes:

| Retained source support | Sufficient integer spacing \(m\) | Number of retained spins in a cube of side \(O(R)\) |
|---|---|---|
| Planes, \(k=1\) | \(O(R^{7/24}/\sqrt{\log(2+R)})\) | \(O(R^{65/24}\sqrt{\log(2+R)})\) when spacing is comparable |
| Lines, \(k=2\) | \(O(R^{7/24}/\log(2+R))\) | \(O(R^{29/12}\log^2(2+R))\) when spacing is comparable |
| Points, \(k=3\) | \(O(R^{7/36}/\log^{1/3}(2+R))\) | \(O(R^{29/12}\log(2+R))\) when spacing is comparable |

The count is \(O(R^3/m^k)\), including the lower-dimensional boundary correction when \(R/m\to\infty\). For noncompact profiles, this is a local count in a specified macroscopic cube; the source and record remain infinite with summable coefficients. A dyadic integer within fixed factors of each endpoint is permitted. The plane row is the earlier OC32/PD7 result, included only as a comparison. The line and point source geometries are the new applications.

If only the variance-normalized law, moments, or fixed-strength information experiment is required, no Binder denominator is needed. Sufficient windows are
\[
m=o(R^{2/3})\ (k=1),\qquad
m^2\log(2m)=o(R^{4/3})\ (k=2),\qquad
m=o(R^{4/9})\ (k=3).
\tag{SP37}
\]
These ensure \(\delta_{R,m,k}\to0\) and \(m/R\to0\), hence pay (SP29)--(SP34). All these comparisons refer to the original field or its actual variance, and do not establish its limiting amplitude.

At the original fixed amplitude in (SP20), the condition for absolute \(L^p\) reconstruction is instead
\[
\mathfrak e_k(m)R^{-3+2\Delta}\longrightarrow0.
\tag{SP38}
\]
For points it is \(m=o(R^{1-2\Delta/3})\). This statement concerns the residual alone; it does not assert the target's as-yet-unproved moment bounds. The source remains \(c\,a^{3-\Delta}\) with \(a=R^{-1}\).

## 8. What this changes and what remains open

The earlier plane theorem keeps a positive source on a record that can be enlarged to full separators, giving finite conditional cells and a local retained specification. This note shows that positive-source response and fixed-strength information preservation require far fewer directly observed spins: actual lines and even isolated sites suffice on the stated quantitative windows. The additional cost of concentrating a cell's source onto a lower-dimensional record is explicitly paid by its transverse Green function.

The result also identifies the tradeoff. The source approximation is local and exactly nested, but the sparse record's zero-field backward kernel is generally nonlocal. The conditional-pressure estimates for finite interiors cannot be reassigned to that kernel. Conversely, a large microscopic source alphabet is not necessary to retain the macroscopic nonlinear budget in the averaged original-source experiment.

The remaining task is to control the collective critical fluctuations or effective interaction of this actual sparse marginal. The original and retained Binder defects may both tend to zero. Relative preservation, the information estimate, and the optimal cell-flow cost do not select a nonzero fixed amplitude, prove a unique all-real-mesh field limit, or give Möbius covariance. All signed-covariance-dependent claims retain the named inherited premise, and no public entrywise theorem is silently strengthened.
