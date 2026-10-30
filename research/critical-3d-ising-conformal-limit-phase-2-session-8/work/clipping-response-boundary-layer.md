# Resolving the centered clipping boundary layer of an anchored average

Date: 2026-10-29, America/Los_Angeles. Eighteenth exploration batch.
Starting main: 14498d1dd732da587d4f1fb170b9e32a9ef8da6e.
Status: author derivations from the inherited inputs identified below;
not independently reviewed or formally verified. No priority claim.
The root guide and complete unit ENTRY were read.

## 1. New endpoint estimate and its scope

[ERR] constructs actual critical-Ising response atoms by mixing a
fixed anchor with a receding diffuse average. Its weak response
limit does not assign the mass at a clipping threshold equal to
an atom location. This note resolves the center of that boundary
layer and isolates the additional quantity at the exactly fixed
standardized threshold.

The new estimate controls an odd local anchor multiplied by an
even convex function of the diffuse average. It uses ordinary FK
cluster colors, a Wick bound on the connected-anchor contribution,
and the inherited local comparison under a *positive FK connection
conditioning* on the remaining contribution. In particular,
\(\ell(A|B_n|)\to0\). This is a nonsmooth endpoint estimate not
provided by ERR's polynomial Taylor remainder.

For the two-spin anchor, the exact physical clipping height a
therefore receives **one half of the limiting response jump**.
The standardized threshold realizing that center is explicit:
\(K_n=a/\sqrt{v_n}\). At the prescribed constant
\(K_*=1/\sqrt{v_r}\), the positive variance correction remains.
Its effect is precisely a shrinking central interval of the
diffuse response measure in the positive, aligned-anchor law.
That interval's mass is not proved to vanish here. Thus the
half-jump assertion at fixed \(K_*\) remains a stated conditional
consequence, while the centered assertion is unconditional.

The generic [GOP] theorem also gives fixed-threshold field and
complete-source projection along the paid paths \(n_R^3=o(T_R)\).
Consequently the failure of SOC19 is not a necessary obstruction
to projection. This field consequence uses GOP's existing radius
range; this note does not extend sharp clipping to every
\(L_R=o(T_R)\) path.

## 2. Actual law, normalization, and adopted inputs

Throughout,
\(\mu=\mu_{\beta_c}^{\mathrm f}\) is the original critical
nearest-neighbor Ising free state on \(\mathbb Z^3\),
\(G(x,y)=\mu(\sigma_x\sigma_y)\), and
\[
 \ell(F)=\lim_{|y|\to\infty}
             \frac{\mu(F\sigma_y)}{G(0,y)},
 \qquad \ell(\sigma_x)=1
 \quad\hbox{for fixed local odd }F\hbox{ and fixed }x.
 \tag{CRB1}
\]
The endpoint limit always precedes the block-size limit. This
functional and the fixed-shift ratio are inherited from [PR]/[GOP].

The other adopted inputs, at their original-Ising scopes, are:

* ERR3--ERR7: relative comparison of a fixed even physical test
  with remote source packets, and the endpoint estimates for the
  receding cube average.
* QMC18--QMC19, with the direct original-Ising transfer described
  around PR25--PR26: local FK total variation under a remote
  fixed-mass source packet, and the exact source-FK density.
  For two distinct Ising source sites u,y that density is
  \(\mathbf1_{\{u\leftrightarrow y\}}/G(u,y)\).
* The ordinary critical FK law has no infinite cluster, as used
  in QMC19's fixed-source passage to the limit. Fixed-window arm
  probabilities therefore tend to zero as the window grows.
* The physical Wick upper bound, with repeated labels retained,
  and the infrared bound \(G(x,y)\le C(1+|x-y|)^{-1}\).
* SBR2--SBR7's positive response representation; its finite-volume
  proof also applies after adding a positive finite bond and
  passing to its infinite-coupling limit.
* MIA2's adopted original-Ising cube-variance comparison and
  susceptibility lower bound, used only to bound the standardized
  width in CRB23 below.
* GOP8--GOP13 and OSC's color-contraction bounds for field and
  complete-source comparison on the explicitly paid kernel paths.

The new arguments below do not establish these inherited
exploratory inputs. In particular they do not convert the signed
physical insertion \(\sigma_u\sigma_y/G(u,y)\) into a positive
measure on the spin space.

Fix a nonnegative probability anchor r on a fixed finite
\(W\subset B_{R_0}\), and put
\[
 \begin{split}
 A&=\sum_{x\in W}r(x)\sigma_x,\qquad
 D_n=3ne_1+\{-n,\ldots,n\}^3,\\
 B_n&=\frac1{|D_n|}\sum_{u\in D_n}\sigma_u,\qquad
 w_n=\mu B_n^2,\qquad
 c_n=\max_{x\in W}\mu(\sigma_xB_n).
 \end{split}
 \tag{CRB2}
\]
ERR5 gives \(w_n+c_n\le C_Wn^{-1}\), while
\(\ell(B_n)=1\). For fixed even H on W,
\[
 \ell(HB_n)=\mu H+O_{W,\eta}
                 (\|H\|_\infty n^{-\eta}),
                    \qquad 0<\eta<1/3.
 \tag{CRB3}
\]

## 3. A convex-kink endpoint bound

Let g be even and convex, \(g(0)=0\), and
\(\operatorname{Lip}(g)\le L\). Then
\(0\le g(t)\le L|t|\). For an integer \(m>R_0+1\), write
\[
 E_m=\{W\leftrightarrow\partial B_m\},\qquad
 \alpha_m=\mathbb P_{\mathrm{FK}}(E_m)\longrightarrow0.
 \tag{CRB4}
\]
For each fixed m and \(n\ge2m\), the new bound is
\[
 \boxed{\quad
 0\le\ell(A g(B_n))
 \le L\left[
       \sqrt{w_n+2c_n}
       +\alpha_m+C_{W,m,\eta}n^{-\eta}\right].
 \quad}
 \tag{CRB5}
\]
The constants do not depend on g. Taking n to infinity at fixed
m and then m to infinity proves
\[
 \sup_{\substack{g\text{ even convex},\ g(0)=0\\
                   \operatorname{Lip}(g)\le L}}
               |\ell(A g(B_n))|\longrightarrow0.
 \tag{CRB6}
\]
Only a qualitative vanishing arm probability is used; no
unproved polynomial rate for \(\alpha_m\) is inserted.

### 3.1 Conditional colors and the connected contribution

It suffices to prove CRB5 with \(A=\sigma_x\), x in W,
and then average with r. Condition on the ordinary FK bonds.
If C ranges over FK clusters, their colors \(\epsilon_C\)
are independent fair signs, and
\[
 B_n=\sum_C b_C\epsilon_C,
 \qquad b_C=|D_n|^{-1}|C\cap D_n|\ge0,
 \qquad \sum_Cb_C=1.
 \tag{CRB7}
\]
On \(C_x=C_y\), the color product \(\sigma_x\sigma_y\)
equals one, so the contribution to
\(\mu(\sigma_x\sigma_y g(B_n))\) is nonnegative and is
at most
\[
 L\sqrt{G(x,y)\,
      \mathbb E[\mathbf1_{\{C_x=C_y\}}
                         \mathbb E_{\epsilon}B_n^2]}.
 \tag{CRB8}
\]
On distinct clusters, the color average of
\(\epsilon_{C_x}\epsilon_{C_y}B_n^2\) equals
\(2b_{C_x}b_{C_y}\ge0\). Hence the second factor under
the square root is at most
\(\mu(\sigma_x\sigma_y B_n^2)\). Wick, with the two
diffuse labels summed, gives the exact useful upper bound
\[
 \mu(\sigma_x\sigma_y B_n^2)
 \le G(x,y)w_n
        +2\mu(\sigma_xB_n)\mu(\sigma_yB_n).
 \tag{CRB9}
\]
For each fixed n, divide CRB8 by \(G(0,y)\) and let
\(|y|\to\infty\). The two fixed-shift ratios are
\(G(x,y)/G(0,y)\to1\) and
\(\mu(B_n\sigma_y)/G(0,y)\to1\). This bounds the
connected contribution by \(L\sqrt{w_n+2c_n}\).

### 3.2 Distinct clusters and the local arm

On \(C_x\ne C_y\), condition on the other colors and put
\(s=\sum_{C\notin\{C_x,C_y\}}b_C\epsilon_C\),
\(u=b_{C_x}\), \(v=b_{C_y}\). The remaining color
average is
\[
 \frac14\{g(s+u+v)+g(s-u-v)
             -g(s+u-v)-g(s-u+v)\}.
 \tag{CRB10}
\]
It is nonnegative: it is the mixed second difference of a
convex function with nonnegative increments. Pairing the two
v-increments shows that it is at most Lv. It is zero if
u=0. Thus the distinct-cluster contribution is bounded by
\[
 L\,\mathbb E\left[b_{C_y}
                \mathbf1_{\{C_x\cap D_n\ne\varnothing\}}\right]
 \le L\sum_{u\in D_n}q_n(u)
             \mathbb P(u\leftrightarrow y,E_m).
 \tag{CRB11}
\]
The implication to \(E_m\) uses \(n\ge2m\) and the
fixed location of x. The arm event is measurable from FK
edges in the fixed box \(B_m\).

For u in \(D_n\) and y sufficiently far away, QMC19 identifies
the positive FK law conditioned on \(u\leftrightarrow y\)
with the pair-source FK law. QMC18's local comparison, at
fixed m and total source mass two, gives
\[
 \mathbb P(E_m\mid u\leftrightarrow y)
       \le\alpha_m+C_{W,m,\eta}n^{-\eta}.
 \tag{CRB12}
\]
Divide CRB11 by \(G(0,y)\), take the endpoint limit at
fixed n,m, and use
\(\sum_uq_n(u)G(u,y)/G(0,y)\to1\).
Together with CRB8--CRB10 this proves both the positivity
and upper bound in CRB5.

This argument explains the positivity being used. The
two-color convex difference is positive. The source-FK
connection law is positive. Neither assertion requires a
positive physical two-spin insertion measure.

## 4. Exact two-anchor clipping algebra

Fix \(d\ne0\) and now take
\[
 A=(\sigma_0+\sigma_d)/2\in\{-1,0,1\},\quad
 I=A^2=(1+\sigma_0\sigma_d)/2,\quad
 c=G(0,d),\quad v_r=\mu I=(1+c)/2.
 \tag{CRB13}
\]
Here \(0<c<1\), and
\(K_*=v_r^{-1/2}=\sqrt{2/(1+c)}>1\).
Choose fixed \(1/2<a<1\), put \(b=1-a\), and retain
the actual variance
\[
 M_n=aA+bB_n,\qquad
 v_n=\mu M_n^2
     =a^2v_r+2ab\mu(AB_n)+b^2w_n\ge a^2v_r.
 \tag{CRB14}
\]
For \(h>0\), let \(C_h(t)=\max(-h,\min(t,h))\).
Write the physical height as \(h=a+e\). Whenever e is
sufficiently small, \(h>b\), the branch \(A=0\) is
unclipped, and the branches \(A=\pm1\) encounter only
their respective upper/lower clipping boundary.

For every spin configuration one then has
\[
 \begin{split}
 C_{a+e}(M_n)
  ={}&(a+\min(e,0))A
          +b(1-I/2)B_n\\
     &+\tfrac12\operatorname{sgn}(e)
                       I C_{|e|}(bB_n)
          -\tfrac12 A(|bB_n|-|e|)_+.
 \end{split}
 \tag{CRB15}
\]
Use \(C_0=0\) and \(\operatorname{sgn}(0)=0\).
This identity can be checked on the three values of A.
For example, at e=0 and A=1 it is
\(a+(bB_n-|bB_n|)/2\), exactly the upper-clipped branch.
For negative e, the term \(\min(e,0)A\) is essential.

Set
\[
 \beta_n=\ell(IB_n)=v_r+O(n^{-\eta}),\qquad
 \lambda_n(e)=\ell(C_{a+e}(M_n)),\qquad
 \lambda_{\mathrm{mid}}=1-\frac{b v_r}{2}.
 \tag{CRB16}
\]
Also \(\beta_n\ge1/2\): expand
\(I=(1+\sigma_0\sigma_d)/2\), use \(\ell(B_n)=1\),
and retain the nonnegative even-spin correlations in the
other endpoint term. Thus its use as a normalizer below
does not rely just on an asymptotic sign.
The kink in CRB15 is of CRB5's form, with
\(g_e(t)=(|bt|-|e|)_+\), an even convex function of
Lipschitz constant b vanishing at zero. Therefore, uniformly
over all sequences \(e_n\to0\),
\[
 \lambda_n(e_n)=\lambda_{\mathrm{mid}}
       +\tfrac12\operatorname{sgn}(e_n)
                      \ell(I C_{|e_n|}(bB_n))+o(1).
 \tag{CRB17}
\]
More explicitly the absolute error after the displayed
central-response term is at most
\[
 |e_n|+C n^{-\eta}
 +\frac b2\left[
       \sqrt{w_n+2c_n}
       +\alpha_m+C_{W,m,\eta}n^{-\eta}\right]
 \tag{CRB18}
\]
for each fixed m and all sufficiently large n. The only
additional limit in this estimate is m to infinity after n.

In particular the centered coefficient is determined:
\[
 \boxed{\quad
 \ell(C_a(M_n))\longrightarrow
       1-\frac{(1-a)(1+G(0,d))}{4}.
 \quad}
 \tag{CRB19}
\]
ERR's limiting response has total atomic mass \(b v_r\)
at the two locations \(\{-K_*,K_*\}\). Its clipping
coefficient just below those locations is \(1-bv_r\)
and just above is 1. CRB19 is their midpoint. Its prescribed
standardized threshold is \(K_n=a/\sqrt{v_n}\to K_*\),
not an unspecified good-threshold selection.

## 5. The remaining boundary profile is a positive diffuse response

There is a positive representation for the term retained in
CRB17. Define
\[
 \mu^I(F)=\frac{\mu(IF)}{v_r},\qquad
 w_n^I=\mu^I(B_n^2).
 \tag{CRB20}
\]
This is the original law conditioned on \(\sigma_0=\sigma_d\).
Equivalently it is the limit after adding a positive bond
between these two sites and sending its coupling to infinity.
It is a zero-field ferromagnetic law, so the finite-volume
FK interval response construction and the Wick upper bound
apply, followed by this bounded-density limit. The final
observable and all final field statements still concern the
original law \(\mu\); \(\mu^I\) is a representation of
the specified positive local density.

For each fixed n there is a symmetric response probability
\(\rho_n^I\), with a Lebesgue density, such that for every
odd Lipschitz F,
\[
 \frac{\ell(IF(B_n))}{\beta_n}
       =\int F'(\sqrt{w_n^I}\,s)\,\rho_n^I(ds),
 \qquad \int s^2\rho_n^I(ds)\le1.
 \tag{CRB21}
\]
For clarity, at finite y the unstandardized response density
is
\(\mu(I\mathbf1_{\{B_n>t\}}\sigma_y) /
  \mu(IB_n\sigma_y)\).
It is nonnegative by the ferromagnetic law \(\mu^I\);
its integral is one. There are finitely many B-levels at
fixed n, and the endpoint limits of their odd indicator
differences exist by CRB1. Thus the finite-level densities
pass to the endpoint density without an unproved weak-limit
derivative rule. Standardizing its argument by \(\sqrt{w_n^I}\)
gives CRB21. Wick in \(\mu^I\) proves the displayed second
moment, and likewise the usual Gaussian even-moment bounds.

Taking \(F(t)=C_e(bt)\), e nonnegative, yields the exact
identity
\[
 \ell(I C_e(bB_n))
   =b\beta_n\,
        \rho_n^I\left(
          \left(-\frac{e}{b\sqrt{w_n^I}},
                  \frac{e}{b\sqrt{w_n^I}}\right)\right).
 \tag{CRB22}
\]
For each fixed n, open or closed endpoints have the same
mass. This fact says nothing about atoms of an n-limit.

PR26 applied to I and each remote two-label packet in
\(B_n^2\), including repetitions, gives
\[
 w_n^I=w_n[1+O(n^{-\eta})],\qquad
 c n^{-5/3}\le w_n\le Cn^{-1}.
 \tag{CRB23}
\]
The lower bound is exactly MIA2 applied to the cube of side
\(2n+1\): its total-spin variance is comparable to
\(n^3\chi(n)\), and the adopted susceptibility lower
bound is \(\chi(n)\ge c n^{4/3}\).

Combining CRB17 and CRB22 gives the full useful boundary
profile, with every normalizer specified:
\[
 \boxed{\quad
 \lambda_n(e_n)=\lambda_{\mathrm{mid}}
   +\frac b2\operatorname{sgn}(e_n)\beta_n
                  \rho_n^I((-z_n,z_n))+o(1),
 \qquad z_n=\frac{|e_n|}{b\sqrt{w_n^I}}.
 \quad}
 \tag{CRB24}
\]
The error is CRB18 and is uniform in the shrinking offsets.
This formula supplies several distinct regimes.

* At e=0 the central interval is empty, giving CRB19.
* If \(e_n\to0\) and \(z_n\to\infty\), CRB21 gives
  \(\rho_n^I((-z_n,z_n))\to1\). A positive offset then
  gives coefficient 1, and a negative offset gives
  \(1-bv_r\). For example \(e_n=\pm w_n^{1/4}\)
  realizes the two limits.
* If \(z_n\to z\in(0,\infty)\),
  \(\rho_n^I\Rightarrow\rho^I\), and
  \(\rho^I\{-z,z\}=0\), the profile is obtained by
  replacing the central mass by \(\rho^I((-z,z))\).
  Without the boundary condition, the moving-interval limit
  is not inferred from weak convergence alone.

### 5.1 Exactly fixed standardized threshold

At the prescribed \(K_*\), the actual observation is
\(\sqrt{v_n}C_{K_*}(M_n/\sqrt{v_n})
 =C_{K_*\sqrt{v_n}}(M_n)\). Its physical offset is
\[
 \begin{split}
 \delta_n&=K_*\sqrt{v_n}-a\\
 &=\frac{2ab\mu(AB_n)+b^2w_n}
          {\sqrt{v_r}(\sqrt{v_n}+a\sqrt{v_r})}
        \ge0,\qquad \delta_n=O(w_n+c_n),\\
 z_n^*&=\frac{\delta_n}{b\sqrt{w_n^I}}
                   =O(n^{-1/6})\longrightarrow0.
 \end{split}
 \tag{CRB25}
\]
The variance shift is retained before taking the clipping
coefficient. CRB24 gives
\[
 \boxed{\quad
 \ell\!\left(\sqrt{v_n}C_{K_*}(M_n/\sqrt{v_n})\right)
  =\lambda_{\mathrm{mid}}
      +\frac b2\beta_n\rho_n^I((-z_n^*,z_n^*))+o(1).
 \quad}
 \tag{CRB26}
\]
In particular every subsequential coefficient limit is in
\([\lambda_{\mathrm{mid}},1]\). This improves the
unassigned full-jump interval
\([1-bv_r,1]\) obtainable just from ERR's weak limit.

Half allocation at this *fixed standardized* threshold holds
if and only if
\[
                 \rho_n^I((-z_n^*,z_n^*))\longrightarrow0.
 \tag{CRB27}
\]
A sufficient, stronger premise is
\(\lim_{\epsilon\downarrow0}\limsup_n
  \rho_n^I([-\epsilon,\epsilon])=0\).
For example any weak response limit having no atom at zero
would suffice along its subsequence. Neither premise follows
from finite-n response densities or the Gaussian moment
upper bounds. The new kink estimate resolves the odd-anchor
term; the central diffuse response is the remaining gate.

## 6. Whole fields, own variance, and complete source experiments

Here all normalizations are in the original law \(\mu\).
Fix the usual positive reference bump \(f_0\), and define
\[
 \begin{split}
 V_R&=\mu\left(\sum_x f_0(x/R)\sigma_x\right)^2,\\
 \Phi_R^\sigma&=V_R^{-1/2}\sum_x\sigma_x\delta_{x/R},\\
 \Phi_R^{(e)}&=V_R^{-1/2}\sum_x
          C_{a+e_R}(aA\circ\tau_x+bB_{n_R}\circ\tau_x)
                                      \delta_{x/R}.
 \end{split}
 \tag{CRB28}
\]
Choose \(n_R\to\infty\), \(e_R\to0\), and require
\(n_R^3=o(T_R)\), where
\(T_R=\log\log\log(e^{e^e}+R)\).
For example \(n_R=\lfloor T_R^{1/4}\rfloor\) is an
explicit admissible full-mesh path after making the first
few values large enough to separate the supports.

These clipped observations are odd, bounded by one, and have
the common deterministic coordinate influences
\(2p_{n_R}(u)\), summing to two. Their support radius is
at most \(4n_R+R_0\). GOP8--GOP12 therefore give, for
every fixed \(q<\infty\),
\[
 \begin{split}
 \left\|\Phi_R^{(e)}-
       \lambda_{n_R}(e_R)\Phi_R^\sigma\right\|_
                    {L^q(\mu;\mathscr H_{-6})}
 &\le\varepsilon_{q,R}\longrightarrow0,\\
 \varepsilon_{q,R}
 &\le C_q\left[R^{-c_q}
       +e^{C_q n_R^3}(\log\log R)^{-b_q}\right]
 \end{split}
 \tag{CRB29}
\]
for an admitted fixed positive \(b_q\). The actual
coefficient is kept; its convergence is not a premise.
At \(e_R=0\), CRB19 further replaces that coefficient
by \(\lambda_{\mathrm{mid}}>0\), at cost
\(|\lambda_{n_R}(0)-\lambda_{\mathrm{mid}}|\).
At \(e_R=\delta_{n_R}\), this is exactly the fixed
standardized \(K_*\) observation. Projection still holds
unconditionally, with CRB26's actual coefficient. Its
liminf is at least \(\lambda_{\mathrm{mid}}>0\).

For finitely many tests \(f_j\) in OSC's weighted test
space and real \(t=(t_j)\) in a fixed compact set, put
\(U_R(t)=\sum_jt_j\Phi_R^{(e)}(f_j)\) and
\(W_R(t)=\lambda_{n_R}(e_R)
               \sum_jt_j\Phi_R^\sigma(f_j)\).
Write \(\mu^U=e^U\mu/\mu e^U\). The uniform Gaussian
source envelopes and GOP's exact tilt interpolation yield,
for every fixed \(q>1\),
\[
 \begin{split}
 |\log\mu e^{U_R}-\log\mu e^{W_R}|
       +\|\mu^{U_R}-\mu^{W_R}\|_{\rm TV}
            &\le C_q\varepsilon_{q,R},\\
 D(\mu^{U_R}\Vert\mu^{W_R})
       +D(\mu^{W_R}\Vert\mu^{U_R})
            &\le C_q\varepsilon_{2q,R}^{\,2}.
 \end{split}
 \tag{CRB30}
\]
This comparison includes the full spin law, its normalizer,
and every measurable pushforward. The same moment and
exponential bounds give compact complex generating-function
comparison and each fixed mixed derivative, by the source
argument already used in GOP/OSC. The polynomial or
boundary-profile approximations are never exponentiated.

For the centered and fixed-\(K_*\) paths let
\(s_R^2=\mu[\Phi_R^{(e)}(f_0)^2]\). Since
\(\mu[\Phi_R^\sigma(f_0)^2]=1\), CRB29 implies
\(|s_R-|\lambda_{n_R}(e_R)||\le C\varepsilon_{2,R}\).
Both coefficients are eventually bounded away from zero,
so the own-variance field \(\Phi_R^{(e)}/s_R\) projects
onto \(\Phi_R^\sigma\), with all fixed field moments
and the complete-source conclusions of CRB30. No convergence
of the fixed-\(K_*\) coefficient is needed for this
own-variance statement.

## 7. Outcome and next substantive target

The new estimate CRB5 pays the absolute-value kink without
using a fictitious positive physical spin insertion. It
determines the centered half jump, gives the signed boundary
profile CRB24, and reduces the exactly fixed standardized
threshold to the concrete positive diffuse response gate
CRB27 with its actual \(O(n^{-1/6})\) interval width.

There are two remaining targets with different content.
Proving CRB27 would determine the fixed-threshold scalar;
it needs diffuse response information at zero beyond the
available moment bounds. Extending sharp clipping projection
from the paid \(n_R^3=o(T_R)\) paths to every
\(n_R=o(T_R)\) path needs an additional uniform field
argument for this boundary layer. CRB5 is an endpoint
estimate and is not silently substituted for that argument.
Neither task is equivalent to restoring SOC19 for the
anchored kernel: ERR has already shown that SOC19 fails
there. No full original conformal-limit claim is made.

## References within the unit

* [ERR](endpoint-response-regularity.md), especially ERR1--ERR9
  and the two-anchor response atoms.
* [SBR](standardized-block-response.md), SBR2--SBR7.
* [SOC](standardized-observable-completion.md), SOC17--SOC19.
* [QMC](quartic-multisource-comparison.md), QMC18--QMC20.
* [PR](pinned-current-physical-response.md), the original-Ising
  transfer around PR25--PR26.
* [MIA](mesoscopic-interaction-actions.md), MIA2.
* [GOP](global-growing-odd-projection.md), GOP8--GOP13.
* [OSC](odd-source-contraction.md), the physical color contraction,
  field moments, and complete-source normalizations.
