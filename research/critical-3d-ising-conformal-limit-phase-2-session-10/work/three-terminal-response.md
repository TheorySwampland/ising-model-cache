# Three-terminal reductions and the cost of an existing return

Date: 2026-10-29 (America/Los_Angeles). Read baseline:
`main@2b532354e5aa6f78bc9cc850e06634421e28062e`.
The repository guide, complete unit entry, inputs, CP and the relevant
RC arguments were read. These are new author derivations and a new
finite calculation, not an independent review of the adopted inputs.
Other units remain read-only.

## 1. Outcome

The exact corridor mechanism extends from two terminals to **three**.
Any finite zero-field ferromagnetic patch with at most three retained
terminal spins has an exact ferromagnetic pair action after its
source-free interior is integrated. Arbitrary cycles inside a patch
are allowed. Consequently the existing CP determinant certificate
applies to collections of three-terminal patches, and more generally
to a lower graph admitting an interior elimination order in which
every eliminated vertex has at most three current neighbors.

This is the familiar zero-field star--triangle mechanism, derived
explicitly below and connected to the original-current certificate;
no novelty of the elementary transformation is claimed. The new
finite cubic-tripod calculation retains three channels sharing a
central spin that disjoint two-terminal paths cannot retain together.
Its simple response certificate improves the best one-path version
by at least `45/16` throughout the rigorous critical enclosure.

There is also a stronger limitation on the whole determinant
certificate, not just CP's simplified bound. If the selected terminal
pairs already have free-complement correlation at least `g_*>0`,
then, with the notation defined below,

\[
 \boxed{\Gamma_{\det}\le\frac{16}{3g_*}\,vM^2.}
 \tag{TT1}
\]

The number of patches does not enter. Under the inherited all-site
row estimate `M_R^2/B_R -> 0`, adding arbitrarily many excursions
whose terminal pairs have uniformly short existing paths in the
actual complement cannot supply an order-`B_R` certificate. The
useful geometry must retain pairs with weak connectivity in that
complement, or use additional response information beyond the
initial-coefficient determinant certificate.

Neither patch abundance nor the required normalized response is
proved here. The full conformal-limit problem remains open.

## 2. Exact integration with at most three retained terminals

Use the actual finite graph and source of CP2. A current component
`C` is realized under the original law; `D=H\C` is its induced free
complement and `X_D` is the unchanged nonnegative source restricted
to `D`. Let

\[
 I_C=\mathscr D_H(X_D)-\mathscr D_D(X_D),
 \qquad \mathscr D_G=-\kappa_{4,G}.
 \tag{TT2}
\]

Choose patches with pairwise disjoint interiors contained in `C`
and terminal sets contained in `D`. Each terminal set has at most
three **distinct physical sites**. Terminal sets may overlap. Keep
all original edges inside `D`, retain the chosen patch edges, and
delete every other edge touching `C`. Patch edges have at least one
interior endpoint; original `D` edges are already retained separately.
This is a physical lower pair-ferromagnetic graph. Fourth-Ursell
monotonicity gives the same lower comparison as CP3.

Consider one patch with exactly three terminals `1,2,3`. Normalize
its terminal weight by a spin-independent constant so that its
uniform average over terminal assignments is one. The zero-field
spin-flip symmetry and the Walsh expansion give exactly

\[
 W(s_1,s_2,s_3)=1+a s_1s_2+b s_1s_3+c s_2s_3,
 \quad
 a=G_{12}^{\rm patch},\ b=G_{13}^{\rm patch},\ c=G_{23}^{\rm patch}.
 \tag{TT3}
\]

The correlations are in the isolated **free patch** with all three
terminals summed. They are not the correlations after the patch is
joined to `D`. Finite couplings give strictly positive weights

\[
 A=1+a+b+c,\quad B=1+a-b-c,\quad
 C_0=1-a+b-c,\quad E=1-a-b+c.
 \tag{TT4}
\]

The even function `log W` on three spins contains only a constant
and three pair terms. Its exact coefficients are

\[
 \boxed{
 J_{12}=\tfrac14\log\frac{AB}{C_0E},\qquad
 J_{13}=\tfrac14\log\frac{AC_0}{BE},\qquad
 J_{23}=\tfrac14\log\frac{AE}{BC_0}.}
 \tag{TT5}
\]

These coefficients are nonnegative. For example
`AB-C_0 E=4(a-bc)`, and GKS applied to the two products
`sigma_1 sigma_3` and `sigma_2 sigma_3` gives `a>=bc`.
The other two cases follow by permutation. Thus no general claim
that marginalization preserves a pair Hamiltonian is needed:
the count of the retained spins and spin-flip symmetry make it exact.
For two terminals the formula is `J=atanh G_12`; one or zero
terminals contribute only a constant.

Integrating the selected disjoint interiors makes the patch factors
multiply. All constants cancel from normalized source moments.
For each unordered pair of distinct physical vertices in `D`, sum
every induced coefficient into a nonnegative coupling `L_uv`, with
`L_uu=0`. Repeated pairs are aggregated, and existing `D` bonds are
increased by that total. The resulting source law is precisely the
ordinary zero-field pair model `D+L`, so

\[
 I_C\ge\mathscr D_{D+L}(X_D)-\mathscr D_D(X_D).
 \tag{TT6}
\]

Both CP14 and CP1 now apply without change. In particular, with

\[
 T=G_D^{1/2}L G_D^{1/2},\quad
 P=\tfrac12\operatorname{tr}T,\quad
 a(L)=\sum_{u<v}L_{uv}\ell^D_{uv}(X_D),
\]

\[
 I_C\ge a(L)\int_0^{b_T}\det(I-sT)^{3/2}\,ds
 \ge\frac{a(L)}{16\max\{1,P+\|T\|_{\rm HS}\}},
 \quad b_T=\min\{1,\|T\|_{\rm op}^{-1}\}.
 \tag{TT7}
\]

The rightmost inequality follows from the same shorter integration
interval used in CP16. At `T=0` the response is zero and the usual
limiting convention applies. The actual free-complement source,
its rows, and the original law of `C` are retained. Choosing a patch
family separately from each realized component does not change that
law. No occurrence probability is supplied by this pointwise theorem.

## 3. A tripod and an allowed sequence of eliminations

First integrate the degree-two vertices of three disjoint arms that
meet only at one central spin and have three distinct terminal sites.
Let the arm transmissions be

\[
 r_i=\prod_{e\text{ in arm }i}\tanh J_e,\qquad 0\le r_i<1.
\]

The remaining central spin gives TT3 with
`a=r_1 r_2`, `b=r_1 r_3`, `c=r_2 r_3`. Therefore

\[
 \boxed{
 J_{12}=\frac14\log
 \frac{(1+r_1r_2)^2-r_3^2(r_1+r_2)^2}
      {(1-r_1r_2)^2-r_3^2(r_1-r_2)^2}.}
 \tag{TT8}
\]

The denominator and numerator are positive, as products of the
positive terminal weights. Put them equal to `V` and `U`, respectively.
The exact identity `U-V=4r_1r_2(1-r_3^2)` gives

\[
 \tanh J_{12}=
 \frac{4r_1r_2(1-r_3^2)}{(\sqrt U+\sqrt V)^2}
 \ge r_1r_2(1-r_3^2),
 \tag{TT9}
\]

because `sqrt U<=1+r_1r_2` and `sqrt V<=1-r_1r_2`.
Also `J_12<=atanh(r_1r_2)`: the ratio in TT8 decreases as
`r_3^2` increases, since
`(r_1+r_2)^2/(1+r_1r_2)^2 >=
(r_1-r_2)^2/(1-r_1r_2)^2`. Equivalently this follows by
cross multiplication, whose nonnegative difference is
`4r_1r_2(1-r_1^2)(1-r_2^2)`.

Thus

\[
 r_1r_2(1-r_3^2)\le J_{12}\le\operatorname{arctanh}(r_1r_2).
 \tag{TT10}
\]

The third arm suppresses the *direct induced coefficient* between
the other two terminals; naively adding the three two-terminal path
couplings would overcount. With homogeneous original bonds in the
critical enclosure and nonempty arms of lengths `l_i`, a rational
joint lower matrix is obtained from

\[
 J_{ij}\ge t_-^{l_i+l_j}(1-t_+^{2l_k}),
 \qquad t_-=101/500,\quad t_+=1/4.
 \tag{TT11}
\]

Each entry may subsequently be decreased in the reduced pair model
by ordinary coupling monotonicity. It is unnecessary to realize
independent decreases of all three entries by changing the original
arm couplings. The physical lower graph, its exact reduction, and
the lower reduced pair graph form consecutive valid comparisons.

More generally, repeatedly eliminate an interior vertex with at most
three distinct neighbors in the **current** pair graph. Degree one
gives a constant, degree two gives the usual series coupling, and
degree three gives TT8, with `r_i=tanh J_i`. Add generated couplings
to existing pairs before selecting the next vertex. If this process
eliminates every chosen interior site, TT6 follows on all retained
vertices even if their total number exceeds three.

An initially cubic graph need not admit such a complete order.
Eliminating a degree-three vertex can increase a neighboring interior
degree to four. The order must be supplied and every step must be
allowed. Couplings generated during elimination may exceed the
original `beta`; the factor `1-t_+^2=15/16` from original nonempty
arms cannot be applied to those generated couplings without a new
bound. If arm endpoints coincide physically, first combine their
effective parallel couplings and use the actual number of distinct
neighbors; treating repeated endpoints as independent spins is invalid.

## 4. A new exact cubic-tripod certificate

Take the center `(0,0,0)` with three leaves `(1,0,0)`, `(0,1,0)`,
`(0,0,1)`, all original bonds equal to `beta`. The complement
reference consists of the three independent leaves and the source
is their sum. Put `z=t^2`, `t=tanh beta`.
The effective triangle has equal pair coefficients

\[
 J_\triangle=\frac14\log\frac{1+3z}{1-z}
  =\frac12\operatorname{arctanh}\frac{2z}{1+z},\qquad
 \frac{z}{1+z}\le J_\triangle\le\frac{z}{1-z}.
 \tag{TT12}
\]

The upper bound uses `log(1+x)<=x`; the lower uses
`atanh x>=x`. With `G_D=I_3`, the induced matrix has eigenvalues
`2J_triangle,-J_triangle,-J_triangle`, so `P=0` and
`||T||_HS=sqrt(6)J_triangle`. For `t<=1/4`, this norm is at most
`sqrt(6)/15<1`. Every reference pair response is `ell_uv=16`.
The simple certificate in TT7 therefore yields

\[
 \boxed{I_C\ge3J_\triangle\ge\frac{3t^2}{1+t^2}.}
 \tag{TT13}
\]

Disjoint-interior two-terminal path selection can keep only one
of the three length-two paths through the center. Its simple CP1
certificate is `atanh z`, with the same unchanged three-leaf source.
The exact ratio of the new simple certificate to that one is at least

\[
 \frac{3J_\triangle}{\operatorname{arctanh}z}
 \ge3(1-z)\ge\frac{45}{16}.
 \tag{TT14}
\]

Here `atanh z<=z/(1-z^2)` and its determinant budget is also below
one. The comparison concerns these specified simple certificates,
not an optimality claim over every possible inequality.

The new 16-state exact calculation gives

\[
 V=3+6z,\quad EX_D^4=21+60z,\quad
 I_C=48z+108z^2.
 \tag{TT15}
\]

Keeping only one path instead gives `16z+12z^2`; the full tripod
gain exceeds three times that actual deleted-path gain by `72z^2`.
All statements hold on the entire enclosure. In particular the
cleared difference in TT13 is
`(48z+108z^2)(1+z)-3z=45z+156z^2+108z^3`, with strictly positive
nonzero coefficients. The new script and report below retain the
partition polynomials, generic three-arm determinant identity, and
these rational bounds. This is a finite physical cubic subgraph;
it does not certify an occurrence probability in the original
current experiment or a growing-source Binder bound.

## 5. Why four terminals need a different argument

A single original cubic vertex can have four retained neighbors.
For the homogeneous four-leaf star, integrating its center gives
`2 cosh(beta(s_1+s_2+s_3+s_4))`. Its logarithm has a four-spin
Walsh coefficient

\[
 \begin{split}
 J_{1234}
 &=\frac18\log\cosh(4\beta)-\frac12\log\cosh(2\beta)\\
 &=\frac18\log\left(1-
          \frac{16t^4}{(1+t^2)^4}\right)<0\qquad(0<t<1).
 \end{split}
 \tag{TT16}
\]

For example, sum `s_1s_2s_3s_4 log W(s)` over all 16 terminal
assignments. The two configurations of magnetization magnitude
four contribute positively, the eight of magnitude two negatively,
and the six of magnetization zero positively, yielding the first
line. The exact polynomial identity behind the second line is

\[
 (1+t^2)^4-(1+6t^2+t^4)(1-t^2)^2=16t^4.
 \tag{TT17}
\]

Every zero-field pair action on these four retained spins has zero
four-spin log coefficient. TT16 therefore rules out an exact pair
representation without auxiliary spins for this actual cubic star.
Dropping the negative four-spin term is not an application of the
pair-coupling monotonicity used in TT6; its effect on the fourth
response has no sign supplied here. At an inadmissible elimination
step one must retain an auxiliary spin, delete a declared physical
edge before reduction, or pay a different many-spin comparison.

## 6. A ceiling from short returns in the actual complement

Retain the exact determinant certificate in TT7 and denote it by
`Gamma_det(L)=a(L) J_T`, where

\[
 J_T=\int_0^{b_T}\det(I-sT)^{3/2}\,ds.
\]

For `0<=s<b_T`, each eigenvalue obeys
`log(1-s lambda)<=-s lambda`. This remains valid for negative
eigenvalues. Since `tr T=2P`,

\[
 \det(I-sT)^{3/2}\le e^{-3sP},\qquad
 J_T\le\min\{1,(3P)^{-1}\}\quad(P>0).
 \tag{TT18}
\]

Thus the determinant certificate itself, rather than only the
simplification CP1, satisfies `Gamma_det<=a/(3P)`.
No such bound on the full physical response `I_C` is asserted.

Let `V_D=E_D X_D^2<=v` and
`c_u=E_D(X_D sigma_u)`. The adopted pair-response estimate is

\[
 0\le\ell^D_{uv}(X_D)\le16V_D c_uc_v\le16v c_uc_v.
 \tag{TT19}
\]

Here `M` bounds the rows at **every selected terminal**, or all
vertices of `D`. A maximum over source support alone is not enough
without a further comparison. If every selected pair has
`G_D(u,v)>=g_*>0`, then

\[
 a(L)\le16vM^2\sum_{u<v}L_{uv},\qquad
 P\ge g_*\sum_{u<v}L_{uv}.
 \tag{TT20}
\]

TT18 proves TT1. The ceiling is uniform over the number of selected
patches, their weights, overlaps of terminal sets, and subsequent
nonnegative weakening of `L`.

There is a useful version for a subset of the pairs. Split the
initial response into `a_near+a_far`, where all pairs in the first
set have `G_D(u,v)>=g_*`. Keep the same determinant cost for both
parts and write `Gamma_far=a_far J_T`. The argument gives

\[
 \boxed{\Gamma_{\det}\le
       \frac{16}{3g_*}vM^2+\Gamma_{\rm far}.}
 \tag{TT21}
\]

This avoids falsely excluding a useful collection merely because
some of its pairs have short returns. If the near set is empty its
contribution is zero; if it is nonempty with positive weight, `P>0`
and the displayed argument applies. `Gamma_far` is itself a valid
initial-response lower certificate because all response terms are
nonnegative, but its positive scale-normalized size remains unproved.

For the homogeneous original lattice, a path of at most `L` bonds
joining `u,v` **inside the actual complement D** gives
`G_D(u,v)>=tanh(beta)^L>=t_-^L` by deleting all other edges and
using the free path correlation. Consequently take

\[
 g_*=t_-^L
 \quad\Longrightarrow\quad
 \Gamma_{\rm near}\le\frac{16}{3}t_-^{-L}vM^2.
 \tag{TT22}
\]

Euclidean proximity does not imply this path exists: the realized
component may obstruct every short route in `D` or disconnect the
two terminals. No path in the full lattice or in the sampled current
support may replace the declared complementary path.

For the original variance-normalized source, CI33--CI34 explicitly
define `M_R=sup_x mu(sigma_x X_R)` over **all sites** and give
`M_R^2/B_R <= C_f eta_R^2 -> 0`. Their accompanying scope statement
includes possible bond endpoints outside source support; that
statement was read at the current baseline. RC Section 6 retains
this same supremum. Its free-subgraph/source comparisons bound
the rows in TT19 by this same `M_R`, and `v<=1`. At every fixed `L`,
the short-return part of any certificate is therefore `o(B_R)`.
The conclusion also holds for a varying cutoff `L_R` whenever
`t_-^{-L_R}M_R^2=o(B_R)`. The outer free exhaustion still precedes
the scale limit, exactly as in RC10.

An order-`B_R` determinant certificate must consequently retain an
order-`B_R` initial response from pairs without such short existing
returns in the actual free complement. This is a necessary geometric
filter for this certificate family. It neither bounds the full
physical `I_C` nor rules out using higher positive response
coefficients or a different normalization argument.

## 7. Reproduction, sources and next target

The new [checker](three-terminal-certificate.py) and
[report](three-terminal-certificate.json) use only Python's standard
library. From the unit directory:

```bash
UV_CACHE_DIR=/tmp/ising-session10-uv uv run --offline --no-project python work/three-terminal-certificate.py
```

The calculation proves the listed finite polynomial identities and
rational interval bounds. It does not independently verify CJN,
GKS, the original current law, the inherited all-site row estimate,
or the analytic determinant theorem. No unchanged checker was rerun.

The next geometry problem is to select allowed two-/three-terminal
patches or an allowed elimination graph inside the original sampled
component such that the induced response has substantial weight on
pairs with weak free-complement connectivity. More local patches
with already short complement returns do not resolve that problem.
The full normalized response and occurrence estimates remain open.

Sources and attribution:

- [corridor-response-reduction.md](corridor-response-reduction.md),
  CP2--CP18: the physical lower graph, exact two-terminal reduction,
  determinant and initial-response bounds. TT3--TT17 add the
  three-terminal route and its finite scope; TT18--TT22 add the
  complementary-return ceiling.
- [collective-response-certificate.md](collective-response-certificate.md),
  RC12--RC19: the adopted positive response numerator and Gaussian
  pairing inputs; Section 6 explicitly supplies the all-site row
  bound and the pair-response upper estimate used in TT19.
- [cyclic-interface-response.md](cyclic-interface-response.md),
  CI33--CI34 and the following scope statement, at the read baseline:
  the all-site supremum and `M_R^2/B_R -> 0`, including endpoints
  outside the source support. These unchanged analytic inputs were
  read for scope, not independently re-proved or numerically tested.
- Camia, Jiang and Newman,
  [Monotonicity of Ursell functions in the Ising model](https://arxiv.org/html/2207.12247v2),
  Theorem 1: the finite zero-field pair-coupling comparison used to
  delete physical edges before exact reduction. The primary theorem
  statement was read. No monotonicity for a negative four-spin
  interaction is inferred from it.
- The star--triangle formulas used here follow from the displayed
  finite spin sums and GKS; no claim of a new general transformation
  or a solution of a critical exponent is made.
