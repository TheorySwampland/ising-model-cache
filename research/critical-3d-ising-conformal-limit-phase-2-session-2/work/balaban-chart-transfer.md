# Transfer between the interior and face charts under actual hard weights

Date: 2026-10-30 (Asia/Shanghai). Forward continuation from the
e452aaf batch, with main at 976572e at intake. The complete ENTRY
and root guide were reread. These are author derivations; the
original conformal-limit proposition remains open.

## 1. Result and conditional scope

The face chart of BFC can be connected to the old interior chart.
On every old-good interior record, its new edge-risk flags have
a uniform joint tail. That tail survives the actual old signed
and hard insertion law, and every intermediate law obtained by
turning an insertion on or off according to the new local chart.
The bound has no total remote-volume or inverse-normalizer cost.

This closes a specific gap left by BFC31: the new exceptional
chart can be paid under the actual conditional law containing the
old hard factors. It also pays complete marked residual masses,
their connected shape sums, and the finite-volume pressure and
one-way relative entropy of restoring all old factors.

It does not turn those residuals into independent components or
a complete connected logarithmic action. The remaining strong
interior marginal is kept exact. Its own old-bad flags under an
arbitrary changed interior law require their separate budget.

The thresholds must change. The BFC threshold balanced against
the unconditional enlarged retained law is too tight to guarantee
new-chart rarity at every old-good interior record. Balancing the
two conditional integration layers gives a different exponent.

## 2. Geometry and inherited inputs

Keep the original open-cell interiors tau, period m=n+1, and the
ordinary separator pair kernel K=K^tau. Write the separator as
the edge skeleton E_m and disjoint open faces F_m, with exact
disintegration K=K_E^tau K_F^(tau,zeta). All probabilities below
use this original pair kernel before any displayed reweighting.

For a coarse cell x, put

\[
 B_x=mx+[0,m]^3,\qquad
 L_x=E_m\cap\bigcup_{f\ {\rm incident\ to}\ x}\partial_E f.
 \tag{BCT1}
\]

Here partial_E f denotes the raw edge-skeleton neighbors of the
open face. The set L_x consists of the twelve open edges of B_x:
it has 12n spins and contains no cube vertices. BFC's exact risk

\[
 \pi_x(\tau,\zeta)=K_F^{(\tau,\zeta)}(b_x),\qquad
 \widehat c_x=\mathbf1_{\{\pi_x>\delta_F\}}
 \tag{BCT2}
\]

depends on zeta only through L_x. Dependence on tau is held
fixed throughout the conditional statements. Both the old face
flag b_x and the edge flag hat c_x have raw support inside B_x.
If coarse sup-norm distance between two centers is at least two,
their corresponding closed cubes have raw distance at least m.

Use BPC's old local probability ell_x and good region
G(tau)={x:ell_x(tau)<=delta_0}. Its constants are

\[
\begin{gathered}
 q_0=\exp[-K/512+(\log2)/128],\qquad
 \epsilon_n=432\beta_c^2\chi n^2\rho^{m-2},\\
 \eta_{n,r}=432\beta_c^2\chi n^2\rho^{mr-2},\qquad
 s_{n,r}=\epsilon_n+\eta_{n,r},\\
 \chi=105,\quad \rho=2895/2956,\qquad
 \theta=\delta_0 e^{s_{n,r}}.
\end{gathered}
\tag{BCT3}
\]

At every fixed tau and for every finite family I in one of the
eight coordinate-parity classes, BPC6--BPC7 give

\[
 K(b_I)\le e^{\epsilon_n|I|}\prod_{x\in I}K(b_x),
 \qquad K(b_x)\le e^{\eta_{n,r}}\ell_x.
 \tag{BCT4}
\]

The other inherited input is ML7's complete positive-output
cross-ratio. For raw supports A,B at distance d>=2,

\[
 e^{-\kappa_A(d)}K(F)K(H)\le K(FH)
       \le e^{\kappa_A(d)}K(F)K(H),\qquad
 \kappa_A(d)=4\beta_c^2\,6^2\chi |A|\rho^{d-2},
 \tag{BCT5}
\]

for every nonnegative F on A and H on B. It is applied to the
original pair law only. The amplitude and rarity of H do not
enter this relative bound.

## 3. The new chart is rare on each old-good record

Suppose theta<delta_F<1 and let I be any finite subset of G(tau).
Select a largest coordinate-parity subclass I_0 of I. It has at
least |I|/8 elements. Distinct cells in that class share no open
face, so the exact face product gives

\[
 K_E^\tau\prod_{x\in I_0}\pi_x
       =K^\tau(b_{I_0})\le\theta^{|I_0|}.
 \tag{BCT6}
\]

On the event hat c_x=1 for every x in I, the product in BCT6 is
larger than delta_F^(|I_0|). Markov's inequality therefore proves

\[
 \boxed{
 K_E^\tau(\widehat c_I=1)
       \le Q_E^{|I|},\qquad
 Q_E=(\theta/\delta_F)^{1/8},\qquad I\subset G(\tau).
 }
 \tag{BCT7}
\]

This is conditional on every raw interior record satisfying the
specified good-region condition. It does not require independence
of the edge variables or of the risks pi_x. The exact factorization
is used only before integrating their common edge law.

For a fixed enlarged retained record, BFC9 independently gives
the original face-flag parameter Q_F=sqrt(delta_F) on its face-good
region. The balanced conditional choice is consequently

\[
 \boxed{
 \delta_F=\theta^{1/5},\qquad
 Q_E=Q_F=\theta^{1/10}.
 }
 \tag{BCT8}
\]

With delta_0=sqrt(q_0), fixed r, and K=kappa_0 log n+O(1), this is

\[
 \delta_F=q_0^{1/10}e^{s_{n,r}/5},\qquad
 Q_E=Q_F=n^{-\kappa_0/10240+o(1)}.
 \tag{BCT9}
\]

By contrast, the earlier unconditional BFC balance
delta_F=sqrt(q_0)=delta_0 makes theta/delta_F=e^(s_(n,r))>=1.
That choice remains valid for BFC's original theorem but does not
pay this old-record conditional transfer. No failure of the actual
probability bound is inferred; the available estimate is simply
non-small at that threshold.

## 4. A local gate may depend on the edge chart

The following extension of the BSI avoidance proof is needed:
the decision to apply a bad-flag factor may use any raw spins in
B_x, including the edge risk. At fixed tau let eta_x^+ and
vartheta_x be arbitrary functions of the separator spins in B_x,
with values in [0,1]. For finite families define

\[
 W_+=\exp\left(\sum_x u_x\eta_x^+b_x\right),
 \quad 0\le u_x\le U,\qquad
 W_-=\prod_{x\in J}(1-\vartheta_x b_x),
 \quad J\subset G(\tau).
 \tag{BCT10}
\]

At each cell the entire positive exponent has supremum at most U;
several positive contributions are allowed if their total obeys
this bound. The negative factors are combined into one local
vartheta_x in [0,1] at each cell. No regularity of these local
functions is assumed. All such functions and the zero-source
flags are fixed before forming the normalized law.

The positive reference is K_+=W_+K/K(W_+). Exactly as in BIS,
split its factors into centers in N_1^infinity(I) and all others.
The first part lies between one and exp(27U|I|). The second,
together with any nonnegative remote selection g, has raw
distance at least m from Gamma_I. BCT5 and BCT4 therefore give

\[
\begin{gathered}
 K_+(b_x\mid g)\le p_0
       :=\delta_0 e^{\eta_{n,r}+2\epsilon_n+27U},
       \quad x\in G(\tau),\\
 K_+(b_I\mid g)\le
       [\delta_0 e^{\eta_{n,r}+3\epsilon_n+27U}]^{|I|/8},
       \quad I\subset G(\tau),
\end{gathered}
\tag{BCT11}
\]

whenever g's support is outside N_1(I)'s raw cubes and its
normalizer is nonzero. The first bound alone suffices below.
The extension from a face-only factor to B_x changes neither
the near-center count nor the required remote separation.

Choose p in (0,1) with

\[
 p_0\le p(1-p)^{26}.
 \quad\hbox{For example, }p=2p_0\hbox{ if }p_0\le1/104.
 \tag{BCT12}
\]

Introduce independent uniform gates and failure events
E_x={b_x=1,xi_x<=vartheta_x}. For a far conditioning set H,
E_x is a subset of {b_x=1}, so BCT11 bounds
P(E_x | E_y^c, y in H) by p_0. The same induction as BSI,
with at most 26 near centers, gives

\[
\begin{gathered}
 K_+(W_-)>0,\qquad
 \mathbb P(E_x\mid E_y^c,\ y\in H)\le p\quad(x\notin H),\\
 K_+(W_-)\ge(1-p)^{|J|}.
\end{gathered}
\tag{BCT13}
\]

For clarity, positivity is proved first at every induction size
by the avoidance chain rule. Split a target's conditioning set
into its near and far parts. The far numerator is at most p_0.
Restoring its at most 26 near gates costs at most
(1-p)^(-26), using already proved smaller conditioning sets.
This yields BCT13 without dividing by an unproved hard event.

The original b_x also has probability at most p after every
partial suppression. If its own gate is absent, use an unused
target gate of strength one. If its own gate is present, remove
it first. Under that reference law, writing r=E b_x and
v=E(vartheta_x b_x), its reinstated bad probability is
(r-v)/(1-v)<=r. This remains true when vartheta_x depends on
the spin configuration; the gated event is still a subset of b_x.
Thus the actual normalized gated law

\[
 K_g^\tau=\frac{W_+W_-K^\tau}{K^\tau(W_+W_-)}
 \quad\hbox{satisfies}\quad
 K_g^\tau(b_x)\le p,\qquad x\in G(\tau).
 \tag{BCT14}
\]

This covers the original old-chart profile, the profile restricted
to hat G, and every finite hybrid between them, including hard
negative factors. It is not an arbitrary hard-label theorem:
each allowed failure event is a local subset of the original
rare b_x.

## 5. Edge-risk tails under the actual hard law

Let L_I be the union of the edge cores L_x for x in I. Its size
is at most 12n|I|. The one-core-versus-all-remote error in BCT5 is
therefore at most

\[
 \kappa_E(n)|I|,\qquad
 \kappa_E(n)=1728\beta_c^2\chi n\rho^{m-2}.
 \tag{BCT15}
\]

For every nonnegative F supported on L_I, split all positive
factors and negative gates according to whether their centers
are in N_1(I). Combine the far factors into one nonnegative
function in the original pair law. The positive near factors
cost exp(27U|I|). Dropping the negative near factors increases
the numerator; restoring them in the denominator costs at most
(1-p)^(-27|I|) by BCT13. Consequently

\[
 \boxed{
 K_g^\tau(F)\le
 \exp\{[\kappa_E(n)+27U-27\log(1-p)]|I|\}\,K^\tau(F).
 }
 \tag{BCT16}
\]

This is a complete output-measure upper bound on the raw edge
core. The negative factors may have arbitrary finite remote
volume and may be hard. No probability of the far selection
appears in the constant. The comparison uses BCT5 before the
nonlinear weights are inserted.

Taking F=hat c_I and using BCT7 proves the promised transfer:

\[
 \boxed{
 K_g^\tau(\widehat c_I=1)\le\overline Q_E^{|I|},
 \qquad
 \overline Q_E=
 e^{\kappa_E(n)+27U}(1-p)^{-27}
       (\theta/\delta_F)^{1/8},
 \quad I\subset G(\tau).
 }
 \tag{BCT17}
\]

Replace the right side by one if necessary; the useful regime
is bar Q_E<1. The estimate is uniform over every gated profile
in BCT10, not just the face-good reference. In particular it
holds after restoring every old hard factor.

At fixed U, balanced BCT8 and logarithmic K give
p=n^(-kappa_0/1024+o(1)) and
bar Q_E=n^(-kappa_0/10240+o(1)).
Any reweighting of the interior record leaves this conditional
statement valid on its old-good regions. The statement does not
by itself bound the reweighted interior probability of G^c.

## 6. Complete exceptional residuals and their shape sum

Let H_I be any common selection in [0,1], including maximality,
halo or compatibility constraints. Let M_I be any positive
subprobability output kernel carrying all desired raw spins,
response labels and auxiliary marks. Then

\[
 \mathsf R_I^\tau(dt)
   =K_g^\tau[\widehat c_I H_I M_I(dt)],
 \qquad
 \|\mathsf R_I^\tau\|_{\rm TV}\le\overline Q_E^{|I|},
 \quad I\subset G(\tau).
 \tag{BCT18}
\]

The same joint bound holds for a family of disjoint I's inside
one common expectation, with their total cardinality. It is not
an equality to a product of separately normalized kernels.
Multiplying by a complete real or complex interaction of modulus
at most exp(v|I|) changes this bound by that factor only.

For a nearest-or-diagonal coarse graph of maximum degree 26,
the rooted connected count is at most 676^(k-1). Thus

\[
 \sum_{\substack{C\ni x,\ C\ {\rm connected}\\C\subset G(\tau)}}
    e^{a|C|}\|\mathsf R_{C,v}^\tau\|_{\rm TV}
 \le\frac{t}{1-676t},\qquad
 t=e^{a+v}\overline Q_E,\quad 676t<1.
 \tag{BCT19}
\]

Likewise the actual gated law pays the event that the induced
hat-c component in G(tau), meeting a finite target A, has at
least L+1 cells:

\[
 K_g^\tau(\text{such a component})
 \le |A|\,
       \frac{\overline Q_E(676\overline Q_E)^L}
            {1-676\overline Q_E}.
 \tag{BCT20}
\]

Infinite components meeting a fixed target are absent in any
finite-profile limit inheriting BCT17 when 676 bar Q_E<1.
The conclusion concerns these edge-risk components on G.
It is not uniqueness of the full hard hidden specification.

## 7. Restore the old factors exactly

For a finite profile a_x(tau) in [-infinity,U] supported on
G(tau), let W_old be the original product of flag factors and
W_good the same profile gated by 1-hat c_x. At a hard site the
convention is the corresponding zero-one avoidance factor.
Since hat c_x is Boolean,

\[
\begin{gathered}
 W_{\rm old}=W_{\rm good}W_{\rm res},\qquad
 W_{\rm res}=\prod_{x\in\Lambda}
       (1+z_x\widehat c_x b_x),\qquad z_x=e^{a_x}-1,\\
 \frac{Z_{\rm old}(\tau)}{Z_{\rm good}(\tau)}
       =K_{\rm good}^\tau(W_{\rm res}),\qquad
 K_{\rm old}^\tau
       =\frac{W_{\rm res}K_{\rm good}^\tau}
                    {K_{\rm good}^\tau(W_{\rm res})}.
\end{gathered}
\tag{BCT21}
\]

All expectations and both normalizers are the true finite
insertion quantities. The exact face-good weight is BFC's
connected face action averaged against the actual K_E^tau.
The residual has not been omitted from that edge integral.

Expanding its finite multiaffine polynomial gives complete
coefficients

\[
 K_{\rm good}^\tau(W_{\rm res})
 =1+\sum_{\varnothing\ne I\subset\Lambda}
       \left(\prod_{x\in I}z_x\right)
              K_{\rm good}^\tau(\widehat c_I b_I).
 \tag{BCT22}
\]

Each coefficient, also with any common positive complete output
and selection of total mass at most one, has total variation
at most (Z_* bar Q_E)^|I|, where Z_*=max(1,e^U-1).
This and BCT19 pay the complete residual component masses.
They do not establish factorization between disconnected
coefficients or a complex zero-free domain for the residual.

There is a stronger real normalizer comparison which does not
lose the edge-chart exponent. Restore factors one at a time.
Every intermediate law is in BCT10. At a positive site u=a_x,
the residual event r_x=hat c_x b_x has probability at most p,
so adding exp(u r_x) costs at most log[1+p(e^u-1)]. At a negative
site, write s_x=1-e^(a_x); adding 1-s_x r_x decreases the log
normalizer by at most -log(1-p s_x), including s_x=1.
The original and residual gates at that site are disjoint and
combine into one local gate; BCT13 still applies. Therefore

\[
 \boxed{
 -C_-\le\log\frac{Z_{\rm old}(\tau)}{Z_{\rm good}(\tau)}
       \le C_+,\qquad
 C_-=\sum_{a_x<0}-\log(1-p s_x),\quad
 C_+=\sum_{a_x>0}\log[1+p(e^{a_x}-1)].
 }
 \tag{BCT23}
\]

This is finite and O(p|Lambda|) for a fixed positive cap,
uniformly through hard suppression. It controls the exact
residual pressure; it does not make its ordered increments
spatially local.

## 8. Conditional and full-law information cost

The old law is absolutely continuous with respect to the
face-good law, even at hard suppression. In BCT21,
log W_res can be integrated under the old law: each hard
residual event has old probability zero. Dropping its negative
terms and using BCT14 and BCT23 gives

\[
 \boxed{
 D(K_{\rm old}^\tau\Vert K_{\rm good}^\tau)
       \le p\sum_{a_x>0}a_x+C_-=:D_*.
 }
 \tag{BCT24}
\]

One direct justification at the endpoint uses the finite-range
variable W_res in [0,e^(U|Lambda|)] and the continuous extension
of w log w at zero. It also follows by monotone hardening of the
finite product. There is no claim of a finite reverse entropy
when a hard factor removes positive face-good mass.
For finite negative magnitudes, the reverse bound is

\[
 D(K_{\rm good}^\tau\Vert K_{\rm old}^\tau)
       \le p\sum_{a_x<0}|a_x|+C_+.
 \tag{BCT25}
\]

These compare the entire separator law, not only its pressure.
Pinsker bounds the complete conditional total variation by
sqrt(D_*/2), and the same estimate passes through every common
complete output channel by data processing.

For the full laws keep any common actual interior probability reference
lambda(d tau), including the original critical marginal and a
common nonnegative interior reweighting. Normalize
lambda(d tau)K^tau(dS)W_good and its old counterpart. For a
uniform finite profile bound, let C_-,C_+,D_* above be their
uniform upper bounds. Their retained density ratio is the
normalization of R(tau)=Z_old(tau)/Z_good(tau).
Since log R has range at most C_-+C_+, a bounded-oscillation
tilt has each directed retained KL at most (C_-+C_+)^2/8.
The conditional entropy chain rule yields

\[
 \boxed{
 D(P_{\rm old}\Vert P_{\rm good})
       \le D_*+(C_-+C_+)^2/8.
 }
 \tag{BCT26}
\]

For completeness, the bounded-oscillation bound follows by
setting f(t)=log E exp(t log R). Its second derivative is a
variance at most (C_-+C_+)^2/4; integrating t f''(t) or
(1-t)f''(t) over [0,1] gives the stated constant. No
independence or mixing of lambda is used.

For growing families, p|Lambda| must tend to zero to make
these full-law errors small. A small pressure per unit volume
alone is not a small global total-variation bound.

## 9. Interface with the real edge-integration theorem

With balanced BCT8, BFC's face-action parameter is
Z_* theta^(1/10). Its complete interaction is still uniformly
small, including hard negative coefficients. The companion
[edge integration](balaban-edge-integration.md) gives its
separate real tau-only action and complete physical decoder
when its displayed edge-mark contraction is satisfied.
For this action statement the coefficient rule a_x(tau) must
have the fixed local dependence collar required by BFC and BEI.
The conditional probability and information bounds above do
not themselves impose or create that locality.

For fixed positive U and K=kappa_0 log n, the sufficient
smallness n times the face-action norm tends to zero when
kappa_0>10240. This is the threshold for this conditional
bridge schedule. Using BFC's original unconditional threshold
instead gives the smaller exponent denominator 2048 in the
edge theorem, but does not supply BCT7 on the old chart.

The two manuscripts together integrate the chart-gated hard
module and pay the old-profile residual under its actual
conditional law. They still leave the residual's complete
local connected logarithm, the changed old-bad interior
regions, and critical cross-scale closure as distinct tasks.

## Derivation sources

- [BPC](balaban-posterior-chart.md), BPC6--BPC12: the original
  local interior chart and its conditional factorization.
- [ML](balaban-marked-locality.md), ML4--ML13: the complete
  positive-output cross-ratio in the ordinary massive separator.
- [BSI](balaban-signed-insertion.md), Sections 2--5: the finite
  avoidance induction and its restriction to original flag
  failures. The local edge-dependent gate extension is proved
  in Section 4 above.
- [BFC](balaban-suppression-continuation.md), BFC1--BFC12 and
  BFC31--BFC32: exact face independence, the enlarged chart and
  the two residual integration interfaces.

The new results are the old-record conditional edge-risk tail,
its correctly balanced threshold, its stability under every
actual gated signed/hard profile, the complete marked residual
budgets, and exact conditional/full-law information comparisons.
No independent mass audit, new public Ising theorem, or solution
of the original research target is claimed.
