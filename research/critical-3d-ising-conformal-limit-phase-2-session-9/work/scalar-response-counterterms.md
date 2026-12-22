# Temperature compensation after the scalar response reduction

Date: 2026-10-28 (America/Los_Angeles). Second exploration batch, starting
from `main@56d8b6748f6528c962bb6f63b45124b61c485f04`.
Status: author derivation, without independent review or a novelty claim.

**Third-batch continuation.** [Matched scalar response](matched-scalar-response.md) applies an inherited theorem to the fixed odd record $B+\kappa qH/2$, giving the common spin-amplitude coefficient $\lambda_B+\kappa\lambda_{qH}/2$ and a qualitative $o(1)$ matching error, uniformly for bounded $\kappa$. [Analytic scalar response](analytic-scalar-response.md) supplies the explicit $O(R^{-1})$ response identity for every fixed source derivative before matching. The total matched remainder has no claimed rate. Estimating the even scalar $D_w+\kappa C_{E,w}$ and identifying a thermal response remain open; the earlier unmatched-odd statements below record the second-batch boundary.

## 1. Outcome and fixed objects

The scalar Hessian contact $P$ from
[quadratic-anisotropy-response.md](quadratic-anisotropy-response.md)
cannot be erased as a microscopic observable by a temperature
counterterm. Its response to smooth spin fields has a different and
more useful description. Combining the explicit reduction in
[retained-scalar-response.md](retained-scalar-response.md) with an
isotropic nearest-neighbor counterterm gives two concrete objects:

1. a finite-range even scalar whose connected response remains to be
   estimated;
2. a finite-range odd record that acts by differentiating the field
   observable.

Both objects belong to the original Ising spin space. The error is
$O(a+a^{3-2\Delta})$ under the one-bump bound at the prescribed power,
and is **$O(R^{-1})$ unconditionally at the actual variance
normalization** $a=R^{-1}$. Neither statement identifies the retained
scalar with the thermal scaling operator, or the odd record with a
multiple of the continuum spin field.

Throughout, $\mu$ is the specified critical, zero-field,
nearest-neighbor, unit-coupling infinite-volume free state. Put

$$
H_u=\sum_{v\sim u}\sigma_v,\qquad
m_u=\tanh(\beta_c H_u),\qquad q_u=1-m_u^2.
\tag{CT1}
$$

Let $w\in C_c^2(\mathbb R^3)$ be real, $w_u=w(au)$, and define the
precisely anchored temperature probe

$$
E_w=\sum_{\{u,v\}:u\sim v}\frac{w_u+w_v}{2}\sigma_u\sigma_v.
\tag{CT2}
$$

For constant $w=1$ on a region, this assigns coefficient one to every
edge wholly inside it. We consider the scalar score

$$
S_{w,\kappa}=P_w+\kappa E_w,\qquad P_w=\sum_xw_xP_x,
\tag{CT3}
$$

where $\kappa$ is a deterministic real number. It may depend on $a$,
provided its size is retained in the error below. The statement is
about this specified local Hessian trace plus temperature direction;
it is not the Hessian of a globally summed anisotropy source, which
also has cross-center terms.

Write $\Phi_a(f)=b_a\sum_xf(ax)\sigma_x$. For fixed real Schwartz tests
$f_1,\ldots,f_k$, set $\boldsymbol\Phi_a=(\Phi_a(f_j))_{j=1}^k$ and
take $F\in C_b^2(\mathbb R^k)$. Assume on the same meshes

$$
\mu[\Phi_a(\rho)^2]\le M
\tag{CT4}
$$

for one fixed nonnegative smooth compact bump $\rho$ that is bounded
below on a nonempty cube. No full field limit, pointwise two-point
power, or non-Gaussian premise is imposed.

## 2. Exact conditional temperature decomposition

Condition on the even sublattice. The odd spins are independent,
with means $m_u$. Put $\xi_u=\sigma_u-m_u$ and

$$
h_u^w=\frac12\sum_{v\sim u}(w_u+w_v)\sigma_v.
\tag{CT5}
$$

Every edge has exactly one odd endpoint, so

$$
E_w=\sum_{u\ {\rm odd}}m_uh_u^w
       +\sum_{u\ {\rm odd}}\xi_uh_u^w.
\tag{CT6}
$$

The first term is exactly $\mu[E_w\mid\sigma_{\rm even}]$.
Interchanging the parities and averaging yields

$$
E_w=C_{E,w}+\frac12\sum_{u\in\mathbb Z^3}\xi_uh_u^w,
\qquad
C_{E,w}=\frac12\sum_um_uh_u^w.
\tag{CT7}
$$

Equation (CT7) is an equality of observables, not a claim that the
two parity innovations are independent or mutually orthogonal.
Their expectations vanish individually. The record $C_{E,w}$ is
even, finite-range and translation covariant with its weight.

For a single $u$, condition on all other spins. With
$\boldsymbol v_u=b_a(f_j(au))_{j=1}^k$ and the field sum omitting
$u$ denoted by $\boldsymbol s_u$, the binary identity is

$$
\mu[\xi_u F(\boldsymbol\Phi_a)\mid\sigma_{v\ne u}]
=\frac{q_u}{2}\{F(\boldsymbol s_u+\boldsymbol v_u)
                 -F(\boldsymbol s_u-\boldsymbol v_u)\}.
\tag{CT8}
$$

Taylor's formula with bounded Hessian permits replacing the right
side by

$$
q_u\sum_j b_af_j(au)
\mu[F_j(\boldsymbol\Phi_a)\mid\sigma_{v\ne u}]
\tag{CT9}
$$

with absolute error at most $C_F|\boldsymbol v_u|^2$.
Since $h_u^w$ is independent of $\sigma_u$, bounded, and supported
on $O(a^{-3})$ sites, the sum of these errors is
$O_{F,w,\boldsymbol f}(b_a^2a^{-3})$.

To freeze the smooth weight, observe that

$$
h_u^w=w_uH_u+
\frac12\sum_{v\sim u}(w_v-w_u)\sigma_v.
\tag{CT10}
$$

The last term is an odd local record with coefficients $O(a)$.
The one-bump estimate (CT4) controls its normalized sum in $L^2$
by $Ca\sqrt M$. Here is the precise elementary input. Every bounded
odd function of finitely many spins has a finite odd Walsh
expansion. The zero-field Ising pairing bound applied to two such
expansions gives

$$
|\mu[O_uO'_v]|
\le C\sum_{r\in A,\,s\in A'}G(v+s-u-r),
\tag{CT11}
$$

with fixed finite supports and a coefficient-dependent constant.
Every pairing has at least one pair crossing the two odd label
blocks; the other correlation factors are at most one. Repeated
labels are allowed. Nonnegative correlations, translation
invariance and a finite covering by the positive cube in $\rho$
then give the claimed $L^2$ estimate, also for bounded
site-dependent Walsh coefficients dominated by $Ca$ on a fixed
physical compact set. The same argument, with coefficient size
one, bounds all the odd fields used below by $C\sqrt M$.

Combining (CT7)--(CT11), with
$\Psi_a(O,g)=b_a\sum_ug(au)O_u$, proves

$$
\begin{split}
\operatorname{Cov}(E_w,F(\boldsymbol\Phi_a))
={}&\operatorname{Cov}(C_{E,w},F(\boldsymbol\Phi_a))\\
&+\frac12\sum_j
\mu[F_j(\boldsymbol\Phi_a)\Psi_a(qH,wf_j)]
 +\mathcal E_{E,a},\\
|\mathcal E_{E,a}|\le{}&
C\bigl(a\sqrt M+b_a^2a^{-3}\bigr).
\end{split}
\tag{CT12}
$$

The covariance uses centering of the actual score. There is no
additional centering in the derivative term: each odd field has
mean zero, but its product with $F_j$ need not have mean zero.

## 3. The explicit compensated scalar interface

Let $q^1,q^2$ be the fixed orthonormal traceless diagonal basis and

$$
L_\alpha=\sum_iq_i^\alpha\frac{\tau_{e_i}+\tau_{-e_i}}2.
\tag{CT13}
$$

The companion retained-response note proves, with the same
normalization and all repeated spin labels retained,

$$
\begin{split}
\operatorname{Cov}(P_w,F(\boldsymbol\Phi_a))
={}&\operatorname{Cov}(D_w,F(\boldsymbol\Phi_a))\\
&+\sum_j\mu[F_j(\boldsymbol\Phi_a)
                         \Psi_a(B,wf_j)]+
\mathcal E_{P,a},
\end{split}
\tag{CT14}
$$

where $|\mathcal E_{P,a}|\le C(a\sqrt M+b_a^2a^{-3})$ and

$$
\begin{split}
D_w&=\sum_xw_x\left\{
        \sum_\alpha(L_\alpha m(x))^2
          +\frac16\sum_{u\sim x}q_u\right\},\\
B&=-2qm-2\sum_\alpha[L_\alpha,q]L_\alpha m,\\
[L_\alpha,q]v&=L_\alpha(qv)-qL_\alpha v.
\end{split}
\tag{CT15}
$$

The local commutator is essential. The omitted part of
$2q(\sum_\alpha L_\alpha^2-I)m$ is
$2\sum_\alpha L_\alpha(qL_\alpha m)$; summation by parts moves
$L_\alpha$ onto the smooth profile and costs $O(a^2\sqrt M)$,
which is absorbed in (CT14). Multiplication by the fluctuating
$q$ does not commute with the differences.

Define the retained scalar and the odd derivative record

$$
\mathcal C_{w,\kappa}=D_w+\kappa C_{E,w},\qquad
\mathcal B_\kappa=B+\frac\kappa2qH.
\tag{CT16}
$$

Addition of (CT12) and (CT14) now gives the main interface:

$$
\boxed{
\begin{split}
\operatorname{Cov}(S_{w,\kappa},F(\boldsymbol\Phi_a))
={}&\operatorname{Cov}(\mathcal C_{w,\kappa},
                                  F(\boldsymbol\Phi_a))\\
&+\sum_j\mu[F_j(\boldsymbol\Phi_a)
                    \Psi_a(\mathcal B_\kappa,wf_j)]
 +\mathcal E_{a,\kappa},\\
|\mathcal E_{a,\kappa}|\le{}&
C(1+|\kappa|)\bigl(a\sqrt M+b_a^2a^{-3}\bigr).
\end{split}}
\tag{CT17}
$$

Both residuals are explicit finite-range observables, with no
conditional expectations left undefined. The first is even; the
second is odd and cubic scalar. Uniformly bounded $\kappa$ gives
a bounded derivative response under (CT4). Any divergence of the
left side for a fixed bounded smooth cylinder must therefore come
from the connected retained-scalar term in (CT17).

This conclusion does not say that the retained term diverges,
that one $\kappa$ makes it finite, or that the same $\kappa$ works
for every cylinder and every mesoscopic region.

## 4. Two distinct normalizations and their paid errors

At the problem's proposed normalization
$b_a=c_\Phi a^{3-\Delta}$, $1/2<\Delta<1$, assumption (CT4) gives

$$
|\mathcal E_{a,\kappa}|
\le C(1+|\kappa|)(a+a^{3-2\Delta})\longrightarrow0
\tag{CT18}
$$

for bounded $\kappa$. The existence of such a $\Delta$ with (CT4)
is not proved here.

There is also an unconditional original-model version. Fix
nonzero $\rho\ge0$ in $C_c^\infty$ and use

$$
V_R=\mu\left[\left(\sum_x\rho(x/R)\sigma_x\right)^2\right],
\qquad b_R=V_R^{-1/2},\qquad a=R^{-1}.
\tag{CT19}
$$

Then (CT4) holds with $M=1$. The known critical lower bound
$G(z)\ge c(1+|z|_\infty)^{-2}$ gives

$$
V_R\ge c_\rho R^4.
\tag{CT20}
$$

Indeed $\rho$ has a positive plateau containing $cR^3$ lattice
sites, all mutual distances are at most $CR$, and every off-diagonal
pair contributes at least $c'R^{-2}$. These statements hold for all
sufficiently large real $R$. Thus

$$
\boxed{|\mathcal E_{R,\kappa}|
\le C(1+|\kappa|)R^{-1}.}
\tag{CT21}
$$

The critical correlation bound is an established input, not a new
exponent estimate: see Duminil-Copin--Panis, equations (1.1)--(1.3)
for the free-state convention and
[(1.7)](https://arxiv.org/html/2404.05700v2#S1.E7) for the lower
bound. The elementary same-bump moment control is also recorded
in parallel session 3's
[field interface, FI1--FI7](https://github.com/TheorySwampland/ising-model-cache/blob/56d8b6748f6528c962bb6f63b45124b61c485f04/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md).
No result about a fixed pure-power amplitude is imported from that
variance-normalized work.

## 5. What temperature and amplitude matching would still require

At finite mesh, let a source-dependent observable vary to first
order by

$$
F_t=F\!\left(
 \Phi_a(f_j)-t\Psi_a(\mathcal B_\kappa,wf_j)
 \right)_{j=1}^k.
\tag{CT22}
$$

For the finite-volume tilted law with score $S_{w,\kappa}$,
differentiation at zero gives exactly

$$
\left.\frac d{dt}\mu_t(F_t)\right|_{t=0}
=\operatorname{Cov}(S_{w,\kappa},F(\boldsymbol\Phi_a))
-\sum_j\mu[F_j(\boldsymbol\Phi_a)
                    \Psi_a(\mathcal B_\kappa,wf_j)].
\tag{CT23}
$$

Consequently (CT17) reduces this explicitly compensated response
to $\operatorname{Cov}(\mathcal C_{w,\kappa},F)+o(1)$ in either
paid regime above. Fixed-mesh bounded support permits the
infinite-volume derivative identity directly, without a uniform
neighborhood in $t$ or an exchange of $t$ and $a$ limits.

Equation (CT22) is a local observable change, not a permitted
identification of the problem's prescribed spin field with another
field. To replace it by only a deterministic amplitude adjustment,
one must still show, for one common $\lambda$ and the needed test
class, that

$$
\Psi_a(\mathcal B_\kappa,g)-\lambda\Phi_a(g)
\tag{CT24}
$$

has a vanishing relevant mixed response or joint-limit norm.
Neither cubic symmetry nor the finite odd-record bound proves
(CT24). Independently, one must estimate the retained even scalar
in (CT16) after the chosen temperature compensation. These two
obligations are now expressed in original local variables with a
paid error; neither is silently identified with a continuum
operator.

No differentiable critical surface, tuned temperature curvature,
stress Ward identity, fixed field-law uniqueness, or conformal
limit follows from this reduction. The microscopic nonclosure
results of the first batch remain compatible with all of it.
