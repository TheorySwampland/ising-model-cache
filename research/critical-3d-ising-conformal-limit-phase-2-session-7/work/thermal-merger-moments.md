# An actual Gaussian envelope for the Ising thermal merger source

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations using the published fourth-Ursell
monotonicity theorem and the retained GCR/TMT identities;
not independent certification or a priority claim.

At the original Ising endpoint, the auxiliary source in the
thermal merger experiment has a uniform Gaussian envelope.
No head-density moment hypothesis is needed for that assertion.
The proof applies a published correlation theorem inside a
positive quadratic source tilt, then uses the exact merger
finite-difference formula.

This pays the source-moment factor in the calibrated response
criterion. It also pays the head-mass moments and the Gaussian
envelopes for bounded, bond-adaptive decorations. Consequently
TMT's transport of both predecessor marks inside an entire
source needs only its predecessor information budget at this
endpoint. That information estimate, the velocity concentration,
the thermal amplification and the critical-path mismatch remain.

A separately stated physical-source derivative inequality holds
for actual quartic spins at every hardness. It is not identified
with GCR's complete own-sign geometric response at positive
softness.

## 1. Finite Ising models and arbitrary positive pair directions

Let \(G=(V,E)\) be a finite graph, with zero-field Ising law
\[
 \mu_J(\sigma)\propto
   \exp\!\left(\sum_{e=xy\in E}J_e\sigma_x\sigma_y\right),
 \qquad J_e\ge0,\qquad
 B=\sum_{e=xy\in E}b_e\sigma_x\sigma_y,\quad b_e\ge0 .
 \tag{TMM1}
\]
Write \(\partial_B\) for the derivative \(J\mapsto J+t b\)
at \(t=0\). It is a right derivative when necessary at a
zero coupling. The coefficients \(b_e\) can be localized,
nonuniform or equal to one; no volume bound on their sum
is needed by the normalized estimates below.

Fix \(w_x\ge0\), not identically zero, and put
\[
 S=\sum_xw_x\sigma_x,\qquad
 W=E S^2>0,\qquad W_B'=\partial_BW
       =\operatorname{Cov}(S^2,B)\ge0,\qquad
 \Gamma_B=W_B'/W .
 \tag{TMM2}
\]
All derivatives of displayed normalized sources in Sections
2--5 hold their denominator \(W\) fixed at the parameter
point being studied. The derivative of a changing variance
normalizer is added separately.

### Published input: monotonicity of the fourth Ursell function

Camia--Jiang--Newman, Theorem 1 of [CJN], proves for zero-field
ferromagnetic pair Ising models that
\((-1)^{k-1}\partial_{J_e}u_{2k}\ge0\), including repeated
spin labels. Only \(k=2\) is needed here. Expanding the
weighted source with its nonnegative coefficients gives
\[
 \boxed{
 \partial_B\{ES^4-3(ES^2)^2\}\le0 .}
 \tag{TMM3}
\]
The same theorem explicitly states its extension to the
Griffiths--Simon class, including lattice quartic models.
Section 8 specifies the scope used for that extension.

TMM3 is an additional published derivative inequality.
It is not obtained by differentiating an ordinary inequality
between fourth moments and Gaussian fourth moments.

## 2. Positive quadratic source interpolation

For \(s\ge0\), define exact finite tilted quantities
\[
 Q(s)=Ee^{sS^2},\qquad
 d\mu_s=Q(s)^{-1}e^{sS^2}d\mu_J,\qquad
 A(s)=E_sS^2,\qquad
 D(s)=\partial_B A(s).
 \tag{TMM4}
\]
The tilt preserves the class to which TMM3 applies:
\[
 sS^2=s\sum_xw_x^2+
             2s\sum_{x<y}w_xw_y\sigma_x\sigma_y .
\]
Its diagonal term is constant and every new pair coupling
is nonnegative. The graph may be completed with initially
zero edges. The thermal direction remains \(B\).

GKS gives \(D(s)\ge0\). Differentiation of the exact finite
expectations gives
\[
 \begin{split}
 A'(s)&=E_sS^4-A(s)^2,\\
 D'(s)&=\partial_B E_sS^4-2A(s)D(s)\\
      &\le4A(s)D(s).
 \end{split}
 \tag{TMM5}
\]
The last inequality is TMM3 in \(\mu_s\), at this fixed
value of \(s\). Thus it is valid along the whole quadratic
interpolation, rather than only at its starting point.

The ordinary zero-field GHS source bound is
\(Ee^{tS}\le e^{Wt^2/2}\).
Integrate it against a standard Gaussian \(Z\), using
\(e^{sS^2}=E_Ze^{\sqrt{2s}ZS}\), to obtain
\[
 Q(s)\le(1-2sW)^{-1/2},\qquad 0\le s<1/(2W).
 \tag{TMM6}
\]
The sign of \(Z\) is harmless by spin-flip symmetry.

Gronwall's inequality and \(A=(\log Q)'\) now yield
\[
 D(s)\le W_B'\exp\!\left(4\int_0^sA(t)\,dt\right)
        =W_B'Q(s)^4
        \le W_B'(1-2sW)^{-2}.
 \tag{TMM7}
\]
If \(W_B'=0\), the same argument gives \(D(s)=0\).
No division by \(W_B'\) is made at this stage.

Because \(Q(0)=1\) independently of \(J\),
\[
 0\le\partial_B\log Q(s)
    =\int_0^sD(t)\,dt
    \le \frac{sW_B'}{1-2sW}.
 \tag{TMM8}
\]
Combining TMM6 and TMM8 proves the useful finite inequality
\[
 \boxed{
 0\le\partial_B Ee^{sS^2}
       \le sW_B'(1-2sW)^{-3/2},
       \qquad 0\le s<1/(2W).}
 \tag{TMM9}
\]
Every occurrence of \(W\) on the right is the original,
untilted variance. The derivative on the left does not
differentiate the displayed choice of \(s\).

The proof used only the ordinary GHS envelope and the
fourth-cumulant derivative theorem in the explicitly
ferromagnetic tilted family. No assertion that the
ordinary Gaussian domination can itself be differentiated
is needed.

## 3. All thermal source moments and the retained Binder term

Each \(\partial_B ES^{2k}\) is nonnegative by GKS and
the nonnegative source coefficients. In the power series
for the left side of TMM9 each individual term can
therefore be bounded by the whole sum. At \(s=1/(4W)\)
this gives, for every integer \(k\ge1\),
\[
 \boxed{
 0\le \partial_B ES^{2k}
      \le\frac{\Gamma_B}{\sqrt2}\,4^k k! W^k.}
 \tag{TMM10}
\]
This estimate is uniform in the graph, the couplings,
the positive direction and the order \(k\). It is not
a coefficientwise differentiation of a Gaussian bound.

For a fixed denominator and every \(z\in\mathbb C\),
GKS and \((2k)!\ge2^k(k!)^2\) consequently imply
\[
 \begin{split}
 \left|\partial_B Ee^{zS/\sqrt W}\right|
 &\le\frac{\Gamma_B}{\sqrt2}
             \sum_{k\ge1}\frac{4^k k!|z|^{2k}}{(2k)!}\\
 &\le\frac{\Gamma_B}{\sqrt2}(e^{2|z|^2}-1).
 \end{split}
 \tag{TMM11}
\]
Odd terms vanish by spin-flip symmetry. Finite sums and
Gaussian source envelopes justify the entire-function
operations. TMM10 also supplies a Gaussian-type Taylor
tail; it does not remove the factor \(\Gamma_B\) from
an absolute response.

For the fourth moment, TMM3 is sharper than TMM10:
\[
 0\le\partial_B ES^4\le6WW_B'.
 \tag{TMM12}
\]
Let \(\kappa=ES^4/W^2\), so \(1\le\kappa\le3\).
When the normalization is differentiated along the same
pair direction, the exact surviving term gives
\[
 \boxed{
 -2\kappa\Gamma_B
       \le\partial_B\kappa
       \le2(3-\kappa)\Gamma_B.}
 \tag{TMM13}
\]
Equivalently, the unnormalized fourth defect
\(3W^2-ES^4\) is increasing in the positive direction.
No monotonicity of the normalized Binder quantity
\(3-\kappa\) follows: its derivative includes the changing
\(W^2\) denominator.

The actual variance-normalized entire derivative likewise
subtracts
\(\frac12\Gamma_B z\partial_zEe^{zS/\sqrt W}\).
Its quadratic term cancels, and TMM10 with ordinary
Gaussian moment bounds gives
\(C\Gamma_B|z|^4e^{C|z|^2}\).
This is a bound, not a decay estimate as the source
radius tends to infinity.

## 4. The general merger finite-difference identity

Now take an ordinary zero-field FK-Ising law \(\pi\)
with strictly positive edge couplings, so that its bond
configuration space has full support. Denote the bond
score corresponding to TMM1 by \(\widehat B\).
It is an increasing linear function of the open-edge
indicators, up to a constant. Let \(J_B\ge0\) be any
finite positive opening flow representing
\(\pi(\widehat B-E\widehat B)\).

This includes every thermal flow belonging to GCR's
common feasible pair at the Ising endpoint. The spin
and FK source derivatives agree exactly. With the
usual source masses,
\[
 \Theta_B=\sum_{\text{mergers }\xi}2a_\xi d_\xi J_B(\xi)
             =W_B',\qquad
 \mathbb M_B(\xi)=2a_\xi d_\xi J_B(\xi)/\Theta_B .
 \tag{TMM14}
\]
When \(\Theta_B=0\), all positive merger weights vanish;
the spin derivative results still hold, but the
normalized merger law is not defined.

Consider a merger arrow with two tail masses \(a,d>0\).
For its other clusters, let
\(R_\xi=\sum_{\mathrm{other}\ C}M_C\varepsilon_C\).
For every twice continuously differentiable function \(f\),
averaging the two predecessor signs and the head sign gives
\[
 \begin{split}
 \Delta_\xi E_\varepsilon f(S)
  &=\frac14E_\varepsilon\!\left[
       f(R_\xi+a+d)+f(R_\xi-a-d)\right.\\
  &\hspace{38mm}\left.
       -f(R_\xi+a-d)-f(R_\xi-a+d)\right]\\
  &=ad\,E_{\mathrm{aux}}f''(R_\xi+aU+dV).
 \end{split}
 \tag{TMM15}
\]
The second equality is the fundamental theorem of calculus
on \([-a,a]\times[-d,d]\). The variables \(U,V\) are
independent uniforms on \([-1,1]\), independent of the
other fair cluster colors. This derivation allows arbitrary
real or complex \(f\), when the displayed expectations exist.

Put \(Y_\xi=(R_\xi+aU+dV)/\sqrt W\). Summing TMM15 with
the positive flow gives the exact identity
\[
 \boxed{
 \left.\partial_B E f(S/\sqrt W)\right|_{W\ \mathrm{fixed}}
   =\frac{\Gamma_B}{2}
                 E_{\mathbb M_B,\mathrm{aux}}f''(Y_\xi).}
 \tag{TMM16}
\]
GCR19 is its exponential test-function case.
The unmarked auxiliary scalar law is independent of the
chosen positive flow: its entire generating function is
determined by TMM16 applied to \(f(x)=e^{zx}\), including
the removable value at \(z=0\). On each finite graph
its source is bounded, so that generating function
determines the probability law.

## 5. A paid Gaussian thermal-merger envelope at Ising

Apply TMM16 to \(f(x)=e^{ux^2}\), holding \(W\) fixed.
Its second derivative is
\(2u(1+2ux^2)e^{ux^2}\).
TMM9 at \(s=u/W\) cancels the same positive factor
\(\Gamma_Bu\) on both sides. Therefore
\[
 \boxed{
 E_{\mathbb M_B,\mathrm{aux}}
         [(1+2uY_\xi^2)e^{uY_\xi^2}]
       \le(1-2u)^{-3/2},
       \qquad 0<u<1/2.}
 \tag{TMM17}
\]
This holds for every finite Ising graph and every positive
pair direction with \(W_B'>0\). There is no entropy,
density-moment, spectral-gap or mixing premise.

Two useful consequences are
\[
 E_{\mathbb M_B,\mathrm{aux}}Y_\xi^2\le1,\qquad
 E_{\mathbb M_B,\mathrm{aux}}e^{Y_\xi^2/8}
       \le(3/4)^{-3/2}<2 .
 \tag{TMM18}
\]
The first follows either by expanding TMM17 at zero or
directly from TMM12 and GCR19.
The second pays a common Gaussian Orlicz norm.
For example,
\(E|Y_\xi|^{2k}\le2\,8^k k!\).
The stronger TMM17 also gives the explicit tail
\(\mathbb P(|Y_\xi|\ge t)\le\sqrt e\,t e^{-t^2/2}\)
for \(t\ge1\), by choosing \(u=(1-t^{-2})/2\)
and retaining its prefactor \(1+2uY_\xi^2\).

### Head masses have exponential moments as well

Write \(\mathsf T_{\rm head}=\sum_C M_C^2\) in the
opened record. In the tail notation,
\[
 \mathsf T_{\rm head}
       =(a+d)^2+\sum_{\mathrm{other}\ C}M_C^2
       \le2\{a^2+d^2+3\sum_{\mathrm{other}\ C}M_C^2\}
       =6W E_{\mathrm{aux}}Y_\xi^2.
\]
Jensen and TMM17 consequently give
\[
 \boxed{
 E_{\mathbb M_B}
       e^{\lambda\mathsf T_{\rm head}/W}
        \le(1-12\lambda)^{-3/2},
                  \qquad 0<\lambda<1/12.}
 \tag{TMM19}
\]
All fixed head-mass moments are paid, uniformly in the
finite graph. This bound concerns the actual response
law, not the original unweighted FK law.

### Head coloring and adaptive bounded decorations

Let
\[
 H_\xi=((a+d)\varepsilon+
                R_\xi)/\sqrt W
\]
be the ordinary head-color source at the same arrow.
For real \(t\), its conditional MGF is
\(\cosh(t(a+d)/\sqrt W)\prod_{\mathrm{other}\ C}
 \cosh(tM_C/\sqrt W)\).
The events \(U,V\ge1/2\) and \(U,V\le-1/2\) have total
probability \(1/8\). On their union,
\(|aU+dV|\ge(a+d)/2\). Symmetry and monotonicity of
\(\cosh\), followed by the same monotonicity for the
other cluster factors, prove
\[
 E_\varepsilon e^{tH_\xi}
        \le8E_{\mathrm{aux}}e^{2tY_\xi}.
 \tag{TMM20}
\]
This is a deterministic conditional-arrow inequality.

Now replace the two predecessor coefficients, and any
remaining cluster coefficient, by arbitrary real
bond/arrow-measurable coefficients bounded in absolute
value by \(K\) times their respective source masses.
The coefficients must be independent of the auxiliary
colors. Call the resulting normalized source \(X_\xi\).
Each centered bounded color contribution is convexly
dominated by the corresponding fair head color, as
in TMT18. Integrate TMM20 against an independent
Gaussian to obtain
\[
 \boxed{
 E_{\mathbb M_B,\mathrm{aux}}e^{sX_\xi^2}
       \le8(1-8sK^2)^{-3/2},
                     \quad 0<s<1/(8K^2).}
 \tag{TMM21}
\]
At \(K=0\) the source is zero. Fixed \(K>0\) gives a
uniform Gaussian envelope for all such decorations.
No restriction to local coefficients is required for
this envelope assertion.

For \(\mathcal U_\xi(z)=E_{\mathrm{aux}}e^{zY_\xi}\),
conditional Jensen, TMM18 and Taylor's formula yield
\[
 \begin{split}
 \|\mathcal U_\xi(z)\|_{L^p(\mathbb M_B)}
              &\le C_p e^{C_p|z|^2},\\
 \|\mathcal U_\xi(z)-1\|_{L^p(\mathbb M_B)}
              &\le C_p|z|^2e^{C_p|z|^2},
               \qquad 1\le p<\infty .
 \end{split}
 \tag{TMM22}
\]
The linear coefficient is zero for each arrow by
conditional color symmetry. TMM21 gives the same
conclusion for bounded decorations, with constants
depending on \(K\).

Thus, at the Ising endpoint and for \(1<p<\infty\),
TMT22's calibrated response criterion improves to
\[
 \boxed{
 \left|\partial_\tau E_\pi F_z\right|_{\rm calibrated}
    \le C_p\Gamma_B
       \|r-E_{\mathbb M_B}r\|_{L^p(\mathbb M_B)}
                     |z|^4e^{C_p|z|^2}.}
 \tag{TMM23}
\]
The head density factor \(A_q^+\) has disappeared
from this endpoint source bound. The velocity and its
amplification have not. The exact critical/calibration
mismatch from GCR20 remains a separate term.

### Signed and multiple sources

For a finite source family \(u_1,\ldots,u_m\), use a
nonnegative majorant \(v\ge\sum_j|u_j|\), including
the positive reference source if needed. Construct
\(\mathbb M_{B,v}\) and \(W_v\) using this same \(v\).
For any real projection \(t\) of the auxiliary vector
normalized by a reference variance \(W_{\rm ref}>0\),
its coefficients obey the bound
\[
 K_t=\|t\|_1\sqrt{W_v/W_{\rm ref}}
 \quad\hbox{relative to the \(v\)-source normalized by
 \(\sqrt{W_v}\)}.
 \tag{TMM24}
\]
TMM21 therefore gives the common vector Gaussian
envelope with this variance ratio retained.
Complex-source compacts and every fixed derivative
follow using real projections and Cauchy's formula.
The same argument permits color-independent adaptive
decorations in each coordinate.

For an unnormalized signed source derivative one may
also expand in spin monomials: GKS bounds its absolute
coefficients by those for the positive majorant \(v\).
TMM10--TMM11 then apply with \(W_v,\Gamma_{B,v}\) and
the stated reference-normalization conversion.
These bounds do not replace the exact multisource
normalizer term of GCR23.

## 6. Entire-source transport from the predecessor budget alone

Keep TMT's exact mass-weighted predecessor density
\(D^-\), and the actual reference-bump merger law at
the original critical Ising endpoint.
Let
\[
 B_\xi=\alpha\delta_{C_1}^2+
                 (1-\alpha)\delta_{C_2}^2,\qquad
 0\le B_\xi\le1,\qquad E_{\mathbb M}B_\xi\le b_\chi ,
\]
where \(\delta_C\) is CET's product-metric distance
between the empirical cluster environment and the
same-parameter IIC law, and \(b_\chi\) is TMT11's
information-bound cost.

Choose the bounded Lipschitz marks \(f_1,f_2\) as in
TMT23, one common selected function at every root of
each predecessor component, independently of the
auxiliary colors. Let \(X,X^*\) be its decorated
source and the source with each such empirical mark
replaced by its own fresh-IIC mean. Pathwise,
\[
 |X-X^*|^2\le K^2 Z_\xi B_\xi,\qquad
 Z_\xi=(a+d)^2/W\le\mathsf T_{\rm head}/W .
 \tag{TMM25}
\]
Indeed the weighted Cauchy--Schwarz inequality gives
\((a\delta_1+d\delta_2)^2
 \le(a+d)^2[\alpha\delta_1^2+(1-\alpha)\delta_2^2]\).

An elementary exponential-tail estimate is now enough.
If \(Z\ge0\), \(Ee^{cZ}\le C\), \(0\le B\le1\) and
\(EB\le b\le1\), then for every fixed \(r>0\),
\[
 E[Z^rB]\le C_r b[\log(e/b)]^r .
 \tag{TMM26}
\]
To prove it, split at a constant multiple of
\(\log(e/b)\). On the lower part use \(EB\le b\);
on the upper part use the exponential tail and increase
the threshold constant once. Define the bound as zero
when \(b=0\).

Apply TMM19 and TMM26 to TMM25. Since
\(B^{p/2}\le B\) for \(p\ge2\), and smaller orders are
bounded by \(L^2\), this proves
\[
 \boxed{\begin{split}
 \|X-X^*\|_p
       &\le C_{p,K}\,
          b_\chi^{1/\max(p,2)}
                     \sqrt{\log(e/b_\chi)},\\
 \sup_{|z|\le H}|Ee^{zX}-Ee^{zX^*}|
       &\le C_{H,K}\sqrt{b_\chi\log(e/b_\chi)} .
 \end{split}}
 \tag{TMM27}
\]
For the second inequality, both marginal sources have
the Gaussian envelope TMM21; apply
\(|e^{zx}-e^{zy}|\le|z||x-y|
 (e^{|z||x|}+e^{|z||y|})\)
and Cauchy--Schwarz. Every fixed entire derivative and
finite decorated source-family version follows on a
larger polydisc. Real exponential reweightings of the
same record-and-color experiment also converge in TV
and log normalizer, since their normalizers are at
least one by conditional symmetry.

The rate improves TMT25--TMT26's simpler
\(b_\chi^{1/4}\) bound, while removing the head-density
moment premise at Ising. In particular the sufficient
ordered information hypothesis is now just
\[
 \boxed{
 \limsup_{G\uparrow\mathbb Z^3}h_{-,G,R}
          =o(\log\log\log(e^{e^e}+R)).}
 \tag{TMM28}
\]
CET/TMT's static finite collision-trace convention and
the reference bump's \(\chi_R\ge cR\) are retained.
The finite graph is still taken before source scale.

TMM28 itself remains unproved for the actual critical
flow. The statement removes an independent source-tail
obligation; it does not estimate the predecessor bias.
Nor does it make \(r\) a local IIC mark. An integrated
response retains the factor \(\Gamma_B\) and the actual
critical-path mismatch.

## 7. What the endpoint result does and does not identify

The actual thermal derivative determines the unmarked
auxiliary scalar law, and the new theorem uniformly
controls its tails. It does not identify the full
record/arrow law with the static squared-mass law.
In particular it does not prove a bound on \(D^+\)
or \(D^-\) against that static law. Those densities
remain meaningful for transporting arbitrary empirical
environment observables.

The abstract small-entropy/heavy-tail example in TMT
is unchanged. Its hypothesis alone cannot supply an
entire envelope. TMM17 supplies additional structure
specific to the Ising thermal response, through a
published derivative correlation inequality applied
throughout a ferromagnetic quadratic interpolation.

A scalar Gaussian envelope also does not imply a
uniform Lebesgue-density bound, sharp-threshold
regularity, or absence of atoms in a subsequential
limit. No such conclusion is used.

For the original critical state, every finite-graph
bound above is already uniform in the exhaustion.
One may retain it in ordered limsups or in any
subsequential scalar response-law limit. Existence
or uniqueness of a full infinite-volume merger law,
a finite limit of \(\Gamma_B\), and convergence of
the response scalar law are not asserted.

## 8. A distinct physical-source theorem for actual quartic spins

Consider a finite zero-field actual quartic model
\[
 d\mu(\phi)\propto
   \exp\!\left\{\sum_{e=xy}J_e\phi_x\phi_y
              -\sum_xg_x\phi_x^4+\sum_xc_x\phi_x^2\right\}
                 \prod_xd\phi_x,
 \quad g_x>0,\quad J_e\ge0.
 \tag{TMM29}
\]
This includes the homogeneous actual family
\(c_x=2g_x\), up to its irrelevant constant.
Take \(S=\sum_xw_x\phi_x\), \(w_x\ge0\), and
\(B=\sum_e b_e\phi_x\phi_y\), \(b_e\ge0\).

The quadratic tilt \(sS^2\) changes \(J_{xy}\) by
\(2sw_xw_y\) and \(c_x\) by \(sw_x^2\).
The resulting one-site quartic priors remain in the
Griffiths--Simon class specified in [CJN].
At each fixed \(s\), its stated extension of TMM3
therefore applies to the same positive pair direction.
The ordinary GHS envelope also holds. Quartic confinement
justifies all finite derivatives and source integrals.

The proof of Sections 2--3 consequently gives
\[
 \boxed{
 \partial_B Ee^{sS^2}
     \le s(\partial_B ES^2)(1-2sES^2)^{-3/2},
 \quad 0\le s<1/(2ES^2),}
 \tag{TMM30}
\]
together with TMM10--TMM13 for these physical sources.
The normalized constants are independent of hardness,
the finite graph and the allowed positive direction.

This is an actual finite thermal-source inequality,
not an arbitrary-alphabet or arbitrary-state theorem.
It does not assume that positive quadrature completions
belong to the same class. Infinite-volume use keeps the
specified finite-free approximation and its response
limit, rather than presuming differentiability of an
infinite extensive energy.

Most importantly, GCR at positive softness uses own-sign
source masses and a complete annealed bond score.
The physical field and the own-sign field have different
conditional radial kernels and derivative terms.
TMM30 is not silently substituted for that geometric
response. A complete paired radial/sign response argument
would be needed to make such a transfer. The endpoint
Ising merger result TMM17--TMM28 is unconditional on
that separate transfer.

## Sources and remaining work

- [CJN], Federico Camia, Jianping Jiang and Charles M. Newman,
  *Monotonicity of Ursell functions in the Ising model*,
  arXiv:2207.12247v2 (7 March 2023), Theorem 1 and the
  explicit Griffiths--Simon extension immediately following
  Remark 1. The primary PDF was opened directly; the theorem's
  zero-field, pair-ferromagnetic and repeated-label scope was
  read. Only its fourth-order instance is adopted.
- The ordinary GHS source envelope is the retained finite
  Ising/actual-quartic input of [GF](critical-geometric-flow.md)
  and [TMT](two-sided-merger-transport.md). For the Ising
  inequality, Lebowitz's primary
  [*GHS and other Inequalities*](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  Commun. Math. Phys. 35 (1974), 87--92, was also opened.
- [GCR](geometric-cluster-response.md), its positive-flow
  representation and GCR17--GCR23, supplies the retained
  finite response identities. TMM15 gives the general smooth
  test version directly.
- [MPT](merger-palm-transport.md) and
  [TMT](two-sided-merger-transport.md) supply the exact
  predecessor information cost and its static collision-trace
  passage. The new argument pays their endpoint source factor,
  rather than assuming the density bound that previously
  supplied it.
- The current session-6 susceptibility-characteristic and
  session-9 thermal-tangent notes were inspected at starting
  main for their positive pair-direction scope. No new
  critical-threshold or contact-calibration theorem from
  those records is a premise here.

The principal remaining endpoint tasks are the actual
predecessor information budget, velocity/source
decorrelation at the amplified scale, and the
critical/calibration mismatch. At positive softness the
own-sign geometric source still needs its separate
argument. The homogeneous infrared construction and the
original non-Gaussian full conformal-limit target remain
open.

[CJN]: https://arxiv.org/pdf/2207.12247v2
