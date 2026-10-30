# Complete magnetic sources and the local stress contact

Date: 2026-10-29 (America/Los_Angeles). Fifteenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
The complete entry, fixed problem and repository guide were read.
These are author-level exploratory derivations, without independent
review, formal certification or a literature-priority claim.

## 1. Result and the remaining exterior

The two-source collar formula [CT] extends to a **complete magnetic
exponential**, uniformly on every fixed finite-dimensional complex
source compact and with every fixed source derivative. Write
\(M_a(H)=\mu e^{\Phi_a(H)}\), and define the source-amplitude response

\[
\mathscr A_a(s;H)
 :=\left.\frac{d}{du}M_a(H+usH)\right|_{u=0}
 =\mu[\Phi_a(sH)e^{\Phi_a(H)}].
\tag{CS1}
\]

For the actual axial/plaquette tensor, the result is

\[
\boxed{
\operatorname{Cov}(\mathcal T_a^0(h),e^{\Phi_a(H)})
 =\mathscr E_{a,L}(h;H)
       -\Theta_L\mathscr A_a(\operatorname{tr}h;H)
       +O(\Delta_a(L)).
}
\tag{CS2}
\]

Here the exterior \(\mathscr E\) is defined exactly in CS5 by deleting
the magnetic source inside each tensor pair's own collar. Its
two-source derivative is the original two-current exterior CT33.
The proof of CS2 uses an exact exponential identity and the same
bounded odd records as CT. It needs no new many-current
connectivity assertion.

The error tends to zero at each fixed collar. Under QSC's pinned
GOP7 adoption, the explicit choice
\[
T_R=\log\log\log R,\qquad
L_R=\lfloor\epsilon_*T_R^{1/3}\rfloor,\qquad R=a^{-1},
\]
with sufficiently small fixed \(\epsilon_*>0\), gives
\(\Delta_a(L_R)\le Ce^{-cT_R}\).
Thus the bounded running nearest-neighbor energy subtraction from
[TR] cancels the collar **for the entire magnetic source**, including
all fixed mixed moments. The signed exterior is still present.

There are two further consequences. The scalar contact disappears
from the response of a source normalized by its own reference
variance, when the trace profile is constant on all the compact
source supports. Also the inherited complete translation-score
identity now gives an explicit calibrated Ward equation with every
magnetic source order. Neither statement proves that this remaining
equation vanishes or constructs a continuum stress tensor.

## 2. Exact source deletion around each pair

Work throughout in the prescribed critical infinite-volume free
nearest-neighbor hard-spin Ising state \(\mu\). Use the unchanged
magnetic normalization and M0 consequences:

\[
\Phi_a(H)=b_a\sum_xH(ax)\sigma_x,\qquad
b_a^2R^3\chi(R)\le C_M,\qquad
cR^{4/3}\le\chi(R)\le CR^2.
\tag{CS3}
\]

Let \(H=H_z=\sum_{j=1}^m z_jf_j\), for fixed Schwartz functions
\(f_j\), with \(z\) in a fixed complex compact. Tensor tests are
fixed smooth compact functions, or fixed Schwartz functions.
Bounded families in the indicated seminorms are allowed.
Absolute-source Gaussian moment bounds imply, uniformly on such
compacts,
\(\mu|e^{\Phi_a(H)}|^2\le C\) and
\(|\mathscr A_a(s;H)|\le C\) for the fixed profiles used below.

Retain the actual pair representation
\[
\mathcal T_a^0(h)=\text{deterministic term}
 +\sum_tq_t\sum_rh_t(a(r+d_t/2))\sigma_r\sigma_{r+d_t}.
\]

| Pair family | \(d_t\) | \(q_t\) | \(h_t\) |
| --- | --- | --- | --- |
| Axial \(i\) | \(2e_i\) | \(-\beta_c/2\) | \(h_{ii}\) |
| First plaquette \(i<j\) | \(e_i-e_j\) | \(+\beta_c\) | \(h_{ij}\) |
| Second plaquette \(i<j\) | \(e_i+e_j\) | \(-\beta_c\) | \(h_{ij}\) |

Offdiagonal contraction has already been counted twice in this
array. Both plaquette rows have the same physical midpoint coset.
Put

\[
\begin{split}
F_{r,d}&=\sigma_r\sigma_{r+d}-G(d),\\
K_d(L)&=B_L\cup(d+B_L),\\
U_{r,d,L}(H)&=b_a\sum_{z\in K_d(L)}H(a(r+z))\sigma_{r+z},\\
X^{\rm out}_{r,d,L}(H)&=\Phi_a(H)-U_{r,d,L}(H).
\end{split}
\tag{CS4}
\]

The complete exterior is the concrete spin-source functional

\[
\boxed{
\mathscr E_{a,L}(h;H)
 =\sum_tq_t\sum_r h_t(a(r+d_t/2))
       \mu[F_{r,d_t}e^{X^{\rm out}_{r,d_t,L}(H)}].
}
\tag{CS5}
\]

At fixed mesh the sums are absolutely defined for these profiles:
the spins are bounded and the sampled Schwartz weights are
summable. One may first use finite free boxes and finitely
supported magnetic sources, then exhaust and remove the source
cutoff. The same original-state Gaussian envelope pays the
source limit. No exterior Gibbs measure is introduced; the
source is masked inside an expectation under \(\mu\).

Differentiating CS5 at \(H=uf+vg\), at \(u=v=0\), gives
\[
\partial_u\partial_v\mathscr E_{a,L}(h;uf+vg)|_0
 =\sum_tq_t\sum_r h_t(a(r+d_t/2))
       \mu[F_{r,d_t}\Phi_a(f{\bf1}_{K^c})
                           \Phi_a(g{\bf1}_{K^c})]
 =\mathcal E_{a,L}(h;f,g),
\tag{CS6}
\]
where each \(K^c\) is the complement of that same translated
pair collar. The last equality is precisely the original
finite-volume two-current switching identity already used in CW/CT.

## 3. An exact exponential identity retains every collision

For any complex \(X,U\),
\[
e^X-e^{X-U}
 =Ue^X-U^2\int_0^1(1-s)e^{X-sU}\,ds.
\tag{CS7}
\]
There is no asymptotic expansion in the number of source factors.
For each pair multiply CS7 by \(F_{r,d}\), take expectation, and
sum against its midpoint profile. The first term is

\[
b_a\sum_rh(a(r+d/2))
    \sum_{z\in K_d(L)}H(a(r+z))
       \mu[\tau_r O_{d,z}e^{\Phi_a(H)}],
\qquad
O_{d,z}=(\sigma_0\sigma_d-G(d))\sigma_z.
\tag{CS8}
\]

All repeated sites are reduced by \(\sigma_x^2=1\).
In particular, CS8 uses exactly CT5's three-spin records.
No product of two local source values has been discarded:
the complete correction is the second term of CS7.

Its uniform bound is elementary. The interpolation source
\(X-sU\), \(0\le s\le1\), has absolute coefficients bounded by
the same positive envelope as \(X\), since it only attenuates
the source in the collar. Hence
\(\mu|e^{X-sU}|\le C\), independently of the pair location.
Also \(|F_{r,d}|\le2\) and
\[
|U_{r,d,L}(H)|\le
 |b_a||K_d(L)|\sup_{z\in K_d(L)}|H(a(r+z))|.
\]
For \(a(L+3)\le1\), summing the profile and using M0 gives

\[
\left|
\sum_r h(a(r+d/2))
\mu\!\left[F_{r,d}U_{r,d,L}^2
              \int_0^1(1-s)e^{X-sU_{r,d,L}}ds\right]\right|
\le C b_a^2R^3(L+1)^6
\le C\frac{(L+1)^6}{\chi(R)}.
\tag{CS9}
\]

For Schwartz \(h\), the translated local supremum of \(H\)
and the sampled absolute profile have the same uniform
summability bound. No condition on the deterministic size of
\(U\) is needed for CS9. In particular this is not an assertion
that a finite Taylor polynomial approximates a large source.

At quadratic source order CS7 reproduces CT15's negative
double-collar overlap. The simple all-source bound CS9 is
weaker than CT16's sharper two-source bound
\(\chi(L+3)^2/\chi(R)\). This difference in radius budgets
is retained below.

## 4. The same odd records pay complete-source matching

Write
\[
c_d(z)=\lambda_{O_{d,z}},\qquad
\widehat O_{d,z}
 =\tau_{-z}O_{d,z}-c_d(z)\sigma_0.
\]
As in CT17, the residuals are odd, have zero matching
coefficient, are supported on \(B_{L+2}\), and have sup
norm at most four. Reindex CS8 at \(y=r+z\), so that
the comparison spin lies at the magnetic source location:

\[
\begin{split}
\text{CS8}
={}&\sum_{z\in K_d(L)}c_d(z)
  \mu[\Phi_a(h(\,\cdot+a(d/2-z))H)e^{\Phi_a(H)}]\\
&+\sum_{z\in K_d(L)}
 \mu[\Psi_a(\widehat O_{d,z},
             h(\,\cdot+a(d/2-z))H)e^{\Phi_a(H)}],
\end{split}
\tag{CS10}
\]
where \(\Psi_a(O,f)=b_a\sum_yf(ay)\tau_yO\).

Use CT18's residual modulus \(\varepsilon_L(N)\).
When treating the NN thermal field as well, enlarge its finite
pair list by \(e_1,e_2,e_3\). This does not alter any of the
support or sup-norm bounds, and fixed-record matching still
pays each finite-\(L\) modulus. CT21's near/far calculation gives

\[
\|\Psi_a(\widehat O_{d,z},
             h(\,\cdot+a(d/2-z))H)\|_2^2
\le C\left[
\varepsilon_L(N)+\frac{(N+1)^3}{\chi(R)}\right].
\tag{CS11}
\]

The test family here is bounded in the needed Schwartz
seminorms while \(a(L+3)\le1\), uniformly in the collar
location and the fixed source compact. Cauchy--Schwarz
with \(e^{\Phi_a(H)}\), followed by the actual collar
cardinality, bounds the second line of CS10 by

\[
\mathfrak m_a(L)
 =C(L+1)^3\inf_{N\ge1}
   \left[\varepsilon_L(N)+\frac{(N+1)^3}{\chi(R)}\right]^{1/2}.
\tag{CS12}
\]

This is the same matching budget as CT22. It has not acquired
an enhanced factor \(R\), and no common influence array for
an aggregate growing record has been assumed.

## 5. Symmetry leaves a scalar contact at every source order

The positive contact satisfies
\[
0\le c_d(z)\le G(z)+G(z-d),\qquad
c_d(d-z)=c_d(z).
\]
Define \(S_d(L)=\sum_{K_d(L)}c_d(z)\).
The symmetric profile average in the first line of CS10
has its first Taylor coefficient canceled exactly:

\[
\left[\sum_{z\in K_d(L)}c_d(z)h(x+a(d/2-z))
        -S_d(L)h(x)\right]H(x)
 =O_{\mathcal S}\!\left(a^2(L+3)^2\chi(L+3)\right).
\tag{CS13}
\]

The source-amplitude bound in CS1 pays this error when
paired with the complete exponential. Cubic symmetry
identifies \(S_{2e_i}(L)\) in all directions and equates
the two diagonal-pair masses. Thus the actual signed
array reduces to

\[
\sum_tq_tS_{d_t}(L)h_t
 =-\Theta_L\operatorname{tr}h,\qquad
\Theta_L=\frac{\beta_c}{2}S_{2e_1}(L).
\tag{CS14}
\]

Combining CS7--CS14 proves CS2 with the complete error

\[
\boxed{
\Delta_a(L)\le C\left[
(L+1)^3\inf_{N\ge1}
 \left(\varepsilon_L(N)+\frac{(N+1)^3}{\chi(R)}\right)^{1/2}
 +a^2(L+3)^2\chi(L+3)
 +\frac{(L+1)^6}{\chi(R)}
\right].
}
\tag{CS15}
\]

For each fixed \(L\), this tends to zero. Without a
quantitative endpoint theorem a slow diagonal can be chosen
with \(L(R)\to\infty\) and \(L(R)\le R^\gamma\), for any
fixed \(0<\gamma<2/9\), paying the actual matching modulus
before increasing \(L\). The \(2/9\) bound here belongs to
the simple complete-source overlap estimate CS9; the sharper
two-source \(1/3\) budget in CT is not asserted at this stage.

Under the stated adoption of session 8 GOP7 in QSC12--QSC20,
take \(N=\lfloor R^{1/4}\rfloor\). Then

\[
\boxed{\begin{split}
\Delta_a(L)\le C\big[&
(L+1)^3e^{C(L+3)^3-cT_R}
 +(L+1)^3R^{-7/24}\\
&+R^{-2}(L+3)^4+R^{-4/3}(L+1)^6\big],
\qquad T_R=\log\log\log R .
\end{split}}
\tag{CS16}
\]

For \(L_R=\lfloor\epsilon_*T_R^{1/3}\rfloor\), with
sufficiently small fixed \(\epsilon_*\), this proves

\[
\boxed{\Delta_a(L_R)\le Ce^{-cT_R}.}
\tag{CS17}
\]

The full source functions in CS2 are entire in the finitely
many variables \(z_j\). Apply the uniform error on a slightly
larger compact and then Cauchy's formula. Every fixed
derivative of the error has the same mesh rate. In particular,
for \(H=\sum_{j=1}^n z_jf_j\), the collar contribution to
the \(n\)-source moment is

\[
-\Theta_L\sum_{j=1}^n
 \mu\!\left[\Phi_a((\operatorname{tr}h)f_j)
                  \prod_{i\ne j}\Phi_a(f_i)\right]
       +O_{n,f,h}(\Delta_a(L)).
\tag{CS18}
\]

No separation or noncoincidence of the supports is imposed.
The exact exponential identity already retains all their
collisions. This is a fixed-order statement at every \(n\),
not a tensor-source exponential or a simultaneous
growing-\(n\) limit.

## 6. Complete-source thermal subtraction and calibration

Use TR18's centered NN energy on its actual midpoints,
\[
\mathcal H_a(s)=\frac13\sum_{i,x}
 s(a(x+e_i/2))[\sigma_x\sigma_{x+e_i}-G(e_i)],
\qquad
S_L^{\rm nn}=\sum_{K_{e_1}(L)}c_{e_1}(z).
\]
Define \(\mathscr E^{\rm H}_{a,L}(s;H)\) by CS5 with
these three pair displacements and coefficients \(1/3\).
Exactly the preceding proof gives

\[
\operatorname{Cov}(\mathcal H_a(s),e^{\Phi_a(H)})
 =\mathscr E^{\rm H}_{a,L}(s;H)
       +S_L^{\rm nn}\mathscr A_a(s;H)
       +O(\Delta_a(L)).
\tag{CS19}
\]

AC's comparison and TR2 give
\(\kappa_L=\Theta_L/S_L^{\rm nn}\in[c,C]\) for large
\(L\), although both masses diverge. Set

\[
\begin{split}
\mathcal T_{a,L}^{\rm cal}(h)
 &=\mathcal T_a^0(h)+\kappa_L\mathcal H_a(\operatorname{tr}h),\\
\mathscr E_{a,L}^{\rm cal}(h;H)
 &=\mathscr E_{a,L}(h;H)
     +\kappa_L\mathscr E^{\rm H}_{a,L}
                             (\operatorname{tr}h;H).
\end{split}
\tag{CS20}
\]

The same source-independent coefficient cancels the
contact for every \(H\). At the explicit radius,

\[
\boxed{
\operatorname{Cov}(\mathcal T_{a,L_R}^{\rm cal}(h),
                                      e^{\Phi_a(H)})
 =\mathscr E_{a,L_R}^{\rm cal}(h;H)+O(e^{-cT_R}).
}
\tag{CS21}
\]

Every fixed magnetic derivative is included. QSC18--QSC19
also allow the finite-source-separation coefficient
\(\widehat\kappa_{L_R,y_R}\), \(y_R=\lceil R^{1/4}\rceil e_1\).
Indeed its remaining collar is exactly
\[
(\widehat\kappa S_L^{\rm nn}-\Theta_L)
                       \mathscr A_a(\operatorname{tr}h;H),
\]
which is paid on every source compact. The **same coefficient**
must occur on both sides of CS20.

No statement that the full raw response changes by \(o(1)\)
under \(\kappa\mapsto\widehat\kappa\) is inferred. The elementary
thermal response envelope is only \(C\chi(R)\); an absolute
calibration error is not multiplied away. Likewise, convergence
of \(\kappa_L\) without a suitable rate would not justify
replacement by a fixed limiting coefficient in a raw response.

The adaptive collar from the [thermal tangent note](thermal-tangent-response.md),
TT13--TT16, can replace \(L_R\) here. It stays below the same
GOP7 cap, tends to infinity, and retains CS16's error. Its
selected coefficients additionally satisfy
\(\limsup\kappa_{\widehat L_R}\le
\beta_c\coth(2\beta_c)\), including their declared
finite-separation calibration. This sharp upper bracket
does not change the raw-response precision requirement.

There is also a complete-source shell identity. If two collars
have paid errors, CS2 gives

\[
\mathscr E_{a,L_2}(h;H)-\mathscr E_{a,L_1}(h;H)
 =(\Theta_{L_2}-\Theta_{L_1})
      \mathscr A_a(\operatorname{tr}h;H)
       +O(\Delta_a(L_1)+\Delta_a(L_2)).
\tag{CS22}
\]

Thus the exterior minus its specified contact is
asymptotically collar independent. The calibrated exteriors
at two different \(\kappa_L\)'s instead differ by the
corresponding raw thermal response, up to these errors.
CS22 does not make that change small.

## 7. A single reference normalization removes a constant trace contact

This section uses compact magnetic tests \(f_0,f_1,\ldots,f_m\),
with \(f_0\ge0\) nonzero, and exact reference variance
\(X_0=\Phi_a(f_0)\), \(\mu X_0^2=1\). Choose a smooth compact
\(\psi\) equal to one on all their supports and put \(h=\psi I\).
For a real bounded even observable \(F\) at this fixed mesh,
define its own-reference-variance shape response

\[
\mathscr Q_a(F;H)
 :=\operatorname{Cov}(F,e^{\Phi_a(H)})
 -\frac12\operatorname{Cov}(F,X_0^2)\,
                         \mathscr A_a(1;H).
\tag{CS23}
\]

This is an exact derivative. Under
\(\mu_t=e^{tF}\mu/\mu e^{tF}\), let
\(W_a(t)=\mu_t(X_0^2)\) and normalize every magnetic source
by \(W_a(t)^{-1/2}\). Differentiation at zero gives CS23.
No interval of critical tilted states is asserted.

For the chosen trace profile,
\(\mathscr A_a(\operatorname{tr}h;H)=3\mathscr A_a(1;H)\).
Let
\[
\mathscr E^{(2)}_{a,L}(h;f_0)
 :=\left.\frac{d^2}{ds^2}
             \mathscr E_{a,L}(h;sf_0)\right|_{s=0}.
\]
Its associated contact is \(-6\Theta_L\).
Substituting CS2 and its second derivative into CS23
cancels this coefficient exactly:

\[
\boxed{\begin{split}
\mathscr Q_a(\mathcal T_a^0(\psi I);H)
={}&\mathscr E_{a,L}(\psi I;H)\\
&-\frac12\mathscr E^{(2)}_{a,L}(\psi I;f_0)
                        \mathscr A_a(1;H)
 +O(\Delta_a(L)).
\end{split}}
\tag{CS24}
\]

This identifies where the divergent bare response sits
relative to a common magnetic amplitude. It does not bound
the remaining normalized exterior. A general nonconstant
trace profile leaves a spatially varying source-amplitude
term, which one global reference normalization cannot remove.
For Schwartz sources of unbounded support the condition
\(\psi=1\) on their supports is unavailable with compact
\(\psi\); CS24 is not extended by dropping that condition.

The amplitude response in CS24 remains at the same finite
mesh as its possibly unbounded reference exterior. Replacing
it by an unpriced limiting response would multiply an
unknown error by that exterior and is not justified.

The same cancellation applies separately to the NN thermal
response, whose constant-profile contact has the opposite
sign. This is compatible with a variance-based coefficient
selection, but supplies neither its convergence nor
multi-probe compatibility.

## 8. Source and thermal counterterms form an explicit affine choice

For a bounded coefficient \(k_L\), allow also a scalar
source-amplitude derivative with coefficient \(\rho_L\):
\[
\mathscr V_{a,L}^{k,\rho}(h;H)
 :=\operatorname{Cov}(
        \mathcal T_a^0(h)+k_L\mathcal H_a(\operatorname{tr}h),
                                         e^{\Phi_a(H)})
       +\rho_L\mathscr A_a(\operatorname{tr}h;H).
\tag{CS25}
\]
Equations CS2 and CS19 give its complete collar coefficient
\[
-\Theta_L+k_LS_L^{\rm nn}+\rho_L.
\]
It vanishes whenever

\[
\boxed{\rho_L=\Theta_L-k_LS_L^{\rm nn}.}
\tag{CS26}
\]

The choice \(k_L=\kappa_L,\rho_L=0\) is CS21.
The choice \(k_L=0,\rho_L=\Theta_L\) moves the contact
entirely to a specified source-amplitude derivative.
The latter is not a bounded spin-observable contact of the
class ruled out in TR12--TR17.

At fixed mesh this response can be realized as the derivative
at \(t=0\) of the finite expression
\[
\frac{\mu\exp\{t[\mathcal T_a^0(h)+k_L\mathcal H_a(\operatorname{tr}h)]
              +\Phi_a(e^{t\rho_L\operatorname{tr}h}H)\}}
     {\mu\exp\{t[\mathcal T_a^0(h)+k_L\mathcal H_a(\operatorname{tr}h)]\}} .
\tag{CS27}
\]
For the fixed summable profiles these are bounded-observable
tilts at each mesh, and differentiation is legitimate.
When \(\rho_L\) diverges, no uniform finite-strength
neighborhood or limiting source transformation is claimed.
CS26 is a local response choice, not a critical curve,
a Weyl symmetry, or a conserved tensor construction.

## 9. The complete calibrated Ward equation

Let \(v\) be a fixed compact smooth vector field. Use the
actual edge score and staggered strain from the
[translation contact note][TT]. Its inherited complete
source identity is
\[
\mu[\mathcal P_a^{\rm e}(v)e^{\Phi_a(H)}]
 =-\mu[\Phi_a(\operatorname{div}(vH))e^{\Phi_a(H)}]
       +O(a^2),
\tag{CS28}
\]
with every fixed source derivative.

Keep the thermal profile exactly
\(\operatorname{tr}\mathcal S_a(v)\), and define
\[
\mathcal R_{a,L_R}^{\rm cal}(v)
 =\mathcal P_a^{\rm e}(v)
       -\mathcal T_{a,L_R}^{\rm cal}(\mathcal S_a(v)).
\]
Its mean is zero. For the bare tensor this follows from
translation invariance and exact staggered summation by
parts; the added thermal field is centered. Thus CS21
and CS28 give

\[
\boxed{\begin{split}
\mu[\mathcal R_{a,L_R}^{\rm cal}(v)e^{\Phi_a(H)}]
={}&-\mathscr E_{a,L_R}^{\rm cal}
                         (\mathcal S_a(v);H)\\
&-\mu[\Phi_a(\operatorname{div}(vH))e^{\Phi_a(H)}]
       +O(e^{-cT_R}+a^2).
\end{split}}
\tag{CS29}
\]

This is the single-tensor, complete-magnetic-source
extension of TR27. It includes all fixed overlapping
mixed source moments. The exact staggered trace remains
inside the raw thermal observable and its exterior;
the smooth divergence on the second line comes from
the separately paid score action.

If the target homogeneous spin moments were available
and the residual vanished, a dilation cutoff equal to
\(v(x)=x\) on compact source supports would require
\[
\mathscr E_{a,L_R}^{\rm cal}(\mathcal S_a(v);H)
 \longrightarrow-\Delta_\sigma\,
                       \mathscr A(1;H)
\tag{CS30}
\]
in the corresponding limiting source sense. At order
\(n\) this reads \(-n\Delta_\sigma\) times the limiting
moment, recovering the earlier two-point factor.
This is a necessary amplitude condition under those
additional hypotheses, not a deduction of scaling
covariance or of a limiting \(\Delta_\sigma\).

The forward result is the complete local contact
extraction and its quantitative subtraction. The signed
exterior in CS29, convergence of the tensor insertion,
virial control and the original full conformal-limit
proposition remain open.

## Inputs and provenance

- [CT], CT5--CT30: the same local contact density,
  zero-amplitude odd residuals, their near/far \(L^2\)
  estimate, actual grids and symmetric profile cancellation.
  CS7--CS18 extend that two-source calculation to a complete
  exponential, with its different explicit overlap budget.
- [QSC], QSC12--QSC20: the adoption of session 8 GOP7
  at fda7cbce9b472820753016f19dd642be9f3b9b9c, used for
  the stated growing radius and endpoint calibration.
  No whole-field common-influence premise is added.
- [AC] and [TR]: all-pair contact comparison, divergence,
  bounded running thermal coefficient, and its
  two-source exterior/calibration conventions.
- [TT], B6.20--B6.25: the original complete-source
  translation score, exact staggered strain and
  \(O(a^2)\) transport error.
- All source envelopes and M0 consequences are the original
  Ising ones already used in these notes. No soft-prior,
  independently conditioned exterior, continuum CFT
  or global current-limit assumption is introduced.

[CT]: current-stress-local-transport.md
[QSC]: quantified-stress-collars.md
[AC]: axial-contact-response.md
[TR]: trace-contact-renormalization.md
[TT]: translation-contact-transport.md

## Sixteenth-batch continuation

[Cylinder response transport](cylinder-response-transport.md),
CY25--CY28, extends the same local collar, thermal subtraction
and calibrated Ward formula to magnetic cylinders with bounded
first and second derivatives, using an exact multivariate
segment identity. The quantitative collar radius is unchanged.
[Thermal source calibration](thermal-source-calibration.md),
TSC2 and TSC28--TSC29, supplies the previously missing complete
thermal response bound at scale \(n_0\). It pays the error in
the canonical exterior combination
\(E^{\rm cal}(H)-E^{\rm cal}_0\,n_R(H)/n_0\)
without a \(\chi(R)/n_0\) amplification.
The signed exterior itself, the required determinant
cancellation, and convergence of a thermal coefficient remain
open. No reference amplitude beside an unbounded exterior is
replaced by an unpriced limit.

