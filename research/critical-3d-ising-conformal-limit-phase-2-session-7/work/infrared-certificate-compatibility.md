# Synchronizing separate infrared certificates through Ising

**Sixteenth-batch continuation.** [IES](infrared-exponent-synchronization.md) allows separate fixed exponents as well as amplitudes and candidates. Actual candidate dilation covariance identifies the limiting exponent from synchronized laws; two-scale overlaps with an explicit logarithmic extrapolation budget also pay the fixed amplitude and the exponent-times-log-radius conversion on every real mesh. Homogeneous Gaussian examples show that summable unweighted overlap errors alone do not pay that budget.

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: 63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from the scoped inputs below, not
independent review, formal certification or a priority claim.

[IHS](infrared-hardening-selection.md) assumed one infrared
candidate and a finite nonzero limit of its model-dependent
amplitudes. This note replaces both assumptions by a quantitative
compatibility condition on separate certificates.

Normalize each candidate to unit second moment at one positive
reference bump. A simultaneous Ising/infrared window then bounds
both the distance between two candidate laws and the logarithm of
their amplitude ratio. The effective hardness before amplitude
synchronization is \(c_j^2g_j\), not \(g_j\). Summable adjacent
overlap costs force a common candidate, a finite nonzero amplitude
limit and, for ordered onsets, coverage of every large real scale.

Mere vanishing of adjacent costs does not suffice. A scalar
Gaussian construction below has a common normalized infrared
candidate, the stated hardening error and favorable adjacent
windows, while its amplitudes and hard laws oscillate forever.
This is an obstruction to an abstract inference, not a counterexample
to the Ising problem.

The actual homogeneous infrared certificates remain unproved.

## 1. Separate candidates, with one fixed normalization convention

Use the actual infinite-volume homogeneous quartic free states
at their own critical parameters, in original spin units, and
the specified nearest-neighbor critical free Ising state.
Fix
\[
 \tfrac12<\Delta<1,\qquad d=3-\Delta,\qquad
 s=3-2\Delta,\qquad g_j\uparrow\infty.
 \tag{ICC1}
\]
Discard finitely many indices so that \(g_j\) is in the common
large-hardness range of [SW](susceptibility-adaptive-window.md).

Choose the same nonnegative \(f_0\in C_c^\infty\) as IHS, at least
one on \([-2,2]^3\). Set
\[
 X_{R,j}(f)=R^{-d}\sum_x\phi_x f(x/R),\qquad
 X_{R,I}(f)=R^{-d}\sum_x\sigma_x f(x/R).
\]
Suppose a construction supplies fixed positive numbers \(c_j\),
onsets \(L_j\ge1\), and random tempered distributions
\(\Theta_j\), with
\[
 E\Theta_j(f_0)^2=1,\qquad
 d_{\rm BL}\bigl(\mathcal L(c_jX_{R,j}^{\,F}),
                         \mathcal L(\Theta_j^{\,F})\bigr)
 \le C_F\rho(L_j/R),\qquad R\ge L_j.
 \tag{ICC2}
\]
The estimate holds for each fixed finite real Schwartz family
\(F\), with \(C_F\) independent of \(j,R\). Each \(c_j\) is fixed
for its model; no scale-dependent field renormalization is used.
There is no common-law hypothesis, no assumed bounds on \(c_j\),
and no assumed amplitude limit.

Take \(\rho\) nondecreasing, with \(\rho(u)\to0\) as \(u\downarrow0\)
and \(\rho(u)>0\) for \(u>0\). Positivity can be ensured by adding
\(e^{-1/u}\); this does not spoil any finite positive-power upper
bound. Only small arguments are used. We write
\[
 m(t)=t\log(e/t),\quad 0<t\le1,\qquad m(0)=0.
 \tag{ICC3}
\]
Constants multiplying the argument of \(m\) can be absorbed into
constants once that argument is sufficiently small.

The unit-bump convention fixes the otherwise arbitrary rescaling
of each pair \((c_j,\Theta_j)\). It asks for a nonzero candidate
at this bump. For an actual nonzero fixed-model infrared limit,
the positive-source bounds make the variance finite and permit
such a normalization. A uniform estimate of the form ICC2
after that normalization is still part of the unproved input.
No automatic uniformity is asserted when rescaling a collection
of unrelated qualitative convergence theorems.

### 1.1 The common Gaussian envelope does not require amplitude bounds

There are \(u_0>0\) and a common constant such that
\[
 \|c_jX_{R,j}(f)\|_{\psi_2}\le C P(f)
       \quad\hbox{if }L_j/R\le u_0,\qquad
 \|\Theta_j(f)\|_{\psi_2}\le C P(f),
 \quad
 P(f)=\sum_{z\in\mathbb Z^3}\sup_{x\in z+[0,1]^3}|f(x)|.
 \tag{ICC4}
\]
Indeed, the unit second moment gives a common tightness bound
for \(\Theta_j(f_0)\) by Markov's inequality. Choose one sufficiently
large tail cutoff, then use a bounded Lipschitz cutoff and ICC2
to transfer that tail bound to \(c_jX_{R,j}(f_0)\).

The actual positive-source GHS bound
\(EY^4\le3(EY^2)^2\), followed by Paley--Zygmund, gives
\(P(|Y|\ge\sqrt{EY^2/2})\ge1/12\). Thus the transferred tail
bound forces a common second-moment bound before any hardening
comparison. The positive cube-source argument of HW15--HW16
then proves ICC4 for the soft fields. Fixing \(j\) and letting
\(R\to\infty\) passes that envelope to \(\Theta_j\).
In particular the candidates are centered and symmetric.

The IHS14 law-to-moment estimate now gives
\[
 \left|E[(c_jX_{R,j}(f_0))^2]-1\right|
       \le C m(\rho(L_j/R)).
 \tag{ICC5}
\]
This uses no infrared moment-convergence assumption beyond the
chosen unit second moment of each candidate. The uniform envelope
also makes the candidate laws tight in the fixed weaker Hermite
Hilbert space used in HW19: their common second moment in
\(\mathscr H_{-5}\), and compact inclusion into
\(\mathscr H_{-6}\), follow from the same \(P(f)\) estimate.

Because each fixed \(j\) has arbitrarily large radii in ICC2,
the necessary tightness test IHS8 still forces \(\Delta\le3/4\)
for any actual instance of these hypotheses.

## 2. An overlap controls shape and amplitude simultaneously

Put
\[
 G_j=c_j^2g_j,\qquad
 h_j(R)=\left(\frac{R^s}{G_j}\right)^{1/6},\qquad
 D_j(R)=h_j(R)+m(\rho(L_j/R)).
 \tag{ICC6}
\]
Here \(G_j\) is an effective hardness for this comparison; it is
not a new Gibbs coupling.

In the common regime
\[
 L_j/R\le u_0,\qquad R^s/G_j\le v_0
 \tag{ICC7}
\]
for a small fixed \(v_0>0\), SW gives a coupling with
\[
 \|c_jX_{R,j}-c_jX_{R,I}\|_{L^2(\mathcal H_q^*)}
       \le C_q h_j(R),\qquad q\ge7/2.
 \tag{ICC8}
\]
The amplitude dependence in this formula is essential.
The positive bump estimate in ICC4 implies
\[
 \chi_{g_j}(R)\le C R^s/c_j^2.
\]
Consequently SW's minimum-susceptibility parameter is at most
\(CR^s/(c_j^2g_j)\). SW14 first pays the physical soft/Ising
variance ratio. The factor converting SW21's reference-variance
normalization to \(c_jR^{-d}\) is then bounded by ICC4.
This proves ICC8 with constants independent of the initially
uncontrolled \(c_j\). It is the same bootstrap as IHS15--IHS16,
with its amplitude retained.

Let
\[
 q_R=\bigl(E X_{R,I}(f_0)^2\bigr)^{1/2}>0,\qquad
 Y_R=X_{R,I}/q_R,\qquad u_j(R)=c_jq_R.
\]
The Ising fields \(Y_R\) have the common Gaussian source envelope
from the positive cube-source argument, independently of \(R\).
The reverse triangle inequality for \(L^2\), ICC8 and ICC5 give
\[
 \boxed{\quad |u_j(R)-1|\le C D_j(R).\quad}
 \tag{ICC9}
\]
For sufficiently small \(D_j(R)\), \(u_j(R)\in[1/2,3/2]\).
Shrink \(u_0,v_0\) once so that ICC7 implies this conclusion.

Suppose one radius \(R\) satisfies these smallness conditions
for both indices \(j,k\). Since \(c_j/c_k=u_j(R)/u_k(R)\),
\[
 \boxed{
 \left|\log\frac{c_j}{c_k}\right|
       \le C[D_j(R)+D_k(R)].}
 \tag{ICC10}
\]
There is no identification of microscopic local coefficients
with the infrared amplitudes in this argument.

For a fixed family \(F\), compare \(\Theta_j^F\) first with
\(c_jX_{R,j}^F\), then with \(c_jX_{R,I}^F=u_j(R)Y_R^F\),
and finally with \(Y_R^F\). ICC2, ICC8, ICC9 and the Gaussian
first-moment bound of \(Y_R^F\) give
\[
 \begin{split}
 d_{\rm BL}(\mathcal L(\Theta_j^F),\mathcal L(Y_R^F))
      &\le C_F D_j(R),\\
 \boxed{\;
 d_{\rm BL}(\mathcal L(\Theta_j^F),\mathcal L(\Theta_k^F))
      \le C_F[D_j(R)+D_k(R)] .\;}
 \end{split}
 \tag{ICC11}
\]
Thus the same overlap pays both the projective normalization
and the normalized shape.

For completeness the finite-source analytic comparison with
\(Y_R\) is bounded by
\[
 C_{F,H}\left[
 h_j(R)+m(\rho(L_j/R))
 +\Omega_{F,H}(C_F\rho(L_j/R))\right],
 \quad
 \Omega_{F,H}(t)=t\,e^{C_{F,H}\sqrt{\log(e/t)}}.
 \tag{ICC12}
\]
The function is set to zero at zero and used at small arguments.
This follows from IHS13 for the infrared term and from the
Gaussian envelope and \(L^2\) coupling for the other terms.
All fixed source derivatives follow on a slightly larger
polydisc. For a degree-\(k\) moment, replace the last term by
\(C_{F,k}\rho(L_j/R)[\log(e/\rho(L_j/R))]^{k/2}\).

## 3. Compatibility graphs and a summable chain

For any pair \(j,k\), define its overlap cost
\[
 e(j,k)=\inf_R\{D_j(R)+D_k(R):
       R\text{ satisfies the smallness conditions for }j,k\}.
 \tag{ICC13}
\]
An empty infimum is infinity. Infima need not be attained:
ICC10--ICC11 pass to the infimum by choosing radii arbitrarily
close to it. The constants are common. This construction uses
the certified \(L_j,c_j,g_j\), not an unidentified limiting
amplitude.

Choose any graph on the certificate indices, giving edge
\((j,k)\) its cost \(e(j,k)\). Let \(d_{\mathcal G}\) be the
infimum of sums of edge costs along finite paths. Iterating
ICC10--ICC11 proves
\[
 \left|\log(c_j/c_k)\right|\le C d_{\mathcal G}(j,k),\qquad
 d_{\rm BL}(\mathcal L(\Theta_j^F),\mathcal L(\Theta_k^F))
          \le C_Fd_{\mathcal G}(j,k).
 \tag{ICC14}
\]
Paths may use intervening certificates; no comparison at
uncertified hardnesses is required.

A sufficient synchronization condition is
\[
 \lim_{J\to\infty}
       \sup_{j,k\ge J}d_{\mathcal G}(j,k)=0.
 \tag{ICC15}
\]
Then \(\log c_j\) is a Cauchy sequence, so \(c_j\to c_\infty\)
for some \(0<c_\infty<\infty\). ICC4 gives field-law tightness.
Every cylinder law is Cauchy by ICC14, so every field subsequential
limit has the same cylinder laws. The separating Schwartz tests
identify one random tempered distribution \(\Theta_\infty\).
Thus \(\Theta_j\Rightarrow\Theta_\infty\) in \(\mathcal S'\).
The common Gaussian envelopes give all mixed moments and entire
finite-source convergence. In particular
\(E\Theta_\infty(f_0)^2=1\).

One especially usable sufficient condition is a chain of
adjacent overlap radii \(R_j\), with
\[
 e_j:=D_j(R_j)+D_{j+1}(R_j),\qquad
 \boxed{\;\sum_{j\ge j_0} e_j<\infty.\;}
 \tag{ICC16}
\]
The finitely many initial terms are immaterial. Put
\(E_j=\sum_{n\ge j}e_n\). Then
\[
 \boxed{
 \left|\log(c_j/c_\infty)\right|\le CE_j,\qquad
 d_{\rm BL}(\mathcal L(\Theta_j^F),
                   \mathcal L(\Theta_\infty^F))\le C_FE_j.}
 \tag{ICC17}
\]
The entire-source error is at most
\(C_{F,H}\Omega_{F,H}(C_FE_j)\), and the degree-\(k\) mixed-moment
error is at most
\(C_{F,k}E_j[\log(e/E_j)]^{k/2}\), for small \(E_j\).

It is unnecessary to sum the worse entire-source conversion of
each separate edge. First sum the law costs to obtain ICC17;
then apply IHS13--IHS14 once to the total tail \(E_j\).
This retains the weaker hypothesis ICC16.

## 4. Ordered overlap chains also cover every real mesh

Assume now that \(L_j\uparrow\infty\), strictly after merging ties,
while \(g_j\uparrow\infty\), and that ICC16 holds.
The summands tend to zero. Positivity and monotonicity of \(\rho\)
imply \(L_{j+1}/R_j\to0\), and the hardening term gives
\(R_j/G_j^{1/s}\to0\). Therefore
\[
 \frac{L_{j+1}}{G_j^{1/s}}\to0.
\]
The already proved \(c_j\to c_\infty\in(0,\infty)\) converts this
to
\[
 \boxed{\quad L_{j+1}/g_j^{1/s}\to0.\quad}
 \tag{ICC18}
\]
IHS24 therefore pays all-real-radius coverage. For example,
\[
 T_j=\sqrt{L_{j+1}g_j^{1/s}},\qquad
 j(R)=j\quad\hbox{for }T_{j-1}\le R<T_j
 \tag{ICC19}
\]
is an increasing stepwise choice with
\(L_{j(R)}/R\to0\) and \(R^s/g_{j(R)}\to0\).

At a general good scale \(R\) using certificate \(j\), triangle
comparison through that certificate gives
\[
 \boxed{
 d_{\rm BL}\bigl(\mathcal L(c_\infty X_{R,I}^F),
                        \mathcal L(\Theta_\infty^F)\bigr)
 \le C_F\left[h_j(R)+\rho(L_j/R)+E_j\right].}
 \tag{ICC20}
\]
The amplitude-change term is \(O(E_j)\) by ICC17 and the common
source envelope. Thus along ICC19 the original Ising fields
converge in law on every real mesh to \(\Theta_\infty\).
Their common Hermite-space tightness identifies the full
\(\mathcal S'\) law, not merely the individual cylinders.

For a fixed complex source ball, the corresponding error is
\[
 C_{F,H}\left[
 h_j(R)+E_j+
 \Omega_{F,H}(C_F\rho(L_j/R))
 +\Omega_{F,H}(C_FE_j)\right].
 \tag{ICC21}
\]
For each degree \(k\), replace the two \(\Omega\) terms by
their IHS14 moment versions. Hence all mixed Schwartz moments
and all fixed entire-source derivatives converge as well.

This establishes a conditional full-field bridge from separate
infrared certificates. A common candidate and amplitude limit
are conclusions of the quantitative compatibility hypothesis.
The certificates themselves, and their summable overlap costs,
remain unproved for the actual family.

### 4.1 A checkable polynomial criterion

Suppose \(\rho(u)\le C u^\omega\), \(\omega>0\), at small \(u\).
For adjacent certificates put
\[
 \underline G_j=\min(G_j,G_{j+1}),\qquad
 \xi_j=\frac{L_{j+1}}{\underline G_j^{1/s}},\qquad
 \alpha=\frac{s\omega}{s+6\omega},\qquad
 \beta=\frac{s}{s+6\omega}.
 \tag{ICC22}
\]
For small \(\xi_j\), use
\[
 R_j=\underline G_j^{1/(s+6\omega)}
       L_{j+1}^{6\omega/(s+6\omega)}
       [\log(e/\xi_j)]^{6/(s+6\omega)}.
\]
Then \(L_{j+1}/R_j\to0\) and \(R_j^s/\underline G_j\to0\).
Direct substitution gives
\[
 \boxed{
 e_j\le C\xi_j^\alpha[\log(e/\xi_j)]^\beta.
 \quad\text{Thus}\quad
 \sum_j \xi_j^\alpha[\log(e/\xi_j)]^\beta<\infty
 \ \Longrightarrow\ \text{ICC16}.}
 \tag{ICC23}
\]
The logarithm is from the law-to-variance conversion.
The extra logarithmic factor in \(R_j\) balances that term
with the hardening cost.

For example, \(\xi_j\le Cj^{-p}\) with \(p\alpha>1\) suffices.
The effective hardness \(\underline G_j\) in this test must
retain the input amplitudes. Only after synchronization may it
be replaced, up to common constants, by \(\min(g_j,g_{j+1})\).

## 5. Why vanishing adjacent errors cannot replace compatibility

The following scalar construction satisfies a common normalized
infrared law, a uniform Gaussian envelope, a hardening estimate
of the same strength used above, and favorable adjacent onset
ratios. Nevertheless the amplitudes do not converge and the hard
law has no full limit.

Fix \(s>0,\omega>0\), and set
\[
 \delta_j=(j+2)^{-1},\qquad
 a_j=2+\tfrac14\sin(\log(j+2)),\qquad c_j=a_j^{-1}.
 \tag{ICC24}
\]
Thus \(a_j\) stays between \(7/4\) and \(9/4\), is not convergent,
and \(|a_{j+1}-a_j|\le C\delta_j\).
Take \(T_0=g_0=1\), and recursively choose
\[
 T_j=2\max\{g_{j-1}^{1/s},
                         \delta_j^{-1/\omega}T_{j-1}\},
 \qquad
 g_j=T_j^s\delta_j^{-6},\qquad
 L_{j+1}=\delta_j^{1/\omega}T_j.
 \tag{ICC25}
\]
The onsets increase, \(T_{j+1}\ge2g_j^{1/s}\), and, for \(j\ge2\),
\[
 T_{j-2}<L_j<T_{j-1},\qquad
 \frac{L_{j+1}}{g_j^{1/s}}
            =\delta_j^{\,1/\omega+6/s}\longrightarrow0.
 \tag{ICC26}
\]
Discard the first index if necessary to have all \(L_j\ge1\).

Let \(Z\) be standard Gaussian. For \(T_{k-1}\le R<T_k\),
define the hard variable \(H_R=a_kZ\). The \(j\)-th soft
variable is
\[
 S_{R,j}=
 \begin{cases}
 H_R,&R<T_{j-1},\\
 a_jZ,&R\ge T_{j-1}.
 \end{cases}
 \tag{ICC27}
\]
All comparisons below use this same Gaussian coupling.

If \(R\ge L_j\) but \(R<T_{j-1}\), ICC26 puts \(R\) in the
single band \(k=j-1\). Hence
\[
 d_{\rm BL}(\mathcal L(c_jS_{R,j}),N(0,1))
 \le C\delta_{j-1}
 \le C(L_j/R)^\omega.
\]
For \(R\ge T_{j-1}\), the left side is zero. Thus every model
has the same unit-variance infrared candidate, with the common
power modulus and its fixed amplitude \(c_j\).

For \(R<T_j\), \(S_{R,j}=H_R\) exactly. For
\(T_j\le R<T_{j+1}\), their \(L^2\) difference is at most
\(C\delta_j\), while
\((R^s/g_j)^{1/6}\ge\delta_j\). For \(R\ge T_{j+1}\),
the difference is uniformly bounded and
\(R\ge2g_j^{1/s}\). Therefore
\[
 \boxed{
 \|S_{R,j}-H_R\|_2
       \le C(R^s/g_j)^{1/6}
       \quad\text{for every }R\ge1.}
 \tag{ICC28}
\]
Multiplying by \(c_j\) preserves the comparison up to common
constants, and \(c_j^2g_j\asymp g_j\).
All laws have common Gaussian exponential envelopes.
Entire-source and moment comparisons follow directly from
their displayed Gaussian amplitudes.

The adjacent ratio in ICC26 tends to zero, so IHS's scale
coverage condition is satisfied. At \(R=T_j\), both adjacent
overlap errors tend to zero. But \(c_j\) and the hard laws
oscillate, since \(\sin(\log(j+2))\) has distinct subsequential
limits. There is no fixed positive amplitude making \(H_R\)
converge. The series of available adjacent costs is not
summable; its moment-normalization term is of order at most
\(\delta_j\log(1/\delta_j)\), consistent with this failure.

This is a family of scalar Gaussian laws, not a Gibbs family.
It disproves the abstract inference from favorable coverage,
vanishing adjacent comparisons and a common unit-bump law to
a convergent physical amplitude. Additional structure of the
actual Gibbs model could still pay the missing synchronization.

There is also a shape-only variant. Keep \(c_j=1\) and replace
\(a_jZ\) by
\[
 U_j=(Z_1,\ \cos\theta_j\,Z_1+\sin\theta_j\,Z_2),\qquad
 \theta_j=\pi/4+\tfrac1{10}\sin(\log(j+2)),
 \tag{ICC29}
\]
with independent standard Gaussians. Every candidate has unit
variance in its first coordinate, every vector has a common
Gaussian envelope, and
\(\|U_{j+1}-U_j\|_2\le C\delta_j\).
Use the same bands and the same definition ICC27 with \(U_j\).
All calculations proving the infrared and hardening bounds
remain valid. The covariance \(\cos\theta_j\) oscillates,
so the normalized candidates and hard laws have no limit.
This shows that fixing amplitudes alone does not replace
a compatibility condition for their shapes.

## 6. Research consequence and retained obligations

ICC16, or the more flexible graph condition ICC15 together with
a separate coverage criterion, gives a new sufficient interface.
It asks a hypothetical infrared construction for separate
unit-bump certificates and controlled overlaps. It does not ask
it to identify their common limiting law or to prove the
amplitude limit independently.

The overlap budgets are substantive additional information.
A sequence of vanishing costs can accumulate into a persistent
drift, as ICC24--ICC29 show. They must be summable along a chain,
have vanishing tail diameter in a comparison graph, or be
controlled by another genuine rigidity mechanism.

Even successful synchronization does not establish non-Gaussianity.
A uniform fourth-cumulant witness for one fixed source would pass
by the moment convergence, whereas a merely non-Gaussian
candidate at each index could tend to a Gaussian limit.
Euclidean invariance, the required off-diagonal regularity,
the normalized two-point function and full Möbius covariance
likewise require their own established inputs.

The original target remains open. No local prior approximation,
within-model IIC projection, or fixed-coupling ultraviolet
construction supplies ICC2 or ICC16.

## Sources and read scope

- [ENTRY.md](../ENTRY.md) was read in full.
- [IHS](infrared-hardening-selection.md), including its law-only
  Gaussian bootstrap, IHS13--IHS19 and the ordered selection
  theorem, was read for the exact interface used here.
  The reflected lower estimate and its tightness consequence
  are inherited without a fresh audit.
- [IO](infrared-overlap-criterion.md) was read in full. Its
  exact critical-state, fixed-power, all-real-mesh and
  ultraviolet/infrared distinctions are retained.
- [SW](susceptibility-adaptive-window.md), SW21 and SW27--SW30,
  and [HW](homogeneous-hardening-window.md), HW15--HW19:
  the minimum-susceptibility bootstrap, actual-quartic coupling,
  Gaussian source bounds and fixed Hilbert-space tightness.
  These unchanged arguments are adopted with the amplitude
  dependence explicitly retained in ICC6--ICC8.
- The overlap, graph, summability and counterexample arguments
  above are finite probability and real-variable derivations.
  They use no new external continuum existence theorem.

