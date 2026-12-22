# Collective defect transport, its pinned interpretation, and the cost of raw-spin block anchors

Date: 2026-10-29. Session 10, second constructive round.
Starting cache snapshot: `b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`.
The later session-3 input below was read at
`39a4810d2c907ef780a912477bb43278d53adcad`.

This note develops consequences of an **inherited** Phase-1 transport
theorem. It does not claim that theorem as a new result. The new deductions
are a transport of the full source on all four legs, an exact accounting of
the pinned regression terms, and a proved ceiling for reducing a growing
block to a bounded number of raw spins. A final section isolates the cubic
term at a three-terminal separator. These are exploratory derivations, not
an independent audit or a proof of the original conformal-limit problem.

## 1. The inherited theorem resolves the earlier one-leg question

The actual source is Phase 1, unit 3.3.3,
[exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md),
Theorem 1 and its Section 7. The whole source was read for this round.

On a finite zero-field Ising graph with nonnegative pair couplings, let
`P=(p_1,...,p_k)` be any odd occurrence list. Repeated physical sites,
including repetitions of the roots, are allowed. Put

\[
D(x;P)=\sum_{j=1}^kG_{x p_j}
 \left\langle\sigma_{P\setminus j}\right\rangle
 -\left\langle\sigma_x\sigma_P\right\rangle .
\]

The inherited theorem states

\[
D(u;P)\ge G_{uw}D(w;P).
\tag{CT1}
\]

Its three-port specialization is exactly

\[
D(i,j,k,l):=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
\qquad
D(i,j,k,l)\ge G_{ia}D(a,j,k,l).
\tag{CT2}
\]

This is the complete fourth-cumulant defect, not only a product covariance.
The source explicitly passes fixed occurrence lists through free-box
exhaustion to the original critical free state on `Z^3`. Zero couplings and
disconnected finite graphs are covered there by continuity.

The earlier session-10 direct three-current switching attempt did not
establish CT2. That remains a historical unsuccessful derivation, **not a
current mathematical gap**. The inherited proof uses target-pair source
ordering, a deleted-component comparison, and an augmented-current
root-multiplicity identity. Nothing in the arguments below depends on
repairing the old attempted switch.

## 2. Nonnegative sources and a correlation-weighted transport

Work first on a finite graph. All following statements extend to the
critical free state by fixed-source free-box exhaustion. Nonnegative
summable sources follow by truncation; their random variables are bounded
by their total source mass.

For a nonnegative source `w`, write

\[
X_w=\sum_iw_i\sigma_i,\qquad
c_i(w)=\langle\sigma_iX_w\rangle,\qquad
v(w)=\langle X_w^2\rangle,
\qquad
\mathsf D(w)=-\kappa_4(X_w).
\tag{CT3}
\]

Let `T=(T_{ia})` be any nonnegative row-subprobability kernel:

\[
T_{ia}\ge0,\qquad \sum_aT_{ia}\le1.
\]

Define a new source on the **same original spin system** by

\[
\boxed{q_a=\sum_iw_iT_{ia}G_{ia}.}
\tag{CT4}
\]

The source `q` is not the magnetization of a newly postulated quotient
Ising model. Its spins have their actual original marginal law. Also
`sum q <= sum w`, so the summable-source extension is harmless.

### Theorem 2.1: all four legs can be transported

For every such kernel,

\[
\boxed{\mathsf D(w)\ge\mathsf D(q)\ge0.}
\tag{CT5}
\]

**Proof.** The zero-field fourth-defect kernel is nonnegative. For fixed
`i,j,k,l`, CT2 and the row sum condition give

\[
\sum_aT_{ia}G_{ia}D(a,j,k,l)
\le\left(\sum_aT_{ia}\right)D(i,j,k,l)
\le D(i,j,k,l).
\tag{CT6}
\]

This is why arbitrary summation of the one-leg inequalities without a
row-subprobability factor would be invalid. Multiply CT6 by
`w_i w_j w_k w_l` and sum. This replaces the first source by `q`.
By symmetry, repeat on each of the other three legs. Every intermediate
coefficient is nonnegative. Repetitions of the transported marks cause no
exception, because CT1 permits occurrence lists with repeated sites.
The resulting inequality is CT5. Nonnegativity of its last term follows
from the nonnegative fourth-defect kernel. \(\square\)

### Theorem 2.2: the transported source loses no covariance control

The same transport satisfies

\[
\boxed{
c_i(q)\le c_i(w)\quad\hbox{for every }i,
\qquad
v(q)\le\langle X_qX_w\rangle\le v(w).
}
\tag{CT7}
\]

**Proof.** GKS applied to the two monomials `sigma_j sigma_a` and
`sigma_a sigma_i` gives the correlation triangle inequality

\[
G_{ja}G_{ai}\le G_{ji}.
\tag{CT8}
\]

Consequently

\[
\begin{aligned}
c_i(q)
&=\sum_jw_j\sum_aT_{ja}G_{ja}G_{ai}\\
&\le\sum_jw_jG_{ji}\sum_aT_{ja}
\le c_i(w).
\end{aligned}
\]

Multiplying by `w_i` proves the last inequality in CT7. Multiplying
instead by `q_i` proves its first variance comparison, using the symmetry
of the covariance. \(\square\)

No pointwise comparison `q_i<=w_i` is asserted or needed. The conclusion
also does not extend by this proof to arbitrary signed sources.

## 3. Exact pinned transport, including the paid regression error

For any nonnegative source, the session-2 pinned decomposition is

\[
\begin{aligned}
\mathcal K(w)&=\sum_iw_i[-\kappa_3(X_w\mid\sigma_i=+)]\ge0,\\
\mathcal R(w)&=2\sum_iw_ic_i(w)^3\ge0,\\
\mathsf D(w)&=\mathcal K(w)+\mathcal R(w).
\end{aligned}
\tag{CT9}
\]

This is exact, including repeated labels. Ordinary GHS in the actual
plus-pinned, nonnegative-field model supplies the first sign.
Combining CT5 and CT9 gives

\[
\boxed{
\mathcal K(w)\ge
\mathcal K(q)+\mathcal R(q)-\mathcal R(w)
\ge\mathcal K(q)-\mathcal R(w).
}
\tag{CT10}
\]

Thus a collective lower certificate for the transported source transfers
to the original pinned budget with an explicit error already identified
in the existing theory. The right side is not obtained by assuming a
false pointwise transport of the pinned kernel itself.

There is also a version that changes only the pin weights. Define

\[
\begin{aligned}
\mathsf C_T(w)
 &=\sum_aq_a[-\kappa_4(\sigma_a,X_w,X_w,X_w)],\\
\mathcal K(q;w)
 &=\sum_aq_a[-\kappa_3(X_w\mid\sigma_a=+)],\\
\mathcal R(q;w)&=2\sum_aq_ac_a(w)^3.
\end{aligned}
\tag{CT11}
\]

The source in these cumulants remains `X_w`.
Transporting the first leg, and then the remaining three, proves

\[
\mathsf D(w)\ge\mathsf C_T(w)\ge\mathsf D(q),
\qquad
\mathsf C_T(w)=\mathcal K(q;w)+\mathcal R(q;w).
\tag{CT12}
\]

In particular,

\[
\mathcal K(w)\ge
\mathcal K(q;w)+\mathcal R(q;w)-\mathcal R(w).
\tag{CT13}
\]

These formulas keep both the benefit and the cost of changing the pin
weights. They do not discard an unsigned regression difference.

## 4. The latest relative pin estimate makes this accounting uniform

This section uses, rather than re-proves, the new session-3 theorem in
[pin-evolution.md](https://github.com/TheorySwampland/ising-model-cache/blob/39a4810d2c907ef780a912477bb43278d53adcad/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md),
PE4 and PE10--PE13. Its setting is the original critical free state and a
fixed nonzero nonnegative smooth compact profile `f`, with actual variance
normalization

\[
w_i=V_R^{-1/2}f(i/R),\qquad v(w)=1.
\]

Put `S_R={i:w_i>0}` and

\[
W_R=\sum_iw_i,\qquad M_R=\max_{i\in S_R}c_i(w),\qquad
\eta_R=m_c(W_R\|w\|_\infty).
\]

The cited result proves, on all sufficiently large scales,

\[
\mathsf D(w)\ge\frac{3}{8W_R^2\eta_R^2},\qquad
M_RW_R\le A_f,\qquad \eta_R\longrightarrow0.
\tag{CT14}
\]

It uses critical magnetization continuity, not a magnetic critical
exponent. Define

\[
\epsilon_R=\frac{16}{3}(M_RW_R)^2\eta_R^2\longrightarrow0.
\tag{CT15}
\]

Suppose the targets of `T` lie in `S_R`. Uniformly over every such kernel,
CT7 gives

\[
\begin{aligned}
\mathcal R(q)
&\le2M_R^2v(q)\le2M_R^2,\\
\mathcal R(q;w)
&\le2M_R^2\langle X_qX_w\rangle\le2M_R^2,\\
\mathcal R(w)&\le2M_R^2.
\end{aligned}
\]

Hence

\[
\boxed{
\max\{\mathcal R(w),\mathcal R(q),\mathcal R(q;w)\}
\le\epsilon_R\mathsf D(w).
}
\tag{CT16}
\]

This uniform conclusion for transported and mixed sources is a deduction
from CT7 and the inherited PE theorem. It does not require the transported
source itself to be a fixed smooth profile.

For example, if a transport retains a fixed fraction of the complete
defect,

\[
\mathsf D(q)\ge\theta\mathsf D(w),\qquad\theta>0,
\tag{CT17}
\]

then

\[
\begin{aligned}
\mathcal K(q)&\ge(\theta-\epsilon_R)\mathsf D(w),\\
\mathcal K(q;w)&\ge(\theta-\epsilon_R)\mathsf D(w),\\
\frac{\mathcal K(q)}{\mathsf D(q)}
&\ge1-\frac{\epsilon_R}{\theta}.
\end{aligned}
\tag{CT18}
\]

The same lower ratio holds for the mixed pinned budget relative to
`C_T(w)`, since `C_T(w)>=D(q)`. The remaining transport condition is thus
retention of complete defect; it is not an additional pin-specific sign
problem. CT17 is a sufficient condition, not a condition established here.

All quantities `D`, `K`, and `R` in this section have degree four in the
source. Rescaling both `w` and `q` by the same positive constant preserves
every ratio and CT16. Therefore this relative conclusion also applies to
the pressure normalization of the same fixed profile. It does not identify
the two normalizations or assume that their variances are bounded below.

## 5. A growing block cannot be compressed to one raw spin by this map

The next upper bound concerns the **transported certificate**, not the
original defect.

Take the actual critical free state on `Z^3` and

\[
w_i=b_R\psi(i/R),\qquad
0\le\psi\in C_c^\infty(\mathbb R^3),\quad\psi\ne0.
\tag{CT19}
\]

For `1<=L<=R`, let `ell=floor L` and partition the lattice into disjoint
cubes of side `ell`. Every cube meeting the source is assigned one anchor
`a_B` inside that cube. Choose `T_{i,a_B}=1` for `i in B` and all its other
entries zero. Thus

\[
q_{a_B}=\sum_{i\in B}w_iG_{i a_B}.
\tag{CT20}
\]

An anchor can always be chosen among the nonzero source sites in its
cube, if the relative conclusion in Section 4 is wanted.

Write

\[
\chi_s=\sum_{\|z\|_\infty\le s}G(0,z).
\]

The existing critical two-point estimate is
`chi_s<=C(s+1)^2`. Every cube has diameter at most `ell` in the sup norm,
so translation invariance and positivity give

\[
q_{a_B}\le b_R\|\psi\|_\infty\chi_\ell.
\]

Because the fixed profile has bounded support, the number of occupied
cubes is at most `C_psi(R/ell)^3`. This includes the cubes meeting the
boundary of the support. Using `ell>=L/2` gives

\[
\boxed{
\sum_aq_a\le
C_\psi b_RR^3\frac{\chi_\ell}{\ell^3}
\le C_\psi\frac{b_RR^3}{L}.
}
\tag{CT21}
\]

### 5.1. Direct pressure-normalized ceiling

Now let `b_R=P^{-1}(R^{-3})`. Use the existing session-2 actual-model
source bounds CN12--CN16:

\[
\sup_Rv(w)<\infty,\qquad
\sup_i c_i(w)\le C_\psi\frac{P(b_R)}{b_R}
=C_\psi\frac{R^{-3}}{b_R}.
\tag{CT22}
\]

Combining CT7, CT21 and CT22 proves

\[
v(q)\le\sum_aq_ac_a(w)\le\frac{C_\psi}{L}.
\tag{CT23}
\]

For any centered random variable, `E X^4 >= (E X^2)^2`.
Together with the nonnegative Ising fourth defect, this gives
`0<=D(q)<=2v(q)^2`. Therefore

\[
\boxed{
0\le\mathsf D(q)\le\frac{C_\psi}{L^2}.
}
\tag{CT24}
\]

This is a proved ceiling, with no assertion that the power is optimal.
It holds for every `1<=L<=R`, including noninteger scales by the displayed
rounding. In particular, any `L_R->infinity` makes this all-four-leg
certificate vanish.

The one-leg mixed certificate has the related ceiling

\[
0\le\mathsf C_T(w)\le\frac{C_\psi v(w)}{L}.
\tag{CT25}
\]

Indeed GKS implies, term by term,
`<sigma_i sigma_j sigma_k sigma_l> >= G_ij G_kl`.
Consequently
`-kappa_4(sigma_i,X_w,X_w,X_w)<=2c_i(w)v(w)`.
Use this in CT11 and then CT21--CT22.

The absolute regression error in CT10 also tends to zero:

\[
\mathcal R(w)\le2v(w)\bigl(\sup_i c_i(w)\bigr)^2\longrightarrow0.
\tag{CT26}
\]

Here the final step is `P(b)/b -> m_c(0+)=0`, with `b_R->0`.
It is a consequence of critical magnetization continuity and the cited
pressure/source bound. No unproved power-law rate for `b_R` is used.

### 5.2. A normalization-independent form

If anchors are chosen in the original source support, the fixed-profile
estimates recorded in session-3 PE4 give, for any positive amplitude `b_R`,

\[
\max_{w_i>0}c_i(w)\le C_\psi b_R\chi_R,
\qquad
v(w)\ge c_\psi b_R^2R^3\chi_R.
\tag{CT27}
\]

The profile comparisons are homogeneous in the amplitude, so their
variance-normalized statement supplies exactly CT27. The sharper first
bound in CT21 and CT7 then yield

\[
\boxed{
\frac{v(q)}{v(w)}
\le C_\psi\frac{\chi_\ell}{\ell^3}
\le\frac{C_\psi}{L},
\qquad
\frac{\mathsf D(q)}{v(w)^2}\le\frac{C_\psi}{L^2}.
}
\tag{CT28}
\]

Thus the same loss occurs in actual variance normalization. This argument
does not require pressure normalization, a susceptibility exponent, or a
subsequence of regular scales.

Renormalizing the transported source after the loss does not remove it
from the transport inequality. If `v(q)>0` and
`q_hat=q/sqrt(v(q))`, then the certified lower bound is

\[
\mathsf D(w)\ge v(q)^2\mathsf D(\widehat q),
\qquad 0\le\mathsf D(\widehat q)\le2.
\tag{CT29}
\]

A uniformly positive Binder certificate for the renormalized anchor
source would still be multiplied by the small factor `v(q)^2`.

### 5.3. Repeated scalar compression and a terminal-count gate

Repeated applications with fixed block factors do not evade CT24 or
CT28 if the final representation has one raw-spin anchor for each growing
original block. Along a chain of intermediate anchors, CT8 gives

\[
G_{i a_1}G_{a_1 a_2}\cdots G_{a_{m-1}a_m}\le G_{i a_m}.
\tag{CT30}
\]

The final coefficient at `a_B` is therefore no larger than the direct
coefficient CT20, provided its original preimage is `B`. This also holds
for mixtures of such chains with total path probability at most one.
Nonnegative covariance and defect kernels preserve the resulting
coefficientwise upper bound. The direct anchor ceiling hence bounds these
iterated certificates too.

More generally, allow at most `m_L` raw-spin terminals in each `L`-cube,
with `T` supported from a source site to terminals in its own cube.
Bounding the contribution of each terminal as above gives

\[
v(q)\le C_\psi\frac{m_L}{L},\qquad
\mathsf D(q)\le C_\psi\left(\frac{m_L}{L}\right)^2
\tag{CT31}
\]

at pressure normalization. With terminals in the source support, the
same inequalities hold for `v(q)/v(w)` and `D(q)/v(w)^2`.
Thus `m_L=o(L)` still forces this certificate to vanish. The condition
`m_L` at least of order `L` is only a necessary escape from this proved
bound, not a sufficient construction.

These conclusions restrict this particular correlation-weighted raw-spin
transport. They do not upper-bound `D(w)` or `K(w)`, do not exclude a
collective block observable, and do not exclude a growing set of terminal
channels. They identify why a finite local positive certificate cannot
be promoted to a scale-uniform absolute lower bound merely by CT2 and
repeated scalar block compression.

**Publication-time scope comparison.** Session 8's concurrent
[anchor-noise-threshold.md](https://github.com/TheorySwampland/ising-model-cache/blob/ce8456ce4bb8b4bc4b5fe7cc8d3bf561c32e300c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/anchor-noise-threshold.md),
AS17 and AS23, establishes a sampling threshold
`b_a^2 a^-3 L^3 -> 0` for the cell-mass-preserving anchor source
`sum_B (sum_{i in B}w_i) sigma_{a_B}`, with excess conditional noise at
the boundary of that window. CT24/CT28 use the different coefficients
`sum_{i in B}w_i G_{ia_B}`. They quantify attenuation of the transported
certificate and do not exclude faithful scalar-anchor decoding within
that note's sampling window. The actual anchor marginals are retained
in both constructions, but the source maps and their errors differ.

## 6. The first three-terminal correction is a cubic cross-correlation

This section records the exact separator calculation that motivated the
search. It is not needed for CT5 and does not re-open the settled one-leg
question.

Let a finite hidden component containing `x` communicate with the rest of
the graph only through three distinct terminals `S={u,v,w}`. The three
source marks `A=(a,b,c)` lie outside the hidden component; they may lie on
the terminals. Zero-field spin flip and the three-variable Walsh expansion
give

\[
m_x(s):=\mathbb E[\sigma_x\mid\sigma_S=s]
=A_us_u+A_vs_v+A_ws_w+d\,s_us_vs_w.
\tag{CT32}
\]

Boundary monotonicity implies `A_r>=|d|`: flipping terminal `r` changes
`m_x` by `2(A_r+d s_s s_t)>=0` for both signs of `s_s s_t`.

Define the cubic Wick expressions using the **actual full-model**
two-point correlations,

\[
\begin{aligned}
W_S&=\sigma_u\sigma_v\sigma_w
-G_{vw}\sigma_u-G_{uw}\sigma_v-G_{uv}\sigma_w,\\
W_A&=\sigma_a\sigma_b\sigma_c
-G_{bc}\sigma_a-G_{ac}\sigma_b-G_{ab}\sigma_c.
\end{aligned}
\tag{CT33}
\]

For `{r,s,t}=S`, put `B_r=A_r+dG_{st}`. Since `0<=G_{st}<=1`,

\[
B_r\ge A_r-|d|\ge0,
\qquad
m_x=\sum_{r\in S}B_r\sigma_r+dW_S.
\]

The Markov property and the definition of the complete defect now give
the exact three-terminal identity

\[
\boxed{
D(x,a,b,c)=\sum_{r\in S}B_rD(r,a,b,c)
-d\,\langle W_SW_A\rangle.
}
\tag{CT34}
\]

For example, `-<sigma_x W_A>=D(x,a,b,c)`; conditional expectation
replaces `sigma_x` by `m_x`, which proves CT34 directly.
The corrected linear coefficients are nonnegative. The first additional
quantity is the cross-correlation of two cubic observables, containing
six-point information.

This correction is a polynomial of moment degree at most three.
The explicit expansion RL7a in
[replica-bootstrap-lift.md](replica-bootstrap-lift.md) therefore makes
it a linear three-copy bootstrap objective, with a stated finite-
boundary error budget. That encoding does not supply its sign.

There is an exact finite error bound. For a triple with pair correlations
`a,b,c` in any order,

\[
V_S:=\langle W_S^2\rangle
=1-(a^2+b^2+c^2)+6abc,\qquad 0\le V_S\le4.
\tag{CT35}
\]

The formula follows by expansion and `sigma_i^2=1`. For the upper bound,
let `r=(abc)^{1/3}`. Then `a^2+b^2+c^2>=3r^2` and
`1-3r^2+6r^3<=4` for `0<=r<=1`.
The same formula works for repeated source marks. Cauchy--Schwarz gives

\[
D(x,A)\ge\sum_{r\in S}B_rD(r,A)
-|d|\sqrt{V_SV_A}
\ge\sum_{r\in S}B_rD(r,A)-4|d|.
\tag{CT36}
\]

This error is explicit but is not shown to shrink at a macroscopic scale.
The matrix `(<W_S W_A>)_{S,A}` is positive semidefinite because it is a
Gram matrix. Positive semidefiniteness by itself gives no sign for an
individual off-diagonal entry, so it does not justify dropping CT34's
cubic term.

For a legal single hidden-spin star with couplings `J_u,J_v,J_w>=0`, one
can additionally prove `d<=0`. Define

\[
F_J(s)=\tanh(s+J)-\tanh(s-J)
=\frac{2\sinh(2J)}{\cosh(2s)+\cosh(2J)}.
\]

It is even and nonincreasing in `|s|`. The Walsh coefficient is

\[
d=\frac14\{F_{J_u}(J_v+J_w)-F_{J_u}(J_v-J_w)\}\le0.
\tag{CT37}
\]

For equal couplings this reads
`d=(tanh(3J)-3tanh J)/4`. In the diagonal case `A=S`, CT34 then has the
nonnegative additional term `(-d)V_S`. This is a valid positive local
identity. For arbitrary distinct source triples, neither CT37 nor Gram
positivity supplies the needed cross-entry sign. No general sign of that
entry, and no counterexample within pair-Ising models, is claimed here.
Likewise CT37 is not asserted for an arbitrary hidden network.

The constructive lesson is precise: keeping the cubic terminal observable
retains the exact correction; deleting it requires further information.
The already proved singleton theorem bypasses this difficulty for CT2,
but it does not turn the cubic correction into an additive branching
gain that compensates the anchor losses in Section 5.

**Third-batch continuation.**
[cubic-terminal-sign.md](cubic-terminal-sign.md) proves the universal
paid sign `E[W_A W_B]>=-sum_pi prod_r G_(a_r,b_pi(r))`, with repeated
marks allowed. Its explicit six-point rows fit the three-replica LP.
For eligible negative-cubic maps, source contraction and the
source-avoiding prescription give an aggregate error at most
`3 d_max g_*^(-3) R(w)`, paid relatively by the inherited session-3
theorem when the displayed constants are uniform. Genuine two-terminal
separation gives exact positivity instead. The general sign of the
cubic cross-correlation is not assumed. The same note proves
`B_is<=G_is`, so the linear part still has the bounded-terminal
attenuation; positive cubic information cannot simply be discarded.

## 7. Dependency and result ledger

- **Inherited full one-leg theorem:** Phase-1 unit 3.3.3
  [exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md),
  Theorem 1 and Section 7. This resolves the earlier apparent one-leg gap.
- **Existing pinned identity and pressure source input:** session-2
  [conditional-nonlinearity.md](https://github.com/TheorySwampland/ising-model-cache/blob/b5775d1ec486153a2fba37a7ec23cbb7b6e922b5/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-nonlinearity.md),
  CN2--CN3 and CN12--CN16.
- **Newer relative regression input, credited to session 3:**
  [pin-evolution.md](https://github.com/TheorySwampland/ising-model-cache/blob/39a4810d2c907ef780a912477bb43278d53adcad/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md),
  PE4 and PE10--PE13. That source also credits the original-model
  two-point bounds and its prior source-separation estimates. This note
  adopts its theorem and performs no independent audit.
- **Session-10 local certificates being extended:**
  [field-removal-pin-certificate.md](field-removal-pin-certificate.md),
  [field-removal-source-budget.md](field-removal-source-budget.md), and
  [finite-scale-gates.md](finite-scale-gates.md). Their positive local
  budgets remain valid; their earlier description of generic one-leg
  transport as open must be updated to the inherited theorem above.
- **Related but distinct obstruction:** session-5
  [scalar-influence-escape.md](https://github.com/TheorySwampland/ising-model-cache/blob/b5775d1ec486153a2fba37a7ec23cbb7b6e922b5/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/scalar-influence-escape.md)
  concerns the effective interaction of raw sparse spins. The present
  ceiling instead concerns the explicit correlation-weighted source
  produced by CT1. No result from that obstruction is needed in the proof.

The new positive result is the collective source transport CT5--CT7 and
its exact pinned forms CT10--CT13. The relative uniform upgrade
CT16--CT18 combines it with the credited session-3 theorem. The new
propagation limitation is CT24/CT28, including repeated compression and
the terminal-count consequence. CT34 identifies the first missing
three-terminal quantity without assuming its sign.

The next concrete target is a collective terminal construction retaining
a fixed proportion of the complete defect while keeping the actual
original marginal law. A bounded number of raw-spin anchors per growing
block cannot provide a scale-uniform absolute certificate by the
transport considered here. No positive limiting Binder amplitude,
fixed pure-power normalization, full-scale uniqueness, or conformal limit
is established by this note.
