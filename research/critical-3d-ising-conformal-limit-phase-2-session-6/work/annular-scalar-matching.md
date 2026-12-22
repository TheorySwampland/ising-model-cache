# Annular endpoint certificates for the complete scalar determinant

Date: 2026-10-29, UTC. Tenth exploration batch.
Starting main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
Status: new author derivations using the explicitly identified
inherited inputs; not independently reviewed or formally certified.
No literature novelty claim is made.

## 1. Result and the distinction between the two source laws

The new session-8 remote-source theorems [QSI] and [AS] pay local
decoupling when both source endpoints are outside the observation
region. Their local limiting law is the ordinary sourceless law.
The determinant in [GS] instead observes marks at the endpoints of
an actual connected pair. This note gives a quantitative interface
for that remaining problem.

For the complete bounded corrected mark, the exact determinant is
the sum of an averaged endpoint conditional covariance and the
variance of endpoint conditional means. The covariance is signed.
The new annular bound removes nearby pairs and Gaussian tails at
explicit costs. A further finite-exploration version expresses the
unpaid part through finitely many local bond observables, with its
actual missing-connectivity cost retained.

The same argument identifies a direct obstruction to using remote
source decoupling as endpoint decoupling: conditioning the remote
source cluster to visit a fixed box forces a local arm in that box.
Its conditioned law can have total variation arbitrarily close to
one from the ordinary local FK law, even while the unconditioned
comparison tends to zero.

All statements below keep a fixed sufficiently large finite \(g\)
and the actual critical nearest-neighbor quartic/FK law. Put
\(v=(8g)^{-1}\), \(\beta=\beta_c(g)\), and write
\(\mathbb P(dr,d\omega)\) for its uncolored amplitude/bond law.
Conditional cluster colors are independent fair signs,
\(\phi_x=r_xs_x\). In particular,
\[
 H(x-y)=E[s_xs_y]=\mathbb P(x\leftrightarrow y),\qquad
 G(x-y)=E[\phi_x\phi_y]
       =E[r_xr_y\mathbf1_{\{x\leftrightarrow y\}}].
 \tag{AM1}
\]
Here \(H(z)>0\) for every finite \(z\). Define the two probability
laws
\[
 \nu_s^{xy}(dr,d\omega)
   =\frac{\mathbf1_{\{x\leftrightarrow y\}}}{H(x-y)}
                       \mathbb P(dr,d\omega),
\]
\[
 \nu_\phi^{xy}(dr,d\omega)
   =\frac{r_xr_y\mathbf1_{\{x\leftrightarrow y\}}}{G(x-y)}
                       \mathbb P(dr,d\omega).
 \tag{AM2}
\]
The first is the connection bias needed for the own-sign
regression. The second is the amplitude/bond marginal of QSI's
physical source current, exactly QEC25. They are different laws.
For a bounded bond function \(F\), their exact relation is
\[
 E_{\nu_s^{xy}}F
  =\frac{E_{\nu_\phi^{xy}}[F/(r_xr_y)]}
          {E_{\nu_\phi^{xy}}[1/(r_xr_y)]}.
 \tag{AM3}
\]
The denominator equals \(H(x-y)/G(x-y)\). These expectations are
finite by AM2; no uniform reciprocal-amplitude estimate is asserted.
Neither ordinary physical source-current TV nor a local common
kernel is silently substituted for AM3.

### Adopted inputs

The complete mark from session 7's [CC], as used in [CM], is
\[
 q_x(\omega)
   =\rho_x(\omega)+v b_\beta[I_x(\omega)-k_x(\omega)]
   =z_{g,\beta}+b_x(\omega),\qquad
 z_{g,\beta}=1+v(6\beta-\tfrac32),
 \tag{AM4}
\]
where \(\rho_x=E[r_x\mid\omega]\),
\(b_\beta=\beta(1+\coth\beta)\),
\(k_x=\sum_{y\sim x}\omega_{xy}\), and
\(I_x=\sum_{y\sim x}E[1-e^{-2\beta r_xr_y}\mid\omega]\).
It is translation and reflection covariant. For some \(\kappa>0\),
\[
 M:=\|b_0\|_\infty\le C_gv^2,\qquad
 \sum_e e^{\kappa\,{\rm dist}(0,e)}\delta_e b_0
                           \le C_gv^2 .
 \tag{AM5}
\]
All hardening orders remain in \(q\).

Take the one Gaussian already sufficient in GS,
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 S_R=\sum_xw_R(x)s_x,\quad X_R=\sum_xw_R(x)\phi_x,\quad
 V_R=ES_R^2,\quad \chi_R=V_R/\|w_R\|_2^2 .
 \tag{AM6}
\]
CM6 and the actual susceptibility input adopted there give
\[
 \frac{\|X_R-\sum_xw_R(x)s_xq_x\|_2}{\sqrt{V_R}}
       \le \epsilon_R,\qquad
 \chi_R\ge c_g R^{4/3},
\]
\[
 \epsilon_R\le C_g
  \left[\sqrt{v/\chi_R}+v/\sqrt{\chi_R}
                         +vR^{-2}+v^2R^{-1}\right]\longrightarrow0 .
 \tag{AM7}
\]
The physical infrared bound, GS5's positive-source comparison, and
GS15's Gaussian dilation inequality are also adopted. No new
critical mixing premise is included among these inputs.

## 2. The exact source-pair determinant

Define the deterministic Gaussian autocorrelation and the actual
pair displacement distribution
\[
 a_R(z)=\sum_xw_R(x)w_R(x+z),\qquad
 \pi_R(z)=\frac{a_R(z)H(z)}{V_R}.
 \tag{AM8}
\]
Nonnegative sign correlations make \(\pi_R\) a probability measure.
Equivalently, choose \((x,y)\) with weight
\(w_R(x)w_R(y)H(x-y)/V_R\), then sample the bonds using
\(\nu_s^{xy}\). This is the two-root version of CM23's
squared-source-mass cluster bias.

For any bounded translation- and reflection-covariant scalar bond
mark \(b\), set
\[
 m(z)=E[b_0\mid0\leftrightarrow z],\qquad
 h(z)=\operatorname{Cov}(b_0,b_z\mid0\leftrightarrow z).
 \tag{AM9}
\]
Point reflection \(u\mapsto z-u\) preserves the actual law and the
connection event and interchanges the two marks. Therefore
\[
 E[b_z\mid0\leftrightarrow z]=m(z),\qquad m(-z)=m(z).
 \tag{AM10}
\]
The equality of endpoint means is used below; it is not replaced
by a one-ended limiting-law assertion.

Let \(Y_R=\sum_xw_R(x)s_x(z_{g,\beta}+b_x)\). Conditional coloring
and translation invariance give
\[
 \frac{EY_RS_R}{V_R}
    =z_{g,\beta}+E_{\pi_R}m,
\]
\[
 \boxed{\quad
 d_{q,R}^{\,2}:=\inf_c\frac{E(Y_R-cS_R)^2}{V_R}
      =E_{\pi_R}h+\operatorname{Var}_{\pi_R}m .
 \quad}
 \tag{AM11}
\]
Indeed, for any real \(u\),
\[
 \frac{E(Y_R-(z_{g,\beta}+u)S_R)^2}{V_R}
   =\sum_z\pi_R(z)
       E[(b_0-u)(b_z-u)\mid0\leftrightarrow z]
   =E_{\pi_R}[h+(m-u)^2].
 \tag{AM12}
\]
Minimizing over \(u\) proves AM11.

The entire expression in AM11 is nonnegative. Individual \(h(z)\)
and their average have no sign asserted here. In particular,
AM11 is not a variance decomposition with two automatically
nonnegative terms. Replacing its first term by
\(E_{\pi_R}|h|\) gives a valid sufficient bound.

Write \(c_R=EX_RS_R/V_R\) and
\(d_R=\inf_c\|X_R-cS_R\|_2/\sqrt{V_R}\), as in GS1. Contraction
of orthogonal projection onto the span of \(S_R\), together with
AM7, gives
\[
 |d_R-d_{q,R}|\le\epsilon_R,\qquad
 |c_R-z_{g,\beta}-E_{\pi_R}m|\le\epsilon_R .
 \tag{AM13}
\]
This pays the full radial and bond-contact replacement before any
endpoint factorization is requested.

## 3. Nearby pairs and Gaussian tails have explicit costs

For \(L\ge1\), write
\(\chi_H(L)=\sum_{|z|_\infty\le L}H(z)\). The adopted inputs imply
\[
                         \chi_H(L)\le C_g L^2.
 \tag{AM14}
\]
Here is a derivation that does not require a pointwise comparison
between \(H\) and \(G\). For integer \(L\), let
\(u=\mathbf1_{B_{2L}}\). Its autocorrelation is at least \(cL^3\)
on \(B_L\), so
\[
 ES(u)^2\ge cL^3\chi_H(L).
 \]
GS5 gives \(m_0^2ES(u)^2\le EX(u)^2\). The physical infrared bound
\(G(z)\le C_g/(1+|z|_\infty)\) gives
\(EX(u)^2\le C_g L^5\), by summing first over the displacement
inside \(B_{4L}\). These bounds prove AM14; rounding covers real
\(L\).

Cauchy--Schwarz gives \(a_R(z)\le\|w_R\|_2^2\). Consequently
\[
 \pi_R\{|z|_\infty\le L\}
   \le\frac{\chi_H(L)}{\chi_R}
   \le C_g L^2R^{-4/3}.
 \tag{AM15}
\]
This is an all-scale estimate; no record-scale growth or presumed
susceptibility asymptotic is used.

For the outer tail, if \(|x-y|_\infty>KR\), then
\(|x|^2+|y|^2>K^2R^2/2\), and hence
\[
 w_R(x)w_R(y)
   \le e^{-K^2/8}w_{\sqrt2R}(x)w_{\sqrt2R}(y).
 \]
GS15 gives \(V_{\sqrt2R}/V_R\le8\). Thus
\[
                    \pi_R\{|z|_\infty>KR\}\le8e^{-K^2/8}.
 \tag{AM16}
\]
Both estimates concern the actual connection-weighted pair law.
No unweighted pair counting is substituted for it.

Let
\[
 A=A_{R,L,K}=\{z:L<|z|_\infty\le KR\},\quad
 p_A=\pi_R(A),\quad \tau_A=1-p_A .
 \]
Then
\[
 \boxed{\quad
 \tau_A\le C_g L^2R^{-4/3}+8e^{-K^2/8}.
 \quad}
 \tag{AM17}
\]
Below \(p_A>0\); the useful regimes have \(p_A\) bounded away
from zero.

## 4. A local-mark annular certificate and its running coefficient

Let \(b^{[\ell]}_0\) be the value of \(b_0\) after setting all
bonds at distance greater than \(\ell\) from the origin to zero,
and let \(b_x^{[\ell]}\) be its translate. The distance is the
minimum \(\ell^\infty\) distance from the root to an edge
endpoint. This cylinder version preserves reflection covariance,
and AM5 gives
\[
 \|b^{[\ell]}_0\|_\infty\le M,\qquad
 \delta_\ell:=\|b_0-b_0^{[\ell]}\|_\infty
                         \le C_gv^2e^{-\kappa\ell}.
 \tag{AM18}
\]
Conditional coloring gives the useful direct field estimate
\[
 \frac{\|\sum_xw_R(x)s_x(b_x-b_x^{[\ell]})\|_2}
              {\sqrt{V_R}}\le\delta_\ell.
 \tag{AM19}
\]
Indeed each cluster's coefficient has absolute value at most
\(\delta_\ell\sum_{x\in C}w_R(x)\). This avoids taking a square
root of an error in a second-moment identity.

Define \(m_\ell,h_\ell\) by AM9 for \(b^{[\ell]}\), and let
\[
 \mu_A^\ell=E_{\pi_R(\cdot\mid A)}m_\ell,\qquad
 \mathcal C_A^\ell
    =E_{\pi_R(\cdot\mid A)}|h_\ell|,\qquad
 (\mathcal O_A^\ell)^2
    =\operatorname{Var}_{\pi_R(\cdot\mid A)}m_\ell .
 \tag{AM20}
\]
The first unpaid quantity is an average of two-endpoint connected
mark covariances. The second measures how the one-end mean varies
over the actual pair distances and directions at this scale.

**Annular certificate.** The physical determinant and regression
coefficient satisfy
\[
 \boxed{\quad
 d_R\le\epsilon_R+\delta_\ell+
     \sqrt{\mathcal C_A^\ell+(\mathcal O_A^\ell)^2
                                      +4M^2\tau_A},
 \quad}
 \tag{AM21}
\]
\[
 \boxed{\quad
 |c_R-(z_{g,\beta}+\mu_A^\ell)|
       \le\epsilon_R+\delta_\ell+2M\tau_A.
 \quad}
 \tag{AM22}
\]

To prove AM21, use the trial scalar
\(z_{g,\beta}+\mu_A^\ell\) in AM12 for the cylinder mark.
On \(A\), its pair average is
\[
 p_A\{E_{\pi_R(\cdot\mid A)}h_\ell
                              +(\mathcal O_A^\ell)^2\}.
 \]
On \(A^c\), each product
\((b^{[\ell]}_0-\mu_A^\ell)(b^{[\ell]}_z-\mu_A^\ell)\)
has absolute value at most \(4M^2\). Bound the first signed
average by \(\mathcal C_A^\ell\), use \(p_A\le1\), and apply
AM7 and AM19. For AM22, the full mean of \(m_\ell\) differs
from its conditional mean on \(A\) by at most \(2M\tau_A\);
AM13 and AM19 pay the remaining two errors.

For example, fix \(0<\varepsilon<2/3\), let
\(L_R=R^{2/3-\varepsilon}\), and let \(K_R,\ell_R\to\infty\).
Then \(\tau_A\to0\) and \(\delta_{\ell_R}\to0\).
Vanishing of just
\[
                  \mathcal C_A^{\ell_R}
                    +(\mathcal O_A^{\ell_R})^2
                         \longrightarrow0
 \tag{AM23}
\]
would prove \(d_R\to0\). By GS23--GS27, that proves strong
whole-Schwartz matching with the running coefficient \(c_R\).
It does not require uniqueness of an entire local-IIC law.
AM23 is sufficient; it is not claimed necessary, since the
signed identity AM11 allows cancellations.

AM22 makes the remaining scalar drift explicit: even if AM23
holds, the common annular mean \(\mu_A^{\ell_R}\) may vary with
\(R\). A fixed scalar still needs its convergence, equivalently
the separate signed-drift condition in GS32--GS34 once \(d_R\to0\).
No convergence of that mean, or vanishing of AM23, is proved here.

The deterministic truncation costs can be made polynomial.
For \(a>0\), taking
\(K_R=\sqrt{8a\log R}\) and
\(\ell_R=(a/\kappa)\log R\), with harmless rounding, gives
\[
 \tau_A\le C_gR^{-2\varepsilon}+8R^{-a},
 \qquad \delta_{\ell_R}\le C_gv^2R^{-a}.
 \tag{AM24}
\]
The remaining annulus then contains only finitely many
displacements of size at most \(R\sqrt{8a\log R}\).

## 5. Finite pair moments and finite bond observations

For \(z\in A\), define the three unnormalized quantities
\[
 H_z=\mathbb P(0\leftrightarrow z),\quad
 B_z=E[b^{[\ell]}_0\mathbf1_{\{0\leftrightarrow z\}}],\quad
 J_z=E[b^{[\ell]}_0b^{[\ell]}_z
                              \mathbf1_{\{0\leftrightarrow z\}}].
 \tag{AM25}
\]
Let \(\mathcal N_A=\sum_{z\in A}a_R(z)H_z=V_Rp_A\).
Then the annular certificate uses precisely
\[
 \mu_A^\ell=\frac{\sum_Aa_R(z)B_z}{\mathcal N_A},
\]
\[
 \mathcal C_A^\ell
    =\frac{\sum_Aa_R(z)|J_z-B_z^2/H_z|}{\mathcal N_A},
\qquad
 (\mathcal O_A^\ell)^2
    =\frac{\sum_Aa_R(z)B_z^2/H_z}{\mathcal N_A}
                            -(\mu_A^\ell)^2 .
 \tag{AM26}
\]
There are finitely many pairs. Moreover
\(|B_z|\le MH_z\), \(|J_z|\le M^2H_z\), and
\(|J_z-B_z^2/H_z|\le M^2H_z\), the last by conditional
Cauchy--Schwarz. The rare connection probabilities in AM26
remain inside their correct pair weights.

Connection in AM25 is still an event of the infinite critical
model. It can be replaced by a finite observation at a quantified
cost. Put
\[
 D_N(z)=B_N(0)\cup B_N(z),\qquad
 I_{z,N}=\mathbf1_{\{0\leftrightarrow z
                          \text{ using edges in }D_N(z)\}}.
 \tag{AM27}
\]
The domain is invariant under \(u\mapsto z-u\), so the equality
of conditional endpoint means survives. Take \(N\ge\ell+1\)
so that the two cylinder marks also use only finitely many bonds
in this domain. Define \(H_{z,N},B_{z,N},J_{z,N}\) by replacing
the connection indicator in AM25 with \(I_{z,N}\). Their
expectations are still under the actual infinite critical
law; no finite-volume Gibbs law has been substituted.

Let
\[
 r_{z,N}=H_z-H_{z,N}\ge0,\qquad
 \eta_N=\frac{\sum_{z\in A}a_R(z)r_{z,N}}{\mathcal N_A}.
 \tag{AM28}
\]
This is exactly the probability, under the annular source-pair
law, that the finite connection observation misses the actual
connection. Its errors in the unnormalized moments are
\[
 |B_z-B_{z,N}|\le Mr_{z,N},\qquad
 |J_z-J_{z,N}|\le M^2r_{z,N}.
 \tag{AM29}
\]
Define \(\mu_{A,N}^\ell,\mathcal C_{A,N}^\ell,
(\mathcal O_{A,N}^\ell)^2\) by the formulas AM26 with all three
moments replaced by their finite-observation versions and
\(\mathcal N_{A,N}=\sum_Aa_RH_{z,N}>0\). Terms \(0/0\) are
defined to be zero; their pair mass is zero.

These finite quantities obey
\[
 |\mu_A^\ell-\mu_{A,N}^\ell|\le2M\eta_N,\qquad
 |\mathcal C_A^\ell-\mathcal C_{A,N}^\ell|\le5M^2\eta_N,
\]
\[
 |(\mathcal O_A^\ell)^2-(\mathcal O_{A,N}^\ell)^2|
                                      \le8M^2\eta_N .
 \tag{AM30}
\]
Here are details of the nonlinear terms. On the cone
\(|B|\le MH\), the function \(F(B,H)=B^2/H\), extended by
\(F(0,0)=0\), has derivative bounds
\(|\partial_BF|\le2M\), \(|\partial_HF|\le M^2\).
The segment joining the full and finite pairs stays in that
cone. AM29 therefore gives
\[
 |B_z^2/H_z-B_{z,N}^2/H_{z,N}|
                                      \le3M^2r_{z,N}.
 \]
The raw covariance absolute-value sum changes by at most
\(4M^2\mathcal N_A\eta_N\), and changing its normalization
costs at most \(M^2\eta_N\). This proves the constant five.
The normalized sum of \(B^2/H\) changes by at most
\(4M^2\eta_N\). The two normalized means differ by at most
\(2M\eta_N\), so their squares differ by at most
\(4M^2\eta_N\). This proves the constant eight.

Combining AM21--AM22 and AM30 gives the finite-bond certificate
\[
 \boxed{\quad
 d_R\le\epsilon_R+\delta_\ell+
  \sqrt{\mathcal C_{A,N}^\ell+(\mathcal O_{A,N}^\ell)^2
                     +4M^2\tau_A+13M^2\eta_N},
 \quad}
 \tag{AM31}
\]
\[
 \boxed{\quad
 |c_R-(z_{g,\beta}+\mu_{A,N}^\ell)|
   \le\epsilon_R+\delta_\ell+2M(\tau_A+\eta_N).
 \quad}
 \tag{AM32}
\]

The exploration cost in this certificate has an actual one-arm
upper bound. Write
\[
 \alpha_0(N)=\mathbb P(0\leftrightarrow\partial B_N
                                  \text{ inside }B_N).
 \]
If a connection from 0 to \(z\) exists but none stays in
\(D_N(z)\), an open path from 0 exits \(B_N(0)\).
Therefore \(r_{z,N}\le\alpha_0(N)\), and
\[
 \eta_N\le
  \frac{\alpha_0(N)\sum_{z\in A}a_R(z)}{V_Rp_A}
  \le\frac{C_gR^{5/3}\alpha_0(N)}{p_A}.
 \tag{AM33}
\]
The last step uses
\(\sum_z a_R(z)=\|w_R\|_1^2\le CR^6\),
\(\|w_R\|_2^2\ge cR^3\), and AM7.
Critical FK nonpercolation, already adopted in QSI28, gives
\(\alpha_0(N)\to0\). Thus for each finite source scale the
certificate is approximable by finite bond observations to any
chosen accuracy. A growing-scale implementation must actually
pay \(R^{5/3}\alpha_0(N)\), or the sharper measured \(\eta_N\).
No polynomial one-arm rate or assertion \(N=O(R)\) is made.

For instance, after arranging \(p_A\ge1/2\), one can choose
\(N_R\) so large that
\(\alpha_0(N_R)\le R^{-5/3-a}\). Existence follows from
nonpercolation; its size has no rate in the present inputs.
AM31 then has only the two finite-observation endpoint
quantities unpaid, besides explicitly vanishing errors.
This is a finite diagnostic for a possible new estimate, not
evidence that the diagnostic tends to zero.

## 6. Conditioning on intrusion defeats ordinary local recovery

The scopes of QSI and AS can be checked inside the actual law.
Fix \(m<N\) and source endpoints \(x,y\notin B_N\).
Under either law in AM2 let \(C\) be their common FK cluster,
\[
 E_m=\{C\cap B_m\ne\varnothing\},\qquad
 A_{m,N}=\{B_m\leftrightarrow\partial B_N
                              \text{ using edges in }B_N\}.
 \tag{AM34}
\]
Whenever \(E_m\) occurs, a path in \(C\) to either source has
a first exit from \(B_N\), so \(A_{m,N}\) occurs. Set
\(\alpha_m(N)=\mathbb P(A_{m,N})\). Provided
\(\nu^{xy}(E_m)>0\), the local bond law consequently satisfies
\[
 \boxed{\quad
 \left\|
  \operatorname{Law}_{\nu^{xy}}(\omega_{E(B_N)}\mid E_m)
        -\operatorname{Law}_{\mathbb P}(\omega_{E(B_N)})
       \right\|_{\rm TV}
                  \ge1-\alpha_m(N).
 \quad}
 \tag{AM35}
\]
This holds for both the sign connection bias and the physical
current-source bias. For fixed \(m\), nonpercolation makes the
right side approach one as \(N\to\infty\).

There is an exact quantitative cost even for QSI35/AS22's
stronger joint comparison. Let \(L_N\) denote the local bonds
in \(B_N\), let \(\mathcal G_C\) be the complete source-cluster
record, and put
\[
 P=\operatorname{Law}_{\nu_\phi^{xy}}(L_N,\mathcal G_C),\qquad
 Q=\operatorname{Law}_{\mathbb P}(L_N)
                         \otimes\operatorname{Law}_{P}(\mathcal G_C),
 \quad p_m=\nu_\phi^{xy}(E_m).
 \]
The event \(E_m\) is record measurable, and has probability
\(p_m\) under both \(P\) and \(Q\). Since
\(P(E_m\cap A_{m,N})=p_m\) while
\(Q(E_m\cap A_{m,N})=p_m\alpha_m(N)\),
\[
 \boxed{\quad
 \|P-Q\|_{\rm TV}\ge p_m[1-\alpha_m(N)],\qquad
 \|P(\cdot\mid E_m)-Q(\cdot\mid E_m)\|_{\rm TV}
                           \le\frac{\|P-Q\|_{\rm TV}}{p_m}.
 \quad}
 \tag{AM36}
\]
The second inequality is restriction of the signed measure to
an event on which both masses agree, followed by normalization.
Thus an absolute unconditioned error \(\varepsilon\) pays only
\(\varepsilon/p_m\) after conditioning. AM35 shows that, for
this actual intrusion event, the conditional comparison really
can remain maximally far from ordinary recovery.

QSI29 and AS21 show that \(p_m\to0\) in their paid
remote-source regimes. Their result is fully consistent with
AM35--AM36. It does not supply a relative error \(o(p_m)\);
indeed the comparison with the ordinary local law in AM36
cannot have that relative error when \(1-\alpha_m(N)\) is
bounded below.

The obstruction is even more direct at an endpoint. For
\(|z|_\infty>N\), under \(\nu_s^{0z}\) or
\(\nu_\phi^{0z}\), the local event
\(0\leftrightarrow\partial B_N\) has probability one.
Its ordinary probability is \(\alpha_0(N)\). Hence the
endpoint local law is at TV distance at least
\(1-\alpha_0(N)\) from the ordinary local law. QSI21 also
explicitly requires both sources outside the observed vertices:
its amplitude kernel QSI19 changes at a source vertex.

This rules out importing the *ordinary-local-law conclusion*
of AS/QSI at the connected roots. It does not rule out a
two-endpoint factorization into appropriate connected-root
marginals. The mark-specific averages AM20 or their finite
versions in AM31 state exactly the weaker factorization and
same-scale mean-control estimates that would suffice.

## 7. What has advanced and what remains open

The paid results are the exact signed endpoint decomposition
AM11, the all-scale annular budgets AM17, the complete-mark
certificate AM21--AM22, and its finite-bond form AM31--AM33.
They distinguish connected endpoint covariance, variation of a
single endpoint mean within one scale, and subsequent drift
of that running mean across scales. The finite observation
errors and the physical versus sign source biases are explicit.

AM35--AM36 is an actual-model conditioning obstruction, not an
abstract counterexample: the source-cluster intrusion event
forces a local arm. It explains why the new remote-source
decoupling theorem does not by itself pay the endpoint
certificate.

No decay of the two quantities in AM23 is established. A
complete mark-specific connected-root estimate could now be
inserted into AM31 without also proving uniqueness of every
local-IIC observable or convergence of the running coefficient.
Fixed scalar selection, the original Ising amplitude, and the
full conformal-limit objectives remain open.

## 8. Concurrent source refresh: an alternative complete degree representative

Before publication, the new statements in session 7's
[bond-observable-response.md][BD-refresh],
[low-color-transport.md][LT-refresh],
[calibration-variation.md][CV-refresh], and the updated
[critical-hardening-flow.md][HF-refresh] and
[cluster-coefficient-response.md][CC-refresh] pointers were inspected
at main b2c4eaf1beab10d122b1e41e585ef6ad4ede2864, which includes
session 7 publication f9ecdbe4a859791e71e7ae799a3b9d6b2f78bb2f.
This was a source-scope refresh, not an independent re-audit of
their proofs.

BD41--BD43 supplies an alternative **exact complete** quartic
mark \(q^{[2]}\), using the physical Ward contact together with the
actual opening-intensity contact. Its physical-field replacement
has error
\[
 \varepsilon_{R,2}^{[2]}
   \le C_g\left[
        \sqrt{v/\chi_R}+v^2/\sqrt{\chi_R}
                         +vR^{-2}+v^3R^{-1}\right]\longrightarrow0.
 \]
BD45 further identifies its explicit second-order geometry:
\[
 q_x^{[2]}=z_{g,\beta}
       +v^2[Z_\beta-\tfrac32b_\beta^2 k_x^2]+r_x^{[3]},
 \qquad \|r^{[3]}\|_{{\rm bond},\kappa}\le C_gv^3,
 \]
where \(Z_\beta=162\beta^2+36\beta-87/8+
36\beta^2/(1-e^{-2\beta})\), and \(b_\beta\) is as in AM4.
The complete mark is bounded, exponentially bond local and
reflection covariant. Thus the generic AM9--AM33 derivation also
applies with \(b=q^{[2]}-z_{g,\beta}\), its corresponding
\(M=O(v^2)\), and \(\epsilon_R=\varepsilon_{R,2}^{[2]}\).
This is a useful alternative choice of the mark measured by the
finite certificate; none of AM's existing estimates requires
altering the actual probability law.

The explicit squared-degree channel does not by itself pay
\(\mathcal C_A^\ell\) or \((\mathcal O_A^\ell)^2\).
At fixed \(g\), deleting \(r^{[3]}\) leaves a nonvanishing
\(O(v^3)\) field error, exactly as stated in BD46--BD47.
BD20--BD25's six scalarizing degree directions concern the
ordinary Ising FK law and are not transplanted to the actual
quartic connection-conditioned endpoint law. In particular the
refreshed source supplies no new endpoint covariance estimate.

CV's uniform critical calibration and weighted variation pay
the path-selection obligations used by LT. LT40--LT42 then
retains a complete low-color response and an unresolved scalar
color-zero/two contribution; its integrated high-color estimate
does not prove the fixed-\(g\) on-cluster quantities in AM23
vanish. These new statements therefore improve compatible
representatives and transport budgets without changing this
note's open determinant-decay or fixed-scalar conclusions.

A final session-8 scope refresh at main
5246e077dba8354740739c7d0d27eec7e71ed3ac inspected the new
[UD][UD-refresh], [QMC][QMC-refresh], and [SC][SC-refresh] statements.
UD2 removes every aspect-ratio and directional restriction for
two remote endpoints. QMC24--QMC25 upgrades averaged factorization
to the complete distant exterior record, with the local observation
region still free of original sources. Its bulk local-observable
concentration does not include the global connectivity factor or
its small normalizer, as QMC Section 8 explicitly retains. SC12--SC16
identifies the complete-mark regression for GS's equivalent
product-sech source with an exact zero-spectral atom, but proves
neither decay of that atom nor convergence of its running mean.
These are stronger remote-source and spectral interfaces; they do
not pay AM23's connection-conditioned endpoint quantities or remove
the actual intrusion-conditioning cost in AM35--AM36.

## Sources and work record

- [GS](gaussian-scalar-projection.md), GS1, GS5, GS15,
  GS23--GS34: the one-Gaussian determinant, actual positive-source
  comparison, dilation inequality, whole-Schwartz extension, and
  separate fixed-scalar drift.
- [CM], read in full at the starting revision: CM4--CM6 and
  CM23, CM38--CM41 give the adopted complete corrected mark,
  fixed-\(g\) replacement, susceptibility input, and empirical
  cluster-bias criterion. AM11 and the finite annular certificate
  provide a different quantitative endpoint interface to that
  same actual determinant.
- [QSI] and [AS], both read in full at the starting revision:
  QSI19--QSI21 state the source-excluding local kernel;
  QSI28--QSI36 and AS19--AS22 give ordinary local recovery,
  source-cluster intrusion, and full-record decoupling. Their
  endpoint quantifiers and source normalizations are retained.
- [QEC], Section 5 and QEC25--QEC32, read at the starting
  revision: the precise physical amplitude/current/FK source law
  and complete revealed-cluster record.
- [CC], through its explicitly adopted CM and GS interfaces:
  the complete uniformly quasilocal fixed-bond mark and the
  physical field replacement. No unchanged expansion is
  independently rechecked here.

All new results are analytic derivations. A deterministic-seed
algebra check on 10,000 bounded symmetric mark tables checked
the new AM30 constants \(2,5,8\); it is supplementary and
does not certify the proof or estimate any critical-model
quantity. No critical-model simulation, numerical extrapolation,
growing-window AS estimate, or independent audit of unchanged
proofs is used. Only this new own-unit note was written.

[GS]: gaussian-scalar-projection.md
[CM]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md
[QSI]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-source-cluster-intrusion.md
[AS]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/annular-source-decoupling.md
[QEC]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-exploration-compression.md
[CC]: https://github.com/TheorySwampland/ising-model-cache/blob/89a25c04e947ccdd0e4eee49ca8d233b15c1842e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md
[BD-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-observable-response.md
[LT-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/low-color-transport.md
[CV-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/calibration-variation.md
[HF-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-hardening-flow.md
[CC-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/b2c4eaf1beab10d122b1e41e585ef6ad4ede2864/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/cluster-coefficient-response.md
[UD-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/5246e077dba8354740739c7d0d27eec7e71ed3ac/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/unrestricted-source-decoupling.md
[QMC-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/5246e077dba8354740739c7d0d27eec7e71ed3ac/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-multisource-comparison.md
[SC-refresh]: https://github.com/TheorySwampland/ising-model-cache/blob/5246e077dba8354740739c7d0d27eec7e71ed3ac/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/cluster-mark-spectral-constraints.md

## Eleventh-batch continuation: the ambient contribution is paid

[Connected mark concentration](connected-mark-concentration.md)
first sums the second endpoint and proves the smaller actual
root-density moment/entropy cost. A two-window physical
comparison then pays concentration of ambient averages of
every complete quasilocal mark on mesoscopic boxes \(R^b\),
\(b>5/12\), even under the connected-root bias.
The complete scalar variance can therefore be reduced to
the remaining cluster-versus-ambient selection contrast.

That contrast is not an error to discard: for the actual
degree/intensity Ward mark, its cluster mean tends to zero
but its ordinary mean is strictly negative, so the contrast
has a nonzero constant limit. CMC39 also gives a probability-
weighted Poisson--Ward approximation bound with the root
density cost explicit. The complete mark's contrast variance
and running mean remain unpaid.
