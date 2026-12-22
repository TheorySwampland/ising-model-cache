# A paid collective response certificate and the original-current cut budget

## Outcome

Research baseline: main@cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The root AGENTS and this unit's full ENTRY were read. This note
continues the collective response route from
[collective-response-flow.md](collective-response-flow.md), without
changing any old manuscript, rerunning an old checker, or treating a
source synchronization as an independent review.

The strongest original-model consequence concerns a component \(C\)
sampled from the original source-weighted sourced-plus-vacuum current
law. Let \(D=H\setminus C\), and restore the actual cut between \(C\)
and \(D\), keeping the source restricted to \(D\). Its exact integrated
fourth response is
\[
 I_C=D_H(X_D)-D_D(X_D)
    =\int_0^1\sum_{e\in\partial C}J_e\,
       \partial_{J_e}D_{H_s}(X_D)\,ds.
\]
Every integrand is evaluated in its own physical intermediate law.
For the prescribed critical source normalized by its original
infinite-volume variance, this note proves the ordered-exhaustion
bounds
\[
 \frac{B_R^2}{4}
 \ \leq\ \liminf_{H\uparrow\mathbb Z^3}E I_C
 \ \leq\ \limsup_{H\uparrow\mathbb Z^3}E I_C
 \ \leq\ \frac5{\sqrt3}B_R^{3/2}
\]
for all sufficiently large \(R\). The lower constant is obtained
from the inherited positive six-leg identity and a separate payment
for discarded source coefficients. It is not obtained by subtracting
an uncontrolled source error from a total variance loss.

There is also a finite, explicitly normalized lower certificate for
\(I_C\). It uses the free two-point matrices on the actual two sides,
their cut-coupling matrix, and positive pair responses in the
surviving side. The underlying transport theorem is
\[
 Z(\mathbf J')^3\,\partial_eD(\mathbf J')
 \geq Z(\mathbf J)^3\,\partial_eD(\mathbf J)
 \qquad(\mathbf J'\geq\mathbf J\geq0).
\]
This follows from the coefficient statement in CJN, Lemmas 2--3 and
Proposition 1, with a finite private-leaf extension for repeated
marks. It gives a quantitative balance for the negative four-spin
channel found in the preceding note. It does not assign that channel
a false nonnegative sign.

For two initially independent blocks and an arbitrary many-bond
interface, a Gaussian moment comparison pays the partition cost.
The resulting lower gain has a polynomial interface cost rather
than an exponential area cost. The relay specialization remains
useful when the source lies only on one side and the initial
first derivative is zero.

The relay's geometric lower bound is **not** paid in the original
critical model. The proven range above is compatible with
\(B_R\to0\). No scale-uniform Binder floor, fixed pure-power
normalization, or conformal limit is claimed.

## 1. The original component and the exact collective response

Work first in a finite free zero-field pair-ferromagnetic graph
\(H\), with finite nonnegative couplings. Fix a nonzero nonnegative
source, without renormalizing it in smaller graphs:

\[
 X=\sum_iw_i\sigma_i,\quad
 v=\mu_HX^2>0,\quad
 K_H=D_H(X):=-\kappa_{4,H}(X),\quad
 c_i=\mu_H(X\sigma_i),\quad
 d_i=-\kappa_{4,H}(X,X,X,\sigma_i),\quad
 M=\max_{w_i>0}c_i.
 \tag{RC1}
\]

The original law \(\mathbb Q\) chooses ordered marks \(a,b\) with
probability \(w_aw_bG_H(a,b)/v\), then independent currents with
boundaries \(a\triangle b\) and \(\varnothing\). It retains the
complete component \(C\) of their union containing the marked
vertex. Repeated source marks retain that vertex, and all unused
exterior currents keep their original summed weights. Put
\[
 D=H\setminus C,\qquad
 X_D=\sum_{i\in D}w_i\sigma_i,\qquad
 v_D=\mu_DX_D^2,\qquad
 K_D=D_D(X_D),\qquad \delta_C=v-v_D.
\]
Here \(\mu_D\) is the actual induced free Ising law, not a conditional
law on the original current record.

For a fixed realized \(C\), let \(H_s\) retain all original couplings
inside \(C\) and \(D\), and multiply every coupling across their cut
by \(s\in[0,1]\). At \(s=0\) the two free spin systems are independent.
The source is \(X_D\) throughout this interpolation. Define

\[
 \begin{split}
 I_C&=D_H(X_D)-D_D(X_D)
    =\int_0^1\sum_{e\in\partial C}J_e\,
           \ell_e^{H_s}(X_D)\,ds\geq0,\\
 S_C^{(4)}&=D_H(X)-D_H(X_D)\geq0,\qquad
 \ell_e^G(Y)=\partial_{J_e}D_G(Y).
 \end{split}
 \tag{RC2}
\]

The signs follow from zero-field Ursell positivity and its
pair-coupling monotonicity [CJN]. \(S_C^{(4)}\) is the
discarded-source loss in the *same full graph*. \(I_C\) is the
pure interaction gain for the *same restricted source*. They
satisfy the exact decomposition
\(K_H-K_D=S_C^{(4)}+I_C\).

### 1.1 A finite original-law range

The finite bound proved below is

\[
 \boxed{
 \frac{3K_H^2}{8v^2}-\frac{4M^2K_H}{v}
 \ \leq\ E_{\mathbb Q} I_C
 \ \leq\
 \min\left\{K_H,\frac{\kappa_{6,H}(X)}{2v}\right\}
 \ \leq\ \frac5{\sqrt3}\frac{K_H^{3/2}}v.}
 \tag{RC3}
\]

The first lower bound may be negative on an arbitrary finite graph;
\(I_C\geq0\) is always available. For the prescribed critical source,
the source-loss term is smaller than the positive quadratic term.

First, the nonnegative four-defect tensor gives, by counting a
removed occurrence in each of its four slots,
\[
 0\leq S_C^{(4)}
 \leq4\sum_{i\in C}w_i d_i.
\]
The inherited original-component visit identity
\(\mathbb Q(i\in C)=c_i^2/v\), recorded in [MC2, MC12], then yields

\[
 \boxed{
 E_{\mathbb Q}S_C^{(4)}
 \leq\frac4v\sum_iw_i c_i^2d_i
 \leq\frac{4M^2K_H}{v},\qquad
 \sum_iw_id_i=K_H.}
 \tag{RC4}
\]

This is a source-weighted fourth-defect payment. It is not the
unweighted mass of \(C\), and no independence between the source
marks and \(C\) is used.

Next use the inherited complete-component field identity
[MC6 at \(z=0\); CF6; Phase-1 GG7--GG8]:

\[
 \frac{F_H''(t)}v
 =E_{\mathbb Q}
      \exp[-2\{F_H(t)-F_D(t)\}],\qquad
 F_G(t)=\log\mu_Ge^{tX_G}.
 \tag{RC5}
\]

All graph/source restrictions on the right are the actual ones above.
Expanding this finite analytic identity to order \(t^4\),
\[
 F_H-F_D=\frac{\delta_Ct^2}{2}
              -\frac{(K_H-K_D)t^4}{24}+O(t^6),
\]
gives the inherited single-step balance in the useful form

\[
 \boxed{
 E_{\mathbb Q}\delta_C=\frac{K_H}{2v},\qquad
 K_H-E_{\mathbb Q}K_D
 =\frac{\kappa_{6,H}(X)}{2v}
               -6E_{\mathbb Q}\delta_C^2.}
 \tag{RC6}
\]

For the *lower* coefficient one needs the additional positive
six-leg identity, not merely the nonnegativity of the left side.
The exact statement adopted from [CF9], which in turn attributes
the single-step formula to Phase-1 GG22, is

\[
 \boxed{
 K_H-E_{\mathbb Q}K_D
 =\frac32E_{\mathbb Q}\delta_C^2
       +\frac{45}{4v}\mathcal A_3(H)
 \geq\frac32E_{\mathbb Q}\delta_C^2,\qquad
 \mathcal A_3(H)\geq0.}
 \tag{RC7}
\]

Here \(\mathcal A_3(H)\) is the complete six-ghost-leg activity
with its two current colors, integer weights, factorials, and
normalized squared exterior partition function, exactly as in
GG5/GG22 and CF9. It is not replaced by an unnormalized event.
Jensen and the first identity in RC6 now give

\[
 K_H-E_{\mathbb Q}K_D
 \geq\frac32\left(\frac{K_H}{2v}\right)^2
 =\frac{3K_H^2}{8v^2}.
 \tag{RC8}
\]

Subtract RC4 to obtain the lower bound in RC3. For the upper bound,
\(I_C\leq K_H-K_D\leq K_H\); RC6 gives the other stated upper
bound after dropping its nonnegative square term.

Finally, the inherited Lee--Yang zero product for a finite
nonnegative spin source, used explicitly in [RP20], writes
\[
 F_H(t)=\sum_\ell\log(1+\lambda_\ell t^2),
 \qquad
 K_H=12\sum_\ell\lambda_\ell^2,\qquad
 \kappa_{6,H}(X)=240\sum_\ell\lambda_\ell^3,
 \quad \lambda_\ell>0.
\]
Since \(\sum\lambda_\ell^3\leq(\sum\lambda_\ell^2)^{3/2}\),

\[
 \kappa_{6,H}(X)
 \leq\frac{10}{\sqrt3}K_H^{3/2}.
 \tag{RC9}
\]

This proves RC3. The switching and positive six-leg identities
are inherited inputs. The separation of \(S_C^{(4)}\) from the
pure integrated cut response and the resulting original-law
range are the application here.

### 1.2 The prescribed critical normalization

Fix the original nonzero nonnegative smooth compact profile and
the critical infinite-volume free state. Put
\[
 w_{R,x}=
 \frac{f(x/R)}
 {\sqrt{\mu(\sum_yf(y/R)\sigma_y)^2}},\quad
 X_R=\sum_xw_{R,x}\sigma_x,\quad
 \mu X_R^2=1,\quad B_R=D(X_R).
\]
Use the inherited source-row estimate
\(M_R^2/B_R\to0\), with \(M_R\) taken at least over the source
support. At fixed \(R\), keep these coefficients in a finite
free outer graph \(H\). Then \(v_H\to1\), \(K_H\to B_R\), and
the finite source rows are bounded by the original ones.
Consequently RC3 gives

\[
 \boxed{
 \frac38B_R^2-4M_R^2B_R
 \leq\liminf_H E_{\mathbb Q_H}I_C
 \leq\limsup_H E_{\mathbb Q_H}I_C
 \leq\frac5{\sqrt3}B_R^{3/2}.}
 \tag{RC10}
\]

For sufficiently large \(R\), \(M_R^2/B_R\leq1/32\), so the
left side is at least \(B_R^2/4\). No infinite-volume complete
component is assumed finite or uniquely constructed: these
are bounds on the ordered finite-volume expectations. The
outer free limit precedes the scale limit.

There is a related diagnostic under the original loss-selected
component law
\(\mathbb Q_\delta(dC)=\delta_C\mathbb Q(dC)/(K_H/(2v))\).
With the ratio set to zero on a zero-loss branch, RC3 gives

\[
 \frac34\,\frac{K_H}{v^2}-\frac{8M^2}{v}
 \leq
 E_{\mathbb Q_\delta}\frac{I_C}{v\delta_C}
 \leq\frac{10}{\sqrt3}\sqrt{\frac{K_H}{v^2}}.
 \tag{RC11}
\]

In particular, on a hypothetical vanishing-Binder branch, the
mean pure fourth response per unit of removed variance tends
to zero under this *original* loss-selected law. A positive
constant fraction of components with an order-one ratio in
RC11 would therefore exclude that branch. The finite
certificate below gives one precise way to measure such a
ratio, while retaining its actual cut normalization.

## 2. Positive coefficients give quantitative response transport

For a finite zero-field graph write the normalized partition
function
\[
 \mathcal Z(\mathbf J)=2^{-|V|}
    \sum_\sigma\exp\Big(\sum_eJ_e\sigma_{e_-}\sigma_{e_+}\Big).
\]
Let \(X\) have fixed nonnegative coefficients and
\(\ell_e(\mathbf J)=\partial_eD_{\mathbf J}(X)\).
The needed strengthened consequence of [CJN] is:

\[
 \boxed{
 \mathcal N_e(\mathbf J):=\mathcal Z(\mathbf J)^3\ell_e(\mathbf J)
 \text{ has nonnegative Taylor coefficients in all }J_f.}
 \tag{RC12}
\]

CJN's Lemma 2, equations (26)--(35), writes the coefficients of
\(\mathcal Z^{k+1}\partial_eu_{2k}\) as explicit finite signed
current-color counts. Its Proposition 1 proves their alternating
sign for distinct source marks and a derivative-edge endpoint
outside the marks. For \(k=2\), this is precisely the coefficient
sign in RC12, subject initially to those restrictions. This is
a coefficient statement from the primary paper; it is stronger
than quoting only Theorem 1's sign at a positive coupling.

Here the restrictions can be removed without a hard-coupling
limit. For an arbitrary four-occurrence list \(x_1,\ldots,x_4\),
attach four distinct private leaves \(z_1,\ldots,z_4\), with
\(z_j\) attached to \(x_j\) by a fixed \(L>0\). The original
derivative edge has no leaf endpoint. Conditional independence
of the leaves gives, for every subset of the four leaves,
\[
 \mu\prod_{j\in A}\sigma_{z_j}
   =(\tanh L)^{|A|}\mu\prod_{j\in A}\sigma_{x_j}.
\]
The cumulant partition formula thus gives the exact identities

\[
 \widehat D(z_1,z_2,z_3,z_4)
     =(\tanh L)^4D(x_1,x_2,x_3,x_4),\qquad
 \widehat{\mathcal Z}=(\cosh L)^4\mathcal Z.
 \tag{RC13}
\]

Accordingly,
\[
 \widehat{\mathcal Z}^{\,3}\partial_e\widehat D
   =(\cosh L)^{12}(\tanh L)^4
          \mathcal Z^3\partial_eD.
\]
The prefactor is fixed and strictly positive. Applying the
primary coefficient theorem to the distinct leaf marks,
then fixing their positive couplings, proves the same
coefficient statement in the original coupling variables.
This covers repeated marks and overlaps with edge endpoints.
Contraction with nonnegative source coefficients proves
RC12. The numerator is entire: multiplying by
\(\mathcal Z^3\) clears all moment denominators in
\(\ell_e=6V\operatorname{Cov}(X^2,\sigma_e)
-\operatorname{Cov}(X^4,\sigma_e)\).

Nonnegative coefficients imply

\[
 \begin{split}
 &\partial_f\ell_e+3G_f\ell_e\geq0,\qquad
 G_f=\mu(\sigma_{f_-}\sigma_{f_+}),\\
 &\boxed{\ 
 \ell_e(\mathbf J')\geq
  \left(\frac{\mathcal Z(\mathbf J)}
             {\mathcal Z(\mathbf J')}\right)^3
      \ell_e(\mathbf J),\qquad \mathbf J'\geq\mathbf J\geq0.\ }
 \end{split}
 \tag{RC14}
\]

No logarithm of a possibly zero response is needed. Along an
increasing affine path \(\mathbf J(s)=\mathbf J_0+s\mathbf K\),
put
\[
 L(s)=\frac d{ds}D_{\mathbf J(s)}(X),\qquad
 F(s)=\log\frac{\mathcal Z(\mathbf J(s))}
                         {\mathcal Z(\mathbf J_0)}.
\]
Then \(e^{3F(s)}L(s)\) has nonnegative Taylor coefficients in
\(s\), so in particular
\(L(s)\geq e^{-3F(s)}L(0)\).
The normalization is \(Z^3\), not \(Z^2\).

### 2.1 What this says about the negative four-spin channel

The preceding note's CR21 uses
\[
 h_e=\partial_eV(X),\qquad
 \ell_Z(X)=6V(X)\operatorname{Cov}(X^2,Z)
                         -\operatorname{Cov}(X^4,Z)
\]
and proves
\(\partial_f\ell_e+G_f\ell_e+G_e\ell_f
=6h_eh_f+\ell_{\sigma_e\sigma_f}\).
Combining it with RC14 gives the quantitative signed balance

\[
 \boxed{
 \ell_{\sigma_e\sigma_f}
 \geq G_e\ell_f-2G_f\ell_e-6h_eh_f.}
 \tag{RC15}
\]

The exchanged inequality holds as well. Along the collective
path, the corresponding statement is
\(L'(s)+3F'(s)L(s)\geq0\).
Thus the negative cross channel is paid by a definite
normalization term; it is not declared nonnegative. The
critical six-cycle obstruction in CR28 remains fully valid.

RC15 is a polynomial in ordinary moments of degree at most
four: \(\ell_Z\) has degree at most three, while \(G_f\ell_e\)
and \(h_eh_f\) can have degree four. It therefore supplies
a target-valid four-replica inequality, with the original
product-target qualifications. At fixed finite source
support it passes to the critical free state by outer
exhaustion. This polynomial passage does not require an
infinite-volume partition-function ratio in RC14.

## 3. Paying a many-bond interface by its Gaussian cut variance

Take disjoint zero-field ferromagnetic blocks \(A,B\), with
fixed internal laws \(\mu_A,\mu_B\), and an arbitrary nonnegative
matrix of joining couplings \(\mathsf K=(K_{uv})\), \(u\in A\),
\(v\in B\). Zero entries mean absent edges. These are Ising
couplings, not their hyperbolic tangents. Let
\[
 X=X_A+X_B,\qquad
 Y=\sum_{u,v}K_{uv}\sigma_u\tau_v,\qquad
 \mu_s(d\sigma,d\tau)\propto e^{sY}\mu_A(d\sigma)\mu_B(d\tau),
 \quad 0\leq s\leq1.
\]
Every intermediate law is an actual pair-ferromagnetic model.
Write \(G_A,G_B\) for the two free correlation matrices. Define

\[
 \begin{gathered}
 F(s)=\log E_0e^{sY},\qquad
 T=G_A^{1/2}\mathsf K G_B^{1/2},\\
 Q=E_0Y^2=\operatorname{Tr}(TT^*)
   =\sum_{u,x,v,y}K_{uv}K_{xy}G_A(u,x)G_B(v,y).
 \end{gathered}
 \tag{RC16}
\]

In particular \(E_0Y=0\), even when each block contains many
cycles and the interface has arbitrarily many bonds.

Put
\[
 c_u^A=\mu_A(X_A\sigma_u),\qquad
 d_u^A=-\kappa_{4,A}(X_A,X_A,X_A,\sigma_u),
\]
and similarly on \(B\). Independence at \(s=0\) gives

\[
 \boxed{
 L(0)=:a_0
 =4\sum_{u,v}K_{uv}
       (c_u^A d_v^B+d_u^A c_v^B)\geq0.}
 \tag{RC17}
\]

To verify the coefficients, the variance derivative of \(X_A+X_B\)
at edge \(uv\) is \(2c_u^Ac_v^B\), while its fourth raw-moment
derivative is
\[
 4\{\mu_A(X_A^3\sigma_u)c_v^B
               +c_u^A\mu_B(X_B^3\tau_v)\}.
\]
Substituting \(\mu_A(X_A^3\sigma_u)=3V_Ac_u^A-d_u^A\)
and its counterpart cancels the variance terms and proves RC17.

### 3.1 The moment comparison, including repeated marks

The switching lemma implies the Gaussian pairing upper bound
for every even occurrence list in a zero-field ferromagnet:

\[
 0\leq\mu(\sigma_{x_1}\cdots\sigma_{x_{2n}})
 \leq\sum_{\pi\ {\rm pairing}}
              \prod_{\{i,j\}\in\pi}G(x_i,x_j).
 \tag{RC18}
\]

Here is the short finite proof used for this application. For
distinct marks \(S\) and \(x\in S\), in a current pair with
boundaries \(S,\varnothing\), the union component of \(x\)
contains at least one other mark. Summing its indicators of
connection to \(y\in S\setminus\{x\}\), then using switching
[CJN, Lemma 1, equation (25)], gives
\[
 \mu(\sigma_S)\leq
   \sum_{y\in S\setminus\{x\}}
       G(x,y)\mu(\sigma_{S\setminus\{x,y\}}).
\]
Iteration proves RC18 for distinct lists. If a list has repeated
marks, remove an equal pair and apply induction; the full
pairing sum contains the corresponding contribution with
\(G(x,x)=1\), and all other contributions are nonnegative.
Thus multiplicities require no exclusion or approximation.

Let \(\xi,\eta\) be independent centered Gaussian vectors with
covariances \(G_A,G_B\). Expanding \(Y^{2n}\) has only
nonnegative coefficients in the entries of \(\mathsf K\).
Apply RC18 in each independent block. Odd moments of \(Y\)
vanish by flipping one whole block. Hence, whenever
\(s\|T\|_{\rm op}<1\),

\[
 \boxed{
 E_0e^{sY}
 \leq E e^{s\xi^T\mathsf K\eta}
 =\det(I-s^2TT^*)^{-1/2}.}
 \tag{RC19}
\]

The last equality follows by first integrating one Gaussian
vector and then its quadratic exponential. The comparison is
termwise in the convergent series; no signed-field comparison
or unproved Loewner domination of Ising covariance matrices
is used.

### 3.2 An explicit finite collective gain

The eigenvalues \(\lambda_j\) of \(TT^*\) are nonnegative and
sum to \(Q\). If \(s^2Q<1\), then
\(\prod_j(1-s^2\lambda_j)\geq1-s^2Q\). RC14 and RC19 therefore
give

\[
 L(s)\geq
  \det(I-s^2TT^*)^{3/2}a_0
 \geq(1-Qs^2)^{3/2}a_0.
 \tag{RC20}
\]

Integrating only up to
\(s_*=\min\{1,Q^{-1/2}\}\) is legitimate, since the rest of
the actual response is nonnegative. Endpoints follow by
monotone limiting of the integration interval. If \(Q=0\),
the interface vanishes and the conclusions are read as zero.
For \(Q\geq1\), substitute \(u=s\sqrt Q\); for \(Q\leq1\),
compare with \(Q=1\). As
\(\int_0^1(1-u^2)^{3/2}\,du=3\pi/16\), one obtains

\[
 \boxed{
 D_{\mu_1}(X)-D_{\mu_0}(X)
 \geq\frac{3\pi}{16}\,
           \frac{a_0}{\max\{1,\sqrt Q\}}.}
 \tag{RC21}
\]

There is no small-coupling, single-bridge, tree, or bounded-interface
assumption. The determinant version RC20 can be better than the
trace bound. For a completely rational lower constant, one may
replace \(3\pi/16\) by \(8/15\), because
\[
 \int_0^1(1-u^2)^{3/2}\,du
 \geq\int_0^1(1-u^2)^2\,du=\frac8{15}.
\]

Using only \(L(s)\geq e^{-3F(1)}a_0\) would leave an exponential
cut partition cost. The integrated Gaussian comparison is what
replaces that cost by the scale \(Q^{-1/2}\). This is a bound
on the first-order collective response; it is not a sum of
the squared single-edge variance increments from CI36.

### 3.3 Choosing a paid part of the actual interface

For any matrix \(0\leq\widehat{\mathsf K}\leq\mathsf K\), the
joined model with the full interface has at least as much
unnormalized fourth deficit as the one with
\(\widehat{\mathsf K}\), by CJN. Thus a useful finite certificate is

\[
 \boxed{
 D_{\mu_1}(X)\geq D_A(X_A)+D_B(X_B)+\frac8{15}\,\mathcal C,
 \quad
 \mathcal C=
 \sup_{\substack{0\leq\widehat{\mathsf K}\leq\mathsf K\\
       \operatorname{Tr}(G_A\widehat{\mathsf K}
                           G_B\widehat{\mathsf K}^{\,T})\leq1}}
 4\sum_{u,v}\widehat K_{uv}
       (c_u^A d_v^B+d_u^A c_v^B).}
 \tag{RC22}
\]

The supremum is a finite convex optimization: a linear objective
over a positive box and a positive-semidefinite quadratic
constraint. One need not solve it to use the theorem; any
feasible matrix gives a certificate. Scaling a matrix with
\(Q>1\) down by \(Q^{-1/2}\) shows why the constraint retains
the normalized quantity in RC21.

For certified moment cells, upper two-point bounds give a safe
upper bound on \(Q\), because its expansion has nonnegative
coefficients. Nonnegative lower bounds on the rows \(c,d\)
give the lower objective. An upper bound on the *target*
variance is still needed to turn this fourth-deficit bound
into a Binder threshold. That normalization is not implicit
in RC22.

## 4. A nonlinear relay through a source-free block

The coefficient theorem gives more than the constant term.
For the independent-block interpolation,
\[
 e^{3F(s)}L(s)=a_0+a_1s+a_2s^2+\cdots,\qquad a_j\geq0.
\]
Because \(F'(0)=0\), the first two coefficients are

\[
 a_0=D'(0),\qquad a_1=D''(0)\geq0.
 \tag{RC23}
\]

Suppose now that \(X=X_A\), with no source on \(B\). Then
\(a_0=0\). Write
\(\mathsf M=\mathsf K G_B\mathsf K^T\).
Integrating over \(B\) gives, as a finite analytic expansion,
\[
 E_B e^{sY}
 =1+\frac{s^2}{2}\sum_{u,x}\mathsf M_{ux}\sigma_u\sigma_x
        +O(s^4).
\]
The diagonal is constant. Every off-diagonal term occurs twice,
so to second order this adds the pair coupling
\(s^2\mathsf M_{ux}\) inside \(A\), for \(u<x\).
Consequently

\[
 \boxed{
 a_1=2\sum_{u<x}\mathsf M_{ux}\,
            \ell_{ux}^{A}(X_A)\geq0,\qquad
 \mathsf M=\mathsf K G_B\mathsf K^T.}
 \tag{RC24}
\]

The response \(\ell_{ux}^{A}\) means differentiation in a
possible pair coupling \(ux\), starting at its actual value,
or at zero when the pair is absent. CJN permits that
derivative. The original graph is not asserted to contain
that extra pair: it appears only as the exact second-order
effective interaction of the physical two-step excursion.

Retaining \(a_0+a_1s\) in RC20 gives the finite bound

\[
 \boxed{
 D_{\mu_1}(X)-D_{\mu_0}(X)
 \geq
 \frac{3\pi}{16}\frac{a_0}{\max\{1,\sqrt Q\}}
   +\frac{a_1}{5\max\{1,Q\}}.}
 \tag{RC25}
\]

Indeed,
\(\int_0^{Q^{-1/2}}s(1-Qs^2)^{3/2}\,ds=1/(5Q)\)
when \(Q\geq1\), while for \(Q\leq1\) the integral over
\([0,1]\) is at least \(1/5\). The two lower terms may be
added because they come from nonnegative coefficients of
the same numerator, rather than separate lower bounds on
the same gain.

RC24--RC25 are a many-bond nonlinear relay certificate. A
source-free block joined by only one bond has no
off-diagonal \(\mathsf M\) and supplies no such gain, as it
should. With several cut bonds the certificate retains all
positive return pairs and the full normalizing cost \(Q\).
It is not the explicit variance-square correction of a
single-edge update.

## 5. The relay on the original component experiment

Apply Section 4 to each deterministic realized component
\(C\) from Section 1, with \(A=D\), \(B=C\), the actual cut
couplings \(\mathsf K_C\), and source \(X_D\). Both
\(G_D,G_C\) are the induced *free* correlation matrices.
They are not spin laws conditioned on the current record.
Define

\[
 \begin{gathered}
 \mathsf M_C=\mathsf K_C G_C\mathsf K_C^T,\qquad
 Q_C=\operatorname{Tr}(G_D\mathsf M_C),\\
 \boxed{\ 
 \gamma_C=
 \frac{2}{5\max\{1,Q_C\}}
       \sum_{u<x\in D}(\mathsf M_C)_{ux}
                    \ell_{ux}^{D}(X_D)
 \leq I_C.\ }
 \end{gathered}
 \tag{RC26}
\]

Every summand is nonnegative. Empty source and empty cut
branches contribute zero. The same conclusion holds with
any chosen smaller physical cut matrix. Such a choice may
depend on the realized \(C\); the inequality is pointwise
before averaging and does not reweight \(\mathbb Q\).

Combining RC26 with the original-current upper budget gives

\[
 \boxed{
 E_{\mathbb Q}\gamma_C
 \leq\frac5{\sqrt3}\frac{K_H^{3/2}}v.
 \quad
 E_{\mathbb Q}\gamma_C\geq\theta K_H
 \ \Longrightarrow\
 \frac{K_H}{v^2}\geq\frac{3\theta^2}{25}.}
 \tag{RC27}
\]

The implication is an explicit source-scale criterion. Its
left-hand premise is a lower bound on a concrete nonnegative
Schur-return functional in the original component experiment.
That premise is not established by the preceding upper and
lower bounds on \(I_C\), and is not claimed to follow from
variance capture alone.

Equivalently, under the original loss-selected law, for
any \(a>0\),

\[
 \boxed{
 \mathbb Q_\delta\{\gamma_C\geq av\delta_C\}
 \leq\frac{10}{a\sqrt3}\sqrt{\frac{K_H}{v^2}}.}
 \tag{RC28}
\]

Thus a scale-uniform probability \(p>0\) of this explicitly
certified relay-to-variance ratio would force
\(K_H/v^2\geq3a^2p^2/100\). These are lower-target criteria,
not a conclusion that such components have positive
probability. In particular the unconditioned original
current law, the loss-selected law, and the positive
coefficient expansion in Section 2 have not been identified
with one another.

## 6. Source-scale ceilings and finite certification scope

The new gain is not automatically swallowed by the old
single-edge variance-square budget. Its terms are positive
first derivatives of the fourth deficit, or positive
returns to those derivatives. Nevertheless bounded
interfaces still cannot carry the required original-scale
amplitude.

Take the original normalized critical source and a finite
outer graph. For all possible bond endpoints use the
all-site bound
\(M_R=\sup_x\mu(\sigma_xX_R)\), as in CI33. Every free
subgraph/source restriction has variance at most one and
row \(c_u\leq M_R\). The inherited GKS/CJN bounds in CI6 give
\(d_u\leq2Vc_u\leq2M_R\) and
\(\ell_{ux}\leq16Vc_uc_x\leq16M_R^2\).

If the chosen interface has \(m\) nonzero physical bonds,
then \(Q\geq\sum_{uv}K_{uv}^2\), since all correlation
products in RC16 are nonnegative and its diagonal terms
are one. Hence the normalized first coefficient satisfies

\[
 \boxed{
 \frac{a_0}{\max\{1,\sqrt Q\}}
 \leq16M_R^2\sqrt m.}
 \tag{RC29}
\]

For \(Q\geq1\), use
\(\sum K_{uv}\leq\sqrt m\,\sqrt Q\); for \(Q\leq1\),
the same bound is at most \(\sqrt m\). This applies also to
the optimized certificate RC22. In particular, if
\(\sqrt{m_R}M_R^2=o(B_R)\), this *first-coefficient
certificate* is \(o(B_R)\). An order-\(B_R\) value requires
at least \(m_R\) of order \((B_R/M_R^2)^2\), up to its
specified constant. This is a ceiling for the certificate,
not an upper bound on the full many-bond response.

There is a parallel bounded-port ceiling for the relay.
Let \(n_A\) be the number of retained-side vertices incident
to the chosen cut. The positive-semidefinite matrix
\(\mathsf M=\mathsf K G_B\mathsf K^T\) has nonnegative
entries and
\[
 \sum_{u,x}\mathsf M_{ux}
 \leq n_A\operatorname{Tr}\mathsf M,\qquad
 Q=\operatorname{Tr}(G_A\mathsf M)\geq
      \operatorname{Tr}\mathsf M.
\]
The first inequality is Cauchy applied to
\(\mathsf M_{ux}\leq\sqrt{\mathsf M_{uu}\mathsf M_{xx}}\);
the second uses \(G_A(u,u)=1\) and nonnegative off-diagonal
entries. RC24 therefore gives

\[
 \boxed{
 \frac{a_1}{5\max\{1,Q\}}
 \leq\frac{16}{5}\,n_A M_R^2.}
 \tag{RC30}
\]

Thus a bounded number of retained-side ports remains
negligible relative to \(B_R\). Growing physical cuts are
not excluded by RC29--RC30, but their normalized source
response has to be proved; the number of cut bonds alone
does not prove it.

The original current statement RC10 is different. It is
an unconditional lower bound on the *full integrated*
pure cut response, of order \(B_R^2\), together with an
upper bound of order \(B_R^{3/2}\). The relay is a
computable lower certificate for that response. RC10 does
not reverse the inequality \(\gamma_C\leq I_C\), so it
does not pay the relay floor in RC27.

### Finite moment and replica bookkeeping

The initial objective \(a_0\) in RC17 has degree at most
three in ordinary child moments, since
\(d_u=3V c_u-\mu(X^3\sigma_u)\). Its denominator is handled
through a certified quadratic cell for \(Q\). The factored
relay numerator \(G_B\,\ell_{ux}^A\) can have degree four
when written in separate child moment tables. In an
explicitly enforced product cut law, independent factors
can be combined within a copy; that product structure
must be retained. No determinant, quotient, square root,
or optimized cone is mislabeled as a single affine cut.

All comparison models in Sections 3--5 have their stated
free internal laws and their actual partial cut
couplings. A physical full-state or finite-volume
variance upper bound must accompany RC21, RC22, or RC26
before claiming a Binder threshold in that target state.
This is complementary to the finite-to-original
acceptance rules in
[finite-volume-aggregation-transfer.md](finite-volume-aggregation-transfer.md).

## 7. Relation to the current parallel inputs

The following new session-3 manuscripts were read at the
frozen baseline, with their hypotheses and proofs used
only at the stated scope.

- [mixed-current-budget.md][MC], blob
  d24c1c9f0dea1c8f44e537f83c8ed39f482915c4, MC3--MC4,
  gives the exact mixed row/visit budget; MC13--MC15 pays
  source avoidance under the original loss-selected law.
  Its original component and visit conventions are used
  in RC1--RC6. It does not by itself lower-bound the
  Schur-return functional \(\gamma_C\).
- [native-hit-attribution.md][HA], blob
  077fe0bd176659dad31585e92283404849afbabb, gives a genuine
  first-hit attribution along the actual deletion cascade,
  including the source-box conditioning and selection
  information costs. Its native probe and successive
  current laws are not substituted for the one original
  component in RC3 or RC27.
- [pin-forcing-persistence.md][FP], blob
  5053c5e261140fbfa38368d1267b9303d30e3f28, FP10--FP20,
  uses residual visits to pay every sequential regression
  loss by first hits and proves a fixed-time \(cB_R\)
  *pin* nonlinearity budget. The compensated generator in
  FP24--FP30 has its own exact signed source and
  hypotheses. These results do not assert that the
  zero-field cut fourth response \(I_C\) is of order
  \(B_R\); RC10 shows why the two responses must remain
  distinct on a vanishing-Binder branch.
- [relative-pin-transport.md][RP], blob
  0a01230ea1766eef2bfb6fdf1ddae630dc8a819e, RP1,
  RP17--RP33, transports pure interaction pressure to
  ordinary independent pin feedback, with relative
  avoidance and counting costs paid. It can retain
  existing labelled loss mass. It does not create a
  positive probability for the relay event in RC28.

The unchanged [cascade-field-stability.md][CF], blob
80eae021dddb88137610406c86a445176c308dba, is used at its
explicit single-step CF9 scope for RC7; its whole-history
budget is not needed. That single-step identity belongs
to the cited Phase-1 GG22 source, not to this note.

Session 4's [fk-cut-contact.md][KC] supplies a different
normalized lower certificate for deletion *variance*,
including singleton connectors and repeated-contact
costs. The relay here instead contracts a cut-return
matrix with \(\ell^D_{ux}(X_D)\), a nonlinear response in
the true free complement. A variance contact lower
bound cannot replace this response factor. The existing
KC contact-retention and overlap costs are not declared
paid by RC26.

### Remaining target

The finite theorem now supplies a concrete positive
collective certificate, a polynomial normalization
cost, and a quantitative original-law budget. The next
geometric question is whether a growing, properly
normalized cut-return structure can make
\(E_{\mathbb Q}\gamma_C\) comparable to \(K_H\), or can
give a fixed positive fraction of the loss-selected
event in RC28. Either would force an explicit Binder
floor by RC27--RC28.

The proved lower scale for the full cut response is
only \(B_R^2\), and its proved upper scale is
\(B_R^{3/2}\). The positive coefficient theorem,
Gaussian normalization, and the new finite relay do
not close that remaining amplitude gap.

### Publication scope at main@48c9ff93dc64f880e7aa12d64d5528021dff930c

The new session-3 [current-occupation-law.md][CO-new],
CO3--CO4 and CO17--CO20, exactly recovers the original
marked internal component by variance-loss selection
from the deletion history, and pays a fixed bond's
thermal response over that whole history. The tested
record function must remain fixed on the original
record space. Thus this occupation theorem does not
replace the original complement \(H\setminus C\) in
RC26 by the current remainder, or pay a growing,
history-adapted cut in the restoration laws \(H_s\).
[native-revisit-budget.md][NR-new], NR1--NR7, now pays
all native hits and revisits with the actual variance
clock; its remaining-variance and selection-cost
qualifications remain essential.

[pin-production-measure.md][PM-new], PM8--PM16, and
[marked-pin-lift.md][ML-new], ML13--ML26, strengthen
the earlier pin frontier: ordinary fixed-time pure
nonlinearity and terminal complement feedback differ
by \(o(B_R)\), and the comparison retains the complete
marked space with the correct three-source marginal.
The full-record TV statement concerns ML's specified
direct-hit-only rejection construction; it does not
identify every lift with the same physical marginal.
The pin quantities have matching order \(B_R\), while
RC10 concerns the different zero-field cut fourth
response. None of these new statements supplies the
relay floor in RC27 or changes the proved RC10 range.
Only the relevant scope and proof sections were read
for this publication update; no derivation or checker
was rerun.

## References and attribution

- Federico Camia, Jianping Jiang and Charles M. Newman,
  [Monotonicity of Ursell functions in the Ising model](https://arxiv.org/html/2207.12247v2),
  Lemma 1 and equation (25) for switching; Lemmas 2--3,
  equations (26)--(37), and Proposition 1 for the
  coefficient sign; Theorem 1 for coupling
  monotonicity. The primary coefficient statement was
  read for this new use. The finite leaf extension,
  normalized response transport, and interface
  applications are derived above.
- [collective-response-flow.md](collective-response-flow.md),
  CR21--CR32: the exact cross channel, its homogeneous
  critical six-cycle obstruction, and the original
  single-coordinate curvature budget.
- [cyclic-interface-response.md](cyclic-interface-response.md),
  CI6, CI33--CI39: the inherited positive response
  bounds and the all-site source normalization.
- [CF9][CF] and its explicitly cited
  [Phase-1 ghost-critical-geometry.md][GG], GG5,
  GG7--GG8, GG22: the original complete-component
  field identity and positive six-leg activity.
  RC7--RC8 retain the exact coefficient needed for
  the original-law lower bound.
- [RP20][RP] and its cited Lee--Yang source ledger:
  the finite positive-source zero product used for
  the elementary sixth-cumulant bound RC9.

[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[HA]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-hit-attribution.md
[FP]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-forcing-persistence.md
[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-pin-transport.md
[CF]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/cascade-field-stability.md
[KC]: https://github.com/TheorySwampland/ising-model-cache/blob/cda7b232ea2e2dd6aaf430f2127e4e5f292209d8/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/fk-cut-contact.md
[GG]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md
[CO-new]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/current-occupation-law.md
[NR-new]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-revisit-budget.md
[PM-new]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-production-measure.md
[ML-new]: https://github.com/TheorySwampland/ising-model-cache/blob/48c9ff93dc64f880e7aa12d64d5528021dff930c/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-pin-lift.md
