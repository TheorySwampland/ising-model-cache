# Pressure-length fluctuation bounds with a running magnetic amplitude cost

Date: 2026-10-27 (America/Los_Angeles). Exploration continuation from main `9511aeb7d09e57e4bb755330e9caa0b088659833`. The complete unit `ENTRY.md` was read. All spin correlations and pressure functions below belong to the prescribed critical nearest-neighbor Ising free state on Z^3. This note gives written deductions, without an independent-review, formal-verification, or literature-novelty claim. It does not prove pressure-scale noncollapse or the complete conformal-limit proposition.

## 1. An actual lower bound at the pressure length

Write

\[
G(x)=\mu(\sigma_0\sigma_x),\quad
\chi_r=\sum_{x\in B_{\lfloor r\rfloor}}G(x),\quad
P(h)=p(\beta_c,h)-p(\beta_c,0).
\]

For small h>0 define the actual quantities

\[
R=R(h)=P(h)^{-1/3},\qquad
D=D(h)=\frac{P(h)}{h^2},\qquad
A=A(h)=\frac{P(h)}{h^{4/3}},
\]
\[
A_*=A_*(h)=\sup_{s\ge h}\frac{P(s)}{s^{4/3}},\qquad
Q(h)=h^2R^3\chi_R=\frac{\chi_R}{D}.
\tag{PL1}
\]

The supremum defining A_* includes all larger positive fields. It is finite: P is continuous on positive compact intervals and P(s)<=s makes the ratio tend to zero as s tends to infinity. Also A_*>=A. The classical magnetic lower bound gives A>=a_0>0 for all sufficiently small h. We make no assumption that either amplitude stays bounded.

The main estimate is

\[
\boxed{
\chi_{R(h)}\ge\frac{cD(h)}{A(h)^2A_*(h)},\qquad
\frac{c}{A(h)^2A_*(h)}\le Q(h)\le C.
}
\tag{PL2}
\]

Constants do not depend on h. This replaces an unspecified mismatch of magnetic and spatial scales by an explicit cost in the current and running magnetic amplitudes. Since A_* can diverge, the lower bound is not uniform.

The actual exclusion proved in [current-pressure.md](current-pressure.md), CP1, supplies an unbounded sequence of exact global record fields h_j tending to zero, with

\[
A(h_j)=A_*(h_j)=L_j\longrightarrow\infty.
\tag{PL3}
\]

At every such record,

\[
\boxed{cL_j^{-3}\le Q(h_j)\le C.}
\tag{PL4}
\]

For one fixed nonnegative compact smooth bump, Section 5 also obtains the finite-mesh fourth-cumulant estimate -kappa_4>=c L_j^(-12). This is a lower bound on the total fourth-cumulant defect. The single-pin nonlinear budget K has an additional residual subtraction, retained explicitly in Section 6.

## 2. Inputs and scope

The source comparison established in [source-growth.md](source-growth.md) is

\[
\log\mathbb E e^{\sum_x s_x\sigma_x}
\le\sum_xP(|s_x|)
\tag{PL5}
\]

for finite sources in the same infinite free state. We also use spin-flip symmetry, nonnegative correlations, convexity of P, the bound P(h)<=h, and the classical lower bound P(h)>=a_0 h^(4/3). Their provenance is unchanged from source-growth and pressure-record-selection.

The spatial input is Duminil-Copin--Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3/(1.13), specialized to d=3 at beta_c. With

\[
g(n)=G(ne_1),\qquad H_n=\sum_{k=0}^n(k+2)g(k),
\]

it gives, for all sufficiently large n,

\[
g(n)\ge\frac{c}{\chi_{4n}+nH_{4n}}.
\tag{PL6}
\]

The MMS facts used with it are that g is decreasing and

\[
g(|x|_1)\le G(x)\le g(|x|_\infty).
\tag{PL7}
\]

These are the same published inputs as BL5--BL6. No near-critical magnetic correlation-length theorem is assumed.

## 3. Two susceptibility bounds with compatible source cutoffs

Choose h sufficiently small that R is larger than all fixed radii required below. First, for every integer 1<=r<=R, apply (PL5) with source h on B_(2r). Since |B_(2r)|P(h)<=C(r/R)^3<=C, symmetry and cosh u>=1+u^2/2 imply

\[
\begin{aligned}
\frac{h^2}{2}\operatorname{Var}(S_{B_{2r}})
&\le\mathbb E\cosh(hS_{B_{2r}})-1\\
&\le e^{|B_{2r}|P(h)}-1
\le C r^3P(h).
\end{aligned}
\]

The geometric lower bound Var(S_(B_(2r)))>=|B_r|chi_r therefore gives

\[
\boxed{\chi_r\le CD\qquad(1\le r\le R).}
\tag{PL8}
\]

In particular Q(h)<=C. The constants in this argument may absorb e^C; they stay independent of h and r.

For shorter scales we can use the running envelope

\[
P(s)\le A_*s^{4/3}\qquad(s\ge h).
\tag{PL9}
\]

Let C_box be fixed so that |B_(2r)|<=C_box r^3 for r>=1, and choose

\[
s_r=(C_{\rm box} A_*r^3)^{-3/4}.
\tag{PL10}
\]

Provided s_r>=h, the source cost in B_(2r) is at most one. The same cosh estimate gives

\[
\operatorname{Var}(S_{B_{2r}})\le C A_*^{3/2}r^{9/2},
\qquad
\chi_r\le C A_*^{3/2}r^{3/2}.
\tag{PL11}
\]

To pay its cutoff, fix a small constant kappa>0 with C_box kappa^3<=1 and put

\[
T=\kappa R\frac{A}{A_*}
 =\kappa\frac{D^{2/3}}{A_*}.
\tag{PL12}
\]

For r<=T,

\[
C_{\rm box}A_*r^3h^{4/3}
\le C_{\rm box}\kappa^3
       \left(\frac{A}{A_*}\right)^2\le1,
\]

where R^3=1/P(h) and A=P(h)/h^(4/3) were used. Thus s_r>=h at every scale where (PL11) is invoked. The estimate is not extrapolated to arbitrary smaller fields.

The l1 ball of radius k contains order k^3 sites with correlations at least g(k). Hence (PL8) and (PL11) imply the two axis bounds

\[
g(k)\le C A_*^{3/2}k^{-3/2}\quad(1\le k\le T),
\qquad
g(k)\le CD k^{-3}\quad(1\le k\le R).
\tag{PL13}
\]

## 4. The radial split and the pressure-length lower bound

Take n=floor(R/16), so n is comparable to R and 4n<=R. If T>=1, split H_(4n) at floor(T), omitting an empty part if T exceeds 4n. Equations (PL13) give

\[
\begin{aligned}
H_{4n}
&\le C\left[1+A_*^{3/2}\sqrt T+\frac DT\right]\\
&\le C A_*D^{1/3}.
\end{aligned}
\tag{PL14}
\]

Indeed A_*^(3/2)sqrt(T)=sqrt(kappa) A_*D^(1/3), while D/T=kappa^(-1)A_*D^(1/3). The fixed k=0 contribution is absorbed by reducing the fixed upper threshold for h: A_*>=a_0 and D>=a_0 h^(-2/3) tend to make this product large.

If T<1, the same conclusion follows without using (PL11). MMS and l1-shell counting give H_(4n)<=C chi_(4n)<=CD. But T<1 says D^(2/3)<A_*/kappa, so again D<=C A_*D^(1/3). This accounts for all short-scale cutoffs and integer roundings.

Next, the identity D^(2/3)/R=A and A<=A_* show

\[
\chi_{4n}+nH_{4n}
\le C\bigl[D+R A_*D^{1/3}\bigr]
\le C R A_*D^{1/3}.
\]

Substitution into (PL6) gives g(n)>=c/(R A_*D^(1/3)). Summing over the l1 ball of radius n, which lies in B_(floor R), yields

\[
\chi_R\ge cR^3g(n)
\ge\frac{cR^2}{A_*D^{1/3}}
=\frac{cD}{A^2A_*}.
\tag{PL15}
\]

The last equality is an exact algebraic identity in (PL1). Dividing by D proves (PL2).

The earlier all-radius bound chi_R>=c R^(4/3) is still available. Thus one may retain the stronger of the two explicit estimates:

\[
Q(h)\ge c\max\left\{
h^2R(h)^{13/3},\ \frac1{A(h)^2A_*(h)}\right\}.
\tag{PL16}
\]

Neither term is asserted to have a positive liminf. The new term is most useful when the running mean-field amplitude grows slowly; it need not dominate the older bound in every regime.

For a rate comparison only, suppose hypothetically that P(h) is comparable to h^p, with 1<p<4/3, and restrict to the exact records below. Then the new term A(h)^(-3) is comparable to h^(4-3p), whereas the earlier term h^2 P(h)^(-13/9) is comparable to h^(2-13p/9). The new power is stronger precisely when p>9/7; the powers agree at p=9/7. This comparison assumes no such exponent for the actual model and does not suggest a uniform improvement throughout the possible exponent range.

## 5. Exact records and a fourth-cumulant floor

### 5.1 Existence of global records

CP1 says limsup_(h downarrow 0) A(h)=infinity, while A(h)<=h^(-1/3) tends to zero as h tends to infinity. For each sufficiently large level L, continuity gives a largest positive solution h_L to A(h_L)=L. No s>h_L can have A(s)>L, since continuity and the vanishing ratio at infinity would then give a larger solution. Consequently

\[
A(h_L)=A_*(h_L)=L.
\tag{PL17}
\]

As L tends to infinity these h_L decrease to zero and R(h_L) tends to infinity. This proves (PL3)--(PL4), for example with integer levels L_j=j beyond a fixed threshold. No assertion about the logarithmic density of these exact endpoint records is made.

### 5.2 One fixed bump and the full source-strength range

Fix psi in C_c^infinity with 0<=psi<=1, psi=1 on B_2, and support contained in B_3. For a=1/R(h) and b_a=h define

\[
X_h=h\sum_x\psi(x/R(h))\sigma_x,\qquad v_h=\mathbb E X_h^2,
\qquad B(h)=\frac{A_*(h)}{A(h)}\ge1.
\tag{PL18}
\]

The lower variance comparison through S_(B_(2 floor R))) and (PL2) give

\[
\frac{c}{A^2A_*}\le v_h\le C_\psi.
\tag{PL19}
\]

For the upper bound, convexity gives P(h psi)<=psi P(h), so log E exp(X_h)<=R^(-3)sum_x psi(x/R)<=C_psi; the cosh estimate then bounds v_h uniformly.

For any nonnegative u, convexity and (PL9) respectively give

\[
\frac{P(hu)}{P(h)}\le
\begin{cases}
u,&0\le u\le1,\\
B(h)u^{4/3},&u\ge1.
\end{cases}
\tag{PL20}
\]

Applying (PL5) to tX_h and using bounded lattice sums of psi and psi^(4/3), we obtain a constant K_0 independent of h such that

\[
\log\mathbb E e^{tX_h}\le K_0 B(h)|t|^{4/3}
\qquad(|t|\ge1).
\tag{PL21}
\]

There is no upper cutoff on |t| in this formula. This is why A_* was defined using every s>=h. If one initially defines records only on [h,h_0], the elementary estimate P(s)<=s shows that all s>=h_0 have P(s)/s^(4/3)<=h_0^(-1/3). Records above that fixed level also satisfy the global definition. In particular the source amplitudes used next are covered even when they exceed h_0.

The fixed-mesh Lee--Yang lower bound LY3 in pressure-scaling gives

\[
\log\mathbb E e^{tX_h}
\ge\frac{v_ht^2}{2}+\frac{\kappa_4(X_h)t^4}{24}.
\tag{PL22}
\]

Enlarge K_0 to a fixed K>=C_psi as well. The optimizing value

\[
t_h=\left(\frac{(8/3)K B(h)}{v_h}\right)^{3/2}
\tag{PL23}
\]

is at least one by (PL19), so (PL21) applies. The algebra of LY4 therefore gives

\[
\boxed{
-\kappa_4(X_h)
\ge\frac{81}{512K^3}\,v_h^4 B(h)^{-3}
\ge\frac{c}{A(h)^5A_*(h)^7}.
}
\tag{PL24}
\]

At each exact record of level L,

\[
\boxed{v_{h_L}\ge cL^{-3},\qquad
-\kappa_4(X_{h_L})\ge cL^{-12}.}
\tag{PL25}
\]

These positive finite-mesh lower estimates deteriorate as L grows. They therefore do not by themselves give a nonzero or non-Gaussian pressure tangent.

## 6. The single-pin nonlinear budget and its residual

Keep the exact definitions from [conditional-nonlinearity.md](conditional-nonlinearity.md), CN1--CN3. For w_i=h psi(i/R) and c_i=E[X_h sigma_i],

\[
\mathcal R_h=2\sum_i w_i c_i^3,\qquad
\mathcal K_h=\sum_i w_i[-\kappa_3(X_h\mid\sigma_i=+1)],
\qquad
-\kappa_4(X_h)=\mathcal R_h+\mathcal K_h.
\tag{PL26}
\]

Both terms are nonnegative. The established pressure-scale residual estimate CN6 is R_h<=C(P(h)/h)^2. Thus (PL24) gives the actual difference bound

\[
\mathcal K_h\ge
\left[\frac{c}{A^5A_*^7}
-C\left(\frac{P(h)}h\right)^2\right]_+.
\tag{PL27}
\]

In particular, at records,

\[
\mathcal K_{h_L}\ge
\left[cL^{-12}-CL^2h_L^{2/3}\right]_+.
\tag{PL28}
\]

For example L^14 h_L^(2/3)->0 would make this lower bound positive eventually, but the existence of such records is not established.

A sharper residual comparison retains the variance instead of immediately replacing it by its uniform upper bound. First, for each fixed lambda>=1, MMS yields

\[
\chi_{\lambda R}\le\chi_R+C_\lambda R^3g(\lfloor R\rfloor)
\le C_\lambda\chi_R.
\tag{PL29}
\]

The second inequality uses the l1 ball lower bound for chi_R. For every i with w_i>0, the support geometry gives

\[
c_i\le h\chi_{6R}\le C h\chi_R,
\qquad
v_h\ge c h^2R^3\chi_R.
\]

Since sum_i w_i c_i=v_h, we obtain

\[
\boxed{\mathcal R_h
\le2v_h(\max_{i:w_i>0}c_i)^2
\le\frac{C v_h^3}{h^2R^6}.}
\tag{PL30}
\]

Consequently the unconditional variance-sensitive form is

\[
\boxed{\mathcal K_h\ge
v_h^3\left[c v_h B(h)^{-3}-\frac{C}{h^2R^6}\right]_+.}
\tag{PL31}
\]

At a record A=A_*=L, the ratio of the residual upper bound in (PL30) to the first lower bound in (PL24) is at most

\[
\frac{C}{v_h h^2R^6}
\le C\left(\frac{L^3}{R}\right)^{3/2},
\tag{PL32}
\]

using v_h>=cL^(-3) and h^2R^(9/2)=L^(-3/2). Thus there is a fixed sufficiently large C_1 such that the finite-scale condition R(h_L)>=C_1 L^3 implies

\[
\mathcal K_{h_L}\ge cL^{-12}.
\tag{PL33}
\]

Equivalently this condition asks that L^5 h_L^(2/3) be sufficiently small, or that P(h_L)<=c_1 h_L^(6/5) with a sufficiently small fixed c_1. No assertion that infinitely many record fields satisfy it is made. This distinction is essential: a lower bound on -kappa_4 is not automatically a lower bound on K, even though the residual tends to zero absolutely at pressure normalization.

## 7. What the available length results supply

The search for a direct magnetic-length comparison did not supply the missing dimension-three estimate. Panis, [Mass scaling of the near-critical Ising model, arXiv:2608.24868v1](https://arxiv.org/pdf/2608.24868.pdf), Theorems 1.1--1.2 and Corollary 1.4, establishes magnetic correlation-length bounds in dimensions d>=4. Those conclusions are not applied in d=3 here. Its Proposition 3.9 is stated for general d>=2, but its total-backbone-mass estimate is already represented by BP22 of [boundary-pressure.md](boundary-pressure.md). That scalar mass gives the longer sufficient screening scale of order M(h)/h, not the pressure length P(h)^(-1/3).

The complementary bond-cutting/local-pressure estimate is developed independently in [local-pressure-response.md](local-pressure-response.md). Its field-dependent surface cost and its local-response consequences keep their own proof and scope; they are not assumptions of (PL2)--(PL33).

The present result uses the actual DCP inequality to obtain covariance mass at the exact pressure length, with a quantified amplitude loss. Closing that loss still requires an estimate beyond the current pressure envelope and reflected-current bounds. In particular the following remain unpaid:

* a positive uniform or suitable subsequential lower bound for Q(h);
* a positive limiting single-pin nonlinear budget;
* a useful density statement for records satisfying the finite-scale condition in (PL33);
* a fixed pure-power normalization and uniqueness or conformal covariance of a non-Gaussian field limit.

Only this new note was written by this continuation. Earlier unit notes, other units, frozen sources, and the remote repository were not modified.
