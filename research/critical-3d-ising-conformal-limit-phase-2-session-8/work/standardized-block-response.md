# Standardized block nonlinearities and their positive endpoint response

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
Status: author derivations using the explicitly inherited inputs below;
not independently reviewed or formally verified. No priority claim.
The root guide and complete unit ENTRY were read.

## 1. What is new and which actual laws are compared

[MBO] pays polynomially growing blocks when the nonlinear input
strength times the actual block standard deviation tends to zero.
This note addresses a different regime: the nonlinearity acts at
a fixed, nonvanishing multiple of that standard deviation.

There are three new mechanisms.

1. A positive probability measure represents the response of a
   function of a positive block average to one remote physical
   spin. Its standardized moments are dominated by Gaussian
   moments. This gives a strictly positive magnetic coefficient
   for every fixed-strength erf saturation, and for sufficiently
   wide clipped averages, at every block size.
2. A fixed-degree polynomial of the block average needs insertion
   paths of length proportional to the block radius, rather than
   a record of every site in the block. Combined with the positive
   real cube recovery in [GOP], this admits radii
   \(L_R=o(\log\log\log R)\) for standardized erf observations.
   Fourier truncation and a Gaussian Taylor estimate pay the
   complete nonlinearity.
3. Clipped averages give explicit ordinary block cylinders whose
   microscopic sup norm tends to zero while their magnetic
   coefficient stays positive. The endpoint functional has norm
   at least \(c\sqrt L\) on the sup-norm unit ball in \(B_L\).

Every comparison is within one actual critical free law, with its
own physical covariance and actual reference variance.
No common macroscopic law of distinct critical priors is inferred.

For the uniform formulation use session 7's normalized
compactification [CIP], as adopted in the companion [GOP]:
\[
 z_x=\alpha(g)\phi_x,\quad
 \alpha(g)=\min\{g^{1/4},1\},\qquad
                         g\in\mathcal K=[0,\infty].
 \tag{SBR1}
\]
At \(g=0\) the normalized prior is \(e^{-z^4}dz/Z\);
at \(g=\infty\) this is the original nearest-neighbor critical
Ising model. Write \(\mu_g,G_g,\ell_g\) for the actual normalized
law, its physical two-point function and its physical endpoint
functional. The normalized critical couplings lie in a common
positive bounded interval. CIP7 and CIP35 give uniform radial
and count moments, including fixed-source laws and the local IIC.
CI19--CI23 provide the exact physical insertion marks.

The other inherited inputs are:

* the physical repeated-label Wick inequality and independent
  fair FK cluster colors conditional on radii and bonds;
* OSC8--OSC14's physical Gaussian source and influence bounds;
* the uniform fixed-window endpoint functional from [CIP]/[GOP];
* GOP's positive-real-cube current recovery, whose window
  dependence is \(\exp(Cd)\), with endpoint error an arbitrary
  strict power below \((\log\log N)^{-1/2}\);
* the actual variance and Hermite-space conventions of [MBO],
  [LD], and [GOP].

For \(g>0\), translating the conclusions back to the original
spin units changes both the observation and its reference
standard deviation by \(\alpha(g)\). The normalized fields and
the calibrated coefficient below are therefore unchanged.

## 2. A positive response measure for a positive average

Fix one model and a finite nonnegative probability kernel p.
Let
\[
 M=\sum_up(u)z_u,\quad v=\mu(M^2)>0,\quad
 C_y=\mu(Mz_y)=\sum_up(u)G(u,y)>0 .
 \tag{SBR2}
\]
For real t define \(w_y(t)=\mu(\mathbf1_{\{M>t\}}z_y)\).
Then \(w_y(t)\ge0\). This follows directly from the actual FK
color representation, without a Gaussian assumption.
Conditional on radii and bonds, let C be the cluster of y,
write \(b=\sum_{u\in C}p(u)r_u\ge0\), and condition on all other
colors. The remaining contribution is
\[
 \frac{r_y}{2}
 \left[\mathbf1_{\{A+b>t\}}-\mathbf1_{\{A-b>t\}}\right]\ge0 .
\]
It is the density of a positively weighted interval. The same
argument works if C meets the observation set nowhere, when
the contribution is zero. The inherited infinite-volume FK
representation supplies the corresponding local limit.

Define a standardized measure on the real line by
\[
 \rho_y(s)\,ds
   =\frac{\sqrt v\,w_y(\sqrt v\,s)}{C_y}\,ds .
 \tag{SBR3}
\]
The interval representation, followed by integration, shows
that this is a probability measure. It is symmetric up to
irrelevant values of its density at individual points, by
global spin reversal.

For every absolutely continuous function F whose displayed
integrals are finite, integration over those same intervals gives
\[
 \frac{\mu(F(M)z_y)}{C_y}
       =\int F'(\sqrt v\,s)\rho_y(s)\,ds .
 \tag{SBR4}
\]
Constants in F contribute zero. For a bounded derivative,
integrability is immediate; polynomials are justified by the
physical moment bounds. Equivalently SBR4 follows by integrating
the centered layer-cake formula and exhausting a finite interval.
No differentiability of the physical spin distribution is used.

The repeated-label Wick inequality gives, for \(k\ge0\),
\[
 0\le\mu(M^{2k+1}z_y)
        \le(2k+1)!!\,v^k C_y.
\]
One of the \(2k+1\) block labels must pair with y, and the
remaining labels have exactly the block variance v. Hence
\[
 \boxed{\quad
 \int s^{2k}\rho_y(s)\,ds
   =\frac{\mu(M^{2k+1}z_y)}
           {(2k+1)v^kC_y}
   \le(2k-1)!!,\qquad
 \int e^{ts}\rho_y(s)\,ds\le e^{t^2/2}.
 \quad}
 \tag{SBR5}
\]
The convention is \((-1)!!=1\). The exponential bound follows
by symmetry and monotone convergence of the cosh series.
It is a statement about the positive response measure, not
about replacing the interacting block distribution by a Gaussian.

## 3. The endpoint response probability is canonical

Keep p and the model fixed while \(|y|\to\infty\).
The fixed-shift correlation ratio gives \(C_y/G(0,y)\to1\).
For every fixed threshold t, the odd part of
\(\mathbf1_{\{M>t\}}\) is a bounded local odd observable.
CI's endpoint theorem thus gives a pointwise limit for
\(\rho_y(s)\). The fixed-window bounded-envelope version also
bounds these densities uniformly on each compact interval;
one can use the single common insertion-mark moment bound
for all thresholds.

SBR5 gives a common second-moment tail bound. Dominated
convergence on compact intervals followed by that tail bound
shows that the limiting nonnegative density has integral one.
Scheffe's lemma therefore yields
\[
                \rho_y(s)\,ds\longrightarrow\nu_{g,p}(ds)
                            \quad\hbox{in total variation}.
 \tag{SBR6}
\]
All fixed moments also converge, using the next even moment
in SBR5 for uniform integrability. The limiting measure is
symmetric and satisfies all the bounds in SBR5.
This construction identifies the same measure along every
endpoint direction.

For every odd Lipschitz function \(\psi:\mathbb R\to\mathbb R\),
put \(O_{p,\psi}=\sqrt v\,\psi(M/\sqrt v)\). Total variation
convergence in SBR6 pays every bounded measurable derivative:
\[
 \boxed{\quad
 \ell_g(O_{p,\psi})
                    =\int\psi'(s)\nu_{g,p}(ds).
 \quad}
 \tag{SBR7}
\]
Derivatives are only needed almost everywhere; \(\nu_{g,p}\)
has a Lebesgue density. This is an exact physical endpoint
coefficient, not an ordinary expectation of \(\psi'(M/\sqrt v)\).

For the original Ising model and the one-site kernel
\(p=\delta_0\), \(v=1\) and
\(w_y(t)=G(0,y)/2\) for \(-1<t<1\).
Thus \(\nu_{I,\delta_0}\) is exactly the uniform law on
\([-1,1]\). The endpoint response distribution is already
non-Gaussian in this simplest example.

## 4. Fixed standardized strength has a nonzero magnetic coefficient

For \(a\ge0\), including the continuous \(a=0\) convention, set
\[
 S_a(s)=\int_0^s e^{-a^2u^2}\,du,\qquad
 O_{p,a}=\sqrt v\,S_a(M/\sqrt v).
 \tag{SBR8}
\]
The derivative with respect to M lies in \([0,1]\), and
\(|O_{p,a}|\le |M|\).
SBR4--SBR5 and Jensen's inequality imply, at every y,
\[
 \boxed{\quad
 e^{-a^2}
 \le\frac{\mu(O_{p,a}z_y)}{C_y}\le1,\qquad
 e^{-a^2}\le \ell_g(O_{p,a})\le1 .
 \quad}
 \tag{SBR9}
\]
Indeed the ratio is \(\int e^{-a^2s^2}\rho_y(s)ds\), whose
value is at least \(e^{-a^2\int s^2\rho_y}\ge e^{-a^2}\).
The bound has no block-size constant and requires no
critical exponent. All strengths in a fixed interval
\([0,A]\) consequently have one common positive lower bound.

There is also an exact structural constraint:
\[
 q\longmapsto \ell_g(O_{p,\sqrt q})
       =\int e^{-qs^2}\nu_{g,p}(ds)
 \quad\hbox{is completely monotone on }[0,\infty).
 \tag{SBR10}
\]
Its k-th right derivative at zero is
\((-1)^k\int s^{2k}\nu_{g,p}(ds)\), bounded in absolute value
by \((2k-1)!!\). No universality or convergence of these
coefficient curves as p grows is asserted.

For a nonsmooth example let
\[
 S^{\rm clip}_K(s)=\max\{-K,\min\{s,K\}\},\qquad K>1 .
\]
Its derivative is the indicator of \((-K,K)\) almost
everywhere. The same response measure and Chebyshev's
inequality give
\[
 \boxed{\quad
 1-K^{-2}\le
       \ell_g\!\left(\sqrt v\,S^{\rm clip}_K(M/\sqrt v)\right)
       \le1 .
 \quad}
 \tag{SBR11}
\]
This is a clipped average with a fixed positive threshold in
standard-deviation units. It is not a sharp-majority theorem.

For the uniform probability \(p_L\) on the symmetric box
\(B_L\), the infrared bound gives \(v_L\le C/L\), uniformly
in the normalized family. The clipped observation has sup
norm at most \(K\sqrt{v_L}\), but SBR11 stays positive.
Consequently
\[
 \boxed{\quad
 \sup_{\substack{O\ {\rm odd,\ local\ on}\ B_L\\
                           \|O\|_\infty\le1}}|\ell_g(O)|
       \ge\frac{1-K^{-2}}{K\sqrt{v_L}}
       \ge c_K\sqrt L .
 \quad}
 \tag{SBR12}
\]
This gives explicit ordinary block cylinders for the failure
of continuity in a common microscopic sup norm. TPI's
conditional-predictor obstruction concerns a different,
canonical spatial-decimation observable; SBR12 strengthens
the related cylinder conclusion with an explicit construction
and a quantitative lower bound.

## 5. Fixed-degree blocks need sparse insertion paths

Let p be any nonnegative probability supported on \(B_L\),
with \(L\ge1\), and define
\[
                 U_{j,p}=\frac{M^{2j+1}}{v^j},
                         \qquad j=0,1,\ldots .
 \tag{SBR13}
\]
The covariance and Wick inputs give
\[
 v\ge G_g(0)\sum_up(u)^2\ge c(1+L)^{-3},\quad
 \ell_g(U_{j,p})\le(2j+1)!!,\quad
                        \ell_g(U_{j,p})\ge0 .
 \tag{SBR14}
\]
The first estimate uses only the positive common lower bound
on \(G_g(0)\) and \(|B_L|=O((1+L)^3)\).
No lower critical power is needed to pay the normalization.

Expand \(M^{2j+1}\) into physical packets with total
multiplicity \(m=2j+1\), weighted by products of p. Their
weights sum to one. For one packet with labels in \(B_L\),
join its at most m distinct sites and 0 by coordinate paths.
A spanning tree of their union has at most \(C_m(1+L)\)
vertices, degree at most six, and lies in \(B_L\).
For the packet's odd parity set B, the unique tree T-join
with boundary \(B\mathbin\triangle\{0\}\) uses every edge
with multiplicity zero or one.

Use that T-join in CI19. There is just one Walsh channel
for this monomial, and its radial factor has fixed total
degree m. Downward radial ratios, the positive coupling
corridor, and the tree count product give the following
uniform moment bound for its exact physical mark:
\[
 \|\tau_A\|_{L^q(\mathsf P_g^{0y})}
       +\|\tau_A\|_{L^q(I_g)}
                      \le C_{m,q}e^{C_{m,q}(1+L)} .
 \tag{SBR15}
\]
Here is the radial step explicitly. The deleted radial
kernel in CI19 is stochastically dominated, on increasing
tests, by the original source kernel. Conditional Jensen
therefore bounds its q-th power by the source-kernel
expectation of the packet's q-th radial power. Cauchy--Schwarz
separates that fixed-degree radial factor from the count
product. CIP7 controls the former on at most m sites.
The linear-volume count exponential bound controls the
latter on the tree's edges, using
\(n_e^{2q}\le C_qe^{n_e}\).
The complete incident stars have \(O_m(1+L)\) edges.
The same argument pays products in two disjoint endpoint
trees and survives the IIC limit.

Set
\[
                  T_N=\log\log\log(e^{e^e}+N).
\]
Apply GOP's current endpoint-product estimate to those
incident stars, then Holder with SBR15 and the exact
CI20/CI22 identities. The factors \(v^{-j}\) from SBR13
cost only powers of \(1+L\), absorbed into the exponential.
For every fixed j,k there are positive constants such that
\[
 \begin{split}
 \sup_{g,p,\ |y|\ge N}
 \left|\frac{\mu_g(U_{j,p}z_y)}{G_g(0,y)}
                         -\ell_g(U_{j,p})\right|
      &\le C_j e^{C_j(1+L)-cT_N},\\
 \sup_{g,p,\ |y|\ge N}
 \left|\frac{\mu_g(U_{j,p,0}U_{k,p,y})}{G_g(0,y)}
                -\ell_g(U_{j,p})\ell_g(U_{k,p})\right|
      &\le C_{j,k}e^{C_{j,k}(1+L)-cT_N}.
 \end{split}
 \tag{SBR16}
\]
The estimates are asserted in the admitted range
\(L\le c_{j,k}T_N\), with constants reduced if necessary,
and for sufficiently large N. This range is inside the
intermediate-source hole required by GOP.
Every path with \(L=o(T_N)\) eventually meets it for each
fixed degree. The supremum over kernels does not sum over
packet counts: their nonnegative weights already sum to one.

The new support cost is radius, not volume. It is paid for
these fixed-degree packets, not for an arbitrary function of
all spins in \(B_L\).

## 6. Uniform field moments for the normalized polynomials

Use the reference profile and physical normalization
\[
 V_{R,g}=\mu_g\left(\sum_xf_0(x/R)z_x\right)^2,\qquad
 \Phi_{R,g}=V_{R,g}^{-1/2}\sum_x z_x\delta_{x/R}.
 \tag{SBR17}
\]
Write \(\Phi_{R,g}^{U}\) for the corresponding observation
field. MBO's positive-average Wick comparison and Gaussian
rotation estimate, including a linear term, give
\[
 \|\Phi_{R,g}^{U_{j,p}}(f)\|_q
       \le C_{j,q}\|\langle x\rangle^4f\|_{H^2},
                 \qquad q<\infty ,
 \tag{SBR18}
\]
uniformly in g,p,L,R. Indeed the derivative of
\(t^{2j+1}/v^j\), evaluated at \(\sqrt v\,N(0,1)\), is
\((2j+1)N^{2j}\). Its Gaussian norm is independent of v.

For completeness there is also a useful spatial estimate.
Let \(Q_p(y)=\mu_g(M_0M_y)\). Every Wick pairing between
the two odd blocks has an odd positive number of cross
edges. Since \(0\le Q_p(y)\le v\),
\[
 \begin{split}
 |\mu_g(U_{j,p,0}U_{k,p,y})|&\le C_{j,k}Q_p(y),\\
 |\mu_g(U_{j,p,0}z_y)|&\le C_j\sum_up(u)G_g(u,y).
 \end{split}
 \tag{SBR19}
\]
All repeated labels and overlapping blocks are retained.
These estimates can be useful for a sharper near-pair
analysis; no disjoint-block approximation was used.

For the current growth regime it suffices to split
displacements at \(R^{1/4}\). The common coarse bound
\(V_{R,g}\ge cR^4\) and the uniform one-site moments of
SBR13 make the near-pair variance at most \(C_jR^{-1/4}\).
For the remaining pairs use SBR16 and the absolute physical
source covariance envelope. Hermite summation and
interpolation with SBR18 give
\[
 \boxed{\quad
 \|\Phi_{R,g}^{U_{j,p}}
            -\ell_g(U_{j,p})\Phi_{R,g}\|_
                       {L^q(\mu_g;\mathscr H_{-6})}
        \le C_{j,q}e^{C_{j,q}(1+L)-c_qT_R}.
 \quad}
 \tag{SBR20}
\]
As before the stated range has \(L\le c_{j,q}T_R\), and
every \(L=o(T_R)\) eventually qualifies for each fixed j,q.
The field moments are bounded uniformly before interpolation.
The polynomial observations need not have real exponential
moments; they are used only for this finite-moment step.

## 7. Fourier truncation pays the full standardized erf function

For \(a\in[0,A]\), let \(\gamma_a\) be the centered Gaussian
law of variance \(2a^2\), including \(\gamma_0=\delta_0\).
The elementary Gaussian characteristic-function identity gives
\[
 e^{-a^2s^2}=\int\cos(bs)\gamma_a(db),\qquad
 S_a(s)=\int\frac{\sin(bs)}b\,\gamma_a(db),
 \tag{SBR21}
\]
with \(\sin(bs)/b=s\) at b=0.
Truncate this integral to \(|b|\le B\).
The omitted derivative has sup norm at most
\[
 \delta_A(B)=2e^{-B^2/(4A^2)}
 \tag{SBR22}
\]
when \(A>0\); the zero-strength case is linear.
The omitted physical observation is odd and has coordinate
Lipschitz constants at most \(\delta_A(B)p(u)\).
OSC therefore bounds its whole normalized field in every
fixed \(L^q(\mathscr H_{-6})\) by \(C_q\delta_A(B)\).
Its endpoint coefficient has the same error bound.

For the remaining bounded frequencies truncate the sine
series after degree \(2K+1\). This gives
\[
 P_{a,B,K}(M)
       =\sum_{j=0}^K b_j(a,B)\,U_{j,p},\qquad
 |b_j(a,B)|\le\frac{B^{2j}}{(2j+1)!}.
 \tag{SBR23}
\]
MBO's absolute derivative estimate pays the Taylor error
uniformly in g,p,v. For an even integer \(r\ge\max(q,2)\)
its budget is
\[
 \begin{split}
 \Delta_r(B,K)
   &=\left\|\sum_{j>K}
              \frac{(B N)^{2j}}{(2j)!}\right\|_{L^r(N)},\\
 \Delta_r(B,K)&\longrightarrow0\quad(K\to\infty,\ B\text{ fixed}).
 \end{split}
 \tag{SBR24}
\]
Domination by \(\cosh(BN)\) proves convergence at every
fixed r. An explicit bound is
\(\Delta_r(B,K)\le
  2[e^2rB^2/(2(K+1))]^{K+1}\)
once the expression in square brackets is at most one half.
It follows from
\(\|N^{2j}\|_r\le(2jr)^j\) and
\((2j)!\ge(2j/e)^{2j}\).
The coefficient error is bounded by the same argument
with the Gaussian first-moment norm, or directly by SBR5.

Combining SBR20, SBR22 and SBR24 yields a concrete
two-parameter approximation bound:
\[
 \begin{split}
 &\sup_{g,\ a\in[0,A],\ p\subset B_L}
 \|\Phi_{R,g}^{O_{p,a}}
              -\ell_g(O_{p,a})\Phi_{R,g}\|_
                          {L^q(\mathscr H_{-6})}\\
 &\qquad\le C_q[\delta_A(B)+\Delta_{r(q)}(B,K)]
           +C_{B,K,q}e^{C_{K,q}(1+L)-c_qT_R}.
 \end{split}
 \tag{SBR25}
\]
For the last term use its admitted fixed-K range.
First choose B, then K, then let R grow. Thus
\[
 \boxed{\quad
 L_R=o(T_R)\ \Longrightarrow\
 \sup_{g,\ a\in[0,A],\ p_R\subset B_{L_R}}
 \|\Phi_{R,g}^{O_{p_R,a}}
             -\ell_g(O_{p_R,a})\Phi_{R,g}\|_
                    {L^q(\mathscr H_{-6})}\longrightarrow0 .
 \quad}
 \tag{SBR26}
\]
Every fixed q is allowed. The kernel, hardness and strength
may all vary with R. The coefficient is bounded below by
\(e^{-A^2}\), so dividing the observation by its exact
coefficient is harmless. SBR25 is not an algebraic rate in R;
the degree and frequency limits have been paid explicitly
before the observation-scale limit.

The same Fourier argument covers odd functions whose
derivative is the Fourier transform of a finite symmetric
signed measure, with a uniform total-variation tail and
uniform bounded-frequency moment budgets. Positivity or a
nonzero coefficient needs a separate condition, such as
SBR9; it does not follow for arbitrary oscillating functions.

## 8. Complete sources, own normalization, and clipped fields

Both standardized erf and clipped observations have coordinate
Lipschitz constants at most p(u). Their full field sources
therefore have OSC's common Gaussian envelope, independently
of L and v. For finitely many fixed Schwartz profiles let A_R
be an observation-field source action and B_R its physical
linear action calibrated with the exact coefficients.
All coefficients in a fixed compact source set are allowed.
Let \(e_q(R)=\|A_R-B_R\|_q\), which tends to zero by SBR26.
Exact normalization and Holder give
\[
 \begin{split}
 |\log\mu_g e^{A_R}-\log\mu_g e^{B_R}|
          +\|\mu_g^{A_R}-\mu_g^{B_R}\|_{\rm TV}
       &\le C e_2(R),\\
 D(\mu_g^{A_R}\Vert\mu_g^{B_R})
       +D(\mu_g^{B_R}\Vert\mu_g^{A_R})
       &\le C e_4(R)^2 .
 \end{split}
 \tag{SBR27}
\]
For the second line use the exact interpolation
\(\int_0^1\operatorname{Var}_{B_R+t(A_R-B_R)}
 (A_R-B_R)\,dt\), then the Gaussian likelihood envelope.
These are full configuration source laws. The polynomial
approximants in Section 7 are never exponentiated.
Finite-source entire functions and their fixed derivatives
converge on compact complex sets. The usual uniform
likelihood moments also transfer the whole-field comparison
to the genuine source tilts.

At f0, SBR26 and \(\operatorname{Var}\Phi_{R,g}(f_0)=1\)
show that the observation's actual reference variance divided
by \(V_{R,g}\) is
\(\ell_g(O_{p_R,a})^2+o(1)\).
The positive common lower bound pays normalization by that
observation's own variance. All fixed mixed Schwartz moments,
and the whole-field \(L^q\) comparisons, survive that change.
No pure-power normalization has been identified.

For clipped observations, the bounded/linear-influence
theorem in [GOP] applies directly to boxes of radius
\[
                         L_R\le c\,T_R^{1/3}.
 \tag{SBR28}
\]
SBR11 bounds their exact coefficients away from zero for
fixed \(K>1\). Their calibrated whole fields and complete
sources consequently satisfy the corresponding GOP
projection and source rates. Together with SBR12 this
gives explicit scale-dependent cylinders of vanishing
sup norm and nonvanishing normalized field, on an admitted
deterministic growth schedule. The larger
\(o(T_R)\) radius in SBR26 was proved through Fourier and
Taylor approximation; it is not asserted here for the
nonsmooth clipped function.

## 9. The remaining polynomial-radius gate is a fixed-degree one

Neither SBR26 nor GOP reaches \(L_R=R^\theta\) at fixed
standardized nonlinear strength. MBO reaches polynomial
radii in its different weak-input regime.

The proof above isolates a more focused sufficient input
for standardized polynomial radii. For every fixed j,k,
one needs endpoint-product errors for the normalized packets
\(U_{j,p_L},U_{k,p_L}\) tending to zero at the required
block/separation ratio, together with the one-endpoint error.
Complete TV on all \(O(L^3)\) block coordinates is unnecessary
for this approximation argument.

More intrinsically, choose \(r_R\ge 4L_R\), \(r_R=o(R)\),
and let \(\chi_g(r)=\sum_{|y|\le r}G_g(0,y)\).
Suppose those fixed-degree endpoint errors tend to zero
uniformly for \(|y|\ge r_R\), and
\[
                  \sup_g\frac{\chi_g(Cr_R)}
                                     {\chi_g(R)}\longrightarrow0 .
 \tag{SBR29}
\]
SBR19 and positive convolution bound the near-pair
contribution by the displayed susceptibility ratio; cube
overlap gives \(V_{R,g}\asymp R^3\chi_g(R)\).
The far-pair term uses the assumed packet errors.
SBR18 and the same Fourier approximation then prove the
standardized-erf field and source conclusions for that
growth schedule. This is a conditional criterion, not a
paid polynomial-radius estimate.

The existing sparse current bound in SBR16 costs
\(\exp(C_{j,k}L-cT_R)\). It cannot verify this criterion
at \(L=R^\theta\). A new relative packet comparison is
needed, rather than another improvement of a local Taylor
remainder. The limiting block-response measure
\(\nu_{g,p_L}\), its coefficient curve, the full critical
coarse action, same-model scale convergence and the
original joint conformal-limit target remain unresolved.

[MBO]: mesoscopic-odd-observations.md
[GOP]: global-growing-odd-projection.md
[CIP]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/compactified-current-projection.md
[CI]: quartic-current-limit-identification.md
[OSC]: odd-source-contraction.md
[LD]: local-defect-field-decoupling.md
[TPI]: terminal-predictor-influence.md
