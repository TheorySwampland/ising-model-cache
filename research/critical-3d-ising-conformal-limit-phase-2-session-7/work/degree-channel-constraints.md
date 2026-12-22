# Closed-neighbor constraints for the remaining degree channel

**Twelfth-batch continuation.** [IM](cluster-iic-scalar-identification.md) supplies the missing two-endpoint input: the original-Ising degree histogram and the bounded coordinate \(U_R\) now converge to deterministic IIC-identified constants. DG's finite-vector insufficiency and Ward-rank statements remain correct; the new theorem selects the actual value using additional information. Complete quartic bond marks and their cluster selection contrasts are likewise identified at each fixed hardness.

**Date:** 2026-10-28, America/Los_Angeles. Eleventh exploration batch.
**Status:** author derivation with the inherited inputs identified below,
not independent review or formal certification. The complete
[ENTRY.md](../ENTRY.md) was reread. The original conformal-limit
proposition remains open.

This note adds a complete local bond-contact family and uses it to
constrain the nonlinear degree channel left by BD. It also records
two useful limits of the resulting constraints.

- The new contacts hold in the actual quartic/FK law, with its
  complete conditional opening intensities. They enlarge the
  constraint family available to session 8's spectral certificate.
- For ordinary Ising, they give exact asymptotic relations between
  the selected cluster's degree histogram and the degrees seen
  across its closed incident edges. Nonnegativity supplies an
  explicit additional bound on BD's remaining scalar coordinate.
- Every degree from one through six occupies a uniformly positive
  weighted fraction of a critical Ising cluster selected by the
  actual squared-source-mass bias, with probability tending to one.
  This does not say that these fractions have deterministic limits.
- All root-histogram and closed-neighbor positivity constraints still
  permit a nondegenerate interval of the remaining coordinate.
  Separately, the first nontrivial hardening order of the entire
  fixed-degree polynomial radial Ward hierarchy has only one new
  row beyond its leading degree balance. That row is already a
  moment of the closed-neighbor relation.

The last two statements are obstructions to specified attempts to
close the channel. They are not counterexamples to concentration
under the actual FK measure.

**Concurrent scope.** Session 8's
[cluster-mark-spectral-constraints.md][SC], SC1--SC49, was read in
full at main 0b0279a3e709174b94e363dde490f7096df736fb.
It identifies the exact finite-source scalar spectral atom,
pays the comparison with the ordinary cluster walk, and separates
variation of empirical means from invariant variation inside a
limiting rooted law. Its adoption of our complete squared-degree
representative is credited there. Those spectral arguments are not
repeated here. The new bond contacts below can be inserted into its
SC32--SC36 certificate, with their own explicitly paid costs.

## 1. Actual laws and an edge-excluded contact

Initially use a finite free cubic graph, with all source collars in
its interior. The infinite-volume statements follow in the same free
state as the preceding notes. There are two model scopes:

- Ordinary Ising: \(\phi_x=s_x\), \(\beta>0\), and
  \(p=1-e^{-2\beta}\), \(q=1-p\).
- Actual quartic: \(\phi_x=r_xs_x\), \(v=(8g)^{-1}\), with
  sufficiently large \(g\), \(\beta\) in a fixed compact
  \(I\subset(0,\infty)\), and
  \[
   p_{xy}(r)=1-e^{-2\beta r_xr_y},\qquad
   \bar p_{xy}(\omega)=E[p_{xy}(r)\mid\omega].
  \]

Given the physical spins, the FK bonds are independent, with
opening probabilities \(p_{xy}(r)\mathbf1_{\{s_x=s_y\}}\).
For ordinary Ising, \(p_{xy}=\bar p_{xy}=p\).
Whenever a vanishing growing-source error or an attained empirical
limit is asserted below, the coupling is that model's own critical
coupling; more generally the argument applies with the explicit
premise \(\chi_R\to\infty\). The finite identities themselves
require no criticality.
Write
\[
 k_x=\sum_{y\sim x}\omega_{xy},\qquad
 S_w=\sum_xw_xs_x,\qquad
 V_w=ES_w^2,\qquad \chi_w=V_w/\|w\|_2^2.
 \tag{DG1}
\]

Fix any \(f:\{0,\ldots,5\}\to\mathbb R\). Its value at 6 can
be assigned arbitrarily if it occurs multiplied by \(6-k_x=0\).
The following centered record uses the degree with the current
edge deleted:
\[
 \mathcal N_{f,w}=
 \sum_xw_xs_x\sum_{y\sim x}
 f(k_x-\omega_{xy})
       [\omega_{xy}-p_{xy}(r)\mathbf1_{\{s_x=s_y\}}].
 \tag{DG2}
\]
For every directed edge, its coefficient is independent of that
edge when the other bonds and physical spins are held fixed.
Consequently
\[
 E[\mathcal N_{f,w}\mid\phi]=0,\qquad
 \boxed{\|\mathcal N_{f,w}\|_a
       \le C\sqrt a\,\|f\|_\infty\|w\|_2,\quad a\ge2.}
 \tag{DG3}
\]
Here and below constants are uniform in the finite source support.

For completeness, this does not assume independence of the summands
in DG2. Conditional on \(\phi\), apply the bounded-difference
martingale estimate to the independent bonds. Switching a bond
\(xy\) changes its own term at each endpoint by at most
\(\|f\|_\infty\), and changes at most five other coefficients
there by at most \(2\|f\|_\infty\). Its total range is therefore at
most \(11\|f\|_\infty(|w_x|+|w_y|)\). The sum of squared ranges
is at most \(C\|f\|_\infty^2\|w\|_2^2\). The conditional mean
is zero, so the elementary exponential bounded-variable estimate
and its moment consequence prove DG3.

Conditional on \((s,\omega)\), the radii are independent of the
cluster colors. Thus \(p_{xy}\) becomes its exact conditional mean
\(\bar p_{xy}\). Define the bounded complete bond mark
\[
 \boxed{
 Z_f(x)=k_x f(k_x-1)
   -\frac12\sum_{y\sim x}\bar p_{xy}
       [f(k_x-\omega_{xy})+f(k_y-\omega_{xy})].}
 \tag{DG4}
\]
The product \(k_xf(k_x-1)\) is zero at \(k_x=0\).
The exact conditional equation is
\[
 \sum_xw_xs_x Z_f(x)
       =E[\mathcal N_{f,w}\mid s,\omega]-\mathcal G_{f,w},
\]
\[
 \mathcal G_{f,w}
   =\frac12\sum_{x}\sum_{y\sim x}
         (w_x-w_y)\bar p_{xy}s_x f(k_y-\omega_{xy}).
 \tag{DG5}
\]
It is obtained by exchanging \(x,y\) in the term carrying \(s_y\).
In particular every term on both sides retains the same actual
joint law.

For the rest of the note take
\[
 w_R(x)=\theta(x/R),\qquad
 \theta(z)=\prod_{i=1}^3\operatorname{sech}z_i .
 \tag{DG6}
\]
Its bounded logarithmic gradient gives
\(|w_x-w_y|\le C R^{-1}(w_x+w_y)\) on neighboring sites.
Conditional coloring therefore bounds
\(\|\mathcal G_{f,w_R}\|_a\) by
\(C R^{-1}\|f\|_\infty\|S_{w_R}\|_a\). DG3 and the inherited
actual sign moment envelope imply
\[
 \boxed{
 \frac{\|\sum_xw_R(x)s_xZ_f(x)\|_a}{\sqrt{V_R}}
       \le C_{g,a}\|f\|_\infty
                        [\chi_R^{-1/2}+R^{-1}].}
 \tag{DG7}
\]
For ordinary Ising the \(g\) subscript is absent. Other fixed smooth
sources use the inherited source-gradient envelope; DG6 suffices
for the statements here and agrees with SC's chosen source.

## 2. Complete constraints under the cluster bias

For each cluster let
\[
 W_C=\sum_{x\in C}w_x,\qquad
 \mathbb Q_w(d\omega,C)=\frac{W_C^2}{V_w}\mathbb P_\omega(d\omega),
 \qquad
 \langle F\rangle_{C,w}=\frac1{W_C}\sum_{x\in C}w_xF_x.
 \tag{DG8}
\]
The actual radius law may be retained as an additional conditional
variable, but the weight in DG8 depends only on bonds.
Conditional fair coloring turns DG7 at \(a=2\) into
\[
 \boxed{
 \|\langle Z_f\rangle_{C,w_R}\|_{L^2(\mathbb Q_R)}
        \le C_g\|f\|_\infty\delta_R,\qquad
 \delta_R=\chi_R^{-1/2}+R^{-1}\longrightarrow0.}
 \tag{DG9}
\]
All fixed \(f\)'s can be taken simultaneously, since their space
is finite dimensional.

The mark \(Z_f\) is bounded and continuous in the complete bond
record. Its exponential locality follows from CC's corresponding
property of \(\bar p\); this is not a finite hardening truncation.
Every actual empirical rooted limit constructed in CM therefore
satisfies
\[
                              \eta(Z_f)=0 .
 \tag{DG10}
\]
Equivalently, in SC's finite-source Hilbert space,
\(\|\Pi_R Z_f^\sharp\|_R\le C_g\|f\|_\infty\delta_R\).
DG9 is thus a new paid constraint for the Poisson--Ward certificate.
For \(f\equiv1\), DG4 is exactly the old mark \(k_x-I_x\).
General \(f\) retains degree information at both ends of the edge;
it is not a new name for the constant-coefficient balance.

### 2.1 Closed-neighbor records

Define
\[
 C_f(x)=\sum_{y\sim x}(1-\omega_{xy})f(k_y),\qquad
 L_f(x)=\frac{2q}{p}k_xf(k_x-1)-(6-k_x)f(k_x).
 \tag{DG11}
\]
A closed neighbor is counted whether or not it belongs to the
selected cluster through a different path. No assumption about
that global connectivity is made.

First set \(\bar p=p\) in DG4 and call the resulting algebraic
mark \(Z_f^0\). Its neighbor sum splits into open and closed
edges. On open edges the signs at the endpoints agree, so
\[
 \begin{split}
 &\sum_xw_xs_x
  \left[\sum_{y\sim x}\omega_{xy}f(k_y-1)
                         -k_xf(k_x-1)\right]\\
 &\qquad=\sum_{\{x,y\}}\omega_{xy}s_x(w_x-w_y)
                                  [f(k_y-1)-f(k_x-1)] .
 \end{split}
 \tag{DG12}
\]
The right side has the same \(O(R^{-1})\) source cost as DG5.
Substitution in DG4 gives the exact field relation, with this
displayed gradient denoted by \(\mathcal A_{f,w}\),
\[
 \sum_xw_xs_x(C_f-L_f)(x)
      =-\frac2p\sum_xw_xs_xZ_f^0(x)-\mathcal A_{f,w}.
 \tag{DG13}
\]

For ordinary Ising, \(Z_f^0=Z_f\), so DG9 and DG12 prove
\[
 \boxed{
 \|\langle C_f-L_f\rangle_{C,w_R}\|_{L^2(\mathbb Q_R)}
                    \le C_I\|f\|_\infty\delta_R.}
 \tag{DG14}
\]
For the actual quartic model define the **exact** deformation
\[
 \Delta_f(x)=\frac2p[Z_f(x)-Z_f^0(x)],\qquad
                     \|\Delta_f\|_\infty\le C_Iv\|f\|_\infty .
 \tag{DG15}
\]
CC38 pays the bound; its complete \(\bar p\) remains in the
definition. The actual statement is
\[
 \boxed{
 \|\langle C_f-L_f-\Delta_f\rangle_{C,w_R}\|_{L^2(\mathbb Q_R)}
                    \le C_g\|f\|_\infty\delta_R.}
 \tag{DG16}
\]
Thus the corresponding attained empirical laws obey
\(\eta(C_f)=\eta(L_f+\Delta_f)\) exactly. At fixed \(g\), deleting
\(\Delta_f\) would leave an \(O(v)\) error. DG10, DG15 and DG16
retain every order.

For \(f(k)=\mathbf1_{\{k=j\}}\), write
\[
 P_{j,R}=\langle\mathbf1_{\{k=j\}}\rangle_{C,w_R},\qquad
 \mathcal C_{j,R}
     =\left\langle\sum_{y\sim x}(1-\omega_{xy})
                           \mathbf1_{\{k_y=j\}}\right\rangle_{C,w_R}.
\]
For ordinary Ising DG14 becomes
\[
 \boxed{
 \mathcal C_{j,R}
       =\frac{2q}{p}(j+1)P_{j+1,R}
                    -(6-j)P_{j,R}+o_{L^2(\mathbb Q_R)}(1),
                 \qquad j=0,\ldots,5,}
 \tag{DG17}
\]
with the error bounded by \(C_I\delta_R\).
Both \(\mathcal C_{j,R}\) and \(P_{j,R}\) are nonnegative.
For \(j=6\), \(\mathcal C_{6,R}=0\) pointwise: a closed edge
cannot end at a vertex of degree six.

The relations are compatible with the old degree constraint:
summing DG17 recovers \(E_C k=6p+o_{L^2}(1)\).
They additionally give, for example,
\[
                 P_{5,R}\le\frac{12q}{p}P_{6,R}
                                     +o_{L^2,+}(1).
 \tag{DG18}
\]
The notation means that the positive part of the violated
inequality has \(L^2\) norm tending to zero.

## 3. The actual Ising histogram is close to one bounded segment

Here and through Section 5 use the ordinary critical Ising law.
BD12 gives, for every degree mark \(f\),
\[
 F_{f,w}=z_fS_w+c_fR_w-a_fS_{\mathsf Lw}
                                      +\hbox{contact}.
 \tag{DG19}
\]
The contact has norm \(C_{I,a}\|f\|_\infty\|w\|_2\).
The coefficients are BD10's exact three-value formulas.

The purely combinatorial NG30--NG33 coloring construction supplies
a first-color representative
\(\overline R_w=\sum_xw_xs_x h_x\), with \(0\le h_x\le3\), and
\[
                  \|R_w^{[1]}-\overline R_w\|_2
                                \le CR^{-1}\sqrt{V_R}.
\]
This construction uses only the six-neighbor coloring table and
source reindexing, so it applies to ordinary Ising as well.
Project DG19 onto first color, and use this relocation. Projection
contracts the contact norm and removes the other colors of \(R\).
Consequently, with
\[
                         U_R=\langle h\rangle_{C,w_R}\in[0,3],
\]
\[
 \boxed{
 \|P_{j,R}-\pi_j(U_R)\|_{L^2(\mathbb Q_R)}
                  \le C_I\delta_R,\qquad
 \pi_j(u)=z_{\mathbf1_{\{k=j\}}}
                        +c_{\mathbf1_{\{k=j\}}}u.}
 \tag{DG20}
\]
No decay estimate for a higher-color covariance is needed in this
step. Both fields after projection have coefficient supported by
\(w\), so there is no missing zero-source cluster.

The functions \(\pi_j\) are explicit. Put
\[
 t_i=\frac{1-q^{2i}}{1+q^{2i}}=\tanh(2i\beta),\qquad
 d=t_1+t_2-t_3=t_1t_2t_3 .
\]
For \(j=1,\ldots,6\) set
\[
 H_i^{(j)}
   =\frac{p^j q^{3+i-j}}{1+q^{2i}}
       \left[\binom{3+i}{j}-\binom{3-i}{j}\right],
                  \qquad i=1,2,3,
 \tag{DG21}
\]
interpreting a term with zero binomial difference as zero.
Then
\[
 b_j=\frac{H_1^{(j)}+H_2^{(j)}-H_3^{(j)}}d,\quad
 z_j=\frac32H_2^{(j)}+b_j(1-\tfrac32t_2),\quad
 c_j=H_1^{(j)}-\tfrac12H_2^{(j)}-b_j(t_1-\tfrac12t_2),
\]
\[
                            \pi_j(u)=z_j+c_ju,\qquad \pi_0(u)=0 .
 \tag{DG22}
\]
Linearity of the degree identities gives, for every real \(u\),
\[
 \sum_{j=0}^6\pi_j(u)=1,\qquad
 \sum_{j=0}^6j\pi_j(u)=6p,\qquad
 \sum_{j=0}^6j^2\pi_j(u)=z_2^{\rm sq}+c_2^{\rm sq}u,
\]
\[
                    c_2^{\rm sq}=p^2\rho_\beta/4>0,
 \tag{DG23}
\]
where \(z_2^{\rm sq}\) and \(\rho_\beta\) are BD17's coefficients.
The final slope is strictly positive. Thus varying \(u\) genuinely
changes the quadratic-degree mean.

### 3.1 Uniform positive frequencies on the actual biased cluster

The following explicit bound holds:
\[
 \boxed{
 \pi_j(u)\ge c_*:=\frac1{97200}
 \quad\text{for }1\le j\le6,\quad 0\le u\le3,\quad
                         \frac25\le q\le\frac23 .}
 \tag{DG24}
\]
Section 5 supplies an exact rational polynomial certificate.

This parameter interval contains the actual critical value.
Indeed the high-temperature path expansion bounds the
susceptibility by the non-backtracking walk sum when
\(5\tanh\beta<1\), giving
\(\beta_c(\mathbb Z^3)\ge\operatorname{arctanh}(1/5)\).
For this bound, extracting a self-avoiding path from each
two-source high-temperature graph leaves an even graph; dropping
the avoidance restriction bounds its path count by
\(6\cdot5^{n-1}\). Conversely, ferromagnetic comparison with
an embedded square lattice gives
\(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)
=\tfrac12\log(1+\sqrt2)\).
The exact square-lattice value is the primary theorem cited below.
Therefore
\[
       \sqrt2-1\le q_c=e^{-2\beta_c(\mathbb Z^3)}\le2/3,
             \qquad \sqrt2-1>2/5 .
 \tag{DG25}
\]
No numerical estimate of the three-dimensional critical coupling
is used.

Combining DG20 and DG24 proves a concrete biased frequency theorem:
\[
 \boxed{
 \mathbb Q_R\!\left(\min_{1\le j\le6}P_{j,R}<c_*/2\right)
          \le C_I\delta_R^2\longrightarrow0.}
 \tag{DG26}
\]
The constant includes the fixed \(c_*^{-2}\).
All six positive degrees thus have a positive weighted density,
with probability tending to one under the actual critical
squared-source-mass bias. It is the empirical fraction in the
selected cluster, not just a positive unweighted one-point
probability. The isolated-cluster fraction satisfies separately
\[
 E_{\mathbb Q_R}P_{0,R}^2
   =\frac{\sum_xw_R(x)^2\mathbb P(k_x=0)}{V_R}
                         \le\chi_R^{-1}\longrightarrow0 .
\]
Since the histograms and \(U_R\) are bounded, DG20 also gives
every fixed \(L^a\) approximation by interpolation. Neither
DG20 nor DG26 proves that \(U_R\) has a deterministic limit.

## 4. What closed-neighbor positivity adds, and what it cannot fix

Insert DG20 in DG17 and define
\[
 \kappa_j(u)=\frac{2q}{p}(j+1)\pi_{j+1}(u)
                                  -(6-j)\pi_j(u),\quad 0\le j\le5.
 \tag{DG27}
\]
Then
\[
 \|\mathcal C_{j,R}-\kappa_j(U_R)\|_{L^2(\mathbb Q_R)}
                         \le C_I\delta_R .
\]
Thus every possible limiting law of \(U_R\) is supported on
\[
 J_\beta=\{u\in[0,3]:\kappa_j(u)\ge0\text{ for }0\le j\le5\}.
 \tag{DG28}
\]
This is a genuine new positivity restriction on the actual
remaining coordinate.

For example let
\[
 a=\frac{p^5}{1+q^4},\qquad b=\frac{6p^5q}{1+q^6},\quad
 A=1-\tfrac32t_2,\qquad B=t_1-\tfrac12t_2>0 .
\]
Direct substitution in DG22 gives
\[
 \kappa_5(u)
   =-\tfrac32a-\frac{a+b}{d}A
       +u\left[\tfrac12a+\frac{a+b}{d}B\right].
\]
Its slope is strictly positive, so
\[
 \boxed{
 u\ge \ell_\beta:=
 \max\left\{0,\,
   \frac{3ad+2(a+b)A}{ad+2(a+b)B}\right\}
                  \quad\text{for every }u\in J_\beta .}
 \tag{DG29}
\]
For the algebraic endpoint \(q=2/3\), this bound is
\(\ell_\beta=611/775\). That endpoint is an example, not an
identification of the three-dimensional critical value.
The general parameter-dependent formula DG29 is the claimed
bound.

The same exact polynomial certificate as below proves
\[
 \boxed{
      \kappa_j(u)>0
       \quad(0\le j\le5,\ 1\le u\le3,\ 2/5\le q\le2/3).}
 \tag{DG30}
\]
Hence \(J_\beta\) always contains the whole interval \([1,3]\)
in this range. All histogram normalization, mean-degree,
root-histogram positivity, and these closed-neighbor positivity
constraints therefore leave a nondegenerate range of quadratic
means, of width at least \(2c_2^{\rm sq}>0\).

This is a precise obstruction for that list of constraints.
For instance one may let a formal variable take the values 1 and 3
with positive probabilities, and assign the degree and closed-neighbor
vectors by \(\pi(U)\) and \(\kappa(U)\). These finite vectors satisfy
every displayed constraint and have nonzero quadratic-mean
variance. They have not been realized as an FK configuration
law, an attainable empirical law, or even a full rooted-network
law. Thus they do not refute concentration in the actual model.
They show why the displayed positivity conditions alone cannot
prove it.

## 5. Exact polynomial positivity certificate

This section makes DG24 and DG30 reproducible without a
floating-point critical-temperature input.

Let
\[
 D_i=1+q^{2i},\quad T_i=1-q^{2i},\quad
                 D=T_1T_2T_3>0.
\]
The three binomial-difference rows in DG21, indexed by \(j=1,\ldots,6\),
are
\[
 (2,5,4,1,0,0),\qquad
 (4,10,10,5,1,0),\qquad
 (6,15,20,15,6,1).
\]
For fixed \(j\), put \(i_0=\max(1,j-3)\),
\(M_j=p^j q^{\max(4-j,0)}\), and
\(N_i=n_{ij}q^{i-i_0}\), with a zero coefficient meaning the
zero polynomial. Define
\[
 H=N_1D_2D_3+N_2D_1D_3-N_3D_1D_2,
\]
\[
 \begin{split}
 U_j&=3N_2DD_1+H(2D_2-3T_2)D_1,\\
 V_j&=2N_1D_2D-N_2D_1D
                           -H(2T_1D_2-T_2D_1).
 \end{split}
\]
Then the exact expression is
\[
                    \pi_j(u)=
       M_j\frac{U_j(q)+uV_j(q)}{2D_1D_2D}.
 \tag{DG31}
\]
The numerator polynomials have degree at most 16.

Here is the finite positivity certificate used. Express each
numerator in the Bernstein basis on each of
\[
 [2/5,1/2],\qquad [1/2,3/5],\qquad [3/5,2/3].
\]
Every Bernstein coefficient, on all three intervals and at
both indicated \(u\)-endpoints, is at least the listed rational
number:

| \(j\) | Numerators \(U_j+uV_j\), \(u=0,3\): lower bound |
| --- | ---: |
| 1 | \(1\) |
| 2 | \(4\) |
| 3 | \(6\) |
| 4 | \(3\) |
| 5 | \(1\) |
| 6 | \(3/100\) |

These inequalities are exact rational arithmetic. To specify a
direct verification formula, if \(P(q)=\sum_{i=0}^n a_iq^i\)
on an interval \([l,r]\), its Bernstein coefficient number \(k\)
is
\[
 B_k=\sum_{m=0}^k
       \frac{\binom{k}{m}}{\binom{n}{m}}
       (r-l)^m
          \sum_{i=m}^n a_i\binom{i}{m}l^{i-m}.
 \tag{DG32}
\]
Substitution of the explicitly specified polynomials in DG31
gives the table. Since the Bernstein basis is nonnegative and
sums to one, the numerator is at least \(3/100\).
Also \(M_j\ge1/729\) and
\(2D_1D_2D<4\) on the interval. This proves DG24. Linearity
in \(u\) pays the whole interval between 0 and 3.

For DG30, let \(P_j=U_j+uV_j\). After removing its positive
factor and retaining the same denominator as DG31, the
closed-neighbor numerator is
\[
 \begin{array}{ll}
 K_0=2P_1,&
 K_j=(j-6)P_j+2(j+1)P_{j+1},\quad j=1,2,3,\\
 K_4=-2P_4+10qP_5,&K_5=-P_5+12qP_6.
 \end{array}
\]
The positive factor is \(q^4\) for \(j=0\) and \(M_j\) for
\(1\le j\le5\). At \(u=1,3\), on the same three intervals,
every Bernstein coefficient has the following lower bounds:

| \(j\) | Closed-neighbor numerator \(K_j\): lower bound |
| --- | ---: |
| 0 | \(3\) |
| 1 | \(9\) |
| 2 | \(14\) |
| 3 | \(10\) |
| 4 | \(2\) |
| 5 | \(2/5\) |

The degrees are at most 16, and all entries were checked using
DG32 over rational numbers. The factors and denominator are
strictly positive. Linear interpolation in \(u\) proves DG30.
These are finite polynomial proofs of the stated inequalities,
not numerical evidence for a critical limiting law.

## 6. The first nontrivial Ward rows are redundant

Return to the actual large-\(g\) quartic/FK model, with all
moments and remainders at the same fixed \(\beta\in I\).
Use the complete radial Ward marks adopted in CM and SC:
\[
 F_k=4g(\rho_{2k+3}-\rho_{2k+1})
       -2k\rho_{2k-1}
       -\beta\sum_{e:\,|e|_1=1}E[r_e^{2k}r_0\mid\omega],
                 \qquad k\ge0,
 \tag{DG33}
\]
omitting the middle term at \(k=0\).
All attainable empirical laws satisfy \(\eta(F_k)=0\).
Their finite-source contact budgets remain those of CM/SC.

The fixed-bond expansion from BD gives, with
\[
 \ell_x=b_\beta k_x-6\beta,\quad
 H_x=-h_\beta k_x,\quad
 b_\beta=2\beta/p,\quad h_\beta=q b_\beta^2,\quad
 a_x=\ell_x-\tfrac32,
\]
\[
 E[u_x^2\mid\omega]=v+v^2U_x+O_\kappa(v^3),\qquad
 E[u_x^3\mid\omega]=v^2T_x+O_\kappa(v^3),
\]
\[
 U_x=\ell_x^2-6\ell_x+\tfrac{39}{4}+H_x,\qquad
 T_x=3\ell_x-\tfrac{15}{2},\qquad u_x=r_x-1.
\]
Write \(B_x^{(2)}\) for BD27's second-order mean coefficient,
so \(E u_x=va_x+v^2B_x^{(2)}+O_\kappa(v^3)\).
For every fixed nonnegative integer \(n\),
\[
 \begin{split}
 \rho_n={}&1+v\left[na_0+\binom n2\right]\\
 &+v^2\left[nB_0^{(2)}+\binom n2U_0+
                  \binom n3T_0+3\binom n4\right]
                       +O_{\kappa,n}(v^3).
 \end{split}
 \tag{DG34}
\]
The neighboring mixed moment needed at the next order is
\[
 E[r_e^{2k}r_0\mid\omega]
       =1+v\left[2k a_e+\binom{2k}{2}+a_0\right]
                                 +O_{\kappa,k}(v^2).
 \tag{DG35}
\]
The remainders are complete rooted bond-oscillation bounds
for each fixed \(k,n\), obtained by the same finite Cauchy
derivatives as BD. They are not asserted uniform as \(k\)
grows with \(g\).

Put
\[
 \mathsf S=\ell_0-6\beta,\qquad
 \mathsf T=\ell_0^2+H_0-\beta\sum_{e:\,|e|_1=1}\ell_e .
\]
Substitute DG34--DG35 in DG33. The common \(B_0^{(2)}\)
cancels when subtracting \(F_0\), giving
\[
 \boxed{
 F_0=\mathsf S+O_\kappa(v),\qquad
 F_k-F_0=2kv[\mathsf T+(k-2)\mathsf S]
                                  +O_{\kappa,k}(v^2).}
 \tag{DG36}
\]
For example the differences of the binomial coefficients for
\(n=2k+1\) and \(n+2\) are \(2n+1,n^2\), and
\(n(n-1)(2n-1)/6\) at orders two, three and four.
Those identities give DG36 directly; no derivative of
\(\beta_c(g)\) is involved.

Consequently the entire fixed-degree hierarchy satisfies
\[
 \boxed{
 F_k-kF_1+
       [k-1-2k(k-1)v]F_0=O_{\kappa,k}(v^2).}
 \tag{DG37}
\]
Thus, through order \(v\), adding any finite number of higher
polynomial Ward marks gives no new row beyond \(F_0,F_1\).

The leading two empirical constraints are
\[
 \eta(k_0)=6p+O(v),\qquad
 b_\beta^2\eta(k_0^2)-\beta b_\beta\eta((Ak)_0)
                     =72\beta^2+6p h_\beta+O(v),
 \tag{DG38}
\]
where \((Ak)_0=\sum_{e}k_e\).
The second is already a moment of the new closed-neighbor
relation: set \(f(k)=k\) in DG16, use the open-edge mass
transport \(\eta(A_\omega k)=\eta(k^2)\), and use
\(\eta(k)=6p+O(v)\). Its leading form is
\[
              b_\beta\eta(k^2)-\beta\eta(Ak)
                            =12\beta(1+2p)+O(v),
\]
which is DG38 after multiplication by \(b_\beta\).

This is a statement about the first hardening orders, not the
exact completeness of the Ward hierarchy. The exact difference
on the left of DG37 is itself a further contact. Dividing it
by \(v^2\) exposes a bounded next-order record for each fixed
\(k\), with the appropriately enlarged finite-source contact
cost. Such rescaled higher constraints may carry new information.
No uniform control of an increasing polynomial degree, or
vanishing approximation certificate for the complete mark,
has been supplied here.

## 7. Handoff and provenance

The new exact bond marks \(Z_f\) keep all actual radial
opening-intensity information and have paid scalar projection
costs. They can be used alongside the full radial Ward hierarchy
and cluster-walk Poisson terms in SC's finite-pattern certificate.

A subsequent main refresh supplied session 6's
[connected-mark-concentration.md][CMC], CMC1--CMC41,
read in full at d114c32127d690f96d907e514caf86b5c4925922.
It uses the same actual quartic bias DG8 and pays concentration
of complete marks averaged over ambient boxes of radius \(R^b\),
\(5/12<b<1\), around a sampled cluster root. CMC32--CMC33
therefore reduce the scalar variance to the cluster selection
contrast \(\eta_{C,R}(q-\overline q_{R^b})\).
Its variance and limiting mean remain unresolved. CMC35--CMC37
show that the contact \(k-I\) has a nonzero constant selection
contrast, so ordinary ambient means cannot be silently
substituted for cluster means. This is the distinction between
averaging operations under the same bias, not a different
measure or deletion of the complete remainder.
CMC39--CMC40's ordinary-probability Poisson--Ward certificate
can likewise include \(Z_f\) with the DG9 contact budget.
These are concurrent inputs; their inherited proofs are not
independently repeated here.

For original Ising, the corresponding closed-neighbor balances
add concrete positivity information and an explicit bound DG29
on the nonlinear coordinate. The same algebra and the inherited
bounded coloring mark also prove the positive empirical degree
frequencies DG26. Concentration of those frequencies is a
strictly stronger conclusion and remains open.

The explicit feasible interval \([1,3]\) explains why the stated
histogram and boundary-degree positivity constraints cannot by
themselves force a common quadratic mean. The Ward rank
calculation identifies a second source of duplicated information
at the first hardening orders. Neither result rules out stronger
geometric constraints, higher normalized Ward rows, or a
distribution-specific approximation of the complete mark.

For fixed \(g\), the actual scalar target remains the full
representative BD41, including its \(O(v^3)\) coefficient.
The exact \(Z_f\) constraints do not delete that remainder.
There is no new infrared construction, fixed-\(g\) universality
theorem, or resolution of the original non-Gaussian conformal
limit in this note.

Sources and exact adopted scopes:

- [BD](bond-observable-response.md), BD1--BD25 and BD27--BD47:
  the exact ordinary-Ising degree quotient, complete fixed-bond
  expansion and actual quartic squared-degree representative.
  DG2 uses a new edge-excluded coefficient; DG17 is not merely
  BD's unweighted degree relation.
- [NG](nonlinear-projection-geometry.md), NG30--NG34:
  the finite coloring-table mark in \([0,3]\) and its source
  relocation. Only that combinatorial first-color operation is
  used in DG20; a higher-color decay theorem is unnecessary.
- [CC](cluster-coefficient-response.md), CC20--CC23 and CC38:
  uniform fixed-bond conditional moments and the complete
  exponentially local opening intensity.
- Session 8 [CM][CM], read in full in the preceding batch:
  attained empirical laws, open-edge mass transport, and the
  actual radial Ward hierarchy. [SC][SC] was read in full in
  this batch; its exact zero-mode scope and distinction between
  empirical and within-law invariant variation are retained.
- V. Beffara and H. Duminil-Copin,
  [Smirnov's fermionic observable away from criticality,
  Theorem 1](https://arxiv.org/html/1010.0526v3), Ann. Probab.
  40 (2012), 2667--2689: the exact square-lattice critical
  value used only in the coarse bracket DG25. The primary
  theorem was opened directly. The three-dimensional lower
  path bound and comparison step are explained above.

The new polynomial positivity certificates were evaluated by
exact rational arithmetic using DG31--DG32. Their purpose is
only to establish DG24 and DG30. The new derivations do not
independently re-audit unchanged proofs or replace an actual
critical-scale estimate by a numerical extrapolation.

[SC]: https://github.com/TheorySwampland/ising-model-cache/blob/0b0279a3e709174b94e363dde490f7096df736fb/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/cluster-mark-spectral-constraints.md
[CM]: https://github.com/TheorySwampland/ising-model-cache/blob/581647a3f1438600ed03cb349662f6169a96bf9d/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/conditional-amplitude-mark-matching.md
[CMC]: https://github.com/TheorySwampland/ising-model-cache/blob/d114c32127d690f96d907e514caf86b5c4925922/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/connected-mark-concentration.md

