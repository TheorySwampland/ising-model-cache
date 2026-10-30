# Complex-source geometry and reflected root response

Date: 2026-10-29 (America/Los_Angeles). Sixteenth exploration batch, starting from
main@be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete unit entry and repository guide were reread. These are
author-level exploratory derivations, without independent review,
formal certification, or a literature-priority claim. The original
conformal-limit problem remains open.

## 1. A uniform full characteristic-source sector

The exact minus-cluster color factors distinguish the real and imaginary
parts of a magnetic source. The loss in [RSE] is paid by the real part.
A purely imaginary source has no cluster partition growth. Consequently
the enhanced response is uniformly bounded, with linear dependence on
every frequency, for the **complete original characteristic source**.

Retain the original critical free nearest-neighbor Ising state, M0, and
the local reflection-odd record \(O\) of [CR]. Its spin-flip parity is
unrestricted; the actual vector record \(\mathcal A_j\) is included.
Fix real Schwartz profiles \(f_1,\ldots,f_m\), real even-source profiles
\(h_1,\ldots,h_k\), \(g\in\mathcal S\), and outer masks
\(|\eta_{R,u}|\le1\). The masks are independent of the differentiated
source variables. Write
\[
 A_{R,u}(w)=\sum_{a=1}^m w_a A_{R,u}(f_a),\qquad
 P_{R,u}(z)=\sum_{b=1}^k z_b E_{R,u}(h_b),
\]
where \(A(f)=(\Phi_R(f)-\Phi_R(f)\circ\theta_u)/2\) and
\(E(h)=(\Phi_R(h)+\Phi_R(h)\circ\theta_u)/2\). Define
\[
 \mathscr T_R^\eta(w,z)
 =Rb_R\sum_u\eta_{R,u}g(u/R)
       \mu[O_u e^{P_{R,u}(z)+A_{R,u}(w)}],
 \qquad
 q=\|w\|_1,\quad r=\|\operatorname{Re}w\|_1,\quad
 \rho=\|\operatorname{Re}z\|_1.
 \tag{RSG1}
\]
Reflection gives \(\mathscr T_R^\eta(0,z)=0\) and makes this functional
odd in the complete odd parameter \(w\mapsto-w\), with \(z\) fixed.

In particular, the full original source satisfies
\[
 \boxed{
 \left|Rb_R\sum_u\eta_{R,u}g(u/R)
       \mu\!\left[O_u
          e^{\,i\sum_{a=1}^m t_a\Phi_R(f_a)}\right]\right|
 \le \sum_{a=1}^m C_a |t_a|,
 \qquad t\in\mathbb R^m,\quad R\ge2 .
 }
 \tag{RSG2}
\]
The constants are independent of every frequency and of \(R,\eta\).
They use the fixed local Walsh budget, the M0 bound, and exactly the
Schwartz/test and outer-smearing seminorm budgets in DP20--DP24.
One may retain a separate constant \(C_a\) for each profile, rather
than replacing the right side by a common constant times \(\|t\|_1\).
The reflection-even part of this full source is imaginary and has
modulus one before the agreement/plane signs are integrated. There
is **no Gaussian exponential in \(t\)** in RSG2.

The accompanying note [CT] develops the bounded-gradient cylinder
and finite vector-measure consequences of the root-color flip.
The proof here concerns the complex-source geometry, its derivative
scope, a sharper slab deletion, and the remaining rooted energy
condition.

## 2. The exact complex tube and its derivative cost

There are constants \(C,V_A,V_E,c_*>0\), depending only on the fixed
records and test families, such that for every real \(p\ge1\),
\[
 \boxed{
 |\mathscr T_R^\eta(w,z)|
 \le Cq\exp\!\left\{
       \frac{V_E}{2}\rho^2+
       \frac{\ell_R}{p}+
       \frac{pV_A}{2}r^2\right\},
 \qquad
 \ell_R=\log(c_*R^4/\chi(R))\ge1 .
 }
 \tag{RSG3}
\]
All imaginary components of \(z\) disappear from this bound.
Optimizing the last two terms, or using the same everywhere-valid
choice as in RSE3, gives
\[
 \boxed{
 |\mathscr T_R^\eta(w,z)|
 \le Cq\exp\!\left\{
     \frac{V_E}{2}\rho^2+
     r\sqrt{2V_A\ell_R}+\frac{V_A}{2}r^2\right\}.
 }
 \tag{RSG4}
\]
When \(r=0\), RSG3 holds for every \(p\), so sending \(p\) to infinity
gives the exact \(Cq e^{V_E\rho^2/2}\) bound. This also follows directly
without Hölder. There is no division by a source amplitude.

Since \(cR^{4/3}\le\chi(R)\le CR^2\), one has
\(\ell_R\asymp1+\log R\). Thus, for each fixed \(c,K<\infty\),
\[
 \boxed{
 r\sqrt{\ell_R}\le c,\quad \rho\le K
 \quad\Longrightarrow\quad
 |\mathscr T_R^\eta(w,z)|\le C_{c,K}\|w\|_1 .
 }
 \tag{RSG5}
\]
This is a uniform tube of real width \(O((\log R)^{-1/2})\) around
the entire imaginary odd-source space. The imaginary frequencies
need not stay in a compact set; the displayed bound remains linear
in their size. The unrestricted fixed-real-source bound remains
the subpolynomial one in RSE.

The tube does not justify an \(O(1)\) estimate for all odd-source
derivatives. Its honest derivative consequence is as follows. Let
\(\alpha,\beta\) be fixed multi-indices, \(n=|\alpha|\ge1\). On any
set \(\rho\le K\), uniformly in \(t\in\mathbb R^m\), including
arbitrarily large imaginary components of \(z\),
\[
 \boxed{
 |\partial_w^\alpha\partial_z^\beta
       \mathscr T_R^\eta(it,z)|
 \le C_{\alpha,\beta,K}
       \left\{\|t\|_1\,\ell_R^{\,n/2}
                     +\ell_R^{\,(n-1)/2}\right\}.
 }
 \tag{RSG6}
\]
For \(n=0\), the bound is \(C_{\beta,K}\|t\|_1\), without a
logarithmic loss. Apply Cauchy in the odd variables with common
radius \(1/(m\sqrt{\ell_R})\), and in the even variables with a
fixed radius. On that polydisc \(q\le\|t\|_1+\ell_R^{-1/2}\);
RSG5 proves RSG6, with the multi-index factorial absorbed into
the fixed constant.

At \(w=0\), even total odd-source degree vanishes by reflection.
Degree \(2j+1\) in RSG6 costs \(O(\ell_R^j)\), consistent with
CR3. At a nonzero imaginary frequency, fixed odd-source derivatives
now have polynomial logarithmic bounds, improving the previous
subpolynomial derivative envelope. They are not asserted uniformly
bounded. For the complete original source, set the even and odd
parameters equal after forming the joint analytic function.
The same Cauchy argument then bounds every fixed complete-source
derivative on the imaginary frequency space. It does not remove
the logarithmic factor attached to its odd-source directions.

### Exact color factors

All statements are first made in finite reflection-symmetric free
boxes, with finite source supports and center sums. Use the original
disagreement set \(D\), minus-FK graph \(\omega\), and independent
symmetric colors \(\varepsilon_C\). Conditional on \(D,\omega\) and
the agreement/plane signs, write
\[
 O=\sum_{S:\,|S|\ {\rm odd}} c_S\,\varepsilon_S,
 \qquad \sum_S|c_S|\le L_O.
\]
Every nonempty \(S\) meets the fixed reflected support of \(O\).
For the real profile coefficients \(c_{a,y}\) of \(A(f_a)\), put
\[
 b_C(w)=\sum_a w_a\sum_{y\in C}c_{a,y}.
\]
The exact factorization is
\[
 \mathbb E_\varepsilon[
       \varepsilon_S e^{\sum_C b_C(w)\varepsilon_C}]
 =\prod_{C\in S}\sinh b_C(w)
       \prod_{C\notin S}\cosh b_C(w).
 \tag{RSG7}
\]
Introduce the two positive site envelopes
\[
 a_y^{\,r}=\sum_a|\operatorname{Re}w_a|\,|c_{a,y}|,\qquad
 a_y^{\,q}=\sum_a|w_a|\,|c_{a,y}|,
\]
and their cluster sums \(a_C^r,a_C^q\). For every complex \(b\),
\[
 |\cosh b|,\ |\sinh b|\le\cosh(\operatorname{Re}b),
 \qquad
 |\sinh b|
 \le |b|\cosh(\operatorname{Re}b).
 \tag{RSG8}
\]
The first inequalities follow by squaring their real and imaginary
parts; the second also follows from
\(\sinh b=b\int_0^1\cosh(sb)\,ds\).
In RSG7 select one cluster in \(S\) meeting the local support.
Apply the second inequality only there, and the first ones
everywhere else. With
\[
 W_q=\sum_{x\in W_+}a^q_{C_x},\qquad
 Z_r=\prod_C\cosh(a_C^r)
\]
this proves
\[
 \left|\mathbb E_\varepsilon[
                  Oe^{A(w)}]\right|
 \le L_O W_q Z_r .
 \tag{RSG9}
\]
The terms outside \(D\) contribute zero. For \(w=it\), \(Z_r=1\);
the imaginary even source also has modulus one. Averaging RSG9
and applying the individual DP20--DP24 profile budgets proves
RSG2 directly.

For general complex \(z\), only \(\operatorname{Re}P(z)\) enters
the absolute value. Replace its real coefficients by positive
ones after the agreement-sign expectation, exactly as in CR6.
Both \(W_q\) and \(Z_r\) increase when disagreement vertices or
open edges are added, so CR6 applies to their product. The
complete even factor costs at most \(e^{V_E\rho^2/2}\).

Conditional Jensen and the original positive-spin source envelope
give, for every real \(p\ge1\),
\[
 \mathbb E Z_r^p\le e^{p^2V_A r^2/2},\qquad
 0\le W_q\le q\,\overline M_R,\qquad
 \mathbb EW_q\le q\,\overline B_R,
 \quad
 \frac{\overline M_R}{\overline B_R}\le e^{\ell_R}.
 \tag{RSG10}
\]
Here one can take
\(\overline M_R=C_Mb_RR^3\) and
\(\overline B_R=C_Bb_R\chi(R)/R\) in the mixed-center probability
space from CR18. Constants may be enlarged for the finite profile
family. The first inequality uses the positive physical envelope
of \(a^r\), whose variance is at most \(V_A r^2\). The envelopes
\(a^q\) and \(a^r\) need not be proportional; Hölder does not
require that they be the same profile. Applying RSE12 with these
budgets proves RSG3, since the enhanced outer normalization times
\(\overline B_R\) is paid by M0.

## 3. A square-root logarithmic full odd-source slab error

For clarity write one real odd profile \(f\), odd parameter \(s\),
and retain the arbitrary complete even source \(P(z)\). For
\(1\le L\le R\), let
\[
 A=A^{\rm out}+A^{\rm in},\qquad
 A^{\rm in}
 =b_R\sum_{0<y_j-u_j\le L}
      [f(y/R)-f(\theta_u y/R)]m_{u,y},
\]
and let \(\Delta_{R,L}^\eta(s,z)\) be the enhanced difference
between \(e^{P(z)+sA}\) and \(e^{P(z)+sA^{\rm out}}\).
\[
 \Delta_{R,L}^\eta(s,z)
 =Rb_R\sum_u\eta_{R,u}g(u/R)
   \mu[O_u e^{P_{R,u}(z)}
          (e^{sA_{R,u}}-e^{sA^{\rm out}_{R,u}})].
 \tag{RSG11}
\]
No reflection-even source term is deleted.

For every real \(t\), with constants independent of the frequency,
\[
 \boxed{
 |\Delta_{R,L}^\eta(it,z)|
 \le C e^{V_E\rho^2/2}\frac{L^2}{\chi(R)}
          \bigl\{|t|+|t|^2\sqrt{\ell_R}\bigr\}.
 }
 \tag{RSG12}
\]
When the complete source is imaginary, including its even part,
the exponential factor is one. This improves RSE15's extra
\(\exp(C\sqrt{\log R})\) loss on the imaginary sector.

### One root flip preserves the color \(L^2\) estimate

Use the full positive envelope \(a_y\) and slab envelope
\(d_y=a_y\mathbf1_{\{0<y_j-u_j\le L\}}\), and write
\[
 W=\sum_{x\in W_+}a_{C_x},\qquad
 W_{\rm in}=\sum_{x\in W_+}d_{C_x},\qquad
 V_{\rm in}=\sum_Cd_C^2 .
\]
For the interpolated real source \(A_\tau=A^{\rm out}+\tau A^{\rm in}\),
\(0\le\tau\le1\), select a local cluster \(C_0\) in an odd Walsh
set \(S\). Write its signed coefficients as \(\alpha_0\) in
\(A_\tau\) and \(\delta_0\) in \(B=A^{\rm in}\), and remove its
color from \(Y_{\rm rest},B_{\rm rest}\). The exact integral over
that one color is
\[
 \mathbb E_{\varepsilon_{C_0}}
   [\,\varepsilon_{C_0}B e^{itA_\tau}\,]
 = e^{itY_{\rm rest}}
       [\,\delta_0\cos(t\alpha_0)
                   +iB_{\rm rest}\sin(t\alpha_0)\,].
 \tag{RSG13}
\]
The remaining Walsh factor has modulus one. Moreover
\(|\delta_0|\le d_{C_0}\), \(|\alpha_0|\le a_{C_0}\), and
\(\mathbb E_\varepsilon|B_{\rm rest}|
 \le(\mathbb E_\varepsilon B_{\rm rest}^2)^{1/2}
 \le\sqrt{V_{\rm in}}\). Summing the Walsh coefficients gives
\[
 |\mathbb E_\varepsilon[O B e^{itA_\tau}]|
 \le L_O\{W_{\rm in}+|t|W\sqrt{V_{\rm in}}\}.
\]
This keeps the color average of the slab source before taking
absolute values. Bounding it instead by a global absolute
cluster-source sum would lose the useful variance scale.

Here is the required rooted square-root moment, with every
probability measure unchanged. Let \(v_{\rm in}\) be the variance
of the original positive physical slab source, as in RSE21.
The original positive-spin moments give
\(\|\sqrt{V_{\rm in}}\|_p\le C\sqrt{p\,v_{\rm in}}\) for all
real \(p\ge1\). If
\(0\le W\le\overline M\), \(\mathbb EW\le\overline B\) and
\(\overline M/\overline B\le e^\ell\), \(\ell\ge1\), then
\[
 \boxed{
 \begin{split}
 \mathbb E[W\sqrt{V_{\rm in}}]
   &\le C\overline B\,e^{\ell/p}\sqrt{p\,v_{\rm in}},
       &&p\ge1,\\
 \mathbb E[W\sqrt{V_{\rm in}}]
   &\le C\overline B\sqrt{\ell\,v_{\rm in}},
       &&p=2\ell .
 \end{split}
 }
 \tag{RSG14}
\]
Indeed the Hölder inequality RSE12 applies to
\(Z=\sqrt{V_{\rm in}}\). Integer moments follow from
\(\mathbb EV_{\rm in}^k\le(2k-1)!!v_{\rm in}^k\);
increase to the next even integer to cover all \(p\).
For \(p=1\), use \(W\le\overline M\). These are upper budgets,
not an assumed lower bound for the actual \(\mathbb EW\).
The result applies directly to the mixed-center construction.

The unchanged geometric estimates RSE20--RSE23 are
\[
 \mathbb EW_{\rm in}\le Cb_RL^2/R,\qquad
 0\le W_{\rm in}\le Cb_RL^2R,\qquad
 v_{\rm in}\le Cb_R^2L^4R,\qquad
 \sqrt{v_{\rm in}}\le C L^2/\chi(R).
 \tag{RSG15}
\]
The last displayed inequality uses M0 and \(\chi(R)\le CR^2\).
For \(W\), use the full derivative-scale mixed-center mean
\(\overline B_R\). Both \(W_{\rm in}\) and \(W\sqrt{V_{\rm in}}\)
are increasing graph functionals, so CR6 retains the complete
complex even source. Finally integrate
\(e^{itA}-e^{itA^{\rm out}}
 =it\int_0^1B e^{itA_\tau}\,d\tau\).
RSG13--RSG15 prove RSG12. The direct root/slab term and the
response of the other source factors are both retained.

### The same error holds in the shrinking complex tube

For each fixed \(c<\infty\), the stronger uniform form is
\[
 \boxed{
 |\operatorname{Re}s|\sqrt{\ell_R}\le c
 \ \Longrightarrow\quad
 |\Delta_{R,L}^\eta(s,z)|
 \le C_c e^{V_E\rho^2/2}\frac{L^2}{\chi(R)}
        \bigl\{|s|+|s|^2\sqrt{\ell_R}\bigr\}.
 }
 \tag{RSG16}
\]
The imaginary part of \(s\) is again unrestricted.

For completeness, put \(x=|\operatorname{Re}s|\),
\(V=\sum_Ca_C^2\), \(V_{\rm cross}=\sum_Cd_Ca_C\), and
\(Z_x=\prod_C\cosh(xa_C)\). Under the independent color law
tilted by a real source of absolute cluster coefficients at most
\(xa_C\), the mean of \(B_{\rm rest}\) has absolute value at most
\(xV_{\rm cross}\), and its variance is at most \(V_{\rm in}\).
The complex version of the one-color identity RSG13, together
with RSG8, therefore gives
\[
 |\mathbb E_\varepsilon[O B e^{sA_\tau}]|
 \le L_O\{W_{\rm in}
        +|s|W(\sqrt{V_{\rm in}}+xV_{\rm cross})\}Z_x.
\]
For signed real coefficients, first take their positive envelopes;
the normalized independent-color mean and variance estimates just
stated still hold before that domination. All resulting graph
functionals are increasing.

Apply Hölder with \(p=2\ell_R\). RSE11 and the physical moment
budgets give
\[
 \|\sqrt{V_{\rm in}}Z_x\|_p
   \le C\sqrt{p\,v_{\rm in}}\,e^{p x^2V_A},\qquad
 \|V_{\rm cross}Z_x\|_p
   \le Cp\sqrt{v_{\rm in}V_A}\,e^{p x^2V_A}.
\]
The condition \(x\sqrt{\ell_R}\le c\) bounds the exponential
and makes \(xp=O_c(\sqrt{\ell_R})\).
The root/slab mass ratio is \(O(R^2)\), whose logarithm is
\(O(\ell_R)\), so the same \(p\) also bounds
\(\mathbb E(W_{\rm in}Z_x)\) by a constant times its upper
mean budget. CR6 and the enhanced normalization finish RSG16.

Consequently, for each fixed derivative order \(n\ge0\), fixed
even multi-index \(\beta\), bounded imaginary frequency interval
\(|t|\le T\), and bounded real parts of \(z\),
\[
 \boxed{
 |\partial_s^n\partial_z^\beta
      \Delta_{R,L}^\eta(it,z)|
 \le C_{n,\beta,T,K}\frac{L^2}{\chi(R)}
                         \ell_R^{(n+1)/2}.
 }
 \tag{RSG17}
\]
Use a Cauchy radius of order \(\ell_R^{-1/2}\) in \(s\), and a
fixed radius in \(z\). At \(s=0\), the sharper bound for \(n\ge1\)
is \(C(L^2/\chi(R))\ell_R^{(n-1)/2}\); even \(n\) vanish.
The value at zero is exactly zero. Fixed even-source derivatives
alone retain RSG12 without an additional logarithmic factor.

For values on fixed imaginary compacts, the improved sufficient
slab window is
\[
 L=o\!\left(\sqrt{\chi(R)}\,\ell_R^{-1/4}\right).
 \quad\text{In particular}\quad
 L=\left\lfloor\frac{R^{2/3}}{(\log R)^a}\right\rfloor,
 \qquad a>1/4,
 \tag{RSG18}
\]
has vanishing error. If odd-source derivatives through a specified
order \(n\) are also required, RSG17 is paid by
\(L=o(\sqrt{\chi(R)}\,\ell_R^{-(n+1)/4})\), or by the displayed
polynomial/logarithmic choice with \(a>(n+1)/4\).
The value-only threshold \(a>1/4\) is not a simultaneous
all-orders claim. Every fixed polynomial slab \(L=R^\alpha\),
\(\alpha<2/3\), continues to work for each fixed derivative order.

The scalar presentation extends to finitely many real odd profiles:
use the sum of their positive envelopes and the finite-dimensional
Cauchy tube. For a purely imaginary frequency vector, the value
bound has a linear term in its norm and a quadratic term times
\(\sqrt{\ell_R}\), with constants depending on the fixed family.

## 4. The positive real source enhances the rooted graph law

The imaginary-source theorem gives no control on a nonzero fixed
real part. There is a further exact description of the remaining
real-source obstruction. In this section fix **one** finite folded
experiment and reflection center. Arbitrary mixtures over different
centers are not asserted associated.

Let \(a_y\ge0\) have finite support, set
\(a_C=\sum_{y\in C}a_y\), \(Y=\sum_Ca_C\varepsilon_C\), and take
the same increasing rooted weight \(W=\sum_{x\in W_+}a_{C_x}\).
For \(t\ge0\), define the graph laws
\[
 d\mathbb G_t
   =\frac{Z_\omega(t)}{\mathbb EZ_\omega(t)}\,d\mathbb G_0,
 \qquad
 d\mathbb G_t^W
   =\frac{W}{\mathbb E_{\mathbb G_t}W}\,d\mathbb G_t,
 \qquad
 Z_\omega(t)=\prod_C\cosh(ta_C).
 \tag{RSG19}
\]
The rooted law is used only when \(\mathbb EW>0\).

The law \(\mathbb G_t\) is associated for the order adding
disagreement vertices and open internal edges. To see this, its
disagreement-set marginal is proportional to
\[
 Z_-(D;t a)\,Z_+(S_D;0).
\]
Both factors are log-supermodular functions of \(D\), by FS6
with nonnegative fields and complementation. Thus the marginal
satisfies the FKG lattice condition.

Conditional on \(D\), its internal graph is the usual minus-Ising
FK graph with nonnegative fields \(ta_y\). Construct it by adding
one wired positive ghost and ferromagnetic edges of strengths
\(ta_y\) to that ghost, then forgetting the ghost edges. This
conditional graph law is associated. It is also stochastically
increasing when \(D\) is enlarged, with the old fields retained:
the enlarged positive-coupling ghost graph dominates the old
one under the standard FK domain comparison used in CR5.
For increasing graph functions \(F,G\), conditional association
and the increasing conditional expectations give
\[
 \operatorname{Cov}_{\mathbb G_t}(F,G)
 =\mathbb E[\operatorname{Cov}(F,G\mid D)]
   +\operatorname{Cov}(\mathbb E[F\mid D],
                       \mathbb E[G\mid D])\ge0.
 \tag{RSG20}
\]
This proves the assertion without attributing an FKG property
to an arbitrary center mixture or to an unspecified rooted law.

The graph conditional mean and conditional variance of \(Y\)
under the real color tilt are
\[
 U_t(\omega)=\sum_Ca_C\tanh(ta_C),\qquad
 S_t(\omega)=\sum_Ca_C^2\operatorname{sech}^2(ta_C).
 \tag{RSG21}
\]
The function \(U_t\) is increasing on the graph order: for
\(a,b\ge0\),
\[
 (a+b)\tanh(t(a+b))
       \ge a\tanh(ta)+b\tanh(tb).
\]
Consequently RSG20 applied to \(W,U_t\) gives the exact monotonic
root response
\[
 \boxed{
 \begin{split}
 \frac{d}{dt}\log
    \frac{\mathbb E_{\mathbb G_t}W}{\mathbb EW}
 &=\frac{\operatorname{Cov}_{\mathbb G_t}(W,U_t)}
          {\mathbb E_{\mathbb G_t}W}
   =\mathbb E_{\mathbb G_t^W}U_t-\mathbb E_{\mathbb G_t}U_t
   \ge0,\\
 \log\frac{\mathcal Z^W(t)}{\mathcal Z(t)}
 &=\int_0^t
     \frac{\operatorname{Cov}_{\mathbb G_s}(W,U_s)}
          {\mathbb E_{\mathbb G_s}W}\,ds ,
 \end{split}
 }
 \tag{RSG22}
\]
where \(\mathcal Z^W,\mathcal Z\) are RSE24's finite partition
ratios. In particular the root bias ratio is at least one.
A positive odd source enhances this rooted graph response;
a general suppression assertion has the wrong direction.

A uniform bound for the nonnegative integral in RSG22, over the
relevant finite experiments and centers, would prove the
fixed-amplitude rooted partition criterion, because
\(\mathcal Z(t)\le e^{t^2V_A/2}\).
The stronger uniform-in-center condition can then be integrated
using the derivative-scale center budgets. It is not established
here. The existing subpolynomial estimate requires no such
pointwise condition.

Finally, the total-variance identity decomposes the variance
excess in RSE25 exactly:
\[
 \begin{split}
 \operatorname{Var}_{\mathbb P_t^W}Y
       -\operatorname{Var}_{\mathbb P_t}Y
 ={}&
   \mathbb E_{\mathbb G_t^W}S_t-\mathbb E_{\mathbb G_t}S_t\\
 &+\operatorname{Var}_{\mathbb G_t^W}U_t
       -\operatorname{Var}_{\mathbb G_t}U_t .
 \end{split}
 \tag{RSG23}
\]
Here \(\mathbb P_t,\mathbb P_t^W\) are the actual colored graph
laws in RSE25. Given the graph, their colors have the same
independent biased law; only their graph distribution differs.
At zero source \(U_0=0\), \(S_0=V\), recovering the rooted
source-energy bias \(\mathbb E_WV-\mathbb EV\). At nonzero
source the fluctuation of \(U_t\) across graphs is an additional
term. The pointwise color variance \(S_t\) decreases with \(t\)
on each graph, but that fact does not control the graph
fluctuation term or the changes of graph law. Nor is \(S_t\)
being claimed increasing in graph order.

Thus RSG22 supplies a nonnegative first-derivative graph
covariance condition, while RSG23 explains why conditional
color variance suppression is insufficient. Neither identity
proves that the original critical rooted response diverges.
Neither is an \(O(1)\) real-source theorem.

## 5. Limits, scope, and the remaining task

All color identities, graph tilts, and FKG arguments above are
finite-volume statements in the original folding. For the
response estimates, first keep source and center lists finite
and pass through free-volume limits using the local two-point
kernels that give the rooted means. The positive physical-source
moments supply uniform exponential and polynomial bounds.
Then remove the source and outer-center cutoffs through the
original Schwartz envelopes, as in CR and RSE. No nonlocal
connectivity event is inferred from local weak convergence.
RSG19--RSG23 are finite-experiment identities and conditions;
no new infinite-volume rooted law has been introduced.

The new uniform sector contains all complete imaginary magnetic
sources, all frequencies, and all fixed even-source derivatives.
The complex tube quantifies what is paid for derivatives in the
odd directions. Full odd-source slabs have a smaller, explicitly
square-root logarithmic loss, and a nearly \(R^{2/3}\) value
window. The complete reflection-even source remains in every
statement.

The root-color mechanism also leads to the bounded-gradient
cylinder result in [CT]. Neither that theorem nor the present
imaginary-source estimate gives a fixed-real-source \(O(1)\)
bound merely by analytic continuation: the available uniformly
bounded tube shrinks. Rooted graph-energy control in RSG22,
a valid signed cancellation, or another mechanism is still
needed for that strengthening. Descendant matching, the signed
tensor/core Ward relation, and the original non-Gaussian
conformal-limit proposition remain open.

## Inputs and provenance

- [DP], DP14 and DP20--DP24: finite local-root comparison and
  derivative-scale reflected test smearing, retained before
  taking profile absolute values.
- [FS], FS5--FS18: exact folded laws, induced-vertex partition
  log-supermodularity, and treatment of complete complex
  reflection-even sources.
- [CR], CR5--CR6 and CR18: increasing minus-graph suppression,
  finite-volume order, and the mixed-center upper budgets.
- [RSE], RSE10--RSE13 and RSE20--RSE25: exact partition moments,
  physical slab variance, and the finite rooted partition
  interface. RSG7--RSG9 distinguish real from imaginary source
  coefficients; RSG13--RSG14 retain the color square-root
  moment; RSG19--RSG23 give the additional graph response
  structure.
- M0 and the original physical-spin Gaussian moment envelope
  are used in their existing scope. No inequality for an
  annealed disagreement covariance, new rate of current
  convergence, or parallel-unit theorem is assumed.

[DP]: rooted-dipole-response.md
[FS]: folded-source-hierarchy.md
[CR]: cubic-reflected-source.md
[RSE]: root-conditioned-source-energy.md
[CT]: cylinder-response-transport.md

