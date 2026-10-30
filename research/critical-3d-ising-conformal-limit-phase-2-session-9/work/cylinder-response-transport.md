# Lipschitz magnetic cylinders, transport measures, and retained Ward scores

Date: 2026-10-29 (America/Los_Angeles). Sixteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete entry, fixed problem and repository guide were read.
These are author-level exploratory derivations, without independent
review, formal certification, or a literature-priority claim.

## 1. A bounded-gradient cylinder theorem

Work in the prescribed critical free nearest-neighbor hard-spin
Ising state. Retain the original normalization and M0 consequences:
\[
\Phi_R(f)=b_R\sum_xf(x/R)\sigma_x,\qquad
b_R^2R^3\chi(R)\le C_M,\qquad
cR^{4/3}\le\chi(R)\le CR^2.
\tag{CY1}
\]
In particular \(b_R^2R^4\le CR^{-1/3}\).
Fix real Schwartz functions \(f_1,\ldots,f_m,g\), a fixed
local polynomial \(O\) odd under reflection in coordinate \(j\),
and arbitrary masks \(|\eta_{R,u}|\le1\). No global spin-flip
parity of \(O\) is required. Put
\[
X_R=(\Phi_R(f_1),\ldots,\Phi_R(f_m)),\qquad
V_R^\eta(O,g)=Rb_R\sum_u\eta_{R,u}g(u/R)O_u .
\]
The sums are bounded random variables at each fixed \(R\).
Reflection gives \(\mu O_u=0\).

For every \(F:\mathbb R^m\to\mathbb C\) of class \(C^1\)
with bounded first derivatives,
\[
\boxed{
\left|\mu[V_R^\eta(O,g)F(X_R)]\right|
 \le\sum_{\ell=1}^m C_{O,g,f_\ell,M}
                         \|\partial_\ell F\|_\infty .}
\tag{CY2}
\]
The constants are independent of \(R\), the bounded mask,
and \(F\). They are uniform on bounded sets of the specified
Schwartz seminorms. Globally bounded \(F\) is not required:
bounded gradient permits at most linear growth, which causes
no difficulty at a fixed mesh or under the magnetic moment
budget.

In particular,
\[
\boxed{
\left|\mu[V_R^\eta(O,g)e^{it\cdot X_R}]\right|
 \le\sum_\ell C_{O,g,f_\ell,M}|t_\ell|,
 \qquad t\in\mathbb R^m.}
\tag{CY3}
\]
This is uniform for all frequencies. The companion
[reflected-source geometry note][RSG] proves CY3 directly
and also controls complex neighborhoods. CY2 is stronger
than a Fourier-integral norm estimate: it applies directly
to every globally Lipschitz cylinder.

The theorem bounds an insertion's response. It does not
prove tightness of \(V_R^\eta\) as a random variable, a
full magnetic-moment theorem, or a descendant coefficient.

## 2. A root-color flip gives the derivative exactly

The finite folding and FK coloring are those of [DP],
DP3--DP11. First fix a center \(u\), a reflection-symmetric
free box, finite magnetic source supports, and finitely
many centers in the eventual sum. Conditional on the
disagreement graph and the agreement/plane signs, its
minus-cluster colors \(\varepsilon_C\) are independent
symmetric signs. The magnetic vector is
\[
X=B+\sum_C\varepsilon_Cc_C,\qquad
c_{C,\ell}
 =b_R\sum_{y\in C}
 [f_\ell((u+y)/R)-f_\ell((u+\theta y)/R)].
\tag{CY4}
\]
The offset \(B\) contains all agreement and reflection-plane
contributions. It is fixed while a minus-cluster color is
flipped. Thus the complete reflection-even part of every
source is retained, regardless of its size.

Conditionally,
\[
O_u=\sum_{\substack{S\text{ a cluster set}\\|S|\text{ odd}}}
                   \alpha_S\varepsilon_S,\qquad
\sum_S|\alpha_S|\le L_O,
\]
where \(L_O\) is the fixed physical-spin Walsh coefficient
budget from DP5. Every cluster in a nonzero \(S\) meets the
fixed reflected local support \(W_+\). The coefficients
may depend on the graph and agreement signs; they do not
depend on the minus colors.

Choose one cluster \(C(S)\in S\), by a deterministic rule.
Color-flip invariance gives the exact identity
\[
\begin{split}
\mathbb E_\varepsilon[\varepsilon_S F(X)]
 &=\tfrac12\mathbb E_\varepsilon[
    \varepsilon_S\{F(X)-F(X-2\varepsilon_Cc_C)\}]\\
 &=\sum_\ell c_{C,\ell}
    \mathbb E_\varepsilon\!\left[
     \varepsilon_S\varepsilon_C
     \int_0^1\partial_\ell F(X-2s\varepsilon_Cc_C)\,ds
                          \right].
\end{split}
\tag{CY5}
\]
Here \(C=C(S)\). No source expansion, Gaussian inequality
for a changed graph law, or higher-source truncation is used.

Let
\[
a_{C,\ell}
 =b_R\sum_{y\in C}
   |f_\ell((u+y)/R)-f_\ell((u+\theta y)/R)|,\qquad
W_{u,\ell}=\sum_{x\in W_+}a_{C_x,\ell},
\]
with an inactive root contributing zero. Repeated local
roots in one cluster only enlarge \(W\). Since
\(|c_{C,\ell}|\le a_{C,\ell}\), CY5 implies
\[
|\mathbb E_\varepsilon[O_uF(X)]|
 \le L_O\sum_\ell
                    W_{u,\ell}\|\partial_\ell F\|_\infty.
\tag{CY6}
\]

There is no exponential weight left in this estimate.
Average in the original folded graph law. The exact
finite identity for its root connection gives
\[
\mathbb E W_{u,\ell}
 =b_R\sum_{x\in W_+}\sum_{y_j>0}
 |f_\ell((u+y)/R)-f_\ell((u+\theta y)/R)|
                                      K(x,y),
\tag{CY7}
\]
after the controlled free-volume limit, where
\[
K(x,y)=\tfrac12[G(y-x)-G(y-\theta x)]\ge0.
\]
Only local spin correlations enter this limit. No
infinite FK conditional law is needed.

Define the explicit positive response budget
\[
\begin{split}
\Gamma_{R,\ell}:={}&L_O Rb_R^2
 \sum_u|\eta_{R,u}g(u/R)|\sum_{x\in W_+}\sum_{y_j>0}\\
 &|f_\ell((u+y)/R)-f_\ell((u+\theta y)/R)|K(x,y).
\end{split}
\tag{CY8}
\]
DP21--DP23 retain this smooth source difference before
estimation. Its positive weighted inner sum is at most
\(C_{x,f_\ell}(1+|u|/R)^M\chi(R)/R\).
The \(g\)-weighted outer sum is \(O(R^3)\). Consequently
\[
\Gamma_{R,\ell}\le
 C_{O,g,f_\ell}b_R^2R^3\chi(R)\le C_{O,g,f_\ell,M}.
\tag{CY9}
\]
CY6--CY9 prove CY2, with arbitrary masks. A comparison
of every fixed root with the unit dipole is available
from DP14 but is not necessary here: DP23 already treats
each of the finitely many fixed roots directly.

### Limits and Lipschitz functions

For the finite source and center sums, first exhaust
reflection-symmetric free boxes separately for each center.
Finite-spin correlations determine CY7. Then approximate
each Schwartz source and root profile by smooth compact
cutoffs with uniformly bounded Schwartz seminorms.
At fixed \(R\), sampled source coefficients are absolutely
summable, so the magnetic vector converges uniformly in
the spin configuration. Bounded gradient makes \(F\)
uniformly continuous on the resulting bounded range.
The center sum converges absolutely at that fixed mesh.
CY9 supplies the uniform final bound.

A coordinatewise globally Lipschitz \(F\) follows by
mollification. Convolution preserves each coordinate
Lipschitz constant, and convergence is uniform on the
bounded magnetic range at fixed \(R\). Thus CY2 holds
with \(\|\partial_\ell F\|_\infty\) replaced by that
coordinate Lipschitz constant. No differentiability
of the physical probability law is required.

## 3. A bounded vector-measure representation, with its escape boundary

The segment identity does more than bound the response.
In the finite construction define signed measures by
pushing forward the weighted segments
\[
\begin{split}
d\nu_{R,\ell}(x)
={}&Rb_R\sum_u\eta_{R,u}g(u/R)\,
 \mathbb E\!\left[
 \sum_S\alpha_S\varepsilon_S\varepsilon_{C(S)}
                   c_{C(S),\ell}\right.\\
 &\left.\hspace{28mm}
 \times\int_0^1\delta_{X-2s\varepsilon_{C(S)}c_{C(S)}}(dx)\,ds
                         \right].
\end{split}
\tag{CY10}
\]
For real data these are real signed measures; complex masks
or coefficients give complex measures. Their total variations
satisfy \(\|\nu_{R,\ell}\|_{\rm TV}\le\Gamma_{R,\ell}\).

This representation can be passed through the preceding
finite limits without postulating an infinite cluster law.
At a fixed \(R\), every source vector and every flipped
source vector lies in the deterministic box
\[
|x_\ell|\le B_{R,\ell}:=
                 b_R\sum_y|f_\ell(y/R)|<\infty.
\]
Each segment stays in that same convex box. Weak compactness
of finite measures on this compact set gives a representing
limit. Source/center cutoff limits have the same support
bound and CY9 budget. Hence there exist measures with
\[
\boxed{
\mu[V_R^\eta(O,g)F(X_R)]
 =\sum_\ell\int\partial_\ell F(x)\,d\nu_{R,\ell}(x),
 \qquad\|\nu_{R,\ell}\|_{\rm TV}\le C_\ell .}
\tag{CY11}
\]
This holds for the \(C^1\) class above. The representing
measures need not be unique. In distribution notation,
the signed response measure is \(-\sum_\ell\partial_\ell\nu_{R,\ell}\).

Uniform total variation does not by itself give uniform
tightness of these transport measures as \(R\to\infty\).
For any sequence \(R_k\to\infty\), pass to a subsequence
on the one-point compactification of \(\mathbb R^m\).
Write the resulting vector measure as a finite-space
part \(\nu_\ell\) plus an atom \(\gamma_\ell\) at infinity.
For \(F(x)=q\cdot x+\varphi(x)\),
\(\varphi\in C_c^1(\mathbb R^m)\), CY11 then gives
\[
\begin{split}
\lim_k\mu[V_{R_k}^\eta F(X_{R_k})]
={}&\sum_\ell q_\ell
       [\nu_\ell(\mathbb R^m)+\gamma_\ell]\\
 &+\sum_\ell\int\partial_\ell\varphi\,d\nu_\ell.
\end{split}
\tag{CY12}
\]
The possible infinity mass is kept explicitly. This
is a finite-dimensional response compactness statement,
not a compatible full-field law or a random tensor limit.

A simple signed-measure example explains the distinction.
Let
\[
\rho_N=\frac{\delta_N-\delta_{-N}}{2N},\qquad
d\nu_N=\frac{\mathbf1_{[-N,N]}(x)}{2N}\,dx .
\]
Then \(\rho_N=-\partial\nu_N\), the CY2 Lipschitz budget
is one, and
\[
\widehat\rho_N(t)=i\sin(Nt)/N,\qquad
\int x\,d\rho_N=1,\qquad \int x^3\,d\rho_N=N^2.
\tag{CY13}
\]
The characteristic responses tend to zero but the first
moment does not; the third grows. This is a functional-
analytic limitation of the obtained bound, not an Ising
counterexample. In the present model, the original
magnetic Gaussian envelope does not by itself bound
the transport measure's signed, root-weighted tails.

## 4. Removing an entire odd-source slab for smooth cylinders

There is a stronger nonlinear consequence of the rooted
slab moment in [RSG, RSG14]. For each center retain the
complete even offset, and remove all odd-source coordinates
with \(0<y_j-u_j\le L\), at every transverse position.
Write the original and modified magnetic vectors as
\(X_{R,u}\) and \(X_{R,u}-Y_{R,u,L}\), respectively.
Initially \(X_{R,u}=X_R\), independently of the center;
the modified source is center dependent.

For \(F\in C^2\) with bounded first and second derivatives,
the complete response difference obeys
\[
\boxed{
\begin{split}
&\left|Rb_R\sum_u\eta_{R,u}g(u/R)\,
 \mu[O_u\{F(X_R)-F(X_R-Y_{R,u,L})\}]\right|\\
&\quad\le
 C\frac{L^2}{\chi(R)}
 \left[\|\nabla F\|_\infty
       +\sqrt{1+\ell_R}\,\|D^2F\|_\infty\right],
 \qquad
 \ell_R=\log(c_*R^4/\chi(R)).
\end{split}}
\tag{CY14}
\]
Here the derivative norms may be the sums of coordinate
sup norms. Constants depend on the fixed finite source
family. This includes every odd-source coupling in the
slab, not only one selected magnetic label.

To see the two required terms, fix a root color selected
in CY5 and write \(X=X_0+\varepsilon_Cc\),
\(Y=Y_0+\varepsilon_Cd\), with \(X_0,Y_0\) independent
of that color. Apply its flip to
\(F(X)-F(X-Y)\). The difference of the two segment
derivatives is bounded by
\[
C\big[
 |d|\,\|\nabla F\|_\infty
 +|c|\,|Y_0|\,\|D^2F\|_\infty
 +|c|\,|d|\,\|D^2F\|_\infty
 \big].
\]
The last term can be avoided by comparing the two
segments in two stages: first change \(Y_0\) with the
root coefficient fixed, and then change the root
coefficient from \(c\) to \(c-d\). This yields precisely
\[
C\big[
 |d|\,\|\nabla F\|_\infty
 +|c|\,|Y_0|\,\|D^2F\|_\infty
 \big].
\tag{CY15}
\]
For clarity, the first stage is the flip of
\(F(X_0+\varepsilon_Cc)-F(X_0-Y_0+\varepsilon_Cc)\);
the second is the direct difference between
\(F(X_0-Y_0+\varepsilon_Cc)\) and
\(F(X_0-Y_0+\varepsilon_C(c-d))\).
The second stage costs \(|d|\|\nabla F\|_\infty\)
without an extra factor \(|c|\).

Conditional color Cauchy--Schwarz bounds
\(\mathbb E_\varepsilon|Y_0|\) by a fixed finite sum
of \(\sqrt{V_{\rm in,\ell}}\). Summing the local Walsh
coefficients gives \(W_{\rm in}\|\nabla F\|_\infty\)
and \(W\sqrt{V_{\rm in}}\|D^2F\|_\infty\).
On the mixed-center graph space,
\[
\mathbb E[W\sqrt{V_{\rm in}}]
 \le C\overline B_R
              \sqrt{v_{\rm in}(1+\ell_R)}.
\tag{CY16}
\]
Indeed Hölder, \(W\le\overline M_R\),
\(\mathbb EW\le\overline B_R\), and the original
positive-source moment bound give, for every \(p\ge1\),
\[
\mathbb E[W\sqrt{V_{\rm in}}]
 \le C\overline B_R
       e^{\ell_R/p}\sqrt{p\,v_{\rm in}}.
\]
Take \(p=\max(1,2\ell_R)\). The inherited slab budgets
are \(v_{\rm in}\le Cb_R^2L^4R\) and
\(\mathbb EW_{\rm in}\le Cb_RL^2/R\).
After the outer enhanced factor is restored,
\(\sqrt{v_{\rm in}}\le CL^2/\chi(R)\), using
\(\chi(R)\le CR^2\). These give CY14.

In particular \(L=\sqrt R\) costs
\(O(R^{-1/3}\sqrt{\log R})\).
The larger window
\[
L=R^{2/3}/(\log R)^a,\qquad a>1/4,
\tag{CY17}
\]
also has vanishing error. These statements concern
bounded \(C^2\) cylinders and characteristic values.
Unbounded polynomial derivatives and fixed real
Laplace sources require their separate RSE/RSG
budgets; CY14 does not silently include them.

## 5. The retained translation score is bounded on \(C^2\) cylinders

Use exactly the canonical score and one-parity conditional
expectation from [SL]:
\[
\mathcal P_a^{\rm e}(v)
 =a^{-1}\sum_{x,j}\bar v_{j,a}(ax)P_j(x),\qquad
K_I=\mu[\,\cdot\mid\sigma_{I^c}],
\qquad a=R^{-1}.
\]
The vector \(v\) is initially smooth and compact.
No retained-law replacement is made: every pairing
below remains under the original state \(\mu\).

Let \(U_j,W_{jk}\) be the fixed local odd records
SL21, and \(\omega=\lambda_{W_{11}}\).
The \(U_j\)'s are odd under the corresponding spatial
reflection, so CY2 applies to them. Define
\[
V_{R,j\ell}^I
 =Rb_R\sum_{u\in I}v_j(u/R)f_\ell(u/R)U_j(u),
\qquad
\mathcal D_vF
 =\sum_\ell\Phi_R(\operatorname{div}(vf_\ell))
                         \partial_\ell F(X_R).
\tag{CY18}
\]

The extension of SL27 to smooth cylinders is
\[
\boxed{\begin{split}
&\mu[(K_I\mathcal P_a^{\rm e}(v))F(X_R)]
 +\sum_{j,\ell}\mu[
                    V_{R,j\ell}^I\partial_\ell F(X_R)]\\
&\quad=-\tfrac12\mu[\mathcal D_vF]
 -\tfrac{\omega}{2}\sum_\ell
       \mu[\Phi_R(f_\ell\operatorname{div}v)
                              \partial_\ell F(X_R)]
 +\mathcal E_R(F),
\end{split}}
\tag{CY19}
\]
where, on the fixed test family,
\[
|\mathcal E_R(F)|
 \le\epsilon_R\|\nabla F\|_\infty
      +CR^{-1/3}\|D^2F\|_\infty,\qquad
\epsilon_R\longrightarrow0.
\tag{CY20}
\]
The qualitative term contains only unamplified fixed-record
and parity matching. This is a direct finite-spin derivation,
not an integration of an analytic source error over an
uncontrolled frequency range.

Here are the needed estimates. For \(X_R\)'s coefficient
vector at spin \(x\), \(h_x=b_R(f_\ell(ax))_\ell\), the
Boolean derivative satisfies
\[
\partial_xF(X_R)=h_x\cdot\nabla F(X_R)
       +O(|h_x|^2\|D^2F\|_\infty).
\tag{CY21}
\]
The original score identity and exact summation by parts
then give
\[
\mu[\mathcal P_a^{\rm e}(v)F(X_R)]
 =-\mu[\mathcal D_vF]
 +O(a^2\|\nabla F\|_\infty
             +b_R^2R^4\|D^2F\|_\infty).
\tag{CY22}
\]
The first error uses the magnetic \(L^2\) budget for the
smooth difference between the actual edge average/central
difference and the continuum derivative.

For the conditional expansion of the score, its higher
chaoses contain at least two distinct integrated spins.
Choose two and apply the corresponding two Boolean
differences to \(F(X_R)\); the remaining local centered
spins are bounded. Each term costs at most
\(Cb_R^2\|D^2F\|_\infty\) times the two fixed sampled
source envelopes. Summing the finite local patterns
and the \(a^{-1}\) score weights gives
\(Cb_R^2R^4\|D^2F\|_\infty\).
The degree-one sector follows from CY21 and conditional
integration by parts with the same bound.

SL19--SL22 are algebraic formulas for those degree-one
coefficients. Apply them separately to each \(f_\ell\).
Their direct spin difference gives
\(-\Phi_R^{I^c}(\operatorname{div}(vf_\ell))\).
The other terms are \(V_{R,j\ell}^I\) and
the unamplified \(W_{jk}\) fields, plus an \(O(a)\)
response. Pair each with \(\partial_\ell F(X_R)\).
Bounded derivatives and \(L^2\) matching give the
parity factor \(1/2\) and
\(\lambda_{W_{jk}}=\omega\delta_{jk}\), without an
enhanced matching error. Subtract CY22 to obtain
CY19--CY20.

Now apply CY2 to \(F\) replaced by
\(\partial_\ell F\). The vector terms cost bounded
second derivatives. The two ordinary spin responses
cost bounded first derivatives by M0. Therefore
\[
\boxed{
|\mu[(K_I\mathcal P_a^{\rm e}(v))F(X_R)]|
 \le C_{v,f,M}
       [\|\nabla F\|_\infty+\|D^2F\|_\infty].}
\tag{CY23}
\]
The constant is uniform in \(R\ge2\), after enlarging
it over any bounded initial mesh interval.
For \(F=e^{it\cdot x}\), this gives
\(C(|t|_1+|t|_1^2)\), with no growth in \(R\).

### Removing polynomial-vector cutoffs at the response level

Let \(v\) be a fixed polynomial vector field of degree
at most two, and \(v_L(x)=\zeta(x/L)v(x)\), with a
fixed smooth compact cutoff \(\zeta=1\) near zero.
For \(L_2\ge L_1\ge1\), every source-weighted seminorm
of \((v_{L_2}-v_{L_1})f_\ell\), its needed derivatives,
and the corresponding two-source products is
\(O_N(L_1^{-N})\) for every fixed \(N\).
Repeat the preceding bounds without replacing the
unamplified records by their limiting amplitudes.
The odd \(L^2\) envelope bounds them directly.
It follows that
\[
\boxed{
\begin{split}
&|\mu[K_I\{\mathcal P_a^{\rm e}(v_{L_2})
              -\mathcal P_a^{\rm e}(v_{L_1})\}F(X_R)]|\\
&\quad\le C_N L_1^{-N}
     [\|\nabla F\|_\infty+\|D^2F\|_\infty],
\end{split}}
\tag{CY24}
\]
uniformly in \(R\ge2\).
Thus the retained-score response for an uncut translation,
rotation, dilation or SCT polynomial is well defined by
cutoffs, and its cutoff limit is uniform in the mesh.
This does not define the unweighted infinite score sum
as a random variable. It pays the score and enhanced
vector parts of the Ward interface; it says nothing
about the raw tensor's separate outer cutoff.

## 6. Complete local collars also hold for these cylinder tests

The earlier CS proof extends directly to the same
bounded-\(C^2\) class. Retain the actual tensor pair
array and its endpoint collars \(K_d(L)\). For a pair
at \(r,r+d\), let
\[
U_{r,d,L,\ell}
 =b_R\sum_{z\in K_d(L)}f_\ell(a(r+z))\sigma_{r+z}.
\]
Define the cylinder exterior entirely under \(\mu\):
\[
\mathscr E_{R,L}^{F}(h)
 =\sum_tq_t\sum_rh_t(a(r+d_t/2))\,
   \mu[(\sigma_r\sigma_{r+d_t}-G(d_t))
                        F(X_R-U_{r,d_t,L})].
\tag{CY25}
\]
No exterior Gibbs law is introduced. The elementary identity
\[
F(X)-F(X-U)
 =\nabla F(X)\cdot U
 -\int_0^1(1-s)\,
           U^\mathsf T D^2F(X-sU)U\,ds
\tag{CY26}
\]
retains all overlaps exactly. Reindex its linear term
at each magnetic source. The same bounded zero-amplitude
odd records as CS10--CS12 are now paired with the bounded
\(\partial_\ell F(X_R)\), so their \(L^2\) error is paid.
The quadratic remainder costs
\(C(L+1)^6\|D^2F\|_\infty/\chi(R)\).
The symmetric profile error is paid by the ordinary
spin \(L^2\) bound times \(\|\nabla F\|_\infty\).
Thus, with precisely the CS15--CS17 radius budgets,
\[
\boxed{\begin{split}
\operatorname{Cov}(\mathcal T_a^0(h),F(X_R))
={}&\mathscr E_{R,L}^{F}(h)
 -\Theta_L\sum_\ell
  \mu[\Phi_R((\operatorname{tr}h)f_\ell)
                             \partial_\ell F(X_R)]\\
&+O\!\left(\Delta_R(L)
 [\|\nabla F\|_\infty+\|D^2F\|_\infty]\right).
\end{split}}
\tag{CY27}
\]
In particular the same explicit GOP7 collar gives
\(\Delta_R(L_R)\le Ce^{-c\log\log\log R}\).
The NN thermal field has the opposite scalar contact
with coefficient \(S_L^{\rm nn}\). The same bounded
\(\kappa_L=\Theta_L/S_L^{\rm nn}\) cancels CY27
for every test in this cylinder class. Its finite-
separation calibration has the same qualified scope
as CS21: the coefficient is retained on both sides,
and no raw response difference is silently discarded.

Combining with CY22 gives the calibrated Ward equation
\[
\boxed{\begin{split}
\mu[\mathcal R_{a,L_R}^{\rm cal}(v)F(X_R)]
={}&-\mathscr E_{R,L_R}^{F,\rm cal}(\mathcal S_a(v))
 -\mu[\mathcal D_vF]\\
&+O\!\left[
 e^{-c\log\log\log R}
 (\|\nabla F\|_\infty+\|D^2F\|_\infty)
 +R^{-1/3}\|D^2F\|_\infty
 +a^2\|\nabla F\|_\infty\right].
\end{split}}
\tag{CY28}
\]
The residual has zero mean by the same actual-grid
summation by parts and centered thermal field as CS29.
The exact staggered trace remains in the calibrated
tensor and exterior.

CY23 bounds the retained translation score, not the
retained core \(K_I\mathcal R_a^0\), which also contains
the raw tensor. CY28 still leaves its calibrated exterior
unestimated. Neither the transport-measure compactness
nor bounded characteristic responses identify a continuum
stress, establish every magnetic moment, remove the
tensor's outer flux, or prove the full conformal limit.

## Inputs and provenance

- [DP], DP3--DP11 and DP21--DP24: exact finite folding,
  local Walsh budget, positive reflected kernel, and the
  smooth derivative-smearing susceptibility estimate.
- [RSG], especially its purely imaginary-source theorem
  and RSG14: the parallel source-geometry development,
  and the all-\(p\) rooted slab moment. CY5 gives a direct
  cylinder proof independent of a Fourier inversion.
- [RSE], RSE13 and RSE19--RSE23: deterministic/rooted
  mass budgets and the original positive slab variance.
- [SL], SL9 and SL19--SL27: finite conditional score
  algebra, fixed \(U_j,W_{jk}\), parity and ordinary
  matching. The direct bounded-\(C^2\) derivation above
  supplies the new test class.
- [CS], CS4--CS17 and CS19--CS29: actual pair collars,
  bounded odd residuals, quantitative GOP7 adoption,
  and the unchanged thermal and exterior definitions.
- [TT], B6.1--B6.4 and B6.19--B6.25: original Boolean
  score, actual edge averaging and staggered strain.

[DP]: rooted-dipole-response.md
[RSG]: reflected-source-response-geometry.md
[RSE]: root-conditioned-source-energy.md
[SL]: stress-linear-reduction.md
[CS]: complete-source-stress-collars.md
[TT]: translation-contact-transport.md

