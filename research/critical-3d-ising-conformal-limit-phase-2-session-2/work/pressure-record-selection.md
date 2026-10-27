# Selecting subquadratic pressure tangents from the critical magnetic lower bound

Date: 2026-10-27. This note continues the original critical nearest-neighbor free-state problem from commit `b3219edd59dd20d99f217498b63801de0d3044fd`. It gives an actual subsequence-selection result and a conditional nondegeneracy consequence. It does not prove a fixed pure-power normalization or a unique scaling limit.

## 1. Outcome

There exists a sequence a_n down to zero such that the pressure-normalized fields

\[
\Phi_{a_n}(f)=P^{-1}(a_n^3)\sum_x\sigma_x f(a_nx)
\tag{RS1}
\]

have a subsequential law Phi with all mixed Schwartz moments converging and

\[
\boxed{
\log\mathbb E e^{t\Phi(f)}
 \le |t|\|f\|_1+|t|^{4/3}\|f\|_{4/3}^{4/3}
\quad(t\in\mathbb R).
}
\tag{RS2}
\]

No regular variation or unknown magnetic critical exponent is assumed. The tangent can be zero. If the scalar entropy hypothesis sup_R d_R<infinity from [pressure-entropy-criterion.md](pressure-entropy-criterion.md) is supplied, the tangent is nonzero, has a strictly negative fourth cumulant on a nonnegative compact smear, and has no contact covariance. Thus for **existence of a selected non-Gaussian tangent**, the earlier regular-variation premise can be replaced by an actual classical magnetic lower bound and a choice of scales. The entropy premise itself remains unproved.

The exponent 4/3 in (RS2) is a large-source envelope exponent. It is not claimed to be the model's pressure exponent, and no scaling dimension Delta=3/4 is assigned to this tangent.

## 2. Actual small-field lower bound

For the original ferromagnetic critical Ising model, the classical mean-field magnetic lower bound gives constants c,h_0>0 such that

\[
M(h)=\langle\sigma_0\rangle_{\beta_c,h}\ge c h^{1/3}
\qquad(0<h\le h_0).
\tag{RS3}
\]

A primary proof is Duminil-Copin--Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Proposition 2.3 and Section 2.6, following Aizenman--Barsky--Fernandez. Only its small-field form is used. The paper uses the same dimensionless h as the coefficient of the spin sum: in its current representation J_(x,g)=h/beta.

The positive-field pressure derivative is M(h). Integrating (RS3), with P(0)=0, gives

\[
P(h)\ge A h^{4/3}\qquad(0<h\le h_0),
\quad A=3c/4>0.
\tag{RS4}
\]

This is a lower bound. It does not give the global upper pressure power required in PS3 or PE9. The next step uses it only to select record scales of a ratio.

## 3. Record-scale lemma

Let P be the actual continuous, increasing pressure increment, with (RS4). Fix p>4/3 and put F_p(h)=P(h)/h^p. Then

\[
F_p(h)\longrightarrow\infty\qquad(h\downarrow0).
\tag{RS5}
\]

For any eta in (0,h_0), choose epsilon in (0,eta) so small that

\[
F_p(\epsilon)>\max_{h\in[\eta,h_0]}F_p(h).
\]

Take a maximizer h_* of F_p on the compact interval [epsilon,h_0]. It satisfies h_*<eta, and every s>=1 with s h_*<=h_0 obeys

\[
\boxed{\frac{P(sh_*)}{P(h_*)}\le s^p.}
\tag{RS6}
\]

This is simply the maximality inequality F_p(sh_*)<=F_p(h_*). For 0<=s<=1, convexity and P(0)=0 separately give

\[
\frac{P(sh_*)}{P(h_*)}\le s.
\tag{RS7}
\]

These two directions have different inputs. No two-sided local power law is asserted.

To reach the exponent 4/3 itself, choose p_n=4/3+1/(12n), and apply the construction with eta_n tending to zero. Choose eta_n below the preceding selected h divided by two if a strictly decreasing sequence is desired. It produces h_n down to zero with

\[
\frac{P(sh_n)}{P(h_n)}\le
\begin{cases}
s,&0\le s\le1,\\
s^{p_n},&1\le s\le h_0/h_n.
\end{cases}
\tag{RS8}
\]

Set a_n=P(h_n)^{1/3}. Then a_n decreases to zero and, exactly,

\[
P^{-1}(a_n^3)=h_n.
\tag{RS9}
\]

All normalizations remain those of the original pressure family. Only its mesh sequence has been selected.

## 4. Passing the source bound to a tangent

The actual arbitrary-source comparison SG1 gives

\[
\log\mathbb E e^{t\Phi_{a_n}(f)}
 \le \sum_x P(h_n|t f(a_nx)|).
\tag{RS10}
\]

Fix a real Schwartz f and a finite t. Its sup norm is finite. For all sufficiently large n, h_n |t| ||f||_infinity<=h_0, so (RS8) applies to every term. Define

\[
\Psi_p(s)=\begin{cases}s,&0\le s\le1,\\s^p,&s\ge1.\end{cases}
\]

Using P(h_n)=a_n^3,

\[
\log\mathbb E e^{t\Phi_{a_n}(f)}
 \le a_n^3\sum_x\Psi_{p_n}(|t f(a_nx)|).
\tag{RS11}
\]

The pressure-family compactness theorem supplies a subsequence with convergence in S' and convergence of all mixed Schwartz moments. Its uniform Gaussian-envelope estimates also supply uniform exponential integrability at every fixed source. For the right side of (RS11), Psi_(p_n) converges uniformly to Psi_(4/3) on bounded intervals. Schwartz tails give a uniform integrable envelope, since Psi_(p_n)(s)=s when s<=1 and the source is bounded. Thus the Riemann sums converge and

\[
\log\mathbb E e^{t\Phi(f)}
 \le\int\Psi_{4/3}(|t f(x)|)\,dx
 \le |t|\|f\|_1+|t|^{4/3}\|f\|_{4/3}^{4/3}.
\tag{RS12}
\]

This proves (RS2). The same selected mesh sequence works for the whole random field. The source inequalities hold for arbitrary fixed tests; no different mesh sequence is selected for different f or t.

The restriction |t| h_n||f||_infinity<=h_0 is eventual for each fixed t. It is not an all-t bound at each fixed mesh. The passage to the limit uses the already paid pressure-envelope exponential integrability. All-t growth is claimed for the limiting law after that passage.

For A_f=||f||_1 and B_f=||f||_(4/3)^(4/3), optimizing the limiting bound gives the useful tail estimate

\[
\mathbb P(|\Phi(f)|\ge A_f+u)
 \le2\exp\left[-\frac{27u^4}{256B_f^3}\right]
\qquad(u>0),
\tag{RS13}
\]

when B_f>0. This is a quartic tail bound after a finite shift, not exact quartic asymptotics.

## 5. Nondegeneracy: the remaining scalar hypothesis

Assume the precise additional condition

\[
D:=\sup_R D\!\left(\mathcal L_{B_{2R},+}(S_{B_R})
             \,\middle\|\,\mathcal L_\mu(S_{B_R})\right)<\infty.
\tag{RS14}
\]

Theorem PE-A already proves a uniform positive variance bound for a fixed nonnegative compact bump psi throughout the pressure family. It therefore applies to the selected sequence, and mixed-moment convergence gives

\[
v:=\operatorname{Var}\Phi(\psi)\ge v_*(D)>0.
\tag{RS15}
\]

The limiting log Laplace transform in (RS2) grows at most as |t|^(4/3) plus a linear term. It cannot equal v t^2/2 for a nonzero centered Gaussian. Thus this same psi gives a non-Gaussian marginal.

For a quantitative fourth cumulant, the fixed-mesh nonnegative weighted spin sum has the Lee--Yang product used in LY1--LY3. In particular

\[
\log\mathbb E e^{tX_n}
 \ge\tfrac12v_n t^2+\tfrac1{24}\kappa_{4,n}t^4,
\qquad X_n=\Phi_{a_n}(\psi).
\tag{RS16}
\]

Pass this inequality at any fixed t using moment and exponential convergence; there is no passage of a zero product to the continuum. Write A=||psi||_1 and B=||psi||_(4/3)^(4/3). Choose

\[
T\ge\max\{1,8A/v_*,(8B/v_*)^{3/2}\}.
\tag{RS17}
\]

Then A T+B T^(4/3)<=v_* T^2/4<=v T^2/4. Combining with (RS16) gives

\[
\boxed{-\kappa_4(\Phi(\psi))\ge6v/T^2
                                  \ge6v_*/T^2>0.}
\tag{RS18}
\]

The required bounded entropy is stronger than the actual o(R^2) result in [boundary-entropy-response.md](boundary-entropy-response.md). The latter does not pay (RS14).

## 6. Contact removal and the location of the non-Gaussian contribution

Adopt the already identified covariance decomposition C=c delta_0+C_0 dx for actual pressure tangents, with C_0 locally integrable. For any nonzero real compact smooth f put

\[
f_\epsilon(x)=\epsilon^{-3/2}f(x/\epsilon).
\]

Its L2 norm is fixed, while

\[
\|f_\epsilon\|_1=\epsilon^{3/2}\|f\|_1,
\qquad
\|f_\epsilon\|_{4/3}^{4/3}=\epsilon\|f\|_{4/3}^{4/3}.
\tag{RS19}
\]

Spin flip and cosh u>=1+u^2/2, together with (RS2) at t=1, give

\[
\operatorname{Var}\Phi(f_\epsilon)
 \le2\left[\exp\{\epsilon^{3/2}\|f\|_1
                  +\epsilon\|f\|_{4/3}^{4/3}\}-1\right]
 \longrightarrow0.
\tag{RS20}
\]

The same variance computed from the covariance decomposition tends to c||f||_2^2; the locally integrable part tends to zero by its compact autocorrelation test. Hence c=0. This conclusion holds for the selected tangent even without (RS14); in that case the tangent may simply be zero.

With the named frozen contact/hierarchy results adopted as in pressure-rotation-bridge, c=0 removes every Gaussian collision term. The limiting moment distributions have their regular locally integrable representatives. Under (RS14), (RS18) then forces a nonzero connected regular four-point function away from collisions. Analyticity makes this a separated-correlator contribution, rather than a contact-supported cumulant.

The selected tangent also has the rotation and mixing conclusions of pressure-rotation-bridge and [association-clustering.md](association-clustering.md), with exactly their stated frozen dependencies. No new radiality or point-insertion premise is assumed here.

## 7. What this selection does and does not solve

The unconditional statement is existence of a possibly zero, contact-free pressure tangent with the source envelope (RS2). The conditional statement adds only bounded scalar boundary entropy to obtain a nonzero tangent with a strictly negative separated four-point contribution, together with the already adopted regularity, rotation and clustering package.

This improves the premise needed for **some** non-Gaussian pressure tangent. It does not establish (RS2) for every pressure tangent, identify a homogeneous scaling dimension, remove a slowly varying factor from P^{-1}(a^3), prove full-sequence convergence, or derive special conformal covariance. The chosen record scales need not be stable under multiplication by a fixed spatial scale.

No assertion about an exact magnetic exponent is extracted from the classical lower bound (RS3). Its role is the divergence in (RS5), which supports the elementary record-maximization argument and nothing stronger.
