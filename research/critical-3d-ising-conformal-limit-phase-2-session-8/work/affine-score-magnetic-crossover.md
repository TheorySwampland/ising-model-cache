# Mixed affine score actions retain a finite magnetic source

Date: 2026-10-28 (America/Los_Angeles), ninth exploration batch.
Starting revision: 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
Status: author derivations with the adopted inputs below; not independently
reviewed or formally certified. No literature-priority claim is made.

## 1. The actual-law result

Fix a sufficiently large finite g and the actual critical nearest-neighbor
quartic law. Let \(U_x=\partial_xH\) be its additive score and
\(T_x=\phi_x\partial_xH-1\) its dilation score. The first is odd and
the second is even under spin flip.

Write \(c_a\) for the actual physical bump-variance normalizer and take
\[
 \epsilon_a=\sqrt{c_a},\qquad
 U_a=\epsilon_a\sum_xh(ax)U_x,\qquad
 T_a=\epsilon_a\sum_xk(ax)T_x ,
 \tag{AF1}
\]
with fixed nonzero real smooth compactly supported h,k. The same arguments allow
Schwartz profiles. Each pure finite tilt by \(pU_a\) or \(qT_a\) preserves
the complete bounded physical/own-sign slow-source experiments
asymptotically. Their simultaneous action behaves differently:
\[
 \boxed{\quad
 \frac{e^{pU_a+qT_a}\mu}{Ee^{pU_a+qT_a}}
 \quad\hbox{has the slow-source experiments of}\quad
 \frac{e^{(8g+12\beta_c(g))pq\,\Phi_a^\phi(hk)}\mu}
      {Ee^{(8g+12\beta_c(g))pq\,\Phi_a^\phi(hk)}} .
 \quad}
 \tag{AF2}
\]
The error is \(O_g(a^{1/6})\) on every fixed source budget and bounded
real p,q set. There is an explicit invertible affine transport of the
complete microscopic source experiments, with symmetric-KL error
\(O_g(a^{1/3})\). For each fixed action p,q, its maps are independent
of the additional observed sources.

There is also a two-parameter generating-function identity, uniformly
on bounded complex p,q sets:
\[
 \boxed{\quad
 e^{-(p^2\operatorname{Var}U_a+q^2\operatorname{Var}T_a)/2}
       Ee^{pU_a+qT_a}
 =Ee^{(8g+12\beta_c(g))pq\,\Phi_a^\phi(hk)}
       +O_g(a^{1/6}) .
 \quad}
 \tag{AF3}
\]
Constants depend on the fixed profiles and parameter budgets. Thus the
finite remainder after subtracting the diverging Gaussian pressure
retains the actual magnetic generating function. It is not generally
one.

Choosing \(hk\) to be the reference bump makes the magnetic variance
exactly one. The mixed fourth cumulant then tends to
\(2(8g+12\beta_c(g))^2>0\), although each pure score has vanishing
fixed-order cumulants above order two at this scale. Higher equal-order
mixed cumulants retain the corresponding magnetic cumulants. This does
not prove magnetic non-Gaussianity; it identifies its exact occurrence
in a different observable family.

Session 7 [ST] already supplies the dilation Ward identity and its
contact moments. Session 8 [MS] supplies pure additive score transport.
Session 9 [NA] already exhibits the danger of mixing odd and even
bounded one-parity contact actions. Those mechanisms are credited.
The result here is an exact both-parity affine calculation for the
unbounded physical quartic scores, at a variance-selected scale that
produces a finite magnetic source under the actual critical law.
An explicit all-order linear counterterm removes that source.

## 2. Model, normalization, and inherited estimates

Use
\[
 H(\phi)=g\sum_x(\phi_x^2-1)^2
                 -\beta\sum_{\{x,y\}:x\sim y}\phi_x\phi_y,
 \qquad \beta=\beta_c(g),
 \tag{AF4}
\]
with each edge counted once, and
\[
 U_x=4g(\phi_x^3-\phi_x)-\beta\sum_{y\sim x}\phi_y,
 \qquad T_x=\phi_xU_x-1 .
 \tag{AF5}
\]
Finite free graphs precede their free-state limits. The score identities
from [CS, CS3] and [ST, ST4, ST16] are
\[
 E[U_uF]=E\sum_xu_x\partial_xF,\qquad
 E[T_vF]=E\sum_xv_x\phi_x\partial_xF,\qquad
 EU_u=ET_v=0,\qquad E[T_v\mid s]=0 ,
 \tag{AF6}
\]
where \(s_x=\operatorname{sign}\phi_x\). The last identity pays the
orthant faces: the dilation flux vanishes at zero.

Choose a nonnegative smooth compact reference bump \(f_0\), at least
one on a sufficiently large unit cube. Put
\[
 v_a=E\left(\sum_xf_0(ax)\phi_x\right)^2,\qquad
 c_a=v_a^{-1/2},\qquad
 \Phi_a^\phi(f)=c_a\sum_xf(ax)\phi_x,\quad
 \Phi_a^s(f)=c_a\sum_xf(ax)s_x .
 \tag{AF7}
\]
The inherited physical infrared bound and PC7--PC9 give
\[
 c_g a^{-13/3}\le v_a\le C_g a^{-5},\qquad
 c_g'a^{5/2}\le c_a\le C_g'a^{13/6}.
 \tag{AF8}
\]
No pure-power exponent is assumed. CS7 and QF's Hilbert extension
give Gaussian physical/own-sign source envelopes on
\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\}.
 \tag{AF9}
\]
The covariance \(G(x-y)=E\phi_x\phi_y\) is nonnegative and satisfies
\(G(z)\le C_g/(1+|z|)\). Gaussian Wick domination and the repeated-site
Lebowitz bound hold in the finite Griffiths--Simon class, including
inhomogeneous quadratic single-site coefficients.

Some scales used repeatedly below are
\[
 \eta_a=c_a a^{-2},\qquad
 B_a=c_a^{3/2}a^{-3},\qquad
 \epsilon_a=\sqrt{c_a}.
 \tag{AF10}
\]
They satisfy
\[
 \eta_a=O_g(a^{1/6}),\qquad B_a=O_g(a^{1/4}),\qquad
 \epsilon_a=O_g(a^{13/12}),\qquad
 B_a+\epsilon_a+a^2=O_g(\eta_a).
 \tag{AF11}
\]
For the last comparison, \(B_a/\eta_a=\epsilon_a/a\to0\) and
\(\epsilon_a/\eta_a=a^2/\epsilon_a=O(a^{3/4})\), using both sides
of AF8.

## 3. Centered quadratic Laplace control with nearest-neighbor bonds

MS11 treats diagonal positive quadratic forms. The affine calculation
also generates bonds, so their exponential budget must be paid.

On a finite free graph let
\[
 K(\phi)=\phi^TA\phi
      =\sum_xa_x\phi_x^2+\sum_{\{x,y\}}d_{xy}\phi_x\phi_y,
 \qquad a_x,d_{xy}\ge0 ,
 \tag{AF12}
\]
where the bonds are present ferromagnetic edges. Thus A is symmetric
and entrywise nonnegative; it need not be positive semidefinite.
Set
\[
 Q=K-EK,\qquad B=G^{1/2}AG^{1/2},\qquad
 q=\|B\|_{\mathrm{op}},\qquad
 \mathfrak v=\operatorname{Tr}(B^2).
 \tag{AF13}
\]

For \(t\ge0\), expanding the source and applying Wick domination to
each positive-coefficient monomial gives the Gaussian determinant
bound
\[
 \log Ee^{tQ}
 \le-\tfrac12\log\det(I-2tB)-t\operatorname{Tr}B
 \le\frac{t^2\mathfrak v}{1-2tq},
                    \qquad 2tq<1.
 \tag{AF14}
\]
A singular G is treated by continuity. Negative eigenvalues of B
cause no problem: the logarithmic series starts at order two and
\(|\operatorname{Tr}B^n|\le q^{n-2}\operatorname{Tr}B^2\).
The determinant estimate uses entrywise nonnegative A for the
coefficientwise Wick step, not a false assertion that A is PSD.

For the negative source \(-tK\), require
\[
 t\,d_{xy}\le J_{xy}
       \quad\hbox{on every affected bond}.
 \tag{AF15}
\]
The interpolated law remains ferromagnetic: its bonds are
\(J_{xy}-s d_{xy}\) and its local quadratic coefficients decrease.
GKS implies \(0\le G_{-s}(x,y)\le G(x,y)\). Lebowitz, with repeated
sites permitted, gives
\[
 \operatorname{Var}_{-s}(K)
 \le2\operatorname{Tr}(AG_{-s}AG_{-s})
 \le2\mathfrak v .
\]
The last inequality is entrywise, since all coefficients are
nonnegative. Twice integrating the centered log partition function
therefore gives
\[
 0\le\log Ee^{-tQ}\le t^2\mathfrak v .
 \tag{AF16}
\]
This is a finite-deformation bound within AF15, not an application of
GKS to a model with negative bonds.

Put \(q_*=q+\max_{\{x,y\}:d_{xy}>0}d_{xy}/J_{xy}\), with the
maximum zero when there are no bond insertions. Together AF14--AF16
give a two-sided exponential bound up to a fixed multiple of
\(q_*^{-1}\), and hence
\[
 \|Q\|_p\le C\{\sqrt{p\mathfrak v}+pq_*\},\qquad p\ge2.
 \tag{AF17}
\]
For a signed quadratic form, split its coefficients into positive and
negative parts and use Hölder. For complex coefficients split real
and imaginary parts as well. Center every part before this step.
This retains the cancellation of its extensive mean; replacing the
centered form by its uncentered absolute majorant would not do so.

Here is the spatial form needed below. Suppose its site and bond
coefficients, in absolute value, are bounded by
\(C\epsilon^2 W(ax)\) and the neighboring translates of this envelope,
where W is a fixed nonnegative rapidly decaying function. Then
\[
 q\le C_g\epsilon^2a^{-2},\qquad
 \mathfrak v\le C_g\epsilon^4a^{-4}.
 \tag{AF18}
\]
For the operator norm, the inequality
\(2|\phi_x\phi_y|\le\phi_x^2+\phi_y^2\) gives a diagonal matrix D
with \(-D\le A\le D\). Congruence by \(G^{1/2}\), followed by the
weighted Schur estimate from MS19, bounds q. For the trace square,
expand the two bonds in \(\operatorname{Tr}(AGAG)\). Their endpoints
are nearest neighbors, so the infrared bound controls the two
covariance factors by \(C(1+|x-y|)^{-2}\). Summing the profile
volume and the bubble up to radius \(a^{-1}\) gives AF18.
Schwartz annuli pay the tails. The same proof applies to the
coefficientwise positive pieces of a complex form.

For the homogeneous original NN bonds,
\(\max d_{xy}/J_{xy}=O_g(\epsilon^2)\); thus \(q_*\) has the same
upper bound as q in AF18. In particular, at \(\epsilon^2=c_a\),
\[
 \|Q\|_p\le C_{g,p}\eta_a,\qquad
 Ee^{C|Q|}\le C_{g,C}
 \tag{AF19}
\]
for every fixed C and sufficiently small a. Every bond change in
AF15 is \(O(c_a)\), so the negative-source budget also holds
eventually. These statements pass uniformly through finite free
volumes and support truncations.

## 4. Exact affine removal of the cubic and quartic changes

For finitely supported real u,v with \(\sup_xv_x<1/4\), consider
\[
 dP_{u,v}=Z_{u,v}^{-1}e^{U_u+T_v}\,d\mu.
\]
Define
\[
 a_x=1-4v_x,\qquad \lambda_x=a_x^{-1/4},\qquad
 b_x=\frac{u_x}{a_x},\qquad
 (\mathcal F_{u,v}\psi)_x=\lambda_x\psi_x+b_x .
 \tag{AF20}
\]
The map is invertible and every \(\lambda_x\) is positive.

In the original exponent, the quartic, cubic and quadratic site
terms are
\[
 -ga_x\phi_x^4+4gu_x\phi_x^3
              +2g(1-2v_x)\phi_x^2-4gu_x\phi_x,
\]
and a bond contributes
\[
 \beta\{(1-v_x-v_y)\phi_x\phi_y-u_x\phi_y-u_y\phi_x\}.
\]
Substituting AF20 removes the cubic coefficient and restores the
quartic coefficient to \(-g\) exactly. The remaining quadratic form is
\[
 K_{u,v}(\psi)=\sum_xm_x(u,v)\psi_x^2
                  +\sum_{\{x,y\}}d_{xy}(v)\psi_x\psi_y,
 \tag{AF21}
\]
where
\[
 \begin{split}
 m_x(u,v)
 &=2g\{(1-2v_x)a_x^{-1/2}-1\}
                       +6g u_x^2a_x^{-3/2},\\
 d_{xy}(v)
 &=\beta\{(1-v_x-v_y)a_x^{-1/4}a_y^{-1/4}-1\}.
 \end{split}
 \tag{AF22}
\]
The linear coefficient is
\[
 \boxed{\quad
 \ell_x(u,v)
 =8g u_xv_xa_x^{-5/4}+8g u_x^3a_x^{-9/4}
   +\beta a_x^{-1/4}
       \sum_{y\sim x}\frac{u_y(3v_y-v_x)}{a_y}.
 \quad}
 \tag{AF23}
\]

All coefficients of the real quadratic form in AF22 are
nonnegative. For the mass term, write
\[
 (1-2v_x)a_x^{-1/2}
              =\tfrac12(a_x^{1/2}+a_x^{-1/2})\ge1.
\]
For a bond,
\[
 (1-v_x-v_y)a_x^{-1/4}a_y^{-1/4}
       =\frac{2+a_x+a_y}{4(a_xa_y)^{1/4}}\ge1
\]
by the arithmetic-geometric mean inequality applied to
\(1,1,a_x,a_y\). Thus the exact real residual has the coefficient
signs required in AF12, for either sign of u or v.

For completeness, the scalar term, including the Jacobian, is
\[
 \begin{split}
 C_{u,v}={}&\sum_x\left[
    \log\lambda_x-v_x+\frac{3gu_x^4}{a_x^3}
                    +\frac{2gu_x^2(-1+6v_x)}{a_x^2}\right]\\
 &+\beta\sum_{\{x,y\}}
       \{(1-v_x-v_y)b_xb_y-u_xb_y-u_yb_x\}.
 \end{split}
 \tag{AF24}
\]
Let
\[
 Q_{u,v}=K_{u,v}-EK_{u,v},\qquad
 L_{u,v}=\sum_x\ell_x(u,v)\phi_x,\qquad
 \mathcal P_{u,v}=C_{u,v}+EK_{u,v}.
\]
Then
\[
 \boxed{\quad
 Z_{u,v}=e^{\mathcal P_{u,v}}Ee^{Q_{u,v}+L_{u,v}},\qquad
 \mathcal F_{u,v}^{-1}{}_{\#}P_{u,v}
                         =\mu^{Q_{u,v}+L_{u,v}} .
 \quad}
 \tag{AF25}
\]
Here \(\mu^F=e^F\mu/Ee^F\). Both formulas retain the actual quartic
law. For v=0 they recover MS17; for u=0 the affine map is a positive
sitewise dilation and preserves every sign exactly.

The finite algebra can be checked without a series truncation:
substitute \(\phi_x=\lambda_x\psi_x+u_x/a_x\), cancel the cubic
term, and collect degrees two, one and zero. Clearing the denominator
\(a_x^3\) gives a polynomial identity. This cleared identity was also
checked by exact rational polynomial arithmetic. The bond formula
follows from its displayed bilinear expansion.

For complex bounded action parameters at sufficiently small mesh,
take the analytic branches of \(a^{-1/4}\) and \(\log a\) near one.
The partition identity extends from real parameters by holomorphy.
Finite graphs have uniform quartic confinement while
\(\operatorname{Re}(1-4v_x)\) stays positive. AF18--AF19 and the
linear source envelopes permit the free-state and profile limits
on the complex parameter sets used below. Probability transport is
asserted only for real parameters.

## 5. The critical magnetic scale selected by the mixed action

Set
\[
 u_x=p\epsilon_a h(ax),\qquad
 v_x=q\epsilon_a k(ax),\qquad \epsilon_a^2=c_a .
 \tag{AF26}
\]
All following estimates are uniform for bounded p,q, with real
parameters for laws and complex parameters for partition functions.

The coefficients in AF22 start at order \(\epsilon_a^2\).
Consequently AF19 gives
\[
 \|Q_{u,v}\|_p\le C_p\eta_a
\]
and every reserved fixed exponential bound. Expanding only the
explicit coefficient in AF23 gives
\[
 \ell_x(u,v)
 =pq\,\epsilon_a^2\left[
      8g h(ax)k(ax)
       +\beta\sum_{y\sim x}h(ay)\{3k(ay)-k(ax)\}\right]
            +O(\epsilon_a^3W(ax)).
 \tag{AF27}
\]
The last term denotes a uniformly controlled Schwartz coefficient
family, including the finitely many derivatives needed for AF9.

Let \(\Delta_{\rm lat}f(ax)=\sum_{y\sim x}f(ay)-6f(ax)\).
The bracket in AF27 is exactly
\[
 \Gamma_g h(ax)k(ax)
       +\beta\{3\Delta_{\rm lat}(hk)(ax)
                              -k(ax)\Delta_{\rm lat}h(ax)\},
 \qquad \Gamma_g=8g+12\beta>0 .
 \tag{AF28}
\]
The symmetric NN difference is \(O(a^2)\) in the fixed source norm.
Thus, with
\[
 M_a(p,q)=\Gamma_gpq\,\Phi_a^\phi(hk),\qquad
 E_a=L_{u,v}-M_a(p,q),
\]
the physical Gaussian envelope gives
\[
 \|E_a\|_p\le C_p(\epsilon_a+a^2),\qquad
 Ee^{C|E_a|}\le C_C .
 \tag{AF29}
\]
This uses the actual normalization \(\epsilon_a^2/c_a=1\);
the mixed linear source is of magnetic strength, rather than a
small microscopic cubic remainder.

Put \(D_a=Q_{u,v}+E_a\). It is centered in the original state and
\[
 \|D_a\|_p\le C_p\eta_a,\qquad
 Ee^{C|D_a|}\le C_C .
 \tag{AF30}
\]
In particular, comparing normalized densities by Hölder yields
\[
 \left\|
  \frac{d\mu^{Q_{u,v}+L_{u,v}}}{d\mu}
        -\frac{d\mu^{M_a(p,q)}}{d\mu}
 \right\|_2\le C\eta_a .
 \tag{AF31}
\]
Both real normalizers are at least one because their original
means vanish. Interpolated variance, using the \(L^4\) estimate in
AF30 and reserved exponentials, also proves symmetric entropy
\(O(\eta_a^2)\) for these two transported priors.

### 5.1 The exact pressure subtraction

The additive and dilation scores have zero covariance by global
spin flip. Since both residuals in AF25 start at second order in
u,v and are centered, their exponential has no contribution at
total parameter degree two. Differentiating the exact identity
at u=v=0 therefore identifies the quadratic part of
\(\mathcal P_{u,v}\) as half the score variance:
\[
 \mathcal P_{u,v}
  =\tfrac12\{p^2\operatorname{Var}U_a
                         +q^2\operatorname{Var}T_a\}
                              +O(\epsilon_a^3a^{-3}).
 \tag{AF32}
\]
This can equally be obtained by differentiating AF22 and AF24.
All remaining coefficients are local analytic expressions on
sites and bonds. Their third-order Taylor remainder is bounded
by a summable \(C\epsilon_a^3W(ax)\), uniformly on a larger
bounded complex p,q set. Thus the error is \(O(B_a)\), including
every fixed parameter derivative.

Using AF29--AF30,
\[
 |Ee^{M_a+D_a}-Ee^{M_a}|
       \le E\{|D_a|e^{|D_a|+|M_a|}\}\le C\eta_a .
\]
Combine this with AF25, AF32, and \(B_a=O(\eta_a)\) to prove AF3.
No fixed-parameter contact central limit theorem has been evaluated
at a diverging parameter; the entire calculation uses the finite
action directly.

## 6. The actual physical and sign fields under the affine map

For bounded real p,q,
\[
 \lambda_x-1=O(\epsilon_a k(ax)),\qquad
 |b_x|\le C\epsilon_a|h(ax)|.
\]
Multiplication by the smooth function \(\lambda-1\) has
\(\mathcal H\)-operator norm \(O(\epsilon_a)\). Hence the
multiplicative physical-field change has every fixed \(L^p\)
source norm \(O(\epsilon_a)\). Its additive deterministic change
has \(\mathcal H^*\) norm at most
\[
 Cc_a\sum_x|b_x|\le C B_a.
 \tag{AF33}
\]

For signs, positive multiplication alone changes nothing.
A sign flip under \(\lambda_x\phi_x+b_x\) requires \(\phi_x\)
to lie in an interval adjacent to zero of length
\[
 |b_x/\lambda_x|=|u_x|a_x^{-3/4}
                        \le C\epsilon_a|h(ax)|.
\]
The one-site conditional density on this interval is uniformly
bounded, independently of the neighboring field, as in MS23.
The same statement holds under the actual residual laws here:
the quartic coefficient is unchanged, local quadratic coefficients
are bounded, NN bonds remain bounded, and the linear field can
be absorbed into the arbitrary neighboring field.

Conditioning on either lattice parity gives independent one-site
variables. Hölder between parities then bounds the total flip
count N by
\[
 Ee^{tN}\le\exp\{C\Lambda_a(e^{2t}-1)\},\qquad
 \|N\|_p\le C_p(\Lambda_a+\Lambda_a^{1/p}),\qquad
 \Lambda_a\le C\epsilon_a a^{-3}.
 \tag{AF34}
\]
In this normalization \(\Lambda_a\to\infty\), by the lower bound
in AF8. The sign-field change thus has fixed \(L^p(\mathcal H^*)\)
norm \(O(B_a)\), with fixed exponential source budgets.
This retains the sign crossings; it does not differentiate signs
as if their derivative vanished.

Let
\[
 S=\Phi_a^\phi(f)+\Phi_a^s(j),\qquad
       \|f\|_{\mathcal H}+\|j\|_{\mathcal H}\le r.
\]
Finite compositions of such sources are included by their total
budget. From AF33--AF34,
\[
 \|S\circ\mathcal F_{u,v}-S\|_4
       \le C_r(\epsilon_a+B_a),\qquad
 E e^{C|S\circ\mathcal F_{u,v}-S|}\le C_{r,C}.
 \tag{AF35}
\]

## 7. Complete source experiments and a nontrivial magnetic effect

The exact pullback of the source-tilted law is
\[
 \mathcal F_{u,v}^{-1}{}_{\#}P_{u,v}^{\,S}
       =\mu^{Q_{u,v}+L_{u,v}+S\circ\mathcal F_{u,v}} .
 \tag{AF36}
\]
Compare it with \(\mu^{M_a(p,q)+S}\). The difference of their
unnormalized actions is
\(D_a+S\circ\mathcal F_{u,v}-S\), whose \(L^4(\mu)\) norm is
\(O_r(\eta_a)\), by AF11, AF30 and AF35.

Both \(M_a\) and S are centered in the original state.
The mean of the additional action difference is \(O_r(B_a)\);
the interpolated partition functions are therefore at least
\(e^{-C_rB_a}\) by Jensen. Hölder bounds every interpolated
variance of that difference by \(C_r\eta_a^2\).
The exact entropy identity gives
\[
 \boxed{
 \begin{split}
 D_{\rm sym}\!\left(
  \mathcal F_{u,v}^{-1}{}_{\#}P_{u,v}^{\,S},
                  \mu^{M_a(p,q)+S}\right)&\le C_r\eta_a^2,\\
 \left\|\mathcal F_{u,v}^{-1}{}_{\#}P_{u,v}^{\,S}
                  -\mu^{M_a(p,q)+S}\right\|_{\rm TV}
                                  &\le C_r\eta_a .
 \end{split}}
 \tag{AF37}
\]
Applying the inverse affine map gives the comparison in the other
direction. For each fixed p,q these are explicit source-independent
maps. The uniformity over p,q is not a claim that one map handles
unknown action parameters.

Directly on the observed fields,
\[
 \boxed{\quad
 \left|E_{P_{u,v}}e^S-E_{\mu^{M_a(p,q)}}e^S\right|
                  \le C_r\eta_a .
 \quad}
 \tag{AF38}
\]
It holds on bounded complex physical/sign source balls. Use
\(|e^D-1|\le |D|e^{|D|}\), the previous envelopes, and the positive
real normalizers. Cauchy's formula on a slightly larger source ball
gives every fixed mixed source derivative.

The Hilbert envelopes and AF31, AF33--AF34 also give a coupling
of the joint physical/own-sign fields with discrepancy tending
to zero in probability in \(\mathcal H^*\times\mathcal H^*\).
Thus their joint subsequential distribution-valued limits agree
with those under the displayed finite magnetic tilt, whenever
the original fields have the corresponding subsequential limits.
The theorem does not identify the physical and own-sign components
with each other.

### 7.1 Each pure action is invisible, but their sum is not

If p=0 or q=0, \(M_a(p,q)=0\), and AF37--AF38 compare the
complete slow-source experiments with the original state.
For the pure dilation action there is the stronger microscopic
sign statement
\[
 \|\mathcal L_{P_{0,v}}(s)-\nu_g\|_{\rm TV}\le C\eta_a,\qquad
 D_{\rm sym}(\mathcal L_{P_{0,v}}(s),\nu_g)\le C\eta_a^2 .
 \tag{AF39}
\]
Indeed the exact positive dilation preserves all signs, and
its transported density is \(\mu^{Q_{0,v}}\), with no linear
residual. Data processing applies in both entropy directions.
No analogous full-sign microscopic statement is asserted for
the additive action.

To see that the simultaneous magnetic effect is nonzero without
assuming any continuum limit, choose \(h=f_0\) and a smooth
compactly supported \(k\equiv1\) on \(\operatorname{supp}f_0\).
Then \(hk=f_0\). Let \(Y_a=\Phi_a^\phi(f_0)\), so \(EY_a=0\)
and \(EY_a^2=1\). For \(\theta=\Gamma_gpq>0\),
\[
 E_{\mu^{\theta Y_a}}Y_a
 =\frac{E[Y_a\sinh(\theta Y_a)]}{Ee^{\theta Y_a}}
 \ge\theta e^{-C_g\theta^2}>0 .
 \tag{AF40}
\]
The numerator is at least \(\theta EY_a^2\); the denominator has
the inherited Gaussian upper envelope. AF38 and its first source
derivative transfer this lower bound, up to \(O(\eta_a)\), to
the simultaneous score-tilted law. The means under either pure
action tend to zero.

The actual-sign bump also responds. The inherited positive
sign/physical two-point comparison gives
\(E[\Phi_a^s(f_0)Y_a]\ge c_g>0\). Every higher mixed moment
\(E[\Phi_a^s(f_0)Y_a^{2m+1}]\) is nonnegative: condition on
amplitudes and apply ferromagnetic Ising GKS to the signs, with
nonnegative source coefficients. Expanding the hyperbolic sine
therefore gives the analogous positive lower bound for
\(E_{\mu^{\theta Y_a}}\Phi_a^s(f_0)\).

This is a failure of closure under these simultaneous finite
score actions. It does not contradict linear nullity of either
score or the already proved small-source contact quotient.

## 8. Mixed cumulants retain the magnetic cumulants

Near p=q=0, the right side of AF3 is uniformly close to one,
by the Gaussian source envelope. Hence it, and the normalized
left side, have a common zero-free neighborhood for sufficiently
small a. Taking the logarithm there and using Cauchy estimates gives
\[
 \log Ee^{pU_a+qT_a}
  -\tfrac12(p^2\operatorname{Var}U_a+q^2\operatorname{Var}T_a)
 =\log Ee^{\Gamma_gpq\,Y_a^{h,k}}+O(\eta_a),
 \quad Y_a^{h,k}=\Phi_a^\phi(hk).
 \tag{AF41}
\]
Every fixed mixed derivative has the same error.

For \(n\ge2\),
\[
 \boxed{\quad
 \kappa(\underbrace{U_a,\ldots,U_a}_{n},
        \underbrace{T_a,\ldots,T_a}_{n})
       =n!\,\Gamma_g^n\,\kappa_n(Y_a^{h,k})+O_{g,n}(\eta_a).
 \quad}
 \tag{AF42}
\]
Mixed derivatives with unequal positive orders tend to zero.
Pure cumulants of fixed order at least three also tend to zero.
The order-two pure variances are explicitly subtracted in AF41
and need not converge.

For the choice \(hk=f_0\),
\[
 \kappa(U_a,U_a,T_a,T_a)
                      =2\Gamma_g^2+O_g(\eta_a).
 \tag{AF43}
\]
At equal order four,
\[
 \kappa(U_a,U_a,U_a,U_a,T_a,T_a,T_a,T_a)
                      =24\Gamma_g^4\kappa_4(Y_a)+O_g(\eta_a).
 \tag{AF44}
\]
The magnetic fourth cumulant is still an unresolved macroscopic
quantity. AF44 provides a faithful interface to it, not a proof
that it stays away from zero. The positive mixed fourth cumulant
in AF43 comes from magnetic variance and is not such a proof
either.

## 9. An exact magnetic counterterm restores the original experiments

The affine identity supplies a complete counterterm, not just its
leading magnetic coefficient. Define
\[
 \boxed{\quad
 j_x(u,v)=\frac{\ell_x(u,v)}{\lambda_x}
   =\frac{8g u_xv_x}{a_x}+\frac{8g u_x^3}{a_x^2}
             +\beta\sum_{y\sim x}
                       \frac{u_y(3v_y-v_x)}{a_y}.
 \quad}
 \tag{AF45}
\]
Let
\[
 dP_{u,v}^{\rm comp}\ \propto\
    \exp\{U_u+T_v-\sum_xj_x(u,v)\phi_x\}\,d\mu.
\]
After AF20, the added source subtracts
\(\sum_xj_x\lambda_x\psi_x=\sum_x\ell_x\psi_x\) exactly.
Its constant part only changes the normalizer. Therefore
\[
 \mathcal F_{u,v}^{-1}{}_{\#}P_{u,v}^{\rm comp}
                          =\mu^{Q_{u,v}} .
 \tag{AF46}
\]
At the scale AF26, the complete physical/own-sign source experiments
now match those of the original \(\mu\), with the AF37--AF38 rates
and without a retained magnetic tilt.

The counterterm itself has the expected macroscopic meaning:
\[
 \sum_xj_x(u,v)\phi_x
        =\Gamma_gpq\,\Phi_a^\phi(hk)+O_{L^p}(\epsilon_a+a^2).
 \tag{AF47}
\]
Dividing AF23 by \(\lambda_x=1+O(\epsilon_a)\) changes only
the already paid error. Thus one cannot discard the counterterm
as a microscopic higher-order coefficient at this normalization.

More generally, with displacements \(u=\epsilon h\),
\(v=\epsilon k\), the generated magnetic source strength is
\(\epsilon^2/c_a\). The quadratic residual has size
\(O(\epsilon^2a^{-2})\), and the affine field change has budgets
\(O(\epsilon+c_a\epsilon a^{-3})\). These quantities, rather than
spin-flip parity alone, determine whether the uncompensated
mixture is negligible, has a finite magnetic crossover, or lies
outside the bounded-source regime. AF26 selects the finite
crossover exactly.

## 10. Microscopic separation remains distinct from the source limit

For nonzero fixed profiles, the pure score variances obey
\[
 \operatorname{Var}U_a\asymp_g c_a a^{-3},\qquad
 \operatorname{Var}T_a\asymp_g c_a a^{-3}.
 \tag{AF48}
\]
The additive bound is CS4/CS26. For dilation use ST30. If
\(m_2=E\phi_0^2\) and \(G_1=E\phi_0\phi_{e_1}\), its exact
quadratic form is
\[
 \operatorname{Var}T_v
  =(4+8gm_2+12\beta G_1)\sum_xv_x^2
          +\beta G_1\sum_{\{x,y\}}(v_x-v_y)^2 .
 \tag{AF49}
\]
To derive it, substitute
\(4g(E\phi_0^4-m_2)-6\beta G_1=1\)
into the diagonal entry of ST30 and collect the NN differences.
Its mass coefficient is strictly positive. AF8 gives
\(c_a a^{-3}\ge c_ga^{-1/2}\to\infty\).

Fix real p,q, not both zero, and put \(X_a=pU_a+qT_a\).
Its mean is zero and
\(\sigma_a^2=p^2\operatorname{Var}U_a+q^2\operatorname{Var}T_a\),
since the cross covariance is zero. Apply AF3 along the line
\((rp,rq)\). Near each fixed real r the magnetic normalizer
\(Ee^{r^2\Gamma_gpqY_a^{h,k}}\) is positive and has uniformly
bounded derivatives; the Gaussian envelope supplies a common
small complex neighborhood for the logarithmic derivatives.
Consequently
\[
 \log Ee^{rX_a}
  =\tfrac12r^2\sigma_a^2+
           \log Ee^{r^2\Gamma_gpqY_a^{h,k}}+O(\eta_a)
 \tag{AF50}
\]
with every fixed derivative locally on the real r axis.

At r=1 the score mean under the tilted law is
\(\sigma_a^2+O(1)\), with variance \(\sigma_a^2+O(1)\).
Under the original law they are zero and \(\sigma_a^2\).
The event \(X_a>\sigma_a^2/2\) therefore proves
\[
 \|P_{u,v}-\mu\|_{\rm TV}
       \ge1-C_g\frac{a^3}{c_a}\longrightarrow1 .
 \tag{AF51}
\]
Both microscopic relative entropies equal
\(\sigma_a^2/2+O(1)\); the bounded corrections include the actual
magnetic pressure in AF50. Thus microscopic separation coexists
with both the pure-action invisibility and the finite mixed
magnetic response. The TV assertion is proved by a separating
statistic, not inferred from entropy divergence.

## 11. What the calculation leaves open

AF25 gives a closed finite affine transformation for these particular
continuous score actions. AF37 pays its observed source experiments,
and AF45 pays the magnetic correction at every order. None of these
identities controls arbitrary generated interactions under repeated
spatial rescaling.

The reference magnetic law in AF2--AF3 remains the actual critical
law at the same mesh. Existence and uniqueness of its continuum
limit, its non-Gaussian fourth defect, and conformal covariance are
not supplied. The all-order first-color projection in the companion
ninth-batch note addresses a different question: physical/sign
scalar matching still requires the surviving cluster marks to
self-average in the magnetic variance.

## References and verification boundary

* [CS: continuous score and cubic sources](continuous-score-source-flow.md),
  the additive Ward identity, contact covariance, coercivity and
  actual physical/sign source envelopes.
* [MS: moderate quartic score transport](moderate-quartic-score-transport.md),
  the pure additive finite-action identity and diagonal quadratic
  Laplace method.
* [PC: actual susceptibility and Poisson cost](block-projection-closure.md),
  PC7--PC9, and
  [QF: quantitative full-law coupling](quantitative-full-law-coupling.md),
  the actual normalization and Hilbert source envelopes.
* [QCP: quartic currents](quartic-current-projection.md), the physical
  Wick inequalities and positive sign/physical endpoint comparison.
* [ST: session 7 score transport](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/score-transport-identities.md),
  read in full at the starting revision: the even dilation identity,
  conditional sign centering and contact covariance are adopted.
* [NA: session 9 nonlinear contact actions](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/nonlinear-contact-actions.md),
  the fixed one-parity bounded-contact comparison and its mixed-parity
  warning, read in the preceding batch and unchanged at this start.
* [CC: concurrent session 9 compensated contacts](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/compensated-contact-actions.md),
  Sections 1--4 and CC7--CC14, inspected at publication. It explicitly
  cancels the mixed odd/even conditional quadratic action for bounded
  contacts on one lattice parity of the original Ising model, and
  extends compensation through higher conditional cumulants. That
  mixed-parity cancellation mechanism is credited. AF instead gives
  the actual continuous quartic affine change, its variance-selected
  finite magnetic coefficient, and its exact all-order linear
  counterterm; it does not claim exclusivity for compensation of
  mixed contact actions. The refreshed ST and NA files add only
  continuation pointers to their unchanged adopted inputs.
* M. Aizenman and H. Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Griffiths--Simon approximation and the dimension-independent
  Wick/Lebowitz inequalities; and Gunaratnam, Panagiotis, Panis,
  Severo, [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  the stated ferromagnetic quartic correlation inequalities.
  No four-dimensional Gaussian conclusion is used.

The new steps are the bond-inclusive centered quadratic Laplace
budget, exact affine coefficients, variance-selected magnetic
crossover, complete source comparison, and mixed-cumulant identity.
Exact rational polynomial arithmetic checked the displayed site
change of variables. It is not a substitute for the spatial and
infinite-volume arguments supplied above, and no independent
review of unchanged results was performed.

