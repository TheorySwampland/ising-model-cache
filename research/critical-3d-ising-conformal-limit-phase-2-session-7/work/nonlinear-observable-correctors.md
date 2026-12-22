# Explicit nonlinear observable correctors at fixed hardening

**Eighth-batch continuation.** [nonlinear-projection-geometry.md](nonlinear-projection-geometry.md) proves an actual annealed-FK distinct-cluster product bound after retaining the negative radial boundary fields left by cluster deletion. For the record \(R\) below, its color-degree-three and color-degree-five sectors have covariance bounds \(O_g(r^{-3})\) and \(O_g(r^{-5})\), and vanish in all fixed normalized source moments and the full weighted field. NC51 is thereby reduced to one cluster's coefficient variance. A paid smooth-source shift replaces that coefficient by an explicit mark in \([0,3]\). Its concentration remains open; high spin degree still has a nonzero one-cluster component, so the magnetic correction below is retained.

**Date:** 2026-10-29. **Status:** author derivation using the complete
second-order amplitude expansion and the actual-sign estimates already
proved in this unit. No independent review or literature-priority claim
is made.

This note continues [observable-projection-energy.md](observable-projection-energy.md).
It identifies the entire unresolved second-order conditional-mean
correction with one explicit bounded function of six neighboring signs.
A two-parameter local correction minimizes its summed oscillation norm
exactly. The complete error after this reduction is \(O(g^{-3})\), with
the actual heatbath contact and spatial Laplacians kept visible.

The surviving record has a **strictly positive magnetic response**
under the actual critical quartic sign law, for all sufficiently large
fixed \(g\) and sufficiently large actual source susceptibility. It
therefore cannot be deleted. Its remaining non-scalar field content is
measured by one explicit \(2\times2\) susceptibility determinant.
The convergence of that determinant, of a common scalar coefficient,
and of the full fixed-\(g\) nonlinear projection remains unproved.

## 1. Model and conventions

Work in the translation-invariant zero-field quartic free state
\(\mu_{g,\beta}\), with its **own** sign marginal \(\nu_{g,\beta}\):
\[
 d\mu_{g,\beta}\propto
 \exp\!\left\{\beta\sum_{\langle xy\rangle}\phi_x\phi_y
                  -g\sum_x(\phi_x^2-1)^2\right\}\,d\phi,
 \qquad
 s_x=\operatorname{sign}\phi_x,\qquad
 m_x=E[\phi_x\mid s],\qquad v=(8g)^{-1}.
 \tag{NC1}
\]
The coefficient formulas apply for \(\beta\) in any fixed compact
interval \(I\subset(0,\infty)\) and sufficiently large \(g\).
The critical application sets \(\beta=\beta_c(g)\); the previously
proved critical comparison puts these parameters in such an \(I\).
No derivative or power series of \(\beta_c(g)\) is assumed.

Let \(\operatorname{Adj}\) be nearest-neighbor adjacency on
\(\mathbb Z^3\), let \(\mathsf L=6I-\operatorname{Adj}\), and set
\[
 N_x=(\operatorname{Adj}s)_x=\sum_{|e|_1=1}s_{x+e},\qquad
 q_x=E_\nu[s_x\mid s_{\ne x}],\qquad
 \eta_x=s_x-q_x,\qquad q_x^0=\tanh(\beta N_x).
 \tag{NC2}
\]
Thus \(q_x\) is the exact conditional mean under the complete
effective sign interaction. The function \(q_x^0\) is only a local
reference record; it is not substituted for the actual law.

For odd quasilocal \(F\), use the oscillation norm
\[
 \delta_iF=\frac12\sup_s|F(s^{i,+})-F(s^{i,-})|,\qquad
 \mathcal A(F)=\sum_i\delta_iF .
 \tag{NC3}
\]
The inherited association comparison QT9--QT15 gives
\[
 \left\|\sum_xw_xF_x\right\|_p
       \le\mathcal A(F)\left\|\sum_x|w_x|s_x\right\|_p .
 \tag{NC4}
\]
For \(w\ge0\), write
\[
 S_w=\sum_xw_xs_x,\qquad
 V_w=E_\nu S_w^2,\qquad
 \chi_w=V_w/\|w\|_2^2 .
 \tag{NC5}
\]
At the actual critical point, OP6--OP7 give
\(\|S_w\|_p\le C_g\sqrt p\,\sqrt{V_w}\) and
\(\chi_{f(\cdot/L)}\ge c_{g,f}L\) for every nonzero
nonnegative Schwartz \(f\). These are actual-sign variances,
not original-Ising variances.

### 1.1 An explicit bound on the conditional-mean perturbation

Write the complete sign action as the nearest-neighbor action plus
\(\sum_S\Psi_S\), with its previously proved exponential interaction
norm \(O_I(v)\). The local half-log odds can be written
\[
 q_0=\tanh(\beta N_0+u_g),\qquad
 \|u_g\|_\infty\le L_0,\quad
 \mathcal A(u_g)\le L_1,\qquad
 L_0+L_1\le C_Iv .
 \tag{NC6}
\]
For example one may take
\(L_0=\sum_{S\ni0}\|\Psi_S\|_\infty\) and
\(L_1=\sum_{S\ni0}(|S|-1)\|\Psi_S\|_\infty\).
The half-log-odds difference retains every interaction.

Put \(\Delta q=q_0-q_0^0\) and
\(\epsilon_g=\mathcal A(\Delta q)\). Since
\(|\tanh'|\le1\) and \(|\tanh''|\le2\),
\[
 \|\Delta q\|_\infty\le L_0,\qquad
 \boxed{\epsilon_g\le L_1+12\beta L_0\le C_Iv.}
 \tag{NC7}
\]
Indeed, for
\(F(h,u)=\tanh(h+u)-\tanh h\), one has
\(|\partial_uF|\le1\), \(|\partial_hF|\le2|u|\).
Apply the coordinate difference bound and sum, using
\(\mathcal A(\beta N_0)=6\beta\).
This proves an oscillation-norm estimate, not just a pointwise
approximation of the conditional means.

## 2. The nonlinear second-order record is one-dimensional

The complete source expansion RC23--RC26 in
[reflection-positive-completion.md](reflection-positive-completion.md)
gives at zero source
\[
 \begin{split}
 m_x={}&s_x+v\bigl[\beta N_x-\tfrac32s_x\bigr]\\
 &+v^2\left[
       \beta^2(\operatorname{Adj}^2s)_x+6\beta N_x
                -\tfrac{87}{8}s_x
                -\tfrac32\beta^2s_xN_x^2\right]
       +r_x^{(3)},\qquad
 \mathcal A(r_0^{(3)})\le C_Iv^3 .
 \end{split}
 \tag{NC8}
\]
To obtain the displayed form, use
\(b_x=\beta s_xN_x\) in RC26 and
\[
 s_x\sum_{y\sim x}K_{xy}(b_y-\tfrac32)
       =\beta^2(\operatorname{Adj}^2s)_x-\tfrac32\beta N_x.
\]
The source derivative of the complete RC23 remainder has
exponential support norm \(O(v^3)\), by its bounded complex-source
domain and Cauchy's formula. Summing the sign oscillations costs
one support factor absorbed by that exponential norm. Thus the
last estimate in NC8 is for the entire remainder.

The only nonlinear record through this order is \(s_xN_x^2\).
The next identity treats it exactly.

### 2.1 A bounded six-neighbor record and explicit coefficients

Put \(\theta=\tanh(2\beta)\in(0,1)\) and define
\[
 \begin{aligned}
 \rho_\beta&=\frac{16\theta^3}{3+\theta^2},\\
 \alpha_\beta&=\frac{2(7\theta^2+9)}
                      {\theta(\theta^2+3)},\\
 \kappa_\beta&=-\frac{4(3\theta^4+4\theta^2+9)}
                         {\theta^2(\theta^2+3)}.
 \end{aligned}
 \tag{NC9}
\]
Define the odd function \(\mathfrak r\) on the possible neighbor sums:
\[
 \mathfrak r(N)=
 \begin{cases}
    \operatorname{sign}N,& |N|=2\text{ or }6,\\
    0,& |N|=0\text{ or }4,
 \end{cases}
 \qquad R_x=\mathfrak r(N_x).
 \tag{NC10}
\]
It has \(\|R_0\|_\infty=1\) and
\(\mathcal A(R_0)=3\): each of its six coordinate
half-oscillations is \(1/2\).

For all six-sign configurations,
\[
 \boxed{
 N^2\tanh(\beta N)
      =\alpha_\beta N+\kappa_\beta\tanh(\beta N)
                            +\rho_\beta\mathfrak r(N).}
 \tag{NC11}
\]
It suffices to check \(N=2,4,6\), since the two sides are odd
and vanish at zero. Substitution of
\[
 \tanh(2\beta)=\theta,\quad
 \tanh(4\beta)=\frac{2\theta}{1+\theta^2},\quad
 \tanh(6\beta)=\frac{\theta(3+\theta^2)}{1+3\theta^2}
\]
gives NC9 directly.

Let \(B_x=N_x^2-\kappa_\beta\), an even function independent
of \(s_x\). Since \(\kappa_\beta<0\), \(B_x>0\).
The exact actual-law identity is
\[
 \boxed{
 s_xN_x^2
  =\alpha_\beta N_x+\kappa_\beta s_x+\rho_\beta R_x
        +B_x\eta_x+B_x(q_x-q_x^0).}
 \tag{NC12}
\]
Indeed NC11 says
\((N_x^2-\kappa_\beta)q_x^0
   =\alpha_\beta N_x+\rho_\beta R_x\).
Insert \(q_x=s_x-\eta_x\) and rearrange.
NC12 is useful for any other local transport or source
observable containing this cubic star record; it is not
restricted to the coefficient with which it occurs in NC8.

### 2.2 This correction minimizes the full oscillation norm

The coefficients in NC9 are not chosen by dropping high Walsh
degrees. They solve a finite minimax problem exactly:
\[
 \boxed{
 \inf_{a,b\in\mathbb R}
 \mathcal A\!\left(
      N_0^2\tanh(\beta N_0)-aN_0-b\tanh(\beta N_0)\right)
       =3\rho_\beta.}
 \tag{NC13}
\]
The unique minimizer is
\((a,b)=(\alpha_\beta,\kappa_\beta)\).

Here is a direct proof. For an odd symmetric record \(h(N)\),
write \(h_j=h(2j)\), \(j=0,1,2,3\). Changing one sign changes
\(N\) by two, so
\[
 \mathcal A(h(N))=3
       \max\{|h_1|,|h_2-h_1|,|h_3-h_2|\}.
 \tag{NC14}
\]
Let \(a_0=\tanh(2\beta)\), \(b_0=\tanh(4\beta)\),
\(c_0=\tanh(6\beta)\), and put
\[
 d=(a_0,b_0-a_0,c_0-b_0),\quad
 u=(4a_0,16b_0-4a_0,36c_0-16b_0).
\]
The optimization is \(3\inf_{a,b}\|u-2a{\bf1}-bd\|_\infty\).
Strict concavity of \(\tanh\) on the positive axis gives
\(d_1>d_2>d_3>0\). The vector
\[
 \ell=(d_2-d_3,\ d_3-d_1,\ d_1-d_2)
 \tag{NC15}
\]
annihilates both \({\bf1}\) and \(d\) and has signs \(+,-,+\).
Consequently every residual has norm at least
\[
 \frac{\ell\cdot u}{\|\ell\|_1}
  =\frac{2(16a_0c_0-9a_0b_0-5b_0c_0)}
            {a_0+b_0-c_0}
  =\rho_\beta .
 \tag{NC16}
\]
The residual furnished by NC11 has increment vector
\(\rho_\beta(1,-1,1)\), attaining equality. All three
coordinates of \(\ell\) are nonzero, so equality fixes
that increment vector; independence of \({\bf1},d\)
then proves uniqueness of the minimizer.

The raw central-star record has
\(\mathcal A(s_0N_0^2)=36+6\cdot10=96\).
Since \(0<\rho_\beta<4\), NC13's residual norm is
strictly below 12. Thus the leading uniform source
error furnished by this explicit local correction is
less than one eighth of the direct raw-star oscillation
bound. This compares rigorous norm budgets; it is not
a claim that a field's actual error attains either bound.

## 3. The complete corrected conditional mean

Set
\[
 \begin{aligned}
 z_{g,\beta}^{(2)}
   ={}&1+(6\beta-\tfrac32)v\\
     &+v^2\left[
       36\beta^2+36\beta-\tfrac{87}{8}
       -\tfrac32\beta^2(6\alpha_\beta+\kappa_\beta)\right],\\
 a_{g,\beta}
   ={}&\beta v+
       v^2(6\beta+12\beta^2-\tfrac32\beta^2\alpha_\beta),\\
 b_{g,\beta}
   ={}&\beta^2v^2,\qquad
 d_\beta=\tfrac32\beta^2\rho_\beta,\qquad
 c_\beta=\tfrac32\beta^2 .
 \end{aligned}
 \tag{NC17}
\]
Substitution of NC12 into NC8, followed by
\(\operatorname{Adj}=6I-\mathsf L\), gives
\[
 \boxed{
 m_x=z_{g,\beta}^{(2)}s_x-a_{g,\beta}(\mathsf Ls)_x
       +b_{g,\beta}(\mathsf L^2s)_x
       -d_\beta v^2R_x-c_\beta v^2B_x\eta_x
       +e_x^{(3)}.}
 \tag{NC18}
\]
Every coefficient in this identity is explicit; only the
complete remainder is left as a norm-controlled record.
With \(M_\beta=36-\kappa_\beta\),
\[
 \begin{split}
 \mathcal A(e_0^{(3)})
 &\le\mathcal A(r_0^{(3)})
     +c_\beta v^2
        \left[M_\beta\epsilon_g+60L_0\right]\\
 &\le C_Iv^3 .
 \end{split}
 \tag{NC19}
\]
Here \(\|B_0\|_\infty=M_\beta\) and
\(\mathcal A(B_0)=60\), and the product-oscillation
inequality was applied to \(B_0\Delta q\).
The remainder in NC18 is odd and has exponential tails.
The temperature in all its coefficients remains the
actual \(\beta\), including when \(\beta=\beta_c(g)\).

### 3.1 Contact, source and spatial costs

The exact conditional identity gives
\[
 E_\nu[B_x\eta_xF]=0
       \quad\hbox{whenever \(F\) does not depend on \(s_x\)}.
 \tag{NC20}
\]
The complete one-site specification has an influence
row/column majorant with norm \(C_q\le6\beta+C_Iv\).
For the translation-covariant coefficient family \(B_x\),
both oscillation sums are 60. The nonlinear heatbath
estimate HO11 in session 8 therefore supplies
\[
 \left\|\sum_xw_xB_x\eta_x\right\|_p
 \le C\sqrt p\,
     \{M_\beta[M_\beta(1+C_q)+120]\}^{1/2}\|w\|_2,
       \qquad p\ge2 .
 \tag{NC21}
\]
This is a sub-Gaussian contact bound under the actual
complete sign law; it does not require a small
Dobrushin influence norm.

Let
\[
 Y_w^{(2)}
   =z_{g,\beta}^{(2)}S_w
       -a_{g,\beta}S_{\mathsf Lw}
       +b_{g,\beta}S_{\mathsf L^2w}
       -d_\beta v^2R_w .
 \tag{NC22}
\]
Summation by parts, NC4 and NC18--NC21 yield
\[
 \boxed{\|m_w-Y_w^{(2)}\|_p
       \le C_I\sqrt p\,v^2\|w\|_2
                 +C_Iv^3\|S_{|w|}\|_p .}
 \tag{NC23}
\]
The conditional noise estimate CN5 then gives, on the
original physical/sign coupling,
\[
 \boxed{\|\phi_w-Y_w^{(2)}\|_p
       \le C_{I,p}\sqrt v\,\|w\|_2
                 +C_Iv^3\|S_{|w|}\|_p .}
 \tag{NC24}
\]
The physical-noise term is separate from the deterministic
conditional-mean matching order. The constants in NC19
and the oscillation part of NC23 do not hide a source
volume.

If one uses only the scalar \(z_{g,\beta}^{(2)}\), its
explicit leading residual satisfies, for \(w\ge0\),
\[
 \begin{split}
 \frac{\|m_w-z_{g,\beta}^{(2)}S_w\|_p}{\|S_w\|_p}
 \le{}&3d_\beta v^2+C_Iv^3
          +\frac{C_I\sqrt p\,v^2}{\sqrt{\chi_w}}\\
 &+\frac{|a_{g,\beta}|\|\mathsf Lw\|_1
           +b_{g,\beta}\|\mathsf L^2w\|_1}{\|S_w\|_p}.
 \end{split}
 \tag{NC25}
\]
For a fixed Schwartz source on macroscopic scale \(L\),
the Laplacian terms vanish. Alternatively the cube
moment estimate OP59 bounds their normalized moments
by \(C_{g,p,f}(vL^{-2}+v^2L^{-4})\), using first and
second sampled differences. Thus NC18 is an actual
fixed-\(g\) improvement of the leading source error
constant and a complete third-order remainder
reduction. It is not yet scalar equivalence at fixed \(g\).

## 4. The surviving record has a strictly positive magnetic response

The residual in NC10 is not monotone in the neighbor sum: its
values at \(N=2,4,6\) are \(1,0,1\). Association alone therefore
does not imply that its covariance with a spin is positive.
The needed claims are paid below under the actual scalar model.

### 4.1 Walsh identities and the precise positivity input

Let
\[
 T_{k,x}=\sum_{\substack{A\subset\{y:y\sim x\}\\|A|=k}}
                 \prod_{y\in A}s_y,\qquad k=1,3,5 .
 \tag{NC26}
\]
In particular \(T_{1,x}=N_x\). Finite six-sign algebra gives
\[
 q_x^0=a_1T_{1,x}-aT_{3,x}+a_5T_{5,x},
 \qquad
 R_x=\frac{3T_{1,x}-T_{3,x}+3T_{5,x}}{16},
 \tag{NC27}
\]
where
\[
 a_1=\frac{\theta(1+3\theta^2+\theta^4)}
                 {2(1+\theta^2)(1+3\theta^2)},\quad
 a=\frac{\theta^3}{4(1+3\theta^2)},\quad
 a_5=\frac{\theta^5}
                 {2(1+\theta^2)(1+3\theta^2)} .
 \tag{NC28}
\]
All three numbers are positive. In addition,
\[
 \frac{a_5}{a}=\frac{2\theta^2}{1+\theta^2}<1,\qquad
 \frac{a_1}{a}-3
       =\frac{2+3\theta^2-\theta^4}
                    {\theta^2(1+\theta^2)}>0 .
 \tag{NC29}
\]
These identities may be checked at the same three positive
neighbor sums used in NC11.

For every odd sign monomial \(s_A\) and every site \(y\),
\[
 E_{\nu_{g,\beta}}[s_As_y]\ge0 .
 \tag{NC30}
\]
A short proof preserves the actual law. In a finite free quartic
volume, condition on all amplitudes \(r_x=|\phi_x|\).
The conditional signs have the zero-field ferromagnetic Ising
couplings \(J_{xy}=\beta r_xr_y\ge0\). In the
Edwards--Sokal representation, an even sign product has
conditional expectation one if every cluster contains an even
number of its marked sites, and zero otherwise. Repeated sites
are canceled by parity. Thus its expectation is nonnegative.
Average over the amplitudes and pass the bounded sign
correlations to the free infinite-volume limit. This proves
NC30 without replacing the sign marginal by a fixed pair law.
In particular, for \(w\ge0\),
\(\operatorname{Cov}(T_{5,w},S_w)\ge0\).

The cluster-coloring representation is the standard one of
[Edwards--Sokal](https://doi.org/10.1103/PhysRevD.38.2009).
Only its finite-volume identity is used; no infinite-cluster
uniqueness or incipient-cluster theorem is assumed.

There is also a direct positivity fact for the particular
nonmonotone record:
\[
 \boxed{0\le E_\nu[R_xs_y]
        \le\frac12\sum_{z\sim x}E_\nu[s_zs_y].}
 \tag{NC31}
\]
Here is a complete finite check behind the assertion. Condition
on a finite FK partition. If the cluster of \(y\) meets none
of the six neighbors of \(x\), its independent fair color
makes the conditional expectation zero. Otherwise let \(k\)
be the number it meets, fix its color to \(+\), and let
\(\lambda\) be the partition of the other \(6-k\) neighbors
according to their remaining clusters. Conditional coloring
gives
\[
 E[R_xs_y\mid\omega]
   =2^{-\ell(\lambda)}
       \sum_{\varepsilon\in\{-1,1\}^{\ell(\lambda)}}
         \mathfrak r\!\left(k+\sum_j\lambda_j\varepsilon_j\right).
 \tag{NC32}
\]
Every possible value is listed here; exponents in the
partition column denote repeated parts.

| \(k\) | Remaining partition \(\lambda\) and value of NC32 |
| --- | --- |
| \(1\) | \(1^5:3/16;\ 1^3 2:1/8;\ 1^2 3:0;\ 1\,2^2:1/4;\ 1\,4:0;\ 2\,3:1/2;\ 5:1/2\) |
| \(2\) | \(1^4:3/8;\ 1^2 2:1/4;\ 1\,3:0;\ 2^2:1/2;\ 4:0\) |
| \(3\) | \(1^3:1/2;\ 1\,2:1/2;\ 3:1/2\) |
| \(4\) | \(1^2:1/2;\ 2:1\) |
| \(5\) | \(1:1/2\) |
| \(6\) | empty partition: \(1\) |

Each value is between zero and \(k/2\). Averaging over the
partition, then over amplitudes, proves NC31. The
infinite-volume statement follows by bounded local
limits. This finite coloring proof is needed because
the negative \(T_3\) coefficient in NC27 prevents a
termwise-positive Walsh argument.

### 4.2 Exact susceptibility identities

For a positive source define the response coefficient
\[
 r_w=\frac{\operatorname{Cov}(R_w,S_w)}{V_w},\qquad
 \ell_w(F)=\frac{\operatorname{Cov}(F_w,S_w)}{V_w}.
 \tag{NC33}
\]
Let \(\omega_g=E_\nu(1-q_0^2)\in(0,1]\). Conditional
orthogonality gives the exact formulas
\[
 \operatorname{Cov}(\eta_x,s_y)
        =\mathbf1_{\{x=y\}}\omega_g,\qquad
 \ell_w(q)=1-\frac{\omega_g}{\chi_w}.
 \tag{NC34}
\]
NC4 and NC7 then imply
\[
 \ell_w(q^0)\ge1-\frac{1}{\chi_w}-\epsilon_g .
 \tag{NC35}
\]
Translation invariance supplies another useful inequality:
\[
 \begin{split}
 6V_w-\operatorname{Cov}(N_w,S_w)
    &=\frac12\sum_{|e|_1=1}
           E_\nu(S_w-S_{\tau_e w})^2\ge0,\\
 \ell_w(N)&\le6 .
 \end{split}
 \tag{NC36}
\]
This does not require a sign condition on the weight or a
spatial infrared estimate.

Eliminate \(T_3\) between the identities NC27:
\[
 R_x=\frac{q_x^0}{16a}
       +\frac{3-a_1/a}{16}N_x
       +\frac{3-a_5/a}{16}T_{5,x}.
 \tag{NC37}
\]
The last coefficient is positive, the coefficient of \(N_x\)
is negative, and NC30 pays its last covariance. NC35--NC36
therefore prove the lower bound
\[
 \boxed{
 r_w\ge b_\beta-\frac{\chi_w^{-1}+\epsilon_g}{16a},
 \qquad
 b_\beta=\frac{1-6a_1+18a}{16a}.}
 \tag{NC38}
\]
NC31 and NC36, or NC4 and Cauchy--Schwarz, give
\[
 0\le r_w\le3 .
 \tag{NC39}
\]
All quantities here refer to the actual \(\nu_{g,\beta}\).

### 4.3 A uniform positive bound on the explicit coefficient

For every \(\beta>0\),
\[
 \boxed{b_\beta>\frac1{16}.}
 \tag{NC40}
\]
This can be proved by a small rational-polynomial certificate,
with no numerical input about the critical temperature.
Substitution of NC28 gives
\[
 b_\beta-\frac1{16}
   =\frac{P(\theta)}{16\theta^3(1+\theta^2)},\qquad
 P(t)=5t^5+12t^4-19t^3+16t^2-12t+4.
 \tag{NC41}
\]
The denominator is positive. To certify \(P>0\) on
\([0,1]\), express \(P(A+(B-A)u)\) in the degree-five
Bernstein basis
\(\binom5k u^k(1-u)^{5-k}\), \(0\le k\le5\).
Its six exact coefficients are:

| Interval \([A,B]\) | Bernstein coefficients, \(k=0,\ldots,5\) |
| --- | --- |
| \([0,1/2]\) | \(4,\ 14/5,\ 2,\ 109/80,\ 4/5,\ 17/32\) |
| \([1/2,3/4]\) | \(17/32,\ 127/320,\ 43/128,\ 481/1280,\ 1441/2560,\ 991/1024\) |
| \([3/4,1]\) | \(991/1024,\ 1757/1280,\ 1277/640,\ 93/32,\ 21/5,\ 6\) |

The basis functions are nonnegative and sum to one.
Every listed coefficient is positive, proving NC40.
The table is obtained by finite rational polynomial
arithmetic; it is also a direct certificate that can
be checked by expanding these three displayed
polynomials.

Let \(a_*=\min_{\beta\in I}a(\beta)>0\).
For sufficiently large \(g\), NC7 gives
\(\epsilon_g\le a_*/4\). If additionally
\(\chi_w\ge4/a_*\), NC38--NC40 imply
\[
 \boxed{\frac1{32}\le r_w\le3.}
 \tag{NC42}
\]
At \(\beta=\beta_c(g)\), OP7 guarantees this source
condition for all sufficiently large macroscopic
scales. Thus the optimized nonlinear record has a
strictly positive magnetic component at every such
scale, even without knowing whether its coefficient
converges.

In particular,
\[
 \frac{\|R_w\|_2}{\sqrt{V_w}}\ge r_w\ge\frac1{32}.
 \tag{NC43}
\]
The leading remaining direction in NC18 is therefore
provably not a contact or spatial null field.

### 4.4 The explicit second-order scalar is not the full answer

Define the actual finite-source mean/sign response
\[
 c_w=\frac{\operatorname{Cov}(m_w,S_w)}{V_w}
     =\frac{\operatorname{Cov}(\phi_w,S_w)}{V_w}.
 \tag{NC44}
\]
The equality follows from
\(E[\phi-m\mid s]=0\). Put
\[
 \lambda_{1,w}
   =\frac{\operatorname{Cov}(S_{\mathsf Lw},S_w)}{V_w}\ge0,
 \qquad
 \lambda_{2,w}
   =\frac{\|S_{\mathsf Lw}\|_2^2}{V_w}\ge0 .
 \tag{NC45}
\]
The second quantity equals
\(\operatorname{Cov}(S_{\mathsf L^2w},S_w)/V_w\),
by translation invariance and the self-adjointness of
the convolution kernel. Since \(B_x\) is independent
of \(s_x\), NC20 gives an exact contact response:
\[
 \ell_w(B\eta)
    =\frac{E_\nu[B_0(1-q_0^2)]}{\chi_w}
    \in[0,M_\beta/\chi_w].
 \tag{NC46}
\]
Consequently NC18 yields
\[
 \begin{split}
 c_w={}&z_{g,\beta}^{(2)}
       -a_{g,\beta}\lambda_{1,w}
       +b_{g,\beta}\lambda_{2,w}
       -d_\beta v^2r_w\\
       &-c_\beta v^2
            \frac{E[B_0(1-q_0^2)]}{\chi_w}
         +\ell_w(e^{(3)}),\qquad
 |\ell_w(e^{(3)})|\le C_Iv^3 .
 \end{split}
 \tag{NC47}
\]

For \(w_L=f(\cdot/L)\), \(f\ge0\) nonzero Schwartz,
the same translated-cube estimates as OP59 give
\(\lambda_{1,w_L}=O_{g,f}(L^{-2})\) and
\(\lambda_{2,w_L}=O_{g,f}(L^{-4})\).
One can see the first estimate directly from NC36:
sampled first differences are \(O(L^{-1})\) in the
Schwartz seminorm and the expression is a sum of
their squared source norms. The second uses the
sampled second differences in \(\mathsf Lw_L\).
The variance of any one fixed positive Schwartz
source is comparable to that of the reference bump,
by covering the bump with finitely many translates
of a cube on which \(f\) is bounded below.

At fixed critical \(g\), NC38, NC39 and NC47 imply
\[
 \begin{split}
 \liminf_{L\to\infty}c_{w_L}
     &\ge z_{g,\beta}^{(2)}-3d_\beta v^2-C_Iv^3,\\
 \limsup_{L\to\infty}c_{w_L}
     &\le z_{g,\beta}^{(2)}-d_\beta b_\beta v^2+C_Iv^3 .
 \end{split}
 \tag{NC48}
\]
The constants are uniform for \(\beta\in I\).
For sufficiently large \(g\), the upper endpoint
is strictly below \(z_{g,\beta}^{(2)}\) by a
positive multiple of \(v^2\). Thus declaring the
optimized explicit scalar to be the exact fixed-\(g\)
field factor would be incorrect. The nonlinear
record must contribute to its further renormalization.

The same obstruction is visible in the earlier block
certificate. For any fixed block \(B\) containing the
six neighbors, OP-B makes \(R-T_BR\) contact, so
\[
 \mathcal A(T_BR)
     \ge b_\beta-\frac{\epsilon_g}{16a}>0
 \tag{NC49}
\]
in the stated large-\(g\) range. For the actual
mean's truncation and predictor in OP35, NC48 and
OP37 similarly imply
\[
 \liminf_{r\to\infty}
     d_r^{\,m}\!\left(z_{g,\beta}^{(2)}\right)
       \ge d_\beta b_\beta v^2-C_Iv^3>0 .
 \tag{NC50}
\]
This proves failure of that specified scalar choice.
It does not prove that the block criterion fails
for a correctly renormalized scalar.

## 5. One explicit susceptibility determinant measures the remaining error

The response coefficient \(r_w\) measures the part of \(R_w\)
parallel to the spin source. It does not measure a possible
second field orthogonal to that source. Define
\[
 \mathscr D_w
   =\frac{\operatorname{Var}(R_w)}{V_w}-r_w^2
   =\frac1{V_w^2}
       \det\begin{pmatrix}
          V_w&\operatorname{Cov}(S_w,R_w)\\
          \operatorname{Cov}(S_w,R_w)&\operatorname{Var}(R_w)
       \end{pmatrix}.
 \tag{NC51}
\]
It satisfies
\[
 0\le\mathscr D_w\le9-r_w^2 .
 \tag{NC52}
\]
The lower bound is covariance positivity; the upper bound
uses NC4 and \(\mathcal A(R_0)=3\).

Unlike a determinant involving the original quasilocal
conditional mean, NC51 involves only the fixed six-neighbor
record NC10. Its entries are finite sums of correlations of
explicit local sign monomials. Thus NC18 reduces the
complete second-order projection problem to this one
concrete local channel, with a quantified third-order
error.

### 5.1 Exact regression and an error bound

Let
\[
 \Pi_w^\perp Z
       =Z-\frac{\operatorname{Cov}(Z,S_w)}{V_w}S_w
 \tag{NC53}
\]
on centered \(L^2(\nu)\). It is an orthogonal projection.
For the remainder and geometric terms in NC18, define
\[
 \begin{split}
 \Gamma_w={}&
  |a_{g,\beta}|\frac{\|S_{\mathsf Lw}\|_2}{\sqrt{V_w}}
    +b_{g,\beta}\frac{\|S_{\mathsf L^2w}\|_2}{\sqrt{V_w}}\\
   &+\frac{C_Iv^2}{\sqrt{\chi_w}}+C_Iv^3 .
 \end{split}
 \tag{NC54}
\]
Apply \(\Pi_w^\perp\) to the exact decomposition NC18.
The spin term disappears, and projection is a contraction.
Therefore
\[
 \boxed{
 \left|
  \frac{\|m_w-c_wS_w\|_2}{\sqrt{V_w}}
       -d_\beta v^2\sqrt{\mathscr D_w}
       \right|\le\Gamma_w .}
 \tag{NC55}
\]
This is a two-sided quantitative estimate for the best
scalar approximation at that source:
\[
 \left|
 \frac{\inf_{c\in\mathbb R}E_\nu(m_w-cS_w)^2}{V_w}
       -d_\beta^2v^4\mathscr D_w
 \right|
      \le6d_\beta v^2\Gamma_w+\Gamma_w^2 .
 \tag{NC56}
\]
The minimizer is exactly \(c_w\) from NC44; the factor
six uses \(\sqrt{\mathscr D_w}\le3\).

For a fixed positive Schwartz shape \(w_L=f(\cdot/L)\),
\[
 \Gamma_{w_L}
 \le C_{g,f}(vL^{-2}+v^2L^{-4}
                    +v^2\chi_{w_L}^{-1/2})+C_Iv^3 .
 \tag{NC57}
\]
Thus, after the macroscopic contact and spatial costs
are taken to zero, the normalized best-fit variance
is \(d_\beta^2v^4\mathscr D_{w_L}\) up to \(O_I(v^5)\).
No convergence of \(\mathscr D_{w_L}\) is assumed in
this statement; NC56 is the precise finite-scale bound.

For physical spins, conditional centering gives an
additional exact orthogonal decomposition:
\[
 \begin{split}
 \inf_cE_\mu(\phi_w-cS_w)^2
   &=E_\mu\operatorname{Var}(\phi_w\mid s)
       +\inf_cE_\nu(m_w-cS_w)^2,\\
 \frac{E_\mu\operatorname{Var}(\phi_w\mid s)}{V_w}
   &=\frac{v}{\chi_w}
          +O_I\!\left(\frac{v^2}{\chi_w}\right).
 \end{split}
 \tag{NC58}
\]
The minimizing scalar remains \(c_w\).
The second line uses the conditional covariance row
estimate RC27/CN4. Hence the physical/sign regression
error separates into a paid radial contact term and
the one explicit nonlinear susceptibility determinant,
with NC56 controlling the complete third-order
observable error.

### 5.2 What this test does and does not supply

For a finitely supported \(w\), the entries of NC51
are finite collections of actual-law local
correlations. They can be approximated in finite free
volumes before sending the ambient boundary to
infinity; the preceding boundary-capture results
identify the relevant state. Turning such
approximations into numerical certificates requires
an actual boundary error bound. No numerical value
or decay estimate for NC51 is claimed here.

If one establishes
\(\mathscr D_{w_L}\to0\) and \(r_{w_L}\to r_g\)
for one positive source shape, the leading
second-order record is scalar for that source.
A common field factor requires the same coefficient
for all Schwartz sources and their joint tests.
The complete \(O(v^3)\) remainder in NC18 can still
contain a magnetic component and a further
non-scalar component at fixed \(g\).
Consequently these two limits, even if proved,
would establish the second-order reduction and
would not by themselves solve the full fixed-\(g\)
projection.

This distinction is necessary. NC42 proves that
the residual has a nonzero response, but says
nothing about the determinant tending to zero.
NC51 tests collinearity of the two fields rather
than whether the residual field vanishes. The
finite-block criterion of OP is an alternative
sufficient route to the complete scalar theorem;
no unproved logical equivalence between that
uniform boundary norm and NC51 is asserted.

## 6. Macroscopic source and field consequences already paid

The explicit local matched observable is
\[
 \widehat s_x^{(2)}
   =z_{g,\beta}^{(2)}s_x-a_{g,\beta}(\mathsf Ls)_x
       +b_{g,\beta}(\mathsf L^2s)_x-d_\beta v^2R_x.
 \tag{NC59}
\]
NC23--NC24 compare it with the actual quartic field,
without any conjectural projection of \(R\).
Equivalently, adding the explicit correction
\(d_\beta v^2R_x\) to the physical observable leaves
a scalar, spatially corrected sign field up to
the displayed contact and \(O(v^3)\) terms.
This changes the observable and is not a theorem
that the uncorrected physical field is already
that scalar sign field.

For clarity, fix the common actual-sign reference
variance
\[
 v_{g,L}^{\rm ref}
   =E_\nu\left(\sum_x f_0(x/L)s_x\right)^2,
\]
with \(f_0\) the positive bump of OP59. The cube
moment comparison and NC23--NC24 imply, for each
fixed Schwartz \(f\) and finite \(p\),
\[
 \begin{split}
 \left\|(v_{g,L}^{\rm ref})^{-1/2}
      \sum_xf(x/L)(m_x-\widehat s_x^{(2)})\right\|_p
    &\le C_{g,p,f}v^2L^{-1/2}
                       +C_{g,p}v^3P(f),\\
 \left\|(v_{g,L}^{\rm ref})^{-1/2}
      \sum_xf(x/L)(\phi_x-\widehat s_x^{(2)})\right\|_p
    &\le C_{g,p,f}\sqrt v\,L^{-1/2}
                       +C_{g,p}v^3P(f).
 \end{split}
 \tag{NC60}
\]
Here \(P(f)=\sum_z\sup_{u\in z+[0,1]^3}|f(u)|\)
is the same continuous Schwartz seminorm as in OP.
At fixed \(g\), the first terms tend to zero and
the remaining relative source error is \(O(v^3)\).
Hölder's inequality and the inherited uniform
moments give the corresponding \(O(v^3)\)
comparison of every fixed mixed normalized
Schwartz moment, with the contact error shown.

The identical Hermite summation used in OP60
also makes this a full-field comparison. In
the oscillator norm
\(\|T\|_{\mathscr H_{-5}}^2
   =\sum_\ell(1+|\ell|)^{-10}|T(e_\ell)|^2\),
\[
 \limsup_{L\to\infty}
 \left\|(v_{g,L}^{\rm ref})^{-1/2}
       \sum_x(\phi_x-\widehat s_x^{(2)})\delta_{x/L}
       \right\|_{L^p(\mathscr H_{-5})}
        \le C_{g,p}v^3 .
 \tag{NC61}
\]
To justify the passage, split the exact difference
into the radial noise, the heatbath contact, and
the remainder \(e^{(3)}\). The first two converge
coordinatewise to zero with uniformly summable
Hermite moment bounds. For the last, NC4 bounds
each coordinate by \(C_{g,p}v^3P(e_\ell)\);
\(P(e_\ell)\le C(1+|\ell|)^3\) and the
three-dimensional Hermite multiplicity make
the squared weighted sum finite. One original
physical/sign coupling works for all these
statements.

The same field comparison after omitting the two
explicit Laplacians in NC59 follows because their
normalized moments vanish. These conclusions are
uniform source bounds at fixed \(g\), not an
assertion that the error \(O(g^{-3})\) vanishes
as the mesh tends to zero while \(g\) stays fixed.
They also do not compare the sign law with the
original nearest-neighbor critical Ising law.

## 7. Scope, reusable identities and next concrete obstruction

The completed advances are:

- NC12 is an exact, reusable local quotient for
  \(s_xN_x^2\), with the actual heatbath null and
  the complete conditional-mean perturbation
  separated. It can be inserted into a local
  transport-velocity expansion without changing
  that expansion's probability law.
- NC13 proves that the explicit two-parameter
  correction is optimal in the summed
  oscillation norm on this three-dimensional
  symmetric-neighbor space.
- NC18--NC24 give a complete \(O(g^{-3})\)
  observable matching after retaining one
  explicit nonlinear record; all radial,
  heatbath and spatial costs are paid.
- NC38--NC43 show that this remaining record
  has a strictly positive magnetic response.
  NC48--NC50 prove a positive order-\(g^{-2}\)
  obstruction to deleting it or using the
  natural explicit scalar as the final one.
- NC55--NC58 reduce the leading best-scalar
  error to the susceptibility determinant of
  a single, bounded six-neighbor observable.

The remaining fixed-\(g\) question is whether
that local channel, and the complete higher
orders, have a common scalar critical field
projection. Its degree is not an answer:
NC27 includes both degree-three and
degree-five Walsh records, and NC42 pays
their surviving magnetic response directly.
Neither a limit for \(r_w\), decay of
\(\mathscr D_w\), nor convergence of the
full OP block certificate has been proved.
The homogeneous critical universality and
conformal-limit target remain open.

## Sources and work record

**Concurrent law distinction.** The opening CP1–CP13 of session 8's
[changing-law odd projection](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/changing-law-odd-projection.md)
was read at publication. It transports the original-law projection to
changing laws under its explicit magnetic-defect window. It does not
identify the fixed-strength quartic projection considered here, and its
theorem is not used in NC1–NC61.

The complete unit [ENTRY.md](../ENTRY.md) was
reread at the start of this continuation.

The inherited inputs are:

- [reflection-positive-completion.md](reflection-positive-completion.md),
  RC23--RC27: complete second-order action,
  physical source derivatives and remainder.
- [local-effective-action.md](local-effective-action.md),
  [source-matching.md](source-matching.md), and
  [quartic-transfer.md](quartic-transfer.md):
  complete interaction norms, association
  comparison and actual-sign moment bounds.
- [conditional-noise-transfer.md](conditional-noise-transfer.md),
  CN4--CN5: radial covariance and every fixed
  conditional noise moment.
- [observable-projection-energy.md](observable-projection-energy.md),
  OP6--OP7, OP-B, OP35--OP40 and OP59--OP60:
  actual susceptibility, block contact,
  finite-block certificate and full-field
  normalization.
- Session 8,
  [heatbath-observable-quotient.md](https://github.com/TheorySwampland/ising-model-cache/blob/3834f4e5dcebec5918a7cbb658a7b5bc925a9268/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/heatbath-observable-quotient.md),
  HO11: nonlinear coefficient-times-heatbath
  sub-Gaussian contact estimate.
- R. G. Edwards and A. D. Sokal,
  [Generalization of the Fortuin--Kasteleyn--Swendsen--Wang
  representation and Monte Carlo algorithm](https://doi.org/10.1103/PhysRevD.38.2009),
  Physical Review D 38 (1988), 2009--2012:
  finite ferromagnetic cluster coloring.

The polynomial minimization, local coloring
table, susceptibility identities and determinant
reduction are derived above. The finite coloring
values and the Bernstein coefficients were
evaluated with exact rational arithmetic using
Python through uv; their full finite
certificates are included in the note.
No simulated critical data, critical-exponent
estimate, or numerical projection certificate is used.


