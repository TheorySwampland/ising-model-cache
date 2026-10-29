# Rare retained density under the actual finite positive tilt

Date: 2026-10-29 (UTC). Forward derivation from BPC, BIS and BPG,
with the complete ENTRY and repository guide reread. This is an
author derivation, not an independent audit of those inputs.

## 1. Result and scope

The original joint retained-bad tail survives a finite positive
nonlinear reweighting as a quantitative density estimate under its
**actual retained marginal**. The conditional partition function is
kept in that marginal throughout. The BIS24 pressure budget and a
global second-moment budget give complementary ways to pay the
change of measure. Keeping the eight parity classes
until after taking count generating functions improves the density
scale from Q_ret to Q_ret^8 in the balanced chart.

Consequently the complete exceptional contribution obtained by
deleting ownership cubes with c_x or b_x bad vanishes in every fixed
L^k on an explicit power-cell schedule. The tilt volume must remain
comparable to the observation volume. This does not supply local
retained-component rarity uniformly under an arbitrarily large far
tilt, or a result under an additional magnetic source.

Write the original critical zero-field state and fixed BPC chart as
\[
 \mu(d\tau,dS)=\nu_{\rm int}(d\tau)\mathcal K^\tau(dS),\qquad
 c_x(\tau)={\bf1}\{\ell_x(\tau)>\delta\},\qquad
 G(\tau)=\{x:c_x(\tau)=0\}.
 \tag{BRD1}
\]
The original flags b_x(S) and c_x(tau) are fixed at zero source;
neither is recomputed after reweighting. Use n>=2, m=n+1,
\[
 \epsilon=432\beta_c^2\chi n^2\rho^{m-2},\quad
 \eta=432\beta_c^2\chi n^2\rho^{mr_0-2},\quad
 q_0=\left(qe^{\epsilon+\eta}/\delta\right)^{1/8}<1,
 \qquad r_0\ge1,\quad\chi=105,\quad\rho=2895/2956.
 \tag{BRD2}
\]
Here q is BPC3's original joint bad-flag parameter. BPC10 gives
nu_int(c_I=1)<=q_0^|I| for every finite set I. More sharply, BPC8
and the defining threshold give that same bound with q_0^8 in
place of q_0 when I lies in one parity class. The strong retained
law is never replaced by an independent law.

## 2. The full finite-tilt law and its pressure budget

Let Lambda be a deterministic finite set of T cells. For each
retained record take measurable coefficients
0<=u_x(tau)<=U 1_G(tau), with u_x=0 outside Lambda. Equivalently,
z_x=e^{u_x}-1 lies between zero and (e^U-1)1_G. Define
\[
 \begin{split}
 W_\Lambda(\tau,S)&=\exp\!\left(\sum_{x\in\Lambda}u_x(\tau)b_x(S)\right),\quad
 Z_\Lambda(\tau)=\mathcal K^\tau(W_\Lambda),\quad P_\Lambda=\log Z_\Lambda,\\
 \mu_\Lambda^+(d\tau,dS)&=
       \frac{W_\Lambda(\tau,S)}{\mu(W_\Lambda)}\mu(d\tau,dS),\\
 \nu_\Lambda^+(d\tau)&=
       \frac{e^{P_\Lambda(\tau)}}{\nu_{\rm int}(e^{P_\Lambda})}
                         \nu_{\rm int}(d\tau),\qquad
 \mu_\Lambda^+(dS\mid\tau)=\mathcal K_u^\tau(dS).
 \end{split}
 \tag{BRD3}
\]
All normalizers are exact. Since 1<=W_Lambda<=e^{UT}, these laws
exist for arbitrary finite Lambda, including when the coefficients
depend on the retained record.

For fixed tau, interpolate the coefficient vector from zero to u,
keeping its good set and flags fixed. BIS9 and BIS24 hold throughout
this cube of coefficients and give, at each good target,
\[
 \partial_{u_x}P=\mathcal K_u^\tau(b_x)\le p_U,
 \qquad p_U=\min\{1,\delta e^{\eta+2\epsilon+27U}\},
 \qquad a_P=U p_U.
 \tag{BRD4}
\]
Thus, with M_Lambda=sum_(x in Lambda)c_x,
\[
 \boxed{\quad
 0\le P_\Lambda(\tau)\le
 p_U\sum_{x\in\Lambda}u_x(\tau)
 \le a_P(T-M_\Lambda(\tau)).\quad}
 \tag{BRD5}
\]
This is a bound on the full conditional pressure, without discarding
any multispin or compatibility weights. BPG supplies a local action
for this pressure under its propagation criterion; the density
argument here only needs the more direct BIS bound BRD5. In
particular, no contraction of the retained critical law is assumed.

## 3. The general joint-tail transfer

Take a deterministic nonempty observation set A subset Lambda.
Put N=|A|, R=T/N>=1 and M=sum_(x in A)c_x. Positivity and the joint
tail imply, for s>=0,
\[
 \nu_{\rm int}(e^{sM})
 =\sum_{I\subset A}(e^s-1)^{|I|}\nu_{\rm int}(c_I=1)
 \le(1-q_0+q_0e^s)^N.
 \tag{BRD6}
\]
There is no independence assertion in this positive polynomial
comparison. Since nu_int(e^P)>=1 and M_Lambda>=M, BRD5 yields
\[
 \nu_\Lambda^+(e^{hM})
 \le e^{a_PT}(1-q_0+q_0e^{h-a_P})^N,
 \qquad h\ge a_P.
 \tag{BRD7}
\]
Let D(b||q)=b log(b/q)+(1-b)log((1-b)/(1-q)), with the usual
endpoint values. Chernoff's inequality, followed by optimization
over h-a_P>=0, proves
\[
 \boxed{
 \nu_\Lambda^+(M\ge bN)
 \le\min\{1,\exp[-N\{D(b\Vert q_0)-a_P(R-b)\}]\},
 \qquad q_0\le b\le1.
 }
 \tag{BRD8}
\]
For A=Lambda the pressure loss is a_P(1-b). This already controls
density under the changed retained law, rather than bounding the
total variation of that law by an extensive error.

For completeness, the actual relative entropy is also explicit:
\[
 \mathcal H(\nu_\Lambda^+\Vert\nu_{\rm int})
 =\nu_\Lambda^+(P_\Lambda)-\log\nu_{\rm int}(e^{P_\Lambda})
 \le a_PN(R-\bar m),\qquad
 \bar m=\nu_\Lambda^+(M/N).
 \tag{BRD9}
\]
The entropy inequality h E_+(M)-H<=log E(e^{hM}), obtained by
Jensen after changing measure, combines with BRD6. Optimizing in
h>=0 gives D(bar m||q_0)<=a_P(R-bar m) when bar m>=q_0.

## 4. Eight-color count bounds and the sharper density scale

Set r=q_0^8. BPC8 gives nu_int(c_I=1)<=r^|I| within each of the
eight parity classes. Decompose A into those classes A_j and write
M_j=sum_(x in A_j)c_x. Applying the positive expansion separately
to M_j, and then Holder with eight equal exponents, gives
\[
 \nu_{\rm int}(e^{sM})
 \le\prod_{j=1}^8\nu_{\rm int}(e^{8sM_j})^{1/8}
 \le(1-r+r e^{8s})^{N/8},\qquad s\ge0.
 \tag{BRD10}
\]
Empty classes contribute one. Correlations between classes and
overlap between their retained supports cause no difficulty.
Replacing BRD6 by BRD10 in the same proof gives
\[
 \begin{split}
 \nu_\Lambda^+(e^{hM})
 &\le e^{a_PT}(1-r+r e^{8(h-a_P)})^{N/8},\qquad h\ge a_P,\\
 \nu_\Lambda^+(M\ge bN)
 &\le\min\{1,e^{-N\Psi_R(b)}\},\qquad r\le b\le1,\\
 \Psi_R(b)&=\tfrac18D(b\Vert r)-a_P(R-b).
 \end{split}
 \tag{BRD11}
\]
The factor eight divides the rate; it no longer takes an eighth
root of the typical count-density parameter.

The entropy inequality likewise gives
\[
 \begin{split}
 \tfrac18D(\bar m\Vert r)&\le a_P(R-\bar m)\quad(\bar m\ge r),\\
 \bar m&\le
 \frac{8a_PR+\log(1+(e-1)r)}{1+8a_P}
 \le8a_PR+(e-1)r.
 \end{split}
 \tag{BRD12}
\]
The second line uses h=1/8 in the entropy inequality and holds
without the condition bar m>=r. It is uniform in N.

Choose the balanced original chart delta=sqrt(q). Then
\[
 r=\delta e^{\epsilon+\eta},\qquad
 p_U\le e^{\epsilon+27U}r,\qquad
 a_P\le U e^{\epsilon+27U}r.
 \tag{BRD13}
\]
For bounded R, fixed U and bounded epsilon, BRD12 is therefore an
O(r) retained-bad density bound under the actual reweighted law.
No smallness of a_P T is necessary. For example, any sufficiently
large fixed C makes Psi_R(Cr) positive of order r as r tends to
zero: D(Cr||r)/r tends to C log C-C+1, which can exceed the fixed
pressure constant by an arbitrary factor.

There is a stronger global entropy budget in the original joint
law. Even for retained-dependent coefficients,
1<=W_Lambda<=exp(U sum_(x in Lambda)b_x). BPC3's original joint
parameter q, before any retained threshold or coloring loss, gives
\[
 \begin{split}
 c_2&=\log[1+q(e^{2U}-1)],\qquad \mu(W_\Lambda^2)\le e^{Tc_2},\\
 \mathcal H(\nu_\Lambda^+\Vert\nu_{\rm int})
 &\le\mathcal H(\mu_\Lambda^+\Vert\mu)
 \le\log\frac{\mu(W_\Lambda^2)}{\mu(W_\Lambda)^2}\le Tc_2.
 \end{split}
 \tag{BRD14}
\]
The first entropy inequality is the marginal chain rule; the
second is Jensen under mu_Lambda^+. Positivity gives mu(W)>=1.
Under the balanced choice q=r^2 exp(-2epsilon-2eta), hence
c_2<=(e^{2U}-1)r^2. This quadratic density cost improves the
order-r pointwise pressure budget after averaging the original law.

Combining BRD14 with BRD10's entropy bound gives, when bar m>=r,
D(bar m||r)<=8Rc_2. Since D''(b||r)=1/[b(1-b)]>=1/b,
D(b||r)>=(b-r)^2/(2b) for b>=r. Solving the resulting quadratic
inequality proves, also when bar m<r,
\[
 \boxed{\quad
 \bar m\le r+4\sqrt{rRc_2}+16Rc_2
       =r+O_{U,R}(r^{3/2}).\quad}
 \tag{BRD15}
\]
For tails, Cauchy--Schwarz gives
mu_Lambda^+(E)<=mu(E)^{1/2} exp(Tc_2/2). Apply the original
eight-color Chernoff bound to the retained-count event to get
\[
 \nu_\Lambda^+(M\ge bN)
 \le\min\{1,\exp[-N\{D(b\Vert r)/16-Rc_2/2\}]\},
 \qquad r\le b\le1.
 \tag{BRD16}
\]
One may take the better of BRD11 and BRD16. The latter halves
the original entropy rate while reducing the volume cost to O(r^2).

## 5. The composite exceptional region in the actual full law

Write d_x=c_x vee b_x. Let H=sum_(x in A)(1-c_x)b_x and
D_A=M+H=sum_(x in A)d_x.
Use BIS10 on each parity class at fixed tau. If
\[
 r_h=\delta e^{3\epsilon+\eta+27U}<1,
 \qquad
 \mathcal K_u^\tau(e^{sH})
 \le(1-r_h+r_he^{8s})^{(N-M)/8}
 \le(1-r_h+r_he^{8s})^{N/8},\qquad s\ge0,
 \tag{BRD17}
\]
the displayed count bound follows by the same eight-class Holder
argument. It holds record by record. Averaging under the actual
nu_Lambda^+ preserves it without any further change-of-measure cost.
Consequently, for 2 max(r,r_h)<=b<=1,
\[
 \boxed{
 \mu_\Lambda^+(D_A\ge bN)
 \le\min\{1,e^{-N\Psi_R(b/2)}\}
      +e^{-ND(b/2\Vert r_h)/8}.
 }
 \tag{BRD18}
\]
Indeed D_A>=bN requires M>=bN/2 or H>=bN/2. This estimate concerns
the original complete joint spin law with its positive factors,
not a gas averaged against the old retained marginal.

The sharper singleton BIS9 bound also gives
E_+(H|tau)<=p_U(N-M), so
\[
 \frac{\mu_\Lambda^+(D_A)}N
 \le p_U+(1-p_U)\bar m
 \le p_U+8a_PR+(e-1)r.
 \tag{BRD19}
\]
In the balanced chart r_h=e^{2epsilon+27U}r. Both the retained and
composite expected densities are O_(U,R)(r) for bounded R and
large n. Arbitrary near hard conditioning is not part of this law.

The global entropy route sharpens this further in the balanced
chart. Within one parity class I, the original conditional bound
on the good subfamily is K^tau(d_I=1)<=r^{|I|-M_I}. Integrating
against the original retained law, and using its one-class
positive generating polynomial, gives
\[
 \mu(d_I=1)\le[r+(1-r)r]^{|I|},\qquad
 r_d=2r-r^2,\qquad
 \mu(e^{sD_A})\le(1-r_d+r_de^{8s})^{N/8},\quad s\ge0.
 \tag{BRD20}
\]
This is BPC20's argument with the parity information preserved.
Apply BRD14 to the full joint law and BRD20 to its observable
D_A. The same entropy and Cauchy--Schwarz proofs yield
\[
 \begin{split}
 \mu_\Lambda^+(D_A/N)&\le r_d+4\sqrt{r_dRc_2}+16Rc_2
                   =2r+O_{U,R}(r^{3/2}),\\
 \mu_\Lambda^+(D_A\ge bN)&\le
 \min\{1,\exp[-N\{D(b\Vert r_d)/16-Rc_2/2\}]\},
 \qquad r_d\le b\le1.
 \end{split}
 \tag{BRD21}
\]
This alternative needs the original-law joint tail but no BIS
smallness assumption on r_h. Both routes retain the exact weight.

The global route has a broader weight scope. If a strictly positive
complete weight satisfies |log W|<=U N_b, N_b=sum_(x in Lambda)b_x,
then Jensen gives mu(W)>=exp(-UqT). Its actual normalized law
mu_W=W mu/mu(W) and retained marginal therefore obey BRD14--BRD16
and BRD21 with
\[
 c_2\ \hbox{replaced by}\quad
 c_2^{\pm}=\log[1+q(e^{2U}-1)]+2Uq=O_U(r^2).
 \tag{BRD22}
\]
Indeed mu(W^2)<=e^{Tc_2}, and the lower normalizer supplies exactly
the additional 2Uq. This includes bounded signed complete energies
supported on the original bad flags, with no truncation of their
multispin dependence. Hard zero weights are excluded. The density
and deletion results extend this way; the BPG/BNR compatibility
below remains restricted to their positive good-chart product.

## 6. Power-cell scales and exceptional-field deletion

Let a tend to zero through microscopic spacings and take a dyadic
cell size n asymptotic up to constants to a^{-zeta}, 0<zeta<1.
Fix r_0, U and a balanced chart with K_n=kappa log n+O(1). BPC3
and BPC12 give the count-rarity exponent
\[
 p_c=\kappa/1024,\qquad
 r=n^{-p_c+o(1)},\qquad
 r_h,p_U,a_P=O_U(r),\quad c_2=O_U(r^2),\qquad
 q_0=n^{-p_c/8+o(1)}.
 \tag{BRD23}
\]
Thus the exponent here is eight times the one obtained by first
replacing all color information with the common joint parameter.

Let A=A_a be the ownership cubes meeting a fixed bounded physical
box of positive volume, and take deterministic Lambda_a containing
A_a with |Lambda_a|<=R_*|A_a|. In particular,
N=|A_a| is comparable to a^{-3(1-zeta)}. Fix a proposed field
normalization exponent Delta_phi>=0 and choose vartheta>0 with
\[
 \boxed{\quad
 \Delta_\phi+\vartheta
 <\min\{\zeta p_c,\,3(1-\zeta)\}.
 \quad}
 \tag{BRD24}
\]
Set b_a=a^{Delta_phi+vartheta}. Then b_a is much larger than r_d.
The elementary inequality D(u||v)>=u log(u/v)-u shows that the
entropy term in BRD21 is at least c b_a log(1/a) for all
sufficiently small a. Its volume cost is O(r^2), hence smaller
than that amount. Alternatively BRD18 gives the same conclusion.
Therefore
\[
 \mu_{\Lambda_a}^+(D_{A_a}/N>b_a)
 \le2\exp\{-c a^{-\omega}\log(1/a)\},\qquad
 \omega=3(1-\zeta)-\Delta_\phi-\vartheta>0.
 \tag{BRD25}
\]
All constants may depend on the fixed volume ratio and the strict
gaps in BRD24, but not on the microscopic spacing.

The ownership cubes C_x=mx+{0,...,m-1}^3 partition all original
lattice sites, including separator sites. For a bounded test f
supported in the physical observation box, define the exceptional
part of the original field by
\[
 \begin{split}
 \Phi_a^{\rm bad}(f)&=
 c_*a^{3-\Delta_\phi}\sum_{x\in A_a}(c_x\vee b_x)
                         \sum_{i\in C_x}\sigma_i f(ai),\\
 |\Phi_a^{\rm bad}(f)|&\le
 |c_*|\|f\|_\infty a^{3-\Delta_\phi}m^3D_{A_a}
 \le C_f a^{-\Delta_\phi}D_{A_a}/N.
 \end{split}
 \tag{BRD26}
\]
This is a pathwise estimate using only |sigma_i|=1 and
a^3m^3N=O(1). Deleting these cubes retains all spins in the other
cubes and produces exactly the field difference BRD26.
On the event complementary to BRD25 it is at most C_f a^vartheta;
everywhere it is at most C_f a^{-Delta_phi}. Hence for each fixed
1<=k<infinity,
\[
 \boxed{
 \mu_{\Lambda_a}^+\bigl(|\Phi_a^{\rm bad}(f)|^k\bigr)
 \le C_{f,k}a^{k\vartheta}
   +C_{f,k}a^{-k\Delta_\phi}
                    e^{-c a^{-\omega}\log(1/a)}
 \longrightarrow0.
 }
 \tag{BRD27}
\]
The same statement holds for a fixed finite vector of compact
tests. Their full and deleted field vectors consequently have
the same subsequential distributional limits whenever these
exist. Equality of their full-field polynomial moments additionally
requires suitable uniform moments of the full fields; BRD27 alone
does not provide them.

If only first-moment deletion is needed, BRD21 and BRD26 give the
weaker sufficient condition
\[
 \mu_{\Lambda_a}^+(|\Phi_a^{\rm bad}(f)|)
 \le C_f a^{-\Delta_\phi}r
 =a^{\zeta p_c-\Delta_\phi+o(1)}\longrightarrow0,
 \qquad \zeta p_c>\Delta_\phi.
 \tag{BRD28}
\]
This does not need the second inequality in BRD24. The stronger
condition there pays all fixed exceptional-field moments using
one schedule. Logarithmic cell growth would not make this
deterministic a^{-Delta_phi} bound vanish for Delta_phi>0.

The companion [nonlinear response](balaban-nonlinear-response.md),
BNR30--BNR36, has a common power-cell regime with the present result:
\[
 0<\zeta<3/5,\quad 0\le\Delta_\phi<3/2,\quad\kappa>16384,\qquad
 \Delta_\phi+\vartheta<
        \min\{\zeta\kappa/1024,\,3(1-\zeta)\}.
 \tag{BRD29}
\]
The threshold condition gives t=o(n^{-2}); the scale restriction
makes n^{5/2}a^{3/2} tend to zero in BNR's noise estimate. For
example, zeta=1/4 and kappa>16384 work for
Delta_phi in (1/2,1) and a fixed sufficiently small vartheta.
Both the centered nonlinear hidden noise and the composite
exceptional contribution then vanish under the same actual finite
tilt. The retained conditional mean remains a critical object.

## 7. What the density theorem does not localize

The ratio R is part of every bound. If the positive tilt extends
through a much larger distant region while A stays fixed, BRD5
pays a_P|Lambda|; the present proof does not cancel that pressure.
BPG's small local pressure action by itself gives no contraction
of the critical retained law. A volume-uniform local retained
component estimate under arbitrary far reweighting requires an
additional retained-law response or geometric conditional estimate.

The base law here is the original zero-source law for which BPC's
joint tails hold. The assertion does not condition it on arbitrary
retained raw boundaries or introduce an unbudgeted source tilt.
It compares finitely many tilt factors at one scale, with no
cross-scale closure, identified critical exponent or conformal-limit claim.

## Source and derivation record

* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC2--BPC12 and BPC19--BPC22: exact disintegration, original
  fixed flags, one-color retained moments, joint and composite
  tails, and the balanced scale.
* [balaban-insertion-stability.md](balaban-insertion-stability.md),
  BIS9--BIS11 and BIS24: the actual positive-kernel singleton and
  one-color joint estimates and pressure derivative budget.
* [balaban-core-propagation.md](balaban-core-propagation.md):
  the accompanying complete local pressure action. Its propagation
  theorem is not required for the finite density transfer itself.
* [balaban-nonlinear-response.md](balaban-nonlinear-response.md),
  BNR30--BNR36: the separate centered hidden-noise result used only
  in the common-regime observation after BRD28.

The pressure-weighted retained density bounds, color-preserving
count transfer, entropy estimate and actual-law exceptional-field
deletion are derived here. All microscopic mass and original
bad-flag inputs retain the provenance stated in their source notes.
