# Physical-source FK comparison and global inverse-pressure control

Date: 2026-10-29, UTC. Exploration from main
15b515e7baef229dc48c925aa722bb5cb84227ca. The unit ENTRY.md was read in
full. Other units were read at that snapshot and were not edited.
The statements below are new deductions with their adopted inputs
specified; no independent-review or literature-priority claim is made.

## 0. Outcome and the term now paid

The canonical radial FK argument of unit 7 extends to a bounded
nonnegative **physical field** \(h_x\phi_x\). A single fixed positive
ghost spin implements the field. Its degree can grow with the volume:
the radial expansion only counts interactions incident to integrated
soft sites, and no radius is integrated at the ghost.

This produces the exact finite-volume comparison

\[
 \boxed{\quad
 W_{I,J^-}(a^-h)\ \le\ W_{g,J,W}(h)
                    \le\ W_{I,J^+}(a^+h).
 \quad}                                                   \tag{FS1}
\]

Here \(W\) is the softened set, \(W_{g,J,W}\) is the normalized log
moment generating function of the actual variables \(\phi\),
the comparison couplings differ multiplicatively by \(e^{O(1/g)}\)
only on edges meeting \(W\), and \(a_x^\pm=e^{\pm C/g}\) on \(W\)
and \(1\) off \(W\). The constants are independent of volume and
source support. Section 1 states all bounds on the source and graph.

The radial prefactor in the magnetization comparison equals the
field rescaling in (FS1). Integrating the source therefore introduces
**no additional multiplicative pressure prefactor**. This pays the
complete physical-source insertion, including its source-dependent
radial corrections, without replacing the physical source by a
sign source and without differentiating a truncated many-spin action.

For the homogeneous quartic model on \(\mathbb Z^3\), the resulting
thermodynamic estimate is

\[
 \boxed{\qquad
 \sup_{0<h\le H}
 \left|
 \frac{h^2}{{\cal P}_{\beta,g}(h)}
       -\frac{h^2}{P_\beta(h)}
 \right|\le\frac{K}{g}.
 \qquad}                                                  \tag{FS2}
\]

It holds uniformly for \(0\le\beta\le B\), with \(K\) and the hardening
threshold depending on \(B,H\), for every fixed finite \(H\). Both
pressures have their thermodynamic limits taken and are zero-field
subtracted. No smallness assumption involving \(P_\beta(h)/h^2\), and
no magnetic power-law lower bound, is needed for this reciprocal
pressure estimate. Such smallness is required only when converting
it into a relative pressure or normalizer comparison.

Unit 6's weak-even FK theorem controls the complete **sign** marginal.
The present result instead uses the original radial representation and
controls the physical source directly. Unit 7's zero-field comparison
supplies the radial and edge-odds architecture, which is extended below
to the bounded ghost field. The critical temperature shift from that
same unit gives (FS2) at the two models' respective critical couplings.
None of these assertions supplies the integrated compensated response
required for fixed-\(g\) critical universality.

## 1. Finite graph and precise comparison

Let \(G=(V,E)\) be a finite simple graph of maximum degree \(D\), with
\(0\le J_e\le B\). At \(x\in W\subseteq V\), integrate the density
\(e^{-g(\phi_x^2-1)^2}\,d\phi_x\); at \(x\notin W\), use the uniform
law on \(\{-1,1\}\). Use the positive log interaction

\[
 \sum_{\{x,y\}\in E}J_{xy}\phi_x\phi_y+\sum_{x\in V}h_x\phi_x,
 \qquad 0\le h_x\le H.                                    \tag{FS3}
\]

Each unoriented edge is counted once. All graph boundaries are free.
Set

\[
 W_{g,J,W}(h)=
 \log\left\langle e^{\sum_xh_x\phi_x}\right\rangle_{g,J,W,0},
 \qquad
 W_{I,L}(h)=
 \log\left\langle e^{\sum_xh_x\sigma_x}\right\rangle_{I,L,0}.
                                                               \tag{FS4}
\]

**Theorem FS.** There are finite \(g_0,C\), depending only on \(D,B,H\),
such that for \(g\ge g_0\), define \(c=C/g\) and

\[
 a_x^\pm=
 \begin{cases}e^{\pm c},&x\in W,\\1,&x\notin W,\end{cases}
 \qquad
 J_e^\pm=
 \begin{cases}e^{\pm c}J_e,&e\cap W\ne\varnothing,\\
               J_e,&e\cap W=\varnothing.\end{cases}          \tag{FS5}
\]

Then (FS1) holds. In addition, at every site,

\[
 a_x^-\,m_{I,J^-,a^-h}(x)
 \le \langle\phi_x\rangle_{g,J,W,h}
 \le a_x^+\,m_{I,J^+,a^+h}(x).                              \tag{FS6}
\]

For every fixed integer \(p\ge1\), there are \(g_p,C_p\), depending
only on \(D,B,H,p\), such that for every multi-index \(m\) of total
degree \(p\), including repeated sites,

\[
 e^{-C_p/g}
 \left\langle\prod_x\sigma_x^{m_x}\right\rangle_{I,J^-,a^-h}
 \le
 \left\langle\prod_x\phi_x^{m_x}\right\rangle_{g,J,W,h}
 \le
 e^{C_p/g}
 \left\langle\prod_x\sigma_x^{m_x}\right\rangle_{I,J^+,a^+h},
 \qquad g\ge\max(g_0,g_p).                                 \tag{FS7}
\]

Sign monomials obey (FS7) without the radial prefactors. Odd-degree
moments need not vanish at nonzero field. The coupling and field
shift constant \(C\) is fixed using radial degrees at most two and
does not grow with \(p\); the constants \(C_p,g_p\) may grow with \(p\).
In particular, the MGF theorem is not an all-orders radial moment
comparison with a single constant.

## 2. The radial lemma with bounded one-site tilts

The only modification needed to unit 7's Lemma BC-R is to allow a
bounded extra linear term at each integrated radius. Write \(r_x=1\)
off \(W\), and consider

\[
 d{\cal R}\ \propto\
 \prod_{x\in W}r_x^{k_x}e^{-g(r_x^2-1)^2}\,dr_x\,
 \exp\left\{\sum_{xy\in E}j_{xy}r_xr_y+
                         \sum_{x\in W}v_xr_x\right\},
 \quad
 |j_{xy}|\le B,\quad |v_x|\le H,\quad
 k_x\in\mathbb N_0,\quad k_x\le D+1.
                                                               \tag{FS8}
\]

For fixed total degree \(p\), and sufficiently large \(g\) depending
only on \(D,B,H,p\), the bounds

\[
 e^{-C_p/g}\le
 {\mathbb E}_{\cal R}\prod_xr_x^{m_x}
 \le e^{C_p/g},\qquad \sum_xm_x\le p                       \tag{FS9}
\]

hold uniformly in volume, all the signed \(j,v\), the prefactors
\(k\), and source positions.

Here is the precise check on the inherited proof. With \(u_x=r_x-1\),
the one-site linear tilt is now

\[
 b_x=\sum_{y:xy\in E}j_{xy}+v_x,\qquad |b_x|\le DB+H.        \tag{FS10}
\]

The residual interactions remain \(j_{xy}u_xu_y\) on soft-soft edges
of the original graph. Their degree bound is still \(D\).
In BC10--BC13 replace the bound \(DB\) on the one-site tilt by
\(DB+H\), and allow the polynomial exponent up to \(D+1+p\).
The same Gaussian tail estimates give
\({\mathbb E}|u|^n e^{A u^2}\le M_n g^{-n/2}\);
the integration-by-parts identity gives \({\mathbb E}u=O(g^{-1})\).
The one-site normalizer expansion is unchanged as a polynomial in
\(k,b\). In BC14--BC17 the soft-soft graph and its connected-set
count are unchanged, so the rooted amplitude cluster correction
is still \(O(g^{-2})\).

In particular, subtracting the normalizers before and after the
local change \(k\mapsto k+m\) gives the more explicit formula

\[
 \log{\mathbb E}_{\cal R}\prod_xr_x^{m_x}
 =
 \frac1{16g}\sum_{x\in W}
       \{2m_x(k_x+b_x)+m_x^2-4m_x\}
       +O_{D,B,H,p}(g^{-2}).                               \tag{FS11}
\]

Only clusters meeting the at most \(p\) changed sites remain in the
logarithmic difference. Thus the error in (FS11) is local and uniform
in volume; it is not the difference of two uncontrolled extensive
errors. This verifies (FS9) within the same amplitude expansion and
cluster criterion as BC-R.

## 3. A hard ghost and every conditioned edge record

Adjoin one vertex \(*\), set \(r_*=1\), \(s_*=+1\), and give edge
\(\{x,*\}\) coupling \(h_x\). Write \(\phi_x=r_xs_x\), where
\(s_x\in\{-1,1\}\). The exact identity

\[
 e^{z s_xs_y}=
 e^{-z}\{1+(e^{2z}-1){\boldsymbol 1}_{s_x=s_y}\}             \tag{FS12}
\]

applies to ordinary and ghost edges, with \(s_*=1\).
After expanding and summing the unconstrained signs, a bond record
\(\omega\) has joint radial weight

\[
 2^{k_0(\omega)}
 \prod_{x\in W}e^{-g(r_x^2-1)^2}\,dr_x
 \prod_{e:\omega_e=0}e^{-L_e r_xr_y}
 \prod_{e:\omega_e=1}2\sinh(L_e r_xr_y).                    \tag{FS13}
\]

Here \(L_e=J_e\) on ordinary edges and \(L_{x*}=h_x\);
\(k_0(\omega)\) counts clusters not containing the ghost.
Given \(r,\omega\), the ghost cluster has sign \(+1\), and all other
clusters receive independent fair signs. This coloring law is
independent of \(r\).

For an open ordinary edge use

\[
 2\sinh(J_er_xr_y)=J_er_xr_y
                    \int_{-1}^1 e^{J_et_er_xr_y}\,dt_e,
                                                               \tag{FS14}
\]

and for an open ghost edge use
\(2\sinh(h_xr_x)=h_xr_x\int_{-1}^1e^{h_xt_xr_x}\,dt_x\).
Closed ghost edges give \(e^{-h_xr_x}\).
Every conditioned radial record is therefore a positive mixture of
(FS8), with \(k_x\le D+1\) and with the extra tilt \(v_x\) between
\(-H\) and \(H\). The posterior auxiliary-variable mixture need
not be independent; uniformity of (FS9) is enough.

There are up to \(|V|\) ghost edges, but each soft site sees at most
one of them. No variable \(u_*\) is integrated, and hence there is
no residual amplitude polymer edge through \(*\). This is why the
unbounded degree of the ghost introduces no factor depending on
\(|V|\). Hard ordinary sites with a ghost edge create only constant
radial factors.

Zero-coupling edges are omitted; equivalently they are forced closed.
This handles zeros in \(J\) or \(h\) without division by a zero
factor in (FS14).

## 4. Conditional odds, ordering, and source parity

Fix one retained edge \(e=xy\), ordinary or ghost, and all the other
bonds. Let \(q_e=1\) if \(x,y\) are already connected and \(q_e=2\)
otherwise. The change of \(k_0\) when two distinct clusters merge
is one, including a merge into the ghost cluster. Thus the
conditional open-to-closed odds are exactly

\[
 \frac{R_e}{q_e},\qquad
 1+R_e=\frac{Z_e(L_e)}{Z_e(-L_e)},\qquad
 \frac{d}{da}\log Z_e(a)={\mathbb E}_a(r_xr_y).              \tag{FS15}
\]

The selected edge has exponential coefficient \(a\), with
\(-L_e\le a\le L_e\); all other open edges retain their positive
mixture representation. The selected ghost edge changes a bounded
one-site tilt rather than a soft-soft coupling. Thus (FS9) applies
at every interpolating \(a\), using degree one for a ghost edge
and degree at most two for an ordinary edge.

Choose \(C\) large enough to bound both these radial expectations
and the first radial moment in every full conditioned record.
Integration of (FS15) gives

\[
 \Theta_e:=\tfrac12\log(1+R_e)
 \in[e^{-c}L_e,e^cL_e]                                    \tag{FS16}
\]

on an edge touching a soft site. If no endpoint is soft, then
\(\Theta_e=L_e\) exactly. Consequently the marginal bond law
\({\mathsf P}_{g,J,W,h}\) is sandwiched by ordinary Ising ghost
FK laws:

\[
 {\mathsf P}_{I,J^-,a^-h}
 \preceq{\mathsf P}_{g,J,W,h}
 \preceq{\mathsf P}_{I,J^+,a^+h}.                          \tag{FS17}
\]

For completeness, the conditional opening function of a comparison
Ising law is
\((e^{2L_e}-1)/(q_e+e^{2L_e}-1)\), increasing in \(L_e\) and in
the outside record. Couple the three single-edge heatbath chains
with common update edges and uniforms. At an ordered triple of
records, monotonicity of the two Ising update rules and (FS16)
preserve both orders. Finite-volume convergence to the stationary
laws proves (FS17). No attractiveness assertion for the middle
radial bond law is needed.

For a monomial let \(A=\{x:m_x\text{ is odd}\}\).
Its conditional sign expectation is the indicator of the event

\[
 {\cal E}_{A,*}=
 \{\text{every non-ghost cluster contains an even number
 of vertices of }A\}.                                    \tag{FS18}
\]

The ghost cluster has no parity restriction. This event is increasing:
merging two admissible non-ghost clusters preserves even parity,
and merging an admissible cluster into the ghost is allowed.
It applies to odd as well as even \(|A|\) and handles repeated
sites by reducing their powers modulo two.

Apply (FS17) to (FS18), and then apply the record-wise radial bound
(FS9). This proves (FS7). For a single soft site the exact identity is

\[
 \langle\phi_x\rangle_{g,J,W,h}
 =
 {\mathbb E}\!\left[
 {\boldsymbol 1}_{\{x\leftrightarrow *\}}\,
 {\mathbb E}(r_x\mid\omega)\right].                        \tag{FS19}
\]

Our choice of \(C\) bounds this conditional first moment by
\(e^{\pm c}\), proving (FS6). At a hard site \(r_x=1\), so
(FS6) has prefactor one as specified.

## 5. Integrating the physical source

Apply (FS6) at the source \(th\), \(0\le t\le1\). Finite-volume
quartic integrability justifies differentiation under the integral.
Since \(h_x\ge0\),

\[
 \begin{aligned}
 \frac{d}{dt}W_{I,J^-}(t a^-h)
 &=\sum_x h_xa_x^-m_{I,J^-,t a^-h}(x)\\
 &\le \sum_xh_x\langle\phi_x\rangle_{g,J,W,th}
  =\frac{d}{dt}W_{g,J,W}(th)\\
 &\le\sum_x h_xa_x^+m_{I,J^+,t a^+h}(x)
  =\frac{d}{dt}W_{I,J^+}(t a^+h).
 \end{aligned}                                           \tag{FS20}
\]

All three normalized logarithms vanish at \(t=0\). Integration
proves (FS1). Using different unmatched constants for the radial
prefactor and field rescaling would obscure this exact cancellation;
the common \(C\) in (FS16) and (FS19) is essential to this proof.

The source in every middle expression is \(h_x\phi_x\). There is
no replacement by \(h_xs_x\), no first-order physical-source
approximation, and no omitted source-only constant.

For a fixed finite-support source, (FS1) also passes to infinite
free states. To check the exponential uniform integrability needed
beyond polynomial correlation convergence, apply the same comparison
at \(2h\), increasing the fixed source bound to \(2H\). Its upper
Ising MGF is at most \(\exp(2e^c\sum_xh_x)\), uniformly in the
ambient graph. This bounds the square of the source exponential
uniformly, so local weak convergence passes its expectation.
The graph and source on the Ising endpoints are kept fixed in
this passage; no critical or infrared limits are exchanged.

## 6. Thermodynamic pressure and the global reciprocal estimate

Take \(W=V\), nearest-neighbor couplings \(J_e=\beta\) on free
cubic boxes, and \(h_x=h\). Divide (FS1) by the number of original
lattice sites and take the thermodynamic pressure limits. For
\(0\le\beta\le B\), \(0\le h\le H\),

\[
 P_{\beta e^{-c}}(e^{-c}h)
 \le {\cal P}_{\beta,g}(h)
 \le P_{\beta e^c}(e^ch).                                 \tag{FS21}
\]

Here \({\cal P}\) is the actual quartic magnetic pressure. Its
zero-field subtraction is already part of (FS4), so no radial
free-energy constant remains.

The two pair-model inputs from unit 6 are

\[
 \left|\frac{h^2}{P_{\beta'}(h)}
             -\frac{h^2}{P_\beta(h)}\right|
 \le12|\beta'-\beta|,
 \qquad
 1\le\frac{hP_\beta'(h)}{P_\beta(h)}\le2.                  \tag{FS22}
\]

The first is the unordered pair-norm bound PI4, since there are
three nearest-neighbor edges per site; the second is the
convexity/GHS pressure scale bound. Also
\(P_\beta(h)\ge\log\cosh h\). These inputs hold on either side of
the Ising critical temperature.

Write \(R_\beta(h)=h^2/P_\beta(h)\), and
\(M_H=\sup_{0<h\le H}h^2/\log\cosh h<\infty\), with the
continuous limiting value \(2\) at zero. The field scale bound
in (FS22) and (FS21) give

\[
 e^{-2c}R_{\beta e^c}(h)
 \le \frac{h^2}{{\cal P}_{\beta,g}(h)}
 \le e^{2c}R_{\beta e^{-c}}(h).                           \tag{FS23}
\]

Increase \(g_0\) so \(c\le1\). The upper deviation from
\(R_\beta\) is at most

\[
 (e^{2c}-1)M_H+12\beta(1-e^{-c}),
                                                               \tag{FS24}
\]

and the lower deviation is at most
\(2cM_H+12\beta(e^c-1)\). Both are bounded by

\[
 c\{(e^2-1)M_H+12eB\}.                                   \tag{FS25}
\]

This proves (FS2), with a constant independent of \(h\), its
distance from zero, and the thermodynamic volume. In particular,
the inequality remains informative as an **absolute reciprocal
pressure estimate** when the relative pressure window fails.

Let \(\beta_I=\beta_c^{\rm Ising}\), \(P=P_{\beta_I}\), and
\({\cal P}_g={\cal P}_{\beta_c(g),g}\). Adopt unit 7's
\(|\beta_c(g)-\beta_I|\le C_*/g\). Its critical couplings lie in
a fixed compact interval for sufficiently large \(g\).
Applying (FS2) there and then (FS22) proves

\[
 \boxed{\quad
 \left|\frac{h^2}{{\cal P}_g(h)}-\frac{h^2}{P(h)}\right|
 \le\frac{K_*}{g},\qquad 0<h\le H.
 \quad}                                                  \tag{FS26}
\]

Define \(\eta_g(h)=(K_*/g)P(h)/h^2\). When \(\eta_g(h)<1\),
elementary inversion yields

\[
 \left|\frac{P(h)}{{\cal P}_g(h)}-1\right|\le\eta_g(h),
 \qquad
 \frac1{1+\eta_g(h)}
 \le\frac{{\cal P}_g(h)}{P(h)}
 \le\frac1{1-\eta_g(h)}.                                 \tag{FS27}
\]

This recovers the intrinsic scalar window
\(g^{-1}P(h)/h^2\to0\), now directly for the complete physical
source and without using a lower bound \(P(h)\ge A h^{4/3}\)
to pay an absolute action remainder.

## 7. Normalizers and bounded-source exponential moments

### 7.1 A direct inverse-normalizer bound

Set

\[
 b(a)=P^{-1}(a^3),\qquad
 b_g(a)={\cal P}_g^{-1}(a^3),\qquad
 \eta_a=\frac{K_*}{g}\frac{a^3}{b(a)^2}.                  \tag{FS28}
\]

Assume \(b(a)\le H\) and \(\eta_a<1\). Formula (FS27) at \(b(a)\)
gives
\(a^3/(1+\eta_a)\le{\cal P}_g(b(a))
                    \le a^3/(1-\eta_a)\).
Every magnetic pressure is convex, increasing on positive fields,
and zero at zero. Consequently

\[
 {\cal P}_g((1-\eta_a)b(a))\le a^3,\qquad
 {\cal P}_g((1+\eta_a)b(a))\ge a^3.
\]

Thus

\[
 \boxed{\quad
 1-\eta_a\le\frac{b_g(a)}{b(a)}\le1+\eta_a,\qquad
 \left|\log\frac{b_g(a)}{b(a)}\right|\le2\eta_a
 \quad(\eta_a\le\tfrac12).
 \quad}                                                  \tag{FS29}
\]

Only the pressure comparison at the single field \(b(a)\) is used;
the two scaled fields in the convexity argument do not need a
separate comparison hypothesis. This controls the normalization
change between the two hardening families. It does not control a
signed sum of Ising normalization increments across scales.

### 7.2 An exponential-moment bound for physical spatial sources

On a finite graph with every site soft, let \(w_x\ge0\), \(v>0\),
and \(S_w=\sum_xw_x\phi_x\). For any fixed \(T\) such that
\(T\|w\|_\infty/\sqrt v\le H\), (FS1) and Ising GHS give

\[
 \log{\mathbb E}_{g,J,0}e^{tS_w/\sqrt v}
 \le
 \frac{e^{2c}t^2}{2v}
 \operatorname{Var}_{I,J^+,0}\!\left(\sum_xw_x\sigma_x\right),
 \qquad |t|\le T.                                       \tag{FS30}
\]

For \(t\ge0\), GHS along the nonnegative profile bounds the Ising
log MGF by one half its zero-field variance times the squared
source strength. For \(t<0\), global spin reversal gives the same
bound. This directly supplies a uniform exponential moment on any
fixed interval of source strengths whenever the endpoint variance
ratio on the right is uniformly bounded. For example, if \(v\)
is a ferromagnetic Ising variance of the same positive block,
then \(v\ge\sum_xw_x^2\), so the source condition holds with \(H=T\).
One must still bound the displayed comparison variance when its
temperature or graph varies.

No summation over the order-dependent constants \(C_p\) is used.
Thus (FS30) addresses the earlier limitation that fixed-order
physical moment comparisons alone do not provide a uniform
physical exponential-moment estimate.

For mixed-sign profiles the two-sided stochastic comparison is
not claimed. Nonnegative monomial expectations and an absolutely
convergent finite-volume source expansion give the useful upper
bound
\({\mathbb E}e^{\sum h_x\phi_x}
 \le{\mathbb E}e^{\sum |h_x|\phi_x}\).
Applying (FS1) or (FS30) to that positive envelope is legitimate;
it does not give a two-sided comparison at the original mixed
source.

## 8. Scope of the advance and remaining obstruction

The complete field-dependent radial integration is now paid in
a volume-independent way for bounded nonnegative physical sources.
The ghost comparison controls their log MGFs, local monomials,
and magnetizations; the pressure corollary controls the reciprocal
pressure globally on a bounded field interval and the scalar
normalizer within its intrinsic relative window.

At the actual soft critical temperature, the comparison Ising
temperatures still straddle \(\beta_I\) by \(O(g^{-1})\).
The upper state can therefore be ordered. Applying the source
sandwich on diverging observation scales still requires a
thermal response, boundary capture, or another control of those
comparison states. The theorem does not replace the compensation
integral HF54 of unit 7, identify a first-order critical shift
coefficient, prove fixed-\(g\) universality, or establish a fixed
power amplitude and conformal covariance.

No reflection-positivity claim for the first-order pair truncation
is used. All FK comparisons here concern the original quartic
family and ordinary ferromagnetic Ising pair comparators.

## Sources and precise dependency scope

All repository inputs below were read at main
15b515e7baef229dc48c925aa722bb5cb84227ca.

- Unit 7, [critical-boundary-comparison.md][bc], blob
  794c7ca6f0438e9e2eb65ecf5c801aebf04dce20:
  BC6--BC17 supply the radial expansion and local normalizer
  ratio; BC18--BC29 supply the zero-field edge-odds architecture;
  BC33--BC35 supply the \(O(g^{-1})\) critical shift.
  Sections 2--5 above explicitly supply the additional bounded
  one-site tilts, hard-ghost handling, ghost parity, and physical
  source integration. The amplitude cluster summation theorem
  invoked inside BC-R is adopted with its verified criterion.
- Unit 6, [pair-interaction-pressure.md][pair], blob
  62512328601dc086dcc8e614fc2d39d2cc160581:
  PI4 and PI10 supply the pair reciprocal-pressure estimate and
  the convexity/GHS scale bounds used in (FS22). Its actual
  quartic pressure convention and thermodynamic construction are
  retained.
- Unit 6, [thermal-pressure-window.md][thermal], blob
  d05bcb80c43c983d566a4204a67b9bca87d249ba:
  the nearest-neighbor specialization and the pressure
  normalization convention agree with (FS21)--(FS29).
- Unit 6, [weak-even-fk-comparison.md][weak], blob
  652da7e23c8885e821b6d099c050790f13cb8f11:
  used to distinguish the earlier complete sign-source theorem
  from the physical-source theorem above, not as an extra
  hypothesis in the proof.
- Unit 7, [critical-hardening-flow.md][flow], blob
  d797d3f1e7149e66e5b4dd52b9352ae484d30594:
  HF54 identifies the compensated response integral that remains
  unpaid. No assertion of that condition is inferred from
  (FS1) or (FS26).

[bc]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-boundary-comparison.md
[pair]: pair-interaction-pressure.md
[thermal]: thermal-pressure-window.md
[weak]: weak-even-fk-comparison.md
[flow]: ../../critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md
