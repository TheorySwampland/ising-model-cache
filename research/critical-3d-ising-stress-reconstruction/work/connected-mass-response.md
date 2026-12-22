# The mass support of a connected magnetic response

On a non-Gaussian magnetic tangent of the actual critical Ising field, a single external leg of the fourth cumulant detects infinitely many masses. This statement concerns the *connected matrix element*, even when the magnetic two-point measure already has infinite support. The probes can be chosen in any four small balls in strictly separated half-spaces as specified below. Their mass moments are ordinary limits of native four-spin cumulants with derivatives of smooth magnetic tests. The profiles are signed and no sign or lower bound for an individual mass interval is presumed.

Fix one coordinate reflection $\theta$ and four relatively compact open balls $B_1,\ldots,B_4$ on its positive side. Arrange $\theta B_1,B_2,B_3,B_4$ with disjoint closures and let real $g,f_2,f_3,f_4$ have compact support inside the corresponding balls. Let $C=c\delta+K$ be the actual tangent covariance, with the known Yukawa representation $K=\int G_m\,\eta(dm)$. Write $X$ for its magnetic field and put
$$
 F=X(f_2)X(f_3)X(f_4)
  -\sum_{\{j,l\}\subset\{2,3,4\}}C(f_j,f_l)\ X(f_{\{2,3,4\}\setminus\{j,l\}}).
$$
In the last expression the singleton subscript denotes its unique remaining index. For a real polynomial $P$ let
$$
 \Lambda_{g,\mathbf f}(P)
 = \langle X(\theta P(\Delta)g)F\rangle
 = U_4(\theta P(\Delta)g,f_2,f_3,f_4).
 \tag{1}
$$
The equality follows by subtracting all three magnetic Wick pairings. For every fixed $P$ this is the limit along the original magnetic subsequence of the same cumulant of $X_a$, with the derivatives taken before mesh sampling.

## Single-leg resolution by mass

Reflection positivity bounds (1) by
$$
 |\Lambda_{g,\mathbf f}(P)|\le\|[F]\|_{\rm OS}
    \left(\int |P(m^2)|^2c_g(m)\,\eta(dm)\right)^{1/2},
 \qquad c_g(m)=\iint (\theta g)(x)G_m(x-y)g(y)\,dx\,dy .
 \tag{2}
$$
Indeed transfer of the derivatives to the reflected two-point kernel is legitimate on supports with a strict gap, and $\Delta G_m=m^2G_m$ there. Each free mass is reflection positive so $c_g\ge0$ for signed $g$ as well. For tests in the first ball, $c_g(m)\le C_B\|g\|_\infty^2 e^{-d m}$ for some $d>0$ depending only on that ball and its reflected image. The contact covariance drops out of this norm. The spectator norm is finite and obeys $\|[F]\|_{\rm OS}\le C_B\prod_{i=2}^4\|f_i\|_\infty$ by the native local moment measures up to order six and the two-point bounds. The functions in these fixed boxes need no derivative for either bound.

Polynomials in $m^2$ are dense in $L^2(c_g\,d\eta)$, since an orthogonal element times this weight has an exponential moment and the Fourier transform of its even extension has every derivative zero at the origin. Reflection positivity and Riesz representation therefore give a unique finite signed measure $\sigma_{g,\mathbf f}$ of the form
$$
 d\sigma=h_{g,\mathbf f}\, c_g(m)\,\eta(dm),\qquad
 \|h_{g,\mathbf f}\|_{L^2(c_g\,d\eta)}\le \|[F]\|_{\rm OS},\qquad
 \Lambda_{g,\mathbf f}(P)=\int P(m^2)\,\sigma_{g,\mathbf f}(dm).
 \tag{3}
$$
It has an exponential moment of some positive order. For each Borel set $J$ its value $\sigma(J)$ is a continuous real four-linear functional of the four tests on their fixed boxes. To see multilinearity directly, choose polynomials converging to $1_J$ in $L^2(e^{-b m}\,d\eta)$ with $0<b<d$. The same even-extension density argument applies and (2) yields convergence uniformly on bounded sup-norm sets to $\sigma(J)$. In particular the indicator is resolved by native magnetic polynomials with the **same spatial support** as $g$, through magnetic moment convergence at fixed polynomial followed by a slow diagonal. No spectral contribution is inferred by multiplying two such resolved legs on one side of the OS plane.

## A finite connected mass family forces Wick factorization

Let $S$ be the closed union of the supports of the signed measures in (3), with the four tests varying in the prescribed balls on the fixed tangent. If $S$ is finite, then the full tangent is Gaussian.

For $S=\varnothing$, (1) with $P=1$ shows that $U_4$ vanishes on the open product of the four separated balls. For $S=\{m_1,\ldots,m_k\}$, take $P(t)=\prod_j(m_j^2-t)$. Equation (3) gives $P(\Delta_{x_1})U_4=0$ on that open product. Separated real analyticity extends the equation over the connected configuration space of four distinct points in dimension three, and permutation symmetry supplies it for each of the four legs. The proposition about local multipoles and exchange in [finite-spectrum rigidity](finite-spectrum-rigidity.md#local-multipoles-and-their-dependence-on-the-three-other-legs) applies verbatim from this point on: it requires this finite-order elliptic equation for $U_4$, boundedness at any single pair collision holding other legs apart, and decay when one leg, or one close pair of legs, goes to infinity relative to the others. All these bounds hold by the Ising minimum-of-cross-pairings inequality using the actual $K$, regardless of its mass support. The general Yukawa representation gives finiteness on separated sets and decay at infinity; the contact term contributes no mass to the cumulant on any collision diagonal by that same inequality. The elliptic proof eliminates every possible pair multipole. Thus $U_4=0$ globally, also in the empty case, and the [corrected Lee–Yang fourth-deficit criterion](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-detection-repair.md) identifies the entire tangent as Gaussian. Conversely on a Gaussian tangent every (3) vanishes.

Unlike a finite-rank test of the covariance, this argument also excludes an interacting fourth cumulant supported on finitely many masses inside an infinite one-field spectrum. It does not require that a field obtained by projecting onto a single mass be an ordinary Euclidean random field.

## One fixed quadruple sees infinitely many masses

On a non-Gaussian tangent the preceding result forces $S$ to be infinite for **every** choice of the four balls. Choose countably many disjoint relatively open mass intervals $J_n$ each meeting this closed union, chosen around distinct support points or along a sequence tending to infinity. Each interval contains a point of the actual union. Some witness measure then has nonzero total variation in that interval. Because it is signed its total there could vanish. Choose a Borel subset $E_n\subset J_n$ of nonzero signed mass for at least one witness. Hence for each $n$ the corresponding continuous four-linear functional $(g,\mathbf f)\mapsto\sigma_{g,\mathbf f}(E_n)$ is not identically zero. Its nonvanishing locus is open and dense on the product of test spaces: a multilinear functional that vanishes on a nonempty open product vanishes everywhere by taking four finite differences.

For precision, use a fixed smooth bump $v_i$ supported in the closure of each ball, strictly positive in its interior and zero to all orders at its boundary. Parametrize the four tests as $v_i u_i$ with $u_i\in C^\infty(\mathbb R^3)$. This still includes every smooth test compactly supported inside the ball, since such a test divided by $v_i$ extends smoothly by zero. The closure-supported tests preserve all separation and norm estimates. Baire's theorem in the product of four Fréchet spaces shows that a dense residual set of parameter quadruples has $\sigma(E_n)\ne0$ for all $n$. It meets the nonempty open set where every $u_i$ is strictly positive on its closed ball. Thus one fixed quadruple of nonnegative magnetic probes can have a signed connected mass measure of infinite support. The witnesses can depend on the tangent.

Equivalently, for that quadruple the native limiting scalar moment array
$$
 b_j=\lim_a U_{4,a}(\theta\Delta^j g,f_2,f_3,f_4),
 \qquad (b_{p+q})_{p,q\ge0}
$$
has infinite rank. Indeed finite rank implies that some nonzero polynomial $p$ satisfies $\int p(m^2)m^{2q}\,d\sigma=0$ for every integer $q\ge0$. The even extension of $p(m^2)\,d\sigma$ still has an exponential moment, so Fourier uniqueness gives $p(m^2)\sigma=0$, which forces finite support. Finite support directly gives finite rank by summing rank-one arrays. The Hankel array is signed, so its infinite rank is a statement about finite minors of arbitrarily large order, without a positivity assertion about leading determinants. These one-leg mass moments neither measure the spin-two part of a face source nor determine a translation Ward coefficient. The exact alternative is empty connected support at every choice of probes on a Gaussian tangent, or an infinite-rank connected response for some single quadruple on a non-Gaussian tangent.
