# An exact local retained action for the bounded insertion gas

Date: 2026-10-29 (UTC). Continuation from main
15b515e7baef229dc48c925aa722bb5cb84227ca; this unit is unchanged after
7300a13. The complete unit ENTRY was reread. These are forward author
derivations, without independent review or a solution of the original
conformal-limit problem.

## 1. The new conclusion

BCP constructs a local reference polymer gas and controls its difference
from the exact correlated insertion gas by an extensive real pressure
error. This note obtains a **complete local interaction for the exact
pressure difference**, after imposing a fixed upper bound on insertion
polymer size.

For every retained interior record, all nonnegative fugacities in a
fixed bounded interval, and every finite candidate window, the exact
gas with polymer sizes at most \(M\) satisfies
\[
 \log Z_{\Lambda,M}^{\tau}-\log\Xi_{\Lambda,M}^{\tau}
     =\sum_{x\in\Lambda}\sum_{k\ge0}\Psi_{x,k}^{\tau}.
 \tag{BER1}
\]
Each term depends on only finitely many retained cells near \(x\).
An explicit exponential-diameter norm of the entire series is finite
and tends to zero with the massive-separator factorization errors,
under the smallness conditions below. All generated many-body terms
are represented. No pair or source-order truncation is made.

The proof uses the exact insertion ratios, relative marked mixing for
bounded separated cores, a finite coupling on the insertion gas, and
finite free-patch approximations of its vacancy probabilities. The
hard-core state space is handled by removing differing occupied anchors
before adding the target configuration. In particular no correlation
theorem is assigned to a hidden model conditioned on a rare label or
on the absence of large insertion components.

This is a real positive result. It does not prove a complex zero-free
domain for the exact gas, nor a uniform local norm after removing the
polymer-size cutoff. The full gas has the positive cutoff and pressure
tail in Section 10, so the local exact result comes with a quantitative
finite-window approximation to the uncut object.

## 2. Inherited conditional object and exact gas

Retain all original open-cell interior spins \(\tau\), with their true
strong marginal \(\nu_{\rm int}\). The remaining ordinary separator of
period \(m=n+1\), \(n\ge2\), has its unique pair kernel
\[
 \mu(d\tau,dS)=\nu_{\rm int}(d\tau)\mathcal K^\tau(dS),
 \qquad \Delta=6,\quad \chi=105,\quad \rho=2895/2956.
 \tag{BER2}
\]
The original zero-source bad flag \(b_z\) is a fixed function of the
separator face set \(\Gamma_z\), with \(|\Gamma_z|\le6n^2\).

Fix the posterior-chart buffer radius \(r\ge1\), and use its local
retained-good set \(G(\tau)\). The constants and uniform joint input are
\[
 \begin{split}
 \epsilon&=432\beta_c^2\chi n^2\rho^{m-2},&
 \eta_s&=432\beta_c^2\chi n^2\rho^{ms-2}\quad(s\ge1),\\
 Q&=(\delta e^{\epsilon+\eta_r})^{1/8}<1,&
 \mathcal K^\tau(b_I)&\le Q^{|I|}
       \quad\text{for every finite }I\subset G(\tau).
 \end{split}
 \tag{BER3}
\]
Here \(b_I=\prod_{z\in I}b_z\). All flags and the good chart remain
the fixed zero-source ones.

Use the coarse 26-neighbor graph. A polymer is a nonempty connected
cell set \(C\); two polymers are compatible if their coarse
\(\ell^\infty\) distance is at least two. Their face supports are
disjoint and have microscopic separation at least \(m\).
The anchor \(a(C)\) is the lexicographically least cell of \(C\).
For \(|C|\le M\), every cell of \(C\) is within distance \(M-1\)
of its anchor.

Fix finite \(\Lambda\) and \(0\le z_z\le Z_*\). For a compatible
family \(\mathcal F\), write \(I(\mathcal F)=\bigcup_{C\in\mathcal F}C\).
The exact and reference weights are
\[
 \begin{split}
 W_\tau(\mathcal F)
 &= {\bf1}_{\{I(\mathcal F)\subset G(\tau)\}}\,
       z^{I(\mathcal F)}\mathcal K^\tau(b_{I(\mathcal F)}),\\
 \widehat W_\tau(\mathcal F)
 &=\prod_{C\in\mathcal F}
       \left[{\bf1}_{\{C\subset G(\tau)\}}z^C\ell_C(\tau)\right],
 \qquad
 \ell_C(\tau)=\mathcal K_{N_r^\infty(C)}^{\tau,0}(b_C).
 \end{split}
 \tag{BER4}
\]
The free hidden boundary keeps the actual fields from \(\tau\).
The two partition functions in (BER1) sum these weights over
families in \(\Lambda\) with \(|C|\le M\).

All one-core events that are identically impossible are omitted.
Finite raw core laws have full support, and separated individually
possible core events are jointly possible. Consequently the remaining
compatible families have common support in the exact and reference
models, apart from their shared zero fugacities and retained-good
indicators.

## 3. Anchor conditionals and a vacancy interpolation lemma

At an anchor \(x\), the state is either vacant or a polymer \(C\)
anchored at \(x\). For an outside compatible family \(\mathcal F\)
not containing anchor \(x\), the exact conditional occupied weight is
\[
 R_x^\tau(C\mid\mathcal F)
  ={\bf1}_{\{C\subset G(\tau),\ C\sim\mathcal F\}}\,
       z^C\frac{\mathcal K^\tau(b_Cb_{I(\mathcal F)})}
                    {\mathcal K^\tau(b_{I(\mathcal F)})}.
 \tag{BER5}
\]
The vacant weight is one. Normalize these weights to obtain
\(\pi_x^\tau(\cdot\mid\mathcal F)\).
The notation \(C\sim\mathcal F\) means that \(C\) is compatible with
every member of the family.

This formula also defines a useful extension when an outside polymer
has zero activity because it is not retained-good or has a zero
fugacity. Its raw event is still possible, so the denominator exists.
Only the candidate \(C\) needs to be retained-good. This extension
will be used for comparisons of kernels with different allowed anchor
sets; it agrees with the actual conditional kernel on every supported
outside record.

BCP13--BCP15 give, uniformly over these outside records,
\[
 R_x^\tau(C\mid\mathcal F)\le t^{|C|},\qquad
 t=Z_*Qe^{2\epsilon}.
 \tag{BER6}
\]
Define the finite animal sum
\[
 B=B_M(t):=\sum_{j=1}^M676^{j-1}t^j.
 \tag{BER7}
\]
There are at most \(26^{2(j-1)}=676^{j-1}\) connected \(j\)-cell
sets through a specified root; a depth-first walk of a deterministic
rooted spanning tree gives this bound. Restricting to sets whose
anchor is that root only decreases the count. Thus every anchor
conditional satisfies
\[
 \sum_C R_x^\tau(C\mid\mathcal F)\le B,\qquad
 \pi_x^\tau(0\mid\mathcal F)\ge\frac1{1+B}.
 \tag{BER8}
\]
The same estimates hold for the reference conditional, since
\(\ell_C\le e^{\eta_r|C|}\mathcal K^\tau(b_C)\) and
\(\eta_r\le\epsilon\).

Here are two elementary facts used repeatedly. Suppose two normalized
anchor laws have vacant weight one, the same admissible occupied
states, and occupied weights \(v_C,w_C\le t^{|C|}\). If
\(\left|\log(v_C/w_C)\right|\le d\), then
\[
 \|\pi_v-\pi_w\|_{\rm TV}\le dB.
 \tag{BER9}
\]
Indeed interpolate the unnormalized occupied weights geometrically.
They stay bounded by \(t^{|C|}\). The logarithmic derivative is zero
at the vacant state and has absolute value at most \(d\) elsewhere.
Half the expected absolute centered derivative is at most its
expected absolute value, hence at most \(dB\). Integrate over the
interpolation interval. Common zero weights are omitted.

Even if the admissible states differ, two anchor laws satisfying
(BER8) have TV distance at most \(B/(1+B)\le B\), since their common
vacant atom has mass at least \(1/(1+B)\). Also
\[
 |\log p_0-\log q_0|\le(1+B)|p_0-q_0|
 \quad\text{whenever }p_0,q_0\ge(1+B)^{-1}.
 \tag{BER10}
\]
These facts pay for hard compatibility without a rare-atom
denominator.

## 4. Distant insertion sensitivity from the complete marked law

Choose \(a>0\) with \(\rho e^{a/m}<1\), and set
\[
 S_a=
 24\beta_c^2\Delta^2\chi n^2 M
 e^{2aM+2a/m}
 \frac{(\rho e^{a/m})^{m-2}}{1-\rho e^{a/m}}.
 \tag{BER11}
\]
Assume \(S_a<4\), and put
\[
 L_a=\frac{e^{S_a}S_a}{1-S_a/4}.
 \tag{BER12}
\]
These constants are uniform over every compatible family of polymers
of size at most \(M\), including a candidate polymer being inserted.
To see this, apply ML29 with core size bound \(M\), core radius bound
\(M-1\), and microscopic separation \(m\). Its weighted raw-core
cross-ratio row is at most \(S_a\). ML18--ML23 then bound the
corresponding relative marked influence row by \(L_a\).

In particular, adding or removing one hard core event \(b_D\), at
anchor \(y\), changes the log conditional expectation of \(b_C\),
at anchor \(x\), by at most
\[
 L_a e^{-a\|x-y\|_\infty},
 \tag{BER13}
\]
provided both cores are compatible with the other cores present.
All other hard core events may already be inserted. This is a
consequence of the complete marked comparison on the ordinary
separator law; no mass theorem is applied to the hard posterior.

If \(\|x-y\|_\infty>2M\), a candidate polymer anchored at \(x\)
is automatically compatible with every polymer anchored at \(y\).
Changing the state at \(y\) from one occupied polymer to another
can be performed by removing the old one and adding the new one.
Thus every common occupied conditional weight at \(x\) changes in
logarithm by at most \(2L_a e^{-a\|x-y\|_\infty}\). Equation (BER9)
gives a one-coordinate anchor-kernel influence bound
\[
 c_{xy}\le
 \begin{cases}
 B,&0<\|x-y\|_\infty\le2M,\\
 2BL_a e^{-a\|x-y\|_\infty},&\|x-y\|_\infty>2M.
 \end{cases}
 \tag{BER14}
\]
The near bound allows all hard compatibility changes and all shape
alphabets. The far bound uses the small occupation mass as well as
relative marked mixing.

## 5. A finite coupling on the hard-core configuration space

The state space of compatible families is not a product. A
coordinate-telescoping comparison must respect this fact.
Given two compatible outside configurations, first remove all
occupied states at anchors where they differ. Then add the occupied
states of the target configuration at those anchors. Every
intermediate family is compatible: the removal phase is a subset
of the first configuration and the addition phase a subset of the
second, together with their common states.

There are at most two changes per differing coordinate. Therefore
the deterministic comparison matrix
\[
 C_{xy}=
 \begin{cases}
 0,&x=y,\\
 2B,&0<\|x-y\|_\infty\le2M,\\
 4BL_a e^{-a\|x-y\|_\infty},&\|x-y\|_\infty>2M
 \end{cases}
 \tag{BER15}
\]
bounds the conditional-kernel variation by the sum of \(C_{xy}\)
over disagreeing outside anchors. The factor two is retained
explicitly rather than silently treating the hard-core state space
as a product.

For \(0<s<a\), the number of anchors at distance \(j\) is
\(24j^2+2\). Define
\[
 \kappa_s=
 2B\sum_{j=1}^{2M}(24j^2+2)e^{sj}
 +4BL_a\sum_{j>2M}(24j^2+2)e^{-(a-s)j},
 \qquad \boxed{\kappa_s<1}.
 \tag{BER16}
\]
Use the same formula with \(s=0\) for \(\kappa_0\).
This bounds the weighted row norm of \(C\) on every finite anchor
set. Let \(\mathcal D=(I-C)^{-1}\).

For completeness, the comparison consequence has a finite proof.
Run random-scan heat baths for the two finite gases, coupling each
update maximally. Each chain can reach the empty family by removals
and every supported family by additions, so it is irreducible on
its support. A stationary coupling exists. If \(b_x\) bounds the
difference of the two conditional kernels at the same outside
record, its disagreement probabilities obey
\[
 d\le Cd+b,\qquad d\le\mathcal Db.
 \tag{BER17}
\]
The first inequality uses the compatible removal/addition path
above. Iteration gives the second because \(\kappa_0<1\).
The extended conditionals in Section 3 allow the same-record
comparison even when that outside record has zero activity in
one of the models.

The triangle inequality for anchor distance gives
\[
 \sup_x\sum_y e^{s\|x-y\|_\infty}\mathcal D_{xy}
       \le\frac1{1-\kappa_s},\qquad
 \sup_x\sum_{y\ne x}e^{s\|x-y\|_\infty}\mathcal D_{xy}
       \le\frac{\kappa_s}{1-\kappa_s}.
 \tag{BER18}
\]
This proof applies also to the reference gas, which has only the
near compatibility influence and hence satisfies the same larger
majorant.

## 6. Exact pressure increments and their small difference

For any allowed anchor set \(P\subset\Lambda\), keep the same
polymer alphabet \(C\subset\Lambda\), but require \(a(C)\in P\).
Write \(Z_P^\tau,\Xi_P^\tau\) for its exact and reference partition
functions, still with the size bound \(M\).

Use the fixed lexicographic order on the coarse lattice. For
\(x\in\Lambda\), let \(P_x=\{y\in\Lambda:y\le_{\rm lex}x\}\).
The exact and reference pressure increments are
\[
 \begin{split}
 A_x^\tau
 &=\log Z_{P_x}^\tau-\log Z_{P_x\setminus\{x\}}^\tau
   =-\log P_{P_x}^\tau(X_x=0),\\
 \widehat A_x^\tau
 &=\log\Xi_{P_x}^\tau-\log\Xi_{P_x\setminus\{x\}}^\tau
   =-\log\widehat P_{P_x}^\tau(X_x=0).
 \end{split}
 \tag{BER19}
\]
Thus \(0\le A_x^\tau,\widehat A_x^\tau\le\log(1+B)\), and
\[
 \log Z_{\Lambda,M}^\tau-\log\Xi_{\Lambda,M}^\tau
    =\sum_{x\in\Lambda}d_x^\tau,\qquad
 d_x^\tau=A_x^\tau-\widehat A_x^\tau.
 \tag{BER20}
\]

The exact and reference conditional weights at the same outside
family satisfy
\[
 \left|
 \log\frac{R_x^\tau(C\mid\mathcal F)}
               {{\bf1}_{\{C\sim\mathcal F\}}\widehat w_\tau(C)}
 \right|
 \le(2\epsilon+\eta_r)|C|
 \le\gamma,\qquad
 \gamma=(2\epsilon+\eta_r)M.
 \tag{BER21}
\]
This is BCP13 plus BCL13. Equation (BER9) gives a same-record
kernel discrepancy at most \(\gamma B\). Apply (BER17) and
(BER10) to the two prefix gases. Uniformly over every retained
record, window, and allowed fugacity pattern,
\[
 \boxed{
 |d_x^\tau|\le d_*:=
       \frac{(1+B)\gamma B}{1-\kappa_0}.
 }
 \tag{BER22}
\]
This is a per-anchor amplitude for the exact remainder, in
contrast to a bound only on its sum over a window.

Now restrict a prefix gas further to
\[
 P_{x,k}=P_x\cap N_k^\infty(\{x\}),\qquad k\ge0.
 \tag{BER23}
\]
This is the same gas with all farther anchors forced vacant.
At a removed anchor the conditional-kernel discrepancy is at
most \(B\), and at every other anchor it is zero. Equations
(BER17)--(BER18) and the vacancy logarithm bound yield
\[
 |A_x^\tau-A_{x,k}^\tau|,\quad
 |\widehat A_x^\tau-\widehat A_{x,k}^\tau|
 \le A_s e^{-s(k+1)},\qquad
 A_s=\frac{(1+B)B\kappa_s}{1-\kappa_s}.
 \tag{BER24}
\]
Here \(A_{x,k},\widehat A_{x,k}\) are the increments defined by
(BER19) with \(P_{x,k}\) in place of \(P_x\).
The extra factor \(\kappa_s\) comes from the off-diagonal
resolvent row; the changed anchors do not include \(x\).

## 7. Finite local approximants in the retained spins

The restricted anchor gas still uses the full conditional hidden
kernel. It can be localized before any hard event is normalized.
For the patch
\[
 D_{x,k}=N_{2k+M+r+1}^\infty(\{x\}),\qquad
 R_k=2k+M+r+2,
 \tag{BER25}
\]
replace \(\mathcal K^\tau\) in every restricted family weight by
the finite free kernel on \(U_{D_{x,k}}\), keeping the actual
retained fields. Leave all original flags and all retained-good
indicators unchanged. Denote the resulting finite partition
function by \(Z_{x,k}^{\tau,\mathrm{loc}}\); forcing anchor \(x\)
vacant gives \(Z_{x,k;0}^{\tau,\mathrm{loc}}\).

A family with anchors in \(P_{x,k}\) has all its cells within
distance \(k+M-1\) of \(x\). The patch contains its full
coarse buffer of radius \(k+r+1\), and
\(|I(\mathcal F)|\le M(2k+1)^3\).
The two-field BCL proof therefore applies to its entire raw core
union, with
\[
 \delta_k=M(2k+1)^3\eta_{k+r+1}.
 \tag{BER26}
\]
It bounds the ratio of each local and exact restricted family
weight between \(e^{-\delta_k}\) and \(e^{\delta_k}\).
This also holds for the family sum with \(x\) vacant. Consequently
\[
 \left|
 A_{x,k}^\tau-
 \log\frac{Z_{x,k}^{\tau,\mathrm{loc}}}
          {Z_{x,k;0}^{\tau,\mathrm{loc}}}
 \right|\le2\delta_k.
 \tag{BER27}
\]
The BCL argument only requires the stated buffer containment, not
that the chosen patch equal the smallest buffer of the core.

Define the local remainder approximation
\[
 d_{x,k}^{\mathrm{loc}}(\tau)=
 \log\frac{Z_{x,k}^{\tau,\mathrm{loc}}}
          {Z_{x,k;0}^{\tau,\mathrm{loc}}}
       -\widehat A_{x,k}^\tau.
 \tag{BER28}
\]
Both terms are finite partition ratios. The reference term uses
its original free core activities. They, the good-chart indicators,
and all actual fields entering the hidden patch depend only on
retained cells in \(N_{R_k}^\infty(\{x\})\).
The available shapes and their fugacities are also determined in
that neighborhood of the fixed window.

Combining (BER24) and (BER27) proves
\[
 \boxed{
 |d_x^\tau-d_{x,k}^{\mathrm{loc}}(\tau)|
 \le E_k:=2A_s e^{-s(k+1)}+2M(2k+1)^3\eta_{k+r+1}.
 }
 \tag{BER29}
\]
No hidden measure conditioned on a hard flag is used in the
localization step. The complete positive family weights are
compared first, then summed.

## 8. Exact local action and its quantitative norm

Use the proven amplitude (BER22) to define a local clipped
approximation
\[
 c_{x,k}(\tau)=
 \max\{-d_*,\,\min\{d_*,d_{x,k}^{\mathrm{loc}}(\tau)\}\}.
 \tag{BER30}
\]
Clipping is useful only to preserve the small exact remainder
amplitude in every local approximant. Since \(d_x^\tau\) is in
this interval, it cannot increase the error in (BER29).
In particular \(c_{x,k}\to d_x^\tau\) uniformly, and
\[
 \Psi_{x,0}=c_{x,0},\qquad
 \Psi_{x,k}=c_{x,k}-c_{x,k-1}\quad(k\ge1)
 \tag{BER31}
\]
gives the exact identity (BER1). Every term has retained support
inside \(N_{R_k}^\infty(\{x\})\), with
\[
 \|\Psi_{x,0}\|_\infty\le d_*,
 \qquad
 \|\Psi_{x,k}\|_\infty
       \le\min\{2d_*,E_k+E_{k-1}\}\quad(k\ge1).
 \tag{BER32}
\]
The norms include all retained records and the prescribed
nonnegative fugacity box.

For an exponential-diameter rate \(b>0\), the full interaction
norm is bounded explicitly by
\[
 \begin{split}
 \mathfrak N_b
 &:=
 \sup_y\sum_{\substack{x\in\Lambda,\ k\ge0\\
                  y\in N_{R_k}^\infty(\{x\})}}
       e^{2bR_k}\|\Psi_{x,k}\|_\infty\\
 &\le(2R_0+1)^3e^{2bR_0}d_*\\
 &\quad+\sum_{k\ge1}
       (2R_k+1)^3e^{2bR_k}
                  \min\{2d_*,E_k+E_{k-1}\}.
 \end{split}
 \tag{BER33}
\]
At most \((2R_k+1)^3\) anchors have such a support containing
a fixed retained cell. The support diameter is \(2R_k\).
Since
\[
 \eta_{k+r+1}=\eta_{r+1}\rho^{mk},
 \tag{BER34}
\]
the displayed series converges whenever
\[
 \boxed{4b<\min\{s,-m\log\rho\}.}
 \tag{BER35}
\]
This is a complete diameter norm, not an exponential-support-volume
or absolute monomial-coefficient norm.

There is an explicit small-error consequence. Suppose
\(-m\log\rho\ge s\), choose \(4b/s<\theta<1\), and keep
\(M,r,s,b,\theta\) fixed. Using
\(\min\{u,v\}\le u^{1-\theta}v^\theta\) in (BER33) yields
\[
 \mathfrak N_b
 \le C_{M,r,b}\,d_*
   +C_{M,r,s,b,\theta}\,
          d_*^{1-\theta}(A_s+M\eta_{r+1})^\theta.
 \tag{BER36}
\]
For example the second constant can be taken from the convergent
series with terms proportional to
\((k+1)^{3+3\theta}e^{-(\theta s-4b)k}\), after substituting
\(R_k=2k+M+r+2\) into (BER33).
Equation (BER33) itself is the fully explicit bound and does not
require this shorthand.

If \(\kappa_s\) stays bounded below one and the other displayed
parameters are fixed, then \(d_*=O((2\epsilon+\eta_r)MB)\).
Thus the norm of this **exact** local remainder tends to zero
as the massive factorization errors vanish. The clipping and
telescoping do not drop any part of the remainder.

## 9. Exact local integration of the cutoff gas

The reference gas restricted to \(|C|\le M\) is a submodel of the
BCP reference. Therefore its complete connected expansion remains
valid under the BCP criterion
\[
 e^{h+1}Z_*Qe^{\eta_r}\le1/730,\qquad h>0.
 \tag{BER37}
\]
Combining it with (BER1) gives the exact real-positive retained
action
\[
 \boxed{
 \log Z_{\Lambda,M}^{\tau}
 =\sum_{\substack{\mathcal X\ {\rm reference\ clusters}\\
                   |C|\le M\ \forall C\in\mathcal X}}
       \Phi_{\mathcal X}^{\tau}
   +\sum_{x\in\Lambda}\sum_{k\ge0}\Psi_{x,k}^{\tau}.
 }
 \tag{BER38}
\]
The first sum is the ordinary absolutely convergent reference
cluster series. The second has the complete local norm (BER33).
It is a local real interaction representation, not a claim that
the second sum is a convergent Möbius or complex-fugacity series.

The constants are compatible. At fixed \(M,r,a,s\), first take
the cell size large enough that \(S_a<4\). The remaining
weighted anchor contraction is paid by \(B_M(t)\), hence by the
uniform conditional rare-event parameter \(Q\).
For the balanced chart and \(K_n=\kappa\log n+O(1)\),
\(Q=n^{-\kappa/8192+o(1)}\), while
\(\epsilon,\eta_r=O(n^2\rho^{n-1})\).
All of (BER16), (BER35), and (BER37) consequently hold for
sufficiently large \(n\) at fixed choices of the indicated
positive rates. The exact local correction norm vanishes.

The strong retained law is still present. For any common
integrable weight \(H(\tau)\ge0\), the cutoff model's retained
density is proportional to
\[
 H(\tau)\,
 \exp\left\{\sum_{\mathcal X}\Phi_{\mathcal X}^\tau
             +\sum_{x,k}\Psi_{x,k}^\tau\right\}
       \nu_{\rm int}(d\tau).
 \tag{BER39}
\]
Both added interactions are controlled locally, whereas the
critical action already in \(\nu_{\rm int}\) is retained exactly.
This does not supply a sampler or a fixed-point theorem for that
strong law.

The lexicographic order is fixed on the entire coarse lattice.
The local approximants in (BER28) use only its restriction to a
finite neighborhood, and the finite-window availability of
polymers in that neighborhood. Thus their support assertions do
not hide a dependence on an arbitrarily chosen global ordering
of the finite window.

## 10. Positive removal of the size cutoff and the remaining gap

Let \(Z_\Lambda^\tau\) be the uncut exact insertion partition
function of BCP. Assume \(676t<1\), and put
\[
 B_\infty(t)=\frac{t}{1-676t},\qquad
 T_M=B_\infty(t)(676t)^M.
 \tag{BER40}
\]
The actual full gas has the uniform single-polymer insertion
ratio (BER6), without a size cutoff. Thus
\[
 P_\Lambda^\tau\{\exists C\in\mathcal F:|C|>M\}
      \le|\Lambda|T_M.
 \tag{BER41}
\]
The cutoff gas is exactly the full family law conditioned on
the absence of such polymers. Its TV distance from that family
law equals the discarded probability. This is a statement
about auxiliary insertion components, not a deletion of every
large original bad-spin component.

There is also a pressure bound with no small-window requirement:
\[
 \boxed{
 0\le\log Z_\Lambda^\tau-\log Z_{\Lambda,M}^\tau
       \le|\Lambda|T_M.
 }
 \tag{BER42}
\]
To prove it, multiply the weight of every large polymer by a
common \(u\in[0,1]\), leaving the exact correlated family factor
unchanged. Removing one specified large polymer shows its
occupation probability is at most \(u\,t^{|C|}\).
The derivative of the log partition function is the expected
number of large polymers divided by \(u\), bounded by
\(\sum_{|C|>M}t^{|C|}\le|\Lambda|T_M\).
Integrate from zero to one. The empty family keeps every
normalizer positive. The same proof applies to the local
reference, whose insertion activities are no larger than
\(t^{|C|}\).

All these cutoff estimates are uniform in \(\tau\). They survive
the common retained averaging in (BER39); an exact common
decoder or common output channel preserves the family TV upper
bound. The finite local reconstruction theorem already proved
in BCP is not repeated here.

For growing \(M\), the exact displayed conditions, rather than a
size-independent assertion, must be kept. In particular \(S_a\)
contains \(M e^{2aM}\), and the near part of \(\kappa_s\) contains
the weighted number of anchors within distance \(2M\).
At fixed \(n,Q,s>0\), these worst-case bounds do not remain small
as \(M\to\infty\), despite the rarity of very large polymers.

A growing cutoff can be used whenever the explicit conditions
and norm (BER33) remain small, with the finite-window error
\(|\Lambda|T_M\). This is a controlled approximation by gases
whose exact retained action is local. It is not yet a local
norm for the remainder of the full unbounded-polymer gas.
Removing that restriction requires an activity-weighted treatment
of large-core influence, rather than the worst-case anchor
coupling used here.

The construction also does not establish a complex zero-free
domain for the exact correlated gas. Its probability coupling,
vacancy interpolation, and clipping are real-positive arguments.
The reference cluster theorem cannot simply be transferred
through an extensive stability estimate. The original
non-Gaussian conformal-limit target and a scale-to-scale
propagation of the strong retained law remain open.

## 11. Corollary: cumulative positive rounds at a fixed cell scale

Keep the same zero-source flags and retained-good chart in every
round. BIS20 gives the pointwise identity
\[
 \prod_j(1+z_{j,z}b_z)
   =1+z_{{\rm eff},z}b_z,\qquad
 z_{{\rm eff},z}
   =\exp\left\{\sum_j\log(1+z_{j,z})\right\}-1.
 \tag{BER43}
\]
The same identity holds with \(b_z\) replaced by
\({\bf1}_{\{z\in G(\tau)\}}b_z\).
If the cumulative log amplitude at every cell is at most
\(U_n\), use the aggregate fugacity cap
\(Z_{*,n}=e^{U_n}-1\); it is the exact effective fugacity when
the cumulative amplitude equals \(U_n\) at that cell.

Take the balanced chart, \(K_n=\kappa\log n+O(1)\), and
\(U_n\le u_0\log n\). Define a decay exponent distinct from the
diameter rate \(b\) used above:
\[
 b_*=\kappa/8192-u_0>0,\qquad
 t_n=Z_{*,n}Qe^{2\epsilon}\le n^{-b_*+o(1)}.
 \tag{BER44}
\]
The upper bound is the conclusion from an upper amplitude
budget; equality in the power follows if \(u_0>0\) and
\(U_n=u_0\log n+o(\log n)\).
At fixed \(M,r\) and fixed row and diameter rates, all BER
smallness conditions and the BCP reference-cluster criterion
hold for sufficiently large \(n\), since \(B_M(t_n)\to0\)
and \(S_a,\epsilon,\eta_r\to0\).

If stability of the chart under the positive environment is
also required, BIS21--BIS22 give the refreshed bound
\[
 Q_{\rm refreshed}
 \le n^{-\kappa/8192+27u_0/8+o(1)}.
 \tag{BER45}
\]
Thus the stricter condition \(u_0<\kappa/27648\) pays both
chart stability and the present exact cutoff action. The
rounds are aggregated before applying these estimates; this
is not an induction through changing flags or cell scales.

## 12. Corollary: a fixed cutoff in growing physical windows

Let the microscopic lattice spacing \(a_{\rm lat}\downarrow0\),
and choose a dyadic cell size
\[
 n(a_{\rm lat})=
 2^{\lceil\omega\log_2(a_{\rm lat}^{-1})\rceil}
 \asymp a_{\rm lat}^{-\omega},\qquad 0<\omega<1.
 \tag{BER46}
\]
For cells meeting a fixed bounded macroscopic window,
\(|\Lambda|=O(a_{\rm lat}^{-3(1-\omega)})\).
Under the cumulative schedule (BER44), the common bound in
(BER41)--(BER42) is
\[
 |\Lambda|T_M
 =O\left(
 a_{\rm lat}^{\,\omega b_*(M+1)-3(1-\omega)+o(1)}
 \right).
 \tag{BER47}
\]
Indeed \(B_\infty(t_n)(676t_n)^M=O(t_n^{M+1})\) for fixed
\(M\), once \(t_n\to0\). Therefore a single fixed integer
cutoff satisfying
\[
 \boxed{\omega b_*(M+1)>3(1-\omega)}
 \tag{BER48}
\]
makes both the whole-window cutoff TV bound and the difference
of log partition functions tend to zero.

The exact local remainder norm in (BER33) decays faster than
every power of \(a_{\rm lat}\) along this schedule. To see
this, keep the rates fixed, choose \(4b/s<\theta<1\) in
(BER36), and use
\(\epsilon,\eta_r=O(n^2\rho^n)\),
\(d_*=O((2\epsilon+\eta_r)M B_M(t_n))\), and the bounded
row factors. The right-hand side of (BER36) is a polynomial
factor in \(n\) times a positive power of \(\rho^n\).
The physical core and fixed-buffer range also vanishes:
\(a_{\rm lat}n(M+r)=O(a_{\rm lat}^{1-\omega})\);
in particular \(a_{\rm lat}nr\to0\).

If the existing BRR randomized source channel is attached at
block size comparable to \(n\), its pressure-normalization
schedule additionally requires \(\omega<3/4\). Its sourced
comparison retains the actual bounded source envelope in
BRR35--BRR37; the channel's pointwise attachment remains
BRR38--BRR39. This corollary supplies no new source theorem
under arbitrary additional tilts.

This is an explicit finite-window approximation by exact
cutoff actions with shrinking physical range. It does not
give a cutoff-uniform local action at a fixed cell size or
a contraction of the strong critical law under a new
renormalization step.

## Sources and derivation record

The imported results are:

* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC6--BPC12: the local retained-good chart and its uniform
  conditional joint rare-event bound.
* [balaban-conditional-polymers.md](balaban-conditional-polymers.md),
  BCP13--BCP17: the exact insertion ratio and local reference
  activities; BCP20--BCP28: the reference connected expansion.
* [balaban-marked-locality.md](balaban-marked-locality.md),
  ML18--ML23 and ML29: relative sensitivity after arbitrary
  compatible hard core marks, and its bounded-core weighted row.
* [balaban-core-localization.md](balaban-core-localization.md),
  BCL9--BCL13: relative localization of a complete positive core
  output before any hard-event normalization.
* [balaban-insertion-stability.md](balaban-insertion-stability.md),
  BIS20--BIS22: exact aggregation of rounds on the same fixed
  flags and the refreshed chart's cumulative-amplitude budget,
  used only in Section 11.
* [balaban-randomized-record.md](balaban-randomized-record.md),
  BRR34--BRR39: the optional pressure-source schedule, actual
  source envelope, and pointwise channel attachment referred
  to in Section 12.

The anchor coupling, vacancy localization, exact local pressure
remainder, explicit norm, and large-polymer pressure tail are
derived here from finite conditional probabilities and sums.
No additional published correlation or cluster theorem is
adopted for the correlated gas. The inherited reference-cluster
theorem retains the primary author-source provenance recorded
in BCP. The concurrent insertion-stability exploration supplies
complementary positive-tilt rarity bounds; none is needed as an
unstated mixing hypothesis in this proof.
