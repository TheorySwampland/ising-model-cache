# Local observations decouple from the normalized macroscopic field

Date: 2026-10-28, America/Los_Angeles. Twelfth exploration batch.
Starting main: b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
Preceding own-unit publication: 5246e077dba8354740739c7d0d27eec7e71ed3ac.
Status: author derivations, with inherited inputs stated below; no
independent audit, formal certification, or priority claim.

## 1. Result for the original Ising model and the physical quartic model

Let \(\mu\) be either the original critical free nearest-neighbor Ising
law, with \(\xi_x=\sigma_x\), or the actual critical free quartic law
at a fixed \(g>0\), with \(\xi_x=\phi_x\). These are separate models,
each at its own critical coupling. Choose a fixed nonnegative smooth
compact bump \(f_0\), at least one on a unit cube, and define
\[
 V_R=\mu\!\left(\sum_x f_0(x/R)\xi_x\right)^2,\qquad
 \Phi_R(f)=V_R^{-1/2}\sum_x f(x/R)\xi_x,\qquad R\ge1.
 \tag{LD1}
\]
The normalization is the actual zero-source variance, kept fixed
throughout each comparison.

Fix a finite microscopic window W. For Ising allow any local function
with \(|F|\le1\). For quartic spins one may more generally take
\[
 |F(\phi_W)|\le
       \Psi(\phi_W)=\exp\!\left(t\sum_{v\in W}|\phi_v|^s\right),
       \qquad t\ge0,\quad 0<s<4 .
 \tag{LD2}
\]
All constants below may depend on this fixed envelope and window.
For every fixed finite family of real Schwartz functions and every
fixed moment order, the new finite-current theorem [PR] gives
\[
 \boxed{\quad
 \sup_{|F|\le\Psi}
 \left|
   \mu\!\left(F\prod_{j=1}^n\Phi_R(f_j)\right)
       -\mu(F)\mu\!\left(\prod_{j=1}^n\Phi_R(f_j)\right)
 \right|
       \le C_{n,W,\mathbf f,\Psi,\zeta} R^{-\zeta},
       \qquad 0<\zeta<1/6 .
 \quad}
 \tag{LD3}
\]
For Ising the notation \(\Psi=1\) is understood; every fixed bounded
envelope can be absorbed in the constant.

This pays asymptotic independence of the macroscopic field and a fixed
microscopic physical record. In particular an arbitrary bounded local
Ising defect, or an arbitrary local subquartic quartic defect, leaves
the full variance-normalized field law asymptotically unchanged.
The conclusion holds without choosing a scaling-limit subsequence.
It compares two laws at the **same** R; it does not prove that either
law converges as R changes.

Sections 5--7 turn LD3 into complete finite source comparisons and
Wasserstein comparison in a fixed negative Hermite norm. No uniform
power rate for these whole-source or whole-field comparisons is
claimed from the fixed-order constants in LD3.

## 2. Normalization and moment inputs

Write \(G(x,y)=\mu(\xi_x\xi_y)\). The physical part of [PC],
PC4--PC7, using [DCP], gives the three-dimensional susceptibility
bound \(cN^{4/3}\le\chi_N\le CN^2\). Its derivation uses the physical
two-point function, MMS, the infrared bound, and DCP's lower bound.
It applies at every fixed quartic \(g>0\); PC's separate large-g
physical/own-sign comparison is not used here. The same derivation
applies to the original Ising model. Cube overlap and comparison
with the bump in LD1 give
\[
        cR^{13/3}\le V_R\le CR^5,\qquad
        0\le G(x,y)\le C(1+|x-y|)^{-1}.
 \tag{LD4}
\]
These are bounds, not a critical exponent or a fixed pure-power
normalization.

The physical multiplicity-correct Wick bound in [QCP], and its
ordinary Ising version, give
\[
 \mu(\xi_{z_1}\cdots\xi_{z_{2m}})
      \le\sum_{\pi\ {\rm pairing}}\prod_{\{i,j\}\in\pi}G(z_i,z_j).
 \tag{LD5}
\]
Labels are retained at coincident sites. All even source moments are
nonnegative. For positive coefficients this gives the Gaussian
moment bound; for signed coefficients take their absolute values
before summing LD5.

Here is the required uniform source envelope, including its spatial
norm. Put
\[
 \|f\|_{\mathcal H}=\|\langle z\rangle^4 f(z)\|_{H^2(\mathbb R^3)}.
\]
Weighted Sobolev evaluation bounds \(|f(z)|\) by
\(C\langle z\rangle^{-4}\|f\|_{\mathcal H}\). Divide the lattice into
macroscopic cubes of side comparable to R. The variance of the spin
sum in each cube is bounded by a fixed multiple of \(V_R\), using
stationarity, nonnegative correlations, and containment in a
translated finite collection of reference cubes. Minkowski and the
summable cube weights give the same bound for absolute coefficients.
Consequently, for every \(p\ge2\),
\[
 \|\Phi_R(f)\|_{L^p(\mu)}
      \le C\sqrt p\,\|f\|_{\mathcal H},\qquad
 \mu e^{a\Phi_R(f)}\le
             \exp(Ca^2\|f\|_{\mathcal H}^2),\quad a\in\mathbb R.
 \tag{LD6}
\]
This is the physical-field part of the source estimate used in [CS],
spelled out to avoid importing its additional own-sign assumptions.
It holds for absolute sampled coefficient profiles as well.
QMC/PR19 gives every fixed moment of the local envelope \(\Psi\).
Hölder therefore gives uniform mixed bounds with that envelope and
any fixed number of normalized fields.

The new local input is PR3 for quartic spins, and PR26 for Ising.
For every fixed even remote source packet A of mass at most \(2k\),
it says, uniformly over its positions outside \(B_L\),
\[
 \sup_{|F|\le\Psi}
       |\mu(\xi_A F)-H_A\mu(F)|
       \le C_{k,W,\Psi,\eta}(1+L)^{-\eta}H_A,
       \qquad 0<\eta<1/3 .
 \tag{LD7}
\]
It is the relative factor \(H_A\) and the uniform packet quantifier
that permit summing over all macroscopic source locations.

## 3. Even field moments: remote packets and a small inner region

Set \(L=\lfloor R^{1/2}\rfloor\), increasing it at finitely many small
R if necessary to contain W and PR's fixed insertion paths. Write
\[
 \Phi_R(f_j)=Y_{j,R}+Z_{j,R},\qquad
 Y_{j,R}=V_R^{-1/2}\sum_{x\notin B_L}f_j(x/R)\xi_x.
 \tag{LD8}
\]
The inner term obeys, for every fixed p,
\[
       \|Z_{j,R}\|_p
       \le C_{p,f_j}L^3V_R^{-1/2}
       \le C_{p,f_j}R^{-2/3}.
 \tag{LD9}
\]
This follows by the triangle inequality and the uniform one-site
moment bound. It does not assume independence of nearby spins.

Let n be even. Expand the product of the Y terms in its labeled
source locations, apply LD7, and sum absolute coefficients. The sum
of the resulting \(H_A\) terms is bounded by a fixed even moment of
the normalized source with coefficient profile
\(\sum_j|f_j(x/R)|\), hence by LD5--LD6. The result is
\[
 \sup_{|F|\le\Psi}
 \left|\mu(F\prod_jY_{j,R})-\mu(F)\mu(\prod_jY_{j,R})\right|
       \le C_{n,W,\mathbf f,\Psi,\eta}L^{-\eta}.
 \tag{LD10}
\]
All sums can first be finite. The absolute-coefficient moment bound
pays their limit, even when Schwartz sources have infinite support.

Expand the difference between the full product and the remote
product as a telescoping sum. Each term has at least one Z factor.
Hölder, LD6, LD9, and the local envelope moments bound its expectation,
with or without F, by \(CR^{-2/3}\). Thus for even n the left side
of LD3 is at most \(C(R^{-\eta/2}+R^{-2/3})\).

## 4. Odd moments: a local-to-macroscopic correlation cost

Odd source packets have zero zero-field moment, so division by their
moment in LD7 would be invalid. A different estimate is needed.

For quartic spins expand F into its local Walsh coefficients as in
PR15. If A is an odd list of n physical source occurrences, only
odd subsets \(B\subset W\) contribute to \(\mu(\phi_A F)\).
Put \(C=A+\mathbf1_B\), which is an even labeled source packet.
The exact positive-current representation gives
\[
 \mu(\phi_A s_B f_B(r_W))
    =H_C E_{\nu^C}\!\left[\frac{f_B(r_W)}{\prod_{v\in B}r_v}\right].
 \tag{LD11}
\]
This identity remains valid if some occurrences of A lie in W.
Conditional on the complete current, the radial exponent at v is
\(d_v+C_v\). At a vertex of B it is at least one; in fact parity
makes it at least two. Lowering that exponent by one gives the
moment ratio \(M_{d_v+C_v-1}/M_{d_v+C_v}\le K_g\).
The lowered radial kernel is stochastically smaller. Since \(\Psi\)
is increasing in every radius, QMC's fixed-total-source moment
bound gives
\[
 \sup_{|f_B|\le\Psi}
 \left|E_{\nu^C}\frac{f_B(r_W)}{r_B}\right|
       \le K_g^{|B|}E_{\nu^C}\Psi
       \le C_{g,n,W,\Psi}.
 \tag{LD12}
\]
There is no singular-amplitude loss and no restriction on the
positions of A in this bound. For Ising LD11--LD12 simply say that
each Walsh coefficient is bounded; all amplitudes equal one.

Therefore, for either model,
\[
 \sup_{|F|\le\Psi}|\mu(\xi_A F)|
       \le C_{n,W,\Psi}
          \sum_{\substack{B\subset W\\|B|\ {\rm odd}}}H_{A+B}.
 \tag{LD13}
\]
Apply Wick to each moment on the right. Every pairing of an odd
number of remote labels and an odd number of local labels contains
at least one cross pair. For \(u\in W\), LD4 and Schwartz decay give
\[
 \ell_{j,R}(u)
 :=V_R^{-1/2}\sum_x|f_j(x/R)|G(x,u)
       \le C_{f_j,W}R^2V_R^{-1/2}
       \le C_{f_j,W}R^{-1/6}.
 \tag{LD14}
\]
After summing the source positions, each remote/remote pair is
bounded by LD6, each local/local pair by the fixed on-site moment,
and every remote/local pair by LD14. The number of pairings is
fixed. At least one LD14 factor is present, while any additional
ones are uniformly bounded. Hence
\[
 \sup_{|F|\le\Psi}
       \left|\mu\!\left(F\prod_{j=1}^n\Phi_R(f_j)\right)\right|
       \le C_{n,W,\mathbf f,\Psi}R^{-1/6},
       \qquad n\ {\rm odd}.
 \tag{LD15}
\]
The unperturbed odd moment is zero. Combining LD10 and LD15,
with \(2\zeta<\eta<1/3\), proves LD3. The proof keeps the odd
moment channel rather than assigning it a nonexistent positive
source denominator.

## 5. Complete finite magnetic sources and local experiments

Let \(T_R=(\Phi_R(f_1),\ldots,\Phi_R(f_m))\) and let K be a fixed
compact subset of \(\mathbb C^m\). LD3 and the Gaussian moment
envelope imply
\[
 \boxed{\quad
 \sup_{h\in K}\sup_{|F|\le\Psi}
 \left|\mu(F e^{h\cdot T_R})-\mu(F)\mu(e^{h\cdot T_R})\right|
       \longrightarrow0 .
 \quad}
 \tag{LD16}
\]
Here is the summation justification. By Hölder and LD6,
\(\mu(\Psi |h\cdot T_R|^n)\le C(C_K\sqrt n)^n\), uniformly in R.
After division by \(n!\), these bounds form a summable series.
The same bounds control the unweighted exponential and its product
with \(\mu F\). For a fixed Taylor degree, LD3 controls every
coefficient uniformly over F and h; then remove the uniformly
summable tail. Cauchy estimates on a larger compact set give
convergence of all fixed source derivatives. No assertion about
growth of the constants in LD3 is needed.

For real h set \(d\mu_{R,h}=e^{h\cdot T_R}d\mu/Z_R(h)\).
Jensen gives \(Z_R(h)\ge1\), since the unperturbed source is centered.
Variation duality applied to LD16 proves
\[
 \sup_{h\in K\cap\mathbb R^m}
           \|(\mu_{R,h})_W-\mu_W\|_\Psi\longrightarrow0.
 \tag{LD17}
\]
This includes nonsmooth local amplitude and sign observations under
the complete actual macroscopic magnetic sources, not just their
Taylor polynomials.

Let a local potential B satisfy the uniform subquartic envelope
of PR21 in the quartic model, or \(\|B\|_\infty\le M\) in Ising.
Write \(d\mu^B=e^B d\mu/\mu e^B\), and keep LD1's original
normalization. The normalizers \(\mu e^B\) have a uniform positive
lower bound and finite upper bound. Taking \(F=e^B\) in LD3 and
LD16 gives, uniformly over this entire family,
\[
 \begin{split}
 \left|\mu^B\!\left(\prod_{j=1}^n\Phi_R(f_j)\right)
             -\mu\!\left(\prod_{j=1}^n\Phi_R(f_j)\right)\right|
       &\le C R^{-\zeta},\quad \zeta<1/6,\\
 \sup_{h\in K}
       |\mu^B e^{h\cdot T_R}-\mu e^{h\cdot T_R}|
       &\longrightarrow0 .
 \end{split}
 \tag{LD18}
\]
At real h, both source normalizers are bounded away from zero
uniformly on fixed source compacts. Indeed their source means are
uniformly bounded by Hölder and LD6, and Jensen applies. Their
log-normalizers and all fixed real source derivatives therefore
converge as well. These are complete source experiments with the
actual locally modified prior.

## 6. A fixed space for the complete random distributions

Let \(h_\alpha\), \(\alpha\in\mathbb N_0^3\), be the standard real
Hermite basis and define
\[
 \|u\|_{-m}^2
   =\sum_{\alpha\in\mathbb N_0^3}
       (1+|\alpha|)^{-2m}|u(h_\alpha)|^2.
 \tag{LD19}
\]
Denote the resulting separable Hilbert space of distributions by
\(\mathscr H_{-m}\). Multiplication by a coordinate and a coordinate
derivative shift Hermite indices with coefficients of order
\((1+|\alpha|)^{1/2}\). The norm \(\mathcal H\) in LD6 contains
at most four coordinate multiplications and two derivatives.
Thus \(\|h_\alpha\|_{\mathcal H}\le C(1+|\alpha|)^3\).

Minkowski applied to the square norm, LD6, and the \(O(n^2)\)
number of three-dimensional indices of total order n give
\[
 \sup_R\big\|\|\Phi_R\|_{-6}\big\|_{L^p(\mu)}
       \le C\sqrt p,\qquad p\ge2.
 \tag{LD20}
\]
Indeed the summand after the square-moment bound has order
\((1+n)^{-12+6}\), and including the number of indices leaves
a summable \((1+n)^{-4}\). Hölder gives every fixed moment of the
same norm under the local-defect family, uniformly in B.
The inclusion \(\mathscr H_{-6}\hookrightarrow\mathscr H_{-7}\)
is compact. These estimates give uniform tightness in the latter
space and uniform moments of every fixed order.

They also give a direct mode-tail bound in that space: if \(P_J\)
retains indices of total order at most J, then
\[
 \sup_R\|(I-P_J)\Phi_R\|_{L^p(\mu;\mathscr H_{-7})}
       +\sup_{R,B}\|(I-P_J)\Phi_R\|_{L^p(\mu^B;\mathscr H_{-7})}
       \longrightarrow0
       \quad (J\longrightarrow\infty).
 \tag{LD21}
\]
This follows either by the same summable series or by one extra
negative Hermite weight. It is not a change of field normalization.

## 7. Full-field invariance and asymptotic independence

For every fixed \(p\ge1\), the following complete field comparison
now follows:
\[
 \boxed{\quad
 \sup_B W_p^{\,\mathscr H_{-7}}\!
       \left(\mathcal L_{\mu^B}(\Phi_R),
             \mathcal L_\mu(\Phi_R)\right)
          \longrightarrow0,\qquad R\longrightarrow\infty .
 \quad}
 \tag{LD22}
\]
To see that it is uniform, suppose otherwise and choose a sequence
of R and permitted B witnessing a fixed positive distance. For each
finite collection of Hermite coordinates, LD18 identifies every
subsequential characteristic function of the two marginal laws.
The exponential envelope ensures moment determinacy and uniform
integrability of every fixed coordinate moment. Tightness from
LD20 and the mode-tail bound LD21 then identifies the same possible
limit in \(\mathscr H_{-7}\). Higher uniform norm moments turn this
weak comparison into \(W_p\) comparison.

One can make the last step directly: project to finitely many modes,
truncate to a compact coordinate ball, and couple two sufficiently
fine finite partitions with their limiting matching probabilities.
The unmatched mass has vanishing p-cost by the higher moment bound.
Finally LD21 pays the omitted modes. This gives the contradiction
without assuming that the original field sequence has a unique limit.

There is also an actual independence statement. Equip
\(\mathbb R^W\times\mathscr H_{-7}\), or
\(\{\pm1\}^W\times\mathscr H_{-7}\), with the sum of its usual
coordinate metric and Hilbert metric. Then
\[
 W_p\!\left(
   \mathcal L_\mu(\xi_W,\Phi_R),
   \mu_W\otimes\mathcal L_\mu(\Phi_R)\right)\longrightarrow0
       \quad\hbox{for every fixed }p\ge1 .
 \tag{LD23}
\]
LD16, applied to bounded local characteristic functions F, identifies
the product law along every joint subsequential limit of finitely
many field modes and the local vector. Local spin moments and
LD20--LD21 pay the same tightness and p-cost argument. This is
independence in the stated macroscopic topology, with all fixed
mixed field moments controlled by LD3.

Finally let \(\mu^B_{R,h}\) be the actual simultaneous local and
macroscopic source tilt, proportional to \(e^{B+h\cdot T_R}d\mu\).
Uniform exponential envelopes, LD16 and its derivatives, and the
positive real normalizers give
\[
 \sup_B\sup_{h\in K\cap\mathbb R^m}
 W_p^{\,\mathscr H_{-7}}\!
       \left(\mathcal L_{\mu^B_{R,h}}(\Phi_R),
             \mathcal L_{\mu_{R,h}}(\Phi_R)\right)
          \longrightarrow0 .
 \tag{LD24}
\]
The proof is the same finite-mode argument, using the converging
tilted characteristic functions and higher tilted norm moments.
Every potential and every source normalizer is retained.

## 8. What this advances and what it does not

The new point is the passage from relative local response to **all
remote even packets** to actual macroscopic mixed moments, followed
by complete finite magnetic sources and a whole-distribution metric.
The odd packet channel is paid separately in LD11--LD15. A distant
two-point response alone would not establish LD18 or LD22.

The original critical Ising model is covered directly, through PR's
ordinary-current specialization; no quartic universality bridge is
used for that conclusion. For quartic spins the result concerns the
physical field at its own actual variance. The companion [CI] separately
proves fixed physical/own-sign scalar matching for every fixed g>0,
using LD4--LD6 and LD19--LD21 only for the physical moment and
Hermite-space bounds. Its current-limit and endpoint arguments supply
the additional identification; the local-defect argument here does not
substitute for those steps.

The local window and its defect envelope stay fixed. There is no
uniformity for an extensive or growing-support interaction, or a
critical thermal retuning. The metric in LD22--LD24 is a fixed weak
distribution norm; a full microscopic total-variation comparison is
not asserted. Complete source convergence is qualitative because
the fixed-order PR constants have not been bounded uniformly in the
number of remote source labels.

Neither the unchanged-law comparison between two different scales,
the fixed pure-power amplitude, a non-Gaussian limiting field, nor
the full conformal-limit target follows. The result pays a genuine
cross-prior comparison for a specified infinite-dimensional family
of finite local defects. It does not pay O1's spatial contraction
for critically evolving extensive actions.

[PR]: pinned-current-physical-response.md
[PC]: block-projection-closure.md
[QCP]: quartic-current-projection.md
[QMC]: quartic-multisource-comparison.md
[CS]: continuous-score-source-flow.md
[DCP]: https://arxiv.org/html/2404.05700v2
[CI]: quartic-current-limit-identification.md
