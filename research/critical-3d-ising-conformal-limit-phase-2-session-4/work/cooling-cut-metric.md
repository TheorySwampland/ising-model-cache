# Complete-cut obstruction for the full cooling score

Date: 2026-10-31. Baseline: main 0b694f82f94ccf06d879eb2dff1333cb76fb99a2.
The complete unit ENTRY.md was reread. This note gives a limitation of the existing transport certificate, not a lower bound on the true screening cost.

## Physical metric

Along a decreasing physical internal-coupling path (J_e(s)), let
[
r_e(s)=-J_e'(s)ge0,qquad
p_e=1-e^{-2J_e}.
]
For source f, let
[
V_f(J)=f^{mathsf T}G_{D,J}^{m free}f.
]
The existing bond-score theorem uses
[
K(J,r)=
4sum_erac{r_e^2}{p_e}
+rac12operatorname{tr}(A_rGA_rG)
+(A_rm)^{mathsf T}G(A_rm).
	ag{C1}
]
With reference variance (V_{m ref}), define
[
mathfrak L_f(J)
=
int_0^1
sqrt{rac{V_f(J(s))}{V_{m ref}}}
sqrt{K(J(s),r(s))},ds.
	ag{C2}
]
The proved screening transport is bounded by a constant times this length.

## Exact bond-noise coordinate

Introduce
[
	heta(J)
=
int_0^Jrac{2du}{sqrt{1-e^{-2u}}}
=
2operatorname{arcosh}(e^J).
	ag{C3}
]
Then
[
-rac d{ds}	heta(J_e(s))
=
rac{2r_e(s)}{sqrt{p_e(s)}}.
]
Since free source variance decreases under cooling,
[
oxed{
mathfrak L_f(J)
ge
sqrt{rac{V_f(J(1))}{V_{m ref}}}
left[
sum_e
(	heta(J_e(0))-	heta(J_e(1)))^2
ight]^{1/2}.
}
	ag{C4}
]
Linear interpolation in the theta-coordinates attains the minimum for the noise term. Cooling order and speed cannot improve it.

The same floor is present in the actual complete bond score
[
L_r=sum_e(2r_e/p_e)omega_e.
]
Conditional bond independence gives
[
oxed{
operatorname{Var}(L_r)
ge2(1-p_c)sum_erac{r_e^2}{p_e},
qquad p_c=1-e^{-2eta_c}.
}
	ag{C5}
]

## Complete annular cuts

Take (D=B_{2R}), source (f={f1}_{B_R}), and (V_{m ref}=V_R). Start with all internal couplings (eta_c), leaving every physical exterior coupling fixed.

A complete endpoint disconnection of (B_R) from the exterior must zero at least ((2R+1)^2) distinct internal edges: the straight rays from one inner face to the corresponding outer face are edge-disjoint.

At the endpoint
[
V_f(J(1))ge |B_R|asymp R^3,
]
so (C4) yields
[
oxed{
mathfrak L_R(J)
ge csqrt{rac{R^5}{V_R}}.
}
	ag{C6}
]
If the target second-moment scaling
[
V_Rle CR^{6-2Delta_sigma},
qquad Delta_sigma>1/2
]
holds, then
[
oxed{
mathfrak L_R(J)
ge cR^{Delta_sigma-1/2}	oinfty.
}
	ag{C7}
]
This is a restriction on this proof certificate in the requested non-mean-field regime, not a contradiction of the desired theorem.

If every bond with both endpoints in (B_R) remains at (eta_c), the adopted critical free-box variance-capture estimate gives
[
V_f(J(s))ge c_0V_R.
]
Then every complete cut retaining the critical core has
[
oxed{mathfrak L_R(J)ge cR.}
	ag{C8}
]
A fixed-decrement separating barrier has the same order. More generally, if a collar contains (cR^2ell) bonds weakened by at least (delta), then
[
oxed{
mathfrak L_R(J)ge cdelta Rsqrtell.
}
	ag{C9}
]

## Why the obstruction is not physical

For a one-site wired indicator (I_x), write (m(s)=E_sI_x). Project the centered full score onto (I_x). Direct Bernoulli conditioning gives
[
oxed{
operatorname{Var}(E[L_rmid I_x])
=
rac{m'(s)^2}{m(s)(1-m(s))}.
}
	ag{C10}
]
If the endpoint disconnects x, the projected Fisher length is
[
2arcsinsqrt{m(0)}lepi.
	ag{C11}
]
Thus a divergent complete-score certificate can coexist with bounded information in the actual observation.

For a block spin source
[
F=sum_xf_xsigma_x,qquad
X=F/sqrt{V_{m ref}},
]
add an independent (Zsim N(0,1)) and observe (Y=X+Z). Let
[
E_r=sum_{e=uv}r_esigma_usigma_v.
]
Differentiating the finite Gaussian-mixture density gives
[
oxed{
I_s=
operatorname{Var}_s(E_s[E_rmid Y]).
}
	ag{C12}
]
Since (operatorname{Var}Yle2),
[
-rac d{ds}mu_sX
=
operatorname{Cov}_s(Y,E_s[E_rmid Y])
lesqrt2sqrt{I_s}.
]
At a complete-cut endpoint (mu_1X=0),
[
oxed{
rac{mu_0F}{sqrt{V_{m ref}}}
le
sqrt2int_0^1sqrt{I_s},ds.
}
	ag{C13}
]
A uniform bound on this source-projected information length would directly control the ordinary boundary mean.

Replacing the projection by the full spin-energy variance loses the gain. In the cubic physical graph,
[
operatorname{Var}(E_r)
ge operatorname{sech}^2(6eta_c)sum_e r_e^2,
]
and every complete cut satisfies
[
oxed{
int_0^1sqrt{operatorname{Var}(E_{r(s)})},dsge cR.
}
	ag{C14}
]

## Consequence

Optimizing the existing complete-score metric cannot produce a bounded complete-cut certificate. The viable next routes are a controlled soft endpoint, a sharper source-specific screening entropy, or a direct bound on the projected information in (C12).

No ordinary boundary-mean estimate, Binder floor, pure-power normalization, or conformal limit is proved here.
