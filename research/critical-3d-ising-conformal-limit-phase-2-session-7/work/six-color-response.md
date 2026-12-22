# Exact high-color cancellation and complete bond-geometry transport

**Twelfth-batch continuation.** [GF](critical-geometric-flow.md), GF1–GF35, pays the complete retained coefficient drift in integrated normalized-shape response using [IM](cluster-iic-scalar-identification.md). It gives equivalent geometry-only formulas with raw own-sign cluster masses, keeps the thermodynamic limit after integration, and separates the deterministic amplitude correction from any unproved derivative of the IIC law. Vanishing of the full geometric response is still open.

Date: 2026-10-28 (America/Los_Angeles). Eleventh exploration batch.
Status: author derivation with the inherited and concurrent in-unit
inputs identified below; not independent review or a priority claim.
ENTRY.md was reread in full.

**Thirteenth-batch continuation.** [GCR](geometric-cluster-response.md) converts the complete remaining bond score into positive opening flows and explicit cluster-merger increments, including entire sources and a finite convex certificate. This keeps every action order and distinguishes the actual critical slope from the finite variance-calibration slope; no vanishing of the resulting growing-scale geometric covariance is proved.

The sixth-color diagram in SS and LT is marginal under the available
infrared upper bound. This note does **not** prove that its standalone
sign-score insertion decays. Instead, the complete physical response
admits an exact cancellation which removes the need to estimate that
insertion separately:

- Every color sector of degree at least four in the complete sign
  score is the negative of the corresponding sector in the complete
  conditional radial-kernel score. In a softness direction at fixed
  temperature, this identity holds for every positive color degree.
- The combined physical response therefore has an exact color-zero/two
  formula. The dilation Ward identity replaces its quartic score by
  a quadratic mass/energy score, retaining the scalar variance contact.
- Conditioning on bonds and signs gives a different, color-linear
  retained source. Its complete radial-noise correction is paid at the
  endpoints by \(O(\tau/\chi)\). Its exact retained flow has a
  color-zero bond score and a color-one coefficient drift, with all
  hardening orders retained and no singular score at the hard endpoint.

The new zero-source bond action identifies the first geometric
softness score explicitly: apart from edge count and constants it is
the local degree square \(\sum_x k_x^2\). The shared action derivation
also supplies a key input to this batch's
[bond-parameter-comparison.md](bond-parameter-comparison.md) (BP).
That note proves, in particular, Lipschitz continuity of the actual
critical curve. The association and parameter-comparison proof belongs
there; it is not repeated here.

These are reductions of the remaining physical response. Neither the
resulting cluster-geometry covariance nor the complete coefficient
drift is proved irrelevant. There is no fixed-strength universality
or conformal-limit conclusion.

## 1. The two scores that must be combined

Work first in a finite free graph \(D=(V_D,E_D)\) of maximum degree
six, with homogeneous \(\beta\) in a fixed positive compact interval
and \(0<\tau\le\tau_0\). The actual law is
\[
 d\mu_{\tau,\beta}(\phi)\propto
 \exp\left\{\beta E(\phi)-\tau^{-1}Q(\phi)\right\}\,d\phi,
 \quad
 E=\sum_{\{x,y\}\in E_D}\phi_x\phi_y,\quad
 Q=\sum_x(\phi_x^2-1)^2,\quad M=\sum_x\phi_x^2.
 \tag{SX1}
\]
Every edge is counted once. Put \(s=\operatorname{sign}\phi\), and
write \(\nu\) for the exact sign marginal. The uncentered physical
parameter scores are
\[
 \mathcal U_\tau=\tau^{-2}Q,\qquad \mathcal U_\beta=E.
 \tag{SX2}
\]
Choose the unnormalized sign log weight obtained by integrating the
unnormalized density in SX1 on each orthant. Then its derivatives are
\[
 \mathcal A_t(s)=E[\mathcal U_t\mid s],\qquad
 \mathcal R_t(\phi)=\mathcal U_t(\phi)-\mathcal A_t(s),
 \qquad E[\mathcal R_t\mid s]=0,\quad t\in\{\tau,\beta\}.
 \tag{SX3}
\]
Changing the sign-independent normalization of that log weight adds
only constants. The normalized sign score is
\(\mathcal A_t-E\mathcal A_t\), and the normalized physical score is
\(\mathcal U_t-E\mathcal U_t\). Covariance centering is retained
throughout.

Fix a nonzero nonnegative source \(w\), real or complex sources
\(|u_j|\le w\), and \(F_X=\prod_{j=1}^pX_{u_j}\), where
\(X_u=\sum_xu_x\phi_x\). Let \(V=E X_w^2\), and define the linear
response functional
\[
 \mathfrak C_{F,w}(A)
 =V^{-p/2}\left[
       \operatorname{Cov}(F_X,A)
       -\frac p2\frac{E F_X}{V}\operatorname{Cov}(X_w^2,A)\right].
 \tag{SX4}
\]
The ordinary finite expectation derivative gives
\[
 \partial_t\frac{E F_X}{V^{p/2}}
           =\mathfrak C_{F,w}(\mathcal U_t)
           =\mathfrak C_{F,w}(\mathcal A_t)
                     +\mathfrak C_{F,w}(\mathcal R_t).
 \tag{SX5}
\]

The second term is exactly LT's conditional-kernel response, not a
newly chosen correction. Indeed, at each fixed sign record,
\[
 \partial_t E[F_X\mid s]
       =\operatorname{Cov}(F_X,\mathcal U_t\mid s)
       =E[F_X\mathcal R_t\mid s].
 \tag{SX6}
\]
The same identity with \(F_X=X_w^2\), followed by averaging, proves
that LT9's \(\mathcal K_{F,t}\) equals
\(\mathfrak C_{F,w}(\mathcal R_t)\). All conditional radial cumulants
are present in this identity. In particular a small endpoint
kernel error is not substituted for its derivative.

## 2. Pointwise cancellation of every high color

Use the actual Edwards--Sokal coupling. Given radii \(r_x=|\phi_x|\)
and bonds \(\omega\), the physical FK clusters have independent fair
colors \(\varepsilon_C\), and \(\phi_x=r_x\varepsilon_{C(x)}\).
For any square-integrable function of the joint configuration, let
\(\Pi_q\) denote its orthogonal projection onto the products of
exactly \(q\) distinct cluster colors:
\[
 \Pi_q A
   =\sum_{\substack{\mathcal B\subset\mathcal C(\omega)\\
                    |\mathcal B|=q}}
        E_\varepsilon\!\left[A\prod_{C\in\mathcal B}\varepsilon_C
                            \,\middle|\,r,\omega\right]
                       \prod_{C\in\mathcal B}\varepsilon_C.
 \tag{SX7}
\]
At a fixed finite graph this is a finite expansion. It is applied
at the current model parameters; no parameter derivative of the
projection is being taken.

The softness score in SX2 is a function of radii alone. The energy
has the exact decomposition
\[
 \mathcal U_\tau=\Pi_0\mathcal U_\tau,\qquad
 E=E_0+\sum_{C<C'}J_{CC'}\varepsilon_C\varepsilon_{C'},
 \tag{SX8}
\]
where
\[
 E_0=\sum_{\substack{\{x,y\}\in E_D\\C(x)=C(y)}}r_xr_y,\qquad
 J_{CC'}=\sum_{\substack{\{x,y\}\in E_D\\
                       x\in C,\ y\in C'}}r_xr_y.
 \tag{SX9}
\]
The convention in the second sum counts each physical edge once.
An edge in \(E_0\) need not itself be open: its endpoints may be
connected elsewhere. These coefficients are functions of the full
geometry, not necessarily local functions of the bond record.

Apply the linear projection SX7 to the pointwise identity
\(\mathcal U_t=\mathcal A_t+\mathcal R_t\). One obtains
\[
 \boxed{\begin{aligned}
 \Pi_q\mathcal R_\tau&=-\Pi_q\mathcal A_\tau
                                  &&(q\ge1),\\
 \Pi_q\mathcal R_\beta&=-\Pi_q\mathcal A_\beta
                                  &&(q\ge3).
 \end{aligned}}
 \tag{SX10}
\]
Odd degrees vanish by spin-flip parity, so the second line removes
every even degree at least four. The first line also removes degree
two. These are pointwise identities on the joint space, before an
expectation, normalization or path integral is taken.

In particular, for either parameter and every even \(q\ge4\),
\[
 \boxed{\quad
 \mathfrak C_{F,w}(\Pi_q\mathcal A_t)
       +\mathfrak C_{F,w}(\Pi_q\mathcal R_t)=0.
 \quad}
 \tag{SX11}
\]
For these degrees the two variance-response terms vanish separately
by color orthogonality of the raw quadratic source. Thus SX11 also
states cancellation of the unnormalized degree-\(p\) insertions.
When \(p<q\), each is already zero; for \(p\ge q\), cancellation is
still exact. No bound on \(\mathfrak D_6\), no anomalous exponent and
no averaging of observation scales is required.

### 2.1 The opposite partner of the four-star is explicit

Along a parameter path, the complete SS/LT four-color sign score is
\[
 \Pi_4(dH_{\rm sign})
       =-\mathcal Q_{\rm star}^{[4]}\,dc
                                 +\mathcal E_{\rm sign}^{[4]},
 \qquad c=\frac3{64}\tau^2\beta^3.
 \tag{SX12}
\]
Here the remainder is the complete remainder already specified in
SS48 and LT32, not a truncated action. SX10 gives its exact
conditional-kernel partner:
\[
 \Pi_4(\mathcal R_\tau\,d\tau+\mathcal R_\beta\,d\beta)
       =+\mathcal Q_{\rm star}^{[4]}\,dc
                                 -\mathcal E_{\rm sign}^{[4]}.
 \tag{SX13}
\]
Consequently both the signed leading star and its entire fourth-color
remainder cancel in the combined physical response. LT35's
nonpositive sign for the sign-score component remains correct. It
does not describe an uncanceled contribution to the full physical
response.

There is no conflict with LT21's bound for the *sum* of conditional
kernel sectors. That estimate does not bound each projected kernel
sector separately. After deleting its high-color part, one cannot
assign LT21's \(O(T^2)+o_R(1)\) estimate to the remaining low-color
kernel without another argument. The surviving radial and cluster
geometry response below can contain those cancellations.

### 2.2 Entire source functions

For a fixed source list set
\[
 Y(z)=\sum_jz_jX_{u_j}/\sqrt V,\qquad Z(z)=E e^{Y(z)},\qquad
 \mathfrak C_{z,w}(A)
  =\operatorname{Cov}(e^{Y(z)},A)
   -\frac{\operatorname{Cov}(X_w^2,A)}{2V}
                                      E[Y(z)e^{Y(z)}].
 \tag{SX14}
\]
This functional is linear in \(A\), and is the exact response of
the variance-normalized source MGF. Equation SX6 applies to the
conditional MGF as well, with the normalizer derivative displayed
in SX14. Thus SX10--SX11 hold with \(\mathfrak C_{z,w}\) on every
fixed complex source compact set.

Finite quartic tails justify differentiating these integrals; the
identities are entire identities for the unnormalized source MGF.
No logarithm is taken across a possible complex partition-function
zero. Cauchy's formula recovers all fixed mixed source derivatives.

## 3. The explicit physical color-zero/two response

### 3.1 The Ward replacement and its scalar contact

Retain ST's exact dilation identity. If
\[
 \mathscr D=\sum_x\phi_x\partial_{\phi_x},\qquad
 \mathscr W=\sum_x\phi_x\partial_{\phi_x}
                       [\tau^{-1}Q-\beta E],
\]
then \(\operatorname{Cov}(F,\mathscr W)=E\mathscr D F\).
For a homogeneous degree-\(p\) polynomial, its contribution to
SX4 is exactly zero. It also vanishes in SX14, since
\(\operatorname{Cov}(e^Y,\mathscr W)=E[Ye^Y]\) and
\(\operatorname{Cov}(X_w^2,\mathscr W)=2V\).

The algebraic identity ST6 therefore gives the normalized
quadratic response one-form
\[
 d\left(\frac{E F_X}{V^{p/2}}\right)
  =\mathfrak C_{F,w}
       \left(-\tau^{-2}M\,d\tau
             +E\left[d\beta+\frac{\beta}{2\tau}d\tau\right]\right).
 \tag{SX15}
\]
The notation means applying the linear functional separately to
the two parameter measures. For the scalar variance, the dilation
contact must instead be retained:
\[
 d\log V
   =\frac{d\tau}{2\tau}
      -\frac{\operatorname{Cov}(X_w^2,M)}{\tau^2V}\,d\tau
      +\frac{\operatorname{Cov}(X_w^2,E)}V
                       \left[d\beta+\frac{\beta}{2\tau}d\tau\right].
 \tag{SX16}
\]
ST already proved these Ward identities for finite smooth curves.
Their use here identifies the remaining physical low-color
response after SX10. It is not presented as a new Ward theorem.

For the actual critical curve let
\[
 b(\tau)=\beta_c(1/\tau),\qquad u(\tau)=\sqrt\tau\,b(\tau).
 \tag{SX17}
\]
CV proves that \(u\) is nondecreasing; the new BP comparison proves
that \(b\) is Lipschitz on the retained hardening interval, including
zero. Thus \(db=b'(\tau)d\tau\), with bounded \(b'\) almost
everywhere, and
\[
 d\beta+\frac{\beta}{2\tau}d\tau
          =\tau^{-1/2}du,\qquad du\ge0
                  \quad\text{along }\beta=b(\tau).
 \tag{SX18}
\]
The derivative is only used almost everywhere. On every positive
softness interval the finite-observation expectations are smooth
functions of the model parameters, so the chain rule is valid.
The separate singular terms in SX15--SX16 are not asserted to be
absolutely integrable at zero. Section 6 supplies a regular retained
representation and pays that endpoint.

### 3.2 Fourth shape and scalar formulas

For one nonnegative source, condition on \((r,\omega)\), and write
\[
 W_C=\sum_{x\in C}w_xr_x,\quad
 T_W=\sum_CW_C^2,\quad U_W=\sum_CW_C^4,\quad
 K_W=3T_W^2-2U_W,\quad V=ET_W,\quad M_4=EK_W.
 \tag{SX19}
\]
All expectations of geometric quantities here are under the actual
joint radial/bond law. Define
\[
 \mathcal G_0(A)
     =\operatorname{Cov}(K_W,A)
          -\frac{2M_4}{V}\operatorname{Cov}(T_W,A),
\]
\[
 \mathcal G_2(J)
     =4E\sum_{C<C'}J_{CC'}W_CW_{C'}
        \left[3T_W-2(W_C^2+W_{C'}^2)-\frac{M_4}{V}\right].
 \tag{SX20}
\]
Color averaging gives the complete critical fourth-shape response
\[
 \boxed{\quad
 d\left(\frac{E X_w^4}{V^2}\right)
  =V^{-2}\left[
       -\tau^{-2}\mathcal G_0(M)\,d\tau
       +\tau^{-1/2}\{\mathcal G_0(E_0)+\mathcal G_2(J)\}\,du
             \right].
 \quad}
 \tag{SX21}
\]
The exact scalar response is
\[
 \boxed{\begin{split}
 d\log V={}&\frac{d\tau}{2\tau}
       -\frac{\operatorname{Cov}(T_W,M)}{\tau^2V}\,d\tau\\
 &+\frac{\tau^{-1/2}}V
       \left[\operatorname{Cov}(T_W,E_0)
                   +2E\sum_{C<C'}J_{CC'}W_CW_{C'}\right]du .
 \end{split}}
 \tag{SX22}
\]
These formulas include covariance centering and every scalar
normalization term. For example, the coefficient of a specified
two-color monomial in the fourth power is
\(4W_CW_{C'}[3T_W-2(W_C^2+W_{C'}^2)]\), which proves
the second formula in SX20. This is the same finite color algebra
as SS39, now applied to the exact physical mass and edge scores.

Neither \(M\) nor \(E_0\) is a deterministic color-zero constant.
The radial score changes the bond/cluster geometry through the
joint law. Even after the high colors cancel, the covariances in
SX21 can retain critical bulk response. For the thermal term,
the positivity of \(du\) does not determine the sign of either
normalized covariance in SX20.

## 4. An exact bond contact moves the thermal pair sector into geometry

One may express even the remaining two-color thermal insertion
without a nonzero color. The actual zero-field radial/bond density is
\[
 d\Gamma_{\tau,\beta}(r,\omega)\propto
     2^{k(\omega)}\prod_x\rho_\tau(dr_x)
                 \prod_{e=\{x,y\}}f_{\omega_e}(\beta r_xr_y),
 \quad f_0(z)=e^{-z},\quad f_1(z)=2\sinh z,
 \tag{SX23}
\]
where \(\rho_\tau(dr)\propto e^{-(r^2-1)^2/\tau}\mathbf1_{r>0}dr\).
The number of clusters is \(k(\omega)\); the open degree of a
vertex will be denoted \(k_x\).

Its uncentered thermal score is the purely geometric function
\[
 \mathcal G_\beta(r,\omega)
   =\sum_{e=\{x,y\}}r_xr_y
             \left[\frac{2\omega_e}{p_e(r)}-1\right],
       \qquad p_e(r)=1-e^{-2\beta r_xr_y}.
 \tag{SX24}
\]
The expression on an open edge is \(r_xr_y\coth(\beta r_xr_y)\);
on a closed edge it is \(-r_xr_y\). The apparent open-edge
singularity at zero has finite limit \(1/\beta\).

Given the physical spins, bonds are independent Bernoulli variables
with parameters \(p_e(r)\) on equal-sign edges and are zero
otherwise. Hence
\[
 \begin{split}
 \mathcal N_\beta
    &:=\mathcal G_\beta-E\\
    &=2\sum_{e=\{x,y\}}r_xr_y
           \left[\frac{\omega_e}{p_e(r)}
                       -\mathbf1_{\{s_x=s_y\}}\right],
               \qquad E[\mathcal N_\beta\mid\phi]=0 .
 \end{split}
 \tag{SX25}
\]
This is the derivative of the conditional bond kernel. Its pairing
with **every physical observable** is zero, including all the
polynomials and exponential sources above. In particular
\[
 \mathfrak C_{F,w}(\mathcal G_\beta)
       =\mathfrak C_{F,w}(E),\qquad
 \mathfrak C_{z,w}(\mathcal G_\beta)
       =\mathfrak C_{z,w}(E).
 \tag{SX26}
\]
No smallness of \(\mathcal N_\beta\) is required. Quartic tails make
all finite pairings integrable; SX25 then pays them by conditional
expectation, not by an extensive \(L^2\) estimate.

For the variance and fourth shape, SX25 implies, respectively,
\[
 \operatorname{Cov}(T_W,\mathcal G_\beta-E_0)
                =2E\sum_{C<C'}J_{CC'}W_CW_{C'},\qquad
 \mathcal G_0(\mathcal G_\beta-E_0)=\mathcal G_2(J).
 \tag{SX27}
\]
Thus one can replace \(\mathcal G_0(E_0)+\mathcal G_2(J)\) in
SX21 by \(\mathcal G_0(\mathcal G_\beta)\), and the analogous
bracket in SX22 by \(\operatorname{Cov}(T_W,\mathcal G_\beta)\).
This is a response entirely in the joint geometry.

For arbitrary mixed moments, the relevant geometry observable is
\(E_\varepsilon F_X\). For sources it is exactly
\[
 E_\varepsilon e^{\sum_xh_x\phi_x}
            =\prod_{C\in\mathcal C(\omega)}
                         \cosh\!\left(\sum_{x\in C}h_xr_x\right).
 \tag{SX28}
\]
The full radial distribution remains in this formula. Replacing the
radii by their means at this step, without a paid correction, would
remove physical conditional moments.

## 5. The complete bond action and its first geometric statistic

Let \(\pi_{\tau,\beta}\) be the marginal law of \(\omega\), after
integrating the normalized radial priors in SX23. Its complete
unnormalized log weight has the form
\[
 \mathsf H_{\tau,\beta}(\omega)
 =k(\omega)\log2-\beta|E_D|
        +N(\omega)\log(e^{2\beta}-1)
                   +\frac{\tau}{8}\mathsf C_1(\omega;\beta)
                   +\mathsf R_{\tau,\beta}(\omega),
 \qquad N(\omega)=\sum_e\omega_e .
 \tag{SX29}
\]
No cluster-fugacity term is expanded or discarded. Put
\[
 p=1-e^{-2\beta},\qquad
 B_\beta=\frac{2\beta}{p},\qquad
 h_\beta=\beta^2\operatorname{csch}^2\beta,\qquad
 \ell_x=B_\beta k_x-\beta d_x,
\]
\[
 \boxed{\quad
 \mathsf C_1
   =\sum_x\left[\frac{\ell_x^2}{2}
                   -\frac{3\ell_x}{2}-\frac{h_\beta k_x}{2}\right].
 \quad}
 \tag{SX30}
\]
Here \(d_x\) is the actual graph degree, including at the free
boundary.

The complete remainder has a connected vertex/bond support
decomposition. On any fixed support exponent \(\kappa\), after
reducing \(\tau_0\) if necessary,
\[
 \|\mathsf R_{\tau,\beta}\|_{\kappa,b}\le C_\kappa\tau^2,\qquad
 \|\partial_\tau\mathsf R_{\tau,\beta}\|_{\kappa,b}
                                      \le C_\kappa\tau,\qquad
 \|\partial_\beta\mathsf R_{\tau,\beta}\|_{\kappa,b}
                                      \le C_\kappa\tau^2,
 \tag{SX31}
\]
where, for example,
\(\|\mathsf R\|_{\kappa,b}
 =\sup_e\sum_{S\ni e}e^{\kappa|S|}\|\mathsf R_S\|_\infty\).
Supports include every incident bond on which their one-site
factors depend. Volume constants may be assigned their same local
supports and cancel on normalization.

Here is the derivation of the coefficient and the additional
zero-source scope. Use CC13's exact factorization of every
\(f_{\omega_e}(\beta r_xr_y)\) at radius one. Absorb its one-variable
factors into product one-site measures. For the factor at \(x\),
the first two logarithmic derivatives at \(r=1\) are
\(\ell_x\) and \(-h_\beta k_x\). The normalized quartic one-site
law has \(E(r-1)=-3v/2+O(v^2)\) and
\(E(r-1)^2=v+O(v^2)\), with \(v=\tau/8\). Expanding its integral
therefore gives log ratio
\[
      v\left[\frac{\ell_x^2-h_\beta k_x}{2}
                     -\frac{3\ell_x}{2}\right]+O(v^2).
\]
CC19's signed single-edge cancellation places every residual
connected-edge contribution at order \(v^2\) or higher in the
complete rooted norm. The zero-source cluster logarithm itself
therefore gives SX29--SX31; it is not inferred from a bound only
for \(L_\omega(h)-L_\omega(0)\).

The parameter derivatives require the same holomorphic extension
as BR/LT, now at zero source. On
\(|\tau-\tau_*|\le c\tau_*\), one-site denominators have nonzero
leading \(\sqrt\tau\) saddle factors, normalized absolute moments
of order \(m\) are \(O(\tau_*^{m/2})\), and the signed first
moment is \(O(\tau_*)\). On a fixed smaller complex \(\beta\)
neighborhood with \(\operatorname{Re}\beta>0\), the open-edge
factors have no zeros for positive radii. Their factored mixed
logarithmic derivatives remain uniformly bounded: the apparent
singularity cancels near zero, and the positive real part controls
large arguments. The same complete complex polymer bound is
\(C_\kappa\tau_*^2\). Cauchy's formula costs \(C/\tau_*\)
for a softness derivative and a constant for a coupling derivative,
giving SX31.

This argument was shared during the present batch with BP, whose
full zero-source parameter comparison uses the same complete
action. No independent second audit is intended.

In a region with all graph degrees six, the nonconstant part of
SX30 is particularly transparent:
\[
 \mathsf C_1
  =\frac{B_\beta^2}{2}\sum_x k_x^2
       -[B_\beta(12\beta+3)+h_\beta]\,N(\omega)
       +\text{constant}.
 \tag{SX32}
\]
This bulk formula should not replace the actual boundary degrees
in SX30. The coefficient of the degree square is strictly positive.
A thermal tangent changes the edge-count coefficient at the hard
endpoint, but does not delete this quadratic local statistic by
algebra.

There is an exact consistency check. At \(\tau=0\), conditional on
the signs, \(k_x\) is binomial with
\(n_x=(d_x+s_x\sum_{y\sim x}s_y)/2\) trials and success probability
\(p\). Thus \(E\ell_x=\beta s_x\sum_{y\sim x}s_y\), and the
extra binomial variance in \(E\ell_x^2\) cancels
\(h_\beta E k_x\), because \(h_\beta=(1-p)B_\beta^2\). Hence
\[
 E[\mathsf C_1\mid s]
    =\sum_x\left[
       \frac12\left(\beta s_x\sum_{y\sim x}s_y\right)^2
                  -\frac32\beta s_x\sum_{y\sim x}s_y\right]
    =A_1(s;\beta).
 \tag{SX33}
\]
This recovers BR43's complete first sign-action coefficient,
including free-boundary degrees. It is an algebraic compatibility
identity, not a covariance estimate.

The same local \(k_x^2\) occurs in BD's unresolved degree-mark
channel. The needed quantities are nevertheless different:
concentration of a degree mark under a source-mass biased cluster
law does not by itself estimate a bulk covariance with
\(\sum_xk_x^2\).

## 6. A color-linear retained source with paid physical endpoints

### 6.1 Condition on bonds and signs

Define
\[
 \rho_x(\omega)=E[r_x\mid\omega],\qquad
 Z_u=\sum_xu_xs_x\rho_x(\omega)
                  =E[X_u\mid\omega,s],\qquad P=E Z_w^2.
 \tag{SX34}
\]
The second equality uses zero-field independence of radii and
cluster colors conditional on \(\omega\). Unlike BR's
sign-conditioned mean source, \(Z_u\) has exactly color degree one.
The complete coefficient \(\rho_x\) is the actual conditional
mean, not a hardening truncation.

CC23 holds uniformly in every bond record and for every deterministic
coefficient vector. Conditional on \((\omega,s)\), it can therefore
be applied to the coefficients \(u_xs_x\), giving
\[
 E[X_u-Z_u\mid\omega,s]=0,\qquad
 \|X_u-Z_u\|_{L^p(\mu(\cdot\mid\omega,s))}
                           \le C_p\sqrt\tau\,\|w\|_2.
 \tag{SX35}
\]
The uniform conditional bound is important here: the weights depend
on the revealed record, and an annealed covariance bound alone
would not justify the substitution.

Physical GHS and conditional Jensen give uniform moment envelopes
for both \(X_u/\sqrt V\) and \(Z_u/\sqrt V\). Orthogonal projection
and SX35 yield
\[
 0\le V-P\le C\tau\|w\|_2^2,\qquad
 P\ge V/2,\qquad
        0\le\log(V/P)\le C\tau/\chi,\qquad
                           \chi=V/\|w\|_2^2 .
 \tag{SX36}
\]
The small fixed \(\tau_0\) and the uniform diagonal lower bound
ensure \(P\ge V/2\).

For every fixed mixed product,
\[
 \boxed{\quad
 \left|\frac{E\prod_jX_{u_j}}{V^{p/2}}
          -\frac{E\prod_jZ_{u_j}}{P^{p/2}}\right|
                         \le C_p\frac{\tau}{\chi}.
 \quad}
 \tag{SX37}
\]
Expand \(X_u=Z_u+(X_u-Z_u)\) conditionally on \((\omega,s)\).
Terms with exactly one centered amplitude vanish. A term with
\(k\ge2\) such amplitudes costs
\(C_p\tau^{k/2}\|w\|_2^kV^{(p-k)/2}\), by the conditional bound
and the mean-source moment envelope. Sum the finite expansion,
then use SX36 to change the normalizer. This is BR's endpoint
argument with a different, explicitly specified conditioning.
No Gaussian replacement of the conditional noise is made.

The corresponding entire-source estimate is
\[
 \boxed{\quad
 \left|E e^{\sum_jz_jX_{u_j}/\sqrt V}
            -E e^{\sum_jz_jZ_{u_j}/\sqrt P}\right|
 \le C\frac{\tau}{\chi}|z|_1^2e^{C|z|_1^2}.
 \quad}
 \tag{SX38}
\]
Use the conditional centering in SX35 in the second-order
exponential Taylor identity, then conditional Jensen, GHS and
Hölder, exactly as in BR10. This proves convergence on every
fixed complex source compact and all its fixed derivatives.
At critical broad sources \(\chi\to\infty\); the already paid
CC weighted-field tail bounds also transfer this representative
at the full common-bump Schwartz-field level.

### 6.2 The retained evolution has no high-color score

The retained law on compatible pairs \((\omega,s)\) is
\(\pi_{\tau,\beta}(\omega)\) times uniform cluster coloring.
Its configuration space and the factor \(2^{-k(\omega)}\) are
parameter independent. Define
\[
 \Psi_t(\omega)=\partial_t\mathsf H_{\tau,\beta}(\omega),\qquad
 D_{t,u}=\sum_xu_xs_x\,\partial_t\rho_x(\omega).
 \tag{SX39}
\]
The complete score \(\Psi_t\) is pure color zero; the full
observable drift \(D_{t,u}\) has only color one.

With \(F_Z=\prod_jZ_{u_j}\), direct finite differentiation gives
\[
 \begin{split}
 \partial_t\frac{E F_Z}{P^{p/2}}
 =P^{-p/2}\bigg\{&
 E\sum_jD_{t,u_j}\prod_{i\ne j}Z_{u_i}
       -p\,\frac{E F_Z}{P}E[Z_wD_{t,w}]\\
 &+\operatorname{Cov}(F_Z,\Psi_t)
       -\frac p2\frac{E F_Z}{P}
                            \operatorname{Cov}(Z_w^2,\Psi_t)
                         \bigg\}.
 \end{split}
 \tag{SX40}
\]
This includes every generated interaction in \(\mathsf H\) and
every hardening order in \(\rho\). There are no color-four or
color-six score terms whose response must be estimated separately.
Equivalently, average the displayed quantities over fair colors
first; only cluster-mass polynomials and the geometric score remain.

For the entire source MGF the corresponding formula replaces the
first line by the expectation of its exact source derivative,
and uses the normalization subtraction
\[
 \partial_t Z_{\rm ret}(z)
 =E\!\left[e^Y\sum_j\frac{z_jD_{t,u_j}}{\sqrt P}\right]
       +\operatorname{Cov}(e^Y,\Psi_t)
       -\frac{2E[Z_wD_{t,w}]+\operatorname{Cov}(Z_w^2,\Psi_t)}
                    {2P}\,E[Ye^Y],
 \quad Y=\sum_jz_jZ_{u_j}/\sqrt P.
 \tag{SX41}
\]
Everything is a finite entire source identity. Conditional color
averaging writes \(E[e^Y\mid\omega]\) as a product of coshes of
the exact mean-radius cluster source masses.

At fixed \(\omega\), CC's complete marked expansion and the same
parameter disks as SX31 give
\[
 \rho_x
   =1+\frac\tau8(\ell_x-\tfrac32)
                     +r_x^{(2)},\qquad
 \|r^{(2)}\|_{\kappa,b,\rm root}\le C\tau^2,\qquad
 \|\partial_\tau\rho\|_{\kappa,b,\rm root}\le C,\qquad
 \|\partial_\beta\rho\|_{\kappa,b,\rm root}\le C\tau.
 \tag{SX42}
\]
These are full coefficient bounds; they do not assert that the
source sums of the nonconstant coefficient are asymptotically
scalar. Combined with SX29--SX31 they show that the retained
finite-dimensional action and source drift extend regularly to
\(\tau=0\). Along BP's Lipschitz critical curve, the integrand in
SX40 is integrable there on every fixed observation graph. Its
bound may depend on that graph; no critical bulk bound is being
deduced from this finite regularity.

### 6.3 The physical endpoint ledger has no fixed truncation floor

Let \(\mathscr D^Z_{F,R}(\tau)\) be the right side of SX40 for
\(t=\tau\), plus \(b'(\tau)\) times its \(t=\beta\) version, in
the finite critical observation law on \(D_R\). At \(\tau=0\),
\(\rho_x=1\), \(\pi\) is ordinary FK and \(Z=X=S\). Therefore
\[
 \boxed{\quad
 \frac{E_{T,b(T)}F_X}{V_T^{p/2}}
        -\frac{E_{0,\beta_I}F_S}{V_0^{p/2}}
  =\int_0^T\mathscr D^Z_{F,R}(\tau)\,d\tau
                         +O_p\!\left(\frac{T}{\chi_R(T)}\right).
 \quad}
 \tag{SX43}
\]
There is no \(O(T^2)\) truncation floor in this identity: the exact
drift and complete bond score remain inside the integral.
For a scalar amplitude one has similarly
\[
 \boxed{\begin{split}
 \log\frac{V_T}{V_0}
  ={}&\int_0^T
     \frac{2E[Z_w(D_{\tau,w}+b'D_{\beta,w})]
            +\operatorname{Cov}(Z_w^2,\Psi_\tau+b'\Psi_\beta)}
             {P}\,d\tau\\
     &+O\!\left(\frac{T}{\chi_R(T)}\right).
 \end{split}}
 \tag{SX44}
\]
The physical/retained variance correction is paid by SX36,
not removed from the scalar response by convention.

For smooth broad sources and \(L_R/R\to\infty\), QB adds its
already paid critical endpoint error
\[
 C_{p,f}\frac{R}{L_R}
       [1+\log(L_R/R)]^{\max\{p/2-1,0\}}
 \tag{SX45}
\]
to SX43, and \(O(R/L_R)\) to SX44. Thus these are actual
infinite-critical endpoint comparisons through finite response
integrals at every observation scale. The same identities can be
used on BP's separate finite sign-variance calibration curves and
their selected observation tubes.

The remaining covariance in SX40 is still a bulk cluster-geometry
covariance. A bounded local norm for \(\Psi_t\) does not make it
small. Likewise, \(\partial_t\rho\) is bond-local but its
cluster-source empirical coefficient need not concentrate.
This is where the nonlinear magnetic channel of CC/BD reappears,
with the complete action and conditional radial kernel kept
consistent.

### 6.4 The hard-endpoint drift checks the full interaction coefficient

In the ordinary Ising coupling at \(\tau=0\), and with the source
and its collar in the degree-six region, CC's exact degree identity
gives
\[
 D_{\tau,w}\big|_{\tau=0}
    =\frac{6\beta-\tfrac32}{8}S_w
        -\frac{\beta}{8}S_{\mathcal Lw}
                           +\frac{B_\beta}{8}\mathcal N_w,
       \qquad E[\mathcal N_w\mid s]=0.
 \tag{SX46}
\]
Indeed, insert \(\partial_\tau\rho_x=(B_\beta k_x-6\beta-3/2)/8\)
from SX42 into
\(\sum_xw_xs_xk_x
 =6pS_w-(p/2)S_{\mathcal Lw}+\mathcal N_w\), and use
\(B_\beta p=2\beta\).
The contact has zero pairing with every hard-spin source polynomial.
The scalar cancels from normalized shape, and the smooth source
Laplacian has the inherited critical \(O(R^{-2})\) relative bound.
This recovers LT's full conditional-mean coefficient, including
the interaction contribution. It does not dispose of the complete
finite-softness coefficient drift.

## 7. Why a standalone sixth-diagram conclusion has not been obtained

The original SS upper bound
\(\mathfrak D_6\le C(\chi(R)/R^2)^3\) remains valid. BP's
Lipschitz critical curve removes the singular-measure qualification
in LT38: its sufficient susceptibility deficit now only needs to
hold at Lebesgue-almost every softness. The deficit itself is
not proved here.

One can see why a scale average alone cannot be extracted from the
displayed infrared estimates. Consider the continuum Gaussian
infrared benchmark \(G(x)=1/(4\pi|x|)\) and a fixed smooth,
nonnegative, compactly supported nonzero \(f\). Put
\(w_R(x)=f(x/R)\) and \(V_R=\int w_R(G*w_R)\). Homogeneity gives
\[
 (G*w_R)(Rx)=R^2(G*f)(x),\qquad V_R=R^5V_1,
\]
\[
 \int_{\mathbb R^3}
       \left[\frac{(G*w_R)(x)}{\sqrt{V_R}}\right]^6dx
       =\frac{\int(G*f)^6}{V_1^3}>0
                      \quad\text{for every }R.
 \tag{SX47}
\]
The constant is finite: the convolution is bounded on compact
sets and decays as \(1/|x|\) at infinity. Its eighth-power
analogue is \(O(R^{-1})\), exactly the distinction used in SS.
Any normalized nonnegative average over scales preserves the
constant in SX47.

This benchmark is not the actual quartic or Ising model and is not
a counterexample to their possible sixth-diagram decay. It shows
that the existing Gaussian infrared envelope, susceptibility
divergence and a generic scale-averaging step do not supply that
decay. Additional actual-model information would be needed for a
standalone estimate.

For the full physical target, SX10 offers a different conclusion:
\[
 \boxed{\text{all high-color sign and conditional-kernel sectors
 cancel exactly; the complete physical response can be retained
 as a regular bond-geometry flow.}}
 \tag{SX48}
\]
This is an unconditional finite-model identity and a paid
critical-endpoint reduction, not a proof that the remaining
geometry flow vanishes. The common scalar, low-geometry response,
compatible infrared law and original non-Gaussian conformal
limit remain open.

## 8. A finite example with a nonzero standalone sixth-color score

This is a separate positive-prior illustration of the algebra, not
a quartic model, a critical model or a counterexample to the target.
Take a star with center \(0\) and leaves \(1,\ldots,6\). Every leaf
has deterministic radius one. The center radius has prior
\[
        \rho_\theta
             =\frac{\delta_1+e^\theta\delta_2}{1+e^\theta},
                         \qquad \beta=\log2.
\]
Use the usual physical interaction \(\beta\phi_0\sum_{i=1}^6\phi_i\)
and evaluate at \(\theta=0\). Up to the prior's constant score,
the physical parameter insertion is
\(U=\mathbf1_{\{r_0=2\}}\). Given the signs, put
\(N=s_0\sum_{i=1}^6s_i\). The exact sign score is
\[
                  A(s)=E[U\mid s]=\frac{2^N}{1+2^N}.
\]
On the positive-probability record in which every physical bond is
closed, all seven signs are distinct fair cluster colors. The
Walsh coefficient for the center and five leaves is
\[
 \widehat A_{\{0,1,\ldots,5\}}
    =2^{-7}\sum_{s\in\{-1,1\}^7}
           \frac{2^{s_0\sum_{i=1}^6s_i}}
                {1+2^{s_0\sum_{i=1}^6s_i}}
                     \prod_{i=0}^5s_i
    =\frac{243}{35360}>0.
\]
The sum is finite and rational, including for negative \(N\).
The conditional-kernel score \(U-A(s)\) has the exact opposite
coefficient. This explicitly distinguishes SX10 from a claim that
the sign sixth-color projection vanishes identically. Taking the
physical product \(\phi_0\phi_1\cdots\phi_5\) also gives opposite
nonzero conditional six-color pairings on this record.

## Sources and proof scope

- [low-color-transport.md](low-color-transport.md), LT9--LT23 and
  LT32--LT42: exact full conditional-kernel response, its retained
  interaction term, the signed four-star component and the
  previously separate sixth-color criterion. SX3--SX13 identify
  the exact partners that must be combined.
- [score-transport-identities.md](score-transport-identities.md),
  ST4--ST16: the inherited dilation Ward identity and exact
  quadratic physical response. Their contact and normalization
  terms are retained in SX15--SX22.
- [cluster-coefficient-response.md](cluster-coefficient-response.md),
  CC10--CC23 and CC32--CC35: actual fixed-bond radial kernels,
  complete conditional moments, the factored edge expansion and
  the exact ordinary-Ising degree contact. These provide the
  uniform conditional input for SX35 and the source expansion.
- [bulk-response-quotient.md](bulk-response-quotient.md),
  BR5--BR10: the endpoint moment and entire-source argument,
  here applied with conditioning on bonds and signs rather
  than on signs alone.
- [bond-observable-response.md](bond-observable-response.md),
  BD18--BD22 and BD27--BD47: the remaining quadratic degree mark
  and complete physical representatives. No concentration
  conclusion beyond that note's scope is used.
- [bond-parameter-comparison.md](bond-parameter-comparison.md):
  the shared new complete zero-source action and its parameter
  derivatives; the separate stochastic comparison, critical
  Lipschitz theorem and finite sign-variance calibration curves.
  The action calculation and its uses were coordinated within
  this batch rather than independently audited.
- [calibration-variation.md](calibration-variation.md), CV17 and
  CV24--CV35, and
  [quartic-boundary-capture.md](quartic-boundary-capture.md):
  the canonical critical order, actual critical-state framework,
  source susceptibility divergence and paid endpoint capture.

Related conditional-source manipulations in session 9's
[fixed-strength-contact-transport.md](https://github.com/TheorySwampland/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/fixed-strength-contact-transport.md)
and
[retained-source-linearization.md](https://github.com/TheorySwampland/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/retained-source-linearization.md)
were inspected in the scope of their complete conditional kernel
and score pairing. Their checkerboard contacts, original-state
odd matching and normalization premises are not imported into the
quartic/FK results here.

All new score/projector, bond-contact, coefficient and retained-flow
identities are derived above. No infinite-volume extensive score
random variable is asserted. Other units are read-only, and this
manuscript itself makes no Forum post.

The new binomial consistency identity SX33 was checked by 252 exact
rational calculations, over degrees zero through six and the
displayed binomial formulas with \(B=2\beta/p\) and
\(h=(1-p)B^2\). The finite star coefficient in Section 8 was evaluated
by its displayed exact 128-term sum. These calculations check the
new algebra only; they do not test a critical-scale estimate.
Equation tags, delimiters, local links and control characters were
checked without re-auditing unchanged proof families.
