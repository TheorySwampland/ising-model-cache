# A local heatbath quotient for the complete geometric response

**Fifteenth-batch continuation.** [BRB](block-response-reduction.md) pays complete block-resampling scores directly, without a Poisson inverse, at radii growing as a small multiple of \((\log\log\log R)^{1/3}\). The actual complete critical score is reduced to its exact exterior conditional expectations; at the Ising endpoint local hardening densities become boundary-shell functions with a faster error. The residual exterior response and every global-generator boundary commutator remain explicit.

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
The complete [ENTRY.md](../ENTRY.md) and current status were read.
Status: author derivations using the scoped OP, HF, GF, QCM and
session-8 inputs below; not independent review, formal
certification or a claim of priority.

GCR represents the complete response by positive bond-opening
flows, but its bounded velocity need not be a local mark.
This note gives a different, compatible simplification:
an extensive **even spin-heatbath generator image** has
asymptotically vanishing variance-normalized shape response.
Its scalar amplitude response is retained and computed.

The argument transfers the even score to a bounded odd local
drift, applies the already constructed odd-observable projection,
and pays the exact one-site source remainder. It uses no inverse
heatbath operator and no positive spectral gap. The complete
sign action is used in the heatbath kernel.

The first hardening tangent admits an explicit application.
After one energy corrector is removed, its bulk nonthermal
representative is a definite combination of four- and six-neighbor
Walsh stars. All free-boundary corrections remain in the identity.
This is a change of representative for the raw-sign response,
not a revival of SX's already cancelled high-FK-color sectors.

## 1. The actual sign law and an extensive local corrector

Work on the actual critical family
\[
 \tau\in[0,T],\qquad
 \nu_\tau=\mathcal L_{\mu_{1/\tau}}(\operatorname{sign}\phi),
 \quad \beta=b(\tau),\qquad
 \nu_0=\mu_{\beta_I}^{\mathrm f},
 \tag{MRL1}
\]
where \(T>0\) is fixed and sufficiently small for the complete
LE/BP sign interaction. The finite law \(\nu_{\tau,G}\) is its
actual free-graph counterpart at \(\beta=b(\tau)\); it is not
an auxiliary truncated pair model.

Write its complete positive log weight as
\(\sum_S\Phi_{\tau,G,S}(s_S)\). The interactions are even
under simultaneous sign reversal. We use the uniform
exponential interaction bound supplied by LE and its
differentiated continuations, after reducing the exponent:
\[
 \sup_{\tau,G,x}
 \sum_{S\ni x}|S|^2e^{\kappa\operatorname{diam}_\infty S}
                 \|\Phi_{\tau,G,S}\|_\infty\le J<\infty.
 \tag{MRL2}
\]
Connected supports and LE's exponential cardinality norm
pay the extra powers of \(|S|\) and the diameter weight.
At \(\tau=0\) the action is precisely nearest-neighbor Ising.
The usual local consistency of these free restrictions is
part of the complete local expansion.

Let \(\Psi_{\tau,S}\) be a translation-covariant even
interaction and set
\[
 K_{\tau,G}=\sum_{S\subset G}\Psi_{\tau,S}(s_S),\qquad
 \|\Psi\|_\kappa:=
 \sup_{\tau,x}\sum_{S\ni x}|S|^2
       e^{\kappa\operatorname{diam}_\infty S}
                     \|\Psi_{\tau,S}\|_\infty\le M.
 \tag{MRL3}
\]
The coefficients may be merely Borel in \(\tau\).
Constants in \(K\) do not matter. Finite-range even
correctors, in particular the nearest-neighbor energy,
are examples. Finite versions with the same uniform
bounds and the same local limit can be used instead.

For the exact sign conditional law, define
\[
 q_x=E_{\nu_{\tau,G}}[s_x\mid s_{G\setminus x}],
 \quad D_xF=\tfrac12[F(s^{x,+})-F(s^{x,-})],
 \quad P_x=I-E_x,\quad H_{\tau,G}=\sum_{x\in G}P_x.
 \tag{MRL4}
\]
The operator \(-H\) is the rate-one spin heatbath generator.
It is distinct from GCR's bond heatbath, used there only
at the Ising endpoint.

We will remove the frozen-parameter score
\[
 Q_{\tau,G}^K=H_{\tau,G}K_{\tau,G},\qquad
 v_x=(1-q_x^2)D_xK_{\tau,G}.
 \tag{MRL5}
\]
Here \(E Q^K=0\). Neither \(K\) nor \(Q^K\) is assigned
an infinite-volume random-variable meaning.

## 2. Exact finite score-to-source transfer

The two-state conditional law gives
\(P_xF=(s_x-q_x)D_xF\). Conditional integration by parts,
or OP9--OP10, therefore proves for every finite observable
\(F\)
\[
 \boxed{
 \operatorname{Cov}(F,H K)
     =\sum_{x\in G}E[(P_xF)(P_xK)]
     =\sum_{x\in G}E[v_xD_xF].}
 \tag{MRL6}
\]
Every identity is under the same actual finite sign law.
Only the gradient of the tested source is sampled. In
particular, the volume of the extensive \(K\) does not
appear as an absolute prefactor.

The complete half-log odds is
\[
 h_x=\sum_{S\ni x}D_x\Phi_S,\qquad q_x=\tanh h_x.
\]
Both \(h_x\) and \(D_xK\) are odd under global sign reversal
and independent of \(s_x\). Thus \(v_x\) is an odd record
independent of its own sign.

For \(\mathcal A(O)=\sum_y\delta_yO\), where
\(\delta_yO=\frac12\sup|O(s^{y,+})-O(s^{y,-})|\), MRL2--MRL3
give
\[
 \|v_x\|_\infty+\mathcal A(v_x)\le C_JM.
 \tag{MRL7}
\]
They also give odd approximants \(v_x^{[L]}\), supported
on the translated box \(B_L(x)\), such that
\[
 \|v_x-v_x^{[L]}\|_\infty+
       \mathcal A(v_x-v_x^{[L]})\le C_JM e^{-\kappa' L}.
 \tag{MRL8}
\]
The constants are common on the entire interval MRL1.

Here are the locality details. In \(h_x,D_xK\), retain
only sets contained in \(B_L(x)\), and set
\(v_x^{[L]}=(1-\tanh^2h_x^{[L]})(D_xK)^{[L]}\).
A removed set has diameter at least \(L\), so the tail
in its supremum and summed oscillation norms is bounded
by the corresponding weighted interaction tail.
The inequalities
\[
 \mathcal A(fg)\le\|f\|_\infty\mathcal A(g)
                   +\|g\|_\infty\mathcal A(f)
\]
and the bounded first two derivatives of \(\tanh\) and
\(1-\tanh^2\) transfer those tails to \(v\).
A decrease from \(\kappa\) to \(\kappa'\) absorbs finite
support factors. No conditional attractiveness is needed.

## 3. The required odd projection, with its actual input scope

QCM's bond-mark theorem cannot be applied directly to
\(v_x(s)\): this drift need not be color-linear given
the FK bonds. We instead use the bounded odd insertion
theorem of session 8 and expose the cost of a growing
support.

Let \(O,P\) be bounded odd sign observables on \(B_L\),
with supremum norms at most one. They are bounded odd
physical observables through \(s=\operatorname{sign}\phi\).
GWR10 constructs their exact current insertion marks and
bounds every fixed mark moment by
\(\exp[C_q(L+1)^3]\), uniformly on any hardness half-line.
The root stars and the tree parity paths are included.
This assertion covers the Ising endpoint.

Use QCM37's complete current-window TV estimate, which
has dimension prefactor \(\exp[C(m+1)]\), with
\(m\le C(L+1)^3\). Apply Cauchy--Schwarz for the difference
of the two current laws, using GWR10 at a sufficiently
large fixed moment for the two insertion marks. The exact
CI insertion identities then give
\[
 \begin{split}
 \left|\frac{E[O_0\phi_y]}{G_\phi(y)}-\ell_\tau(O)\right|
 &\le e^{C(L+1)^3}(\log\log D)^{-1/8},\\
 \left|\frac{E[O_0P_y]}{G_\phi(y)}
                  -\ell_\tau(O)\ell_\tau(P)\right|
 &\le e^{C(L+1)^3}(\log\log D)^{-1/8},
 \quad |y|\ge D,
 \end{split}
 \tag{MRL9}
\]
when \(L+1\le c(\log D)^{1/4}\), \(D\ge D_0\).
For example, total variation \(\epsilon\) and uniform
second moments of an insertion product bound the
weighted integral by \(C\epsilon^{1/2}\). Those second
moments are paid by GWR10 with two separated windows.
The linear insertion has the same or a better bound.

This uses the GWR10 moment estimate, not its older
\(L=O((\log\log\log D)^{1/6})\) recovery restriction.
The improved real-cube recovery in QCM37 is substituted
before the moment cost is spent. All comparisons keep
the same actual prior. No radial TV comparison across
hardnesses is made.

Write \(\ell_\tau(s_0)>0\) for the own-sign coefficient
and define
\[
 c_\tau(O)=\ell_\tau(O)/\ell_\tau(s_0).
 \tag{MRL10}
\]
The denominator and its inverse are bounded on MRL1.
For bounded odd observables, the association influence
comparison OP5 and the established scalar projection
show
\[
 |c_\tau(O)|\le \mathcal A(O).
 \tag{MRL11}
\]
Indeed apply OP5 to a positive growing reference source,
divide by its sign standard deviation, and pass to the
fixed-observable projection. The sign field has unit
reference variance. The same argument bounds coefficient
differences by \(\mathcal A(O-P)\).

Consequently the coefficients of the approximants in
MRL8 are Cauchy with a common exponential tail. Their
limit is denoted \(c_\tau(K)=c_\tau(v_0)\); it satisfies
\[
 |c_\tau(K)|\le C_JM.
 \tag{MRL12}
\]
This agrees with the quasilocal coefficient supplied by
UQR21--UQR22. The coefficient is measurable in \(\tau\):
first use local current expectations for each finite
approximant, then their uniform limit. No derivative of
that coefficient is taken.

### 3.1 A quantitative field estimate for the odd drift

Fix the same nonnegative smooth reference bump \(f_0\)
as GF. For real \(R\ge1\), put
\[
 w_{j,x}=f_j(x/R),\quad
 S_j=\sum_xw_{j,x}s_x,\quad W_R=ES_0^2,\quad
 Y_j=S_j/\sqrt{W_R},\quad
 V_j=\sum_xw_{j,x}v_x/\sqrt{W_R}.
 \tag{MRL13}
\]
These expressions in this subsection are in the infinite
critical law. The uniform coarse critical estimate gives
\(W_R\ge cR^4\). The uniform sign Gaussian source envelope
and translated-cube comparison are the ones already used
by CIP and QCM.

Apply MRL9 to \(v^{[L]}\), \(s\), and their mixed pairs.
Its residual covariance beyond a distance \(D\) is at
most
\[
 C M^2 e^{C(L+1)^3}(\log\log D)^{-1/8}\,G_\phi(y).
\]
For \(|y|\le D\), use the elementary bound \(CM^2\).
There are \(O(D^3)\) such displacements. Thus the
source variance, after division by \(W_R\), is bounded by
\[
 C M^2 S_4(f)^2
 \left[\frac{(1+D)^3}{R}
       +e^{C(L+1)^3}(\log\log D)^{-1/8}\right].
 \tag{MRL14}
\]
For the far term, the positive absolute-source physical
variance divided by \(W_R\) is at most \(CP(f)^2\),
with \(P(f)\le CS_4(f)\). For the near term,
\(\sum_x|w_xw_{x+y}|\le\|w\|_2^2\le CR^3S_4(f)^2\).
These estimates retain the support cost without requiring
a growing-window covariance inequality.

The tail MRL8 costs \(CM e^{-\kappa'L}S_4(f)\) in \(L^2\)
by OP5 and the sign source envelope; its coefficient
tail has the same cost by MRL11. Choose \(D=R^{1/6}\),
then \(L=\lfloor a\mathcal L_3(R)^{1/3}\rfloor\), with
fixed sufficiently small \(a>0\) and
\(\mathcal L_3(R)=\log\log\log(e^{e^e}+R)\). This proves
\[
 \boxed{
 \|V_j-c_\tau(K)Y_j\|_2
      \le CM\,\mathfrak r_c(R)S_4(f_j),\qquad
 \mathfrak r_c(R)=e^{-c\mathcal L_3(R)^{1/3}}.}
 \tag{MRL15}
\]
All constants are uniform in \(\tau\in[0,T]\) and in
the common corrector ball MRL3. The scalar \(M\) appears
linearly: apply the argument to \(\Psi/M\).
Bounded \(R\) is absorbed by increasing \(C\).

The same influence envelope gives Gaussian moments of
\(V_j\) with size \(CM S_4(f_j)\). Interpolation proves
the corresponding all-fixed-\(L^p\) rate with a smaller
\(c_p\). The Hermite bound
\(S_4(e_\gamma)\le C(1+|\gamma|)^3\) sums it in \(H_{-5}\).
This complete odd-spin drift conclusion is derived from
GWR's insertion budgets and QCM's current theorem; it
does not assert that \(v\) is a bounded FK bond mark.

## 4. Exact entire-source contact and variance subtraction

Return first to a finite graph, with the same definitions
but sums and the reference variance taken under
\(\nu_{\tau,G}\). Put
\[
 Z=\sum_{j=1}^mz_jY_j,\qquad
 h_x=W^{-1/2}\sum_jz_jw_{j,x},\qquad
 Z_{\setminus x}=Z-h_xs_x,\qquad
 V_z=\sum_jz_jV_j .
 \tag{MRL16}
\]
The source parameters \(z_j\) may be complex.
Directly,
\[
 D_xe^Z=e^{Z_{\setminus x}}\sinh h_x,\qquad
 E_xe^Z=e^{Z_{\setminus x}}
                        (\cosh h_x+q_x\sinh h_x).
\]
Since \(v_x\) does not depend on \(s_x\), MRL6 gives
\[
 \boxed{\begin{split}
 \operatorname{Cov}(e^Z,HK)
     &=E[e^ZV_z]+\mathcal E^K_G(z),\\
 \mathcal E^K_G(z)
     &=\sum_xE\!\left[
       v_x e^{Z_{\setminus x}}
       \{\sinh h_x-h_x\cosh h_x-q_xh_x\sinh h_x\}
                                      \right].
 \end{split}}
 \tag{MRL17}
\]
The term involving \(q_xh_x\sinh h_x\) must not be
discarded: it is second order in the microscopic source.

For complex \(h\),
\[
 |\sinh h-h\cosh h-qh\sinh h|
      \le C(|h|^2+|h|^3)e^{|h|},
      \qquad |q|\le1.
 \tag{MRL18}
\]
The Gaussian source envelope, MRL7 and MRL18 imply,
on every fixed compact source set and bounded Schwartz
test family,
\[
 |\mathcal E^K_G(z)|
       \le C M\sum_x|h_x|^2
 \tag{MRL19}
\]
when the largest microscopic \(|h_x|\) is bounded.
The envelope for \(Z_{\setminus x}\) follows from that
for \(Z\) by the factor \(e^{|h_x|}\).
The finite bound keeps its Gaussian-envelope constant.
That constant is common on sufficiently large observation
boxes in the ordered limit at fixed \(R\); no critical
lower variance bound for every small free graph is used.
After the graph limit,
\(\sum_x|h_x|^2\le C R^3/W_R\le C/R\).

The reference variance has an exact related contact:
\[
 \boxed{
 \lambda^K_G:=
   \frac{\operatorname{Cov}(S_0^2,HK)}{2W}
   =E[Y_0V_0]-\frac1W
                    \sum_xw_{0,x}^2E[q_xv_x].}
 \tag{MRL20}
\]
Indeed \(D_xS_0^2=2w_{0,x}(S_0-w_{0,x}s_x)\)
and \(E[s_xv_x]=E[q_xv_x]\). In the infinite critical
source limit MRL15 now yields
\[
 |\lambda^K_R-c_\tau(K)|
       \le CM[\mathfrak r_c(R)+R^{-1}].
 \tag{MRL21}
\]
This identifies the scalar variance response; it is
not set equal to zero.

For any even finite score \(Q\), define its
own-variance-normalized source response by
\[
 \mathscr C_G(Q;z)
 =\operatorname{Cov}(e^Z,Q)
    -\frac{\operatorname{Cov}(S_0^2,Q)}{2W}
                               E[Ze^Z].
 \tag{MRL22}
\]
It is linear in \(Q\). This is exactly the derivative
of the generating function when the source is normalized
by the changing reference variance under the finite
perturbation \(e^{tQ}\nu/Ee^{tQ}\), evaluated at \(t=0\).
This explanation is only a frozen finite derivative;
it introduces no auxiliary infinite Gibbs family.

Equations MRL15 and MRL17--MRL21 give
\[
 \begin{split}
 \mathscr C_G(HK;z)
  ={}&E[e^Z(V_z-c_\tau(K)Z)]\\
    &+(c_\tau(K)-\lambda^K_G)E[Ze^Z]
       +\mathcal E_G^K(z).
 \end{split}
 \tag{MRL23}
\]
Each displayed term has a paid source bound. In particular
Cauchy--Schwarz uses one \(L^2\) residual factor and the
Gaussian moment of \(e^Z\); no response-biased odd-IIC
theorem is assumed.

## 5. A complete local-generator response theorem

**Theorem MRL-H.** Under MRL1--MRL3, the finite response
in MRL22 has a thermodynamic limit for the score
\(Q^K_{\tau,G}=H_{\tau,G}K_{\tau,G}\), defined by the
source-local right side MRL23. Uniformly in \(\tau\),
on every compact finite complex source set and bounded
Schwartz test family,
\[
 \boxed{
 \left|\lim_{G\uparrow\mathbb Z^3}
                \mathscr C_G(Q_\tau^K;z)\right|
       \le CM[\mathfrak r_c(R)+R^{-1}].}
 \tag{MRL24}
\]
All fixed complex source derivatives satisfy the same
family of bounds, after enlarging the compact source
set. Thus all fixed normalized mixed-moment responses
are included.

Here are the limiting details. At fixed \(R\), MRL17 and
MRL20 involve only weighted local or uniformly quasilocal
records and finite sources. Local convergence of the
actual critical sign laws, MRL8, and the Gaussian source
bounds give convergence of their expectations. The
Schwartz tail can be removed first by its summable
source envelope. The positive finite normalizer converges
to \(W_R\).

These local passages are uniform on the compact critical
parameter interval: the normalized critical family and
its finite source moments have the local continuity and
uniform integrability already used in CIP. Equivalently,
a failed uniform local convergence would yield a
subsequence of parameters converging to one critical
parameter; its local Gibbs limit would contradict that
parameter's uniqueness. Local kernels and common
quasilocal tails pass along the same subsequence.
An arbitrary bounded Borel choice of corrector coefficients
does not spoil this argument because finite sign-window
laws converge in TV and the bounds are uniform over the
corrector ball.

For each finite source plane the responses in MRL23
are entire. The bound on a slightly larger polydisc and
Cauchy's formula pays their fixed derivatives. This is
not an assertion about a zero-free logarithm.

If \(K_\tau\) is Borel and has the common norm \(M\),
finite-graph integration can therefore be performed
first, as in GF:
\[
 \boxed{
 \left|
 \lim_{G\uparrow\mathbb Z^3}
       \int_0^T \mathscr C_G(Q_\tau^K;z)\,d\tau
 \right|
   \le CTM[\mathfrak r_c(R)+R^{-1}]
       \longrightarrow0.}
 \tag{MRL25}
\]
Dominated convergence uses the source-local formulas,
not an infinite extensive random score. There is no
differentiation of an infinite-volume Gibbs state.

The conclusion also allows a radius-dependent corrector
whose same exponential interaction norm is \(M_R\),
provided
\[
 M_R[\mathfrak r_c(R)+R^{-1}]\longrightarrow0.
 \tag{MRL26}
\]
This is an explicit, limited growth allowance. It does
not control a Poisson inverse with an unknown critical
norm.

### 5.1 The actual complete-path quotient

Let
\[
 \mathcal A_{\tau,G}
  =\partial_\tau H_{\tau,b(\tau),G}^{\rm sign}
     +b'(\tau)\partial_\beta
                         H_{\tau,b(\tau),G}^{\rm sign}
 \tag{MRL27}
\]
be the complete sign score at an a.e. differentiability
point of the actual Lipschitz path. The sign marginal
and its FK lift give exactly the same raw-sign
generating function. Thus its normalized response is
GF/GCR's raw-sign response, written in sign coordinates.

For any \(K_\tau\) in the common ball define
\(\mathcal R_{\tau,G}=\mathcal A_{\tau,G}-H_{\tau,G}K_{\tau,G}\).
Linearity of MRL22 and MRL25 prove
\[
 \begin{split}
 &\lim_{G\uparrow\mathbb Z^3}
    \int_0^T\mathscr C_G(\mathcal A_{\tau,G};z)\,d\tau\\
 &\qquad =
 \lim_{G\uparrow\mathbb Z^3}
    \int_0^T\mathscr C_G(\mathcal R_{\tau,G};z)\,d\tau
             +O(TM[\mathfrak r_c(R)+R^{-1}]).
 \end{split}
 \tag{MRL28}
\]
The first limit exists by GF. The second therefore
exists after the separately convergent corrector
integral is subtracted. No independent pointwise
thermodynamic limit for the residual score is required.

The critical path is unchanged. In particular one
does not recalibrate the residual score after this
subtraction. Its variance response need not be zero,
even when the original finite path had constant
reference variance. The normalization term in MRL22
must be retained for the residual.

This is a quotient of the response functional by
paid local-generator directions. It does not preserve
GCR's positive-flow representation term by term:
the residual in sign coordinates need not be an
increasing bond score. GCR remains an available
positive representation for the original complete
response.

## 6. An explicit energy corrector at the Ising endpoint

The following calculation concerns the exact first
softness derivative on a finite free cubic graph.
Let
\[
 E_G=\sum_{\{x,y\}\in E_G}s_xs_y,\qquad
 L_x=\sum_{y\in N_G(x)}s_y,\qquad
 P_{k,G}=\sum_x\ \sum_{\substack{A\subset N_G(x)\\|A|=k}}
                                     \prod_{y\in A}s_y .
 \tag{MRL29}
\]
The two uses of \(E_G\), as edge set in a summation
subscript and as energy observable, are distinguished
by context. Empty inner sums are zero; actual graph
degrees are retained. At \(\tau=0\),
\(q_x=\tanh(\beta L_x)\), and
\[
 \boxed{
 H_{\beta,G}E_G
      =2E_G-\sum_x L_x\tanh(\beta L_x).}
 \tag{MRL30}
\]
This is immediate from \(D_xE_G=L_x\).

For six independent sign arguments, the symmetric even
Walsh expansion is
\[
 L\tanh(\beta L)
  =b_0(\beta)+b_2(\beta)\!\sum_{|A|=2}s_A
       +b_4(\beta)\!\sum_{|A|=4}s_A
       +b_6(\beta)\!\prod_{i=1}^6s_i .
 \tag{MRL31}
\]
With \(t_j=\tanh(j\beta)\),
\[
 \begin{array}{ll}
 b_0=(15t_2+12t_4+3t_6)/16,
   &b_2=(-t_2+4t_4+3t_6)/16,\\
 b_4=(-t_2-4t_4+3t_6)/16,
   &b_6=(15t_2-12t_4+3t_6)/16.
 \end{array}
 \tag{MRL32}
\]
These coefficients follow from the 64 sign assignments
in \(2^{-6}\sum_s L\tanh(\beta L)s_A\). The finite
coefficient count was checked by exact rational arithmetic.

Set \(u=\tanh(2\beta)\) and
\(D=(1+u^2)(1+3u^2)\). The double- and triple-angle
identities simplify the nonconstant coefficients to
\[
 \boxed{
 b_2=\frac{u(1+2u^2)}D>0,\qquad
 b_4=-\frac{u^3}D,\qquad
 b_6=\frac{3u^5}D.}
 \tag{MRL33}
\]
Thus neither nonlinear coefficient vanishes for
\(\beta>0\).

### 6.1 Retaining every free-boundary term

For a vertex of degree smaller than six define
\[
 B_{\beta,x}
  =L_x\tanh(\beta L_x)-b_0
       -b_2\!\sum_{\substack{A\subset N_G(x)\\|A|=2}}s_A
       -b_4\!\sum_{\substack{A\subset N_G(x)\\|A|=4}}s_A
       -b_6\!\sum_{\substack{A\subset N_G(x)\\|A|=6}}s_A,
\]
and put \(B_{\beta,G}=\sum_{x:\deg_G(x)<6}B_{\beta,x}\).
For degree-six vertices the same expression is zero.
Hence MRL30 becomes exactly
\[
 H_{\beta,G}E_G
 =2E_G-b_0|G|-b_2P_{2,G}-b_4P_{4,G}
                                      -b_6P_{6,G}-B_{\beta,G}.
 \tag{MRL34}
\]
The boundary insertion is uniformly bounded per boundary
vertex on every compact positive coupling interval.
It is retained below; its number of terms is not used
to assert that its critical response vanishes.

HF3 is the exact actual first-softness sign score
\[
 A_{\beta,G}
   =-\frac{3\beta}{8}E_G+\frac{\beta^2}{8}P_{2,G}
                                     +\text{constant}.
 \tag{MRL35}
\]
For an arbitrary thermal tangent \(h\), combine MRL34
with MRL35:
\[
 \boxed{\begin{split}
 A_{\beta,G}+hE_G
   ={}& (h+t_\beta)E_G-d_\beta H_{\beta,G}E_G\\
      &+\frac{\beta^2u^2}{8(1+2u^2)}P_{4,G}
       -\frac{3\beta^2u^4}{8(1+2u^2)}P_{6,G}
       -d_\beta B_{\beta,G}+\text{constant},\\
 d_\beta={}&\frac{\beta^2}{8b_2},\qquad
 t_\beta=-\frac{3\beta}{8}+\frac{\beta^2}{4b_2}.
 \end{split}}
 \tag{MRL36}
\]
There is no differentiability assumption about
\(b'(0)\). If a right critical derivative is eventually
proved, it can be substituted for \(h\); it is not
identified here. Session 6's CF19--CF28 retains its
separate first-shift secant problem.

At \(\beta=\beta_I\), the corrector \(K=-d_{\beta_I}E\)
has a fixed finite interaction norm. Theorem MRL-H
therefore pays its complete normalized response with
error \(C[\mathfrak r_c(R)+R^{-1}]\), after the prescribed
graph limit. The remaining representative is the
thermal term and the explicit four/six-star combination,
with the boundary insertion still present.

The Walsh order in MRL36 is the number of microscopic
neighbor signs. It is not the FK cluster-color degree.
These stars can have zero- and two-cluster color
components after FK identification. No part of SX's
already cancelled high-color paired physical response
has been reopened, and no high-Walsh-degree decay is
assumed.

### 6.2 A complete finite-softness implementation

The same corrector can be used along the actual path,
with its exact current heatbath kernel:
\[
 K_{\tau,G}=-d_{b(\tau)}E_G,\qquad
 \mathcal R_{\tau,G}
     =\mathcal A_{\tau,G}
                     +d_{b(\tau)}H_{\tau,G}E_G.
 \tag{MRL37}
\]
The coefficient is bounded on the positive coupling
corridor, so MRL25--MRL28 applies. At \(\tau=0\),
MRL36 is its exact endpoint algebra for any specified
thermal tangent. At positive softness,
\(H_{\tau,G}\) uses the entire sign conditional law,
and \(\mathcal A_{\tau,G}\) keeps every action order.
No finite-order Taylor remainder is deleted.

There is no term involving \(d'_{b(\tau)}\) here:
MRL37 subtracts a score at each frozen parameter.
It is not a proposed equality between an action
derivative and the derivative of the corrector potential.

## 7. What has been paid and what remains

The response statement is MRL24--MRL28:
an extensive local even generator image produces an
odd drift whose scalar component is cancelled by
the derivative of the actual source normalization.
The one-site contact is explicitly \(O(R^3/W_R)\),
and the complete odd-drift projection has an explicit
common scale modulus. No inverse critical mixing time
is paid.

This removes a whole linear space of complete local
score directions, with the controlled growing-norm
allowance MRL26. It is stronger than OP's earlier
claim that an odd local generator observable itself
has vanishing field norm. Here the generator acts on
an extensive even action inside a response covariance.

The theorem does not establish that the residual
\(\mathcal R_{\tau,G}\) in MRL37 has small response.
In particular a small local interaction norm of that
residual would not, by itself, bound its extensive
critical covariance. Nor does the new quotient
stabilize session 6's thermal response ratios or
identify \(b'(0)\).

One concrete next target is the ordered, normalized
entire-source response of MRL37. At the hard endpoint
its exact algebra is MRL36. At positive softness its
complete remainder must remain. A second possibility
is a sequence of local even correctors with norm growth
allowed by MRL26 and an independently bounded residual
response. Merely solving a large finite Poisson equation
without this norm control is insufficient.

The GCR merger response, its thermal amplification and
critical/calibration mismatch are still unpaid after
these known generator directions are removed. The
homogeneous infrared construction, fixed pure-power
normalization and original non-Gaussian conformal-limit
target remain open.

## Sources and read scope

- [GCR](geometric-cluster-response.md), GCR1--GCR39:
  the complete positive-flow response and exact remaining
  merger experiment. Its finite flow construction and
  critical/calibration distinction are retained.
- [OP](observable-projection-energy.md), OP1--OP20,
  and [FH](fixed-hardening-observables.md), FH21--FH27:
  exact spin-heatbath integration by parts and the
  summed-influence convention. Those relevant sections
  were read; their unchanged proofs were not re-audited.
- [LE](local-effective-action.md), LE1--LE4 and its
  complete differentiated continuations in
  [HF](critical-hardening-flow.md), HF1--HF14:
  the exact local sign action, free-boundary first
  tangent and uniform interaction norms.
- Session 8 [UQR], UQR14--UQR22, was read for bounded
  odd-observable projection, whole-source envelopes,
  uniform coefficients and quasilocal completion.
  Session 8 [GWR], Section 6 through GWR11, was read
  for the exact bounded odd insertion moment cost.
  MRL9 combines that cost with the newer QCM37 recovery;
  it does not silently use the older growing-window
  cutoff from GWR8.
- [QCM](quantitative-complete-marks.md), QCM36--QCM40,
  and [CIP](compactified-current-projection.md):
  the common current-window and critical source inputs.
  MRL9--MRL15 separately explains the odd-spin
  extension needed for the heatbath drift.
- [GF](critical-geometric-flow.md), GF18--GF27 and GF35:
  the ordered raw-sign response integral and its actual
  endpoint interpretation. It is used as a response
  identity, not as a pointwise infinite-score theorem.
- Session 6 [CF], read in full at the pinned main:
  the range-two first-shift reduction and its remaining
  finite-response secant criterion. MRL36 does not
  supply the missing critical derivative.

The source-gradient transfer, complete normalized
generator quotient, quantitative contact estimate and
explicit energy-corrector representative are derived
above. The finite Walsh coefficient calculation is
exact rational algebra, without a numerical critical
coupling or a claimed critical exponent.

[UQR]: https://github.com/TheorySwampland/ising-model-cache/blob/72fac8dfd3ce22046613bbb7708529c565556f4f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-quartic-rates.md
[GWR]: https://github.com/TheorySwampland/ising-model-cache/blob/72fac8dfd3ce22046613bbb7708529c565556f4f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/growing-window-current-projection.md
[CF]: https://github.com/TheorySwampland/ising-model-cache/blob/72fac8dfd3ce22046613bbb7708529c565556f4f/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/critical-curve-first-shift.md

**Sixteenth-batch continuation.** [ERC8--ERC18](exterior-response-channel.md) uses connected exterior carriers to improve the block drift projection and retains the complete variance-normalized exterior-score integral.

