# Zero-bond creation and retained thermal transfer

Date: 2026-10-31. Baseline: main 0b694f82f94ccf06d879eb2dff1333cb76fb99a2.
The complete unit ENTRY.md was reread.

## Setup

Let H be a finite zero-field pair-ferromagnetic graph and
[
X=sum_iw_isigma_i,quad
v=mu_HX^2>0,quad K=-kappa_{4,H}(X).
]
Set
[
c_i=mu_H(Xsigma_i),quad
b_i=-kappa_{4,H}(X,X,X,sigma_i),quad
d_{ij}=-kappa_{4,H}(X,X,sigma_i,sigma_j).
]
Under the original sourced-plus-vacuum double-current law Q, let C be the complete marked component and D=H minus C. Put
[
v_D=mu_DX_D^2,quad delta_C=v-v_D,
]
[
r_{ij}=G_H(i,j)-{f1}_{{i,jin D}}G_D(i,j),
quad r_i=c_i-c_i^D.
]
The exact component identities are
[
E_Qr_i=b_i/(2v),qquad
E_Qr_{ij}=d_{ij}/(2v),qquad
E_Qdelta_C=K/(2v).
	ag{Z1}
]

Fix distinct u,v and add a labelled bond of coupling s, initially zero, while keeping the source fixed.

## Positive creation measure

The right derivative of the normalized component law has the form
[
oxed{
dot Q(C)=
u_{uv}(C)
-Q(C)left(2r_{uv}(C)+rac{mathcal T_{uv}}vight),
}
	ag{Z2}
]
where
[
mathcal T_{uv}=operatorname{Cov}_H(X^2,sigma_usigma_v)
=2c_uc_v-d_{uv},
]
and (
u_{uv}) is a positive finite measure satisfying
[

u_{uv}(1)=2c_uc_v/v.
	ag{Z3}
]

If (c_uc_v>0), normalize (
u_{uv}) as follows. Choose independent source endpoints with laws
[
p_u(a)=w_aG_H(a,u)/c_u,qquad
p_v(b)=w_bG_H(b,v)/c_v.
]
Given them, sample independent original currents of boundaries
(a	riangle u) and (b	riangle v). Let (C_u,C_v) be their anchor components and set (widehat C=C_ucup C_v). Then
[
oxed{

u_{uv}(A)=rac{2c_uc_v}{v}E A(widehat C).
}
	ag{Z4}
]
The anchor components may be distinct. The union is not substituted for the original one-component deletion law.

The proof removes the unique first-order uv-current from the differentiated record and applies the switching lemma to the two resulting source allocations. All repeated marks and current multiplicities are retained.

## Exact loss payment

Define
[
Delta d_{uv}
=d_{uv}-{f1}_{{u,vin D}}
[-kappa_{4,D}(X_D,X_D,sigma_u,sigma_v)]ge0.
]
The fixed-Q ghost identity with fields (hX+ssigma_u+tsigma_v) gives the coefficient identity
[
rac{kappa_{6,H}(X,X,X,X,sigma_u,sigma_v)}{2v}
=
E_Q[Delta d_{uv}+2delta_Cr_{uv}+4r_ur_v].
	ag{Z5}
]
Differentiating (K) in the new bond gives
[
partial_{uv}K
=
4(c_ub_v+c_vb_u)
-kappa_{6,H}(X,X,X,X,sigma_u,sigma_v)ge0.
	ag{Z6}
]
Differentiating (E_Qv_D=v-K/(2v)) through (Z2), and combining with (Z5)--(Z6), yields
[
oxed{

u_{uv}(delta)
=rac{c_ub_v+c_vb_u}{v}-2E_Q(r_ur_v)ge0.
}
	ag{Z7}
]
Moreover
[
oxed{
2
u_{uv}(delta)
=
E_QDelta d_{uv}
+2E_Q(delta_Cr_{uv})
+rac{partial_{uv}K}{2v}.
}
	ag{Z8}
]
Therefore the retained thermal response satisfies
[
oxed{
|E_Qmathcal T_{uv,D}-mathcal T_{uv}|
le
u_{uv}(delta)
le(c_ub_v+c_vb_u)/v.
}
	ag{Z9}
]
This holds for an absent virtual bond and for an existing positive bond.

## Deterministic pair profiles

Let (alpha_{uv}ge0) be deterministic weights on distinct unordered pairs and
[
L_i(alpha)=sum_{j
e i}alpha_{ij}c_j.
]
If
[
L_i(alpha)le Aw_i
quadhbox{for all }i,
	ag{Z10}
]
then summing (Z7)--(Z9) gives
[
oxed{
|E_Qmathcal T_{alpha,D}-mathcal T_alpha|
le AK/v.
}
	ag{Z11}
]
For the prescribed critical compact source and bounded-range positive-core profile
(alpha_{uv}=c_u^infty c_v^infty), the existing source estimates yield
[
Ale C_fchi_R^2/R^3.
]
After finite free exhaustion,
[
oxed{
|E_Qmathcal T_{alpha,D}-mathcal T_{alpha,infty}|
le C_f(chi_R^2/R^3)B_R.
}
	ag{Z12}
]

## Palm refinement and the remaining connector dependence

The normalized two-anchor law has the exact loss decomposition
[
oxed{
Edelta_{widehat C}
=
rac12{E_Q[delta_Cmid I_u=1]+E_Q[delta_Cmid I_v=1]}
+rac v2E_Qleft(rac{r_u}{c_u}-rac{r_v}{c_v}ight)^2.
}
	ag{Z13}
]
There is also an exact visit moment
[
oxed{

u_{uv}(I_x)
=
rac{2c_x}{v}{c_uG_H(x,v)+c_vG_H(x,u)}
-2E_Q(r_{xu}r_{xv}).
}
	ag{Z14}
]

If P is a simple positive-bond path from u to v, then for every increasing component observable (Age0),
[
oxed{

u_{uv}(A)
le
2left[prod_{ein P}coth(J_e/2)ight]
min_{xin P}E_Q[A(C)I_x].
}
	ag{Z15}
]
This is proved by adding one current unit along P in the insertion color and using the exact parity-conditioned Poisson factor.

The deterministic theorem does not insert the connector event (I_x). Define
[
F_x=E_Q(delta_CI_x)=c_xb_x/v-E_Qr_x^2.
]
Then the selected retained thermal response obeys the exact derivative identity
[
oxed{
E_Q[I_xmathcal T_{uv,D}]
-rac{c_x^2}{v}mathcal T_{uv}
=

u_{uv}(delta I_x)
-2E_Q(delta_CI_xr_{uv})
-rac{mathcal T_{uv}}vF_x
-partial_{uv}F_x.
}
	ag{Z16}
]
Thus the zero-bond creation measure itself is paid. The remaining selected-star problem is a bound on (partial_{uv}F_x), or an equivalent joint visit/retained-response estimate.

## Scope

The occurrence-wise fourth-Ursell order is used only at its finite zero-field ferromagnetic scope. The mixed sixth coefficient needed above is obtained from the exact component identity. No uniform selected-star surplus, Binder floor, pure-power normalization, or conformal limit is proved.
