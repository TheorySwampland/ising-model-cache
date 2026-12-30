# Even reflection covariance and an actual half-boundary feedback bound

Date: 2026-10-27 (America/Los_Angeles). Ninth exploration batch, starting from main c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9. The repository AGENTS.md, the complete unit ENTRY.md, and magnetic-interface-01.md were read in full. The subsequently published session 2 interface-survival.md at 6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434 was also read in full. Only this new note is written. These are forward author derivations, without an independent-review or literature-priority claim.

## 1. What is proved, and what remains unpaid

The odd reflection sector in [magnetic-interface-01.md](magnetic-interface-01.md), (RC3)--(RC8), controls a gradient budget. A uniform magnetic source belongs to the even sector. Here the same inherited signed two-pin fourth-form theorem gives a different inequality on that sector, including at a nonnegative magnetic field.

For two identical finite ferromagnetic halves joined by matching bridges of coupling \(sJ\), let \(C_{H,h}\) be the connected covariance of the *isolated* half at its actual field. If \(F\) is its joining face, put
\[
q_h=J\|C_{H,h}|_{F\times F}\|_{\rm op},\qquad
B_0(h)=J\sum_{x\in F}m_{H,h}(x)^2,\qquad
Q_J=\frac{2J}{1-e^{-2J}}.
\tag{HB1}
\]
All these are actual finite-graph quantities. The complete magnetic pressure gained by joining the halves is denoted by \(\Delta_1(h)\). We prove
\[
\boxed{
q_h\le\bar q<Q_J
\quad\Longrightarrow\quad
0\le\Delta_1(h)\le C(J,\bar q)B_0(h).
}
\tag{HB2}
\]
Thus a half-boundary covariance gap transfers the actual half-boundary magnetization attenuation to the full cut pressure. It does not replace that magnetization by \(h\) times a zero-field susceptibility.

There is also an explicit estimate at the threshold \(q_h\le Q_J\), without a fixed gap. Write \(A=|F|\), \(b_H^2=A^{-1}\sum_Fm_{H,h}^2\), and suppose all the interpolating face means are at most \(M\). With \(\gamma_J=2e^{2J}\),
\[
\boxed{
\Delta_1(h)\le
\frac{JA}{\gamma_J-1}
\left[
\gamma_J M^{\,2-2/\gamma_J}b_H^{\,2/\gamma_J}-b_H^2
\right].
}
\tag{HB3}
\]
This follows from an actual \((1-s)^{-\gamma_J}\) feedback bound and an optimized terminal coupling strip. The exponent \(2/\gamma_J=e^{-2J}\) is not asserted to be optimal.

The covariance threshold is substantive. For every \(\bar q>Q_J\), Section 7 constructs finite pairwise ferromagnets with \(q_h<\bar q\) for which \(\Delta_1(h)/B_0(h)\) is unbounded. They are explicit paired Curie--Weiss graphs, not a counterexample in the critical nearest-neighbor model on \(\mathbb Z^3\).

For the original critical rectangular halves, this note does **not** prove either a uniform bound \(q_h<Q_{\beta_c}\) or the half-boundary magnetization estimate needed to make (HB2) or (HB3) of order \(A P(h)^{2/3}\). Those are precisely stated remaining hypotheses, not hidden consequences of homogeneous infrared bounds.

## 2. Finite law and the complete bridge-subset formula

Let \(H\sqcup\theta H\) be a finite vertex set, with reflected copies of arbitrary finite nonnegative internal couplings. There are no inter-half bonds other than
\[
\{x,\theta x\},\quad x\in F\subset H,
\qquad J_{x,\theta x}=sJ_x,\quad J_x>0,\quad 0\le s\le1.
\]
The physical fields are nonnegative and reflection invariant, \(h_x=h_{\theta x}\). Partition functions use the exponent
\(\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j+\sum_i h_i\sigma_i\).
All finite fields and couplings give full spin support.

Let \(Z_s(\mathbf h)\) and \(Z_H(\mathbf h)\) be the full and isolated-half partition functions. Define
\[
\begin{split}
F_s(\mathbf h)&=\log\frac{Z_s(\mathbf h)}{Z_s(0)},&
F_H(\mathbf h)&=\log\frac{Z_H(\mathbf h)}{Z_H(0)},\\
\Delta_s(\mathbf h)&=F_s(\mathbf h)-2F_H(\mathbf h).
\end{split}
\tag{HB4}
\]
Writing \(t_x=\tanh(sJ_x)\) and expanding every bridge factor gives the exact identity
\[
\begin{split}
Z_s(\mathbf h)
&=Z_H(\mathbf h)^2\prod_{x\in F}\cosh(sJ_x)\,
\mathcal Q_s(\mathbf h),\\
\mathcal Q_s(\mathbf h)
&=\sum_{S\subset F}
\left(\prod_{x\in S}t_x\right)
\langle\sigma_S\rangle_{H,\mathbf h}^{\,2},\\
\Delta_s(\mathbf h)&=\log\frac{\mathcal Q_s(\mathbf h)}
{\mathcal Q_s(0)}.
\end{split}
\tag{HB5}
\]
The two factors of each half moment arise from independent identical halves before joining. GKS makes every coefficient nonnegative; at zero field all odd-subset coefficients vanish. This retains the whole boundary spin law, not just its one-point means.

Let \(m_s(i)=\langle\sigma_i\rangle_{s,\mathbf h}\), \(C_s=C_{s,\mathbf h}\) be the physical connected covariance, and
\(\rho_x(s)=\langle\sigma_x\sigma_{\theta x}\rangle_{s,\mathbf h}\).
The already used GKS/GHS energy comparison (RC17) is
\[
0\le E_x(s,\mathbf h):=\rho_x(s,\mathbf h)-\rho_x(s,0)
\le m_s(x)^2.
\]
Consequently
\[
0\le\partial_s\Delta_s(\mathbf h)
=\sum_{x\in F}J_x E_x(s,\mathbf h)
\le B_s,\qquad
B_s:=\sum_{x\in F}J_xm_s(x)^2.
\tag{HB6}
\]
The upper bound follows by writing the energy increment as
\(C_{s,\mathbf h}(x,\theta x)-C_{s,0}(x,\theta x)+m_s(x)^2\);
GHS makes the connected covariance difference nonpositive. This is an inherited scalar inequality.

## 3. An even-sector covariance inequality at the actual positive field

Use the unitary even embedding
\[
U^+\mathbf e_i=(\mathbf e_i+\mathbf e_{\theta i})/\sqrt2,\qquad
C_s^+=(U^+)^{\mathsf T}C_sU^+,\qquad
D=\operatorname{diag}_F(J_x).
\tag{HB7}
\]
At \(s=0\), independence of the two halves gives \(C_0^+=C_{H,\mathbf h}\). The entries satisfy
\((C_s^+)_{ix}=C_s(i,x)+C_s(i,\theta x)\).

Fix an arbitrary signed even physical linear source \(Z\). Add a free ghost spin \(\tau\), fixed by reflection, with ferromagnetic couplings \(h_i\sigma_i\tau\). Let \(\mu=\langle Z\rangle_{s,\mathbf h}\) and use the signed ghost-linear source
\[
\widetilde Z=Z-\mu\tau.
\]
In the zero-field ghost law,
\[
E(\widetilde Z\tau)=0,\quad
E\widetilde Z^2=\operatorname{Var}_{s,\mathbf h}Z,\quad
g_i:=E(\widetilde Z\sigma_i)
=\operatorname{Cov}_{s,\mathbf h}(Z,\sigma_i).
\]
Reflection gives \(g_x=g_{\theta x}\). Although \(\mu\) depends on \(s\), its derivative contributes zero to \(E\widetilde Z^2\), by the displayed orthogonality.

Apply the inherited signed two-pin projection theorem, exactly the input in (RC3), in this augmented zero-field ferromagnet:
\[
\begin{split}
-\kappa_4(\widetilde Z,\widetilde Z,\sigma_x,\sigma_{\theta x})
&\ge
\frac{2\rho_x}{1-\rho_x^2}
(g_x^2+g_{\theta x}^2-2\rho_xg_xg_{\theta x})\\
&=\frac{4\rho_x}{1+\rho_x}g_x^2.
\end{split}
\tag{HB8}
\]
Thus differentiation with respect to the bridge coupling yields
\[
\partial_{J_{x,\theta x}}\operatorname{Var}_{s,\mathbf h}Z
=\kappa_4(\widetilde Z,\widetilde Z,\sigma_x,\sigma_{\theta x})
+2g_x^2
\le 2\frac{1-\rho_x}{1+\rho_x}g_x^2.
\]
For \(Z=Z_{U^+z}\), \(g_x=(C_s^+z)_x/\sqrt2\). Hence
\[
\boxed{
\partial_s C_s^+
\preceq C_s^+ T_s C_s^+,\qquad
T_s=\operatorname{diag}_F
\left(J_x\frac{1-\rho_x(s)}{1+\rho_x(s)}\right)
\preceq D.
}
\tag{HB9}
\]
All covariance matrices being inverted below are positive definite by full support. Multiplying by their inverses and integrating gives
\[
\boxed{
(C_s^+)^{-1}
\succeq C_{H,\mathbf h}^{-1}-\int_0^sT_u\,du
\succeq C_{H,\mathbf h}^{-1}-sD.
}
\tag{HB10}
\]
The first lower bound preserves the actual field-dependent bridge correlations.

GKS compares \(\rho_x(s)\) with the isolated zero-field bridge:
\(\rho_x(s)\ge\tanh(sJ_x)\). Therefore
\[
\boxed{
(C_s^+)^{-1}
\succeq C_{H,\mathbf h}^{-1}
-\operatorname{diag}_F\left(\frac{1-e^{-2sJ_x}}2\right).
}
\tag{HB11}
\]
An inverse upper bound for \(C_s^+\) is asserted only when the right-hand matrix is positive definite. For a half consisting of a single spin at zero field, (HB11) is an equality:
\((1+\tanh(sJ))^{-1}=(1+e^{-2sJ})/2\).

The ghost coefficient in \(\widetilde Z\) is generally negative. This proof uses the old signed fourth-form theorem, not an entrywise inequality applied to a signed vector. The direction of the Riccati inequality differs from the odd-sector dissipation in (RC5).

## 4. Keeping the actual half-boundary magnetization

GHS, with the physical fields fixed and nonnegative, gives for \(i\in H\)
\[
\begin{split}
\partial_s m_s(i)
&=\sum_{x\in F}J_x
\left[
\kappa_{3,s,\mathbf h}(\sigma_i,\sigma_x,\sigma_{\theta x})
+m_s(x)\{C_s(i,x)+C_s(i,\theta x)\}
\right]\\
&\le (C_s^+D m_s)_i.
\end{split}
\tag{HB12}
\]
This is a coordinatewise inequality. Let \(u_s=D^{1/2}m_s\ge0\), so \(B_s=\|u_s\|_2^2\). Multiplication by the nonnegative coordinates of \(D m_s\) gives
\[
B_s'\le2u_s^{\mathsf T}
\bigl(D^{1/2}C_s^+D^{1/2}\bigr)u_s.
\tag{HB13}
\]
This step is why an operator comparison suffices. We do not turn a Loewner inequality into an entrywise one.

Put
\[
K_h=D^{1/2}C_{H,\mathbf h}D^{1/2},\qquad
q_h=\|K_h\|_{\rm op}.
\]
For \(sq_h<1\), (HB10) and the convergent resolvent expansion give
\[
D^{1/2}C_s^+D^{1/2}
\preceq K_h(I-sK_h)^{-1},
\qquad
B_s'\le \frac{2q_h}{1-sq_h}B_s.
\]
Gronwall and (HB6) yield the useful elementary forms
\[
\boxed{
B_s\le\frac{B_0}{(1-sq_h)^2},\qquad
\Delta_s(\mathbf h)\le\frac{sB_0}{1-sq_h}
\quad(sq_h<1).
}
\tag{HB14}
\]
If \(B_0=0\), the same conclusions follow by the integrating-factor proof, without dividing by \(B_0\).

Now take equal bridge couplings \(J_x=J\), and set
\[
a_J(s)=\frac{1-e^{-2Js}}{2J},\qquad
Q_J=a_J(1)^{-1}.
\]
Then the matrix subtracted in (HB11) equals \(a_J(s)D\). Repeating the same argument proves
\[
\boxed{
\begin{split}
B_s&\le B_0\,\mathcal R_{J,q_h}(s),\\
\Delta_s(\mathbf h)&\le B_0\int_0^s\mathcal R_{J,q_h}(v)\,dv,\\
\mathcal R_{J,q}(s)
&=\exp\left(2\int_0^s\frac{q}{1-q a_J(u)}\,du\right),
\end{split}
\quad q_h a_J(s)<1.
}
\tag{HB15}
\]
Thus (HB2) holds with the explicit finite constant
\[
C(J,\bar q)=\int_0^1\mathcal R_{J,\bar q}(s)\,ds
\le \frac{e^L-1}{L},\qquad
L=\frac{2\bar q}{1-\bar q/Q_J}.
\tag{HB16}
\]
The expression at \(L=0\) is interpreted as 1. The exact integral in (HB16), rather than this rough upper estimate, retains the better constant.

For a uniform scalar field \(h\), GHS makes every entry of the nonnegative half covariance nonincreasing in \(h\). Perron monotonicity therefore makes \(q_h\) nonincreasing as well; a signed covariance comparison is not needed for this observation. A condition checked at \(\lambda h\) controls \(q_t\) throughout \(t\in[\lambda h,h]\). This is compatible with a terminal-field restriction of the positive response measure. It does not by itself estimate the very small-field part.

## 5. The threshold gives an explicit coupling-endpoint attenuation

Suppose \(J_x=J\) and \(q_h\le Q_J\). For \(0\le s<1\),
\[
\frac{q_h}{1-q_h a_J(s)}
\le \frac{2J}{e^{-2Js}-e^{-2J}}
=\frac{2Je^{2J}}{e^{2J(1-s)}-1}
\le\frac{e^{2J}}{1-s}.
\]
Consequently (HB15) gives
\[
B_s\le B_0(1-s)^{-\gamma_J},
\qquad \gamma_J=2e^{2J}.
\tag{HB17}
\]
Assume \(m_s(x)\le M\) on all face sites and all \(s\). Then \(B_s\le B_\infty:=JA M^2\). For any \(0<\delta\le1\), integrate (HB17) up to \(1-\delta\), and the latter elementary bound on the remaining strip:
\[
\boxed{
\Delta_1(\mathbf h)\le
\frac{B_0}{\gamma_J-1}
(\delta^{\,1-\gamma_J}-1)+\delta B_\infty.
}
\tag{HB18}
\]
If \(0<b_H\le M\), choose
\[
\delta=\left(\frac{B_0}{B_\infty}\right)^{1/\gamma_J}
=\left(\frac{b_H}{M}\right)^{e^{-2J}}.
\tag{HB19}
\]
Substitution proves (HB3). The zero-\(b_H\) case follows by taking \(\delta\downarrow0\); the zero-\(M\) case is trivial.

The endpoint-strip inequality itself is already used in session 2, (IS18)--(IS19), and in the concurrent terminal-window work. The new ingredient here is the actual half-field feedback estimate (HB17), which supplies its quantitative optimization. The width in (HB19) may tend to zero and is not replaced by a fixed positive width.

## 6. Exact scope for the critical reflection rectangles

Take the actual finite critical rectangles and their isolated halves from (RC9)--(RC22), with \(J=\beta_c\), a uniform \(h>0\), and \(M=M(h)\), the original homogeneous infinite-volume magnetization. GKS gives \(m_s(x)\le M(h)\). No homogeneous Fourier multiplier is assigned to a weakened rectangle or to a half.

For each particular cut, the following are rigorously sufficient estimates:
\[
\begin{array}{ll}
q_h\le\bar q<Q_{\beta_c},\quad b_H(h)^2\le C_0P(h)^{2/3}
&\Longrightarrow\quad \Delta_1(h)\le C A P(h)^{2/3},\\[2mm]
q_h\le Q_{\beta_c},\quad
M(h)^{\,2-e^{-2\beta_c}}b_H(h)^{\,e^{-2\beta_c}}
\le C_0P(h)^{2/3}
&\Longrightarrow\quad \Delta_1(h)\le C A P(h)^{2/3}.
\end{array}
\tag{HB20}
\]
Constants depend on the displayed fixed gap or on \(\beta_c,C_0\), respectively. If either set of hypotheses holds uniformly over the dyadic cuts in (RC22), their area-to-volume sum gives
\[
P(h)-F_L^{\rm f}(h)/L^3
\le C P(h)^{2/3}/L.
\tag{HB21}
\]
The same conclusion holds under the corresponding area-weighted summable versions of (HB20); uniform control of every cut is only a sufficient formulation.

Every current-insertion restriction used in (RC39) or session 2 (IS21) is a restriction of the positive cut response. Therefore a paid bound on the *whole* cut pressure in (HB20) also bounds its far-current part. This does not establish a pointwise survival estimate or estimate the supremal survival expression in (RC42) separately.

The actual original-state infrared estimate only gives a rough face bound \(q_h\le C\,\operatorname{diam}(H)\), through comparison of the finite half covariance with \(C/(1+|x-y|)\) and a two-dimensional face sum. It does not give (HB20). Likewise, the odd-sector trace budget controls reflection differences; it does not bound this even surface norm. The proof consequently stops before any claim of pressure noncollapse.

For comparison, session 2's complete [interface-survival.md](https://github.com/TheorySwampland/ising-model-cache/blob/6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/interface-survival.md), blob 19ae2cb12a87990f8b49a323af056e5c6fa7fc00, already pays weak coupling, scale-dependent small fields, near insertions, a strong-coupling endpoint strip, and the large-scale tail in (IS14)--(IS24). Its actual half-graph comparison (IS10) uses the zero-field half covariance and \(t\chi_{H,0}\). Those paid regions are not recounted as new here. The present distinct bound keeps \(m_{H,h}\) and \(C_{H,h}\) at the actual field, controls the full cut whenever its stated spectral condition holds, and identifies a sharp universal obstruction to extending that condition.

## 7. A finite pairwise obstruction above the universal threshold

Fix \(J>0\). For any proposed \(\bar q>Q_J\), choose
\[
\frac1{1+\tanh J}<\alpha<1,
\qquad
\frac{J}{1-\alpha}<\bar q.
\tag{HB22}
\]
This is possible because
\[
\frac{J}{1-(1+\tanh J)^{-1}}
=J(1+\coth J)=Q_J.
\]
Let \(H_N\) be the \(N\)-site complete graph with coupling \(\alpha/N\) on each distinct pair. Join two reflected copies by \(N\) matching bridges of coupling \(sJ\), and put the same field \(h\) on every physical spin. All graphs are finite ferromagnets with finite pair couplings. A concrete member of this parameter regime is \(J=(\log 3)/2\), \(\alpha=3/4\); the choice in (HB22) additionally places the whole family inside any prescribed enlarged window \(\bar q>Q_J\).

### 7.1 The isolated-half covariance stays uniformly below \(\bar q\)

For the half at zero field, the Hubbard integral represents the spins as conditionally independent with mean \(\tanh z\), where \(z\) has density proportional to
\[
\exp[-NU(z)],\qquad
U(z)=\frac{z^2}{2\alpha}-\log\cosh z.
\]
Integration by parts gives \(E[zU'(z)]=1/N\). Since
\(z\tanh z\le z^2\),
\[
Ez^2\le \frac{\alpha}{N(1-\alpha)}.
\]
If \(S_N=\sum_{i=1}^N\sigma_i\), its half susceptibility per site satisfies
\[
\chi_N:=\frac{\operatorname{Var}_{H_N,0}S_N}{N}
=1+(N-1)E\tanh^2z
\le\frac1{1-\alpha}.
\tag{HB23}
\]
Permutation invariance and nonnegative connected correlations make the all-ones vector a top eigenvector of the half covariance. GHS then gives, for all \(h\ge0\),
\[
m_N(h)\le h\chi_N,\qquad
q_{N,h}=Jm_N'(h)\le J\chi_N
\le\frac{J}{1-\alpha}<\bar q,
\qquad
B_{0,N}(h)\le \frac{JN}{(1-\alpha)^2}h^2.
\tag{HB24}
\]
Thus the proposed enlarged spectral window is satisfied uniformly in \(N\) and in the actual field.

### 7.2 The joined graph has a macroscopic even mode

At \(s=1,h=0\), the two-variable Hubbard density is proportional to
\(\exp[N\Phi(z_1,z_2)]\), where
\[
\Phi(z_1,z_2)=
-\frac{z_1^2+z_2^2}{2\alpha}
+\log\!\left[
2e^J\cosh(z_1+z_2)+2e^{-J}\cosh(z_1-z_2)
\right].
\tag{HB25}
\]
The Hessian at zero has even eigenvalue \(1+\tanh J-\alpha^{-1}>0\). Hence the origin is not a global maximizer. The function is coercive because the logarithm grows at most linearly in \(|z_1|+|z_2|\).

Every global maximizer has \(z_1,z_2\) nonzero and of the same sign. Indeed, if their signs differ, replacing one by its absolute value strictly increases the bracket in (HB25), since \(J>0\). A nonzero point on an axis is not stationary: the derivative in the other coordinate equals \(\tanh J\,\tanh z_i\ne0\). These observations also exclude every zero coordinate at a maximizer.

Conditional on \(z_1,z_2\), the \(N\) matched spin pairs are independent. Their common total mean is
\[
a(z_1,z_2)=
\frac{4e^J\sinh(z_1+z_2)}
{2e^J\cosh(z_1+z_2)+2e^{-J}\cosh(z_1-z_2)}.
\tag{HB26}
\]
It is bounded away from zero in absolute value on the compact set of global maximizers. The Hubbard density concentrates in any neighborhood of that set: on a compact complement the exponent has a strictly smaller maximum, while the quadratic coercive tail bounds the remaining integral. Comparing with a small ball around one maximizer proves this elementary Laplace concentration directly. Consequently \(Ea(z_1,z_2)^2\ge c(J,\alpha)>0\) for all sufficiently large \(N\).

The full zero-field spin mean vanishes by simultaneous spin flip. Conditional variance and (HB26) therefore give
\[
\operatorname{Var}_{G_{N,1},0}(S_N+\widetilde S_N)
\ge N^2 Ea(z_1,z_2)^2
\ge c(J,\alpha)N^2.
\tag{HB27}
\]
For the magnetic cut pressure of (HB4),
\[
\Delta_{N,1}''(0)
=\operatorname{Var}_{G_{N,1},0}(S_N+\widetilde S_N)
-2\operatorname{Var}_{H_N,0}S_N
\ge cN^2-\frac{2N}{1-\alpha}.
\tag{HB28}
\]
Since \(\Delta_{N,1}(0)=\Delta_{N,1}'(0)=0\), analyticity at zero and (HB24) imply that
\[
\sup_{N,\ h>0}\frac{\Delta_{N,1}(h)}{B_{0,N}(h)}
=\infty,
\quad\text{although}\quad
\sup_{N,\ h\ge0}q_{N,h}<\bar q.
\tag{HB29}
\]
One first takes \(N\) large, then \(h>0\) sufficiently small for that fixed finite graph; no uniform Taylor remainder is assumed.

Thus no graph-independent constant in (HB2) can extend the range to any \(\bar q>Q_J\). This proves sharpness of the location of the universal spectral threshold. It does not claim an optimal constant below the threshold or settle the uniform endpoint \(\bar q=Q_J\). The example changes the half-graph geometry and is not evidence of collapse in the original three-dimensional model.

## 8. A four-spin obstruction to a simpler bridge-polynomial shortcut

Even the logarithm in (HB5) need not be concave in the bridge high-temperature variable. Let each half have two spins with internal coupling \(K>0\), both sites on the face, and a common field \(h\). With \(t=\tanh(sJ)\), put \(g=\tanh K\). The half moments are
\[
m(h)=\frac{\sinh(2h)}{\cosh(2h)+e^{-2K}},
\qquad
r(h)=\frac{\cosh(2h)-e^{-2K}}
{\cosh(2h)+e^{-2K}}.
\]
The exact four-spin cut pressure is
\[
\Delta(t,h)=
\log[1+2t m(h)^2+t^2r(h)^2]
-\log[1+t^2g^2],
\]
and hence
\[
\partial_t^2\Delta(0,h)
=2(r(h)^2-g^2)-4m(h)^4
=4g(1-g^2)h^2+O(h^4)>0
\tag{HB30}
\]
for sufficiently small nonzero \(h\). Here
\(m(h)=(1+g)h+O(h^3)\) and
\(r(h)=g+(1-g^2)h^2+O(h^4)\), directly from the displayed formulas.

All four physical couplings in this paired graph are ferromagnetic. This explicit failure concerns concavity in \(t\), not the validity of the bridge expansion, the positivity of its response, or the critical current target. It rules out obtaining the desired full-bridge bound by simply extrapolating the one-bridge derivative at \(t=0\) using asserted concavity.

## 9. Provenance and remaining use

The signed fixed-pair projection theorem, the positive-field covariance comparison, and the scalar GKS/GHS estimates are prior inputs. The frozen source is Phase 1 [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob 0737ca3d32e3fbb2078b86e61830b2560bdb92c7. The reflection formulation used here was read in the complete local [magnetic-interface-01.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-interface-01.md), blob e8aec7299c2ba181c7467f68ed54c2e8ba2d8154. No validation of those existing proofs is counted as a new result.

The new derivations are the centered-ghost even-sector inequality at the actual field, its half-magnetization feedback bound and explicit threshold, the coupling-endpoint attenuation obtained from that bound, and the finite-graph obstruction above the threshold. The bridge-subset identity is an elementary exact representation used to state the boundary information that remains present; it is not a claim of a new expansion.

The practical remaining question is whether the actual critical half-boundary covariance and magnetization can be controlled on the retained finite field/scale window. An odd gradient estimate or a homogeneous infrared comparison alone does not answer it. The present bounds identify what such a half-boundary estimate would purchase, while the paired finite-graph example explains why a universal bound that ignores surface feedback cannot purchase the same conclusion.
