# Variance-loss selection recovers the original current component

Date: 2026-10-28, America/Los_Angeles (2026-10-29 UTC).
Ninth exploration batch, starting from
`main@7650dbc0ddb3a30da3bbbcfeb27668dcecea7990`.
The unit ENTRY was read in full. These are author derivations with
the inherited component activity exchange identified explicitly.
The original critical non-Gaussian conformal-limit problem is open.

## 1. Outcome and the exact record retained

Run the actual zero-field sourced-plus-vacuum deletion chain, using
the original restricted source in each current free remainder. Write
\(v_j\) for its source variance and
\(\delta_j=v_{j-1}-v_j\). The losses sum to the initial variance \(v_0\).
Conditional on the entire history, choose one step with probabilities
\(\delta_j/v_0\). Its marked component, including both internal integer
currents, has **exactly the original full-graph component law**.

This statement is stronger than an identity for source mass or vertex
visits. It retains the ordered source pair, the complete component
vertex set, and all internal current counts. It does not identify
the other components in the deletion history with the unused exterior
of an original full-graph current sample.

The proof extends the existing positive-activity exchange
[GI15][GI] to an arbitrary marked two-leg activity and telescopes it.
The frozen source and its complete used finite proof were read.
The auxiliary fixed-double-vacuum clearing experiment of [WC][WC]
is a different process; its Laplace identity is not substituted for
this deletion-history law.

A second result is a local bond-response budget over the same entire
history. It follows from the three-variable component identity and
zero-field fourth-cumulant coupling monotonicity. It retains the
actual derivative in every punctured graph and does not assume that
two-point response matrices have a deletion monotonicity they lack.

## 2. Finite free graph and arbitrary marked activity

Let H be a finite zero-field ferromagnetic pair Ising graph, with
finite nonnegative couplings. Fix \(w_x\ge0\), not all zero. In every
induced graph D keep the same internal couplings and source
\(X_D=\sum_{x\in D}w_x\sigma_x\). Set
\(v_D=\mu_DX_D^2\), and let \(Z_D\) be the zero-source current
partition function, with the factor \(2^{|D|}\) removed.

A retained record is
\(\rho=(a,b,C,\mathbf n_1|_{E(C)},\mathbf n_2|_{E(C)})\):
the ordered source marks, their complete union component C, and
both internal integer currents. Its internal activity, denoted
\(a_w(\rho)\), includes \(w_aw_b\), all original edge weights and
factorials, and the source and connectedness restrictions. A repeated
pair retains its marked vertex. All crossing current counts are zero.
The activity is independent of the containing domain once C is inside it.

For \(v_D>0\), the original component law is therefore

\[
 Q_D(\rho)=
 \mathbf1_{\{C\subset D\}}
 \frac{a_w(\rho)Z_{D\setminus C}^{\,2}}{v_D Z_D^{\,2}},
 \qquad
 \sum_{\rho:C\subset D}a_w(\rho)Z_{D\setminus C}^{\,2}
       =v_DZ_D^{\,2}.
 \tag{CO1}
\]

This is the record-resolved form of GI4 / GG4. Source pairs with zero
mass are omitted before normalization. If \(v_D=0\), use a cemetery
record with no variance loss.

Starting with \(D_0=H\), at step j draw
\(\rho_j\sim Q_{D_{j-1}}\), retain its component \(C_j\), and set

\[
 D_j=D_{j-1}\setminus C_j,\qquad
 v_j=v_{D_j},\qquad \delta_j=v_{j-1}-v_j\ge0.
 \tag{CO2}
\]

Every noncemetery step removes a positive source vertex. Hence after
at most \(m=|\{x:w_x>0\}|\) steps the source is extinct. Append
cemetery records to obtain a deterministic horizon m, with
\(v_m=0\) and \(\sum_{j=1}^m\delta_j=v_0\). The filtration
\(\mathcal F_j\) retains precisely the preceding component records
and independent auxiliary random seeds. It does not retain freshly
discarded exterior currents as if they were used at later steps.

### Occupation theorem

For every nonnegative measurable function F of the retained record,
or every bounded signed such function,

\[
 \boxed{
 E\sum_{j=1}^m\delta_j F(\rho_j)
       =v_0 E_{Q_H}F(\rho).}
 \tag{CO3}
\]

F is fixed on the common record space. It may use the original graph
H, coordinates, the source marks, or any internal current data.
It must not secretly vary with the history index or the current
remainder. An independent external probe can be included by first
conditioning on that probe and then using CO3.

For every stopping time T of the deletion history, \(0\le T\le m\),
the stronger stopped completion formula is

\[
 \boxed{
 E\sum_{j\le T}\delta_jF(\rho_j)
 +E\!\left[v_T E_{Q_{D_T}}F(\rho)\right]
 =v_0E_{Q_H}F(\rho).}
 \tag{CO4}
\]

The last summand is zero at extinction. For F nonnegative, the
loss-weighted prefix is a submeasure of \(v_0Q_H\); its missing
measure is the actual remaining-domain mixture in CO4.

## 3. Positive activity exchange and the martingale

Define, for each free remainder,

\[
 L_F(D)=\frac1{Z_D^2}
       \sum_{\rho:C\subset D}
          a_w(\rho)F(\rho)Z_{D\setminus C}^2
       =v_D E_{Q_D}F.
 \tag{CO5}
\]

For \(0\le F\le1\), \(0\le L_F(D)\le v_D\). The exact exchange
in GI15 is linear in the second component's nonnegative activity.
With that activity replaced by \(a_w(\rho)F(\rho)\), it gives

\[
 \begin{aligned}
 E_{Q_D}L_F(D\setminus C)
 &=\frac1{v_DZ_D^2}
   \sum_{\rho,\rho':C\cap C'=\varnothing}
     a_w(\rho)a_w(\rho')F(\rho')
     Z_{D\setminus(C\cup C')}^2\\
 &=\frac1{v_DZ_D^2}
   \sum_{\rho':C'\subset D}
      a_w(\rho')F(\rho')\,v_{D\setminus C'}
      Z_{D\setminus C'}^2 .
 \end{aligned}
 \tag{CO6}
\]

In the second line, sum the first component in the actual graph
\(D\setminus C'\) using CO1. All sums are positive, so Tonelli
applies to the countably many integer-current records. Repeated
marks and isolated marked vertices are already in CO1.

Subtract CO6 from CO5:

\[
 \boxed{
 L_F(D)-E_{Q_D}L_F(D\setminus C)
    =E_{Q_D}[(v_D-v_{D\setminus C})F(\rho)].}
 \tag{CO7}
\]

No pointwise domain monotonicity of \(L_F\) is asserted. Its annealed
decrement is exactly the displayed positive occupation payment.
Consequently

\[
 M_n^F=L_F(D_n)+\sum_{j\le n}\delta_jF(\rho_j)
 \tag{CO8}
\]

is a martingale. For \(0\le F\le1\), it lies between zero and \(v_0\).
The finite stopped martingale identity gives CO4; putting \(T=m\)
gives CO3. Bounded signed F follows by linearity, and arbitrary
nonnegative F by monotone convergence.

## 4. A probability selection and its exact limit

Conditionally on the history, let
\[
 P(J=j\mid\mathcal F_m)=\omega_j:=\delta_j/v_0.
\]
Then CO3 says that \(\rho_J\) has law \(Q_H\).

There is an online version that uses no estimate of future losses.
Choose \(U\) uniformly on \((0,v_0)\), independently of the chain,
and take the unique noncemetery crossing

\[
 \boxed{
 J=\inf\{j:v_j\le U\},\qquad \rho_J\sim Q_H.}
 \tag{CO9}
\]

The zero-probability boundary choices are immaterial. Conditional on
the past and no selection yet, U is uniform on \((0,v_{j-1})\);
after drawing the next component, its acceptance probability is
\(\delta_j/v_{j-1}\). The unselected component is still deleted,
and the algorithm continues in the actual free remainder.

This is an exact marginal statement. It does not make J independent
of the selected component, make the sequence iid, or remove the
small acceptance probability in a low-deficit remainder. Its
conditional mean acceptance probability is the actual local
fourth deficit \(K(D)/(2v_D^2)\).

### Pair and vertex consequence

Keeping the source-pair label in CO3 gives

\[
 \boxed{
 E\sum_j\delta_j\mathbf1_{\{(a_j,b_j)=(a,b)\}}
       =w_aw_bG_H(a,b).}
 \tag{CO10}
\]

In particular the selected pair has precisely the initial source-pair
law. It is not drawn using final-domain correlations.

Let \(c_x(D)=\mathbf1_{\{x\in D\}}\mu_D(X_D\sigma_x)\).
The inherited visit identity \(v_DQ_D(x\in C)=c_x(D)^2\), combined
with CO7, gives

\[
 \begin{gathered}
 c_x(D_n)^2+\sum_{j\le n}\delta_j\mathbf1_{\{x\in C_j\}}
       \ \text{is a martingale},\\
 \boxed{
 E\sum_j\delta_j\mathbf1_{\{x\in C_j\}}=c_x(H)^2.}
 \end{gathered}
 \tag{CO11}
\]

A vertex belongs to at most one deleted component. If \(\tau_x\)
is its deletion index, CO11 equivalently reads
\(E[\delta_{\tau_x};\tau_x\le m]=c_x(H)^2\).
It remains valid when x has zero source weight and may never be deleted.
For any deterministic nonnegative vertex weights \(\rho_x\),

\[
 \boxed{
 E\sum_j\delta_j\sum_{x\in C_j}\rho_x
       =\sum_x\rho_x c_x(H)^2.}
 \tag{CO12}
\]

For \(\rho=w\), the right side is at most \(Mv_0\), where
\(M=\max_{w_x>0}c_x(H)\). This resolves the source-occupation payment
over the whole actual history. The old one-step MC3 identity can
also be recovered from CO11 and its first-moment row identity;
its direct two-field coefficient proof remains valid.

### Exterior restoration has to be explicit

Conditioned on an original retained record \(\rho\) with component C,
the unused exterior consists of two independent zero-source currents
on the **original** graph \(H\setminus C\). Thus after CO9 one can
sample this exterior afresh, keep the crossing counts zero, and obtain
the entire original two-current experiment, including its ordered pair.

Previously deleted components and later deletion records do not supply
this exterior law. Their actual correlations across those domains
have already changed. Claims involving those historical records must
stay on the history probability space and retain their own density.
CO3 by itself does not preserve a history-dependent selection rule.

For an independent native probe S, CO3 does preserve the event
\(S\cap C\ne\varnothing\), because S can be conditioned on first.
This pays all such intersections, including revisits after the first
one, with their exact variance-clock weights. The resulting original
collision and selection-information estimates are developed in
[native-revisit-budget.md](native-revisit-budget.md).

## 5. Bounded adaptive magnetic guidance

The exact identity is proved for the zero-field deletion kernel.
There is also a useful, weaker transfer to the actual adaptive
two-leg field Palm kernels already treated in CF.

Under either history law, continue to use the **zero-field**
variance loss \(v_D-v_{D\setminus C}\) to define the selection
probabilities \(\omega_j\). These remain positive and sum to one.
Use the same independent U as a postprocessing kernel. Let
\(\widehat Q_H^\pi\) be the law of the selected marked internal
record under fields \(0\le t_j\le T\), chosen before each draw.
If b bounds the original nearest inverse squared Lee--Yang zero
and \(bT^2<1\), the CF history comparison and contraction under
postprocessing give

\[
 \boxed{
 \|\widehat Q_H^\pi-Q_H\|_{\rm TV}
 \le\frac12\left[
     T^2\sqrt{\frac{2K_H}{3}}
     +\frac{K_HT^4}{12(1-bT^2)}
            \right].}
 \tag{CO13}
\]

The compared records are the retained internal current records;
the discarded ghost and exterior microstates are not silently added.
The same statement can include an independent original probe.
For fixed bounded source variance and \(T^4K_H\to0\), the error
vanishes without a deletion-count factor.

This generic total-variation error need not be \(o(K_H)\).
It cannot transfer a Binder-sized rare-event mass relatively without
additional control. Nor is the selection here based on a putatively
monotone positive-field susceptibility: the positive weights in
CO13 are explicitly the original zero-field variance decrements.

## 6. A bond-resolved response budget over the whole history

This is a separate exact extension of the mixed calculation in MC.
Fix a physical bond \(e=\{x,y\}\) with distinct endpoints. In every
free remainder D containing both endpoints, differentiate its own
spin measure with respect to its actual bond coupling \(J_e\),
holding the source coefficients fixed. Define

\[
 \begin{split}
 K_D&=-\kappa_{4,D}(X_D),\\
 h_e(D)&=\partial_{J_e}v_D
          =\operatorname{Cov}_D(X_D^2,\sigma_x\sigma_y),\\
 \ell_e(D)&=\partial_{J_e}K_D,\qquad
 L_e(D)=c_x(D)c_y(D)+\tfrac12h_e(D).
 \end{split}
 \tag{CO14}
\]

Set \(h_e,\ell_e,L_e\) to zero if either endpoint is missing;
\(K_D\) keeps its original definition in every remainder. GKS
and the zero-field fourth sign give
\(0\le h_e(D)\le2c_x(D)c_y(D)\). Thus

\[
 c_x(D)c_y(D)\le L_e(D)\le2c_x(D)c_y(D).
 \tag{CO15}
\]

Theorem 1 of [Camia--Jiang--Newman][CJN], applied at zero field and
contracted with the nonnegative original source, gives
\(\ell_e(D)\ge0\). Repeated source marks are within that theorem.
No positive-field fourth-cumulant sign is used.

For one actual deletion in D write
\[
 \delta=v_D-v_{D\setminus C},\quad
 r_z=c_z(D)-c_z(D\setminus C),\quad
 \eta_e=G_D(x,y)-G_{D\setminus C}(x,y)\ge0.
\]
The two-point function is zero-extended at removed endpoints.
Put \(u_z=-\kappa_{4,D}(X_D,X_D,X_D,\sigma_z)\).
The exact coefficient relations needed below are

\[
 \begin{split}
 E_{Q_D}r_z&=u_z/(2v_D),\\
 \kappa_{4,D}(X_D,X_D,\sigma_x,\sigma_y)
     &=h_e(D)-2c_x(D)c_y(D),\\
 \kappa_{6,D}(X_D,X_D,X_D,X_D,\sigma_x,\sigma_y)
     &=4[c_x(D)u_y+c_y(D)u_x]-\ell_e(D).
 \end{split}
 \tag{CO16}
\]

The first identity is MC3. To obtain the other two, differentiate
\(\mu_{hX_D}(\sigma_x\sigma_y)\) twice or four times in h and use
\[
 \mu_{hX_D}(\sigma_x\sigma_y)
 =\operatorname{Cov}_{hX_D}(\sigma_x,\sigma_y)
    +m_x(h)m_y(h),\qquad
 m_z(h)=c_z(D)h-u_z h^3/6+O(h^5).
\]
The left derivatives are \(\partial_{J_e}v_D\) and
\(\partial_{J_e}\kappa_{4,D}(X_D)=-\ell_e(D)\).

Apply the same complete-component switching identity to the fields
\(hX_D+s\sigma_x+t\sigma_y\). For their pressure difference
\(\Delta F=F_D-F_{D\setminus C}\),
\[
 \partial_h^2F_D/v_D=E_{Q_D}e^{-2\Delta F}.
\]
The coefficient of \(h^2st\) on the right is
\[
 E_{Q_D}\!\left[
   2\delta\eta_e+4r_xr_y
   -\{\kappa_{4,D}(X_D,X_D,\sigma_x,\sigma_y)
       -\kappa_{4,D\setminus C}(X_{D\setminus C},
                    X_{D\setminus C},\sigma_x,\sigma_y)\}
            \right].
\]
Missing spin directions contribute zero. The corresponding coefficient
on the left is the sixth cumulant in CO16 divided by \(2v_D\).
Use the first identity in CO16 and
\[
 c_x(D)c_y(D)-c_x(D\setminus C)c_y(D\setminus C)
 =c_x(D)r_y+c_y(D)r_x-r_xr_y.
\]
Collecting the terms gives the positive local balance

\[
 \boxed{
 L_e(D)-E_{Q_D}L_e(D\setminus C)
 =E_{Q_D}[\delta\eta_e]+\frac{\ell_e(D)}{4v_D}.}
 \tag{CO17}
\]

The intermediate difference
\(h_e(D)-h_e(D\setminus C)\) was retained algebraically; its sign
was not assumed. This is why the particular combination \(L_e\)
in CO14 is used.

Consequently, with
\(\eta_{e,j}=G_{D_{j-1}}(x,y)-G_{D_j}(x,y)\), the process

\[
 L_e(D_n)+\sum_{j\le n}
       \left[\delta_j\eta_{e,j}
            +\frac{\ell_e(D_{j-1})}{4v_{j-1}}\right]
 \tag{CO18}
\]

is a martingale. A quotient at source extinction is defined as zero.
Its expectation telescopes at the deterministic terminal horizon:

\[
 \boxed{
 E\sum_j\delta_j\eta_{e,j}
 +\frac14 E\sum_{j:v_{j-1}>0}
       \frac{\ell_e(D_{j-1})}{v_{j-1}}
 =c_x(H)c_y(H)+\frac12h_e(H)
 \le2c_x(H)c_y(H).}
 \tag{CO19}
\]

Both summands are nonnegative. This controls the actual thermal
fourth response at one physical bond throughout the entire random
deletion history, rather than at one selected domain. Deterministic
nonnegative bond weights can be summed in CO19. A freely
history-adapted choice among many different bonds has not been paid
by a single-bond initial bound.

In the prescribed critical source family, for a fixed number of
specified bonds whose endpoints have positive source weight,
\[
 E\sum_j\frac{\ell_e(D_{j-1})}{v_{j-1}}
       \le8M_R^2=o(B_R).
 \tag{CO20}
\]
This uses the already proved \(M_R^2/B_R\to0\), with free
outer-volume exhaustion first. It does not estimate the sum over
an increasing number of bonds, or prove that the total collective
thermal response is small.

## 7. Original-model limit and the remaining geometry

The proofs above are finite identities for the actual restricted
source. For each fixed critical lattice scale, the compact source
has finite support and the number of noncemetery steps is uniformly
bounded by that support size. Keep the original infinite-state
normalization and exhaust finite free outer boxes first.

CO3--CO4 may be retained directly as equalities between finite
experiments. If a bounded component observable has a separately
justified one-step limiting law, the same equality identifies its
loss-weighted occupation limit. This statement does not construct
a unique infinite-domain deletion history or pass an arbitrary
complete-component event by local weak convergence alone.
CO19--CO20 have the same ordered finite-experiment interpretation.

The exact occupation theorem supplies a legal original-law average
for arbitrary internal component observables, including interactions
with an independent native probe. It does not make every selected
history component an original sample, or prove that a geometrically
chosen component has a bounded density relative to the variance-loss
selection. The latter comparison is the substantive selection
obligation, quantified in the companion revisit note.

No positive Binder floor, fixed pure-power amplitude, full-sequence
limit or conformal covariance follows from the occupation identity.

## 8. Source and derivation ledger

* [GI][GI], frozen at
  `ad44e35149b82033b1705c47aabe30227b469c73`, blob
  `8a5a65b50d980cc717788342717e306dc9b0dcea`: GI4 gives the
  complete internal activity; **GI15** gives the positive two-component
  exchange used in CO6. Its exact formula, not only its
  supermartingale inequality, is the inherited input. The new use is
  arbitrary marked two-leg test activity and the complete-history
  stopped occupation formula.
* [GG][GG], same frozen commit, blob
  `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`: GG4 and GG7--GG8
  retain the full exterior partition square and allow the nonuniform
  nonnegative ghost fields used in CO16--CO17. The previously read
  complete proofs and the precise finite passages were used.
* [WC][WC], same frozen commit, blob
  `00033e30d872de8bd93b3873be65ddfb92379d20`: read in full to
  distinguish its fixed-double-vacuum clock experiment and actual
  source-deletion stopping bound from the record-resolved CO3.
  No bibliographic priority claim is made.
* [MC](mixed-current-budget.md), published at
  `e04d90de706a4a82e89c797d242ee8eb73fbcca2`: the original
  two-field identity and first-moment row coefficient used in CO16.
* [CF](cascade-field-stability.md): the actual retained-history
  magnetic comparison used only in CO13, with its stated field
  window and record scope.
* [CJN][CJN], Theorem 1, reopened in the primary text: zero-field
  coupling monotonicity of the alternating even Ursell function,
  including repeated marks. It pays \(\ell_e\ge0\), not the sign
  of a difference of conditional response matrices.

No numerical calibration or independent audit was added. The new
claims are the marked occupation/selection result and the explicit
mixed bond-response balance; their algebra and normalization are
given above.

[GI]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/green-interaction-transfer.md
[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[WC]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-clock-source-mass.md
[CJN]: https://arxiv.org/html/2207.12247v2
