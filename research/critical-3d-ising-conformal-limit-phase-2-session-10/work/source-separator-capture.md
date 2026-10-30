# Positive sources retain slow separator mass

Date: **2026-10-29 (America/Los_Angeles)**. Read baseline:
`main@be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1`.
The complete unit `ENTRY.md` was reread. This is new exploration of
the source-specific gate SA26--SA27 in
[separator-scale-analysis.md](separator-scale-analysis.md), using
the actual conditional projections of
[block-capture-hierarchy.md](block-capture-hierarchy.md).

Companion files:
[source-separator-certificate.py](source-separator-certificate.py)
and [source-separator-certificate.json](source-separator-certificate.json).
No old checker was rerun.

## 1. Results and the conditional status of the scaling conclusion

There are three new results.

**An exact source-specific lower bound.** If a source correlates
with a retained-side observable `V`, and `V` is close to an
observable `U` retained by the other update, their contrast controls
how much of the source can disappear in alternating two-child
sweeps. The estimate uses ordinary source covariances and a
contrast variance. It applies to every actual conditional law,
including arbitrary exterior fields, and provides a lower bound on
the source's spectral mass near the unit eigenvalue.

**A positive critical source is already obstructed without a
scaling assumption.** Taking the source itself to be a planar spin
sum converts SA's small planar contrast into persistence of that
specified positive linear source. No worst-case nonlinear
eigenvector needs to be selected.

**Under the requested Riesz two-point moment limit, isotropic
diffuse positive sources also retain a fixed fraction of their
variance.** For an isotropic Gaussian test profile, every bounded
number of exact two-child sweeps leaves more than `7/16` of
the original variance in the scaling limit. Here “Gaussian”
describes the deterministic test profile; the Ising field is not
assumed Gaussian. This remains true when the two update blocks
overlap in a strip of width `w_L=o(L)`, where `L` is the source
scale. The argument takes the lattice limit at a fixed smooth slab
thickness before sending the slab thickness to zero.

The third result is a **necessary consequence of the requested
two-point limit**, not a proof that this limit exists. Its total
residual includes the unchanged exterior plateau. Conditional slow
mass is only concluded after subtracting that plateau, or for
parents chosen sufficiently large that the plateau tends to zero.
No convergence of conditional expectations to a Gaussian or
continuum conditional law is assumed.

## 2. Finite-law source and spectral inequalities

Work in one actual Ising law, either the original infinite law or
a finite ambient law. Let `Lambda` be a finite parent and let
`A union B=Lambda`; overlap is allowed. Write

\[
 P=\mathbb E(\,\cdot\mid\sigma_{\Lambda^c}),\qquad
 P_A=\mathbb E(\,\cdot\mid\sigma_{A^c}),\qquad
 P_B=\mathbb E(\,\cdot\mid\sigma_{B^c}),\qquad
 Q_k=(P_BP_A)^k.
\tag{SSC1}
\]

Every kernel retains the actual exterior record. Let the real
source `S` be centered, put `s=||S||^2>0`, and define the
**normalized** exterior plateau

\[
 q_{\rm ext}=\frac{\|PS\|^2}{s}.
\tag{SSC2}
\]

This is BC's absolute exterior variance divided by `s`. The source
need not have finite support for the algebra below, provided it is
in `L^2`; its portion outside the parent is part of this plateau.

Choose centered witnesses `U,V` satisfying

\[
                 P_AV=V,\qquad P_BU=U.
\tag{SSC3}
\]

Thus `V` is retained by the first child update and `U` by the
second. Let

\[
 v=\|V\|^2>0,\quad
 r=\frac{|\langle S,V\rangle|}{\sqrt{sv}},\quad
 T=P_AP_BP_A,\quad
 \delta=\frac{\langle V,(I-T)V\rangle}{v}.
\tag{SSC4}
\]

The exact witness energy satisfies

\[
 \begin{split}
 \delta
 &=\frac{\|V-P_BV\|^2}{v}\in[0,1],\\
 \delta
 &\le \frac{\|V-U\|^2}{v},\\
 \delta
 &\le1-\frac{\langle U,V\rangle^2}{\|U\|^2v}
       \quad\text{if }\|U\|>0.
 \end{split}
\tag{SSC5}
\]

The first inequality uses `U` as a competitor for the conditional
projection of `V`; the second optimizes its scalar multiple. In
particular, every quantity on the right can be calculated in the
same physical law using only two-point moments for linear sources.

Set `f=P_AS` and `m=2k-1`. The two-projection identity gives

\[
             \|Q_kS\|^2=\langle f,T^m f\rangle.
\tag{SSC6}
\]

For the unit vector `e=V/sqrt(v)`, spectral calculus and Cauchy--
Schwarz give

\[
 \begin{split}
 |\langle f,e\rangle|
 &\le \|T^{m/2}f\|
       +\|f\|\,\|(I-T^{m/2})e\|,\\
 \|(I-T^{m/2})e\|^2
 &\le\langle e,(I-T^m)e\rangle
 \le m\langle e,(I-T)e\rangle=m\delta.
 \end{split}
\tag{SSC7}
\]

Here `0<=T<=I`, `||f||<=sqrt(s)` and
`<f,e>=<S,V>/sqrt(v)`. Consequently

\[
 \boxed{\quad
 \frac{\|Q_kS\|^2}{s}
       \ge [\,r-\sqrt{(2k-1)\delta}\,]_+^2.
 \quad}
\tag{SSC8}
\]

The raw contrast upper bound from SSC5 may replace `delta`; a
larger substituted value only weakens the lower bound. This is a
bound on the specified source, not on an operator supremum.

### Subtract the exterior plateau explicitly

Since `PQ_k=P` and `(Q_k-P)S` is orthogonal to `PS`,

\[
 \boxed{\quad
 \frac{\|(Q_k-P)S\|^2}{s}
 \ge
 \left[[\,r-\sqrt{(2k-1)\delta}\,]_+^2-q_{\rm ext}\right]_+.
 \quad}
\tag{SSC9}
\]

Thus a large total residual can be accounted for entirely by the
exterior component when `q_ext` is large. SSC9 only certifies
additional conditional residual when the displayed overlap floor
exceeds `q_ext`.

There is a parallel spectral statement. Set
`E=P_A-P`, `F=P_B-P`, `K=EFE`, and let `nu_(ES)` be the spectral
measure of `ES` for `K`, as in SA26. For `0<gamma<1`, the mass of
the unit witness below `1-gamma` is at most `delta/gamma`.
Splitting `<f,e>` at this cutoff therefore gives

\[
 \boxed{\quad
 \frac{\nu_{ES}((1-\gamma,1])}{s}
 \ge
 \left[[\,r-\sqrt{\delta/\gamma}\,]_+^2-q_{\rm ext}\right]_+.
 \quad}
\tag{SSC10}
\]

Indeed, the full operator satisfies `T=P+K` on the relevant
orthogonal subspaces; its exterior spectral atom at one has mass
`||PS||^2`. SSC10 subtracts that mass, rather than identifying it
with a slow conditional mode.

### Record-centered version

Fix an actual exterior record `tau` and center `S,U,V` in that
conditional law. Write `s_tau=Var_tau(S)`,
`r_tau=|Corr_tau(S,V)|` and

\[
 \delta_\tau=
  \frac{\operatorname{Var}_\tau(V)
       -\|P_B(V-\mathbb E_\tau V)\|_\tau^2}
       {\operatorname{Var}_\tau(V)}.
\tag{SSC11}
\]

Then SSC8 and the spectral splitting proof give directly

\[
 \begin{split}
 \frac{\|(Q_k-P)S\|_\tau^2}{s_\tau}
   &\ge [r_\tau-\sqrt{(2k-1)\delta_\tau}]_+^2,\\
 \frac{\nu_{(P_A-P)S,\tau}((1-\gamma,1])}{s_\tau}
   &\ge [r_\tau-\sqrt{\delta_\tau/\gamma}]_+^2.
 \end{split}
\tag{SSC12}
\]

SSC5 also applies conditionally, using actual conditional
covariances and centered contrasts. There is no exterior variance
inside a fixed, centered fiber; averaging these fibers does not
remove the original global `q_ext`.

## 3. A predetermined positive critical source, without a Riesz premise

Take `S=V` in a fixed conditional experiment. Since `P_AV=V`,
Jensen's inequality applied to the spectral measure of `V` gives
the sharper bound

\[
 \frac{\|Q_k(V-\mathbb E_\tau V)\|_\tau^2}
      {\operatorname{Var}_\tau(V)}
 \ge(1-\delta_\tau)^{2k-1}
 \ge\operatorname{Corr}_\tau(U,V)^{4k-2}.
\tag{SSC13}
\]

Here `U,V` can be the two adjacent positive planar spin sums from
SA12. The proof of SA19 bounds their linear correlation, before it
is used as a lower bound on maximal correlation. Consequently, if
`L by L` patches have depth `d` in a parent and normal separation
`h`, then the same quantity

\[
 \epsilon_{L,h,d}
   =\frac{C_{\rm IR}h+9L^2m_+(d)}{B_{\lfloor L/2\rfloor}}
\tag{SSC14}
\]

bounds `1-Corr_tau(U,V)` uniformly over every actual exterior
record. Whenever it is below one, SSC13 leaves at least
`(1-epsilon_(L,h,d))^(4k-2)` of the centered **specified planar
source** variance. With the depth choices of SA20, this tends to
one for fixed `k` and fixed `h`. This statement is unconditional
for the original critical model. The source has a thin planar
support; the next sections address isotropic diffuse sources
conditionally on the requested two-point scaling.

For these depth choices the planar source's original exterior
plateau also vanishes after normalization. Indeed SA20 gives
`m_+(d)L^2<=C_IR h/9`, so every conditional source mean is bounded
by that constant, whereas its original variance is at least
`L^2 B_floor(L/2)>=c L^(5/2)`. Thus its normalized exterior
plateau is `O(h^2/L^(5/2))`. The persistence in SSC13 is therefore
genuine conditional slow-source mass, with the same unquantified
cost of placing the finite parent sufficiently far away.

## 4. The Riesz premise already restricts the exponent

Assume the requested integrated two-point moment limit, writing
`alpha=2 Delta_sigma`:

\[
 \begin{split}
 X_L(f)&=cL^{\Delta_\sigma-3}\sum_{x\in\mathbb Z^3}
                     \sigma_x f(x/L),\\
 \mathbb E X_L(f)X_L(g)&\longrightarrow
 \mathcal C_\alpha(f,g)
   :=\iint\frac{f(x)g(y)}{|x-y|^\alpha}\,dx\,dy,
 \qquad 1<\alpha<2,
 \end{split}
\tag{SSC15}
\]

for real Schwartz tests. The result below only uses this two-point
part of the target. In the full target, the integrated covariance
is fixed by the Riesz covariance away from the diagonal and exact
dilation homogeneity; a translation-invariant diagonal contact
distribution has degree `-3-j`, incompatible with `-alpha` here.

For completeness, SSC15 combined with the original MMS bounds
implies a useful restriction. Choose two positive smooth compact
bumps whose supports have fixed positive separation. For all
contributing lattice pairs, there are fixed `0<a<b<infinity` with
`aL<=||x-y||_infinity<=||x-y||_1<=bL`. Thus

\[
 g(\lceil bL\rceil)\le G(y-x)
                      \le g(\lfloor aL\rfloor).
\tag{SSC16}
\]

The two bump coefficient sums are each asymptotic to a positive
constant times `L^3`. Their covariance limit in SSC15 is finite and
strictly positive. SSC16 therefore gives, after rescaling `L` and
using monotonicity,

\[
                   c_0 n^{-\alpha}\le g(n)\le C_0 n^{-\alpha}
                   \quad\text{for all sufficiently large }n.
\tag{SSC17}
\]

This is a two-sided order estimate conditional on SSC15, not an
unconditional pointwise critical theorem. It implies
`B_n=O(n^(2-alpha))`. SA11 gives the unconditional lower bound
`B_n>=c sqrt(n)`, so SSC15 necessarily has

\[
                  \boxed{\quad1<\alpha\le\tfrac32,
                         \qquad\tfrac12<\Delta_\sigma\le\tfrac34.
                         \quad}
\tag{SSC18}
\]

The primary non-elementary facts used in this step are precisely
the Duminil-Copin--Panis Theorem 1.3 and MMS comparisons already
stated and derived into SA11. No pointwise scaling assumption is
added to SSC15.

## 5. Smooth slabs approach a common plane in covariance norm

Let `phi>=0` be a nonzero Schwartz function on `R^2`. In the Riesz
covariance space, write `w_t=delta_t tensor phi` for the sheet at
normal coordinate `t`. Its self-energy is finite because
`alpha<2`. For a normal separation `h`,

\[
 \|w_0-w_h\|_{\mathcal C_\alpha}^2
 =2\iint\phi(z)\phi(z')
   \left[|z-z'|^{-\alpha}
     -( |z-z'|^2+h^2)^{-\alpha/2}\right]dz\,dz'.
\tag{SSC19}
\]

The convolution of `phi` with its reflected copy is at most
`||phi||_2^2`. The exact tangent integral is

\[
 \begin{split}
 \int_{\mathbb R^2}
  \left[|z|^{-\alpha}-(|z|^2+h^2)^{-\alpha/2}\right]dz
 &=2\pi\int_0^\infty
   r\left[r^{-\alpha}-(r^2+h^2)^{-\alpha/2}\right]dr\\
 &=\frac{2\pi}{2-\alpha}|h|^{2-\alpha}.
 \end{split}
\tag{SSC20}
\]

Consequently

\[
 \|w_0-w_h\|_{\mathcal C_\alpha}^2
 \le\frac{4\pi}{2-\alpha}\|\phi\|_2^2|h|^{2-\alpha}.
\tag{SSC21}
\]

To use only tests covered by SSC15, fix a smooth probability
density `eta` supported in `(1,2)` and define

\[
 g_\epsilon^+(u,z)=\epsilon^{-1}\eta(u/\epsilon)\phi(z),
 \qquad
 g_\epsilon^-(u,z)=\epsilon^{-1}\eta(-u/\epsilon)\phi(z).
\tag{SSC22}
\]

For each **fixed** positive `epsilon`, these are Schwartz tests
supported on opposite sides of the plane. They are averages of
`w_(epsilon t)` and `w_(-epsilon t)`. Hilbert-space Jensen and
SSC21 imply

\[
 \mathcal C_\alpha(g_\epsilon^+-g_\epsilon^-,
                   g_\epsilon^+-g_\epsilon^-)
 \le \frac{4\pi}{2-\alpha}\|\phi\|_2^2
                       (4\epsilon)^{2-\alpha}.
\tag{SSC23}
\]

Both tests tend in covariance norm to `w_0`. For any nonzero
nonnegative source test `f`, define

\[
 s_\infty=\mathcal C_\alpha(f,f),\quad
 b_\infty=\mathcal C_\alpha(w_0,w_0),\quad
 a_\infty=\mathcal C_\alpha(f,w_0),\quad
 \rho_{f,\phi}=\frac{a_\infty}{\sqrt{s_\infty b_\infty}}>0.
\tag{SSC24}
\]

Strict positivity follows from the positive Riesz kernel. In
particular it holds for isotropic nonnegative smooth sources.
The limiting source--slab correlation is `rho_(f,phi)`, and the
normalized slab contrast tends to zero.

The sheet is used only as a vector in the completion of the
covariance space. SSC15 is applied to the smooth slabs before
`epsilon` is sent to zero. No simultaneous lattice mesh and sheet
thickness limit, random boundary trace conditioning, or Gaussian
conditional formula is used.

## 6. A source obstruction that survives submacroscopic overlap

At source scale `L`, let the finite parent be a cube and choose
updates of its left and right parts. More generally allow an
overlap strip of half-width `w_L>=0`:

\[
 A_L=\Lambda_{R_L}\cap\{x_1\le w_L\},\qquad
 B_L=\Lambda_{R_L}\cap\{x_1\ge-w_L\},\qquad
                           w_L/L\longrightarrow0.
\tag{SSC25}
\]

For any fixed `epsilon>0`, the lattice observable
`V_(L,epsilon)=X_L(g_epsilon^+)` is eventually retained by `P_A`,
and `U_(L,epsilon)=X_L(g_epsilon^-)` is retained by `P_B`. Values
outside the finite parent are retained by both projections and
are already included in the exterior plateau. This observation
also permits noncompact Schwartz profiles.

Apply SSC8 to these actual lattice observables and the source
`S_L=X_L(f)`. First send `L` to infinity, using SSC15 for this
fixed finite list of smooth tests. Then send `epsilon` to zero,
using SSC23--SSC24. For every fixed number `k` of sweeps,

\[
 \boxed{\qquad
 \liminf_{L\to\infty}
       \frac{\|Q_{L,k}S_L\|^2}{\|S_L\|^2}
             \ge\rho_{f,\phi}^{2}>0.
 \qquad}
\tag{SSC26}
\]

The conclusion holds for any choices of finite parent radii
`R_L`; the bound may then reside wholly in the exterior plateau.
Writing `q_(ext,L)=||P_L S_L||^2/||S_L||^2`, the genuinely
conditional conclusion is

\[
 \liminf_{L\to\infty}
  \frac{\|(Q_{L,k}-P_L)S_L\|^2}{\|S_L\|^2}
 \ge\left[\rho_{f,\phi}^{2}
                -\limsup_{L\to\infty}q_{{\rm ext},L}\right]_+.
\tag{SSC27}
\]

For every fixed `gamma>0`, the same ordered limits in SSC10 give

\[
 \liminf_{L\to\infty}
   \frac{\nu_{(P_{A_L}-P_L)S_L}((1-\gamma,1])}{\|S_L\|^2}
 \ge\left[\rho_{f,\phi}^{2}
                -\limsup_{L\to\infty}q_{{\rm ext},L}\right]_+.
\tag{SSC28}
\]

This is the requested source-specific slow-mass conclusion: when
the exterior plateau is small, a positive fraction of a positive
diffuse source lies arbitrarily near the unit separator spectrum.
It cannot be discarded as a mode irrelevant to the source.

If instead the overlap is comparable to `L`, the retained slabs
cannot approach the same plane in this argument. Their minimal
macroscopic separation remains positive. This removes this
particular obstruction, but establishes no contraction theorem or
sufficient overlap width. Large-scale operator obstructions can
also persist for probes larger than the chosen source scale.

### Isolating the conditional part with finite deep parents

Critical uniqueness permits a diagonal sequence of finite parent
radii for which `q_(ext,L)->0` and the same source obstruction
holds uniformly over every exterior record. This statement
requires no rate of convergence.

For a finite collection of linear observables at a fixed `L`, let
`W` bound their coefficient `ell^1` norms. If their supports are at
depth `d`, the monotone coupling used in SA17 bounds conditional
means by `m_+(d)W` and raw second-moment errors by `4m_+(d)W^2`.
Choose `d` to make these errors as small as desired. For Schwartz
observables, first truncate their absolutely summable lattice
coefficients; choose the tail error small compared with `1/(1+W)`
and then choose the depth. This controls all means and second
moments uniformly over the entire exterior record space.

At scale `L`, apply this construction to `f` and the finite family
of slabs with `epsilon=1/j`, `j<=J_L`, where `J_L` tends to
infinity. Choose the errors to tend to zero. For each fixed `j`,
the conditional moments then tend uniformly to their original
infinite-law limits. In particular, `q_(ext,L)->0`. SSC12 and the
same ordered limits prove

\[
 \liminf_{L\to\infty}\inf_\tau
 \frac{\|(Q_{L,k}-P_L)S_L\|_\tau^2}
      {\operatorname{Var}_\tau(S_L)}
 \ge\rho_{f,\phi}^{2},
 \qquad\text{each fixed }k,
\tag{SSC29}
\]

with the corresponding all-record lower bound on the spectral
mass in every fixed interval `(1-gamma,1]`. These are finite
conditional experiments throughout. No claim is made about the
common sigma algebra of two infinite half-space updates.

There is no supplied bound on `R_L/L`, a source-scale mixing
exponent, or an allowed quantitative growth rate of `k`. The
ordered limits do permit a further sufficiently slow diagonal
choice `k_L->infinity`, but do not yield a numerical work estimate.

## 7. Explicit isotropic profile: a uniform floor above `7/16`

Choose the normalized standard Gaussian **test profiles**

\[
 f(x)=(2\pi)^{-3/2}e^{-|x|^2/2},\qquad
 \phi(z)=(2\pi)^{-1}e^{-|z|^2/2}.
\tag{SSC30}
\]

The radial Gaussian integral gives

\[
 s_\infty=2^{-\alpha}
       \frac{\Gamma((3-\alpha)/2)}{\Gamma(3/2)},\qquad
 b_\infty=2^{-\alpha}\Gamma(1-\alpha/2).
\tag{SSC31}
\]

For the source--sheet covariance, the difference of an independent
three-dimensional standard Gaussian point and a planar standard
Gaussian point has coordinate variances `(1,2,2)`. A radial and
angular decomposition therefore gives

\[
 \begin{split}
 a_\infty&=s_\infty H_\alpha,\qquad
 H_\alpha=\int_0^1(1-u^2/2)^{-\alpha/2}\,du,\\
 \rho_\alpha^2
 &=\frac{2H_\alpha^2}{B(1-\alpha/2,1/2)}.
 \end{split}
\tag{SSC32}
\]

These are integrals of deterministic profiles against the Riesz
kernel. They do not assert a Gaussian spin law or Gaussian
conditioning.

By SSC18, `q=1-alpha/2` lies in `[1/4,1/2)`. The beta integral
decreases with `q`. A sharper analytic bound than the initial
quarter floor follows by setting `t=u^4` in its endpoint integral.
The function `(1+s)^(-1/2)` is convex on `[0,1]`, so it lies below
its endpoint chord `1-(1-1/sqrt(2))s`. Therefore

\[
 \begin{split}
 B(q,1/2)&\le B(1/4,1/2)
     =4\int_0^1\frac{du}{\sqrt{1-u^2}\sqrt{1+u^2}}\\
 &\le4\int_0^1\frac{1-(1-1/\sqrt2)u^2}{\sqrt{1-u^2}}\,du\\
 &=\pi(1+1/\sqrt2).
 \end{split}
\tag{SSC33}
\]

Also `H_alpha` increases with `alpha`, and
`H_1=pi/(2 sqrt(2))`. Thus

\[
 \boxed{\qquad
 \rho_\alpha^2\ge\frac{\pi}{4(1+1/\sqrt2)}>\frac7{16},
                \qquad1<\alpha\le\frac32.
 \qquad}
\tag{SSC34}
\]

The final strict rational comparison uses only `pi>3` and
`1/sqrt(2)<5/7`: their substituted ratio is exactly `7/16`.
Combining SSC26 and SSC34 proves the claimed uniform
`7/16` obstruction for this fixed isotropic Gaussian source in
the requested Riesz branch, including any overlap `w_L=o(L)`.
SSC27 gives the conditional part after paying `q_ext`, and SSC29
isolates more than `7/16` of conditional variance for suitably
deep finite parents. Thus the source-specific route cannot simply
assume these common planar modes have negligible mass for the
positive Gaussian source.

A compactly supported test is a different profile. Fix smooth
radial cutoffs tending to one and truncate both `f` and `phi`.
Their covariance integrals converge uniformly for
`alpha in [1,3/2]`: the kernels are dominated by
`|x-y|^(-1)+|x-y|^(-3/2)`, which is integrable against these
Gaussian products, including the two-dimensional sheet
self-energy. Their positive variances stay uniformly away from
zero, so the squared correlations also converge uniformly.
Consequently, for **every fixed threshold `theta<7/16`**, a
fixed sufficiently large smooth truncation has squared overlap
greater than `theta` throughout the forced exponent range. For
example one may choose `theta=5/12>1/3`. This crosses the remaining
one-third threshold for total residual in the Riesz branch with a
positive compact isotropic source. A conditional residual claim
still pays the exterior term in SSC27, or uses the deep-parent
construction SSC29. The truncation is not identified with the
Gaussian profile.

For this tangential profile `||phi||_2^2=1/(4pi)`, so SSC23 becomes
the particularly simple continuum contrast estimate

\[
          D_\epsilon\le
             \frac{(4\epsilon)^{2-\alpha}}{2-\alpha}.
\tag{SSC35}
\]

## 8. New exact execution

The companion script contains two independent new calculations.

**Actual exterior fields in a physical four-spin square.** The
square is embedded in `Z^3`, with all four original internal bonds.
Each corner has four distinct exterior neighbours; there are 16
distinct exterior spins. At `t=tanh(beta)=9/40`, the script checks
all `5^4=625` possible four-tuples of neighbour spin sums. With
their binomial multiplicities these represent all `2^16=65,536`
actual exterior spin records. The source is the positive linear
combination

\[
 S=(\sigma_0+\sigma_1)/10+\sigma_2+\sigma_3,
 \qquad U=\sigma_0+\sigma_1,\quad V=\sigma_2+\sigma_3.
\tag{SSC36}
\]

Every quantity is centered in its actual conditional law. Integer
high-temperature weights are summed over the 16 interior states;
conditional projections and all comparisons use exact rational
arithmetic. Across `k=1,2,3`, it verifies 1,875 source variational
inequalities, of which 601 have a strictly positive lower bound,
and 1,875 witness-source Jensen inequalities, of which 1,200 are
strict. These are new arbitrary-boundary source quantities, not
reruns of the earlier free-square channel calculation.

**Rational Gaussian/Riesz overlap enclosures.** The two positive
series

\[
 \begin{split}
 B(q,1/2)&=\sum_{n\ge0}
       \frac{\binom{2n}{n}}{4^n(n+q)},\\
 H_\alpha&=\sum_{n\ge0}
       \frac{(\alpha/2)_n}{n!(2n+1)2^n}
 \end{split}
\tag{SSC37}
\]

give exact rational upper and lower enclosures when their tails
are bounded. The script uses 257 beta terms and a tail at most
`1/8`, from `binom(2n,n)/4^n<=1/sqrt(n+1)` and an integral
comparison. The binomial bound follows by induction from its
one-step recurrence. It uses 32 `H` terms and a geometric tail at
most `1/(65*2^31)`. The resulting outward-rounded displays are:

| `alpha` | Certified interval containing `rho_alpha^2` |
| --- | --- |
| `1` | `[0.7719, 0.8035]` |
| `5/4` | `[0.6671, 0.6892]` |
| `3/2` | `[0.5211, 0.5338]` |
| `7/4` | `[0.3126, 0.3169]` |

The exact rational endpoints are in the JSON. The `alpha=1` and
`7/4` rows illustrate the formula outside the strict forced range
`1<alpha<=3/2`; they are not candidate exponents added to the
original model. The uniform floor SSC34 is analytic over the
whole forced interval, not inferred from these four samples.

The original new execution command was

```text
UV_CACHE_DIR=/tmp/ising-unit10-source-uv-cache uv run --offline --no-project python work/source-separator-certificate.py
```

and returned `PASS`. The subsequent analytic sharpening SSC33--SSC34
was recorded with `--profile-bound-only`. That path verifies the
new rational comparison and updates only profile-bound metadata;
it preserves the completed 625-field calculation and the saved
four rational overlap enclosures without rerunning them.

## 9. Sources, limits, and the remaining constructive choice

The projection and Riesz-profile arguments are derived in full
above. Their non-elementary critical inputs are inherited from SA:

- [Duminil-Copin--Panis, arXiv:2404.05700v1](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf),
  Theorem 1.3, equation (1.12), and the MMS comparisons in footnote
  1, used through SA11 and in SSC16--SSC18.
- [Aizenman--Duminil-Copin--Sidoravicius, *Random Currents and
  Continuity of Ising Model's Spontaneous Magnetization*](https://www.unige.ch/~duminil/publi/Ising3d.pdf),
  Corollary 1.5 and Proposition B.1, giving the critical uniqueness
  modulus used in the finite-parent diagonal construction. SA's
  unconditional planar contrast also uses Proposition 1.3.

The main unconditional advance is the actual-law variational
source bound and its application to positive planar sources. The
diffuse-source `7/16` floor is conditional on the requested
Riesz two-point moment limit. It neither disproves that target nor
establishes it; it rules out a bounded-sweep, submacroscopic-overlap
capture mechanism for this natural source **if that target holds**.

A useful constructive continuation must therefore retain and
represent a non-negligible slow source component, permit a growing
sweep count, or use overlap comparable to the source scale. The
last option escapes the present source witness but remains
unproved. All three routes must still pay the original exterior
plateau independently. No all-scale Binder floor, non-Gaussian
limit, or conformal-invariance result has been obtained here.

The complementary all-observable rank obstruction is in
[separator-rank-obstruction.md](separator-rank-obstruction.md),
RK1--RK23. That result concerns every fixed finite number of slow
directions. The present result identifies positive mass for a
specified physical source and keeps its exterior contribution
separate.
