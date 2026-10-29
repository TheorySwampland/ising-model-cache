# Quantitative interpolation between real meshes for the actual pressure family

Date: 2026-10-28, America/Los_Angeles. Exploration in direction 6. The input
entry and root repository guide were read in full. Other research units are
used read-only. This note gives new derivations relative to the adopted local
baseline; it makes no claim of novelty relative to the literature or of an
independent review of that baseline.

## 0. Result, inputs, and remaining boundary

Work in the exact critical free nearest-neighbor Ising state of
[the problem](../input/problem.md). Use the pressure normalization

\[
b(a)=P^{-1}(a^3),\qquad
\Psi_a(f)=b(a)\sum_{x\in\mathbb Z^3}\sigma_xf(ax).
\tag{GP1}
\]

The same spin configuration couples all meshes. Let

\[
\psi_R(x)=e^{-|x|^2/(2R^2)},\qquad
v_a(R)=\mathbb E\Psi_a(\psi_R)^2.
\tag{GP2}
\]

The main conclusions are **actual-model estimates**, with the established
source bound as an explicit adopted input where indicated:

1. For each fixed Gaussian radius, the logarithm of its positive variance is
   uniformly Lipschitz in log mesh, with constant approaching 3 as the meshes
   vanish. The error is explicit and exponentially small.
2. For every real Schwartz test and every finite moment order, the actual
   fields on the same spins differ in that moment norm by at most a constant
   times the difference of log meshes. In one fixed sufficiently negative
   Hermite--Sobolev space this gives an $L^2$ coupling bound, hence a
   Wasserstein bound for the laws.
3. Convergence on any sequence with adjacent mesh ratio tending to one,
   including $a_n=1/n$, implies convergence on all real meshes. This applies
   to V3, to every fixed mixed moment, and, using the adopted tightness
   result, to the full distribution-valued law.
4. A positive uniform Gaussian variance lower bound on dyadic meshes already
   propagates to all meshes. Positive dyadic *convergence* alone does not
   propagate to convergence: the dyadic log gaps remain macroscopic.

These estimates settle an interpolation issue. They do not prove convergence
even on $1/n$, do not prove pressure noncollapse, and do not establish a
pressure index, a constant pure-power amplitude, higher-law uniqueness, or
special conformal covariance.

The first result uses only stationarity, $0\le G(z)=\mathbb E\sigma_0\sigma_z\le1$,
positive definiteness of $G$, and the actual convexity/GHS pressure bounds
from [pressure-dilation, PD8--PD9](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md).
The field and moment result also uses [source-growth, SG4 and SG19--SG21](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md).
The Fourier and Gaussian identities used below are derived here.

## 1. A positive spatial and Fourier heat sum

Define, for $s>0$,

\[
H(s)=\sum_{z\in\mathbb Z^3}G(z)e^{-s^2|z|^2/4}.
\tag{GP3}
\]

The sum is positive and finite. Spatial positivity immediately makes it
nonincreasing. Positive definiteness gives a complementary monotonicity:

\[
\boxed{s^3H(s)\text{ is nondecreasing}.}
\tag{GP4}
\]

Here is a derivation of the needed Fourier representation. For a cube
$\Lambda_N=\{0,\ldots,N-1\}^3$, the nonnegative trigonometric polynomial

\[
Q_N(k)=N^{-3}\mathbb E\left|\sum_{x\in\Lambda_N}\sigma_xe^{ik\cdot x}\right|^2
=\sum_z G(z)\prod_{j=1}^3(1-|z_j|/N)_+e^{ik\cdot z}
\]

has integral one against $dk/(2\pi)^3$. Any weak limit on the compact
torus of these probability measures is a probability measure $\nu$ whose
Fourier coefficient at $z$ equals $G(z)$. Expanding the Gaussian sum,
whose coefficients are absolutely summable, then gives

\[
H(s)=8\pi^{3/2}s^{-3}
\int_{[-\pi,\pi]^3}\sum_{m\in\mathbb Z^3}
e^{-|k+2\pi m|^2/s^2}\,\nu(dk).
\tag{GP5}
\]

Indeed, periodizing the Fourier transform
$\int_{\mathbb R^3}e^{-s^2|x|^2/4}e^{-ik\cdot x}dx
=8\pi^{3/2}s^{-3}e^{-|k|^2/s^2}$
proves the Gaussian Poisson formula used in (GP5). Multiplying (GP5) by
$s^3$ proves (GP4) term by term. Thus for every $t\ge1$,

\[
\boxed{t^{-3}\le \frac{H(ts)}{H(s)}\le1.}
\tag{GP6}
\]

Equivalently,

\[
-3\le\frac{d\log H(s)}{d\log s}\le0.
\tag{GP7}
\]

Differentiation is legitimate at every $s>0$ by Gaussian domination of
the differentiated series. If

\[
\pi_s(z)=\frac{G(z)e^{-s^2|z|^2/4}}{H(s)},\qquad
U_s(z)=s^2|z|^2/4,\qquad \eta(s)=\mathbb E_{\pi_s}U_s,
\]

then (GP7) is the actual radial-moment bound

\[
\frac{d\log H(s)}{d\log s}=-2\eta(s),\qquad 0\le\eta(s)\le\frac32.
\tag{GP8}
\]

No rotation invariance of a continuum tangent or covariance asymptotic is
used. In particular the lattice remains the original cubic lattice.

## 2. Exact Gaussian convolution and its exponentially small correction

Translation invariance and completion of the square give

\[
v_a(R)=b(a)^2\sum_zG(z)e^{-s^2|z|^2/4}
\sum_y e^{-s^2|y+z/2|^2},\qquad s=a/R.
\tag{GP9}
\]

Applying the Gaussian Poisson formula to the inner sum yields

\[
\sum_y e^{-s^2|y+z/2|^2}
=\pi^{3/2}s^{-3}(1+E_z(s)),
\qquad
E_z(s)=\sum_{m\ne0}e^{-\pi^2|m|^2/s^2}(-1)^{m\cdot z}.
\tag{GP10}
\]

Set

\[
\Theta(s)=\sum_{m\ne0}e^{-\pi^2|m|^2/s^2},\qquad
W_a(R)=\pi^{3/2}b(a)^2s^{-3}H(s).
\tag{GP11}
\]

Then the exact identity and error estimate are

\[
\boxed{v_a(R)=W_a(R)(1+\varepsilon(s)),\qquad
\varepsilon(s)=\mathbb E_{\pi_s}E_z(s),\qquad
|\varepsilon(s)|\le\Theta(s).}
\tag{GP12}
\]

Writing $q_s=e^{-\pi^2/s^2}$, the elementary bound $n^2\ge n$ for
positive integers gives

\[
\Theta(s)\le\left(\frac{1+q_s}{1-q_s}\right)^3-1
\le7q_s\quad(0<s\le1).
\tag{GP13}
\]

For the last inequality, expand the difference as
$2q_s(3+q_s^2)/(1-q_s)^3$ and use $q_s\le e^{-\pi^2}<1/100$.

The pressure bounds imply, for every $t\ge1$,

\[
t^{3/2}\le b(ta)/b(a)\le t^3.
\tag{GP14}
\]

Combining (GP6), (GP11), and (GP14) gives an exact bound for the proxy:

\[
\boxed{t^{-3}\le W_{ta}(R)/W_a(R)\le t^3.}
\tag{GP15}
\]

For $ta/R\le1$, the actual variance therefore obeys, with
$\delta=\Theta(ta/R)<1$,

\[
t^{-3}\frac{1-\delta}{1+\delta}
\le\frac{v_{ta}(R)}{v_a(R)}
\le t^3\frac{1+\delta}{1-\delta}.
\tag{GP16}
\]

This relative bound does not require a variance lower bound: the variance
is positive at every positive mesh because the diagonal summands are positive.

### 2.1 A derivative estimate that removes an additive interpolation error

The theta correction can also be differentiated. Define

\[
J(s)=\sum_{m\ne0}\frac{2\pi^2|m|^2}{s^2}e^{-\pi^2|m|^2/s^2},
\qquad
B(s)=\frac{J(s)+6\Theta(s)}{1-\Theta(s)}\quad(0<s\le1).
\tag{GP17}
\]

From the normalized spatial weights in (GP8),

\[
\frac{d\varepsilon}{d\log s}
=\mathbb E_{\pi_s}\frac{dE_z}{d\log s}
-2\operatorname{Cov}_{\pi_s}(U_s,E_z).
\]

The first term has absolute value at most $J(s)$. For the second,
$|\operatorname{Cov}(U_s,E_z)|\le2\eta(s)\Theta(s)\le3\Theta(s)$.
Consequently

\[
\left|\frac{d\log(1+\varepsilon(s))}{d\log s}\right|\le B(s).
\tag{GP18}
\]

Both $\Theta$ and $J$ are increasing on $0<s\le1$: each nonzero
summand of $J$ is $2u e^{-u}$, with $u=\pi^2|m|^2/s^2>1$, which
increases as $s$ increases. Thus $B$ is increasing there. Also

\[
B(s)=O(s^{-2}e^{-\pi^2/s^2})\quad(s\downarrow0).
\tag{GP19}
\]

For example, using the product sums and
$\sum_{n\ge1}n^2q^n=q(1+q)/(1-q)^3$, one obtains
$J(s)\le14\pi^2s^{-2}q_s$ for $s\le1$, and (GP13) bounds the other
term explicitly.

Equation (GP14) makes $\log b$ locally Lipschitz in log mesh, with
almost-everywhere derivative $q(a)\in[3/2,3]$. Equations (GP8) and
(GP11) then give

\[
\frac{d\log W_a(R)}{d\log a}=2q(a)-3-2\eta(a/R)\in[-3,3]
\quad\text{a.e.}
\]

Together with (GP18), this proves the exact actual-variance estimate

\[
\boxed{
\left|\log\frac{v_{a'}(R)}{v_a(R)}\right|
\le[3+B(a'/R)]\log(a'/a),
\qquad 0<a\le a'\le R.
}
\tag{GP20}
\]

Using a supremum of $B$ over the interval would give the same conclusion;
the endpoint expression is justified by the monotonicity just proved.

## 3. Same-spin interpolation for every Schwartz observable

For $N>3$, let

\[
Q_N(f)=\sup_x(1+|x|)^N|f(x)|,
\qquad Df(x)=x\cdot\nabla f(x).
\]

The adopted actual source bound implies, for every $p\ge1$,

\[
\|\Psi_a(g)\|_{L^p}
\le \|g\|_{1,a}
+2[2\Gamma(p/2+1)]^{1/p}\|g\|_{2,a}
\le C_{p,N}Q_N(g),\qquad 0<a\le1.
\tag{GP21}
\]

The first inequality follows by integrating the explicit Chernoff tail in
source-growth SG19. The second follows by unit-cube comparison for the
integrable weight $(1+|x|)^{-N}$. This applies to signed $g$.

For $1\le t\le2$, put $r=b(ta)/b(a)$. The coupling identity is exact:

\[
\Psi_{ta}(f)-\Psi_a(f)=\Psi_a(g),
\qquad g(x)=r f(tx)-f(x).
\tag{GP22}
\]

Writing $f(tx)-f(x)=\int_0^{\log t}Df(e^u x)du$ and using (GP14),

\[
Q_N(g)\le8\log t\,[3Q_N(f)+Q_N(Df)].
\]

Indeed, $r\le8$, $r-1\le3t^3\log t\le24\log t$, and
$Q_N(Df(e^u\cdot))\le Q_N(Df)$ for $u\ge0$. Therefore

\[
\boxed{
\|\Psi_{a'}(f)-\Psi_a(f)\|_{L^p}
\le8C_{p,N}|\log(a'/a)|[3Q_N(f)+Q_N(Df)],
\quad 0<a\le a'\le\min(2a,1).
}
\tag{GP23}
\]

This compares the original fields on the original spins. No limiting scale
covariance, regular variation, noncollapse, or exponent is assumed.

For a fixed list $f_1,\ldots,f_n$, a telescoping product identity and
Hölder at order $n$, using (GP21) for the remaining factors, imply

\[
\left|\mathbb E\prod_{j=1}^n\Psi_{a'}(f_j)
-\mathbb E\prod_{j=1}^n\Psi_a(f_j)\right|
\le C_{f_1,\ldots,f_n}|\log(a'/a)|.
\tag{GP24}
\]

The constant is independent of the meshes in (GP23). Similarly, Cauchy--Schwarz,
$|e^x-e^y|\le |x-y|(e^x+e^y)$, and the source exponential bound give the
same modulus for each fixed Laplace functional. Characteristic functionals
follow directly from $|e^{ix}-e^{iy}|\le|x-y|$.

### 3.1 One field-level coupling bound

For completeness, the scalar estimates can be put in a single Hilbert space.
Use the Hermite basis $h_\alpha$ for
$A=1-\Delta+|x|^2$, whose eigenvalues are
$\lambda_\alpha=4+2|\alpha|$. Define

\[
\|f\|_m^2=\sum_{\alpha\in\mathbb N^3}
\lambda_\alpha^{2m}|\langle f,h_\alpha\rangle|^2,
\qquad \mathcal H_m=\overline{\mathcal S}^{\|\cdot\|_m}.
\]

Fix $N=4$ and choose one sufficiently large integer $m$ so that
$Q_4(f)+Q_4(Df)\le C_m\|f\|_m$. Such an $m$ exists by weighted
Sobolev embedding: apply the ordinary $H^2(\mathbb R^3)$ bound to the
polynomial-weighted functions, and bound their finitely many weighted
derivatives by a sufficiently high power of the harmonic oscillator.
These bounds also follow termwise from its creation and annihilation
operators.

Set $s=m+2$. The vectors $e_\alpha=\lambda_\alpha^{-s}h_\alpha$ are
orthonormal in $\mathcal H_s$, and

\[
\sum_\alpha\|e_\alpha\|_m^2
=\sum_\alpha\lambda_\alpha^{-4}<\infty,
\]

because the number of multi-indices with $|\alpha|=n$ is $O((1+n)^2)$.
Summing the squared $p=2$ estimate (GP23) over this basis and using
Tonelli gives

\[
\boxed{
\mathbb E\|\Psi_{a'}-\Psi_a\|_{\mathcal H_{-s}}^2
\le C|\log(a'/a)|^2.
}
\tag{GP25}
\]

The same argument with (GP21) shows that each field is an
$\mathcal H_{-s}$-valued random element with uniformly bounded second
norm moment. It is enough to make this assertion for each mesh pair; no
simultaneous almost-sure assertion about uncountably many meshes is needed.
By using their same-spin coupling in the definition of quadratic
Wasserstein distance,

\[
W_{2,\mathcal H_{-s}}
\bigl(\operatorname{Law}(\Psi_{a'}),\operatorname{Law}(\Psi_a)\bigr)
\le C^{1/2}|\log(a'/a)|.
\tag{GP26}
\]

This is a quantitative estimate of phase variation of the full actual law.
It does not estimate the accumulated variation across infinitely many
logarithmic scales.

## 4. Consequences for full-real-mesh quantifiers

Let $a_n\downarrow0$ and
$\log(a_n/a_{n+1})\to0$. For every $a\in[a_{n+1},a_n]$, (GP23)
compares $a$ with $a_n$ by an error tending to zero. Consequently:

* convergence of any fixed mixed moment along $a_n$ implies the same
  convergence along all real $a\downarrow0$, by (GP24);
* if $\Psi_{a_n}$ converges in law in $\mathcal S'$, the whole family
  has the same limit. Indeed (GP23) gives convergence of every characteristic
  functional to that of the given limit, and the adopted source bound gives
  tightness of the whole family; every possible subsequential law is thus
  the same;
* V3 along $a_n$, with the same positive limit $v_1$ at radius 1,
  implies full-real-mesh V3. The deductions of pressure-dilation then apply
  with their original additional hypotheses and status unchanged.

In particular, **$a_n=1/n$ is sufficient**. More explicitly, for fixed
$R>0$, $nR\ge1$, and $a\in[1/(n+1),1/n]$, (GP20) gives

\[
\boxed{
\left|\log\frac{v_a(R)}{v_{1/n}(R)}\right|
\le[3+B(1/(nR))]\log(1+1/n).
}
\tag{GP27}
\]

If $v_{1/n}(R)\to v_R\in(0,\infty)$, the interpolation error in
variance is $O(1/n)$, in addition to the unknown error on integer inverse
meshes. Absolute moment interpolation handles the zero-limit case as well.

An equivalent practical version uses a finite grid in each logarithmic
annulus. If the largest distance from a phase in the annulus to a tested
phase is $\delta_n\to0$, then the relative Gaussian interpolation error
is at most $\exp((3+o(1))\delta_n)-1$. Thus an estimate at the finite
grid points becomes a uniform estimate, with an explicitly paid phase error.
Merely having arbitrarily many labels in a dense group does not supply the
needed uniform estimates at those labels.

### 4.1 Noncollapse and the different role of dyadic meshes

If for a fixed $R$

\[
\liminf_{n\to\infty}v_{2^{-n}}(R)\ge c>0,
\]

then (GP20), comparing every intermediate mesh to an endpoint, yields

\[
\liminf_{a\downarrow0}v_a(R)\ge c/8>0.
\tag{GP28}
\]

The factor $1/8$ is a convenient conservative constant. Comparing to the
nearest endpoint in log mesh improves it to $2^{-3/2}$. This result
keeps the pressure normalization exactly the same at all meshes.

In contrast, equicontinuity alone does not turn positive dyadic convergence
into full convergence. For example,
$F(a)=\exp(\epsilon\sin(2\pi\log a/\log2))$ is positive, analytic on
$a>0$, and uniformly Lipschitz after taking its logarithm; its values at
$a=2^{-n}$ are constant while it has no limit. Choosing
$2\pi|\epsilon|/\log2\le3$ even puts it within the limiting slope bound.
This is a scalar example showing the limitation of the interpolation
estimate; it is not claimed to be an Ising variance or a counterexample to
the problem.

The complementary [pressure phase note, PC28](pressure-phase-control.md)
does give a way to close this gap: its abstract phase argument, applied to
$\log v_a(R)$ using (GP20), shows that convergence to a positive limit on
one dyadic orbit plus $v_{a/3}(R)/v_a(R)\to1$ along all real meshes implies
the full limit. The scale-3 mixing premise is additional and remains unproved
for the actual variance.

## 5. An exact observable for the still-missing drift control

For $R=1$, the proxy identity isolates the difference between the magnetic
pressure elasticity and a genuine zero-field two-point observable:

\[
\frac{d\log W_a(1)}{d\log a}
=2D(a),\qquad D(a)=q(a)-\frac32-\eta(a),
\qquad q(a)=\frac{3P(b(a))}{b(a)P'(b(a))}
\tag{GP29}
\]

at positive differentiability points. Both $q(a)$ and $\eta(a)$ refer
to the original model. Thus the following is a precise sufficient condition:

\[
\int_0^{a_0}|D(a)|\,\frac{da}{a}<\infty
\quad\Longrightarrow\quad
v_a(1)\longrightarrow v_1\in(0,\infty).
\tag{GP30}
\]

The proof integrates (GP29); the logarithm tends to a finite real number,
and (GP12) has relative error tending to zero. A convergent signed improper
integral is enough; absolute integrability is only a stronger sufficient
condition. This is a reformulation of the missing accumulated drift control,
not a proof that it holds.

If one also establishes $q(a)\to q_*$, the finite-window integral of
$q(a)$ gives $b(ta)/b(a)\to t^{q_*}$. The exact lattice dilation
identity then gives

\[
v_a(R)=\left[\frac{b(a)}{b(a/R)}\right]^2v_{a/R}(1)
\longrightarrow R^{2q_*}v_1\qquad(R>0).
\tag{GP31}
\]

In this conditional route (GP30) supplies noncollapse as well as convergence
of one variance. Neither hypothesis is proved here. A limit of $q(a)$
alone does not control the amplitude of $b(a)/a^{q_*}$, and convergence
of the variances alone does not determine higher non-Gaussian joint laws.

## 6. What this batch changes in the research plan

The full-real-mesh qualifier can now be discharged from convergence at
integer inverse meshes, with explicit $O(1/n)$ interpolation errors for
each fixed source or mixed moment. A method working only at geometric
scales still owes a phase-mixing or within-annulus convergence argument.
It can already transfer a positive same-normalization lower bound from
those scales to all meshes.

The next mathematical work should therefore target convergence or cumulative
drift, rather than another continuity estimate. Concrete interfaces are
integer-mesh Cauchy estimates for $v_{1/n}(1),v_{1/n}(2),v_{1/n}(3)$, or
control of the actual mismatch $D(a)$ in (GP29) together with a pressure
elasticity limit. No estimate in this note supplies the required summation
over all scales.

## Source and proof ledger

* [input/problem.md](../input/problem.md): exact model and completion target.
* [pressure-dilation, PD8--PD9](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-dilation.md): adopted actual convexity/GHS pressure comparison and its inverse-normalizer consequence; PD7 is the exact source dilation identity.
* [source-growth, SG4 and SG19--SG21](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md): adopted actual arbitrary-source bound, uniform source moments, and tightness/moment passage.
* GP3--GP20: Gaussian spatial/Fourier representation, actual relative phase estimate, and its explicitly differentiated error, derived in this note.
* GP22--GP28: same-spin moment and Hilbert coupling interpolation and its consequences, derived in this note from the named source bounds.
* GP29--GP31: an exact drift reformulation and explicitly conditional convergence criterion; no actual drift integrability or exponent limit is asserted.

