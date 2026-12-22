# Covariance compression after source averaging, and an orientation-information barrier

Eighth-batch continuation:
[original-covariance-localization.md](original-covariance-localization.md)
keeps the full original orientation and source-dependent Hessian in
an explicit smooth-source trace norm, with an \(o(n)\) information
schedule. It also derives the actual one-pin covariance decoder and
an original-model information lower bound for the full raw mean
vector. Its Euclidean norm conversion remains unpaid; the comparison
family below is still not a counterexample in the original cubic
model.

Date: 2026-10-29 (UTC). Seventh exploration batch, initially frozen at
main 32083393201365103a4f30769edec0cf21c25e83. AGENTS.md and the
complete unit ENTRY.md were reread. Other units are read-only.
This is a forward derivation, without an independent audit,
unchanged-certificate rerun or literature-priority claim.

## 1. Outcome and the precise change of scope

There are two results.

First, under the **actual original critical law**, an explicit finite
average over dyadic relabelings of boundary sources has a compressible
complete conditional Hessian. Its matrix is block diagonal in a fixed
real Walsh basis, with blocks of size six. A deterministic finite
code has mean operator error at most epsilon and logarithmic alphabet
size

\[
 O\!\left(\epsilon^{-2}\log^3(1/\epsilon)\right),
\]

uniformly in the cube side n. Choosing epsilon of order \(1/\log n\)
therefore gives vanishing full-matrix error at polylogarithmic
information cost. The source-averaged matrix also satisfies the SP
weighted-moment target for \(r>2s+2\); in particular \(r=4\) covers
\(1/2<s<1\). All finite distributional moments of that weighted
quantity are bounded.

Second, the estimates currently used for the original unsymmetrized
matrix do **not**, by themselves, imply such a code. A concrete
hard-spin comparison family has positive ferromagnetic conditional
kernels, the same inverse-distance matrix envelope, bounded cubic
trace and local spectral density, and an original neutral-source
Laplace bound stronger than BM's. Its original spin marginal is
itself an ordinary zero-field ferromagnetic star. Nevertheless any
code whose microscopic high-band covariance error tends to zero in
mean operator norm requires order \(n^2\) information. Its
conditional means are identically zero.

The comparison family is **not the fixed cubic Ising model**: its
hidden vertex has growing degree, and the observed environment
changes its positive couplings. Thus it proves insufficiency of the
listed estimates, not failure of an original cubic covariance code.
The full original core DLR structure must supply an additional input.

Source averaging is an explicit change of the observable experiment.
It leaves the Ising law and the exterior record unchanged, but loses
the unsymmetrized orientation information. The comparison family
shows that this loss can change the operator by order one. Neither
part of the note claims to have encoded the original \(C_S\) at
information \(o(n)\).

## 2. Original conditional covariance and a declared source average

Use OM1--OM3. For \(n=2^N\), the six face-coordinate vector is
\[
 Z_u=\beta_c n^{-1/2}\sigma_{x(u)},\qquad
 C_S=\operatorname{Cov}_\mu(Z\mid S),\qquad d_n=6n^2.
 \tag{OC1}
\]
S is the actual adjacent exterior-spin record. Repeated edge/corner
spin indices remain repeated occurrences of the same physical spin.
The adopted ordinary-pair bounds are
\[
 0\preceq C_S\preceq C_0I,\qquad \operatorname{tr}C_S^3\le B_3,
 \tag{OC2}
\]
uniformly in S. For the patch-constant dyadic projections
\(P_J^0\), \(Q_J^0=I-P_J^0\), BM10 gives
\[
 E_\mu e^{a\cdot Z}
 \le e^{v_J\|a\|_2^2/2},\qquad
 a\in\operatorname{ran}Q_J^0,\qquad
 v_J=c_\beta2^{-J},\quad c_\beta=5\beta_c/4.
 \tag{OC3}
\]
This is the original unconditioned-law input. It is not an
all-record Gaussian-domination assertion.

Identify each face grid with two N-bit strings, namely
\(\mathcal G_N=(\mathbb Z/2\mathbb Z)^{2N}\). For
\(g\in\mathcal G_N\), let \(U_g\) simultaneously permute the
coordinates of all six faces by bitwise addition \(x\mapsto x\oplus g\),
leaving the face label fixed. Define
\[
 \boxed{\quad
 \overline C_S=\frac1{n^2}\sum_{g\in\mathcal G_N}
                         U_g^{\mathsf T}C_SU_g .
 \quad}
 \tag{OC4}
\]

These are dyadic source relabelings, not spatial symmetries being
asserted for the cube law. A precise observation realizing OC4 is:
conditional on S, subtract the true conditional mean \(m_S\) from
Z and then apply the independent uniform permutation \(U_g^{\mathsf T}\).
The resulting centered vector has covariance \(\overline C_S\).
Equivalently OC4 is the zero-source Hessian of
\[
 \log E_g E_\mu[
      e^{a\cdot U_g^{\mathsf T}(Z-m_S)}\mid S].
 \tag{OC5}
\]
The centering is explicit. Randomizing an uncentered vector would
add the covariance of its permuted means.

The complete quadratic response is
\[
 a^{\mathsf T}\overline C_Sa
   =E_g[(U_ga)^{\mathsf T}C_S(U_ga)].
\]
It is therefore an average of actual conditional responses, for
every real source a. No statement that it equals the response to
the original unrandomized a is made. The results below concern the
zero-source Hessian, not an unproved whole nonlinear source
comparison.

## 3. Exact Walsh blocks and their original-law tails

For each character \(k\in\mathcal G_N\), let
\[
 q_{f,k}(x)=n^{-1}(-1)^{k\cdot x}
\]
on face f and zero on the other faces. These form a real orthonormal
basis. The matrix \(U_g\) acts on all six vectors with character k
by the same scalar \((-1)^{k\cdot g}\). Averaging cancels every
matrix element between distinct characters. Consequently
\[
 \overline C_S=\bigoplus_{k\in\mathcal G_N}M_k(S),\qquad
 (M_k)_{fh}=q_{f,k}^{\mathsf T}C_Sq_{h,k},
 \qquad 0\preceq M_k\preceq C_0I_6.
 \tag{OC6}
\]
This is an exact decomposition of the entire \(6n^2\)-dimensional
matrix, including cross-face responses.

The constant character is the six-dimensional coarse block.
There are exactly \(3\,4^j\) characters in the detail level
\(V_{j+1}^0\ominus V_j^0\). Each such character has zero sum on
every face tile of side \(n2^{-j}\). Thus its complete
six-dimensional character space lies in \(\operatorname{ran}Q_j^0\).

The joint projector Gaussian integral OM7--OM8, applied to this
fixed rank-six space, gives
\[
 E_\mu\exp\!\left[
          \frac{\operatorname{tr}M_k(S)}{4c_\beta2^{-j}}\right]
       \le 8,\qquad k\text{ at level }j.
 \tag{OC7}
\]
The covariance is still conditional on the original S. No
independence between its six coordinates or between different
characters is needed. In particular
\[
 \Pr_\mu\{\|M_k\|_{\rm op}>t\}
       \le 8e^{-t2^j/(4c_\beta)}.
 \tag{OC8}
\]

Let \(T_j=\max_{k\text{ at level }j}\|M_k\|_{\rm op}\).
A union bound and integration yield
\[
 E_\mu T_j
 \le4c_\beta2^{-j}\,[\log24+j\log4+1].
 \tag{OC9}
\]
The truncated logarithmic tail estimate is obtained by integrating
\(\min(1,24\,4^j e^{-t/(4c_\beta2^{-j})})\).

Since \(\overline C_S\) commutes with every \(P_J^0\), there are no
discarded cross terms. Summing OC9 over \(j\ge J\) proves
\[
 \boxed{
 E_\mu\|\overline C_S-P_J^0\overline C_SP_J^0\|_{\rm op}
 \le \Delta_J:=
 8c_\beta2^{-J}
        [\log24+1+(J+1)\log4].
 }
 \tag{OC10}
\]
The bound is uniform in n; when \(J\ge N\), the actual error is zero.

There is also a simultaneous high-probability form:
\[
 \boxed{
 \Pr_\mu\!\left\{
 \|Q_J^0\overline C_SQ_J^0\|_{\rm op}
 >4c_\beta2^{-J}
          [\log48+J\log4+\log(1/\delta)]\right\}
 \le\delta .
 }
 \tag{OC11}
\]
To verify the constants, allocate failure probability
\(\delta\,2^{-(j-J+1)}\) to level j. Its threshold is
\[
 4c_\beta2^{-J}2^{-(j-J)}
 [\log48+J\log4+\log(1/\delta)+3(j-J)\log2].
\]
This is at most the displayed J-threshold because
\(\log48\ge3\log2\). No factor N is inserted.

## 4. A finite code for the complete averaged Hessian

Fix \(0<\epsilon<1\). Let \(K_\epsilon\) be the least nonnegative
integer with \(\Delta_{K_\epsilon}\le\epsilon/2\), and retain the
Walsh blocks in \(P_{\min(N,K_\epsilon)}^0\). There are at most
\(4^{K_\epsilon}\) such blocks.

For every retained block, round its 21 independent symmetric entries
to a grid of spacing \(\epsilon/12\). Each entry error is at most
\(\epsilon/24\), so the block operator error is at most
\(\epsilon/4\). Add \((\epsilon/4)I_6\) to the rounded block.
It is then positive semidefinite and differs from the true block by
at most \(\epsilon/2\). Decode every omitted block as zero.

The resulting finite code \(T_\epsilon(S)\) and positive decoded
matrix \(\widehat C_{T_\epsilon}\) obey
\[
 \boxed{
 E_\mu\|\overline C_S-\widehat C_{T_\epsilon(S)}\|_{\rm op}
 \le\epsilon,\qquad
 \log|\mathcal T_\epsilon|
 \le21\,4^{K_\epsilon}
                 \log(3+24C_0/\epsilon).
 }
 \tag{OC12}
\]
The full-matrix error is the maximum of the low-block and high-block
errors; bounding it by their sum and using OC10 proves the first
inequality. This is an operator-norm statement on all face
coordinates, not an entrywise or fixed-probe error.

The public parameter n and the deterministic Walsh basis are not
record information. If \(N<K_\epsilon\), unused block labels can be
padded by a fixed symbol. Thus the alphabet bound is independent of
n. The asymptotic estimates are
\[
 K_\epsilon
 =O(\log(1/\epsilon)+\log\log(e/\epsilon)),\qquad
 \log|\mathcal T_\epsilon|
 =O(\epsilon^{-2}\log^3(e/\epsilon)).
 \tag{OC13}
\]
Since \(H(T_\epsilon)\le\log|\mathcal T_\epsilon|\), this is an
actual-information upper bound as well.

For example, \(\epsilon_n=1/\log(e+n)\) gives
\[
 E\|\overline C_S-\widehat C_{T_n}\|_{\rm op}\to0,\qquad
 H(T_n)=O((\log n)^2(\log\log n)^3)=o(n).
 \tag{OC14}
\]
More generally \(\epsilon_n=n^{-a}\) works at information \(o(n)\)
for every fixed \(0<a<1/2\). The construction is a finite
mathematical code, not an efficient method for evaluating the
original conditional partition functions.

### A separate worst-record accuracy option

The ordinary Schatten norm triangle inequality under the finite
average OC4 gives
\(\operatorname{tr}\overline C_S^3\le B_3\).
At most \(B_3\epsilon^{-3}\) Walsh blocks can have operator norm
greater than epsilon. Keep their positions and quantize their
entries as above; omit the rest. This gives a positive decoder with
operator error at most epsilon on **every** record, with
\[
 \log|\mathcal T^{\rm unif}_\epsilon|
 \le \log(K+1)+
 K\big[\log(n^2+1)+21\log(3+24C_0/\epsilon)\big],
 \quad K=\lceil B_3\epsilon^{-3}\rceil.
 \tag{OC15}
\]
Here unused positions can be padded, so the crude count is valid
also when \(K>n^2\). The mean-error code OC12 has a different,
stronger information bound because it uses the actual record law.

## 5. The averaged matrix satisfies weighted spectral targets

Write \(W_{0,s}\) for SP's dyadic weight with the patch-constant
frame. From OC8, for every positive integer a,
\[
 E\|M_k\|_{\rm op}^{a}
       \le8\,a!\,(4c_\beta2^{-j})^a
\]
at level j. Summing six-dimensional block traces gives, for integer
\(r\ge1\) with \(r>2s+2\),
\[
 \boxed{
 E\,\operatorname{tr}(W_{0,s}^2\overline C_S^{\,r})
 \le6C_0^r+
   \frac{288\,r!\,(4c_\beta)^r}
                  {1-2^{\,2s+2-r}}.
 }
 \tag{OC16}
\]
The factors are explicit: six possible eigenvalues per block,
\(3\,4^j\) blocks, the factor eight in OC8, and at most
\(2\,2^{2sj}\) for the rounded dyadic source weight.

Minkowski gives all integer distributional moments as well:
\[
 \boxed{
 \left\|\operatorname{tr}
        (W_{0,s}^2\overline C_S^{\,r})\right\|_{L^q(\mu)}
 \le6C_0^r+
 \frac{36\,8^{1/q}((rq)!)^{1/q}(4c_\beta)^r}
                  {1-2^{\,2s+2-r}},
 \qquad q\ge1.
 }
 \tag{OC17}
\]
No independence between frequency blocks is used.

These bounds extend to every fixed polynomial degree p in the
original source frame. Indeed \(P_j^p\succeq P_j^0\), and with
\(w_j=2^{\lceil2sj\rceil}\) one has the exact identity
\[
 W_{p,s}^2
 =I+\sum_{j=1}^{N-1}(w_j-w_{j-1})Q_j^p
 \preceq W_{0,s}^2.
 \tag{OC18}
\]
Trace against a positive matrix preserves this inequality.
Thus \(r=4\) proves the averaged-matrix SP moment condition throughout
\(1/2<s<1\), including the distributional-moment versions needed
for the recorded adaptive-resolution criteria.

For fixed strong threshold \(\tau>0\), an even stronger conclusion
follows directly from OC8:
\[
 \boxed{
 E\,\operatorname{tr}\!\left[
 W_{p,s}^2\mathbf1_{[\tau,\infty)}(\overline C_S)\right]
 \le6+
   288\sum_{j\ge0}2^{(2s+2)j}
                  e^{-\tau2^j/(4c_\beta)}
 <\infty .
 }
 \tag{OC19}
\]
It holds for every fixed \(s>0\), uniformly in n, and bounds the
expected squared maximum source norm in that strong subspace.
It is specifically a result for \(\overline C_S\).

## 6. Why the known estimates cannot recover the lost orientation

The following comparison family supplies a precise barrier. It is
not offered as a cubic-Ising counterexample.

### 6.1 Hard spins with a random positive star environment

Use one square face with \(d=n^2\) leaf spins \(\sigma_i\).
Fix \(0<\kappa,\delta<1\), for example
\(\kappa=\delta=1/2\). The observed record
\(\xi=(\xi_i)_{i=1}^d\) consists of independent fair signs.
Conditional on it, draw an independent fair hidden spin H and,
given \(H,\xi\), independent leaves with means
\[
 E[\sigma_i\mid H,\xi]=H a_i,\qquad
 a_i=\frac{\kappa}{\sqrt n}(1+\delta\xi_i).
 \tag{OC20}
\]
For the example constants, \(0<a_i<1\) for every \(n\ge2\).
Conditional on \(\xi\), this is exactly a zero-field ferromagnetic
star with couplings \(J_i(\xi)=\operatorname{arctanh}a_i>0\).
There are no negative pair couplings.

After averaging the independent record, the leaves conditional on H
are still independent, now with common mean \(H\kappa/\sqrt n\).
Thus the **original spin marginal** is the ordinary ferromagnetic
star with the single coupling
\(\operatorname{arctanh}(\kappa/\sqrt n)\). Its usual positive
correlation structure has not been replaced by a Gaussian model.

Define \(Z_i=\beta_c\sigma_i/\sqrt n\), let
\(v_i=1+\delta\xi_i\), and put \(\lambda=\beta_c^2\kappa^2\).
The exact conditional mean and covariance are
\[
 E[Z\mid\xi]=0,\qquad
 C_\xi=\frac{\beta_c^2}{n}I+
       \frac{\lambda}{n^2}
                 (vv^{\mathsf T}-\operatorname{diag}v_i^2).
 \tag{OC21}
\]
In particular a mean code may be constant while a covariance code
is not.

### 6.2 Every listed matrix and source estimate is retained

The covariance entries are nonnegative. On the square geometry,
\(1+|i-j|\le2n\), and therefore
\[
 0\le(C_\xi)_{ij}
 \le\frac{K_0}{n(1+|i-j|)}
 \tag{OC22}
\]
with a constant independent of n and the record. Diagonal entries
are exactly \(\beta_c^2/n\). Each conditional star also has the
ordinary arbitrary-field DSS comparison, so the same positive
entry envelope pays its real-field Schur and cubic estimates.

Already at zero source, \(C_\xi\) is bounded above in the positive
matrix order by a scalar diagonal matrix plus one rank-one matrix.
Its norm is uniformly bounded, and all but at most one eigenvalue
are at most \(\beta_c^2/n\). Consequently
\[
 \operatorname{tr}C_\xi^3\le K,\qquad
 (C_\xi^3)_{ii}\le K/n^2.
 \tag{OC23}
\]
For the local statement, multiply the entrywise nonnegative upper
matrix
\((\beta_c^2/n)I+(\lambda/n^2)vv^{\mathsf T}\) three times.
Each rank-one contribution to a diagonal entry is \(O(n^{-2})\),
and the pure diagonal term is \(O(n^{-3})\).
Thus the local BA consequence OM4--OM6 is retained too.

More importantly, the original **joint** neutral-source Laplace
estimate is retained. If \(\sum_iq_i=0\), the original marginal
leaves, conditional on H, are independent and have equal means.
Their weighted sum has mean zero. The elementary bounded-spin
Hoeffding estimate gives
\[
 \boxed{
 E e^{tq\cdot Z}
 \le \exp\!\left(\frac{\beta_c^2t^2}{2n}\|q\|_2^2\right).
 }
 \tag{OC24}
\]
This covers every tile-neutral source jointly. Since
\(\beta_c^2<c_\beta\), it is stronger than OC3 at every tile scale.
For a nonneutral q the same argument adds the bounded coarse proxy
\(\beta_c^2\kappa^2(\sum_iq_i)^2/n^2\). Hence the construction
does not hide a failure of the coarse source budget either.

The original source law, the record-selected covariances, positivity,
local spectral density and uniform conditional scalar bounds
therefore coexist in this one family.

### 6.3 A fixed microscopic polynomial-complement band

Fix the desired polynomial degree p. Take a fixed dyadic side
\(\ell=2^{p+1}\), and a sign pattern
\(\rho_i\in\{-1,1\}\) on an \(\ell\)-square which annihilates all
polynomials of total degree at most p. CT7--CT12 supplies an
explicit choice: use the binary digit-parity signs along one
coordinate, constant along the other. Its proof is the finite
identity \(\prod_{a=0}^p(1-z^{2^a})\).

Partition the n-square into \(m=(n/\ell)^2\) such tiles. On tile b,
let \(q_b=\rho/\ell\), extended by zero. These vectors are
orthonormal and lie in \(Q_{J_*}^p\), where
\(J_*=\log_2(n/\ell)\). Their span \(\mathcal E_n\) is therefore
an actual deterministic microscopic source space of dimension
order \(n^2\), with a fixed-width dyadic band containing it.

Let U have the columns \(q_b\), and define
\[
 W_b=q_b^{\mathsf T}\xi,\quad
 r=W/\sqrt m,\quad
 \theta=\lambda\delta^2/\ell^2,\quad
 D_\xi=U^{\mathsf T}\operatorname{diag}(v_i^2)U .
\]
The \(W_b\) are independent. Each has the distribution
\[
 W_b=(2K-\ell^2)/\ell,\qquad
 K\sim\operatorname{Binomial}(\ell^2,1/2),
 \quad EW_b^2=1,\quad |W_b|\le\ell.
\]
Since \(U^{\mathsf T}\mathbf1=0\), OC21 gives the full compressed
Hessian exactly:
\[
 \boxed{
 C_{\mathcal E,\xi}
 =\frac{\beta_c^2}{n}I_m+\theta rr^{\mathsf T}
                  -\frac{\lambda}{n^2}D_\xi,\qquad
 \|D_\xi\|\le(1+\delta)^2 .
 }
 \tag{OC25}
\]

Hoeffding applied to the independent variables \(W_b^2\in[0,\ell^2]\)
gives
\[
 \Pr\{\|r\|_2^2<1/2\}
       \le e^{-m/(2\ell^4)}.
 \tag{OC26}
\]
Thus there is a fixed positive high-band eigenvalue with probability
tending to one. For large n it is at least \(\theta/4\) on this
event, while every other eigenvalue is at most \(\beta_c^2/n\).
The strong rank is one; growing strong rank is not the obstruction.

### 6.4 Operator accuracy forces surface-order information

Let T be any possibly randomized code of \(\xi\), and let
\(\widehat C_T\) be any decoded matrix on \(\mathcal E_n\).
Assume
\[
 e_n:=E\|\widehat C_T-C_{\mathcal E,\xi}\|_{\rm op}\longrightarrow0.
 \tag{OC27}
\]
No entrywise or Frobenius error is assumed. Subtract the known
scalar matrix \((\beta_c^2/n)I\). By OC25 its remaining error
against the rank-one matrix \(\theta rr^{\mathsf T}\) is at most
the operator error in OC27 plus \(O(n^{-2})\).

Here is the elementary recovery estimate needed for the information
argument. On \(\|r\|^2\ge1/2\), write
\(s=\theta\|r\|^2\). If a symmetric matrix differs from
\(\theta rr^{\mathsf T}\) by at most \(e\le\theta/8\), its top
eigenvalue \(\widehat s\) satisfies \(|\widehat s-s|\le e\).
Projecting its top eigenvector onto the orthogonal complement of r
gives sine-angle at most \(e/\widehat s\le4e/(3s)\).
It follows that
\[
 \min_{\varepsilon=\pm1}
 \left\|\sqrt{\widehat s/\theta}\,\widehat u
                    -\varepsilon r\right\|_2
       \le 3\sqrt2\,e/\theta .
 \tag{OC28}
\]
This proves the needed vector recovery directly; no unquantified
eigenvector-continuity claim is used.

Clip each decoded coordinate to
\([-\ell/\sqrt m,\ell/\sqrt m]\). Clipping commutes with global
sign reversal and cannot increase the error to r. On the
complement of the small-error event the squared clipped error is
at most \(4\ell^2\). Markov's inequality, OC26 and OC28 therefore
imply
\[
 E\min_{\varepsilon=\pm1}
       \|\widehat r_T-\varepsilon r\|_2^2
 \le C_{\ell,\theta}(e_n+n^{-2})
                 +4\ell^2e^{-m/(2\ell^4)}
 \longrightarrow0.
 \tag{OC29}
\]
For example, on the small-error event \(e^2\le(\theta/8)e\)
in OC28, and the remaining error event has probability at most
\(8E e/\theta\). Thus the stated mean operator error really is
sufficient; a mean squared operator bound was not substituted.

The alphabet of each \(W_b\) has \(\ell^2+1\) values with spacing
\(2/\ell\). Give the decoder one additional sign bit selecting
the better orientation in OC29, multiply its coordinates by
\(\sqrt m\), and round to that alphabet. A wrongly decoded
coordinate has squared vector error at least \(1/(\ell^2m)\).
The mean fraction \(d_n\) of wrong symbols therefore tends to zero.

Let \(h_\ell=H(W_b)>0\), explicitly the entropy of
\(\operatorname{Binomial}(\ell^2,1/2)\). The independent symbol
entropy is \(H(W)=mh_\ell\). The elementary conditional
alphabet bound, followed by concavity of binary entropy, gives
\[
 H(W\mid T,\text{sign bit})
 \le m\,[h_2(d_n)+d_n\log(\ell^2)].
\]
Data processing and the cost of that one bit now prove
\[
 \boxed{
 I(T;\xi)\ge
 m\,[h_\ell-h_2(d_n)-d_n\log(\ell^2)]-\log2
 =\frac{h_\ell}{\ell^2}n^2-o(n^2).
 }
 \tag{OC30}
\]

Sending the original d record signs gives an exact full-covariance
code with information \(d\log2\). Hence the information order
needed for vanishing operator error is genuinely \(\Theta(n^2)\)
in this family. A code of the complete matrix also decodes its
compression to \(\mathcal E_n\), so OC30 applies to full-Hessian
codes, not just to a specially chosen scalar probe.

This strengthens the OM lower constraint of order n: that
constraint is not, from the present inequalities alone, an upper
compression theorem. Even exact zero conditional means and strong
rank one leave an area-order orientation cost.

## 7. Source averaging can erase an order-one conditional mode

The one-face version of Sections 2--5 applies to the comparison
family because OC24 supplies its original neutral MGF. Let its
dyadically averaged covariance be \(\overline C_\xi\). At
\(J_*=\log_2(n/\ell)\), OC10 gives
\[
 E\|Q_{J_*}^0\overline C_\xi Q_{J_*}^0\|_{\rm op}
                  =O_\ell((\log n)/n).
 \tag{OC31}
\]
But \(\mathcal E_n\subseteq\operatorname{ran}Q_{J_*}^p
\subseteq\operatorname{ran}Q_{J_*}^0\), and OC25--OC26 give an
original high-band eigenvalue at least \(\theta/4\) with
probability tending to one. Consequently
\[
 \liminf_{n\to\infty}
 E\|C_\xi-\overline C_\xi\|_{\rm op}
                       \ge\theta/4>0.
 \tag{OC32}
\]
The numerical lower constant can be decreased without changing
the conclusion. This verifies that the successful averaged-source
code does not contain a hidden approximation theorem for the
unaveraged covariance.

The information barrier uses a genuine hard-spin, ferromagnetic
conditional construction, but it still violates the defining
original-cubic structure. Its star center has degree \(n^2\);
its couplings vary with n and with the observed environment;
that environment is not the fixed model's adjacent exterior-spin
record. A valid original-core DLR certificate excludes this
family. No statement that the actual cubic covariance needs
area-order information follows.

## 8. What is now constructive, and the next original-law input

The averaged-source experiment has a complete positive covariance
decoder with paid matrix norm and record information, and satisfies
the weighted spectral targets in their intended \(s>1/2\) range.
The construction uses no CFT assumptions or claimed critical
exponents. It also shows a useful role for deterministic
source-coordinate symmetries: they remove precisely the covariance
orientation which the scalar source estimates cannot control.

For the original unsymmetrized \(C_S\), a new estimate must use
more than the joint neutral-source bound, positivity, inverse-distance
envelope, strong-rank count and local delocalization. OC20--OC30
satisfy all of those and still forbid the desired information
budget. Possible additional inputs are a true original-core
conditional response identity, a quantitative orientation-stability
estimate, or a successful full-core four-replica decoder-residual
certificate of OM22. None has been established here.

In particular, a source-averaged or scalar-mean code should not be
renamed a code of the original high-band Hessian. The two complete
matrix norms and the two conditional experiments are different.

## 9. Provenance and current-source scope

The original-law inputs are the ones already adopted in
[original-core-mode-selection.md](original-core-mode-selection.md):
BM10 and BM13--BM19 for joint neutral-source control and the dyadic
frame; BA5--BA10/RI27--RI28 for the original matrix bounds;
OM7--OM8 for the projector Gaussian integral. The scalar
entropy method is inherited from
[entropy-controlled-boundary-stencils.md](entropy-controlled-boundary-stencils.md),
ES16--ES24c. The present advance is the explicit source-average
code, the full weighted-matrix calculation, and the area-information
comparison barrier. The latter is distinct from the actual-cubic
but changed-core law in
[response-core-tilt-obstruction.md](response-core-tilt-obstruction.md).
Only its finite polynomial-annihilating pattern is reused here.

At the initial frozen main, the relevant scope of the following
session-7 notes was read:

* nonlinear-projection-geometry.md, blob
  e28ab6a9c75c6c5f444c7384ee8f72b2893099e1, NG27--NG45:
  higher cluster-color sectors are paid, while an actual
  one-cluster coefficient variance remains. The bounded
  sign-conditioned incidence coefficient is not asserted local
  or to have finite summed oscillation. This does not provide
  a conditional Hessian orientation code.
* bulk-response-quotient.md, blob
  09c56bdbc9cefdae419416ee5bee5c3b56943e5e, BR46 and Section 6:
  the integrated conditional amplitude correction is an endpoint
  term; the complete sign-law score and mean drift remain.
* thermal-completion-response.md, blob
  5367ba7baedc89e15674982d5ede31a2d7313d05, TC4--TC7 and
  Section 8: finite actual thermal denominators and calibrated
  completion roots are paid, without the remaining bulk score
  estimate or an exponentially precise infinite critical shift.
* uniform-quadrature-completion.md, blob
  40dbecd113de8556adda24f2c1dcd5225d604f9a, UQ1 and Section 7:
  positive quadrature order can grow at fixed hardness with a
  common complete-action disk. This controls its stated physical
  field comparison, not the record-dependent orientation of the
  original cube Hessian.

### Bounded synchronization at the requested later head

The current session-2/session-5 status records and directly relevant
scope sections were read at main
150eea200aa9a1db5d78485121f9ad0b0a77b930. No new theorem in this
note depends on extending those results beyond their stated scope.

Session 2's BNR1 and Section 7 of
[balaban-nonlinear-response.md](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-nonlinear-response.md)
give an actual nonlinear covariance envelope and a paid real-source
neighborhood. The open-cell interiors are fixed and the separator is
hidden; the covariance of the retained means remains outside that
bound. This is the opposite conditional object from OC1.
The same status records BBP's newly paid arbitrary-raw-boundary
uniqueness and the normalization-preserving signed-suppression
construction. Their explicit chart and boundary conditions are
retained, rather than replaced by a new full-core regularity claim.

[balaban-reference-measure.md](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-reference-measure.md),
Section 10, genuinely removes true initialization for its finite
original-volume reference: the normalized law, direct sampler,
complete spin reconstruction and exact rejection correction are
specified. Its strong interiors remain, and its exposed sampling
cost can be exponentially poor. It would be incorrect to repeat the
earlier claim that only a true-law-initialized trajectory is available.
This reconstruction does not itself furnish a small orientation code.
[balaban-retained-density.md](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-retained-density.md),
Section 7, controls the actual reweighted exceptional density on its
comparable finite tilt/observation volumes; it does not assert local
retained control under arbitrarily large distant tilts.

Session 5's
[mean-coordinate-sufficiency.md](https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/mean-coordinate-sufficiency.md),
MS1--MS24 and MS25--MS27, supplies a global zero-source conditional
reconstruction for weak macroscopic magnetic experiments. Exact
means preserve off-diagonal block covariance with a stated diagonal
Fisher-information loss. The note explicitly distinguishes
conditional uncorrelatedness from conditional independence:
conditional variances can depend on hidden boundary details.
Its reconstruction and the RM mean-preserving hierarchy are real
advances, but do not decode each outer-record boundary Hessian in
full Euclidean operator norm. The reported exact mean-prior
non-Markov obstruction and thermal conditional-reconstruction cost
are likewise distinct targets.

No new numerical experiment was needed for these finite identities.
The unsymmetrized original-core compression problem and the full
non-Gaussian conformal scaling-limit proposition remain open.
