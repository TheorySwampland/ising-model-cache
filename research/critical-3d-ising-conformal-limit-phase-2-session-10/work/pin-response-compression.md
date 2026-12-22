# Endpoint-balanced pin response and an unweighted strong-covariance reduction

Date: 2026-10-29. Ninth exploration batch, initially frozen at main
0b0279a3e709174b94e363dde490f7096df736fb.
The repository guide and complete unit ENTRY.md were reread.
Other units are read-only. These are forward derivations, without
an independent audit or a rerun of unchanged certificates.

Recovery record: an interruption before publication removed the
uncommitted manuscript. This file restores the completed derivation
and its exact coefficient appendix from the retained research record.
The entry was reread in full on recovery. No mathematical claim or
constant was changed, except to make the already intended cube range
n>=2 explicit. The finite calculation was not rerun for this recovery.

## 1. Result and the precise remaining compression task

OL gave an exact exterior-pin difference formula and a smooth-source
trace-norm code. Here the original, unsmoothed cube covariance is
reduced to a directly defined pair-response matrix, with an operator
error of order 1/n. The estimate is pointwise in every exterior
record and every finite real one-spin field. No average original-law
rarity, source entropy budget, or assumed eigenvector regularity is
used for this reduction.

The pair parameter is the maximum covariance obtainable by changing
only the fields at the two endpoints. It is also a bounded transform
of a difference of two hard-pin conditional log odds. Unlike a raw
mean, it is exactly independent of both endpoint fields. The original
DSS inequality bounds this balanced response by the original zero-field
two-point function.

A universal two-spin calculation gives a first approximation with
error O(theta^2) and a quadratic correction with error at most
40 theta^3. Surface sums of the latter error are finite. Consequently
the normalized full matrix has an O(1/n) operator approximation.
For every 1/2<s<1, this transfers the actual SP34 fourth-power target
without a spectral-gap assumption:

\[
 \left|\sqrt{\operatorname{tr}(W_s^2C^4)}
       -\sqrt{\operatorname{tr}(W_s^2K_2^4)}\right|
 \le C n^{s-1}\sqrt{\log(2n)}\longrightarrow0 .
 \tag{PR1}
\]

K_2 is explicitly defined below from the balanced pin responses and
the actual one-site means and variances. Those variance factors must
remain. They are bounded diagonal multipliers in Euclidean norm,
but no spatial source regularity for them is asserted.

The note also gives direct-coordinate code alphabets and an explicit
two-part error criterion. The displayed elementary alphabet is large;
there is no claim of an o(n)-information Euclidean code. The new
continuation target is to compress the variance-dressed balanced
response matrix, rather than reconstructing the whole raw mean vector
as an intermediate step. OL's mean-information lower bound is not
being asserted for variances or for this response matrix.

## 2. The actual conditional kernel and the two-spin parameter

Write beta=beta_c and let I_n be the original n-cube,
n=2^N with N>=1, so n>=2.
Let S be any adjacent exterior-spin assignment. Allow an arbitrary
finite real field a=(a_x:x in I_n), and let

\[
 K=K_{S,a}
 \propto \exp\!\left(
 \beta\!\!\sum_{\{x,y\}\subset I_n,\ x\sim y}\!\!\sigma_x\sigma_y
 +\sum_{x\in I_n}
      \left[a_x+\beta\!\!\sum_{\substack{y\notin I_n\\y\sim x}}
                        S_y\right]\sigma_x\right).
 \tag{PR2}
\]

The field a may depend on S when the resulting pointwise bounds are
averaged. Its values may also grow with n. Only finiteness at each
fixed cube is required. This is still an ordinary pair-Ising kernel
for each fixed record and field. An arbitrary nonlinear core tilt
is not included.

For distinct physical sites x,y in I_n put

\[
 m_x=K\sigma_x,\quad d_x=1-m_x^2,\quad
 c_{xy}=\operatorname{Cov}_K(\sigma_x,\sigma_y),\quad
 p_{st}=K(\sigma_x=s,\sigma_y=t).
 \tag{PR3}
\]

All four probabilities are positive. The exact two-spin marginal
has a unique representation proportional to
exp(h_x s+h_y t+J_{xy}st), where

\[
 J_{xy}=\frac14\log\frac{p_{++}p_{--}}
                              {p_{+-}p_{-+}}\ge0,\qquad
 \theta_{xy}=\tanh J_{xy}\in[0,1).
 \tag{PR4}
\]

Nonnegativity follows from ferromagnetic association:
p_{++}p_{--}-p_{+-}p_{-+}=c_{xy}/4>=0.
This is the ordinary two-spin log-odds parametrization, not a
pair truncation of the full cube action.

Changing only a_x and a_y multiplies p_{st} by a common normalizer
and exp(delta_x s+delta_y t). These factors cancel from the cross
ratio in PR4. Therefore

\[
 \boxed{\quad
 \theta_{xy}\text{ is exactly invariant under both endpoint fields.}
 \quad}
 \tag{PR5}
\]

In particular every exterior pin whose only interior neighbor is x
or y may be flipped without changing theta_{xy}. At an edge or
corner, every adjacent exterior pin contributing to that endpoint
field has the same invariance. Other exterior spins and other
interior fields remain genuine arguments of theta_{xy}.

There is a direct one-pin description. Let
m_x^{y,+}=K(sigma_x|sigma_y=+1) and
m_x^{y,-}=K(sigma_x|sigma_y=-1). Then

\[
 \boxed{
 J_{xy}=\frac12\left[
       \operatorname{arctanh}m_x^{y,+}
       -\operatorname{arctanh}m_x^{y,-}\right].
 }
 \tag{PR6}
\]

The field at y disappears on conditioning. In the difference in
PR6, the field at x cancels additively. This is a difference of
conditional log odds, not a small finite-difference approximation.

The ordinary normalized hard-pin influence is

\[
 \frac{c_{xy}}{d_y}
   =\frac{m_x^{y,+}-m_x^{y,-}}2.
 \tag{PR7}
\]

For an adjacent exterior pin at y, OL29--OL30 also express this
same ratio as the exterior-flip mean difference at x divided by
the exterior-flip mean difference at y. PR6 is the further
endpoint-field normalization of that response.

## 3. Balancing endpoints gives an original uniform comparison

Set delta_x=-h_x and delta_y=-h_y in the effective marginal above.
This changes only two real fields in PR2. The resulting pair
marginal is proportional to exp(J_{xy}st), so its means vanish
and its covariance equals theta_{xy}. More generally the
two-spin formulas in the next section show that no endpoint
fields produce a larger covariance. Hence

\[
 \theta_{xy}
 =\sup_{u,v\in\mathbb R}
       \operatorname{Cov}_{K^{\,u\sigma_x+v\sigma_y}}
                             (\sigma_x,\sigma_y).
 \tag{PR8}
\]

Every kernel in this supremum keeps the original ferromagnetic
edges. Applying Ding--Song--Sun Corollary 1.3 to the balanced
kernel, and then the zero-field free-volume comparison, gives

\[
 \boxed{
 0\le c_{xy}\le\theta_{xy}
       \le G_{I_n}^{\rm free}(x,y)
       \le G(x-y)
       \le\frac{A}{1+\|x-y\|_\infty}.
 }
 \tag{PR9}
\]

A>=1 is an inherited constant in the original critical infrared
bound. The added fields in PR2 can have either sign or any finite
magnitude. This comparison does not divide by d_x or d_y, so it
remains uniform when a site is nearly frozen by its field.

Different pairs generally require different balancing fields.
Thus the matrix (theta_{xy}) is not being declared the covariance
matrix of one common balanced law, or positive semidefinite.
Only the valid pairwise comparison PR9 is used.

## 4. Complete finite two-spin calculation

Write t=theta_{xy}, X=tanh h_x, Y=tanh h_y, and b=1+tXY.
Direct evaluation of the two-spin partition function gives

\[
 \begin{split}
 m_x&=\frac{X+tY}{b},&
 m_y&=\frac{Y+tX}{b},\\
 c_{xy}&=\frac{t(1-X^2)(1-Y^2)}{b^2},\\
 d_x&=\frac{(1-X^2)(1-t^2Y^2)}{b^2},&
 d_y&=\frac{(1-Y^2)(1-t^2X^2)}{b^2}.
 \end{split}
 \tag{PR10}
\]

These identities include all effects of the integrated cube in
h_x,h_y,t. There is no approximation at this step.

For completeness c_{xy}<=t follows directly. If XY>=0 the
denominator is at least one. If XY<0, then
(1-X^2)(1-Y^2)<=(1-|XY|)^2<=(1-t|XY|)^2.
Equality is obtained at X=Y=0, proving the maximum in PR8.

Two useful uniform remainders are

\[
 \boxed{
 |c_{xy}-d_xd_y t|\le8t^2,
 }
 \tag{PR11}
\]

and

\[
 \boxed{
 \left|c_{xy}
       -d_xd_y\left(t+2m_xm_y t^2\right)\right|
 \le40t^3.
 }
 \tag{PR12}
\]

They hold for every 0<=t<1 and every X,Y in (-1,1), with constants
independent of the endpoint fields.

### Proof of the first remainder

Put u=XY and v=X^2+Y^2. Dividing the first approximation by
c_{xy} when it is nonzero gives

\[
 \frac{d_xd_y t}{c_{xy}}
 =\frac{(1-t^2X^2)(1-t^2Y^2)}{(1+tu)^2}.
\]

The numerator difference from (1+tu)^2 has absolute value at most
2t+3t^2. For t<=1/4, this gives
abs(c-d_xd_y t)<= (44/9)t^2, using c<=t.
For t>=1/4, use c<=t and d_xd_y<=1 to bound the difference
by 2t<=8t^2. This proves PR11, including the zero cases.

### Proof of the quadratic remainder

Let

\[
 B=(1-t^2X^2)(1-t^2Y^2)=1-t^2v+t^4u^2,\quad
 M=(X+tY)(Y+tX)=u+tv+t^2u.
\]

The exact error in PR12 is

\[
 \frac{t(1-X^2)(1-Y^2)}{(1+tu)^6}
       \left[(1+tu)^4-B(1+tu)^2-2tBM\right].
 \tag{PR13}
\]

The bracket is t^2 P(t;u,v), where

\[
 \begin{split}
 P(t;u,v)={}&(5u^2-v)
       +(4u^3+4uv-2u)t\\
 &+(u^4-u^2+vu^2+2v^2)t^2\\
 &+(-4u^3+2uv)t^3
       +(-u^4-2u^2v)t^4-2u^3t^5 .
 \end{split}
 \tag{PR14}
\]

Since abs(u)<=1 and 0<=v<=2, absolute coefficient bounds for P
are respectively 7,14,12,8,5,2. Also c<=t implies
(1-X^2)(1-Y^2)<=(1+tu)^2. For t<=1/4 the absolute error is
therefore at most

\[
 t^3\left(\frac43\right)^4
       \left(7+\frac{14}{4}+\frac{12}{4^2}
                   +\frac8{4^3}+\frac5{4^4}+\frac2{4^5}\right)
 =\frac{1945}{54}t^3<40t^3.
 \tag{PR15}
\]

For t>=1/4, the triangle inequality gives
abs(error)<=2t+2t^2. Dividing by t^3 costs at most
2/(1/4)^2+2/(1/4)=40. This proves PR12 on the entire domain.

Section 10 preserves the exact Fraction-only calculation of
PR14--PR15. It was a new finite coefficient calculation, not a
rerun of a prior certificate. The analytic argument above proves
the statement for all finite two-spin parameters.

## 5. Surface geometry turns these remainders into operator errors

Use the original six-face occurrence frame, d=6n^2, and write
x(u) for its physical site. Define

\[
 Z_u=\frac{\beta}{\sqrt n}\sigma_{x(u)},\qquad
 C=\operatorname{Cov}_K(Z),\qquad
 D=\operatorname{diag}(d_{x(u)}).
 \tag{PR16}
\]

For x(u) different from x(v), set theta_{uv}=theta_{x(u)x(v)}.
Set theta_{uv}=0 whenever the physical sites agree. The latter
convention includes the diagonal and all repeated edge/corner
occurrences. Define the symmetric matrices

\[
 \begin{split}
 (K_1)_{uv}
    &=\frac{\beta^2}{n}d_{x(u)}d_{x(v)}\theta_{uv},\\
 (K_2)_{uv}
    &=\frac{\beta^2}{n}d_{x(u)}d_{x(v)}
       \left[\theta_{uv}
             +2m_{x(u)}m_{x(v)}\theta_{uv}^2\right].
 \end{split}
 \tag{PR17}
\]

Neither matrix is presumed positive semidefinite. The second
correction can have either sign. Each is a matrix-valued statistic
of the actual conditional law PR2.

Here are explicit sufficient geometric constants. Put L_n=N+1.
For any physical x, a ball of radius 2^{k+1} meets the six-face
occurrence frame in at most 150 4^k points. Decomposing into
annuli 2^k<=1+norm(x-x(v))_infinity<2^{k+1} gives

\[
 \begin{split}
 \sup_u\sum_v
       \left[\frac{A}{1+\|x(u)-x(v)\|_\infty}\right]^2
       &\le150A^2L_n,\\
 \sup_u\sum_v
       \left[\frac{A}{1+\|x(u)-x(v)\|_\infty}\right]^3
       &\le300A^3.
 \end{split}
 \tag{PR18}
\]

The same decomposition gives the row bound 300 A n for the
first power. One may replace the displayed kernel by its
minimum with one. The estimates count face occurrences, not
independent copies of edge or corner spins.

At most three occurrences in a row have the same physical site.
The covariance on each such entry is beta^2 d_x/n, whereas
K_1 and K_2 have been set to zero there. Their total row cost is
at most 3beta^2/n. On all other entries apply PR11 or PR12,
then PR9 and PR18. The symmetric row-sum bound proves

\[
 \boxed{
 \begin{split}
 \|C-K_1\|_{\rm op}
 &\le\delta_{1,n}
   :=\frac{\beta^2}{n}(3+1200A^2L_n),\\
 \|C-K_2\|_{\rm op}
 &\le\delta_{2,n}
   :=\frac{B_\beta}{n},\qquad
 B_\beta=\beta^2(3+12000A^3).
 \end{split}}
 \tag{PR19}
\]

These estimates are uniform in every S and every finite field a.
In particular no bound on the size or sign of a is needed.
They apply before choosing a law for S.

For later use let

\[
 F_n=30\beta^2A\sqrt{L_n},\qquad C_G=300\beta^2A.
 \tag{PR20}
\]

The same pointwise comparisons and PR18 imply

\[
 \|C\|_F\le F_n,\qquad
 \|K_1\|_F\le F_n,\qquad
 \|K_2\|_F\le3F_n,\qquad
 \|C\|_{\rm op},\ \|K_1\|_{\rm op}\le C_G.
 \tag{PR21}
\]

For K_2 use
abs(theta+2m_xm_y theta^2)<=3theta.
The vanishing operator difference does not claim a small trace
difference: the omitted diagonal has surface-order rank and trace
of order n. It is the strong matrix response and the fourth-power
target that are transferred.

## 6. Gap-free transfer of the actual weighted spectral target

Let W_s be the SP8 source-weight matrix, with any of its fixed
patch polynomial degrees. Only
norm(W_s)_op<=sqrt(2)n^s is used below. Set

\[
 \Phi_C=\operatorname{tr}(W_s^2C^4)
       =\|W_sC^2\|_F^2,\qquad
 \Phi_2=\operatorname{tr}(W_s^2K_2^4)
       =\|W_sK_2^2\|_F^2.
 \tag{PR22}
\]

The identities hold without commutation of W_s with either
matrix. K_2 being symmetric suffices for Phi_2>=0.
Since
C^2-K_2^2=(C-K_2)C+K_2(C-K_2),
PR19--PR21 give

\[
 \boxed{
 |\sqrt{\Phi_C}-\sqrt{\Phi_2}|
 \le e_{n,s}:=
 120\sqrt2\,\beta^2A B_\beta\,
                    n^{s-1}\sqrt{L_n}.
 }
 \tag{PR23}
\]

This tends to zero for every fixed s<1, and in particular in
SP34's relevant range 1/2<s<1. There is no eigenvalue threshold
or spectral gap in this comparison.

For any probability law rho on records and any choice of finite
linear field a(S), the same deterministic error yields, for
1<=p<=infinity,

\[
 \boxed{
 \left|\|\Phi_C\|_{L^p(\rho)}^{1/2}
       -\|\Phi_2\|_{L^p(\rho)}^{1/2}\right|
 \le e_{n,s}.
 }
 \tag{PR24}
\]

Thus the desired uniform L^p bound for the original weighted
fourth moment is equivalent to that bound for the explicit
variance-dressed balanced pin matrix, up to a vanishing error.
No source or record distribution is replaced in this assertion.
The endpoint s=1 is not paid by PR23.

A threshold version is available when useful. Let tau>g>0 and
put E=1_[tau,infinity)(C), F=1_[tau-g,infinity)(K_2).
The separated spectral intervals and the Sylvester integral
for (I-F)E give

\[
 \|(I-F)E\|_{\rm op}\le\frac{B_\beta}{ng},
 \qquad
 \|W_sE\|_{\rm op}
 \le\|W_sF\|_{\rm op}
       +\frac{\sqrt2B_\beta}{g}n^{s-1}.
 \tag{PR25}
\]

Indeed the off-diagonal Sylvester equation has forcing
(I-F)(K_2-C)E; integrating its two separated spectral semigroups
costs 1/g. This is a comparison with the stated lower threshold,
not an unqualified continuity assertion for a discontinuous
spectral projector.

## 7. Direct response-code costs, with the variance factors retained

For Euclidean covariance coding the first approximation already
suffices, because delta_{1,n}->0. Let

\[
 \mathcal B_{uv}=\frac{\beta^2}{n}\theta_{uv},\qquad
 K_1=D\mathcal B D.
 \tag{PR26}
\]

The field-invariant parameter is theta, but the actual covariance
has both diagonal variance factors. They may not be discarded
or silently treated as known side information.

### A finite direct-coordinate benchmark

Let
g_{uv}=min(1,A/(1+norm(x(u)-x(v))_infinity)).
For distinct physical sites, 0<=theta_{uv}<=g_{uv}.
Fix 0<delta<1. Quantize each d_x in [0,1] downward to a grid
of step delta, and quantize theta_{uv}/g_{uv} downward with the
same step, using one symmetric pair entry. Same-site entries
are fixed to zero. Then

\[
 \|D\mathcal B D-\widehat D\,\widehat{\mathcal B}\,\widehat D\|_{\rm op}
 \le3C_G\delta.
 \tag{PR27}
\]

The entry error is at most
3delta beta^2 g_{uv}/n, so this is the paid surface row sum,
not a dimension-free inference from an entrywise absolute grid.
The code has the finite alphabet bound

\[
 \boxed{
 \log|\mathcal T_\delta|
 \le\frac{d(d+1)}2\log(2+\delta^{-1}),\qquad d=6n^2,
 }
 \tag{PR28}
\]

where repeated physical coordinates only reduce the count.
Its decoded matrix has error at most delta_{1,n}+3C_Gdelta
from C. If a positive semidefinite decoder is required, taking
the positive part changes this bound by at most another copy
of the same error: every negative eigenvalue is already bounded
by its operator distance from C.

The alphabet is O(n^4 log(1/delta)) in logarithmic size, not
o(n). It is a directly reproducible benchmark, not the desired
compression theorem. Spectral low-rank coding from the inherited
cubic trace budget gives a different generic baseline; it does
not resolve the original orientation-information gate either.

The code in PR28 encodes one actual field choice. For a specified
map a=a(S) it is a function of S with the same cardinal bound.
It is not a single finite code of every finite-field profile
simultaneously. Such a source-chart statement would require its
own parameter and continuity budgets, as in OL.

### A useful two-part accuracy criterion

Suppose a joint finite code gives a diagonal estimate
0<=Dhat<=I and an estimate Bhat of the normalized balanced
matrix in PR26. Since norm(B)_op<=C_G, pointwise

\[
 \boxed{
 \|C-\widehat D\,\widehat{\mathcal B}\,\widehat D\|_{\rm op}
 \le\delta_{1,n}
       +\|\mathcal B-\widehat{\mathcal B}\|_{\rm op}
       +2C_G\|D-\widehat D\|_{\rm op}.
 }
 \tag{PR29}
\]

A mean-square diagonal budget is also sufficient. For any chosen
record law rho set
eta_D^2=d^{-1}E_rho sum_u(d_{x(u)}-dhat_u)^2 and
e_B=E_rho norm(B-Bhat)_op. PR18 gives
sum_v B_{uv}^2<=150 beta^4 A^2 L_n/n^2.
The Frobenius product bound for the two diagonal-error terms
therefore gives

\[
 \boxed{
 E_\rho\|C-\widehat D\,\widehat{\mathcal B}\,\widehat D\|_{\rm op}
 \le\delta_{1,n}+e_B+
                  60\beta^2A\sqrt{L_n}\,\eta_D.
 }
 \tag{PR30}
\]

Thus e_B->0 and eta_D sqrt(log n)->0 would pay full
Euclidean error, provided the joint code's information also
satisfies the proposed budget. If separate alphabets are used,
their logarithmic sizes add; no cancellation of their information
cost is asserted. Literal coordinatewise variance quantization
still costs order n^2 log(1/delta), and cannot be labelled cheap.

At zero extra field, finite energy gives
d_x>=q_*=sech^2(6beta) uniformly in S. Consequently

\[
 \|D^{-1}CD^{-1}-\mathcal B\|_{\rm op}
 \le q_*^{-2}\delta_{1,n}.
 \tag{PR31}
\]

This identifies the balanced pin kernel as the actual doubly
variance-normalized response up to a vanishing unweighted error.
The inverse-variance statement needs the displayed lower bound;
PR19 itself did not need it and remains uniform at arbitrarily
large finite fields.

Bounded invertibility of D in Euclidean norm does not bound
W_s D W_s^{-1} uniformly. In particular PR23 does not allow
replacement of the variance-dressed K_2 by an undressed
theta matrix in the weighted SP target. The diagonal/source
conversion is a genuine remaining input.

OL36 concerns accurate reconstruction of the full raw mean
vector. PR26--PR30 use variances and a difference of log odds;
that theorem does not establish an information lower bound
for these quantities or their matrix product. Conversely it
cannot be used as a justification for recovering raw means
at negligible cost before forming this code.

## 8. Common-record interpretation and the remaining actual target

All pin means and marginal probabilities above are computed
inside one declared K_{S,a}. For example, a two-copy measurement
of hard-pin responses must use the joint law

\[
 \rho(dS)\,
 K_{S,a}(\,d\sigma^{+}\mid\sigma_y=+1)\,
 K_{S,a}(\,d\sigma^{-}\mid\sigma_y=-1).
 \tag{PR32}
\]

Its pin normalizers K_{S,a}(sigma_y=+1) and
K_{S,a}(sigma_y=-1) remain part of these kernels. Sampling
independent full spin states and then imposing pins would
change the record law and is not this construction.

The cross ratio can equivalently use the four partition functions
Z_{xy}^{st} with the two interior endpoint spins fixed:
exp(4J)=Z^{++}Z^{--}/(Z^{+-}Z^{-+}).
The overall cube normalizer and endpoint field factors cancel
inside this exact ratio. That cancellation does not remove
conditional normalizers from a replicated averaging law.

The new actual-kernel target is now explicit. Either:

* prove an information-efficient operator decoder directly for
  the variance-dressed pin matrix K_1 or K_2; or
* prove the weighted fourth-moment estimate for the explicit
  matrix K_2, at the actual common-record law.

PR19 and PR23 then transfer the corresponding assertion to the
original Hessian without a smooth-source operator conversion.
PR29--PR30 expose sufficient separate kernel and variance
budgets if that factorization is useful.

None of these remaining bounds is proved here. Endpoint-field
invariance removes a precise local dependence, but entries can
still depend on the rest of the exterior record. Combining all
such entries can still reveal that record. Pointwise inverse-
distance bounds do not by themselves pay matrix orientation
information or spatial regularity.

## 9. Sources and current-scope synthesis

The standard two-spin marginal representation, elementary
ferromagnetic association, and exact original DLR pinning are
used at their stated finite scopes. The source of the arbitrary-
field comparison is Ding, Song and Sun,
[A New Correlation Inequality for Ising Models with External Fields](https://arxiv.org/pdf/2107.09243v3),
Corollary 1.3, equation (1.4). Its finite-field and free-boundary
scope was read for the new endpoint-balancing application before
the interruption. No higher mixed-field cumulant inequality is
assumed.

The original infrared constant and face frame are inherited from
session 2's balaban-boundary-mode.md and this unit's OM/OC notes.
OL29--OL36 provide the preceding exterior-pin identity and the
separate full-mean information barrier. SP8/SP34 provide the
weighted fourth-moment target. SH18 is an earlier conditional
shell-predictor route; the present reduction instead uses the
actual two-endpoint marginal and is gap-free at the fourth-moment
level. No literature-priority claim is made for the elementary
ingredients.

A bounded relevant-source reading at frozen main
0b0279a3e709174b94e363dde490f7096df736fb found the following
advances and distinctions:

* Session 8 now pays all remote endpoint geometries, rather than
  the earlier aspect-ratio window. Its
  [local-physical-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/local-physical-response.md),
  LP25--LP27 and Section 8, controls every bounded defect on a
  fixed physical window in the actual critical quartic law.
  Its signed distant-pair functional is not replaced by a
  positive physical-spin density.
* The same unit's
  [quartic-multisource-comparison.md](https://github.com/TheorySwampland/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-multisource-comparison.md),
  QMC24--QMC25 and Section 8, genuinely includes the complete
  distant exterior record. It is averaged TV for a fixed,
  source-free local observation, with the stated three-scale
  limits. It is not a bound at every exterior assignment or
  a growing window containing the source endpoints.
* Session 9's
  [fixed-strength-contact-transport.md](https://github.com/TheorySwampland/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/fixed-strength-contact-transport.md),
  FS22--FS26 and Section 10, supplies a controlled quasilocal
  family of conditional means, with the original retained
  marginal and smooth deterministic parameter profiles. Its
  magnetic amplitude can be nontrivial. It does not identify
  the current cube's variance factors with a smooth scalar,
  or extend to arbitrary changed retained marginals.
* The session-6 status at that same baseline, Section 14.4,
  records the connected-endpoint mark certificate and the
  distinction between bulk local recovery and a connection-
  conditioned endpoint. No such connected-endpoint premise is
  inserted into PR19 or supplied by the preceding bulk results.

These source statements are credited without being used outside
their models or conditioning fields. The complete original
non-Gaussian conformal-limit proposition and the requested
low-information strong-covariance code remain open.

## 10. Reproducible new finite coefficient calculation

The only new computation was a standard-library Fraction
expansion of the polynomial in PR13. It returned exact equality
with PR14, the small-t bound 1945/54, and the large-t bound 40.
Here are its complete reproducible inputs. This calculation
checks a finite identity and rational bounds; the all-size
operator statements use the analytic surface sums above.

~~~python
from fractions import Fraction as F

def add(*polys):
    out = {}
    for p in polys:
        for k, v in p.items():
            out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}

def scale(p, c):
    return {k: v*c for k, v in p.items() if v*c}

def mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            k = tuple(i+j for i, j in zip(a, b))
            out[k] = out.get(k, F(0)) + x*y
    return {k: v for k, v in out.items() if v}

def power(p, n):
    out = {(0, 0, 0): F(1)}
    for _ in range(n):
        out = mul(out, p)
    return out

one = {(0, 0, 0): F(1)}
u = {(1, 0, 0): F(1)}
v = {(0, 1, 0): F(1)}
t = {(0, 0, 1): F(1)}
d = add(one, mul(t, u))
b = add(one, scale(mul(power(t, 2), v), -1),
        mul(power(t, 4), power(u, 2)))
m = add(u, mul(t, v), mul(power(t, 2), u))
numer = add(power(d, 4), scale(mul(b, power(d, 2)), -1),
            scale(mul(mul(t, b), m), -2))
terms = [
    add(scale(power(u, 2), 5), scale(v, -1)),
    add(scale(power(u, 3), 4), scale(mul(u, v), 4), scale(u, -2)),
    add(power(u, 4), scale(power(u, 2), -1),
        mul(v, power(u, 2)), scale(power(v, 2), 2)),
    add(scale(power(u, 3), -4), scale(mul(u, v), 2)),
    add(scale(power(u, 4), -1), scale(mul(power(u, 2), v), -2)),
    scale(power(u, 3), -2),
]
expected = {}
for j, p in enumerate(terms):
    expected = add(expected, mul(power(t, j+2), p))
assert numer == expected
bounds = [7, 14, 12, 8, 5, 2]
small = sum(F(c)*F(1, 4)**j for j, c in enumerate(bounds))*F(4, 3)**4
large = 2/F(1, 4)**2 + 2/F(1, 4)
assert small == F(1945, 54)
assert small < 40 and large == 40
print(small, large)
~~~

It was run once with uv run python and the task-specific cache
before the interrupted publication. The complete calculation is
restored here from that record; it was not run again for recovery.
No unchanged numerical certificate or checker was rerun.

## 11. Bounded publication-scope update

The sole publication update was read at immutable main
e452aaf074acf517e4fafc26c3fc84aec0c2c291 before the interruption.
This reading covered the session-2 and session-5 status statements
and the directly relevant sections cited below; it is not a complete
current-source survey or an independent audit. Later remote changes
preserved by the integrating commit are outside this bounded reading.

Session 2 supplies an actual adaptive response code with its
complete complexity paid. In
[balaban-resolution-stopping.md](https://github.com/TheorySwampland/ising-model-cache/blob/e452aaf074acf517e4fafc26c3fc84aec0c2c291/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-resolution-stopping.md),
BRS14--BRS20 give all-record log-MGF approximation on the fixed
boundary-source ball ||a||_(p,s)<=R, s>1/2, with actual entropy
n^o(1) under the stated bounded retained-tilt budget A_X. This
includes the first-success depth, rounded low means and the
growing-degree centered-shape alphabet. Its common original
separator law and source reconstruction are explicit in
BRS21--BRS23. Thus the remaining task here is not an absence of
finite response codes or unpaid depth in that construction. It
is the stronger unweighted operator or weighted-fourth-moment
statement for PR17. No dimension-free conversion from that
smooth-source chart to the full Euclidean face ball is supplied
by BRS20.

The same unit's
[balaban-tube-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/e452aaf074acf517e4fafc26c3fc84aec0c2c291/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-tube-response.md),
BTU8--BTU11 and BTU26--BTU27, pays a weighted detail trace and
operator estimate at every real site field on its specified
bounded-width raw tubes. The actual changed-law path still keeps
the explicit boundary mean-profile budget. This is a useful
parallel original-kernel estimate; it does not assert the full
cube's positive-regularity fourth moment in PR22. The status's
new truncation transport also keeps the added raw action visible;
it does not turn a general nonlinear raw perturbation into a
pair Ising field for the DSS application in PR9.

Session 5's
[weak-source-local-concentration.md](https://github.com/TheorySwampland/ising-model-cache/blob/e452aaf074acf517e4fafc26c3fc84aec0c2c291/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/weak-source-local-concentration.md),
WL19--WL23, proves source-uniform concentration of fixed-dimensional
diffuse averages of bounded, fixed-radius local covariance records,
using an original-spin lift with vanishing perturbation site norm.
Its
[block-gaussian-source-experiment.md](https://github.com/TheorySwampland/ising-model-cache/blob/e452aaf074acf517e4fafc26c3fc84aec0c2c291/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/block-gaussian-source-experiment.md),
BG16--BG29, applies this to an exact boundary prior, unfrozen
conditional means and three independent Gaussian energy coordinates
per fixed block. The increasing-block diagonal pays the chosen
finite physical source experiment, with nonuniform block constants;
its vanishing coordinate density is explicitly not a finite-bit
claim. These advances close their stated aggregate source-covariance
gate. They do not provide an increasing-dimensional Euclidean
decoder for all entries of PR17, or remove the actual variance
factors from its weighted target. No premise or constant of
PR1--PR32 changes in this publication update or its recovery.
