# Averaged source-deletion balance at the actual reveal posterior

Date: 2026-10-29 UTC. Starting published main: `2b4400ed76ca5dc281ce0b6d05c7d4be92691549`; own preceding batch: `63d2fe9ad0417a97d6245f1f8e890bfe9ee7383d`. ENTRY.md was reread in full. These are author derivations without an independent audit.

The actual reveal martingale, its binary innovation denominator, and its nonnegative physical covariance product are inherited from ER22/ER30 of `work/retained-response-13.md` and RI19/RI20 of `work/retained-response-15.md`. Their needed statements were read. Section 2 below rewrites that existing identity in phase coordinates; it is not claimed as a new reveal theorem. The new development is its source-deletion resolution through monotone couplings of the actual conditional overlap laws, the averaged harmonic balance certificate, and the finite obstruction to the preceding worst-case energy route.

## 1. The deterministic LI energy can already demand a Binder floor

Work on an arbitrary finite free zero-field ferromagnetic graph with a nonzero source \(X=\sum_iw_i\sigma_i\), \(w_i\ge0\). Write
\[
C=EX^2,\quad F=\frac{3C^2-EX^4}{2}=C^2\delta_X,\quad
G_{ij}=E\sigma_i\sigma_j,\quad K=G\circ G,
\]
and let \(\widehat G\) be the correlation matrix with all couplings doubled. Put \(\widehat g=\widehat Gw\), \(W=\sum_iw_i\). The exact deterministic oscillation profile \(d\) is the one in LI8 of `work/overlap-source-18.md`.

The all-plus assignment of \(q_{-i}\) gives
\[
d_i\ge w_i^2+E_{V,2J}X^2
-E_{V\setminus\{i\},2J}\left(\sum_{x\ne i}w_x\sigma_x\right)^2.
\]
Expanding the source variance and applying GKS to the remaining correlations proves
\[
\boxed{d_i\ge2w_i\widehat g_i,\qquad
d^{\mathsf T}Kd\ge4(w\circ\widehat g)^{\mathsf T}K(w\circ\widehat g).}
\tag{AR1}
\]
All terms are finite-model quantities, and entrywise nonnegativity of \(K\) justifies the second inequality.

Suppose, for this finite model and source, that
\[
\widehat g_i\ge m^2W\qquad\text{whenever }w_i>0.
\tag{AR2}
\]
Weighted Cauchy–Schwarz gives
\[
C^2=\left(\sum_{i,j}w_iw_jG_{ij}\right)^2
\le W^2\sum_{i,j}w_iw_jG_{ij}^2
=W^2w^{\mathsf T}Kw.
\]
Consequently
\[
\boxed{d^{\mathsf T}Kd\ge4m^4C^2.}
\tag{AR3}
\]
In particular, a uniform LI certificate \(d^{\mathsf T}Kd\le4LF\) in this regime already implies
\[
\boxed{\delta_X\ge m^4/L.}
\tag{AR4}
\]
Thus that deterministic energy estimate cannot be presented as an inexpensive auxiliary bound under a uniformly ordered doubled-source hypothesis: it already contains a non-Gaussian lower bound. AR1–AR4 are finite-model implications. No assertion about infinite-volume free-state long-range order, nor its uniform transfer to a finite exhaustion with growing sources, is used here. Any application of AR2 to the prescribed model must pay those precise hypotheses separately.

## 2. The inherited reveal budget in phase coordinates

For the original independent replicas define
\[
q_i=\sigma_i\tau_i,\quad
M(q)=E[X^2\mid q],\quad T(q)=E[XX'\mid q],\quad
U=M+T,\quad V=M-T,
\quad N=ET^2,\qquad R_X=N/C^2.
\tag{AR5}
\]
Under the actual conditional law,
\(U=2C_+(q)\), \(V=2C_-(q)\), where \(C_\pm\) are the free doubled-coupling source variances in the two sign domains. Thus \(U\) is increasing, \(V\) is decreasing, and
\[
EU=EV=C,\qquad F=-\operatorname{Cov}(U,V),\qquad
N=\operatorname{Var}T.
\]

Reveal all overlap coordinates in any fixed order. A nonanticipating adaptive choice of the next coordinate is also allowed if it uses only the past record and spin-independent auxiliary randomness. At every history, the conditional law is the original overlap law conditioned on the revealed coordinate values; its FKG property persists. The choice of order is not an additional observation of unobserved spins.

At a current history \(\mathcal H\), with next site \(i\), set
\[
p=P(q_i=+1\mid\mathcal H),
\]
\[
u=E[U\mid\mathcal H,q_i=+1]-E[U\mid\mathcal H,q_i=-1]\ge0,
\]
\[
v=E[V\mid\mathcal H,q_i=-1]-E[V\mid\mathcal H,q_i=+1]\ge0.
\tag{AR6}
\]
Full support gives \(0<p<1\). Conditional FKG gives the indicated signs. Let a sum over reveal steps include the expectation over their histories, and write \(\eta=p(1-p)\). The existing binary martingale innovation formula becomes
\[
\boxed{
F=\sum E[\eta uv],\qquad
N=\frac14\sum E[\eta(u+v)^2],\qquad
\operatorname{Var}M=\frac14\sum E[\eta(u-v)^2].
}
\tag{AR7}
\]
Indeed the martingale differences of \(U\) and \(V\) are respectively
\((1_{\{q_i=+1\}}-p)u\) and
\(-(1_{\{q_i=+1\}}-p)v\). Orthogonality of different martingale steps proves AR7. The square and the product concern the actual conditional means, after the future overlap and geometry have been averaged. This is exactly the order of projection retained in RI19–RI20.

## 3. A monotone coupling resolves the predictable phase increments

Fix one history and next site. The two future conditional overlap laws obtained by pinning \(q_i\) to plus or minus are stochastically ordered. To see this, apply conditional FKG to any increasing function of the future coordinates and to \(q_i\). A monotone coupling can be constructed by common-uniform single-site heat-bath updates under the two boundary values: their update probabilities are ordered by the lattice condition, and a stationary coupled law has the required marginals.

Let \((q^-,q^+)\) be any such coupling, including the same past pins and the opposite pins at \(i\), so \(q^-\le q^+\). Flip its disagreement coordinates from minus to plus in a chosen order, giving a path of intermediate overlap assignments. At a flip of vertex \(j\), use the exact LI free-domain source-variance costs
\(\Delta_j^+(s)\) and \(\Delta_j^-(s)\), evaluated at that path's current background \(s\). The increments are
\[
\Delta U=2\Delta_j^+(s),\qquad
-\Delta V=2\Delta_j^-(s).
\tag{AR8}
\]
All these are conditional kernels of the original spin model at explicitly specified overlap assignments. The coupling is auxiliary; neither it nor its path is revealed to the observer.

For a sampled path let
\(A_{\rm path}=\sum_j\Delta_j^+\) and
\(B_{\rm path}=\sum_j\Delta_j^-\), summing only its disagreement flips. Define
\[
A=E_{\rm coup}A_{\rm path},\qquad
B=E_{\rm coup}B_{\rm path},\qquad S=A+B.
\]
Telescoping proves the exact source-preserving identities
\[
\boxed{u=2A,\qquad v=2B,\qquad
F=4\sum E[\eta AB],\qquad N=\sum E[\eta S^2].}
\tag{AR9}
\]
Although the individual path costs depend on the coupling and flip order, their two expected sums \(A,B\) are fixed by the actual conditional means in AR6.

One may equivalently use two independent paths under this *same conditional coupling at the same history*: \(AB=E_{{\rm coup}^{\otimes2}}[A_{{\rm path},1}B_{{\rm path},2}]\). This is an exact two-path expression for the physical payment. It does not replace the common history by independent global current samples, and does not remove any posterior likelihood.

## 4. An averaged microscopic balance certificate

For each history and its chosen coupling define
\[
h=E_{\rm coup}\sum_{j\in\mathrm{disagreement}}
\frac{4\Delta_j^+\Delta_j^-}{\Delta_j^++\Delta_j^-},
\tag{AR10}
\]
where the summand is zero when both costs vanish. There are no deterministic suprema over overlap assignments in this expression.

Apply Cauchy–Schwarz to the measure consisting of the coupling probability and the counting measure on its disagreement flips. It gives
\[
(A-B)^2\le
S\,E_{\rm coup}\sum_j
\frac{(\Delta_j^+-\Delta_j^-)^2}{\Delta_j^++\Delta_j^-}
=S(S-h).
\]
Therefore
\[
\boxed{4AB\ge Sh,\qquad
F\ge\mathfrak H:=\sum E[\eta S h],\qquad
N=\sum E[\eta S^2].}
\tag{AR11}
\]
The harmonic averaging in AR10 is a lower certificate, not an equality. It can lose payment when plus-phase costs and minus-phase costs occur on different flips or different coupled paths. The exact product in AR9 is retained as the stronger target.

For \(S>0\) set \(b=h/S\in[0,1]\), and set \(b=0\) when \(S=0\). Define the odd-innovation energy measure on steps and histories by
\[
d\nu_N=\frac{\eta S^2}{N}\,dP.
\]
Then
\[
\boxed{E_{\nu_N}b\ge\gamma>0
\quad\Longrightarrow\quad F\ge\gamma N,
\qquad R_X\le\gamma^{-1}\delta_X.}
\tag{AR12}
\]
A useful weaker sufficient condition permits bad histories. If for some \(\gamma_0>0\), \(0\le\varepsilon<1\),
\[
\sum E[\eta S^2 1_{\{b<\gamma_0\}}]\le\varepsilon N,
\]
then
\[
\boxed{R_X\le[\gamma_0(1-\varepsilon)]^{-1}\delta_X.}
\tag{AR13}
\]
These criteria are genuinely averaged under the actual conditional reveal experiment. A history may have arbitrarily poor pointwise balance if it carries sufficiently little odd innovation energy. Their uniform hypotheses are not proved here for the growing original critical sources.

## 5. A positive part of the new budget is already paid

The two variance insertion costs always satisfy
\[
\Delta_j^+\ge w_j^2,\qquad \Delta_j^-\ge w_j^2.
\tag{AR14}
\]
This follows by starting with an isolated source spin of weight \(w_j\), then adding its nonnegative couplings; GKS increases every remaining source correlation and supplies nonnegative cross terms. For numbers \(a,b\ge c\ge0\),
\(4ab/(a+b)\ge2c\). Hence AR10 implies
\[
h\ge2E_{\rm coup}\sum_{j\in\mathrm{disagreement}}w_j^2.
\]
Let \(L_w(q)=\sum_jw_j^2q_j\). The right-hand side is exactly
\(E[L_w\mid\mathcal H,q_i=+1]-E[L_w\mid\mathcal H,q_i=-1]\).
Since \(S\) is the analogous predictable increment of \(T\), Doob covariance gives
\[
\boxed{
\mathfrak H\ge\operatorname{Cov}(T,L_w)
=\sum_jw_j^2(EX\sigma_j)^2.
}
\tag{AR15}
\]
The last equality is original replica independence:
\(E[Tq_j]=E[XX'q_j]=(EX\sigma_j)^2\).
This lower bound pays a concrete part of the averaged microscopic certificate uniformly on every graph and for every reveal order and monotone coupling.

The resulting lower bound on \(F\) is not claimed as a new correlation inequality. It is weaker than the inherited rooted GHS input CY21: writing \(g_j=EX\sigma_j\), that input gives
\(-\kappa_4(X,X,X,\sigma_j)\ge2g_j^3\), and summation yields
\[
F\ge\sum_jw_jg_j^3\ge\sum_jw_j^2g_j^2,
\]
because \(g_j\ge w_j\). The new statement in AR15 is that this paid quantity sits inside \(\mathfrak H\), the particular conditional source-deletion budget, rather than merely below the total deficit. It does not imply \(\mathfrak H\ge\sum_jw_jg_j^3\), and no such strengthening is asserted.

## 6. A fully paid calibration, with its covariance limitation

Suppose a source profile obeys the explicit componentwise inequality
\[
\widehat Gw\le\Lambda w,\qquad\Lambda\ge1.
\tag{AR16}
\]
Source-free disconnected components may first be omitted. On any remaining connected source-bearing component, AR16 forces all weights to be positive. LI9 and GKS give, in every conditional domain and every microscopic flip,
\[
w_j^2\le\Delta_j^\pm\le(\widehat Gw)_j^2\le\Lambda^2w_j^2.
\]
Thus the ratio of the two nonzero costs lies between \(\Lambda^{-2}\) and \(\Lambda^2\), and
\[
\frac{4\Delta_j^+\Delta_j^-}{(\Delta_j^++\Delta_j^-)^2}
\ge\frac{4\Lambda^2}{(1+\Lambda^2)^2}.
\]
The same bound holds for \(h/S\) after summation and conditional averaging. AR12 proves
\[
\boxed{R_X\le\frac{(1+\Lambda^2)^2}{4\Lambda^2}\,\delta_X.}
\tag{AR17}
\]
This is a paid application of the averaged phase mechanism and has no dependence on graph size or cycle count. It is not a new route around the collective-mode difficulty: the positive supervector inequality AR16 bounds the Perron eigenvalue of \(\widehat G\) by \(\Lambda\) on every source-bearing component. Since \(\widehat G\) is symmetric and entrywise nonnegative, this also bounds its \(\ell^2\) operator norm. The theorem therefore remains a bounded-covariance calibration. No AR16 hypothesis is supplied for the prescribed critical source family.

## 7. What source-aware reveal order can and cannot supply here

Before any reveal, global overlap flip exchanges \(U\) and \(V\), so the first predictable increments are exactly balanced. More explicitly, revealing site \(i\) first gives
\[
p=\tfrac12,\qquad u=v=2g_i^2,
\qquad F_{\rm first}=N_{\rm first}=g_i^4.
\tag{AR18}
\]
This is the inherited one-overlap query identity. Choosing a first site with large \(g_i\) improves this paid initial piece, but says nothing uniform about the suffix energy.

A source-first order can leave precisely unbalanced suffix histories. Once all nonzero-weight source sites have been revealed plus, \(V\) is identically zero for every remaining overlap configuration. Every later increment then has \(v=0\), although the conditional plus-domain variance can still change when an unrevealed connector is revealed. Such histories have positive probability in every finite full-support model. Their possible odd variance must be charged to earlier physical payment; it cannot be omitted from an averaged ratio criterion.

The exact bookkeeping makes this issue explicit. Put
\[
N_0=\sum E[\eta S^2 1_{\{AB=0\}}],
\qquad d\nu_F=\frac{4\eta AB}{F}\,dP.
\]
On \(AB>0\), let \(r=A/B\). Then
\[
\boxed{\frac NF=\frac{N_0}{F}
+\frac14E_{\nu_F}\left(r+2+r^{-1}\right).}
\tag{AR19}
\]
Dropping \(N_0\) would discard genuine innovation energy. The odd-energy formulation AR12–AR13 automatically includes those histories as zero-balance contributions.

No general proof is supplied that a source-last order, a largest-weight-first order, or a source-current-guided adaptive order controls these bad histories. An order may be chosen adaptively without invalidating AR7–AR15, but a uniform balance or bad-energy estimate still has to be proved for that rule. Global flip symmetry alone only exchanges the two phase increment distributions; equality of their square moments does not bound their positive cross moment.

## 8. Status and precise next input

AR1–AR4 prove the finite obstruction to using the deterministic LI energy as an easy bound in an ordered doubled-source regime. AR7 is the inherited actual reveal covariance budget in phase notation. AR8–AR15 resolve it into averaged, original-source free-domain insertion costs along a monotone coupling of the actual future overlap laws, give a harmonic lower certificate, and identify a nonzero source-weighted part of that certificate already paid on every graph. AR17 supplies an explicit bounded-covariance calibration. AR19 retains the zero-physical-payment innovation histories that a naive ratio argument would miss.

The useful unpaid target is now an energy-weighted estimate such as AR12 or AR13 for a specified reveal rule and its actual conditional monotone couplings, or a direct bound on the stronger product \(AB\) in AR9. Averaging microscopic costs before taking the physical product is not interchangeable with the exact conditional product, and the harmonic estimate is recorded only in its proved lower-bound direction.

No independent source-current law is identified with this common-history conditional experiment. No free-state long-range-order assertion, averaged Lipschitz inequality without its measure, critical Binder lower bound, or conformal-limit conclusion is claimed. The GKS/GHS, query, and reveal identities retain their inherited attributions above; the finite doubled-source obstruction was supplied by the root contributor and is proved here as joint development rather than an independent audit.
