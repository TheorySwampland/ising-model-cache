# The first-root pin budget is not invariant under independent replication

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: `6a41cfee1244e2ca767db896370cc0484056e14f`.
The complete unit entry was read. Other units remain read-only.
These are exploratory author derivations, without independent
certification or a literature-priority claim.

## 1. What the natural-clock investigation establishes

The preceding OD theorem compares the actual magnetic cumulative
response with the ordinary independent-pin cumulative response on
the sufficient window
\[
 \varepsilon_RT_R^2\longrightarrow0,
 \qquad \varepsilon_R=M_R^2/K_R,
 \qquad K_R=-\kappa_4(X_R),\quad \mu X_R^2=1.
 \tag{TB1}
\]
At a fixed multiple of the first Lee--Yang root clock this becomes
\(M_R^2/(K_Rb_R)\to0\), where \(b_R\) is the largest inverse
squared imaginary zero. That additional condition is not paid here
for the original three-dimensional Ising source.

This note instead identifies a concrete limitation of that proof
budget. Independent replication preserves the complete dimensionless
physical and ordinary-pin profiles at the first-root clock, but
multiplies \(M^2/(Kb)\) by the number of independent blocks. A fully
specified sequence of finite ferromagnetic Ising models consequently
has
\[
 \frac{M^2}{K}\to0,\qquad \frac{M}{\sqrt b}\to0,
 \qquad \frac{M^2}{Kb}\to\infty,
\]
while its ordinary cumulative response still agrees relatively with
the actual physical response throughout a fixed small first-root
interval. Its global \(M\) is taken over **every spin vertex**;
there is no omission of a strongly correlated unweighted hub.

The example is a disjoint union of critical Curie--Weiss blocks,
not the prescribed nearest-neighbor lattice state. It disproves
necessity of the OD budget in the finite ferromagnetic class. It
does not refute the requested scaling proposition, prove the missing
original-lattice estimate, or supply a new original Binder floor.
The intended implication is methodological: a generic scalar proof
of necessity would be false, and a successful original-lattice
comparison may use a more selective response budget than OD's
global fourth-cumulant estimate.

## 2. Exact replication identities, including the ordinary input law

Begin with any finite zero-field ferromagnetic pair Ising graph,
nonnegative source \(X=\sum_iw_i\sigma_i\), and
\(\mu X^2=1\). Define
\[
 F(t)=\log\mu e^{tX},\quad K=-\kappa_4(X)>0,
 \quad c_i=\mu(X\sigma_i),\quad M=\max_i c_i,
 \quad W=\sum_iw_i.
 \tag{TB2}
\]
The maximum in (TB2) includes zero-weight vertices. Let \(b>0\)
be its largest inverse squared Lee--Yang zero. Take \(N\) independent
copies of this whole graph, retaining every pair interaction inside
each copy and placing no interaction between copies. The new source is
\[
 \widetilde X=N^{-1/2}\sum_{a=1}^N X^{(a)},
 \qquad \widetilde w_{a,i}=w_i/\sqrt N.
 \tag{TB3}
\]
It again has variance one. Independence gives the exact identities
\[
 \widetilde F(t)=N F(t/\sqrt N),\quad
 \widetilde F''(t)=F''(t/\sqrt N),\quad
 \widetilde K=K/N,\quad \widetilde b=b/N,
 \quad \widetilde M=M/\sqrt N,
 \quad \widetilde W=\sqrt N W.
 \tag{TB4}
\]
For the zero parameter, the entire moment generating function is
\(\widetilde Z(z)=Z(z/\sqrt N)^N\). All zeros are multiplied by
\(\sqrt N\), with their multiplicities multiplied by \(N\).
The maximum correlation formula follows from
\(\mu(\widetilde X\sigma_i^{(a)})=c_i/\sqrt N\), including
all vertices of the copied graph.

The ordinary pin process in block \(a\) has independent clocks of
rates \(w_i/\sqrt N\). At time \(t\), its law is precisely the
old block process at time \(u=t/\sqrt N\), and the block histories
remain independent. Write
\[
 \mathcal K(A)=\sum_iw_i
   \frac{-\kappa_{3,\mu_A}(X,X,\sigma_i)}{1+\mu_A\sigma_i},
 \quad r(t)=E_{Q_t^0}\mathcal K(A),
 \quad I(t)=\int_0^t r(s)\,ds.
 \tag{TB5}
\]
Conditioning on all block pin sets preserves independence of the
blocks. For a vertex in block \(a\), the two \(X\)-slots of its
conditional mixed third cumulant each contribute \(N^{-1/2}\).
The pin denominator is exactly the old block denominator. Thus
\[
 \widetilde{\mathcal K}(A^{(1)},\ldots,A^{(N)})
       =N^{-3/2}\sum_{a=1}^N\mathcal K(A^{(a)}),
 \qquad
 \widetilde r(t)=N^{-1/2}r(t/\sqrt N),
 \qquad \widetilde I(t)=I(t/\sqrt N).
 \tag{TB6}
\]
Repeated visits and already pinned sites are retained in these
identities. No field-selected record law replaces the independent
clocks.

Let \(C(t)=1-F''(t)\). For any \(c>0\), the complete relative
first-root error is invariant:
\[
 \sup_{0<t\le c/\sqrt{\widetilde b}}
 \frac{\widetilde C(t)-\widetilde I(t)}{\widetilde Kt^2}
 =
 \sup_{0<u\le c/\sqrt b}
 \frac{C(u)-I(u)}{Ku^2}.
 \tag{TB7}
\]
The numerator is nonnegative by OA's positive balance. The ratio
\(\widetilde I/\widetilde C\) is likewise the old ratio at
\(u=t/\sqrt N\). However, the sufficient scalar parameters obey
\[
 \widetilde\varepsilon=\frac{\widetilde M^2}{\widetilde K}
       =\varepsilon,
 \qquad
 \frac{\widetilde M}{\sqrt{\widetilde b}}=\frac M{\sqrt b},
 \qquad
 \frac{\widetilde M^2}{\widetilde K\widetilde b}
       =N\frac{M^2}{Kb}.
 \tag{TB8}
\]
Thus the last quantity cannot be a necessary invariant criterion
for this physical/ordinary root-profile comparison across the
finite ferromagnetic class.

## 3. Explicit low-influence blocks with nonzero fourth deficit

Use the complete graph on \(n\) vertices, at zero field with pair
coupling \(1/n\). Put \(S_n=\sum_{i=1}^n\sigma_i\). Its weight is
\[
 \mu_n(\sigma)\propto\exp\{S_n^2/(2n)\};
 \qquad
 P(S_n=s)\propto
       {n\choose(n+s)/2}\exp\{s^2/(2n)\},
 \quad s\equiv n\pmod2.
 \tag{TB9}
\]
The omitted constant \(1/2\) in the pair Hamiltonian has no effect
on the law. Define \(Y_n=S_n/n^{3/4}\). The elementary binomial
Laplace calculation gives
\[
 Y_n\Longrightarrow Y,\qquad
 P(Y\in dx)=Z_*^{-1}e^{-x^4/12}\,dx,
 \qquad E e^{zY_n}\longrightarrow E e^{zY}
 \quad\hbox{locally uniformly for }z\in\mathbb C.
 \tag{TB10}
\]
For completeness, the calculation and its tail payment are as follows.
For \(m=s/n\), set
\[
 J(m)=\tfrac12[(1+m)\log(1+m)+(1-m)\log(1-m)].
\]
Its convergent even expansion for \(|m|<1\) is
\(J(m)=m^2/2+m^4/12+m^6/30+\cdots\), with positive
coefficients. Stirling's formula, uniformly for \(x=s/n^{3/4}\)
in a compact set, gives
\[
 2^{-n}{n\choose(n+s)/2}e^{s^2/(2n)}
 =\sqrt{\frac2{\pi n}}e^{-x^4/12}[1+o(1)].
 \tag{TB11}
\]
The mesh of \(x\) is \(2n^{-3/4}\), so the normalizing sum
is asymptotic to
\(n^{1/4}Z_*/\sqrt{2\pi}\). When \(|m|\le1/2\), a uniform
Stirling upper bound and \(J(m)-m^2/2\ge m^4/12\) bound the
normalized point mass by
\(C n^{-3/4}e^{-x^4/12}\). On \(|m|>1/2\), the elementary
binomial entropy upper bound gives an unnormalized term at most
\(e^{-n/192}\). There are at most \(n+1\) such terms. Even after
multiplication by \(e^{T|x|}\), their normalized total tends to
zero, since \(|x|\le n^{1/4}\). These bounds pay the tails for
every fixed \(T\), and hence all moments and locally uniform entire
convergence in (TB10). They do not rely on an imported Curie--Weiss
limit theorem.

Let \(s_n^2=\mu_nS_n^2\), and use the actual variance-one source
\(X_n=S_n/s_n\), with every weight equal to \(1/s_n\). From
(TB10),
\[
 \frac{s_n^2}{n^{3/2}}\longrightarrow
 v_*:=EY^2=\sqrt{12}\,\frac{\Gamma(3/4)}{\Gamma(1/4)}>0.
 \tag{TB12}
\]
Exchangeability computes the global correlations exactly:
\[
 c_{n,i}=\mu_n(X_n\sigma_i)=s_n/n,
 \quad M_n=s_n/n\asymp n^{-1/4},
 \quad W_n=n/s_n\asymp n^{1/4},
 \quad M_nW_n=1.
 \tag{TB13}
\]
There is no vertex outside this maximum. The fourth deficit satisfies
\[
 K_n\longrightarrow K_*
 =3-\frac{EY^4}{(EY^2)^2}
 =3-\frac{\Gamma(1/4)^2}{4\Gamma(3/4)^2}>0.
 \tag{TB14}
\]
Here \(EY^4=3\), by direct substitution in the integrals.
One can verify the strict positivity without a numerical Gamma
estimate. Strict log convexity of the Gamma integral gives
\[
 \Gamma(5/4)^2<\Gamma(3/4)\Gamma(7/4)
 =\tfrac34\Gamma(3/4)^2.
\]
Since \(\Gamma(5/4)=\Gamma(1/4)/4\), this proves
\(\Gamma(1/4)/\Gamma(3/4)<\sqrt{12}\), or \(v_*>1\).
Consequently \(K_*=3-3/v_*^2>0\).

Let \(b_n\) be the block's largest inverse squared Lee--Yang zero.
The same variance-one product coefficients used in OA and NP give
\[
 2\sum_\ell\lambda_{n,\ell}=1,
 \quad K_n=12\sum_\ell\lambda_{n,\ell}^2,
 \quad K_n/6\le b_n\le\sqrt{K_n/12}.
 \tag{TB15}
\]
Hence \(b_n\) is bounded above and bounded away from zero. A limit
of \(b_n\), or an explicit first zero of the quartic MGF, is not
needed below.

## 4. Root comparison holds while the sufficient root budget diverges

The finite-graph comparison established in OA, before its
original-lattice specialization, gives for every fixed \(T<\infty\)
and variance one
\[
 0\le\sup_{0<t\le T}\frac{C_n(t)-I_n(t)}{K_nt^2}
 \le C_T\left(M_n+\frac{M_n^2}{K_n}
                        [1+M_n]\right)\longrightarrow0.
 \tag{TB16}
\]
Only \(M_n\to0\), \(\alpha_n\le M_n\), and \(K_n\to K_*>0\)
are used in this specialization. Alternatively OD28--OD31 at a
fixed \(T\) give the same convergence with their square-root
upper bound. These are adopted finite inequalities, not a
reapplication of an original-lattice asymptotic theorem to another
model.

Fix \(0<c<\sqrt3\). By (TB15), \(c/\sqrt{b_n}\) stays in a
fixed bounded interval. NP29's factor estimate gives there
\[
 C_n(t)\ge\tfrac12\gamma_c K_nt^2,
 \qquad
 \gamma_c=\frac{1-c^2/3}{(1+c^2)^3}>0.
\]
Therefore (TB16) implies relative actual-response comparison on
the entire block first-root interval.

Now take \(N_n=n\) independent copies of the \(n\)-vertex block,
and normalize their total source as in (TB3). Equations
(TB4), (TB13)--(TB15) give
\[
 \widetilde K_n\asymp n^{-1},\quad
 \widetilde b_n\asymp n^{-1},\quad
 \widetilde M_n\asymp n^{-3/4},\quad
 \widetilde W_n\asymp n^{3/4},\quad
 \widetilde M_n\widetilde W_n=1,
\]
\[
 \widetilde\varepsilon_n
   =\frac{\widetilde M_n^2}{\widetilde K_n}\asymp n^{-1/2}\to0,
 \quad
 \frac{\widetilde M_n}{\sqrt{\widetilde b_n}}
       \asymp n^{-1/4}\to0,
 \quad
 \frac{\widetilde M_n^2}{\widetilde K_n\widetilde b_n}
       \asymp n^{1/2}\to\infty.
 \tag{TB17}
\]
Nevertheless (TB7) and the block estimate prove
\[
 \boxed{\quad
 \sup_{0<t\le c/\sqrt{\widetilde b_n}}
 \left|\frac{\widetilde I_n(t)}{1-\widetilde F_n''(t)}-1\right|
       \longrightarrow0.
 \quad}
 \tag{TB18}
\]
This is a growing interval of order \(\sqrt n\). Since
\(\widetilde K_n/\widetilde b_n=K_n/b_n\) is bounded below,
its endpoint also captures a fixed positive cumulative mass.
The vanishing total Binder \(\widetilde K_n\) does not contradict
that statement: the time interval grows.

All models in this construction are ordinary finite ferromagnetic
pair Ising models with nonnegative sources. Their interaction graphs
are complete blocks and their couplings depend on \(n\). They are
neither a fixed nearest-neighbor graph nor the specified critical
free state on \(\mathbb Z^3\). No conclusion about that original
state is negated by (TB17)--(TB18).

## 5. What remains unpaid for the original lattice source

Several tempting substitutes for a new natural-clock theorem are
already established in session 3 and are not counted as new here:

* IP8--IP29 in `independent-pin-flow.md` give the full-time
  factor-two stochastic-record/variance-clock comparison and
  nearly full ordinary nonlinear mass by
  \(2W_R\sqrt{\eta_R}\), with the regression budget tending to
  zero. Here \(\eta_R=m_c(W_R\|w_R\|_\infty)\to0\).
* RP30--RP33 in `relative-pin-transport.md` already give first-root
  cumulative lower bounds of order \(K_R/b_R\), including every
  prescribed iid prefix in their stated scope, and retain the
  actual complete-current labels. The elementary consequence
  \(M_R/\sqrt{b_R}\to0\) is already recorded there.
* NF3--NF5 in `nonlinear-formation-clock.md` give the sharper
  conditional ellipse and no-logarithm single-jump bound.
  Their production upper envelope cannot be reversed into the
  missing formation lower bound.

The present investigation did not pay the denominator's complete
response-weighted mean term. OD25--OD26 retain it as
\[
 \frac{M_R^2}{1-a_R(T)}
       2\int_0^T u^2F_R'(u)^2\,du,
 \qquad a_R(T)=M_RT e^{T\|w_R\|_\infty}.
 \tag{TB19}
\]
The separate regression contribution is already small at the
physical capture scale \(T=O(W_R\eta_R)\), using
\(E(T)\le2M_RF_R'(T)+M_R^2T^2\),
\(M_RW_R=O_f(1)\), and the actual homogeneous-magnetization
upper bound. This does not remove (TB19).

The retained mixed-tensor upper is
\[
 \Pi_{ij}\le2d_id_j
       +2m_X(d_im_j+d_jm_i-H_{ij}),
 \quad H_{ij}=-\kappa_3(X,\sigma_i,\sigma_j)\ge0.
 \tag{TB20}
\]
It is session 3 PM25, before its final deletion of the negative
term. A centered cancellation or an original-lattice comparison
for this response is a concrete next target. The replication
calculation shows why a sufficient bound formed from only the
global \(M,K,b\) can lose the correct long clock, even when the
actual cumulative comparison is true.

No pointwise production theorem, full-time factor-one clock
comparison, original Binder floor, intrinsic normalization, or
conformal-limit result is claimed by this note.

## 6. Source record

- Own [ordinary-pin-asymptotics.md](ordinary-pin-asymptotics.md),
  OA6--OA12 and its finite-graph denominator/regression estimates:
  the exact ordinary process, positive balance, and the fixed-window
  estimate used in (TB16).
- Own [ordinary-pin-denominator.md](ordinary-pin-denominator.md),
  OD25--OD31 and OD39--OD41: the sufficient cumulative and root
  budgets whose non-necessity is diagnosed here.
- Own [natural-pin-time-comparison.md](natural-pin-time-comparison.md),
  NP29: the positive actual-response comparison at a small root
  multiple. Its Lee--Yang coefficients also give (TB15).
- Session 3 [independent-pin-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md),
  IP8--IP29; [relative-pin-transport.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md),
  blob `0a01230ea1766eef2bfb6fdf1ddae630dc8a819e`, RP30--RP33;
  and [nonlinear-formation-clock.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/nonlinear-formation-clock.md),
  NF3--NF5: read at the stated starting snapshot to distinguish
  the already paid capture/clock results from this investigation.
- Session 3 [pin-production-measure.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md),
  blob `6e145e66db52c39fab45df2c9d81a34486cec904`, PM25:
  the compensated tensor upper retained in (TB20).

The new calculation consists of the exact replication identities,
the explicit finite Curie--Weiss construction with its elementary
Laplace and tail estimates, and their combined counterexample to
necessity of the sufficient root budget. Unchanged input proofs
were not independently re-audited.

## Sixteenth-batch continuation: a scaling-consistent original proof

[Ordinary pin centered production](ordinary-pin-centered-production.md)
now bounds actual positive production by \(4d_id_j\) and uses
Poisson insertion to remove the denominator's global squared mean.
Its sufficient error is \(\sqrt{M_RT_R+2M_R^2/K_R}\), invariant
under this note's independent-block transformation. It pays the
original cumulative first-root comparison without the scalar budget
diagnosed here. The finite-model diagnostic remains valid; its
identified limitation is overcome by a new original-model argument.
