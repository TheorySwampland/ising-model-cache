# Growing current windows, odd projection, and local physical defects

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
Status: author derivations using the inputs stated below; not
independently reviewed or formally certified. No priority claim.

## 1. Two different growing-window scales

The fixed-window results [CI], [QE], [PR] and [OSC] contain different
information costs. This note tracks those costs instead of replacing
their constants by an unspecified slowly growing diagonal.

Fix \(g_0>0\), and allow \(g\in[g_0,\infty]\). The finite parameters
are the actual critical nearest-neighbor quartic models; infinity
is the original critical nearest-neighbor Ising model. The companion
[UQR1--UQR13][UQR] supplies the common coupling/moment corridor,
spatial estimates and complete-law splitting bound. Those sections,
including the tracked reflected-current lower bound and the
finite-shell proof, were read for this integration. At a single
fixed finite g, the preceding QC/QE inputs suffice instead.

Put \(T_N=\log\log\log N\), at sufficiently large N.
The new conclusions are as follows.

* Complete current records in endpoint windows with at most
  \(c\sqrt{T_N}\) tested edges converge in TV to their one- or
  two-ended IIC limits, with error
  \(C\exp[-cT_N/d]\), where d is the number of tested edges.
  Full incident stars also pay the same-g amplitude/FK record.
* A box of radius \(L\le cT_N^{1/6}\) admits bounded odd endpoint
  insertions, uniformly over all bounded measurable odd functions
  in that box. With a common total influence budget this pays
  whole-field and complete source replacement for an explicit
  growing class of observables.
* Source-free local physical response needs no additive
  deconvolution. A box with \(D_L=O((1+L)^3)\) tested edges has
  signed variation error
  \(\exp(CD_L)N^{-\eta}\), every \(\eta<1/3\).
  Thus \(L=o((\log N)^{1/3})\) is admitted.
  Bounded local defects on this larger class of boxes preserve
  the complete variance-normalized field law, including the
  original Ising model directly.

All comparisons retain the same actual prior and variance.
The slowly growing general class here complements the special
analytic mesoscopic observables proved concurrently in [MBO].
It does not assert a power-law observation radius for every
bounded local odd function.

The source-free local response and endpoint theorems have different
scales because only the latter must recover a sourced current from
an additive vacuum current. No statement below gives mixing
against the complete unbounded exterior of a sourced endpoint.

## 2. Linear-volume exponential count budgets

Let F be any finite edge set, \(d=|F|\), and
\(N_F=\sum_{e\in F}n_e\). Sources have fixed even total
multiplicity \(|A|\le2k\), with arbitrary positions and repeated
labels. UQR1--UQR3 give, uniformly over the family,
\[
 E_{\mathsf P_g^A}e^{tN_F}\le e^{B_k(t)d},\qquad t\ge0,
 \quad
 B_k(t)=t+2S_k^*c_t+\frac{c_t^2}{2g_0},
 \quad c_t=3\beta_+(e^t-1).
 \tag{GWR1}
\]
The same bound passes to the IIC, its translated windows, and
mixtures of the indicated fixed-source laws.

The improvement over QMC6's last line is elementary but relevant:
conditional on the complete parity and amplitudes, the product of
Poisson parity ratios is at most
\[
 \exp\left\{td+(e^t-1)
                    \sum_{ab\in F}J_{ab}r_ar_b\right\}.
\]
The second term is bounded by
\(c_t\sum_{V(F)}r_v^2\), and \(|V(F)|\le2d\).
Apply QMC5 directly to that whole vertex set. There is no
Hölder exponent proportional to d. This argument was found
independently in the concurrent UQR and growing-window work;
UQR3 records their shared uniform input.

No radius or connectedness condition enters GWR1. It therefore
applies to separated unions of endpoint windows. It is an
unconditional estimate for the complete source law, not a
bound after arbitrary revealed count histories.

## 3. A total-degree coefficient estimate

Suppose p,q are probability laws on \(\mathbb N_0^d\) satisfying
\(E_pe^{t|n|_1},E_qe^{t|n|_1}\le e^{B(t)d}\).
Let their generating functions differ by at most \(\delta\)
on the real cube \([0,1]^d\).

If P is a polynomial of total degree at most m, then
\[
 \sum_n|[z^n]P|
 \le 2^d\binom{m+d}{d}7^m\|P\|_{[0,1]^d}
 \le4^d14^m\|P\|_{[0,1]^d}.
 \tag{GWR2}
\]
Indeed expand \(P((1+t)/2)\) in tensor Chebyshev polynomials.
Only multi-indices of total degree at most m occur: the
one-variable change of basis is triangular in each coordinate.
Every coefficient has absolute value at most \(2^d\|P\|_\infty\);
the coefficient norm of \(T_j(2z-1)\) is at most \(7^j\), as
in QSI14. There are \(\binom{m+d}{d}\) allowed indices, and
this binomial is at most \(2^{m+d}\). The exponent of 14 in
GWR2 is m, not dm.

Truncate the difference generating function at total count m.
Its coefficient tail and its uniform truncation error on the
real cube are both at most \(2e^{B(t)d-t(m+1)}\). Hence
\[
 2\|p-q\|_{\rm TV}
 \le4^d14^m\delta+
       2(4^d14^m+1)e^{B(t)d-t(m+1)}.
\]
For each \(0<\theta<1\), choose a fixed
\(t>\log(14)/(1-\theta)\), then
\(m=\lfloor t^{-1}\log(1/\delta)\rfloor\).
Enlarging the constant for the small-m range gives
\[
 \boxed{\quad
       \|p-q\|_{\rm TV}\le e^{C_\theta d}\delta^\theta .
       \quad}
 \tag{GWR3}
\]
The constant depends on the indicated fixed exponential budget
at t, but not on the number or positions of the coordinates.
If \(\delta=0\), let m increase in the preceding estimate.
GWR1 therefore makes GWR3 uniform in g and fixed source count.

## 4. Additive deconvolution with the dimension exposed

Let P,Q,R be laws on \(\mathbb N_0^d\), \(d\ge1\), satisfying
\[
 R(0)\ge e^{-Ad},\qquad
 E_Pe^{|n|_1},E_Qe^{|n|_1}\le e^{Bd}.
\]
Write \(\epsilon=\|P*R-Q*R\|_{\rm TV}\).
CI's proof uses the complex polydisc of radius
\(\rho=R(0)/2\). On that polydisc the noise generating
function has absolute value at least \(R(0)/2\).
Thus every coefficient of P-Q is at most
\(4\epsilon e^{Ad}\rho^{-|n|_1}\).
Summing through total count m and using
\(\binom{m+d}{d}\le2^{m+d}\) gives
\[
 \boxed{\quad
 \|P-Q\|_{\rm TV}
 \le 2\epsilon e^{C_A d(m+1)}
                  +2e^{Bd-m},\qquad m\ge0 .
 \quad}
 \tag{GWR4}
\]
The zero-free radius really does shrink exponentially in d;
it has not been replaced by a dimension-independent radius.

Let \(U=\log(1/\epsilon)\). Choose
\(m=\lfloor U/(2C_A d)\rfloor\).
If \(U\ge C_*d^2\), with \(C_*\) sufficiently large in terms
of A,B, both terms in GWR4 are bounded by
\[
 \boxed{\quad
       \|P-Q\|_{\rm TV}\le C\exp(-cU/d).
       \quad}
 \tag{GWR5}
\]
The same conclusion holds at \(\epsilon=0\) by letting m
increase. The bounded-U range can always use the trivial
bound one. For actual vacuum records UQR4 supplies A, and
GWR1 at t=1 supplies B. For a product of two IIC marginals,
the two logarithmic moment budgets add and still equal Bd.

GWR4 is useful independently of the particular rates below.
It states exactly which complete-law error and count/atom
budgets an increasing-dimensional recovery must pay.

## 5. Keep both endpoint marginals convolved until the final recovery

Let F,J be edge windows contained in \(D(B_L)\), the edges
incident to \(B_L\). Write \(d=|F|+|J|\), and assume
\[
 L+2\le c_1(\log N)^{1/4},\qquad
             1\le d\le c_2\sqrt{T_N}.
 \tag{GWR6}
\]
The constants are chosen below; in particular the windows
stay strictly inside the hole in UQR12's intermediate support.

Set \(V_F=\mathsf P_g^0|_F\), and use the corresponding
notation for J and its translate. UQR13 gives the complete
splitting error
\(\epsilon_N=C(\log\log N)^{-1/2}\), the common inner and
outer source radii, and a weight error
\(w_N=CN^{-1/8}\log N\).

QE7--QE9's real-cube subtraction is valid for arbitrary finite
windows before its coefficient extraction. Each vacuum budget
is at most \(Cd^2N^{-2}\). The source-response budget in the
nearer split-current bulk window is at most
\(Cd(\log N)^{-1/16}\): use the uniform UD response exponent
\(1/4<1/3\) at each tested edge, whose distance from both
sources is at least \(c(\log N)^{1/4}\). Translating the
edge endpoints gives this bound with no L-dependent constant.
The other bulk window has the smaller \(CdN^{-1/4}\) budget.
GWR3, say with \(\theta=1/2\), therefore bounds all these
count-law errors by
\[
 q_{N,d}\le C e^{Cd}(d+1)^2(\log N)^{-c_3}.
\]
Under GWR6, \(q_{N,d}+w_N=o(\epsilon_N)\), uniformly in g,
the tested windows and the remote endpoint direction.

The important order of operations is the following. On one
endpoint window define
\[
 Q_{N,\infty,F}
 =\sum_{u\in S_{g,N}}\alpha_{g,N,\infty}(u)
                             \mathsf P_g^{0u}|_F .
\]
Project UQR13 to F and replace the source-free split current
there by \(V_F\). Keep that vacuum convolved. Then, holding
N and its finite F fixed, send the remote endpoint to infinity
using the already identified CI/CQ IIC. This proves
\[
 \begin{split}
 \|Q_{N,\infty,F}*V_F-I_g|_F*V_F\|_{\rm TV}
                  &\le\epsilon_N+q_{N,d},\\
 \sup_{|y|\ge N}
 \|\mathsf P_g^{0y}|_F*V_F-I_g|_F*V_F\|_{\rm TV}
                  &\le C(\epsilon_N+q_{N,d}+w_N).
 \end{split}
 \tag{GWR7}
\]
Each parameter is held fixed in this limiting step; the
right side is common before taking a supremum over g.
No inversion has yet been used.

For two windows, apply the finite QE factorization inside
each of the two independent split colors and then add them.
The resulting mixture has factors
\[
 [\mathsf P_g^{0u}|_F*V_F]
       \otimes
 [\tau_y\mathsf P_g^{uy}|_{J+y}*V_J].
\]
Since \(|y-u|\ge N/2\), apply the *convolved* one-window
bound GWR7 to the second factor. Apply the first line of
GWR7 to the mixture of the first factors. Thus the summed
current law is within \(C(\epsilon_N+q_{N,d}+w_N)\) of
\((I_g|_F*V_F)\otimes(I_g|_J*V_J)\).
The vacuum two-window law is within \(q_{N,d}\) of
\(V_F\otimes V_J\), by the same vacuum PGF estimate and
GWR3. Replace the product vacuum by that actual vacuum.
Only now apply GWR5, once, in dimension d.

Consequently, after reducing \(c_2\) in GWR6,
\[
 \boxed{\quad
 \sup_{\substack{g\in[g_0,\infty]\\|y|_\infty\ge N}}
 \|\mathsf P_g^{0y}|_{F,J+y}
                     -I_g|_F\otimes I_g|_J\|_{\rm TV}
       \le C\exp(-cT_N/d).
 \quad}
 \tag{GWR8}
\]
The one-window assertion follows from GWR7 and the same
single inversion. At the maximal permitted dimension the
bound is \(C\exp(-c\sqrt{T_N})\).
Inverting each endpoint first would lose an unnecessary
second factor of d in this information step.

For growing vertex windows include all their incident stars
in F,J. Conditional on these counts, their radial laws are
the exact product kernels with the root source exponent one;
internal FK sprinkling uses those same radii and counts.
The kernels agree in both laws at the same g. TV contracts,
so GWR8 holds also for the complete local count/radial/FK
record. In particular, with
\[
 D_L:=1+2|D(B_L)|\le 1+12|B_L|,
 \qquad D_L^2\le cT_N,
 \tag{GWR9}
\]
two entire boxes of radius \(L\le c'T_N^{1/6}\) are admitted.
This is not a comparison of continuous amplitudes with
point masses across different g.

## 6. Bounded physical insertions have exponential-volume cost

To pass from count records to arbitrary bounded physical
functions, their actual insertion cost must be tracked.
Fix a nearest-neighbor spanning tree of \(B_L\), containing
0. For every even set E in that box, its unique tree T-join
has each edge multiplicity zero or one and boundary E.
Every vertex degree of that T-join is at most six. The tree
has at most \(|B_L|-1\) edges.

For an odd \(B\subset B_L\), use that T-join for
\(E=B\triangle\{0\}\) in CI19. For a bounded odd O with
\(\|O\|_\infty\le M\), all radial Walsh coefficients are
bounded by M. On the event \(n\ge m_B\), the complete
insertion mark is bounded in absolute value by
\[
 C^{D_L}\prod_{e:\,(m_B)_e=1}n_e .
\]
This follows from the downward moment ratios, the positive
lower coupling bound and
\(\sum_vd_v(m_B)=2|m_B|\); the extra root exponent costs
one further bounded ratio. The deleted radial kernel
evaluates a function bounded by M. Summing at most
\(2^{|B_L|}\) Walsh terms gives, for every fixed q,
\[
 \boxed{\quad
 \|\tau_O\|_{L^q(\mathsf P_g^{0y})}
       +\|\tau_O\|_{L^q(I_g)}
                      \le M e^{C_qD_L}.
 \quad}
 \tag{GWR10}
\]
For example \(n^q\le C_qe^n\) applied to each used edge,
followed by GWR1, proves the moment bound directly.
The same bound holds with any further fixed source packet
outside the box. Its constants depend on the total source
count, not its positions. Products of marks in two disjoint
endpoint boxes have the corresponding sum of volume costs.

The exact CI20/CI23 identities and Hölder for the difference
of the two current laws now give the physical endpoint
comparison. Choose q=4, use GWR8, and reduce the constant
in \(D_L^2\le cT_N\) so that the \(e^{C_qD_L}\) factor is
absorbed by the negative exponential. Uniformly over all
bounded measurable odd O,P on \(B_L\), of norm at most one,
\[
 \boxed{\begin{split}
 \sup_{g,\ |y|\ge N}
 \left|\frac{\mu_g(O_0\phi_y)}{G_g(y)}-\ell_g(O)\right|
       &\le C e^{-cT_N/D_L},\\
 \sup_{g,\ |y|\ge N}
 \left|\frac{\mu_g(O_0P_y)}{G_g(y)}
                          -\ell_g(O)\ell_g(P)\right|
       &\le C e^{-cT_N/D_L}.
 \end{split}}
 \tag{GWR11}
\]
Larger fixed sup-norm bounds only change the constant.
There is no unspecified weighted-TV claim hidden in this
step: GWR10 is the budget for exactly the physical marks used.
General growing subquartic exponential envelopes are not
included in GWR11.

## 7. A genuine growing class of whole fields and source experiments

Let \(L=L_R\), with \(D_{L_R}^2\le cT_R\) and
\(T_R=\log\log\log R\). At each g,R,x choose a deterministic
odd local function \(O_{g,R,x}\) on \(B_{L_R}\).
Assume that at each g,R there is a common nonnegative
influence array \(a_{g,R,u}\), supported there, such that
\[
 |O_{g,R,x}(\phi)-O_{g,R,x}(\phi^{[u]})|
       \le2a_{g,R,u},
 \qquad
 \sum_ua_{g,R,u}\le M .
 \tag{GWR12}
\]
Here \(\phi^{[u]}\) changes only the sign at u.
The common array may vary with g and R; no regularity in x
is required. Global oddness and finite support imply
\(\|O_{g,R,x}\|_\infty\le M\).
A single translated observable at each scale satisfies this
condition whenever its total sign-flip influence is bounded.

Let \(c_{R,g}=V_{R,g}^{-1/2}\), and define
\[
 Z_{R,g}=c_{R,g}\sum_x
   [O_{g,R,x}(\tau_x\phi)-\ell_g(O_{g,R,x})\phi_x]\delta_{x/R}.
\]
OSC8--OSC14 and UQR's uniform constants give Gaussian
envelopes for these fields, with constants depending on M,
not on \(L_R\). In particular their coefficients are bounded
uniformly. GWR11 gives the mixed residual covariance bound
at every separation at least \(R^{1/4}\).

For the near pairs use the uniform one-site second moments.
The coarse critical bounds and cube overlap give
\(V_{R,g}\ge cR^4\), uniformly in the family. Thus for
Schwartz f,
\[
 E|Z_{R,g}(f)|^2
 \le C_M\|f\|_{\mathcal H}^2
       [R^{-1/4}+\exp(-cT_R/D_{L_R})].
 \tag{GWR13}
\]
The near contribution is
\(O(R^3R^{3/4}/V_{R,g})\); the far contribution is summed
against the absolute-coefficient physical covariance budget.
The condition at \(R^{1/4}\) is met after a fixed reduction
of the allowed constant, since \(T_{R^{1/4}}\sim T_R\).

Hermite summation as in AO/OSC and interpolation with the
uniform Gaussian moments therefore prove, for every fixed p,
\[
 \boxed{\quad
 \sup_g\|Z_{R,g}\|_{L^p(\mu_g;\mathscr H_{-6})}
       \le C_{p,M}\exp(-c_{p,M}T_R/D_{L_R}).
 \quad}
 \tag{GWR14}
\]
Polynomial powers of R from the near term are smaller than
the displayed error at sufficiently large R. This includes
the explicit radius \(L_R=c(\log\log\log R)^{1/6}\).
The coefficient \(\ell_g(O_{g,R,x})\) is allowed to evolve
with g,R,x; no claim that those coefficients are constant
under spatial rescaling is made.

For a fixed finite source family, let A be its odd-observable
field action and B the calibrated physical linear action.
OSC's Gaussian domination, exact normalizers, interpolation
identity and common-density coupling now give, on compact
source sets,
\[
 \begin{split}
 |\log Z_A-\log Z_B|+\|\mu_A-\mu_B\|_{\rm TV}
    &\le C e^{-cT_R/D_{L_R}},\\
 D(\mu_A\Vert\mu_B)+D(\mu_B\Vert\mu_A)
    &\le C e^{-c'T_R/D_{L_R}} .
 \end{split}
 \tag{GWR15}
\]
These are TV and entropy of the full tilted configuration
laws. Entire generating functions and fixed derivatives
converge uniformly on compact complex source sets.
The whole-field comparisons under the genuine tilts and
their fixed-order Wasserstein consequences follow by the
same uniform likelihood-moment estimates.

The common envelope in GWR12 is intentional. Bounds on the
total influence of each unrelated row do not themselves
give the convolution envelope used by OSC. Nor does this
theorem establish closure of the evolving critical action.

## 8. Larger source-free windows for complete physical response

Let W be contained in \(B_L\), and let A be an even physical
source list of fixed mass at most \(2k\), supported outside
\(B_N\), with \(L+2\le N/4\). Define the complete signed
local physical marginal
\(\lambda_{A,W}(F)=\mu_g(\phi_AF)/H_{A,g}\).
The normalizer \(H_{A,g}>0\) is retained.

The QMC/UD real-cube estimate for the tested count stars has
budget \(CD_LN^{-\eta_0}\), every \(\eta_0<1/3\).
GWR3 gives count TV at most
\(e^{CD_L}N^{-\eta_0\theta}\).
For every even Walsh subset of W, use its tree T-join in
PR18. The same argument as GWR10 bounds the resulting
polynomial count mark by \(e^{C_qD_L}\) in every fixed
\(L^q\). Its deleted radial kernel has norm at most one
on the unit ball of bounded physical tests. Hölder, the
at most \(2^{|W|}\) Walsh terms, and choices of
\(\eta_0,\theta,q\) with an exponent reserve give
\[
 \boxed{\quad
 \sup_{\substack{g,\ |A|\le2k,\ {\rm supp}A\subset B_N^c\\
                         |F|\le1,\ F\ {\rm local\ on}\ W}}
 |\lambda_{A,W}(F)-\mu_g(F)|
              \le e^{C_{g_0,k,\eta}D_L}N^{-\eta},
             \qquad 0<\eta<\tfrac13 .
 \quad}
 \tag{GWR16}
\]
This is a signed variation estimate for every bounded
physical test, not only local monomials or count records.
All physical radii and all Walsh terms remain present.

In particular \(D_{L_N}=o(\log N)\) preserves every strict
power below \(N^{-1/3}\), after an arbitrarily small exponent
loss. A sufficiently small multiple of \(\log N\) is also
allowed for any prescribed source count and weaker exponent,
with the explicit inequality
\(C_{g_0,k,\eta}D_L<(\eta-\eta')\log N\).
For boxes this is the radius
\(L_N=o((\log N)^{1/3})\).
No deconvolution cost enters this source-free theorem.

### 8.1 The odd packet channel uses one local physical anchor

For an odd bounded F on W and an odd external physical
source list A, use the same CI19 mark rooted at 0 but under
the positive current with sources \(A+\delta_0\).
The finite shift proves the exact identity and its bound
\[
 \mu_g(F\phi_A)
       =H_{A+\delta_0,g}\,
                    E_{\mathsf P_g^{A+\delta_0}}\tau_F,
 \qquad
 |\mu_g(F\phi_A)|
       \le \|F\|_\infty e^{C_{k}D_L}H_{A+\delta_0,g}.
 \tag{GWR17}
\]
This requires all labels of A outside the insertion box;
they can coincide with one another. The source multiplicity
in the moment estimate is fixed, independent of \(|W|\).
It avoids replacing F by a physical packet with \(|W|\)
additional labels and paying its growing Wick-pairing count.
Odd source moments themselves are zero and are never used
as denominators.

## 9. Growing bounded defects preserve the complete physical field

Let \(D_{L_R}=o(\log R)\). Let F range over every bounded
function of \(\phi_{B_{L_R}}\), with \(|F|\le1\).
For each fixed n and Schwartz functions \(f_1,\ldots,f_n\),
the LD remote-packet argument, now with GWR16--GWR17,
gives for every \(\zeta<1/6\)
\[
 \boxed{\quad
 \left|\mu_g\!\left(F\prod_{j=1}^n\Phi_{R,g}(f_j)\right)
       -\mu_g(F)\mu_g\!\left(\prod_{j=1}^n\Phi_{R,g}(f_j)\right)
       \right|
 \le C_{n,\mathbf f,\zeta}
              e^{C_{n,\zeta}D_{L_R}}R^{-\zeta}.
 \quad}
 \tag{GWR18}
\]
The bound is uniform in g and F. Here the physical field
uses its own actual reference variance.

For completeness, the near source region can be \(B_{R^{1/2}}\).
Its field contribution has every fixed \(L^p\) norm
\(O(R^{3/2}V_{R,g}^{-1/2})=O(R^{-1/2})\).
For even n, GWR16 on the remaining source list gives
\(e^{CD_{L_R}}R^{-\eta/2}\), as in LD10.

For odd n, apply GWR17 to the odd part of F and use Wick
on the fixed list \(A+\delta_0\). At least one pair connects
the anchor 0 to a remote source. Its complete normalized
sum satisfies
\[
 V_{R,g}^{-1/2}\sum_x|f(x/R)|G_g(x)
 \le C_f\frac{\chi_g(R)}{\sqrt{R^3\chi_g(R)}}
 \le C_fR^{-1/2}.
\]
The first inequality uses cube overlap for the reference
variance and the sliding susceptibility bound to sum the
Schwartz tails; the second uses \(\chi_g(R)\le CR^2\).
All other pair sums are controlled by the physical Gaussian
envelope. This proves the odd channel, with the stronger
factor \(e^{CD_{L_R}}R^{-1/2}\). The near-region telescoping
terms use \(|F|\le1\), so their constants have no volume cost.
Choosing \(2\zeta<\eta<1/3\) proves GWR18.

Every fixed mixed moment therefore decouples when
\(D_{L_R}=o(\log R)\). Uniform Gaussian field moments and
\(|F|\le1\) allow finite-source generating functions and
their fixed derivatives to be approximated by these moments,
uniformly on compact complex source sets. No control of
the growth of \(C_{n,\zeta}\) with n is needed for that
qualitative complete-source passage.

In particular let \(B_R\) be any measurable local potential
supported on \(B_{L_R}\), with \(\|B_R\|_\infty\le M\).
For fixed physical source vector \(T_{R,g}\) and compact
real h, retain the actual tilted measure
\[
 \frac{d\mu_g^{B_R,h}}{d\mu_g}
    =\frac{\exp(B_R+h\cdot T_{R,g})}
           {\mu_g\exp(B_R+h\cdot T_{R,g})}.
 \tag{GWR19}
\]
Its likelihood has every fixed uniformly bounded moment,
by the Gaussian envelope and Jensen's lower bound
for the normalizer. GWR18 and the complete-source passage
show that the local factor and the physical-source
normalizer asymptotically separate. The finite-Hermite
approximation and tightness argument of LD18--LD24 then gives
\[
 \boxed{\quad
 \sup_{\substack{g\in[g_0,\infty],\ \|B_R\|_\infty\le M\\
                                  h\in K}}
 W_p^{\mathscr H_{-7}}\!
 \left(\mathcal L_{\mu_g^{B_R,h}}(\Phi_{R,g}),
       \mathcal L_{\mu_g^{0,h}}(\Phi_{R,g})\right)
                       \longrightarrow0,\qquad p<\infty .
 \quad}
 \tag{GWR20}
\]
Uniform higher moments supply the Wasserstein uniform
integrability. The same argument pays uniform local/field
independence against bounded local tests and bounded
Lipschitz full-field tests.

Thus a growing bounded defect of radius
\(o((\log R)^{1/3})\) is invisible to the complete normalized
field at every fixed Wasserstein order. Its microscopic
configuration law need not approach the unperturbed law
in TV. The supremum bound on the *whole* defect potential
is retained; no assertion about an extensive potential of
uniformly bounded local terms is inferred from GWR20.

## 10. Scope and continuation

The quantitative information estimates are GWR1--GWR5.
Their combination with a single final endpoint inversion
is what gives the explicit \(T^{1/6}\) general box radius.
Tree T-joins pay the actual physical insertion cost rather
than identifying a raw current-TV statement with physical
variation. The source-free GWR16 has the larger logarithmic
volume budget because it does not perform that inversion.

All statements apply separately inside each actual critical
model, uniformly through the hard endpoint. They do not
construct a common macroscopic law for distinct priors,
control the complete sourced exterior, or establish closure
of a strong coarse action under spatial rescaling. Arbitrary
unbounded observables on growing supports need additional
radial-envelope budgets. Arbitrary extensive even defects
need their thermally calibrated response. The companion [TPI]
proves that the raw terminal conditional predictor escapes every
fixed positive weighted influence ball in coarse coordinates;
the common influence condition here is not automatic for that
spatial transformation.

The concurrent unit 6 growing-pin-response note and unit 10
boundary-predictability-transfer/corridor-response-reduction
notes were consulted for scope at the starting snapshot.
Their growing parameters are respectively ordinary pin time
and collective boundary/corridor response; none is used as
an input for the count-window inversion here.

[CI]: quartic-current-limit-identification.md
[QE]: quartic-endpoint-mixing.md
[PR]: pinned-current-physical-response.md
[OSC]: odd-source-contraction.md
[UQR]: uniform-quartic-rates.md
[QC]: quartic-splitting-concentration.md
[QMC]: quartic-multisource-comparison.md
[LD]: local-defect-field-decoupling.md
[CQ]: compact-quartic-projection.md
[QSI]: quartic-source-cluster-intrusion.md
[MBO]: mesoscopic-odd-observations.md
[TPI]: terminal-predictor-influence.md
