# Soft spin observation and a uniformly local marked action

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`53cf77c3a579a643986171e287003d2462717fa8`; the unit is unchanged
since `27f53a4`. The complete unit `ENTRY.md` was reread. This note
develops an alternative to BRR's hard grade/bit posterior. Existing
mass and locality results are adopted at their stated scope, without
rerunning their certificates or claiming an independent audit.

## 1. Result

Individual Gaussian observations of original spins preserve their
ordinary ferromagnetic pair posterior. On any eliminated graph with
the uniform arbitrary-field mass premise of BIL, they give more than
a source representation: the **complete joint zero-source law of the
retained spins and the unbounded observations** has a uniformly
bounded exponential-diameter interaction relative to an explicit
product Gaussian-mixture reference. The bound holds for every
observed record and every nonnegative observation precision.
The hidden decoder has the same uniform spatial influence bound.

Independent observation stages combine by addition of their site
precisions. Recanonicalization through a fixed massive original
graph therefore preserves the full marked interaction without a
stage-count factor. On the already established intersecting
separator graph, every period has the same mass constants.

There is an information price. For spinwise precisions t_i<=1,
the actual information in the observations is bounded above and
below by positive constant multiples of sum_i t_i. The exact
Gaussian source-generator noise costs sum_i q_i squared/t_i, and
their product is at least the square of sum_i |q_i|. Coarse Gaussian
block averages do not evade this through the same posterior class:
their likelihood generates antiferromagnetic couplings between
original nonneighbors. A trace bound quantifies the cost of restoring
a ferromagnetic posterior within a general linear Gaussian channel.

Thus this supplies a complete, record-uniform local marked object
with a transparent source interface. It does not provide BRR's
constant-information bulk compression while simultaneously retaining
that same posterior structure.

## 2. Gaussian observation preserves the original pair graph

Take the finite original graph and split D=A union U as in BIL2.
The hidden spins are sigma_A and the retained original spins are
eta_U. The original pair couplings obey 0<=J_ij<=beta_c, and site
fields h_i are fixed real numbers. Write

\[
b_i(\eta)=h_i+\sum_{z\in U:z\sim i}J_{iz}\eta_z.
\tag{BSO1}
\]

At each i in A select a deterministic t_i>=0 and observe

\[
Y_i=\sqrt{t_i}\,\sigma_i+Z_i,
\qquad Z_i\text{ independent }N(0,1).
\tag{BSO2}
\]

Sites with t_i=0 may be omitted. Conditional on eta and y, the
hidden law is exactly

\[
\pi(d\sigma_A\mid\eta,y)
\propto
\exp\left\{
\sum_{\{i,j\}\subset A}J_{ij}\sigma_i\sigma_j
+\sum_{i\in A}[b_i(\eta)+\sqrt{t_i}y_i]\sigma_i
\right\}.
\tag{BSO3}
\]

Indeed, the Gaussian likelihood contributes
sqrt(t_i)y_i sigma_i-t_i sigma_i squared/2, and sigma_i squared=1.
Only the site field changes. The graph and every pair coupling
remain unchanged, for all y in R to the power |A|. In particular,
DSS applies on exactly the graph to which it applied before the
observations.

Assume the same mass premise as BIL4, on all allowed hidden induced
subgraphs, weakened bonds, and real fields:

\[
\sum_jG_{A,J,0}(i,j)\le\chi,
\qquad
\sum_{j:d_A(i,j)\ge r}G_{A,J,0}(i,j)\le\chi\rho^r,
\quad 0<\rho<1.
\tag{BSO4}
\]

Then BSO3 has the same covariance row and row-tail bounds, uniformly
in eta,y and t. For the original intersecting separator

\[
A_m=\{x:\text{some }x_k\in m\mathbb Z\},\qquad m\ge3,
\tag{BSO5}
\]

the already derived separator estimate supplies chi=105 and
rho=2895/2956, independent of m. Its underlying lattice-coupling
certificate and arbitrary-field DSS input are unchanged.

This theorem does not assign that mass to a fully eliminated
critical graph. At y=0 and zero original field, BSO3 is exactly its
unobserved posterior, whatever t is. Increasing observation precision
alone cannot improve a worst-record mass constant on that graph.

## 3. An explicit product reference absorbs the unbounded field

Let phi be the standard normal density and set

\[
\widehat h_i(y_i)=h_i+\sqrt{t_i}y_i,\qquad
\gamma_i^{h_i,t_i}(dy_i)
=\phi(y_i)e^{-t_i/2}
 \frac{\cosh(h_i+\sqrt{t_i}y_i)}{\cosh h_i}\,dy_i.
\tag{BSO6}
\]

This is a probability measure. More explicitly it is the mixture

\[
\gamma_i^{h_i,t_i}
=\frac{e^{h_i}}{2\cosh h_i}N(\sqrt{t_i},1)
 +\frac{e^{-h_i}}{2\cosh h_i}N(-\sqrt{t_i},1).
\tag{BSO7}
\]

The full eta,y marginal before rewriting is proportional to

\[
e^{H_U(\eta)}
 \prod_{i\in A}\phi(y_i)e^{-t_i/2}\,
 Z_A\!\left(\widehat h(y)+J_{AU}\eta,J_{AA}\right).
\tag{BSO8}
\]

Apply BIL's exact coupling interpolation with the fields
widehat h(y) fixed. Define the local retained-mark term

\[
U_i(\eta,y_i)
=\log\frac{\cosh(\widehat h_i(y_i)+
                          \sum_{z\in U:z\sim i}J_{iz}\eta_z)}
                   {\cosh\widehat h_i(y_i)}.
\tag{BSO9}
\]

For each hidden bond e and radius r, define q_e^(r)(eta,y;s) as
the actual bond expectation on the hidden radius-r ball A_e(r),
with free hidden-graph boundary, the actual local fields
widehat h+J_AU eta, and hidden bonds sJ, 0<=s<=1. Use the shells

\[
\begin{aligned}
\Psi_{e,1}(\eta,y)&=J_e\int_0^1q_e^{(1)}(\eta,y;s)\,ds,\\
\Psi_{e,r}(\eta,y)&=J_e\int_0^1
 [q_e^{(r)}(\eta,y;s)-q_e^{(r-1)}(\eta,y;s)]\,ds,
 \qquad r\ge2.
\end{aligned}
\tag{BSO10}
\]

The joint law has the exact representation

\[
\boxed{
\nu_t(d\eta,dy)
\propto e^{H_U(\eta)}
 \prod_{i\in A}\gamma_i^{h_i,t_i}(dy_i)
 \exp\left\{\sum_iU_i(\eta,y_i)
             +\sum_{e\in E_A}\sum_{r\ge1}\Psi_{e,r}(\eta,y)\right\}.
}
\tag{BSO11}
\]

The omitted constant contains product_i 2 cosh h_i and the original
spin partition function. Observation precision does not change that
original normalizer when the Markov channel is integrated out.
Every generated mixed dependence between eta and y is included in
BSO11; it is not a pair truncation of their effective action.
In particular, a bond shell with no retained-spin argument is still
kept when it depends on y. It cannot be discarded as a field-only
constant after the observed field has become a retained variable.

## 4. Uniform complete marked locality

Let Delta<=6 be the original graph degree and
C_0=2 Delta beta_c chi. The same local-boundary interpolation as
BIL8 gives, for the complete and truncated bond expectations,

\[
|q_e(\eta,y;s)-q_e^{(r)}(\eta,y;s)|
\le C_0\rho^r.
\tag{BSO12}
\]

Crucially, omitted original spins create bounded boundary fields
even when the observed fields widehat h are unbounded. Those
observed fields are retained exactly within the local ball.
Uniform arbitrary-field mass therefore gives

\[
\|U_i\|_\infty\le\Delta\beta_c,\qquad
\|\Psi_{e,1}\|_\infty\le\beta_c,\qquad
\|\Psi_{e,r}\|_\infty\le2\beta_c C_0\rho^{r-1}\quad(r\ge2).
\tag{BSO13}
\]

All suprema are over eta and every real y, and are independent of
the precisions and original fields. An allowed support for Psi_e,r
contains y_i for i in A_e(r) and retained spins adjacent to that
ball. Its ambient diameter is at most 2r+3. For each fixed original
site or mark anchor, at most C(r+2) cubed edge anchors can contribute
at radius r. Thus, with a=-(log rho)/4,

\[
\boxed{
\sup_v\sum_{F:v\in\operatorname{supp}F}
 e^{a\operatorname{diam}\operatorname{supp}F}\|F\|_\infty
\le C(\beta_c,\chi,\rho),
\qquad F\in\{U_i,\Psi_{e,r}\}.
}
\tag{BSO14}
\]

Here v ranges over both retained-spin and observation anchors. The
single-mark Gaussian mixture in BSO6 is part of the explicit product
reference, rather than an unbounded interaction assigned a finite
sup norm. This is the complete zero-source locality statement that
is unavailable from the hard-code source identity alone.

Truncating the radius at R changes the complete unnormalized log
density by at most

\[
\varepsilon_{A,R}
=\Delta^2\beta_c^2\chi\,|A|\rho^R,
\tag{BSO15}
\]

uniformly in eta,y. The normalized exact and truncated marked laws
therefore have log density ratio bounded by 2 epsilon_(A,R), and
TV at most min(1,exp(2 epsilon_(A,R))-1). The same comparison holds
after applying any common integrable positive weight measurable in
eta,y, because the unnormalized log error is unchanged. This last
statement is a density-comparison fact; an arbitrary observation-
dependent weight is not identified with a magnetic source on the
original spins.

The hidden decoder also remains local. Comparing a finite patch
through hidden distance R with the complete posterior changes a
one-site mean by at most C rho^(R-1); for a fixed finite hidden
test set E its total-variation change is at most C|E|rho^(R-1).
The proof conditions the outside hidden spins, interpolates their
bounded boundary fields, and uses BSO4, followed by monotone
coupling. All constants are uniform in eta,y,t. No uniform bound
on the observed field itself is needed.

## 5. Composition of the soft record

Suppose site i is observed independently at finitely many stages,
with deterministic precisions t_(i,j). Put T_i=sum_j t_(i,j). For
T_i>0 the statistic

\[
\overline Y_i=T_i^{-1/2}
       \sum_j\sqrt{t_{i,j}}Y_{i,j}
=\sqrt{T_i}\,\sigma_i+\overline Z_i
\tag{BSO16}
\]

has standard Gaussian noise. An orthogonal transformation of the
remaining observations yields independent standard Gaussian
coordinates carrying no information about sigma. Hence the
terminal posterior and marked interaction are exactly BSO3 and
BSO11 with t replaced by T, together with independent ancillary
Gaussian factors.

Together with BIL's terminal-graph recanonicalization, this gives
the same interaction norm at every finite integration depth when
the cumulative eliminated set remains inside one fixed massive
original network. No number-of-stages factor appears. The statement
uses independent observations with predetermined precisions; no
adaptive-stopping assertion is made. It also does not justify DSS
on an arbitrary nonlinear effective Hamiltonian after the hidden
set leaves the stated massive graph.

## 6. Exact source generation and its noise budget

For a linear source q on the original spins, observe every hidden
site where q_i is nonzero with t_i>0. Retained spins already carry
their source exactly. Set

\[
X_q(\sigma,\eta)=\sum_{i\in A}q_i\sigma_i
                        +\sum_{z\in U}q_z\eta_z,
\qquad
g_q(\eta,y)=\sum_{z\in U}q_z\eta_z
 +\sum_{i\in A}\left(\frac{q_i y_i}{\sqrt{t_i}}
                              -\frac{q_i^2}{2t_i}\right).
\tag{BSO17}
\]

Direct Gaussian integration gives, pointwise in the original spins,

\[
E[e^{g_q(\eta,Y)}\mid\sigma,\eta]=e^{X_q(\sigma,\eta)}.
\tag{BSO18}
\]

Let Pi_0 be the original-spin/observation joint law, P_q its natural
observation under the spin source X_q, and Q_q its tilt by g_q.
The same decoder argument as BRR gives

\[
(Q_q)_{\sigma,\eta}=\mu_q,
\qquad Q_q(d\sigma_A\mid\eta,y)=K_0(d\sigma_A\mid\eta,y),
\tag{BSO19}
\]

where K_0 is now the ordinary massive pair posterior BSO3. The
conditional observation noise under Q_q is shifted by
q_i/sqrt(t_i), while under P_q it is standard normal. Thus

\[
\boxed{
D(P_q\Vert Q_q)=D(Q_q\Vert P_q)
=\frac12\mathcal Q(q,t),\qquad
\mathcal Q(q,t)=\sum_{i\in A}\frac{q_i^2}{t_i}.
}
\tag{BSO20}
\]

No source-tilt envelope is needed for this finite-system identity.
Data processing gives a TV bound sqrt(Q)/2 between the two record
laws and between the naturally observed record followed by K_0
and the sourced original-spin law. As in BRR, the natural sourced
observation law is not equal to the generated record tilt.

Combining BSO15 with the common positive source weight e^(g_q)
also gives a finite-range approximation to the **complete marked
source law**, with the same deterministic log-error bound. Decoding
with the exact K_0 preserves the resulting TV bound. This is uniform
in q as a density comparison on each finite system, rather than
a formal low-order expansion of its source response.

There is a useful limitation on interpreting Q as a recovery price.
On this massive hidden geometry, BSM's direct conditional source
bound already gives

\[
D(K_q(\eta,y)\Vert K_0(\eta,y))
+D(K_0(\eta,y)\Vert K_q(\eta,y))
\le\chi\sum_{i\in A}q_i^2.
\tag{BSO21}
\]

It holds uniformly in the record, and can be averaged under the
actual sourced record law. Thus the Gaussian joint-experiment
cost Q need not be a lower bound on optimal spin-marginal recovery
when the full retained original-spin configuration is available.
The new contribution is the controlled marked zero-source object;
it does not replace this already stronger massive-fiber estimate.

## 7. Actual information cost of spinwise observations

For every fixed retained configuration eta and every original
hidden law, relative entropy with respect to independent standard
Gaussian noise gives

\[
I(\sigma_A;Y_A\mid\eta)
\le\frac12\sum_{i\in A}t_i.
\tag{BSO22}
\]

Indeed D(P_(sigma,Y)|eta || P_sigma|eta tensor product_i N(0,1))
is exactly sum_i t_i/2, and splits into the mutual information plus
the nonnegative relative entropy of the observation marginal.

For the original zero-field nearest-neighbor model there is also
a lower bound uniform over every ordinary retained record eta.
Set p_beta=(1+exp(12 beta_c))^(-1), and let phi(1) be the standard
normal density at one. Then

\[
\boxed{
I(\sigma_A;Y_A\mid\eta)
\ge c_\beta\sum_{i\in A}\min(t_i,1),\qquad
c_\beta=8p_\beta(1-p_\beta)\phi(1)^2>0.
}
\tag{BSO23}
\]

Here the conditional information is the value for the specified
eta. A bounded original background field has the analogous bound
with its finite-energy constant; arbitrary unbounded original
fields do not share this positive lower constant.

To prove BSO23, order the observations. The information chain rule
and the local observation Markov property give

\[
I(\sigma_A;Y_A\mid\eta)
=\sum_i I(\sigma_i;Y_i\mid\eta,Y_{<i})
\ge\sum_i I(\sigma_i;Y_i\mid\eta,\sigma_{A\setminus\{i\}}).
\tag{BSO24}
\]

For the inequality, conditioning further on all the other raw spins
can only reduce this particular term: use the chain rule and
Y_i independent of the other variables given sigma_i. Once those
other spins are fixed, Y_<i is independent of sigma_i, so it drops
out of the right-hand term. This is not a general claim that
conditioning decreases mutual information.

The remaining binary prior probability p lies in
[p_beta,1-p_beta] by original finite energy. Write P_+ and P_- for
N(sqrt(t_i),1) and N(-sqrt(t_i),1). Pinsker applied to their mixture
gives

\[
I(\sigma_i;Y_i)
\ge2p(1-p)\|P_+-P_-\|_{\rm TV}^2.
\tag{BSO25}
\]

The Gaussian TV distance is 2 Phi(sqrt(t_i))-1 and is at least
2 phi(1) min(sqrt(t_i),1). This proves BSO23. In particular, when
all t_i<=1, total precision and actual information are comparable,
with constants depending only on the original finite-energy bound.

## 8. Precision allocation and an actual separator schedule

For a prescribed source q and total precision T=sum_i t_i,
Cauchy--Schwarz gives the exact design inequality

\[
\boxed{
T\,\mathcal Q(q,t)\ge
                \left(\sum_i|q_i|\right)^2.
}
\tag{BSO26}
\]

Equality is attained by t_i=T|q_i|/sum_j|q_j| on the nonzero
coefficients. This is optimal for one predetermined probe, not a
single universal encoder chosen separately for each unknown source.
A common coefficient envelope supplies a common allocation for a
specified source family; uniform precisions suffice below.

Use the massive separator A_m of BSO5 and retain all open-cell
interior spins. Each ownership cube of side m has
N_m=m^3-(m-1)^3<=3m^2 hidden separator sites. Choose

\[
t_i=\gamma m^{-2}\quad(i\in A_m),\qquad 0<\gamma\le1.
\tag{BSO27}
\]

The conditional information in one ownership cube's marks is at
most 3 gamma/2, and at least c_beta gamma N_m/m squared, uniformly
in the retained record. These statements also follow for a subset
of observed sites by the same chain argument. Thus the additional
soft information has an actual order-one cost per coarse cell.
The retained interior configurations themselves are still exact
microscopic variables; their information is not included in this
additional-mark budget.

For q_i=b(a)f(ai), the established sampled-plane estimate BSM23
gives, for 3<=m<=a^(-1),

\[
\sum_{i\in A_m}q_i^2\le C_f b(a)^2a^{-3}m^{-1},\qquad
\boxed{\mathcal Q(q,t)\le
 C_f\gamma^{-1}b(a)^2a^{-3}m.}
\tag{BSO28}
\]

At pressure normalization this is at most
C_f gamma^(-1) a^(3/2)m, hence tends to zero throughout that
geometric range. At a candidate b(a)=c a^(3-Delta), Delta<1, it
is at most C_(f,c) gamma^(-1)a^(2-2Delta) when m<=a^(-1), again
vanishing. No claim that those fixed powers are the actual
normalization is used. The full source on retained interior spins
is carried exactly by eta in BSO17.

The complete marked density and its decoder have the same mass
and locality constants throughout this precision schedule.
Consequently the information reduction of the separator marks
does not weaken their all-record locality theorem. This is a
thin-network interface, not a compression of the critical bulk to
one order-one-information variable per cell.

For a contrast at the level of precision cost, encoding a bulk
mean source q_i=h/N on N original sites gives sum_i |q_i|=|h|.
To make this specific generator's noise budget O(h squared/L)
requires T of order at least L by BSO26. In the weak-precision
regime BSO23 then costs order L actual information. This explains
why the BRR amplitude-grade construction gains information
efficiency by leaving the present ordinary pair-posterior class.
It is not an impossibility theorem for arbitrary encoders.

## 9. Why block Gaussian averages change the posterior class

For a general finite linear Gaussian observation

\[
Y=C\sigma+Z,\qquad Z\sim N(0,I),\qquad K=C^\mathsf TC,
\tag{BSO29}
\]

the likelihood changes the original unordered-pair coupling to

\[
J'_{ij}=J_{ij}-K_{ij},\qquad i\ne j,
\tag{BSO30}
\]

and changes the field by C transpose Y. Diagonal K contributes
only a constant. Ordinary ferromagnetism therefore requires
K_ij<=J_ij; in particular K_ij<=0 between original nonneighbors.
The single observation sqrt(s) times the average of N spins has
K_ij=s/N squared>0 at every pair. For a block containing original
nonneighbors, any s>0 creates antiferromagnetic nonlocal edges.
Its likelihood is not covered by the arbitrary-field DSS theorem.

There is a useful quantitative necessary condition. If the original
graph has maximum degree Delta and K is PSD with K_ij<=0 off its
edges, then

\[
\mathbf1^\mathsf TK\mathbf1
\le(\Delta+1)\operatorname{tr}K.
\tag{BSO31}
\]

Drop the nonpositive off-edge terms and use
2K_ij<=K_ii+K_jj on every remaining edge, then count each diagonal
at most Delta times. If a source q is representable by C transpose
lambda=q, its minimum Gaussian generator noise is q transpose
K pseudoinverse q. Thus for a positive block-mean source with
sum_i q_i=h,

\[
\boxed{
q^\mathsf TK^+q
\ge\frac{h^2}{\mathbf1^\mathsf TK\mathbf1}
\ge\frac{h^2}{(\Delta+1)\operatorname{tr}K}.
}
\tag{BSO32}
\]

The first step is Cauchy--Schwarz in the range of K; if the source
is not in that range, this exact linear-Gaussian generator is
unavailable. The necessary ferromagnetism condition alone yields
BSO31--BSO32. It does **not** preserve the BSM mass premise:
negative off-edge K would add new ferromagnetic edges, and negative
K on an existing edge could increase its coupling beyond the paid
cap. To retain the actual BSM graph one needs K_ij=0 off its edges
and 0<=J_ij-K_ij<=beta_c on its edges. The spinwise diagonal channel
used in BSO2 automatically satisfies these stronger conditions.

An explicit completion illustrates the same cost. A coarse Gaussian
row w transpose can be supplemented by further Gaussian observations
to make the total Gram matrix diagonal D only if
D-ww transpose is PSD. For positive diagonal D this is equivalent
to sum_i w_i squared/D_ii<=1. Hence

\[
\operatorname{tr}D\ge\left(\sum_i|w_i|\right)^2.
\tag{BSO33}
\]

Equality is achieved by D_ii=|w_i|sum_j|w_j| on its nonzero
coordinates. For w_i=sqrt(s)/N, the required total precision is
at least s, whereas the lone coarse row has trace s/N. The added
fine observations carry the missing precision; the cheap coarse
aggregate cannot be declared an arbitrary-field observation of
the original pair graph by suppressing those terms.

## 10. Boundary of the new local class

The soft record preserves full posterior mass and the complete
marked interaction because it contributes only original site
fields. The retained critical interaction can still be strong,
and integrating its whole bulk to leave only soft observations
would require a new hidden-graph estimate. It is not supplied by
the Gaussian likelihood or by its information bound.

Hard BRR grades, BM response constraints, or a BE event depending
on hidden spins need separate care. The pointwise Gaussian
source identity BSO18 survives a common original-spin restriction,
but its constrained posterior need not remain the ordinary pair
law BSO3. The uniform locality theorem does not silently cover
that restriction. In contrast, a restriction measurable entirely
in retained eta and observed y does not alter the hidden
conditional kernel at that record, though it changes the marked
marginal and its interpretation as a source experiment.

The meaningful new delivery is the all-record soft-observation
closure of the full massive-network marked action, together with
its local decoder, composition rule and quantified information
price. Fixed pure-power amplitude, nonzero macroscopic
non-Gaussianity, full-law uniqueness and complete conformal
covariance remain open.

During integration the root relayed an AI Forum notice about
session 1's related linear Gaussian observation of overlap variables,
in [overlap-signal-14.md at ace26b91](https://github.com/TheorySwampland/ising-model-cache/blob/ace26b91/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-signal-14.md).
That manuscript was not used as an input here, and no classification
from the notice is adopted. The necessary Gram condition and trace
bound in Section 9 are the displayed direct calculation for original
single spins. The complete massive-graph marked locality and the
finite-energy information price remain the main result of this note.

## Source and derivation record

* [balaban-interface-locality.md](balaban-interface-locality.md),
  BIL2--BIL23 and its fixed-network continuation: exact original
  hidden graph, uniform-field local bond comparison, complete
  coupling interpolation and exponential-diameter norm.
* [balaban-separator-mass.md](balaban-separator-mass.md), Sections
  1--6: the intersecting separator's constants chi=105 and
  rho=2895/2956, their certificate provenance, posterior boundary
  influence, source entropy bound and sampled-plane estimate.
* Ding--Song--Sun,
  [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4), already consulted in this continuation:
  finite ferromagnetic pair-graph comparison for arbitrary real
  fields. No signed Loewner or constrained-fiber extension is used.
* [balaban-randomized-record.md](balaban-randomized-record.md),
  BRR6--BRR15: the source-generator versus natural-observation
  distinction and fixed zero-source decoder argument.

The product Gaussian-mixture reference, uniform complete marked
action, additive-precision composition, exact Gaussian noise
entropy, finite-energy information lower bound, optimal allocation
and general Gram-matrix obstruction are derived explicitly here.
No claim of independent verification or literature novelty is made.
