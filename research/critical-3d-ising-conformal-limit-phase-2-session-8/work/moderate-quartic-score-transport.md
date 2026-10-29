# Moderate cubic-score tilts and exact physical translation

Date: 2026-10-28 (America/Los_Angeles), eighth exploration batch.
Starting revision: d544628bd040d602f735c20fbd9ace3ccf9d4d3a.
Status: author derivation with the adopted inputs below; not independently
reviewed or formally certified. No novelty claim is made.

## 1. Result and relation to the existing contact-tilt work

This note concerns the actual critical continuous quartic law at a fixed
sufficiently large finite g. A pure equation-of-motion score tilt admits
an exact additive translation of the physical variables. The remaining
action is a centered positive quadratic source plus a smaller linear
source. A two-sided quadratic Laplace estimate makes this identity useful
on scales larger than the fixed-parameter white-noise scale.

At actual bump-variance normalization, take a nonzero real Schwartz
profile h and a displacement \(\delta_{a,x}=a^\kappa h(ax)\), with
\(1<\kappa<3/2\). Then:

* the original and score-tilted microscopic laws have total variation
  tending to one and both relative entropies diverging;
* their complete bounded physical/own-sign source experiments are
  asymptotically equivalent under the same deterministic translation;
* their joint slow-field generating functions and subsequential limits
  agree without applying a field translation in the limit.

At the boundary displacement \(a h(a\cdot)\), the exact transport retains
the actual centered \(\phi^2\) field with coefficient \(a^2\). That field
is not proved negligible at variance normalization. A target-power M0
premise with \(\Delta>1/2\) does make it negligible.

Session 9 [MT] already proves the analogous moderate-contact phenomenon
for one parity of bounded NN Ising contacts, including a retained even
action and microscopic separation. That mechanism is adopted as context,
not claimed here as new. Its concurrent [NA] continuation extends the
one-parity method to fixed overlapping nonlinear contacts, including
scalar translations for even contacts; it was read before publication.
The calculation below is for the continuous quartic score on both
parities, uses additive physical translation, and identifies its actual
quadratic residual. Session 7 [EM] supplies the
score identities; [CS] already proves fixed-g score white noise and
complete cubic-source comparison at magnetic source strength. The
present growing-noise-parameter window is not a consequence of a
fixed-parameter white-noise limit.

## 2. Actual law and inherited bounds

Use the critical free state
\[
 d\mu(\phi)\ \propto\
 \exp\left\{\frac12\phi^TJ\phi-g\sum_x(\phi_x^2-1)^2\right\}d\phi,
 \qquad J_{xy}=\beta_c(g)\mathbf1_{\{x\sim y\}},
 \tag{MS1}
\]
and put
\[
 \begin{split}
 H(\phi)&=g\sum_x(\phi_x^2-1)^2-\tfrac12\phi^TJ\phi,\\
 R_x&=\phi_x^3-\phi_x-\frac1{4g}\sum_yJ_{xy}\phi_y,\\
 A_\delta&=\sum_x\delta_x\partial_xH=4gR_\delta,\qquad
 m_2=E_\mu\phi_0^2 .
 \end{split}
 \tag{MS2}
\]
Finite-graph formulas precede their free-state limits. A finite graph
uses its local \(m_{2,x}\) wherever necessary; translation invariance is
used only after the limit.

Adopt the following paid facts from [CS], [PC], [QCP], and [QF]:

1. Square-summable score sources have entire generating functions and
   \(\|A_\delta\|_p\le C_gp^{3/4}\|\delta\|_2\).
2. The physical covariance \(G(x-y)=E\phi_x\phi_y\) is nonnegative,
   \(G(z)\le C_g/(1+|z|)\), and its moments satisfy the Gaussian Wick
   upper bound, including repeated sites. In particular,
   \[
    0\le\operatorname{Cov}(\phi_x^2,\phi_y^2)\le2G(x-y)^2.
    \tag{MS3}
   \]
3. The contact covariance is exact:
   \[
    \sigma_\delta^2:=\operatorname{Var}(A_\delta)
      =4g(3m_2-1)\|\delta\|_2^2-\delta^TJ\delta,
    \qquad
    c_g\|\delta\|_2^2\le\sigma_\delta^2\le C_g\|\delta\|_2^2 .
    \tag{MS4}
   \]
   The lower bound is CS26, obtained by conditioning on one parity and
   minimizing the conditional variance of a cubic minus a linear
   function. It does not assume positivity of the pointwise Hessian.
4. With the CS5 reference bump variance \(v_{g,a}\), write
   \(d_a=c_a\sqrt{v_{g,a}}\le D\). Physical and actual sitewise-sign
   fields have Gaussian source envelopes on
   \[
    \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},\qquad
    \Phi_a^\phi(f)=c_a\sum_x f(ax)\phi_x,\quad
    \Phi_a^s(f)=c_a\sum_x f(ax)\operatorname{sign}\phi_x .
    \tag{MS5}
   \]
   The actual susceptibility lower bound in PC7 gives
   \[
     v_{g,a}\ge c_ga^{-13/3},\qquad
     c_a\le C_gD a^{13/6}.
     \tag{MS6}
   \]
   These bounds require no critical exponent.

The covariance and Wick bounds used below hold on finite free subgraphs
as well. They also hold with arbitrary site-dependent quadratic
coefficients in the single-site quartic potentials: each such potential
is in the Griffiths--Simon class. This last scope is needed for the
negative quadratic tilt in the next section.

## 3. A centered, two-sided quadratic Laplace estimate

Let \(v_x\ge0\) have finite support and set
\[
 Q(v)=\sum_xv_x(\phi_x^2-E\phi_x^2),\qquad
 K=D_{\sqrt v}GD_{\sqrt v},\quad
 q=\|K\|_{\mathrm{op}},\quad
 \mathfrak v=\operatorname{Tr}(K^2).
 \tag{MS7}
\]
The finite covariance matrix G and hence K are positive semidefinite.
In particular \(q\le\sqrt{\mathfrak v}\). A large
\(\operatorname{Tr}K\) will cancel; it is not an error term.

For \(t\ge0\), expand the exponential of \(\sum v_x\phi_x^2\).
Every coefficient is nonnegative. Wick domination bounds it by the
corresponding Gaussian quadratic exponential with covariance G. Thus
\[
 \begin{split}
 \log E e^{tQ(v)}
 &\le-\tfrac12\log\det(I-2tK)-t\operatorname{Tr}K\\
 &\le \frac{t^2\mathfrak v}{1-2tq},
                  \qquad 2tq<1.
 \end{split}
 \tag{MS8}
\]
The second inequality follows by expanding the logarithm from order two
and using \(\operatorname{Tr}K^n\le q^{n-2}\operatorname{Tr}K^2\).
It also covers a singular covariance matrix by continuity.

A positive-source bound alone does not control negative centered
exponentials. To pay the other sign, let \(\mu_{-s}\) be the actual law
tilted by \(-s\sum_xv_x\phi_x^2\), \(s\ge0\). Its single-site laws have
the form \(e^{-g u^4+b_x(s)u^2}du\), with the same positive g and
ferromagnetic pair couplings. GKS and the repeated-site Lebowitz
inequality therefore apply. Differentiating a two-point function gives
\[
 \frac{d}{ds}G_{-s}(x,y)
 =-\sum_zv_z\operatorname{Cov}_{-s}(\phi_x\phi_y,\phi_z^2)\le0,
 \qquad 0\le G_{-s}(x,y)\le G(x,y).
 \tag{MS9}
\]
Consequently
\[
 \operatorname{Var}_{-s}\!\left(\sum_xv_x\phi_x^2\right)
       \le2\sum_{x,y}v_xv_yG(x,y)^2=2\mathfrak v.
\]
Twice integrating the centered log partition function, whose value and
first derivative vanish at zero, proves
\[
 0\le\log E e^{-tQ(v)}\le t^2\mathfrak v,\qquad t\ge0.
 \tag{MS10}
\]

For completeness, the site-dependent use of the Griffiths--Simon class
does not require a common quadratic coefficient. On a fixed finite
graph, approximate each \(e^{-g u^4+b_xu^2}\) by its positive Ising
block approximation, taking the block sizes large enough at all
finitely many sites. The interblock bonds remain nonnegative.
GKS/Wick inequalities pass through uniform moment bounds. Then pass to
free limits with the same bounds. This justifies MS9 for every finite
s, rather than assuming the negatively tilted law has the original
critical parameters.

Combining the two signs gives
\[
 \log E e^{tQ(v)}
 \le \frac{t^2\mathfrak v}{1-2|t|q},\qquad 2|t|q<1,\qquad
 \|Q(v)\|_p\le C\{\sqrt{p\mathfrak v}+pq\}\quad(p\ge2).
 \tag{MS11}
\]
The moment bound follows from the exponential Markov inequality with
\(t\) optimized below \(1/(2q)\).

For a real linear source \(L=\sum l_x\phi_x\), define
\[
 V_l=\sum_{x,y}|l_x|G(x,y)|l_y|.
\]
Wick domination with absolute coefficients gives
\(Ee^{uL}\le e^{u^2V_l/2}\). Hölder and MS11 now control both signs of
every combination \(bQ(v)+cL\). For example,
\[
 \log E e^{bQ(v)+cL}
 \le \frac{2b^2\mathfrak v}{1-4|b|q}+c^2V_l,
                   \qquad 4|b|q<1.
 \tag{MS12}
\]
If \(F=bQ(v)+cL\), with bounded complex b,c and \(EF=0\), and the
quadratic exponential budget has a fixed margin, then
\[
 |Ee^F-1|\le C(\mathfrak v+V_l).
 \tag{MS13}
\]
Indeed \(e^F-1-F\) is bounded in absolute value by
\(\tfrac12|F|^2e^{|F|}\); MS11, the linear moment bound, and Hölder
give the claim. The same argument gives uniform fixed-order moments
and all the reserved exponential bounds used below.

## 4. Exact transport of a pure score tilt

For real t define
\[
 dP_{\delta,t}
   =\frac{e^{tA_\delta}}{Z_\delta(t)}\,d\mu,\qquad
 Z_\delta(t)=Ee^{tA_\delta},\qquad T_{t\delta}\phi=\phi+t\delta .
 \tag{MS14}
\]
A direct quartic expansion, with \(\phi=\psi+t\delta\), gives
\[
 \begin{split}
 tA_\delta(\psi+t\delta)-H(\psi+t\delta)+H(\psi)
 ={}&6gt^2\sum_x\delta_x^2\psi_x^2
       +8gt^3\sum_x\delta_x^3\psi_x\\
   &+3gt^4\sum_x\delta_x^4
       -2gt^2\|\delta\|_2^2-\tfrac12t^2\delta^TJ\delta.
 \end{split}
 \tag{MS15}
\]
Define the actual centered quadratic and linear residuals
\[
 Q_\delta=6g\sum_x\delta_x^2(\phi_x^2-m_2),\qquad
 L_\delta=8g\sum_x\delta_x^3\phi_x,\qquad
 F_{\delta,t}=t^2Q_\delta+t^3L_\delta .
 \tag{MS16}
\]
Then both the partition identity and the law identity are exact:
\[
 \boxed{\quad
 e^{-t^2\sigma_\delta^2/2}Z_\delta(t)
   =e^{3gt^4\sum_x\delta_x^4}Ee^{F_{\delta,t}},\qquad
 T_{-t\delta\#}P_{\delta,t}=\mu^{F_{\delta,t}} .
 \quad}
 \tag{MS17}
\]
Here \(\mu^F\) denotes the normalized tilt by F. The apparently
extensive quadratic constant is precisely half the contact variance.

For a finite graph the first identity also holds for complex t.
One can shift each integration contour by \(t\delta_x\): quartic
decay makes the vertical ends vanish, uniformly on compact t sets.
Alternatively, establish the real identity first and use the entire
finite-dimensional integrals. The score bounds from CS and the
quadratic bounds above pass the identity to free limits on the stated
complex domains. The probability transport is asserted only for real
t. For Schwartz profiles, truncate the displacement, use the same
bounds, and pass in bounded cylinder tests; the resulting translation
of the infinite configuration is the coordinatewise map in MS14.

An exact consequence, useful independently of the scaling window, is
\[
 \kappa_4(A_\delta)
   =72g\sum_x\delta_x^4+12\operatorname{Var}(Q_\delta)>0
                \quad(\delta\ne0).
 \tag{MS18}
\]
To see this, expand the logarithm of MS17 to fourth order.
The means of Q and L vanish and the order-four coefficient of
\(\log Ee^{t^2Q+t^3L}\) is \(\operatorname{Var}(Q)/2\).
This is a contact-score cumulant identity, not a magnetic
non-Gaussian lower bound.

## 5. Spatial estimates and a moderate window

Fix a nonzero real Schwartz h and write
\[
 \delta_{a,x}=\epsilon_a h(ax),\qquad 0<a\le1.
\]
For the quadratic source in MS16, let \(q_a,\mathfrak v_a\) denote
MS7 with \(v_x=6g\delta_{a,x}^2\); for its linear source use \(V_{l,a}\).
The infrared bound and Schwartz summation give
\[
 \begin{split}
 q_a&\le C_{g,h}\epsilon_a^2a^{-2},&
 \mathfrak v_a&\le C_{g,h}\epsilon_a^4a^{-4},\\
 V_{l,a}&\le C_{g,h}\epsilon_a^6a^{-5},&
 \sum_x\delta_{a,x}^4&\le C_h\epsilon_a^4a^{-3}.
 \end{split}
 \tag{MS19}
\]
For q use the Schur row bound
\(|h(ax)|\sum_yG(x-y)|h(ay)|\le C_ha^{-2}\).
For the trace square, sum \(G^2\) in a ball of radius \(a^{-1}\),
which costs \(Ca^{-1}\), then sum the \(O(a^{-3})\) profile volume.
Schwartz annuli pay the tails in both estimates. The linear variance
uses the corresponding \(G\) sum of order \(a^{-2}\).

Put
\[
 \eta_a=(\mathfrak v_a+V_{l,a})^{1/2}
 \le C_{g,h}(\epsilon_a^2a^{-2}+\epsilon_a^3a^{-5/2}).
 \tag{MS20}
\]
If \(\epsilon_a=o(a)\), then \(\eta_a\to0\). For every fixed complex
t disk, MS13 and MS17 give a zero-free normalized partition function
for sufficiently small a, and hence
\[
 \log Z_{\delta_a}(t)
   =\tfrac12t^2\sigma_a^2
      +O_{g,h,T}\!\left(
          \epsilon_a^4a^{-4}+\epsilon_a^6a^{-5}
                              +\epsilon_a^4a^{-3}\right)
   =\tfrac12t^2\sigma_a^2+O_{g,h,T}((\epsilon_a/a)^4).
 \tag{MS21}
\]
The logarithm is the branch equal to zero at t=0. Cauchy's formula
gives the same error for every fixed derivative on smaller disks.

For real bounded t the transported prior itself satisfies
\[
 \left\|\frac{d\mu^{F_{\delta_a,t}}}{d\mu}-1\right\|_2
       \le C_{g,h,T}\eta_a,\qquad
 D_{\mathrm{sym}}(\mu^{F_{\delta_a,t}},\mu)
       \le C_{g,h,T}\eta_a^2 .
 \tag{MS22}
\]
Here \(D_{\mathrm{sym}}(P,Q)=D(P\Vert Q)+D(Q\Vert P)\).
For the first claim use \(EF=0\), \(Ee^F\ge1\), and MS13 for
F and 2F. For the second, along the tilts by \(sF\), the second
derivative of the log normalizer is \(\operatorname{Var}_s(F)\).
Its integral is the symmetric entropy; \(\|F\|_4=O(\eta_a)\)
and the reserved exponential bounds give the displayed estimate.

## 6. The discontinuous own-sign field also survives translation

The sign field cannot be differentiated as if its derivative vanished.
A physical translation flips a sign exactly when the original variable
lies in an interval adjacent to zero.

For \(|t\delta_x|\le1/2\), the one-site conditional density on this
interval is bounded by \(C_g\), uniformly in the neighboring field.
The same is true under \(\mu^{F_{\delta,t}}\) whenever its added
quadratic coefficients remain bounded. To check it, write that
density as
\[
 Z^{-1}\exp\{-g u^4+b_xu^2+H_xu\}.
\]
On \(|u|\le1/2\) the numerator is at most
\(C e^{|H_x|/2}\). Integrating the denominator over
\(\operatorname{sign}(H_x)[1,2]\) gives at least
\(c e^{|H_x|}\), uniformly for b in a bounded interval. The possible
linear residual is part of \(H_x\) and costs nothing further.

Let M count all sign flips under \(T_{t\delta_a}\). Given the opposite
parity, the variables on either parity are independent, both under
\(\mu\) and under \(\mu^{F_{\delta_a,t}}\). Their conditional flip
probabilities are at most \(C_{g,T}|\delta_{a,x}|\). Therefore, with
\(\Lambda_a=C_{g,T}\sum_x|\delta_{a,x}|\),
\[
 \begin{split}
 E e^{uM}&\le
       \exp\{C\Lambda_a(e^{2u}-1)\}\quad(u\ge0),\\
 \|M\|_p&\le C_{g,T,p}(\Lambda_a+\Lambda_a^{1/p}),\qquad
 \Lambda_a\le C_{g,h,T}\epsilon_a a^{-3}.
 \end{split}
 \tag{MS23}
\]
The first bound uses Hölder between the two parities; it does not
assume independence across them. Finiteness follows first by
truncation and then by the summability of \(\delta_a\).

Point evaluation is bounded on \(\mathcal H\). Thus the physical
field translation has deterministic \(\mathcal H^*\) norm at most
\(C c_a\sum|\delta_a|\), and the sign-field difference has norm at
most \(Cc_aM\). In the power window used below, \(\Lambda_a\to\infty\),
so every fixed-order moment of either difference is at most
\[
 C_{g,h,T,p}B_a,\qquad B_a=c_a\epsilon_a a^{-3}.
 \tag{MS24}
\]
Moreover, MS23 pays fixed exponential moments of the norm of the
sign difference whenever \(B_a\) is bounded and \(c_a\to0\).
This is an estimate under the actual translated residual law as
well as under the original law.

## 7. Complete slow-source experiments in an unconditional band

Take
\[
 1<\kappa<3/2,\qquad \epsilon_a=a^\kappa,\qquad d_a\le D.
\]
Then MS6, MS20, and MS24 give
\[
 \eta_a\le C_{g,h}a^{2\kappa-2},\qquad
 B_a\le C_{g,h}D a^{\kappa-5/6}.
 \tag{MS25}
\]
Both tend to zero. These are fixed-g bounds at the actual model's
own variance normalization; no pure-power M0 is used.

Let S be any finite sum of real physical and actual own-sign sources
whose total \(\mathcal H\)-norm budget is at most r:
\[
 S(\phi)=\Phi_a^\phi(f)+\Phi_a^s(k),\qquad
                  \|f\|_{\mathcal H}+\|k\|_{\mathcal H}\le r.
 \tag{MS26}
\]
Multiple consecutive bounded source tilts are included by adding
their sources and keeping the total budget bounded. Denote by
\(P_{\delta_a,t}^{\,S}\) the ordinary normalized tilt of
\(P_{\delta_a,t}\) by this S, evaluated on its own configuration.
The exact pullback density is
\[
 T_{-t\delta_a\#}P_{\delta_a,t}^{\,S}
          =\mu^{\,F_{\delta_a,t}+S\circ T_{t\delta_a}} .
 \tag{MS27}
\]
In particular the maps do not depend on the source.

Put \(D_S=F_{\delta_a,t}+S\circ T_{t\delta_a}-S\).
Its \(L^4(\mu)\) norm is at most \(C(\eta_a+B_a)\). Its fixed
exponentials are uniformly bounded, by MS11--MS12 and MS23.
The original source has the CS7 Gaussian envelope.
For the interpolation with density proportional to \(e^{S+sD_S}\),
Jensen gives a normalizer at least \(e^{-CB_a}\), since \(ES=EF=0\).
Hölder then bounds the interpolated variance of \(D_S\) by
\(C(\eta_a+B_a)^2\). The exact entropy identity yields
\[
 \begin{split}
 D_{\mathrm{sym}}\!\left(
   T_{-t\delta_a\#}P_{\delta_a,t}^{\,S},\mu^S\right)
      &\le C_{g,h,D,r,T}(\eta_a+B_a)^2,\\
 \left\|T_{-t\delta_a\#}P_{\delta_a,t}^{\,S}-\mu^S\right\|_{\rm TV}
      &\le C_{g,h,D,r,T}(\eta_a+B_a).
 \end{split}
 \tag{MS28}
\]
Applying the inverse map gives the same comparison in the other
direction. Thus this is a comparison of complete microscopic source
experiments by explicit source-independent kernels, not merely a
comparison of their first derivatives.

There is also a direct slow-field statement without a transport on
the observed fields:
\[
 \left|E_{P_{\delta_a,t}}e^{S}
                       -E_\mu e^S\right|
       \le C_{g,h,D,r,T}(\eta_a+B_a).
 \tag{MS29}
\]
It holds uniformly on bounded complex physical/sign source balls.
To prove it, use MS27 before normalization, the bound
\(|e^{D_S}-1|\le |D_S|e^{|D_S|}\), and the same exponential
envelopes; \(Ee^F\ge1\) for real t. Cauchy estimates on a slightly
larger source ball give all fixed mixed source derivatives.

The whole-field version follows from MS22 and MS24. Couple the
translated prior to \(\mu\) with mismatch probability \(O(\eta_a)\);
the physical and sign translation differences tend to zero in
\(\mathcal H^*\) in probability. The joint physical/own-sign fields
therefore have the same tightness and the same joint subsequential
limits in \(\mathcal S'\times\mathcal S'\). Fixed moments follow
from the inherited Hilbert source envelopes and Hölder. This does
not assert that the two components of a joint limit are scalar
multiples.

## 8. Direct microscopic separation is nevertheless maximal

For the same window, CS4 and Schwartz summation give
\[
 \begin{split}
 \sigma_a^2
 &=8g\gamma_g\,\epsilon_a^2a^{-3}\int h(z)^2\,dz
                  +O_{g,h}(\epsilon_a^2a^{-1}),\\
 \gamma_g&=\frac{3m_2-1}{2}-\frac{3\beta_c(g)}{4g}>0 .
 \end{split}
 \tag{MS30}
\]
Thus \(\sigma_a^2\asymp_g a^{2\kappa-3}\to\infty\).
Fix \(t\ne0\). Differentiating MS21 yields
\[
 E_{P_{\delta_a,t}}A_{\delta_a}
       =t\sigma_a^2+o(1),\qquad
 \operatorname{Var}_{P_{\delta_a,t}}(A_{\delta_a})
       =\sigma_a^2+o(1).
 \tag{MS31}
\]
Under \(\mu\) the mean is zero and the variance is exactly
\(\sigma_a^2\). The event
\(\operatorname{sign}(t)A_{\delta_a}>|t|\sigma_a^2/2\)
therefore separates the two laws by Chebyshev's inequality:
\[
 \|P_{\delta_a,t}-\mu\|_{\rm TV}
          \ge1-C_{g,h,t}a^{3-2\kappa}.
 \tag{MS32}
\]
This proves separation directly; divergence of relative entropy alone
would not suffice. The two entropies themselves are
\[
 D(\mu\Vert P_{\delta_a,t})
       =\tfrac12t^2\sigma_a^2+o(1),\qquad
 D(P_{\delta_a,t}\Vert\mu)
       =\tfrac12t^2\sigma_a^2+o(1).
 \tag{MS33}
\]
There is no conflict with MS28: MS32 uses the untransported
microscopic configurations, whereas MS28 supplies the explicit
physical translation which removes their extensive contact shift.

## 9. Boundary coefficient a: the retained physical even field

Now set \(\delta_{a,x}=a h(ax)\) and retain
\[
 Q_a=6ga^2\sum_x h(ax)^2(\phi_x^2-m_2),\qquad
 L_a=8ga^3\sum_x h(ax)^3\phi_x .
 \tag{MS34}
\]
MS19 gives bounded \(q_a,\mathfrak v_a\),
\(\|L_a\|_p=O_{g,h,p}(a^{1/2})\), and
\(\sum\delta_a^4=O_h(a)\). Choose a fixed \(T_0>0\) small
enough to leave a margin for all the fixed Hölder exponents below.
For \(|t|\le T_0\),
\[
 \begin{split}
 e^{-t^2\sigma_a^2/2}Z_{\delta_a}(t)
       &=Ee^{t^2Q_a}+O_{g,h,T_0}(a^{1/2}),\\
 \left\|\frac{d\mu^{t^2Q_a+t^3L_a}}{d\mu}
                    -\frac{d\mu^{t^2Q_a}}{d\mu}\right\|_2
       &\le C_{g,h,T_0}a^{1/2}.
 \end{split}
 \tag{MS35}
\]
The density estimate follows from
\(|e^{t^3L}-1|\le C|L|e^{C|L|}\), MS11, and Hölder,
including the normalizer difference. Jensen bounds each real
normalizer below by one.

MS6 also gives the field-translation budget \(B_a\le C_gD a^{1/6}\).
Consequently, for every bounded complex physical/own-sign source
ball,
\[
 E_{P_{\delta_a,t}}e^S-E_{\mu^{t^2Q_a}}e^S
       =O_{g,h,D,r,T_0}(a^{1/6}).
 \tag{MS36}
\]
The corresponding translated complete source experiments satisfy
the same TV rate, and symmetric entropy \(O(a^{1/3})\), by the
interpolated-variance proof with reference action \(t^2Q_a+S\).
Its normalizer is at least one; the retained Q exponential budget
pays Hölder. Sign-translation moments under that reference are
also covered by the one-site argument in section 6.

At variance normalization this retains Q_a. No claim that Q_a
vanishes follows from the infrared bound. This is the continuous
physical counterpart of MT's retained even field, not a removal
of the thermal sector.

A conditional improvement is available under the target-power premise
\[
 c_a=c\,a^{3-\Delta},\qquad d_a\le D,\qquad 1/2<\Delta<1.
 \tag{MS37}
\]
This is an M0 assumption, not a conclusion of this unit.
Bump containment gives
\(\chi_R^\phi\le C R^{3-2\Delta}\); MMS monotonicity then gives
\(G(x)\le C(1+|x|)^{-2\Delta}\). One can obtain the latter by
comparing a point to a surrounding coordinate box of comparable
radius and then using its susceptibility. The bounds cover every
real radius by monotonicity and bump comparison.

With these estimates,
\[
 q_a\le C a^{2\Delta-1},\qquad
 \mathfrak v_a\le C
 \begin{cases}
 a^{4\Delta-2},&1/2<\Delta<3/4,\\
 a\log(1/a),&\Delta=3/4,\\
 a,&3/4<\Delta<1.
 \end{cases}
 \tag{MS38}
\]
Here \(a^4\) multiplies a profile volume \(O(a^{-3})\)
and the bubble sum \(\sum_{|z|\lesssim a^{-1}}G(z)^2\).
Also \(V_{l,a}=O(a^{2\Delta})\) and \(B_a=O(a^{1-\Delta})\).
Thus Q_a tends to zero in every fixed moment and in bounded
exponential transforms. Every fixed t interval is eventually
allowed. MS28--MS29 now compare the score-tilted experiments and
slow fields directly with those of \(\mu\), while their
microscopic TV still tends to one. Without MS37, retain Q_a
and the small fixed t radius in MS35--MS36.

## 10. A sharper noise-only generating-function remainder

For the already established CS white-noise variable
\[
 N_a(f)=a^{3/2}\sqrt{2g}\sum_x f(ax)R_x,
\]
take \(\delta_x=a^{3/2}f(ax)/\sqrt{8g}\), so that
\(A_\delta=N_a(f)\). MS19--MS21 give
\[
 \log Ee^{tN_a(f)}
       =\tfrac12t^2\operatorname{Var}(N_a(f))+O_{g,f,T}(a^2).
 \tag{MS39}
\]
For Schwartz f the exact covariance formula has Riemann-sum
error smaller than \(a^2\), and the symmetric NN difference
contributes \(O(a^2)\). Therefore
\[
 \log Ee^{tN_a(f)}
       =\tfrac12t^2\gamma_g\int f^2+O_{g,f,T}(a^2)
 \tag{MS40}
\]
uniformly on fixed complex disks, with the same fixed-derivative
bounds. This improves the noise-only generating-function remainder
from the CS differential-equation estimate. It does not automatically
improve the joint physical/sign factorization rate, whose source
and sign-face terms have different budgets.

## 11. What this does not settle

The exact translation removes a specific odd equation-of-motion tilt.
It does not project the original magnetic field onto its own-sign
field, identify a unique infrared magnetic law, or pay a general
even retained interaction. The boundary formula explicitly leaves
the actual quadratic field unless an additional M0 decay premise
removes it. The positive score fourth cumulant in MS18 is not
a non-Gaussianity theorem for the magnetic scaling limit.

The useful new input for subsequent work is the combination of
MS17, the two-sided centered quadratic estimate MS11, and the
complete source transport MS28. Any proposed use for a different
local score must derive its own exact translated action and pay
its residual exponential budget.

## References and adopted dependencies

* [CS: fixed-coupling score noise and complete cubic-source experiments](continuous-score-source-flow.md),
  especially CS3--CS11, CS22--CS27 and CS35--CS37.
* [PC: actual susceptibility and Poisson cost](block-projection-closure.md),
  especially PC4--PC9.
* [QCP: actual quartic currents and moment bounds](quartic-current-projection.md).
* [QF: full hardening field and actual own-sign envelopes](quantitative-full-law-coupling.md).
* [EM: session 7 equation-of-motion field matching](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/equation-of-motion-matching.md).
* [ST: session 7 score-transport identities](../../critical-3d-ising-conformal-limit-phase-2-session-7/work/score-transport-identities.md).
* [MT: session 9 moderate contact tilts](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/moderate-contact-tilts.md).
* [NA: session 9 nonlinear contact actions](../../critical-3d-ising-conformal-limit-phase-2-session-9/work/nonlinear-contact-actions.md),
  read at concurrent revision d2b01c344bc5b29269ca702f402468db5e27ae32.
* M. Aizenman and H. Duminil-Copin,
  [Marginal triviality of the scaling limits of critical 4D Ising and
  \(\phi^4_4\) models](https://arxiv.org/abs/1912.07973),
  Griffiths--Simon approximation and the dimension-independent
  correlation inequalities used above. No four-dimensional
  triviality conclusion is imported.

