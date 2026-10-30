# Divergent bare trace response and a bounded running thermal subtraction

Date: 2026-10-29 (America/Los_Angeles). Fourteenth exploration batch,
starting from main@72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete entry and fixed problem were read. These are author-level
exploratory derivations, not independently reviewed or formally certified
results. No literature-priority claim is made.

## 1. What the axial divergence changes

The all-pair comparison [AC] now proves that the positive axial
contact coefficient \(\Theta_L\) tends to infinity. The sign of the
actual axial current array then gives a stronger obstruction than
the previously isolated microscopic stress noise:

\[
\boxed{
\operatorname{Cov}\bigl(\mathcal T_a^0(\psi I),\Phi_a(f)^2\bigr)
\longrightarrow-\infty
}
\tag{TR1}
\]

at exact magnetic variance normalization, for a nonzero nonnegative
compact test \(f\) and a nonnegative compact smooth \(\psi\) equal
to one on its support. The same divergence holds for the response
to every fixed nonzero real source \(e^{t\Phi_a(f)}\), and for the
change in the trace mean under its normalized magnetic tilt.

Uniformly bounded finite block contacts and second lattice
differences of local even observables have bounded magnetic
responses. They cannot remove TR1. This is a response obstruction,
in addition to the earlier raw-noise obstruction; it is not a
negative answer to the spin-field conformal-limit proposition.

There is nevertheless a bounded **running thermal coefficient**
that cancels the complete local collar. With \(S_L^{\rm nn}\)
the symmetric nearest-neighbor contact mass, put

\[
\boxed{
\kappa_L=\Theta_L/S_L^{\rm nn},\qquad
0<c\le\kappa_L\le C<\infty
\quad\text{for all sufficiently large }L.
}
\tag{TR2}
\]

Adding \(\kappa_L\) times the centered nearest-neighbor energy
with the trace profile removes the leading collar at the explicit
QSC radius. Its finite-separation calibration can be used with the
same error, provided its own coefficient is retained in the
exterior response. This constructs a contact subtraction, not a
conserved stress or a proof of the remaining signed cancellation.

## 2. The sign of the exterior makes the bare response diverge

Retain the actual tensor and grids of [CW]. For a diagonal test,

\[
\mathcal T_a^0(\psi I)
 =\frac{\beta_c}{2}\sum_x\psi(ax)
       \sum_{i=1}^3(1-\sigma_{x-e_i}\sigma_{x+e_i}).
\tag{TR3}
\]

The covariance centers the large deterministic mean automatically.
Choose \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), \(f\ne0\),
and \(\psi\in C_c^\infty\), \(\psi\ge0\), with \(\psi=1\) on
\(\operatorname{supp}f\). Use the exact variance normalization

\[
b_a=\left[\mu\left(\sum_x f(ax)\sigma_x\right)^2\right]^{-1/2},
\qquad X_a=\Phi_a(f),\qquad \mu(X_a^2)=1.
\tag{TR4}
\]

This is the original variance normalization already admitted by
M0, not a change of the spin law or a proposed pure critical power.

Only axial pairs occur in the exterior current sum
\(\mathcal E_{a,L}(\psi I;f,f)\). Every such coefficient is
\(-\beta_c/2\), and every remaining factor is nonnegative:
the tests, the two Green weights, and the avoidance probability.
Consequently, for every mesh and collar,

\[
\mathcal E_{a,L}(\psi I;f,f)\le0,\qquad
B_a(\psi I;f,f)=6.
\tag{TR5}
\]

The finite free-volume identity gives this sign before exhaustion;
passing its spin covariance representation to the prescribed state
does not change it. The complete collar formula CT29/CT34 therefore
implies

\[
\operatorname{Cov}(\mathcal T_a^0(\psi I),X_a^2)
 \le -6\Theta_L+C\delta_a(L).
\tag{TR6}
\]

For each fixed \(L\), the error tends to zero. First take the
limit superior in \(a\downarrow0\), then send \(L\to\infty\)
using AC1. This proves TR1 without adopting a quantitative
growing-window rate. It is an upper bound tending to negative
infinity, so no finite subsequential limit of this mixed response
can survive.

When session 8's newly pinned GOP7 estimate is adopted as in
[QSC]'s fourteenth-batch continuation, one
can instead use its explicit schedule

\[
T_R=\log\log\log R,\qquad
L_R=\lfloor\epsilon_*T_R^{1/3}\rfloor,\qquad R=a^{-1},
\qquad
\operatorname{Cov}(\mathcal T_a^0(\psi I),X_a^2)
 \le-6\Theta_{L_R}+Ce^{-cT_R}.
\tag{TR7}
\]

The small fixed \(\epsilon_*>0\) satisfies the new QSC size
condition \((L_R+3)^3\le cT_R\). The earlier GWR11 adoption
also remains valid, with its smaller \(T_R^{1/6}\) radius
and \(e^{-c\sqrt{T_R}}\) error.
This gives a stated response bound in terms of the increasing
contact. It does not give an effective rate of its divergence.

More generally, TR1 holds under M0 whenever
\(\liminf_{a\downarrow0}C_a(f,f)>0\): replace \(6\) in TR5
by \(6C_a(f,f)\) and use the same fixed-\(L\) order of limits.
A nonzero spin limit with the target two-point normalization
would satisfy this condition for the chosen \(f\).

## 3. The complete real magnetic-source response also diverges

GKS gives, in finite volume, for every axial pair \(p,q\),

\[
\operatorname{Cov}(\sigma_p\sigma_q,X_a^{2n})\ge0,
\qquad n\ge1,
\tag{TR8}
\]

because all coefficients in \(X_a^{2n}\) are nonnegative.
Odd powers have zero covariance by global spin flip.
The original Gaussian magnetic envelope justifies the entire
series after exhaustion. Since TR3 has negative pair coefficients,
for every real \(t\ne0\),

\[
\boxed{
\operatorname{Cov}(\mathcal T_a^0(\psi I),e^{tX_a})
 \le\frac{t^2}{2}
       \operatorname{Cov}(\mathcal T_a^0(\psi I),X_a^2)
 \longrightarrow-\infty.
}
\tag{TR9}
\]

At normalization TR4, \(1\le\mu(e^{tX_a})\le e^{t^2/2}\).
Thus the normalized tilted mean has the same divergence:

\[
\frac{\mu[\mathcal T_a^0(\psi I)e^{tX_a}]}{\mu(e^{tX_a})}
       -\mu[\mathcal T_a^0(\psi I)]
\longrightarrow-\infty.
\tag{TR10}
\]

This conclusion uses no higher-contact matching theorem: GKS
turns the already divergent quadratic coefficient into a
one-sided entire real-source bound. No corresponding ordering
for arbitrary signed source profiles or complex source values
is asserted.

## 4. Fixed block contacts have bounded response

Here is the precise contact class excluded by TR1. Let \(B\)
be a fixed finite block and \(F\) a bounded spin-flip-even
observable supported there. Put

\[
K=F-\mu(F\mid\mathcal F_{B^c}),\qquad
\mathcal K_a(h)=\sum_u h(au)K_u.
\tag{TR11}
\]

The nearest-neighbor Markov property makes \(K\) a bounded local
even function on \(B\) and its exterior vertex boundary.
It has conditional mean zero given \(B^c\). Tests \(h\) may
range over fixed bounded Schwartz families.

For any fixed compact complex magnetic-source family
\(X_a(z)=\Phi_a(\sum_i z_if_i)\),

\[
\boxed{
|\mu[\mathcal K_a(h)e^{X_a(z)}]|\le C,
}
\tag{TR12}
\]

under M0, uniformly on that compact family. All fixed source
derivatives inherit the estimate.

To prove it, at a translated block write \(X=X_B+X_{B^c}\).
Conditional centering kills \(\mu[K_ue^{X_{B^c}}]\), leaving

\[
\mu[K_ue^X]
=\mu[K_uX_Be^{X_{B^c}}]
 +\mu[K_u(e^{X_B}-1-X_B)e^{X_{B^c}}].
\tag{TR13}
\]

Since \(B\) is fixed, \(|X_B|\le C|b_a|\). The second term is
at most \(C|b_a|^2\), using the original source envelope.
Each local record \(K_u\sigma_y\) in the first term is odd.
The standard finite-Walsh/physical-Wick odd insertion bound
gives, with constants depending on the fixed block,

\[
|\mu[K_u\sigma_y e^{X_{B^c}}]|
 \le C|b_a|\chi(R).
\tag{TR14}
\]

One way to see the required factor is to expand the local
record in odd spin monomials and use the original Wick
majorant. Every pairing has a line from an odd local set
to a source spin. Summing that line costs
\(C|b_a|\chi(R)\); extra such lines are harmless because
\(|b_a|\chi(R)\le CR^{-1/2}\) under M0 and the infrared bound.
The remaining external pairings sum to the usual Gaussian
exponential envelope. This also includes repeated labels.
The sum over \(y\in u+B\) in TR13 is finite, so the first
term is at most \(C|b_a|^2\chi(R)\).

Finally \(\sum_u|h(au)|\le CR^3\) and
\(b_a^2R^3\chi(R)\le C_M\) prove TR12. Complex uniformity
on enlarged compact sets gives every fixed derivative by
Cauchy's formula. No mixing estimate or growing support
bound was used.

The same conclusion holds for any fixed finite collection
of such contacts with bounded coefficients. It therefore
cannot cancel TR1 or TR9. This does not exclude contacts
with growing coefficients or growing blocks.

### Second lattice differences also have a paid response

Let \(F\) now be any fixed bounded local even record and
let \(v,w\in\mathbb Z^3\) be fixed. A typical second-difference
correction is

\[
\mathcal D_a(h)
 =\sum_u h(au)
      (\tau_v-I)(\tau_w-I)F_u.
\tag{TR15}
\]

Reindex both differences onto the smooth test. Its new coefficient
is \(O(a^2)\), with a fixed rapidly decaying envelope.
The original coefficientwise local-even source bound [EC]
then gives

\[
\boxed{
|\operatorname{Cov}(\mathcal D_a(h),e^{X_a(z)})|
 \le Cb_a^2R^3a^2\chi(R)^2
 \le C\frac{\chi(R)}{R^2}\le C.
}
\tag{TR16}
\]

This includes bounded finite combinations of the indicated
second differences. A first lattice difference has a different
budget and is not included. Nor is an arbitrary nonlocal scalar
improvement included without its own profile and coefficient bounds.

In particular, if a proposed correction has total fixed-contact
coefficient budget \(A_R\) and total fixed-second-difference
budget \(D_R\), boundedness of the corrected quadratic response
requires, along the QSC schedule,

\[
A_R+D_R\,\frac{\chi(R)}{R^2}
 \ge c\,\Theta_{L_R}-C.
\tag{TR17}
\]

The constants absorb the specified finite dictionary and test
seminorms. Thus uniformly bounded budgets in this class are
insufficient. An ordinary thermal energy counterterm is outside
this conditional-contact/difference class and is addressed next.

## 5. A bounded running nearest-neighbor thermal coefficient

Define the centered energy observable on its actual bond midpoints:

\[
\mathcal H_a(s)=\frac13\sum_{i=1}^3\sum_x
s\!\left(a(x+e_i/2)\right)
       [\sigma_x\sigma_{x+e_i}-G(e_i)].
\tag{TR18}
\]

Put
\[
S_L^{\rm nn}
 =\sum_{z\in K_{e_1}(L)}c_{e_1}(z),\qquad
K_d(L)=B_L\cup(d+B_L).
\tag{TR19}
\]

The common coefficient in the three directions follows from
cubic symmetry. Apply the complete CT collar argument to the
three additional displacements \(e_i\), with the factor \(1/3\).
They belong to the same fixed finite pair class; their residuals
have the same bounded odd-record and support budget as QSC3.
The symmetric source shifts cancel to first order just as in
CT27. Thus, with every overlap and profile error retained,

\[
\begin{split}
\operatorname{Cov}(\mathcal H_a(s),\Phi_a(f)\Phi_a(g))
 &=\mathcal E^{\rm H}_{a,L}(s;f,g)
       +S_L^{\rm nn}B_a^{\rm sc}(s;f,g)+O(\delta_a^{\rm H}(L)),\\
B_a^{\rm sc}(s;f,g)&=C_a(sf,g)+C_a(f,sg).
\end{split}
\tag{TR20}
\]

Here \(\mathcal E^{\rm H}\) is the same two-crossed-current
exterior sum as CT33, with nearest-neighbor displacements,
positive coefficients \(1/3\), and the same symmetric collars.
At fixed \(L\), \(\delta_a^{\rm H}(L)\to0\).
At \(L=L_R\), the newly adopted GOP7/QSC argument gives
\(\delta_a^{\rm H}(L_R)\le Ce^{-cT_R}\), after decreasing
\(\epsilon_*\) if necessary. No new growing-family hypothesis
is introduced.

Both \(S_L^{\rm nn}\) and \(\Theta_L\) are strictly positive
already at the endpoint collar and diverge. AC2 and AC14a
show that their ratio is bounded above and below for large \(L\).
For completeness, reflection about the pair midpoint gives

\[
\sum_{z\in B_L}c_d(z)
\le \sum_{z\in K_d(L)}c_d(z)
\le 2\sum_{z\in B_L}c_d(z).
\tag{TR21}
\]

Thus different symmetric collar shapes cause only this factor
two, and fixed core masses are negligible after summation.
This proves TR2 without a growth exponent or a limit of ratios.

For a general symmetric tensor test \(h\), define

\[
\mathcal T_{a,L}^{\rm cal}(h)
 =\mathcal T_a^0(h)+\kappa_L\mathcal H_a(\operatorname{tr}h),
\qquad
\mathcal E^{\rm cal}_{a,L}(h;f,g)
 =\mathcal E_{a,L}(h;f,g)
       +\kappa_L\mathcal E^{\rm H}_{a,L}
                                  (\operatorname{tr}h;f,g).
\tag{TR22}
\]

The leading collars cancel because
\(\kappa_L S_L^{\rm nn}=\Theta_L\). At the explicit radius,

\[
\boxed{
\operatorname{Cov}(\mathcal T_{a,L_R}^{\rm cal}(h),
                         \Phi_a(f)\Phi_a(g))
 =\mathcal E^{\rm cal}_{a,L_R}(h;f,g)
       +O(e^{-cT_R}).
}
\tag{TR23}
\]

This is a bounded-coefficient subtraction even though each
unsubtracted contact mass diverges. For a tracefree \(h\)
the counterterm is zero. For a positive scalar trace,
the two exterior terms have opposite signs. Their signed
sum is not bounded or identified by the collar cancellation.

The observable \(\mathcal T^{\rm cal}\) is defined under the
same original spin law; no extensive Gibbs tilt is performed.
No convergence of \(\kappa_L\), no conserved tensor property,
and no identification of a critical temperature direction
are asserted.

## 6. Finite-separation calibration, without an amplified error

Let \(y_R=\lceil R^{1/4}\rceil e_1\), as in QSC, and use
the same source-separated prescription for both pair shapes:

\[
\begin{split}
\widehat S^{\rm nn}_{L,y}
 &=\sum_{z\in K_{e_1}(L)}
 \frac{\operatorname{Cov}(\sigma_0\sigma_{e_1},
                              \sigma_z\sigma_y)}{G(y)},\\
\widehat\kappa_{L,y}
 &=\widehat\Theta_{L,y}/\widehat S^{\rm nn}_{L,y}.
\end{split}
\tag{TR24}
\]

The numerator is QSC10's axial quantity. The denominator
has the same uniform bounded-odd insertion estimate.
For large \(R\), with \(L=L_R\), it is positive and
comparable to \(S_L^{\rm nn}\). In particular,

\[
|\widehat\kappa_{L_R,y_R}-\kappa_{L_R}|S_{L_R}^{\rm nn}
 \le Ce^{-cT_R},\qquad
0<c\le\widehat\kappa_{L_R,y_R}\le C.
\tag{TR25}
\]

Define both sides of TR22 using \(\widehat\kappa\) in place
of \(\kappa\). Their common exterior coefficient must be kept
exactly the same. The remaining collar is
\((\widehat\kappa S_L^{\rm nn}-\Theta_L)B_a\), so TR25
and M0 prove TR23 with the same error.

This does not assert that replacing \(\kappa\) by
\(\widehat\kappa\) in the full raw tensor changes its whole
response by \(o(1)\). The elementary thermal response envelope
is only \(C\chi(R)\), and the slow calibration error cannot
silently be multiplied by it. The statement compares each
calibrated observable with its own exactly specified exterior
sum. The prescription is also not a finite simulation-volume
error bound.

## 7. The remaining Ward equation with this subtraction

For a compact smooth vector \(v\), keep the exact staggered
strain \(\mathcal S_a(v)\) and set

\[
\mathcal R_a^{\rm cal}(v)
 =\mathcal P_a^e(v)
   -\mathcal T_{a,L_R}^{\rm cal}(\mathcal S_a(v)).
\tag{TR26}
\]

Use CT38's original score identity, but insert the common
collar cancellation from TR23. This gives

\[
\begin{split}
\mu[\mathcal R_a^{\rm cal}(v)\Phi_a(f)\Phi_a(g)]
={}&-\mathcal E_{a,L_R}^{\rm cal}(\mathcal S_a(v);f,g)\\
 &-C_a(v\cdot\nabla f,g)-C_a(f,v\cdot\nabla g)\\
 &-C_a((\operatorname{div}v)f,g)
       -C_a(f,(\operatorname{div}v)g)
       +O(e^{-cT_R}+a^2).
\end{split}
\tag{TR27}
\]

The thermal profile in TR22/TR26 is the **exact**
\(\operatorname{tr}\mathcal S_a(v)\). It has not been
replaced by \(\operatorname{div}v\) inside a raw thermal
observable. Such a replacement has only the separate
bound \(C\chi(R)/R^2\), which need not vanish under M0
alone. The smooth divergence in the last line of TR27
comes from the already paid score action. The new
[plane spectral criterion](plane-spectral-response.md), PS2,
shows that zero endpoint atom is exactly the condition
that makes this separate profile-error budget vanish.
The sign of that atom remains unknown.

The same formula holds with the finite-separation
\(\widehat\kappa\), provided it is kept in both the
observable and the exterior term. For a cutoff of dilation,
a target homogeneous two-point limit and Ward vanishing
would require the calibrated exterior response to tend
to \(-2\Delta_\sigma C(f,g)\). This remains a signed
condition, not a consequence of positive contact comparison.

The forward results are the unconditional bare magnetic
response divergence TR1/TR9, the bounded-response obstruction
for the specified fixed contact class, and the bounded running
thermal collar subtraction with its full error. A continuum
stress, its conservation and trace identities, and the original
non-Gaussian conformal-limit proposition are still open.

## Inputs and provenance

- [AC], AC1--AC14b: all-pair contact comparison and axial
  divergence. That note explicitly adopts the primary
  Aizenman--Grimmett local surgery and supplies the summed
  three-state weight argument.
- [CT], CT29--CT38: complete collar/exterior decomposition,
  symmetric profile cancellation, overlap, and exact score
  contact. [CW] fixes the actual tensor coefficients and
  vertex/plaquette grids.
- [QSC], fourteenth-batch quantitative continuation: the stated
  adoption of session 8 GOP7 at
  fda7cbce9b472820753016f19dd642be9f3b9b9c, used only for the
  improved explicit schedule and its error. Its original-Ising
  bounded-record scope is retained. TR1 does not require it;
  the older QSC2--QSC11 estimates remain valid as well.
- [EC]: coefficientwise original local-even magnetic-source
  envelope, used for TR16. The contact bound TR12 is proved
  directly from conditional centering and the original
  finite-Walsh/physical-Wick envelope already used in [CD].
- [SN]: the previously established conditional microscopic
  noise/non-tightness result is distinct from the mixed
  magnetic-response divergence obtained here.

[AC]: axial-contact-response.md
[CT]: current-stress-local-transport.md
[CW]: two-source-current-stress.md
[QSC]: quantified-stress-collars.md
[EC]: even-core-thermal-envelope.md
[CD]: stress-vector-current-dipole.md
[SN]: conditional-stress-noise.md

## Fifteenth-batch continuation: coefficient selection and complete sources

[Thermal tangents](thermal-tangent-response.md), TT1--TT16, gives
the explicit endpoint \(\kappa_*=\beta_c\coth(2\beta_c)\) and
\(\kappa_L\le\kappa_*S_{L+1}^{\rm nn}/S_L^{\rm nn}\).
Finite-separation calibration selects radii within
\(O((\log M)^2)\) of the permitted cap, preserving the complete
collar error and giving \(\limsup\kappa_L\le\kappa_*\) along
that selection. This is not an upper bound at every radius or
a coefficient-limit theorem.

TT19--TT32 constructs a localized reference-variance tangent,
gives a determinant criterion for one coefficient to cancel
multiple two-source probes, and identifies the necessary
accuracy \(o(1/n_0)\), where the reference thermal response
\(n_0\) diverges. Its exact comparison with \(\kappa_L\) retains
the calibrated reference exterior.

[Complete-source collars](complete-source-stress-collars.md),
CS2 and CS15--CS21, now extends the scalar collar and its bounded
thermal subtraction to entire magnetic sources and every fixed
source derivative, using the same limiting or finite-separation
coefficient on both sides. CS29 records the resulting
single-tensor Ward formula. The signed exterior response remains
unestimated; neither the coefficient selection nor the full-source
collar identity proves Ward vanishing or a continuum stress.

## Sixteenth-batch continuation: complete-source global calibration

[Thermal source calibration](thermal-source-calibration.md),
TSC2--TSC18, proves the complete-source reference-scale envelope
\(|\operatorname{Cov}(N_R,e^{\Phi_a(H)})|\le B(M)n_0\)
for \(|H|\le Mf_0\), including every fixed complex-source
derivative. TSC19--TSC24 consequently extends the one-coefficient
raw determinant criterion and the accuracy \(o(1/n_0)\) to complete
sources when the reference variance response is among the probes.
The coefficient remains the actual midpoint calibration
\(\kappa_R^{\rm var}=a_0/n_0\).

TSC28--TSC29 combines this bound with the complete-source collars
to obtain the stable canonical exterior quotient
\(E^{\rm cal}(H)-E_0^{\rm cal}n_R(H)/n_0+O_M(\delta_R)\),
using the identical collar coefficient in its observable and
exterior. There is no \(\chi(R)/n_0\) loss. The signed quotient
is not shown to vanish, and neither coefficient convergence nor
an exterior Ward limit follows. Finite-separation contact precision
still needs its actual reference-response cost; no bound on
\(n_0/S_L^{\rm nn}\) is asserted.
