# Actual replica overlap: normalization, tightness, and the white-noise branch

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch,
starting at main 534333a2609094e7afb9df3a50a9d7817a4a6dd9.
The complete entry and root guide were reread by the research lead.
Other units remain read-only. These are author derivations with
explicit inherited inputs, without independent review or a
literature-priority claim.

## 1. Objects and results

Take two independent copies \(\sigma,\sigma'\) of the prescribed
critical nearest-neighbor Ising free state. Define the actual overlap
\[
 \tau_x=\sigma_x\sigma'_x,\qquad
 G(x)=E\sigma_0\sigma_x,\qquad
 K(x)=E\tau_0\tau_x=G(x)^2,
 \tag{RO1}
\]
and retain the original cube sums
\[
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 B_R=\sum_{|x|_\infty\le R}G(x)^2,\qquad
 Q_R=\frac{\chi_R^2}{R^3B_R}.
 \tag{RO2}
\]
Noninteger cutoffs mean the literal indicated lattice sums.
In this note \(B_R\) is the bubble, not a Binder cumulant.

The canonical overlap field is
\[
 \mathcal O_R(f)=\frac1{\sqrt{R^3B_R}}
                   \sum_x f(x/R)\tau_x,\qquad R\ge1.
 \tag{RO3}
\]
It is a composite of two original replicas. It is different from
the one-replica magnetic field required by the problem.

The following are proved below.

1. The family \(\mathcal O_R\) is tight in \(\mathcal S'(\mathbb R^3)\).
   Every subsequential limit is nonzero, and all fixed Schwartz mixed
   moments pass to the limit. Positive-source moments have an explicit
   exponential bound. Neither a limit law nor a pure-power normalizer
   is selected unconditionally.
2. Sliding infrared control gives the useful bubble estimates
   \[
   B_L\le C(L/N)B_N,\qquad
   G(z)^2\le \frac{CB_N}{N|z|_\infty^2}
   \quad(L\ge N,\ |z|_\infty\ge N).
   \tag{RO4}
   \]
   Separated normalized overlap sources consequently have covariance
   \(O(\text{distance}^{-2})\).
3. Along all real \(R\to\infty\),
   \[
   \boxed{
   \mathcal O_R\Rightarrow W
   \ \Longleftrightarrow\
   B_R\text{ is slowly varying}
   \ \Longleftrightarrow\
   Q_R\to0,}
   \tag{RO5}
   \]
   where \(W\) is Gaussian white noise of unit intensity:
   \(E W(f)W(g)=\int fg\). All Schwartz mixed moments converge
   in the first statement. The equivalence of the last two statements
   is inherited from session 1's SC8; the new conclusion identifies
   the full overlap law in that branch.
4. The new bound \(B_R\ge c\log R\) excludes a tight overlap field
   with pure-power exponent \(q_{\rm ov}\le3/2\).
   A nonzero tight overlap pure-power family can only have
   \(3/2<q_{\rm ov}\le2\).
5. If the original Euclidean mass is regularly varying with endpoint
   index \(3/2\), the normalization
   \(C(R)^{-1}\sum_x f(x/R)\tau_x\), suggested by multiplying two
   magnetic normalizations, is not tight. Nevertheless the canonical
   overlap field (RO3) converges to the white noise in (RO5).

No joint independence of this white noise from a magnetic-field
limit is asserted. Gaussianity of this replica composite does not
assert Gaussianity of the original magnetic field.

## 2. Replica moments and exponential integrability

For a finite nonnegative source \(w\), let
\[
 Y=\sum_xw_x\tau_x,\qquad
 v=EY^2=\sum_{x,y}w_xw_yG(x-y)^2.
 \tag{RO6}
\]
The zero-field Ising Wick upper bound, including repeated
occurrences, states
\[
 0\le E\prod_{i=1}^{2m}\sigma_{x_i}
 \le\sum_{\pi}\prod_{\{i,j\}\in\pi}G(x_i-x_j).
 \tag{RO7}
\]
Here the sum has \(p_m=(2m-1)!!\) pairings.
For completeness, its standard switching proof begins with
distinct marked sites. In a current with those sources, the component
of the first mark contains another mark. The union bound over that
mark and the source-switching identity give
\[
 \left\langle\sigma_A\right\rangle
 \le\sum_{y\in A\setminus\{x\}}
       G(x-y)\left\langle\sigma_{A\setminus\{x,y\}}\right\rangle.
\]
Iterate. Repeated sites are handled by retaining a pairing of equal
occurrences, whose two-point factor is one, and applying the distinct
statement to the reduced list. The applicable switching identity is
the one summarized in Aizenman--Duminil-Copin, equation (3.10);
no dimensional Gaussian-limit theorem is involved.

Independence of the two replicas squares the correlation in (RO7).
For nonnegative numbers \(a_\pi\),
\((\sum_\pi a_\pi)^2\le p_m\sum_\pi a_\pi^2\).
After summing with the source weights, each pairing contributes
\(v^m\). Thus
\[
 \boxed{EY^{2m}\le p_m^2 v^m.}
 \tag{RO8}
\]
All odd moments vanish by flipping just the first replica.
In particular \(EY^4\le9v^2\), and the even exponential series gives
\[
 \boxed{
 E e^{tY}\le(1-t^2v)^{-1/2},\qquad |t|\sqrt v<1.}
 \tag{RO9}
\]
The coefficient identity is
\(p_m^2/(2m)!=\binom{2m}{m}/4^m\).
For signed \(w\), (RO8)--(RO9) remain valid with \(v\) replaced
by the variance of the absolute source \(\sum_x|w_x|\tau_x\).
This follows by taking absolute values in the moment expansion,
whose replica correlations are squares. Also
\[
 E e^{t|Y|}\le2(1-t^2v_{\lvert w\rvert})^{-1/2}
 \quad(0\le t\sqrt{v_{\lvert w\rvert}}<1).
 \tag{RO10}
\]
These are local exponential bounds, not an assertion that the
normalized overlap has the magnetic field's sub-Gaussian bound
at every real source strength.

## 3. Original bubble growth and compact-source variance

The original sliding infrared estimate, already recorded in RM6,
gives
\[
 G(z)\le \frac{C\chi_N}{N^2|z|_\infty}
 \quad(|z|_\infty\ge N\ge1).
 \tag{RO11}
\]
Cauchy--Schwarz in the cube gives
\(\chi_N^2\le C N^3B_N\). Squaring (RO11) proves the pointwise
part of (RO4).
There are at most \(Cr^2\) sites with \(|z|_\infty=r\).
Therefore
\[
 \begin{split}
 B_L-B_N
 &\le \frac{C\chi_N^2}{N^4}
          \sum_{r=N+1}^{\lfloor L\rfloor}1\\
 &\le C(L/N)B_N,
 \end{split}
 \tag{RO12}
\]
with integer rounding and the case \(L=N\) harmless.
This proves the first part of (RO4).
The ordinary infrared estimate also gives \(B_R\le CR\).
From MD3 of [mass-record-density.md](mass-record-density.md),
\[
 c\log R\le B_R\le CR
 \quad\hbox{for sufficiently large }R.
 \tag{RO13}
\]

Fix a nonzero nonnegative compact continuous \(f\), positive on a cube.
Set \(S_R(f)=\sum_x f(x/R)\tau_x\).
Counting pairs with displacements in a smaller positivity cube gives
\[
 \operatorname{Var}S_R(f)\ge c_f R^3B_{c_fR}.
\]
Bounding \(f\) and retaining its bounded support gives
\(\operatorname{Var}S_R(f)\le C_fR^3B_{C_fR}\).
Use (RO4) at these fixed factors to obtain
\[
 \boxed{\operatorname{Var}S_R(f)\asymp_f R^3B_R.}
 \tag{RO14}
\]
All statements are along real \(R\), with fixed constants for the
chosen profile.

For arbitrary Schwartz \(f\), partition the lattice into translates
of a cube of side \(\lceil R\rceil\). A unit-amplitude source in any
one cube has variance at most \(CR^3B_R\).
Let \(a_z\) be the supremum of \(|f(x/R)|\) on the \(z\)-th cube.
Cauchy--Schwarz between cube sums gives
\[
 \operatorname{Var}S_R(f)
 \le CR^3B_R\left(\sum_za_z\right)^2
 \le C_MR^3B_R\,p_M(f)^2,\qquad M>3,
 \tag{RO15}
\]
where \(p_M(f)=\sup_x(1+|x|)^M|f(x)|\).
This estimate applies to the absolute source as well.
Together with (RO8), it supplies every fixed moment bound
uniformly in \(R\).

For a concrete tightness argument, expand the fields in a Hermite
basis \(h_\nu\) of Schwartz space. Its weighted supremum seminorms
grow polynomially in \(|\nu|\). Choose \(s\) large enough that
\[
 \sup_R E\sum_\nu(1+|\nu|)^{-2s}
                 |\mathcal O_R(h_\nu)|^2<\infty,
 \tag{RO16}
\]
using (RO15). Balls of this negative Hermite Hilbert space are
compact in the space with one additional negative weight.
Markov's inequality therefore gives tightness there, and hence
in \(\mathcal S'\).
Equation (RO14) and the uniform fourth bound make every subsequential
limit nonzero. The higher bounds in (RO8) give uniform integrability
of all fixed Schwartz mixed moments, so those moments pass along
every convergent subsequence.

For two compact profiles separated by a physical translation \(z\),
with \(|z|\) larger than their fixed support diameters, (RO4) gives
\[
 \left|\operatorname{Cov}
     (\mathcal O_R(f),\mathcal O_R(g(\,\cdot-z)))\right|
 \le\frac{C_{f,g}}{|z|^2}.
 \tag{RO17}
\]
Indeed there are \(O(R^6)\) source pairs and each squared
correlation is at most \(CB_R/(R^3|z|^2)\); divide by \(R^3B_R\).

## 4. The actual overlap is associated

This input is already proved in session 1's non-gaussian-01,
DG4--DG8, and used in its overlap-response notes.
For a finite free Ising graph and the overlap plus set \(D\),
the exact overlap weight is proportional to
\[
 Z_D(2J,0)\,Z_{D^c}(2J,0).
 \tag{RO18}
\]
Domain supermodularity of the ferromagnetic partition function
makes this weight log-supermodular. Hence the overlap law is FKG.
The infinite-volume free-state overlap inherits association by
local weak convergence. There is no claim that this induced law
is a pairwise Ising model or satisfies GHS.

For associated bounded spins with covariance \(K(x-y)\), the usual
four-monotone-functions argument gives, for real finite-coordinate
functions \(F,H\),
\[
 |\operatorname{Cov}(F,H)|
 \le\frac14\sum_{x,y}\operatorname{osc}_xF\,
                  \operatorname{osc}_yH\,K(x-y).
 \tag{RO19}
\]
This is the same inherited association estimate as MT7; it uses
the actual overlap covariance here.
To see it directly, the functions
\(\tfrac12\sum_x\operatorname{osc}_xF\,\tau_x\pm F\) are increasing.
Apply association to the four sign choices for \(F,H\), and add
the matching inequalities.

Let \(Y_1,\ldots,Y_m\) be linear overlap sums on disjoint finite
sets, and let \(Y_j^+\) replace their coefficients by absolute values.
Apply (RO19) to the real and imaginary parts of two characteristic
functions, then telescope. Since
\(\operatorname{osc}_x e^{itY}\le2|t||w_x|\), this gives
\[
 \boxed{
 \left|E e^{it\sum_jY_j}-\prod_jE e^{itY_j}\right|
 \le4t^2\sum_{i<j}\operatorname{Cov}(Y_i^+,Y_j^+).}
 \tag{RO20}
\]
All covariances on the right are nonnegative. No independence
approximation has been assumed in obtaining this bound.

Combining (RO19) and (RO17) also gives the same
\(O(|z|^{-2})\) bound for covariances of bounded Lipschitz
functions of separated overlap probes, with their Lipschitz
constants included. Thus subsequential overlap fields have the
corresponding clustering property. This is separate from any
clustering statement for the magnetic field.

## 5. Slowly varying bubble implies a full white-noise limit

Assume throughout this section that, for every fixed \(\lambda>0\),
\[
 B_{\lambda R}/B_R\longrightarrow1.
 \tag{RO21}
\]
This is the same original-model condition characterized in
session 1's SC8. It is not inferred from a mere two-sided
comparison to a slowly varying function.

### 5.1 Exact covariance limit

For compact sources write
\[
 E\mathcal O_R(f)\mathcal O_R(g)
 =\frac1{B_R}\sum_zG(z)^2K_R^{f,g}(z/R),
 \quad
 K_R^{f,g}(u)=R^{-3}\sum_x f(x/R)g(x/R+u).
 \tag{RO22}
\]
For smooth compact sources the discrete convolutions converge
uniformly on bounded \(u\)-sets to
\(K^{f,g}(u)=\int f(x)g(x+u)\,dx\).
The same statement holds for finite linear combinations of
rectangular indicators: lattice overlap counts differ from their
volumes by \(O(R^{-1})\) after the \(R^{-3}\) normalization.

The displacements in (RO22) lie in a fixed multiple of the
radius-\(R\) cube. By (RO21), their total normalized squared
correlation mass tends to one, and for each fixed \(\epsilon>0\),
their mass outside \(\epsilon R\) tends to zero.
The part supported where the convolution vanishes may be included
without changing the sum. Thus
\[
 \boxed{
 E\mathcal O_R(f)\mathcal O_R(g)\longrightarrow\int fg.}
 \tag{RO23}
\]
In particular, fixed disjoint physical blocks have asymptotically
zero cross covariance, including blocks sharing a boundary.
Their boundaries have zero Lebesgue volume.

### 5.2 A block argument selects Gaussianity

First let \(f\) be compact and piecewise constant on rectangles.
Refine its support into finitely many disjoint rectangles of
maximum volume \(v_m\to0\). Let \(Y_{R,j}\) be the contribution
of block \(j\) to \(\mathcal O_R(f)\).
For each fixed partition, (RO23) gives
\[
 \sum_j\operatorname{Var}Y_{R,j}\to\int f^2,\qquad
 \max_j\operatorname{Var}Y_{R,j}
       \le\|f\|_\infty^2v_m+o_R(1).
 \tag{RO24}
\]
Apply (RO23) to the absolute source and to its block restrictions.
The sum of the nonnegative cross covariances of their absolute
blocks tends to zero. Hence (RO20) shows, for fixed \(m,t\),
that the characteristic function is asymptotic to the product
of the actual individual-block characteristic functions.

Introduce independent copies of those block variables only
for evaluating this product. Each block has constant source sign,
so (RO8) implies
\[
 E|Y_{R,j}|^3
 \le(EY_{R,j}^4)^{1/2}(EY_{R,j}^2)^{1/2}
 \le3(\operatorname{Var}Y_{R,j})^{3/2}.
 \tag{RO25}
\]
They are centered. Taylor expansion of each characteristic
function and telescoping its product against the Gaussian
product bound the discrepancy by
\[
 C_t\sum_j\left[
       (\operatorname{Var}Y_{R,j})^{3/2}
       +(\operatorname{Var}Y_{R,j})^2\right].
 \tag{RO26}
\]
For fixed \(m\), take \(R\to\infty\) in (RO24)--(RO26).
The resulting bound is \(O_t(v_m^{1/2}+v_m)\).
Then let \(m\to\infty\). This proves
\[
 E e^{it\mathcal O_R(f)}
 \longrightarrow \exp\left(-\tfrac12t^2\int f^2\right).
 \tag{RO27}
\]
The order of limits is explicit: the physical block partition
is fixed before sending \(R\) to infinity, and only then refined.
No law for an individual macroscopic block was assumed Gaussian.

Compact smooth sources follow by uniform rectangular approximation;
(RO15) bounds the \(L^2\) approximation error uniformly in \(R\).
Schwartz sources then follow by truncation in a slightly weaker
weighted supremum seminorm. Apply (RO27) to every real linear
combination of finitely many sources to obtain the joint Gaussian
characteristic functions. Tightness from Section 3 now proves
convergence in \(\mathcal S'\), along all real \(R\), to unit
white noise. Equation (RO8) supplies convergence of all mixed
Schwartz moments.

### 5.3 The converse needs only disjoint-source covariance

Suppose the canonical field converges to a nonzero white-noise
law. The uniform higher moments already proved imply convergence
of its covariances. For fixed disjoint nonnegative compact smooth
sources \(f,g\), their limiting covariance is zero.

Fix \(0<\epsilon<1\). Cover the compact displacement annulus
\(\{\epsilon\le|u|_\infty\le1\}\) by finitely many neighborhoods
on each of which
\(\int f_j(x)g_j(x+u)\,dx\) has a positive lower bound,
where \(f_j,g_j\ge0\) have disjoint supports.
Such pairs can be made by translating two sufficiently small
positive bumps to the two endpoints of each displacement.
Uniform discrete convolution approximation then gives
\[
 \frac{B_R-B_{\epsilon R}}{B_R}
 \le C_\epsilon\sum_j
 E\mathcal O_R(f_j)\mathcal O_R(g_j)
 \longrightarrow0.
 \tag{RO28}
\]
Thus \(B_{\epsilon R}/B_R\to1\).
Rescaling \(R\) gives the corresponding ratios for factors
greater than one, proving slow variation.
Section 5.1 then forces the white-noise intensity to be exactly
one under the canonical normalization (RO3).
This proves the first equivalence in (RO5).

## 6. Relation to the actual optimized overlap signal

Session 1's overlap-signal-13, SG29, identifies the optimized
physical overlap signal for a fixed compact positive source and
an observation box containing its positivity box, up to constants,
with \(Q_R\) in (RO2).
Its signal-collapse-13, SC3--SC8, proves
\[
 Q_R\to0
 \quad\Longleftrightarrow\quad
 B_R\text{ slowly varying}
 \quad\Longleftrightarrow\quad
 \frac1{B_R}\sum_{|x|_\infty\le R}G(x)^2\delta_{x/R}
       \Rightarrow\delta_0.
 \tag{RO29}
\]
These signal and positive-measure equivalences are inherited
results. They are not claimed as new here.
The addition is the full original-overlap law selected by that
concentration, using its actual FKG property and replica moments.

Consequently there is an actual-law alternative: either
\(\limsup Q_R>0\), which provides the previously established
positive optimized signal on an unbounded sequence, or the
canonical overlap field converges in full sequence to the white
noise in (RO5). This does not assert a positive-time physical
magnetic response in the first branch or a Gaussian magnetic
field in the second.

## 7. Pure-power and endpoint product-normalization obstructions

For a fixed positive compact source, consider
\[
 Z_R^{(q_{\rm ov})}(f)
      =R^{-q_{\rm ov}}\sum_x f(x/R)\tau_x.
 \tag{RO30}
\]
Equations (RO13)--(RO14) give
\[
 \operatorname{Var}Z_R^{(q_{\rm ov})}(f)
 \ge c_fR^{3-2q_{\rm ov}}\log R.
 \tag{RO31}
\]
Thus it diverges for every \(q_{\rm ov}\le3/2\).
By (RO8) at \(m=2\), Paley--Zygmund gives
\[
 P\!\left(|Z_R^{(q_{\rm ov})}(f)|^2
       \ge\tfrac12\operatorname{Var}Z_R^{(q_{\rm ov})}(f)\right)
 \ge\frac1{36}.
 \tag{RO32}
\]
The family is therefore not tight; this is stronger than
merely observing divergent second moments.
If \(q_{\rm ov}>2\), the upper bound \(B_R\le CR\), the
Schwartz estimate (RO15), and (RO8) instead make the whole
field collapse, with all fixed moments.
Hence a nonzero tight pure-power overlap field requires
\[
 \boxed{3/2<q_{\rm ov}\le2.}
 \tag{RO33}
\]
This exponent belongs to the replica composite. It must not be
substituted for the magnetic normalization exponent in the problem.

Now suppose, separately, that the original Euclidean two-point
mass satisfies
\[
 C(R)=R^{3/2}\ell(R),
 \qquad \ell\text{ slowly varying}.
 \tag{RO34}
\]
MD27m gives the actual comparison
\[
 B_R\asymp I(R):=1+\int_1^R\ell(r)^2\,\frac{dr}{r}.
 \tag{RO35}
\]
For every fixed \(M>0\), substitute \(r=Ru\) on
\([Re^{-M},R]\) and use Fatou's lemma:
\[
 \liminf_{R\to\infty}\frac{I(R)}{\ell(R)^2}
 \ge\int_{e^{-M}}^1
       \liminf_{R\to\infty}
       \left(\frac{\ell(Ru)}{\ell(R)}\right)^2\frac{du}{u}
 =M.
 \tag{RO36}
\]
Since \(M\) is arbitrary, \(I(R)/\ell(R)^2\to\infty\).
The original cube/ball mass comparison gives
\[
 Q_R\le C\frac{\ell(R)^2}{I(R)}\longrightarrow0.
 \tag{RO37}
\]
The inherited equivalence (RO29) now proves slow variation of
the actual bubble, rather than inferring it from comparability
in (RO35). The canonical overlap field therefore converges to
unit white noise by Section 5.

On the other hand, the proposed product normalization has
\[
 \operatorname{Var}\!\left(
     C(R)^{-1}\sum_x f(x/R)\tau_x\right)
 \asymp_f\frac{B_R}{\ell(R)^2}\longrightarrow\infty.
 \tag{RO38}
\]
Equation (RO32) applies again, proving non-tightness.
Thus an endpoint radial mass exponent does not permit multiplying
the magnetic normalizers and declaring the resulting local
replica product normalized.

If \(\ell(R)\to A\in(0,\infty)\), then \(B_R\asymp\log R\).
The simpler normalization \((R^3\log R)^{-1/2}\) is consequently
tight and noncollapsed. Along any subsequence on which
\(B_R/\log R\to b\in(0,\infty)\), its limit is white noise of
intensity \(b\). A full limit for this simpler normalizer still
requires convergence of the actual bubble amplitude.
Neither its existence nor an angular amplitude is asserted here.

For comparison, if \(C\) is regularly varying with index
\(\rho>3/2\), MD27l gives \(B_R\asymp C(R)^2/R^3\).
The product normalization \(C(R)^{-1}\) then has bounded,
nonzero source variance. This only pays its size; it does not
identify its full law, and it is outside the white-noise branch
because \(Q_R\) has a positive floor.

## 8. Sources, adopted results, and the thermal route not closed

* Session 1,
  [non-gaussian-01.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/non-gaussian-01.md),
  DG4--DG8, blob 861e8cf8961381178d3d96739c79d89e6382eeb6:
  exact replica-domain weight and FKG of the actual zero-field
  overlap. These are inherited inputs.
* Session 1,
  [overlap-signal-13.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-signal-13.md),
  SG29, blob 3ddf35bd249aa889ec14c2fc459b53f6996a0915, and
  [signal-collapse-13.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/signal-collapse-13.md),
  SC3--SC8, blob 04d1d49dda92abdc96167e57f76ca23d3dbd62b1:
  optimized signal geometry and the exact slow-bubble criterion.
  Their original posterior obligations are unchanged.
* [mass-record-density.md](mass-record-density.md),
  blob 6a8fe833e166e06dbfb56d5fa54e2ded3726c8a6:
  MD3, MD27k--MD27m, logarithmic bubble growth and the
  square-mass history. [radial-mass-normalization.md](radial-mass-normalization.md),
  RM6, blob 88b4451700687dc760121d75b32420b3dc9a0218:
  the original sliding infrared estimate.
* [magnetic-thermal-modulus.md](magnetic-thermal-modulus.md),
  MT7, blob ff376d731054ad034de8ad012259d304a9cb21e4:
  the standard bounded-oscillation consequence of association,
  here applied to the overlap law.
* Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  switching identity (3.10), Proposition 5.1 and Theorem 5.6:
  the finite correlation and spatial inputs. The proof uses no
  four-dimensional Gaussian-limit conclusion.

The exploratory thermal route also consulted Panis,
[arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2),
the susceptibility derivative identity (4.4), Lemma 4.3,
and the discussion in Section 1.4.2. Its quantitative localization
of current avoidance assumes dimension greater than four.
The new lower bubble bound cannot be inserted as a replacement
for that missing three-dimensional localization. No improved
thermal derivative or pressure window is claimed from it.

The new results above concern the exact two-replica composite,
its field normalization, and its conditional full-law selection.
They leave the original magnetic non-Gaussian conformal-limit
problem open.

## Ninth-batch continuation

[Joint replica decoupling](replica-joint-decoupling.md) proves
the joint extension under the same \(Q_R\to0\) premise:
all finitely many pair overlaps converge to independent unit
white noises. A replica cycle expansion and GKS squeeze pay
the mixed moments; a four-cycle operator estimate also makes
the noises independent of all constituent magnetic scaling
limits along their actual convergent subsequences. Conditional
convergence against complete base replicas has its precise
additional-replica scope. None of these conclusions selects
the magnetic field law or its fixed amplitude.

## Eleventh-batch continuation: the product branch is identified

[Replica product identification](replica-product-identification.md)
extends Section 7's bounded nonzero product normalization to a
law identification. Under actual \(C\in{\rm RV}_\rho\),
\(\rho>3/2\), every magnetic subsequence has the actual
overlap limit \(\Phi^a\Phi^b\), defined by \(L^2\) mollification,
jointly with the constituent fields and all Schwartz moments.
MMS pays a quantitative spatial translation estimate; a positive
Fourier smoother pays the same-replica approximation.
Strong covariance-kernel convergence also fixes the canonical
bubble amplitude along that magnetic subsequence.

Under the separate actual unit-covariance scaling premise,
MMS upgrades weak covariance convergence to a uniform
pointwise asymptotic. At \(\Delta=3/4\), this gives
\(B_R\sim4\pi c^{-4}\log R\), resolving the coefficient
under that stronger hypothesis. It is not a consequence
of radial endpoint regular variation alone.
The concurrent [CP note](replica-characteristic-propagation.md)
quantifies the \(Q_R\to0\) branch at arbitrary characteristic
strengths and in finite-array Wasserstein distance.
