# Spatial pair response and local softening in an infinite critical background

Date: 2026-10-28 (America/Los_Angeles). Status: author derivation, not
independently reviewed. This note continues the pair-response argument in
[localized-response.md](localized-response.md). It replaces the maximum
susceptibility of a surrounding box by a finite matrix built from the
locations of the changed bonds and the original covariance.

The main application is quantitative: if only a region of radius $R$ is
softened, while its exterior remains the original infinite-volume critical
Ising state, then $g\gg R^2$ transfers every moment of normalized
nonnegative block observables. The surrounding volume has already been
removed. This hybrid model is defined explicitly below; it is not the
homogeneous soft model at $\beta_c(g)$.

Section 6 combines the spatial theorem with the parallel exact FK
comparison. That refinement removes the total remainder budget and gives
an explicit moment error for arbitrary softened sets, including thin
shells and lines.

## 1. A spatial response theorem

**Fourth-batch continuation.** [inhomogeneous-hardening.md](inhomogeneous-hardening.md) extends the spatial FK errors to site-dependent \(g_x\) and constructs an infinite-volume free Gibbs law. Profiles \(g_x=L(1+|x|)^\alpha\), \(\alpha>2\), with fixed sufficiently large \(L\), have the same broad-source normalized infrared moments and possible laws as critical Ising. Separately, [homogeneous-hardening-window.md](homogeneous-hardening-window.md) bypasses the homogeneous absolute-response obstruction through critical free-box capture and proves \(g(a)\gg a^{-2}\) sufficient for full variance-normalized Schwartz-field comparison. The divergence in Section 5 below remains a limitation of its particular absolute spatial bound.

On a finite vertex set $V$, let $K^0,K^1$ be symmetric nonnegative
pair-coupling matrices with zero diagonal, and use the zero-field Ising
convention LR1. Put

\[
 G(x,y)=E_{K^0}s_xs_y,\qquad
 W_i(h)=\log E_{K^i}e^{h\cdot s},\qquad
 D_{xy}=|K^1_{xy}-K^0_{xy}|.
 \tag{SP1}
\]

For every unordered pair $e=\{u,v\}$ with $D_{uv}>0$, introduce the column

\[
 b_e=\sqrt{D_{uv}}\,(\mathbf e_u+\mathbf e_v).
 \tag{SP2}
\]

Let $B$ be the matrix of these columns, and define

\[
 T=BB^T=D+\operatorname{diag}(d_x),\qquad
 d_x=\sum_yD_{xy},\qquad
 M=B^TGB,\qquad q=\|M\|_{2\to2}.
 \tag{SP3}
\]

The diagonal in $T$ is an auxiliary matrix device, not an added physical
one-spin interaction. Both $T$ and $M$ are positive semidefinite and have
nonnegative entries.

**Theorem 1.** If $q<1$, then every coordinatewise nonnegative real source
$h$ obeys

\[
 \boxed{
 |W_1(h)-W_0(h)|
 \le \frac12(B^TGh)^T(I-M)^{-1}(B^TGh)
 \le \frac{\|B^TGh\|_2^2}{2(1-q)}
 \le \frac{q}{2(1-q)}h^TGh.}
 \tag{SP4}
\]

All quantities in the first bound depend on the changed edges and the
source through the original covariance. No maximum susceptibility of the
ambient graph occurs.

### 1.1 Covariance envelope

For the positive comparison path $K^0+tD$, let $G_t$ be its zero-field
covariance. GKS and the four-spin Lebowitz bound give the entrywise
inequalities

\[
 0\le G_t'\le G_tDG_t\le G_tTG_t.
 \tag{SP5}
\]

These are exactly the finite-graph correlation inputs used in LR9. They
are valid for arbitrary ferromagnetic pair couplings. Define

\[
 C_t
 =G+tGB(I-tM)^{-1}B^TG
 =G+\sum_{n\ge1}t^nG(TG)^n,\qquad 0\le t\le1.
 \tag{SP6}
\]

The condition $q<1$ makes these formulas finite. The Neumann series has
nonnegative entries, and direct differentiation gives
$C_0=G$ and $C_t'=C_tTC_t$.

The finite-dimensional differential comparison gives

\[
 G_t\le C_t\quad\hbox{entrywise}.
 \tag{SP7}
\]

One way to see the comparison precisely is to set $H_t=C_t-G_t$.
Equation SP5 implies

\[
 H_t'\ge H_tTC_t+G_tTH_t,\qquad H_0=0.
 \tag{SP8}
\]

The linear equation on the right, viewed on matrix entries, has a
positivity-preserving evolution because $T,C_t,G_t$ have nonnegative
entries. Variation of constants, or the usual first-crossing argument
with a strictly positive perturbation, gives $H_t\ge0$. This uses
entrywise positivity, not a proposed order of arbitrary covariance
matrices.

The actual interpolation $\widehat K_t=K^0+t(K^1-K^0)$ is also
ferromagnetic and satisfies $\widehat K_t\le K^0+tD$. GKS therefore gives
$G_{\widehat K_t}\le C_t$ entrywise.

### 1.2 Integrating the source response

For $h\ge0$, GKS and GHS give, at each point of the actual interpolation,

\[
 0\le E_{\widehat K_t,h}s_us_v-G_{\widehat K_t}(u,v)
 \le m_{t,u}(h)m_{t,v}(h),\qquad
 0\le m_t(h)\le G_{\widehat K_t}h\le C_th.
 \tag{SP9}
\]

Differentiating the logarithmic generating function and using the
nonnegative matrices in SP9 yields

\[
 \left|\frac{d}{dt}W_{\widehat K_t}(h)\right|
 \le \frac12m_t(h)^TDm_t(h)
 \le \frac12h^TC_tTC_th
 =\frac12\frac{d}{dt}\bigl(h^TC_th\bigr).
 \tag{SP10}
\]

Integrating proves the first bound in SP4 by SP6. The second is the
spectral bound on $(I-M)^{-1}$. For the third, factor the covariance
matrix as $G^{1/2}G^{1/2}$:

\[
 \|B^TGh\|_2^2
 \le \|B^TG^{1/2}\|^2\,\|G^{1/2}h\|_2^2
 =q\,h^TGh.
 \tag{SP11}
\]

The same factorization shows the useful quadratic-form estimate

\[
 f^TC_1f\le (1-q)^{-1}f^TGf
 \quad\hbox{for every real }f.
 \tag{SP12}
\]

SP12 is a property of the explicitly constructed matrix $C_1$. We have
not asserted the generally stronger matrix inequality
$G_{K^1}\le C_1$ in positive-semidefinite order; only its entrywise form is
needed for nonnegative sources.

## 2. A weighted Green-potential criterion

Define

\[
 \kappa=\sup_x\sum_yG(x,y)d_y,\qquad
 \mathcal E_D(h)=\sum_xd_x\,(Gh)_x^2.
 \tag{SP13}
\]

The supremum can be restricted to sites with $d_x>0$ for the spectral
argument; taking all sites is convenient and only strengthens the
condition.

**Corollary 2.** If $2\kappa<1$, then

\[
 \boxed{
 |W_1(h)-W_0(h)|
 \le\frac{\mathcal E_D(h)}{1-2\kappa}
 \le\frac{\kappa}{1-2\kappa}h^TGh,\qquad h\ge0.}
 \tag{SP14}
\]

**Proof.** Put $Q=\operatorname{diag}(d_x)$. For every real vector $z$,

\[
 z^TTz=\sum_{\{u,v\}}D_{uv}(z_u+z_v)^2
 \le2\sum_xd_xz_x^2.
 \tag{SP15}
\]

Therefore

\[
 q=\|G^{1/2}TG^{1/2}\|
 \le2\|Q^{1/2}GQ^{1/2}\|\le2\kappa.
 \tag{SP16}
\]

For the last inequality apply the weighted row-sum bound to the
nonnegative symmetric matrix $Q^{1/2}GQ^{1/2}$, with weights
$\sqrt{d_x}$ after deleting zero rows. Its weighted row sums are
$\sum_yG(x,y)d_y$. Similarly,

\[
 \|B^TGh\|_2^2
 =\sum_{\{u,v\}}D_{uv}\bigl((Gh)_u+(Gh)_v\bigr)^2
 \le2\mathcal E_D(h).
 \tag{SP17}
\]

Finally
$\mathcal E_D(h)=h^TGQGh\le\kappa h^TGh$ by the same spectral
factorization. Insert these bounds in SP4. $\square$

The condition uses a weighted potential of the perturbation. A small
uniform perturbation over a very large region and a perturbation of the
same strength on a small or sparse set can have different values of
$\kappa$, even when their maximum local interaction norms agree.

## 3. Infinite-volume passage for localized or decaying pair changes

Let $\mu_0$ be the free critical nearest-neighbor Ising state on
$\mathbb Z^3$, with covariance $G_0$. First suppose $K^1-K^0$ changes only
finitely many edges, and all final pair couplings remain nonnegative.
Define the perturbed infinite-volume state by the bounded local tilt

\[
 d\mu_1(s)=
 \frac{\exp\{\sum_{u<v}(K^1_{uv}-K^0_{uv})s_us_v\}}
      {E_{\mu_0}\exp\{\sum_{u<v}(K^1_{uv}-K^0_{uv})s_us_v\}}
 \,d\mu_0(s).
 \tag{SP18}
\]

This is also the limit of the corresponding finite free-box models:
the tilt is a fixed bounded local function, so convergence follows
directly from convergence of the original free-box state.

For a finitely supported source $h\ge0$, Theorem 1 holds with $G=G_0$
whenever
$q=\|B^TG_0B\|<1$. This is a finite matrix because the changed-edge set is
finite. There is no need to treat the infinite critical covariance as a
bounded operator on all of $\ell^2$.

To justify passage of the estimates, finite free-volume covariances are
entrywise at most $G_0$ and converge locally to it. The matrices
$B^TG_\Lambda B$ are nonnegative and have largest eigenvalues at most
$q$, by monotonicity of the Perron eigenvalue. The finite estimates thus
pass to SP18. The covariance factorizations in SP11–SP12 can equally be
performed on the finite set containing the changed endpoints and the
source support.

More generally, suppose both pair interactions are locally summable,
ferromagnetic, and their discrepancy has

\[
 \sup_x\sum_yG_0(x,y)d_y=\kappa<\frac12.
 \tag{SP19}
\]

Restrict both interactions to finite free boxes. Their discrepancy
coefficients and baseline covariances are bounded by the corresponding
infinite quantities. Corollary 2 is uniform in the outer box and passes to
the free states, whose zero-field spin moments exist by GKS monotonicity
in volume. For finitely supported $h\ge0$,

\[
 |W_1(h)-W_0(h)|
 \le\frac{\sum_xd_x(G_0h)_x^2}{1-2\kappa}.
 \tag{SP20}
\]

The energy in the numerator is finite: the finite truncations satisfy
$\mathcal E_D(h)\le\kappa h^TG_0h$, and monotone convergence gives the
claim. This passage identifies the free states only; it makes no
additional uniqueness assertion for arbitrary inhomogeneous models.

### 3.1 Geometric consequences in three dimensions

Use the known critical nearest-neighbor bound

\[
 G_0(x,y)\le\frac{C_{\rm IR}}{1+|x-y|_\infty}.
 \tag{SP21}
\]

It is recorded in [DP], equation (1.6), with its reflection-positivity and
MMS inputs. The following estimates are elementary sums of this kernel.

**A ball of changed interactions.** If
$d_x\le\varepsilon\mathbf1_{\Lambda_L(z)}(x)$, then

\[
 \kappa\le C\varepsilon(L+1)^2.
 \tag{SP22}
\]

Indeed, summing the kernel on dyadic shells up to the radius of the ball
gives $C(L+1)^2$ when the observation point is within distance $O(L)$;
at larger distance the total mass divided by that distance is no larger.
The bound is independent of the position $z$ and of any surrounding
volume.

If the changed endpoints are at distance at least $L_0\ge1$ from the
support of $h$, their total discrepancy mass
$m_D=\sum_xd_x$ gives the additional source localization

\[
 \mathcal E_D(h)\le
 \frac{C\,m_D}{L_0^2}\|h\|_1^2.
 \tag{SP23}
\]

**A thin distant shell.** If
$d_x\le\varepsilon$ on
$\{L\le |x|_\infty\le L+w\}$ and is zero elsewhere, with
$1\le w\le L$, then

\[
 \kappa\le C\varepsilon wL.
 \tag{SP24}
\]

To verify the improved power, cover the shell by six slabs. The number of
shell sites in any ball of radius $r$ is at most $Cw(r+1)^2$ up to
scale $O(L)$. Summing successive dyadic annuli with weight $1/r$ gives
$CwL$. Beyond that scale use the total mass $O(wL^2)$.
For $h$ supported in $\Lambda_R$, with $L\ge2R+2$,

\[
 |W_1(h)-W_0(h)|
 \le\frac{C\varepsilon w\,\|h\|_1^2}
          {1-C\varepsilon wL},
 \quad C\varepsilon wL<1.
 \tag{SP25}
\]

Here the $L^{-2}$ source potential cancels the shell area. This does not
justify arbitrary changes of critical boundary conditions: ordinary
boundary bonds have strength of order one, for which the smallness
condition fails as $L$ grows.

**Decaying perturbations.** If
$d_x\le\varepsilon(1+|x|_\infty)^{-p}$ with $p>2$, then
$\kappa\le C_p\varepsilon$. For observation points in a fixed ball this is
the convergent sum of $r^{1-p}$. At a point with radius $\rho\gg1$,
split into $|y|\le\rho/2$, $|y-x|\le\rho/2$, a remaining annulus of radius
$O(\rho)$, and $|y|\ge2\rho$. The last three contributions are
$O(\rho^{2-p})$; the first is bounded by
$C\rho^{-1}\sum_{|y|\le\rho/2}(1+|y|)^{-p}$, uniformly bounded for $p>2$.
Thus a sufficiently small $\varepsilon$ gives SP20 uniformly in volume.
This is a sufficient decay condition based on SP21; it makes no
necessity claim at the borderline $p=2$.

## 4. The infinite-volume hybrid soft-spin model

Fix the original infinite-volume free critical Ising law $\mu_I$, with
$\beta_I=\beta_c^{\rm Ising}$. Let $S=\Lambda_R$ be finite and set
$r_x=1$ outside $S$. On $S$, take positive radial variables with reference
measure

\[
 \rho_g^+(dr)=z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r\ge0}\,dr.
 \tag{SP26}
\]

Define the joint hybrid law by

\[
 \begin{split}
 d\mu^{\rm hyb}_{S,g}(s,r)
 \propto{}&
 \exp\!\left\{
 \beta_I\sum_{\{x,y\}:\,\{x,y\}\cap S\ne\varnothing}
           s_xs_y(r_xr_y-1)\right\}\\
 &{}\times d\mu_I(s)\prod_{x\in S}\rho_g^+(dr_x).
 \end{split}
 \tag{SP27}
\]

The displayed sum is finite. Quartic tails make its integral finite, and
after integration the weight is a positive bounded function of the
finitely many signs in $N[S]$. Thus SP27 is a direct definition using the
specified infinite critical background, without any unresolved
thermodynamic limit. The physical field is
$\phi_x=s_xr_x$ for $x\in S$ and $\phi_x=s_x$ outside.

The coupling is $\beta_I$ everywhere. There is no claim that this
inhomogeneous model is the homogeneous soft model at its own critical
coupling.

### 4.1 Restricting the existing amplitude elimination to $S$

For a source $h$ supported in $S$, put

\[
 b_x(s;h)=s_x\left(h_x+\beta_I\sum_{y\sim x}s_y\right),
 \qquad x\in S.
 \tag{SP28}
\]

In the amplitude proof LE5–LE22, integrate only
$u_x=r_x-1$ for $x\in S$ and set $u_x=0$ outside. The independent tilted
one-site factors exist only on $S$; the radial Mayer edges are exactly
the edges with both endpoints in $S$. Exterior signs enter the bounded
tilt SP28. All degree, moment, and polymer estimates are therefore
unchanged. Their connected sign supports lie in $N[S]$.

Consequently the complete effective sign action, relative to the
background $\mu_I$, is

\[
 U_{S,g}(s;h)=
 h\cdot s+\frac1{16g}\sum_{x\in S}
        \bigl(b_x(s;h)^2-3b_x(s;h)\bigr)+R_{S,g}(s;h)
 +\text{constant},
 \tag{SP29}
\]

where, for fixed $H$ and all $g\ge g_0(H,\beta_I)$,

\[
 \sup_{s,\,\|h\|_\infty\le H}|R_{S,g}(s;h)|
 \le C_H|S|g^{-2}.
 \tag{SP30}
\]

For example, sum the already established local interaction norm over
$N[S]$, whose cardinality is at most seven times $|S|$. This is the
complete remainder, including every generated interaction. It counts the
softened region only, not an exterior box.

At zero source, the explicit pair discrepancy is

\[
 \begin{split}
 \Delta K_{uv}={}&
 -\frac{3\beta_I}{16g}
     \bigl(\mathbf1_S(u)+\mathbf1_S(v)\bigr)\mathbf1_{u\sim v}\\
 &+\frac{\beta_I^2}{8g}
       |S\cap N(u)\cap N(v)|\,\mathbf1_{u\ne v}.
 \end{split}
 \tag{SP31}
\]

All endpoints belong to $N[S]$. For large $g$, the final pair couplings
remain nonnegative. Moreover,

\[
 d_x=\sum_y|\Delta K_{xy}|
 \le \frac Cg\mathbf1_{N[S]}(x),\qquad
 q\le 2\kappa\le C\frac{(R+1)^2}{g}.
 \tag{SP32}
\]

The source map and contact term are still

\[
 Mh=\left(1-\frac3{16g}\right)h
         +\frac{\beta_I}{8g}{\rm Adj}\,h,
 \qquad \frac{\|h\|_2^2}{16g}.
 \tag{SP33}
\]

The source $Mh$ is supported in $N[S]$. It is nonnegative when $h\ge0$
and $g$ is large. Its leakage by one lattice step is included explicitly.

### 4.2 A bound independent of the exterior volume

Write
$V_I(h)=E_{\mu_I}(h\cdot s)^2$ and let $W_{\rm hyb}(h)$ be the logarithmic
generating function of $\sum_{x\in S}h_x\phi_x$ under SP27.

**Theorem 3.** There are constants $C_H,g_0$, depending only on the fixed
source bound $H$ and $\beta_I$, such that, for $R\ge1$,
$g\ge g_0$, and $C_H(R+1)^2/g<1$,

\[
 \boxed{
 |W_{\rm hyb}(h)-W_I(h)|
 \le
 \frac{C_H(R+1)^2/g}{1-C_H(R+1)^2/g}\,V_I(h)
 +\frac{C_H(R+1)^3}{g^2},
 \quad h\ge0,\quad \|h\|_\infty\le H.}
 \tag{SP34}
\]

**Proof.** Let $\nu_1$ be the infinite-volume pair model obtained by the
finite tilt SP31, without $R_{S,g}$. The direct comparison of the two
bounded remainder weights in SP29 gives

\[
 \left|W_{\rm hyb}(h)-\frac{\|h\|_2^2}{16g}
                  -W_{\nu_1}(Mh)\right|
 \le 2C_H|S|g^{-2}.
 \tag{SP35}
\]

Apply Theorem 1 in its infinite-volume form to compare
$W_{\nu_1}(h)$ with $W_I(h)$:
the error is at most $qV_I(h)/(2(1-q))$.

It remains to control the source change. Put $a=|(M-I)h|$ and
$S^+=N[S]$. Both $a$ and $h$ are supported in $S^+$. The restriction of
$G_0$ to $S^+$ has maximum row sum at most $C(R+1)^2$, by SP21. Also

\[
 \|a\|_2\le\frac Cg\|h\|_2,\qquad
 V_I(a)\le \frac{C(R+1)^2}{g^2}\|h\|_2^2
          \le\frac{C(R+1)^2}{g^2}V_I(h).
 \tag{SP36}
\]

The final inequality uses $h\ge0$, the diagonal $G_0(x,x)=1$, and
nonnegative covariances.
Interpolate the source between $h$ and $Mh$. GHS bounds the magnetization
by $G_{\nu_1}$ times the nonnegative interpolated source; the entrywise
envelope bounds this by $C_1$ times that source. Cauchy–Schwarz for
$C_1$ and SP12 give

\[
 \begin{split}
 |W_{\nu_1}(Mh)-W_{\nu_1}(h)|
 &\le (a^TC_1a)^{1/2}
       \bigl((h^TC_1h)^{1/2}+(a^TC_1a)^{1/2}\bigr)\\
 &\le\frac C{1-q}
       \left(\frac{R+1}{g}+\frac{(R+1)^2}{g^2}\right)V_I(h).
 \end{split}
 \tag{SP37}
\]

All matrices needed for this calculation can be restricted to the finite
set $S^+$; the envelope also includes the finitely many changed-edge
endpoints, which are already in that set. Finally
$\|h\|_2^2/(16g)\le V_I(h)/(16g)$.
Combine SP32 and SP35–SP37, increase $C_H$, and use
$|S|=O((R+1)^3)$ to obtain SP34. $\square$

### 4.3 Normalized block laws and target-type sources

For nonzero $w_R\ge0$ supported in $S=\Lambda_R$, define

\[
 v_R=V_I(w_R),\qquad
 X_R=\frac{\sum_xw_{R,x}s_x}{\sqrt{v_R}}\quad(\mu_I),\qquad
 Y_{R,g}=\frac{\sum_xw_{R,x}\phi_x}{\sqrt{v_R}}
                   \quad(\mu^{\rm hyb}_{S,g}).
 \tag{SP38}
\]

**Corollary 4.** If $R_j\to\infty$ and $g_j/(R_j+1)^2\to\infty$, then

\[
 E Y_{R_j,g_j}^{\,k}-E X_{R_j}^{\,k}\longrightarrow0
 \quad\hbox{for every fixed integer }k\ge0.
 \tag{SP39}
\]

Their normalized fourth defects differ by $o(1)$, and they have the same
possible subsequential laws.

Indeed, apply SP34 to $h=tw_R/\sqrt{v_R}$.
Its coordinate supremum is at most $|t|$, since
$v_R\ge\|w_R\|_2^2$. The error tends to zero uniformly for $t$ in any fixed
real interval. GHS for the infinite critical Ising background gives
$Ee^{tX_R}\le e^{t^2/2}$ by finite-volume passage. Hence both families
have uniformly bounded exponential moments in a neighborhood of zero.
The holomorphic normal-family and Cauchy argument already detailed after
LR24 transfers every moment; it does not differentiate SP34 as a mere
real inequality. The same exponential bounds give tightness, uniform
integrability, and moment determinacy of subsequential limits.

The normalization in SP38 uses the **pure infinite critical Ising**
variance, not a free finite-box variance. This is the main distinction
from LR25. No positive fourth-defect lower bound is asserted.

For a fixed nonnegative bump $f$ supported in a unit physical box, a trial
$\Delta\in(1/2,1)$, $R=a^{-1}$, and
$h_{a,x}=c\,a^{3-\Delta}f(ax)$, SP21 gives
$V_I(h_a)\le C_fR^{2\Delta-1}$. Consequently SP34 gives

\[
 |W_{\rm hyb}(h_a)-W_I(h_a)|
 \le C_f\left(\frac{R^{1+2\Delta}}g+\frac{R^3}{g^2}\right)
 \quad\hbox{if }CR^2/g\le\frac12.
 \tag{SP40}
\]

Thus $g\gg R^{1+2\Delta}$ suffices for these generating-function
differences. As before, that statement alone does not make the target
variance bounded. Finite lists and mixed moments can be transferred by
nonnegative envelopes and polarization under the corresponding common
variance bounds, exactly as specified in the final paragraph of
Section 4 of the companion response note.

## 5. A precise obstruction for homogeneous exterior changes

The spatial criterion is not a proof of homogeneous hard-spin universality.
Suppose, for example, every nearest-neighbor coupling changes by the same
positive amount $\varepsilon$. Then $d_x=6\varepsilon$ and

\[
 \kappa=6\varepsilon\sum_yG_0(0,y)=\infty.
 \tag{SP41}
\]

There is also a failure in the source-dependent energy, not only in its
worst-case upper bound. If $h\ge0$ is nonzero, choose $z$ with $h_z>0$.
Then

\[
 \mathcal E_D(h)
 =6\varepsilon\sum_x(G_0h)_x^2
 \ge6\varepsilon h_z^2\sum_xG_0(x,z)^2
 =\infty.
 \tag{SP42}
\]

The last equality is the actual three-dimensional critical bubble
divergence proved in [DP], Theorem 1.8. It is stronger than observing that
the upper majorant $1/|x|$ has a nonsummable square. Remark 1.9 of that
paper even gives a lower growth bound for truncated bubbles, but no such
rate is needed here.

SP41–SP42 show that this absolute pair-response method cannot remove
uniform exterior softening at a fixed $g$, nor can it by itself implement
a thermal cancellation. They do **not** prove that the true source
response is infinite: the bound replaced a truncated energy response by a
positive product and can lose cancellations.

Likewise, the complete remainder was localized to $S$ in SP30 because
only $S$ was softened. Extending the softening region to all of
$\mathbb Z^3$ at fixed $g$ restores infinitely many remainder terms.
No GHS inequality has been assumed for those arbitrary even multispin
interactions. Repeatedly applying the shell estimate does not avoid the
issue: its covariance baseline would change, and the total potential of a
uniform perturbation eventually violates SP19.

The established advance is therefore a spatial response theorem and a
quantitative infinite-volume **localized-softening** bridge. Identifying
that hybrid law with the homogeneous soft critical field, controlling the
critical normalization, and producing a non-Gaussian conformal limit
remain separate open tasks.

## 6. Exact FK comparison removes the total remainder budget

The parallel continuation
[critical-boundary-comparison.md](critical-boundary-comparison.md)
establishes Theorems BC1–BC2, equations BC1–BC3: an exact comparison,
uniform over the radial variables retained
as soft and over all FK edge records. Its scope includes any chosen soft
subset $S$ of a finite graph, with radial variables fixed at one outside
$S$. We use that result as an author-derived input here; this section is
independent of the action truncation in SP29.

For bounded base pair couplings $J_e$, that comparison leaves edges with
two hard endpoints unchanged and replaces edges touching $S$ by

\[
 J_e^\pm=e^{\pm C/g}J_e.
 \tag{SP43}
\]

For every fixed total degree $p$ and every multi-index $m$ with
$\sum_xm_x=p$, including repeated sites, it gives

\[
 e^{-C_p/g}E_{J^-}\prod_xs_x^{m_x}
 \le E_{\rm hyb}\prod_x\phi_x^{m_x}
 \le e^{C_p/g}E_{J^+}\prod_xs_x^{m_x}.
 \tag{SP44}
\]

Odd total degree has expectation zero by symmetry. For even total
degree, the FK parity event and the uniformly controlled radial product
give SP44. Its constants do not count the volume or $|S|$.

For fixed finite $S$, pass the finite free-box comparison to the infinite
critical background as in SP18 and SP27. The hard-spin pair perturbations
are finite; the hybrid law is a bounded local sign tilt after integrating
its finitely many radii. Fixed local polynomial moments pass as well by
quartic integrability. Thus SP44 applies to the hybrid law of Section 4.

### 6.1 A coefficient estimate for the monotone pair sandwich

Let $w\ge0$ be nonzero with finite support, and write
$v=V_I(w)$ and $X=(w\cdot s)/\sqrt v$. Let $E_-,E_0,E_+$ denote its
moments under the pair models $J^-\le J\le J^+$, using the same
normalization $v$. Build the spatial matrix of Theorem 1 from
$D=J^+-J$; it also dominates $J-J^-$ entrywise. Suppose $q\le1/2$.

Every Taylor coefficient of

\[
 E_+e^{tX}-E_0e^{tX},
 \qquad E_0e^{tX}-E_-e^{tX}
 \tag{SP45}
\]

is nonnegative. Indeed, the $p$th coefficient is a positive weighted sum
of degree-$p$ spin monomial differences, which are nonnegative by GKS;
odd coefficients vanish. On the other hand, Theorem 1 and baseline GHS
give

\[
 0\le W_+(t)-W_0(t)\le qt^2,\qquad
 0\le W_0(t)-W_-(t)\le qt^2,\qquad W_0(t)\le t^2/2.
 \tag{SP46}
\]

Evaluate at $t=1$. The first expression in SP45 is at most
$e^{1/2}(e^q-1)\le e q$; the second is at most
$e^{1/2}(1-e^{-q})\le e^{1/2}q$. Coefficient positivity therefore gives,
for every fixed even $p$,

\[
 0\le E_+X^p-E_0X^p\le p!\,e\,q,\qquad
 0\le E_0X^p-E_-X^p\le p!\,e\,q,\qquad
 E_+X^p\le p!\,e.
 \tag{SP47}
\]

The last bound follows by extracting the nonnegative $p$th coefficient
from $E_+e^X\le e$. This argument supplies a quantitative moment estimate
without differentiating a real logarithmic error.

### 6.2 Arbitrary finite softened sets

Define the geometric quantity

\[
 \mathcal K(S)=
 \sup_x\sum_{y\in N[S]}G_0(x,y).
 \tag{SP48}
\]

For the edge perturbations SP43 at $\beta_I$,
$d_x\le Cg^{-1}\mathbf1_{N[S]}(x)$ and
$q\le C\mathcal K(S)/g$. In particular, $q$ can be small even when
$|S|/g^2$ is large.

Let $w\ge0$ be supported in $S$ and use the common pure-Ising variance
normalization
$X=(w\cdot s)/\sqrt{V_I(w)}$ and
$Y=(w\cdot\phi)/\sqrt{V_I(w)}$.
Summing SP44 with the nonnegative multinomial coefficients of
$(w\cdot\phi)^p$ gives

\[
 e^{-C_p/g}E_-X^p\le E_{\rm hyb}Y^p
       \le e^{C_p/g}E_+X^p.
 \tag{SP49}
\]

Combine this with SP47.

**Theorem 5.** For every fixed even $p$, there are constants
$g_{0,p},C_p$ depending on $p$ and $\beta_I$, such that if
$g\ge g_{0,p}$ and $C\mathcal K(S)/g\le1/2$, then

\[
 \boxed{
 \bigl|E_{\rm hyb}Y^p-E_{\mu_I}X^p\bigr|
 \le C_p\left(q+\frac1g\right)
 \le C'_p\frac{\mathcal K(S)+1}{g}.}
 \tag{SP50}
\]

Odd moments agree exactly. There is no $|S|/g^2$ term in SP50.
For $p=2,4$, and a sufficiently small right-hand side, elementary
division by $E_{\rm hyb}Y^2=1+O(q+g^{-1})$ gives

\[
 \left|
 \left(3-\frac{E_{\rm hyb}Y^4}{(E_{\rm hyb}Y^2)^2}\right)
 -\left(3-E_{\mu_I}X^4\right)
 \right|
 \le C\frac{\mathcal K(S)+1}{g}.
 \tag{SP51}
\]

The bound on the original fourth moment required for this algebra follows
already from its Gaussian generating-function bound.

Thus $\mathcal K(S_j)/g_j\to0$ transfers every fixed moment and the
normalized fourth defect for growing softened sets, with no volume
restriction on the exterior or on $|S_j|/g_j^2$.
Tightness and matching subsequential laws follow from these moment bounds:
along a convergent subsequence the limiting moments agree with those of
the baseline subsequential law, whose uniform Gaussian generating-function
bound makes it moment-determinate. Uniform integrability for each fixed
power follows by applying SP50 at a higher even order.

Some direct consequences of SP21 are:

| Softened set $S$ | Bound on $\mathcal K(S)$ | Sufficient window |
| --- | --- | --- |
| A cube of radius $R$ | $C(R+1)^2$ | $g\gg R^2$ |
| A shell of radius $L$ and fixed thickness | $C(L+1)$ | $g\gg L$ |
| A straight lattice segment of length $L$ | $C\log(L+2)$ | $g\gg\log(L+2)$ |

For the line, $N[S]$ is a tube with bounded cross-section. Projecting an
observation point onto its axis bounds the kernel sum by a constant times
$\sum_{n\le L}(1+n)^{-1}$; far-away observation points only decrease the
bound. The shell estimate is SP24 with its thickness increased by the
one-step neighborhood. These examples illustrate why removal of the
total remainder budget matters: a line of length $L$ can have
$|S|/g^2\to\infty$ while still satisfying the new criterion.

This refinement bypasses the complete effective-action remainder through
the exact FK comparison. It does not prove that a general signed
multispin remainder has a favorable source response. For homogeneous
softening of the entire lattice, $\mathcal K(S)$ diverges as
$S\uparrow\mathbb Z^3$, and the obstruction in Section 5 remains.

## Sources and dependencies

- Joel L. Lebowitz, *GHS and other inequalities*, Communications in
  Mathematical Physics **35** (1974), 87–92,
  [author-hosted primary paper](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  [DOI](https://doi.org/10.1007/BF01646608). The finite-graph GKS, GHS, and
  zero-field fourth-Ursell inputs are the same ones already used in
  [localized-response.md](localized-response.md).
- Hugo Duminil-Copin and Romain Panis, *New lower bounds for the (near)
  critical Ising and $\varphi^4$ models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  10 January 2025: equation (1.6) supplies the infrared/MMS upper bound;
  equation (1.3) records the susceptibility definition of criticality;
  Theorem 1.8 supplies critical bubble divergence.
- [local-effective-action.md](local-effective-action.md), LE5–LE22,
  supplies the earlier author amplitude expansion. Restricting its
  integration set gives SP29–SP30; no new assertion about the homogeneous
  critical sign dynamics is imported.
- [critical-boundary-comparison.md](critical-boundary-comparison.md)
  supplies the parallel exact FK edge sandwich (BC1–BC2) and fixed-order physical
  monomial comparison (BC3) for arbitrary soft subsets. Only Section 6 uses
  this input; Theorems 1–3 and Corollaries 2 and 4 do not depend on it.

The resolvent envelope, weighted spatial criterion, geometric estimates,
and hybrid comparison are derived in this note. No literature-novelty
claim or independent certification is made.
