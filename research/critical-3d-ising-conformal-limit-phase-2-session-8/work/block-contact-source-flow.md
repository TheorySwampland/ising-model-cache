# Nonlinear block contacts and actual-law source projection

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch;
research snapshot `c2dee357a8aec69ab20467a588e44bd14622b964`.
The complete unit ENTRY and root guide were read. These are author
derivations using the paid inputs identified below, not an independent
review, numerical certificate, or literature-priority claim.

## 1. Result and provenance

The one-site theorem [HO], HO7--HO13, controls finite nonlinear
sources of a coefficient times a one-site heatbath residual. Session
7's new [OP], OP23--OP29, proves a **zero-source** block-contact
variance bound with cost proportional to block volume. OP35--OP46
then gives a finite conditional-predictor test for scalar projection
under the actual quartic sign law. Those results are inputs and are
credited here.

The addition is a whole-source version of the block construction.
For any bounded record supported in a cube, replacing it by its
conditional expectation given the exterior changes its entire bounded
smooth-source experiment by a symmetric-relative-entropy error of
order

\[
       \text{block volume}\times
       \text{squared microscopic source norm}.
\]

Overlapping translates are treated together. The conditional
expectations retain the complete infinite exterior dependence of the
sign specification. There is no independent-block approximation,
block spectral-gap estimate, or small-influence hypothesis.

At the actual fixed-\(g\) sign-variance normalization, this permits
block radii \(r=o(R^{1/3})\), with \(R\) the observation radius. The
same calculation upgrades OP's scalar certificate to **all bounded
source experiments**, with symmetric-KL error
\(O(r^3/R+e_r^2)\), where \(e_r\) is the paid predictor-plus-truncation
error. The sign-source log-MGF error is the sharper
\(O(r^3/R+e_r)\). A final section gives the corresponding actual
physical/own-sign source kernels, conditional on that same
certificate.

These statements do not establish that the scalar certificate
converges for the quartic conditional mean. They also do not compare
the actual sign law with the original nearest-neighbor Ising law.

## 2. Complete specification and the conditional tilt identity

Let \(\nu\) be a sign Gibbs law on \(\mathbb Z^3\) with a complete
bounded interaction \(\Phi=(\Phi_S)\). Suppose, for some
\(\lambda>0\),

\[
 J_\lambda=
 \sup_i\sum_{S\ni i}|S|e^{\lambda\operatorname{diam}_\infty S}
                         \|\Phi_S\|_\infty<\infty .
 \tag{BC1}
\]

Arbitrary signed interactions of arbitrary order are allowed. The
sum in BC1 includes all of them. Translation invariance and spin-flip
symmetry are unnecessary through Section 5. They will be imposed
where the actual-law odd-observable inputs are used.

For an integer \(r\ge0\), write
\(B_r=\{z:|z|_\infty\le r\}\), \(b_r=|B_r|=(2r+1)^3\),
\(B_x=x+B_r\), and
\(T_B=E_\nu[\,\cdot\mid \sigma_{B^c}]\). For an arbitrary family
of records satisfying

\[
 \operatorname{supp}F_x\subset B_x,\qquad
 \sup_x\|F_x\|_\infty\le M,
 \qquad
 P_x=T_{B_x}F_x,\quad N_x=F_x-P_x,
 \quad N_w=\sum_xw_xN_x,
 \tag{BC2}
\]

we have \(T_{B_x}N_x=0\). Initially all weights have finite support.
The conditional expectation \(P_x\) is generally quasilocal on the
whole exterior, rather than a function of a fixed nearest boundary.
The Gibbs specification supplies a version for every exterior
configuration, which is the version used in all oscillations below.

For a finite set \(C\), define its full oscillation by

\[
 \omega_C U=
 \sup_{\substack{\sigma,\sigma'\\
                  \sigma_{C^c}=\sigma'_{C^c}}}
              |U(\sigma)-U(\sigma')| .
 \tag{BC3}
\]

For a real bounded tilt \(S\), let
\(\nu_S=e^S\nu/\nu(e^S)\). Its conditional distribution on \(B_x\)
is exactly the original conditional distribution tilted by the
restriction of \(S\). If \(\pi\) is any finite probability law,
then differentiating \(\pi_t=e^{tU}\pi/\pi(e^{tU})\) gives
\(d\pi_t(F)/dt=\operatorname{Cov}_{\pi_t}(F,U)\). The elementary
range bound
\(|\operatorname{Cov}(F,U)|\le\operatorname{osc}(F)
\operatorname{osc}(U)/4\) therefore proves

\[
 \begin{split}
 \nu_S N_x
   &=\nu_S\big[(T_{B_x}^{S}-T_{B_x})F_x\big],\\
 |\nu_S N_x|&\le {M\over2}\,\omega_{B_x}S .
 \end{split}
 \tag{BC4}
\]

This holds for an arbitrarily large finite tilt. It does not assume
mixing of the conditional block law or of the tilted infinite-volume
law. BC1 makes each conditional Hamiltonian absolutely and uniformly
convergent; the interpolation is a finite-state calculation on its
interior spins. The same proof applies to finite Gibbs systems with
fixed boundary conditions and uniform BC1 constants.

## 3. A block-oscillation bound that counts overlap exactly

Define the symmetric interaction majorant, for \(i\ne j\), by

\[
 k_{ij}=\sum_{S\ni i,j}\|\Phi_S\|_\infty,
 \qquad k_{ii}=0,
 \qquad
 \sup_i\sum_j e^{\lambda|i-j|_\infty}k_{ij}\le J_\lambda .
 \tag{BC5}
\]

Consider disjoint cubes \(B_x,B_y\). Changing the exterior of
\(B_y\) only in \(B_x\) changes its conditional Hamiltonian by a
function with norm at most
\(2I_{xy}\), where
\(I_{xy}=\sum_{S:S\cap B_x\ne\varnothing,
S\cap B_y\ne\varnothing}\|\Phi_S\|_\infty\).
The range-covariance calculation used in BC4 gives

\[
 \omega_{B_x}P_y
       \le 2M\min\{1,I_{xy}\},\qquad
 I_{xy}\le\sum_{i\in B_x,j\in B_y}k_{ij}.
 \tag{BC6}
\]

Indeed the Hamiltonian difference has range at most \(4I_{xy}\)
and \(F_y\) has range at most \(2M\). This proves the second
bound inside the minimum; boundedness proves the first.

For nearby or overlapping cubes we use the direct bound
\(\omega_{B_x}N_y\le4M\). For far cubes the direct record \(F_y\)
does not depend on \(B_x\), so only BC6 remains. Thus the symmetric
matrix

\[
 A_{xy}=
 \begin{cases}
  4M,& |x-y|_\infty\le3r+2,\\
  2M\displaystyle\sum_{i\in B_x,j\in B_y}k_{ij},
       &|x-y|_\infty>3r+2
 \end{cases}
 \quad\hbox{satisfies}\quad
 \omega_{B_x}N_y\le A_{xy}.
 \tag{BC7}
\]

There are exactly \((6r+5)^3\) possible nearby centers. For a
far pair of centers, every contributing site pair has
\(|i-j|_\infty>r+2\). Each site belongs to exactly \(b_r\)
translated cubes. Hence, for fixed \(x\),

\[
 \begin{split}
 \sum_{|x-y|_\infty>3r+2}
       \sum_{i\in B_x,j\in B_y}k_{ij}
  &\le b_r^2 J_\lambda e^{-\lambda(r+2)},\\
 \max\!\left\{\sup_x\sum_y A_{xy},
                    \sup_y\sum_x A_{xy}\right\}
  &\le C_\Phi M b_r,
 \quad
 C_\Phi=500+2J_\lambda
              \sup_{u\in\mathbb Z_{\ge0}}
                         (2u+1)^3e^{-\lambda(u+2)}<\infty .
 \end{split}
 \tag{BC8}
\]

The constant is deliberately loose and independent of \(r\).
The column bound follows from symmetry, including when the potential
and records are not translation invariant. Schur's test gives
\(\|A\|_{\ell^2\to\ell^2}\le C_\Phi M b_r\).

This is the nonlinear addition to OP's covariance-row argument.
Summing single-coordinate sensitivities over both blocks would give
an unnecessarily large \(b_r^2\) cost. BC7 pays a nearby cube only
once, even when it overlaps in many sites. The apparently quadratic
far cost in BC8 is absorbed by the complete interaction's exponential
tail. No disjoint-block factorization occurs.

## 4. Finite nonlinear contact sources

Set

\[
 a(S,w)={M\over2}\sum_x|w_x|\omega_{B_x}S,
 \qquad
 v_r(w)={C_\Phi\over2}M^2b_r\|w\|_2^2 .
 \tag{BC9}
\]

Using BC4 with the **full** tilt \(S+tN_w\), and then BC7--BC8,
gives

\[
 |\nu_{S+tN_w}N_w|
 \le a(S,w)+|t|v_r(w).
 \tag{BC10}
\]

Integration in \(t\), and the identity
\(D_{\rm sym}(\nu_S,\nu_{S+tN_w})
=t(\nu_{S+tN_w}N_w-\nu_SN_w)\), prove

\[
 \boxed{
 \begin{split}
 |\log\nu e^{S+tN_w}-\log\nu e^S|
        &\le |t|a(S,w)+\tfrac12t^2v_r(w),\\
 D_{\rm sym}(\nu_S,\nu_{S+tN_w})
        &\le2|t|a(S,w)+t^2v_r(w).
 \end{split}}
 \tag{BC11}
\]

Here \(D_{\rm sym}\) is the sum of the two directed relative
entropies. Setting \(S=0\) yields, for every real \(t\),

\[
 \boxed{\log\nu e^{tN_w}\le\tfrac12t^2v_r(w)},
 \qquad
 \nu N_w=0,\quad \nu N_w^2\le v_r(w),
 \quad \|N_w\|_p\le C\sqrt p\,\sqrt{v_r(w)}\quad(p\ge2).
 \tag{BC12}
\]

In particular \(\|N_w\|_4^2\le4v_r(w)\), by integrating the
usual two-sided Gaussian tail. OP24 supplied a zero-source variance
bound of this order; BC11 and the all-\(t\) estimate BC12 are the
finite nonlinear extension.

There is a direct predictor consequence with no oscillation-norm
assumption on the original records. Put
\(F_h=\sum_yh_yF_y\), \(P_h=\sum_yh_yP_y=F_h-N_h\).
Since \(\omega_{B_x}F_y\le2M\) and it is zero unless
\(|x-y|_\infty\le2r\),
\(a(F_h,h)\le M^2(4r+1)^3\|h\|_2^2\le8M^2b_r\|h\|_2^2\).
BC11 with \(S=F_h,t=-1,w=h\) gives

\[
 \boxed{
 \begin{split}
 |\log\nu e^{F_h}-\log\nu e^{P_h}|
       &\le C_\Phi' M^2b_r\|h\|_2^2,\\
 D_{\rm sym}(\nu_{F_h},\nu_{P_h})
       &\le C_\Phi' M^2b_r\|h\|_2^2 .
 \end{split}}
 \tag{BC13}
\]

One can take \(C_\Phi'=16+C_\Phi\). Every record in BC2,
including an even or noncentered record and a record whose support
grows with \(r\), is covered by the same constants. The intermediate
tilted laws need not retain association.

For infinite absolutely summable weights, finite truncations
converge uniformly because \(F_x,P_x,N_x\) are uniformly bounded.
BC10--BC13 therefore pass directly to those weights. For more general
square-summable contact weights, BC12 also defines the centered
contact sum by its \(L^p\) limit. Only the summable case is needed
for the smooth source experiments below.

## 5. Growing-block source representatives and finite halos

Use the existing weighted source Hilbert space from [TE], TE2:

\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
 \quad \mathcal E=\mathcal H^*,\qquad
 h_{a,x}(f)=c_a f(ax),\quad \rho_a=c_a^2a^{-3}.
 \tag{BC14}
\]

The paid sampling and evaluation bounds are
\(\|h_a(f)\|_2^2\le C\rho_a\|f\|_{\mathcal H}^2\) and
\(\|\delta_z\|_{\mathcal E}\le C\langle z\rangle^{-4}\).
They hold for \(0<a\le1\) and for continuous representatives.
BC13 therefore implies, uniformly on \(\|f\|_{\mathcal H}\le H\),

\[
 \begin{split}
 |\log\nu e^{F_{h_a(f)}}-\log\nu e^{P_{h_a(f)}}|
 +D_{\rm sym}(\nu_{F_{h_a(f)}},\nu_{P_{h_a(f)}})
       &\le C_{\Phi,H}M^2b_r\rho_a,\\
 \|\nu_{F_{h_a(f)}}-\nu_{P_{h_a(f)}}\|_{\rm TV}
       &\le C_{\Phi,H}M\sqrt{b_r\rho_a}.
 \end{split}
 \tag{BC15}
\]

The identity on the common sign configuration space is a
source-independent comparison in both directions. If the experiments
are observed only through their fields, take the two conditional
distributions from the joint zero-source law of the original and
predictor fields. These are source-independent Bayes kernels.
Data processing of BC15 bounds both resulting experiment deficiencies
by the same TV error. This is not a claim of TV closeness between
the two unprocessed zero-source field marginals, which can have
different supports.

There is also a whole-field bound on the original coupling. Let
\(\mathcal N_a=c_a\sum_xN_x\delta_{ax}\). For an orthonormal basis
\((e_j)\) of \(\mathcal H\), apply BC12 to each coordinate and
use Minkowski in \(L^{p/2}\). The evaluation identity gives

\[
 \sum_j\sum_x c_a^2|e_j(ax)|^2
      =c_a^2\sum_x\|\delta_{ax}\|_{\mathcal E}^2
      \le C\rho_a.
\]

Consequently

\[
 \boxed{\|\mathcal N_a\|_{L^p(\nu;\mathcal E)}
       \le C_\Phi\sqrt p\,M\sqrt{b_r\rho_a},\qquad p\ge2.}
 \tag{BC16}
\]

In particular \(b_{r_a}\rho_a\to0\), with uniformly bounded
\(M,J_\lambda,\lambda^{-1}\), gives both entire source-experiment
equivalence and a vanishing whole contact field. Useful sufficient
windows are:

| Normalization | Bound for \(\rho\) | Sufficient growing radius |
| --- | --- | --- |
| Trial power \(c_a=c\,a^{3-\Delta}\), \(\Delta<3/2\) | \(c^2a^{3-2\Delta}\) | \(r_a=o(a^{-1+2\Delta/3})\) |
| Original Ising pressure coefficient \(b_a\le Ca^{9/4}\) | \(Ca^{3/2}\) | \(r_a=o(a^{-1/2})\) |
| Fixed-\(g\) actual-sign variance coefficient, Section 6 | \(C_g/R\) | \(r_R=o(R^{1/3})\) |

The pressure inequality here is an inherited normalization bound;
BC15 itself does not need a source-pressure bound for \(\nu\).

### 5.1 Nested conditional prediction

For a fixed record \(A\) supported in \(B_{r_0}\), put
\(P^{(r)}=T_{B_r}A\), \(r\ge r_0\). The tower property gives
\(T_{B_s}P^{(r)}=P^{(s)}\) for \(s\ge r\). BC15 compares every
translated predictor field directly to the original record, so a
sequence of radii up to \(r_a\) costs the final volume budget,
rather than a sum of budgets over all previous radii.

For one nested sequence of blocks, the exact nonlinear conditional
map \(\mathcal R_BU=\log T_Be^U\) also obeys
\(\mathcal R_C\mathcal R_BU=\mathcal R_CU\) when \(B\subset C\).
Each such map preserves the partition function exactly:
\(\nu e^{\mathcal R_BU}=\nu e^U\).
This single-block tower identity is not a product rule for all
overlapping translated blocks. The predictor sources in BC13--BC15
are defined as sums of their actual conditional records on one common
configuration space; their proof never replaces them by independent
block updates.

### 5.2 Paying for a strictly finite halo

For \(L\ge2r+2\), cut the conditional Hamiltonian of \(B_x\) by
retaining terms \(S\subset x+B_L\), and let \(\widehat P_x\)
be the resulting finite-halo predictor of \(F_x\). BC1 bounds the
omitted Hamiltonian by \(b_rJ_\lambda e^{-\lambda(L-r)}\).
The same covariance interpolation proves

\[
 \sup_x\|P_x-\widehat P_x\|_\infty
   \le C M b_rJ_\lambda e^{-\lambda(L-r)}=:\zeta_{r,L}.
 \tag{BC17}
\]

Since \(\sum_x|f(ax)|\le Ca^{-3}\|f\|_{\mathcal H}\), the
source difference is bounded deterministically by
\(\theta_a=C_H\zeta_{r,L}|c_a|a^{-3}\). A bounded tilt difference
of size \(\theta_a\) changes its log normalizer by at most
\(\theta_a\), and its symmetric KL by at most \(\theta_a^2\):
use the integral of the variance along the tilt path and the range
bound for that difference. Therefore the original and finite-halo
predictor experiments have log-MGF error
\(O(M^2b_r\rho_a+\theta_a)\) and two-way TV error
\(O(M\sqrt{b_r\rho_a}+\theta_a)\). Only TV and log normalizers
are combined in this statement; no triangle inequality for KL is
being used.

For example, at pressure normalization take
\(r_a=\lfloor a^{-\kappa}\rfloor\), \(0<\kappa<1/2\), and
\(L_a=2r_a+2\). Then \(\theta_a\to0\) exponentially fast in
\(r_a\), while \(aL_a\to0\). This produces strictly local,
growing-block representatives of the same source experiment. More
generally a logarithmic halo is chosen by the explicit condition
\(\zeta_{r,L}|c_a|a^{-3}\to0\). The complete predictor theorem
BC15 does not require making this truncation.

## 6. The actual-law scalar certificate controls whole source experiments

The rest of the note uses the actual critical quartic sign law
\(\nu=\nu_g\), at one fixed sufficiently large finite \(g\), with
the **complete** interaction from [OP], OP1--OP2. Its association,
global spin-flip symmetry, and source-moment estimates are the paid
inputs OP5--OP7 and OP59. Association comes from the actual physical
ferromagnetic model; it is not inferred from signs of effective
multi-spin coefficients.

In this section every record family is translated from one record,
\(U_x=U\circ\tau_x\), with \(\sigma_{0,x}=\sigma_x\).
For an odd bounded quasilocal record \(U\), write
\(\mathcal A(U)=\sum_i\delta_iU\), with the half-oscillation
convention of OP3. The needed input is

\[
 \|U_h\|_p\le C_g\sqrt p\,\mathcal A(U)
                  \sqrt{V(|h|)},\qquad p\ge2,
 \quad
 V(|h|)=E_{\nu_g}\Big(\sum_x|h_x|\sigma_x\Big)^2.
 \tag{BC18}
\]

In particular these centered odd sources have Gaussian moment
generating bounds, with scale
\(\mathcal A(U)\sqrt{V(|h|)}\). One may obtain this directly by
expanding the even moments in the exponential series; symmetry
removes the odd moments. A uniform Gaussian moment bound for a
tilted or signed-effective-interaction law is not being assumed.

Choose the nonnegative reference bump \(f_0\) of OP59 and put

\[
 v_{g,R}=E_{\nu_g}\Big(\sum_xf_0(x/R)\sigma_x\Big)^2,
 \quad c_R=v_{g,R}^{-1/2},\quad
 h_x(f)=c_R f(x/R),\quad
 \rho_R={R^3\over v_{g,R}}\le {C_g\over R}.
 \tag{BC19}
\]

The last inequality is OP7's fixed-model lower bound. The cube
comparison in OP59 and the embedding
\(P(f)=\sum_z\sup_{u\in z+[0,1]^3}|f(u)|
\le C\|f\|_{\mathcal H}\) give
\(V(|h(f)|)\le C_g\|f\|_{\mathcal H}^2\).
The embedding follows by weighted local Sobolev embedding and
Cauchy--Schwarz in the cube index. Thus BC18 provides uniform
source envelopes on each \(\mathcal H\)-ball at the actual
variance normalization, without assuming a scaling limit.

Let \(A\) be odd and bounded with summable oscillations. For the
finite-certificate application take the exponentially summable case
of OP35. Let \(A^{[r]}\) be the auxiliary fair-sign truncation
supported in \(B_{\lfloor r/2\rfloor}\), and set

\[
 \begin{split}
 F&=A^{[r]}-c\sigma_0,\quad M=\|A\|_\infty+|c|,\\
 N&=(I-T_{B_r})F,\qquad Q=T_{B_r}F,
       \qquad R_0=A-A^{[r]},\\
 e_r(c)&=\mathcal A(Q)+\mathcal A(R_0),\qquad
 L_A=\mathcal A(A)+|c|,\\
 A-c\sigma_0&=N+Q+R_0.
 \end{split}
 \tag{BC20}
\]

This is OP36's exact decomposition. The fair averaging constructs a
record and does not alter \(\nu_g\). Neither \(Q\) nor the
complete tail \(R_0\) is dropped.

**Theorem BC-P.** Fix bounds on \(|c|\) and
\(V(|h|)\). With constants depending on those bounds, \(g\),
\(\|A\|_\infty\), \(\mathcal A(A)\), and BC1, but not on
\(r\) or the support of \(h\),

\[
 \boxed{
 \begin{split}
 |\log\nu_g e^{A_h}-\log\nu_g e^{cS_h}|
   &\le M b_rL_A\|h\|_2^2
                 +C e_r(c)\sqrt{V(|h|)},\\
 D_{\rm sym}\big((\nu_g)_{A_h},(\nu_g)_{cS_h}\big)
   &\le C\big\{M^2 b_r\|h\|_2^2
                           +e_r(c)^2V(|h|)\big\}.
 \end{split}}
 \tag{BC21}
\]

Here \(S_h=\sum_xh_x\sigma_x\). The comparison is under the
actual sign law on both sides.

### 6.1 Proof, including source envelopes and the KL direction issue

Let \(D=A_h-cS_h=N_h+U_h\), where \(U=Q+R_0\), and set
\(S_t=(1-t)cS_h+tA_h\), \(0\le t\le1\).
These sources are odd, so \(\nu_ge^{S_t}\ge1\). BC18 bounds
\(\nu_ge^{2S_t}\) uniformly by a constant depending only on
\(L_A^2V(|h|)\). This uses the original law and the oscillations
of \((1-t)c\sigma_0+tA\), not the possibly large oscillations
of the boundary predictor \(Q\).

For any random variable \(Z\), Cauchy--Schwarz therefore gives

\[
 E_{(\nu_g)_{S_t}} Z^2
    \le(\nu_g Z^4)^{1/2}(\nu_ge^{2S_t})^{1/2}.
 \tag{BC22}
\]

BC12 yields \(\|N_h\|_4^2\le C M^2b_r\|h\|_2^2\), while
BC18 gives \(\|U_h\|_4^2\le C_ge_r(c)^2V(|h|)\).
The exact identity
\(D_{\rm sym}=\int_0^1\operatorname{Var}_{(\nu_g)_{S_t}}D\,dt\)
and BC22 prove the second line of BC21. This is a direct symmetric-KL
proof; combining two directed KL inequalities would not suffice.

For the first line, differentiate the log normalizer along \(S_t\).
The exact conditional identity BC4 bounds the contact contribution
more sharply than its fourth moment. Indeed
\(\omega_{B_x}S_t\le2\sum_{i\in B_x}\delta_iS_t\), and the
translation kernel
\(\sum_{i\in B_x}\delta_i[(1-t)c\sigma_0+tA]_y\)
has both row and column sums at most \(b_rL_A\). Thus
\(|E_{(\nu_g)_{S_t}}N_h|\le M b_rL_A\|h\|_2^2\).
The remaining expectation is at most
\(C e_r(c)\sqrt{V(|h|)}\), by BC18 and the same source envelope.
Integration proves the first line. This also explains why small
summed-oscillation errors enter the log-MGF estimate linearly but
the symmetric-KL estimate quadratically.

### 6.2 Explicit actual-law windows and finite certificates

At BC19's normalization, uniformly on
\(\|f\|_{\mathcal H}\le H\), BC21 becomes

\[
 \boxed{
 \begin{split}
 |\log Z_A(f)-\log Z_{c\sigma}(f)|
      &\le C_{g,A,H}\{b_r\rho_R+e_r(c)\},\\
 D_{\rm sym}\big((\nu_g)_{A_h},(\nu_g)_{cS_h}\big)
      &\le C_{g,A,H}\{b_r\rho_R+e_r(c)^2\},\\
 \| (\nu_g)_{A_h}-(\nu_g)_{cS_h}\|_{\rm TV}
      &\le C_{g,A,H}\{\sqrt{b_r\rho_R}+e_r(c)\}.
 \end{split}}
 \tag{BC23}
\]

The constants are uniform over bounded candidate coefficients. If
OP38's certificate sequence \(e_{r_n}(c_n)\to0\) exists, OP39
already proves automatic convergence to a unique coefficient
\(c_A\), with \(|c_n-c_A|\le e_{r_n}(c_n)\). Absorbing that
extra spin term in \(U\) replaces the error by at most \(2e_{r_n}\)
and gives BC23 with the fixed coefficient \(c_A\).

Choose any \(0<\kappa<1/3\). Along an increasing subsequence of
certificate radii, let \(n(R)\to\infty\) grow slowly enough that
\(r_{n(R)}\le R^\kappa\). Then

\[
 b_{r_{n(R)}}\rho_R=O_g(R^{3\kappa-1})\to0,
 \qquad e_{r_{n(R)}}(c_{n(R)})\to0.
 \tag{BC24}
\]

This explicitly converts an arbitrarily slow successful certificate
sequence into a diagonal family of whole source experiments. No rate
for the certificate is presumed.

For a feasible finite-halo linear-program certificate
\(\widehat d_{r,L}\) from OP45, the completely paid error is

\[
 e_r(c)\le
 \epsilon_r+\widehat d_{r,L}
   +C_{\lambda,J_\lambda}M b_r(1+L)^3
                           e^{-\lambda(L-r)},
 \qquad \epsilon_r=\mathcal A(A-A^{[r]}).
 \tag{BC25}
\]

This is OP44--OP46, not a new truncation claim. Substituting its
right side into BC23 gives a finite error bar for an entire bounded
source experiment, rather than only a zero-source field variance.
All retained interaction coefficients and the critical parameter must
have the certified errors required in OP. No numerical feasible
sequence with vanishing error for \(A=m_0\) is supplied here.

### 6.3 Whole-field error under the same certificate

There is a quantitative version of OP60. With its Hermite Hilbert
space \(\mathscr H_{-5}\), BC12 and BC18 give

\[
 \boxed{
 \left\|c_R\sum_x(A_x-c\sigma_x)\delta_{x/R}
          \right\|_{L^p(\nu_g;\mathscr H_{-5})}
 \le C_{g,A,p}\{M\sqrt{b_r\rho_R}+e_r(c)\},
 \qquad 1\le p<\infty .}
 \tag{BC26}
\]

To see the summability explicitly, for a Hermite function \(e_\ell\)
the unweighted sampling inequality and its derivative formulas give
\(\|h(e_\ell)\|_2\le C\sqrt{\rho_R}(1+|\ell|)\).
The inherited cube bound is
\(P(e_\ell)\le C(1+|\ell|)^3\). Thus the squared contact and
residual coordinate bounds are dominated by a constant times
\(M^2b_r\rho_R(1+|\ell|)^2+e_r(c)^2(1+|\ell|)^6\).
After multiplication by \((1+|\ell|)^{-10}\), the
\(O((n+1)^2)\) multiplicity at level \(n\) makes both sums finite.
Minkowski in \(L^{p/2}\) proves BC26 for \(p\ge2\); smaller
\(p\) follow from \(p=2\). This proof uses the contact bound for
the whole block record, and the oscillation norm only for the two
explicit residuals.

## 7. Conditional upgrade to actual physical/own-sign source experiments

Take \(A=m_0\), the actual conditional amplitude observable
\(m_x=E_{\mu_g}[\phi_x\mid\sigma]\), at the same fixed \(g\).
Write \(X_h=\sum_xh_x\phi_x\) and \(m_h=\sum_xh_xm_x\).
Use precisely the paid OP6.1--OP6.2 inputs: the physical and sign
sources have uniform Gaussian exponential envelopes at BC19's
common actual-sign normalization, and the conditional physical noise
satisfies, in particular,

\[
 Z_h=\sum_xh_x(\phi_x-m_x),\qquad
 \|Z_h\|_{L^4(\mu_g)}\le C_g\|h\|_2.
 \tag{BC27}
\]

This is a fixed-fourth-moment input; no Gaussian conditional-noise
bound of unproved uniformity in the moment order is needed.

Already, without a scalar certificate, BC27 and the two source
envelopes give
\(D_{\rm sym}((\mu_g)_{X_h},(\mu_g)_{m_h})
\le C_{g,H}\rho_R\). The proof is BC22 along the path from
\(X_h\) to \(m_h\), whose difference is just \(Z_h\).
Thus removal of conditional amplitude noise is paid at the level
of whole nonlinear experiments. The remaining conditional step is
projection of the actual sign record \(m_0\) onto one spin.

On the **same actual physical configuration space**, compare
\((\mu_g)_{X_h}\) and \((\mu_g)_{cS_h}\). Their source difference is
\(Z_h+N_h+U_h\). Along the interpolation between these two
sources, centering bounds the normalizer below by one. Hölder bounds
the exponential envelope by those of the two endpoints. Applying
BC22 to the three terms, using BC27, BC12 and BC18, proves

\[
 \boxed{
 D_{\rm sym}\big((\mu_g)_{X_h},(\mu_g)_{cS_h}\big)
  \le C_{g,A,H}\{(1+M^2b_r)\rho_R+e_r(c)^2\}.}
 \tag{BC28}
\]

The endpoint-envelope argument also gives

\[
 |\log\mu_ge^{X_h}-\log\nu_ge^{cS_h}|
   \le C_{g,A,H}\{\sqrt{(1+M^2b_r)\rho_R}+e_r(c)\}.
 \tag{BC29}
\]

For example, apply
\(|e^X-e^Y|\le|X-Y|(e^X+e^Y)\), Cauchy--Schwarz, and the
lower bound one on both normalizers. The sharper contact contribution
to the sign-source log-MGF in BC21 is not asserted for a physical
source without an additional conditional cumulant calculation.

There are concrete source-independent kernels for this comparison:

\[
 \mathsf S(\phi)=\operatorname{sign}\phi,
 \qquad K_g(d\phi\mid\sigma)=\mu_g(d\phi\mid\sigma).
 \tag{BC30}
\]

The second kernel is the **actual** zero-source conditional amplitude
law. It is not a product amplitude approximation. Exactly,
\(K_g(\nu_g)_{cS_h}=(\mu_g)_{cS_h}\). The deterministic sign map
and this reverse kernel, by Pinsker and data processing of BC28,
compare the physical-source and own-sign-source experiments in both
directions with error
\(C_{g,A,H}\{\sqrt{(1+M^2b_r)\rho_R}+e_r(c)\}\).
They are selected before the source. Projection to observed fields
gives the corresponding field-experiment kernels as in Section 5.

If the predictor certificate converges, BC24 and OP39 replace the
candidate by one scalar \(c_g\) and make these errors vanish on
every bounded \(\mathcal H\)-ball. This upgrades OP61's conditional
physical/sign field equivalence to finite nonlinear source
experiments. The first-order constraint on any such \(c_g\) remains
exactly OP58; this note does not compute or assume its higher-order
magnetic contribution.

## 8. What is established and what remains open

The unconditional block conclusions BC11--BC17 use only bounded
local records and the complete interaction norm. They apply to all
records, all real finite sources, and all Gibbs states satisfying
those hypotheses. They establish a polynomial-cost block contact
class and growing conditional-predictor representatives, including
strictly finite halos when their displayed tail cost is paid.

The actual-law scalar conclusions BC21--BC30 additionally use the
paid odd-observable moment comparison and actual critical variance.
They are quantitative implications of a specified finite predictor
certificate. Its convergence for the actual nonlinear conditional
mean is still missing. Summed boundary sensitivity cannot simply be
declared small: OP48 shows that
\(\mathcal A(T_B\sigma_0)\ge1\) whenever the relevant source
susceptibility diverges. The whole magnetic mode survives exterior
prediction of a spin even though the interior contact part is null.

No block gap, critical relaxation bound, original-law replacement,
or deletion of a high-degree record has entered the proof. Whole
source-experiment equivalence here does not establish universality
between different critical sign priors, full-mesh field uniqueness,
strict RG contraction O1, or the target conformal limit.

## Sources and provenance

- [HO], especially HO7--HO17, is the earlier nonlinear one-site
  contact theorem and its growing-support budget. The block theorem
  here does not claim that the one-site mechanism is new.
- [OP], read at the pinned research snapshot, supplies OP24's block
  variance proof, OP35--OP46's actual-law scalar certificate, and the
  model-specific complete-interaction, association, moment, lower
  variance and conditional physical-noise inputs stated above.
  The quantitative fixed-model variance lower bound in BC19 is
  adopted from its OP7; no uniform-in-\(g\) version is used.
- [TE], TE2, and [HO], HO14--HO17, supply the weighted source space,
  sampling bounds and pressure normalization used in Section 5.
- Every new finite-tilt, block-oscillation and source-experiment
  inequality needed in this note is derived above. No numerical
  experiment or independently audited theorem is claimed.

[HO]: https://github.com/TheorySwampland/ising-model-cache/blob/3834f4e5dcebec5918a7cbb658a7b5bc925a9268/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md
[OP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md
[TE]: true-law-source-experiments.md
