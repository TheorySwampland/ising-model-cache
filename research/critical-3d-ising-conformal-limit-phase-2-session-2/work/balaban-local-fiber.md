# Hard support and surface cost of the actual response record

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`9ff75065a4fdef1b6a5d4e6a06dd53a5982c41e5`. The root `AGENTS.md`,
the complete unit `ENTRY.md`, and `input/direction.md` were read.
This is a finite-volume derivation for the actual nearest-neighbor
Ising model and the BM/BE response record. It identifies two concrete
restrictions on a zero-source activity norm and gives an explicit
test for a vacuous exceptional-set argument. No independent review
or solution of the original conformal-limit problem is claimed.

## 1. Result and role

Three statements hold at every dyadic interior side n>=2.

1. The response record has genuine hard compatibility constraints.
   A single cell's extremal retained low-mode mean uniquely identifies
   its all-plus boundary. Adjacent all-plus and all-minus response
   labels both have positive individual probability but zero joint
   probability. A finite everywhere-positive potential on the product
   of the individual response alphabets therefore cannot represent
   their true zero-source law.
2. The complete one-cell zero-source factor has surface-order log
   oscillation, bounded above and below by explicit positive multiples
   of n squared. No scalar normalization removes that strong term.
3. The normalized BE raw score is deterministically at most
   C n 2^(-J). Raising K to order n squared to overwhelm a generic
   surface-order activity bound makes the exceptional set empty for
   large n. That operation does not control the remaining strong
   response-record law.

The first statement concerns the **actual** response map, and the
second concerns the **actual** Ising cell partition function. Neither
is a counterexample built from an unrelated probability distribution.
They do not prove that the response pushforward is non-Gibbsian or
that a suitably normalized actual-law weighted activity fails. The
concurrent [component-weight construction](balaban-component-weight.md)
keeps a raw separator collar and compatible fibers precisely to avoid
an unjustified strictly positive product-alphabet representation.

## 2. The zero-source factor before response compression

Write beta=beta_c>0, t=tanh beta, and

\[
Q=\{1,\ldots,n\}^3,\qquad B=\partial_{\rm ext}Q,
\qquad |B|=6n^2.
\tag{LF1}
\]

Every u in B has one neighbor x(u) in Q. Different face indices can
refer to the same interior edge or corner site. For s in {-1,1}^B set

\[
Z_Q(s)=\sum_{\sigma_Q}
\exp\left\{
 \beta\sum_{\substack{\langle x,y\rangle\\x,y\in Q}}
                  \sigma_x\sigma_y
 +\beta\sum_{u\in B}s_u\sigma_{x(u)}
\right\}.
\tag{LF2}
\]

For a finite box tiled by such interiors and an ordinary separator
Sigma, the exact separator density has the form

\[
\nu^\tau(s)=\frac1{\mathcal Z^\tau}
 e^{H_\Sigma^\tau(s)}\prod_Q Z_Q(s_{B_Q}).
\tag{LF3}
\]

Here H_Sigma contains all original bonds with both endpoints on the
separator and its prescribed exterior boundary terms. The outer box
can be chosen with its boundary on separator planes, so every
interior Q couples to the rest only through B_Q. Formula LF3 is the
ordinary DLR factorization; no pair-only form is assigned to log Z_Q.

For the local BM/BE map T_Q, the response marginal is exactly

\[
\nu_{\mathcal T}^\tau(t)
=\frac1{\mathcal Z^\tau}
 \sum_{s_\Sigma}e^{H_\Sigma^\tau(s)}
       \prod_Q Z_Q(s_{B_Q})
       \prod_Q\mathbf1_{\{\mathcal T_Q(s_{B_Q})=t_Q\}}.
\tag{LF4}
\]

At fixed n all image alphabets are finite sets, even though their
mean coordinates are stored as exact real numbers. The indicator
factors in LF4 are indispensable. A small source approximation error
does not replace them with positive independent site weights.

## 3. Strict identification by a retained constant-mode mean

The low-mode space V_J in BM contains the constant on each face for
every J>=0 and polynomial degree p>=0. Let q_F=n^(-1)1_F be the
normalized constant vector on a face. Its normalized insertion is

\[
Z_F=\beta n^{-3/2}\sum_{u\in F}\sigma_{x(u)}.
\tag{LF5}
\]

Thus the sum of its six conditional means is a fixed linear
functional of the exact retained low-mode mean vector:

\[
M_Q(s)=\beta n^{-3/2}
      \sum_{u\in B}\langle\sigma_{x(u)}\rangle_s.
\tag{LF6}
\]

The face-constant vectors need not themselves be elements of the
chosen orthonormal basis; membership in V_J makes LF6 recoverable
from its full retained mean vector.

Extend s_u from {-1,1} to [-1,1] in LF2. This is an ordinary finite
ferromagnetic pair measure with real fields. FKG gives nonnegative
spin covariances. Every one-spin conditional field has magnitude at
most 6 beta, because each original vertex has at most six neighbors
and every boundary amplitude has magnitude at most one. Consequently

\[
\operatorname{Var}_s(\sigma_x)
 \ge v_\beta:=\operatorname{sech}^2(6\beta)>0.
\tag{LF7}
\]

Indeed, the conditional single-spin mean is tanh of a field in
[-6 beta,6 beta]; averaging preserves that range. Differentiation of
the finite sum gives

\[
\begin{aligned}
\partial_{s_u}M_Q(s)
 &=\beta^2 n^{-3/2}
     \sum_{v\in B}
       \operatorname{Cov}_s(\sigma_{x(v)},\sigma_{x(u)})\\
 &\ge\beta^2 n^{-3/2}v_\beta.
\end{aligned}
\tag{LF8}
\]

The v=u term pays the lower bound, and all the other terms are
nonnegative. Flipping the negative boundary spins successively to
plus therefore proves the quantitative strict inequality

\[
\boxed{
M_Q(+)-M_Q(s)
\ge 2\beta^2v_\beta n^{-3/2}
       |\{u\in B:s_u=-1\}|.
}
\tag{LF9}
\]

The spin-flipped version holds at the minimum. In particular the
maximal value of M_Q is attained only by the all-plus boundary,
and the minimal value only by the all-minus boundary.

Let t_Q^+=T_Q(+) and t_Q^-=T_Q(-), with the branch tag included in
T_Q as in BM45--BM47. If the extremal record is on the good branch,
its exact low-mode mean identifies its entire boundary by LF9. If
it is on the bad branch, the retained raw boundary identifies it
directly. Hence, for **every** choice of the fixed J,K,p,s and moment
quantization used in BM/BE,

\[
\boxed{
\{T_Q=t_Q^+\}=\{S_{B_Q}\equiv+1\},\qquad
\{T_Q=t_Q^-\}=\{S_{B_Q}\equiv-1\}.
}
\tag{LF10}
\]

The use of exact mean coordinates matters. Quantizing those mean
coordinates would define a different record and would require its
own analysis; LF10 is not asserted for arbitrary fixed-precision
quantization. The gap in LF9 gives its explicit finite-n scale.

## 4. A hard support constraint in the actual joint law

Use coarse spacing n+1, so two face-adjacent interior cubes Q and Q'
share n squared separator spins. Their opposite extremal labels
cannot coexist:

\[
\boxed{
\nu_{\mathcal T}(T_Q=t_Q^+,T_{Q'}=t_{Q'}^-)=0.
}
\tag{LF11}
\]

Both individual probabilities are positive under the prescribed
infinite-volume Gibbs state. More explicitly, set

\[
p_\beta=(1+e^{12\beta})^{-1}.
\tag{LF12}
\]

The original nearest-neighbor Gibbs conditional probability of
either sign is between p_beta and 1-p_beta. The same interval
persists after conditioning on only some of the other spins, by
the tower property. Exposing a finite cylinder successively gives

\[
p_\beta^{6n^2}
\le\nu_{\mathcal T}(T_Q=t_Q^\pm)
\le(1-p_\beta)^{6n^2}.
\tag{LF13}
\]

These estimates also hold in finite original-spin volumes with an
ordinary fixed or free exterior, provided the displayed boundary
spins are not themselves externally pinned. No FKG assertion for
the response-conditioned law is used.

Equations LF11--LF13 show that the two-cell law has a zero-density
atom relative to the product of its one-cell marginals, although
that product assigns the atom strictly positive mass. Therefore

\[
\inf\frac{d\nu_{\mathcal T,\{Q,Q'\}}}
          {d(\nu_{\mathcal T,Q}\otimes\nu_{\mathcal T,Q'})}=0,
\tag{LF14}
\]

and its log density is unbounded below on the product support.
This rules out an everywhere finite effective Hamiltonian on that
unrestricted product alphabet and an unrestricted two-sided
log-weight comparison. It does not rule out a hard constraint
potential, a compatible-fiber norm, or an augmented record keeping
the shared separator variables. It also does not prove long-range
nonlocality: the constraint exhibited here is between neighbors.

## 5. The one-cell factor has a genuine surface-order strong part

Let Z_Q^f be LF2 with the boundary term removed. Averaging s over
independent uniform signs gives the exact normalization

\[
A_Q:=2^{-6n^2}\sum_s Z_Q(s)
     =Z_Q^{\rm f}(\cosh\beta)^{6n^2}.
\tag{LF15}
\]

There is one cosh factor per exterior boundary spin; repeated
interior indices cause no change because the exterior signs are
averaged independently. Define R_Q(s)=Z_Q(s)/A_Q, so its uniform
boundary average is one. At the all-plus boundary,

\[
R_Q(+)=
\left\langle\prod_{u\in B}
    (1+t\sigma_{x(u)})\right\rangle_{Q,\beta}^{\rm f}.
\tag{LF16}
\]

The zero-field high-temperature expansion has nonnegative
coefficients. On one face choose a matching E_* of n squared/2
nearest-neighbor edges, covering its n squared interior face sites.
This is possible because n is even. For any subset D of E_*,

\[
\left\langle\prod_{e=\{x,y\}\in D}\sigma_x\sigma_y
\right\rangle_{Q,\beta}^{\rm f}\ge t^{|D|}.
\tag{LF17}
\]

For completeness, write the correlation as the ratio of sums of
t to the power of the number of edges over edge sets with boundary
partial D and with empty boundary, respectively. The bijection
H -> H symmetric-difference D sends every even edge set to one with
boundary partial D. Since

\[
|H\mathbin\triangle D|-|H|\le |D|,
\qquad 0<t<1,
\tag{LF18}
\]

the numerator term is at least t^|D| times its paired denominator
term. This proves LF17 without an additional correlation theorem.

The expansion in LF16 contains, among its nonnegative terms, all
subsets consisting of the two boundary indices attached to each
edge of D. Keeping only these terms yields

\[
\boxed{
R_Q(+)\ge\sum_{D\subset E_*}t^{2|D|}t^{|D|}
=(1+t^3)^{n^2/2}.
}
\tag{LF19}
\]

Since the mean of R_Q is one, its minimum is at most one. The
trivial comparison of the boundary Hamiltonians in LF2 gives
|log Z_Q(s)-log Z_Q(s')|<=2 beta |B|. Combining these observations,

\[
\boxed{
\frac{n^2}{2}\log(1+\tanh^3\beta)
\le\operatorname{osc}_s\log Z_Q(s)
\le12\beta n^2.
}
\tag{LF20}
\]

Thus the surface order is present in the exact model. For every
positive scalar c_n,

\[
\sup_s|\log(Z_Q(s)/c_n)|
\ge\frac{n^2}{4}\log(1+\tanh^3\beta).
\tag{LF21}
\]

In particular, deterministic normalization of the full cell factor
cannot make it uniformly small in an all-record log sup norm.
The natural activity R_Q-1 also satisfies

\[
\|R_Q-1\|_\infty\ge(1+\tanh^3\beta)^{n^2/2}-1.
\tag{LF22}
\]

These are statements about the unconditioned cell factor. They do
not give a lower bound on this factor restricted to BE-bad records,
and they do not imply that a connected ratio relative to a strong
critical reference retains the same growth. Those are distinct
quantities.

## 6. A deterministic ceiling on the normalized raw score

Use exactly the BM/BE face frame and its normalization
Z_(j,k)=n^(-1/2) q_(j,k) dot B, where B_u=beta sigma_(x(u)).
The complete face coefficient frame is orthonormal in the
6n-squared-dimensional face-index space. Consequently, for every
microscopic configuration,

\[
\sum_{j\ge J,k}2^{-2sj}Z_{j,k}^2
\le2^{-2sJ}n^{-1}\|B\|_2^2
=6\beta^2 n\,2^{-2sJ}.
\tag{LF23}
\]

The repeated interior indices at edges and corners do not affect
this Euclidean Parseval estimate. Taking any conditional expectation
preserves the deterministic bound.

Write the BE18 normalization as

\[
\tau_J=A_{p,s,\beta}2^{-(2s-1)J},\qquad
A_{p,s,\beta}
=\frac{18r_p(5\beta/4)}{1-2^{1-2s}},\qquad
r_p=\frac{(p+1)(p+2)}2.
\tag{LF24}
\]

For the normalized raw score used in the direction document,

\[
\boxed{
0\le\widetilde V_Q(S)
\le b_{p,s,\beta}n2^{-J},\qquad
b_{p,s,\beta}
=\frac{4\beta(1-2^{1-2s})}{15r_p}.
}
\tag{LF25}
\]

At or above the terminal detail level the tail is empty. For all
other levels, the displayed bound is sufficient and independent of
the boundary record, the original measure, and any source tilt used
only to take the conditional expectation. It is a deterministic
ceiling, distinct from the stronger typical-record probability bound
derived through Gaussian flows in BE.

## 7. Why a worst-record surface payment can become vacuous

Suppose an attempted component estimate bounds an unnormalized
weight in absolute value by exp(c_s n^2 |C|), with c_s>0 fixed, and
then multiplies that worst-record bound by the BE joint probability

\[
\Pr\{C\text{ is all bad}\}
\le\exp\left\{
-\left(\frac K{8c_0}-\frac{\log2}{2c_0}\right)|C|
\right\},\qquad c_0=64.
\tag{LF26}
\]

For example, summing connected components on a degree-D_0 graph
by the existing depth-first bound would require this sufficient
condition:

\[
K>8c_0c_s n^2+16c_0\log D_0+4\log2.
\tag{LF27}
\]

However LF25 gives the implication

\[
K\ge b_{p,s,\beta}n2^{-J}
\quad\Longrightarrow\quad
\{\widetilde V_Q>K\}=\varnothing
\quad\text{for every }Q.
\tag{LF28}
\]

Therefore, for large n and any J>=0, the surface-order choice in
LF27 makes every cell good before the probability estimate is used.
The exceptional activity sum then vanishes tautologically. The full
good-record interaction in LF4, including LF14 and LF20, remains.

This is a diagnostic for the stated **proof scheme**, not a theorem
that every nonvacuous exceptional activity norm must grow as n
squared. The joint dependence between weights and exceptional
records may improve the actual-law weighted estimate; subtraction
of a strong local reference may cancel the surface term; compatible
conditional kernels may have a different normalization. Each of
those changes has to appear in the definition of the activity.

## 8. Constructive handoff

The safe local object is a positive weight on its explicitly
specified compatible fiber, with any necessary raw separator collar
retained. A hard compatibility factor is allowed to vanish. It is
not bounded by pretending that the product of response alphabets is
the true support. The strong cell factors in LF3 also remain in the
reference action unless a demonstrated ratio cancels them.

The companion component-weight construction supplies such a local
raw-collar integration; the companion weighted-activity construction
keeps the actual conditional law when charging exceptional events.
The present calculation explains why neither object should be
replaced by a bounded positive product-alphabet Hamiltonian, and why
an all-record surface bound followed by a larger K does not by itself
give the requested critical-scale activity control.

What remains open is a nonvacuous local activity norm, stable enough
for the intended contraction or iteration, for the response-only law
after the retained raw collar is removed. The original non-Gaussian
conformal scaling limit remains open.

## Source and derivation record

* [balaban-boundary-mode.md](balaban-boundary-mode.md), BM3--BM4,
  BM13--BM14 and BM40--BM49: finite cell, face normalization, exact
  retained low-mode means, good/bad map and source scope.
* [balaban-exceptional-response.md](balaban-exceptional-response.md),
  BE14--BE18 and Section 8: joint actual-law probability budget and
  the exact trace normalization used in LF24.
* Fortuin--Kasteleyn--Ginibre, *Correlation inequalities on some
  partially ordered sets*, Communications in Mathematical Physics
  22 (1971), 89--103,
  [publisher record](https://link.springer.com/article/10.1007/BF01651330):
  ordinary finite ferromagnetic positive association, including real
  magnetic fields. The publisher's abstract and bibliographic record
  were consulted. This familiar input is applied only before imposing
  response-label constraints; its full proof was not independently
  rechecked here.

The strict extremal-coordinate bound, actual hard zero, explicit
surface lower bound, raw-score ceiling and vacuity test are the finite
derivations in this note. The surface lower bound uses its displayed
high-temperature identity and symmetric-difference bijection; it
does not import a critical asymptotic or a non-Gaussian lower bound.
