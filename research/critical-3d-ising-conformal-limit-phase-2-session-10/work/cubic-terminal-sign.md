# Cubic terminal correlations: a universal paid sign, exact separator positivity, and three-replica cuts

Date: 2026-10-28 (America/Los_Angeles). Constructive continuation from
`ising-model-cache/main@f6a4090f4d374749c4c7fc8757a9da56e3d029e4`.
The root guide and this unit's complete `ENTRY.md` were read at that
snapshot. Other units were read only. This is an exploratory derivation,
not an independent review or a claim of literature novelty.

## 1. Result and scope

For an occurrence triple `A=(a_1,a_2,a_3)` in a zero-field ferromagnetic
pair-Ising model, define

\[
W_A=\sigma_{a_1}\sigma_{a_2}\sigma_{a_3}
-G_{a_1a_2}\sigma_{a_3}
-G_{a_1a_3}\sigma_{a_2}
-G_{a_2a_3}\sigma_{a_1},
\qquad G_{ij}=\langle\sigma_i\sigma_j\rangle.
\tag{CS1}
\]

For two triples `A,B`, put

\[
H(A,B)=\langle W_AW_B\rangle,
\qquad
\mathcal P(A,B)=\sum_{\pi\in\mathfrak S_3}
 \prod_{r=1}^3G_{a_r b_{\pi(r)}}.
\tag{CS2}
\]

The following universal inequality is proved below:

\[
\boxed{H(A,B)\ge-\mathcal P(A,B).}
\tag{CS3}
\]

All six occurrences are retained, even when physical sites coincide.
The result holds on every finite zero-field graph with nonnegative pair
couplings and passes, for fixed marks, to the prescribed critical free
state. It controls the possible **negative part** of the cubic correction
by six products of cross-correlations. It does not assert `H(A,B)>=0`.

The proof combines an explicit degree-six consequence of the classical
Ellis--Monroe four-replica sign theorem with the established sign
`u_6>=0`. The new contribution here is the particular coefficient
identity, its cubic-terminal interpretation, and the resulting finite
replica rows. A short direct proof of the required replica sign is
included to make the coefficients and parity conventions transparent.

Two further results give useful scope:

- If the two triples are conditionally independent across a genuine
  separator of at most two spins, then `H(A,B)>=0` and an exact formula
  reduces it to two- and four-point data.
- A family of finite ferromagnetic trees has
  `H(A,B)/P(A,B)->infinity`. Thus CS3 cannot be replaced by a universal
  two-sided absolute bound of this form. Its one-sided character matters.

For a three-terminal conditional map with negative cubic coefficient,
CS3 replaces the earlier constant Cauchy--Schwarz error by a correlation
product. Under the explicit hypotheses in Section 6, the aggregate error
is paid by the original regression budget and is therefore negligible
relative to the complete fourth defect for the fixed diffuse source
families covered by session 3. A three-terminal map is not automatically
available for elimination of a site with six cubic-lattice neighbors.

The fourth-batch [six-neighbor-appell.md](six-neighbor-appell.md)
addresses that actual geometry. It keeps the cubic and fifth Appell
channels in the six-neighbor heat bath, pays their adverse parts with
the regression budget, and derives a relative nonlinear-channel
balance for the original diffuse critical sources. That result does
not assume the unrestricted sign of either cross channel and does
not prove a positive absolute Binder amplitude.

## 2. A four-replica sign with an elementary support proof

Take four independent copies of a finite zero-field pair-Ising model.
At every vertex, apply the orthogonal transformation

\[
\begin{pmatrix}Y^0\\Y^1\\Y^2\\Y^3\end{pmatrix}
=\frac12
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}
\begin{pmatrix}\sigma^0\\\sigma^1\\\sigma^2\\\sigma^3\end{pmatrix}.
\tag{CS4}
\]

The sign used here is the zero-field even-color case of Ellis--Monroe,
Theorem 1(b), equations (2.6)--(2.7) in [EM]. Specifically, if the total
number of inserted factors of each color is even, then

\[
\left\langle\prod_{x,\alpha}(Y_x^\alpha)^{n_{x,\alpha}}\right\rangle
\ge0.
\tag{CS5}
\]

Here is a direct proof of this case, and of the parity rule behind it.
Start with the product of four uniform independent spins at one site.
Their sixteen images under CS4 are:

1. the eight axis points `+/-2 e_alpha`;
2. the eight points in `{-1,+1}^4` whose coordinate product is `-1`.

Each point has mass `1/16`. Thus a local monomial moment is nonnegative
when all four exponent parities are even, is `-1/2` when all four
parities are odd, and is zero for every other parity pattern. The axis
contribution in the all-even case is also nonnegative. This argument
includes exponent zero and repeated powers at the same physical site.

Orthogonality preserves the replicated pair interaction:

\[
\sum_{\rho=0}^3\sum_{xy}J_{xy}\sigma_x^\rho\sigma_y^\rho
=\sum_{\alpha=0}^3\sum_{xy}J_{xy}Y_x^\alpha Y_y^\alpha.
\tag{CS6}
\]

Expand each exponential on the right in its power series. Every
coefficient is nonnegative. For a nonzero product of local moments, each
site must have either the all-even or the all-odd parity pattern. An
edge insertion contributes two exponents of its color, so the parity
of the total number of all-odd sites equals the total external insertion
parity of each color. If all four totals are even, the number of negative
local factors is even. Every nonzero summand is therefore nonnegative,
which proves CS5 after dividing by the positive partition function.
All expansions are absolutely convergent because the graph is finite
and the `Y` variables are bounded.

For completeness, the same reasoning gives a nonpositive expectation
when all four color totals are odd, and zero when those four parities
are not equal. Only CS5 is needed below. This is a proof of the cited
classical sign input in the present spin-1/2 setting, not a new claim
about that theorem.

## 3. Explicit degree-six rows

Label the six occurrences as `x_1,...,x_6`, with
`A=(x_1,x_2,x_3)` and `B=(x_4,x_5,x_6)`. All partitions in this section
are partitions of **occurrence positions**, before any physical-site
coincidences are reduced.

Use the following five quantities:

\[
\begin{aligned}
M&=\langle\sigma_{x_1}\cdots\sigma_{x_6}\rangle,\\
I&=\sum_{\substack{p\subset\{1,2,3\}\ \mathrm{or}\ p\subset\{4,5,6\}\\|p|=2}}
 G_p\,\langle\sigma_{p^c}\rangle,\\
C&=\sum_{r=1}^3\sum_{s=4}^6
 G_{x_rx_s}\,\langle\sigma_{\{1,\ldots,6\}\setminus\{r,s\}}\rangle,\\
P&=\sum_{\rho:\ \text{every pair crosses from }A\text{ to }B}
 \prod_{p\in\rho}G_p,\\
Q&=\sum_{\rho:\ \text{one pair inside each triple}}
 \prod_{p\in\rho}G_p.
\end{aligned}
\tag{CS7}
\]

Here `G_p` denotes the correlation of the two physical marks occupying
`p`; the complement moment is the four-occurrence product. There are
six terms in `I`, nine in `C`, six matchings in `P`, and nine in `Q`.
In particular, `P=P(A,B)` and `P+Q` is the full Gaussian sum of fifteen
pairings.

For each bijection `pi` from the first triple to the second, assign
colors `0,1,2` to the first three occurrences and give `b_{pi(r)}` the
same color as `a_r`. Write

\[
L_\pi=16\left\langle
Y^0_{a_1}Y^1_{a_2}Y^2_{a_3}
Y^0_{b_{\pi(1)}}Y^1_{b_{\pi(2)}}Y^2_{b_{\pi(3)}}
\right\rangle\ge0.
\tag{CS8}
\]

The color counts are `(2,2,2,0)`, so CS5 applies.

### The coefficients of each individual row

Let `E_pi` be the three same-color pairs, namely the cross matching
specified by `pi`. For any pair partition `rho`, the number
`k=|rho intersection E_pi|` is `0`, `1`, or `3`. Direct expansion of
CS4 gives

\[
\boxed{
L_\pi=M+
\sum_{|p|=2}\bigl(4\mathbf1_{\{p\in E_\pi\}}-1\bigr)
 G_p\langle\sigma_{p^c}\rangle
+\sum_{\rho}\ell_{\pi,\rho}\prod_{p\in\rho}G_p,
}
\tag{CS9}
\]

where

\[
\ell_{\pi,\rho}=
\begin{cases}
6,&k=3,\\
-2,&k=1,\\
2,&k=0.
\end{cases}
\tag{CS10}
\]

One way to obtain these coefficients is to sum the four Hadamard
characters over the replica assignments. A six-occurrence block has
coefficient `1`. A two-plus-four partition has coefficient `3` if the
pair has equal colors and `-1` otherwise. For three two-occurrence
blocks, the products of the two characters are either all trivial,
one trivial with two equal nontrivial characters, or three distinct
nontrivial characters. Summing over distinct replica labels yields
respectively `6,-2,2`. The factor `16` in CS8 includes the normalization
`2^-6` from the six Hadamard entries.

### The symmetric row and the paid sign

Averaging the six bijections gives an especially simple integer row:

\[
\boxed{
E:=\frac12\sum_{\pi\in\mathfrak S_3}L_\pi
=3M-3I+C+2(P+Q)\ge0.
}
\tag{CS11}
\]

For the pair-times-four terms, each internal pair always has different
colors, whereas a given cross pair has equal colors in two of the six
bijections. For either type of Gaussian matching, the average of its
coefficients in CS10 is `2/3`. These counts prove CS11, including all
multiplicities.

Zero-field moment--cumulant expansion gives

\[
u_6=M-I-C+2(P+Q)\ge0.
\tag{CS12}
\]

The sign is the established alternating-Ursell inequality, recorded in
[CJN, equation (6)], with repeated marks explicitly allowed there. It is
not inferred merely from the univariate Lee--Yang property of one
chosen source.

Expansion of the two cubic expressions gives

\[
H(A,B)=M-I+Q.
\]

Consequently the exact coefficient identity is

\[
\boxed{
H(A,B)+P
=\frac14(E+u_6)
=\frac14u_6+\frac18\sum_\pi L_\pi\ge0.
}
\tag{CS13}
\]

This proves CS3. In particular, the single paid-sign row has the form

\[
\langle\sigma_{x_1}\cdots\sigma_{x_6}\rangle
-\sum_{\text{six internal pairs }p}G_p\langle\sigma_{p^c}\rangle
+\sum_{\text{all fifteen matchings }\rho}\prod_{p\in\rho}G_p
\ge0.
\tag{CS14}
\]

The direct replica proof, the known sixth-Ursell sign, and the displayed
algebra are the proof of CS14. A numerical absence of counterexamples
plays no role. Fixed-mark free-box exhaustion passes these polynomial
identities and inequalities to the exact critical free state.

## 4. Why the rows fit the three-replica LP

Although four replicas gave the sign proof, every term in CS9--CS14
is a product of at most three original moments. Thus each becomes an
affine expectation in three independent replicas of the target law:

\[
\begin{aligned}
M&\longleftrightarrow
 \mathbb E\prod_{r=1}^6\sigma^{(1)}_{x_r},\\
G_p\langle\sigma_{p^c}\rangle
&\longleftrightarrow
 \mathbb E\left[\prod_{r\in p}\sigma^{(1)}_{x_r}
 \prod_{s\in p^c}\sigma^{(2)}_{x_s}\right],\\
\prod_{j=1}^3G_{p_j}
&\longleftrightarrow
 \mathbb E\prod_{j=1}^3\prod_{r\in p_j}\sigma^{(j)}_{x_r}.
\end{aligned}
\tag{CS15}
\]

Unused replica factors are one. A fixed canonical ordering of the blocks
suffices; averaging over replica permutations gives the same value in
the iid target. Physical repetitions are reduced modulo two **within
each replica block**, after the occurrence partition has been assigned.
Occurrences in different replicas are never canceled against one another.

The six individual `L_pi` rows, the symmetric row `E`, the already known
`u_6` row, and CS14 are therefore valid affine cuts on an LP containing
the actual iid three-replica law. They are also valid on its convex hull.
One does not assume that an arbitrary exchangeable three-replica
pseudolaw factorizes; the point is that these cuts hold on the physical
subset being relaxed.

CS14 follows linearly from CS11 and the `u_6` row. It is useful as a
compact objective-facing cut, while the separate `L_pi` rows retain
more directional information. This note supplies the exact coefficients
but does not claim a measured improvement of an existing LP optimum.
It also does not impose the unproved universal row `H(A,B)>=0`.

The zero-field hypothesis is substantive. These formulas are not asserted
for each arbitrary mixed-boundary conditional law merely because the
interior pair couplings are ferromagnetic. Their direct use is on the
specified global zero-field free-state moments and replicas.

## 5. Exact positivity across one or two terminals

Suppose `S={u,v}` separates two collections of vertices. The marks of
`A` lie on one side together with `S`; those of `B` lie on the other
side together with `S`. Conditional on `sigma_S`, the two observables
are independent. This hypothesis allows arbitrary cycles on either side.
Put `g=G_uv`, and use the full-model fourth defects

\[
D_r(A)=-\langle\sigma_rW_A\rangle
=-\kappa_4(\sigma_r,\sigma_{a_1},\sigma_{a_2},\sigma_{a_3}).
\tag{CS16}
\]

For distinct terminals and finite couplings, `g<1`. An odd function of
two spins is linear, so solving its two covariance equations gives

\[
\mathbb E[W_A\mid\sigma_u,\sigma_v]
=-\lambda_u(A)\sigma_u-\lambda_v(A)\sigma_v,
\tag{CS17}
\]

where

\[
\lambda_u(A)=\frac{D_u(A)-gD_v(A)}{1-g^2},\qquad
\lambda_v(A)=\frac{D_v(A)-gD_u(A)}{1-g^2}.
\tag{CS18}
\]

The inherited singleton-product transport theorem [SP, Theorem 1]
implies both numerators are nonnegative. Its repeated-occurrence
formulation also covers marks on `S` and repeated source marks.

Conditional independence now proves the positive representation

\[
\boxed{
H(A,B)=\lambda_u(A)\lambda_u(B)+\lambda_v(A)\lambda_v(B)
+g[\lambda_u(A)\lambda_v(B)+\lambda_v(A)\lambda_u(B)]\ge0.
}
\tag{CS19}
\]

Equivalently,

\[
\boxed{
(1-g^2)H(A,B)
=D_u(A)D_u(B)+D_v(A)D_v(B)
-g[D_u(A)D_v(B)+D_v(A)D_u(B)].
}
\tag{CS20}
\]

Degenerate `g=1` limits follow by continuity from finite couplings.
A single separating spin gives the simpler identity
`H(A,B)=D_u(A)D_u(B)`.

This is an exact six-point reduction under an actual separator hypothesis.
CS19 permits the three-replica sign row `H>=0` for such a graph.
CS20, if all its factors are lifted as unknown moments after clearing
the denominator, can require up to five replicas. No two-terminal
separator is being asserted for an arbitrary pair of triples in the
infinite three-dimensional nearest-neighbor graph.

## 6. The three-terminal error is a paid regression term

Consider a hidden component `C_i` containing `i`, whose entire interface
with the remaining graph is the three distinct terminals
`S_i={u,v,z}`. Suppose

\[
\mathbb E[\sigma_i\mid\sigma_{S_i}]
=\sum_{s\in S_i}A_{is}\sigma_s+d_i\sigma_u\sigma_v\sigma_z,
\qquad d_i\le0.
\tag{CS21}
\]

Boundary monotonicity gives `A_is>=|d_i|`. With full-model correlations,
put `B_is=A_is+d_iG_{S_i\setminus s}>=0`. The exact identity already
isolated in [CT, CT34] is

\[
D(i;A)=\sum_{s\in S_i}B_{is}D(s;A)-d_iH(S_i,A),
\tag{CS22}
\]

provided every occurrence of `A` lies outside `C_i`. The source-avoidance
condition allows conditional expectation to replace the root spin.

CS3 therefore gives a controlled additive transport:

\[
\boxed{
D(i;A)\ge\sum_{s\in S_i}B_{is}D(s;A)
-|d_i|\mathcal P(S_i,A).
}
\tag{CS23}
\]

The hypothesis `d_i<=0` is proved for a single hidden-spin star with
three nonnegative incident couplings in [CT, CT37]. It is not asserted
here for every hidden network. Also, monotonicity and boundedness
already give `|d_i|<=1/2` under CS21: at all-plus terminals,
`m_i(+++)=sum_s A_is-|d_i|>=2|d_i|`, while `m_i(+++)<=1`.

### Source contraction

Let `X= sum_j w_j sigma_j`, with nonnegative finite weights supported
outside `C_i`, and set `c_s(X)=<sigma_s X>`. Define
`W_X=X^3-3< X^2 >X`. Multilinearity and the six cross matchings give

\[
\boxed{
\langle W_{S_i}W_X\rangle\ge
-6c_u(X)c_v(X)c_z(X).
}
\tag{CS24}
\]

Thus CS23 contracts to

\[
D(i;X,X,X)\ge\sum_{s\in S_i}B_{is}D(s;X,X,X)
-6|d_i|c_u(X)c_v(X)c_z(X).
\tag{CS25}
\]

This error is a product of source correlations, replacing the fixed
`4|d_i|` error from the earlier pointwise Gram bound.

### Aggregation without using forbidden source occurrences

For a general original source `w`, the same `X_w` cannot be used in
CS25 when it contains spins of `C_i`. Instead define explicitly

\[
X^{(i)}=\sum_{j\notin C_i}w_j\sigma_j,
\qquad c_j(w)=\langle\sigma_jX_w\rangle,
\qquad
\mathcal R(w)=2\sum_iw_ic_i(w)^3.
\tag{CS26}
\]

Let `I` be any collection of roots with valid maps CS21. Assume that
`|d_i|<=d_max` and

\[
G_{is}\ge g_*>0\qquad(i\in I,\ s\in S_i).
\tag{CS27}
\]

GKS gives `G_is G_sj<=G_ij`; hence

\[
c_s(X^{(i)})\le c_s(w)\le c_i(w)/g_*.
\]

The total error in the `w_i`-weighted sum of CS25 is therefore

\[
\boxed{
\mathcal E_{\rm cub}(w)
:=6\sum_{i\in I}|d_i|w_i
 \prod_{s\in S_i}c_s(X^{(i)})
\le3d_{\max}g_*^{-3}\mathcal R(w).
}
\tag{CS28}
\]

Define the nonnegative transferred certificate

\[
\mathcal T(w)=\sum_{i\in I}w_i
 \sum_{s\in S_i}B_{is}D(s;X^{(i)},X^{(i)},X^{(i)}).
\tag{CS29}
\]

Positivity of the original fourth-defect kernel permits deletion of
source quartets. Consequently

\[
\boxed{
\mathsf D(w):=-\kappa_4(X_w)
\ge\sum_{i\in I}w_iD(i;X^{(i)},X^{(i)},X^{(i)})
\ge\mathcal T(w)-\mathcal E_{\rm cub}(w).
}
\tag{CS30}
\]

No assertion that the omitted quartets are small is needed for this
one-sided lower-certificate transfer.

### The precise critical relative consequence

For the original critical free state, session-3 [PE, PE12--PE13]
proves `R(w_R)/D(w_R)->0` for each fixed nonzero nonnegative smooth
compact profile with actual variance normalization. The ratio is
unchanged by a common positive rescaling, including the pressure
normalization of that same profile. Write

\[
\mathcal R(w_R)\le\epsilon_R\mathsf D(w_R),\qquad\epsilon_R\to0.
\tag{CS31}
\]

If a family of maps actually satisfies CS21, the source-avoidance
prescription CS26, and uniform constants in CS27, then with
`C_*=3d_max g_*^{-3}`,

\[
\boxed{
\mathsf D(w_R)\ge\frac{\mathcal T(w_R)}{1+C_*\epsilon_R},
\qquad
\mathcal K(w_R)\ge
\frac{1-\epsilon_R}{1+C_*\epsilon_R}\mathcal T(w_R).
}
\tag{CS32}
\]

Here `K=D-R` is the original nonnegative single-plus-pin budget.
The second inequality holds on sufficiently large scales where
`epsilon_R<1`. It follows from CS28--CS31 by elementary rearrangement.
If `g_*` depends on scale, the necessary error condition is instead
`d_max,R g_*,R^-3 epsilon_R->0`; it cannot be suppressed.

This pays the possible negative cubic contribution. It does not prove
that an eligible family of three-terminal maps exists for cubic-lattice
decimation, or that `T(w_R)` stays positive. A nearest-neighbor site
normally has six terminals, with further odd terms in its exact
conditional mean. The present theorem controls the displayed cubic
term and supplies valid original-model replica cuts without discarding
those additional terms.

### The positive linear part still has the raw-terminal attenuation

For any `s in S_i`, correlating the same exact conditional-mean identity
with `sigma_s` gives

\[
G_{is}=\sum_{r\in S_i}B_{ir}G_{rs}-d_iD(s;S_i)
\ge B_{is}.
\tag{CS32a}
\]

Here `D(s;S_i)>=0`, including its repeated occurrence of `s`, and all
other terms are nonnegative. Thus every positive linear coefficient is
bounded by the corresponding original spin correlation. Paying the
cubic error does not remove the attenuation already identified in
[CT, Section 5].

For example, suppose that a hypothetical family uses at most three fixed
raw terminals per `L`-block, that each root and its terminals lie in the
same block, and use the compact pressure-normalized source of CT19.
Writing `q_s=sum_i w_i B_is`, CS32a gives
`sum_s q_s<=C_psi b_R R^3/L`, exactly as in CT21 with a factor of at most
three. Since the fourth-defect kernel is nonnegative,
`D(s;X^(i),X^(i),X^(i))<=D(s;X_w,X_w,X_w)`.
The already proved bound `D(s;X_w,X_w,X_w)<=2c_s(w)v(w)` and the pressure
source estimate therefore give

\[
0\le\mathcal T(w_R)\le C_\psi v(w_R)/L.
\tag{CS32b}
\]

So the bounded-terminal **linear** certificate still vanishes when
`L->infinity` and the original variance is bounded. A useful collective
construction must retain positive cubic information, or more terminal
information, rather than relying only on the linear part whose possible
negative correction has now been paid.

## 7. Exact finite-network illustrations and a failed stronger bound

### 7.1. Two three-leaf stars joined by a bridge

Join roots `u,v` by an edge with `q=tanh J_uv`, and attach three leaves
`a_1,a_2,a_3` to `u` and three leaves `b_1,b_2,b_3` to `v`. Write
`t_r=tanh J_{u a_r}`, `s_r=tanh J_{v b_r}`, and
`T_A=product_r t_r`, `T_B=product_r s_r`. This is a finite zero-field
ferromagnetic pair-Ising tree for every parameter in `(0,1)`.

Conditional independence of leaves gives

\[
\mathbb E[W_A\mid\sigma_u]=-2T_A\sigma_u,
\qquad
\mathbb E[W_B\mid\sigma_v]=-2T_B\sigma_v.
\]

The unique paths give `G_{a_rb_s}=t_r q s_s`. Therefore

\[
\boxed{
H(A,B)=4qT_AT_B>0,\qquad
P(A,B)=6q^3T_AT_B,\qquad
\frac{H(A,B)}{P(A,B)}=\frac{2}{3q^2}.
}
\tag{CS33}
\]

In particular, no universal constant `C` can give
`|H(A,B)|<=C P(A,B)` for all finite ferromagnetic pair-Ising graphs.
The positive cubic contribution can have a single cross-correlation
factor, while the possible negative part is bounded by a three-factor
permanent. This is a rigorous obstruction to replacing CS3 by a
two-sided Gaussian-size estimate, not a counterexample to `H>=0`.

For the rational tanh-couplings `t_r=s_r=1/2`, `q=1/3`, exact spin
enumeration gives

\[
H=\frac1{48},\quad P=\frac1{288},\quad
u_6=\frac1{36},\quad E=\frac5{72},\quad
H+P=\frac7{288}=\frac14(u_6+E).
\tag{CS34}
\]

Each of the six individual rows `L_pi` is `5/216`.

### 7.2. A two-terminal example with cycles

Take `K_{2,6}`, with terminals `0,1`, leaves `2,...,7`, and every
edge having `tanh J=1/2`. Let `A=(2,3,4)` and `B=(5,6,7)`.
Removing the two terminals separates the triples, while each side
together with the terminals contains cycles. Exact enumeration yields

\[
g=\frac{7448}{8177},\qquad
\lambda_0(A)=\lambda_1(A)=\lambda_0(B)=\lambda_1(B)
=\frac{488336}{1022125},
\]

and

\[
H(A,B)=\frac{476944097792}{546741441233}.
\tag{CS35}
\]

The difference between this value and CS19 is exactly zero as a
rational number. This illustrates the separator theorem beyond trees;
it is not used to prove it.

## 8. Reproducibility and exploration record

The new script [cubic-terminal-search.py](cubic-terminal-search.py)
contains an exact coefficient expansion and rational finite-graph
enumeration. The generated
[cubic-terminal-evidence.json](cubic-terminal-evidence.json) contains
the 31-term moment basis, all six coefficient vectors, the symmetric
and sixth-Ursell rows, the paid-sign identity, and both exact network
illustrations. Its occurrence positions are numbered `0,...,5`, in
contrast to the mathematical labels `1,...,6` above.

From this research unit, regenerate the evidence with:

```sh
UV_CACHE_DIR=/tmp/session10-uv-cache uv run --offline python work/cubic-terminal-search.py --certify work/cubic-terminal-evidence.json
```

Exact certification uses `Fraction` arithmetic and the standard
library. Optional numerical exploration uses NumPy. The executed
certification checks the new algebraic coefficient identity and the two
specified illustrative networks; it does not rerun an inherited
transport checker.

An initial exploration of finite weighted eight-spin models did not
find a negative `H` or a positive three-terminal cubic coefficient.
That observation proves neither universal sign. The search was stopped
in favor of the analytic constructions above. The theorem does not
depend on the numerical absence result, and no universal `H>=0` claim
is made. The general sign of a cubic coefficient for an arbitrary
hidden network also remains outside the result.

## 9. Sources, attribution, and remaining target

- **[EM]** R. S. Ellis and J. L. Monroe, *A Simple Proof of the GHS and
  Further Inequalities*, Communications in Mathematical Physics
  **41** (1975), 33--38,
  [official DOI page](https://doi.org/10.1007/BF01608545),
  [accessible full-paper text mirror](https://paperzz.com/doc/7001721/a-simple-proof-of-the-ghs-and-further-inequalities).
  The needed prior result is Theorem 1(b), equations (2.6)--(2.7),
  with the zero-field four-color parity convention. The full paper
  text was read. Section 2 supplies a short support proof of the
  precise sign used here; no separate review of the old theorem is
  claimed.
- **[CJN]** F. Camia, J. Jiang and C. M. Newman, *Monotonicity of Ursell
  functions in the Ising model*,
  [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), equation (6)
  and Theorem 1. Equation (6) records the alternating-Ursell sign
  credited there to Shlosman; its sixth-order case is the input
  used in CS12. The theorem explicitly allows repeated marks.
- **[SP]** Phase-1 unit 3.3.3,
  [exact-singleton-product-transport.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md),
  Theorem 1 and Section 7. Its complete-defect transport is inherited,
  including repeated marks and critical free-state passage. It supplies
  the nonnegative coefficients in CS18.
- **[CT]** This unit's [collective-transport.md](collective-transport.md),
  CT32--CT37. The exact three-terminal identity and the sign for a
  single hidden-spin star are prior session-10 results. CS23--CS32
  supply their new paid cubic error and its source budget.
- **[PE]** Session 3,
  [pin-evolution.md at the continuation snapshot](https://github.com/TheorySwampland/ising-model-cache/blob/f6a4090f4d374749c4c7fc8757a9da56e3d029e4/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md),
  PE12--PE13. The fixed-profile relative estimate `R/D->0` is inherited.
  It is used only under its actual critical free-state and diffuse-source
  assumptions. This note does not derive it anew.

The next concrete target is to use the directional rows CS9 in the
actual three-replica bootstrap, and to retain the positive cubic channel
in a terminal map whose complete exact boundary is available. CS3 pays
possible negative cross-correlation without removing positive collective
mass. It does not establish a scale-uniform positive transferred
certificate, a positive limiting Binder amplitude, or any of the
remaining uniqueness, normalization, rotation, or conformal conclusions
of the original problem.
