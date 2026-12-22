# Original covariance localization in a source norm, and the boundary-mean information cost

**Ninth-batch continuation.** [pin-response-compression.md](pin-response-compression.md)
reduces the original unsmoothed covariance to a variance-dressed,
endpoint-balanced pin kernel with uniform \(O(1/n)\) operator error.
Its weighted fourth-moment transfer is gap-free for \(1/2<s<1\).
The actual contact factors and information cost remain explicit;
the cheap Euclidean code is still open.


Date: 2026-10-29 (UTC). Eighth exploration batch, frozen at main
cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The repository guide and complete unit ENTRY.md were reread.
Other units are read-only. This is a forward derivation, without
an independent audit, an unchanged-certificate rerun, or a
literature-priority claim.

## 1. Outcome and the changed target

This note gives an original-law intermediate result beyond the
source average in OC. No source relabeling or covariance averaging
is performed. The actual conditional covariance, including its
orientation, has a finite code in the trace norm of its bilinear
form on a dyadic smooth-source space.

The result covers a whole compact family of genuine linear source
tilts of the cube kernel. It also holds after changing the exterior
record distribution by a bounded relative-entropy budget. The
alphabet bound is independent of cube size at fixed accuracy.
At a logarithmically vanishing accuracy, its logarithmic alphabet
is o(n). The norm is weaker than the full Euclidean operator norm;
the conversion cost is stated explicitly.

The substantive trace estimate uses the original neutral-source
Laplace bound. An ordinary uniform covariance operator bound alone
already makes smoothly weighted operator norms compact. It would
not give the trace-class threshold s>1/2 proved here: its direct
trace bound requires s>1. The new threshold controls the sum of
response errors over growing orthonormal collections of smooth
sources, not only one quadratic form.

There is also a separate original cubic-DLR identity. A single
exterior-pin flip determines one entire covariance column from
two conditional mean vectors, with a uniformly nonzero denominator.
This identifies a concrete orientation decoder that the OC random
edge-environment example does not possess. However, encoding the
whole raw boundary mean vector accurately has an actual-model
Omega(n^2) information cost. This obstructs that particular
mean-first route, not low-information covariance coding itself.

All kernels below are ordinary original pair-Ising cube kernels
with linear fields. An arbitrary nonlinear core reweighting is
outside the source-chart theorem. The Gaussian response readout
mentioned later is explicitly a separate experiment; the original
critical cube is not declared Gaussian.

## 2. Original kernels and inherited inputs

Let n=2^N, let I_n be the n-cube, and let S be its actual adjacent
exterior-spin record under the original zero-field critical law mu.
Use the six face occurrences from OM1 and OC1:

\[
 Z_u=\frac{\beta_c}{\sqrt n}\sigma_{x(u)},\qquad
 d_n=6n^2,\qquad
 K_S=\mu(\,\cdot\mid S).
 \tag{OL1}
\]

Repeated edge and corner occurrences remain the same physical spin.
For h in R^{d_n}, define the actual conditional source family

\[
 \psi_S(h)=\log K_S e^{h\cdot Z},\qquad
 K_S^h=\frac{e^{h\cdot Z}}{K_S e^{h\cdot Z}}K_S,\qquad
 C_S(h)=\nabla^2\psi_S(h)=\operatorname{Cov}_{K_S^h}(Z).
 \tag{OL2}
\]

The inherited arbitrary-real-field DSS comparison and the original
surface two-point row bound give a constant C_0, independent of n,
S and h, with

\[
 0\preceq C_S(h)\preceq C_0 I.
 \tag{OL3}
\]

This follows from an entrywise comparison and a Schur bound, not
from a Loewner comparison with the zero-field covariance matrix.
The same bound holds for the face covariance under the full law
mu_h=e^{h\cdot Z}mu/mu(e^{h\cdot Z}). It can be obtained by the
same finite-volume comparison and passage to the original state.
These are the ordinary pair-field inputs used in SH27 and OM/OC.

Let P_j be the orthogonal projection onto constants on the 4^j
dyadic patches of each face. Put

\[
 D_j=P_{j+1}-P_j,\quad Q_J=I-P_J,\quad
 r_0=\operatorname{rank}P_0=6,\quad
 d_j=\operatorname{rank}D_j=18\,4^j,\quad 0\le j<N.
 \tag{OL4}
\]

At J=N, Q_J=0. The original BM10 estimate, as used in OC3, is

\[
 \mu e^{a\cdot Z}
 \le \exp\!\left(\frac{v_j}{2}\|a\|_2^2\right),
 \quad a\in\operatorname{ran}Q_j,\qquad
 v_j=c_\beta2^{-j},\quad c_\beta=\frac{5\beta_c}{4}.
 \tag{OL5}
\]

It is an original unconditioned-law estimate. It is not being
asserted separately at every S. For arbitrary a, OL3 applied along
the full-law field interpolation and mu(Z)=0 gives the weaker
bound mu exp(a.Z)<=exp(C_0 norm(a)^2/2).

## 3. An original exponential quadratic envelope

For s>1/2 define the dyadic source weight and its inverse by

\[
 W_s=P_0+\sum_{j=0}^{N-1}2^{sj}D_j,\qquad
 R_s=W_s^{-1},\qquad
 \|a\|_{\mathcal H_s}=\|W_s a\|_2.
 \tag{OL6}
\]

This is a dyadic source norm. No identification of a Haar norm
above its usual regularity range with an unrestricted classical
Sobolev space is needed. Section 8 gives a direct physical-profile
interpretation. The ceil-weight convention in SP changes these
weights by at most a factor sqrt(2).

Put

\[
 \begin{split}
 F_s(Z)&=\|R_sZ\|_2^2,\\
 F_{s,J}(Z)&=\|Q_JR_sZ\|_2^2,\\
 B_s^{\rm tail}&=\frac{72c_\beta}{1-2^{1-2s}},
 \qquad B_s=24C_0+B_s^{\rm tail},\\
 b_{s,J}&=B_s^{\rm tail}2^{-(2s-1)J},\qquad
 a_0=\frac{\log2}{2}.
 \end{split}
 \tag{OL7}
\]

For J<N the following bounds hold; when J>=N the tail is zero:

\[
 \boxed{\quad
 \mu e^{F_s/B_s}\le\sqrt2,\qquad
 \mu e^{F_{s,J}/b_{s,J}}\le\sqrt2 .
 \quad}
 \tag{OL8}
\]

Here is the full finite calculation. Gaussian integration of OL5
on the rank-d_j space D_j gives

\[
 \mu\exp\!\left(\frac{\|D_jZ\|_2^2}{4v_j}\right)
 \le2^{d_j/2}.
\]

Raising the exponential to the power 1/d_j and using concavity
gives an upper bound sqrt(2). The identical argument for P_0
uses C_0 and rank six. Apply Holder with weights proportional to
24C_0 and

\[
 4v_jd_j2^{-2sj}=72c_\beta2^{-(2s-1)j}.
\]

The sum of these budgets is at most B_s. Restricting the sum to
j>=J gives b_{s,J}. Padding the finite sum to the displayed
infinite geometric series only weakens the estimate.

Define the actual conditional envelopes

\[
 Q_s(S)=K_S e^{F_s/B_s},\qquad
 Q_{s,J}(S)=K_S e^{F_{s,J}/b_{s,J}}.
 \tag{OL9}
\]

Both are at least one, and their mu_S expectations are at most
sqrt(2). For any record law rho with
D(rho||mu_S)<=Delta, entropy variationality gives
E_rho log Q_s and E_rho log Q_{s,J} at most Delta+a_0.
No probability of an individual record is divided out.

## 4. Adaptive original linear tilts have an exact entropy budget

The uniform Hessian bound OL3 implies, for every h with norm at
most R,

\[
 D(K_S^h\Vert K_S)\le D_R,\qquad
 K_S\left(\frac{dK_S^h}{dK_S}\right)^2
 \le e^{C_0R^2},\qquad D_R=\frac{C_0R^2}{2}.
 \tag{OL10}
\]

For the first inequality integrate the second derivative of
psi_S(th) against t on [0,1]. For the second use
psi_S(2h)-2psi_S(h)+psi_S(0)<=C_0 norm(h)^2.
The potentially large conditional mean cancels in both formulas.

In particular, h may be selected as an arbitrary function of S.
The joint law rho(dS)K_S^{h(S)} then satisfies

\[
 D\!\left(\rho K_S^{h(S)}\ \Vert\ \mu_SK_S\right)
 \le\Delta+D_R.
 \tag{OL11}
\]

This joint law need not itself be an ordinary global pair model.
OL3 was used inside each original conditional kernel, before this
selection. The joint law is used only in entropy comparisons.

Set

\[
 A_S(h)=R_s C_S(h)R_s,\qquad
 K_{\Delta,R}=\Delta+D_R+a_0,\qquad
 T_s=B_sK_{\Delta,R},\quad
 T_{s,J}=b_{s,J}K_{\Delta,R}.
 \tag{OL12}
\]

Conditional entropy variationality, covariance bounded by the
uncentered second moment, and OL9 give

\[
 \boxed{
 \begin{split}
 E_\rho\sup_{\|h\|_2\le R}\operatorname{tr}A_S(h)&\le T_s,\\
 E_\rho\sup_{\|h\|_2\le R}
             \operatorname{tr}(Q_JA_S(h)Q_J)&\le T_{s,J}.
 \end{split}}
 \tag{OL13}
\]

For example the pointwise upper bound for the second line is
b_{s,J}[D_R+log Q_{s,J}(S)]. Thus taking a supremum over h
costs no source-net union factor. The finite-dimensional source
balls are compact and the kernels analytic, so these suprema are
measurable. A source chosen to maximize the trace is covered by
the same bound.

## 5. Trace-norm localization and its source dependence

Write norm(M)_1=tr sqrt(M^T M) for the matrix trace norm. Positivity
gives

\[
 \|P_JA Q_J\|_1
 \le\sqrt{\operatorname{tr}(P_JAP_J)
                    \operatorname{tr}(Q_JAQ_J)}.
\]

This is the Hilbert-Schmidt product inequality applied to
P_J A^{1/2} and A^{1/2}Q_J. Consequently OL13 implies

\[
 \boxed{
 E_\rho\sup_{\|h\|_2\le R}
 \|A_S(h)-P_JA_S(h)P_J\|_1
 \le T_{s,J}+2\sqrt{T_sT_{s,J}}.
 }
 \tag{OL14}
\]

The rate is O(2^{-(s-1/2)J}), uniformly in cube size. It controls
the actual cross blocks, which were absent after OC's source
average.

The entire source profile also has a trace-norm Lipschitz budget.
Let Q=Q_s(S). By Cauchy--Schwarz and OL10,

\[
 K_S^h e^{F_s/(2B_s)}
 \le e^{D_R}Q^{1/2},
 \qquad \|h\|_2\le R.
 \tag{OL15}
\]

If a nonnegative random variable F has
E exp(F/(2B))<=exp(A), A>=0, integration of
min(1,exp(A-x/(2B))) gives
E F^2 <=4B^2(A^2+2A+2).
Use A=D_R+(log Q)/2. For
X=R_s(Z-K_S^hZ), Jensen and
norm(x-y)^4<=8(norm(x)^4+norm(y)^4) imply

\[
 \left(K_S^h\|X\|_2^4\right)^{1/2}
 \le8B_s\left(2+D_R+\frac12\log Q_s(S)\right).
\]

For a direction e the exact derivative is

\[
 \partial_e A_S(h)
 =K_S^h\!\left[
 X X^{\mathsf T}\,
 e\cdot(Z-K_S^hZ)\right].
\]

Its trace norm is bounded by the expectation of
norm(X)^2 abs(e.(Z-mean)). OL3 and Cauchy--Schwarz therefore give

\[
 \begin{split}
 \|A_S(h)-A_S(k)\|_1
 &\le L_S(R)\|h-k\|_2,\quad \|h\|_2,\|k\|_2\le R,\\
 L_S(R)&=
 8B_s\sqrt{C_0}
       \left(2+D_R+\frac12\log Q_s(S)\right),\\
 E_\rho L_S(R)&\le
 L_{s,R,\Delta}:=
 8B_s\sqrt{C_0}
       \left(2+D_R+\frac{\Delta+a_0}{2}\right).
 \end{split}
 \tag{OL16}
\]

All derivatives here are derivatives of the actual finite kernel
OL2. A small approximation error for a function has not been
differentiated. The conditional exponential envelope pays the
dimension-free trace-norm derivative; an entrywise third-cumulant
bound followed by multiplying by dimension would be much weaker.

## 6. A finite code for the whole original Hessian chart

Fix s>1/2, t>0, R<infinity and Delta<infinity. The driving sources
belong to the compact dyadic ball

\[
 \mathcal B_t(R)=\{h:\|W_t h\|_2\le R\}.
 \tag{OL17}
\]

The tested response directions use the possibly different norm
H_s. Fix 0<epsilon<1. Choose J so that

\[
 T_{s,J}\le
 \min\left\{\frac{\epsilon}{4},
             \frac{\epsilon^2}{64T_s}\right\}.
 \tag{OL18}
\]

If this requires J>N, take J=N, whose tail is exactly zero.
Let D=rank P_J=6 4^J. By OL14 the mean supremum of the discarded
trace norm is at most epsilon/2.

Put delta=epsilon/(4L_{s,R,Delta}). Choose K so that
R2^{-tK}<=delta/2, with K=N if necessary. There is a deterministic
delta-net of B_t(R) in Euclidean distance, with centers inside
that same ball and cardinal M_src satisfying

\[
 \log M_{\rm src}
 \le 6\,4^K\log(1+4R/\delta).
 \tag{OL19}
\]

Indeed project to P_K, then take a maximal delta/2-separated set
of the projected ellipsoid. Euclidean balls of radius delta/4
give the displayed packing bound. The tail and net errors add
to at most delta. For R=0 use the single source h=0.
The expectation of the resulting source discretization error is
at most epsilon/4 by OL16, uniformly over the record laws.

At each source-net point, encode the symmetric D-by-D matrix
P_J A_S(h) P_J. Every entry is in [-C_0,C_0]. Round its independent
entries to a grid of step epsilon/(2D^{3/2}), symmetrically, and
then take its positive part as the decoded matrix. Rounding has
Frobenius error at most epsilon/(4 sqrt(D)). Projection onto the
positive semidefinite cone cannot increase its Frobenius distance
from the true positive matrix, so the trace-norm error is at most
epsilon/4.

This gives one deterministic record code T_epsilon(S). Decode an
arbitrary source using its nearest public source-net point and
the corresponding stored matrix, denoted Ahat_T(h). In raw source
coordinates set Chat_T(h)=W_s Ahat_T(h) W_s. Then

\[
 \boxed{
 \sup_{\rho:\,D(\rho\Vert\mu_S)\le\Delta}
 E_\rho\sup_{h\in\mathcal B_t(R)}
 \left\|R_s\big[C_S(h)-\widehat C_{T_\epsilon(S)}(h)\big]R_s
                                                    \right\|_1
 \le\epsilon .
 }
 \tag{OL20}
\]

The logarithmic alphabet obeys the explicit finite bound

\[
 \boxed{
 \log|\mathcal T_\epsilon|
 \le M_{\rm src}\,\frac{D(D+1)}2
       \log\!\left(3+\frac{4C_0D^{3/2}}{\epsilon}\right).
 }
 \tag{OL21}
\]

It is independent of n at fixed parameters and accuracy. There
is no exceptional branch retaining the raw boundary. The code
computes actual finite conditional matrices; no inexpensive
procedure for obtaining their entries is claimed. Direct finite
partition sums or an exact conditional sampler may be costly.

Write a=s-1/2. The choices above give

\[
 \begin{split}
 D&=O(\epsilon^{-2/a}),\\
 \log M_{\rm src}
 &=O(\epsilon^{-2/t}\log(1/\epsilon)),\\
 \log|\mathcal T_\epsilon|
 &\le
 \exp\!\left[O(\epsilon^{-2/t}\log(1/\epsilon))\right]\,
 O\!\left(\epsilon^{-4/a}\log(1/\epsilon)\right).
 \end{split}
 \tag{OL22}
\]

Constants may depend on the fixed s,t,R,Delta and inherited
covariance constants. For any 0<b<t/2, choose
epsilon_n=[log(e+n)]^{-b}. Then

\[
 \log|\mathcal T_{\epsilon_n}|=n^{o(1)}=o(n),\qquad
 \text{the error in OL20 tends to zero}.
 \tag{OL23}
\]

At zero source, M_src=1. The stronger polynomial-accuracy choice
epsilon_n=n^{-b} has logarithmic alphabet o(n) whenever
0<b<(2s-1)/8. These are information bounds, not runtime bounds.

For every deterministic g with norm(g)<=R, the full original
source law mu_g has D(mu_g||mu)<=D_R by OL3. Thus its exterior
marginal has entropy at most D_R relative to mu_S. Taking
Delta=D_R in OL20 covers the natural record distributions of all
these actual sourced laws. It does not reuse the zero-source
Hessian when h changes: the code stores the source-dependent
matrices themselves.

The decoded matrix function need not be the Hessian of a single
decoded pressure. OL20 is a direct approximation of the true
Hessian profile. It is also not an assertion about covariance
conditioned only on T: that hard-code posterior has the extra
conditional-mean covariance already distinguished in CH.

## 7. What the trace norm controls

For any finite orthonormal family u_1,...,u_m, including one that
depends on the true record, trace duality gives

\[
 \sum_{\ell=1}^m
 \left|(R_su_\ell)^{\mathsf T}
       [C_S(h)-\widehat C_T(h)]R_su_\ell\right|
 \le
 \left\|R_s[C_S(h)-\widehat C_T(h)]R_s\right\|_1.
 \tag{OL24}
\]

Thus m can grow without a new union bound for this error
statement. Each tested direction has dyadic source norm one.
Implementing a separate record-dependent choice of probes would
still require its own observation/selection description; OL24
does not provide its code for free.

There is a useful Gaussian-readout interface. For a public
orthonormal probe matrix U and lambda>0, let the two declared
conditional readouts have centered Gaussian covariances
U^T A_S(h) U+lambda I and U^T Ahat_T(h) U+lambda I. Then each
directed Gaussian relative entropy is at most

\[
 \lambda^{-1}
       \|A_S(h)-\widehat A_T(h)\|_1 .
 \tag{OL25}
\]

To prove it, write the Gaussian entropy as a trace term and a
log-determinant difference. Each term is bounded by
norm(A-B)_1/(2lambda), since the positive interpolation has
eigenvalues at least lambda. Compression by U contracts the
trace norm. Consequently the averaged uniform source error is
at most epsilon/lambda, independently of the number of probes.

This is a comparison of explicitly defined Gaussian response
readouts. Converting an original spin experiment into such a
readout requires a separately proved Gaussian replacement.
Session 5's CG supplies such a replacement for its stated
conditional-product statistic; it is not automatically a
replacement theorem for the full cube covariance here.

## 8. A paid comparison of actual physical sources

The source norm has a direct original-lattice interpretation.
For bounded Lipschitz functions f on the six unit faces, set
h_{face,x}=n^{-1}f_face(x/n). Tilewise approximation gives
norm(Q_J h)<=C_f 2^{-J}. Hence the dyadic norm H_t is bounded
uniformly in n for every 0<t<1. The actual field in the Hamiltonian
is beta_c n^{-3/2} f(x/n) on the corresponding face spins, with
edge and corner contributions added. No critical power-law
normalization or bulk-to-boundary identification is assumed.

Let h be deterministic with norm(W_t h)<=R, and put k=P_Jh.
Then e=h-k lies in Q_J and norm(e)<=R2^{-tJ}. Apply OL5 and
the scalar Gaussian integral to get
mu exp((e.Z)^2/(4v_J norm(e)^2))<=sqrt(2).
For every point on the conditional source segment k+u e, the
joint-law entropy under rho is at most Delta+D_R. The exact
Bregman formula for conditional exponential families therefore
gives, in each direction,

\[
 \boxed{
 E_\rho D(K_S^h\Vert K_S^{P_Jh}),\quad
 E_\rho D(K_S^{P_Jh}\Vert K_S^h)
 \le
 2c_\beta R^2 K_{\Delta,R}\,
             2^{-(2t+1)J}.
 }
 \tag{OL26}
\]

For example D(K^h||K^k)=integral_0^1 u e^T C(k+u e)e du.
The variance is at most the uncentered square; entropy bounds
its average by 4v_J norm(e)^2 K_{Delta,R}. Integration contributes
one half. For e=0 the assertion is exact.

The identical proof for the full original source laws gives

\[
 D(\mu_h\Vert\mu_{P_Jh}),\quad
 D(\mu_{P_Jh}\Vert\mu_h)
 \le
 2c_\beta R^2(D_R+a_0)2^{-(2t+1)J}.
 \tag{OL27}
\]

Pinsker gives the corresponding total-variation comparisons.
These are physical original-law source comparisons, independent
of the Gaussian surrogate in Section 7. They compare each
deterministic profile uniformly; they do not put a supremum
over record-selected directions inside OL26 for free.

For that stronger adaptive statement, t>1/2 suffices with a
different exponent. Use the trace estimate OL13 with weight W_t
and e(S)=Q_Jh(S). Each directed conditional entropy satisfies

\[
 \boxed{
 E_\rho\sup_{h\in\mathcal B_t(R)}
       D(K_S^h\Vert K_S^{P_Jh})
 \le
 \frac{R^2}{2}B_t^{\rm tail}K_{\Delta,R}
                   2^{-(2t-1)J},
 }
 \tag{OL28}
\]

and the same bound holds in reverse. This follows by
e^T C e <=R^2 tr(Q_J R_t C R_t Q_J), followed by the source
segment integral. The lost factor 2^{2J} is the paid dimension
cost of uniform direction selection. It is not silently replaced
by the deterministic-source rate.

Fixed-degree patch polynomials can replace patch constants.
With k_p=(p+1)(p+2)/2, the rank bounds acquire a factor k_p,
and each detail space remains inside the corresponding tile-zero
space in OL5. Thus B_s and the finite dimension bounds may be
multiplied by k_p. Smooth profiles with p+1 derivatives then
have bounded source norms for t<p+1. This extension does not
assume source regularity of actual strong covariance eigenvectors.

## 9. The exact one-pin orientation identity

This section uses the original finite-range DLR structure, rather
than only its matrix bounds. Write beta=beta_c and
m_u(S)=K_S sigma_{x(u)} for the raw boundary mean vector.
The exterior coordinate v has exactly one neighbor x(v) inside
the cube, even when that interior spin has another face occurrence.
Let S^v denote its flip, put a=m(S), b=m(S^v), and set
t_v=-S_v tanh(2beta). The exact conditional density ratio is

\[
 \frac{dK_{S^v}}{dK_S}(\sigma)
 =\frac{1+t_v\sigma_{x(v)}}{1+t_v a_v},
 \qquad
 b_u-a_u=\frac{t_v}{1+t_v a_v}
             \operatorname{Cov}_{K_S}(\sigma_{x(u)},\sigma_{x(v)}).
 \tag{OL29}
\]

No conditional normalizer is erased: it is the denominator
1+t_v a_v in this formula.

Finite energy gives abs(a_v)<=tanh(6beta). With
q_*=sech^2(6beta) and t_*=tanh(2beta), define

\[
 d_*=\frac{t_*q_*}{1+t_*}>0.
\]

Then abs(b_v-a_v)>=d_*. Dividing the v equation in OL29 gives
the full normalized covariance column,

\[
 \boxed{
 (C_S(0))_{uv}
 =\frac{\beta^2}{n}
       (1-a_v^2)\frac{b_u-a_u}{b_v-a_v}.
 }
 \tag{OL30}
\]

This is a stable algebraic orientation identity. It is not a
derivative in an artificial source parameter and does not require
a limiting difference step. The random-edge star record in OC
does not obey it: flipping that record changes an edge coupling,
and its conditional means are all zero.

There is a fully paid decoder criterion. Let A(S) be a finite
mean code, with clipped decoded vector mhat_A in [-1,1]^{d_n},
and write
eta^2=E_muS norm(mhat_A(S)-m(S))^2.
Encode its complete one-flip neighborhood,

\[
 T^{\rm germ}(S)
   =\big(A(S),A(S^1),\ldots,A(S^{d_n})\big).
 \tag{OL31}
\]

Use OL30 with the decoded means. To define it on every possible
approximation, replace 1/x by
r(x)=x/max(x^2,(d_*/2)^2). At the true denominator it equals 1/x;
its magnitude is at most 2/d_* and its Lipschitz constant at
most 4/d_*^2. Symmetrize the resulting matrix and project to the
positive semidefinite cone in Frobenius norm.

The original exterior marginal has
mu_S(S^v)/mu_S(S)<=R_beta:=exp(12beta), by single-site finite
energy. With L_d=4/d_*+4/d_*^2, direct subtraction of the column
formula gives

\[
 \boxed{
 E_{\mu_S}\|\widehat C_{T^{\rm germ}}-C_S(0)\|_{\rm op}^2
 \le E_{\mu_S}\|\widehat C_{T^{\rm germ}}-C_S(0)\|_F^2
 \le K_\beta\eta^2,
 \quad
 K_\beta=96\beta^4(1+R_\beta)(d_*^{-2}+L_d^2).
 }
 \tag{OL32}
\]

For detail, the column coefficient
(1-a_v^2)r(b_v-a_v) has magnitude at most 2/d_* and changes by
at most L_d(abs(error_a,v)+abs(error_b,v)).
The squared norm of the true difference b-a is at most 4d_n.
Summing the resulting two error terms over columns gives
16d_n(1+R_beta)(d_*^{-2}+L_d^2)eta^2 before multiplying by
beta^4/n^2. The flip-density comparison transfers all errors
at S^v back to their actual original-law averages. Symmetrization
and the positive projection do not increase Frobenius distance
from the true positive symmetric matrix.

Its code cost is explicit:

\[
 \log|\mathcal T^{\rm germ}|
 \le(d_n+1)\log|\mathcal A|,\qquad
 H_{\mu_S}(T^{\rm germ})
 \le(1+d_nR_\beta)H_{\mu_S}(A).
 \tag{OL33}
\]

For the entropy inequality, each flipped-code distribution is
bounded by R_beta times the original code distribution; its
entropy is at most R_beta times the original entropy, by
cross-entropy and nonnegativity of relative entropy. This
criterion has no unpaid assertion that neighboring code values
can be reconstructed from the center code.

## 10. An actual-model information barrier for the full mean route

The preceding mean criterion asks for eta=o(1), but already a
much weaker full-mean accuracy requires surface-order information.
Take a face away from its edges, with m=(n-2)^2 inner sites F
and their distinct exterior pins S_F. Put B=S minus S_F.
For fixed B, allow these pin values z to range continuously in
[-1,1]^m, through their original fields beta z. Let m_F(z;B)
be the corresponding vector of inner spin means.

Every interpolated single-site conditional variance is at least
q_*=sech^2(6beta). Conditional on the opposite checkerboard
parity, the spins of one parity are independent. For any vector
w supported in F, choose the parity carrying at least half its
squared norm. The variance decomposition gives

\[
 \operatorname{Cov}_{K_{z,B}}(\sigma_F)
 \succeq\frac{q_*}{2}I,\qquad
 \|m_F(z;B)-m_F(z';B)\|_2
 \ge\gamma_\beta\|z-z'\|_2,\qquad
 \gamma_\beta=\frac{\beta q_*}{2}.
 \tag{OL34}
\]

The second inequality follows by integrating this Hessian lower
bound along the segment and applying Cauchy--Schwarz. The upper
bound 6beta on each local field includes the interpolated face
pin, the other exterior pins, and all original interior neighbors.

Allow any code T(S), even randomized, and a mean decoder that is
also given B for free. Define its per-coordinate mean-square error

\[
 e_n^{\rm mean}
 =\frac1m E_{\mu_S}
      \|\widehat m_F(T,B)-m_F(S_F;B)\|_2^2.
 \tag{OL35}
\]

Given (T,B), choose a nearest mean vector among the 2^m possible
pin assignments. The triangle inequality and OL34 bound the
expected fraction p_err of incorrectly decoded pin bits by
p_err<=e_n^{mean}/gamma_beta^2.

Every exterior pin, even conditional on any subset of the other
recorded pins, has probability in [p_*,1-p_*], where
p_*=(1+exp(12beta))^{-1}. Thus
H(S_F|B)>=m h_2(p_*). Applying the binary entropy bound to the
decoding errors yields, whenever the error tends to zero,

\[
 \boxed{
 I(T;S)\ge I(T;S_F\mid B)
 \ge m\,[h_2(p_*)-h_2(p_{\rm err})]
 =h_2(p_*)n^2-o(n^2).
 }
 \tag{OL36}
\]

Raw S itself has O(n^2) bits, so this full-mean reconstruction task
has surface-order information complexity. No boundary independence
or critical exponent was assumed.

This is a statement about the full vector of raw boundary means.
It does not apply to a finite family of macroscopic block means
or to the scalar mean codes in MS/RM/HM. It also is not a lower
bound on covariance coding: the locally varying diagonal of C_S
is only of order 1/n, and high-information mean detail can cancel
from the covariance task. The direct matrix code in Section 6
deliberately does not encode that full raw mean vector.

## 11. The remaining Euclidean and strong-mode gap

OL20 tests the Hessian with two inverse source weights. For the
unweighted matrix, the direct conversion is

\[
 \|C_S(h)-\widehat C_T(h)\|_{\rm op}
 \le\|W_s\|_{\rm op}^2
       \|R_s[C_S(h)-\widehat C_T(h)]R_s\|_1
 \le n^{2s}
       \|R_s[C_S(h)-\widehat C_T(h)]R_s\|_1.
 \tag{OL37}
\]

The logarithmic schedule OL23 cannot pay this factor. Even
restricting to P_K costs up to 2^{2sK}. Conversely, SP34 asks
for positive source weights on strong covariance directions;
inverse-weight trace compactness does not furnish that estimate.

The actual DLR identity OL30 gives a new precise alternative:
encode appropriately normalized one-pin mean differences, or a
representation of their full matrix, without first recovering
the full raw mean vector. OL36 rules out treating that latter
recovery as a cheap intermediate step. No low-information
construction for the unsmoothed difference matrix is asserted.

The physical original-law statement obtained here is therefore
the full nonlinear Hessian chart in the explicit smooth-source
trace norm, together with the source comparisons OL26--OL28
and the exact pin-response decoder/interface. The original
Euclidean strong-mode code and the non-Gaussian conformal-limit
problem remain open.

## 12. Provenance and frozen-snapshot source scope

The source-compression program predates this note. In particular:

* Session 2, balaban-boundary-mode.md, BM10 and its dyadic source
  construction: original neutral-source Laplace input OL5.
* Session 2, balaban-response-code.md, BRQ13 and BRQ24--BRQ26:
  the existing finite source/log-normalizer code and its coupled
  source experiment. This note does not claim that smooth-source
  compression begins with OL20.
* This unit, entropy-controlled-boundary-stencils.md, ES18--ES24:
  original-law entropy transfer and the selected-probe distinction.
  The Gaussian integration and entropy variational step are reused.
* This unit, response-code-hessian.md, CH9, CH19--CH26 and
  CH31--CH33: finite-source Hessian decoding, source-tilt scope,
  covariance-only subcodes, hard-code mean mixing, and the norm
  conversion that must not be omitted.
* This unit, original-core-mode-selection.md, OM7--OM23, and
  original-covariance-compression.md, OC1--OC3: the original
  record, rank/information bounds and scalar covariance inputs.
  The present trace-class chart retains the original orientation;
  it is not the source average in OC4--OC19.
* This unit, response-spectral-shell.md, SH27, and the previously
  adopted DSS/infrared surface estimates: ordinary all-real-field
  bound C_0. The parity variance argument is the same elementary
  finite-energy mechanism used for CT's pin construction; its
  new use here is the original raw-mean information lower bound.

At the frozen head cda7b232ea2e2dd6aaf430f2127e4e5f292209d8,
the current unit-2 and unit-5 status records and the relevant
new scope/proof sections were read:

* Session 2, balaban-retained-locality.md, BRL7--BRL22, supplies
  an actual raw-boundary geometric cut with dense-block tails
  under every exterior and without a far-volume budget.
  balaban-dense-activity.md extends it to complete signed local
  energies and real sources with a paid normalizer. These are
  genuine stronger actual-law statements; their remaining thin
  paths and critical retained mean are not replaced by an
  original high-band Hessian premise.
* Session 2, balaban-local-correction.md, BLC28--BLC34, supplies
  exact original block kernels for every boundary/linear source
  and two-sided arbitrary-start path entropy. It can in principle
  evaluate the kernels used here. The strong-reference sampling
  cost remains explicit and possibly exponential, so it does
  not itself supply the covariance alphabet in OL21. The current
  hard-suppression result is a finite-patch pressure locality
  statement with its saturated seam cost, not an unproved
  covariance orientation bound.
* Session 5, conditional-gaussian-source-experiment.md,
  CG2--CG9 and CG18--CG25, keeps the complete conditional
  variance and the natural source-dependent retained prior.
  Its source-independent observation/posterior inverse and
  conditional-product Gaussian comparison are stronger than
  a moment assertion. They do not identify the full original
  cube with the Gaussian readout in OL25. No erased thermal
  residual or deterministic conditional-variance replacement
  is inserted here.
* The new hierarchical-mean-spatial-obstruction.md and
  mean-action-entropy-obstruction.md address scalar spatial
  Markov/action range and its entropy-density cost. Their scope
  is distinct from OL36's full boundary-mean vector information.
  thermal-gaussian-component.md identifies a stable original
  thermal Gaussian sector with its stated real-source caveat;
  it supplies no additional original magnetic Hessian premise
  used in this note.

The directly derived additions are the exponential weighted
quadratic envelope in this matrix form, its record-uniform
source-profile trace bounds and derivative, the complete finite
chart quantization and complexity, the actual source projections,
and the one-pin mean decoder with its physical information cost.
No new numerical calculation is needed for these finite identities.

### Bounded publication-scope update

A bounded status/frontier and selected-proof reading at main
48c9ff93dc64f880e7aa12d64d5528021dff930c leaves OL's premises and
Euclidean gap unchanged. Session 6's
[GS27--GS29 and GS45--GS46](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/gaussian-scalar-projection.md)
now reduce whole-Schwartz physical/own-sign matching at fixed
critical quartic strength to one regression defect and its scalar
drift; its product-sech profile connects to session 8's
[CM22 and CM38--CM41](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md).
The latter pays complete-mark cluster-walk smoothing for
t=o(R^2) and identifies an attainable invariant-mean criterion.
The remaining common mark mean is not proved, and neither
statement is a source-norm estimate for original Ising cube
eigenvectors. Session 6's
[RJ26--RJ30](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/replica-joint-decoupling.md)
does give a genuine original-model conditional covariance
concentration estimate: it is for finitely many overlap probes
given a complete base spin replica, with error controlled by
the stated signal-collapse quantity Q_R. That conditioning and
observable differ from C_S(h). Session 8's
[AS26--AS32 and Section 8](https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/annular-source-decoupling.md)
pay complete fixed-window quadratic defect families, their fixed
derivatives, and source-cluster record decoupling in the specified
endpoint ranges. Their fixed observation window does not supply
the growing boundary-Hessian code. These advances sharpen the
neighboring source and conditional-covariance interfaces without
being substituted for OL37's missing Euclidean payment. This is
a bounded publication update, not a full current-source survey.

