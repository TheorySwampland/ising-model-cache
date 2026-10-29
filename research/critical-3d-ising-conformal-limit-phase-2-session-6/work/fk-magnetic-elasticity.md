# Ordinary FK reweighting in magnetic elasticity: variance and entropy budgets

Date: 2026-10-28, America/Los_Angeles. Forward exploration for Phase 2,
session 6, direction 6, continuing from main
`56d8b6748f6528c962bb6f63b45124b61c485f04`.
The unit ENTRY.md was reread in full. The target remains the exact
critical nearest-neighbor, unit-coupling Ising model in
[the problem](../input/problem.md).

## 1. Outcome

This note retains the field dependence of the **ordinary-bond FK law**.
Differentiating only the conditional cluster colors would omit a
nonnegative part of the actual susceptibility. We prove an exact
decomposition, a GHS variance budget for the omitted part, and an
FKG entropy/Fisher inequality. We also prove a strictly positive
finite-coupling lower bound for that part in the actual lattice model.

For the positive-field ordinary FK state, let \(S_h=|C_0|\), allowing
\(S_h=\infty\). Define

\[
 c_{\mathrm{col}}(h)
   =\mathbb E_h[S_h\operatorname{sech}^2(hS_h);S_h<\infty],
 \qquad G(h)=\chi(h)-c_{\mathrm{col}}(h),
 \tag{FM1}
\]

where \(M=P'\) and \(\chi=P''\) for the actual magnetic pressure.
The results include

\[
 \boxed{
 0\le G(h)\le\frac{M(h)}h-c_{\mathrm{col}}(h),\qquad
 \frac{h\chi(h)}{M(h)}
   =\frac{h c_{\mathrm{col}}(h)}{M(h)}
      +\frac{hG(h)}{M(h)}.
 }
 \tag{FM2}
\]

The second term is the susceptibility of the changing cluster
configuration, not a change in the independent colors of a fixed
configuration. If \(d_{\mathrm{FK}}(h)\) is the ordinary-bond relative
entropy density defined below, then

\[
 \boxed{
 \frac12\int_0^h sG(s)\,ds
 \le d_{\mathrm{FK}}(h)
 \le hM(h)-P(h)\le P(h).
 }
 \tag{FM3}
\]

All terms are actual-model quantities. Moreover, for \(0<h\le1\),

\[
 G(h)\ge c_\beta h^2,
 \qquad d_{\mathrm{FK}}(h)\ge\frac{c_\beta}{8}h^4,
 \qquad
 c_\beta=
 \frac{2\pi_\beta(1-\pi_\beta)^{11}}{2-\pi_\beta}
       \operatorname{sech}^4(2)>0,
 \quad \pi_\beta=1-e^{-2\beta_c}.
 \tag{FM4}
\]

Thus the actual finite-coupling model has a nonzero extensive response
of ordinary FK geometry. A deterministic locked-cluster description
cannot reproduce it. The lower bound is small and does not establish
the logarithmic primitive required for fixed amplitude. No limit of
the two positive terms in (FM2) is asserted.

## 2. Finite-volume law and the field derivative that must be retained

Work first on a finite graph with zero-field free Ising boundary
conditions and nonnegative pair couplings. Let \(N\) be its number of
vertices, \(S=\sum_x\sigma_x\), and

\[
 P_N(h)=N^{-1}\log\mathbb E_0 e^{hS},\qquad
 M_N=P_N',\qquad\chi_N=P_N''.
 \tag{FM5}
\]

Let \(\varphi_0\) be its zero-field ordinary FK law. If \(\mathcal C(\omega)\)
is the collection of ordinary open clusters and \(s_C=|C|\), put

\[
 V_h(\omega)=\sum_C\log\cosh(hs_C).
 \tag{FM6}
\]

The Edwards–Sokal coupling gives the exact formulas

\[
 e^{NP_N(h)}=\mathbb E_{\varphi_0}e^{V_h},\qquad
 \frac{d\varphi_h}{d\varphi_0}
       =\exp[V_h-NP_N(h)].
 \tag{FM7}
\]

Conditional on ordinary bonds sampled from \(\varphi_h\), distinct
clusters receive independent signs, with
\(\mathbb P(\sigma_C=+1\mid\omega)=\tfrac12[1+\tanh(hs_C)]\).
For clarity, this is the ordinary-bond marginal after summing out
ghost edges. It is not the zero-field FK law with colors biased while
keeping its bonds unchanged. The cluster-weight and conditional-color
formulas follow directly by summing \(e^{hs_C}\) and \(e^{-hs_C}\)
on each cluster; they are also the dimension-independent coupling
formulas in Camia–Jiang–Newman, Appendix A.

Define the conditional mean and conditional variance of \(S\):

\[
 T_h=\partial_h V_h=\sum_Cs_C\tanh(hs_C),\qquad
 U_h=\partial_h T_h=\sum_Cs_C^2\operatorname{sech}^2(hs_C).
 \tag{FM8}
\]

For any differentiable configuration observable \(F_h\), finite
summation gives

\[
 \frac{d}{dh}\mathbb E_h F_h
  =\mathbb E_h\partial_h F_h
       +\operatorname{Cov}_h(F_h,T_h).
 \tag{FM9}
\]

Consequently,

\[
 NM_N=\mathbb E_hT_h,
 \qquad
 N\chi_N=\mathbb E_hU_h+I_N(h),
 \qquad I_N(h):=\operatorname{Var}_h(T_h).
 \tag{FM10}
\]

This is also the law of total variance for the coupled spin system.
The derivative of the log bond density is
\(T_h-\mathbb E_hT_h\), so \(I_N\) is precisely the Fisher
information of the ordinary-bond law in the field parameter \(h\).

The ordinary FK law \(\varphi_h\) is FKG for \(h\ge0\). One way to
see the applicable boundary convention is to add a ghost vertex with
ferromagnetic bonds of strength \(h\), use the usual \(q=2\) FK law
on that finite augmented graph, and take its ordinary-edge marginal.
Fixing the ghost spin to plus only removes a constant factor two in
the joint representation. Marginalization preserves positive
association. This also avoids importing the FKG property for boundary
conditions to which it does not apply.

## 3. A GHS budget for the geometric part of susceptibility

Define the cluster saturation quantity

\[
 A_h=T_h-hU_h
    =\sum_Cs_C\left[\tanh(hs_C)
                     -hs_C\operatorname{sech}^2(hs_C)\right].
 \tag{FM11}
\]

Every summand is nonnegative. Indeed, for \(u\ge0\),

\[
 a(u):=\tanh u-u\operatorname{sech}^2u,
 \quad a(0)=0,\quad a'(u)=2u\operatorname{sech}^2u\tanh u\ge0.
 \tag{FM12}
\]

Both \(T_h\) and \(A_h\) increase when open edges merge clusters:
if \(b(s)\) is nonnegative and increasing, then
\((s+t)b(s+t)\ge sb(s)+tb(t)\). Apply this to
\(b(s)=\tanh(hs)\) and \(b(s)=a(hs)\).

GHS makes \(M_N\) concave on positive fields, and symmetry gives
\(M_N(0)=0\). Hence \(h\chi_N(h)\le M_N(h)\). Substituting
(FM10) yields the geometric variance budget

\[
 \boxed{0\le hI_N(h)\le\mathbb E_h A_h.}
 \tag{FM13}
\]

In normalized terms, write

\[
 r_N=\frac{h\chi_N}{M_N},\qquad
 r_{\mathrm{col},N}=\frac{h\mathbb E_h U_h}{\mathbb E_h T_h},
 \qquad
 r_{\mathrm{geom},N}=\frac{hI_N}{\mathbb E_h T_h}.
 \tag{FM14}
\]

Then

\[
 r_N=r_{\mathrm{col},N}+r_{\mathrm{geom},N},\qquad
 0\le r_{\mathrm{geom},N}\le1-r_{\mathrm{col},N}.
 \tag{FM15}
\]

There is also an exact cluster-size interpretation. Choose a vertex
uniformly and let \(S_0\) be the size of its ordinary cluster. Tilt
the law of \(S_0\) by \(\tanh(hS_0)/M_N(h)\), obtaining a
probability law \(\widehat\varphi_h\). Then

\[
 r_{\mathrm{col},N}
  =\widehat{\mathbb E}_h\,k(hS_0),\qquad
 k(u)=\frac{u\operatorname{sech}^2u}{\tanh u}
      =\frac{2u}{\sinh(2u)}.
 \tag{FM16}
\]

The function \(k\) decreases from one to zero. Thus, for example,
\(\widehat\varphi_h(hS_0\le R)\le r_N/k(R)\) for every \(R>0\).
This is a constraint on the actual field-tilted cluster law. It does
not identify that law or imply convergence of either term in (FM15).

## 4. Entropy decomposes, and FKG controls its derivative from below

Let

\[
 H_N(h)=D(\varphi_h\Vert\varphi_0)
       =\mathbb E_h V_h-NP_N(h).
 \tag{FM17}
\]

The relative entropy of the full spin tilt is
\(N[hM_N-P_N]\). The entropy chain rule in the joint Edwards–Sokal
representation gives the explicit split

\[
 \boxed{
 N[hM_N(h)-P_N(h)]
  =\mathbb E_h[hT_h-V_h]+H_N(h).
 }
 \tag{FM18}
\]

The first term is the conditional entropy of cluster colors: each
cluster contributes
\(hs_C\tanh(hs_C)-\log\cosh(hs_C)\ge0\). Therefore

\[
 0\le H_N(h)/N\le hM_N(h)-P_N(h)\le P_N(h).
 \tag{FM19}
\]

The last inequality is the existing \(hM_N\le2P_N\) bound.
Differentiating (FM17), with the law-tilt term in (FM9), cancels the
two copies of \(\mathbb E_hT_h\):

\[
 H_N'(h)=\operatorname{Cov}_h(V_h,T_h).
 \tag{FM20}
\]

The function \(V_h\) is increasing under mergers, since
\(\log\cosh(u+v)-\log\cosh u-\log\cosh v
=\log[1+\tanh u\tanh v]\ge0\). FKG already gives \(H_N'\ge0\).
The following stronger observation controls Fisher information.

### Proposition 4.1: entropy/Fisher inequality

For all \(h>0\),

\[
 \boxed{H_N'(h)\ge\frac h2 I_N(h).}
 \tag{FM21}
\]

**Proof.** Fix \(0\le s\le h\) and let \(c=s/h\). The function

\[
 b_c(m)=\tanh(chm)-c\tanh(hm)
 \tag{FM22}
\]

is nonnegative and increasing for \(m\ge0\), since it vanishes at
zero and
\(b_c'(m)=ch[\operatorname{sech}^2(chm)-
\operatorname{sech}^2(hm)]\ge0\). Therefore
\(T_s-cT_h=\sum_Cs_C b_c(s_C)\) is increasing under cluster mergers.
Integrating in \(s\) shows that

\[
 V_h-\frac h2T_h
      =\int_0^h[T_s-(s/h)T_h]\,ds
 \tag{FM23}
\]

is increasing as a function of the ordinary bond configuration.
FKG with the increasing function \(T_h\) gives
\(\operatorname{Cov}_h(V_h-(h/2)T_h,T_h)\ge0\). Combine this with
(FM20). \(\square\)

In particular, for \(0\le\varepsilon<h\),

\[
 \frac12\int_\varepsilon^h sI_N(s)\,ds
    \le H_N(h)-H_N(\varepsilon).
 \tag{FM24}
\]

This inequality preserves the response of the FK law itself. It is
stronger than simply saying that the entropy or the bond Fisher
information is nonnegative.

## 5. Finite energy makes the geometric response strictly extensive

We now use the actual nearest-neighbor three-dimensional graph at a
fixed \(0<\beta_c<\infty\). Take an even rectangular free box and
choose a perfect matching in one coordinate direction, with \(N/2\)
matched edges. Write \(\pi=1-e^{-2\beta_c}\).

### Proposition 5.1

For \(0<h\le1\),

\[
 \frac{I_N(h)}N\ge c_\beta h^2,
 \qquad \frac{H_N(h)}N\ge\frac{c_\beta}{8}h^4,
 \tag{FM25}
\]

with the constant in (FM4), independently of the box size.

**Proof.** Condition on all edges outside the matching. A matched
pair is called isolated if every other edge incident to either of its
two vertices is closed. There are at most ten such edges. Under
\(\varphi_h\), every ordinary edge has conditional open probability
at most \(\pi\). To verify this, if its endpoints are already
connected the conditional probability is \(\pi\). Otherwise the
ratio of the merged-cluster weight to the two separate weights is

\[
 \frac{2\cosh(h(s+t))}{[2\cosh(hs)][2\cosh(ht)]}
     =\frac{1+\tanh(hs)\tanh(ht)}2\in[1/2,1],
 \tag{FM26}
\]

which can only decrease the Bernoulli open probability. Iterated
conditioning therefore gives isolation probability at least
\((1-\pi)^{10}\) for every matched pair.

Given the conditioned exterior, the internal edges of the isolated
pairs are independent of one another and of the remaining unexposed
edges. Each pair is a disconnected component of the graph in which
only its own matching edge remains unexposed, so the cluster weights
factor. Its conditional open probability \(q_h\) satisfies

\[
 \frac{\pi}{2-\pi}\le q_h\le\pi,
 \qquad q_h(1-q_h)\ge\frac{\pi(1-\pi)}{2-\pi}.
 \tag{FM27}
\]

Opening that edge changes \(T_h\) by

\[
 J_h=2\tanh(2h)-2\tanh h
     =2\int_h^{2h}\operatorname{sech}^2s\,ds
     \ge2h\operatorname{sech}^2(2).
 \tag{FM28}
\]

The conditional variance of \(T_h\) contains the sum of these
independent isolated-pair contributions. The law of total variance,
followed by averaging the isolation indicators, gives

\[
 \begin{aligned}
 I_N(h)
 &\ge \frac N2(1-\pi)^{10}
       \frac{\pi(1-\pi)}{2-\pi}
       4h^2\operatorname{sech}^4(2)\\
 &=N c_\beta h^2.
 \end{aligned}
 \tag{FM29}
\]

No independence of the isolation events is used. Finally integrate
(FM21) from zero to \(h\), using \(H_N(0)=0\), to get the second
bound in (FM25). \(\square\)

The finite-coupling hypothesis is visible in the constant: it
degenerates both at zero coupling and at the locked-spin limit.
These are bounds for the specified model, not an example drawn from
a larger class of scalar pressures.

## 6. Controlled thermodynamic form

Let \(\varphi_h\) now denote the infinite-volume ordinary-edge
Edwards–Sokal marginal at positive field. At \(h>0\), the Ising
state is unique. The finite-volume pressure derivatives converge on
compact positive-field intervals, as supplied by the Lee–Yang
derivative bounds in
[decimation-susceptibility.md](decimation-susceptibility.md).

For a uniformly chosen finite-volume vertex, sums per volume in
(FM8) and (FM6) become the expectations of the following root-cluster
functions:

\[
 t_h(s)=\tanh(hs),\qquad
 u_h(s)=s\operatorname{sech}^2(hs),\qquad
 v_h(s)=\frac{\log\cosh(hs)}s.
 \tag{FM30}
\]

Extend them at infinity by
\(t_h(\infty)=1\), \(u_h(\infty)=0\), and
\(v_h(\infty)=h\). Each function is bounded and is uniformly
approximable by functions of a finite exploration of the root
cluster. The approximation is uniform for \(h\) in a compact
positive interval: the tails of \(t_h,u_h\) decay exponentially in
cluster size, while \(|v_h(s)-h|\le\log2/s\). Thus local
convergence of the FK states and a vanishing boundary fraction give

\[
 \begin{split}
 M(h)&=\mathbb E_h t_h(S_h),\\
 c_{\mathrm{col}}(h)&=\mathbb E_h u_h(S_h),\\
 d_{\mathrm{FK}}(h)
   &:=\lim_{N\to\infty}H_N(h)/N
     =\mathbb E_h v_h(S_h)-P(h),\\
 \lim_{N\to\infty}I_N(h)/N
   &=\chi(h)-c_{\mathrm{col}}(h)=G(h).
 \end{split}
 \tag{FM31}
\]

Possible infinite ordinary FK clusters are included in these
formulas. Their color at positive field is plus. In particular, no
claim that ordinary clusters remain finite at \(h>0\) is needed.

The finite inequalities immediately yield (FM2), the entropy bounds
in (FM3), the monotonicity of \(d_{\mathrm{FK}}\), and (FM4).
For the integrated Fisher inequality, first pass (FM24), divided by
\(N\), on \([\varepsilon,h]\). The nonnegative integrands obey
\(I_N(s)/N\le\chi_N(s)\le2P_N(s)/s^2\le2/s\), so dominated
convergence is valid away from zero. Then let
\(\varepsilon\downarrow0\):
\(0\le d_{\mathrm{FK}}(\varepsilon)\le P(\varepsilon)\to0\),
and monotone convergence handles the integral. This proves precisely
(FM3). It does not require differentiating an infinite-volume
relative entropy without justification.

At positive field the usual susceptibility sum identity also gives
a spatial version. Put \(t_x=t_h(|C_x|)\). Conditional covariance
in the ordinary-bond coupling gives

\[
 \langle\sigma_0;\sigma_x\rangle_h
 =\mathbb E_h\!\left[
    \mathbf1_{\{0\leftrightarrow x\}}\operatorname{sech}^2(hS_h)
       \right]
     +\operatorname{Cov}_{\varphi_h}(t_0,t_x).
 \tag{FM32}
\]

The first term is assigned value zero on infinite clusters. The
second term is nonnegative by FKG, and summing yields

\[
 G(h)=\sum_{x\in\mathbb Z^3}
               \operatorname{Cov}_{\varphi_h}(t_0,t_x)\ge0.
 \tag{FM33}
\]

All terms are nonnegative, and the sum is bounded by the finite
positive-field susceptibility. Formula (FM31) already defines and
controls \(G\); the spatial identity is an additional interpretation,
not an extra hypothesis used to pass the entropy inequality.

### 6.1 Spatial sources: a uniform quartic FK entropy bound

The same finite-volume proofs work with any nonnegative vertex weights
\(w_x\), replacing each cluster size by its weighted mass
\(m_C=\sum_{x\in C}w_x\). Write

\[
 X=\sum_xw_x\sigma_x,\qquad
 K_w(t)=\log\mathbb E_0 e^{tX},\qquad
 B(\omega)=\sum_Cm_C^2.
 \tag{FM35}
\]

Let \(H_w(t)\) be the relative entropy of the ordinary FK law under
the source \(tw\) with respect to its zero-source law, and let
\(I_w(t)\) be its Fisher information in \(t\). The merger argument
uses only nonnegative cluster masses, so

\[
 \frac12\int_0^t sI_w(s)\,ds
       \le H_w(t)\le K_w(t).
 \tag{FM36}
\]

For the actual infinite-volume zero-field free state, the established
arbitrary-source comparison additionally gives
\(K_w(t)\le\sum_xP(tw_x)\). This invokes spatial model information
that was absent from the locked-cluster pressure example.

There is a sharper small-source estimate:

\[
 \boxed{
 I_w(t)\le t^2\mathbb E_0[X^4e^{t|X|}],\qquad
 H_w(t)\le\frac{t^4}{8}\mathbb E_0[X^4e^{t|X|}],\qquad t\ge0.
 }
 \tag{FM37}
\]

**Proof.** In the weighted version of (FM6) and (FM8),
\(0\le V_t\le t^2B/2\) and \(0\le T_t\le tB\).
Conditional on ordinary bonds, independent cluster signs have
nonnegative means. Expansion of their weighted sum's fourth moment
has nonnegative additional terms compared with independent fair
signs. For fair signs that fourth moment equals
\(3B^2-2\sum_Cm_C^4\ge B^2\). Therefore

\[
 \mathbb E_{\varphi_{tw}}B^2
 \le\mathbb E_{\mu_{tw}}X^4
 =\frac{\mathbb E_0[X^4e^{tX}]}{\mathbb E_0e^{tX}}
 \le\mathbb E_0[X^4e^{t|X|}],
 \tag{FM38}
\]

where the denominator is at least one. It follows that
\(I_w(t)=\operatorname{Var}(T_t)\le t^2\mathbb E_{\varphi_{tw}}B^2\).
Also (FM20) in the weighted setting gives

\[
 0\le H_w'(s)=\operatorname{Cov}(V_s,T_s)
     \le\mathbb E[V_sT_s]
     \le\frac{s^3}{2}\mathbb E_0[X^4e^{s|X|}].
 \tag{FM39}
\]

Integrating from zero to \(t\) proves (FM37). \(\square\)

Finite-support sources pass to the zero-field infinite free state by
the finite-source Edwards–Sokal coupling and bounded convergence;
summable nonnegative sources follow by truncation. For the pressure
normalization, take

\[
 w_x=b(a)f(ax),\qquad b(a)=P^{-1}(a^3),
 \qquad f\ge0\text{ a fixed real Schwartz function}.
 \tag{FM40}
\]

The existing source comparison and pressure ratio bounds imply
\(K_w(t)\le C_f(t+t^2)\), uniformly for \(0<a\le1\). Hence for
every fixed \(t_0\),

\[
 C_{f,t_0}:=\sup_{0<a\le1}
    \mathbb E_0[\Psi_a(f)^4e^{t_0|\Psi_a(f)|}]<\infty.
 \tag{FM41}
\]

For example, the elementary bounds \(x^4\le24e^x\), \(x\ge0\),
and \(e^{u|X|}\le e^{uX}+e^{-uX}\) give the explicit admissible
value \(48\exp\{C_f[(t_0+1)+(t_0+1)^2]\}\). Thus

\[
 \sup_a H_{a,f}(t)\le\frac{C_{f,t_0}}8t^4,
 \qquad \sup_a I_{a,f}(t)\le C_{f,t_0}t^2,
 \qquad 0\le t\le t_0.
 \tag{FM42}
\]

In particular, Pinsker's inequality bounds the total-variation change
of the ordinary FK law by \(\tfrac14\sqrt{C_{f,t_0}}t^2\), uniformly
in the mesh. This is a controlled small-amplitude spatial perturbation
of the actual FK law. It does not identify the geometry at a fixed
nonzero source amplitude or justify freezing the cluster law in the
homogeneous thermodynamic small-field limit.

## 7. Consequence for amplitude research and the remaining obstacle

The susceptibility primitive in
[pressure-amplitude.md](pressure-amplitude.md) has integrand

\[
 \frac{h\chi(h)}{M(h)}-(p-1)
  =r_{\mathrm{col}}(h)+r_{\mathrm{geom}}(h)-(p-1),\qquad
 r_{\mathrm{geom}}=\frac{hG(h)}{M(h)}.
 \tag{FM34}
\]

The cluster-color kernel (FM16) and the geometry covariance (FM33)
are distinct positive quantities. Their sum must be retained when
seeking cancellation against \(p-1\). Neither convergence of the
cluster-size posterior nor control of a frozen cluster mixture pays
the second term automatically.

The previous locked-cluster example has zero bond Fisher information
and zero bond entropy: its ordinary clusters do not change under
the field tilt. Proposition 5.1 excludes that mechanism for the
actual finite-coupling lattice model. Its quantitative lower bound
\(r_{\mathrm{geom}}\ge c_\beta h^3/M(h)\), however, has no force
at the logarithmic amplitude scale. The available bounds do not show
that the full geometry fraction vanishes, converges, or has a
summable error from a limit.

The useful new constraint is the entropy budget (FM3), together with
the exact positive decomposition. A continuation can study the
actual covariance sum (FM33), its entropy production, and the
field-tilted distribution in (FM16) at the same scales. A proof of
fixed amplitude still needs a coupled asymptotic estimate strong
enough to control the signed logarithmic primitive of their sum.
This note proves neither such a primitive nor V3, a full field law,
or Möbius covariance.

## 8. Sources and derivation status

* Federico Camia, Jianping Jiang, and Charles M. Newman,
  *FK–Ising coupling applied to near-critical planar models*,
  [arXiv:1709.00582](https://arxiv.org/abs/1709.00582),
  [published paper](https://doi.org/10.1016/j.spa.2019.02.003),
  Section 3 and Appendix A: ordinary-edge Radon–Nikodym factors and
  conditional cluster colors. Only the general finite-graph coupling
  is used; none of the paper's planar scaling results is imported.
* Marek Biskup, Christian Borgs, Jennifer T. Chayes, and Roman Kotecký,
  *Gibbs states of graphical representations of the Potts model with
  external fields*, J. Math. Phys. 41 (2000), 1170–1210,
  [doi:10.1063/1.533183](https://doi.org/10.1063/1.533183),
  [author technical report](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-99-42.pdf):
  Sections 1–3 give the field-dependent cluster weights and the
  applicable FKG and infinite-volume framework. The ghost-marginal
  argument above specifies the boundary convention actually needed.
* [Pressure amplitude](pressure-amplitude.md): the susceptibility
  primitive and the scope of the earlier locked-cluster obstruction.
* [Decimation susceptibility](decimation-susceptibility.md): the
  positive-field derivative bounds and pressure-derivative passage
  used in Section 6.
* The GHS and pressure scale inequalities are used at their established
  scopes in the session-2 source-growth and this unit's pressure notes.

The variance, entropy/Fisher, finite-energy, and limiting inequalities
are derived in this note. No independent audit or literature novelty
claim is made.
