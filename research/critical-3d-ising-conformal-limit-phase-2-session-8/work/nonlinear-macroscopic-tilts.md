# Nonlinear macroscopic tilts preserve the terminal covariance interface

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
Status: author derivations with the inherited inputs stated below;
not independently reviewed or formally certified. No priority claim.

## 1. Outcome and the scope of the changing prior

[TPI] shows that actual terminal predictors do not remain in a fixed
positive weighted absolute-influence ball. This note gives a different
interface which survives a class of **changes of the actual prior**.
The class consists of nonlinear potentials of the complete normalized
macroscopic field, with a fixed global Lipschitz bound in a weighted
negative Sobolev space.

For the original critical Ising law, let X be that Hilbert-valued field,
let M be its conditional mean given the spins on \(L\mathbb Z^3\), and
let S be the inherited conditional Gaussian covariance majorant.
Write \(D=\operatorname{Tr}S\). For any globally G-Lipschitz potential
V, the actual changed hidden kernel proportional to \(e^{V(X)}\)
still has an **all-linear-field** covariance majorant
\(\kappa(G\sqrt D)S\), where
\(\kappa(\rho)=1+C\rho e^{C\rho^2+\rho}\).
This is uniform over terminal records and over additional real linear
fields. In particular, the multiplicative loss tends to one when D
tends to zero. The conditional mean changes by \(O(GD)\), uniformly
over records when \(G\sqrt D\le1\).

If V also has globally Lipschitz derivative, its complete effective
terminal action satisfies
\[
             \log K e^{V(X)}=V(M)+O(D)
\]
uniformly over records. The induced **nonlinear density-score response**
to smooth sources has the same O(D) error. Exact normalizers are kept.
Full-configuration TV and symmetric entropy cost respectively
\(O(\sqrt D)\) and O(D), while the corresponding retained-law errors
are O(D) and \(O(D^2)\).

These statements do not assert that the original microscopic critical
action belongs to this class. A uniformly bounded macroscopic Lipschitz
constant is a substantive restriction. An extensive thermal interaction
typically does not satisfy it. Also, the small action remainder can
depend on the entire terminal record rather than only on M. This is
closure **up to a paid remainder**, not an exact finite-coordinate
description of the strong critical action.

The exact composition and covariance identities in [GP] and [TPI] are
inputs. The isometric-subspace and finite-rank obstructions in [OQ],
and the physical Fisher obstruction in [OC], are not rederived here.
The new point is stability of the *changed conditional kernels* under
nonlinear macro potentials, followed by complete action and response
transport in that class.

## 2. The actual model and a trace-class conditional noise budget

Throughout, \(\mu\) is the specified critical free nearest-neighbor
Ising state on \(\mathbb Z^3\). Fix the real Hilbert spaces
\[
 \mathcal H=\{f:\langle z\rangle^4f\in H^2(\mathbb R^3)\},
 \qquad \mathcal E=\mathcal H^*,
 \qquad
 X_a=c_a\sum_{x\in\mathbb Z^3}\sigma_x\delta_{ax}.
 \tag{NMT1}
\]
The source pairing is denoted \(X_a(f)\). In Hilbert inner products
below we identify a source with its Riesz representative. Take either
the original actual reference-variance normalization
\[
 c_a=\left[\mu\left(\sum_x f_0(ax)\sigma_x\right)^2\right]^{-1/2},
 \qquad f_0\in C_c^\infty,\quad f_0\ge1\text{ on }[-2,2]^3,
\]
or the already adopted pressure normalization \(c_a=b_a=P_I^{-1}(a^3)\).
[QF5, QF10--QF12] gives constants \(\eta,C>0\), independent of small
real a, such that
\[
 \mu e^{\eta\|X_a\|_{\mathcal E}^2}\le C,\qquad
 \|\delta_z\|_{\mathcal E}\le C\langle z\rangle^{-4}.
 \tag{NMT2}
\]
For the original Ising marginal this does not require a comparison with
another critical model. The proof of its envelope uses nonnegative
monomial correlations and the positive-source Gaussian bound, as
recorded in QF. No limiting exponent is assumed.

Put \(P=L\mathbb Z^3\), \(\mathcal F_P=\sigma(\sigma_x:x\in P)\),
\(\nu_P=\mu|_{\mathcal F_P}\), and \(M=E_\mu[X_a\mid\mathcal F_P]\).
Adopt the fixed-period all-record hidden kernel \(K_P^\tau\) and its
all-real-field covariance constant \(H_L<\infty\) from [RT18--RT23],
with the [HF13] dependencies retained at their stated exploratory
scope. At each fixed a the field series converges absolutely in
\(\mathcal E\), since \(\sum_x\langle ax\rangle^{-4}<\infty\).
Thus the same kernel defines X and M at every record.

Define the deterministic positive trace-class operator
\[
 S=S_{a,L}
  =H_Lc_a^2\sum_{x\notin P}\delta_{ax}\otimes\delta_{ax},
 \qquad D=\operatorname{Tr}S
       \le C H_Lc_a^2a^{-3}.
 \tag{NMT3}
\]
Here \(u\otimes u\) acts as \(v\mapsto\langle u,v\rangle u\).
For any additional finite real microscopic field h, let \(K_h^\tau\)
be the original hidden kernel with that field. Set
\(M_h=K_h^\tau X_a\) and \(Y_h=X_a-M_h\). RT's all-field Hessian
bound, integrated along any real source direction, gives
\[
 K_h^\tau e^{\langle u,Y_h\rangle}
       \le e^{\langle u,Su\rangle/2}
       \quad(u\in\mathcal E),\qquad
 \operatorname{Cov}_{K_h^\tau}(X_a)\preceq S .
 \tag{NMT4}
\]
First use finite sources and finite Hilbert projections. The
point-evaluation trace and absolute convergence then pass the result
to \(\mathcal E\) and to the absolutely summable sources represented
by \(\mathcal H\). Constants do not depend on h or \(\tau\).
The mean \(M_h\) itself need not be uniformly small.

Unless displayed otherwise, the following lemmas apply to any
centered Hilbert-valued Y satisfying NMT4 with a deterministic
trace-class S. This isolates precisely which inherited input is used.

## 3. A quadratic exponential bound from the linear noise bound

For \(k\ge0\), \(k\|S\|<1\), and \(p\in\mathcal E\),
\[
 \begin{split}
 E e^{\langle p,Y\rangle+k\|Y\|^2/2}
 &\le
 \det(I-kS)^{-1/2}
 \exp\!\left\{\frac12
       \langle p,S(I-kS)^{-1}p\rangle\right\}\\
 &\le
 \exp\!\left\{
       \frac{kD+\langle p,Sp\rangle}
            {2(1-k\|S\|)}\right\}.
 \end{split}
 \tag{NMT5}
\]
The determinant is the Fredholm determinant, defined by the product
over the eigenvalues of S.

For completeness, project Y onto a finite-dimensional subspace and
introduce an independent standard Gaussian vector Z there. The
identity
\[
 e^{k\|Y\|^2/2}=E_Z e^{\sqrt k\langle Z,Y\rangle}
\]
and NMT4 bound the required integral by the Gaussian integral with
exponent \(\langle p+\sqrt kZ,S(p+\sqrt kZ)\rangle/2\).
Completing its square gives the first line of NMT5. The inequalities
\(-\log(1-t)\le t/(1-t_*)\) for \(0\le t\le t_*<1\)
and \((I-kS)^{-1}\preceq(1-k\|S\|)^{-1}I\) give the second.
Increasing finite-dimensional projections and dominated convergence
give the Hilbert result. One can first prove it for finite p and
then approximate p; the same bound supplies uniform integrability.

In particular, if \(D>0\),
\[
 E e^{\|Y\|^2/(4D)}\le e^{1/2},\qquad
 E\|Y\|^q\le C_qD^{q/2},\qquad
 E\langle u,Y\rangle^4\le C\langle u,Su\rangle^2 .
 \tag{NMT6}
\]
The first inequality uses \(\|S\|\le D\); the moment statements follow
by scalar inequalities and the scalar Gaussian tail bound. If D=0,
then Y=0 and every subsequent error is zero.

## 4. Uniformly Lipschitz nonlinear potentials preserve all-field covariance

Let \(V:\mathcal E\to\mathbb R\) be globally G-Lipschitz. Adding a
constant is immaterial, so take \(V(0)=0\). Define the actual
macroscopically perturbed law and its hidden kernels by
\[
 \frac{d\mu^V}{d\mu}
       =\frac{e^{V(X_a)}}{\mu e^{V(X_a)}},
 \qquad
 \frac{dK_h^{\tau,V}}{dK_h^\tau}
       =\frac{e^{V(X_a)}}{K_h^\tau e^{V(X_a)}}.
 \tag{NMT7}
\]
Their normalizers are finite. At a fixed mesh X is bounded in
\(\mathcal E\); uniformly in small mesh, NMT2 supplies the needed
exponential moments. These are actual tilts of the original law,
not auxiliary reference priors.

Write \(\delta=V(M_h+Y_h)-V(M_h)\), \(Z=K_h^\tau e^\delta\),
\(w=e^\delta/Z\), and \(\rho=G\sqrt D\). The bounds
\[
 |\delta|\le G\|Y_h\|,\qquad
 Z\ge e^{K_h^\tau\delta}\ge e^{-\rho}
\]
and NMT6 imply
\[
 \|w-1\|_{L^2(K_h^\tau)}
       \le A(\rho),\qquad
 A(\rho)=C\rho e^{C\rho^2+\rho}.
 \tag{NMT8}
\]
To check the vanishing factor \(\rho\), use
\(|e^\delta-1|\le|\delta|e^{|\delta|}\).
The inequality
\(2G\|Y_h\|\le\|Y_h\|^2/(8D)+8G^2D\),
together with NMT6, bounds
\(E\delta^2e^{2|\delta|}\le C\rho^2e^{C\rho^2}\).
Also
\(\|e^\delta-Z\|_2\le2\|e^\delta-1\|_2\).
Dividing by \(Z\ge e^{-\rho}\) proves NMT8.
Every bound is uniform in the record and in h.

For a signed Hilbert direction u, subtracting the new mean only
decreases the second moment around the old mean. Therefore
\[
 \begin{split}
 \operatorname{Var}_{K_h^{\tau,V}}\langle u,X_a\rangle
 &\le K_h^\tau(w\langle u,Y_h\rangle^2)\\
 &\le \langle u,Su\rangle+
      \|w-1\|_2\|\langle u,Y_h\rangle\|_4^2\\
 &\le \kappa(\rho)\langle u,Su\rangle,\qquad
 \kappa(\rho)=1+C\rho e^{C\rho^2+\rho}.
 \end{split}
 \tag{NMT9}
\]
This is a Loewner bound for all signed directions. It follows from
the scalar density estimate and the actual covariance form; no
unsupported signed version of an entrywise Ising inequality is used.

The same estimate holds after any additional linear tilt because
h was arbitrary. Integrating that all-field Hessian proves
\[
 K_h^{\tau,V}
 e^{\langle u,X_a-K_h^{\tau,V}X_a\rangle}
       \le e^{\kappa(\rho)\langle u,Su\rangle/2}.
 \tag{NMT10}
\]
Thus the complete conditional Gaussian class is preserved by these
nonlinear perturbations, with a multiplicative loss tending to one
as \(G\sqrt D\to0\). No differentiability of V is needed here.

The changed conditional mean satisfies the stronger directional bound
\[
 |\langle u,K_h^{\tau,V}X_a-M_h\rangle|
       \le A(\rho)\sqrt{\langle u,Su\rangle},
 \qquad
 \|K_h^{\tau,V}X_a-M_h\|
       \le A(\rho)\sqrt{\|S\|}.
 \tag{NMT11}
\]
Indeed its pairing equals \(E[(w-1)\langle u,Y_h\rangle]\).
For \(\rho\le1\), this gives \(\|K_h^{\tau,V}X_a-M_h\|\le CGD\).
The first inequality also states that the mean shift has bounded
norm in the covariance range defined by S; it is stronger than
the plain Hilbert bound when \(\|S\|\ll D\).

Because NMT10 holds under the *changed* kernels, their conditional
noise has every fixed Hilbert moment bounded by
\[
 \sup_\tau
 K_P^{\tau,V}\|X_a-K_P^{\tau,V}X_a\|^p
       \le C_p[\kappa(G\sqrt D)D]^{p/2}.
 \tag{NMT12}
\]
This result concerns a changed prior and cannot be obtained merely by
applying the unperturbed L2 projection identity to a different law.

## 5. The complete nonlinear terminal action

Suppose now \(V\in C^{1,1}(\mathcal E)\),
\(\sup_x\|DV(x)\|\le G\), and
\(\operatorname{Lip}(DV)\le K\). Define the **exact** retained action
\[
 A_V(\tau)=\log K_P^\tau e^{V(X_a)},\qquad
 r_V(\tau)=A_V(\tau)-V(M(\tau)).
 \tag{NMT13}
\]
The Taylor remainder obeys
\[
 |V(M+Y)-V(M)-\langle DV(M),Y\rangle|
       \le (K/2)\|Y\|^2.
 \]
Conditional Jensen gives the lower bound below, while NMT5 gives
the upper bound. Whenever \(K\|S\|<1\),
\[
 -\frac{KD}{2}\le r_V(\tau)
 \le
 \frac{KD+\langle DV(M),S\,DV(M)\rangle}
      {2(1-K\|S\|)}
 \le \frac{(K+G^2)D}{2(1-K\|S\|)}.
 \tag{NMT14}
\]
In particular, for fixed G,K and sufficiently small D,
\(\|r_V\|_\infty\le C_{G,K}D\).
For a globally Lipschitz V without a derivative assumption, NMT6
instead gives \(\|r_V\|_\infty\le C_G\sqrt D\) for small D.
The order-D improvement uses the cancellation of the centered
linear Taylor term. It is not valid for every nonsmooth potential.

Let
\[
 \nu_P^{A_V}=\frac{e^{A_V}}{\nu_Pe^{A_V}}\nu_P,\qquad
 \nu_P^{V(M)}=\frac{e^{V(M)}}{\nu_Pe^{V(M)}}\nu_P.
 \tag{NMT15}
\]
The first is exactly the retained marginal of \(\mu^V\).
Writing \(\operatorname{osc}(r)=\sup r-\inf r\), interpolation
of the normalized densities gives
\[
 \begin{split}
 |\log\mu e^{V(X_a)}-\log\nu_Pe^{V(M)}|
       &\le \|r_V\|_\infty\le C_{G,K}D,\\
 \|\nu_P^{A_V}-\nu_P^{V(M)}\|_{\rm TV}
       &\le \operatorname{osc}(r_V)/4\le C_{G,K}D,\\
 D_{\rm sym}(\nu_P^{A_V},\nu_P^{V(M)})
       &\le \operatorname{osc}(r_V)^2/4
        \le C_{G,K}D^2 .
 \end{split}
 \tag{NMT16}
\]
Here TV is half the L1 distance and symmetric entropy is the sum of
the two relative-entropy orientations. The entropy identity is
\(\int_0^1\operatorname{Var}_{\nu_P^{V(M)+tr_V}}r_V\,dt\).
For TV, the derivative of the normalized density has norm
\(\tfrac12 E|r_V-Er_V|\le\operatorname{osc}(r_V)/4\).
These computations retain the exact normalizers.

For comparison on the full microscopic space define
\(\mu^{V(M)}=e^{V(M)}\mu/\mu e^{V(M)}\).
Put \(\delta_V=V(X_a)-V(M)\). Along the interpolation
with exponent \(V(M)+t\delta_V\), the conditional density with
respect to \(K_P^\tau\) is proportional to \(e^{t\delta_V}\).
For \(G\sqrt D\le1\), NMT6 and Jensen give uniformly in t and
the record
\[
 E_t\delta_V^2\le C G^2D .
 \]
The symmetric-entropy interpolation identity and Pinsker therefore
give, already for a globally Lipschitz V,
\[
 D_{\rm sym}(\mu^V,\mu^{V(M)})\le C G^2D,\qquad
 \|\mu^V-\mu^{V(M)}\|_{\rm TV}\le C G\sqrt D .
 \tag{NMT17}
\]
The improved retained rate in NMT16 integrates out the linear hidden
noise; it is compatible with the larger full-configuration error.

For every \(f\in\mathcal H\), replace V by
\(U_f(x)=V(x)+x(f)\). Its Lipschitz constant is at most
\(G+\|f\|_{\mathcal H}\), and its derivative Lipschitz constant remains
K. Thus NMT9--NMT17 apply simultaneously on every fixed real source
ball. Subtracting the zero-source normalizers gives the useful
complete source comparison
\[
 \sup_{\|f\|_{\mathcal H}\le r}
 \left|
 \log\mu^V e^{X_a(f)}
 -
 \log\nu_P^{V(M)} e^{M(f)}
 \right|
       \le C_{G,K,r}D.
 \tag{NMT18}
\]
No finite source jet is substituted for either partition function.

## 6. Nonlinear density scores and their physical-source response

Let W be another \(C^{1,1}\) macro potential, with
\(W(0)=0\), gradient bound \(G_W\), and derivative Lipschitz
constant \(K_W\). It is an actual density score:
the path of full laws is proportional to
\(e^{V(X_a)+tW(X_a)}\,d\mu\).
Its retained action derivative is exactly
\[
 \left.\partial_t A_{V+tW}(\tau)\right|_{t=0}
       =K_P^{\tau,V}W(X_a).
 \tag{NMT19}
\]
For \(U_f=V+x(f)\), write
\(\delta_W=W(M+Y)-W(M)\). Taylor cancellation and NMT8 give
\[
 \begin{split}
 |K_P^{\tau,U_f}W(X_a)-W(M)|
 &\le |K_P^\tau\delta_W|
       +\|dK_P^{\tau,U_f}/dK_P^\tau-1\|_2\|\delta_W\|_2\\
 &\le K_WD/2+
     A((G+r)\sqrt D)\,G_W\sqrt D\\
 &\le C_r[K_W+G_W(G+r)]D
       \quad(\|f\|_{\mathcal H}\le r,\ (G+r)\sqrt D\le1).
 \end{split}
 \tag{NMT20}
\]
This is a uniform all-record first derivative estimate for the
complete nonlinear action. For two such scores,
\[
 \left|\partial_{t_1}\partial_{t_2}
       A_{U_f+t_1W_1+t_2W_2}\big|_{0}\right|
 =|\operatorname{Cov}_{K_P^{\tau,U_f}}(W_1(X_a),W_2(X_a))|
       \le C_rG_{W_1}G_{W_2}D .
 \tag{NMT21}
\]
For this bound center each W at W(M), use its Lipschitz bound,
and apply NMT6 with the conditional exponential weight.
It does not assert a sign for the covariance.

The physical-source response under the changed law is
\[
 \begin{split}
 \mathcal R_{V,W}(f)
   &=\mu^{V+X_a(f)}W(X_a)-\mu^VW(X_a),\\
 \overline{\mathcal R}_{V,W}(f)
   &=\nu_P^{V(M)+M(f)}W(M)-\nu_P^{V(M)}W(M).
 \end{split}
 \tag{NMT22}
\]
The first is the t derivative at zero of
\(\log\mu^{V+tW}e^{X_a(f)}\); the second is the corresponding
coarse experiment with its explicit changed marginal.
Their difference satisfies
\[
 \boxed{\quad
 \sup_{\|f\|_{\mathcal H}\le r}
 |\mathcal R_{V,W}(f)-\overline{\mathcal R}_{V,W}(f)|
       \le C_{G,K,G_W,K_W,r}D .
 \quad}
 \tag{NMT23}
\]
To prove this, disintegrate each full expectation using
\(\nu_P^{A_{U_f}}\). NMT20 changes its conditional W to W(M)
at cost O(D). Next interpolate the terminal exponent between
\(U_f(M)\) and \(U_f(M)+r_{U_f}\). The derivative of the expectation
of W(M) is its covariance with \(r_{U_f}\), bounded by
\(\|r_{U_f}\|_\infty\) times a uniform first centered moment of W(M).
That moment is bounded by NMT2, conditional Jensen, and
\(|U_f(M)|\le(G+r)\|M\|\). Its normalizer has a uniform positive
lower bound by Jensen. This costs O(D), at f and at zero, proving
NMT23.

This is a change-of-law response statement, in a specified class of
nonlinear scores. It is stronger than an unperturbed field L2
approximation. It does not estimate the response of an arbitrary
microscopic even score or show a strict contraction between two
uncontrolled critical marginals.
Replacing V by \(V+tW\) gives the same estimate uniformly for t in
any fixed compact interval, using the resulting common gradient and
curvature bounds. Thus the statement is not limited to the original
unperturbed prior at one tangent point.

The same estimates imply agreement, at error O(D), of every fixed
mixed moment of the physical sources under \(\mu^V\) and the mean
field sources under \(\nu_P^{V(M)}\). To see the rate without
differentiating a real-source inequality, expand a finite product
\(\prod_i(M(f_i)+Y(f_i))\). Terms with exactly one Y use the
conditional mean shift NMT11 and cost O(D). Terms with at least two
Y's use NMT6 and the bounded-Lipschitz conditional weight and cost
O(D) or smaller. Products of M have uniform moments by NMT2.
Finally the bounded retained remainder NMT14 changes their moments
by O(D) via the same interpolation. Constants may depend on the
fixed moment order and tests.

## 7. A small-curvature extension with unbounded gradient

The bounded-gradient hypothesis is essential to the **uniform
all-field** conclusion NMT9. There is nevertheless an averaged
extension of the action and experiment estimates.

Suppose only \(V(0)=0\), \(\|DV(0)\|\le G\), and
\(\operatorname{Lip}(DV)\le K\), with
\[
                  0\le K\le\eta/32,
 \tag{NMT24}
\]
where \(\eta\) is fixed in NMT2. Then
\(|V(x)|\le G\|x\|+K\|x\|^2/2\) and
\(\|DV(x)\|\le G+K\|x\|\). The lower bound and the first upper bound
in NMT14 remain
valid, and for small D it yields
\[
 |r_V(\tau)|\le
       C_{G,K}D(1+\|M(\tau)\|^2).
 \tag{NMT25}
\]
The original Gaussian Hilbert envelope and conditional Jensen pay
every fixed polynomial moment of this remainder under the relevant
interpolated terminal laws. More precisely, with G fixed, for every
fixed integer p and all sufficiently small D,
\[
 \sup_{0\le t\le1}
 \nu_P^{V(M)+tr_V}|r_V|^p
       \le C_{p,G,K}D^p .
 \]
Indeed the positive quadratic coefficient in the weight is at most
\(K/2+C_{G,K}D\); after paying its linear term by a small additional
quadratic term it remains below \(\eta\). The normalization is
bounded below using Jensen and the unweighted second moment.
The same argument applies after a bounded linear source.

Consequently NMT16's O(D) log-normalizer and retained TV estimates,
and its \(O(D^2)\) symmetric entropy estimate, remain valid with
constants depending on the fixed curvature budget. The TV claim
uses the first centered moment of \(r_V\); the entropy claim uses
its second centered moment. They no longer follow from a uniform
record oscillation bound.

The full-space comparison NMT17 remains of orders \(\sqrt D\) and
D, respectively. Here
\[
 |V(M+Y)-V(M)|
 \le (G+K\|M\|)\|Y\|+(K/2)\|Y\|^2.
 \]
Conditional noise moments and NMT2 give every fixed unweighted
moment of this difference of order \(D^{1/2}\). Hölder, with the
available exponential moments of the two endpoint potentials,
then bounds its variance under each interpolated full law by
O(D). The interpolation normalizers are bounded below by Jensen.

This includes, for example, \(V(x)=\lambda\|x\|_{\mathcal E}^2\)
with fixed sufficiently small \(|\lambda|\), and finite quadratic
forms in smooth field observations. It is a nonlinear macro
quadratic interaction, not the microscopic nearest-neighbor
thermal energy. For these unbounded-gradient potentials we do
**not** assert NMT9 uniformly over arbitrary additional linear
fields: the mean \(M_h\) can enter the gradient bound.

## 8. Exact composition and a full-real-mesh class of changed priors

For nested retained sets \(P_0\supset P_1\supset\cdots\supset P_n\),
all at one fixed a, let \(M_j=E_\mu[X_a\mid\mathcal F_{P_j}]\) and
\(A_{j,V}=\log E_\mu[e^{V(X_a)}\mid\mathcal F_{P_j}]\). Then
\[
 E_\mu[e^{A_{i,V}}\mid\mathcal F_{P_j}]
       =e^{A_{j,V}}\quad(i\le j),\qquad
 A_{n,V}=V(M_n)+r_{n,V}.
 \tag{NMT26}
\]
The remainder is paid with the terminal \(S_{a,L_n}\) and \(D_n\).
There is no factor n. Applying V separately to successive
conditional means and throwing away each remainder would be a
different algorithm; NMT26 keeps the complete action.

Under the actual changed law \(\mu^V\), its conditional mean fields
\(M_j^V=E_{\mu^V}[X_a\mid\mathcal F_{P_j}]\) also compose by the
tower property. NMT9--NMT12 apply at each terminal level directly,
with its original \(S_{a,L_j}\). Hence the covariance interface is
available throughout the true finite trajectory of every
uniformly G-Lipschitz macro perturbation. The proof does not
multiply the covariance losses of intermediate levels.

Choose \(L_j=2^j\) and any finite nondecreasing envelope
\(W_j\ge 2^j+\max_{k\le j}H_{L_k}\). For all sufficiently small
real a put
\[
 j(a)=\max\{j:W_j\le a^{-1/4}\},\qquad L(a)=2^{j(a)}.
 \tag{NMT27}
\]
Then \(L(a)\to\infty\), \(aL(a)\to0\), and \(H_{L(a)}\le a^{-1/4}\).
At the adopted pressure normalization \(b_a\le Ca^{9/4}\),
NMT3 gives \(D\le Ca^{5/4}\).
At actual reference-variance normalization, the original
susceptibility lower bound \(\chi_R\ge cR^{4/3}\), as adopted in
[PC7] and used in [TPI31], gives
\(\mu(\sum f_0(ax)\sigma_x)^2\ge c a^{-13/3}\), hence
\(D\le Ca^{13/12}\). These are bounds on the selected schedule,
not identified critical scaling exponents.

For every fixed bounded-gradient, bounded-curvature potential
class, NMT14, NMT18, and NMT23 therefore give complete action,
source, and nonlinear density-response errors respectively of
order \(a^{5/4}\) at pressure normalization and \(a^{13/12}\)
at actual variance normalization. The full-configuration TV
bound is the square root of the stated budget. All statements
hold along the complete real mesh parameter, with the same
schedule for the entire fixed potential and source balls.

The constants \(H_L\) are supplied only at each fixed period by
the inherited hidden-mass argument. NMT27 is explicit in those
constants; it is not a numerical growth estimate for \(H_L\)
and does not claim a prescribed polynomial period \(L(a)\).

## 9. What this advances, and what remains

The new covariance estimate is stable under specified actual
nonlinear changes of law. It therefore gives more than the
unperturbed contraction \(E[\cdot\mid\mathcal F_P]\) in TPI23.
Bounded-gradient macro potentials can be transported with their
complete effective actions, conditional observables, and
physical-source response, using one terminal trace budget.
No weighted absolute-influence norm is needed.

The result supplies an admissible macro perturbation class for
future response comparisons. The full critical action problem
remains different: one needs a preserved class containing the
actual extensive local interactions, thermal calibration, and
the rescaled trajectory. Neither this note nor a small terminal
noise budget proves a strict transverse contraction, same-model
scale Cauchy convergence, fixed pure-power normalization,
non-Gaussianity, or full conformal covariance.

The companion [GOP] and [SBR] control growing physical odd
observations and nonlinearities at standardized block strength
within their actual priors. They concern the observation itself.
The present note instead changes the prior by a controlled
potential of a normalized macro field and transports that action
through a conditional kernel. Neither mechanism automatically
supplies the other's extensive-action or growing-block hypotheses.

## Sources and lineage

The root guide and complete ENTRY were read. The all-record
fixed-period hidden kernels and all-field Hessian bounds are
adopted from RT/HF, with their exploratory dependencies unchanged.
The Hilbert norm, Gaussian envelope, and point-evaluation trace
are adopted from QF/GP. Exact conditional composition is credited
to GP; full/retained entropy interpolation is the mechanism
already distinguished in TPI. New derivations are the Hilbert
quadratic estimate as used here, nonlinear all-field covariance
stability NMT8--NMT12, complete nonlinear action and score
transport NMT13--NMT25, and their terminal-budget application.
No unchanged prior proof was independently audited.

[RT18--RT23]: robust-terminal-kernels.md
[HF13]: ../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-hidden-flow.md
[GP]: growing-period-transport.md
[QF5, QF10--QF12]: quantitative-full-law-coupling.md
[TPI]: terminal-predictor-influence.md
[TPI31]: terminal-predictor-influence.md
[OQ]: observable-quotient.md
[OC]: observable-channel-flow.md
[PC7]: block-projection-closure.md
[GOP]: global-growing-odd-projection.md
[SBR]: standardized-block-response.md
