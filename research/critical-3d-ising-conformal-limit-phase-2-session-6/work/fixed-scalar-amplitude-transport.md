# Fixed cluster-mark means and the hard-endpoint amplitude

Date: 2026-10-29, America/Los_Angeles. Twelfth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
Publication refresh: fc79a57bdfffa2f19744fa361ed6b80da2e63ecf.
The research lead read the root guide and complete unit entry.
Other units remain read-only. These are author derivations from
the stated current-limit and complete-mark inputs, without
independent review, formal certification, or a priority claim.

## 1. What the newly available endpoint theorem now pays

Session 8's current-limit identification theorem [CI] proves,
for every fixed positive quartic hardness \(g\), a unique local
one-current limit and a product limit at two remote endpoints.
It also proves fixed physical/own-sign scalar matching.
Those are adopted results, with their source-splitting proof
and model scope recorded in Section 10 below.

The new consequences here are broader than matching one
physical observable.

1. Every bounded local FK bond mark, and every uniform limit
   of such marks, has one fixed mean under the actual plain
   connection limit. Its empirical mean on the cluster
   sampled with squared source-mass bias concentrates at
   that constant.
2. This holds for every deterministic nonnegative summable
   source sequence whose effective sign susceptibility
   diverges. No profile smoothness or source-gradient bound
   is needed for this concentration theorem.
3. In particular the entire degree histogram, its quadratic
   statistic, and every complete bounded quasilocal amplitude
   mark have fixed limits. The cluster-versus-ambient
   contrast retained in CMC converges to the difference of
   two specified means; that difference need not be zero.
4. The complete quadratic representative of session 7 gives
   an actual second-order formula for the fixed physical/sign
   amplitude, retaining the selected mean of \(k_0^2\).
   Uniform complete-mark bounds then give
   \[
    c_g=1+\frac{6\beta_c^I-3/2}{8g}+O(g^{-2}).
    \tag{FA1}
   \]
   Equivalently \(c(0)=1\), \(c(\tau)=c_{1/\tau}\) is right
   differentiable at \(\tau=0\), even though a right derivative
   of the critical curve is not an adopted conclusion.
5. The publication-refresh compact theorem [CQ] makes the
   bond endpoint means continuous and the empirical
   concentration uniform through \(g=\infty\). In particular
   the quadratic-degree mean tends to its ordinary-Ising
   connection-endpoint value. This selects the second
   amplitude coefficient after retaining the actual
   \(\beta_g\) in the first-order term.

The exact fixed-\(g\) scalar and first hard-endpoint coefficient
are paid. The new compact input also pays uniform
physical/own-sign matching along arbitrary changing-\(g\)
sequences bounded away from zero. The full second amplitude
coefficient when expanded about \(\beta_c^I\) still requires
the first critical-coupling shift. Comparison of distinct
macroscopic field laws remains separate.

## 2. Actual laws and the endpoint input

Use the critical nearest-neighbor quartic free state
\[
 d\mu_g(\phi)\ \propto\
 \exp\left\{\beta_g\sum_{\langle xy\rangle}\phi_x\phi_y
              -g\sum_x(\phi_x^2-1)^2\right\}\,d\phi,
 \qquad \beta_g=\beta_c(g),\qquad \phi_x=r_xs_x .
 \tag{FA2}
\]
Write \(\widehat\mu_g\) for the actual joint Edwards--Sokal
law, and \(\mathbb P_g\) for its bond marginal. Expectations
\(E_g\) use this joint law or the appropriate marginal.
Conditional on \(\phi\), the bonds are independent, with
opening probability
\[
       p_{xy}(\phi)=
       (1-e^{-2\beta_g r_xr_y})\mathbf1_{\{s_x=s_y\}}.
 \tag{FA3}
\]
Conditional on bonds, the cluster colors are independent fair
signs. Write
\[
       G_g(z)=E_g\phi_0\phi_z,\qquad
       H_g(z)=E_gs_0s_z=\mathbb P_g(0\leftrightarrow z).
 \tag{FA4}
\]
The signs are those of this same quartic field.

For any bounded measurable local odd physical observable \(O\),
CI18--CI23 construct a linear endpoint functional \(\ell_g(O)\).
They prove, uniformly as \(y\) recedes in every direction,
\[
 \frac{E_g[O_0\phi_y]}{G_g(y)}\longrightarrow\ell_g(O),
 \qquad
 \frac{E_g[O_0P_y]}{G_g(y)}
                         \longrightarrow\ell_g(O)\ell_g(P)
 \tag{FA5}
\]
for any two fixed local odd observables in its subquartic
envelope class. Bounded observables are in that class.
In particular
\[
 \ell_g(\phi_0)=1,\qquad
 \ell_g(s_0)=:\ell_{s,g}>0,\qquad
 H_g(y)/G_g(y)\longrightarrow\ell_{s,g}^2 .
 \tag{FA6}
\]
The established scalar is \(c_g=\ell_{s,g}^{-1}\).
Sections 2--8 use only this fixed-\(g\) input. Section 9
records the added compact uniformity from the publication
refresh.

The connection law needed below is explicitly
\[
  \nu_g^{0y}(d\omega)=
       \frac{\mathbf1_{\{0\leftrightarrow y\}}}{H_g(y)}
                                  \mathbb P_g(d\omega).
 \tag{FA7}
\]
It is different from the physical source law, which retains
the amplitude factor \(r_0r_y\) and normalizer \(G_g(y)\).
The next step pays this difference using physical insertions,
rather than suppressing that factor.

## 3. From physical odd insertions to every local bond mark

Let \(F\) be a real bounded function of finitely many bonds
near the origin. Include the origin and the endpoints of those
bonds in a finite vertex window \(W\). Define
\[
       \mathcal K_gF(\phi_W)
                   :=E_g[F(\omega)\mid\phi],\qquad
       O_F(\phi_W):=s_0\,\mathcal K_gF(\phi_W).
 \tag{FA8}
\]
The conditional expectation is a finite Bernoulli integral
using exactly (FA3). Thus it depends only on \(W\), is bounded
by \(\|F\|_\infty\), and is invariant under simultaneous sign
reversal of \(\phi_W\). Consequently \(O_F\) is a bounded
local odd physical observable to which (FA5) applies.

Translate a second local bond mark \(J\) to \(y\), with its
bond support disjoint from that of \(F\). Conditional bond
independence and then conditional cluster coloring give
the exact identities
\[
 \begin{split}
 E_g[O_F(\phi)s_y]
   &=E_g[s_0s_yF(\omega)]
     =E_{\mathbb P_g}[\mathbf1_{\{0\leftrightarrow y\}}F],\\
 E_g[O_F(\phi)O_{J,y}(\phi)]
   &=E_g[s_0s_yF(\omega)J(\tau_y\omega)]\\
   &=E_{\mathbb P_g}[
           \mathbf1_{\{0\leftrightarrow y\}}
                           F(\omega)J(\tau_y\omega)] .
 \end{split}
 \tag{FA9}
\]
Here \(\tau_y\) re-roots the bond configuration at \(y\).
The first identity holds whenever the translated sign lies
outside the fixed physical support; the limiting use always
has this property.

Apply (FA5) and divide by the actual ratio in (FA6). It follows
that
\[
 \boxed{\quad
 \begin{split}
 \nu_g^{0y}(F)&\longrightarrow
        \alpha_g(F):=\frac{\ell_g(O_F)}{\ell_{s,g}},\\
 \nu_g^{0y}(F\,J\circ\tau_y)&\longrightarrow
                              \alpha_g(F)\alpha_g(J).
 \end{split}\quad}
 \tag{FA10}
\]
These are uniform directional limits. In particular the
plain-connection law has a product local limit at its two
endpoints. This conclusion uses the physical-to-sign
conversion in (FA9)--(FA10); it is not an assertion that
physical and plain source biases are identical.

The functional \(\alpha_g\) is linear, positive, satisfies
\(\alpha_g(1)=1\), and has
\(|\alpha_g(F)|\le\|F\|_\infty\), because each expectation
before the limit in (FA10) has these properties.
The finite-dimensional bond laws are consistent.
They determine a probability measure \(\nu_g^\star\) on
\(\{0,1\}^{E(\mathbb Z^3)}\), with
\[
                      \alpha_g(F)=\nu_g^\star(F).
 \tag{FA11}
\]
Convergence on any fixed finite edge window, and on any
pair of fixed endpoint windows, is in total variation:
each of those spaces has finitely many atoms, and (FA10)
applies to every atom indicator.

The origin belongs to an infinite component under
\(\nu_g^\star\). For each fixed \(L\), the local event
\(0\leftrightarrow\partial B_L\) has probability one under
\(\nu_g^{0y}\) once \(y\notin B_L\), and hence under the
local limit. Intersect over \(L\) and use local finiteness
of the lattice. In particular its open degree is never zero.
This construction concerns the actual plain connection
limit, not the unweighted critical FK measure.

Every bounded quasilocal \(F\), meaning a uniform limit
of bounded cylinder functions, has the same conclusions.
If \(\|F-F^{[L]}\|_\infty\to0\), expectation differences
under every probability law are bounded by that norm.
Take the endpoint limit for a fixed cylinder approximation
and then let its support grow. For products, use the
corresponding elementary uniform product estimate.
Thus (FA10) applies to the complete bounded quasilocal
marks below, retaining all their hardening orders.

## 4. Empirical concentration for every source with divergent susceptibility

Let \(w=(w_x)\) be a nonzero deterministic nonnegative
summable source. Define
\[
 S_w=\sum_xw_xs_x,\quad V_w=E_gS_w^2,\quad
 \chi_w=V_w/\|w\|_2^2,\quad
 M_C=\sum_{x\in C}w_x .
 \tag{FA12}
\]
Use exactly the squared-source-mass cluster law
\[
 \mathbb Q_w(d\omega,C)=
                 \frac{M_C^2}{V_w}\mathbb P_g(d\omega),
 \qquad
 \eta_{C,w}(F)=\frac1{M_C}
                     \sum_{x\in C}w_xF(\tau_x\omega).
 \tag{FA13}
\]
The displayed expression for \(\mathbb Q_w\) includes
summation over clusters. Clusters of zero source mass
receive zero probability.

For a bounded quasilocal \(F\), put \(a=\alpha_g(F)\).
Conditional coloring gives the exact identity
\[
 \boxed{\quad
 E_{\mathbb Q_w}|\eta_{C,w}(F)-a|^2
     =\frac1{V_w}
        E_g\left|\sum_xw_xs_x[F(\tau_x\omega)-a]\right|^2 .
 \quad}
 \tag{FA14}
\]
Expand the right side by displacement. Translation invariance
and (FA7) give
\[
 \frac1{V_w}\sum_zH_g(z)
       \left(\sum_xw_xw_{x+z}\right)d_{g,F}(z),
 \qquad
 d_{g,F}(z):=
       \nu_g^{0z}[(F-a)(F\circ\tau_z-a)].
 \tag{FA15}
\]
All sums are absolutely convergent for fixed summable \(w\).
Equation (FA10) implies \(d_{g,F}(z)\to0\) uniformly at
large displacements, and
\(|d_{g,F}(z)|\le4\|F\|_\infty^2\).

Let
\[
 h_g(L)=\sum_{|z|_\infty\le L}H_g(z),\qquad
 \delta_{g,F}(L)=\sup_{|z|_\infty>L}|d_{g,F}(z)|
                               \longrightarrow0 .
 \tag{FA16}
\]
Use
\(\sum_xw_xw_{x+z}\le\|w\|_2^2\) in the near part of
(FA15), and the exact total variance in its far part.
This proves the finite estimate
\[
 \boxed{\quad
 E_{\mathbb Q_w}|\eta_{C,w}(F)-\alpha_g(F)|^2
 \le
 4\|F\|_\infty^2\frac{h_g(L)}{\chi_w}
                      +\delta_{g,F}(L),\qquad L\ge0 .
 \quad}
 \tag{FA17}
\]
The left side is nonnegative, but no sign of each individual
\(d_{g,F}(z)\) is assumed in this estimate.

For any deterministic source sequence \(w_R\) with
\(\chi_{w_R}\to\infty\), take first \(R\to\infty\) and
then \(L\to\infty\). One obtains
\[
 \boxed{\quad
 \eta_{C,w_R}(F)\longrightarrow\alpha_g(F)
             \quad\hbox{in }L^p(\mathbb Q_{w_R})
                    \quad\text{for every fixed }p<\infty .
 \quad}
 \tag{FA18}
\]
The extension from \(L^2\) uses the deterministic bound
\(|\eta_{C,w}(F)-\alpha_g(F)|\le2\|F\|_\infty\).
The conclusion is simultaneous for any fixed finite
collection of marks. Smoothness, bounded logarithmic
gradient, and a prescribed source shape were not used.

The result also identifies the entire unmarked empirical
bond law. Set
\[
       \mathcal E_{C,w}
          =\frac1{M_C}\sum_{x\in C}w_x\delta_{\tau_x\omega}.
 \tag{FA19}
\]
Enumerate the indicators \(F_j\) of all finite bond cylinders
and metrize weak convergence by a bounded series
\(\sum_j2^{-j}|\lambda(F_j)-\lambda'(F_j)|\).
Equation (FA18), finite truncation of that series, and its
uniform tail bound show
\[
                    \mathcal E_{C,w_R}
                         \longrightarrow\nu_g^\star
                       \quad\hbox{in probability}.
 \tag{FA20}
\]
Thus there is a deterministic empirical limit for the
unmarked bond environment. This statement does not assert
continuity of marks that ask whether two nearby vertices
join the selected cluster through arbitrarily distant paths.
Those membership labels need a separate approximation.

## 5. Whole marked fields and the former selection contrast

The concentration statement has a common-field version.
For a bounded mark \(F\), conditional coloring gives
\[
 E_g\left|\sum_xu_xs_xF(\tau_x\omega)\right|^{2m}
 \le \|F\|_\infty^{2m}
                  E_g\left|\sum_x|u_x|s_x\right|^{2m}.
 \tag{FA21}
\]
Indeed every even Rademacher moment is a sum of nonnegative
terms in the even powers of its cluster coefficients;
take absolute values in those coefficients and then use
\(|\sum_{x\in C}u_xF_x|\le\|F\|_\infty\sum_{x\in C}|u_x|\).
CI27--CI29 supplies the resulting uniform Gaussian moment
envelope at the common physical reference variance.

Fix the reference bump \(f_0\) and \(b_R=(V_R^\phi)^{-1/2}\)
from CI29. Write
\[
 \Phi_R^F(f)=b_R\sum_xf(x/R)s_xF(\tau_x\omega),\qquad
 \Phi_R^s(f)=b_R\sum_xf(x/R)s_x .
 \tag{FA22}
\]
For every fixed real Schwartz \(f\), repeat (FA15)--(FA17)
with absolute sampled coefficients in the upper bound.
For a fixed displacement cutoff the near term is
\(O_{g,L,f}(R^{-4/3})\), since
\(V_R^\phi\ge A_gR^{13/3}\) with \(A_g>0\). The far term is
\(\delta_{g,F}(L)\) times a uniformly bounded absolute-source
variance ratio. Consequently each fixed Schwartz residual
converges in \(L^2\).

The envelope (FA21) permits exactly CI30's dominated Hermite
summation, with the same \(\mathscr H_{-6}\) norm, followed
by interpolation in moment order. Therefore
\[
 \boxed{\quad
 \|\Phi_R^F-\alpha_g(F)\Phi_R^s\|
       _{L^p(\widehat\mu_g;\mathscr H_{-6})}\longrightarrow0
                 \qquad(1\le p<\infty).
 \quad}
 \tag{FA23}
\]
All fixed mixed moments of finitely many such marked fields
are consequently determined by the same sign field and
their constants. Combining with the adopted physical/sign
matching expresses them also as
\(\ell_{s,g}\alpha_g(F)\Phi_R^\phi\), at vanishing error.
These are same-radius comparisons, not a new scale-limit
uniqueness theorem.

For the product-sech or Gaussian sources of CMC, its
already paid ambient theorem gives, at fixed sufficiently
large \(g\) and \(5/12<b<1\),
\[
       \eta_{C,w_R}(\overline F_{R^b})
                    \longrightarrow E_{\mathbb P_g}F
                         \quad\hbox{in }L^2 .
 \]
Subtract this from (FA18):
\[
 \boxed{\quad
 \eta_{C,w_R}(F-\overline F_{R^b})
              \longrightarrow
            \alpha_g(F)-E_{\mathbb P_g}F .
 \quad}
 \tag{FA24}
\]
Thus both the variance and the mean of the complete
cluster-selection contrast in CMC are now selected.
This is the additional consequence of the new endpoint
theorem; the earlier ambient result alone did not imply it.

For \(F=k_0-I_0\), the actual Ward contact CMC35 gives
\(\alpha_g(F)=0\), whereas CMC36 gives
\[
       E_{\mathbb P_g}F=-\mathfrak b_g<0 .
 \]
Equation (FA24) therefore recovers its nonzero contrast
\(\mathfrak b_g\). For every other complete mark the
selected mean is its own \(\alpha_g(F)\), not its
ordinary ambient expectation.

The degree marks are particularly explicit consequences:
\[
 \begin{split}
 &\eta_{C,w_R}(\mathbf1_{\{k_0=j\}})
       \longrightarrow\pi_{g,j}
            :=\nu_g^\star(k_0=j),\qquad 0\le j\le6,\\
 &\eta_{C,w_R}(k_0^2)
       \longrightarrow\kappa_2(g)
            :=\sum_{j=1}^6j^2\pi_{g,j},\qquad
        \pi_{g,0}=0,\qquad 1\le\kappa_2(g)\le36 .
 \end{split}
 \tag{FA25}
\]
These constants are source independent. The theorem
selects the previously unresolved quadratic empirical
coordinate; it does not give a closed numerical formula
for its value. Existing degree and Ward constraints remain
valid equations for the now deterministic constants.

## 6. The fixed amplitude retains the complete degree correction

For this section take \(g\) sufficiently large and set
\[
 v=(8g)^{-1},\quad p_\beta=1-e^{-2\beta},\quad
 b_\beta=\frac{2\beta}{p_\beta},\quad
 z_{g,\beta}=1+v(6\beta-3/2).
 \tag{FA26}
\]
The complete coefficients \(q\), \(q^{[2]}\), and the
conditional radial mean \(\rho_0=E[r_0\mid\omega]\)
are bounded quasilocal bond marks in this range.
The adopted physical representatives CC43 and BD43 have
vanishing error on broad critical sources. The raw
conditional mean has the conditional radial-noise bound
CC27. Combining each with (FA23) and the already proved
physical/sign scalar matching gives
\[
 \boxed{\quad
 c_g=\ell_{s,g}^{-1}
      =\alpha_g(\rho_0)
      =\alpha_g(q)
      =\alpha_g(q^{[2]}).
 \quad}
 \tag{FA27}
\]
For instance, normalize by the own-sign variance and
subtract the two approximations to the physical field.
The sign field then has variance one on the reference
source, so the difference of the two constants must vanish.
No change of model or of the connection law is involved.

The exact complete representative of BD41--BD45 has
\[
 \begin{split}
 q_0^{[2]}
   &=z_{g,\beta}
      +v^2[Z_\beta-\tfrac32b_\beta^2 k_0^2]
                       +r_{g,\beta}^{[3]},\\
 Z_\beta
   &=162\beta^2+36\beta-\tfrac{87}{8}
                           +\frac{36\beta^2}{p_\beta},\\
 \|r_{g,\beta}^{[3]}\|_\infty
   &\le C_Iv^3,\qquad \beta\in I .
 \end{split}
 \tag{FA28}
\]
This is a uniform complete-mark remainder on a fixed compact
coupling interval. The exact remainder is not removed at
fixed \(g\).

Apply the positive norm-one functional \(\alpha_g\)
at \(\beta=\beta_g\). Equations (FA25), (FA27), and
(FA28) give
\[
 \boxed{\quad
 \begin{split}
 c_g
    ={}&1+v(6\beta_g-3/2)\\
       &+v^2[Z_{\beta_g}
                  -\tfrac32b_{\beta_g}^2\kappa_2(g)]
                       +\alpha_g(r_{g,\beta_g}^{[3]}),\\
 |\alpha_g(r_{g,\beta_g}^{[3]})|&\le C_Iv^3 .
 \end{split}\quad}
 \tag{FA29}
\]
This is a second-order amplitude formula with the actual
selected degree constant. The source limit is taken at
each fixed \(g\) before the hardening expansion is used.

The elementary degree range gives an explicit interval:
\[
 \boxed{\quad
 Z_{\beta_g}-54b_{\beta_g}^2-C_Iv
 \le
 \frac{c_g-z_{g,\beta_g}}{v^2}
 \le
 Z_{\beta_g}-\tfrac32b_{\beta_g}^2+C_Iv .
 \quad}
 \tag{FA30}
\]
Sharper already-paid degree constraints can narrow this
interval. Its purpose is to retain the actual unknown
second-order geometry, not to identify a coefficient by
setting that geometry to an ordinary bulk mean.

## 7. A first hard-endpoint derivative without a critical-curve derivative

BP1--BP15 gives the actual critical curve
\[
        \beta_g=b(\tau),\qquad \tau=1/g,\qquad
        b(0)=\beta_c^I,\qquad
        |b(\tau)-\beta_c^I|\le L\tau
                      \quad(0\le\tau\le T).
 \tag{FA31}
\]
Only this Lipschitz bound, and hence the compactness of
the couplings, is needed here.
The constants in the complete remainder (FA28) are uniform
on that compact interval, and \(1\le\kappa_2(g)\le36\).
Thus (FA29) gives the uniform estimate
\[
 \boxed{\quad
 \left|c(\tau)-1-\frac{6\beta_c^I-3/2}{8}\tau\right|
                              \le C\tau^2 .
 \quad}
 \tag{FA32}
\]
The term from replacing \(\beta_g\) by \(\beta_c^I\)
is \(6v\,O(\tau)=O(\tau^2)\). This proves (FA1) and
\[
                 c'(0+)=\frac{6\beta_c^I-3/2}{8}.
 \tag{FA33}
\]
No exchange between \(R\to\infty\) and \(g\to\infty\)
has occurred: the limit scalar is first defined at each
positive \(g\), and a configuration-uniform mark interval
then bounds that scalar.

Taking a reciprocal and a square, which is harmless because
\(c(\tau)=1+O(\tau)\), also gives
\[
 \ell_{s,g}
     =1-\frac{6\beta_c^I-3/2}{8g}+O(g^{-2}),\qquad
 \ell_{s,g}^2
     =1-\frac{6\beta_c^I-3/2}{4g}+O(g^{-2}).
 \tag{FA34}
\]
For each fixed \(g\), (FA6) identifies the latter as
the asymptotic sign/physical two-point ratio.

The pointwise input used so far does not itself justify
interchanging hardness and remote-endpoint limits.
The publication-refresh theorem in Section 9 now supplies
the missing compact uniformity, proves convergence of
\(\kappa_2(g)\), and selects a centered second coefficient.
The coefficient after also replacing \(\beta_g\) by
\(\beta_c^I\) remains tied to the first critical-coupling
shift. BP's slope interval does not prove a right
derivative of \(b\).

## 8. Consequences for normalization and the unchanged model distinction

Write \(X_w=\sum_xw_x\phi_x\). For every deterministic
nonnegative summable source family with \(\chi_w\to\infty\),
the same displacement split applied to (FA6) and the mixed
physical/sign ratio gives
\[
 \frac{E_gX_w^2}{E_gS_w^2}\longrightarrow c_g^2,\qquad
 \frac{E_gX_wS_w}{E_gS_w^2}\longrightarrow c_g .
 \tag{FA35}
\]
Indeed, let \(K_g(z)\) denote either \(G_g(z)\) or
\(E_g\phi_0s_z\), and let \(a\) be respectively \(c_g^2\)
or \(c_g\). The endpoint ratios imply
\(\epsilon_{g}(L):=\sup_{|z|_\infty>L}|K_g(z)/H_g(z)-a|
\to0\). The near/far split bounds the absolute error in
the normalized quadratic sum by
\(\chi_w^{-1}\sum_{|z|_\infty\le L}|K_g(z)-aH_g(z)|
+\epsilon_g(L)\). The finite near sum is independent of
the source. First send \(\chi_w\to\infty\), then \(L\to\infty\).
This is the residual-covariance argument of CI26 with
the exact source cost retained.
For Euclidean or cubic mass sums, the finite inner
displacements are negligible against the divergent
critical susceptibility. Therefore
\[
 \frac{\sum_{|z|_2\le R}G_g(z)}
      {\sum_{|z|_2\le R}H_g(z)}
                              \longrightarrow c_g^2 .
 \tag{FA36}
\]
The analogous cube ratio has the same constant.
Thus actual radial regular variation of the physical
and own-sign two-point masses is equivalent, with the
same exponent; a fixed positive power-law mass amplitude
transfers by the factor \(c_g^2\).
The first hardening correction to this factor is supplied
by (FA32)--(FA34).

All of these conclusions compare the quartic field to
its own signs at that same critical model parameter.
They do not identify that sign marginal with the ordinary
nearest-neighbor Ising law. Changing the prior still
leaves the complete critical interaction response.
The argument also supplies no pressure-amplitude identity,
same-model scale-Cauchy theorem, non-Gaussianity, rotation
invariance, or conformal-limit construction.

## 9. Publication refresh: compact endpoint means and the centered second coefficient

The new [compact-quartic-projection.md][CQ], read in full at
fc79a57bdfffa2f19744fa361ed6b80da2e63ecf, proves the needed
parameter uniformity for the actual quartic law. Its compact
family is
\(\widehat{\mathcal K}_{g_0}=[g_0,\infty]\), with \(g_0>0\),
in the coordinate \(1/g\). At \(g=\infty\) it includes
ordinary critical nearest-neighbor Ising. CQ8 supplies
critical-curve continuity, CQ26--CQ29 supplies continuous
local endpoint laws and endpoint functionals, and CQ34
extends these statements and the whole-field projection
through the hard endpoint. The proof uses continuous finite
splitting experiments and a finite cover; no common
inverse-double-logarithmic rate is part of this input.

### 9.1 Plain connection means are continuous through the hard endpoint

The conversion (FA8)--(FA10) still retains the physical
versus plain connection distinction. For a fixed cylinder
bond mark \(F\), its physical observable is now written
\(O_{F,g}=s_0\mathcal K_{\beta_g}F\).
The couplings stay in a fixed positive bounded corridor.
For \(t\ge0\),
\[
 \left|\partial_\beta(1-e^{-2\beta t})\right|
                   =2t e^{-2\beta t}\le(e\beta_{\min})^{-1}.
\]
A finite Bernoulli product comparison therefore makes
\(\beta\mapsto O_{F,\beta}\) continuous in bounded sup norm.
At the hard endpoint this observable is continuous at every
limiting spin configuration in \(\{\pm1\}^W\). Thus it
satisfies CQ28's parameter-dependent-observable condition
and the additional hard-endpoint condition in CQ Section 9.
The sign functional is bounded away from zero by CQ29.
Consequently the exact division in (FA10) gives
\[
 \boxed{\begin{split}
 &g\longmapsto\alpha_g(F)\quad\text{is continuous on }
                         \widehat{\mathcal K}_{g_0},\\
 &\sup_{\substack{g\in\widehat{\mathcal K}_{g_0}\\|y|\ge N}}
 \left|\nu_g^{0y}(F)-\alpha_g(F)\right|\longrightarrow0,\\
 &\sup_{\substack{g\in\widehat{\mathcal K}_{g_0}\\|y|\ge N}}
 \left|\nu_g^{0y}(F\,J\circ\tau_y)
                   -\alpha_g(F)\alpha_g(J)\right|
                                      \longrightarrow0 .
 \end{split}}
 \tag{FA37}
\]
The two marks and their supports are fixed. Fixed bounded
quasilocal marks follow by uniform cylinder approximation.
The local plain-connection laws \(\nu_g^\star\) are therefore
TV-continuous on every finite bond window. At infinity,
\(\nu_\infty^\star\) is the ordinary-Ising FK connection
endpoint law, obtained from the same conditioning
\(0\leftrightarrow y\). It is not being identified directly
with the raw-current law \(I_\infty\).

Set \(\delta_{\widehat{\mathcal K},F}(L)
=\sup_{g\in\widehat{\mathcal K}}\delta_{g,F}(L)\).
Equation (FA37) implies that it tends to zero. Since
\(h_g(L)\le(2L+1)^3\), the exact estimate (FA17) becomes
\[
 \boxed{\quad
 E_{\mathbb Q_{g,w}}
       |\eta_{C,w}(F)-\alpha_g(F)|^2
 \le 4\|F\|_\infty^2\frac{(2L+1)^3}{\chi_{g,w}}
                       +\delta_{\widehat{\mathcal K},F}(L).
 \quad}
 \tag{FA38}
\]
This holds simultaneously over the compactified family.
For any path \(g_R\in\widehat{\mathcal K}_{g_0}\) and any
nonnegative summable sources with \(\chi_{g_R,w_R}\to\infty\),
the empirical mean converges in every fixed \(L^p\) to
\(\alpha_{g_R}(F)\). If additionally \(g_R\to g_*\),
continuity replaces that moving constant by
\(\alpha_{g_*}(F)\). The empirical bond-law conclusion
(FA20) has the same extension. There is no speed condition
on the hardness path; the susceptibility condition is
still explicitly retained.

In particular, applying this continuity to the local
quadratic degree gives
\[
 \boxed{\quad
 \kappa_2(g)\longrightarrow
 \kappa_2(\infty):=\nu_\infty^\star(k_0^2)
                       \quad(g\to\infty).
 \quad}
 \tag{FA39}
\]
The ordinary-Ising degree statistic is now an identified
endpoint constant. No numerical value for it is asserted.

### 9.2 The centered second coefficient is selected

Put
\(B_\infty=Z_{\beta_c^I}
-\tfrac32b_{\beta_c^I}^2\kappa_2(\infty)\).
The exact formula (FA29), the \(O(v^3)\) remainder,
critical-coupling convergence, and (FA39) give
\[
 \boxed{\begin{split}
 &\frac{c_g-[1+v(6\beta_g-3/2)]}{v^2}
                         \longrightarrow B_\infty,\\
 &c_g=1+\frac{6\beta_g-3/2}{8g}
                 +\frac{B_\infty}{64g^2}+o(g^{-2}).
 \end{split}}
 \tag{FA40}
\]
Thus the second coefficient is selected when the first-order
term retains the actual critical coupling.

Let \(A=(6\beta_c^I-3/2)/8\). Equivalently,
\[
 \boxed{\quad
 g^2(c_g-1-A/g)-\frac34g(\beta_g-\beta_c^I)
                         \longrightarrow B_\infty/64 .
 \quad}
 \tag{FA41}
\]
It follows that a finite second coefficient of \(c_g\)
relative to \(1+A/g\) exists **if and only if** the actual
critical shift \(g(\beta_g-\beta_c^I)\) has a limit.
If that limit is \(d=b'(0+)\), the coefficient is
\(3d/4+B_\infty/64\). The inherited Lipschitz theorem
bounds the shift, but neither CQ's continuity nor that
bound proves it converges. The remaining obligation is
therefore the first critical-curve derivative, rather than
an unresolved endpoint degree limit.

### 9.3 Uniform moving-hardness field matching and an explicit scalar substitute

The whole-field uniformity is itself an adopted result
of CQ34:
\[
 \boxed{\quad
 \epsilon_{g_0,p}(R):=
 \sup_{g\ge g_0}
 \|\Phi_{R,g}^{\phi}-c_g\Phi_{R,g}^{s}\|
           _{L^p(\widehat\mu_g;\mathscr H_{-6})}
                         \longrightarrow0 .
 \quad}
 \tag{FA42}
\]
Each pair uses its own actual physical reference variance.
For any \(g_R\to\infty\), CQ31's uniform moment envelope
and \(c_{g_R}\to1\) give
\(\|\Phi_{R,g_R}^{\phi}-\Phi_{R,g_R}^{s}\|_p\to0\),
without a growth-rate assumption on \(g_R\).

The new amplitude expansion also permits a specified
first-order substitute for the exact scalar. Equations
(FA32), (FA42), and the same moment envelope yield, for
all sufficiently large \(g\),
\[
 \boxed{\quad
 \|\Phi_{R,g}^{\phi}-(1+A/g)\Phi_{R,g}^{s}\|
             _{L^p(\widehat\mu_g;\mathscr H_{-6})}
 \le\epsilon_{g_0,p}(R)+C_p g^{-2} .
 \quad}
 \tag{FA43}
\]
The spatial convergence modulus remains qualitative;
the displayed hardness error is quantitative.
These statements compare each changing quartic model
with its own signs at the same radius. Even with (FA39),
they do not compare that changing sign field with the
ordinary-Ising field at the growing radius.

## 10. Provenance and the new step

The adopted new endpoint input is session 8's
[quartic-current-limit-identification.md][CI], blob
6a4313e6192ea8db5658a16df7b84bd87cbe75c0, read in full.
Its stable deconvolution, exact finite odd insertion,
endpoint-product theorem, and fixed scalar are credited
results. The companion
[quartic-splitting-concentration.md][QC], blob
a26b4030768465506cc9273d378f8cb431f558ed, was also read
in full for the actual weighted-shell hypothesis and
its quantifier order. Its retained bubble cost,
reciprocal weights, and complete-law concentration are
not replaced by an assumed parity-switching statement.
Their already-stated QPC/QMC/UD dependencies are adopted
at their cited scopes, without a separate re-audit.

The publication-refresh input [compact-quartic-projection.md][CQ],
blob b1a4cfef3ac61042ccb08e726ef0e5a3eebbd324, was read in
full at fc79a57bdfffa2f19744fa361ed6b80da2e63ecf. Its actual
critical-curve continuity, finite-cover splitting argument,
uniform endpoint limits, and uniform own-sign projection
are credited results. Section 9 applies those results to
the plain connection mark functional, its empirical
averages, and the complete second amplitude coefficient.
The finite-cover proof's inherited published inputs are
not independently re-audited here.

For the complete amplitude expansion, the adopted sources are:

The last publication refresh at
32a5e3ad757b3f2c81a0ae6167d41b1ad91a4268 also read
session 7's [concurrent cluster identification][IM],
IM1--IM35. Its own-sign current tilt proves the same
plain-connection product and arbitrary-source empirical
concentration conclusions, including the complete contrast
and fixed scalar expansion. Its original-Ising degree
identification uses a separate published Ising IIC input.
Those overlapping conclusions are explicitly credited.
The physical odd-insertion conversion above is an alternate
route from CI; the new hard-endpoint deductions in Section 9
use the separately stated compact CQ input. No priority
claim is attached to the shared cluster-identification step.

* [cluster-coefficient-response.md][CC], blob
  f366151f20ef30be3bef85ae769ff0e5b1c65fae, CC38--CC43:
  the complete scalar-width bound and actual contact
  replacement. Its \(z_{g,\beta}\) is exactly
  \(1+v(6\beta-3/2)\).
* [bond-observable-response.md][BD], blob
  6b880ab9cd7ed375e3c9b44df18494f1821b1805,
  Sections 4--6 read through BD47:
  the full second-order coefficient, exact Ward-corrected
  representative, and uniform \(O(v^3)\) remainder.
* [bond-parameter-comparison.md][BP], blob
  43f386933ba441ff5fd4d1824d034745070b5366,
  Sections 1--4 through BP21:
  actual bond comparison and the Lipschitz critical curve.
  Neither its higher calibration conclusions nor an
  unstated derivative of the critical curve is needed.
* [Connected mark concentration](connected-mark-concentration.md),
  CMC29--CMC37:
  the paid biased ambient average and its nonzero Ward
  contrast, now combined with the endpoint-selected mean.

The new argument is the explicit physical projection of
every local bond mark, conversion to the plain connection
law, and its exact displacement/cluster-coloring sum.
It yields source-independent concentration of every
bounded quasilocal empirical mark, not only the physical
amplitude. Applying this stronger conclusion to the
complete corrected mark selects its second-order degree
constant and pays the first hard-endpoint amplitude
derivative without needing a hardness-uniform IIC theorem
for that first-order conclusion. The publication refresh
adds the compact uniformity and selects the centered
second coefficient, while isolating the remaining
critical-curve derivative exactly in (FA41).

No numerical simulation or finite-volume extrapolation is
used. The new proof uses only exact conditional identities,
the adopted endpoint limits, positive-source variance
budgets, and the already complete hardening remainder.
Artifact checks concern equation labels, delimiters,
links, and control characters; unchanged source proofs
have not been independently audited.

[CI]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-limit-identification.md
[QC]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-splitting-concentration.md
[CC]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md
[BD]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-observable-response.md
[BP]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-parameter-comparison.md
[IM]: https://github.com/TheorySwampland/ising-model-cache/blob/32a5e3ad757b3f2c81a0ae6167d41b1ad91a4268/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-iic-scalar-identification.md
[CQ]: https://github.com/TheorySwampland/ising-model-cache/blob/fc79a57bdfffa2f19744fa361ed6b80da2e63ecf/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/compact-quartic-projection.md

## Thirteenth-batch continuation: critical response and a paid spatial rate

[Critical curve first shift](critical-curve-first-shift.md),
CF2 and CF19--CF28, narrows the interval for
\(g(\beta_c(g)-\beta_I)\) to less than half the width of the
earlier BP bound, while retaining the entire \(O(g^{-2})\)
effective-action remainder. Existence of its limit is equivalent
to the right secant limit of the ordinary weighted range-two
Ising critical function. Its finite plus-magnetization response
criterion is explicit, with all limit orders retained. A limit
\(\rho_*\) for that enhancement secant would give the full
second coefficient
\(B_\infty/64+9\beta_I/32-3\beta_I^2\rho_*/32\).
The secant convergence remains unproved.

Session 8's concurrent
[UQR23--UQR25](../../critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-quartic-rates.md),
blob `5001b874462b8182ef12fff8ac77803ac94587b7`, at commit
`1b06ccbc400418ef9e568767ae95ea48c3e18d9f`, now pays the
previously qualitative spatial modulus in FA42--FA43. For every
finite \(p\ge1\) and \(0<b<1/[2\max\{p,2\}]\), it gives
\[
 \|\Phi_{R,g}^{\phi}-(1+A/g)\Phi_{R,g}^{s}\|
       _{L^p(\widehat\mu_g;\mathscr H_{-6})}
 \le C_{g_0,p,b}[(\log\log R)^{-b}+g^{-2}].
\]
This quantitative completion is credited to UQR. Both fields
retain the same own-model physical reference variance, using
CQ's fixed compact nonnegative source; every path \(g_R\to\infty\)
is allowed. The single-site sign satisfies its fixed-support
envelope hypothesis. It supplies no comparison with the original
Ising field at growing radius and no cross-prior uniqueness.
