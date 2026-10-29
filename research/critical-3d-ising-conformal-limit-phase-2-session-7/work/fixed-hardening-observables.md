# Fixed-hardening noise homogenization and a heatbath observable quotient

Date: 2026-10-28 (America/Los_Angeles). Status: author exploration with
derivations below, not independently reviewed or a literature-novelty claim.

This note closes the covariance-mixture issue left open in
[conditional-noise-transfer.md](conditional-noise-transfer.md) for a
**fixed** sufficiently large quartic strength in the actual infinite-volume
free state. It also identifies exact heatbath null observables and proves
an obstruction to discarding higher odd Walsh terms.

The fixed-strength critical infrared field remains unconstructed. A
Gaussian residual and an exact local observable identity do not establish
that the retained conditional mean is a scalar multiple of the critical
sign field.

## 1. A fixed-strength white-noise theorem

Fix \(g\ge g_0\), \(0\le\beta\le B\), and the homogeneous nearest-neighbor
quartic free state on \(\mathbb Z^3\):

\[
 d\mu_{\beta,g}(\phi)\ \propto\
 \exp\left\{\beta\sum_{\langle xy\rangle}\phi_x\phi_y
                   -g\sum_x(\phi_x^2-1)^2\right\}d\phi .
 \tag{FH1}
\]

The parameters \(g,\beta\) are fixed while the observation scale grows.
In particular, one may take \(\beta=\beta_c(g)\). No critical exponent
or critical field-variance bound is assumed.

Let \(\nu_{\beta,g}\) be the actual sign marginal, and set

\[
 s_x=\operatorname{sign}\phi_x,\qquad
 m_x(s)=\mathbb E[\phi_x\mid s],\qquad
 t=(8g)^{-1/2},\qquad
 \xi_x=(\phi_x-m_x(s))/t .
 \tag{FH2}
\]

Write \(\Sigma_{xy}(s)=\mathbb E[\xi_x\xi_y\mid s]\), and define

\[
 q(s)=\sum_{z\in\mathbb Z^3}\Sigma_{0z}(s),\qquad
 d_{g,\beta}=\mathbb E_{\nu_{\beta,g}}q(s).
 \tag{FH3}
\]

The series is absolutely convergent, and, uniformly for the indicated
bounded parameter range and all sufficiently large \(g\),

\[
 0<1-C/g\le q(s),d_{g,\beta}\le1+C/g.
 \tag{FH4}
\]

For \(f\in{\cal S}(\mathbb R^3)\), let

\[
 {\cal N}_a(f)=a^{3/2}\sum_x f(ax)\xi_x.
 \tag{FH5}
\]

**Fixed-hardening noise theorem.** As all real \(a\downarrow0\),

\[
 \boxed{{\cal N}_a\ \Longrightarrow\
                  \sqrt{d_{g,\beta}}\,{\cal W},}
 \tag{FH6}
\]

as a full random tempered distribution, with every fixed mixed Schwartz
moment. Here \({\cal W}\) is spatial white noise of unit intensity.
The conditional probability laws given the signs converge to that same
deterministic Gaussian law in \(L^1(\nu_{\beta,g})\) in a bounded-Lipschitz
metric on the negative oscillator space \(\mathscr H_{-5}\) used in CN32.

Thus no random conditional covariance normalization is needed. For every
uniformly bounded sign-measurable \(H_a\), every bounded Lipschitz \(F\)
on that Hilbert space, and every fixed list of Schwartz functions,

\[
 \begin{aligned}
 \mathbb E[H_a F({\cal N}_a)]
   &-\mathbb EH_a\,\mathbb EF(\sqrt{d_{g,\beta}}{\cal W})
                       \longrightarrow0,\\
 \mathbb E[H_a\prod_{j=1}^k{\cal N}_a(f_j)]
   &-\mathbb EH_a\,
       \mathbb E\prod_{j=1}^k
             \sqrt{d_{g,\beta}}{\cal W}(f_j)
                       \longrightarrow0 .
 \end{aligned}
 \tag{FH7}
\]

These assertions give independence from every existing limiting
sign-measurable observable family. They do not assert existence of such
a retained-field limit.

The convergence of conditional laws here is averaged over the actual
free sign state; it is not uniform over all deterministic sign records.
The earlier simultaneous-hardening theorem CN28 had that stronger
uniformity because \(g(a)\to\infty\) forced every covariance correction
to zero directly.

## 2. The precise published input: mixing of even observables

Gunaratnam--Panagiotis--Panis--Severo [GPPS], Proposition 2.10, proves that
the infinite-volume quartic free state is mixing under translations
when both observables are local, even, and square integrable. In the
present notation, for such \(F,G\),

\[
 \operatorname{Cov}_{\mu_{\beta,g}}
                   (F,G\circ\tau_z)\longrightarrow0
                              \qquad(|z|\to\infty).
 \tag{FH8}
\]

This statement holds for the free state throughout the parameter
range; critical uniqueness is not needed for this application.
The word even means invariance under simultaneous sign reversal of
the whole field. Bounded local even functions of the signs satisfy
these hypotheses after composition with \(\phi\mapsto\operatorname{sign}\phi\).

All conditional covariance entries are even:
\(\Sigma_{xy}(-s)=\Sigma_{xy}(s)\). This follows because reflection of
the conditional amplitude law takes \(\phi-m(s)\) to its negative.
The complete amplitude expansion also gives translation covariance.
Fix one positive spatial weight \(\lambda\), for example \(\lambda=1\),
and take \(g_0=g_0(B,\lambda)\) large enough for that weight. Then

\[
 \sum_z e^{\lambda|z|_1}
              \sup_s|\Sigma_{0z}(s)-\delta_{0z}|\le C_\lambda/g.
 \tag{FH9}
\]

For clarity, FH9 is the spatially weighted version of CN15. A second
source derivative of a remainder interaction vanishes unless both
indices lie in its connected support \(S\). Then
\(|z|_1\le |S|-1\); the factor \(|S|e^{\lambda|S|}\) is absorbed in the
arbitrarily chosen support exponent of CN3.

The same support argument makes \(q(s)\) bounded and quasilocal, with
uniformly exponentially small error when its connected-support series
is truncated to a large ball. Each truncated function can be chosen
even; alternatively average it with its global sign reflection.
Apply FH8 to these bounded local approximants and then let the
truncation radius grow. This proves

\[
 \Gamma_q(z):=
 \operatorname{Cov}_{\nu_{\beta,g}}(q,q\circ\tau_z)
                    \longrightarrow0\quad(|z|\to\infty).
 \tag{FH10}
\]

Define the qualitative mixing modulus

\[
 \omega_{g,\beta}(L)=
              \sup_{|z|_\infty>L}|\Gamma_q(z)|\longrightarrow0.
 \tag{FH11}
\]

Also \(\|q-d_{g,\beta}\|_\infty\le C/g\), so
\(\omega_{g,\beta}(L)\le C/g^2\). No rate for its decay, and no uniform
decay as \(g,\beta\) vary, is inferred from the published mixing theorem.

## 3. Weighted covariance self-averaging

The conditional covariance of FH5 is

\[
 Q_a(f,h;s)
 =a^3\sum_{x,z}f(ax)h(a(x+z))\Sigma_{0z}(\tau_xs).
 \tag{FH12}
\]

Using FH9 and a discrete translation estimate for Schwartz functions,

\[
 \sup_s\left|
 Q_a(f,h;s)-a^3\sum_x f(ax)h(ax)q(\tau_xs)\right|
                                  \le C_{f,h}a/g .
 \tag{FH13}
\]

Here is the estimate behind this replacement. The sampled
\(\ell^2\) norm of \(h(a(\cdot+z))-h(a\cdot)\), multiplied by \(a^{3/2}\),
is at most \(C_h a|z|_1\). Telescope one lattice step at a time;
for one step, integrate the derivative of \(h\) along the segment
and use the sampling estimate CN30, uniformly in the translated grid.
Cauchy--Schwarz in \(x\), followed by the exponentially weighted sum in
FH9, proves FH13. The \(z=0\) term makes no error.

For \(H\in{\cal S}\), put

\[
 Z_a(H)=a^3\sum_xH(ax)[q(\tau_xs)-d_{g,\beta}].
\]

Expanding its squared \(L^2(\nu_{\beta,g})\) norm and splitting the
displacement \(y-x\) at radius \(L\ge1\) gives

\[
 \boxed{
 \|Z_a(H)\|_2^2
 \le C_H\left[g^{-2}(aL)^3+\omega_{g,\beta}(L)\right].}
 \tag{FH14}
\]

For \(|y-x|_\infty\le L\), use
\(|\Gamma_q(y-x)|\le C/g^2\) and Cauchy--Schwarz in the sampled weights:
each displacement costs at most \(C_Ha^{-3}\), there are \(O(L^3)\)
displacements, and the prefactor is \(a^6\). For the remaining
displacements use FH11 and
\(a^3\sum_x|H(ax)|\le C_H\).
This proves FH14 for signed and complex \(H\) as well.

Taking, for example, \(L=a^{-1/2}\) proves \(Z_a(H)\to0\) in \(L^2\).
Combining FH13, FH14, and the Schwartz Riemann-sum limit gives

\[
 \boxed{
 Q_a(f,h;\cdot)\longrightarrow
                 d_{g,\beta}\int_{\mathbb R^3}fh
             \quad\hbox{in }L^2(\nu_{\beta,g}).}
 \tag{FH15}
\]

All these covariances are uniformly bounded for fixed \(f,h\), by CN15
and their sampled \(\ell^2\) norms. Thus FH15 also holds in every fixed
finite \(L^p(\nu_{\beta,g})\).

The role of even mixing is now exact: it pays for the random conditional
covariance, not for correlations of the retained odd critical field.

## 4. Conditional laws, full-field tightness, and the intensity

For \(w^f_{a,x}=a^{3/2}f(ax)\), CN4 and CN17 give, uniformly over signs,
a conditional cumulant of order three bounded by \(C_{f,g}a^{3/2}\)
and order \(k\ge4\) bounded by \(C_{k,f,g}a^{3(k-2)/2}\).
For every fixed linear combination of test functions the conditional
log characteristic function is consequently

\[
 -\tfrac12 Q_a(f,f;s)+o(1),
 \tag{FH16}
\]

where the final error is uniform in \(s\).
FH15 makes the first term converge in \(L^2(\nu_{\beta,g})\) to its
deterministic value. This proves conditional finite-dimensional
characteristic-function convergence in \(L^1\) and \(L^2\).

The conditional moment--cumulant formula gives more: every conditional
mixed Schwartz moment converges in \(L^1(\nu_{\beta,g})\) to the
corresponding Gaussian Wick moment. The pair covariances converge by
FH15 and remain bounded; every partition with a larger block has a
uniformly vanishing factor. This also proves the moment part of FH7.

For full fields, CN32 supplies

\[
 \sup_{0<a\le1,\,s}
       \mathbb E_s\|{\cal N}_a\|_{\mathscr H_{-4}}^2<\infty.
 \tag{FH17}
\]

Recall that \(\mathscr H_{-p}\) has squared norm
\(\sum_n\lambda_n^{-2p}|T(e_n)|^2\), where \(e_n\) are Hermite functions
and \(\lambda_n=4+2|n|\). The embedding
\(\mathscr H_{-4}\hookrightarrow\mathscr H_{-5}\) is compact, with
a projection-tail bound of the reciprocal first omitted eigenvalue.
Thus conditional laws are uniformly tight, even before averaging.

Here is a precise way to combine this with the averaged covariance
limit. Project to finitely many Hermite coordinates. Their uniform
second moments control tails outside a fixed compact set. On that
compact set, a finite approximation to the bounded-Lipschitz class
reduces convergence of the conditional laws in mean to finitely many
characteristic functions; trigonometric polynomial approximation
provides the reduction. FH16 gives each required \(L^1\) convergence.
Finally the uniform projection tails from FH17 pass the statement to
\(\mathscr H_{-5}\). Hence the expected bounded-Lipschitz distance
between the conditional law and the deterministic white-noise law
tends to zero. This proves FH6 and the first line of FH7.

The intensity has an explicit hardening tangent. CN39 yields, in
absolute row norm,

\[
 \Sigma_{0z}(s)
 =\delta_{0z}
   +\frac1{8g}\left[
       \left(\frac{15}{2}-3b_0(s)\right)\delta_{0z}
       +\beta\mathbf1_{\{|z|_1=1\}}\right]
       +O_{\rm row}(g^{-3/2}),
 \qquad b_0=\beta\sum_{|e|_1=1}s_0s_e .
\]

Let \(r_{g,\beta}=\mathbb E_{\nu_{\beta,g}}s_0s_{e_1}\), which is
independent of the chosen coordinate neighbor by cubic symmetry.
Summation and expectation give

\[
 \boxed{
 d_{g,\beta}
 =1+\frac{\,15/2+6\beta-18\beta r_{g,\beta}\,}{8g}
                             +O_B(g^{-3/2}).}
 \tag{FH18}
\]

For the unscaled residual \(\phi_x-m_x(s)\), its white-noise intensity
under \(a^{3/2}\) smearing is \(d_{g,\beta}/(8g)\).
The exact constant is FH3; FH18 is only its displayed asymptotic
expansion. In particular \(d_{g,\beta}\to1\) as \(g\to\infty\).

The resulting scalar fourth-defect estimate makes the earlier mixture
term explicit. For a fixed nonzero real Schwartz \(f\), the variance of
\({\cal N}_a(f)\) stays bounded below for small \(a\). CN25, FH13,
and FH14 imply, for \(L\ge1\),

\[
 |{\cal B}({\cal N}_a(f))|
 \le C_f\left[
    g^{-1}a^3+g^{-2}a^2
       +g^{-2}(aL)^3+\omega_{g,\beta}(L)\right],
 \tag{FH19}
\]

after increasing the fixed-parameter constant if needed.
The first term bounds the conditional fourth cumulant; the remaining
terms bound the variance of the conditional covariance.
With \(L=a^{-1/2}\), FH19 tends to zero at fixed \(g\).
It is not a numerical critical mixing rate.

## 5. What this settles at fixed \(g\), and what it does not

The covariance-mixture obstruction in CN25 is now removed for the
homogeneous **free** quartic state. At a fixed large \(g\), its centered
conditional amplitude residual has deterministic white-noise behavior,
and that white noise is asymptotically independent of retained sign
information. This conclusion uses the published even-mixing theorem,
not an assumed mixing exponent or summable critical spin covariance.

At the required critical normalization, CN35 still applies:

\[
 c\,a^{3-\Delta}\sum_x
              (\phi_x-m_x(s))\delta_{ax}\longrightarrow0
         \quad\hbox{in }L^2(\mathscr H_{-4}),
                 \qquad \Delta<3/2.
 \tag{FH20}
\]

The newly identified white-noise intensity does not alter this
vanishing statement. It locates precisely the smaller fluctuation
scale that was discarded.

No uniformity of \(\omega_{g,\beta}\) across varying parameters has
been proved. Thus the fixed-parameter argument above is not silently
used as a uniform theorem along an arbitrary parameter-changing
critical family. The separate simultaneous-hardening theorem CN28
already treats \(g(a)\to\infty\) without such a mixing input.

The remaining mean-to-sign question is whether there exists a fixed
number \(A_{g,\beta}\), appropriate to the actual critical state, such
that \(m_x(s)-A_{g,\beta}s_x\) is negligible at the critical field scale.
The established relative \(O(g^{-2})\) remainder after first-order
matching does not force that remainder to vanish when \(g\) is fixed.
The following exact identities give a legitimate null class and a
concrete obstruction to an incorrect shortcut.

## 6. Exact heatbath null observables

Let \(\nu\) be the actual soft-spin sign law, in finite free volume or
its infinite-volume free limit, and define

\[
 q_x^{\rm hb}(s_{\ne x})
       =\mathbb E_\nu[s_x\mid s_{\ne x}],\qquad
 \eta_x=s_x-q_x^{\rm hb}.
 \tag{FH21}
\]

For every bounded function \(F\) of all signs except \(s_x\),

\[
 \mathbb E_\nu[\eta_xF]=0.
 \tag{FH22}
\]

If \(D_xF=\tfrac12[F(s_x=+1)-F(s_x=-1)]\), the two-state conditional
expectation gives, for \(x\ne y\),

\[
 \operatorname{Cov}_\nu(\eta_x,\eta_y)
       =-\mathbb E_\nu[(1-(q_x^{\rm hb})^2)D_xq_y^{\rm hb}].
 \tag{FH23}
\]

Indeed the \(s_y\) term is measurable without \(s_x\), and
\(\mathbb E[(s_x-q_x^{\rm hb})F\mid s_{\ne x}]
=(1-(q_x^{\rm hb})^2)D_xF\).

The complete effective sign interaction is the nearest-neighbor
action plus \(\Psi_{g,S}\), with
\(\sup_x\sum_{S\ni x}e^{\kappa|S|}\|\Psi_{g,S}\|_\infty\le C/g\).
Its exact one-site mean is the hyperbolic tangent of the local
half-log odds. The half-oscillation of this mean in \(s_x\) is at most

\[
 \delta_x q_y^{\rm hb}
 \le J_{xy}\mathbf1_{\{xy\in E\}}
                    +\sum_{S\ni x,y}\|\Psi_{g,S}\|_\infty.
 \tag{FH24}
\]

The hyperbolic tangent is 1-Lipschitz. For each interaction term the
mixed sign difference defining the half-log odds has absolute value
at most its supremum norm, proving FH24. Summing FH23 and adding the
diagonal \(\mathbb E\eta_x^2\le1\) yields

\[
 \sup_x\sum_y|\operatorname{Cov}(\eta_x,\eta_y)|
                             \le1+DB+C/g.
 \tag{FH25}
\]

Consequently, for every real finitely supported \(w\),

\[
 \boxed{\mathbb E\left(\sum_xw_x\eta_x\right)^2
                  \le(1+DB+C/g)\|w\|_2^2.}
 \tag{FH26}
\]

There is no critical variance premise. The same sampling/Hermite
argument as CN30--CN32 shows that the target-scaled heatbath residual
vanishes in \(L^2(\mathscr H_{-4})\) for every \(\Delta<3/2\).
Thus the sign field and its exact heatbath conditional mean represent
the same possible weak critical fields.

There is an analogous exact statement for the amplitude conditional
mean itself. Put

\[
 B_x(s_{\ne x})=\tfrac12[m_x(s_x=+1)-m_x(s_x=-1)],\qquad
 \bar m_x(s_{\ne x})=\mathbb E_\nu[m_x(s)\mid s_{\ne x}].
\]

Then

\[
 m_x-\bar m_x=B_x\eta_x,\qquad
 \bar m_x=\mathbb E[\phi_x\mid s_{\ne x}].
 \tag{FH27}
\]

From the exact source expansion,
\(B_x=1-3/(16g)+O(g^{-2})\), and the complete remainder's
sign-oscillation bound gives
\(\sup_x\sum_y\delta_xB_y\le C/g^2\).
For \(x\ne y\), condition on all signs except \(s_x\) in
\(\mathbb E[B_x\eta_xB_y\eta_y]\). Its absolute value is at most

\[
 \|B_x\|_\infty
       \left(2\delta_xB_y+\|B_y\|_\infty\delta_xq_y^{\rm hb}\right).
\]

Together with the diagonal bound and FH24, this gives an absolute
covariance row bound \(C(D,B)\) for \(B_x\eta_x\). Therefore
\(m_x-\bar m_x\) also vanishes after target scaling in
\(L^2(\mathscr H_{-4})\). This removes the observable's dependence
on its own retained sign through an exact contact identity. It does
not linearize the remaining dependence on neighboring signs.

## 7. Higher odd Walsh degree does not remove the critical spin component

The following diagnostic is in the **exact target nearest-neighbor
Ising model**, so it does not require importing a different universality
class. Let its zero-field free critical state have inverse temperature
\(\beta_I\). Its heatbath mean is exactly

\[
 q_x^I=\tanh\left(\beta_I\sum_{|e|_1=1}s_{x+e}\right).
 \tag{FH28}
\]

The corresponding \(\eta_x^I=s_x-q_x^I\) has zero covariance with
\(\eta_y^I\) whenever \(|x-y|_1>1\), by FH22: \(\eta_y^I\) then depends
on no \(s_x\). Its variance is at most one, and Cauchy--Schwarz bounds
each of the six remaining off-diagonal entries by one. Hence

\[
 \mathbb E\left(\sum_xw_x\eta_x^I\right)^2
                                      \le7\|w\|_2^2.
 \tag{FH29}
\]

Expand the function
\(\tanh(\beta\sum_{i=1}^6\varepsilon_i)\) in its Walsh basis on six
independent reference signs. By oddness and permutation symmetry,

\[
 q_x^\beta=\frac{L(\beta)}6\sum_{|e|_1=1}s_{x+e}+H_x^\beta(s),
 \tag{FH30}
\]

where \(H_x^\beta\) is exactly the sum of the degree-three and
degree-five Walsh monomials. There is no linear Walsh term in \(H_x^\beta\).
If \(T=\sum_{i=1}^6\varepsilon_i\), its linear coefficient sum is

\[
 \begin{aligned}
 L(\beta)
  &=\mathbb E_{\rm independent}[T\tanh(\beta T)]\\
  &=\frac3{16}\tanh(6\beta)
       +\frac34\tanh(4\beta)
       +\frac{15}{16}\tanh(2\beta).
 \end{aligned}
 \tag{FH31}
\]

The expectation here only computes a finite algebraic expansion; it is
not an expectation under the critical Gibbs law.

Its coefficient is separated from one at the actual critical point.
The elementary high-temperature path estimate gives

\[
 \chi_I(\beta)\le
       1+\frac{6\tanh\beta}{1-5\tanh\beta}
                         \quad(5\tanh\beta<1).
 \tag{FH32}
\]

To see this directly, expand the finite Ising graph in edge variables
\(\tanh\beta\). An odd subgraph with sources \(0,x\) contains a
self-avoiding path between them. Remove a deterministic such path;
the remaining even-subgraph weight is bounded by the full even
partition sum. This gives the two-point upper bound by the sum of
path weights. There are at most \(6\cdot5^{n-1}\) paths of length
\(n\ge1\) starting at zero. Sum their weights and pass free volumes
to obtain FH32. The susceptibility characterization of \(\beta_I\)
then implies \(\beta_I\ge\operatorname{arctanh}(1/5)\).

The function \(L\) is strictly increasing for \(\beta\ge0\), since
its derivative is \(\mathbb E[T^2\operatorname{sech}^2(\beta T)]>0\).
At this explicit lower bound,

\[
 \tanh(2\beta)=\frac5{13},\quad
 \tanh(4\beta)=\frac{65}{97},\quad
 \tanh(6\beta)=\frac{665}{793},
\]

and therefore

\[
 \boxed{
 L(\beta_I)\ge
 L(\operatorname{arctanh}(1/5))
    =\frac{627915}{615368}
    =1+\frac{12547}{615368}>1.}
 \tag{FH33}
\]

Now define, with any fixed \(c>0\) and target trial
\(\Delta\in(1/2,1)\),
\(\Phi_a(F;f)=c a^{3-\Delta}\sum_x f(ax)F_x\).
By FH29,

\[
 \|\Phi_a(q^I-s;f)\|_2
                         \le C_f a^{3/2-\Delta}.
 \tag{FH34}
\]

Also, since opposite nearest-neighbor shifts pair to a second
difference,

\[
 \left|\Phi_a\left(\frac16\sum_{|e|_1=1}s_{\cdot+e}-s;f\right)\right|
                         \le C_f a^{2-\Delta}
 \tag{FH35}
\]

deterministically. Summation by parts moves the shifts onto \(f\);
the sampled absolute second-difference sum is \(O_f(a^{-1})\),
which gives FH35 after multiplication by \(a^{3-\Delta}\).

Combining FH30 and FH34--FH35 proves

\[
 \boxed{
 \left\|\Phi_a(H^{\beta_I};f)
      -(1-L(\beta_I))\Phi_a(s;f)\right\|_2
                  \longrightarrow0.}
 \tag{FH36}
\]

The coefficient \(1-L(\beta_I)\) is nonzero by FH33.
Thus, **if a nonzero critical spin-field limit exists**, the complete
Walsh degree-at-least-three part \(H^{\beta_I}\) has that same field
limit multiplied by a nonzero constant. No existence of the limit
was used to prove the approximation FH36 itself.

This is a precise obstruction to inferring irrelevance from microscopic
polynomial degree or from deleting the linear Walsh coefficients.
The higher odd local functions already contain a critical spin
component in the actual target model. A proposed scalar matching of
\(m_x(s)\) must identify that component in the critical law or in a
valid observable quotient; its independent-sign Walsh linear part
alone cannot do so.

## Sources and continuation

- [GPPS] T. Gunaratnam, C. Panagiotis, R. Panis, F. Severo,
  *Random tangled currents for \(\varphi^4\): translation invariant
  Gibbs measures and continuity of the phase transition*,
  [arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  **Proposition 2.10**. Its mixing of local even observables is the
  new published input; Sections 2--4 prove the passage to conditional
  covariance homogenization. No quantitative mixing rate is imported.
- [conditional-noise-transfer.md](conditional-noise-transfer.md):
  CN3, CN4, CN15--CN17, CN30--CN32, and CN39 supply the complete local
  conditional cumulants, covariance expansion, sampling, and Hilbert
  tightness estimates.
- [local-effective-action.md](local-effective-action.md) and
  [source-matching.md](source-matching.md): the exact effective
  sign specification and local conditional mean, used in FH24--FH27.
- [quartic-transfer.md](quartic-transfer.md) and
  [boundary-observable-transfer.md](boundary-observable-transfer.md):
  the preceding relative source estimates, whose \(O(g^{-2})\)
  remainder is not claimed to vanish at fixed \(g\).
- H. Duminil-Copin, R. Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  equation (1.3), for the susceptibility characterization of the
  critical parameter used with FH32. The path estimate and the
  heatbath/Walsh calculations are derived above.

The fixed-\(g\) residual problem is now separated from the remaining
odd-observable problem. The most useful next step would identify the
critical spin projection of the actual nonlinear conditional mean
modulo the exact null fields, or construct its infrared limit directly.
Neither even covariance mixing nor the Gaussian residual theorem
supplies that odd critical response.

## Sixth-batch continuation: finite conditional-predictor certificates

[observable-projection-energy.md](observable-projection-energy.md)
turns the remaining actual-law observable problem into finite block
predictor and Poisson-energy tests. A radius-\(r\) block heatbath score
has an \(O(r^3)\) covariance-row cost without a critical mixing
assumption. Vanishing conditional-predictor certificates select their
scalar coefficient and imply full-field/all-moment equivalence; their
convergence for the nonlinear quartic mean remains unproved.

The new
[reflection-positive-pair-family.md](reflection-positive-pair-family.md)
has an exact fixed-strength physical/latent-Ising conversion through a
linear resolvent and independent Gaussian noise. Its latent label is
not the sitewise sign of the auxiliary Gaussian field, and that proxy
identity does not settle the actual quartic odd-observable problem.
