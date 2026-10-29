# Actual boundary predictability as a linear variance-capture certificate

Date: 2026-10-29 (America/Los_Angeles). The repository guide, complete
unit ENTRY, all input documents, current status, and the relevant AT,
DG, SC, FC and CM arguments were read. Other research units are
read-only. This is a new author derivation; no independent review or
all-scale critical estimate is claimed.

## 1. Outcome

The finite-free merge in DG has a strict normalized surplus. AT
transfers it to the original state once a finite boundary-variance
budget is paid. This note supplies a second, directly linear physical
target for that budget: the fraction of the source variance explained
by the actual exterior-spin record.

For a nonnegative source S supported in a finite interior Lambda, put

\[
 s=E_\mu S^2,\qquad s_0=E_{\Lambda}^{\rm f}S^2,\qquad
 q=E_\mu\{E_\mu(S\mid\sigma_{\Lambda^c})^2\}.
 \tag{BP1}
\]

All expectations are at the same coupling. The target mu is the
specified zero-field infinite-volume critical free state. Finite free
ambient boxes provide the identical statements before exhaustion.
The original conditional kernel and exterior marginal are retained.

The new conclusions are:

* The exact inequalities 0 <= s-s_0 <= q imply
  s/s_0 <= 1/(1-rho) whenever q <= rho s, with 0 <= rho < 1.
  The latter condition is an affine observable inequality in two
  interiors sampled independently conditional on the same actual
  exterior record.
* For reflected child sources, retaining the two-source covariance
  structure improves the AT transfer cost. For 0 <= lambda <= 2,
  \[
   G_{b,\lambda}^{\mu}
   \ge G_{b,\lambda}^{\rm f}
       -b(1-\lambda/16)(2s_0q+q^2).
   \tag{BP2}
  \]
  There is a sharper version keeping the actual finite-free child
  variance, proved below. The same estimate holds for the full gate K.
* For the already certified free 32-spin DG merge, the new sufficient
  original-state tests are
  \[
  \begin{array}{c|c|c}
   \text{actual capture premise}&\text{preserved threshold}
       &\text{strict original reduced-gate margin}\\ \hline
   q/s\le1/9&b=1/5&G_{1/5,1}>s_0^2/5120\\
   q/s\le1/10&b=1/5&G_{1/5,1}>13s_0^2/2160\\
   q/s\le1/3&b=1/10&G_{1/10,1}>s_0^2/128 .
  \end{array}
  \tag{BP3}
  \]
* Revealing the original FK bonds after the exterior spins shows that
  q is at most the expected squared source mass in FK clusters that
  reach the exterior. This gives a positive geometric sufficient
  target in the actual original law.

No row of BP3 has been proved for the original growing cubes or even
for the original 32-spin source. The finite square computation later
in the note is a separate exact witness for the common-record
observable. It does not replace those missing estimates.

## 2. Conditional variance and the actual record

Write eta for the actual marginal of the finite adjacent exterior
record tau, and K_tau for the ordinary pair-Ising kernel in Lambda
with that record fixed. The DLR property identifies conditioning on
the entire exterior with this finite kernel. In particular,

\[
 m(\tau)=K_\tau S,
 \qquad q=\int m(\tau)^2\,\eta(d\tau).
 \tag{BP4}
\]

Global spin flip gives E_mu S = 0 and integral m d eta = 0. Thus q is
the squared L2 norm of the orthogonal conditional-expectation
projection of S onto the exterior sigma-field, and 0 <= q <= s.

Ding--Song--Sun's arbitrary-field covariance comparison, contracted
with the nonnegative source weights, gives

\[
 \operatorname{Var}_{K_\tau}S\le s_0
 \quad\text{for every actual record }\tau.
 \tag{BP5}
\]

The original free-volume GKS comparison gives s >= s_0. Total
variance now proves

\[
 \boxed{
 s-s_0=q-E_\eta\{s_0-\operatorname{Var}_{K_\tau}S\},
 \qquad 0\le s-s_0\le q.}
 \tag{BP6}
\]

The exact subtraction in BP6 is useful: q is a sufficient upper
budget, not an identity for the free-to-original variance increment.
It can be positive even when that increment is zero. Also
q <= (E_Lambda^+ S)^2 by monotone boundary comparison, so the actual
record can give a substantially smaller source budget than the
worst boundary assignment. No pointwise small-boundary hypothesis is
inserted.

If q <= rho s, 0 <= rho < 1, then

\[
 \boxed{
 s\le\frac{s_0}{1-\rho},\qquad
 q\le\frac{\rho}{1-\rho}s_0.}
 \tag{BP7}
\]

Only BP5 uses the field comparison. No Loewner comparison between
the full covariance matrices is asserted.

## 3. The exact two-replica affine target

Use the normalized joint law

\[
 \Pi(d\tau,d\sigma^{(1)},d\sigma^{(2)})
   =\eta(d\tau)K_\tau(d\sigma^{(1)})K_\tau(d\sigma^{(2)}).
 \tag{BP8}
\]

Conditional independence, with the same eta and the same K_tau,
gives

\[
 E_\Pi S_1^2=E_\Pi S_2^2=s,\qquad
 E_\Pi S_1S_2=q,\qquad
 \frac12E_\Pi(S_1-S_2)^2=s-q.
 \tag{BP9}
\]

Consequently the needed capture test is the single affine row

\[
 \boxed{
 E_\Pi\left\{
    \frac\rho2(S_1^2+S_2^2)-S_1S_2\right\}\ge0.}
 \tag{BP10}
\]

Equivalently, resampling the interior with the original exterior
held fixed must change the source by a mean square at least
2(1-rho)s. The positivity of q is a statement about the expectation
under BP8; S_1S_2 need not be nonnegative on each configuration.

BP10 contains only degree-two spin monomials. Its coefficients are
known when the source weights and rational rho are fixed. No unknown
physical variance is inserted as a coefficient. Although the target
is linear, the joint law is not an ordinary ferromagnetic pair Gibbs
law obtained by simply joining two copies at their boundary. Its
density retains K_tau's two conditional normalizers. In particular,
independent unconditional spin replicas have E S_1S_2 = 0 and would
test a different quantity.

### A finite physical relaxation

For a finite original ambient free graph H containing Lambda and
its adjacent record, keep one full physical spin configuration omega
on H and one auxiliary interior sigma' on Lambda. The actual law is

\[
 \mu_H^{\rm f}(d\omega)
       K_{\tau(\omega)}(d\sigma').
 \tag{BP11}
\]

Use nonnegative atom probabilities and impose original heat-bath
equations on the **physical marginal**, testing those equations only
with functions of omega. Impose every auxiliary interior heat-bath
equation with arbitrary tests of omega and the other auxiliary
spins. At complete finite resolution the physical equations force
mu_H^f, and conditional on omega the auxiliary equations force
K_tau by uniqueness of the finite positive heat-bath chain. Thus
BP11 is the resulting joint law. After discarding unused physical
coordinates it gives BP8 with eta = eta_H.

Do not impose a physical exterior-spin heat-bath equation conditional
on the auxiliary interior: the latter changes that exterior spin's
posterior. This is the same marginal-versus-mixed-row distinction
used for the spectral cycles in SP20.

For a direct infinite-state relaxation, retain enough physical sites
for every imposed original DLR row to have all its actual neighbors.
Use only the corresponding physical-marginal rows and the auxiliary
mixed rows. The true infinite-state projection satisfies them.
Omitting other rows enlarges the feasible set and preserves validity
of any certified lower bound on BP10. The finite support of the
observable does not make the spatial relaxation complete.

The construction is valid pointwise in beta. An interval certificate
must still enclose its exact heat-bath coefficients throughout the
whole adopted parameter interval; checking its two endpoints is
insufficient. This note has not solved such an LP for a critical cube.

## 4. A stronger two-source boundary cost

Let the domain, free reference, original law and source pair be
reflection symmetric, with the reflection exchanging nonnegative
sources X,Y. Use the SC/AT notation

\[
 \begin{gathered}
  v=E_\mu X^2=E_\mu Y^2,\quad c=E_\mu XY,\quad s=2(v+c),\\
  v_0=E_\Lambda^{\rm f}X^2=E_\Lambda^{\rm f}Y^2,
  \quad c_0=E_\Lambda^{\rm f}XY,\quad s_0=2(v_0+c_0),\\
  d=-\kappa_4(X),\quad
  e=-\kappa_4(X,X,X,Y),\quad
  f=-\kappa_4(X,X,Y,Y).
 \end{gathered}
 \tag{BP12}
\]

Subscript zero denotes the corresponding free cumulants. The
nonnegative source is S=X+Y. Define its two actual conditional means
and their second moments by

\[
 m_X=K_\tau X,\quad m_Y=K_\tau Y,\qquad
 A=E_\eta m_X^2=E_\eta m_Y^2,\quad Z=E_\eta m_Xm_Y.
 \tag{BP13}
\]

DSS applies entrywise before source contraction, including the mixed
covariance. GKS and total covariance therefore imply

\[
 0\le v-v_0\le A,\qquad
 0\le c-c_0\le Z.
 \tag{BP14}
\]

In particular Z >= 0. Cauchy--Schwarz gives Z <= A. Since
q=E(m_X+m_Y)^2=2(A+Z),

\[
 \boxed{A\ge q/4,\qquad A+Z=q/2.}
 \tag{BP15}
\]

These constraints keep the two children in the same actual record.
They would be lost by independently maximizing variance and mixed
covariance intervals.

Set

\[
 Q_\lambda(v,c)
   =(4-\lambda)v^2+8vc+4c^2=s^2-\lambda v^2.
 \tag{BP16}
\]

For 0 <= lambda <= 2 this polynomial is coordinatewise increasing
on v,c >= 0. BP14--BP15 give

\[
 \begin{aligned}
 Q_\lambda(v,c)
 &\le Q_\lambda(v_0+A,c_0+Z)\\
 &=(s_0+q)^2-\lambda(v_0+A)^2\\
 &\le(s_0+q)^2-\lambda(v_0+q/4)^2.
 \end{aligned}
 \tag{BP17}
\]

Subtracting Q_lambda(v_0,c_0) proves the sharper quadratic increment
bound

\[
 \boxed{
 \Delta Q_\lambda
 \le(2s_0-\lambda v_0/2)q+(1-\lambda/16)q^2
 \le(1-\lambda/16)(2s_0q+q^2).}
 \tag{BP18}
\]

The final inequality uses c_0 <= v_0, hence v_0 >= s_0/4.
No claim that v-v_0 >= (s-s_0)/4 is needed or made; it need not
hold. BP17 first enlarges both increments to the actual mean
covariance budgets, whose sum is q/2.

Recall the two gates

\[
 \begin{aligned}
 G_{b,\lambda}&=(2-\lambda)d+14f-bQ_\lambda(v,c),\\
 K_{b,\lambda}&=(2-\lambda)d+8e+6f-bQ_\lambda(v,c)
              =G_{b,\lambda}+8(e-f).
 \end{aligned}
 \tag{BP19}
\]

For 0 <= lambda <= 2 their cumulant parts increase from the finite
free domain to the original free state, by the already adopted CJN
monotonicity. Therefore both gates obey BP2, as well as the sharper
bound obtained by using the first expression in BP18. The inherited
source cone gives e >= f, and the exact slack identity is

\[
 D(X+Y)-bs^2=\lambda(d-bv^2)+K_{b,\lambda}.
 \tag{BP20}
\]

Thus G >= 0 preserves the parent threshold once the physical child
Binder is at least b. Neither CJN nor DSS is applied to the replicated
law BP8; both are used only in the declared one-copy physical kernels.

## 5. Threshold lowering and exact acceptance fractions

Suppose the finite free reference supplies

\[
 G_{b,\lambda}^{\rm f}\ge\gamma s_0^2,
 \quad 0\le\lambda\le2,\quad 0<b\le2,\quad\gamma\ge0,
 \tag{BP21}
\]

and the actual common-record target gives q <= rho s, rho < 1.
Put eta_rho=rho/(1-rho). For 0 < b' <= b, BP18 and the same
cumulant part give

\[
 \boxed{
 \frac{G_{b',\lambda}^{\mu}}{s_0^2}
 \ge\gamma+(b-b')(1-\lambda/4)
     -b'(1-\lambda/16)(2\eta_\rho+\eta_\rho^2).}
 \tag{BP22}
\]

Here Q_lambda(v_0,c_0) >= (1-lambda/4)s_0^2 follows from
v_0 <= s_0/2. Consequently a sufficient threshold is

\[
 \boxed{
 b'\le\min\left\{b,
  \frac{b(1-\lambda/4)+\gamma}
       {1-\lambda/4+(1-\lambda/16)
                        (2\eta_\rho+\eta_\rho^2)}\right\}.}
 \tag{BP23}
\]

Keeping r_0=v_0/s_0 in [1/4,1/2] improves BP22 by replacing
(1-lambda/4) with (1-lambda r_0^2) and replacing its penalty
with
(2-lambda r_0/2)eta_rho+(1-lambda/16)eta_rho^2. This can be
used when the finite reference supplies a sharper r_0 enclosure.

For the already executed homogeneous free 32-spin prism, DG and
AT19 give b=1/5, lambda=1, gamma=1/20 with a strict surplus
throughout 101/500 <= tanh(beta) <= 1/4. Thus the penalty
coefficient in BP22 is 15/16. The three exact calculations are

\[
 \begin{aligned}
 \rho=1/9,\ b'=1/5:
 &\quad\frac1{20}-\frac3{16}\frac{17}{64}
       =\frac1{5120},\\
 \rho=1/10,\ b'=1/5:
 &\quad\frac1{20}-\frac3{16}\frac{19}{81}
       =\frac{13}{2160},\\
 \rho=1/3,\ b'=1/10:
 &\quad\frac1{20}+\frac1{10}\frac34
       -\frac1{10}\frac{15}{16}\frac54
       =\frac1{128}.
 \end{aligned}
 \tag{BP24}
\]

This proves BP3 if the respective original capture premise is paid.
The already proved original 16-spin child Binder bound > 2/5 pays
either child premise at that step. The corresponding exact fractions
are included in the new
[corridor-response-certificate report](corridor-response-certificate.json)
and its [script](corridor-response-certificate.py); the unchanged DG
transfer and old partition sums were not rerun for this argument.

Without the two-child improvement BP18, merely inserting BP7 into
AT gives the valid but weaker threshold formula obtained by replacing
1-lambda/16 with 1 in BP22--BP23. In particular rho <= 1/10
already pays G_(1/5,1) > s_0^2/324 by that scalar calculation.

## 6. A positive original-FK sufficient target

First work in a finite free ambient graph H. Use its actual
Edwards--Sokal coupling, and let phi_H be its marginal FK bond law.
The conditional spin colors of distinct FK clusters are independent
fair signs. For S=sum_x w_x sigma_x with w >= 0 supported inside
Lambda, set W_C=sum_{x in C}w_x. Define

\[
 \begin{aligned}
 \mathcal T_H
  &=E_{\phi_H}\sum_{C:\,C\subset\Lambda}W_C^2,\\
 \mathcal E_H
  &=E_{\phi_H}\sum_{C:\,C\cap(H\setminus\Lambda)\ne\varnothing}
                      W_C^2,\\
 s_H&=\mathcal T_H+\mathcal E_H.
 \end{aligned}
 \tag{BP25}
\]

Zero-weight clusters cause no term. The two pieces are the source
variance in clusters trapped inside Lambda and in clusters reaching
the exterior, both in the unchanged original FK law.

After conditioning on the exterior spins and then on the complete
FK bond configuration, the color of every exterior-reaching cluster
is known. The trapped clusters retain independent fair colors.
Conditional variance therefore equals the sum defining T_H before
its bond average. Conditional variance decreases in expectation when
more information is revealed, so

\[
 E\operatorname{Var}(S\mid\sigma_{H\setminus\Lambda})
     \ge\mathcal T_H,
 \qquad
 \boxed{q_H\le\mathcal E_H.}
 \tag{BP26}
\]

Equivalently, the conditional mean after revealing both spins and
bonds is the signed sum of masses in the exterior-reaching clusters.
When its square is averaged under the **full** Edwards--Sokal law,
cross terms between distinct such clusters vanish by independent
fair coloring. Its second moment is exactly E_H. Jensen for the
smaller exterior-spin sigma-field then gives BP26. The cluster signs
must not be averaged as independent after holding an arbitrary fixed
exterior assignment; that would be a different conditional law.

Consequently the positive FK criterion

\[
 \boxed{\mathcal E_H\le\rho s_H}
 \quad\text{or equivalently}\quad
 \mathcal T_H\ge(1-\rho)s_H
 \tag{BP27}
\]

implies BP10. Its cluster event expansion is

\[
 \mathcal E_H
 =\sum_{x,y}w_xw_y\,
   \phi_H\big(x\leftrightarrow y,
      C(x)\cap(H\setminus\Lambda)\ne\varnothing\big).
 \tag{BP28}
\]

The original FK normalizer is retained. No sourced-current law,
conditioned cluster exploration, or independently resampled exterior
is substituted for phi_H.

For the infinite critical free state, exhaust H at fixed Lambda and
fixed source support. The exterior-mean function in BP4 depends only
on the finite adjacent record, so q_H converges by finite marginal
convergence. The source second moment also converges. The trapped
cluster contribution is a finite bond observable: one explores only
Lambda and tests closure of its exiting bonds. Hence T_H converges
under the free FK weak limit and E_H=s_H-T_H converges as well.
BP26--BP28 pass to that limit. This argument does not take a growing
source limit before the ambient free exhaustion.

The new geometric estimate still to prove is a uniformly positive
fraction of source variance in clusters trapped in a declared collar.
Criticality, ordinary FKG, and a bound on a single cluster's local
mass do not supply that fraction here.

## 7. An exact cyclic witness and its source-size comparison

The companion new
[corridor-response-certificate.py](corridor-response-certificate.py)
also computes BP8 on a four-cycle with common coupling beta. The
interior Lambda is one edge with endpoint source S=sigma_a+sigma_b;
the other two vertices form the actual exterior. Put t=tanh(beta).
The complete finite calculation gives

\[
 g=\frac{t+t^3}{1+t^4},\quad
 s=2(1+g),\quad s_0=2(1+t),\quad
 \boxed{\frac qs=\left(\frac{t}{1-t+t^2}\right)^2.}
 \tag{BP29}
\]

For completeness, opposite exterior signs give zero conditional
source mean. Equal exterior signs give means plus or minus
2t/(1-t+t^2), and their total probability is (1+g)/2. This proves
the displayed ratio while retaining the true exterior distribution.
For 0 <= t <= 1/4, the ratio increases with t and is at most
16/169 < 1/10. The exact minimum rational acceptance margin and
full-interval calculation are in the report. This is a finite
ferromagnetic cyclic family, not the stipulated infinite critical
cubic state.

Take m independent translated copies of the square, with source the
sum of their interior pair sources and with the full actual exterior
record. Independence gives s_m=ms and q_m=mq, so q_m/s_m=q/s.
Under the all-plus exterior the one-square source mean and second
moment are

\[
 m_+=\frac{2t}{1-t+t^2},\qquad
 h_+=\frac{2(1+t^2)}{1-t+t^2}.
 \tag{BP30}
\]

Consequently the symmetrized all-plus upper second moment divided by
the free reference variance is

\[
 \frac{s_{{\rm w},m}}{s_{0,m}}
   =\frac{h_+}{s_0}
       +(m-1)\frac{m_+^2}{s_0}.
 \tag{BP31}
\]

For each fixed t>0 this grows linearly in m, while the actual
predictability fraction stays at its single-square value. This
explains why an actual common-record certificate can pay a variance
budget when a worst-case fully aligned exterior cannot. The example
does not prove a non-Gaussian all-scale merge: its independent-source
Binder ratio decays with m, so the separate free-gate premise fails.

## 8. Scope and continuation

BP10 is a source-specific conditional-variance statement, not a
uniform mixing theorem for every interior observable. Its degree is
fixed, but its spatial table and actual boundary law can grow. One
cannot discard eta, drop the conditional normalizers, or replace
the projection by two unconditional independent copies.

The condition q <= rho s is sufficient and can be stronger than the
needed variance ratio. BP6 records the possible cancellation by the
conditional covariance deficit. For example, attaching independent
private free leaves to an interior graph leaves its spin marginal
unchanged after the leaves are integrated out, although the exterior
can still predict part of its source. Thus q need not vanish when
s=s_0. There is no assertion that this route always dominates a
direct wired/free calculation.

A positive threshold propagated along growing source supports still
needs both a compatible finite-free gate and the actual capture
row at every required scale. The criticality restriction from FG6
remains separate from any finite strict acceptance. In particular,
finite parameter-interval arithmetic does not prove a uniform
critical capture theorem or replace the exact critical prescription.

The next concrete targets are BP10 on a genuine cubic source and
collar, or the sufficient actual-FK trapped-variance inequality BP27.
The two-child correction BP18 and rational margins BP24 can be used
directly in such a calculation. The full conformal-limit proposition,
uniform Binder floor, exponent and fixed normalization remain open.

## Sources and attribution

* [finite-volume-aggregation-transfer.md](finite-volume-aggregation-transfer.md),
  AT9--AT19: the inherited physical gate transfer, child-slack
  recursion, and finite-free 32-spin acceptance data. BP18 refines
  its parent-only boundary cost using actual mean covariance.
* [source-cone-propagation.md](source-cone-propagation.md), SC4,
  SC18: the inherited two-source cone and reduced gate.
* [disagreement-aggregation-gate.md](disagreement-aggregation-gate.md):
  the executed full-interval free 32-spin strict surplus. Its
  partition sums and Bernstein check were not rerun.
* [collar-moment-stability.md](collar-moment-stability.md), CM5,
  and [response-spectral-certificates.md](response-spectral-certificates.md),
  SP16--SP20: the existing arbitrary-field source comparison and
  correct common-record/physical-marginal replica framework.
* Ding, Song and Sun,
  [A New Correlation Inequality for Ising Models with External Fields](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3, equation (1.4): the finite pair-Ising covariance
  comparison used in BP5 and BP14. That primary statement was read
  for this derivation. No covariance monotonicity along a mixed-sign
  field ray is asserted.
* Camia, Jiang and Newman,
  [Monotonicity of Ursell functions in the Ising model](https://arxiv.org/html/2207.12247v2),
  Theorem 1: coupling monotonicity, including repeated marks,
  contracted with nonnegative sources for BP19. The theorem's
  finite zero-field scope was read; the same free-exhaustion passage
  already used in AT is retained.
* [free-volume-source-coupling.md](free-volume-source-coupling.md):
  the previously adopted Edwards--Sokal independent cluster-color
  representation. BP25--BP28 use that original representation
  directly; they do not introduce a new FK transport coupling.

