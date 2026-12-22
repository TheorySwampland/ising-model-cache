# Ordinary concentration under the actual connected-root bias

Date: 2026-10-29, UTC. Eleventh exploration batch.
Starting main: 1561a78047895d1c7b1fb505cf9f956014ef1dc8.
Preceding own-unit publication: 83b55f92.
Status: new author derivations with the inherited inputs stated
below; not independently reviewed or formally certified.
No literature novelty claim is made.

## 1. Result: a smaller selection cost and a paid bulk contribution

The annular certificate [AM] retains the connection-biased endpoint
law. The new multisource theorem [QMC] proves ordinary bulk
concentration, while [SC] identifies the complete scalar defect
with a zero-mode projection. Neither result by itself permits
replacing a cluster average by an ordinary spatial average.

This note proves a quantitative operation between those interfaces.

1. After summing the second endpoint, the actual sampled-root
   density has all fixed moments with amplification scale
   \(\mathfrak a_R=\|w_R\|_1/\sqrt{V_R}\), rather than its square.
   Its relative entropy is at most \(\log\mathfrak a_R+O_g(1)\).
   The environment marginal without the sampled root has
   uniformly bounded density moments and entropy.
2. Fixed ordinary local current/amplitude/FK windows have pair
   total-variation decay of every power below two. This follows
   from a two-window coupling integral and the already available
   count-law extraction lemma, with no exterior one-arm rate.
3. Combining those results proves concentration of ambient box
   averages of every complete quasilocal mark under the actual
   connected-root bias. A box radius \(L_R=R^b\), with
   \(5/12<b<1\), suffices. The complete mark's ambient contribution
   therefore has vanishing scalar variance even under that bias.
4. The degree/intensity Ward mark gives an actual obstruction to
   replacing the remaining cluster average by that ambient
   average: its cluster mean tends to zero, while its ordinary
   mean is strictly negative. Their difference tends to an
   explicitly identified nonzero constant.

The concentration theorem is for ambient averages centered at the
sampled connected root. It does not prove concentration of the
complete mark averaged only over its FK cluster. An ordinary
\(L^p\) version of SC's Poisson--Ward bound, with the exact
selection cost retained, is also obtained below.

### Model and adopted inputs

Fix sufficiently large finite \(g\), set \(v=(8g)^{-1}\), and use
the actual critical nearest-neighbor quartic/FK law in dimension
three. Write \(\mathbb P\) for its bond marginal. Conditional
cluster colors are independent fair signs, with
\(\phi_x=r_xs_x\). The sign law is the quartic model's own sign
marginal, not an ordinary Ising replacement.

For a positive summable source \(w=w_R\), put
\[
 S_w=\sum_xw_xs_x,\quad X_w=\sum_xw_x\phi_x,\quad
 V_R=ES_w^2,\quad W_R=\sum_xw_x,\quad
 \mathfrak a_R=W_R/\sqrt{V_R}.
 \tag{CMC1}
\]
The Gaussian of GS1 and product-sech source of GS39 both satisfy
\[
 W_R\asymp R^3,\qquad \|w_R\|_2^2\asymp R^3,\qquad
 \chi_R:=V_R/\|w_R\|_2^2\ge c_gR^{4/3}.
 \tag{CMC2}
\]
Thus \(1\le\mathfrak a_R\le C_gR^{5/6}\).
The lower bound one follows from \(V_R\le W_R^2\).
The applications to Ward projections below use the product-sech
source. The density and ambient concentration estimates themselves
also hold for the Gaussian.

GS4--GS9 supplies the actual conditional-amplitude comparison and
the positive-source moment envelope. In the form used here,
\[
 \|S_w\|_p\le C_g\sqrt p\,\sqrt{V_R}\quad(p\ge2),\qquad
 \frac{ES_w^4}{V_R^2}\le K_g<\infty ,
 \tag{CMC3}
\]
uniformly over nonnegative summable sources. Indeed conditional
color moments of the radial mean field dominate those of
\(m_0S_w\); conditional Jensen and the physical Wick bound then
give the displayed sign moments. No GHS inequality for a
generated sign interaction is assumed.

For local law comparisons, QSI8 supplies GKS and the physical
four-point covariance upper bound with arbitrary decreased
nonnegative pair couplings. QSI11--QSI17 supplies probability
generating function extraction using exponential count moments.
QMC6--QMC8 supplies those moments and the actual local
current/amplitude/FK kernels. The physical infrared bound is
\(G(x,y)\le C_g/(1+|x-y|_\infty)\).

The complete mark \(q\), its exponentially local cylinder
approximants, and its physical replacement are inherited from
CC/CM/GS:
\[
 q_x=z_{g,\beta}+q_x^\circ,\qquad
 \|q^\circ\|_\infty+
       \sum_e e^{\kappa\,{\rm dist}(0,e)}\delta_eq^\circ
                  \le C_gv^2,
\]
\[
 \frac{\|X_w-\sum_xw_xs_xq_x\|_2}{\sqrt{V_R}}
                  \le\epsilon_R\longrightarrow0.
 \tag{CMC4}
\]
The entire corrected mark remains present at fixed \(g\).

## 2. Summing the second endpoint reduces the amplification cost

For each finite FK cluster \(C\), let \(M_C=\sum_{x\in C}w_x\).
The actual cluster and sampled-root laws are
\[
 \mathbb Q_R(d\omega,C)
       =\frac{M_C^2}{V_R}\mathbb P(d\omega),\qquad
 \mathbb P_R(d\omega,C,x)
       =\mathbb Q_R(d\omega,C)
                         \frac{w_x}{M_C}\mathbf1_{\{x\in C\}}.
 \tag{CMC5}
\]
These are exactly CM23 and SC5--SC6. Equivalently, first use
the actual connected pair density
\[
 \frac{w_xw_y}{V_R}\mathbf1_{\{x\leftrightarrow y\}}
                                      \mathbb P(d\omega)
 \tag{CMC6}
\]
and then forget \(y\). This is the sign connection bias. The
physical current-source bias would also contain \(r_xr_y\);
that different law is not used here.

Introduce a reference with an independent root,
\[
 \mathbb B_R(d\omega,x)=\mathbb P(d\omega)\frac{w_x}{W_R}.
 \]
Since \(C=C_\omega(x)\) is determined by the root and bonds,
the density of the actual root law relative to \(\mathbb B_R\)
is exactly
\[
 D_R(\omega,x)=\frac{W_RM_{C_\omega(x)}}{V_R}.
 \tag{CMC7}
\]
The environment marginal of \(\mathbb Q_R\) has density
\[
 Z_R(\omega)=\frac{\sum_CM_C^2}{V_R}
            =\frac{E[S_w^2\mid\omega]}{V_R}
 \tag{CMC8}
\]
relative to \(\mathbb P\). Both densities have expectation one.

For every \(p\ge1\), direct summation over the root gives
\[
 E_{\mathbb B_R}D_R^p
   =W_R^{p-1}V_R^{-p}\,E\sum_CM_C^{p+1}.
 \tag{CMC9}
\]
At a fixed bond record,
\[
 \sum_CM_C^{p+1}
   \le\left(\sum_CM_C^2\right)^{(p+1)/2}
   \le E[|S_w|^{p+1}\mid\omega].
 \]
The second inequality is monotonicity of conditional \(L^p\)
norms. All sums can first be truncated; the total source mass
is finite. Applying CMC3 proves
\[
 E_{\mathbb B_R}D_R^p
   \le [C_g\sqrt{p+1}]^{p+1}\mathfrak a_R^{p-1},
 \qquad
 \|D_R\|_{L^p(\mathbb B_R)}
   \le C_g\sqrt p\,\mathfrak a_R^{\,1-1/p}\quad(p\ge2).
 \tag{CMC10}
\]
For a useful sharper second-moment constant, Cauchy--Schwarz
on the counting measure of clusters and then in expectation gives
\[
 E\sum_CM_C^3
 \le \sqrt{E\sum_CM_C^2\ E\sum_CM_C^4}
 \le \sqrt{K_g}\,V_R^{3/2}.
 \]
Consequently
\[
 \boxed{\quad
 E_{\mathbb B_R}D_R^2\le\sqrt{K_g}\,\mathfrak a_R,\qquad
 E_{\mathbb P}Z_R^p\le(C_gp)^p\quad(p\ge1).
 \quad}
 \tag{CMC11}
\]
The second assertion follows from conditional Jensen in CMC8
and CMC3. In particular \(E Z_R^2\le K_g\).

The entropy consequences are literal:
\[
 \boxed{\quad
 D_{\rm KL}(\mathbb P_R\Vert\mathbb B_R)
       \le\log\mathfrak a_R+\tfrac12\log K_g,\qquad
 D_{\rm KL}(Z_R\mathbb P\Vert\mathbb P)\le\log K_g .
 \quad}
 \tag{CMC12}
\]
For a density \(D\), Jensen under \(D\,d\mu\) gives
\(E_\mu D\log D\le\log E_\mu D^2\).
The pair law before forgetting \(y\), relative to ordinary bonds
and two independent roots of law \(w/W_R\), is conditioning on
connection of probability \(V_R/W_R^2=\mathfrak a_R^{-2}\).
Its entropy is exactly \(2\log\mathfrak a_R\).
CMC12 pays a strictly smaller upper bound after the second root
has actually been summed. It does not apply to an arbitrary
observable retaining both sampled endpoints.

For example, every ordinary uniformly bounded environment
observable that converges in probability to a constant also
converges in \(L^2\) under the unrooted biased environment law:
use \(E Z_R^2\le K_g\), boundedness and Cauchy--Schwarz.
An observable evaluated at the sampled root has the additional
cost in CMC10, even if it is local.

## 3. A quantitative ordinary comparison for two fixed local windows

This section improves the input available for ordinary ambient
averages. It concerns two fixed windows; it is not the complete
exterior comparison of QMC24.

Take disjoint finite edge sets \(F_1,F_2\), with a bounded number
of edges and mutual distance \(d\). Work first in a finite free
graph. For \(t_e,s_e\in[0,1]\), define
\[
 P_{12}(t,s)=E^0
       \prod_{e\in F_1}t_e^{n_e}\prod_{e\in F_2}s_e^{n_e},
 \quad
 P_1(t)=E^0\prod_{e\in F_1}t_e^{n_e},
 \quad
 P_2(s)=E^0\prod_{e\in F_2}s_e^{n_e}.
 \tag{CMC13}
\]
Let \(\lambda_e=J_e(1-t_e)\) on \(F_1\) and
\(\mu_e=J_e(1-s_e)\) on \(F_2\). The source-free current
partition function equals the physical partition function.
Hence, with \(Z(J)\) denoting that partition function,
\[
 \Gamma=\log\frac{P_{12}(t,s)}{P_1(t)P_2(s)}
 =\log Z(J-\lambda-\mu)-\log Z(J-\lambda)
                 -\log Z(J-\mu)+\log Z(J).
 \tag{CMC14}
\]
Two differentiations, followed by integration on \([0,1]^2\),
give the exact formula
\[
 \Gamma=\int_0^1\!\int_0^1
   \sum_{\substack{e=\{a,b\}\in F_1\\f=\{c,d\}\in F_2}}
       \lambda_e\mu_f
       \operatorname{Cov}_{J-u\lambda-v\mu}
                    (\phi_a\phi_b,\phi_c\phi_d)\,du\,dv.
 \tag{CMC15}
\]
All interpolated couplings remain nonnegative and at most the
original critical couplings. GKS and QSI8 therefore give
\[
 0\le\Gamma
 \le\sum_{e,f}\lambda_e\mu_f
       [G(a,c)G(b,d)+G(a,d)G(b,c)]
 \le C_{g,F_1,F_2}(1+d)^{-2}.
 \tag{CMC16}
\]
The correlations in the middle expression can be bounded by
the infinite original critical ones using GKS and the free
volume limit. Since \(P_{12}\le1\),
\[
 0\le P_{12}(t,s)-P_1(t)P_2(s)
      =P_{12}(t,s)(1-e^{-\Gamma})
      \le C_{g,F_1,F_2}(1+d)^{-2}.
 \tag{CMC17}
\]
No FK association assertion for an arbitrary bond observable
has been inserted into this calculation.

Apply the QSI11--QSI17 coefficient-extraction lemma to the joint
count law and the product of its two marginal count laws.
Both have every fixed exponential count moment, uniformly in
volume, by QMC6 and Hölder. Passing to the actual count law
by QMC7 gives, for every \(0<\eta<2\),
\[
 \|\operatorname{Law}^0(n_{F_1},n_{F_2})
       -\operatorname{Law}^0(n_{F_1})
                    \otimes\operatorname{Law}^0(n_{F_2})\|_{\rm TV}
                    \le C_{g,F_1,F_2,\eta}(1+d)^{-\eta}.
 \tag{CMC18}
\]
The constants depend on the fixed shapes and sizes, not their
separation.

For a fixed vertex window \(K\), use all its incident edges in
the count record, its amplitudes and its internal FK edges.
At two sufficiently separated translates, QMC8 and the
sprinkling rule form a product of two local probability
kernels. Applying this same product kernel to both measures
in CMC18 proves
\[
 \boxed{\quad
 \|\operatorname{Law}^0(X_K,X_{z+K})
      -\operatorname{Law}^0(X_K)
                     \otimes\operatorname{Law}^0(X_{z+K})\|_{\rm TV}
       \le C_{g,K,\eta}(1+|z|_\infty)^{-\eta},
       \qquad 0<\eta<2 .
 \quad}
 \tag{CMC19}
\]
Here \(X_K\) has exactly QMC15's current/amplitude/FK meaning.
Taking its bond marginal is allowed. Spin colors and arbitrary
exterior records are not included. No estimate uniform in a
growing observation window is claimed.

## 4. Concentration transferred through the actual root density

Let \(F_R(\omega)\) be a translation-covariant observable
evaluated as \(F_R(\tau_x\omega)\) at the sampled root. Translation
invariance makes its distribution under \(\mathbb B_R\) the
ordinary \(\mathbb P\)-distribution of \(F_R\).

For every \(r>1\), Hölder and CMC10, with conjugate exponent
\(p=r/(r-1)\), prove
\[
 \boxed{\quad
 \|F_R(\tau_x\omega)\|_{L^2(\mathbb P_R)}
      \le C_{g,r}\mathfrak a_R^{1/(2r)}
                                  \|F_R\|_{L^{2r}(\mathbb P)}.
 \quad}
 \tag{CMC20}
\]
For \(r\ge2\), interpolate CMC11 with \(E D_R=1\);
the density factor can be taken to be
\((\sqrt{K_g}\,\mathfrak a_R)^{1/(2r)}\).
The bound applies to the full mark or a corrector residual,
not only to a cylinder function.

There is a useful nearly linear version for bounded observables.
Suppose \(|F_R|\le B\), let
\(\sigma_R^2=E_{\mathbb P}F_R^2\), and define
\[
 \Psi(u)=
 \begin{cases}
  0,&u=0,\\
  u\sqrt{\log(e/u)},&0<u\le1,\\
  1,&u>1 .
 \end{cases}
 \]
Then
\[
 \boxed{\quad
 E_{\mathbb P_R}F_R(\tau_x\omega)^2
   \le C_gB^2\Psi(\mathfrak a_R\sigma_R^2/B^2).
 \quad}
 \tag{CMC21}
\]
The trivial upper bound \(B^2\) is also available.
Indeed for \(p\ge2\), put \(r=p/(p-1)\). Boundedness gives
\((E|F_R|^{2r})^{1/r}
\le B^{2/p}(\sigma_R^2)^{1-1/p}\), and CMC10 yields
\[
 E_{\mathbb P_R}F_R^2/B^2
      \le C_g\sqrt p\,u^{1-1/p},
 \qquad u=\mathfrak a_R\sigma_R^2/B^2 .
 \tag{CMC22}
\]
For \(u\le e^{-2}\), choose \(p=\log(1/u)\); the remaining
range follows by boundedness. The same calculation with an
indicator gives
\(\mathbb P_R(E_R(\tau_x\omega))
\le C_g\Psi(\mathfrak a_R\mathbb P(E_R))\).
Thus ordinary exceptional probabilities must compete with
\(\mathfrak a_R\), not automatically with its square or with
a separation-specific \(1/H(x-y)\).

### 4.1 An actual mesoscopic concentration theorem

Let \(f\) be a bounded fixed local bond mark, \(|f|\le M\), put
\(m_f=E_{\mathbb P}f\), and define its ambient box average
\[
 \overline f_L(\omega)=\frac1{|B_L|}
                              \sum_{u\in B_L}f(\tau_u\omega).
 \tag{CMC23}
\]
From CMC19,
\[
 |\operatorname{Cov}_{\mathbb P}(f,f\circ\tau_z)|
       \le C_{g,f,\eta}M^2(1+|z|_\infty)^{-\eta}.
 \]
Summing over the two sites of the average gives
\[
 E_{\mathbb P}|\overline f_L-m_f|^2
                      \le C_{g,f,\eta}M^2L^{-\eta},
                      \qquad 0<\eta<2.
 \tag{CMC24}
\]
For small separations the trivial covariance bound is used.
The sum of \((1+|z|)^{-\eta}\) in a radius-\(2L\) box is
\(O(L^{3-\eta})\), which proves the displayed power.

Applying CMC21 with \(B=2M\) now proves the finite estimate
\[
 \boxed{\quad
 E_{\mathbb P_R}
   |\overline f_L(\tau_x\omega)-m_f|^2
       \le C_gM^2\Psi(C_{g,f,\eta}\mathfrak a_RL^{-\eta}).
 \quad}
 \tag{CMC25}
\]
In particular choose \(L_R=\lfloor R^b\rfloor\), where
\[
                       b>5/12,\qquad 5/(6b)<\eta<2 .
 \tag{CMC26}
\]
Then CMC2 and CMC25 yield
\[
 E_{\mathbb P_R}
   |\overline f_{L_R}(\tau_x\omega)-m_f|^2
   \le C_{g,f,\eta,b}M^2
          R^{5/6-b\eta}\sqrt{\log(e+R)}\longrightarrow0 .
 \tag{CMC27}
\]
For every \(0<\gamma<b-5/12\), a suitable \(\eta<2\) gives the
corresponding \(L^2\) bound \(C_{g,f,b,\gamma}MR^{-\gamma}\).
Taking \(b<1\) makes this an average on a box smaller than
the source scale.

This is concentration under the actual connected-root law,
with its density paid. It is stronger than applying ordinary
bulk concentration and forgetting the connection bias.

### 4.2 Complete quasilocal marks retain all hardening orders

Suppose \(f\) has bounded local approximants \(f^{[\ell]}\)
with \(\delta_\ell=\|f-f^{[\ell]}\|_\infty\to0\).
By averaging and subtracting the ordinary mean,
\[
 \begin{split}
 &\|\overline f_{L_R}(\tau_x\omega)-E_{\mathbb P}f\|
                                      _{L^2(\mathbb P_R)}\\
 &\quad\le
 2\delta_\ell+
 \|\overline {f^{[\ell]}}_{L_R}(\tau_x\omega)
                         -E_{\mathbb P}f^{[\ell]}\|
                                      _{L^2(\mathbb P_R)}.
 \end{split}
 \tag{CMC28}
\]
For each fixed \(\ell\), CMC27 pays the second term.
First send \(R\to\infty\), then \(\ell\to\infty\).
Consequently, for every fixed \(b>5/12\),
\[
 \boxed{\quad
 \|\overline f_{R^b}(\tau_x\omega)-E_{\mathbb P}f\|
                              _{L^2(\mathbb P_R)}\longrightarrow0 .
 \quad}
 \tag{CMC29}
\]
This applies to the full \(q\), the exact quadratic Ward mark
\(q^{[2]}\), the degree/intensity contact, and every fixed
radial Ward mark. For \(q-z_{g,\beta}\), the bounds and
localization errors have the actual \(O(v^2)\) width.
No higher-order remainder has been set to zero.

The fixed-window constants in CMC19 have not been estimated as
\(\ell\) grows. CMC29 therefore has a qualitative conclusion
for a general complete quasilocal mark, together with the
explicit two-budget estimate CMC28. It does not silently
assign the local power rate CMC27 to its full infinite support.

## 5. The ambient part of the scalar variance is paid

For a cluster mark \(f\), let
\[
 \eta_{C,R}(f)=M_C^{-1}\sum_{x\in C}w_x f(\tau_x\omega).
 \]
Conditional expectation over the sampled root is an \(L^2\)
contraction. Thus CMC29 implies
\[
 e_{R,f}:=
 \|\eta_{C,R}(\overline f_{R^b})-E_{\mathbb P}f\|
                                    _{L^2(\mathbb Q_R)}
                         \longrightarrow0.
 \tag{CMC30}
\]
There is no missing random-cluster factor in this step: CMC5
is precisely the conditional-root disintegration being used.

For the complete mark define the cluster selection contrast
\[
 \Gamma_{R,C}(q)=
      \eta_{C,R}\bigl(q-\overline q_{R^b}\bigr),\qquad
                         5/12<b<1.
 \tag{CMC31}
\]
The name refers to the difference between sampling sites only
from the selected cluster and sampling their ambient boxes.
CMC30 and the contraction of centering give
\[
 \left|
 \sqrt{\operatorname{Var}_{\mathbb Q_R}\eta_{C,R}(q)}
       -\sqrt{\operatorname{Var}_{\mathbb Q_R}\Gamma_{R,C}(q)}
 \right|\le e_{R,q},
\]
\[
 \left|E_{\mathbb Q_R}\eta_{C,R}(q)
       -E_{\mathbb P}q-E_{\mathbb Q_R}\Gamma_{R,C}(q)\right|
                                              \le e_{R,q}.
 \tag{CMC32}
\]
Writing \(c_R=EX_wS_w/V_R\) and
\(d_R=\inf_c\|X_w-cS_w\|_2/\sqrt{V_R}\), CMC4 and
conditional coloring therefore prove
\[
 \boxed{\quad
 \left|d_R-
  \sqrt{\operatorname{Var}_{\mathbb Q_R}\Gamma_{R,C}(q)}\right|
        \le\epsilon_R+e_{R,q},\qquad
 |c_R-E_{\mathbb P}q-E_{\mathbb Q_R}\Gamma_{R,C}(q)|
        \le\epsilon_R+e_{R,q}.
 \quad}
 \tag{CMC33}
\]
The new paid term is \(e_{R,q}\to0\) under the actual cluster
bias. The remaining contrast is not proved to concentrate.
Its mean is not set to zero.

### 5.1 An exact Ward example shows why the contrast must be kept

Use the actual degree/intensity mark
\[
 B_0=k_0-I_0,\qquad
 I_0=\sum_{|e|_1=1}
       E[1-e^{-2\beta r_0r_e}\mid\omega].
 \tag{CMC34}
\]
CM31 and SC30 already pay its cluster projection:
\[
 \|\eta_{C,R}(B_0)\|_{L^2(\mathbb Q_R)}
                 \le C_g(\chi_R^{-1/2}+R^{-1})\longrightarrow0.
 \tag{CMC35}
\]
Its ordinary mean is different. Conditional on the physical
field, an edge is independently open with probability
\((1-e^{-2\beta r_0r_e})\mathbf1_{\{s_0=s_e\}}\).
Taking expectations and using the defining conditional mean
of \(I_0\) gives the exact identity
\[
 \boxed{\quad
 E_{\mathbb P}B_0
   =-\sum_{|e|_1=1}
      E[(1-e^{-2\beta r_0r_e})\mathbf1_{\{s_0\ne s_e\}}]
   =:-\mathfrak b_g<0 .
 \quad}
 \tag{CMC36}
\]
Strictness follows from \(\beta>0\), positive radii almost
surely, and positive probability of opposite neighboring
signs in the finite-coupling quartic Gibbs law. The local
conditional density is strictly positive on each open
two-spin sign region. No lower bound uniform in all hardnesses
is needed.

The complete \(B_0\) is bounded and quasilocal, so CMC30 gives
\(\eta_{C,R}(\overline B_{R^b})\to-\mathfrak b_g\) in
\(L^2(\mathbb Q_R)\). Combining with CMC35 proves
\[
 \boxed{\quad
 \eta_{C,R}(B_0-\overline B_{R^b})
                         \longrightarrow\mathfrak b_g>0
                      \quad\hbox{in }L^2(\mathbb Q_R).
 \quad}
 \tag{CMC37}
\]
This is a genuine obstruction in the actual model: ordinary
local mixing, even after its concentration has been transported
to the connected-root law, does not make the cluster selection
contrast vanish. The example does not obstruct scalar matching:
its contrast converges to a constant, as a contact can.
It does prevent identifying the cluster scalar with the
ordinary mean or replacing the two averages without a cost.

## 6. A probabilistic Poisson--Ward bound with the density cost paid

Use the product-sech source here, so the weighted-walk comparison
in SC35 applies with its \(O(R^{-1})\) rate error. Let
\[
 \mathcal A_0H(\omega)=
   -\sum_{|e|_1=1}\omega_{0e}[H(\tau_e\omega)-H(\omega)]
 \]
for a bounded local corrector \(H\). Take any finite selection
of actual Ward marks \(W_j\) from \(B_0,F_0,F_1,\ldots\), with
the paid constants \(K_j\) in SC30, and any coefficients \(a_j\).
For a real \(c\), put
\[
 F=q_0-c-\mathcal A_0H-\sum_j a_jW_j,\qquad
 \tau_R=\chi_R^{-1/2}+R^{-1}.
 \tag{CMC38}
\]
SC35 first gives a bound with the actual root norm of \(F\).
Applying CMC20 to that norm yields, for every \(r>1\),
\[
 \boxed{\begin{split}
 \frac{\|X_w-cS_w\|_2}{\sqrt{V_R}}
 \le{}&\epsilon_R+
       C_{g,r}\mathfrak a_R^{1/(2r)}
                                    \|F\|_{L^{2r}(\mathbb P)}\\
     &+C\|H\|_\infty/R+\tau_R\sum_jK_j|a_j|.
 \end{split}}
 \tag{CMC39}
\]
For a bounded residual \(|F|\le B\), the first norm term can
instead be bounded by
\[
             C_gB\sqrt{\Psi(\mathfrak a_R E_{\mathbb P}F^2/B^2)}.
 \tag{CMC40}
\]
This replaces a uniform finite-pattern error by an ordinary
probability-weighted error, while retaining its actual
amplification. It allows rare exceptional patterns if their
ordinary contribution beats \(\mathfrak a_R^{-1}\).
Using CMC2, the \(L^{2r}\) norm coefficient is at most
\(C_{g,r}R^{5/(12r)}\).

The Ward and corrector budgets must still be paid together
with that accuracy. Qualitative ordinary \(L^2\) approximability
alone does not supply a growing sequence with all three costs
vanishing. No such approximating sequence is asserted here.
All marks in the residual can be replaced by their prescribed
finite-integral cylinder approximants with their actual
uniform errors added; expectations of the finite bond patterns
remain under the ordinary infinite critical law unless a
separate finite-volume comparison is supplied.

The complete alternative \(q^{[2]}\) in BD41--BD45 is admissible
throughout. Its exact Ward relation to \(q\) is SC46, and
\[
 q_x^{[2]}=
 z_{g,\beta}+v^2[Z_\beta-\tfrac32b_\beta^2 k_x^2]+r_x^{[3]},
 \qquad \|r^{[3]}\|_{{\rm bond},\kappa}\le C_gv^3 .
 \tag{CMC41}
\]
The new ambient concentration applies separately to \(k_0^2\)
and the complete \(r^{[3]}\), so their ambient averages carry
no limiting variance under the actual root bias. Their
cluster selection contrasts remain, including the complete
higher-order contrast. A fixed \(O(v^3)\) width is not a
vanishing mesh error.

## 7. Scope of the advance

CMC10--CMC12 and CMC20--CMC22 quantify how much ordinary
concentration is lost under the actual connected-root bias.
The entropy and moment bounds result from summing the second
endpoint and using physical/sign color moment estimates; they
do not use ordinary local recovery at a source endpoint.

CMC19 and CMC25--CMC30 establish actual concentration, not
another assumed mixing criterion: complete ambient marks
average to their ordinary means inside mesoscopic boxes even
when centered at a source-mass-biased cluster root. CMC33
therefore removes their ambient fluctuations from the scalar
variance at a paid error.

The actual contact identity CMC37 locates what that concentration
does not control. Sampling only the connected cluster retains
a nonzero selection contrast even for a mark whose cluster
projection is already completely paid. For the complete
physical mark, concentration of the remaining contrast and
convergence of its mean remain open. The original amplitude,
fixed-strength universality, same-model scale uniqueness, and
the conformal-limit proposition are not concluded.

## Sources and work record

**Narrow primary-source applicability check.** In
[Aizenman--Duminil-Copin, arXiv:1912.07973v4][ADC],
Theorem 6.4 is formally stated for \(d\ge4\). Its following
discussion states a qualitative \(d=3\) extension: fixed
\(n,s,\varepsilon\), then sufficiently large \(N\), using
reference [4]. It also describes the \(q=2\) Ising IIC through
connection-conditioned sourced currents and independent sprinkling.
That discussion-level assertion is a relevant potential mechanism
for ordinary-Ising endpoint marks; the passage itself does not
provide a separate detailed three-dimensional proof. Its scope is
the nearest-neighbor Ising model. A quartic application would
still require the correct amplitude/source law and a transfer
uniform enough to retain the complete finite-\(g\) mark. No such
transfer is supplied by this passage, so it is not imported into
CMC33 or CMC39.

- [GS](gaussian-scalar-projection.md), GS4--GS9 and GS39--GS46:
  the actual positive-source moment bounds, one-source
  whole-field matching theorem, and Gaussian/product-sech bridge.
- [AM](annular-scalar-matching.md), AM1--AM13:
  exact plain versus physical source bias and the complete
  connection-weighted determinant. This note does not replace
  AM's endpoint law by a sourceless local law.
- [QMC], read in full at the starting revision, blob
  e16d70bb356a1b4b9164a7a659689b34722750d7:
  complete source multiplicities, exponential moments and local
  kernels, and the explicitly delimited bulk/exterior result.
- [SC], read in full at the starting revision, blob
  4d81550e2f8627af0a6443bcbe5a188824f56b2e:
  exact root law, cluster projection, Ward contact budgets, and
  Poisson--Ward inequality. CMC39 adds an ordinary-measure
  approximation bound with its selection cost.
- [QSI], QSI8 and QSI11--QSI21:
  the finite-coupling physical covariance inequality and
  probability-generating-function coefficient extraction.
  Their already paid proofs are adopted, not re-audited.
- [BD], BD38--BD47 read at the starting revision, blob
  70247f5f5a1e6b412e4bff3001d40acf4f2de86c:
  actual quartic Ward correction, all-moment physical
  replacement and complete quadratic-degree representative.
- [CM], CM4--CM6, CM23 and CM31--CM36, through its explicit
  adopted GS/SC interfaces: complete quasilocal marks,
  physical replacement and the actual contact projection.

The new derivations are analytic. No numerical simulation,
critical exponent fit, growing-window TV estimate or independent
audit of unchanged proofs is used. Only this new own-unit note
was written.

[GS]: gaussian-scalar-projection.md
[AM]: annular-scalar-matching.md
[ADC]: https://arxiv.org/html/1912.07973v4
[QMC]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-multisource-comparison.md
[SC]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/cluster-mark-spectral-constraints.md
[QSI]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-source-cluster-intrusion.md
[BD]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/bond-observable-response.md
[CM]: https://github.com/TheorySwampland/ising-model-cache/blob/1561a78047895d1c7b1fb505cf9f956014ef1dc8/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md

## Twelfth-batch continuation: the fixed-hardness contrast is selected

[Fixed scalar amplitude transport](fixed-scalar-amplitude-transport.md),
FA1--FA43, uses session 8's subsequently proved actual current
endpoint product theorem to close the remaining contrast in
this note. Under the plain FK connection limit, every bounded
quasilocal mark has a fixed mean \(\alpha_g(F)\); its empirical
cluster mean concentrates there for every nonnegative source
family with divergent effective susceptibility.
Thus the contrast above tends to
\(\alpha_g(F)-E_{\mathbb P_g}F\), including the nonzero Ward
example. The quadratic degree mean is selected, and the complete
scalar has the hard-endpoint expansion
\(c_g=1+(6\beta_c^I-3/2)/(8g)+O(g^{-2})\).
The concurrent compact endpoint theorem also supplies uniformity
through the hard endpoint, selecting the limiting degree law.
Original-Ising macroscopic universality remains separate.
The present ambient proof is
unchanged; its historical unresolved contrast is now paid
by that additional endpoint input and the FA deduction.
