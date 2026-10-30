# Growing full-record windows and the nearest-zero threshold

Date: 2026-10-31. Baseline: main 0b694f82f94ccf06d879eb2dff1333cb76fb99a2.
The complete unit ENTRY.md was reread. Other units are read-only.

## Theorem

For a finite free zero-field ferromagnetic pair Ising law, let
[
X=sum_iw_isigma_i,quad 0<v=mu X^2le1,quad
K=-kappa_4(X),quad W=sum_iw_i,
]
[
c_i=mu(Xsigma_i),quad M=max_i c_i,quad
mathfrak b=sum_{ij}w_iw_jG_{ij}^2.
]
Let Q_t be the independent Poisson record of rates w_i. Let P_t be the exact terminal-field record: first sample the spin law proportional to exp(tX), then run rates 2w_i on plus sites. On the complete count record,
[
rac{dP_t}{dQ_t}=2^{N_t}mu(sigma_{A_t}=+)e^{-F(t)},
qquad F(t)=logmu e^{tX}.
	ag{GR1}
]

Retain time, all counts and arrival times, and the three ordered microscopic response marks. Let M_Q^T and M_P^T denote the ordinary and terminal-field cumulative response measures with the exact ordinary single-pin denominator. If
[
Tge1,quad MWle A,quad
arepsilon_T:=mathfrak bT^2+MT^3le1/16,
]
then
[
oxed{
rac{|M_P^T-M_Q^T|_1}{KT^2}
le C_Aleft[
sqrt{mathfrak bT^2+MT^3}+rac{M^2}{K}T^2
ight].
}
	ag{GR2}
]

For the prescribed critical variance-one source, write the Lee--Yang product
[
F_R(t)=sum_jlog(1+a_{R,j}t^2),qquad
b_R=max_ja_{R,j},
]
and set
[
T_R=c/sqrt{b_R},qquad 0<c<sqrt3,qquad
Lambda_R=W_Rb_R^{3/2}.
]
Normalize the two cumulative response measures by their own masses. Then
[
oxed{
d_{m TV}(widehat M_{P,R}^{T_R},widehat M_{Q,R}^{T_R})	o0
iff Lambda_R	oinfty.
}
	ag{GR3}
]
If (Lambda_R	o0), the total variation tends to one.

## Proof mechanism

For a pin set A define
[
z(A)=-kappa_{3,mu_A}(X),qquad
K_0(A)=sum_iw_i
rac{-kappa_{3,mu_A}(X,X,sigma_i)}{1+mu_Asigma_i}.
]
Let
[
r(t)=E_{Q_t}K_0(A_t),quad q(t)=E_{Q_t}z(A_t),
quad g(t)=-F'''(t).
]
Existing finite identities give
[
0le I(t):=int_0^tr(s)dsle v-F''(t)le Kt^2/2
	ag{GR4}
]
and scalar comparison errors of order MKt^3+M^2t^2.

The complete-record likelihood satisfies
[
log E_{Q_t}(dP_t/dQ_t)^2
le t^3alpha+rac{t^2mathfrak b}{(1-tM)^2}
+rac{2t^6alpha^2}{(1-tM)^4},
quad alphale vM.
	ag{GR5}
]
Thus under the stated window its variance is O((arepsilon_T)).

The fixed-window monotone-shortfall calculation leaves one integrated positive-production term. Introduce
[
Omega_T(s)=s^2psi(s/T),
]
where (psi=1) on [0,1], decreases linearly to zero on [1,2], and vanishes afterwards. Integration by parts yields
[
int_0^Ts^2p(s)ds
le[8T+12MWT^3+54MT^2]I(2T)
+rac52Malpha T^3,
	ag{GR6}
]
where p(s) is the positive jump rate of z. This avoids any pointwise terminal-rate assumption.

Combining (GR5)--(GR6) with the exact shortfall identity
[
|L-1|=(L-1)+2(1-L)_+
]
preserves signed scalar cancellation until the response-weighted covariance is controlled. This proves (GR2).

## Count separation at the root clock

The Lee--Yang product gives
[
12b_R^2le B_Rle6b_R,qquad
F_R'(t)gerac{t}{1+b_Rt^2}.
	ag{GR7}
]
The critical source estimates include
[
1le M_RW_Rle A_f,quad
W_R^2asymp_fR^3/chi_R,quad
mathfrak b_Rle C_fchi_R^{-1/2},quad
M_R^2/B_R	o0.
	ag{GR8}
]
Also
[
mathfrak b_RW_R^{2/3}le C_fR^{-1/9}	o0.
	ag{GR9}
]
If (Lambda_R	oinfty), (GR2) and the paid response mass prove the forward direction of (GR3).

For the converse, exact response-selected count identities are used. For a fixed pin observable f,
[
E_{Q_t}[(N_t-Wt)f]=tq_f'(t),
]
[
E_{P_t}[(N_t-t(W+F'(t)))f]=tp_f'(t).
	ag{GR10}
]
After smooth time integration all derivatives fall on the cutoff. The deterministic count centers differ by tF'(t). Against the ordinary fluctuation scale (sqrt{Wt}), this shift becomes visible at (tasymp W^{1/3}).

With a smooth cutoff in t/T, the statistic
[
Z=arphi(t/T)rac{N_t-Wt}{sqrt{WT}}
]
has bounded second moments under both normalized response laws, while their means differ by
[
a_csqrt{T^3/W}+o(1).
]
Cauchy--Schwarz therefore gives
[
d_{m TV}ge c_crac{T^3/W}{1+T^3/W}.
	ag{GR11}
]
At (T=T_R), (T_R^3/W_R=c^3/Lambda_R). Hence total variation can vanish only when (Lambda_R	oinfty). If (Lambda_R	o0), a threshold event based on
[
N_t-W_Rt>	frac12tF_R'(t)
]
separates the two normalized response laws with probability tending to one.

## Scope

This theorem determines the strong full-record comparison criterion, not the critical asymptotic of (Lambda_R). It proves no Binder floor, no fixed positive response amplitude, no pure power, and no conformal limit. Concurrent scalar clock and history-transport theorems are compatible with the full-record separation proved here.
