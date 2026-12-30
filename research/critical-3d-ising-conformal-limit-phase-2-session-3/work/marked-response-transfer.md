# Spatially marked response under source masks and paid free-domain deletion

Date: 2026-10-29 UTC. Research baseline:
`ising-model-cache/main@1f531937af2adc23b6327716f3c21a77b242da7f`.
The unit `ENTRY.md` was reread in full. Other units were read-only.
Status: author derivation, without independent review or a claim of
publication novelty.

## 1. Results and the distinction between the two changes

The scalar all-time theorem in [response-source-transfer.md](response-source-transfer.md)
can be upgraded while retaining **two exact source locations**.
For a deterministic positive-source mask, the cumulative pair-marked
response is ordered entry by entry at every time. Its missing mass is
bounded uniformly in that time by the variance lost. Thus any pair
geometry, including membership in specified macroscopic boxes, transfers
without a cost depending on the number of source sites.

There is also a coupling retaining the same pair on a set of probability
at least `1-delta`. On that set the weaker source responds later, with
expected logarithmic delay at most `delta/2` before conditioning on the
set. This pays a marked, multiplicative time displacement. It is not an
ordinary total-variation comparison of the joint time-and-pair laws.

For all three source locations, a positive dominated submeasure loses
at most `3q` when the occurrence weights are masked but the background
field is retained. Changing that background field is exactly the step
for which the present dimension-free theorem retains two, rather than
three, locations.

A separate final theorem pays an **actual change of interactions**.
Session 1's newly proved source-adapted coupling of the full model and
its free induced complement gives a finite-time comparison of all three
marks after they are mapped to any fixed finite partition. Its error is
controlled by the actual variance drop under that domain deletion.
The estimate grows with the field time, so it does not silently extend
the source-mask theorem to a free-domain change over all time.

The exact pair marginals of the response measure, GHS, and the scalar
source-transfer theorem are inherited inputs. The additions here are
the positive pairwise cumulative comparison, its shared-pair log-time
coupling, and the finite-time marked interaction-change estimate.
No fixed-time response floor is proved.

## 2. Measures and normalization

Use the prescribed critical nearest-neighbor zero-field free state,
or first its connected finite free boxes. Let `w>=0` be a nonzero
finite source, with the original variance normalization already included:

\[
 X_w=\sum_iw_i\sigma_i,\qquad EX_w^2=1.
 \tag{MT1}
\]

Let `0<=u<=w`, `u` nonzero, and set

\[
 d=w-u,\qquad r=EX_u^2>0,\qquad
 \delta=1-r,\qquad q=E(X_dX_w).
 \tag{MT2}
\]

Thus \(\delta=2q-EX_d^2\le2q\). Every field in the common-clock
statements is exactly `t w` or `t u`; the remaining source is not
silently renormalized. Put

\[
 C_{ij}(h)=\operatorname{Cov}_{\mu_h}(\sigma_i,\sigma_j),
 \qquad G_{ij}=C_{ij}(0),
 \qquad D_{ijk}(h)=-\kappa_{3,\mu_h}(\sigma_i,\sigma_j,\sigma_k)\ge0.
 \tag{MT3}
\]

For any finite nonnegative source `v`, define the positive triple
response and its pair projection by

\[
 \begin{split}
 \mathsf F_v(dt,i,j,k)&=v_iv_jv_kD_{ijk}(tv)\,dt,\\
 \mathsf M_v(dt,i,j)&=\sum_k\mathsf F_v(dt,i,j,k)
                    =-v_iv_j\partial_t C_{ij}(tv)\,dt.
 \end{split}
 \tag{MT4}
\]

The total mass is `EX_v^2`. The exact pair marginal, already NM24, is
\(v_iv_jG_{ij}\). Repeated positions are retained. Entries with zero
source weight or `G_ij=0` have zero mass and are omitted when defining
conditional probability laws. Full variation is denoted
\(\|\cdot\|_{\rm var}\); it is twice usual total-variation distance
when both measures are probabilities.

## 3. Positive comparison with two source locations retained

### Theorem MT-A: all-time cumulative pair control

For every `T>=0` and every ordered pair,

\[
 \boxed{\quad
 0\le\mathsf M_w([0,T],i,j)-\mathsf M_u([0,T],i,j).
 \quad}
 \tag{MT5}
\]

The entire nonnegative matrix difference has mass at most

\[
 \boxed{\quad
 \sup_{T\ge0}
 \sum_{ij}\left|
  \mathsf M_w([0,T],i,j)-\mathsf M_u([0,T],i,j)
 \right|\le\frac32\delta.
 \quad}
 \tag{MT6}
\]

In particular, for an arbitrary pair event `E`, at any fixed or moving
time cutoff,

\[
 \mathsf M_u([0,T]\times E)
 \ge\mathsf M_w([0,T]\times E)-\frac32\delta.
 \tag{MT7}
\]

There is no restriction that `E` factor into two sets. For example it
can require a specified separation, exclude an arbitrary diagonal
neighborhood, or impose simultaneous box and distance conditions.

**Proof.** Integration of MT4 gives
\[
 \mathsf M_v([0,T],i,j)
   =v_iv_j[G_{ij}-C_{ij}(Tv)].
\]
GHS makes every `C_ij` nonincreasing in every nonnegative field
coordinate. Therefore
\(0\le C_{ij}(Tw)\le C_{ij}(Tu)\le G_{ij}\), and both factors in
the displayed cumulative formula increase when `u` is replaced by `w`.
This proves MT5. Summing its nonnegative difference gives the scalar
cumulative response difference. The all-time scalar variation bound
ST4, in the same normalization, bounds its absolute value by
`3 delta/2`. This proves MT6 and MT7. No positive-field fourth-cumulant
sign is used.

### Separately standardized sources and common envelopes

Let \(\widehat u=u/\sqrt r\), so that both `w` and `hat u` have
variance one. The unnormalized remaining source `u` lies below both.
Applying MT5--MT6 twice gives

\[
 \boxed{\quad
 \sup_{T\ge0}
 \|\mathsf M_w([0,T],\cdot)-
        \mathsf M_{\widehat u}([0,T],\cdot)\|_{\rm var}
       \le3\delta.
 \quad}
 \tag{MT8}
\]

Here the norm is over all ordered pairs. The same proof, with
`z=max(a,b)`, gives for arbitrary nonzero nonnegative finite sources
`a,b` in one common clock

\[
 \sup_T\|\mathsf M_a([0,T],\cdot)-\mathsf M_b([0,T],\cdot)\|_{\rm var}
 \le\frac32[(V_z-V_a)+(V_z-V_b)]
 \le3\langle |a-b|,Gz\rangle.
 \tag{MT9}
\]

Here `V_a=EX_a^2`; a common multiplier can be inserted by replacing
all sources by that multiplier times themselves. Thus the compact
profile and Gaussian-mask budgets of ST18--ST21 and ST27 also control
these marked cumulative measures. In particular a mask with weighted
volume fraction `rho_R` costs `O_f(rho_R)` for compact smooth profiles,
uniformly in the cutoff and the pair event. Subtracting two cumulative
formulas also pays pair-marked intervals, with at most twice the bound.

MT6 and MT8 are variation estimates in the **pair coordinates at
each cutoff**. They are not full variation estimates on the product
of time and pair space: the positive cumulative difference can vary
with time. The next result gives a different whole-time control that
does retain the pair.

## 4. Conditional time laws and a paid logarithmic displacement

### Construction and integrability at each pair

For `v_i v_j G_ij>0`, let `T_(v;ij)` have tail

\[
 \Pr(T_{v;ij}>t)=C_{ij}(tv)/G_{ij}.
 \tag{MT10}
\]

GHS makes this a nonincreasing function. It starts at one and tends
to zero because both marked spins have positive source weights.
Its density is the nonnegative quantity
\(-\partial_t C_{ij}(tv)/G_{ij}\). Thus it is precisely the
conditional time law of `M_v` given the pair.

The logarithmic moment is finite for every fixed source and supported
pair. Here is a direct check that does not assume a uniform-in-scale
tail bound. Near zero, spin-flip symmetry gives
`partial_t C_ij(0)=0`, and analyticity of the finite-source tilt gives
\(G_{ij}-C_{ij}(tv)=O(t^2)\). The integral of this CDF against `dt/t`
near zero is finite. At large `t`, the finite vector of source spins
concentrates at the all-plus configuration at an exponential rate:
every other value of `X_v` is separated from its maximum by a positive
gap, and the maximizing configuration has positive probability by
finite energy. Consequently `C_ij(tv)=O(exp(-c_v t))`. Its integral
against `dt/t` at infinity is finite. The standard positive/negative
parts of the logarithmic tail integral now give
\(E|\log T_{v;ij}|<\infty\). These constants may depend on the
fixed source and pair, which suffices for the identities below.

Since `u<=w`, GHS gives the stochastic order
\(T_{w;ij}\le_{\rm st}T_{u;ij}\) for every surviving pair. Couple
them by their common uniform quantile. Then

\[
 T_{w;ij}\le T_{u;ij}\quad\text{almost surely},\qquad
 E\log\frac{T_{u;ij}}{T_{w;ij}}
  =\frac1{G_{ij}}\int_0^\infty
           [C_{ij}(tu)-C_{ij}(tw)]\frac{dt}{t}.
 \tag{MT11}
\]

Both sides are finite by the preceding check. The identity follows
also directly from Tonelli for the nonnegative ordered difference of
the logarithms. No coupling of individual root summands is involved.

### Theorem MT-B: one surviving pair law pays the average delay

Draw the pair with the actual remaining zero-field source law
\(\nu_u(i,j)=u_i u_jG_{ij}/r\), and then use the coupling in MT11.
The resulting two time-and-pair laws have exactly the same pair, and

\[
 \boxed{\quad
 E_{\nu_u}\log\frac{T_{u;ij}}{T_{w;ij}}
       \le\frac{\delta}{2r}.
 \quad}
 \tag{MT12}
\]

**Proof.** Write `v_s=u+s d`, `0<=s<=1`. Field differentiation and
GHS give a nonnegative interpolation integrand:

\[
 \begin{split}
 I&:=\sum_{ij}u_i u_j\int_0^\infty
             [C_{ij}(tu)-C_{ij}(tw)]\frac{dt}{t}\\
  &=\int_0^1ds\int_0^\infty
       [-\kappa_{3,\mu_{t v_s}}(X_u,X_u,X_d)]\,dt.
 \end{split}
 \tag{MT13}
\]

The inequality `u<=v_s` and entrywise GHS imply

\[
 -\kappa_3(X_u,X_u,X_d)
       \le-\kappa_3(X_{v_s},X_{v_s},X_d)
 \quad\text{under }\mu_{t v_s}.
\]

For each `s`, integration of the latter covariance derivative gives
\[
 \begin{split}
 \int_0^\infty[-\kappa_{3,\mu_{t v_s}}
                    (X_{v_s},X_{v_s},X_d)]\,dt
 &=\operatorname{Cov}_\mu(X_{v_s},X_d)\\
 &=\langle v_s,Gd\rangle.
 \end{split}
\]
The covariance at infinity vanishes: the tilted variance of the
bounded source `X_(v_s)` tends to zero, and `X_d` is bounded, so
Cauchy--Schwarz applies. This remains true at `s=0` even when `d`
has sites outside the support of `u`. All integrands in MT13 are
nonnegative, so Tonelli justifies the time and interpolation integrals.
It follows that

\[
 I\le\int_0^1\langle u+s d,Gd\rangle ds
   =\langle u,Gd\rangle+\tfrac12V_d
   =\tfrac12(V_w-V_u)=\frac\delta2.
 \tag{MT14}
\]

Divide by `r` and use MT11. This proves MT12.
The same argument restricted to an arbitrary surviving pair event
`E` bounds its unnormalized logarithmic cost by `delta/2`. If that
event has remaining pair mass
\(m_E=\sum_{(i,j)\in E}u_i u_jG_{ij}>0\), its conditioned cost is
therefore at most \(\delta/(2m_E)\).

### Coupling the full probability measures

The original pair law decomposes as

\[
 w_iw_jG_{ij}=r\nu_u(i,j)+\delta\zeta(i,j),
 \tag{MT15}
\]

where `zeta` is a probability law if `delta>0`. With probability `r`,
draw a pair from `nu_u` and use MT11; with the remaining probability
draw the original pair from `zeta` and the remaining-source pair from
`nu_u`, using their correct conditional time laws. This couples the
probabilities `M_w` and `M_u/r`. On a good event of probability `r`,
their two positions agree exactly, the original response is earlier,
and

\[
 E\!\left[\mathbf1_{\rm good}\log(T_u/T_w)\right]
       \le\frac\delta2.
 \tag{MT16}
\]

For the separately standardized source, the second time is
\(T_{\widehat u}=\sqrt r\,T_u\). The same coupling gives

\[
 E\!\left[\mathbf1_{\rm good}
        |\log T_{\widehat u}-\log T_w|\right]
 \le\frac\delta2+\frac r2|\log r|\le\delta.
 \tag{MT17}
\]

The last inequality is `-r log r<=1-r`. Thus every bounded function
of the pair and logarithmic time, with uniform time Lipschitz constant
`L`, has expectation error at most
`2 delta ||Phi||_infinity+L delta/2` in the common clock, and at most
`2 delta ||Phi||_infinity+L delta` in the two standardized clocks.
Its dependence on the pair can be arbitrary. This is a transport
statement with exact pair agreement on the good event, not ordinary
joint total variation. The finite logarithmic moments needed to
define it were established before MT11.

## 5. What can be retained at all three locations

In the original field `t w`, mask only the three occurrence weights:

\[
 \widehat{\mathsf F}_{u\mid w}(dt,i,j,k)
       =u_i u_j u_k D_{ijk}(tw)\,dt.
 \tag{MT18}
\]

This is a positive submeasure of `F_w`. Put `theta_i=d_i/w_i` where
`w_i>0`. The inequality
\(1-\prod_{a=1}^3(1-\theta_{i_a})\le\sum_{a=1}^3\theta_{i_a}\)
and NM24's one-location marginal give

\[
 \boxed{\quad
 0\le\widehat{\mathsf F}_{u\mid w}\le\mathsf F_w,
 \qquad
 \|\mathsf F_w-\widehat{\mathsf F}_{u\mid w}\|_{\rm var}
       \le3\sum_i\theta_iw_i(Gw)_i=3q.
 \quad}
 \tag{MT19}
\]

Consequently **every** time-and-three-location event retains its
original mass up to `3q`, even at scale-dependent times. This is an
immediate useful consequence of the existing positive marked measure
and its marginal identity, rather than a new correlation inequality.

The background in MT18 is `t w`, whereas `F_u` has background `t u`.
The two are not identified. The pair theorem pays that background
change after summing one occurrence, and MT19 pays all three occurrence
masks with the background fixed. A full-time triple-location variation
comparison between `F_u` and `F_w` does not follow by combining these
two statements. In particular the positive cumulative order in MT5
does not assert a sign for the difference of third-cumulant densities.

For spatially separated pair probes this limitation is already useful:
MT7 transfers a lower cumulative interaction between two prescribed
regions under source masking, in the original clock and with no Binder
denominator. For a prescribed three-region response, MT19 transfers
the occurrence mask while explicitly retaining the original field.

## 6. An actual interaction-change theorem on a finite time window

Source omission has not altered the Ising interactions in Sections
2--5. This section addresses a different operation and pays it using
the actual coupling recently proved in session 1.

Let `H` be a finite free zero-field pair-Ising graph. Choose a
nonnegative source `w`, still normalized so `E_H X_w^2=1`, and a
deterministic vertex set `D`. The model on `D` is the **free induced
Ising model**, with the original couplings among its retained vertices.
Deleted spins are extended by zero. Define

\[
 \varepsilon_D=1-E_DX_D^2\in[0,1],\qquad
 X_D=\sum_{i\in D}w_i\sigma_i^D.
 \tag{MT20}
\]

Session 1's [overlap-source-16.md, DT2 and DT6][domain] supplies one
coupling with the actual full and free-deleted spin marginals such that

\[
 E(X_H-X_D)^2=\varepsilon_D,
 \qquad
 E(Y_H(a)-Y_D(a))^2\le\varepsilon_D
                 \quad\text{for every }|a_i|\le w_i.
 \tag{MT21}
\]

This is the source-adapted FK coupling in that note. Its construction
couples the full and deleted FK partitions monotonically; the sign of
each full cluster copies a deleted subcluster sign with probability
proportional to its source mass, with the remaining probability assigned
a fresh fair sign. The resulting source martingale pays the exact
variance difference. Its error covariance has nonnegative entries,
which proves the simultaneous dominated-probe bound in MT21. The
construction changes the overlap output; it is not a coupling at a
shared microscopic posterior record.

Let `A_1,...,A_m` be any finite partition of the original source
support, and put `Y_a=sum_(i in A_a) w_i sigma_i`, in the appropriate
full or deleted model. Retain the original weights and normalization
in both models. Define the positive coarse-marked measures

\[
 \mathsf F_H^{\mathcal A}(dt,a,b,c)
       =-\kappa_{3,H,tX_H}(Y_a,Y_b,Y_c)\,dt,
 \quad
 \mathsf F_D^{\mathcal A}(dt,a,b,c)
       =-\kappa_{3,D,tX_D}(Y_a,Y_b,Y_c)\,dt.
 \tag{MT22}
\]

Their total masses are respectively `1` and `1-epsilon_D`.
The regions may depend on the lattice scale; only their number enters
the following estimate.

### Theorem MT-C: paid finite-time three-region transfer

For a universal finite constant `C_0`, all `T>=0` satisfy

\[
 \boxed{\quad
 \|\mathsf F_H^{\mathcal A}-\mathsf F_D^{\mathcal A}
                \|_{\rm var,[0,T]}
 \le C_0 m^3 T(1+T)^3 e^{4T^2}\sqrt{\varepsilon_D}.
 \quad}
 \tag{MT23}
\]

This controls arbitrary measurable subsets of the time interval times
the three region labels. The model on `D` has its actual changed
interactions, not the original model with a truncated observable.

**Proof.** Every zero-field variable `X_H,X_D,Y_a^H,Y_a^D` is centered
and sub-Gaussian with variance proxy at most one. For positive sources,
this follows by integrating GHS's variance decrease along its own
nonnegative source ray, and using spin-flip symmetry for negative
arguments; GKS bounds the deleted zero-field variance by the original
one. Thus `E exp(sY)<=exp(s^2/2)`. In particular all their fixed even
moments up to order eight are bounded by universal constants.

For `k<=3`, telescope the two products in
\(E[e^{tX}\prod_{j=1}^kY_{a_j}]\), under the one coupling MT21.
A term containing a changed probe is bounded by

\[
 \sqrt{\varepsilon_D}
  \left(E e^{2tX_H}\prod_{j\ne r}|Y_j|^2\right)^{1/2}
       \le C_k e^{k t^2}\sqrt{\varepsilon_D}.
 \tag{MT24}
\]

The variables on the right may come from either marginal. Holder
with `k` factors uses only those marginal moment bounds, so no
independence under the coupling is assumed. For the changed tilt use
\[
 |e^{tX_H}-e^{tX_D}|
 \le |t|\,|X_H-X_D|(e^{tX_H}+e^{tX_D}).
\]
Cauchy--Schwarz followed by Holder with `k+1` factors bounds this
term by \(2C_{k+1}|t|e^{(k+1)t^2}\sqrt{\varepsilon_D}\).
For `k=0` the partition-function difference is bounded by
\(2|t|e^{t^2}\sqrt{\varepsilon_D}\).

Both real partition functions are at least one. The unnormalized
`k`th product moment has absolute value at most `C_k exp(t^2)`,
again by Cauchy--Schwarz and the marginal moment bounds. Dividing
by the two partition functions therefore gives, simultaneously for
all `k<=3` and `0<=t<=T`,

\[
 \left|E_{H,t}\prod_{j=1}^kY_{a_j}
       -E_{D,t}\prod_{j=1}^kY_{a_j}\right|
       \le C(1+T)e^{4T^2}\sqrt{\varepsilon_D}.
 \tag{MT25}
\]

For each marginal, GKS and GHS further give
`0<=E_t Y_a<=t` and
`0<=E_t(Y_a Y_b)<=1+t^2`: the mean's derivative is a positive
covariance bounded by its zero-field value, at most one. Expand
\(\kappa_3(Y_a,Y_b,Y_c)\) into the third raw moment, the three
mean-times-second-moment terms and twice the product of means.
Using MT25 and these polynomial bounds, its difference is at most
\(C(1+T)^3e^{4T^2}\sqrt{\varepsilon_D}\).
Integrate over `[0,T]` and sum the `m^3` ordered labels. This proves
MT23. The proof also covers `X_D=0`, when the deleted response
measure is zero.

The same calculation with `k<=2` pays the difference of tilted total
variances. Adding the positive tails therefore yields the useful
explicit whole-time inequality

\[
 \|\mathsf F_H^{\mathcal A}-\mathsf F_D^{\mathcal A}\|_{\rm var}
 \le2\operatorname{Var}_{H,t=T}(X_H)
       +C m^3(1+T)^4e^{4T^2}\sqrt{\varepsilon_D}.
 \tag{MT26}
\]

The first term is an unpaid tail unless some additional input captures
the nonlinear response by time `T`. Thus MT26 is not a small
whole-time error from a small zero-field variance drop alone.

## 7. The original marked-current deletion and nonlinear survival

The source-current deletion identity adopted and used in session 1's
DT8--DT9 is, in the current normalization,

\[
 E_{Q_w}\varepsilon_{H\setminus S}=B/2,
 \qquad B=-\kappa_{4,H}(X_H).
 \tag{MT27}
\]

Here `S` is the full marked component of the original sourced-plus-
vacuum current experiment, with the actual zero-field source-pair
weights. Repeated marks retain their marked component. The free
complement law in MT27 is the actual free induced law for that same
random `S`. The current identity is inherited; it is not inferred
from an independent replacement partition.

Apply MT23 to each deterministic deletion record and use Jensen.
For every event `E` in `[0,T]` times the three region labels,

\[
 \boxed{\quad
 \mathsf F_H^{\mathcal A}(E)
 \ge E_{Q_w}\mathsf F_{H\setminus S}^{\mathcal A}(E)
       -C_0m^3T(1+T)^3e^{4T^2}\sqrt{B/2}.
 \quad}
 \tag{MT28}
\]

This is an actual-model lower transfer from nonlinear response in the
free complements, with the interaction change explicitly paid.
For example, an averaged complement-response lower bound `a>0` on
some fixed such window would imply

\[
 a\le\frac12 B T^2
       +C_0m^3T(1+T)^3e^{4T^2}\sqrt{B/2}.
 \tag{MT29}
\]

The first term is the original Lee--Yang response upper bound CR9.
Since the right side tends to zero with `B`, the premise would force
a strictly positive original Binder floor. The premise is a lower
bound in the actual randomly deleted interacting models. It is not
supplied merely by their expected surviving variance
`1-B/2`.

The quantitative limitation matters. For bounded `m`, the error in
MT28 tends to zero on times satisfying, for example,
\(T^2\le c\log(1/B)\) with any fixed `c<1/8`, as `B->0`.
In contrast, CR9 forces every fixed positive response quantile to
occur at time at least a constant times `B^(-1/2)`. The presently
paid interaction-change window is therefore far below that quantile
window on a Gaussianizing sequence. This is a limitation of the
proved exponential-moment transport estimate, not a counterexample
to a stronger comparison for the actual model.

The current deletion and FK coupling are finite-graph statements with
constants independent of the outer volume. Their application to the
critical lattice follows the specified order: fix finite source and
finite probes, use growing free outer boxes and their actual deletion
records, and take limits or the usual diagonal choices. No uniqueness
of an infinite marked-current component law is assumed. The conditional
pair-time theorem in Sections 3--4 can also be read directly in the
infinite free state with a fixed finite source.

## 8. Provenance, adopted scope, and remaining gap

- [nonlinear-response-measure.md](nonlinear-response-measure.md),
  NM5--NM6 and NM23--NM24: the positive triple-response measure and
  its exact pair marginal. MT19 is a direct consequence of this
  already proved structure.
- [response-source-transfer.md](response-source-transfer.md), ST4:
  the scalar all-time common-clock variation bound. Its ordered-zero
  input is explicitly pinned there to Phase 1 at
  `ising-model@ad44e35149b82033b1705c47aabe30227b469c73`.
  MT6 adopts that theorem rather than repeating its proof.
- Session 1 [overlap-source-16.md, section 9][domain], read at
  `1f531937af2adc23b6327716f3c21a77b242da7f`, blob
  `5911b46f53d800360b8f66a1a2c563af916968e1`: the source-adapted
  actual FK coupling DT2/DT6 and its current-deletion payment
  DT8/DT9. Its forest theorem FT20--FT26 does not cover general
  cubic-lattice free complements and is not applied to them here.
- Session 1 [retained-response-16.md][retained], blob
  `4ee8d0e54e18ae26c249985b25f3d15872685aac` at the same baseline,
  was read for scope. KC8--KC15 give genuine source-current geometric
  estimates; KC17--KC20 retain the shared-output likelihood denominator.
  Neither that denominator nor the physical even response is replaced
  by the auxiliary coupling in MT21.
- Session 1 [overlap-signal-16.md][signal], blob
  `30391ba6922ddb044e926f3842e010d4b73e5372`, was also read. Its
  endpoint-source result on parallel-path graphs is not a general
  critical cubic-lattice signal floor and is not used as one.
- The compact and Gaussian deterministic-mask budgets remain those
  explicitly proved and credited in ST18--ST28. Spin-dependent mask
  selection is outside the deterministic source comparison unless its
  changed conditional law is separately paid.
- J. L. Lebowitz, *GHS and other Inequalities*, Commun. Math. Phys.
  **35** (1974), 87--92, [primary PDF][ghs], equation (1.8), supplies
  the mixed third-cumulant sign and field monotonicity. The same
  nonnegative-field hypotheses are retained throughout.

The open part is now specific. One has dimension-free pair-marked
source stability, an exact shared-pair time coupling, and a paid
finite-window transfer through actual free-domain interaction changes.
One still needs nonlinear response surviving at a useful time in the
retained interacting models, or a stronger uniform-in-time interaction
comparison. Three-mark full-time source-mask variation, a shared
microscopic-output posterior bound, and a fixed-time positive amplitude
are not established here. None is inferred from equality or closeness
of the integrated pair marginals.

[domain]: https://github.com/TheorySwampland/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-source-16.md
[retained]: https://github.com/TheorySwampland/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-16.md
[signal]: https://github.com/TheorySwampland/ising-model-cache/blob/1f531937af2adc23b6327716f3c21a77b242da7f/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-signal-16.md
[ghs]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf
