# Weighted annular concentration of the actual quartic total-current splitting density

Date: 2026-10-28, America/Los_Angeles (2026-10-29, UTC).
Twelfth exploration batch, starting from
`main@b9a2b376ce246b89cb4991a86884643f8e1ee4e7`.
Status: author derivations using the inherited and concurrent inputs
specified below; not independently reviewed or formally certified.
No literature-priority claim is made.

## 1. Main result and exact random variable

Fix \(g>0\), the actual nearest-neighbor quartic model in dimension
three, and its critical free state. Write
\(G(x,y)=G(y-x)=\langle\phi_x\phi_y\rangle\), and fix the first
source at zero. Let
\[
 \begin{split}
 \mu_y&=\operatorname{Law}(n_1+n_2),
       &&(n_1,n_2)\sim\mathsf P^{0+y}\otimes\mathsf P^0,\\
 \mu_{u,y}&=\operatorname{Law}(n_1+n_2),
       &&(n_1,n_2)\sim\mathsf P^{0+u}\otimes\mathsf P^{u+y},\\
 a_y(u)&=\frac{G(u)G(y-u)}{G(y)},
       &&Y_u=a_y(u)\frac{d\mu_{u,y}}{d\mu_y}.
 \end{split}
 \tag{QC1}
\]
The infinite-volume density and its finite second moment are the
AQS25 definition. This note proves concentration for **Y**, the
total-current density. It does not identify it with the separately
Rao--Blackwellized raw-pair variable X.

For every inner radius m and every \(\varepsilon>0\), there are a
finite set \(S\subset\mathbb Z^3\setminus B_m\), a probability
\(\alpha_\infty\) on S, and probabilities \(\alpha_y\) on S, such
that, for every sufficiently remote endpoint y in every direction,
\[
 \boxed{
 \begin{split}
 \chi^2\!\left(\sum_{u\in S}\alpha_y(u)\mu_{u,y}
                            \,\middle\Vert\,\mu_y\right)
       &\le\varepsilon^2,\\
 \|\alpha_y-\alpha_\infty\|_1&\longrightarrow0
                  \quad(|y|_\infty\to\infty).
 \end{split}}
 \tag{QC2}
\]
In particular the **complete** total-current laws in the first line
have TV distance at most \(\varepsilon/2\). The support S is chosen
before sending y to infinity. It can be placed outside any prescribed
fixed neighborhood of the pinned source. No regularity assumption
on the remote endpoint is imposed.

The key improvement over an equal-shell argument is to weight
shells by their actual quadratic cost. The physical two-mark
upper bound contains \(G(u,v)^2\); that term is retained. An
existing critical lower bound forces the corresponding bubble to
diverge. A weighted selection of regular shells then gives enough
reciprocal cost to average it away. The required weights and an
explicit finite-shell bound appear in QC27--QC29. QC35 further
gives complete-law TV error \(O_g((\log\log N)^{-1/2})\), with a
specified growing finite splitting support for all endpoints beyond N.

The companion [IIC/deconvolution theorem][CI] uses QC2 without a
colored-current coupling: its statement is already on the sum-current
laws. That companion supplies one-current uniqueness, finite-endpoint
product mixing, and physical/own-sign scalar matching. We keep the
source-allocation and deconvolution proofs separate here.

### Inputs and their scopes

* [AQS], AQS21--AQS27: the exact density identity, uniform diagonal
  moments, and fixed-source infinite-volume density construction.
* [QSC], QSC4--QSC5 and QSC27: the corrected two-mark normalizer,
  its Wick upper kernel, and its elementary separated-scale algebra.
* The companion [QPC], QPC1 and QPC34: the unrestricted **finite-current**
  coefficient inequality \(Y_uY_v\le T_{uv}\), for every fixed g>0,
  with no cycle or degree restriction. Section 3 below gives the
  separate passage required for an infinite-volume density norm.
* [UD], UD4--UD10: actual quartic axial spectral/MMS inputs, the
  absolute gradient estimate, and the uniform relative neighbor
  gradient. We use the absolute proof, not the disputed orientation
  of the prefactor printed in ADC (5.45).
* [PC], PC4, records the critical two-point lower bound retaining
  both the susceptibility and the axial first-moment sum. Here we
  use its primary all-g source directly: [Duminil-Copin--Panis][DCP],
  Theorem 1.3, (1.13), for every fixed quartic prior (1.2), taking
  their quadratic parameter a=-2g. Their Theorem 1.8 and Remark 1.9
  already prove bubble divergence and its quantitative growth.
  QC12--QC14 and QC30 state that published input in the radial/dyadic
  form needed below, with the short Cauchy--Schwarz derivation kept
  visible. PC's large-g sign-law restriction is not imported into
  this physical-covariance input. The weaker consequence
  \(\chi_R\gtrsim R^{4/3}\) alone would not suffice here.
* [ADC], Theorem 5.6, equation (5.24): the sliding-scale bound for
  nearest-neighbor real-spin/GS models, including this fixed quartic
  law. The primary statement and its critical limiting scope were
  opened in this batch. Its constants are absorbed into fixed-g
  constants below. This is not an import of a proxy-only estimate.

The scale-selection recurrence was developed jointly with the
concurrent coefficient work; its full elementary proof is included.
Unchanged source and moment inputs are not independently re-audited.

## 2. The finite-volume second-moment budget

In a finite volume, retain all source multiplicities and define
Y by its exact coefficient ratio. Put
\[
 \begin{split}
 L_y(u,v)&=\frac{G(u,v)}{G(0,y)}
       [G(0,u)G(v,y)+G(0,v)G(u,y)],\\
 K_y(u,v)&=G(u,v)^2+L_y(u,v).
 \end{split}
 \tag{QC3}
\]
Every correlation in a finite-volume statement is the correlation
in that same finite volume. QPC34 and AQS give constants B,C,
depending only on the fixed model, such that
\[
 \begin{split}
 E Y_u^2&\le B a_y(u),\\
 E Y_uY_v&\le K_y(u,v),\qquad u\ne v,\\
 E Y_uY_v&\le C\min\{a_y(u),a_y(v)\}.
 \end{split}
 \tag{QC4}
\]
Consequently a slightly sharper useful off-diagonal budget is
\[
 E Y_uY_v\le L_y(u,v)
        +\min\{C\min(a_y(u),a_y(v)),G(u,v)^2\}.
 \tag{QC5}
\]
Indeed \(\min(c,a+b)\le a+\min(c,b)\) for nonnegative a,b,c.
The proof below can already use the uncapped QC3; QC5 records a
valid extra improvement rather than an assumed source-connected
switching bound.

For any finite nonnegative weights \(w_u\) with
\(\sum_u w_ua_y(u)=1\), let \(U=\sum_u w_uY_u\). Then
\[
 \boxed{
 E(U-1)^2\le
 B\sum_u w_u^2a_y(u)
       +\sum_{u\ne v}w_uw_vK_y(u,v)-1.}
 \tag{QC6}
\]
The capped QC5 can replace K in this expression. There is no
exceptional-current probability in QC6. In particular the old
bridge-scarcity and negative parity-mixture errors are absent.

The term \(G(u,v)^2\) cannot be dropped from QC3. It comes from
the exact physical two-mark normalizer, even after the unrestricted
coefficient theorem. An equal-shell \(C/k\) conclusion does not
follow merely by copying the pair-Ising annular proof.

## 3. Passing the finite budget to complete infinite-volume densities

Fix y and a finite splitting support S, with no source collisions.
For prescribed probabilities \(\alpha(u)\) on S, the finite-volume
sum-current mixture has density
\[
 U_\Lambda=\sum_{u\in S}
        \frac{\alpha(u)}{a_{\Lambda,y}(u)}Y_{\Lambda,u}
 \quad\text{relative to }\mu_{\Lambda,y}.
 \tag{QC7}
\]
One may also use probabilities \(\alpha_\Lambda\to\alpha\).
Suppose the correlation budgets in QC6 give
\(\limsup_\Lambda E(U_\Lambda-1)^2\le V\). For every bounded
cylinder F,
\[
 |(\overline\mu_\Lambda-\mu_{\Lambda,y})(F)|
    \le\sqrt{E(U_\Lambda-1)^2}\,
                   [\mu_{\Lambda,y}(F^2)]^{1/2}.
 \tag{QC8}
\]
All source positions and S are fixed in this thermodynamic limit.
QCP/QMC fixed-source convergence therefore passes the two laws
and the rightmost local moment to their actual infinite-volume
limits. The resulting functional is bounded on the dense cylinder
subspace of \(L^2(\mu_y)\), with norm at most \(\sqrt V\).
The elementary Hilbert-space representation, followed by equality
on cylinder sets, yields
\[
 \overline\mu=\sum_{u\in S}\alpha(u)\mu_{u,y},\qquad
 \frac{d\overline\mu}{d\mu_y}=U,\qquad
 \int(U-1)^2d\mu_y\le V.
 \tag{QC9}
\]
This is the same density as QC1's finite weighted sum, by uniqueness
of Radon--Nikodym derivatives. The conclusion controls the complete
countable-product total-current law.

There is no need to pass a globally conditioned finite-volume
\(Y_{\Lambda,u}\) pointwise through a local weak limit, or to
postulate convergence of its individual off-diagonal products.
All subsequent finite-support bounds use QC8--QC9 for that passage.
For each fixed y the finite-volume correlations converge first;
the uniform remote-y bound is then read from the actual infinite
correlations. The order does not require uniform outer-volume
convergence in y.

## 4. The actual critical bubble input

Write
\[
 q(n)=G(ne_1),\qquad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 H_R=\sum_{k=0}^{\lfloor R\rfloor}(k+2)q(k).
 \tag{QC10}
\]
PC4 and the actual sliding-scale theorem give
\[
 \begin{split}
 q(n)&\ge\frac{c_g}{\chi_{4n}+nH_{4n}},\\
 \chi_R&\le C_g(R/r)^2\chi_r\quad(R\ge r\ge1),\\
 c_g(1+n)^{-2}&\le q(n)\le C_g(1+n)^{-1}.
 \end{split}
 \tag{QC11}
\]
The first line is used with its full denominator. It is stronger
for this purpose than replacing H by the coarse bound that led
to PC7.

Define the radial bubble
\(\mathfrak B_R=1+\sum_{k\le R}(k+1)^2q(k)^2\).
MMS shell counting and Cauchy--Schwarz imply
\[
 \chi_R\le C_g R^{3/2}\sqrt{\mathfrak B_R},\qquad
 H_R\le C_g R^{1/2}\sqrt{\mathfrak B_R},\qquad R\ge1.
 \tag{QC12}
\]
The first inequality applies Cauchy--Schwarz to
\(\sum(k+1)^2q(k)\); the second applies it to
\(\sum(k+2)q(k)\), absorbing the finitely many small k.
Hence
\[
 q(n)\ge\frac{c_g}{n^{3/2}\sqrt{\mathfrak B_{4n}}}.
 \tag{QC13}
\]
If \(\mathfrak B_\infty\) were finite, QC13 would force
\((n+1)^2q(n)^2\ge c_g/(n+1)\), a contradiction. Thus
\[
 \boxed{\mathfrak B_R\longrightarrow\infty.}
 \tag{QC14}
\]
By MMS and radial shell comparison this is the radial form of
[DCP, Theorem 1.8][DCP], concerning the full physical bubble
\(\sum_xG(x)^2\). The same Cauchy--Schwarz proof appears there.
No critical exponent or pure-power form is assumed, and no new
bubble-divergence theorem is claimed here.

Use dyadic notation
\[
 r_j=2^j,\quad q_j=q(r_j),\quad
 b_j=r_j^3q_j^2,\quad
 \mathcal B_j=1+q(0)^2+\sum_{i=0}^j b_i.
 \tag{QC15}
\]
Monotonicity of q gives
\(b_{j+1}\le8b_j\), and shell counting gives
\(\mathfrak B_{2^j}\asymp_g\mathcal B_j\), up to a harmless
fixed shift of the dyadic index. More explicitly, for each fixed
integer h, \(\mathfrak B_{2^{j+h}}\le C_{g,h}\mathcal B_{j+h}\)
and \(\mathcal B_{j+h}\le C_{g,h}\mathcal B_j\). Thus
\(\mathcal B_j\to\infty\) as well. These comparisons will keep
the exact within-shell bubble cost in the argument.

## 5. Regular windows retain divergent reciprocal cost

Fix an integer \(\ell\ge4\), and a constant \(c_0>0\) sufficiently
small that
\(\rho=2^{6\ell}c_0^2<1\). Call index j good when
\[
 j\ge\ell,\qquad q_{j+\ell}\ge c_0q_{j-\ell}.
 \tag{QC16}
\]
This only asks for bounded axial variation over a fixed wide
annulus. Define
\[
 D_j=1+\frac{\mathcal B_{j+\ell}}{b_j},\qquad
 \theta_j=D_j^{-1},\qquad j\text{ good}.
 \tag{QC17}
\]
Then
\[
 \boxed{\sum_{j\text{ good}}\theta_j=\infty.}
 \tag{QC18}
\]
Here is a weighted proof; a positive density of good indices alone
would not be enough.

If j is bad, \(b_{j+\ell}\le\rho b_{j-\ell}\). If j is good,
\(b_{j+\ell}\le8^\ell b_j\). Therefore for every \(i\ge2\ell\),
\[
 b_i\le\rho b_{i-2\ell}
       +8^\ell b_{i-\ell}\mathbf1_{\{i-\ell\text{ good}\}}.
\]
Let \(S_n=\sum_{\ell\le j\le n,\ j\text{ good}}b_j\).
Summing the recurrence, and absorbing initial terms, yields
\[
 (1-\rho)\mathcal B_n\le C_{g,\ell}+8^\ell S_{n-\ell},
 \qquad
 \mathcal B_n\le C_{g,\ell}(1+S_n).
 \tag{QC19}
\]
Thus \(S_n\to\infty\). Also
\(\mathcal B_{j+\ell}\le C_\ell\mathcal B_j\) by the upward
ratio bound. Since \(b_j\le\mathcal B_j\),
\[
 \theta_j\ge c_{g,\ell}\frac{b_j}{\mathcal B_j}
       \ge c_{g,\ell}\frac{b_j}{1+S_j}
       \quad(j\text{ good}).
\]
The last series diverges. For a direct proof, enumerate its good
increments, writing \(S_k=S_{k-1}+d_k\). The product of
\(1-d_k/(1+S_k)=(1+S_{k-1})/(1+S_k)\) tends to zero; a finite
sum of \(d_k/(1+S_k)\) would instead make that product positive.
This proves QC18.

For any fixed integer M, at least one residue class modulo M
retains the divergent series. Choose such a class once. After
removing any finite initial segment, its reciprocal-cost sum
still diverges. This supplies arbitrarily large finite budgets
using only shells outside any prescribed inner radius, with
fixed geometric spacing at least \(2^M\).

## 6. Geometry and covariance budgets on the selected shells

For a good j use the full lattice shell
\[
 S_j=B_{2r_j}\setminus B_{r_j},\qquad
 A_j^0=\sum_{u\in S_j}G(u).
 \tag{QC20}
\]
All these are finite. The good window, MMS, and \(\ell\ge4\)
give uniformly on \(S_j\)
\[
 c_0q_j\le G(u)\le q_j,\qquad
 c_g r_j^3q_j\le A_j^0\le C_g r_j^3q_j.
 \tag{QC21}
\]
Constants below may depend on the fixed choices \(\ell,c_0\),
and hence on the fixed model, but not on the chosen good indices.

### 6.1 The correct cost of one shell

Fix a finite collection I of selected good indices and let
\(S=\bigcup_{j\in I}S_j\). For remote y put
\[
 h_y(u)=\frac{G(y-u)}{G(y)},\qquad
 \delta_y=\max_{u\in S}|h_y(u)-1|,\qquad
 A_j(y)=\sum_{u\in S_j}a_y(u).
 \tag{QC22}
\]
Assume \(\delta_y\le1/4\). Then \(A_j(y)\asymp A_j^0\).
The diagonal contribution to the normalized shell's second
moment is at most \(B/A_j(y)\), uniformly bounded by QC11,
QC21. For its two off-diagonal pieces in QC3,
\[
 \begin{split}
 \sum_{u,v\in S_j}G(u,v)^2
       &\le C r_j^3\mathcal B_{j+\ell},\\
 \sum_{u,v\in S_j}L_y(u,v)
       &\le C A_j^0\chi_{4r_j}.
 \end{split}
\]
The first uses \(|S_j|\le Cr_j^3\), the displacement bound
\(|u-v|_\infty\le4r_j\), and MMS bubble comparison. The second
uses \(h_y\le5/4\) and sums the ordinary covariance over that
same displacement box. By QC12 and QC15,
\(\chi_{4r_j}\le C r_j^{3/2}\sqrt{\mathcal B_{j+\ell}}\).
After division by \(A_j(y)^2\), the two terms are bounded by
\(C\mathcal B_{j+\ell}/b_j\) and
\(C\sqrt{\mathcal B_{j+\ell}/b_j}\), respectively. Hence the
finite-volume correlation bound, followed by the limiting
interpretation of Section 3, gives the shell second-moment budget
\[
 \boxed{\quad E\left[\frac1{A_j(y)}
                      \sum_{u\in S_j}Y_u\right]^2
            \le C_gD_j.\quad}
 \tag{QC23}
\]
Only this quadratic bound needs to be passed; no identification
of finite-volume globally conditioned variables is hidden here.

### 6.2 The outer shell gradient and the weighted correlation ratio

For good j, the absolute spectral-gradient proof UD7--UD9
implies a relative Lipschitz bound on
\(B_{3r_j}\setminus B_{r_j/2}\). Indeed every axial argument
n, \(n-1\), and \(\lfloor n/2\rfloor\) used there lies in
\([2^{j-\ell},2^{j+\ell}]\), after increasing the harmless
initial j cutoff. QC16 bounds its logarithmic ratio by a fixed
constant, and its absolute q prefactor by \(Cq_j\).
For \(i<j\) with sufficiently large fixed gap M, every coordinate
path from v to v-u, \(u\in S_i,v\in S_j\), stays in this annulus.
Its length is at most \(6r_i\). Thus
\[
 \left|\frac{G(v-u)}{G(v)}-1\right|
                   \le C_g2^{i-j}.
\]
Choose M so large that this is at most 1/4 whenever the two
selected indices differ by at least M.

The other needed ratio does **not** require
\(\chi_{r_i}\asymp r_i^3q_i\). PC5's MMS bound, the actual
sliding-scale estimate QC11, and QC12 instead give
\[
 \begin{split}
 \frac{G(v)}{G(u)}
 &\le C_g\frac{q_j}{q_i}
 \le C_g\frac{\chi_{r_j}}{r_j^3q_i}
 \le C_g\frac{r_i}{r_j}
                 \frac{\chi_{r_i}}{r_i^3q_i}\\
 &\le C_g2^{i-j}\sqrt{\mathcal B_i/b_i}
 \le C_g2^{i-j}\sqrt{D_i}.
 \end{split}
 \tag{QC24}
\]
This extra square-root cost is retained and paid by the shell
weights below; replacing it by a constant would skip a condition.

Use these two ratios and \(|h_y-1|\le\delta_y\) in the direct
QSC27 algebra. It follows for every cross-shell pair that
\[
 K_y(u,v)\le a_y(u)a_y(v)
       \left[1+C_g\delta_y
                    +C_g2^{i-j}(1+\sqrt{D_i})\right],
 \quad u\in S_i,\ v\in S_j,\ i<j.
 \tag{QC25}
\]
Thus the full vacuum term is harmless between separated shells;
its possibly large within-shell cost remains in D.

## 7. Reciprocal-cost shell weights pay both parts

For any finite I from the chosen residue class, set
\[
 W_I=\sum_{j\in I}\theta_j,\qquad
 \lambda_j=\theta_j/W_I,\qquad
 U_y=\sum_{j\in I}\frac{\lambda_j}{A_j(y)}
                        \sum_{u\in S_j}Y_u.
 \tag{QC26}
\]
The weights are nonnegative and \(E U_y=1\). Applying QC23 to
the equal-shell terms and QC25 to the distinct-shell terms, while
subtracting the exact mean square, yields
\[
 \begin{split}
 E(U_y-1)^2
 &\le C_g\sum_{j\in I}\lambda_j^2D_j+C_g\delta_y\\
 &\quad+C_g\sum_{i<j\in I}
                  \lambda_i\lambda_j2^{i-j}(1+\sqrt{D_i}).
 \end{split}
\]
The diagonal sum is exactly \(1/W_I\). For the cross sum use
\(D_i\ge1\), \(\theta_i=D_i^{-1}\), and
\(\sum_{i<j}2^{i-j}\le1\):
\[
 \lambda_i\lambda_j(1+\sqrt{D_i})
 =\frac{\theta_j}{W_I^2}
                 (D_i^{-1}+D_i^{-1/2})
 \le\frac{2\theta_j}{W_I^2}.
\]
Summing first in i, then in j, pays the cross cost by \(C/W_I\).
Consequently
\[
 \boxed{\quad
 \int(U_y-1)^2\,d\mu_y
      \le\frac{C_g}{W_I}+C_g\delta_y,
       \qquad\delta_y\le1/4 .\quad}
 \tag{QC27}
\]
This is the promised complete infinite-volume density estimate.
Formally derive the finite-volume bound with the finite-volume
normalizers \(A_{\Lambda,j}(y)\), which give exact mean one;
for fixed I,y all its correlation terms converge to the expressions
just bounded. QC8--QC9 then give QC27. All constants in the final
bound are independent of y and of the finite selected index set.

The source-splitting mixture and its endpoint-independent limit
weights are explicitly
\[
 \boxed{\begin{split}
 \alpha_y(u)&=\lambda_j\frac{a_y(u)}{A_j(y)},
          &&u\in S_j,\\
 \alpha_\infty(u)&=\lambda_j\frac{G(u)}{A_j^0},
          &&u\in S_j,\\
 U_y&=\frac{d(\sum_{u\in S}\alpha_y(u)\mu_{u,y})}{d\mu_y},\\
 \|\alpha_y-\alpha_\infty\|_1&\le4\delta_y.
 \end{split}}
 \tag{QC28}
\]
For the last inequality, within each shell the ratio of the two
weights is \(h_y(u)\) divided by its \(G(u)/A_j^0\)-weighted
mean. Both numerator and denominator lie in
\([1-\delta_y,1+\delta_y]\); then sum over the shell and over j.

## 8. Uniform remote-endpoint quantifiers

After any prescribed inner cutoff, QC18 provides a finite I with
\(W_I\) as large as desired. Its support S is finite and fixed.
UD10's relative neighbor-gradient estimate gives
\[
 \boxed{\delta_y\longrightarrow0
        \quad\text{uniformly over }|y|_\infty\ge N
                     \text{ as }N\to\infty,}
 \tag{QC29}
\]
for that chosen S. One may see this by joining zero to each u
by a fixed path and applying the relative bound at displacement y
along that finite path; the finite number of steps is chosen before
N. Equivalently UD10 gives an explicit
\(C_{g,S,p}\log N\,N^{-1/p}\) bound for every p>3 once N is
sufficiently large. No annular location or angular constraint on y
is needed.

Choose first I outside \(B_m\) with \(C_g/W_I\le\varepsilon^2/2\),
then N with \(C_g\sup_{|y|\ge N}\delta_y\le\varepsilon^2/2\).
QC27--QC29 prove QC2. The cutoff N may depend on the entire finite
shell support and on the requested accuracy. No polynomial
rate in the endpoint distance is claimed; Section 9 supplies a
slowly varying quantitative choice.

One can organize a sequence \(m_k\to\infty\) and
\(\varepsilon_k\downarrow0\), choosing finite supports S_k and
then remote-endpoint cutoffs N_k. This supplies the precise finite
support, endpoint-independent limiting weights, and whole-law TV
comparison required by a local-IIC Cauchy argument. It is not an
exchange of an infinite splitting mixture with the endpoint limit.

## 9. An explicit slowly varying concentration rate

The same proof gives a quantitative choice of the finite supports.
This rate concerns total-current density concentration. Any further
rate for one-current identification must include the separate
identification modulus.

First QC13 and the fixed-shift bubble comparisons in QC15 imply,
for all sufficiently large j,
\[
 b_j\mathcal B_j\ge c_g,
 \qquad
 c_g\sqrt{1+j}\le\mathcal B_j\le C_g2^j.
 \tag{QC30}
\]
For the lower growth bound,
\(\mathcal B_j^2-\mathcal B_{j-1}^2
 =b_j(\mathcal B_j+\mathcal B_{j-1})\ge c_g\), then sum.
The upper bound follows directly from \(q_j\le C_g2^{-j}\).
The lower growth is [DCP, Remark 1.9][DCP] in dyadic notation.
The finite number of smaller indices is absorbed into constants.

There is a quantitative tail version of the good-window recurrence.
For integers m large enough and \(n\ge m+2\ell\), put
\[
 Q_m=\mathcal B_{m+2\ell},\qquad
 S^{(m)}_j=\sum_{\substack{m+\ell\le k\le j\\k\text{ good}}}b_k.
\]
Summing the recurrence used in QC19 only for
\(i\ge m+2\ell\) yields
\[
 \mathcal B_j\le C_g[Q_m+S^{(m)}_j],\qquad j\ge m+\ell.
 \tag{QC31}
\]
It also holds in the short initial interval because
\(\mathcal B_j\le Q_m\) there. For a good increment j,
\(b_j\le8\mathcal B_{j-1}\le C_g[Q_m+S^{(m)}_{j-1}]\).
Thus the relative increment
\(x_j=b_j/(Q_m+S^{(m)}_j)\) is bounded by a fixed number strictly
below one. On this range \(-\log(1-x_j)\le C_gx_j\).
Telescoping the logarithm of the tail accumulator, and using
\(\theta_j\ge c_g b_j/\mathcal B_j\), therefore gives
\[
 \boxed{
 \sum_{\substack{m+\ell\le j\le n\\j\text{ good}}}\theta_j
   \ge c_g\log\frac{\mathcal B_n}{\mathcal B_{m+2\ell}}-C_g.}
 \tag{QC32}
\]
This lower bound retains the dependence on the inner cutoff; it
is not just an unquantified divergent-series statement.

For a large real endpoint cutoff N, choose
\[
 m_N=\left\lfloor\log_2[(\log N)^{1/4}]\right\rfloor,
 \qquad
 n_N=\left\lfloor\tfrac18\log_2 N\right\rfloor.
 \tag{QC33}
\]
QC30--QC32 show that the good indices in
\([m_N+\ell,n_N]\) have total reciprocal budget at least
\(c_g\log\log N\), for sufficiently large N. Choose the residue
class modulo the already fixed M carrying the largest budget
in this **finite** interval, and call its selected indices I_N.
This finite choice can depend on N. Their budget satisfies
\(W_{I_N}\ge c_g\log\log N\), while their shell union S_N obeys
\[
 S_N\subset
 B_{2N^{1/8}}\setminus B_{c_g(\log N)^{1/4}}.
 \tag{QC34}
\]

For every endpoint with \(|y|_\infty\ge N\), join zero to each
\(u\in S_N\) by at most \(C N^{1/8}\) lattice steps.
Every displaced argument remains at radius comparable to |y|.
UD10 with p=4, summed in logarithmic form along those steps, gives
\(\delta_y\le C_gN^{-1/8}\log N\), uniformly over all such y.
Insert this and the budget lower bound into QC27--QC28:
\[
 \boxed{\begin{split}
 \sup_{|y|_\infty\ge N}
 \chi^2\!\left(\sum_{u\in S_N}\alpha_{N,y}(u)\mu_{u,y}
                         \,\middle\Vert\,\mu_y\right)
       &\le\frac{C_g}{\log\log N},\\
 \sup_{|y|_\infty\ge N}
 \|\alpha_{N,y}-\alpha_{N,\infty}\|_1
       &\le C_gN^{-1/8}\log N.
 \end{split}}
 \tag{QC35}
\]
The corresponding complete-law TV bound is
\(C_g/\sqrt{\log\log N}\). All thresholds and constants may
depend on the fixed g. The two logarithms are positive by taking
N sufficiently large. No exponent for G or polynomial annular
concentration rate has been assumed.

## 10. Why the extra physical bubble was not an obstruction after all

A direct equal-shell adaptation would demand a uniform bound on
\(\mathcal B_{j+\ell}/b_j\). The previously quoted susceptibility
lower bound alone does not give that. The proof instead uses three
additional pieces, all paid above:

1. The complete PC4 lower bound forces bubble divergence.
2. The good-window recurrence preserves divergent reciprocal cost,
   not merely infinitely many regular scales.
3. The same reciprocal weights pay both the self cost D and the
   \(\sqrt D\) factor in the cross-scale covariance ratio.

For an illustrative profile \(q(r)\asymp r^{-3/2}\), the bubble
cost at dyadic index j is of order j. Equal weighting is therefore
not justified by a uniform shell constant, while
\(\theta_j\asymp1/j\) still has a divergent sum. This example
only explains the weights; no such critical power is assumed.

The auxiliary source-splitting density is now concentrated on the
complete **total-current** space with its correct small means.
There is no claim that X has the same second moment as Y, and no
raw-color allocation has been identified by discarding the
conditional variance. The companion CI theorem supplies the
separate additive-current identification argument for one current
and both remote endpoint records. The complete conformal-limit target,
including same-model full scaling convergence and fixed pure-power
normalization, is not proved by this concentration theorem.

[QPC]: quartic-parity-covariance.md
[QSC]: quartic-splitting-covariance.md
[AQS]: augmented-quartic-splitting.md
[QCP]: quartic-current-projection.md
[QMC]: quartic-multisource-comparison.md
[UD]: unrestricted-source-decoupling.md
[PC]: block-projection-closure.md
[ADC]: https://arxiv.org/html/1912.07973v4#S5.SS3

[DCP]: https://arxiv.org/html/2404.05700v2
[CI]: quartic-current-limit-identification.md
