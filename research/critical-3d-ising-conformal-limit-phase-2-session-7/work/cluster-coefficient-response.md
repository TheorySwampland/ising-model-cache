# Conditional radii, bond response, and the cluster coefficient

**Thirteenth-batch continuation.** [QCM](quantitative-complete-marks.md) pays explicit rates for the complete conditional-radius and corrected bond marks, their biased empirical means and their full-field scalar projections, uniformly on the hardening intervals where their common exponential locality bound holds. The full higher-order remainder is included, and the same modulus controls entire sources and actual magnetic-tilt comparisons within each model.

**Twelfth-batch continuation.** [IM](cluster-iic-scalar-identification.md) now identifies the complete bounded coefficient with a fixed own-sign IIC mean, proves its empirical concentration under the actual source-mass bias, and retains every hardening order. [GF](critical-geometric-flow.md) uses this fixed-parameter scalarization to pay the integrated normalized-shape source drift; the extensive geometric response remains open.

**Eleventh-batch continuation.** [six-color-response.md](six-color-response.md), SX34–SX44, uses the complete conditional mean below as a color-linear retained source. Its normalized physical endpoint correction is \(O(\tau/\chi)\), and its exact evolution retains a color-zero bond score and color-one coefficient drift, with every order included. [degree-channel-constraints.md](degree-channel-constraints.md) adds local degree constraints without inferring the missing scalar concentration. The complete zero-source action also supplies BP's critical-curve comparison.

**Tenth-batch continuation.** [bond-observable-response.md](bond-observable-response.md), BD1–BD47, gives an exact reduction of every ordinary-Ising FK degree mark to one nonlinear channel. Six independent degree combinations have explicit scalar limits under the actual squared-mass bias; the quadratic degree average remains. It also computes the full \(v^2\) bond polynomial in the coefficient below, with a complete \(O_\kappa(v^3)\) remainder, and identifies its precise NC nonlinear response without substituting the Ising conditional law at fixed quartic hardness. The exact Ward correction in BD38–BD47 gives a complete actual-quartic representative whose only explicit second-order geometric mark is the squared degree. Its all-moment physical replacement is paid at fixed hardness, while its complete higher-order remainder and concentration question remain.

**Date:** 2026-10-29, UTC. Ninth exploration batch. **Status:** author derivation,
not independently reviewed or formally certified. The complete
[ENTRY.md](../ENTRY.md) and the latest unit handoff were read on
resumption. The original critical Ising conformal-limit target remains
open.

This note advances the single-cluster problem left by
[nonlinear-projection-geometry.md](nonlinear-projection-geometry.md)
(NG). It does not repeat the paid higher-color estimate. The new
results concern the squared-source-mass biased cluster itself:

- Its conditional radial randomness has a vanishing variance, with
  leading term \(v/\chi_{\rm eff}\), where \(v=(8g)^{-1}\).
- Conditional on the complete FK bond record, the full mean radius is
  an exponentially quasilocal, bounded function of the bonds. Its
  first correction is the local open degree.
- An exact independent-bond response removes that degree from the
  physical field at contact and spatial costs. The resulting complete
  bond coefficient lies in a deterministic interval of width \(O(v^2)\)
  about the known first-order scalar. All higher hardening orders
  remain inside this coefficient; there is no fixed \(O(g^{-3})\)
  error in the field replacement.
- The nonselected clusters in the earlier \(R\)-coefficient have a
  uniformly paid locality error even under the cluster-mass bias.
  Membership in the selected cluster is retained explicitly.

The last coefficient's empirical mean along the selected cluster is
not proved to concentrate at fixed \(g\). The note proves conditional
concentration, exact responses and paid replacements; it does not
infer the missing common scalar from unweighted Gibbs mixing.

**Concurrent overlap.** Before integration, session 8 published
[full-mean-color-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/full-mean-color-projection.md).
Its FC1--FC18 were read with the following section through FC23.
The exact representative \(s_xE[r_x\mid\omega]\), nested conditional
expectations and annealed within-cluster covariance budget in
CC4--CC7 are the same shared mechanism as its FC12--FC16 and are
explicitly credited. The new uniform fixed-bond-record expansion
CC20--CC23 pays the further quenched and randomly selected cluster
estimates that FC16 carefully leaves open. The degree response,
complete bond-local correction and biased-complement locality are
developed separately below.

## 1. The biased cluster and the part of its variance already paid

Use the actual zero-field quartic/FK joint law at a sufficiently large
fixed \(g\), initially in a finite free graph and then at
\(\beta=\beta_c(g)\) in the critical free state on \(\mathbb Z^3\).
Write
\[
 \phi_x=r_xs_x,\qquad v=(8g)^{-1},\qquad
 S_w=\sum_xw_xs_x,\qquad X_w=\sum_xw_x\phi_x,
 \qquad V_w=E S_w^2,\qquad
 \chi_w=\frac{V_w}{\|w\|_2^2}.
 \tag{CC1}
\]
Here \(w\ge0\) is nonzero and summable, with the required source moments.
For a cluster \(C\), set
\[
 W_C=\sum_{x\in C}w_x,\qquad
 R_{C,w}=\frac{\sum_{x\in C}w_xr_x}{W_C},\qquad
 \mathbb Q_w(dr,d\omega,C)=\frac{W_C^2}{V_w}
                                      \mathbb P(dr,d\omega).
 \tag{CC2}
\]
Only clusters with \(W_C>0\) are included. NG41 gives exactly
\[
 \frac{\inf_cE(X_w-cS_w)^2}{V_w}
       =\operatorname{Var}_{\mathbb Q_w}(R_{C,w}),\qquad
 c_w=E_{\mathbb Q_w}R_{C,w}.
 \tag{CC3}
\]

Let
\[
 \rho_x(\omega)=E[r_x\mid\omega],\qquad
 A_{C,w}=\frac{\sum_{x\in C}w_x\rho_x(\omega)}{W_C},
 \qquad T_w=\sum_xw_xs_x\rho_x(\omega).
 \tag{CC4}
\]
Given \(\omega\), the radii are independent of the fair cluster
colors. The weight in CC2 depends only on \(\omega,C\), so conditioning
radii under \(\mathbb Q_w\) does not change their conditional law.
Consequently the total-variance decomposition is
\[
 \boxed{
 \operatorname{Var}_{\mathbb Q_w}(R_{C,w})
    =\mathcal N_w+\operatorname{Var}_{\mathbb Q_w}(A_{C,w}),
 \qquad
 \mathcal N_w=
 E_{\mathbb Q_w}\operatorname{Var}(R_{C,w}\mid\omega,C).}
 \tag{CC5}
\]

There is an immediate actual-law bound on \(\mathcal N_w\).
The sigma-field of all signs is contained in that of all signs
and bonds. Independent coloring gives
\[
 \begin{split}
 V_w\mathcal N_w
   &=E\sum_C
       \operatorname{Var}\!\left(\sum_{x\in C}w_xr_x\mid\omega\right)\\
   &=E\operatorname{Var}(X_w\mid s,\omega)
     \le E\operatorname{Var}(X_w\mid s)
     \le C v\|w\|_2^2 .
 \end{split}
 \tag{CC6}
\]
The last inequality is the inherited SM2/CN4 bound, with the complete
actual sign law. Thus
\[
                    0\le\mathcal N_w\le Cv/\chi_w.
 \tag{CC7}
\]
This argument keeps the mass bias and needs no independence of the
amplitudes inside the selected cluster. It also does not attempt to
control the remaining variance in CC5 by the same bound.
The deterministic-weight annealed identity and upper bound are
also exactly FC15--FC16 in the concurrent note. CC8 below is a
reformulation under the selected-cluster probability measure;
the genuinely conditional estimate CC25 will use the additional
uniform kernel bound proved in Section 2.

The selected cluster has a useful effective source size:
\[
 n_{\rm eff}(C,w)=\frac{W_C^2}{\sum_{x\in C}w_x^2}\ge1,\qquad
 E_{\mathbb Q_w}\frac1{n_{\rm eff}(C,w)}=\frac1{\chi_w}.
 \tag{CC8}
\]
The identity follows by canceling \(W_C^2\) in CC2 and summing the
partition of the vertices into clusters. In particular
\[
 \mathbb Q_w(n_{\rm eff}\le M)\le M/\chi_w .
 \tag{CC9}
\]
Divergence of the actual source susceptibility forces this effective
size to diverge in probability. This says how many weighted sites
contribute; it does not make their conditional mean radii equal.

## 2. A complete amplitude expansion at a fixed FK record

Here the graph has maximum degree \(D\), its nonzero edge couplings
belong to a fixed compact interval \(I\subset(0,\infty)\), and the
bond record is arbitrary. Constants are uniform in the graph, its
size and every such record. The homogeneous formulas below put all
edge couplings equal to \(\beta\in I\).

For a closed or open edge respectively define
\[
 f_0(r,t)=e^{-\beta rt},\qquad
 f_1(r,t)=2\sinh(\beta rt).
 \tag{CC10}
\]
Conditioning the exact joint density NG2 on \(\omega\) gives the
radial density
\[
 \pi_\omega(dr)\ \propto\
       \prod_x e^{-g(r_x^2-1)^2}\mathbf1_{r_x>0}\,dr_x
       \prod_{xy}f_{\omega_{xy}}(r_x,r_y).
 \tag{CC11}
\]
The factor \(2^{k(\omega)}\) is constant here. Open-edge logarithms
are singular at zero, but the factorization below cancels their
separate one-variable singularities exactly.

### 2.1 A globally bounded mixed edge derivative

For \(z=\beta rt>0\),
\[
 \partial_r\partial_t\log f_0=-\beta,\qquad
 \partial_r\partial_t\log f_1
       =\beta\,[\coth z-z\,\operatorname{csch}^2z].
 \tag{CC12}
\]
The bracket increases from zero to one. Its derivative is
\(2\operatorname{csch}^2z\,(z\coth z-1)\ge0\).
Therefore both absolute mixed derivatives are at most \(\beta\).

Put \(u=r-1\), and factor each edge as
\[
 K_\epsilon(r,t)
  =\frac{f_\epsilon(r,t)f_\epsilon(1,1)}
         {f_\epsilon(r,1)f_\epsilon(1,t)},\qquad
 |\log K_\epsilon(r,t)|\le\beta|r-1||t-1|.
 \tag{CC13}
\]
The inequality follows by integrating CC12 over the rectangle
between \((1,1)\) and \((r,t)\). The ratio for an open edge has a
finite positive continuous extension when either radius tends to zero;
its factors proportional to \(r\) and \(t\) cancel. In particular
\[
 |K_\epsilon(r,t)-1|
       \le\beta|u_r u_t|e^{\beta|u_ru_t|}.
 \tag{CC14}
\]
No region near zero has been removed in these statements.

Absorb the factors \(f_{\omega_e}(r_x,1)\) into one-site laws.
Writing \(d_x\) for the graph degree and \(k_x(\omega)\) for its
open degree, those laws have densities proportional to
\[
 e^{-g(r^2-1)^2}
       e^{-\beta(d_x-k_x)r}\,[2\sinh(\beta r)]^{k_x},
       \qquad r>0 .
 \tag{CC15}
\]
This gives an exact product-prior/Mayer representation of CC11 with
residual edges \(K_{\omega_e}\). For nonconstant couplings replace
each power in CC15 by the appropriate incident-edge factor.

### 2.2 One-site estimates, single-edge cancellation and the full remainder

Let
\[
 \ell_x(\omega)=\beta k_x\coth\beta-\beta(d_x-k_x),\qquad
 a_x(\omega)=\ell_x(\omega)-\tfrac32 .
 \tag{CC16}
\]
For the one-site law CC15, uniformly in the finitely many degrees
and in \(\beta\in I\),
\[
 E u=v a_x+O(v^2),\qquad
 E|u|^m e^{L u^2}\le C_{m,L}v^{m/2}.
 \tag{CC17}
\]
For every fixed complex disk \(|h|\le H\),
\[
 \log E e^{hr}
       =h+v\left(a_xh+\frac{h^2}{2}\right)+O_H(v^2).
 \tag{CC18}
\]
These are the same one-well Laplace estimates as LE/SM with a new,
explicit one-site factor. Here are sufficient additional details.
On \(r=1+\sqrt v\,z>0\), the quartic factor is
\[
 e^{-z^2/2-\sqrt v\,z^3/2-vz^4/8}\le e^{-z^2/8}.
\]
The remaining factor in CC15, divided by its value at \(r=1\), is
bounded by a fixed polynomial in \(r\) times \(e^{C|r-1|}\).
Its derivatives on \(1/2\le r\le3/2\) are bounded uniformly in the
finite degree choices. Taylor expansion there and the Gaussian
bound outside give CC17--CC18. The order-\(v\) mean is
the logarithmic derivative \(\ell_x\) of this factor minus \(3/2\),
the quartic asymmetry contribution. The normalized complex integrals
are nonzero for large \(g\), since their ratios converge uniformly
to \(e^h\).

For a connected \(m\)-edge Mayer set, CC14 and the moment estimate
bound the absolute contribution by \((Cv)^m\). The single-edge
expectation improves to \(O(v^2)\), including bounded complex
sources. Indeed, near \(u_r=u_t=0\),
\[
 K_\epsilon-1
  =c_\epsilon u_ru_t
      +c_{\epsilon,21}u_r^2u_t+c_{\epsilon,12}u_ru_t^2
      +O\!\left(|u_ru_t|(|u_r|+|u_t|)^2\right),
 \tag{CC19}
\]
with bounded coefficients on the central region. Independence of
the one-site laws gives \(E u_r E u_t=O(v^2)\),
\(E u_r^2 E u_t=O(v^2)\), and its transpose. All terms of total
degree at least four, and the omitted tails, cost \(O(v^2)\).
This is a signed-mean cancellation; an absolute \(O(\sqrt v)\)
mean would not suffice.

For \(m\ge2\), the bound \((Cv)^m\) already has the required order.
The connected-edge count and rooted complex cluster criterion of
LE19--LE22 now apply unchanged. An amplitude support is enlarged by
its incident bonds, because CC15 depends on those bond states.
Thus, for
\[
 L_\omega(h)=\log E_{\pi_\omega}e^{\sum_xh_xr_x},
\]
the complete, not truncated, source expansion is
\[
 \begin{split}
 L_\omega(h)
  &=\sum_xh_x+
       v\sum_x\left(a_x(\omega)h_x+\frac{h_x^2}{2}\right)
       +\sum_S\mathcal R_{\omega,S}(h_S),\\
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
       \sup_{\omega,\ |h|\le H}|\mathcal R_{\omega,S}(h_S)|
  &\le C_{\kappa,H}v^2.
 \end{split}
 \tag{CC20}
\]
Terms are assigned their complete vertex/bond dependence, vanish
at \(h=0\), and are holomorphic on the stated source disk. This is
a new FK-conditioned application of the inherited cluster theorem.
It is not a differentiation of an estimate known only for real
sources.

Cauchy derivatives, exactly as in SM9--SM12, yield
\[
 \boxed{
 \rho_x(\omega)=1+v a_x(\omega)+e_x(\omega),\qquad
 \sup_x\left(\|e_x\|_\infty+
       \sum_{b}e^{\kappa\,{\rm dist}(x,b)}\delta_b e_x\right)
       \le C_\kappa v^2,}
 \tag{CC21}
\]
\[
 \boxed{
 \sup_{\omega,x}\sum_y
      |\operatorname{Cov}_{\pi_\omega}(r_x,r_y)-v\delta_{xy}|
       \le Cv^2.}
 \tag{CC22}
\]
Here \(\delta_b\) is half the supremum change when the bond \(b\)
is switched. Summing the marked support factors is paid by the
exponential norm in CC20. In particular the complete mean radius
is a bounded, exponentially quasilocal **bond** record. This
locality statement differs from the unresolved locality of
NG44's sign-conditioned incidence coefficient.

The scaled-source version is also available. Use radial sources
\(z_x/\sqrt v\) on a fixed complex \(z\)-disk. The one-site integrals
converge uniformly to the Gaussian integrals; the absolute residual
activities are \((Cv)^m\), without requiring the extra single-edge
cancellation. The argument of CN6--CN14 then gives, after centering,
a quadratic Gaussian term, its order-\(\sqrt v\) one-site cubic term,
and a complete rooted remainder of order \(v\). Its fixed cumulants
imply
\[
 \left\|\sum_xb_x(r_x-\rho_x(\omega))\right\|_{L^p(\pi_\omega)}
          \le C_p\sqrt v\,\|b\|_2
               \quad(p<\infty\text{ fixed}).
 \tag{CC23}
\]
The constants are uniform in \(\omega\). This uses complex
Gaussian moment bounds, not a uniform convexity assertion at all
possible unbounded exterior-radius configurations.

All these statements pass to the actual free infinite-volume joint
law. The rooted tails make each interior mean converge uniformly as
the boundary recedes. Passing its conditional identity against every
local bond/color test identifies the limit as \(E[r_x\mid\omega]\);
conditional covariances and fixed moments pass by the same uniform
bounds. No separate assertion about all unbounded-radius Gibbs
boundary conditions is needed.

## 3. Conditional concentration and a complete finite local coefficient

CC22 sharpens CC7 to
\[
 \boxed{\quad
        \mathcal N_w=\frac{v+O(v^2)}{\chi_w}.
 \quad}
 \tag{CC24}
\]
To see this, sum the covariance on the diagonal blocks indexed by
the clusters. The diagonal contribution is \(v\|w\|_2^2\).
Restricting the remainder matrix to those blocks does not increase
its absolute row bound, so the total error is at most
\(Cv^2\|w\|_2^2\).

More strongly, at every fixed \(\omega,C\),
\[
 \|R_{C,w}-A_{C,w}\|_{L^p(\pi_\omega)}
       \le C_p\sqrt v\,n_{\rm eff}(C,w)^{-1/2}.
 \tag{CC25}
\]
For \(p\ge2\), CC8 gives
\[
 \|R_{C,w}-A_{C,w}\|_{L^p(\mathbb Q_w)}
                  \le C_p\sqrt v\,\chi_w^{-1/p}.
 \tag{CC26}
\]
For \(p\le2\), the \(L^2\) estimate gives
\(C\sqrt{v/\chi_w}\). Thus the random cluster's radial average
concentrates about its **conditional geometric mean** under the
biased law. The latter is not replaced by a number.

On the original joint field space, CC23 gives
\[
 \|X_w-T_w\|_p\le C_p\sqrt v\,\|w\|_2.
 \tag{CC27}
\]
Moreover \(E[T_w\mid s]=m_w\), where \(m_x=E[\phi_x\mid s]\).
Pythagoras and the two leading covariance identities, SM2 and CC22,
therefore give the sharper information estimate
\[
 0\le E(T_w-m_w)^2
      =E\operatorname{Var}(X_w\mid s)
          -E\operatorname{Var}(X_w\mid s,\omega)
      \le Cv^2\|w\|_2^2.
 \tag{CC28}
\]
Knowing all the bonds improves the conditional physical mean only
at this contact scale. For every fixed \(p\), its difference from
\(m_w\) also has the sufficient \(C_p\sqrt v\|w\|_2\) bound by
conditional Jensen applied to CN5.

There are explicit finite local approximants for \(\rho_x\). In
the radial kernel inside \(B_\ell(x)\), retain the specified bond
record and fix all exterior radii adjacent to the box to one.
Call its mean at \(x\) \(\rho_x^{(\ell)}(\omega)\). Its bond
dependence is contained in \(B_{\ell+1}(x)\), and rooted tails give
\[
 \|\rho_x-\rho_x^{(\ell)}\|_\infty
                  \le C_\kappa v^2 e^{-\kappa\ell},
                  \qquad \ell\ge2.
 \tag{CC29}
\]
The fixed outside radius defines an auxiliary finite integral,
not a change to the actual probability law in CC1. The local
order-\(v\) coefficient agrees exactly. Only connected remainder
terms reaching the auxiliary boundary contribute to the error.

Consequently the entire physical/sign regression in CC3 is, up to
\[
       C\sqrt{v/\chi_w}+C_\kappa v^2e^{-\kappa\ell}
 \tag{CC30}
\]
in normalized standard deviation, the regression of the finite
bond-local mean coefficient \(\rho^{(\ell)}\). For nonnegative
sources the corresponding cluster coefficient is its weighted
empirical average in \(C\). Conditional coloring bounds every
source moment of a coefficient error of supremum norm \(\epsilon\)
by \(\epsilon\|S_{|w|}\|_p\). This also pays all fixed mixed moments
and the standard full Schwartz-field norm on the common coupling.

## 4. An exact bond response and a solved cluster-degree example

Let
\[
 p_{xy}(r)=1-e^{-2\beta r_xr_y},\qquad
 D_w=\sum_xw_x k_x(\omega)s_x,
 \qquad
 J_w=\frac12\sum_{xy}p_{xy}(r)(w_x+w_y)(s_x+s_y).
 \tag{CC31}
\]
Given the physical spins, distinct bonds are independent:
\(\omega_{xy}\) is Bernoulli of parameter \(p_{xy}\) when the
signs agree, and is zero otherwise. Hence
\[
 N_w:=D_w-J_w
   =\sum_{xy}(w_xs_x+w_ys_y)
       [\omega_{xy}-p_{xy}(r)\mathbf1_{\{s_x=s_y\}}],
 \qquad E[N_w\mid\phi]=0.
 \tag{CC32}
\]
The conditional summands are independent and bounded, and the sum
of their squared ranges is at most \(2D\|w\|_2^2\). Hoeffding's
elementary exponential bound therefore proves
\[
 \|N_w\|_p\le C\sqrt p\,\|w\|_2,\qquad p\ge1.
 \tag{CC33}
\]

Define the complete conditional opening intensity
\[
 \bar p_{xy}(\omega)=E[p_{xy}(r)\mid\omega],\qquad
 \bar J_w=\frac12\sum_{xy}\bar p_{xy}(\omega)
                              (w_x+w_y)(s_x+s_y).
\]
Condition CC32 on \((s,\omega)\). Independence of radii and colors
given \(\omega\) gives
\[
 \boxed{
 D_w-\bar J_w=\mathcal E_w,\qquad
 \mathcal E_w=E[N_w\mid s,\omega],\qquad
 E[\mathcal E_w\mid s]=0,\qquad
 \|\mathcal E_w\|_p\le C\sqrt p\,\|w\|_2.}
 \tag{CC34}
\]
This is a complete bond-response contact. It retains the actual
random opening probabilities, and needs no cluster mixing estimate.

### 4.1 Constant radii: exact one-cluster degree concentration

For the ordinary Ising model, the radii are identically one.
Put \(p=1-e^{-2\beta}\) and \(\mathsf L=6I-\operatorname{Adj}\).
Then
\[
                   D_w=6p S_w-\frac p2 S_{\mathsf Lw}+N_w.
 \tag{CC35}
\]
Here \(N_w\) is orthogonal to every sign observable. With the same
squared-source-mass biased FK law, write
\[
 K_{C,w}=\frac{\sum_{x\in C}w_x k_x}{W_C},\qquad
 \lambda_1=\frac{E(S_{\mathsf Lw}S_w)}{V_w},\qquad
 \lambda_2=\frac{E S_{\mathsf Lw}^2}{V_w}.
\]
Conditional coloring and the exact conditional bond variance give
\[
 \boxed{
 E_{\mathbb Q_w}K_{C,w}=6p-\frac p2\lambda_1,}
 \tag{CC36}
\]
\[
 \boxed{
 \operatorname{Var}_{\mathbb Q_w}(K_{C,w})
  =\frac{p(1-p)}{V_w}
       \sum_{xy}(w_x+w_y)^2\frac{1+G^s(x,y)}2
          +\frac{p^2}{4}(\lambda_2-\lambda_1^2).}
 \tag{CC37}
\]
This is an exact equality for the ordinary Ising model. For smooth
fixed-shape critical sources,
\(\lambda_1=O(R^{-2})\), \(\lambda_2=O(R^{-4})\), and the first
term is \(O(\chi_w^{-1})\). Thus this particular cluster empirical
mark does concentrate at \(6p\), without any IIC theorem. It is
an example of a paid response mechanism, not an assertion that
every local cluster mark has the same property.

### 4.2 The quartic local intensity and its complete correction

The new FK-conditioned expansion gives an explicit intensity.
Let \(q=e^{-2\beta}\), \(p=1-q\), and use \(a_x\) from CC16.
Then
\[
 \boxed{
 \bar p_{xy}(\omega)
   =p+2\beta q\,v[a_x(\omega)+a_y(\omega)-2\beta]
                              +O_\kappa(v^2).}
 \tag{CC38}
\]
The remainder is bounded in the corresponding rooted exponential
bond-oscillation norm. A direct proof is obtained by writing
\[
 e^{-2\beta r_xr_y}
 =e^{-2\beta}
       e^{-2\beta(u_x+u_y)}e^{-2\beta u_xu_y}.
\]
Apply CC20 at the two bounded sources \(-2\beta\), and insert the
extra residual edge. Its contribution to the logarithm is \(O(v^2)\)
by the same single-edge cancellation. The logarithm of the expectation
is
\(-2\beta+v[-2\beta(a_x+a_y)+4\beta^2]+O_\kappa(v^2)\),
which proves CC38. The rooted support argument also proves locality.

For the cubic lattice put
\[
 b_\beta=\beta(1+\coth\beta)=\frac{2\beta}{p},\qquad
 c_\beta=6\beta+\tfrac32,\qquad
 I_x(\omega)=\sum_{y\sim x}\bar p_{xy}(\omega).
 \tag{CC39}
\]
Thus \(a_x=b_\beta k_x-c_\beta\),
\(I_x=6p+O_\kappa(v)\), and the complete corrected coefficient
\[
 \boxed{
 \widehat\rho_x(\omega)
      =\rho_x(\omega)+v b_\beta[I_x(\omega)-k_x(\omega)]
      =z_{g,\beta}+q_x^{\rm geom}(\omega),}
\]
\[
 z_{g,\beta}=1+v(6\beta-\tfrac32),\qquad
 \sup_x\left(\|q_x^{\rm geom}\|_\infty+
        \sum_b e^{\kappa\,{\rm dist}(x,b)}
                  \delta_b q_x^{\rm geom}\right)\le C_\kappa v^2
 \tag{CC40}
\]
is exponentially quasilocal in the actual bonds. The local degree
cancels exactly, because \(6p\,b_\beta=12\beta\).
Every higher hardening order remains in the exact definitions
of \(\rho_x\) and \(\bar p_{xy}\).

Define
\[
 \widehat T_w=\sum_xw_xs_x\widehat\rho_x(\omega),\qquad
 G_w=\frac12\sum_{xy}(\bar p_{xy}-p)(w_y-w_x)(s_x-s_y).
 \tag{CC41}
\]
Reindexing the edges gives
\[
 \bar J_w-\sum_xw_xs_x I_x
           =-\frac p2S_{\mathsf Lw}+G_w.
\]
Together with CC34 this proves the exact full-field identity
\[
 \boxed{
 X_w-\widehat T_w
    =(X_w-T_w)+v b_\beta\mathcal E_w
                   -\beta v S_{\mathsf Lw}+v b_\beta G_w.}
 \tag{CC42}
\]
No hardening remainder is omitted here.

For \(w_R(x)=f(x/R)\) with fixed nonnegative smooth Schwartz \(f\),
let \(V_R=E S_{w_R}^2\). The first two terms in CC42 are paid by
CC27 and CC34. The Laplacian has its inherited \(O(R^{-2})\)
relative source norm. Finally \(|\bar p_{xy}-p|\le Cv\), so
conditional-color moment comparison and the sampled first
differences of \(f\) give
\[
 \frac{\|G_{w_R}\|_p}{\sqrt{V_R}}
                     \le C_{g,p,f}vR^{-1}.
\]
Therefore
\[
 \boxed{
 \frac{\|X_{w_R}-\widehat T_{w_R}\|_p}{\sqrt{V_R}}
 \le C_{g,p,f}
       \left[\sqrt{\frac v{\chi_R}}+
              \frac v{\sqrt{\chi_R}}+
              vR^{-2}+v^2R^{-1}\right]\longrightarrow0.}
 \tag{CC43}
\]
The same statement holds for every Schwartz source at a common
positive reference-bump variance, all mixed moments, and the full
weighted Hermite field. The uniform bounds
\(|\widehat\rho_x-z_{g,\beta}|\le Cv^2\) supply its moment envelope;
the contact fields in CC42 have uniform source estimates. Dominated
Hermite summation is then the same as OP60/NG26.

This gives a complete physical-field replacement by a bounded
bond coefficient of width \(O(g^{-2})\), at **fixed** \(g\).
Unlike a finite Taylor truncation, CC43 has no residual constant
\(O(g^{-3})\) error. It still has a configuration-dependent coefficient.

If
\(\widehat A_{C,w}=W_C^{-1}\sum_{x\in C}w_x\widehat\rho_x\),
conditional coloring and contraction of orthogonal regression imply
\[
 \left|
 \sqrt{\operatorname{Var}_{\mathbb Q_w}(R_{C,w})}
    -\sqrt{\operatorname{Var}_{\mathbb Q_w}(\widehat A_{C,w})}
       \right|
       \le\frac{\|X_w-\widehat T_w\|_2}{\sqrt{V_w}}.
 \tag{CC44}
\]
Their means differ by at most the same bound. Consequently the
unpaid full scalar problem is now the empirical average of the
complete exponentially bond-local coefficient in CC40, lying
uniformly within \(Cv^2\) of \(z_{g,\beta}\).

The quartic degree alone satisfies, as another consequence,
\[
 \|K_{C,w_R}-6p\|_{L^2(\mathbb Q_{w_R})}
       \le C_{g,f}[\chi_R^{-1/2}+R^{-2}+v].
 \tag{CC45}
\]
Use CC34 and compare \(\bar J\) with its constant-\(p\) value by
CC38. The order-\(v\) error at fixed \(g\) is retained. One may not
replace CC45 by the exact constant-radius concentration CC37.

## 5. Localizing the nonselected clusters under the mass bias

There is also a new paid locality statement for NG30's bounded
incidence coefficient \(h_z(\omega)\in[0,3]\). Its dependence on
the global partition of the nearby neighbors had not been bounded
in the ordinary bond-local norm.

Let
\[
 \theta_g(\ell)=
   \mathbb P_g(0\leftrightarrow\mathbb Z^3\setminus B_\ell).
 \tag{CC46}
\]
The critical canonical FK law has no infinite cluster, by the
inherited QCP Proposition 6, so \(\theta_g(\ell)\to0\).
No power rate is assumed.

Under \(\mathbb Q_w\), condition on its selected cluster \(C=S\),
its internal bonds and its radii. The bias \(W_S^2/V_w\) is constant
under this conditioning. Thus the exact outside law is still NG8:
the free complement with nonnegative radial penalties. Its increasing
bond events are dominated by the actual unweighted free law.
This proves uniformly in the selected cluster, source and internal
record that a nonselected cluster starting at \(y\notin S\) has
outside-arm probability at most the corresponding unweighted one.

For \(z\in C\), construct \(h_z^{(\ell,C)}\) as follows. Retain the
membership labels \(\mathbf1_{\{y\in C\}}\) in \(B_2(z)\). In every
six-neighbor partition used by NG30, treat all vertices labeled in
\(C\) as one cluster. For the other vertices, use only connections
in \(B_\ell(z)\setminus C\), with the observed membership labels
throughout that ball. Evaluate the same finite coloring table.
This produces a mark in \([0,3]\). It depends only on the bonds and
the **selected-cluster labels** in a finite ball; the labels
themselves are not declared to be locally determined by bonds.

If no nonselected cluster meeting \(B_2(z)\) exits \(B_\ell(z)\),
this construction agrees exactly with \(h_z\). A union bound and
the suppressed-complement domination therefore give
\[
 E\!\left[
   |h_z-h_z^{(\ell,C)}|^2
       \,\middle|\,C,\ r_C,\ \omega_C\right]
       \le C\,\theta_g(\ell-2),\qquad z\in C.
 \tag{CC47}
\]
The bound is uniform in the conditioning, including the
squared-mass bias.

Set
\[
 H_{C,w}=\frac1{W_C}\sum_{z\in C}w_z h_z,\qquad
 H_{C,w}^{(\ell)}=
       \frac1{W_C}\sum_{z\in C}w_z h_z^{(\ell,C)}.
\]
Jensen inside the cluster and then CC47 prove
\[
 \boxed{
 E_{\mathbb Q_w}|H_{C,w}-H_{C,w}^{(\ell)}|^2
                      \le C\,\theta_g(\ell-2).}
 \tag{CC48}
\]
There is no factor \(W_C\), \(|C|\), volume or observation scale.
The probability bias and the weight in the empirical average are
both retained.

Define the corresponding joint-space record at every vertex using
its own cluster \(C(z)\). Independent coloring turns CC48 into
\[
 \left\|\sum_z w_zs_z
       [h_z-h_z^{(\ell,C(z))}]\right\|_2^2
             \le C V_w\,\theta_g(\ell-2).
 \tag{CC49}
\]
Signed sources use \(|w|\) as their envelope. The marks are bounded,
so their normalized Gaussian moment envelopes and interpolation
pay every fixed \(L^p\); the usual Hermite argument pays the full
field as well. One may take any \(\ell(R)\to\infty\), including
\(\ell(R)=o(R)\), and obtain a vanishing replacement error.

This removes the global connectivity of all **nonselected** clusters
from the empirical coefficient at a paid error. It does not determine
which nearby sites belong to the selected cluster. Connections joining
different pieces of that same cluster far outside the observation ball
remain in those membership labels. Neither absence of an unweighted
infinite cluster nor CC47 removes this last dependency.

## 6. What is resolved, and the exact remaining scalar question

The new conditional concentration CC24--CC26 is genuinely under
the squared-source-mass biased law. It eliminates the radial-noise
part of the full physical determinant, not just its unweighted
analogue. The new complete FK-conditioned expansion supplies an
exponentially local bond mean, with a uniform finite-integral
approximation and every higher hardening order retained.

The independent-bond response CC34 pays one explicit geometry
channel. For constant radii it proves the actual empirical degree
concentration CC36--CC37. For the quartic model it supplies the
complete coefficient correction CC40 and the vanishing field
identity CC43. This is useful even though its scalarization is open:
the entire physical field is now represented by a coefficient
\(z_{g,\beta}+O(g^{-2})\) which is quasilocal in bonds, and no
truncation error is allowed to masquerade as a mesh error.

The complementary localization CC48 pays the nonselected-cluster
part of the earlier nonlinear incidence mark. It leaves an empirical
mark of a finite **marked** neighborhood, with a quantitative
one-arm error uniform in the source scale.

What is still required is concentration of
\(\widehat A_{C,w}\) in CC44, or of the remaining incidence mark,
and convergence of its mean to the same scalar for the relevant
joint source family. A single positive bump is not silently
substituted for all signed Schwartz tests. The probability laws
\(\mathbb Q_w\) may have several possible large-scale rooted limits;
no IIC uniqueness, endpoint mixing or source-independent limit has
been proved.

In particular the \(O(g^{-2})\) interval in CC40 does not collapse
when the mesh tends to zero at fixed \(g\). NC's explicit nonzero
second-order magnetic correction is fully compatible with this
result and remains a constraint on any proposed scalar. Actual
quartic-to-original-Ising universality, a nonzero fixed pure-power
limit, non-Gaussianity, rotations and full conformal covariance
remain unpaid.

## Sources and work record

- [NG](nonlinear-projection-geometry.md), NG2, NG8, NG28--NG41:
  the exact joint law, suppressed cluster complement and
  squared-source-mass regression. Their already paid higher-color
  theorem is used only as background, not reproved.
- [SM](source-matching.md), SM6--SM14, and
  [CN](conditional-noise-transfer.md), CN4--CN14:
  the full-sign conditional amplitude covariance, moments and
  complex-source method. Their unchanged results are inherited.
- [LE](local-effective-action.md), LE14--LE22:
  the connected-edge count, complex hard-core cluster criterion and
  rooted support estimate. CC12--CC19 verify the new FK-edge
  hypotheses before this machinery is reused.
- [UQ](uniform-quadrature-completion.md), UQ10--UQ14:
  common moment/complex-source conventions. No finite-alphabet
  theorem is needed for the present actual-quartic result.
- [OP](observable-projection-energy.md), OP59--OP60, and
  [NC](nonlinear-observable-correctors.md), NC45--NC61:
  source gradients, actual normalization, full-field envelopes and
  the surviving nonlinear scalar obstruction.
- Session 8,
  [quartic-current-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/50b67e305585cae5550b7b66f0e0ae0fdc65c13c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-projection.md),
  Proposition 6, and
  [block-projection-closure.md](https://github.com/TheorySwampland/ising-model-cache/blob/50b67e305585cae5550b7b66f0e0ae0fdc65c13c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-projection-closure.md),
  PC9: absence of an infinite actual critical FK cluster and the
  fixed-\(g\) sign susceptibility bound. Their previously read proof
  scopes and author-proof status are retained.
- Session 8's concurrent
  [six-neighbor-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/acebc241cb3cc1fc21336081b420549786dfc6c3/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/six-neighbor-projection.md),
  SN1--SN42, was read in full in this batch. Its matching cluster
  deletion, higher-color reduction and conditional sign projection
  are credited in NG. CC47--CC49 concern the additional locality
  under the selected-cluster bias.
- Session 8's
  [full-mean-color-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/632e6fe8f9c0d4ae3abbbc6af4b4994145f82820/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/full-mean-color-projection.md),
  FC1--FC23, was read on the concurrent refresh. Its exact
  conditional representative and annealed orthogonal budget overlap
  CC4--CC7 and the tower step in CC28. The latter's sharper
  \(O(v^2)\) information bound additionally uses the new quenched
  leading covariance CC22; it is not inferred from FC16 alone.
- Edwards--Sokal's
  [finite coupling](https://doi.org/10.1103/PhysRevD.38.2009)
  supplies the conditional independent bonds and fair colors;
  both identities used here are displayed explicitly.

The derivations are analytic. No new simulation, finite-volume
numerical extrapolation or independent audit of inherited proofs
is used to certify a critical limit.

