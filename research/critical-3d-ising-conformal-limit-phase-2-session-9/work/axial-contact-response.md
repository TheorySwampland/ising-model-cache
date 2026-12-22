# Every fixed pair has nonsummable magnetic contact mass

Date: 2026-10-29 (America/Los_Angeles). Fourteenth exploration batch,
from `main@72fac8dfd3ce22046613bbb7708529c565556f4f`.
The unit entry was reread in full. These are author-level exploratory
derivations, without independent review, formal certification, or a
claim of literature priority. The model throughout is the prescribed
critical free nearest-neighbor Ising state on `Z^3`.

## 1. Outcome

The axial question left open in [CG][CG] has a positive answer:

\[
\boxed{\quad
\sum_{z\in\mathbb Z^3}c_d(z)=\infty
\quad\text{for every fixed }d\ne0,
\qquad
\Theta_L=\frac{\beta_c}{2}
       \sum_{z\in B_L\cup(2e_1+B_L)}c_{2e_1}(z)
       \longrightarrow\infty.
\quad}
\tag{AC1}
\]

This includes both actual distance-two pair shapes. It uses the
already proved nearest-neighbor nonsummability CG1 and a published
local current-surgery assertion of Aizenman--Grimmett, at its precise
separately sourced, full-avoidance scope. The application below is a
finite-current comparison before either infinite-volume or remote-
source limits are taken.

More precisely, for every two fixed nonzero displacements `u,v`,
there are finite `K` and `C>=1` such that

\[
\boxed{\quad
C^{-1}c_u(z)\le c_v(z)\le Cc_u(z)
\qquad (z\notin B_K).
\quad}
\tag{AC2}
\]

No critical exponent, magnetic-field normalization, rooted-current
collision hypothesis, or near-diagonal continuum convergence is used
in AC1--AC2. The constants may depend on the two displacements;
this is not a uniform estimate for growing pair separation.

The conclusion changes the status of the scalar collar: its
coefficient is an unbounded positive running quantity. The complete
contact formula must retain its finite-mesh magnetic factor. A
fixed-strength, single-defect consequence is given in Section 6.
No exact asymptotic growth rate of `Theta_L` is claimed.

## 2. The adopted local input, and why it fits this observable

Let `beta=beta_c`, `G(x)=mu(sigma_0 sigma_x)`, and retain

\[
c_d(z)=\lambda_{\sigma_0\sigma_d\sigma_z}-G(d)
 =\lim_{|y|\to\infty}
 \frac{\operatorname{Cov}_\mu
      (\sigma_0\sigma_d,\sigma_z\sigma_y)}{G(y)}.
\tag{AC3}
\]

The limit and `0<=c_d(z)<=G(z)+G(z-d)` are CT4--CT7. The
nearest-neighbor total mass is infinite by CG1, whose inputs are
ordinary critical FK nonpercolation and the original FK IIC.

The new primary input is the local assertion in Section 4 of
[Aizenman--Grimmett][AG], printed p. 834, immediately before
equation (4.6). With a positive finite-range spanning backbone,
it supplies a fixed box in which two currents having respectively
one local source at `x` and at `x+u`, and disconnected roots in
their complete union, can be changed to local roots `x,x+v`
while preserving separation. The exterior currents are unchanged.
It uses deletion of local counts and insertion of counts one or
two on backbone edges. The assertion permits arbitrary exterior
sources and records; it is not stated only for currents ending
at one ghost. Equations (4.6)--(4.7) apply it to correlation
responses. The geometric assertion is adopted as published here;
its omitted geometric proof is not independently reconstructed.

For our use the backbone consists of the original nearest-neighbor
edges, all with count parameter `beta>0`. Choose the interaction
range in that assertion large enough to contain `u,v`. The target
pair need not be an interaction edge: only original nearest-neighbor
counts are modified. In particular the zero axial coupling in the
unperturbed model causes no division by a zero weight.

If `z,y` lie outside the surgery box, the separately labelled
source pairs `{0,z}` and `{u,y}` satisfy exactly the local source
condition. So do `{0,y}` and `{u,z}`. The assertion preserves the
full avoidance event in each case, while leaving every exterior
edge and each remote source unchanged. No common-ghost replacement,
change of exterior pairing, or convergence of a global avoidance
event is needed.

Session 6's [CF12][CF] brought this paper to our attention. Its
magnetization derivative inequality alone is not being applied to
AC3. The input used here is the stronger local assertion in the
primary source, followed by the finite calculation below.

## 3. Summed count weights have a finite local comparison

Work first on a finite free nearest-neighbor graph `H` containing
the surgery region and the four labelled sources. Its current
weight is

\[
w_H(n)=\prod_{e\in E(H)}\frac{\beta^{n_e}}{n_e!},
\qquad Z_H=\sum_{\partial n=\varnothing}w_H(n).
\tag{AC4}
\]

Let `F` be a fixed finite set of original edges containing every
edge the assertion can change, and let `m=|F|`. Increase the fixed
box `B_K` if necessary so it contains every endpoint of `F` and
both possible local roots. For one current on one edge, group all
counts into the three classes zero, positive even, and odd. Their
summed weights are

\[
q_0=1,\qquad q_{\rm e}=\cosh\beta-1,
\qquad q_{\rm o}=\sinh\beta,
\qquad
q_-:=\min(q_0,q_{\rm e},q_{\rm o})>0,
\quad q_+:=\max(q_0,q_{\rm e},q_{\rm o})<\infty.
\tag{AC5}
\]

Source parity and the complete support union depend only on these
classes. For each fixed exterior count record, an admissible local
pair has at most `3^(2m)` class patterns. Apply the adopted surgery
to the representatives `0,2,1` of a pattern, keeping the exterior
record fixed. Its output supplies an admissible target class
pattern, and hence the whole corresponding target count class.
The source constraints and avoidance event remain true throughout
that class.

Each input pattern has summed weight at most `q_+^(2m)` and every
target pattern has summed weight at least `q_-^(2m)`. Even if all
input patterns map to one target pattern, their total weight is
bounded by the factor

\[
C_F:=3^{2m}\left(\frac{q_+}{q_-}\right)^{2m}.
\tag{AC6}
\]

This is uniform in the exterior counts, their source locations and
the containing graph. Sum over exterior counts afterwards. In
particular, there is no assertion that deleting an arbitrary
integer count has only finitely many count preimages; it generally
does not. AC5--AC6 sum those preimages before taking the comparison.

Define the unnormalized crossed avoidance weight

\[
A_H(a,z;b,y):=
\sum_{\substack{\partial n_1=\{a\}\triangle\{z\}\\
                 \partial n_2=\{b\}\triangle\{y\}}}
 w_H(n_1)w_H(n_2)
 \mathbf1_{\{a\not\leftrightarrow b\text{ in }n_1+n_2\}}.
\tag{AC7}
\]

The symmetric differences retain the usual cancellation of repeated
source labels; in the application `z,y` are outside `B_K`.
AC6 gives, for either remote pairing,

\[
A_H(0,z;u,y)\le C_F A_H(0,z;v,y),
\qquad
A_H(0,y;u,z)\le C_F A_H(0,y;v,z).
\tag{AC8}
\]

The exact original switching formula CW19 is

\[
\operatorname{Cov}_{\mu_H}
 (\sigma_0\sigma_u,\sigma_z\sigma_y)
 =Z_H^{-2}\{A_H(0,z;u,y)+A_H(0,y;u,z)\}.
\tag{AC9}
\]

There are no additional source partition functions in AC8: the
crossed weights in AC7 are unnormalized. Both sides of AC9 have
the same `Z_H^2`. Therefore

\[
\boxed{\quad
\operatorname{Cov}_{\mu_H}
 (\sigma_0\sigma_u,\sigma_z\sigma_y)
 \le C_F\operatorname{Cov}_{\mu_H}
 (\sigma_0\sigma_v,\sigma_z\sigma_y),
\qquad z,y\notin B_K.
\quad}
\tag{AC10}
\]

This step retains both separately labelled remote-current pairings.
If the magnetic labels coincide, both covariances vanish and the
same inequality holds. Near-root magnetic collisions are excluded
only from AC10, and are paid as a fixed finite core below.

Exhaust finite free graphs first, with `u,v,z,y` fixed. Ordinary
spin correlations converge, so AC10 passes to the prescribed
infinite-volume state without taking a limit of the avoidance
events. Then fix `z` outside the core, divide by the original
`G(y)>0`, and let `|y|` tend to infinity in AC3. This proves
`c_u(z)<=C_F c_v(z)`. Repeat with `u,v` reversed and enlarge
`K,C` to obtain AC2.

## 4. Axial divergence and a comparison of its running mass

For the rest of this section choose `u=e_1`, `v=2e_1`, and a
common `K,C` in AC2. Let

\[
S_d(L)=\sum_{z\in B_L}c_d(z),\qquad
A_K=\sum_{z\in B_K}c_{e_1}(z)<\infty,
\qquad K_d(L)=B_L\cup(d+B_L).
\tag{AC11}
\]

For `L>=K`, positivity and AC2 imply

\[
S_{e_1}(L)\le A_K+C S_{2e_1}(L),
\qquad
\boxed{\quad
\Theta_L\ge\frac{\beta}{2C}
                    \{S_{e_1}(L)-A_K\}.
\quad}
\tag{AC12}
\]

Since `S_e1(L)->infinity` by CG1, this proves axial divergence.
The same argument with any fixed nonzero `v` proves every case of
AC1. In particular the face-diagonal mass also diverges; the
earlier axial-or-diagonal alternative is now resolved in both
directions.

The comparison is local enough to control every actual collar
increment. For `L_2>L_1>=K`, put
`D=K_(2e1)(L_2) minus K_(2e1)(L_1)`. This set is disjoint
from `B_K`, and

\[
\boxed{\quad
\frac{\beta}{2C}\sum_{z\in D}c_{e_1}(z)
\le \Theta_{L_2}-\Theta_{L_1}
\le \frac{\beta C}{2}\sum_{z\in D}c_{e_1}(z).
\quad}
\tag{AC13}
\]

These are the actual symmetric axial collars, including their
union convention. Equation AC13 compares their running to the
nearest-neighbor contact mass in precisely the same set of root
locations. It does not replace the collar by a continuum annulus.

The previously established non-effective sequence of radii in
CG14--CG17 now gives an axial lower-growth sequence. With
`p_FK=1-exp(-2 beta)` and its radii `r_k`,

\[
\boxed{\quad
\Theta_{r_k}\ge\frac{\beta}{2C}
                 \left\{\frac{k}{3p_{\rm FK}}-A_K\right\}
\quad\text{once }r_k\ge K.
\quad}
\tag{AC14}
\]

The radii are selected by original FK annulus noncrossing; no rate
for `r_k` is supplied by that argument. Thus AC14 gives neither
a power law nor a logarithmic law in an arbitrary physical radius.
The existing upper envelope remains
`Theta_L<=C chi(L+3)<=C(L+3)^2`. AC2 and AC13 do not select a
limiting ratio of contact masses.

Different pair shapes have different symmetric collars, but that
causes no comparison gap. The exact reflection identity
`c_d(d-z)=c_d(z)` from CT gives

\[
S_d(L)\le S_d^{\rm col}(L)
 :=\sum_{z\in K_d(L)}c_d(z)\le2S_d(L).
\tag{AC14a}
\]

Combine AC2 with AC14a and divide after the fixed core masses have
become negligible. For any two fixed nonzero `u,v`, a common
comparison constant `C` satisfies

\[
\frac1{2C}\le
\liminf_{L\to\infty}\frac{S_v^{\rm col}(L)}{S_u^{\rm col}(L)}
\le\limsup_{L\to\infty}
       \frac{S_v^{\rm col}(L)}{S_u^{\rm col}(L)}
\le2C.
\tag{AC14b}
\]

Thus the total absolute tensor contact mass `V_L` of CG27 is also
bounded above and below by positive constants times `Theta_L` for
large `L`. This is comparability of running coefficients, with no
assertion that their ratios converge.

## 5. Consequence for the complete stress collar

Retain the unchanged actual tensor pair array, midpoint grids and
magnetic normalizations of CT. Under its stated M0 budgets, its
complete collar formula is

\[
\mathcal C^{\rm col}_{a,L}(h;f,g)
   =-\Theta_L B_a(h;f,g)+O(\delta_a(L)),
\qquad
B_a(h;f,g)=C_a((\operatorname{tr}h)f,g)
                         +C_a(f,(\operatorname{tr}h)g).
\tag{AC15}
\]

Axial divergence in AC1 means that there is no finite limiting
bare scalar coefficient which can replace `Theta_L` when the
collar is removed. The opposite plaquette scalar coefficients
still cancel exactly; this cancellation does not remove the
positive axial coefficient. A tracefree test still has zero
leading scalar collar term.

For an explicit source-scale schedule, adopt precisely QSC2's
original-Ising bounded-odd estimate and its M0 assumptions. Then
with `R=a^(-1)`, `T_R=log log log R` and sufficiently small fixed
`kappa>0`,

\[
L(R)=\lfloor\kappa T_R^{1/6}\rfloor,
\qquad
\Theta_{L(R)}\longrightarrow\infty,
\qquad
\delta_a(L(R))\le Ce^{-c\sqrt{T_R}}.
\tag{AC16}
\]

Only the error and admissible radius are quantitative here; AC1
does not turn into an effective divergence rate in `R`. The finite
source-separation calibration QSC10--QSC11 at
`y_R=ceil(R^(1/4)) e_1` consequently also diverges, because its
absolute error tends to zero.

The complete exterior-plus-contact identity remains

\[
\operatorname{Cov}(\mathcal T_a^0(h),\Phi_a(f)\Phi_a(g))
 =\mathcal E_{a,L(R)}(h;f,g)
       -\Theta_{L(R)}B_a(h;f,g)+O(e^{-c\sqrt{T_R}}).
\tag{AC17}
\]

Thus the finite-mesh product in the compensated expression
`E_(a,L)-Theta_L B_a` is essential. Replacing `B_a` by a limiting
covariance requires a rate strong enough to pay the now known
divergent multiplier. Equation AC17 itself asserts no convergence
or boundedness of the complete raw stress response. A separate
signed Ward estimate and a choice of admissible compensated stress
remain necessary.

## 6. A fixed-strength single-defect contact is also nonsummable

The divergence is not restricted to an infinitesimal coupling
derivative. For fixed `d!=0` and finite real `s`, consider the
normalized original-law insertion

\[
\mu_s^{(d)}(F)
   :=\frac{\mu(F e^{s\sigma_0\sigma_d})}
                  {\mu(e^{s\sigma_0\sigma_d})}.
\tag{AC18}
\]

This is one specified finite local defect. No extensive tilt or
different critical bulk measure is introduced. Expanding its
two-valued exponential, and then using AC3 and the fixed-shift
ratio of `G`, gives the exact far-source amplitude

\[
\begin{split}
\mathscr A_{d,s}(z)
&:=\lim_{|y|\to\infty}
       \frac{\mu_s^{(d)}(\sigma_z\sigma_y)}{G(y)}\\
&=1+\frac{\tanh s}{1+\tanh s\,G(d)}c_d(z).
\end{split}
\tag{AC19}
\]

The denominator is strictly positive for every finite real `s`.
For `s!=0`, the multiplier has the sign of `s`, and AC1 proves

\[
\boxed{\quad
\sum_z|\mathscr A_{d,s}(z)-1|=\infty,
\qquad
\sum_{z\in B_L}[\mathscr A_{d,s}(z)-1]
   \longrightarrow
   \begin{cases}+\infty,&s>0,\\-\infty,&s<0.\end{cases}
\quad}
\tag{AC20}
\]

This is a signed fixed-strength statement with no perturbative
remainder. It concerns the sum over locations of the magnetic root
for one finite defect. It must not be read as a theorem about
simultaneously tilting all bonds in a growing collar: those
nonlinear many-defect interactions are absent from AC18--AC20.

## 7. Boundary of the result and sources

The obstruction in CG32 remains correct: a positive axial response
cannot be forced uniformly while keeping an arbitrary two-edge
outside wiring fixed. AC8 uses a different input. It is allowed to
modify all original current edges in one fixed box, preserves the
complete separated components, and compares full summed Ising
current weights. It neither changes only two FK edges nor assumes
finite energy conditional on a partner in a monotone coupling.

The proof also does not derive the estimate from the null-event
rooted collision equivalences RG1. It obtains a quantitative
finite-endpoint covariance comparison before any IIC avoidance
limit. No rooted collision probability is proved zero.

The precise new result is the all-pair contact comparison AC2,
its axial nonsummability consequence AC1, the actual collar
increment comparison AC13 and fixed-strength consequence AC20.
The original pure-power, non-Gaussian conformal-limit proposition
remains open.

- Michael Aizenman and Geoffrey Grimmett, *Strict monotonicity for
  critical points in percolation and ferromagnetic models*,
  Journal of Statistical Physics **63** (1991), 817--835,
  DOI [10.1007/BF01029985](https://doi.org/10.1007/BF01029985).
  The [primary PDF][AG], Section 4, printed pp. 833--834, was read
  directly. The exact adopted geometric assertion and the new
  summed-weight application are separated in Sections 2--3 above.
- [CG][CG], CG1 and CG14--CG17: original-model nearest-neighbor
  contact nonsummability and its selected-radius lower bound.
- [CW][CW], CW19: exact two crossed avoidance contributions with
  separate source labels. [CT][CT], CT4--CT7 and CT29--CT35:
  fixed-odd contact coefficients, positive envelopes and the
  complete collar/exterior formula.
- [QSC][QSC], QSC2 and QSC6--QSC11: the conditional adoption of
  session 8's original-Ising growing-window projection, with all
  collar cardinality, near-pair, profile and overlap costs retained.
- Session 6's [CF][CF], Section 3.1, was read as a pointer to the
  primary source. Its soft-model critical-shift conclusions are
  not inputs to this original-model argument.

[AG]: https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf
[CG]: current-contact-growth.md
[CT]: current-stress-local-transport.md
[CW]: two-source-current-stress.md
[QSC]: quantified-stress-collars.md
[CF]: https://github.com/TheorySwampland/ising-model-cache/blob/72fac8dfd3ce22046613bbb7708529c565556f4f/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/critical-curve-first-shift.md

## Fifteenth-batch continuation: a sharp bracket for the running ratio

[Thermal tangents](thermal-tangent-response.md), TT8--TT16,
adds the finite two-edge response inequality from session 6:
\[
c_{2e_1}(z)\le\coth(2\beta_c)
                 [c_{e_1}(z)+c_{e_1}(z-e_1)].
\]
It gives a sharp finite-system coefficient in the upper contact
comparison, logarithmically sparse overshoots of the corresponding
ratio bracket, and a finite-separation rule selecting large
collars with \(\limsup\kappa_L\le\beta_c\coth(2\beta_c)\).
AC's nonsummability and lack of a proved ratio limit are unchanged.

TT20 uses AC10 with explicitly paid near-source terms to compare
global axial and nearest-neighbor variance responses. TT25--TT32
then supplies the localized variance tangent and the determinant
criterion for a common thermal coefficient, retaining the exterior.
[Complete-source collars](complete-source-stress-collars.md),
CS2/CS15--CS21/CS29, carries the same scalar contact through
entire magnetic sources and their fixed derivatives into the
single-tensor Ward equation. It does not make the signed exterior
vanish or identify a critical-curve tangent.
