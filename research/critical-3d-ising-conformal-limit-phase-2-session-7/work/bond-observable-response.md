# Local bond responses and the one unresolved degree statistic

**Thirteenth-batch continuation.** [QCM](quantitative-complete-marks.md) gives explicit rates for the complete quadratic-degree representative's empirical scalar law and full-field projection, with the complete \(O(g^{-3})\) coefficient retained. The estimates are uniform on the established hardening intervals with a common exponential locality bound and also pay entire sources and all fixed mixed moments.

**Twelfth-batch continuation.** [IM](cluster-iic-scalar-identification.md), IM25–IM35, identifies the complete quadratic-degree representative with the physical/own-sign scalar and proves deterministic original-Ising degree frequencies using a separately scoped published Ising IIC input. The higher-order coefficient is retained. This closes the fixed-law empirical scalar question, without identifying different critical priors or bounding their extensive geometric response.

**Eleventh-batch continuation.** [degree-channel-constraints.md](degree-channel-constraints.md) derives additional exact constraints on the remaining degree statistic from edge-excluded bond contacts and neighboring degree counts, and records the limits of histogram positivity and finite radial Ward truncations as closure mechanisms. The actual complete coefficient and fixed-hardness remainders below remain in force. [six-color-response.md](six-color-response.md) identifies the same degree square in the first complete bond-action score; that bulk covariance is distinct from single-cluster coefficient concentration.

**Date:** 2026-10-29, UTC. Tenth exploration batch.
**Status:** author derivation, not independent review or formal
certification. The complete [ENTRY.md](../ENTRY.md) was read on
resumption. The original critical Ising conformal-limit proposition
remains open.

There are three related results, with their model scopes kept explicit.

1. For the ordinary nearest-neighbor Ising model, every function of
   the six-edge open degree has an exact source identity with a
   scalar spin field, the single nonlinear record of NC, a source
   Laplacian, and two contact fields. The seven-dimensional space of
   degree marks therefore has six explicit directions whose
   squared-source-mass biased cluster averages concentrate at known
   constants. All remaining degree marks reduce to one quadratic
   degree statistic. Its concentration is still open.
2. For the actual quartic/FK law, the complete fixed-bond radial mean
   is expanded one further order. The resulting full coefficient
   from CC has an explicit quadratic local bond polynomial and a
   complete exponentially local remainder of order \(g^{-3}\).
   The ordinary-Ising response of that polynomial recovers precisely
   NC's surviving cubic-star coefficient. A constant-radius
   conditional identity is not silently imposed on the quartic law.
3. After reading session 8's concurrent radial Ward constraints,
   an exact physical-score correction gives a new complete quartic
   representative whose only explicit second-order geometric mark
   is \(k_x^2\). All other geometry is in a complete exponentially
   local \(O(g^{-3})\) coefficient. Its all-moment physical-field
   replacement has a vanishing fixed-\(g\) error.

These results locate the first nonlinear obstruction inside
CC's complete coefficient and reduce it further using an actual
Ward contact. They do not discard higher orders or prove a
fixed-\(g\) scalar replacement.

## 1. Model, sources and a conditional bond-noise lemma

First use the ordinary zero-field nearest-neighbor Ising model on
the cubic lattice, at a coupling \(\beta\) in a fixed compact interval
\(I\subset(0,\infty)\). Establish each identity in finite free boxes,
with source support and its required neighbor collars inside the
box, and pass to the free infinite-volume state. No critical input is
needed for the identities themselves.

Use its Edwards--Sokal bonds:
\[
 p=1-e^{-2\beta},\qquad
 k_x=\sum_{y\sim x}\omega_{xy},\qquad
 N_x=\sum_{y\sim x}s_y,\qquad
 q_x=\tanh(\beta N_x),\qquad \eta_x=s_x-q_x.
 \tag{BD1}
\]
Conditional on all signs, the bonds are independent, with
\[
 \mathbb P(\omega_{xy}=1\mid s)
       =p\,\mathbf1_{\{s_x=s_y\}}.
\]
Write \(\mathsf L=6I-\operatorname{Adj}\),
\(S_w=\sum_xw_xs_x\), and, for a degree mark
\(f:\{0,\ldots,6\}\to\mathbb R\),
\[
                    F_{f,w}=\sum_xw_xs_x f(k_x).
 \tag{BD2}
\]

A useful elementary contact principle applies more generally.
Suppose a bounded bond record \(H_x(s,\omega)\), with signs held
fixed, has single-edge ranges bounded by a deterministic matrix
\(L_{xe}\):
\[
 \sup_{s,\omega_{\ne e}}
   |H_x(s,\omega^{e,1})-H_x(s,\omega^{e,0})|\le L_{xe}.
\]
If this matrix has \(\ell^2\)-operator norm at most \(C_H\), then
\[
 Z_w=\sum_xw_x H_x-E\!\left[\sum_xw_xH_x\mid s\right]
\quad\Longrightarrow\quad
 E[e^{tZ_w}\mid s]\le
       \exp\!\left(\frac{t^2C_H^2\|w\|_2^2}{8}\right).
 \tag{BD3}
\]
For clarity, the matrix bound is applied to \(|w|\) if its entries
have not already been chosen nonnegative. To prove BD3, reveal the
independent bonds one at a time. Each martingale increment has
conditional range at most \(\sum_x|w_x|L_{xe}\). The elementary
bounded-variable exponential estimate costs one eighth of the
squared range. Multiplication of the conditional estimates proves
BD3. Finite truncation proves the statement for absolutely summable
quasilocal ranges as well.

For \(H_x=s_xf(k_x)\), an edge affects only its two endpoints,
and its range there is at most \(2\|f\|_\infty\). Hence
\[
 \mathcal B_{f,w}:=
   F_{f,w}-E[F_{f,w}\mid s],\qquad
 \|\mathcal B_{f,w}\|_r
       \le C\sqrt r\,\|f\|_\infty\|w\|_2
                \quad(r\ge2).
 \tag{BD4}
\]
This is conditional product-bond noise. It is not a mixing
assertion for the critical FK marginal.

There is an equally elementary spin contact bound needed below.
If \(A_x=A(N_x)\), with \(|A|\le M\), then
\[
                 \left\|\sum_xw_xA_x\eta_x\right\|_r
                    \le C\sqrt r\,M\|w\|_2.
 \tag{BD5}
\]
Condition on the odd sublattice. Spins on the even sublattice are
independent, their conditional means are exactly \(q_x\), and
their coefficients \(A_x\) are fixed. The same bounded-variable
estimate proves a sub-Gaussian envelope for the even-site sum.
Interchanging the parities proves it for the odd-site sum.
Cauchy--Schwarz combines their exponential bounds without assuming
that the two sums are independent. This proof uses nearest-neighbor
bipartiteness, not a Dobrushin contraction or a critical spectral gap.

BD3 also works conditional on physical spins in the quartic
Edwards--Sokal coupling, with its nonconstant opening probabilities.
The binomial profile in the next section, and BD5 in this particular
nearest-neighbor sign form, are the constant-radius statements.

## 2. Exact reduction of every symmetric degree mark

Put
\[
 B_f(n)=\sum_{j=0}^n\binom nj p^j(1-p)^{n-j}f(j),
                       \qquad 0\le n\le6.
 \tag{BD6}
\]
Given the center sign and its six neighboring signs, \(k_x\) is
binomial with number of trials \(3+s_xN_x/2\). Define, on the seven
possible values of \(N\),
\[
 \begin{split}
 A_f(N)&=\tfrac12[B_f(3+N/2)+B_f(3-N/2)],\\
 D_f(N)&=\tfrac12[B_f(3+N/2)-B_f(3-N/2)],\\
 h_f(N)&=D_f(N)+\tanh(\beta N)A_f(N).
 \end{split}
 \tag{BD7}
\]
Here \(A_f\) is even, \(D_f,h_f\) are odd, and
\[
 E[s_xf(k_x)\mid s]
       =s_xA_f(N_x)+D_f(N_x)
       =h_f(N_x)+A_f(N_x)\eta_x.
 \tag{BD8}
\]

Use NC's explicit record
\[
 R_x=\operatorname{sign}(N_x)
                 \mathbf1_{\{|N_x|=2\ \text{or}\ 6\}}.
 \tag{BD9}
\]
Its three positive values are \(1,0,1\). The three odd functions
\(N,\tanh(\beta N),R(N)\) form a basis for all odd functions of
the six-neighbor sum. Indeed, if
\[
 t_j=\tanh(2j\beta),\qquad H_j=h_f(2j),
 \qquad d_\beta=t_1+t_2-t_3>0,
\]
the coefficients are explicitly
\[
 b_f=\frac{H_1+H_2-H_3}{d_\beta},\qquad
 a_f=\frac{H_2-b_ft_2}{4},\qquad
 c_f=H_1-\frac{H_2}{2}-b_f(t_1-t_2/2).
 \tag{BD10}
\]
The positivity of \(d_\beta\) follows from
\(\tanh(x+y)<\tanh x+\tanh y\) for \(x,y>0\).
These coefficients are bounded by \(C_I\|f\|_\infty\).
Their defining exact identity is
\[
              h_f(N)=a_fN+b_f\tanh(\beta N)+c_fR(N).
 \tag{BD11}
\]

Set \(z_f=6a_f+b_f\). Combining BD4, BD8 and BD11 gives the
complete source identity
\[
 \boxed{
 F_{f,w}=z_fS_w+c_fR_w-a_fS_{\mathsf Lw}
          +\mathcal H_{f,w}+\mathcal B_{f,w},\qquad
 \mathcal H_{f,w}=
       \sum_xw_x[A_f(N_x)-b_f]\eta_x.}
 \tag{BD12}
\]
All terms refer to the same actual Ising/sign/bond law. In particular
\[
 \|\mathcal H_{f,w}\|_r+\|\mathcal B_{f,w}\|_r
                 \le C_I\sqrt r\,\|f\|_\infty\|w\|_2.
 \tag{BD13}
\]
BD12 has no hardening expansion and no unspecified bulk remainder.

For a broad source \(w_R(x)=\varphi(x/R)\), write
\(V_R=E S_{w_R}^2\) and
\(\chi_R=V_R/\|w_R\|_2^2\). The inherited critical source estimates
pay the Laplacian at relative order \(R^{-2}\) and give
\(\chi_R\to\infty\). Thus, at the original Ising critical point,
\[
 \frac{\|F_{f,w_R}-z_fS_{w_R}-c_fR_{w_R}\|_r}{\sqrt{V_R}}
      \le C_{I,r,\varphi}\|f\|_\infty
                            [\chi_R^{-1/2}+R^{-2}]
      \longrightarrow0.
 \tag{BD14}
\]
Signed Schwartz sources use one fixed positive reference bump and
the inherited cube-source envelope. BD12--BD13 then give all fixed
mixed moments and the standard weighted Hermite field replacement.
No assertion that \(R\) itself is a scalar field has entered BD14.

## 3. Six scalarizing degree directions and one quadratic remainder

For \(f_0(k)=1\), BD10 gives
\[
                  (a_{f_0},b_{f_0},c_{f_0},z_{f_0})=(0,1,0,1).
\]
For \(f_1(k)=k\), it gives
\[
             (a_{f_1},b_{f_1},c_{f_1},z_{f_1})
                        =(p/2,3p,0,6p).
 \tag{BD15}
\]
This recovers CC's exactly solved empirical degree.

For the quadratic mark \(f_2(k)=k^2\), use the NC coefficients
\(\alpha_\beta,\kappa_\beta,\rho_\beta\), characterized exactly by
\[
 N^2\tanh(\beta N)
   =\alpha_\beta N+\kappa_\beta\tanh(\beta N)+\rho_\beta R(N),
 \qquad \rho_\beta>0.
 \tag{BD16}
\]
They are the explicit NC9--NC11 coefficients; no new fitting is
involved. Since
\[
 h_{f_2}(N)
 =\left(\frac p2+\frac{5p^2}{2}\right)N
      +(3p+6p^2)\tanh(\beta N)
      +\frac{p^2}{4}N^2\tanh(\beta N),
\]
one obtains
\[
 \begin{split}
 a_2&=p/2+5p^2/2+p^2\alpha_\beta/4,\\
 b_2&=3p+6p^2+p^2\kappa_\beta/4,\\
 \boxed{c_2=p^2\rho_\beta/4>0},\qquad
 z_2&=6p+21p^2+\frac{p^2}{4}(6\alpha_\beta+\kappa_\beta).
 \end{split}
 \tag{BD17}
\]
The degree-square record therefore has a nonzero component in the
same nonlinear channel as NC. Repeatedly using only the linear
degree identity cannot dispose of this channel.

For any \(f\), put
\[
 \lambda_f=\frac{c_f}{c_2},\qquad
 \zeta_f=z_f-\lambda_fz_2,\qquad
 \gamma_f=a_f-\lambda_fa_2.
\]
Subtract \(\lambda_f\) times BD12 for \(k^2\) from BD12 for \(f\).
The nonlinear record cancels **exactly**:
\[
 \boxed{
 F_{f,w}-\zeta_fS_w-\lambda_f F_{f_2,w}
       =-\gamma_f S_{\mathsf Lw}+\mathcal C_{f,w},\qquad
 \|\mathcal C_{f,w}\|_r\le C_I\sqrt r\,
                                      \|f\|_\infty\|w\|_2.}
 \tag{BD18}
\]
This identity uses only first-color bond observables on its left.
It neither requires a choice of global incidence labels nor an
approximation of the higher colors of \(R\).

### 3.1 The actual squared-mass biased conclusion

For \(w\ge0\), define
\[
 W_C=\sum_{x\in C}w_x,\qquad V_w=ES_w^2,\qquad
 \mathbb Q_w(d\omega,C)=\frac{W_C^2}{V_w}\mathbb P(d\omega),
 \qquad
 K_{f,C,w}=\frac{\sum_{x\in C}w_xf(k_x)}{W_C}.
 \tag{BD19}
\]
Only clusters with \(W_C>0\) enter. Independent fair coloring of
the actual clusters turns BD18 into
\[
 \boxed{
 \|K_f-\zeta_f-\lambda_fK_{f_2}\|_{L^2(\mathbb Q_w)}
 \le |\gamma_f|
       \left(\frac{E S_{\mathsf Lw}^2}{V_w}\right)^{1/2}
                +C_I\|f\|_\infty\chi_w^{-1/2}.}
 \tag{BD20}
\]
This holds also for compactly supported sources. Every field on
the left of BD18 has a coefficient supported by \(w\), so a cluster
with \(W_C=0\) has zero coefficient; no omitted-cluster error is
hidden in BD20.

Let the right side be \(\delta_f(w)\). Then
\[
 |E_{\mathbb Q_w}K_f-\zeta_f-\lambda_fE_{\mathbb Q_w}K_{f_2}|
       \le\delta_f(w),
\]
\[
 \left|
 \sqrt{\operatorname{Var}_{\mathbb Q_w}K_f}
       -|\lambda_f|
            \sqrt{\operatorname{Var}_{\mathbb Q_w}K_{f_2}}
 \right|\le\delta_f(w).
 \tag{BD21}
\]
The same coupling gives, for two degree marks \(f,h\),
\[
 \begin{split}
 &|\operatorname{Cov}_{\mathbb Q_w}(K_f,K_h)
       -\lambda_f\lambda_h
                    \operatorname{Var}_{\mathbb Q_w}K_{f_2}|\\
 &\quad\le
 \bigl(|\lambda_f|\delta_h+|\lambda_h|\delta_f\bigr)
              \sqrt{\operatorname{Var}_{\mathbb Q_w}K_{f_2}}
                   +\delta_f\delta_h .
 \end{split}
 \tag{BD22}
\]
Here \(0\le K_{f_2}\le36\). At a critical broad-source scale the
errors vanish. Thus the centered covariance matrix of any finite
family of degree marks is asymptotically a matrix of rank at most
one, whether or not its remaining scalar variance has a limit.

Since \(c_f\) is a nonzero linear functional on the seven-dimensional
degree-mark space, its kernel has dimension six. For every
\(f\) in that kernel, BD20 directly proves
\[
                         K_f\longrightarrow z_f
                            \quad\hbox{in }L^2(\mathbb Q_{w_R}).
 \tag{BD23}
\]
These are known scalar limits, not merely subsequential constants.

An explicit nonlinear basis is easy to compute. For
\(u_j(k)=\binom kj\), first evaluate BD10 using
\[
 \begin{split}
 H_1^{(j)}&=\frac{p^j}{2}
       [(1+t_1)\binom4j-(1-t_1)\binom2j],\\
 H_2^{(j)}&=\frac{p^j}{2}
       [(1+t_2)\binom5j-(1-t_2)\binom1j],\\
 H_3^{(j)}&=\frac{p^j}{2}
       [(1+t_3)\binom6j-(1-t_3)\binom0j].
 \end{split}
 \tag{BD24}
\]
As usual a binomial coefficient is zero outside its range.
Now \(c_{u_2}=p^2\rho_\beta/8>0\), so the six marks
\[
 1,\quad k,\quad
 u_j-\frac{c_{u_j}}{c_{u_2}}u_2,\qquad j=3,4,5,6,
 \tag{BD25}
\]
are linearly independent, belong to the kernel, and exhaust it.
Their limiting constants are given by the same linear combinations
of their \(z\)'s. The four nonlinear marks need not be nonnegative;
the cluster/color identity and the contact proof allow signed marks.

As a simple check on the distinction between a scalar mark and a
nonlinear channel, \(f(k)=\mathbf1_{\{k=0\}}\) has \(h_f=0\) and
\(a_f=b_f=c_f=z_f=0\). Its field is supported on isolated clusters
and is a contact field directly. The six-dimensional kernel contains
both such zero-scalar directions and directions with a nonzero
known scalar; it is not a claim that all seven histograms are fixed.

Consequently concentration of the single quadratic degree average
\(K_{f_2}\) implies concentration of every bounded degree mark.
Convergence of its mean to a common source-independent constant
also gives the common constants for all these marks. Conversely
\(K_{f_2}\) is among them. These statements do not prove that the
quadratic average concentrates. The exact finite identity BD17
also shows that its scalar field question is equivalent, after
the paid contacts and gradients, to the scalar field question for
\(R\). A common mean across the required source family is a
separate obligation from vanishing variance.

## 4. One further order of the complete quartic bond coefficient

Return now to the actual quartic law and its actual FK bonds:
\[
 d\mu_{g,\beta}\propto
  \exp\!\left\{\beta\sum_{\langle xy\rangle}\phi_x\phi_y
       -g\sum_x(\phi_x^2-1)^2\right\}d\phi,\qquad
 \phi_x=r_xs_x,\qquad v=(8g)^{-1}.
 \tag{BD26}
\]
The following expansion is uniform in every fixed bond record,
finite free graph of bounded degree, and \(\beta\in I\), for
sufficiently large \(g\). It extends CC20--CC21, using the same
complete rooted expansion rather than a new infinite-volume
assumption.

Write \(F_e(r,t)=\log f_{\omega_e}(r,t)\), with CC's exact factors
\(f_0=e^{-\beta rt}\), \(f_1=2\sinh(\beta rt)\), and evaluate the
following derivatives at all radii equal to one:
\[
 \ell_x=\sum_{y\sim x}\partial_rF_{xy},\quad
 H_x=\sum_{y\sim x}\partial_r^2F_{xy},\quad
 T_x=\sum_{y\sim x}\partial_r^3F_{xy},\quad
 c_{xy}=\partial_r\partial_tF_{xy},\quad
 d_{xy}=\partial_r\partial_t^2F_{xy}.
\]
Put \(a_x=\ell_x-3/2\). The next full mean formula is
\[
 \boxed{
 \begin{split}
 \rho_x(\omega)=E[r_x\mid\omega]
       &=1+v a_x+v^2 B_x+e_x^{(3)},\\
 B_x&=-\tfrac32\ell_x^2+\tfrac{15}{2}\ell_x-\tfrac{87}{8}
       +H_x(\ell_x-3)+\tfrac12T_x\\
   &\hspace{8mm}
       +\sum_{y\sim x}(c_{xy}a_y+\tfrac12d_{xy}),\\
 \sup_x\left(\|e_x^{(3)}\|_\infty+
      \sum_b e^{\kappa\,{\rm dist}(x,b)}\delta_b e_x^{(3)}\right)
       &\le C_{I,\kappa}v^3 .
 \end{split}}
 \tag{BD27}
\]
There is no derivative of the critical coupling in this assertion.

Here are the additional expansion details needed beyond CC.
For one site, put \(r=1+\sqrt v\,z\). The non-Gaussian exponent
through order \(v^{3/2}\) is
\[
 \sqrt v(\ell z-z^3/2)
       +v(H z^2/2-z^4/8)+v^{3/2}Tz^3/6.
\]
Gaussian integration, including the denominator correction, gives
\[
 E(r-1)=v(\ell-3/2)
  +v^2[-3\ell^2/2+15\ell/2-87/8+H(\ell-3)+T/2]
  +O(v^3).
\]
The next remainder is bounded uniformly by the symmetric cutoff
and Gaussian tails used in CC17--CC19; the same computation is
uniform on a fixed complex source disk. Odd single-site moments
of order \(m\) are \(O(v^{(m+1)/2})\), while even ones are
\(O(v^{m/2})\), on that disk.

For a residual edge, the two source-dependent contributions to
the mean at order \(v^2\) are \(c_{xy}a_y\) and \(d_{xy}/2\).
They come respectively from \(c_{xy}u_xu_y\) and
\(d_{xy}u_xu_y^2/2\), with \(u=r-1\).
Terms quadratic in the residual mixed quadratic monomial have no
source derivative at order \(v^2\).
A connected two-edge graph is a three-vertex path. Its two leaves
have odd moments, so its signed activity is \(O(v^3)\);
Taylor terms through total degree five obey the same bound by
the odd-moment estimate, and degree at least six is paid
absolutely. Graphs of at least three residual edges already have
the CC absolute bound \(O((Cv)^3)\).
The rooted count and Cauchy differentiation from CC therefore
give the complete bound in BD27, including bond oscillations.
This supplies the required extra cancellation; the old absolute
two-edge \(O(v^2)\) bound alone would not prove BD27.

For the cubic lattice, introduce
\[
 q=e^{-2\beta},\qquad p=1-q,\qquad
 b=2\beta/p,\qquad h=q b^2,\qquad c_0=6\beta+3/2.
\]
Then
\[
 \ell_x=bk_x-6\beta,\quad H_x=-h k_x,\quad
 T_x=2h\beta\coth\beta\,k_x,
\]
\[
 c_{xy}=-\beta+(b-h)\omega_{xy},\qquad
 d_{xy}=2h(\beta\coth\beta-1)\omega_{xy}.
 \tag{BD28}
\]
All derivatives include the closed edges. In particular their
negative contribution is not discarded.

CC's exact complete coefficient is
\[
 \widehat\rho_x=\rho_x+v b(I_x-k_x),\qquad
 I_x=\sum_{y\sim x}E[1-e^{-2\beta r_xr_y}\mid\omega].
\]
Insert BD27 and the already paid CC38 intensity expansion. One gets
\[
 \boxed{
 \widehat\rho_x
    =1+v(6\beta-\tfrac32)+v^2Q_x+q_x^{(3)},\qquad
 \|q^{(3)}\|_{{\rm bond},\kappa}\le C_{I,\kappa}v^3,}
 \tag{BD29}
\]
where every higher order remains in the exact difference defining
\(q^{(3)}\). Explicitly, if
\((A k)_x=\sum_{y\sim x}k_y\) and
\((A_\omega k)_x=\sum_{y\sim x}\omega_{xy}k_y\), then
\[
 Q_x=C_0+C_1k_x+C_2 k_x^2+C_A(Ak)_x+C_O(A_\omega k)_x,
 \tag{BD30}
\]
\[
 \begin{split}
 C_0={}&-18\beta^2-36\beta-\tfrac{87}{8}
               -24\beta q b(7\beta+\tfrac32),\\
 C_1={}&b(12\beta+6)+h(22\beta+\tfrac72+2b),\\
 C_2={}&-b(\tfrac32 b+h),\\
 C_A={}&-\beta b+2\beta q b^2,\qquad
 C_O=b(b-h).
 \end{split}
 \tag{BD31}
\]
This is a polynomial of actual local FK degrees. The fixed-bond
remainder remains exponentially local; no selected-cluster
connectivity labels are introduced.

## 5. The quadratic coefficient has precisely NC's nonlinear channel

There is an exact geometric reindexing, valid also for quartic
bonds:
\[
 \begin{split}
 &\sum_xw_xs_x[(A_\omega k)_x-k_x^2]\\
 &\qquad=\sum_{xy}\omega_{xy}s_x
                          (w_x-w_y)(k_y-k_x).
 \end{split}
 \tag{BD32}
\]
An open edge has equal endpoint signs, which is the only
probabilistic fact needed. The right side is a bounded
coefficient times a first source difference. Conditional coloring
and the standard cube-source bound pay it at relative order
\(R^{-1}\) for a smooth broad source.

To identify the leading coefficient's ordinary-Ising response,
one more exact bond calculation suffices. Conditional on Ising
signs,
\[
 E[k_y\mid s]=\frac p2(6+s_yN_y).
\]
Consequently
\[
 \sum_xw_xs_x(Ak)_x
   =18pS_w+\frac p2 U_w+\mathcal B_{A,w}+\mathcal G_{A,w},
 \quad U_w=\sum_xw_xs_xN_x^2,
 \tag{BD33}
\]
where \(\mathcal B_{A,w}\) is the centered conditional bond
record and
\[
 \mathcal G_{A,w}
       =\frac p2\sum_y s_yN_y
                         \sum_{x\sim y}(w_x-w_y)s_x.
\]
BD3 gives \(\|\mathcal B_{A,w}\|_r\le C\sqrt r\|w\|_2\);
the last source gradient has relative norm \(O(R^{-1})\).
The nearest-neighbor heatbath identity and BD16 give exactly
\[
 U_w=(6\alpha_\beta+\kappa_\beta)S_w
            -\alpha_\beta S_{\mathsf Lw}
            +\rho_\beta R_w
            +\sum_xw_x(N_x^2-\kappa_\beta)\eta_x .
 \tag{BD34}
\]
BD5 pays its last term. Thus the \(Ak\) mark has scalar coefficient
\[
 z_A=\frac p2(36+6\alpha_\beta+\kappa_\beta)
\quad\hbox{and nonlinear coefficient}\quad c_A=p\rho_\beta/2.
\]

Use BD12 for \(k,k^2\), BD32 for \(A_\omega k\), and BD33--BD34
for \(Ak\). The nonlinear coefficient of \(Q\) is
\[
 \begin{split}
 &(C_2+C_O)\frac{p^2\rho_\beta}{4}
               +C_A\frac{p\rho_\beta}{2}\\
 &\hspace{12mm}=\boxed{-\tfrac32\beta^2\rho_\beta},
 \end{split}
\]
and its scalar coefficient is
\[
 \boxed{
 z_Q=36\beta^2+36\beta-\tfrac{87}{8}
                -\tfrac32\beta^2(6\alpha_\beta+\kappa_\beta).}
 \tag{BD35}
\]
For example \(C_2+C_O=-b^2/2-2bh\) and \(h=qb^2\);
substitution \(b=2\beta/p\), \(q=1-p\) verifies both cancellations
directly. The terms involving \(Ak\) are essential. Replacing
\(s_x(Ak)_x\) by a shifted degree source would be incorrect,
because a closed edge does not equate its endpoint signs.

Therefore, under the ordinary Ising law,
\[
 \frac{\|Q_{w_R}s-z_QS_{w_R}
                     +\tfrac32\beta^2\rho_\beta R_{w_R}\|_r}
      {\sqrt{V_R}}
       \le C_{I,r,\varphi}[\chi_R^{-1/2}+R^{-1}].
 \tag{BD36}
\]
The notation \(Q_ws\) means \(\sum_xw_xs_xQ_x\).
This confirms that the explicit local bond coefficient contains
the same nonzero nonlinear magnetic correction as NC18; it is
not a new independent copy of that correction.

### Exact scope of the quartic application

BD27--BD32 hold in the actual quartic/FK law. BD33's binomial
conditional expectation and the particular heatbath function in
BD34 hold in the ordinary Ising law. They identify the
constant-radius response of the coefficient, not an exact
fixed-\(g\) replacement of the quartic probability measure.

An actual fixed-\(g\) consistency statement follows without
making that substitution. Combine CC42--CC43, the complete
identity BD29, and NC23--NC24. For a fixed sufficiently large
\(g\), at its actual critical point,
\[
 \begin{split}
 &\limsup_{R\to\infty}
 \frac{\left\|\sum_xw_R(x)s_xQ_x
              -z_QS_{w_R}
              +\tfrac32\beta^2\rho_\beta R_{w_R}\right\|_r}
      {\sqrt{V_R}}
       \le C_{I,r,\varphi}v .
 \end{split}
 \tag{BD37}
\]
To see the order, the full remainders in BD29 and NC18 each
cost \(Cv^3\sqrt{V_R}\); divide by \(v^2\).
All conditional-noise and response contacts, including their
finite powers of \(v^{-1}\) after this division, vanish as
\(R\to\infty\) at the fixed \(v>0\). The paid source gradients
also vanish. This argument is deliberately a fixed-\(g\)
limsup; it is not an untracked simultaneous-limit estimate.

The exact physical representative remains
\(\sum_xw_xs_x\widehat\rho_x\), with the complete
\(q^{(3)}\) included. At fixed \(g\), its bounded \(O(v^3)\)
remainder is not a vanishing mesh error. The new degree
identities do not prove its empirical concentration.

## 6. A complete quartic representative with one explicit quadratic degree

**Concurrent input.** Session 8's
[conditional-amplitude-mark-matching.md](https://github.com/TheorySwampland/ising-model-cache/blob/581647a3f1438600ed03cb349662f6169a96bf9d/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md)
(CM1--CM41) was read in full during the final concurrent refresh.
It explicitly adopts CC's fixed-bond estimates and complete
coefficient. Its new contributions are the configuration-uniform
cluster-walk smoothing window \(t=o(R^2)\), reversible/unimodular
empirical cluster laws, and actual Ward constraints on their
means. These are distinct from BD's degree-mark binomial identity
and next-order kernel expansion.

The \(k=0\) Ward contact in CM33--CM37 gives a useful additional
operation on the complete coefficient. We use that actual
physical identity below and supply its fixed-moment contact
bound explicitly. No uniqueness or ergodicity conclusion from
CM's empirical construction is assumed.
CM explicitly credits its earlier CS/EM records for the
\(k=0\) physical score and cubic contact. The Ward identity is
therefore inherited, with no fresh Ward-identity priority claim;
the new use here is the complete fixed-bond mark correction.

### 6.1 An exact physical-score correction, with all fixed moments paid

Let
\[
 \rho_{3,x}(\omega)=E[r_x^3\mid\omega],\qquad
 \mathcal W_x=4g(\phi_x^3-\phi_x)-\beta\sum_{y\sim x}\phi_y .
 \tag{BD38}
\]
Both \(\rho_x\) and \(\rho_{3,x}\) are bounded exponentially
bond-local functions, by the full fixed-source expansion and
its Cauchy derivatives. The moment order three is fixed.

The actual score \(\mathcal W_x\) satisfies
\[
 E[\mathcal W_x\mid\phi_{\ne x}]=0,\qquad
             \|\mathcal W_x\|_r\le C_{I,r}v^{-1/2}.
\]
The second assertion follows from CC's uniform
\(\|r_x-1\|_m\le C_m\sqrt v\), the identity
\(r^3-r=2(r-1)+3(r-1)^2+(r-1)^3\), and the neighboring physical
moment bounds. For every fixed \(r\ge2\),
\[
                  \boxed{\|\mathcal W_w\|_r
                          \le C_{I,r}v^{-1/2}\|w\|_2.}
 \tag{BD39}
\]
Here is a direct all-moment proof beyond the \(L^2\) Ward
covariance. Conditional on the odd physical sublattice, the
even spins are independent and their scores \(\mathcal W_x\) are centered.
For independent centered variables, symmetrization by independent
copies followed by the elementary Rademacher moment bound gives
\[
 E\left|\sum_xw_xY_x\right|^r
       \le C_r E\left(\sum_xw_x^2Y_x^2\right)^{r/2}.
\]
Weighted Jensen bounds the latter by
\(\|w\|_2^{r-2}\sum_xw_x^2E|Y_x|^r\). Apply this conditionally,
then integrate and use the displayed one-site score moment.
Interchange parities and use the triangle inequality.
This proves BD39 without a conditional moment bound uniform in
an arbitrary unbounded exterior field.

Set \(T_w=\sum_xw_xs_x\rho_x\) as in CC and
\(T_{3,w}=\sum_xw_xs_x\rho_{3,x}\). Conditional on \((s,\omega)\),
the score identity reindexes exactly as
\[
 \boxed{
 T_{3,w}-(1+12\beta v)T_w
       =2v E[\mathcal W_w\mid s,\omega]-2\beta vT_{\mathsf Lw}.}
 \tag{BD40}
\]
The coefficient \(12\beta v=3\beta/(2g)\) retains the actual
coupling. BD40 is the finite-source version of CM37; its
Laplacian term is retained.

Define
\[
 D_1=b(24\beta+\tfrac{15}{2})+\tfrac32h,\qquad
 Z_\beta=162\beta^2+36\beta-\tfrac{87}{8}
                              +\frac{36\beta^2}{p},
\]
and the **exact complete mark**
\[
 \boxed{
 q_x^{[2]}=
    (\tfrac32+6\beta v)\rho_x-\tfrac12\rho_{3,x}
                       +v^2D_1(I_x-k_x).}
 \tag{BD41}
\]
Its definition includes every hardening order. Let
\(Q_w^{[2]}=\sum_xw_xs_xq_x^{[2]}\).
With CC's exact degree contact \(\mathcal E_w\) and source
gradient \(G_w\), BD40 gives
\[
 \begin{split}
 X_w-Q_w^{[2]}={}&(X_w-T_w)
      +vE[\mathcal W_w\mid s,\omega]-\beta vT_{\mathsf Lw}\\
      &+v^2D_1\mathcal E_w
       -\frac p2v^2D_1S_{\mathsf Lw}+v^2D_1G_w .
 \end{split}
 \tag{BD42}
\]
Every term on the right has already been paid, with BD39
supplying the new fixed-moment score bound. Thus at the actual
critical quartic coupling, for fixed sufficiently large \(g\),
\[
 \boxed{
 \frac{\|X_{w_R}-Q_{w_R}^{[2]}\|_r}{\sqrt{V_R}}
 \le C_{g,r,\varphi}\left[
      \sqrt{\frac v{\chi_R}}+\frac{v^2}{\sqrt{\chi_R}}
                +vR^{-2}+v^3R^{-1}\right]
       =:\varepsilon^{[2]}_{R,r}\longrightarrow0.}
 \tag{BD43}
\]
The two exact conditional expectations are on the original
joint probability space. No change of measure to ordinary
Ising has been made.

### 6.2 The sole explicit second-order mark is \(k_x^2\)

There is a useful cancellation before any source or cluster
average is taken. The same fixed-bond expansion gives, with
\(u_x=r_x-1\),
\[
 \begin{split}
 E[u_x^2\mid\omega]
   &=v+v^2[\ell_x^2-6\ell_x+\tfrac{39}{4}+H_x]
                         +O_\kappa(v^3),\\
 E[u_x^3\mid\omega]
   &=v^2(3\ell_x-\tfrac{15}{2})+O_\kappa(v^3).
 \end{split}
 \tag{BD44}
\]
These follow from the Gaussian moments in the proof of BD27.
Single residual-edge terms have zero relevant source derivative
at order \(v^2\) here; their first contributions to these two
moments are order \(v^3\). The bounded complex-source remainder
and Cauchy differentiation retain the full bond-oscillation
bounds.

Using
\(\rho_{3,x}=1+3E u_x+3E u_x^2+E u_x^3\), one obtains
\[
 \begin{split}
 (\tfrac32+6\beta v)\rho_x-\tfrac12\rho_{3,x}
  ={}&1+v(6\beta-\tfrac32)\\
   &+v^2\left[-\tfrac32\ell_x^2+\tfrac{15}{2}\ell_x
             -\tfrac{87}{8}-\tfrac32H_x+6\beta a_x\right]
       +O_\kappa(v^3).
 \end{split}
\]
The full \(B_x\) coefficient from BD27 cancels; in particular
the two-hop degree terms disappear. Substitute BD28. The
remaining quadratic polynomial is
\[
 -90\beta^2-54\beta-\tfrac{87}{8}
                 +D_1k_x-\tfrac32b^2k_x^2 .
\]
Finally \(I_x=6p+O_\kappa(v)\), already paid in CC38, so BD41
has the complete expansion
\[
 \boxed{
 q_x^{[2]}=
 z_{g,\beta}+v^2[Z_\beta-\tfrac32b^2k_x^2]
                     +r_x^{[3]},\qquad
 \|r^{[3]}\|_{{\rm bond},\kappa}\le C_{I,\kappa}v^3.}
 \tag{BD45}
\]
The remainder is the exact difference defined by this formula.
Indeed
\[
 -90\beta^2-54\beta-\tfrac{87}{8}+6pD_1
       =162\beta^2+36\beta-\tfrac{87}{8}
                                   +36\beta^2/p.
\]
This reduction is in the actual quartic law. It uses a physical
Ward contact and the actual opening-intensity contact, rather
than transferring BD12's constant-radius binomial law.

Consequently the **entire** physical field has a bounded
exponentially bond-local representative whose only explicit
second-order geometric statistic is the local squared degree.
Its higher-order geometric coefficient has width \(O(v^3)\).
All fixed mixed Schwartz moments and the full weighted field
replacement follow from BD42--BD43: use the same source
envelopes and dominated Hermite summation as CC43. The mark
itself has uniform bounded-color moment envelopes.

For the actual quartic mass bias, write
\(K_{2,C,w}=W_C^{-1}\sum_Cw_x k_x^2\), and let
\(\mathscr D_\phi(w)=\inf_cE(X_w-cS_w)^2/V_w\).
The same coloring/regression argument as CC44 now gives
\[
 \boxed{
 \left|\sqrt{\mathscr D_\phi(w_R)}
       -\tfrac32b^2v^2
          \sqrt{\operatorname{Var}_{\mathbb Q_{w_R}}K_2}\right|
       \le\varepsilon^{[2]}_{R,2}+C_Iv^3,}
\]
\[
 \left|\frac{E X_{w_R}S_{w_R}}{V_R}
       -z_{g,\beta}
       -v^2[Z_\beta-\tfrac32b^2E_{\mathbb Q_{w_R}}K_2]\right|
       \le\varepsilon^{[2]}_{R,2}+C_Iv^3 .
 \tag{BD46}
\]
The variance comparison is a comparison of standard deviations,
so the \(O(v^3)\) remainder is not incorrectly squared in that
line.

If desired, CM's attained empirical limits express this by
\[
 \eta(q^{[2]})=
 z_{g,\beta}+v^2[Z_\beta-\tfrac32b^2\eta(k_0^2)]
                          +\eta(r^{[3]}).
 \tag{BD47}
\]
CM's degree/intensity balance and \(k=0\) Ward identity give
\(\eta(q^{[2]})=\eta(\rho_0)\), the same mean as its complete
mark \(q\). This is a useful constraint on the actual possible
empirical laws. Neither reversibility nor these identities
forces their quadratic degree mean to be constant.

At fixed \(g\), deleting \(r^{[3]}\) would leave a nonvanishing
\(O(v^3)\) field error. The full representative BD41 retains
it exactly; BD46 is a sharp-order diagnostic with its error
shown, not a proof of full scalar matching.


## 7. Handoff and sources

The new exact degree theorem answers a concrete part of the
cluster-mark problem. Linear degree is not the sole soluble mark:
six independent degree directions, including four nonlinear
ones, have explicit scalar limits under the actual squared-mass
bias. The remaining degree family is one-dimensional after
subtracting scalars and paid contacts/gradients. A quadratic
degree average is a bounded, purely local representative of
that last channel.

For the complete quartic coefficient, the next polynomial and
its rooted remainder are now explicit. The signs and scalar
coefficients agree with the previously identified nonlinear
obstruction. The additional exact Ward correction reduces that
polynomial to one local squared degree and retains every higher
order in the new physical representative BD41. Its contact cost
is paid in all fixed moments, using the physical bipartite
conditional law. The next unpaid questions are the biased
concentration of the quadratic degree channel, a common mean
for its source family, and control of the complete quartic
coefficient beyond its finite-order diagnostic.

The derivation uses no IIC existence, IIC uniqueness, cluster
ergodicity, critical mixing rate, or fixed-\(g\) universality
assumption. None is inferred from a finite bond-response
identity. The original infrared construction and conformal
conclusions remain open.

Inherited records and exact uses:

- [cluster-coefficient-response.md](cluster-coefficient-response.md),
  CC10--CC23, CC31--CC44: the complete fixed-bond kernel,
  first degree response, intensity expansion and physical
  representative. BD27 verifies the additional two-edge
  cancellation needed at the next order.
- [nonlinear-observable-correctors.md](nonlinear-observable-correctors.md),
  NC9--NC12, NC18--NC24: the exact three-value basis, nonlinear
  record and complete actual-sign second-order expansion.
  The independent-bond and bipartite contact proofs above
  are supplied explicitly.
- [nonlinear-projection-geometry.md](nonlinear-projection-geometry.md),
  NG28--NG41: cluster coloring and the squared-source-mass
  interpretation. BD18--BD22 avoid any zero-source-cluster
  or relocated-incidence ambiguity by using two pure
  first-color degree records directly.
- [local-effective-action.md](local-effective-action.md),
  LE14--LE22, and
  [source-matching.md](source-matching.md), SM9--SM14:
  the inherited rooted complex expansion and source
  differentiation machinery.
- [observable-projection-energy.md](observable-projection-energy.md),
  OP59--OP60: sampled source differences, common bump
  normalization and weighted Schwartz-field envelopes.
- Session 8's
  [conditional-amplitude-mark-matching.md](https://github.com/TheorySwampland/ising-model-cache/blob/581647a3f1438600ed03cb349662f6169a96bf9d/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md),
  read in full, CM1--CM41: its exact physical Ward contact and
  attained empirical constraints motivate BD38--BD47. The new
  all-moment score estimate, exact corrected mark and cancellation
  to a squared-degree polynomial are supplied above. Its
  diffusive cluster-walk window is a distinct useful result;
  no cluster relaxation or invariant-mean uniqueness is imported.

An exact-rational check evaluated the degree-basis identities on
four rational \(q\)'s and all seven coordinate marks plus \(k^2\);
it also checked the scalar/cubic cancellation on twelve rational
\((\beta,q)\) pairs. All 120 recorded coefficient identities passed.
Twelve further exact-rational checks of the Ward-correction
constant in BD45 also passed.
For the latter purely algebraic cancellation, \(q\) is an algebraic
variable with \(p=1-q\); no numerical approximation of the actual
critical coupling is used. Delimiter and control-character checks
also passed. These finite checks do not certify a critical limit.
No simulation or independent re-audit of unchanged proofs is used.

