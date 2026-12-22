# A positive spectral representation for mixed source response

Date: 2026-10-29 (UTC). Continuation baseline: `56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete unit `ENTRY.md` and current status were reread. This is an author derivation, without a literature-novelty claim or a separate verification batch.

**Prior repository derivation, identified on continuation.** The complete
[B41 mixed-cavity manuscript, MC3 and MC11--MC13](https://github.com/TheorySwampland/ising-model/blob/ae0148cf26a9362701715334589999b34846cbd6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch41-mixed-cavity-response.md)
was read after the [existing forum report](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6140310071)
was located. It already proves the mixed positive-real/Stieltjes
representation, the exact rational bound MR2, the cubic bound MR3, and
the corresponding moment interpretation, including zero source
coordinates and fixed-source free-volume limits. Those analytic facts
are therefore credited as existing repository results. The proof below
is retained to make this unit's boundary-cap application self-contained;
it is not a new theorem of this continuation. The present unit's uses
are the ordinary exterior cap MR4--MR5 and its specified geometric
experiments. No independent-review status is transferred from the old
manuscript.

## 1. Result and original-model scope

Let `mu` first be a finite, zero-field, spin-1/2 ferromagnetic Ising law, with arbitrary nonnegative pair couplings. Let

\[
F=\sum_x f_x\sigma_x,\qquad G=\sum_y g_y\sigma_y,
\qquad f_x,g_y\ge0,
\]

and set

\[
r(t)=\frac{\mu(F e^{tG})}{\mu(e^{tG})},\qquad
C=\mu(FG),\qquad
D_{13}=-\kappa_\mu(F,G,G,G)
=3\mu(FG)\mu(G^2)-\mu(FG^3).
\tag{MR1}
\]

The nonnegativity refers to the coefficients of the sources; `F` and `G` themselves take both signs. No disjointness assumption is needed yet. If `C>0`, then `D_13>0` and, for every `t>=0`,

\[
\boxed{
\frac{Ct}{1+D_{13}t^2/(6C)}
\le r(t)\le Ct.
}
\tag{MR2}
\]

In particular,

\[
r(t)\ge Ct-\frac{D_{13}}6t^3.
\tag{MR3}
\]

These inequalities pass to the specified infinite-volume critical free state on `Z^3` for every finite nonnegative weighted pair `F,G`. Their proof uses the full multivariate Lee--Yang theorem, not a sign assertion for a fourth cumulant at a positive field.

Suppose now that `F` is supported in a finite region `Lambda` and `G` is supported outside it. Put

\[
M=\mathbb E_{\Lambda,+}F,
\]

where the plus law has exactly the original physical exterior-neighbor bonds. Boundary monotonicity gives `r(t)<=M` for every `t>=0`. Optimizing MR2 therefore proves the mixed boundary-to-bulk estimate

\[
\boxed{
-\kappa_\mu(F,G,G,G)
\ge \frac32\frac{\operatorname{Cov}_\mu(F,G)^3}
{(\mathbb E_{\Lambda,+}F)^2}.
}
\tag{MR4}
\]

All four entries of the cumulant are evaluated in the original zero-field free state. There is one interior entry and three exterior entries. The plus law supplies a cap on the genuine exterior-source response; it does not replace the law defining the cumulant. MR4 sharpens the combined-source finite-difference route in [boundary-cumulant.md](boundary-cumulant.md), while leaving that separate proof valid.

For later use, the ordinary zero-field Lebowitz sign gives

\[
\boxed{
D_4(F+G)\ge6\frac{C^3}{M^2},\qquad D_4(H)=-\kappa_\mu(H,H,H,H).
}
\tag{MR5}
\]

If a symmetry of `mu` exchanges `F` and `G`, the coefficient `6` improves to `12`. The proof and the precise translated-block instance are in Section 5.

## 2. The local complex response has nonnegative real part

The finite-volume Ising partition function can be written

\[
Z(h)=e^{\sum_x h_x}P(w),\qquad w_x=e^{-2h_x},
\]

where `P` is multiaffine in the fugacities. The multivariate Lee--Yang theorem states that `P(w)` is nonzero when every `|w_x|<1`; equivalently, `Z(h)` is nonzero when every `Re h_x>0`. This is the input [P1], also expressed directly in polynomial form in [P2].

Fix complex fields with strictly positive real parts. Keeping all variables except `w_x` fixed, write

\[
P(w)=A_x+B_xw_x.
\]

The disk property implies `A_x!=0` and `|B_x/A_x|<=1`: otherwise this affine polynomial has a zero inside the unit disk. Consequently

\[
\langle\sigma_x\rangle_h
=\frac{1-w_xB_x/A_x}{1+w_xB_x/A_x},\qquad
\operatorname{Re}\langle\sigma_x\rangle_h
=\frac{1-|w_xB_x/A_x|^2}{|1+w_xB_x/A_x|^2}\ge0.
\tag{MR6}
\]

To allow zero source coefficients, fix `Re z>0` and use

\[
h_y=zg_y+\varepsilon,\qquad\varepsilon>0.
\]

Every field is then in the open right half-plane. The functions `Z(zG+epsilon S)` are zero-free there and converge locally uniformly as `epsilon` decreases to zero. Their limit `Z(zG)` is not identically zero, since it is strictly positive for real `z>0`. Hurwitz's theorem shows that it is zero-free throughout the same half-plane. Hence the expectations in MR6 converge and retain their nonnegative real parts. Summing with coefficients `f_x>=0` proves

\[
\boxed{
r(z)=\frac{\mu(F e^{zG})}{\mu(e^{zG})}
\text{ is holomorphic on }\operatorname{Re}z>0,
\qquad\operatorname{Re}r(z)\ge0.
}
\tag{MR7}
\]

This argument covers disconnected graphs and vanishing coefficients. It assumes neither strict positivity of `g_x` at the observed site nor rational relations among the weights. When `G=0`, the zero-field symmetry gives `r=0` and the nondegenerate assertions are vacuous.

## 3. Positive spectral measure and the global response bound

Because the zero-field law is invariant under a global spin flip,

\[
r(-z)=-r(z),\qquad r(\bar z)=\overline{r(z)}.
\tag{MR8}
\]

The numerator and denominator defining `r` are entire finite exponential sums. The denominator is nonzero at zero and, by MR7 and MR8, has zeros only on the imaginary axis. Thus `r` is meromorphic, with an analytic neighborhood of zero. Possible cancellations at zeros of the denominator cause no difficulty.

Define

\[
H(w)=i r(-iw).
\]

MR7 says that `H` has nonnegative imaginary part in the upper half-plane. MR8 makes its meromorphic continuation odd and real on real intervals away from its poles. Apply the classical Herglotz--Nevanlinna representation [P3], absorbing its factor `1/pi` into the measure:

\[
H(w)=a+bw+\int_{\mathbb R}
\left(\frac1{x-w}-\frac{x}{1+x^2}\right)d\eta(x),
\qquad b\ge0,\quad\eta\ge0,
\quad\int\frac{d\eta(x)}{1+x^2}<\infty.
\tag{MR9}
\]

Uniqueness and odd real symmetry imply `a=0` and that `eta` is even. Stieltjes inversion shows that `eta` vanishes on every real interval across which `H` is analytic and real. Its support is therefore contained in the discrete real poles of `H`, with an open gap around zero. In particular there is no atom at zero. Pairing the atoms at `+alpha` and `-alpha` gives a positive measure `rho` on `(0,infinity)` such that

\[
r(t)=bt+\int_{(0,\infty)}\frac{2t}{\alpha^2+t^2}\,d\rho(\alpha),
\qquad t>0.
\tag{MR10}
\]

The usual weighted integrability in MR9 makes this paired expression locally convergent away from its poles. The gap at zero also makes each inverse even moment below finite. Finally, `|r(t)|<=sum_x f_x` for positive real `t`, so the linear coefficient is

\[
b=\lim_{t\to\infty}\frac{r(t)}t=0.
\]

Thus the mixed response has the positive spectral representation

\[
\boxed{
r(t)=\int_{(0,\infty)}\frac{2t}{\alpha^2+t^2}\,d\rho(\alpha),\qquad\rho\ge0.
}
\tag{MR11}
\]

This is a measure for the mixed response. It need not be the zero-counting measure for `mu(e^{zG})`; individual poles may have noninteger weights or be absent. No enumeration of zeros depending smoothly on another parameter is used.

Differentiation at zero yields

\[
C=r'(0)=\int\frac2{\alpha^2}\,d\rho(\alpha),\qquad
D_{13}=-r'''(0)=\int\frac{12}{\alpha^4}\,d\rho(\alpha).
\tag{MR12}
\]

If `C=0`, the measure vanishes and `r=0`. If `C>0`, it is nonzero and `D_13>0`. Let `nu` be the probability measure obtained by weighting `rho` with `2/(C alpha^2)` and sending `alpha` to `X=alpha^(-2)`. Then

\[
\frac{r(t)}{Ct}=\mathbb E_\nu\frac1{1+t^2X},\qquad
\mathbb E_\nu X=\frac{D_{13}}{6C}.
\tag{MR13}
\]

The integrand is at most one and convex as a function of `X>=0`. Jensen's inequality proves MR2. The elementary inequality `(1+q)^(-1)>=1-q` proves MR3. These are bounds for every real source amplitude, with no omitted Taylor remainder.

The same measure also gives, for every integer `k>=0`,

\[
(-1)^k\kappa_\mu(F,\underbrace{G,\ldots,G}_{2k+1})
=(2k+1)!\int\frac2{\alpha^{2k+2}}\,d\rho(\alpha).
\tag{MR14}
\]

Only MR12--MR13 are needed for the screening application. MR14 identifies the extra structure behind the bound: the mixed cumulants with one observed insertion form an inverse-moment sequence along this one nonnegative source direction.

### A finite-jet certificate

The same rational bound has a short form that does not require tracking the poles. The positive-real property makes the kernel

\[
K(z,w)=\frac{r(z)+\overline{r(w)}}{z+\bar w}
\]

positive semidefinite in the right half-plane. This follows directly from MR9, or from the standard positive-real kernel representation. Write `d=D_13/6` and `p=r(t)/t`. Evaluation at `t`, evaluation at `0`, and the first derivative at `0` give the Gram matrix

\[
\begin{pmatrix}
p&p&(C-p)/t\\
p&C&0\\
(C-p)/t&0&d
\end{pmatrix}\succeq0.
\tag{MR15}
\]

The boundary values and derivative are limits from positive real arguments, justified by analyticity near zero. A principal minor gives `0<=p<=C`; the determinant gives

\[
(C-p)\left[pd-\frac{C(C-p)}{t^2}\right]\ge0.
\]

For `p<C` this is `p>=C^2/(C+dt^2)`, and for `p=C` that inequality is immediate. This is precisely MR2. The spectral proof supplies the measure and higher mixed moments; MR15 is a compact certificate for the bound itself.

## 4. Passing to the original state and using the real boundary

Take finite free exhaustions of the specified critical nearest-neighbor model. For fixed finite `F,G`, the finite-source moments converge to those under the infinite-volume free state. The source-tilted response converges for each real `t`, since its denominator is strictly positive. MR2 therefore passes directly to the original `mu`. This step needs no uniform zero-free disk, no exchange of a vanishing source with a pressure limit, and no assertion about a Gaussian scaling limit. If `C>0`, the finite-volume `C` is positive eventually; the degenerate case is covered by continuity or MR13.

Now let `supp F` lie inside `Lambda` and `supp G` outside. Conditional on the actual exterior-neighbor spins, the law inside `Lambda` under `mu_{tG}` is the original zero-field Ising law with those boundary spins. FKG comparison with all those neighbors fixed plus gives

\[
0\le r(t)\le M=\mathbb E_{\Lambda,+}F\qquad(t\ge0).
\tag{MR16}
\]

The same argument works before free exhaustion. There is no inserted inner shell or deletion of a physical exterior partition factor.

If `C>0`, MR2 and MR16 imply `D_13>0`; otherwise `r(t)>=Ct` would contradict the finite cap. Evaluating MR2 at

\[
t=\sqrt{6C/D_{13}}
\]

gives

\[
M\ge\sqrt{\frac32\frac{C^3}{D_{13}}},
\]

which is MR4. Using only the cubic bound MR3 would give the weaker coefficient `8/9` in MR4. The rational bound is therefore useful before any critical-scale estimates enter.

## 5. Mixed block certificate and combined-source transfer

In the original model, let

\[
F_R=S_{B_R},\qquad G_R=S_{4Re_1+B_R},\qquad
\Lambda=B_{2R},
\]

and retain the exact baseline normalization

\[
V_R=\operatorname{Var}_\mu(F_R),\qquad
u_R=\frac{\mathbb E_{B_{2R},+}F_R}{\sqrt{V_R}},\qquad
\theta_R=\frac{\operatorname{Cov}_\mu(F_R,G_R)}{V_R}.
\]

Then MR4 gives the original mixed fourth-cumulant certificate

\[
\boxed{
\frac{-\kappa_\mu(F_R,G_R,G_R,G_R)}{V_R^2}
\ge\frac32\frac{\theta_R^3}{u_R^2}.
}
\tag{MR17}
\]

The ordinary zero-field Lebowitz inequality says that every mixed four-spin cumulant is nonpositive, including repeated sites. Consequently all five terms in

\[
D_4(F+G)=D_4(F)+4D_{31}+6D_{22}+4D_{13}+D_4(G)
\]

are nonnegative. Here `D_31=-kappa(F,F,F,G)` and `D_22=-kappa(F,F,G,G)`. Retaining `4D_13` and applying MR4 proves MR5. More generally,

\[
D_4(aF+G)\ge6a\frac{C^3}{M^2},\qquad a>0.
\tag{MR18}
\]

For the two translated blocks, the lattice symmetry `x -> 4R e_1-x` exchanges `F_R` and `G_R`. Thus `D_31=D_13`, and retaining both terms gives

\[
\boxed{
\frac{D_4(F_R+G_R)}{V_R^2}
\ge12\frac{\theta_R^3}{u_R^2}.
}
\tag{MR19}
\]

As in BC16--BC18, fix a smooth nonnegative function equal to one on `[-5,5]^3`, bounded by one, and supported in `(-6,6)^3`. With

\[
H_R(f)=\sum_x f(x/R)\sigma_x,\qquad
\mathfrak b_R(f)=\frac{D_4(H_R(f))}{\operatorname{Var}_\mu(H_R(f))^2},
\]

coefficientwise Lebowitz monotonicity and the finite block tiling `V_(6R)<=6^6 V_R` give

\[
\boxed{
\mathfrak b_R(f)\ge\frac{12}{6^{12}}\frac{\theta_R^3}{u_R^2}.
}
\tag{MR20}
\]

Replacing the translated `G_R` by the whole exterior annular source of [annular-variance.md](annular-variance.md) pays that source's analogous covariance fraction on a positive density of prescribed radii. No uniform lower bound is asserted here for the particular translated-block `theta_R` in MR17--MR20. These estimates do not bound `u_R`: MR4 gives a lower mixed deficit from an upper boundary cap, not an upper boundary cap from a fourth-cumulant sign.

## 6. What the two-ghost calculation does and does not pay

For clarity, retain a finite ordinary plus box and a nonnegative weighted observation `F` in its interior. Under its zero-bulk-field FK law `phi_0`, write `W` for the weighted physical boundary-connected mass and `a_C` for the observed mass in each remaining free cluster. Edwards--Sokal gives the exact identities

\[
\Phi_\pm(t):=\mathbb E_+ e^{\pm tF}
=\mathbb E_{\phi_0}\left[e^{\pm tW}\prod_{C\text{ free}}\cosh(ta_C)\right].
\tag{MR21}
\]

Adding a positive magnetic ghost with edge couplings `t f_x` tilts the physical-edge marginal by `e^(tW) product_C cosh(t a_C)`. Denote the resulting marginal by `phi_t`. A ghost of the opposite fixed sign is allowed exactly when no physical path joins the two ghosts. Therefore

\[
\frac{\Phi_-(t)}{\Phi_+(t)}
=\mathbb E_{\phi_t}e^{-2tW}
\le\mathbb E_{\phi_0}e^{-2tW}.
\tag{MR22}
\]

The inequality uses ferromagnetic FK monotonicity for the added positive ghost. The observable `W` in this formula uses the physical edges and physical exterior connection, before adding magnetic-ghost edges; the source-dependent marginal is essential.

There is also an exact formula directly in the unchanged original law. With `A=sum_x f_x=W+sum_C a_C`,

\[
e^{-tA}\Phi_-(t)
=\mathbb E_{\phi_0}\left[
e^{-2tW}\prod_{C\text{ free}}\frac{1+e^{-2ta_C}}2
\right].
\tag{MR23}
\]

The residual-cluster product cannot be omitted when seeking a lower bound. Centering its first-order term returns the boundary mean already present in MR21. More quantitatively, for `F=S_(B_R)` the full real-field covariance bound already used in [wired-mass.md](wired-mass.md), WM5--WM9, gives

\[
\left|
-\log\frac{\Phi_-(t)}{\Phi_+(t)}-2t\mathbb E_+F
\right|\le\frac12t^2V_R.
\tag{MR24}
\]

Thus at `t=s/sqrt(V_R)` the two-ghost logarithmic cost differs from `2s u_R` by at most `s^2/2`. Positivity of that ratio alone does not furnish screening. The useful gain above comes from the zero-field complex response and its mixed spectral measure, followed by the ordinary exterior-source cap.

The zero-field hypothesis in MR8 is material. Centering a response in a pre-existing plus field does not supply the odd symmetry and real meromorphic continuation used in Section 3. The argument therefore does not establish MR11 for the centered response along the plus-boundary thermal interpolation in TC9--TC13. The target-specific energy-spin quotient and the averaged screening cost remain unpaid.

## Source ledger

- [P1] J. Fröhlich and P.-F. Rodriguez, *Some Applications of the Lee--Yang Theorem*, [arXiv:1205.6643v1](https://arxiv.org/pdf/1205.6643), Theorem 1, equation (2.4): zero-freeness for arbitrary inhomogeneous fields in the open right half-plane. Only its spin-1/2 ferromagnetic case is used. The theorem and hypotheses were read directly.
- [P2] D. Ruelle, *Characterization of Lee--Yang polynomials*, Annals of Mathematics **171** (2010), 589--603, [primary PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p16-p.pdf), Section 7(a) and Theorem 9: the corresponding multiaffine polydisk property for nonnegative pair interactions. The local ratio MR6 is derived here from that property.
- [P3] A. Luger and M. Nedic, *An integral representation for Herglotz--Nevanlinna functions in several variables*, [arXiv:1705.10562v1](https://arxiv.org/pdf/1705.10562), Theorem 2.2 and Proposition 2.3: the classical one-variable representation, its linear coefficient, and its atoms; equation (4.3) specialized to one variable supplies inversion. No several-variable representation theorem is needed.
- [R1] [boundary-cumulant.md](boundary-cumulant.md), BC11 and BC15--BC18: the same ordinary boundary cap and zero-field Lebowitz transfer used here. The new proof replaces its combined-source quartic payment by the original mixed deficit. Its existing scalar Lee--Yang finite-difference proof remains a separate route with weaker constants.
- [R2] [wired-mass.md](wired-mass.md), WM5--WM9: the actual-physical-boundary real-field covariance bound used only in MR24. No new signed-field inequality is assumed in MR1--MR20.
- The finite-jet certificate MR15 was developed jointly with the boundary-response branch. The positive-real local response, spectral measure, and mixed bridge were developed in this exploration batch; no claim about their prior appearance in the literature is made.
