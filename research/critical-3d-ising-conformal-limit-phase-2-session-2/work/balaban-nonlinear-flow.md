# A scalar block flow preserving the nonlinear response

Date: 2026-10-28 (America/Los_Angeles). Continuation from main c394e0d3.
The complete ENTRY.md was reread. This is forward exploration of the
Bałaban route, with author derivations rather than an independent review.
The state is exactly the infinite-volume critical free state in the
problem. No conclusion about the full conformal-limit proposition is
asserted.

## 1. Outcome

The massive separator construction leaves a strong interaction on
whole interior-cell configurations. This note shows that its source
response can be compressed further to **one magnetization per cell**
while preserving its existing nonlinear budget relatively, including
after normalization by the actual variance.

Let f be a strictly positive Schwartz function with
|grad log f|<=K, let X=b sum_x f(ax) sigma_x, and delete a fixed
residue class of the grid separator Sigma_m. In each surviving
interior replace the source coefficient by its minimum in that cell.
The resulting source Z is a positive linear combination of the
interior magnetizations. If m tends to infinity and am tends to zero,
then

\[
 \frac{\operatorname{Var}Z}{\operatorname{Var}X}=1+O_f(m^{-1}+am),
 \qquad
 \frac{-\kappa_4(Z)}{-\kappa_4(X)}=1+O_f(m^{-1}+am).
 \tag{BN1}
\]

For every positive source strength, the same relative comparison
holds for the complete pressure deficit

\[
 \mathscr N_X(t)=\tfrac12t^2\operatorname{Var}X-\log Ee^{tX},
 \tag{BN2}
\]

uniformly on the whole strength axis. It still holds when X and Z
are divided by their own actual standard deviations. In particular,
their normalized fourth defects, or Binder ratios, differ by a
relative O_f(m^(-1)+am).

These are actual-model lower and upper comparisons. They use only
translation invariance, the ordinary positive-field GHS inequality,
the scalar Lee--Yang property and positivity of zero-field
correlations. They do not adopt the stronger signed covariance
comparison or a Binder-growth hypothesis used for the sparse
plane-source transfer in [plane-defect-transfer.md](plane-defect-transfer.md).
The geometric operation differs: most original coefficients remain
in the bulk here, whereas the earlier plane source moves their mass
onto the separator.

The restriction to a positive log-Lipschitz profile loses no
Gaussian/non-Gaussian detection target. The single fixed Schwartz
profile f_*(x)=exp(-sqrt(1+|x|^2)) detects Gaussianity of every
actual all-moment Ising tangent, as proved in Section 8.

The estimates preserve a fourth defect if one is present; they do
not create an absolute positive limiting floor. The exact scalar
block law need not have a closed short-range interaction after this
additional compression.

## 2. A positive-source deletion lemma

For a nonnegative summable coefficient vector q set

\[
 F(q)=\log E e^{\sum_xq_x\sigma_x},\qquad
 V(q)=\sum_{x,y}q_xG(x,y)q_y,\qquad
 N(q)=\tfrac12V(q)-F(q).
 \tag{BN3}
\]

Initially work with finite sources in a finite free box. All
inequalities below pass first through the prescribed free exhaustion
and then through an absolute source truncation. At any fixed mesh
the Schwartz sources are summable, so their spin sums are bounded.

Write C_q for the covariance under the genuine spin-source tilt q.
Ordinary GHS implies entrywise C_q<=G for q>=0: along a positive
field ray, each covariance has derivative equal to a nonpositive
third cumulant. Thus

\[
 \partial_x\partial_yN(q)=G(x,y)-C_q(x,y)\ge0,
 \qquad \partial_xN(q)\ge0.
 \tag{BN4}
\]

The gradient at zero is zero by spin flip, and integrating the
entrywise nonnegative Hessian along a positive ray gives the second
inequality. More generally grad N is coordinatewise increasing on
the positive cone. No assertion that this Hessian is positive
semidefinite on signed vectors is used.

For a fixed nonnegative source q, its finite-spin Lee--Yang product
gives N(tq) as a sum of terms
g(t^2/r_j^2), where g(s)=s-log(1+s). A possible Gaussian factor
cancels from this deficit. The elementary inequalities

\[
 2g(s)\le\frac{2s^2}{1+s}\le4g(s),\qquad s\ge0,
 \tag{BN5}
\]

therefore give

\[
 2N(tq)\le t\frac d{dt}N(tq)\le4N(tq).
 \tag{BN6}
\]

For the left inequality, log(1+s)>=s/(1+s). For the right one,
the derivative of 2s-2log(1+s)-s^2/(1+s) is s^2/(1+s)^2 and its
value at zero is zero. This also proves the radial bounds

\[
 \lambda^4N(q)\le N(\lambda q)\le\lambda^2N(q)
       \quad(0\le\lambda\le1).
 \tag{BN7}
\]

The finite-source scalar product and limiting argument are the same
ones used in pressure-scaling.md and conditional-nonlinearity.md;
no multivariate convex-gauge premise enters (BN5)--(BN7).

Now let A be any random set of source sites, sampled independently
of the spin law, with Pr(x in A)<=p for every x. Put q^A=q 1_(A^c).
The random set is used only to average deterministic source
inequalities; no mixture spin law is introduced. With d=q-q^A>=0,
(BN4) gives

\[
\begin{aligned}
 0\le N(q)-N(q^A)
 &=\int_0^1\nabla N(q^A+sd)\cdot d\,ds\\
 &\le\nabla N(q)\cdot d.
\end{aligned}
 \tag{BN8}
\]

Average the last expression and use (BN6) at t=1. This proves

\[
 \boxed{
 (1-4p)N(q)\le E_A N(q^A)\le N(q).
 }
 \tag{BN9}
\]

The same assertion holds for every amplitude tq with the same p.
It is informative when 4p<1. Dependence between the deleted sites
is unrestricted. In particular, the fact that grid-plane deletions
are highly correlated is harmless here.

Two simpler averages will also be needed. Positivity of G and the
union bound yield

\[
 (1-2p)V(q)\le E_A V(q^A)\le V(q),\qquad
 E_A V(q1_A)\le pV(q).
 \tag{BN10}
\]

The second bound uses Pr(x,y in A)<=p; it does not replace that
probability by p^2.

The zero-field four-point tensor has -U_4>=0. One may use its
random-current representation, or obtain its sign by differentiating
the GHS third cumulant at zero in a positive one-spin direction.
Repeated indices are allowed. Thus the fourth defect
Q(q)=-kappa_4(sum q_x sigma_x) is a polynomial with nonnegative
coefficients, homogeneous of degree four. The corresponding direct
deletion estimate is

\[
 (1-4p)Q(q)\le E_AQ(q^A)\le Q(q).
 \tag{BN11}
\]

It also follows by sending t to zero in (BN9), since
N(tq)=t^4 Q(q)/24+O(t^6). The direct tensor proof makes clear that
there is no division by a small fourth defect in this estimate.

## 3. From an offset average to every fixed grid

For r in {0,...,m-1}^3 let

\[
 \Sigma_m^r=\{x:x_i\equiv r_i\pmod m\text{ for some }i\},
 \qquad U_m^r=\mathbb Z^3\setminus\Sigma_m^r,
 \qquad p_m=1-(1-1/m)^3.
 \tag{BN12}
\]

A uniform r deletes each site with probability exactly p_m. Take
w_x=b f(ax), b>0, and assume

\[
 f>0,\quad f\in\mathcal S(\mathbb R^3),\qquad
 |\log f(u)-\log f(v)|\le K|u-v|.
 \tag{BN13}
\]

Put X_r=sum_(x in U_m^r) w_x sigma_x and h_m=sqrt(3) K am.
Translation invariance identifies its law with the source on a
fixed grid whose coefficient is w_(x+r). Representatives of the
offset difference can be chosen with Euclidean length at most
sqrt(3)m, so these coefficients lie between e^(-h_m)w_x and
e^(h_m)w_x.

Both the fourth defect and N are coordinatewise increasing on
nonnegative sources; (BN7) supplies the radial estimate for N.
Consequently, for any pair of offsets r,s and every t>=0,

\[
 \mathscr N_{X_r}(t)\le e^{4h_m}\mathscr N_{X_s}(t),
 \quad Q(X_r)\le e^{4h_m}Q(X_s),
 \quad V(X_r)\le e^{2h_m}V(X_s).
 \tag{BN14}
\]

Combine this uniform offset comparison with (BN9)--(BN11). For
every fixed r, whenever 4p_m<1,

\[
\begin{aligned}
 e^{-4h_m}(1-4p_m)\mathscr N_X(t)
   &\le\mathscr N_{X_r}(t)\le\mathscr N_X(t),\\
 e^{-4h_m}(1-4p_m)Q(X)
   &\le Q(X_r)\le Q(X),\\
 e^{-2h_m}(1-2p_m)V(X)
   &\le V(X_r)\le V(X).
\end{aligned}
 \tag{BN15}
\]

In particular a source-dependent or strength-dependent choice of
offset is unnecessary. The same fixed grid works simultaneously
for every strength and for every profile satisfying (BN13), with
its stated K.

Apply the same translation comparison to the separator-only source
W_r=X-X_r. The second inequality in (BN10) gives the useful
relative fluctuation estimate

\[
 \operatorname{Var}W_r\le e^{2h_m}p_m\operatorname{Var}X.
 \tag{BN16}
\]

This statement concerns the original marginal variance of a sparse
source. It is different from the stronger uniform conditional
variance on the massive hidden separator graph.

## 4. One magnetization per retained cell

Fix an offset r. The remaining spins form interiors
I_z=r+mz+{1,...,m-1}^3. Set

\[
 S_z=\sum_{x\in I_z}\sigma_x,
 \qquad f_z^- =\min_{x\in I_z}f(ax),
 \qquad Z=b\sum_z f_z^-S_z.
 \tag{BN17}
\]

There is now only one scalar source observable per cell. Its joint
law is the exact pushforward of the retained configuration law;
all generated interactions are retained implicitly in that law.
The coefficient vector of Z is nonnegative and no larger than w.
Within a cell its diameter bound and (BN13) give
e^(-h_m)w_x<=b f_z^-<=w_x. Applying (BN7) and homogeneity to (BN15)
yields the main comparison:

\[
 \boxed{
 \begin{aligned}
 \alpha_4\mathscr N_X(t)&\le\mathscr N_Z(t)
                                      \le\mathscr N_X(t),\quad t\ge0,\\
 \alpha_4Q(X)&\le Q(Z)\le Q(X),\\
 \alpha_2V(X)&\le V(Z)\le V(X),
 \end{aligned}
 \quad
 \alpha_4=e^{-8h_m}(1-4p_m),\quad
 \alpha_2=e^{-4h_m}(1-2p_m).
 }
 \tag{BN18}
\]

Both lower factors tend to one under m->infinity and am->0.
All amplitudes b cancel from the relative estimates. No critical
exponent, variance lower bound, current-intersection hypothesis,
or Binder-growth assumption has been inserted.

The coarse source remains a positive linear source in the original
spins. Its GHS and scalar Lee--Yang properties are inherited through
that representation. They are not asserted for every nonlinear
function of the coarse scalar record, nor for its hard-constrained
conditional fibers.

## 5. Normalization and the nonlinear lower bound

Let v=V(X), v_Z=V(Z), and use each variable's actual variance:

\[
 \widehat X=X/\sqrt v,\qquad
 \widehat Z=Z/\sqrt{v_Z},\qquad
 B_X=Q(X)/v^2,\quad B_Z=Q(Z)/v_Z^2.
 \tag{BN19}
\]

At each fixed mesh v and v_Z are strictly positive. Since v_Z<=v,
radial monotonicity and (BN18) show that
N_Z(t/sqrt(v_Z))>=alpha_4 N_X(t/sqrt v). For the other direction
use N_Z<=N_X and the upward fourth-power radial bound. Thus

\[
 \boxed{
 \alpha_4\mathscr N_{\widehat X}(t)
 \le\mathscr N_{\widehat Z}(t)
 \le\alpha_2^{-2}\mathscr N_{\widehat X}(t),\qquad t\ge0,
 \quad
 \alpha_4B_X\le B_Z\le\alpha_2^{-2}B_X.
 }
 \tag{BN20}
\]

This is a relative lower control of the actual normalized quartic
response through the scalar block map. It remains informative even
if B_X tends to zero arbitrarily quickly: no error term has been
divided by B_X. For example m comparable to a^(-1/2) makes the
relative error O_f(sqrt a).

For every 2<s<4, the complete Mellin deficit

\[
 \mathfrak M_s(Y)=\int_0^\infty
            \mathscr N_Y(t)t^{-s-1}\,dt
 \tag{BN21}
\]

is finite at each fixed mesh. At the origin the deficit is O(t^4),
and at infinity it is at most t^2 Var(Y)/2. Therefore (BN20)
integrates directly to the same two-sided relative comparison for
M_s(hat X) and M_s(hat Z), simultaneously for each s in (2,4).
This uses the full strength axis rather than a cutoff in t.

## 6. A normalized law approximation and a source experiment

The scalar block map also preserves the normalized law, with a
direct coupling on the original probability space. Write X-Z=A+W_r,
where A is the nonnegative-coefficient source lost by flattening
inside the interiors. Its coefficients are at most
(1-e^(-h_m))w, so positivity of G and (BN16) imply

\[
 \|X-Z\|_2\le\epsilon\sqrt v,
 \qquad
 \epsilon=(1-e^{-h_m})+e^{h_m}\sqrt{p_m}.
 \tag{BN22}
\]

Since X-Z itself is a positive source, GHS and spin flip give its
centered sub-Gaussian bound with its actual variance. For each
fixed finite p>=1,

\[
 \|X-Z\|_{L^p}\le C_p\epsilon\sqrt v,
 \qquad
 \|\widehat X-\widehat Z\|_{L^p}\le2C_p\epsilon.
 \tag{BN23}
\]

For the second inequality, use
|sqrt(v_Z)-sqrt v|<=||X-Z||_2 and the same Gaussian moment bound
for Z. Thus every fixed mixed moment of a finite family of such
normalized probes is approximated on the same grid, by Holder and
uniform Gaussian moment bounds. This does not assume a continuum
limit already exists.

For a complete source-law statement, let mu_(t hat X) and
mu_(t hat Z) be the corresponding genuine full-spin tilts. Their
source coefficient difference d can have signs because the two
normalizers differ. It nevertheless has the pointwise envelope

\[
 |d_x|\le\frac{w_x-z_x}{\sqrt v}
       +z_x\left(\frac1{\sqrt{v_Z}}-\frac1{\sqrt v}\right).
 \tag{BN24}
\]

Its zero-field absolute-source covariance norm is at most 2epsilon
by (BN22). The interpolating source fields are nonnegative for
t>=0; GHS bounds their covariance entrywise by G. For t<0 use
spin flip. The entropy interpolation formulas therefore give

\[
 \boxed{
 D(\mu_{t\widehat X}\Vert\mu_{t\widehat Z})
 +D(\mu_{t\widehat Z}\Vert\mu_{t\widehat X})
 \le4t^2\epsilon^2,
 \qquad t\in\mathbb R.
 }
 \tag{BN25}
\]

Only an absolute coefficient envelope is used in this signed
direction; no signed covariance ordering is assumed. Because
Z is measurable in the scalar cell record, mu_(t hat Z) can be
reconstructed from its tilted scalar record using the original
zero-source conditional spin kernel given that record. That kernel
is exact, but it is not proved local here.

The bounds of this note concern the original zero-field law and its
stated source tilts. They are not claimed uniformly under an
arbitrary weight on the scalar block record; such a weight can
destroy the positive-source inequalities used in (BN4).

Here epsilon=O_f(m^(-1/2)+am). At m comparable to a^(-2/3), both
the Lp law error and the relative nonlinear error are O_f(a^(1/3)),
while (BN25) is O_(f,t)(a^(2/3)). The alternative m comparable to
a^(-1/2) gives the sharper O_f(a^(1/2)) nonlinear relative error
and an O_f(a^(1/4)) normalized Lp error.

## 7. Exact repeated scalar aggregation

There is a compatible multilevel map with no accumulation in the
number of intermediate groupings. Fix the initial deleted network
Sigma_m^r. For any M divisible by m, group the m-cells into cubes
of side M and retain in each such cube B the scalar

\[
 S_B^{(m)}=\sum_{x\in B\cap U_m^r}\sigma_x.
 \tag{BN26}
\]

Choose the block boundaries aligned with the initial grid. These
variables sum exactly when cubes are grouped again. Every later
record is consequently a deterministic function of the earlier
one. No new original spin is deleted at a later stage.

For the terminal source use the minimum of f(ax) over each
B intersect U_m^r. Taking minima of the earlier block minima
returns this same terminal minimum. The source obtained after any
finite sequence of such scalar aggregations is thus identical to
the directly constructed terminal source Z_(m,M).

Let h_j=sqrt(3) K aj. The arguments above now give

\[
\begin{aligned}
 \alpha_4^{m,M}&=e^{-4(h_m+h_M)}(1-4p_m),\\
 \alpha_2^{m,M}&=e^{-2(h_m+h_M)}(1-2p_m),\\
 \epsilon_{m,M}&=(1-e^{-h_M})+e^{h_m}\sqrt{p_m}.
\end{aligned}
 \tag{BN27}
\]

Equations (BN18), (BN20), (BN23) and (BN25) hold with these
terminal constants. They do not depend on how many intermediate
scalar groupings were inserted. In particular m->infinity and
aM->0 suffice for relative nonlinear preservation and normalized
law approximation, with m<=M.

The exact source-jet conditional semigroup of
[balaban-source-composition.md](balaban-source-composition.md) also
applies to these nested scalar records. Unlike its ordinary
separator-fiber estimate, the present lower bound does not require
an all-record source norm for a hard magnetization fiber. The
positive terminal source directly carries the nonlinear response.

This is a usable map of laws and source observables. It does not
show that the scalar-record interaction is a uniformly summable
potential, nor that a later scale's hidden conditional model is
again a massive pair Ising graph. The massive-network theorem
applies to the first geometric elimination. Scalar aggregation
after it uses the exact retained law rather than an unsupported
pair-model substitution.

## 8. One fixed profile detects the nonlinear limit

Set

\[
 f_*(x)=\exp[-\sqrt{1+|x|^2}].
 \tag{BN28}
\]

This is strictly positive and Schwartz, with |grad log f_*|<=1.
For every nonnegative compactly supported smooth psi, there is a
finite constant C_psi with 0<=psi<=C_psi f_* everywhere. The
positive four-point tensor in Section 2 gives at every mesh and
every common normalization b

\[
 0\le-\kappa_4(X_a(\psi))
       \le C_\psi^4[-\kappa_4(X_a(f_*))].
 \tag{BN29}
\]

Let Phi be any actual all-moment tangent in the sense used in
conditional-nonlinearity.md, so the original spin moments converge
for Schwartz tests. Passing fourth moments through (BN29) proves
that kappa_4(Phi(f_*))=0 forces zero fourth cumulant for every
nonnegative compact test. The scalar Lee--Yang Gaussianity
criterion in that note then makes every such positive marginal
Gaussian and gives the Gaussian field law. Equivalently, its
multivariate higher cumulants vanish by polarization on the open
positive source cone, and continuity extends from compact smooth
tests to the field law.

Conversely a Gaussian law has zero fourth cumulant at f_*. Hence

\[
 \boxed{
 \Phi\text{ is non-Gaussian}
 \quad\Longleftrightarrow\quad
 -\kappa_4(\Phi(f_*))>0 .
 }
 \tag{BN30}
\]

The zero field counts as Gaussian, as it should. This is not a
claim of nondegeneracy. It shows that the source family used for
the scalar block lower bound includes a single fixed probe capable
of detecting every non-Gaussian actual tangent. Arbitrary Schwartz
tails need not be bounded by C f_*; only compact tests are used in
the comparison, followed by the established field Gaussianity
criterion.

## 9. A positive soft-pin diagnostic inside the scalar law

The scalar record carries an explicit positive nonlinear observable,
not just a fourth moment evaluated after the fact. Let nu be the
joint law of the interior magnetizations S_B. Write n_B for the
number of original spins in B and take a positive summable source
Z=sum_B a_B S_B, with v=E Z^2. Define

\[
 c_B=E[ZS_B],\qquad
 d\nu_B^+=\left(1+\frac{S_B}{n_B}\right)d\nu.
 \tag{BN31}
\]

This is a probability law: |S_B|<=n_B and E S_B=0. It is defined
entirely from the scalar law nu. Its origin is a uniform mixture
of actual original-spin plus pins:

\[
 \nu_B^+=\frac1{n_B}\sum_{i\in B}
                 \operatorname{Law}((S_D)_D\mid\sigma_i=+1).
 \tag{BN32}
\]

Indeed the pin density on the original spin space is 1+sigma_i,
and averaging it over B gives the density in (BN31). This identity
does not condition on an arbitrary value of a block magnetization.

For i in B set c_i=E[Z sigma_i]>=0. Spin flip gives
E[Z^2|sigma_i=+]=v and E[Z|sigma_i=+]=c_i. Ordinary GHS applies to
the genuine pinned pair model, so kappa_3(Z|sigma_i=+)<=0.
The same spin-flip identity gives E_(nu_B^+) Z^2=v and
E_(nu_B^+) Z=c_B/n_B. Consequently

\[
\begin{aligned}
 \kappa_3(Z;\nu_B^+)
 &=\frac1{n_B}\sum_{i\in B}\kappa_3(Z\mid\sigma_i=+)
    -2\left\{\frac1{n_B}\sum_{i\in B}c_i^3
                      -\left(\frac{c_B}{n_B}\right)^3\right\}\\
 &\le0.
\end{aligned}
 \tag{BN33}
\]

The second term has the stated sign by Jensen, since every c_i is
nonnegative. Thus positivity survives the soft-pin mixture for
this specific reason: the component pins have the same second
moment, their means are nonnegative, and GHS controls each third
cumulant. An arbitrary mixture of GHS measures, or an arbitrary
coarse scalar law, is not being assigned the GHS property.

Define the grouped regression and nonlinear budgets

\[
 \mathcal R_{\rm block}(Z)
       =2\sum_Ba_B\frac{c_B^3}{n_B^2},\qquad
 \mathcal K_{\rm block}(Z)
       =\sum_Ba_B n_B[-\kappa_3(Z;\nu_B^+)].
 \tag{BN34}
\]

Both are nonnegative. Multiplying
kappa_3(Z;nu_B^+)=E[Z^3S_B]/n_B-3v c_B/n_B+2(c_B/n_B)^3
by a_B n_B and summing gives the exact identity

\[
 \boxed{
 -\kappa_4(Z)=\mathcal R_{\rm block}(Z)
                         +\mathcal K_{\rm block}(Z),\qquad
 \mathcal R_{\rm block}(Z)\le\mathcal R_{\rm micro}(Z),
 \quad\mathcal K_{\rm block}(Z)\ge\mathcal K_{\rm micro}(Z).
 }
 \tag{BN35}
\]

Here R_micro and K_micro are the original individual-spin budgets
CN2 for the same Z, with coefficient a_B at every i in B. The
regression comparison is
(sum_(i in B)c_i)^3/n_B^2<=sum_(i in B)c_i^3, again Jensen.
The nonlinear comparison then follows either from (BN33) or from
the two exact decompositions of the same fourth cumulant. Absolute
summability at fixed mesh justifies the infinite block sums; each
budget is bounded by Q(Z)<=2v^2.

This positive response structure is preserved under scalar
aggregation. If a parent block B is a disjoint union of child
blocks D, then nu_B^+ is the mixture of nu_D^+ with weights n_D/n_B.
For a fixed terminal source Z whose coefficient a_B is constant
on those children, grouping decreases its regression by

\[
 2a_B\left\{\sum_{D\subset B}\frac{c_D^3}{n_D^2}
                   -\frac{c_B^3}{n_B^2}\right\}\ge0,
 \tag{BN36}
\]

and increases its positive nonlinear budget by exactly the same
amount. Summing (BN36) over parents gives a monotone nonlinear
budget through any of the nested scalar aggregations in Section 7.
The source is fixed in this identity; a change of its terminal
weights is instead controlled by (BN18)--(BN20).

### The variance-normalized universal probe

Take X_a=sum_x f_*(ax) sigma_x, normalize it to variance one, and
compress it to Z_a with Z_a also divided by its own actual standard
deviation. Let alpha_2,alpha_4 be the factors in (BN18), or their
terminal versions (BN27). The microscopic regression is a
coordinatewise increasing homogeneous quartic polynomial in its
source coefficients. The unnormalized coarse coefficients do not
exceed the original ones. Therefore

\[
 0\le\mathcal R_{\rm block}(\widehat Z_a)
 \le\mathcal R_{\rm micro}(\widehat Z_a)
 \le\alpha_2^{-2}\mathcal R_{\rm micro}(\widehat X_a)
 \longrightarrow0.
 \tag{BN37}
\]

The final vanishing is exactly the original regression mechanism
CN12--CN15. To check its normalization hypothesis directly, positive
zero-field correlations imply
Var(X_a)>=sum_x f_*(ax)^2>=c a^(-3). Hence the largest coefficient
of the variance-one source is O(a^(3/2)) and tends to zero. With
v=1 the CN bound is
R_micro(hat X_a)<=2 exp(t^2) M(t||w_a||_infinity)^2/t^2 for any
fixed t>0. Critical magnetization continuity pays its limit. No
critical exponent or additional normalization assertion is needed.

Combining (BN20), (BN35) and (BN37), whenever m->infinity and
aM->0 along the nested scalar construction,

\[
 \mathcal K_{\rm block}(\widehat Z_a)
                  -B_{\widehat X_a}\longrightarrow0,
 \qquad
 B_{\widehat X_a}\ge
       \alpha_2^2\mathcal K_{\rm block}(\widehat Z_a).
 \tag{BN38}
\]

Here B_(hat X)= -kappa_4(hat X), since its variance is one. Along
an actual all-moment field tangent using this fixed-probe variance
normalization, the positive scalar-law budget converges to
-kappa_4(Phi(f_*)). By (BN30) its positive limiting value detects
non-Gaussianity of that field. A positive liminf for this explicit
coarse soft-pin budget would therefore give the missing nonlinear
floor. Such a lower bound has not been proved here; the advance
is a positive observable expressed entirely in the scalar core,
whose grouping law is exact and whose microscopic regression has
already been shown to disappear.

## 10. The remaining lower problem and a concrete limitation

The result now identifies an explicit scalar record carrying the
complete normalized nonlinear budget, with a relative loss tending
to zero and without a prior lower bound for that budget. At the
same time the original source law is close to the source experiment
on that record. The earlier worst-fiber difficulty of hard block
constraints is not used to assert a false source theorem: this is
an original-law comparison.

The remaining missing estimate is an absolute lower bound, for
example liminf B_(a,f_*)>0 at an actual variance normalization, or
an appropriate nonzero pressure-normalized fourth response. The
map proves that such an estimate can equivalently be sought in
the scalar block law at any of the stated mesoscopic scales.
It supplies no comparison between that actual renormalized law
and the original nearest-neighbor law at a new lattice spacing.

There is a direct reason the transport theorem alone cannot pay
that missing floor. Its elementary inputs also hold for independent
symmetric spins. In that model, for the same smooth source,

\[
 B_{a,f}=
 \frac{2\sum_x f(ax)^4}{(\sum_x f(ax)^2)^2}
 \sim 2a^3\frac{\int f^4}{(\int f^2)^2}\longrightarrow0.
 \tag{BN39}
\]

All the relative comparisons above remain true. Critical
collective information must therefore enter the next lower-bound
argument; positivity, Lee--Yang structure and accurate scalar
compression alone are insufficient.

The useful next target is the strong local block core from the
separator-elimination construction, coupled to this scalar source
and its actual normalized fourth response. A proof that its
critical collective mode creates a fixed positive deficit would
survive the present compression without losing the quantity to an
absolute approximation error. The unresolved action compression
and the absolute nonlinear lower estimate remain separate tasks.
The original fixed-power amplitude, full-mesh uniqueness and
special conformal covariance are not proved here.

## Source and derivation record

* Public GHS is used only in its ordinary nonnegative-field form.
  The relevant covariance monotonicity and its precise scope are
  stated in Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Remark
  1.4; its cited original source is Griffiths--Hurst--Sherman,
  *Concavity of magnetization of an Ising ferromagnet in a positive
  external field*, J. Math. Phys. 11, 790--795 (1970).
* The zero-field sign of the four-point tensor follows from the
  dimension-independent finite-graph current identity in
  Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section
  3.2, equation (3.11), or from the GHS derivative described above.
  Its four-dimensional triviality theorem is not used. The
  all-order fourth-cumulant Gaussianity criterion is also discussed
  in its Section 6.3, before equation (6.44).
* [pressure-scaling.md](pressure-scaling.md) and
  [conditional-nonlinearity.md](conditional-nonlinearity.md): the
  finite-mesh scalar Lee--Yang product and the actual tangent
  Gaussianity criterion. BN5--BN9 supply the deletion estimate;
  BN12--BN27 give the fixed-grid scalar response flow and normalized
  source experiment; BN28--BN30 give the one-profile detector.
  BN31--BN38 derive the positive scalar soft-pin diagnostic from
  original-spin pinning, Jensen, and the already paid CN regression
  limit. GHS is not imposed on arbitrary scalar conditional fibers.
* [balaban-separator-mass.md](balaban-separator-mass.md) and
  [balaban-interface-locality.md](balaban-interface-locality.md):
  the preceding hidden-network elimination and complete retained
  interaction representation motivating the scalar block map.
  Their mass theorem is not needed for the positivity-based lower
  comparison itself, and scalar compression is not assigned their
  latent pair-model hypotheses.

