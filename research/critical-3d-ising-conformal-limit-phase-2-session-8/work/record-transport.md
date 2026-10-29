# Actual-record transport of the boundary response

Date: 2026-10-28 (America/Los_Angeles). Base snapshot:
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`.
The root `AGENTS.md` and this unit's complete `ENTRY.md` were read.
This is forward exploration, with written derivations rather than an
independent mathematical review.

## 1. Result and exact scope

Use the actual finite Ising cube and boundary variables of
[the prior boundary-action note](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md),
BA3--BA5:

\[
 I_m=\{1,\ldots,m-1\}^3,\qquad
 S_m=\{u\notin I_m:u\sim x\text{ for some }x\in I_m\},
 \qquad
 B_u=\beta_c\sum_{\substack{x\in I_m\\x\sim u}}\sigma_x,
\]
\[
 F_m(t;h)=\log\sum_{\sigma_{I_m}}
 \exp\left\{\beta_c\sum_{\substack{x\sim y\\x,y\in I_m}}
       \sigma_x\sigma_y+
       \sum_{x\in I_m}h_x\sigma_x+\sum_{u\in S_m}t_uB_u\right\},
 \qquad H_m(t;h)=D_t^2F_m(t;h),\qquad A_m(t;h)=H_m(t;h)/m.
 \tag{RT1}
\]

Every entry of \(t\) and \(h\) is real. In an actual binary boundary
record, \(t_u\in\{-1,1\}\). The comparison below changes \(t\) while
keeping the pair graph, coupling, cube, and background \(h\) fixed.
All constants are uniform in those real records and backgrounds and
in \(m\ge3\).

There are constants \(C_0,C_1\), independent of \(m,t,h\), such that

\[
 \boxed{
 \left\|\partial_{t_u}A_m(t;h)\right\|_{\rm op}
 \le C_1\frac{\log(2+m)}{\sqrt m}
 \quad(u\in S_m),
 \qquad
 \|A_m(t+q;h)-A_m(t;h)\|_{\rm op}
 \le \min\left\{C_0,\,
       C_1\|q\|_1\frac{\log(2+m)}{\sqrt m}\right\}.
 }
 \tag{RT2}
\]

This is a vanishing, actual-model cost for a bounded number of
boundary-spin changes. For binary records \(\tau,\tau'\) at Hamming
distance \(N\),

\[
 \|A_m(\tau';h)-A_m(\tau;h)\|_{\rm op}
 \le C\min\left\{1,\frac{N\log(2+m)}{\sqrt m}\right\}.
 \tag{RT3}
\]

In particular, any \(N_m=o(\sqrt m/\log m)\) changed boundary sites
give an \(o(1)\) normalized response difference, uniformly over the
starting record, the locations and signs of the changes, and all
real \(h\).

Together with the existing cubic spectral budget, this produces one
bounded-rank response subspace valid on an explicitly growing Hamming
ball of records. It also handles all the positive intermediate
integration stages for every record in that ball. The proof uses
pinning, monotone coupling, and a tail-truncated second moment; it
does not infer a signed Loewner comparison from an entrywise
correlation inequality.

This is local transport through record space. It is not a common
subspace for all \(2^{|S_m|}\) records, a contraction between
different retained laws, a closed critical-coordinate theorem, or
an answer to the complete scaling-limit question.

## 2. Inputs inherited at their stated scope

Write \(G_{I_m,0}(x,z)\) for the finite-graph, zero-field two-point
function with inherited free boundary. The prior note uses

\[
 0\le \operatorname{Cov}_{t,h}(\sigma_x,\sigma_z)
 \le G_{I_m,0}(x,z)\le \frac{C}{1+|x-z|}.
 \tag{RT4}
\]

The first inequality is FKG. The arbitrary-field upper comparison
is Ding--Song--Sun, Corollary 1.3, equation (1.4); zero-field GKS and
the homogeneous critical infrared bound give the last inequality
at the exact scope already adopted in the prior note. The finite
graph, arbitrary signed real field, and pinned-field scopes were
checked in the
[primary paper](https://arxiv.org/html/2107.09243v3), Theorem 1.1 and
Corollary 1.3. Only entrywise conclusions are used.

Consequently, with \(K_m(u,v)=(1+|u-v|)^{-1}\),

\[
 0\le H_m(t;h)_{uv}\le C K_m(u,v),
 \qquad \|H_m(t;h)\|_{\rm op}\le C_0m,
 \qquad \operatorname{tr}A_m(t;h)^3\le C_3.
 \tag{RT5}
\]

The cubic trace result is taken from BA1/BA10, not reproved here.
The same entrywise and operator bounds hold after a single spin
is pinned: remove that spin, include its fixed interactions as real
fields, and use zero-field comparison with the original graph.
Deterministic contributions to \(B\) disappear on centering.

For every real boundary coefficient vector \(v\), every such
unpinned or pinned law \(\lambda\), and every real \(s\),

\[
 \lambda\exp\{s(v\cdot B-\lambda(v\cdot B))\}
 \le \exp\left\{\frac{s^2D_m(v)}2\right\},
 \qquad
 D_m(v)=C\sum_{u,w}|v_u|K_m(u,w)|v_w|
 \le C_0m\|v\|_2^2.
 \tag{RT6}
\]

To see this, the second derivative of the log moment-generating
function is a variance in another real-field Ising measure and is
bounded by \(D_m(v)\); integrate twice. Thus the moment bound is
uniform in the source tilt as well as the original record.
No bound for an arbitrary non-Ising density perturbation is being
asserted.

## 3. A variance modulus from transport and exponential moments

The following elementary lemma is useful because it turns a first
moment coupling estimate into a second moment estimate without
paying the full range of the spin sum.

**Lemma RT-A.** Suppose two real random variables \(X,Y\), with
possibly different means, satisfy the centered sub-Gaussian bounds

\[
 E e^{s(X-EX)},\,E e^{s(Y-EY)}
 \le e^{Vs^2/2}\qquad(s\in\mathbb R)
 \tag{RT7}
\]

and have a coupling with \(E|X-Y|\le M\). For \(M>0,V>0\),

\[
 |\operatorname{Var}X-\operatorname{Var}Y|
 \le C\sqrt V\,M
       \sqrt{\log\left(e+\frac{\sqrt V}{M}\right)}.
 \tag{RT8}
\]

The bound is zero if \(M=0\). Independently, the left side is at most
\(V\), so RT8 can be capped at \(V\).

*Proof.* Center the variables in the given coupling. Since
\(|EX-EY|\le M\), their centered \(L^1\) coupling distance is at most
\(2M\). Set \(f_R(x)=\min\{x^2,R^2\}\); its Lipschitz constant is
\(2R\). The centered exponential-moment bounds imply

\[
 \begin{split}
 |\operatorname{Var}X-\operatorname{Var}Y|
 &\le 4RM+
 E[(X-EX)^2-R^2]_+
 +E[(Y-EY)^2-R^2]_+\\
 &\le 4RM+8V e^{-R^2/(2V)}.
 \end{split}
 \tag{RT9}
\]

The last line follows by integrating the two-sided tail
\(2e^{-r^2/(2V)}\). If \(0<M\le\sqrt V\), choose
\(R=\sqrt{2V\log(e\sqrt V/M)}\). This gives RT8, after changing an
absolute constant. If \(M>\sqrt V\), use the bound by \(V\), which is
stronger than RT8. This proves the lemma.

The centering step is essential. A small transport distance between
uncentered variables with very large means alone does not control
their raw second moments uniformly.

## 4. A uniformly small influence of one pinned spin

Fix \(z\in I_m\). Let \(\lambda^+,\lambda^-\) be the conditional laws
given \(\sigma_z=+1,-1\), with all the other real fields fixed.

First,

\[
 0\le E_{\lambda^+}\sigma_x-E_{\lambda^-}\sigma_x
 \le 2G_{I_m,0}(x,z)
 \le \frac{C}{1+|x-z|}.
 \tag{RT10}
\]

For \(x=z\), interpret the left side as \(2\). Here is a derivation
from RT4 that also records why an arbitrarily large original field
at \(z\) causes no loss. The two conditional laws do not depend on
that field. Change only the field at \(z\) to the unique finite
value for which \(P(\sigma_z=+1)=P(\sigma_z=-1)=1/2\). In the resulting
ordinary real-field measure,

\[
 \operatorname{Cov}(\sigma_x,\sigma_z)
 =\tfrac12(E_{\lambda^+}\sigma_x-E_{\lambda^-}\sigma_x).
\]

Apply RT4. Existence of the balancing field follows directly from
the positive ratio of the two finite conditional partition
functions. Equivalently, RT10 is the one-pinned-vertex consequence
of DSS Theorem 1.1.

There is a monotone coupling \(\sigma^+\ge\sigma^-\) of
\(\lambda^+,\lambda^-\). One finite-volume construction uses common
uniforms in single-spin heat-bath updates. The ferromagnetic
single-spin update is increasing in neighboring spins and in the
field, so order is preserved; the finite chains converge to the
two desired laws. The pinned spin itself is included with values
\(+1,-1\).

Each \(B_u\) is increasing, so for \(Y_v=v\cdot B\), including signed
\(v\),

\[
 \begin{split}
 E|Y_v(\sigma^+)-Y_v(\sigma^-)|
 &\le\sum_u |v_u|
       (E_{\lambda^+}B_u-E_{\lambda^-}B_u)\\
 &\le C\sum_u\frac{|v_u|}{1+|u-z|}
 \le C\|v\|_2
       \left(\sum_{u\in S_m}\frac1{(1+|u-z|)^2}\right)^{1/2}.
 \end{split}
 \tag{RT11}
\]

Bounded boundary incidence and the fact that an interior neighbor
is at distance one from \(u\) are absorbed into \(C\).

The six-face geometry gives, uniformly for \(z\in I_m\),

\[
 \sum_{u\in S_m}(1+|u-z|)^{-2}\le C\log(2+m).
 \tag{RT12}
\]

Indeed, the number of boundary sites in a ball of radius \(r\)
about any \(z\) is at most \(C(1+r)^2\). Each dyadic shell contributes
at most a constant, and there are \(O(\log(2+m))\) shells.
For \(\|v\|_2=1\), RT11 consequently supplies
\(M\le C\sqrt{\log(2+m)}\).

Apply Lemma RT-A to \(Y_v\) in the two pinned laws, with the common
proxy \(V=C_0m\) from RT6. Uniformly in \(z,t,h\) and unit \(v\),

\[
 \boxed{
 \left|\operatorname{Var}_{\lambda^+}Y_v
       -\operatorname{Var}_{\lambda^-}Y_v\right|
 \le C\sqrt m\,\log(2+m),\qquad
 |E_{\lambda^+}Y_v-E_{\lambda^-}Y_v|^2
 \le C\log(2+m).
 }
 \tag{RT13}
\]

This step compares genuine, differently pinned Ising laws. It is
not a source-reconstruction error in one unchanged retained
marginal.

## 5. The third-cumulant identity gives a linear record cost

Let \(p=P_{t,h}(\sigma_z=+1)\), let
\(d=E_{\lambda^+}Y_v-E_{\lambda^-}Y_v\), and let
\(V_\pm=\operatorname{Var}_{\lambda^\pm}Y_v\). Direct conditioning
gives

\[
 \operatorname{Cov}_{t,h}((Y_v-EY_v)^2,\sigma_z)
 =2p(1-p)\{V_+-V_-+(1-2p)d^2\}.
 \tag{RT14}
\]

This is exactly the derivative \(\partial_{h_z}\operatorname{Var}Y_v\).
For completeness, the two conditional expectations of the square
are \(V_++(1-p)^2d^2\) and \(V_-+p^2d^2\); taking their difference
and multiplying by \(2p(1-p)\) proves the identity.

Since \(2p(1-p)\le1/2\), RT13 proves

\[
 |\partial_{h_z}\operatorname{Var}_{t,h}(v\cdot B)|
 \le C\sqrt m\,\log(2+m)\|v\|_2^2.
 \tag{RT15}
\]

It holds uniformly even when \(p\) is very close to zero or one.
In particular no inverse lower bound on \(p(1-p)\) appears.

Each \(t_u\) enters through \(\beta_c\) times at most a bounded
number of fields \(h_z\), \(z\sim u\). Hence

\[
 |v^{\mathsf T}\partial_{t_u}H_m(t;h)v|
 \le C\sqrt m\,\log(2+m)\|v\|_2^2.
\]

The matrix is symmetric, and the operator norm of a symmetric
matrix is the supremum of its absolute quadratic form on unit
vectors. Divide by \(m\) to obtain the first part of RT2.
Integrate along \(t+s q\), \(0\le s\le1\), to get its \(\ell^1\)
bound. Finally, \(0\preceq A_m\preceq C_0I\) from RT5 implies
\(\|A_m(t+q;h)-A_m(t;h)\|_{\rm op}\le C_0\), supplying the cap.
For binary records \(\|\tau'-\tau\|_1=2N\), which proves RT3.

An optional extension, with the same proof, is

\[
 \|A_m(t+q;h+r)-A_m(t;h)\|_{\rm op}
 \le C\min\left\{1,\,
  (\|q\|_1+\|r\|_1)\frac{\log(2+m)}{\sqrt m}\right\}.
 \tag{RT16}
\]

It compares the same finite graph with different real magnetic
fields. It says nothing about changing a bond coupling, so it is
not a thermal-direction estimate.

## 6. One subspace over a growing ball of actual records

Fix an anchor \((t_0,h)\) and a threshold \(\epsilon>0\). Let

\[
 P_0=\boldsymbol1_{(\epsilon,\infty)}(A_m(t_0;h)).
\]

The inherited cubic budget gives

\[
 \operatorname{rank}P_0\le C_3\epsilon^{-3}.
 \tag{RT17}
\]

For every \(t\), put
\(\delta(t)=\|A_m(t;h)-A_m(t_0;h)\|_{\rm op}\). Without a spectral
gap at \(\epsilon\),

\[
 \boxed{
 \|(I-P_0)A_m(t;h)(I-P_0)\|_{\rm op}
 \le\epsilon+\delta(t).
 }
 \tag{RT18}
\]

The proof is simply \(0\preceq(I-P_0)A_m(t_0;h)(I-P_0)
\preceq\epsilon I\) and the operator difference bound.

Thus the *same* \(P_0\) has residual response at most \(2\epsilon m\)
for every real record in

\[
 \|t-t_0\|_1
 \le \frac{\epsilon\sqrt m}{C_1\log(2+m)}.
 \tag{RT19}
\]

For a binary anchor, it suffices that the Hamming distance is at
most \(\epsilon\sqrt m/(2C_1\log(2+m))\). Its rank does not grow with
the number of records in that ball or with \(m\). Every real
background \(h\) has such a ball, with the same constants, although
the anchor projection can depend on \(h\).

This also controls all positive integration stages. For each
target record \(t\), take any deterministic nested sequence of
retained interior spin sets in the original cube. The prior exact
decomposition gives \(H_m(t;h)=\sum_jQ_j(t;h)\) with \(Q_j\succeq0\).
Consequently,

\[
 \left\|\sum_j(I-P_0)Q_j(t;h)(I-P_0)\right\|_{\rm op}
 \le m(\epsilon+\delta(t)).
 \tag{RT20}
\]

There is no factor equal to the number of integration stages.
This uses the *outer* cube normalization \(m\) throughout. It
does not divide individual stages by their own smaller side
lengths.

There is a buffered strong-mode statement as well. If \(v\) is a
unit eigenvector of \(A_m(t;h)\) with eigenvalue
\(\lambda\ge\epsilon+g\), \(g>0\), then

\[
 \|(I-P_0)v\|\le\delta(t)/g.
 \tag{RT21}
\]

To prove it, let \(Q=I-P_0\). The eigenvector equation gives
\((\lambda-QA_m(t_0;h)Q)Qv
 =Q(A_m(t;h)-A_m(t_0;h))v\).
The inverse on \(\operatorname{ran}Q\) has norm at most \(1/g\).
This controls strong modes away from the anchor threshold. It
does not assert continuous eigenvectors through degeneracies.

A gap-free soft response map is also available:

\[
 R_\epsilon(A)=A(A+\epsilon I)^{-1}.
\]
\[
 \|R_\epsilon(A)-R_\epsilon(A')\|_{\rm op}
 \le \epsilon^{-1}\|A-A'\|_{\rm op},\qquad
 \|A-R_\epsilon(A)A R_\epsilon(A)\|_{\rm op}\le2\epsilon,
 \qquad
 \operatorname{tr}R_\epsilon(A)^3\le C_3\epsilon^{-3}.
 \tag{RT22}
\]

The first follows from the resolvent identity, the second from
\(\lambda[1-(\lambda/(\lambda+\epsilon))^2]\le2\epsilon\), and the
last from \(R_\epsilon(\lambda)^3\le\lambda^3/\epsilon^3\).
This map avoids threshold jumps, but it is generally full rank:
the last bound is a Schatten-three budget, not a finite-rank
coordinate representation.

## 7. Boundary source perturbations and the bulk-source distinction

RT2 applies to a real boundary source increment \(q\) without any
binary restriction. If \(|q_u|\le b\,M\), then \(|S_m|\le Cm^2\)
gives

\[
 \|A_m(t+q;h)-A_m(t;h)\|_{\rm op}
 \le C M\,b\,m^{3/2}\log(2+m).
 \tag{RT23}
\]

For example, if the boundary increment is the restriction of a
bounded smooth source with amplitude
\(b=m^{-(3-\Delta)}\), this cost is

\[
 O_M(m^{\Delta-3/2}\log m)=o(1)
 \qquad\text{whenever }\Delta<3/2.
 \tag{RT24}
\]

This includes the exponent interval in the target problem, if
such an exponent and its fixed normalization are later proved.
RT24 is a conditional scaling calculation, not a proof of their
existence. A fixed factor \(1/\beta_c\) used to translate a physical
spin field into a \(t\)-increment changes only the constant.

A source on *all interior spins* is different. The direct RT16
bound for \(|r_x|\le bM\) is

\[
 \|A_m(t;h+r)-A_m(t;h)\|_{\rm op}
 \le C M\,b\,m^{5/2}\log(2+m).
 \tag{RT25}
\]

At the same proposed amplitude it is
\(O_M(m^{\Delta-1/2}\log m)\), which does not tend to zero for the
target \(\Delta>1/2\). The boundedness cap in RT16 then gives only
an \(O(1)\) bound. The boundary-source conclusion must therefore
not be upgraded to the full smooth bulk-source response.
No estimate here closes the magnetic, thermal, and normalization
directions required by O1.

## 8. What remains after this record-space estimate

The new result pays a specific part of the first roadmap target:
actual strong quadratic response directions can be reused through
a growing Hamming ball with an explicit vanishing local transport
cost, all records and real backgrounds allowed. The comparison
between two pinned laws is an actual-model input to that result.

The available cumulative budget is still restrictive. A path
that changes \(N\) binary spins has the bound
\(CN\log m/\sqrt m\), capped at a constant. A generic comparison
between two complete boundary records changes \(O(m^2)\) spins,
far outside the small-cost regime. A vanishing cost per edge of
the record hypercube does not bound its total diameter in response
space and does not prevent a strong mode from rotating
substantially over a long path.

A useful next estimate would show that the record comparisons
actually needed by the retained marginal stay within RT19,
or would bound their *average* response displacement by a
quantity that is summable through scales. That needs information
about the actual retained law or the path of record laws. RT2
alone supplies neither. The full strong finite-range interaction
also remains; no strict transverse response contraction follows
from regularity of its Hessian.

In particular, this note establishes no \(\rho<1\) in O1, no
entry into a proposed attracting neighborhood, no full-sequence
limit, no non-Gaussian lower bound, and no conformal covariance.
There is no counterexample here to the original fixed-model
conjecture.

## 9. Local bond scores with the boundary observables frozen

The pinning argument also pays a *local* thermal tangent. Its precise
parameter convention matters. Keep

\[
 B_u=\beta_c\sum_{\substack{x\in I_m\\x\sim u}}\sigma_x
\]

fixed, and replace the internal pair interaction in RT1 by

\[
 \sum_{e=\{x,y\}\in E(I_m)}J_e\sigma_x\sigma_y,
 \qquad 0\le J_e\le\beta_c.
 \tag{RT26}
\]

The real \(t,h\), the graph, and the observable \(B\) are held fixed
when a bond parameter changes. Denote the resulting boundary Hessian
by \(H_m^J(t;h)\) and write \(A_m^J=H_m^J/m\).

All of RT4--RT6 and the single-pin estimates remain uniform in this
coupling cube. Indeed DSS first compares to the zero-field model
with the same \(J\); zero-field GKS then compares that model to the
homogeneous \(\beta_c\) model. Pinning removes vertices and converts
their interactions to real fields. This does not change the
applicability of that comparison or the common boundary
sub-Gaussian proxy.

For every internal nearest-neighbor bond \(e=\{z,w\}\),

\[
 \boxed{
 \|\partial_{J_e}A_m^J(t;h)\|_{\rm op}
 \le C\frac{\log(2+m)}{\sqrt m}.
 }
 \tag{RT27}
\]

This derivative estimate is uniform in all real \(t,h\) and
\(J\in[0,\beta_c]^{E(I_m)}\), with the observable convention just
specified. Finite-volume differentiability holds at the endpoints
as well; the bound is evaluated there, while the comparison paths
below stay in the indicated coupling cube.

### 9.1 Four endpoint-conditioned laws and their exact weights

For \(\alpha=(a,b)\in\{-1,1\}^2\), let \(\lambda^\alpha\) be the
conditional law with \(\sigma_z=a,\sigma_w=b\), including those fixed
values in \(B\). Define

\[
 W_{ab}=
 \sum_{\substack{\sigma:\,\sigma_z=a\\\sigma_w=b}}
 \exp\left\{\sum_{e'\ne e}J_{e'}\sigma_{x(e')}\sigma_{y(e')}
          +\sum_xh_x\sigma_x+\sum_ut_uB_u\right\}.
\]
\[
 p_{ab}
 =\frac{e^{J_eab}W_{ab}}
        {\sum_{c,d=\pm1}e^{J_ecd}W_{cd}}.
 \tag{RT28}
\]

Every \(W_{ab}>0\) for finite real fields. Both \(W_{ab}\) and
\(\lambda^{ab}\) are independent of \(J_e\); the endpoint bond
contributes only the scalar \(J_eab\) once its two spins are fixed.
The exact weight derivative is

\[
 \partial_{J_e}p_{ab}
 =p_{ab}\left(ab-\sum_{c,d}p_{cd}cd\right).
 \tag{RT29}
\]

Any two of the four conditional laws can be connected by changing
at most two pinned endpoints, one at a time. During one such
change the other endpoint remains fixed. Apply the proof of
RT10--RT12 to the graph with that other endpoint removed: the
fixed endpoint only changes ordinary real fields, and its
deterministic contribution to \(B\) is harmless.

Therefore, for \(Y=v\cdot B\) with \(\|v\|_2=1\), every pair
\(\alpha,\gamma\) satisfies

\[
 W_1(\mathcal L_{\lambda^\alpha}(Y),
     \mathcal L_{\lambda^\gamma}(Y))
 \le C\sqrt{\log(2+m)}.
 \tag{RT30}
\]

A direct monotone coupling is used for each one-endpoint change;
the two-change bound uses the triangle inequality for \(W_1\).
This does not require an order between the diagonally opposed
records \(+-\) and \(-+\).

Let \(\mu_\alpha=E_{\lambda^\alpha}Y\) and
\(V_\alpha=\operatorname{Var}_{\lambda^\alpha}Y\). Lemma RT-A and
the common \(C_0m\) proxy give

\[
 \max_{\alpha,\gamma}|\mu_\alpha-\mu_\gamma|
 \le C\sqrt{\log(2+m)},\qquad
 \max_{\alpha,\gamma}|V_\alpha-V_\gamma|
 \le C\sqrt m\,\log(2+m).
 \tag{RT31}
\]

These bounds remain uniform in all the unpinned real fields,
all endpoint fields before conditioning, and all allowed pair
couplings.

### 9.2 The bond-score identity

Let \(\mu=\sum_\alpha p_\alpha\mu_\alpha=EY\), and put

\[
 q_\alpha=E_{\lambda^\alpha}(Y-\mu)^2
         =V_\alpha+(\mu_\alpha-\mu)^2.
\]

Since \(\mu\) lies between the largest and smallest
\(\mu_\alpha\), RT31 implies

\[
 \operatorname{osc}_\alpha q_\alpha
 :=\max_\alpha q_\alpha-\min_\alpha q_\alpha
 \le C\sqrt m\,\log(2+m).
 \tag{RT32}
\]

The square-of-mean contribution is only \(C\log(2+m)\).
For the original unconditioned law, differentiation gives exactly

\[
 \begin{split}
 \partial_{J_e}\operatorname{Var}Y
 &=\operatorname{Cov}((Y-EY)^2,\sigma_z\sigma_w)\\
 &=\operatorname{Cov}_{p}(q_{ab},ab)\\
 &=2p_{\rm even}p_{\rm odd}
   \left(E_p[q\mid ab=1]-E_p[q\mid ab=-1]\right),
 \end{split}
 \tag{RT33}
\]

where \(p_{\rm even}=p_{++}+p_{--}\) and
\(p_{\rm odd}=p_{+-}+p_{-+}\). The equality can also be obtained
from RT29; the derivative of the centering mean cancels because
\(E(Y-EY)=0\).

The two conditional averages in the last line lie in the range
of the four \(q_\alpha\), and
\(2p_{\rm even}p_{\rm odd}\le1/2\). Thus the absolute value of RT33
is at most half of RT32. Scaling from unit \(v\) to general \(v\)
and taking the symmetric quadratic-form norm proves RT27.
No sign is asserted for the bond derivative.

### 9.3 What bond paths and global temperature cost

For two arrays \(J,J'\) in the coupling cube, integrate along
their straight segment. With \(t,h,B\) fixed,

\[
 \|A_m^{J'}(t;h)-A_m^J(t;h)\|_{\rm op}
 \le C\min\left\{1,\,
      \|J'-J\|_1\frac{\log(2+m)}{\sqrt m}\right\}.
 \tag{RT34}
\]

Thus \(N\) changed bonds of bounded strength have the same
\(CN\log m/\sqrt m\) transport budget. It can be combined with
RT2 and RT16 for paths that also change real boundary or magnetic
fields. The common-subspace consequences RT17--RT21 then hold
with the sum of these explicit costs.

For a *uniform internal coupling* \(J_e=\beta\), the number of
bonds is \(O(m^3)\). If \(\beta,\beta'\le\beta_c\), the bound for
the frozen observables and fixed boundary amplitudes is only

\[
 \|A_m^{\beta'}(t;h)-A_m^\beta(t;h)\|_{\rm op}
 \le C\min\left\{1,\,
   |\beta'-\beta|\,m^{5/2}\log(2+m)\right\}.
 \tag{RT35}
\]

A vanishing cost is therefore certified by
\(|\beta'-\beta|=o(m^{-5/2}/\log m)\). This is a sufficient window
for this estimate, not a claim about the physical thermal
scaling exponent or the true largest stability window.

The actual conditional block action at temperature \(\beta\)
also has boundary coupling \(\beta\), rather than \(\beta_c\).
Let \(S_u=B_u/\beta_c\), and define its *physical* boundary
Hessian by

\[
 H^{\rm phys}_{m,\beta}(t;h)
 =D_t^2\log\sum_\sigma
  \exp\left\{\beta\sum_{e\in E(I_m)}\sigma_x\sigma_y
       +\sum_xh_x\sigma_x+\beta\sum_ut_uS_u\right\}.
\]

The exact conversion to the frozen convention is

\[
 A^{\rm phys}_{m,\beta}(t;h)
 =(\beta/\beta_c)^2
  A_m^{J_e\equiv\beta}((\beta/\beta_c)t;h).
 \tag{RT36}
\]

In particular, near \(\beta_c\), but with both temperatures at
most \(\beta_c\), RT2 and RT35 imply

\[
 \begin{split}
 \|A^{\rm phys}_{m,\beta'}(t;h)
       -A^{\rm phys}_{m,\beta}(t;h)\|_{\rm op}
 \le C|\beta'-\beta|\left[
  1+m^{5/2}\log(2+m)
   +\|t\|_1\frac{\log(2+m)}{\sqrt m}\right].
 \end{split}
 \tag{RT37}
\]

The first term accounts for the varying quadratic prefactor in
RT36, equivalently the \((2/\beta)A^{\rm phys}\) derivative term.
The last accounts for the changing boundary fields
\((\beta/\beta_c)t\). For an actual binary record,
\(\|t\|_1=|S_m|\le Cm^2\), so that last term is
\(O(|\beta'-\beta|m^{3/2}\log m)\), subleading to the bulk term.
It is also uniform for uniformly bounded real records.
There is **no** uniform physical-temperature derivative claim
over arbitrary unbounded real \(t\): RT37 displays its dependence.

Thus RT27 pays a local bond-score tangent and RT34 pays sparse
bond changes. Neither gives a scale-consistent global thermal
coordinate, a critical thermal exponent, or a strict transverse
contraction. The all-field uniformity belongs to the frozen
observable convention in RT26--RT35, and must not be silently
transferred to physical-temperature differentiation with
unbounded boundary amplitudes.


### 9.4 Arbitrary weights on a small set of spins

There is a nonlinear consequence that does not require the density
ratio of the two laws to be bounded or close to one. Fix one
ferromagnetic pair model with \(J_e\in[0,\beta_c]\), arbitrary
real \(t,h\), and the frozen observables \(B\) of RT26. Let
\(T\subset I_m\), \(k=|T|\), and let \(W,W'\) be nonnegative
functions of \(\sigma_T\), neither identically zero. Define

\[
 d\mu_W=\frac{W(\sigma_T)}{\mu(W(\sigma_T))}\,d\mu,
 \qquad
 H_W=\operatorname{Cov}_{\mu_W}(B),\qquad A_W=H_W/m.
 \tag{RT38}
\]

The weights are otherwise arbitrary, and can vanish, so hard
constraints on the spins in \(T\) are included. Because the
original finite real-field law has full support, the two
normalizing denominators are positive. No FKG property or
ferromagnetic pair representation is assumed for \(\mu_W\).

Uniformly in these weights,

\[
 \boxed{
 \|A_W-A_{W'}\|_{\rm op}
 \le C\left[
   \frac{k\log(2+m)}{\sqrt m}
  +\frac{k^2\log(2+m)}{m}\right].
 }
 \tag{RT39}
\]

For \(k=0\) the two laws coincide and the right side is zero.
The proof for \(k\ge1\) is as follows.

For each \(\eta\in\{-1,1\}^T\), let
\(\lambda^\eta=\mu(\,\cdot\mid\sigma_T=\eta)\). Every \(\lambda^\eta\)
is an ordinary pinned Ising law, independent of \(W,W'\).
Two such records can be connected by at most \(k\) single-spin
changes. During one change, keep every other spin in \(T\)
fixed and apply the single-pinning proof on the graph with
those other vertices removed. Uniformity in their resulting
signed fields is exactly the scope of RT10--RT13.

The triangle inequality in \(W_1\), including the deterministic
values of pinned coordinates in \(B\), therefore gives, for any
unit \(v\),

\[
 \max_{\eta,\xi}
 W_1(\mathcal L_{\lambda^\eta}(v\cdot B),
     \mathcal L_{\lambda^\xi}(v\cdot B))
 \le Ck\sqrt{\log(2+m)}.
 \tag{RT40}
\]

The conditional laws all retain the proxy \(C_0m\) in RT6.
Lemma RT-A, or its cap by \(C_0m\) if the transport bound is
large, yields

\[
 \operatorname{osc}_{\eta}
   E_{\lambda^\eta}(v\cdot B)
 \le Ck\sqrt{\log(2+m)},\qquad
 \operatorname{osc}_{\eta}
   \operatorname{Var}_{\lambda^\eta}(v\cdot B)
 \le Ck\sqrt m\,\log(2+m).
 \tag{RT41}
\]

For the second inequality, when
\(k\sqrt{\log(2+m)}\le c\sqrt m\), insert the upper bound in
RT40 into RT8 and use
\(\log(e+\sqrt m/(k\sqrt{\log(2+m)}))\le C\log(2+m)\);
the modulus in RT8 is increasing in its transport bound.
When that condition fails, the variance cap \(C_0m\) is
already at most \(Ck\sqrt m\log(2+m)\).

The two tilted laws merely use different weights on this same
family of conditional laws:

\[
 \mu_W=\sum_\eta p_\eta\lambda^\eta,\qquad
 p_\eta=
 \frac{W(\eta)\mu(\sigma_T=\eta)}
      {\sum_\xi W(\xi)\mu(\sigma_T=\xi)},
 \tag{RT42}
\]

and likewise with \(p'\) for \(W'\). For \(Y=v\cdot B\), write
\(\mu_\eta=E_{\lambda^\eta}Y\) and
\(V_\eta=\operatorname{Var}_{\lambda^\eta}Y\). The exact mixture
variance identity is

\[
 \operatorname{Var}_{\mu_W}Y
 =\sum_\eta p_\eta V_\eta+
       \operatorname{Var}_{p}(\mu_\eta).
\]

The difference of the first terms for \(p,p'\) is bounded by
\(\operatorname{osc}V_\eta\). Each of the two last terms lies
between zero and
\((\operatorname{osc}\mu_\eta)^2/4\); this elementary range
variance bound follows by centering at the midpoint of the
interval containing all \(\mu_\eta\). Their difference is
therefore at most the same upper bound. Insert RT41, divide
by \(m\), and take the supremum over unit \(v\) to prove RT39.

This proves an arbitrary-amplitude, small-support perturbation
bound, including a highly concentrated or hard conditioning
weight. It does not transfer the original pair-model
inequalities to the whole reweighted law. The argument works
because conditioning on the *entire support \(T\)* removes
the new weight and restores the original pinned pair model.

For example, changing one bond to any finite strength is a
weight \(W=e^{r\sigma_z\sigma_w}\) on two spins; RT39 gives a
cost \(C\log m/\sqrt m\) independent of \(r\). Changing one
magnetic field by any real amount is the same consequence
with a one-spin weight. These statements are comparisons
with a base model whose other pair couplings lie at most
at \(\beta_c\); they do not justify a dense collection of
uncontrolled interactions.

There is also a sharper consequence for actual boundary
records. If \(q\) is supported on \(N\) boundary sites, then

\[
 e^{q\cdot B}
\]

depends on at most \(C N\) neighboring interior spins.
One application of RT39 supplies the nonlinear bound with
\(k\le C N\), independent of the amplitudes of \(q\). For
this *linear boundary-field perturbation*, change its \(N\)
coordinates one at a time. Each intermediate measure is
again the same ferromagnetic pair model with ordinary
real fields, so the one-coordinate bound can be applied
uniformly at every step. This removes the quadratic term:

\[
 \boxed{
 \|A_m(t+q;h)-A_m(t;h)\|_{\rm op}
 \le C\min\left\{1,\,
   \|q\|_1\frac{\log(2+m)}{\sqrt m},\,
   N\frac{\log(2+m)}{\sqrt m}\right\}.
 }
 \tag{RT43}
\]

The middle bound preserves the infinitesimal source estimate
RT2; the last is independent of the sizes of the changed
record entries. No such sequential factorization is asserted
for an arbitrary multispin \(W\); RT39 is its proved bound.

In particular, arbitrary weights on
\(k=o(\sqrt m/\log m)\) spins have a vanishing normalized
boundary-covariance effect. A typical change involving
\(O(m^2)\) boundary spins, or a weight on all \(O(m^3)\)
interior spins, lies far outside this range. Neither RT39
nor RT43 estimates the distance between the complete
retained laws or proves their full generating-functional
contraction. The common anchored response subspace follows
at any pair of endpoints for which the displayed operator
cost is small, by RT18, without upgrading that quadratic
statement to a full-law conclusion.


## Provenance

- The model, entrywise critical boundary envelope, cubic spectral
  budget, and positive decomposition through nested integrations
  are inherited from
  [session 2, boundary action](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-action.md),
  at the base snapshot named above.
- Ding--Song--Sun,
  [*A New Correlation Inequality for Ising models with external fields*](https://arxiv.org/html/2107.09243v3),
  Theorem 1.1 and Corollary 1.3/(1.4), provide arbitrary-field
  entrywise comparison and its pinned-field scope.
- Lemma RT-A, the pinning-to-operator-derivative deduction,
  RT2--RT3, the common-record-ball subspace, its buffered and
  soft variants, the local bond-score bound, and the arbitrary
  small-support reweighting bounds RT39/RT43 are derived in this
  note. Their proof status is written exploratory derivation,
  not independent review.

