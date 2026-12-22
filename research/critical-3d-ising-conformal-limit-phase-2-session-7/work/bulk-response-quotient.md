# Removing the conditional amplitude response from the bulk ledger

**Eleventh-batch continuation.** [six-color-response.md](six-color-response.md), SX34–SX44, applies the endpoint argument below with conditioning on both bonds and signs. The resulting mean source is exactly color-linear, with \(O(\tau/\chi)\) normalized physical moment and entire-source errors. Its complete retained evolution keeps the full bond score and coefficient drift, so the integrated identity has no finite-order truncation floor. This does not bound the remaining geometric covariance or identify a common scalar.

**Tenth-batch continuation.** [low-color-transport.md](low-color-transport.md), LT9–LT23 and LT39–LT42, retains raw physical source observables and pays their complete conditional-kernel derivative using [calibration-variation.md](calibration-variation.md)'s weighted temperature variation. The kernel shape cost is \(O(T^2)+o_R(1)\), with leading scalar variance contribution \(T[12\beta_c(1/T)-3]/8\). LT24–LT31 also pay the integrated high-color score for raw physical sources. BR's endpoint equivalence below is retained; no color orthogonality is asserted for the nonlinear \(M_w^2\).

**Ninth-batch continuation.** [sign-score-response.md](sign-score-response.md) controls the complete even score's color sectors of degree at least eight by \(C_p(\tau^2+\tau^3|\beta'|)/R\) at actual critical parameters, using a magnetic cluster-deletion theorem and a pointwise sign response bound. It gives exact color-zero/two/four formulas and the leading four-cluster star response. The orthogonality to variance is for raw linear sign or physical sources; it is not silently applied to the nonlinear \(M_w^2\) below. Path applications retain their actual diagram and variation integrals.

Date: 2026-10-28 (America/Los_Angeles), eighth exploration batch.
Status: author derivation, with inherited inputs identified below; not an
independent review or a claim of literature priority.

The second covariance in QG48 was left unpaid. This note removes it from
the **integrated** comparison. The complete conditional-cumulant
correction, including its change under the evolving sign law, is an
endpoint term. Its normalized size is at most
\(C_p\tau/\chi_{\rm eff}\). No bound on the total variation of the
finite calibration curve, and no integral involving \(|\beta'|\), is
needed for this removal.

The remaining exact evolution takes place in the actual sign law, with
the actual conditional mean as observable. Its odd drift is the full
derivative of that mean, not just the mean of the one-site quantile
velocity. We compute its complete next coefficient. The sign-law bulk
response and the non-scalar projection of this odd drift remain open.

## 1. Finite models and the two variance normalizers

Let \(G=(\mathcal V,\mathcal E)\) be a finite free subgraph of the cubic
lattice, or a finite periodic graph of degree at most six. Write
\[
 d\mu_{\tau,\beta}(\phi)\propto
 \exp\left\{\beta\sum_{\{x,y\}\in\mathcal E}\phi_x\phi_y
        -\tau^{-1}\sum_x(\phi_x^2-1)^2\right\}\,d\phi,
 \qquad 0<\tau\le\tau_0,
 \tag{BR1}
\]
where \(\beta\) lies in a fixed compact interval
\(I\subset(0,\infty)\). No criticality or large-volume limit is assumed
in the finite identities below. Set
\[
 s=\operatorname{sign}\phi,\quad \nu=\mu\circ s^{-1},\quad
 m_x(s)=E[\phi_x\mid s],\quad \xi_x=\phi_x-m_x(s).
 \tag{BR2}
\]
The sign law is the exact marginal of BR1 throughout this note.

Fix a nonzero nonnegative reference source \(w\), and a finite list of
real or complex sources \(u_j\) with \(|u_j(x)|\le w_x\). Use
\[
 X_u=\sum_xu_x\phi_x,\qquad M_u=\sum_xu_xm_x(s),
 \qquad \xi_u=X_u-M_u,
\]
\[
 V=E X_w^2,\qquad P=E_\nu M_w^2,\qquad
 C_w(s)=E[\xi_w^2\mid s],\qquad
 \chi=V/\|w\|_2^2,\quad \vartheta=\tau/\chi.
 \tag{BR3}
\]
Both means are zero by global spin-flip symmetry. The conditional
fluctuation theorem CN5 and the physical GHS moment envelope imply,
uniformly in the graph and sign record,
\[
 \|\xi_u\|_{L^p(\mu(\cdot\mid s))}
       \le C_p\sqrt\tau\,\|w\|_2,
 \qquad
 \|M_u\|_p\le\|X_u\|_p\le C_p\sqrt V.
 \tag{BR4}
\]
For complex sources the last inequalities mean the corresponding
absolute-moment bounds, obtained from real and imaginary parts. The
uniform single-site second-moment lower bound and GKS give \(\chi\ge c\).
Consequently, after decreasing \(\tau_0\) once,
\[
 \boxed{V=P+E_\nu C_w,\qquad
        0\le V-P\le C\tau\|w\|_2^2,\qquad
        (1-C\vartheta)V\le P\le V,
        \quad P\ge V/2.}
 \tag{BR5}
\]
This pays the change of normalizer before it is used. A conditional-mean
field is an observable of the original sign law, not a replacement
Gibbs measure.

## 2. A complete endpoint theorem, including entire source functions

For a fixed integer \(p\ge1\), put
\[
 F_X=\prod_{j=1}^pX_{u_j},\qquad
 F_M=\prod_{j=1}^pM_{u_j},\qquad
 \mathfrak m_X=\frac{E F_X}{V^{p/2}},\quad
 \mathfrak m_M=\frac{E_\nu F_M}{P^{p/2}}.
 \tag{BR6}
\]

**Theorem BR-E.** Under BR1--BR4,
\[
 \boxed{|\mathfrak m_X-\mathfrak m_M|
                   \le C_p\vartheta,
        \qquad 0\le\log(V/P)\le C\vartheta.}
 \tag{BR7}
\]
The constants are independent of graph volume and source support. The
claim holds for every fixed mixed product at one common reference
normalizer, including signed and complex profiles.

To prove the moment estimate, expand \(X_{u_j}=M_{u_j}+\xi_{u_j}\)
conditionally on \(s\). The terms containing exactly one \(\xi\)
vanish. A term with \(k\ge2\) centered amplitudes has expectation at
most
\[
 C_p\tau^{k/2}\|w\|_2^k V^{(p-k)/2}
             =C_p\vartheta^{k/2}V^{p/2}.
 \tag{BR8}
\]
Conditional Hölder gives the first factors, and ordinary Hölder with
BR4 gives the remaining factors. Summing the finitely many terms
proves the comparison at common denominator \(V^{p/2}\). BR5 changes
that denominator to \(P^{p/2}\) at cost \(C_p\vartheta\). The
logarithmic assertion follows directly from BR5.

There is a useful simultaneous version. For a fixed source list of
length \(d\), define
\[
 Z_X(z)=E\exp\left\{\sum_{j=1}^dz_jX_{u_j}/\sqrt V\right\},
 \quad
 Z_M(z)=E_\nu\exp\left\{\sum_{j=1}^dz_jM_{u_j}/\sqrt P\right\},
 \qquad z\in\mathbb C^d.
 \tag{BR9}
\]
These are entire functions. With \(|z|_1=\sum_j|z_j|\),
\[
 \boxed{|Z_X(z)-Z_M(z)|
       \le C\vartheta |z|_1^2\exp(C|z|_1^2).}
 \tag{BR10}
\]
Here the constants depend on the fixed list length and the uniform
moment constants, not on \(z\), volume or source support.

For clarity, this bound does not require differentiating a real
generating-function inequality. At common denominator \(\sqrt V\),
let
\(A=\sum_jz_jM_{u_j}/\sqrt V\) and
\(B=\sum_jz_j\xi_{u_j}/\sqrt V\). Conditional centering gives
\(E[e^A B]=0\), and Taylor's identity gives
\[
 E(e^{A+B}-e^A)
    =\int_0^1(1-t)E[B^2e^{A+tB}]\,dt.
 \tag{BR11}
\]
BR4 at order four bounds \((E|B|^4)^{1/2}\) by
\(C\vartheta |z|_1^2\). For real \(r\) with
\(|r_x|\le |z|_1w_x\), physical GHS and conditional Jensen give
\[
 Ee^{X_r}\le e^{|z|_1^2V/2},\qquad
 E_\nu e^{M_r}\le e^{|z|_1^2V/2}.
\]
Hölder therefore bounds the exponential moment of every convex
combination of the mean and physical real sources by the same Gaussian
envelope. Cauchy--Schwarz in BR11 proves BR10 at denominator \(V\).
To change it to \(P\), integrate the scalar rescaling parameter between
\(\sqrt{P/V}\) and one. The linear source is centered, so
\(E[Ue^{aU}]=E[U(e^{aU}-1)]\); a second Taylor identity and the same
Gaussian envelope bound this derivative by
\(C|z|_1^2e^{C|z|_1^2}\). BR5 then pays the rescaling by
\(C\vartheta\). This also proves entire convergence on every compact
source set whenever \(\vartheta\to0\), and Cauchy's formula recovers
all mixed source derivatives.

The physical/mean coupling already present in BR2 also gives, for a
real source vector,
\[
 E\left\|X/\sqrt V-M/\sqrt P\right\|_2^2
                                      \le C_d\vartheta.
 \tag{BR12}
\]
Thus its bounded-Lipschitz distance is at most
\(C_d\sqrt\vartheta\). For \(f\in C_b^2(\mathbb R^d)\), conditional
Taylor expansion before changing the normalizer improves the error to
\[
 \left|E f(X/\sqrt V)-E_\nu f(M/\sqrt P)\right|
 \le C_d\vartheta
           (\|D^2f\|_\infty+\|Df\|_\infty).
 \tag{BR13}
\]
These are weak-law and source comparisons. In a finite graph the mean
field has finitely many values, so total variation between it and the
physical field is generally one.

## 3. The exact conditional correction is an endpoint term

Let \(\beta(\tau)\) be any finite \(C^1\) curve in \(I\), on a compact
positive softness interval. The graph and the source profiles are fixed
along this curve. Write
\[
 D=\partial_\tau+\beta'(\tau)\partial_\beta.
 \tag{BR14}
\]
Let \(H(s;\tau,\beta)\) be the complete unnormalized log sign weight,
with any differentiable sign-independent normalization. Its score is
\[
 \mathscr S(s)=D H(s;\tau,\beta),\qquad
 \frac d{d\tau}\nu(s)
       =\nu(s)[\mathscr S(s)-E_\nu\mathscr S].
 \tag{BR15}
\]
For a differentiable sign observable \(A_\tau(s)\), define the exact
expectation derivative
\[
 \mathfrak D_\nu A=E_\nu[D A]
                         +\operatorname{Cov}_\nu(A,\mathscr S).
 \tag{BR16}
\]

The full conditional polynomial is
\[
 \mathcal P_F(s)=E[F_X\mid s]=F_M(s)+\mathcal H_F(s),
\]
\[
 \mathcal H_F(s)=
 \sum_{\substack{A\subseteq\{1,\ldots,p\}\\ |A|\ge2}}
       \left(\prod_{j\notin A}M_{u_j}(s)\right)
                    E\left[\prod_{j\in A}\xi_{u_j}\,\middle|\,s\right].
 \tag{BR17}
\]
Every centered conditional moment is kept; this is not a Gaussian
truncation. The exact derivative identity is
\[
 \frac d{d\tau}E F_X
       =\mathfrak D_\nu F_M+\mathfrak D_\nu\mathcal H_F.
 \tag{BR18}
\]
In particular,
\[
 \int_{\tau_-}^{\tau_+}
   \left[E_\nu D\mathcal H_F+
          \operatorname{Cov}_\nu(\mathcal H_F,\mathscr S)\right]d\tau
       = E_{\nu_+}\mathcal H_F(\tau_+)
                         -E_{\nu_-}\mathcal H_F(\tau_-).
 \tag{BR19}
\]
Both terms inside the bracket are essential. A bound on the endpoint
observable does **not** bound either derivative or bulk covariance
separately.

Variance normalization is handled without distributing a singular or
large derivative across those two terms. Define the exact scalar
counterterm
\[
 \mathcal R_F(\tau)=
       \frac{E_\nu\mathcal P_F}{V^{p/2}}
           -\frac{E_\nu F_M}{P^{p/2}}.
 \tag{BR20}
\]
BR7 gives \(|\mathcal R_F|\le C_p\vartheta\), and therefore
\[
 \boxed{
 \mathfrak m_X(\tau_+)-\mathfrak m_X(\tau_-)
 =\mathfrak m_M(\tau_+)-\mathfrak m_M(\tau_-)
       +O_p(\vartheta_-+\vartheta_+).}
 \tag{BR21}
\]
Similarly,
\[
 \boxed{
 \log\frac{V_+}{V_-}
   =\log\frac{P_+}{P_-}
          +O(\vartheta_-+\vartheta_+).}
 \tag{BR22}
\]
No variation norm of \(\beta\) occurs in BR21--BR22. The individual
integrals of the absolute values of the two terms in BR19 can be large;
they are not claimed to vanish. The removal is an exact integration of
the complete counterterm.

For example, in one source, if \(C_k(s)\) are the centered conditional
cumulants, then
\[
 E[X^2\mid s]=M^2+C_2,
\]
\[
 E[X^4\mid s]=M^4+6M^2C_2+4MC_3+C_4+3C_2^2.
 \tag{BR23}
\]
The third cumulant and the complete fourth cumulant in BR23 must be
retained when taking a path derivative, even though their endpoint
contributions are small.

### 3.1 An exact conditional Appell representative

The same removal can be made at the observable level. Let
\(K_s(t)=\log E[e^{t(X-M)}\mid s]\) near zero, and define polynomials
\(\mathcal W_{n,s}\) by the formal identity
\[
 e^{tX-K_s(t)}
       =\sum_{n\ge0}\mathcal W_{n,s}(X)t^n/n!.
 \tag{BR24}
\]
Only finitely many actual cumulants are needed for a specified degree.
Conditional expectation gives exactly
\[
 E[\mathcal W_{n,s}(X)\mid s]=M^n.
 \tag{BR25}
\]
For instance,
\[
 \mathcal W_{2,s}=X^2-C_2,
 \qquad
 \mathcal W_{4,s}=X^4-6C_2X^2-4C_3X+3C_2^2-C_4.
 \tag{BR26}
\]
A multivariate version follows by formal source differentiation. This
is a polynomial observable of the original probability space. It is
not a claim that an independent Gaussian has been subtracted from the
field. Differentiating its expectation includes derivatives of all the
displayed conditional coefficients; BR19 is the integrated form of
their cancellation.

## 4. The remaining exact evolution lives in the sign law

Define the full odd drift
\[
 d_x(s)=D m_x(s),\qquad D_u=\sum_xu_xd_x(s),\qquad
 \mathcal L_dF_M=\sum_{j=1}^p D_{u_j}\prod_{i\ne j}M_{u_i}.
 \tag{BR27}
\]
Its symbol \(d_x\) is a velocity, not a lattice degree. Define
\[
 \mathcal C^M_{F,w}(A)=
    \operatorname{Cov}_\nu(F_M,A)
       -\frac p2\frac{E_\nu F_M}{P}
                            \operatorname{Cov}_\nu(M_w^2,A),
\]
\[
 \mathcal T^M_{F,w}(d)=P^{-p/2}
   \left[E_\nu\mathcal L_dF_M
       -p\frac{E_\nu F_M}{P}E_\nu(M_wD_w)\right].
 \tag{BR28}
\]
Direct differentiation of the finite sum over signs gives
\[
 \boxed{
 \frac d{d\tau}\frac{E_\nu F_M}{P^{p/2}}
 =\mathcal T^M_{F,w}(d)
                   +P^{-p/2}\mathcal C^M_{F,w}(\mathscr S),}
 \tag{BR29}
\]
\[
 \boxed{
 \frac d{d\tau}\log P
 =\frac{2E_\nu(M_wD_w)}{P}
           +\frac{\operatorname{Cov}_\nu(M_w^2,\mathscr S)}{P}.}
 \tag{BR30}
\]
Combining BR21--BR22 with these identities yields the paid physical
ledger
\[
 \begin{split}
 |\mathfrak m_X(\tau_+)-\mathfrak m_X(\tau_-)|
 \le{}&C_p(\vartheta_-+\vartheta_+)\\
 &+\int_{\tau_-}^{\tau_+}
   \left|\mathcal T^M_{F,w}(d)
                +P^{-p/2}\mathcal C^M_{F,w}(\mathscr S)\right|d\tau,
 \end{split}
 \tag{BR31}
\]
\[
 \begin{split}
 \log\frac{V_+}{V_-}
 ={}&\int_{\tau_-}^{\tau_+}
       \left[\frac{2E_\nu(M_wD_w)}{P}
       +\frac{\operatorname{Cov}_\nu(M_w^2,\mathscr S)}{P}\right]d\tau\\
 &+O(\vartheta_-+\vartheta_+).
 \end{split}
 \tag{BR32}
\]
One may separate the two remaining absolute values in BR31 when useful,
but no cancellation between them has been discarded in its statement.

There is still a shared scalar projection criterion. For any real
\(c(\tau)\), let
\[
 \epsilon^M_{\mathcal U}(c)
   =\max_{u\in\{w,u_1,\ldots,u_p\}}
       \frac{\|\sum_xu_x[d_x-cm_x]\|_{L^2(\nu)}}{\sqrt P}.
 \tag{BR33}
\]
Conditional Jensen, physical Gaussian moments and BR5 give
\[
 |\mathcal T^M_{F,w}(d)|\le C_p\epsilon^M_{\mathcal U}(c),
 \qquad
 \left|2E_\nu(M_wD_w)/P-2c\right|
                             \le2\epsilon^M_{\mathcal U}(c).
 \tag{BR34}
\]
The exact scalar drift cancels in normalized shape, as in QG33, but
there is now no separate radial contact integral. Its complete
contribution has already been paid at the two endpoints. Equations
BR31--BR34 do not prove the remaining odd projection or the complete
sign-score covariance estimate.

### 4.1 What happened to the conditional covariance in QG48

Use QG's sign-preserving quantile velocity \(v_\tau\) and its exact
interaction score \(\mathscr B_\tau\). The same integration by parts
can be performed inside every orthant, because its flux is zero at
each face. It gives
\[
 D E[F_X\mid s]
       =E[L_vF_X\mid s]
                    +\operatorname{Cov}(F_X,\mathscr B_\tau\mid s),
\]
\[
 \boxed{d_x(s)=\bar v_x(s)
                  +\operatorname{Cov}(\phi_x,\mathscr B_\tau\mid s).}
 \tag{BR35}
\]
Also \(\mathscr S\) differs from
\(E[\mathscr B_\tau\mid s]\) by a sign-independent constant, by QG45.
Substituting BR17 and BR35 into the physical response gives precisely
BR18. Its difference from the mean-field response is BR19, including
the covariance of \(\mathcal H_F\) with the sign score.

Thus BR31 is not obtained by setting the conditional covariance in
QG48 to zero. Its one-source part is retained in the new odd drift;
all its higher conditional source contractions are combined with the
corresponding complete sign-law correction and integrated exactly.
No derivative of a small observable error has been bounded by the
size of that error.

## 5. The complete drift through its first nonlinear coefficient

The exact mean drift is quasilocal at every fixed finite parameter,
uniformly in the graph. It has more content than QG18. Put
\[
 v=\tau/8,\qquad A=A_G,\qquad N_x=(As)_x,
\]
\[
 P_1(s;\beta)=(\beta A-\tfrac32 I)s,
\]
\[
 (P_2)_x(s;\beta)=
    \beta^2(A^2s)_x+6\beta N_x-\tfrac{87}{8}s_x
                         -\tfrac32\beta^2s_xN_x^2.
 \tag{BR36}
\]
Here \(P_1,P_2\) are vector polynomials, distinct from the one-variable
polynomials named \(P_1(b),P_2(b)\) in RC22. RC26 gives
\[
 m=s+vP_1+v^2P_2+r^{(3)}.
 \tag{BR37}
\]
For every fixed rooted support exponent \(\kappa\), its complete
remainder satisfies
\[
 \|r^{(3)}\|_{\kappa,\mathrm{root}}\le C\tau^3,\quad
 \|\partial_\tau r^{(3)}\|_{\kappa,\mathrm{root}}
                                      \le C\tau^2,\quad
 \|\partial_\beta r^{(3)}\|_{\kappa,\mathrm{root}}
                                      \le C\tau^3.
 \tag{BR38}
\]
The rooted norm means the anchored connected-support norm used for
the mean in QG19 and NC8. Sources at a free boundary use the actual
adjacency matrix throughout BR36; no periodic replacement is made.

The derivative bounds need a genuine extension of RC23, not a formal
derivative of its real inequality. Fix \(\tau_*>0\), use the disk
\(|\tau-\tau_*|\le c\tau_*\), and take a fixed smaller complex
\(\beta\) neighborhood and physical-source polydisc. Then
\(\operatorname{Re}(1/\tau)\ge c'/\tau_*\), and the one-site saddle
integrals have their nonzero leading \(\sqrt\tau\) factors. Expand the
same real radial integrals through the second power of \(\tau\);
the symmetric well cutoff and Gaussian tail estimates used in HF14
and RC24 give a holomorphic complete remainder \(C\tau_*^3\), uniformly
on this disk. The excluded tails are \(O(e^{-c''/\tau_*})\), hence
smaller than the required fixed power. The complex absolute moments
retain the same powers of \(\tau_*\); the connected-edge bookkeeping
and support assignment in RC23 therefore preserve the third-order
remainder in the rooted norm. Cauchy's formula on a concentric disk
of radius proportional to \(\tau_*\) gives its \(\tau\) derivative,
and a fixed-radius \(\beta\) disk gives its \(\beta\) derivative.
A physical-source derivative on a smaller fixed disk gives BR38.
Support-size factors are absorbed by starting with a larger exponent.
This argument does not take a derivative of an infinite-volume
critical parameter.

Differentiating BR37 now yields the complete explicit formula
\[
 \boxed{
 d=\frac18P_1+\frac v4P_2
      +\beta'\left[vAs+v^2\partial_\beta P_2\right]
                 +r_d,
 \quad
 \|r_d\|_{\kappa,\mathrm{root}}
                   \le C(\tau^2+\tau^3|\beta'|),}
 \tag{BR39}
\]
where
\[
 (\partial_\beta P_2)_x
    =2\beta(A^2s)_x+6N_x-3\beta s_xN_x^2.
 \tag{BR40}
\]
At the leading order this is
\[
 d_x=\frac{\beta+\tau\beta'}8N_x-\frac3{16}s_x
                           +O_\kappa(\tau+\tau^2|\beta'|).
 \tag{BR41}
\]
Combining it with QG18 proves the new conditional interaction drift
\[
 \boxed{
 \operatorname{Cov}(\phi_x,\mathscr B_\tau\mid s)
     =\left(\frac\beta{16}+\frac{\tau\beta'}8\right)N_x
                       +O_\kappa(\tau+\tau^2|\beta'|).}
 \tag{BR42}
\]
For a fixed finite curve at its hard endpoint, the leading mean drift
is therefore
\((\beta A/8-3I/16)s\). On a smooth broad source its scalar part is
\(z_\beta=(12\beta-3)/16\), whereas the prior-quantile mean alone
had scalar part \((6\beta-3)/16\). The missing \(6\beta/16\) is
exactly the conditional interaction contribution BR42.

The star term \(s_xN_x^2\) in BR39 is the one treated by the exact
actual-law identity NC12. Its contribution includes the nonlinear
six-neighbor record \(R_x\), an actual heatbath contact, and the
complete difference of the actual and NN conditional specifications.
NC's positive magnetic-response result forbids simply deleting it.
BR39 supplies its coefficient in the full transport drift, but does
not prove that its non-scalar component vanishes.

### 5.1 The even and odd jets are derivatives of the same action

For an explicit record of the remaining even score, put
\(b_x=\beta s_xN_x\), \(K_{xy}=\beta s_xs_y\), and define
\[
 A_1(s;\beta)=\sum_x[\tfrac12b_x^2-\tfrac32b_x],
\]
\[
 \begin{split}
 A_2(s;\beta)={}&\sum_x[-\tfrac12b_x^3
                         +\tfrac{15}{4}b_x^2-\tfrac{87}{8}b_x]\\
 &+\sum_{\{x,y\}\in\mathcal E}
     [K_{xy}(b_x-\tfrac32)(b_y-\tfrac32)+\tfrac12K_{xy}^2].
 \end{split}
 \tag{BR43}
\]
The differentiated complete RC23 action is
\[
 \boxed{
 \mathscr S=\beta'E+\tfrac18A_1+\tfrac v4A_2
       +\beta'[v\partial_\beta A_1+v^2\partial_\beta A_2]
       +r_{\mathscr S}+\text{constant},
 \quad
 \|r_{\mathscr S}\|_\kappa
                   \le C(\tau^2+\tau^3|\beta'|).}
 \tag{BR44}
\]
The source-dependent version satisfies the exact mixed-derivative
identity
\[
 \left.\partial_{h_x}\mathscr S(s;h)\right|_{h=0}
              =D m_x(s)=d_x(s).
 \tag{BR45}
\]
It follows from the finite integral, and BR38 justifies it termwise
for the displayed complete expansion. This is a useful way to keep
the bulk and observable corrections consistent.

The small norm of \(r_{\mathscr S}\) is not an estimate of its
critical bulk covariance. In particular BR44 must not be truncated
inside BR31 using only its local norm. The remaining even insertion
is still the full actual score.

## 6. Consequence for the selected finite critical comparisons

Use the finite observation graphs, two endpoint thermal tubes and
critical boundary capture in ST53--ST57, with
\(\tau_R\downarrow0\) and fixed \(\tau_*>0\). At the lower endpoint,
\(\chi\ge c\) gives \(\vartheta_-\le C\tau_R\to0\). At the upper
endpoint, the paid critical variance capture and thermal tube identify
its source variance with that of the actual critical quartic state,
up to relative error tending to zero. For growing positive block or
smooth-core sources, critical susceptibility divergence implies
\(\chi_+\to\infty\). Hence
\[
 \boxed{\vartheta_-+\vartheta_+
          =\frac{\tau_R}{\chi_-}
                   +\frac{\tau_*}{\chi_+}\longrightarrow0.}
 \tag{BR46}
\]
The same statement holds if both endpoints move, provided their
displayed endpoint ratios tend to zero.

Therefore all conditional amplitude corrections to both the normalized
source moments and the scalar variance ratio are paid by BR21--BR22
on these curves. Their complete contribution does not require QG70's
integrated inverse-susceptibility bound, any quantitative tuning at
intermediate softness, or a bound on \(\beta_R'\). QG's separate
transport estimates remain valid, but are no longer needed to pay
this integrated conditional correction.

The exact reduced obligations are BR31--BR34: an odd projection for
the complete mean drift, and normalized/scalar covariances of the
complete sign score with the retained mean observables. The
\(\beta'\)-dependent terms in BR39 are still present in those
obligations. Bounds at fixed endpoint parameters cannot be used to
claim that their absolute response integrals are small.

This reduces the bulk problem; it does not prove fixed-strength
hard-spin universality, a nonzero fixed-power scaling limit,
non-Gaussianity, rotation invariance, or conformal covariance.
The original full proposition remains open.

## Sources and proof scope

- [conditional-noise-transfer.md](conditional-noise-transfer.md),
  CN2--CN5 and CN15--CN16: complete conditional noise and uniform
  fixed-moment bounds. These are the main quantitative inputs to
  BR7--BR13; the unchanged amplitude proof is not re-audited here.
- [quadratic-response-geometry.md](quadratic-response-geometry.md),
  QG9--QG10, QG18--QG19 and QG44--QG48: exact prior transport,
  conditional mean velocity and the previously unpaid conditional
  interaction covariance. BR35 identifies its precise disposition.
- [reflection-positive-completion.md](reflection-positive-completion.md),
  RC23--RC27, and
  [nonlinear-observable-correctors.md](nonlinear-observable-correctors.md),
  NC8 and NC12: complete second-order action and actual conditional
  mean. BR38 supplies the additional softness-derivative remainder
  needed for BR39 and BR44.
- [critical-hardening-flow.md](critical-hardening-flow.md), HF14:
  the complex-softness sector method, extended by one order in BR38.
  Its hard-endpoint calibration and the ST53--ST57 endpoint ledger are
  retained, without differentiating the infinite critical curve.
- Daniel Ueltschi, *Cluster expansions and correlation functions*,
  Moscow Mathematical Journal 4 (2004), 511--522,
  [arXiv:math-ph/0304003v3](https://arxiv.org/abs/math-ph/0304003v3):
  the inherited hard-core polymer convergence input behind the
  normally convergent complete action. The source entry was refreshed;
  no new general cluster-expansion theorem is asserted here.

All new endpoint and response identities are derived above. Only this
unit is modified.

At final synchronization, the opening PCt1–PCt12 of session 6's
[pressure-calibration-contact.md](https://github.com/TheorySwampland/ising-model-cache/blob/d2b01c344bc5b29269ca702f402468db5e27ae32/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/pressure-calibration-contact.md)
was also read. It extends QG's radial velocity estimate to the complete
bounded physical-source log-MGF and identifies its leading
\(\|h\|_2^2/16\) contact. That concurrent result complements the
endpoint treatment here; it is not a proof input to BR1–BR46 or a
bound on the remaining complete sign-score covariance.
