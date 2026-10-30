# Vanishing original signal cannot be recovered by a fixed-rank linear Gaussian record

Twenty-sixth exploration batch for phase-2-session-1. Date: 2026-10-30 (Asia/Shanghai). Preceding own batch: cf97ea70f331d1354eb3f069ea4cafaa6b868d29. The repository guide and full unit ENTRY.md were read on recovery. This is an author exploration derivation, not an independent audit or a literature-priority claim.

## Outcome

The scalar modulus extends to every deterministic linear compression of bounded rank, including signed coefficients and choices that depend on the original graph and source. If the original allocation signal A tends to zero, neither the complete even predictor nor the complete odd predictor in such a record can stay nonzero at bounded Gaussian time. The conclusion remains true for observation times growing more slowly than log log of the inverse signal.

The compression need not be positive or source-aligned. It must be fixed before observing the output. The result concerns the actual nonlinear conditional expectations in its entire finite-dimensional output space; it is not just a linear or polynomial readout statement. It does not cover a growing number of retained coordinates or arbitrary nonlinear encodings of the full output.

The proof keeps the original source and its variance. Absolute source-inserted moments in any signed direction are dominated by a positive original overlap envelope whose covariance and source factor are paid by the original allocation. A one-variable analytic continuation bound can then be used radially in the full Fourier inversion of the compressed experiment. The dimension appears only in the actual density and tail payments.

## 1. Original experiment and the rank convention

Let the original finite free zero-field ferromagnetic pair-Ising model have two independent replicas, original nonnegative source and variance
\[
X=\sum_xw_x\sigma_x,\qquad X'=\sum_xw_x\tau_x,\qquad
C=EX^2>0,\qquad
F=X^2/C,\qquad R=XX'/C.
\]
On a finite observed set I, retain
\[
q_i=\sigma_i\tau_i,\quad
K_{ij}=(E\sigma_i\sigma_j)^2,\quad
h_i=(EX\sigma_i)^2/C,\quad
U=\operatorname{diag}(u_i),\quad u_i\ge0,
\]
\[
UKU\preceq I,\qquad A=\|Uh\|_2^2,\qquad H=\sqrt A\le1,
\qquad Y_t=\sqrt t\,Uq+Z_I.
\tag{FR1}
\]
The inequality \(A\le1\) is the inherited original covariance/Bessel bound. The source may be supported beyond I.

Let B be any deterministic real matrix with r orthonormal rows:
\[
BB^{\mathsf T}=I_r,\qquad
S_t=BY_t=Z_r+\sqrt t\,V,\qquad V=BUq.
\tag{FR2}
\]
The r-dimensional noise is standard and independent of the original replicas. Every deterministic linear record of rank r is equivalent to FR2 after deleting redundant rows and whitening its noise covariance. No sign restriction is imposed on B.

Define the complete source information in this exact record by
\[
\mathcal I_{\rm ev}^{B}(t)
=E\bigl(E[F-1\mid S_t]\bigr)^2,\qquad
\mathcal I_{\rm od}^{B}(t)
=E\bigl(E[R\mid S_t]\bigr)^2.
\tag{FR3}
\]
The theorem is uniform over B, the original graph, its observation count and source, at fixed r. A matrix selected after examining \(Y_t\) is not covered.

## 2. A positive envelope pays every signed direction

Fix a unit vector \(a\in\mathbb R^r\), and set
\[
\ell=B^{\mathsf T}a,\quad \|\ell\|_2=1,\qquad
W_a=a\cdot V=\sum_i u_i\ell_iq_i,\qquad
\widetilde W_a=\sum_i d_iq_i,\quad d_i=u_i|\ell_i|.
\]
The positive-coefficient variable \(\widetilde W_a\) is an envelope for moment expansions, not the pointwise absolute value of \(W_a\). Its exact budgets are
\[
s_a^2=E\widetilde W_a^2
=|\ell|^{\mathsf T}UKU|\ell|\le1,\qquad
H_a=\sum_i d_ih_i
=|\ell|\cdot Uh\le H.
\tag{FR4}
\]

For every labeled list L, the original coefficients entering the expansions have the required sign:
\[
Eq_L=(E\sigma_L)^2\ge0,\qquad
E[Rq_L]=(EX\sigma_L)^2/C\ge0.
\]
For even \(|L|\),
\[
E[(F-1)q_L]
=C^{-1}\operatorname{Cov}(X^2,\sigma_L)\,E\sigma_L\ge0
\]
by original GKS. The opposite parities vanish. Hence taking absolute values of the signed directional coefficients is dominated term by term by the corresponding positive-envelope expansion.

The source-weighted pairing hierarchy CA7 and the odd open-path hierarchy SM5 therefore imply, for \(k\ge1\) in the even lines and \(k\ge0\) in the odd line,
\[
EW_a^{2k}\le[(2k-1)!!]^2,\qquad
\left|E[(F-1)W_a^{2k}]\right|
\le2k[(2k-1)!!]^2 H,
\]
\[
\left|E[RW_a^{2k+1}]\right|
\le[(2k+1)!!]^2H.
\tag{FR5}
\]
Repeated physical indices are included. There is no appeal to a signed GKS inequality or to a covariance ordering after a signed tilt.

For either \(O=F-1\) or \(O=R\), put
\[
T_a(w)=E[Oe^{wW_a}].
\]
Summing FR5 gives, for \(|w|<1\),
\[
|T_a(w)|\le
\begin{cases}
H|w|^2(1-|w|^2)^{-3/2},&O=F-1,\\
H|w|(1-|w|^2)^{-3/2},&O=R.
\end{cases}
\tag{FR6}
\]
Also \(Ee^{bW_a}\le(1-b^2)^{-1/2}\) for real \(|b|<1\). Original source Wick bounds give
\[
E(F-1)^2\le2,\quad E(F-1)^4\le106,\qquad
ER^2=1,\quad ER^4\le9.
\tag{FR7}
\]
Cauchy--Schwarz consequently pays the uniform strip and initial disk:
\[
|T_a(w)|\le2\quad(|\operatorname{Re}w|\le1/4),\qquad
\sup_{|w|\le1/16}|T_a(w)|\le H/4.
\tag{FR8}
\]

## 3. Uniform radial control of the inserted characteristic functions

For completeness, the analytic-continuation step used in SM applies uniformly to every \(a\). At centers \(ij/16\), compare the maximum moduli on circles of radii \(1/16,1/8,1/4\). The maximum principle for the subharmonic function \(\log|T_a|\), with its radial harmonic majorant on the annulus, gives
\[
M(1/8)\le\sqrt{M(1/16)M(1/4)}
\le\sqrt{2M(1/16)}.
\]
The next disk of radius \(1/16\), shifted by \(i/16\), lies in the preceding disk of radius \(1/8\). Iterating in either imaginary direction proves
\[
\boxed{\quad
|T_a(ib)|\le2(H/8)^{2^{-n}}
\qquad (|b|\le n/16,\ n\ge1).
\quad}
\tag{FR9}
\]
All outer disks stay in the paid strip. If \(H=0\), FR6 and analytic continuation give \(T_a\equiv0\).

Let
\(\widehat\nu_O(\xi)=E[Oe^{i\xi\cdot V}]\).
For \(\xi\ne0\), apply FR9 to \(a=\xi/\|\xi\|_2\). Thus
\[
|\widehat\nu_O(\xi)|
\le2(H/8)^{2^{-n}}\quad(\|\xi\|_2\le n/16),
\qquad
|\widehat\nu_O(\xi)|\le2\quad\text{everywhere}.
\tag{FR10}
\]
This is a bound for the complete r-dimensional signed source measure, uniform in the number of original observed vertices.

## 4. The actual output density and its full predictor

Write \(\varphi_r\) for the standard r-dimensional Gaussian density, and define
\[
p_t(s)=E\varphi_r(s-\sqrt t\,V),\qquad
j_{O,t}(s)=E[O\varphi_r(s-\sqrt t\,V)].
\]
Then \(E[O\mid S_t=s]=j_{O,t}(s)/p_t(s)\). Since \(EV=0\) and
\(E\|V\|_2^2=\operatorname{tr}(BUKU B^{\mathsf T})\le r\), Jensen gives
\[
\boxed{\quad p_t(s)\ge e^{-rt/2}\varphi_r(s).\quad}
\tag{FR11}
\]
The dimension factor is kept explicitly.

Fourier inversion of the actual Gaussian convolution yields
\[
j_{O,t}(s)
=(2\pi)^{-r/2}E_{Z_r}\!\left[
e^{-iZ_r\cdot s}\widehat\nu_O(\sqrt t\,Z_r)\right].
\]
The elementary exponential-moment bound
\[
P(\|Z_r\|_2>x)
\le E e^{\|Z_r\|_2^2/4}e^{-x^2/4}
=2^{r/2}e^{-x^2/4}
\]
and FR10 now give
\[
\boxed{\quad
\|j_{O,t}\|_\infty
\le2(2\pi)^{-r/2}
\left[(H/8)^{2^{-n}}+
2^{r/2}e^{-n^2/(1024t)}\right].
\quad}
\tag{FR12}
\]

For any \(L>0\), integrate \(j_{O,t}^2/p_t\) over the cube
\(\{|s_a|\le L,\ 1\le a\le r\}\) using FR11--FR12. Its contribution is at most
\[
4(2\pi)^{-r/2}(2L)^r e^{rt/2+rL^2/2}
\left[(H/8)^{2^{-n}}+
2^{r/2}e^{-n^2/(1024t)}\right]^2.
\]
The complement is also paid under the actual law. FR5 and Markov's inequality give
\(P(|V_a|>x)\le(8/3)e^{-x/2}\).
A union bound over the actual coordinates of \(S_t\) yields
\[
P(\max_a|S_{t,a}|>L)
\le r\left[2e^{-L^2/8}+\frac83e^{-L/(4\sqrt t)}\right].
\]
Conditional Jensen followed by FR7 bounds the tail of the predictor by
\[
E\!\left[E(O\mid S_t)^2\,\mathbf1_{\max_a|S_{t,a}|>L}\right]
\le\sqrt{106}\,P(\max_a|S_{t,a}|>L)^{1/2}
\le15\sqrt r\,e^{-L^2/16}
+17\sqrt r\,e^{-L/(8\sqrt t)}.
\]

Consequently both complete source energies satisfy
\[
\boxed{\begin{aligned}
\max\{\mathcal I_{\rm ev}^{B}(t),\mathcal I_{\rm od}^{B}(t)\}
\le{}&
4(2\pi)^{-r/2}(2L)^r e^{rt/2+rL^2/2}
\left[(H/8)^{2^{-n}}+
2^{r/2}e^{-n^2/(1024t)}\right]^2\\
&+15\sqrt r\,e^{-L^2/16}
+17\sqrt r\,e^{-L/(8\sqrt t)}.
\end{aligned}}
\tag{FR13}
\]
This estimate holds for every finite original experiment, \(t,L>0\) and integer \(n\ge1\). It is not an expansion in the number of observed sites.

## 5. Explicit modulus and slowly growing time

For each fixed B, Gaussian degradation makes both quantities in FR3 nondecreasing in t. Thus it suffices to bound the terminal time \(T>0\).

If
\[
2^n n^2\le1024T\log(8/H),\qquad
L=\frac{n}{32\sqrt{rT}},
\tag{FR14}
\]
then FR13 gives
\[
\boxed{\begin{aligned}
\sup_{0\le t\le T}
\max\{\mathcal I_{\rm ev}^{B}(t),\mathcal I_{\rm od}^{B}(t)\}
\le{}&
C_r\left(\frac n{\sqrt T}\right)^r
e^{rT/2-3n^2/(2048T)}\\
&+15\sqrt r\,e^{-n^2/(16384rT)}
+17\sqrt r\,e^{-n/(256\sqrt r\,T)},
\end{aligned}}
\tag{FR15}
\]
where one explicit choice is
\(C_r=4(2\pi)^{-r/2}(16\sqrt r)^{-r}(1+2^{r/2})^2\).
At \(t=0\) both source energies vanish.

Let \(\Lambda=\log(8/H)\). For fixed \(T,r\), take
\(n=\lfloor\log_2\Lambda-3\log_2\log\Lambda\rfloor\)
when this is positive. FR14 holds for all sufficiently large \(\Lambda\), and FR15 proves: for every
\[
0<p<\frac1{256\sqrt r\,T\log2}
\]
there is a finite constant \(C_{r,T,p}\), independent of the original graph, source, observation count and B, such that
\[
\boxed{\quad
\sup_{\substack{B B^{\mathsf T}=I_r\\0\le t\le T}}
\max\{\mathcal I_{\rm ev}^{B}(t),\mathcal I_{\rm od}^{B}(t)\}
\le C_{r,T,p}\,[\log(8/\sqrt A)]^{-p}.
\quad}
\tag{FR16}
\]
The remaining compact range of A is absorbed using the total source variance bounds in FR7. For \(A=0\), the two energies are exactly zero at every finite time.

More generally let the original experiments vary with \(A\to0\), keep r bounded, and allow \(T=T(A)\ge0\). Replace T by \(\max\{1,T\}\) and choose
\(n=\lfloor\tfrac12\log_2\Lambda\rfloor\).
If \(T(A)=o(\log\Lambda)\), FR14 eventually holds. The negative quadratic exponents in FR15 dominate their polynomial prefactor and \(rT/2\), and its final exponent tends to minus infinity. Therefore
\[
\boxed{\quad
A\to0,\quad r\le r_*<\infty,\quad
T(A)=o\!\left(\log\log(8/\sqrt A)\right)
\quad\Longrightarrow\quad
\sup_{\substack{\operatorname{rank}B\le r_*\\0\le t\le T(A)}}
\max\{\mathcal I_{\rm ev}^{B}(t),\mathcal I_{\rm od}^{B}(t)\}\to0,
\quad}
\tag{FR17}
\]
where the rank convention is the whitened deterministic linear record of FR2. The finite collection of ranks up to \(r_*\) is treated separately; no existence of additional noise-free observation rows is assumed.

## 6. The original signal characterizes vanishing bounded-rank odd information

For a fixed positive time t and rank cap \(r_*\ge1\), let
\[
\mathcal J_{r_*}(t)
=\sup_{\substack{1\le r\le\min\{r_*,|I|\}\\
BB^{\mathsf T}=I_r}}\mathcal I_{\rm od}^{B}(t).
\]
If \(A>0\), the single row \(B=(Uh)^{\mathsf T}/\sqrt A\) is admissible in this supremum. Its original linear projection gives the lower bound. FR16, with the maximum of its constants over the finitely many ranks, gives the upper bound: for any
\(0<p<[256\sqrt{r_*}\,t\log2]^{-1}\),
\[
\boxed{\quad
\frac{t}{1+t}A
\le\mathcal J_{r_*}(t)
\le C_{r_*,t,p}[\log(8/\sqrt A)]^{-p}.
\quad}
\tag{FR18}
\]
Thus, along any sequence of original experiments, \(A\to0\) if and only if the optimal complete odd source information in bounded-rank deterministic linear Gaussian records tends to zero at that fixed time. A uniform positive floor for A likewise is equivalent to a uniform positive floor for that optimized information, with nonmatching quantitative constants.

This is a qualitative sharpness statement for the original allocation signal within the stated observation class. It neither identifies the physical fourth deficit with that information nor extends the class to a growing number of coordinate outputs.


## Scope and provenance

* CA5--CA9 in [retained-response-24.md](retained-response-24.md) pay the positive even-source moment hierarchy and original source moments.
* SM's odd open-path pairing, strip continuation, and actual Fourier smoothing in [overlap-scalar-25.md](overlap-scalar-25.md) motivate this extension. Its positive scalar readout has a sharper one-dimensional constant. The signed-envelope reduction FR4--FR8, radial use of the characteristic estimate, complete rank-r density payment and uniformity over all deterministic B are derived above.
* [overlap-compression-24.md](overlap-compression-24.md), PX5 and PX14--PX20, already prove that positive compression can lose the upper physical comparison. Nothing in FR13--FR17 restores it. These conclusions bound actual source information without invoking that comparison.
* Along the original VG/MP mesh, \(A_R\asymp Q_R\). If that signal collapses, any uniformly bounded number of deterministic linear Gaussian summaries has vanishing complete source information at the stated times. This does not prove that \(Q_R\) collapses, and does not rule out the full, growing-dimensional coordinate record.
* The separate squarefree full-output theorem in [retained-response-25.md](retained-response-25.md) retains all coordinate signs and magnitudes; it is not reduced to the fixed-rank setting here.

The theorem does not bound the response by \(O(At^2)\), does not constrain arbitrary nonlinear finite-dimensional encodings, and makes no uniform-in-r assertion beyond the explicit dimension factors. It neither proves nor refutes a nonzero original critical fourth deficit. Fixed pure-power normalization, full real-spacing field convergence, all Schwartz mixed moments, complete OS structure and Möbius/SCT covariance remain open.

No unchanged result was independently audited and no numerical example search was performed.

