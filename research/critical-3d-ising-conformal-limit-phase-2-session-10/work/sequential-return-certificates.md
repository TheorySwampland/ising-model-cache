# Sequential return certificates and the scope of the initial-law ceiling

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@72fac8dfd3ce22046613bbb7708529c565556f4f`.
The complete ENTRY, repository guide, inputs, and the relevant CP, CR,
RC and FT response interfaces were read. This is new exploration
using those inherited identities, not an independent review of them.
No old spin sum or checker was rerun.

## 1. Outcome

The short-return ceiling in TT18--TT22 applies to a determinant
certificate based on **one initial complement law**. It does not
apply unchanged after the certificate is restarted in the actual
updated pair laws. This note makes the distinction quantitative.

For any valid reduced return matrix L, add its positive pairs in
any order, keeping the restricted source fixed. The binary identity
already proved in CR6 gives an exact first-response sum
`S_L=sum_j alpha_j ell_j`. Its difference from the entire reduced
fourth-defect gain satisfies the new uniform consequence

\[
 \boxed{\quad
 0\le I_{\rm red}(L)-S_L
       \le6\tau_* M_H^2v_H\le6M_H^2v_H.
 \quad}
 \tag{SR1}
\]

Here `M_H` bounds the original source rows at **all** terminal sites,
`v_H` is the original source variance, and `tau_*<=1` bounds the
transmission of each virtual update. The bound is independent of
the number of corridors, their ordering, and their finite aggregate
couplings. With the inherited original critical diffuse source,
`M_R^2=o(B_R)`, so this approximation loses only `o(B_R)` uniformly
over the selected component and return geometry.

Every response in S_L belongs to its own updated reduced law. It
cannot be replaced by the response in the initial complement without
another estimate. Thus SR1 is a useful certificate interface, not a
proof of a response lower bound in the critical model.

There is an explicit original finite example where this distinction
matters. A connected component in a homogeneous
`2 x 766 x 2` free prism admits 256 selected returns, all between
adjacent complement spins. On the whole current coupling enclosure,
their sequential certificate exceeds **four thirds of the ceiling
for every one-initial-law determinant certificate on those same
pairs**, including arbitrary simultaneous weakening. It also captures
more than 99 percent of the exact reduced-graph gain. The original
prism has 3,064 spins; its full partition function is not computed.
The proof uses a physical lower graph and exact pair algebra.

Finally, restarting CP's determinant certificate along a fine mesh
is complete at each fixed finite graph. Its error is bounded
explicitly by `61 W^4 A^2 |mesh|`. This gives a finite approximation
cost; its growth is not an all-scale complexity theorem.

## 2. Fix the original component before the sequence

Use RC's original finite free graph H and nonnegative source

\[
 X=\sum_xw_x\sigma_x,\qquad
 v_H=E_HX^2,\qquad
 M_H=\max_{x\in H}E_H(X\sigma_x).
 \tag{SR2}
\]

For a realized original sourced-plus-vacuum current component C,
keep its actual induced free complement `D=H\setminus C` and
restricted source `Y=X_D`. The component is sampled once. Neither
the sequence nor the optimization below reweights or resamples it.

Choose any finite CP/TT/FT return construction with induced matrix L:
paths, three-terminal patches, or private copies with the physical
edge budgets of FT3. Its exact pair reduction gives

\[
 0\le I_{\rm red}(L):=
       \mathscr D_{D+L}(Y)-\mathscr D_D(Y)
       \le I_C,
 \qquad \mathscr D=-\kappa_4.
 \tag{SR3}
\]

All original bonds in D remain present. Arbitrary componentwise
weakening of L is safe by ferromagnetic comparison in the reduced
pair model. A partially restored reduced model need not itself be
a nearest-neighbor cubic graph; it is bounded by the final reduced
law and then by the original physical law. This is enough for the
source-row comparisons below.

Enumerate the distinct unordered pairs with positive aggregate
coupling as `e_j={u_j,v_j}`, `1<=j<=m`. Put

\[
 L^{(j)}=\sum_{i\le j}L_{e_i}(e_{u_i}e_{v_i}^T+e_{v_i}e_{u_i}^T),
 \qquad \nu_j=\mu_{D+L^{(j)}},\quad \nu_0=\mu_D.
 \tag{SR4}
\]

An ordering may depend on C and the source; all statements are
pointwise after that choice. For the jth increment define, in the
law immediately before it,

\[
 \begin{split}
 \tau_j&=\tanh L_{e_j},\qquad
 g_j=\nu_{j-1}(\sigma_{u_j}\sigma_{v_j}),\qquad
 \alpha_j=\frac{\tau_j}{1+\tau_jg_j},\\
 h_j&=\operatorname{Cov}_{\nu_{j-1}}(Y^2,
                              \sigma_{u_j}\sigma_{v_j}),\\
 \ell_j&=6\nu_{j-1}(Y^2)h_j
       -\operatorname{Cov}_{\nu_{j-1}}(Y^4,
                              \sigma_{u_j}\sigma_{v_j}).
 \end{split}
 \tag{SR5}
\]

GKS gives `h_j>=0`; CJN's zero-field pair-coupling monotonicity gives
`ell_j>=0`. These are true moments of the stated intermediate law,
not moments assembled from separate extrema or the original-current
conditional distribution.

The inherited binary-tilt identity CR6 yields exactly

\[
 \begin{split}
 \delta v_j&=\nu_jY^2-\nu_{j-1}Y^2=\alpha_jh_j\ge0,\\
 \mathscr D_{\nu_j}(Y)-\mathscr D_{\nu_{j-1}}(Y)
       &=\alpha_j\ell_j+3(\delta v_j)^2,\\
 S_L:=\sum_j\alpha_j\ell_j,&\qquad
 I_{\rm red}(L)=S_L+3\sum_j(\delta v_j)^2.
 \end{split}
 \tag{SR6}
\]

No new binary identity is claimed here. The new application is to
the whole class of integrated and split return networks, with the
original source normalization and the bounds below retained.

## 3. Uniform original-source payment for all virtual updates

For any terminal x, GKS, the exact reduction, and FT's identification
comparison give

\[
 \nu_j(Y\sigma_x)
 \le\mu_{D+L}(Y\sigma_x)
 \le E_H(Y\sigma_x)
 \le E_H(X\sigma_x)\le M_H.
 \tag{SR7}
\]

For FT's private copies, apply the same comparison before integrating:
increase the source-free ties to infinity and then restore the
unused physical couplings. There is no source on a copied site.
Every normalized terminal moment has the stated finite limit.

The ordinary fourth-Ursell sign for positive source weights gives

\[
 \begin{split}
 h_j&=2\nu_{j-1}(Y\sigma_{u_j})
             \nu_{j-1}(Y\sigma_{v_j})
       -D_{\nu_{j-1}}(Y,Y,\sigma_{u_j},\sigma_{v_j})\\
 &\le2M_H^2.
 \end{split}
 \tag{SR8}
\]

Together with `alpha_j<=tau_j<=tau_*<=1`, this implies

\[
 0\le\delta v_j\le2\tau_*M_H^2,
 \qquad
 \sum_j\delta v_j
   =\mu_{D+L}Y^2-\mu_DY^2\le v_H.
 \tag{SR9}
\]

Therefore

\[
 3\sum_j(\delta v_j)^2
       \le3\max_j\delta v_j\sum_j\delta v_j
       \le6\tau_*M_H^2v_H,
 \tag{SR10}
\]

proving SR1. In contrast with the original physical-edge bound in
CR30, no upper bound `L_e<=beta_c` is needed: many parallel paths
may give a much larger aggregate virtual bond. Its transmission is
still below one. The coefficient 6 pays this entire enlarged class.

### Critical normalized consequence

Keep the inherited weights
`w_(R,x)=f(x/R)/sqrt(Var_mu sum_y f(y/R)sigma_y)`.
Then the original infinite-state variance is one. At a fixed R,
finite free outer boxes satisfy `v_H<=1`, and all their source rows
are at most the original all-site quantity M_R. Consequently,
for every selection and ordering in every realized finite component,

\[
 0\le I_{\rm red}(C)-S(C)\le6M_R^2=o(B_R).
 \tag{SR11}
\]

The error remains valid after the unchanged original-current
expectation and the ordered outer exhaustion. Thus the normalized
mean of the exact reduced gain and of its current-law first-response
sum differ by a quantity tending to zero after division by B_R.
This is an equivalence of lower-amplitude targets at the Binder scale,
not a proof that either target is positive uniformly in R.

The original response budget RC3 still applies because
`0<=S(C)<=I_C`. For example,

\[
 E_{\mathbb Q}S\ge\theta K_H
 \quad\Longrightarrow\quad
 \frac{K_H}{v_H^2}\ge\frac{3\theta^2}{25}.
 \tag{SR12}
\]

The missing premise is the lower expectation of the *updated*
responses. Merely selecting many returns or knowing their initial
responses does not supply it.

### A fixed-coefficient version for moment certificates

Since `0<=g_j<=1`,

\[
 \frac{\tau_j}{1+\tau_j}\le\alpha_j\le\tau_j.
\]

The explicitly weighted certificate

\[
 \boxed{\quad
 T_L:=\sum_j\frac{\tau_j}{1+\tau_j}\ell_j
       \le S_L\le I_C,
 \qquad
 T_L\ge\frac{I_{\rm red}(L)-6\tau_*M_H^2v_H}{1+\tau_*}.
 \quad}
 \tag{SR13}
\]

has no unknown correlation in its coefficients. Each ell is the
degree-at-most-three ordinary-moment polynomial from CP19/CR32 in
its own stated physical pair model. Thus independent valid moment
certificates for the several intermediate models can be added.
One must still retain their physical couplings, source coefficients,
and product-target qualifications. The sum is not a single
initial-law LP objective.

## 4. Restarting determinant certificates is complete at finite volume

This section gives a quantitative version that restores a whole
matrix in each step rather than one pair at a time. Fix a finite
pair-ferromagnetic D, the same nonnegative source Y, and matrix L.
Set

\[
 \nu_s\propto e^{sZ}\mu_D,\qquad
 Z=\sum_{u<v}L_{uv}\sigma_u\sigma_v,\quad
 A=\sum_{u<v}L_{uv},\quad W=\sum_xw_x,
 \quad a(s)=\frac d{ds}\mathscr D_{\nu_s}(Y)\ge0.
 \tag{SR14}
\]

For a partition `0=s_0<...<s_m=1`, let `delta_j=s_(j+1)-s_j`,
`G_j` be the actual covariance at s_j, and
`T_j=G_j^(1/2)L G_j^(1/2)`. Applying CP14 separately in each new
initial law gives

\[
 \Gamma_j=\delta_j a(s_j)
  \int_0^{\min\{1,\|\delta_jT_j\|_{\rm op}^{-1}\}}
          \det(I-r\delta_jT_j)^{3/2}\,dr,
 \qquad
 0\le\sum_j\Gamma_j\le I_{\rm red}(L).
 \tag{SR15}
\]

If the matrix is zero the corresponding certificate is zero. Every
factor in SR15 is recomputed in its actual intermediate law; no
monotonicity of ell across distinct updates is assumed.

For `delta_j A<=1/4`, the whole integral to one is admissible.
Indeed `P_j=tr(T_j)/2<=A`, `||T_j||_HS<=2A`, and CP11 gives

\[
 \begin{split}
 \int_0^1\det(I-r\delta_jT_j)^{3/2}dr
 &\ge1-\frac32\delta_j A
            -\frac{\delta_j^2A^2}{1-2\delta_jA}\\
 &\ge1-2\delta_jA.
 \end{split}
 \tag{SR16}
\]

Use `exp(-x)>=1-x` and integrate the linear and quadratic upper
terms for the Gaussian logarithmic partition cost. The last
inequality is exactly `delta_jA<=1/4`. No PSD assumption on T_j
is inserted.

For completeness, bounded-spin differentiation gives uniform
finite constants along the path. From `|Y|<=W`, `|Z|<=A`,
`|d E F/ds|<=2||F||_infinity A`, and
`|d^2 E F/ds^2|<=6||F||_infinity A^2`, one obtains

\[
 0\le a(s)\le14W^4A,
 \qquad |a'(s)|\le66W^4A^2.
 \tag{SR17}
\]

For the second constant, differentiate
`3(EY^2)^2-EY^4` twice. The three contributions are bounded by
`24W^4A^2`, `36W^4A^2`, and `6W^4A^2`. These are finite
uniform bounds, not asymptotic estimates of critical responses.

Combining SR16--SR17 with the first-order integral remainder gives

\[
 \boxed{\quad
 0\le I_{\rm red}(L)-\sum_j\Gamma_j
       \le61W^4A^2\sum_j\delta_j^2
       \le61W^4A^2|\mathrm{mesh}|.
 \quad}
 \tag{SR18}
\]

The constant is `66/2+2*14=61`. Hence the supremum over finite
partitions of the restarted determinant sums equals the full
reduced gain. The sums need not be claimed monotone under every
refinement; the displayed limit and error are enough. At fixed
graph this is a finite approximation theorem. In growing graphs,
W and A can be large, and no critical uniform cost bound follows.
The exact single-pair ledger SR6 avoids this mesh error but still
requires its updated source responses.

## 5. A connected original component with many short returns

For an integer `m>=2`, take the full homogeneous free prism

\[
 H_m=\{0,1\}\times\{0,\ldots,3m-3\}\times\{0,1\}.
 \tag{SR19}
\]

It has `12m-8` original spins and `24m-20` original nearest-neighbor
bonds, all at beta. Retain

\[
 D_m=\{(0,3j,0),(1,3j,0):0\le j<m\},\qquad C_m=H_m\setminus D_m.
 \tag{SR20}
\]

The actual induced complement D_m consists of m independent dimers.
C_m is connected: its complete top layer is connected, and every
remaining bottom-layer site attaches to it. For each j choose the
three-bond corridor

\[
 (0,3j,0)\to(0,3j,1)\to(1,3j,1)\to(1,3j,0).
 \tag{SR21}
\]

All interiors lie in C_m and are disjoint; every original edge is
used at most once. Delete the other edges touching C_m, keeping
all dimers in D_m. The lower graph is m independent original
four-spin squares, plus source-free isolated spins. Let Y be the
sum of the `2m` retained terminal spins. Each square induces

\[
 \lambda=\operatorname{atanh}(t^3),\quad
 \tau=t^3,\quad
 g_0=t,\quad
 \ell_0=(16+24t)(1-t^2),\quad h_0=2(1-t^2).
 \tag{SR22}
\]

These are CP20--CP21's inherited exact pair formulas. No square
spin sum is rerun. Because the reduced laws remain products of
dimers, adding another pair does not alter the next pair's ell
or h: cumulants and variances add across independent components.

This C_m can also occur as a complete component of the original
finite current experiment. Give the original source positive weight
at a site of C_m as well as the desired terminal weights. Choose
the repeated source mark at that site, set the cut currents to
zero, and put even positive currents on a spanning tree of C_m.
This is a positive-weight sourced-plus-vacuum configuration with
component C_m. No useful lower bound on its probability is asserted.

### One initial law has a uniform ceiling

Allow any aggregate weakening `0<=lambda_j<=lambda` on these same
m endpoint pairs. In the original product-dimer complement,

\[
 a=\ell_0\sum_j\lambda_j,\qquad
 P=t\sum_j\lambda_j.
\]

The full determinant ceiling TT18 therefore gives, when a pair is
used,

\[
 \boxed{\quad
 \Gamma_{\rm one\ initial\ law}\le\frac a{3P}
                  =\frac{\ell_0}{3t}.
 \quad}
 \tag{SR23}
\]

The zero choice has certificate zero. Thus optimizing the simultaneous
weakening in this selected-pair family does not remove the ceiling.
The statement concerns these pairs; it is not an upper bound on
certificates from other, longer corridors present in H_m.

### Restarting retains an extensive first response

The sequential certificate and exact reduced gain are instead

\[
 \begin{split}
 S_m&=m\frac{t^3}{1+t^4}\ell_0,\\
 I_{\rm red,m}
       &=S_m+3m\left[\frac{t^3}{1+t^4}h_0\right]^2,\qquad
 I_{C_m}\ge I_{\rm red,m},\\
 \frac{S_m}{\ell_0/(3t)}&=\frac{3m t^4}{1+t^4}.
 \end{split}
 \tag{SR24}
\]

The ratio increases linearly with m at any fixed positive t. Since
every endpoint pair has a direct bond in D_m, all are uniformly
short returns. Their accumulated staged first response is not
bounded by the one-initial-law constant in SR23.

For `m=256`, on the improved certified interval
`2043/10000<=t<=1/4`, the new exact arithmetic proves

\[
 \boxed{\quad
 S_{256}>\frac43\frac{\ell_0}{3t},\qquad
 S_{256}>\frac{99}{100}I_{\rm red,256}.
 \quad}
 \tag{SR25}
\]

The first follows from monotonicity of `t^4/(1+t^4)` and the exact
positive lower-endpoint numerator
`(9m-4)t_-^4-4`. The resulting ratio is greater than `1.3356072`.
For the second,

\[
 \frac{I_{\rm red,m}-S_m}{S_m}
  =\frac{12t^3(1-t^2)}{(1+t^4)(16+24t)}
  \le\frac{12t_+^3}{16+24t_-}<\frac1{99}.
 \tag{SR26}
\]

These arguments cover the whole interval; endpoint diagnostics are
not the proof of the signed response comparisons. At its endpoints,
S_256 is about `43.6502` and `82.1790`, while the ceiling in SR23
is about `32.6819` and `27.5` respectively. The full original prism
response may be larger than the reduced gain.

Refining each virtual pair update into 2, 4, 8, or 16 increments
is also recorded with exact fractions. The linear sum increases
and the positive quadratic gap decreases, because subdividing a
nonnegative variance increment decreases the sum of its squares.
All intermediate pair moments belong to their actual updated law.

The comparison is homogeneous in the fourth power of a common
source normalization, so its ratios are unchanged by such a
normalization. This long thin prism and its selected source are
not the original growing isotropic critical profile. SR25 therefore
demonstrates a certificate mechanism, not a critical Binder floor.

## 6. New data, remaining input, and sources

The new [checker](sequential-return-certificate.py) and
[report](sequential-return-certificate.json) verify the 3,064-site
geometry and its connected original component, every edge budget,
the rational uniform comparisons, and exact current-law refinements.
No original large-volume partition function is evaluated, and no
unchanged spin enumeration is repeated. From this unit:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/sequential-return-certificate.py
```

The new certificate passed. SR18's analytic error estimate and
SR11's critical asymptotic statement retain their displayed inputs;
the script is not an independent proof of those arguments.

The practical next target is a physically valid lower certificate
for the updated responses in SR5 or SR13, with an original-current
mean large enough for SR12. Reinitializing a formal covariance or
response table without the actual intermediate couplings is not
permitted. The sequential construction removes a particular global
normalization loss; it does not supply the missing response evolution
or the occurrence probability of the needed geometry.

Dependencies and attribution:

* [CR](collective-response-flow.md), CR5--CR8: the exact binary
  response identity and its endpoint-balanced form, inherited here.
  CR29--CR31 provide the earlier physical-edge source-row budget;
  SR7--SR11 extend its payment to all valid integrated/split returns.
* [CP](corridor-response-reduction.md), CP3--CP19: physical reduction,
  determinant and source-response formulas; CP20--CP21: the exact
  pair formulas used without another spin sum.
* [TT](three-terminal-response.md), TT18--TT22: the one-initial-law
  determinant ceiling. SR23 preserves its scope; SR24--SR26 show
  why it cannot be promoted to a ceiling on sequential certificates.
* [FT](four-terminal-response.md), FT3--FT8: physical edge budgets,
  source-free identification, and admissible overlapping patches.
* [RC](collective-response-certificate.md), RC1--RC3 and RC10:
  the unchanged original component law and response-amplitude budget.
* [PG](precision-gluing-execution.md), PG3 and PG26--PG28:
  the improved rational coupling enclosure used in SR25.

The full conformal-limit proposition and the all-scale Binder
lower bound remain open.
