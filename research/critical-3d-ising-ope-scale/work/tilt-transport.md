# Positive transport of the finite quadratic loss

This note continues the same finite quadratic perturbation as [quadratic-tilt-response](quadratic-tilt-response.md). It proves an exact positive Duhamel representation, an explicit rank-one propagator, and a decomposition of the variance loss into two nonnegative integrals. It also identifies exactly why these positive statements do not give a sign to the mixed response used in the critical target. No source, exit law, or normalization is changed during the perturbation.

## 1. The exact transport equation

Use the notation of (Q1)–(Q6). Thus \(M=w^{\mathsf T}\sigma\), \(w\ge0\),
\[
C_s=\langle\sigma\sigma^{\mathsf T}\rangle_s,
\quad f=C_0w,
\quad v=w^{\mathsf T}C_0w,
\quad Q_s(i,j)=-\kappa_{4,s}(\sigma_i,\sigma_j,M,M).
\]
The matrix is restricted to a finite site set containing every source in the calculation. The full Ising law, rather than an assertion about its finite marginal being a pair-interaction model, supplies
\(Q_s\succeq0\) by DSS and \(Q_s(i,j)\ge0\) by Lebowitz. These inputs and their free-volume passage were proved in the preceding note.

For \(0\le s<1/v\), put
\[
C_s^{\rm G}=C_0+\frac{s}{1-sv}ff^{\mathsf T},
\quad E_s=C_s^{\rm G}-C_s,
\quad f_s=C_sw,
\quad g_s=C_s^{\rm G}w=\frac f{1-sv}.
\]
Both Riccati equations are exact:
\[
(C_s^{\rm G})'=g_sg_s^{\mathsf T},
\qquad C_s'=f_sf_s^{\mathsf T}-\frac12Q_s.
\]
Define
\[
a_s=\frac{g_s+f_s}{2},\qquad A_s=a_sw^{\mathsf T},
\qquad
\alpha_s=w^{\mathsf T}a_s
=\frac12\left[\frac v{1-sv}+V(s)\right],
\quad V(s)=\langle M^2\rangle_s.
\tag{TR1}
\]
Because \(g_s-f_s=E_sw\), subtraction gives
\[
\boxed{E_s'=A_sE_s+E_sA_s^{\mathsf T}+\frac12Q_s,
\qquad E_0=0.}
\tag{TR2}
\]
The midpoint in (TR1) is necessary for this symmetric expression. There is no approximation of \(C_s\) by its Gaussian envelope.

## 2. Explicit rank-one propagator

For \(0\le t\le s<1/v\), let
\[
p(s,t)=\exp\left(\int_t^s\alpha_u\,du\right),
\qquad
b(s,t)=\int_t^s p(u,t)a_u\,du.
\tag{TR3}
\]
Then the fundamental solution of \(\partial_s\Phi(s,t)=A_s\Phi(s,t)\) is
\[
\boxed{\Phi(s,t)=I+b(s,t)w^{\mathsf T}.}
\tag{TR4}
\]
Indeed \(1+w^{\mathsf T}b(s,t)=p(s,t)\), and consequently
\[
\partial_s\Phi=p(s,t)a_sw^{\mathsf T}
=a_sw^{\mathsf T}(I+b(s,t)w^{\mathsf T}).
\]
In particular \(\Phi(s,t)\) is entrywise nonnegative. The coefficients are explicit in the quadratic partition function
\(Z(s)=\langle e^{sM^2/2}\rangle_0\): since
\((\log Z)'=V/2\),
\[
\boxed{p(s,t)=
\sqrt{\frac{1-tv}{1-sv}}\,\frac{Z(s)}{Z(t)}.}
\tag{TR5}
\]
The already proved bound \(V(u)\le v/(1-uv)\) implies
\[
1\le p(s,t)\le\frac{1-tv}{1-sv}.
\tag{TR6}
\]

Variation of constants in (TR2) now gives the exact positive representation
\[
\boxed{
E_s=\frac12\int_0^s
\Phi(s,t)Q_t\Phi(s,t)^{\mathsf T}\,dt.
}
\tag{TR7}
\]
One can verify (TR7) directly by differentiation, including its upper-end term \(Q_s/2\). Every integrand is positive semidefinite and entrywise nonnegative. Thus (TR7) proves both orders of positivity of \(E_s\) without using matrix inverses.

For a frozen linear source \(X=x^{\mathsf T}\sigma\), write
\[
\beta_X(s,t)=x^{\mathsf T}b(s,t).
\]
The action on source coefficients is particularly simple:
\[
\Phi(s,t)^{\mathsf T}x=x+\beta_X(s,t)w,
\qquad
E_s(X,Y)=\frac12\int_0^s
Q_t(X+\beta_XM,Y+\beta_YM)\,dt.
\tag{TR8}
\]
Here \(Q_t(X,Y)=-\kappa_{4,t}(X,Y,M,M)\); the two last slots always contain the original \(M\). Positive sources remain positive under this transport. If \(X\ge0\) has initial crossed gain \(F_X=1\), then
\[
0\le\beta_X(s,t)\le\frac{s-t}{1-sv}.
\tag{TR9}
\]
For the upper bound use \(x^{\mathsf T}a_u\le(1-uv)^{-1}\) and (TR6), and integrate \((1-tv)(1-uv)^{-2}\).

## 3. What happens to a zero initial crossed gain

Let \(R=U-U_{\rm out}\), with the original two positive sources of initial gain one. The Gaussian part of \(a_u\) has zero pairing with \(R\), so
\[
\boxed{\beta_R(s,t)=\frac12\int_t^s p(u,t)F_R(u)\,du,
\qquad F_R(u)=\langle RM\rangle_u.}
\tag{TR10}
\]
Initial gain zero does not force \(F_R(u)=0\) at positive tilt. In fact
\[
F_R'(u)=V(u)F_R(u)-\frac12Q_u(R,M),
\qquad F_R(0)=0,
\tag{TR11}
\]
and the mixed quantity on the right has no known sign. At fixed finite lattice parameters,
\[
\beta_R(s,0)=-\frac{s^2}{8}Q_0(R,M)+O(s^3).
\tag{TR12}
\]
The initial crossed gain of the transported source is \(v\beta_R(s,t)\), generally nonzero. Projecting source space back to zero initial gain removes this transport exactly: with
\[
\Pi_0x=x-\frac{f^{\mathsf T}x}{v}w,
\]
one has \(\Pi_0\Phi(s,t)^{\mathsf T}r=r\) whenever \(f^{\mathsf T}r=0\). The rank-one addition cannot be retained as a free positive improvement after discarding its crossed-gain change.

There is a uniform bound on this change. By (Q4), both \(F_U(u)\) and \(F_{U_{\rm out}}(u)\) lie in \([1,(1-uv)^{-1}]\). Hence
\[
|F_R(u)|\le\frac{uv}{1-uv},
\]
and, with \(\lambda=sv\),
\[
\boxed{
v|\beta_R(s,0)|
\le\frac12\left[\frac1{1-\lambda}+
\log(1-\lambda)-1\right]
=\frac{\lambda^2}{4}+O(\lambda^3).
}
\tag{TR13}
\]
The exact bound follows by integrating \(q/(1-q)^2\) from zero to \(\lambda\). For a fixed positive \(\lambda\), it is a fixed error budget, not \(o_R(1)\).

An elementary nearest-neighbor example shows that the gain change really occurs. On the four-site path \(0-1-2-3\), take \(\tanh\beta=1/5\),
\[
M=\sigma_1+2\sigma_2,\quad
F_0=7/25,\quad F_3=11/25,\quad
R=\sigma_0/F_0-\sigma_3/F_3.
\]
Put \(z=\tanh(2s)\). Since \(M^2/2=5/2+2\sigma_1\sigma_2\), direct two-spin reweighting gives
\[
\boxed{F_R(s)=\frac{72}{77}\frac{z}{1+z/5}>0
\quad(s>0).}
\tag{TR14}
\]
To verify the numerator, \(M\sigma_1\sigma_2=\sigma_2+2\sigma_1\), so its gains at sites zero and three are respectively \(11/25\) and \(7/25\). Their normalized difference is \(11/7-7/11=72/77\). Thus zero initial gain need not be preserved even on a finite nearest-neighbor path with disjoint readout and comparison supports.

## 4. A stronger positive variance-loss decomposition

Let
\[
q_t=Q_t(M,M)>0,\qquad
Q_t^\perp(X,Y)=Q_t(X,Y)-
\frac{Q_t(X,M)Q_t(Y,M)}{q_t}.
\tag{TR15}
\]
The positivity of \(q_t\) follows already from the diagonal entries:
\(q_t\ge2\sum_iw_i^2\langle\sigma_iM\rangle_t^2>0\).
This permits division at each fixed source scale; no uniform lower bound on \(q_t/v_R^2\) is claimed. Its positivity alone supplies no macroscopic physical weight.
By matrix Cauchy–Schwarz, \(Q_t^\perp\) is positive semidefinite and annihilates \(M\). Put
\[
\gamma_X(s,t)=\beta_X(s,t)+\frac{Q_t(X,M)}{q_t}.
\]
Completing the square in (TR8) gives
\[
\boxed{
E_s(X,Y)=\frac12\int_0^s Q_t^\perp(X,Y)\,dt
+\frac12\int_0^s q_t\gamma_X(s,t)\gamma_Y(s,t)\,dt.
}
\tag{TR16}
\]
This is an exact sum of two positive semidefinite bilinear forms. All transport additions disappear from the first term because \(Q_t^\perp(M,\cdot)=0\).

For the zero-initial-gain source \(R\), the Gaussian envelope has unchanged variance in that direction. Therefore
\[
\boxed{
\langle R^2\rangle_0-\langle R^2\rangle_s
=\frac12\int_0^s Q_t^\perp(R,R)\,dt
+\frac12\int_0^s q_t\gamma_R(s,t)^2\,dt
\ge\frac12\int_0^s Q_t^\perp(R,R)\,dt.
}
\tag{TR17}
\]
This resolves the nonnegative loss (Q17) into two actual Ising response integrals. It is stronger than the sign of that loss alone.

For the required mixed response, however, the same exact formula reads
\[
s\mathcal T_\lambda
=\frac12\int_0^s Q_t^\perp(R,U)\,dt
+\frac12\int_0^s q_t\gamma_R(s,t)\gamma_U(s,t)\,dt.
\tag{TR18}
\]
For positive \(U\), \(\gamma_U\ge0\), but neither \(\gamma_R\) nor the mixed entry \(Q_t^\perp(R,U)\) has a sign. Replacing either term by the corresponding positive square would change the observable being estimated.

## 5. Exact mixed-sign obstruction even with preserved gain

The obstruction is not only the change of gain in (TR10). Consider the six-site nearest-neighbor path \(0-1-2-3-4-5\), again with \(\theta=\tanh\beta=1/5\), and keep
\[
M=\sigma_0+\sigma_5,\quad
U=\frac23\frac{\sigma_1}{F_1}
  +\frac13\frac{\sigma_4}{F_4},\quad
V=\frac{\sigma_2}{F_2},\quad R=U-V.
\tag{TR19}
\]
Here \(V\) is a positive comparison source, not a native harmonic exit source. This example tests an inference from positive transport and matched gains alone; it is not a counterexample to the critical geometric target.

For a free Ising path, edge variables are independent, with mean \(\theta\). Hence, for ordered indices,
\[
\langle\sigma_i\sigma_j\rangle=\theta^{j-i},
\qquad
\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle
=\theta^{b-a+d-c}\quad(a\le b\le c\le d),
\]
including repeated indices after cancellation. These identities give
\[
F_1=F_4=\frac{126}{625},\quad F_2=\frac6{125},\quad
c=\langle\sigma_0\sigma_5\rangle=\frac1{3125},\quad
v=2(1+c)=\frac{6252}{3125}.
\]
Writing \(\eta_{ij}=\operatorname{Cov}(\sigma_i\sigma_j,M^2)/(2F_iF_j)\), one obtains
\[
\eta_{12}=\frac{10}{63},\qquad
\eta_{24}=\frac{52}{63},\qquad
\eta_{14}=\frac{62}{63}.
\tag{TR20}
\]
Thus both \(U,V\) have gain one, but
\[
\frac12Q_0(U,U)=\frac{319}{567},\qquad
\frac12Q_0(V,U)=\frac{13}{21},\qquad
\boxed{\frac12Q_0(R,U)=-\frac{32}{567}.}
\tag{TR21}
\]
For example the last expression is
\(\frac23\eta_{12}+\frac13\eta_{24}-\frac49\eta_{14}\).

The finite tilt can also be computed exactly. Set \(P=\sigma_0\sigma_5\) and \(z=\tanh s\). Since \(M^2/2=1+P\), for any observable \(A\),
\[
\langle A\rangle_s-\langle A\rangle_0
=\frac{z}{1+cz}\operatorname{Cov}_0(A,P).
\tag{TR22}
\]
The identity \(MP=M\) implies
\[
F_X(s)=\frac{1+z}{1+cz}F_X(0)
\]
for every linear \(X\). In particular \(F_R(s)=0\) at every tilt, \(\beta_R(s,t)=0\), and (TR11) gives \(Q_t(R,M)=0\). Both magnetic terms in the mixed transport integrand therefore vanish identically. Nevertheless,
\[
\boxed{
E_s(R,U)=-\frac{32}{567}\frac{\tanh s}{1+c\tanh s}<0,
\qquad
E_s(R,R)=\frac{184}{567}\frac{\tanh s}{1+c\tanh s}>0.
}
\tag{TR23}
\]
The formulas hold throughout \(0<s<1/v\), the interval of the Gaussian envelope. To check the second coefficient, use
\(Q_0(R,R)/2=319/567+1-2(13/21)=184/567\).
Equivalently, the mixed integrand itself is
\[
Q_t^\perp(R,U)=Q_t(R,U)
=-\frac{64}{567}
\frac{\operatorname{sech}^2t}{(1+c\tanh t)^2}<0.
\tag{TR24}
\]
Thus the positive Duhamel representation, including exact preservation of zero gain, can coexist with a strictly negative mixed response at every positive perturbation size. Rescaling \(M\) to unit mass only rescales the raw tilt parameter and the unit-gain sources; it does not change this sign conclusion.

## 6. The remaining critical inequality

For the actual native sources, the new exact expression for the unproved directional loss is (TR18). The physical comparison in [tilt-binder-transfer, (BT22)](tilt-binder-transfer.md) now permits the finite-response test (BT27) without the earlier additive Taylor threshold: a uniform positive average of the positive parts would suffice. Such a lower bound for the two-term mixed integral remains unproved. The positive variance integral (TR17) cannot replace that mixed lower bound. The path calculation does not rule out additional control specific to the critical native exit geometry; it rules out deriving that control from positive transport, DSS, and matched crossed gains alone.

All transport formulas hold at every temperature where the underlying zero-field ferromagnetic state and finite readout are defined. Free thermodynamic limits are taken at fixed lattice scale and fixed tilt; thereafter fix \(\rho>0\) and \(0<\lambda<1\), put \(s=\lambda/v_R\), and let \(R\) grow along the inherited critical SQ records. Exact criticality still enters through those arbitrarily large records and their unsuppressed physical weight, not through the transport algebra. At fixed \(\beta<\beta_c\), the finite-step gain bound (Q4) still cannot restore the exponentially small original separated-source weight when \(R\gg\xi_\beta\).

The same \(M_R\) appears throughout (TR1)–(TR18). No estimate comparing these mixed integrals after \((r,R)\mapsto(2r,2R)\) has been proved. In particular, neither a fixed \(\lambda\) budget nor the positive decomposition can be silently iterated into an arbitrarily long critical contraction.
