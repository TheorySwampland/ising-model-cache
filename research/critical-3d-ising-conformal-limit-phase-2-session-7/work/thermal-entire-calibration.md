# Complete-source thermal calibration and a finite moment budget

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations using the newly paid thermal source
bound in [TMM](thermal-merger-moments.md); not independent review,
formal certification or a priority claim.

A variance-calibration coefficient must be accurate at the inverse
thermal-response scale. Previously a two-source bound did not itself
pay the same claim for complete complex sources. TMM's actual Ising
thermal envelope now pays that extension.

It also gives a quantitative finite-moment route to an entire-source
response estimate. For a localized score of volume order \(R^d\),
one needs only \(K\) even orders with
\(K\) slightly larger than \(d\log R/\log\log R\), provided their
weighted response errors have been controlled. The Taylor remainder
then vanishes absolutely, including the thermal amplification.

The low-order errors themselves remain a physical task. An exact
finite ferromagnetic Ising example below cancels any prescribed
finite list of moments but leaves a nonzero entire response.

## 1. Actual finite Ising sources and pair directions

On a finite graph use zero-field ferromagnetic Ising with arbitrary
nonnegative pair couplings. Missing tested pairs may be included as
edges of coupling zero. Differentiation in their positive direction
is the analytic one-sided derivative at zero.

Take real source lists \(w_0,w_1,\ldots,w_m\), with \(w_0\ge0\),
and assume one common pointwise majorization:
\[
 S_j=\sum_xw_{j,x}\sigma_x,\qquad
 W=ES_0^2>0,\qquad X_j=S_j/\sqrt W,\qquad
 \sum_{j=1}^m|w_{j,x}|\le M w_{0,x}.
 \tag{TEC1}
\]
The reference source can be included in the tested list by increasing
\(M\). For a fixed compactly supported continuum source family this
is achieved by choosing a nonnegative bump covering its support.
For other sources the actual majorant and variance ratios must
be retained; a fixed compact bump is not asserted to dominate all
Schwartz functions.

Let
\[
 \begin{gathered}
 A=\sum_e a_e\sigma_{u_e}\sigma_{v_e},\quad
 B=\sum_e b_e\sigma_{u_e}\sigma_{v_e},\quad b_e\ge0,\quad
 C=\sum_e |a_e|\sigma_{u_e}\sigma_{v_e},\\
 \alpha=\operatorname{Cov}(A,X_0^2),\quad
 \gamma=\operatorname{Cov}(B,X_0^2)>0,\quad
 \rho=\operatorname{Cov}(C,X_0^2)\ge|\alpha|,\qquad
 k_0=\alpha/\gamma .
 \end{gathered}
 \tag{TEC2}
\]
The last inequality is GKS and linearity. Constant diagonal pair
terms can be omitted. All displayed derivatives hold \(w_j\) and
the numerical value \(W\) fixed; they are not derivatives of a
running normalization.

The positive direction \(B\) can be spatially localized. Nothing
here assumes that it is the entire homogeneous energy or that
\(\gamma\) has a finite thermodynamic limit for that homogeneous
choice.

## 2. The paid analytic envelope

The only new external theorem behind this step is the
Camia--Jiang--Newman monotonicity of even Ursell functions:
at zero field, the derivative of the fourth cumulant in any
nonnegative pair direction is nonpositive. It holds on every
finite ferromagnetic Ising graph, with repeated source indices
allowed. [TMM](thermal-merger-moments.md) applies this theorem
again after a positive quadratic source tilt; its complete
interpolation proof gives
\[
 0\le\operatorname{Cov}(B,e^{uX_0^2})
          \le u\gamma(1-2u)^{-3/2},
       \qquad 0<u<1/2 .
 \tag{TEC3}
\]
This does not result from differentiating ordinary Gaussian
domination. The quadratic tilt remains a ferromagnetic pair model,
and its fourth-cumulant monotonicity is the extra input.

At \(u=1/4\), expand both sides using the nonnegative moment
derivatives supplied by GKS. Each summand separately is bounded,
so for every \(k\ge1\),
\[
 \boxed{
 0\le\operatorname{Cov}(B,X_0^{2k})
       \le\frac{\gamma}{\sqrt2}\,4^k k!.}
 \tag{TEC4}
\]
Odd covariances vanish by global spin flip. The same bound holds
with \(C,\rho\) in place of \(B,\gamma\).

Every covariance of a spin monomial with a positive pair score
is nonnegative. Taking absolute values of source coefficients
therefore reduces signed and mixed moments to the positive
majorant in TEC1. On the polydisc \(|z_j|\le H\), write
\(Z=\sum_jz_jX_j\). Since
\(k!/(2k)!\le 1/(2^k k!)\), TEC4 yields
\[
 \boxed{
 \sup_{|z_j|\le H}|\operatorname{Cov}(B,e^Z)|
 \le\frac{\gamma}{\sqrt2}
       \big(e^{2M^2H^2}-1\big).}
 \tag{TEC5}
\]
For \(A\), replace \(\gamma\) by \(\rho\). This bound includes
all fixed complex source derivatives by Cauchy's formula on a
larger polydisc. It is uniform in the graph and pair couplings
after the actual response scale is factored out.

For a single reference source the own-variance normalized
thermal response is
\[
 \begin{split}
 \mathscr C(B;z)
 &=\operatorname{Cov}(B,e^{zX_0})
     -\frac{\gamma}{2}E[zX_0e^{zX_0}],\\
 |\mathscr C(B;z)|
 &\le C\gamma |z|^4e^{C|z|^2}.
 \end{split}
 \tag{TEC6}
\]
The degree-two coefficient cancels exactly. To prove the bound,
use TEC4 for the first series and ordinary GHS Gaussian moments
for the second, and start their difference at degree four.
This statement does not make the normalized thermal response
small when \(\gamma\) grows.

The positive quadratic interpolation also applies directly to
physical lattice quartic sources, because it retains nonnegative
pair couplings and only changes onsite quadratic coefficients.
TMM invokes the published Griffiths--Simon extension on precisely
that scope. TEC3--TEC5 then retain the actual physical response
scale. They do not identify that derivative with the complete
soft sign/bond derivative in GCR.

## 3. Complete-source calibration stability

Define the actual entire determinant and calibrated response
\[
 \begin{split}
 \mathcal D(z)
  &=\gamma\operatorname{Cov}(A,e^Z)
       -\alpha\operatorname{Cov}(B,e^Z),\\
 F(z)&=\operatorname{Cov}(A-k_0B,e^Z)
                          =\mathcal D(z)/\gamma .
 \end{split}
 \tag{TEC7}
\]
There is no approximation or division by an unnormalized
source variance in this identity.

For any other coefficient \(k\), TEC5 pays the exact difference:
\[
 \boxed{
 \sup_{|z_j|\le H}
 |\operatorname{Cov}(A-kB,e^Z)-F(z)|
 \le\frac{\gamma|k-k_0|}{\sqrt2}
           (e^{2M^2H^2}-1).}
 \tag{TEC8}
\]
Thus the variance-level precision suffices on every fixed complex
source compact. No further response-biased density assumption,
endpoint density against Lebesgue measure, or thermal entire-source
bound is needed at this Ising pair-direction scope.

For a sequence of experiments, the following are equivalent:

1. Some coefficients \(k_R\) make the reference second-moment
   response and all the declared complete-source responses tend
   to zero, uniformly on their fixed complex compacts.
2. The canonical coefficient \(k_{0,R}\) makes those complete
   responses tend to zero.
3. \(\mathcal D_R(z)/\gamma_R\to0\) on those compacts.

Indeed the reference response is
\[
 \operatorname{Cov}(A-kB,X_0^2)
             =-\gamma(k-k_0).
 \tag{TEC9}
\]
It forces \(k-k_0=o(1/\gamma)\), and TEC8 proves the rest.
Replace convergence to zero by boundedness to obtain the
corresponding \(O(1/\gamma)\) statement.
If the tested analytic family contains the reference source,
uniform convergence or boundedness on a nontrivial complex disc
already controls TEC9 by Cauchy's formula.

The reference clause cannot be discarded when only normalized
shape responses are tested: they all have an automatic zero
reference quadratic coefficient. At the canonical coefficient,
however,
\[
 \mathscr C(A;Z)-k_0\mathscr C(B;Z)
              =\operatorname{Cov}(A-k_0B,e^Z)=F(z),
 \tag{TEC10}
\]
because its reference variance derivative is exactly zero.

This closes the additional complete-source coefficient-stability
obligation isolated in session 9 TT33--TT34. The response
determinant itself is still not estimated. The reference exterior
and any coefficient comparison between distinct calibrations
also remain separate tasks.

## 4. A growing finite list of moments pays the analytic tail

For the next statements work at the canonical coefficient and
put \(Q=A-k_0B\). Let \(K\ge1\), and define the actual Taylor
polynomial by total degree,
\[
 P_K(z)=
 \sum_{\substack{\boldsymbol n\in\mathbb N_0^m\\
                    2\le|\boldsymbol n|\le2K}}
      \frac{z^{\boldsymbol n}}{\boldsymbol n!}
             \operatorname{Cov}(Q,X^{\boldsymbol n}).
 \tag{TEC11}
\]
Terms of odd total degree vanish. In the single-reference
experiment the degree-two term also vanishes; other two-source
entries need not do so.

An explicit sufficient finite certificate is
\[
 \mathcal E_K(H)=
 \sum_{\substack{\boldsymbol n\in\mathbb N_0^m\\
                    2\le|\boldsymbol n|\le2K}}
      \frac{H^{|\boldsymbol n|}}{\boldsymbol n!}
             |\operatorname{Cov}(Q,X^{\boldsymbol n})|.
 \tag{TEC12}
\]
It bounds the supremum of \(P_K\) on the polydisc. A sharper
direct bound on that polynomial can replace this absolute sum.

For the remaining coefficients, use the positive score
\(C+|k_0|B\). Its reference response is
\(\rho+|k_0|\gamma=\rho+|\alpha|\le2\rho\).
The majorant argument giving TEC5 therefore gives the explicit
Poisson tail
\[
 \boxed{
 \sup_{|z_j|\le H}|F(z)-P_K(z)|
       \le \sqrt2\,\rho
             \sum_{k>K}\frac{(2M^2H^2)^k}{k!}.}
 \tag{TEC13}
\]
For \(b=2M^2H^2\), the exponential-series remainder and
\((K+1)!\ge((K+1)/e)^{K+1}\) show
\[
 \begin{split}
 \sup_{|z_j|\le H}|F(z)|
 &\le\mathcal E_K(H)
    +\sqrt2\,\rho e^b\frac{b^{K+1}}{(K+1)!}\\
 &\le\mathcal E_K(H)
    +\sqrt2\,\rho e^b
                  \left(\frac{eb}{K+1}\right)^{K+1}.
 \end{split}
 \tag{TEC14}
\]
This is an absolute response estimate. The actual amplification
\(\rho\) has not been removed by normalization.

For example, let \(R\to\infty\), fix \(\delta>0\), and set
\[
 L_R=\log(e+R+\rho_R),\qquad
 K_R=\left\lceil
           (1+\delta)\frac{L_R}{\log(e+L_R)}
                                      \right\rceil .
 \tag{TEC15}
\]
Then the tail in TEC14 tends to zero for every fixed \(M,H\).
Indeed
\((K_R+1)\log(K_R+1)-O_{M,H}(K_R+1)-\log\rho_R
 \ge\delta L_R-o(L_R)\).
The \(R\) term ensures \(K_R\to\infty\) even if \(\rho_R\)
stays bounded.

### Localized Ising scores have an explicit volume bound

Since \(X_0^2\ge0\) and \(EX_0^2=1\), every finite Ising
experiment has
\[
 0\le\rho_R
   =\operatorname{Cov}(C_R,X_0^2)
       \le2\|C_R\|_\infty
       \le2\sum_e|a_{R,e}|.
 \tag{TEC16}
\]
Thus for a bounded finite-range score profile supported on a
radius-\(R\) region of \(\mathbb Z^d\),
\(\rho_R\le C R^d\). For every fixed \(\delta>0\), a sufficient
explicit choice is
\[
 \boxed{
 K_R=\left\lceil
       (d+\delta)\frac{\log R}{\log\log R}
       \right\rceil
 \quad\text{for sufficiently large }R.}
 \tag{TEC17}
\]
In the present dimension \(d=3\), the coefficient is \(3+\delta\).
The highest tested degree is \(2K_R\), not \(K_R\).
For a fixed number \(m\) of sources, the number of mixed entries
up to that degree is polynomial in \(K_R\); their weighted total
error in TEC12 must still be paid.

If \(\mathcal E_{K_R}(H)\to0\), TEC14 proves the desired complete
response estimate. Taking the certificate on a larger polydisc
also pays every fixed source derivative.
This does not infer a growing-order certificate from convergence
of each fixed-order response, nor from two-point calibration.

## 5. Exact finite Ising obstruction to a fixed moment cutoff

Fix an integer \(K\ge1\), put \(n=K+1\), and take \(n\) disjoint
edges with identical strictly positive coupling \(j\).
On edge \(i\), let the two spins be \(\sigma_i,\tau_i\), and
use the positive source
\(S=\sum_{i=1}^n\sqrt i\,(\sigma_i+\tau_i)\).
Write \(t=\tanh j\), \(W=ES^2\), \(X=S/\sqrt W\).

For one pair the source generating function is exactly
\[
 M_j(y)=
 \frac{(1+t)\cosh(2y)+1-t}{2},\qquad
 Ee^{zX}=\prod_{i=1}^nM_j(\sqrt i\,z/\sqrt W).
 \tag{TEC18}
\]
The logarithmic derivative in that edge coupling is
\[
 r_j(y)=\partial_j\log M_j(y)
  =\frac{(1-t^2)(\cosh(2y)-1)}
           {(1+t)\cosh(2y)+1-t}
   =\sum_{k\ge1}d_k(j)y^{2k}
 \quad\text{near }0 .
 \tag{TEC19}
\]
At \(j=0\), it is \(\tanh^2y\). Every coefficient
\(d_k(0)\) is nonzero. One elementary proof writes
\(\tanh y=\sum_{l\ge1}(-1)^{l-1}b_l y^{2l-1}\):
the equation \((\tanh y)'=1-\tanh^2y\) gives \(b_1=1\)
and positive recursive coefficients \(b_l\).
For this fixed \(K\), choose \(j>0\) sufficiently small
that \(d_n(j)\ne0\).

Let
\[
 q_i=(-1)^i\binom ni,\qquad
 Q=\sum_{i=1}^nq_i\sigma_i\tau_i .
\]
The finite-difference identities are
\[
 \sum_{i=1}^nq_i i^k=0\ (1\le k<n),\qquad
 \sum_{i=1}^nq_i i^n=(-1)^n n! .
 \tag{TEC20}
\]
Keeping \(W\) fixed when differentiating the source, independence
of the pairs gives
\[
 \operatorname{Cov}(Q,e^{zX})
  =Ee^{zX}\sum_{i=1}^nq_i r_j(\sqrt i\,z/\sqrt W).
\]
Hence
\[
 \operatorname{Cov}(Q,X^{2k})=0,\qquad 1\le k\le K ,
 \tag{TEC21}
\]
but
\[
 [z^{2K+2}]\operatorname{Cov}(Q,e^{zX})
       =\frac{(-1)^n n!d_n(j)}{W^n}\ne0 .
 \tag{TEC22}
\]
This is an actual finite ferromagnetic Ising calculation,
not a freely specified analytic function.

It fits positive variance calibration as well. Define
\[
 A=\sum_{q_i>0}q_i\sigma_i\tau_i,\qquad
 B=\sum_{q_i<0}(-q_i)\sigma_i\tau_i .
 \tag{TEC23}
\]
Both are nonnegative pair directions,
\(\operatorname{Cov}(A,X^2)=\operatorname{Cov}(B,X^2)>0\),
and \(k_0=1\). All base couplings are strictly positive,
so the signed direction \(Q=A-B\) is an admissible physical
perturbation for a sufficiently small two-sided parameter
interval.

Thus an arbitrarily large but fixed list of calibrated moments
can vanish exactly while the complete response is nonzero.
This does not prove optimality of TEC17's growing cutoff, does
not refute a scaling theorem, and is not a critical lattice
counterexample. It establishes the precise finite algebraic
limitation relevant to the moment certificate.

## 6. Infinite-volume order and remaining work

For the original critical free Ising state, first fix the source
radius and compact score/source supports, then exhaust finite
free graphs. At this stage the spins and scores involved are
bounded, \(W\) has its positive limiting value, and all
covariances and complex generating functions converge locally
uniformly. TEC3--TEC17 therefore pass directly to the prescribed
state. The score-volume bound is independent of the exhausting
ambient graph. Only after this passage is \(R\) increased.

Absolutely summable score profiles at fixed \(R\) can be treated
by their actual coefficient-tail bounds. A homogeneous extensive
score is different: TEC16 then counts the ambient graph, and no
finite infinite-volume response scale has been proved here.
The integrated critical-path convention of GF/GCR is unchanged.

The paid advance is the complete-source calibration bound and its
quantified analytic tail. The missing task is a sufficiently
small actual determinant or the growing finite moment budget
\(\mathcal E_{K_R}(H)\). The exterior score in ERC need not be a
positive pair direction, so its covariance is not removed by
TEC5. Similarly TMM's physical quartic extension does not assert
the same theorem for the complete effective sign interaction.

No infrared field, fixed critical amplitude, non-Gaussian lower
bound, or full conformal covariance is constructed.

## Sources and read scope

- [TMM](thermal-merger-moments.md): the new quadratic-source
  interpolation and its explicit positive thermal moment bound
  are the input to TEC3. TEC4--TEC23 give the resulting analytic
  calibration, finite-moment budget and finite Ising example.
- F. Camia, J. Jiang and C. M. Newman,
  [*Monotonicity of Ursell functions in the Ising model*,
  arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
  Theorem 1 and Remark 1. The root opened the primary text
  directly. The finite zero-field theorem and its stated
  Griffiths--Simon extension are adopted, not independently
  re-proved.
- Session 9 [thermal-tangent-response.md][TT], Sections 6--8,
  at main be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1,
  blob 4492d6fa1fd0def17fff5148f283f078d710ae36, was read
  directly. TT33--TT34 isolates the additional complete-source
  coefficient-stability obligation paid here. Its response
  determinant, exterior and coefficient-limit claims remain
  unpaid; no other theorem from that note is imported.
- [GCR](geometric-cluster-response.md) and
  [GF](critical-geometric-flow.md) retain their finite
  calibrated response, actual critical-path mismatch and
  ordered integration scopes. The present endpoint pair
  theorem does not replace those scopes.

[TT]: https://github.com/TheorySwampland/ising-model-cache/blob/be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/thermal-tangent-response.md
