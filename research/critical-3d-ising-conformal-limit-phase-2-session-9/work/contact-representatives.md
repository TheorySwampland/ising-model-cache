# Contact equivalence, a radius-two representative, and finite local matching tests

Date: 2026-10-28 (America/Los_Angeles). Session 9, third exploratory batch. Working baseline: `019237b81ace44cb09e2da689831736680094289`.

**Status.** The finite conditional identities, concentration estimates, radius-two reduction, and finite-dictionary obstructions below are proved for the actual nearest-neighbor Ising specification. They do not obstruct the known qualitative magnetic-scale matching of a fixed odd local observable. The full local `ENTRY.md` was reread before this continuation; other units remain read-only.

**Fourth-batch continuation.** The [combined quotient](combined-contact-quotient.md)
handles the seven-site nonlinear contact dictionary and all translation
differences with both supports in its radius-two neighborhood simultaneously.
Exact integer enumeration gives quotient dimension at least $3087$, and
explicit finite families contain records outside that dictionary plus the
spin line. This does not certify the particular $U$ used below. The same
note replaces $U$ by its conditional expectation on a radius-$r$ boundary
inside the scalar response at cost $C\chi(Cr)/\chi(R)\le Cr^2/R$ for bounded
smooth cylinders. The corresponding entire-source result permits every
fixed power $r\le R^\gamma$, $\gamma<1/2$.

**Fifth-batch continuation.** The [contact Gaussian sector](contact-gaussian-sector.md)
identifies the joint white-noise limit of any fixed bounded block-contact
family, with periodic masks, and gives a quantitative comparison of its
complete complex generating function with slow magnetic and even-core
sources. The bare heatbath-force white-noise theorem is inherited from
the frozen dynamic note cited below; the extension identifies general
contact families and their joint source limit under M0.

The [specific combined-quotient certificate](specific-contact-obstruction.md)
also settles the declared finite-dictionary obstruction for $U$ at all
couplings except a finite determinantal exceptional set. Its exact
coefficient calculation does not determine whether the critical parameter
is exceptional, so no obstruction at $\beta_c$ is claimed.

**Ninth-batch continuation.** [Even contact-response range](even-contact-response-range.md)
uses the finite translation derivative $J_F=\sum_y\partial_0\tau_yF$ to
classify a different pairing: $\sum_y\mu[N_F\tau_yH]=\mu[J_FJ_H]$ for
$N_F=\xi_0J_F/q_0$. Its exact null space consists of constants and finite
lattice differences. Contacts are test directions in that pairing, not records
declared zero in the conditional quotient below. [The stress-vector reduction](stress-vector-chain-defect.md)
also gives an explicit all-positive-coupling pure-difference obstruction,
without asserting a contact-plus-difference obstruction.


## 1. Inherited facts and the distinction being studied

Write

$$
m_x=\tanh\left(\beta\sum_{y\sim x}\sigma_y\right),
\qquad q_x=1-m_x^2,
\qquad G_x=\sigma_x-m_x,
\tag{C1}
$$

at a fixed finite $\beta>0$; later $\beta=\beta_c$ in the prescribed infinite free state. The one-site conditional identity is

$$
E[G_xF]=E[q_x\partial_x^BF],
\qquad
\partial_x^BF=\tfrac12(F|_{\sigma_x=1}-F|_{\sigma_x=-1}).
\tag{C2}
$$

In particular $G_xg$ has zero conditional mean whenever $g$ is independent of $\sigma_x$. The exact finite-range covariance of the bare $G_x$, its white-noise behavior, and related contact methods are inherited: see `navigation/topic/dynamic.md`, entries `base2-heat-bath-force` and `base2-heat-bath-local-correction`, and the [pinned original dynamic-locality note](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-2/msg/dynamic-locality.md). They are not new results of this note.

The root also adopts the fixed-local-odd theorem from

[local-odd-projection.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md),

as routed by `navigation/topic/local-projection.md`, especially `base-local-odd-bulk-projection` and `u337-m-local-odd-channel`. For every fixed bounded odd local record $F$, it gives a finite linear coefficient $\lambda_F$, normalized by $\lambda_{\sigma_x}=1$, and qualitative all-finite-$L^p$ matching at the original positive-bump variance normalization. The coefficient can also be read from its remote-spin correlation ratio.

Accordingly, a fixed record such as the previously retained $B$ is **not** still qualitatively unmatched. The new questions here concern explicit representatives, finite exact null dictionaries, and quantitative rates. Equality modulo a finite sum of contact identities and lattice differences is stronger than qualitative continuum matching.

## 2. A canonical finite-block contact quotient

Let $S\subset\mathbb Z^3$ be finite and let
$\partial S=\{y\notin S:y\sim x\text{ for some }x\in S\}$, $S^+=S\cup\partial S$. For a function of the spins in $S^+$, define

$$
\Pi_SF=E[F\mid\sigma_{S^c}].
\tag{C3}
$$

By the nearest-neighbor Markov property this is a function only of $\sigma_{\partial S}$. It is explicitly computable from the finite conditional Gibbs measure:

$$
(\Pi_SF)(\eta)
=\frac{\sum_{\tau\in\{-1,1\}^S}F(\tau,\eta)
e^{\beta H_S(\tau,\eta)}}
{\sum_{\tau\in\{-1,1\}^S}e^{\beta H_S(\tau,\eta)}}.
\tag{C4}
$$

Here $H_S$ is the sum of pair products on the edges with at least one endpoint in $S$. No infinite-volume boundary distribution is needed to define this finite map.

Let

$$
\mathcal N_S=
\operatorname{span}\{G_xg:x\in S,\ g\text{ a function on }S^+,
\ g\text{ independent of }\sigma_x\}.
\tag{C5}
$$

### Proposition C1: exact finite contact quotient

$$
\boxed{\ker\Pi_S=\mathcal N_S.}
\tag{C6}
$$

Thus the finite local observable space modulo these contacts is canonically represented by functions of the boundary spins. In the odd sector, choose the contact multipliers $g$ even; $\Pi_S$ preserves oddness.

**Proof.** Every contact in (C5) has zero conditional mean by conditioning first on all spins except $\sigma_x$, so $\mathcal N_S\subset\ker\Pi_S$. Conversely fix a boundary value $\eta$. Let $P_x$ be the heat-bath conditional expectation at $x\in S$, and set

$$
\mathcal H_{S,\eta}=\sum_{x\in S}(I-P_x).
$$

This is a finite self-adjoint nonnegative matrix in the conditional Gibbs inner product. All spin updates have strictly positive probabilities, so its kernel is precisely the constants. For $F$ with $\Pi_SF=0$, there is a unique conditional-mean-zero solution $u_\eta$ of $\mathcal H_{S,\eta}u_\eta=F$. Combining the finitely many $\eta$'s makes $u$ a function on $S^+$. The Boolean decomposition gives

$$
(I-P_x)u=G_x\partial_x^Bu,
\qquad
F=\sum_{x\in S}G_x\partial_x^Bu.
\tag{C7}
$$

Each multiplier is independent of $\sigma_x$. If $F$ is odd, global spin flip and uniqueness make $u$ odd and its Boolean derivatives even. ∎

This is an exact finite-dimensional quotient, not a product ideal. Multiplying a zero class by an arbitrary local function can introduce a contact with that multiplier. Enlarging $S$ changes which contact identities are admitted. For nested blocks, conditional expectations obey the usual tower identity; this alone supplies no uniform spin-matching rate.

## 3. A concentration bound without a Poisson-coefficient cost

The coefficients in the Poisson representation (C7) may be large. They are unnecessary for bounding the actual bounded block innovation.

Suppose $S\subset[-r,r]^3$, $F$ is a bounded function on $S^+$, and put

$$
I_x=\tau_x(F-\Pi_SF),\qquad M=\|F\|_\infty.
\tag{C8}
$$

For any finitely supported real array $t_x$,

$$
\boxed{
E\exp\left(s\sum_xt_xI_x\right)
\leq
\exp\left(\frac{s^2}{2}M^2(2r+3)^3\sum_xt_x^2\right).
}
\tag{C9}
$$

**Proof.** Color the source centers by their coordinate residues modulo $2r+3$. Within each color, the blocks $x+S$ have no coupling edges between them, and the boundary of each lies outside all their interiors. Conditional on the exterior of their finite union, the block spin configurations are independent under the original Gibbs specification. Each $I_x$ has conditional mean zero, and its conditional value range has length at most $2M$: subtracting a fixed conditional mean does not enlarge the range of $F$. The elementary bounded-variable exponential estimate therefore bounds the conditional moment-generating function of that color by $\exp(s^2M^2\sum t_x^2/2)$. Hölder's inequality with the $(2r+3)^3$ colors proves (C9). ∎

For a bare one-site innovation $G_x$, the two parity colors suffice, giving the sharper bound

$$
E e^{s\sum_xt_xG_x}\leq e^{s^2\sum_xt_x^2}.
\tag{C10}
$$

Fixed contacts $G_xg_x$ with a bounded local multiplier independent of $\sigma_x$ admit the same argument with enough colors to keep every multiplier measurable outside the updated same-color centers. Their constants depend on the fixed support and $\|g\|_\infty$.

Now use the actual variance normalization of [retained-scalar-response.md](retained-scalar-response.md): for one fixed positive bump $\rho$,

$$
b_R=\operatorname{Var}\left(\sum_x\rho(x/R)\sigma_x\right)^{-1/2}.
\tag{C11}
$$

The adopted original critical lower two-point bound gives $b_R^2R^3\leq C/R$. For fixed compact smooth $h$, (C9) gives

$$
\left\|b_R\sum_xh(x/R)I_x\right\|_p
\leq C_{h,p}M\sqrt{\frac{(2r+3)^3}{R}},
\quad 1\leq p<\infty,
\tag{C12}
$$

with Gaussian tails and the corresponding exponential-moment estimate. The direct covariance version follows as well: distinct innovations have zero covariance once the support of one misses the other's conditioning block, so their covariance range is finite.

For a fixed original record $F$ and blocks of radius $r_R$ containing its support, (C12) permits

$$
r_R=o(R^{1/3}).
\tag{C13}
$$

Thus a growing but physically shrinking boundary predictor can represent the same magnetic-normalized field with a paid error. This does not show that the boundary predictor is linear or that its many boundary coefficients satisfy an operator-RG budget. It is a canonical contact replacement with a quantitative concentration cost.

## 4. The retained field has a simpler radius-two representative

Use the operators from [retained-scalar-response.md](retained-scalar-response.md):

$$
(L_\alpha f)(x)=\frac12\sum_{i=1}^3q_i^\alpha
[f(x+e_i)+f(x-e_i)],
\qquad
\sum_\alpha q_i^\alpha q_j^\alpha=\delta_{ij}-\frac13.
\tag{C14}
$$

The fixed vectors $q^\alpha$ are unrelated to the random conditional variance $q_x$. Put

$$
C=\sum_\alpha L_\alpha^2-I.
\tag{C15}
$$

Its convolution coefficients are exactly

$$
c_0=0,
\qquad c_{\pm2e_i}=\frac16,
\qquad c_{\pm e_i\pm e_j}=-\frac16\ (i<j),
\tag{C16}
$$

and all other coefficients vanish. Their total sum is $-1$. To obtain the center coefficient, each direction contributes twice $\sum_\alpha(q_i^\alpha/2)^2$, and summing gives one, canceled by $-I$. The cross terms give (C16).

The earlier note proved

$$
A=2qCm,
\qquad B=A-2\sum_\alpha L_\alpha J_\alpha,
\qquad J_\alpha=qL_\alpha m.
\tag{C17}
$$

Define the radius-two odd cubic scalar

$$
\boxed{
U_0=2q_0(C\sigma)(0)
=\frac13q_0\left[
\sum_{i=1}^3(\sigma_{2e_i}+\sigma_{-2e_i})
-\sum_{i<j}\sum_{\varepsilon,\eta=\pm1}
\sigma_{\varepsilon e_i+\eta e_j}\right].
}
\tag{C18}
$$

Every site $y$ appearing in (C16) has the same parity as zero, whereas $q_0$ depends only on its six opposite-parity nearest neighbors. Therefore $q_0$ is independent of $\sigma_y$, and

$$
\boxed{
B_0-U_0
=-2\sum_\alpha(L_\alpha J_\alpha)(0)
-2\sum_yc_yq_0G_y.
}
\tag{C19}
$$

Every term in the last sum is a valid contact. This step uses an exact independence of coordinates, not the invalid assertion that arbitrary multiplication preserves a null class.

At the actual normalization (C11), contact concentration and the already paid second-difference estimate from the earlier note give, for fixed compact smooth $h$,

$$
\left\|b_R\sum_xh(x/R)(B_x-U_x)\right\|_2
\leq C_h(R^{-1/2}+R^{-2}).
\tag{C20}
$$

The contact part has the all-finite-$L^p$ and exponential control from (C9); upgrading the difference part to all finite $L^p$ uses the inherited uniform local-odd moment bound. No rate for $U-\lambda_U\sigma$ is supplied by (C20).

### The response pairing retains the sharper contact rate

Ordinary field distance is not the sharp bound needed inside the scalar-response identity. Let $X_a=(\Phi_a(f_1),\ldots,\Phi_a(f_n))$, $F\in C_b^2(\mathbb R^n)$, and $h$ be a fixed compact smooth profile. For a second-neighbor offset $y$ in (C16), the coefficient $q_x$ is independent of $\sigma_{x+y}$, so (C2) gives exactly

$$
E[q_xG_{x+y}\,\partial_jF(X_a)]
=E[q_xq_{x+y}\,\partial_{x+y}^B\partial_jF(X_a)].
\tag{C20a}
$$

The Boolean derivative in (C20a) is bounded by
$|b_a|\sum_k|f_k(a(x+y))|\,\|\partial_k\partial_jF\|_\infty$.
The outer field factor contributes another $|b_a|$, and the compact profile has $O(a^{-3})$ sites. The contact contribution to
$E[\partial_jF(X_a)\,\Psi_a(B-U,h)]$ is therefore $O(b_a^2a^{-3})$, with no disjoint-source or no-collision assumption. The second-difference part of (C19), already paid by the previous note, gives $O(a^2\sqrt M)$. Consequently

$$
\boxed{
\left|E[\partial_jF(X_a)\,\Psi_a(B-U,h)]\right|
\leq C_{F,\mathbf f,h}\left(b_a^2a^{-3}+a^2\sqrt M\right).
}
\tag{C20b}
$$

At the actual variance normalization this is $O(R^{-1})$, so replacing $B$ by $U$ preserves the original sharp scalar-response error. For exponential cylinders with complex parameters in a fixed compact set, the same estimate holds once the adopted uniform exponential envelope is used: a one-spin Boolean derivative supplies $|b_a|$ times the local source coefficient and only a bounded additional exponential factor. This invokes that existing envelope, rather than claiming exponential integrability from finite contact support alone.

For the target pure powers $b_a=ca^{3-\Delta}$, the contact norm itself is $O(a^{3/2-\Delta})$. Neither this nor the unconditional $R^{-1/2}$ variance-normalized rate automatically pays an extra $a^{-1}$ in a Ward derivative. This normalization distinction must be retained.

### Three actual local amplitudes

The inherited remote-spin coefficient annihilates every valid fixed contact, since its correlation with a sufficiently distant spin is exactly zero; it is also invariant under translations. Cubic invariance consequently gives

$$
a_{\rm ax}=\lambda_{q_0\sigma_{2e_1}},\qquad
a_{\rm diag}=\lambda_{q_0\sigma_{e_1+e_2}},\qquad
a_{\rm nn}=\lambda_{q_0\sigma_{e_1}},
$$

$$
\boxed{\lambda_B=\lambda_U=2a_{\rm ax}-4a_{\rm diag}.}
\tag{C21}
$$

If $H_0=\sum_{y\sim0}\sigma_y$ denotes the neighbor sum, then

$$
\lambda_{qH}=6a_{\rm nn},
\qquad
\lambda_{B+(\kappa/2)qH}
=2a_{\rm ax}-4a_{\rm diag}+3\kappa a_{\rm nn}.
\tag{C22}
$$

These are formulas in the original model's local correlation amplitudes. Their numerical values, nonvanishing, and a quantitative matching rate are not proved here; no positivity is asserted for a signed amplitude.

## 5. An explicit seven-site contact obstruction

Take the seven-site star

$$
S=\{0,\pm e_1,\pm e_2,\pm e_3\}.
$$

Its external boundary consists of the six axial second neighbors and twelve face-diagonal sites in (C16). The record $U$ belongs to the observable algebra on $S^+$. For a boundary configuration $\eta$, set

$$
M(\eta)=E_S^\eta[\sigma_0],
\qquad Q(\eta)=E_S^\eta[q_0].
$$

Because $C\sigma$ uses only boundary spins,

$$
\Pi_SU(\eta)=2(C\eta)(0)Q(\eta),
\qquad \Pi_S\sigma_0(\eta)=M(\eta).
\tag{C23}
$$

Both are finite seven-spin conditional calculations. In particular, letting
$h_u=\beta\sum_{v\sim u,\,v\ne0}\eta_v$ for the six neighbor sites,

$$
M(\eta)=
\frac{\prod_{u\sim0}\cosh(h_u+\beta)
-\prod_{u\sim0}\cosh(h_u-\beta)}
{\prod_{u\sim0}\cosh(h_u+\beta)
+\prod_{u\sim0}\cosh(h_u-\beta)}.
\tag{C24}
$$

Consider two explicit boundary records:

* $\eta^+$: all eighteen spins are plus. Then $C\eta^+=-1$, $Q_+\geq\operatorname{sech}^2(6\beta)>0$, and
  $$
  M_+=\frac{\cosh^6(6\beta)-\cosh^6(4\beta)}
  {\cosh^6(6\beta)+\cosh^6(4\beta)}>0.
  $$
* $\eta^*$: all six axial spins are plus, all diagonal spins are plus except
  $e_1+e_2,\ -e_1+e_3,\ -e_2-e_3$, which are minus. These three diagonals form a matching of the six neighbor vertices: each neighbor sees exactly one negative diagonal among its four. Thus $h_u=3\beta$ for every neighbor, $C\eta^*=0$, and
  $$
  M_*=
  \frac{\cosh^6(4\beta)-\cosh^6(2\beta)}
  {\cosh^6(4\beta)+\cosh^6(2\beta)}>0.
  $$

For $\eta^*$, equation $\Pi_SU=\lambda\Pi_S\sigma_0$ would force $\lambda=0$. For $\eta^+$, it would then assert $-2Q_+=0$, a contradiction.

### Proposition C2: fixed-star exact matching fails

For every finite $\beta>0$ and every $\lambda\in\mathbb R$,

$$
\boxed{U-\lambda\sigma_0\notin\mathcal N_S.}
\tag{C25}
$$

The two boundary records give the quantitative lower bound

$$
\inf_{\lambda\in\mathbb R}
\|\Pi_S(U-\lambda\sigma_0)\|_\infty
\geq\frac{2Q_+M_*}{M_*+M_+}
\geq\frac{2\operatorname{sech}^2(6\beta)M_*}{M_*+1}>0.
\tag{C26}
$$

**Proof.** At the two records the errors are $-\lambda M_*$ and $-2Q_+-\lambda M_+$. Their smallest possible maximum absolute value is $2Q_+M_* /(M_*+M_+)$, obtained by balancing the two errors. Apply (C6). ∎

This obstruction allows arbitrary nonlinear contact multipliers centered at the seven sites of $S$. It does **not** include arbitrary lattice differences or contacts centered in larger blocks. It is therefore fully compatible with (C21) and the inherited qualitative magnetic-scale projection.

## 6. A different obstruction: bare contacts plus all differences

Let $\mathcal D$ be the vector space of finite lattice translation differences. Its translation-orbit Walsh characterization is inherited from [virial-source-audit.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/virial-source-audit.md), as routed by `u333-fq-hard-spin-orbit-quotient`. Let

$$
\mathcal N_{\rm lin}=\operatorname{span}\{\tau_xG_0:x\in\mathbb Z^3\},
$$

with finite sums and constant coefficients. This is smaller than the contact class allowing arbitrary local multipliers.

The coefficient of the product of all six neighbor spins in $q_0$'s Walsh expansion is

$$
q_6=\frac1{32}\left[
\operatorname{sech}^2(6\beta)
-6\operatorname{sech}^2(4\beta)
+15\operatorname{sech}^2(2\beta)-10\right].
\tag{C27}
$$

Set $z=\tanh^2(2\beta)$. The elementary double- and triple-angle identities give

$$
\boxed{
q_6=-\frac{z^3(17+46z+17z^2)}
{4(1+z)^2(1+3z)^2}<0
\quad(\beta>0).
}
\tag{C28}
$$

The degree-seven part of $U$ is therefore

$$
2q_6\sum_yc_y\,
\sigma_{\{\pm e_1,\pm e_2,\pm e_3\}\cup\{y\}}.
\tag{C29}
$$

These eighteen seven-point sets lie in distinct translation orbits. Their centroids are $y/7$; a translation carrying one to another would have to equal $(y'-y)/7$, whose coordinates have magnitude at most $4/7$, so the translation is zero and $y'=y$. Their nonzero orbit coefficients thus survive modulo $\mathcal D$.

Every bare $G_x$ has Walsh degree at most five: $m_x$ is an odd function of six spins. Consequently

$$
\boxed{
U-\lambda\sigma_0\notin\mathcal D+\mathcal N_{\rm lin}
\quad\text{for every }\lambda\in\mathbb R,\ \beta>0.
}
\tag{C30}
$$

This is another precisely delimited finite-dictionary obstruction. Nonlinear contact multipliers can generate degree seven and higher, so (C30) says nothing by itself about $\mathcal D+\bigcup_S\mathcal N_S$. Nor does (C19) place $B-U$ in the smaller linear-contact class; its multipliers are explicitly nonlinear.

## 7. A finite certificate including both contacts and differences

There is a constructive finite test for any chosen block, without confusing it with a theorem about all supports. Put $K=S^+$, and let $\mathcal D_K^{\rm odd}$ be the span of odd translation differences whose two terms have supports inside $K$. This space can be generated by Walsh monomial differences within each translation orbit represented in $K$.

Use the uniform positive inner product on the finitely many boundary configurations, and let $P_{W_S}$ denote orthogonal projection onto

$$
W_S=\Pi_S\mathcal D_K^{\rm odd}.
$$

On the odd observable space on $K$, define

$$
\mathfrak R_S=(I-P_{W_S})\Pi_S.
\tag{C31}
$$

Then exactly

$$
\ker\mathfrak R_S
=\mathcal N_S^{\rm odd}+\mathcal D_K^{\rm odd}.
\tag{C32}
$$

Indeed, if $\Pi_SF\in\Pi_S\mathcal D_K$, subtract a difference with the same boundary predictor and use (C6). The converse is immediate. The uniform boundary inner product merely chooses a canonical finite representative; it does not substitute a new physical Gibbs state.

Let $v_S=\mathfrak R_S\sigma_0$, $u_S=\mathfrak R_SU$. Whenever $v_S\ne0$, the exact best scalar coefficient and obstruction are

$$
\lambda_S=\frac{\langle u_S,v_S\rangle}{\|v_S\|^2},
\qquad
d_S^2=\|u_S\|^2-
\frac{|\langle u_S,v_S\rangle|^2}{\|v_S\|^2}.
\tag{C33}
$$

Thus $d_S>0$ rules out $U=\lambda\sigma$ modulo precisely the chosen finite contact-and-difference dictionary; $d_S=0$ supplies such a representation, reconstructible through (C7). Equations (C4), (C31), and the finite Walsh orbit basis make this a finite computation in $\beta$. The full matrix for the seven-site star has not been evaluated here. The two-boundary test in §5 is before removing $\Pi_S\mathcal D_K$; it must not be presented as proving $d_S>0$.

At criticality the spin class cannot vanish in any such finite dictionary. Otherwise a fixed finite identity $\sigma_0\in\mathcal N_S+\mathcal D_K$, smeared with the normalization (C11), would have a right-hand side tending to zero in $L^2$: contacts by (C12), odd differences by exact summation by parts and the inherited uniform local-odd field bound. Its left-hand side for the defining bump $\rho$ has norm exactly one. This contradiction proves $v_S\ne0$ when $0\in K$. It also proves that $\sigma_0$ is nonzero modulo the union of all finite contact-and-difference dictionaries.

This nontrivial exact quotient still has a separate macroscopic null space: the inherited theorem makes $F-\lambda_F\sigma$ vanish at magnetic normalization for every fixed odd $F$, but need not express that residual through a finite local Poisson identity and finite differences.

## 8. Deliverable and remaining target

The actual retained record now has the lower-support representative (C18), the quantitative contact replacement (C20), and the three-amplitude formula (C21)–(C22). The seven-site conditional map supplies an explicit positive obstruction to a one-block contact linearization. The degree-seven calculation separately rules out a bare-contact-plus-difference shortcut. Both statements are consistent with qualitative fixed-record matching.

For the conformal route, the remaining issue is a rate and normalization appropriate to the Ward calculation, together with the retained even scalar response. The new contact concentration estimate pays ordinary magnetic-scale replacement; it does not automatically pay an amplified derivative insertion or remove the even scalar core.

No independent re-review of previous batches was performed. The only auxiliary computation was an integer-polynomial simplification of (C27), whose complete rational identity is displayed in (C28); all main conclusions have the finite derivations above.
