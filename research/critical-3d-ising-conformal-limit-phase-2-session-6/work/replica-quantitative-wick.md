# Quantitative replica Wick approximation and magnetic decoupling

Date: 2026-10-29, UTC. Tenth exploration batch, starting at main
89a25c04e947ccdd0e4eee49ca8d233b15c1842e. The research lead reread
the root guide and the complete unit entry. Other units remain
read-only. These are author derivations, without independent review
or a literature-priority claim.

## 1. Result and scope

Keep the actual critical nearest-neighbor Ising free state, its
two-point function, and the cube normalization from RO and RJ:
\[
 G(x)=E\sigma_0\sigma_x,\qquad
 \chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
 B_R=\sum_{|x|_\infty\le R}G(x)^2,\qquad
 Q_R=\frac{\chi_R^2}{R^3B_R},
 \tag{QW1}
\]
\[
 \mathcal O_R^{ab}(f)=
 (R^3B_R)^{-1/2}\sum_xf(x/R)\sigma_x^{(a)}\sigma_x^{(b)}.
 \tag{QW2}
\]
The replicas are independent copies of that original spin state;
\(R\ge1\) may be real. For an unordered replica-pair label \(e\),
let \(Z_R^e\) be centered Gaussian, with independent Gaussian
families for different labels and with the actual covariance
\[
 C_R(f,g)=\frac1{R^3B_R}
       \sum_{x,y}f(x/R)g(y/R)G(x-y)^2.
 \tag{QW3}
\]
Only finite collections of Gaussian probes are needed below.
This covariance is positive semidefinite because it is an actual
overlap covariance.

For an integer \(M\ge4\), put
\[
 a_M(f)=\sup_u(1+|u|_2^2)^M|f(u)|,\qquad
 b_M(f)=\max_{|\alpha|\le2}a_M(\partial^\alpha f).
 \tag{QW4}
\]
The following estimates hold for all real Schwartz profiles, all
finite replica arrays, and every \(R\ge1\), without assuming that
\(Q_R\) tends to zero:

* A mixed moment of even order \(m\ge4\) differs from its Gaussian
  Wick polynomial at covariance \(C_R\) by at most
  \(2m!c_M^m Q_R\prod_j a_M(f_j)\).
* At odd order \(m\ge3\), the corresponding error is at most
  \(2m!c_M^m\sqrt{Q_R}\prod_j a_M(f_j)\).
  Orders zero, one and two agree exactly.
* The covariance satisfies
  \[
   |C_R(f,g)-\textstyle\int fg|
       \le c_M b_M(f)b_M(g)\,Q_R^{2/3}.
   \tag{QW5}
  \]
  The proof first gives \(Q_R^{2/3}+R^{-2}\); the canonical
  inequality \(Q_R\ge R^{-3}\) absorbs the mesh error.
* Consequently conditional expectations of fixed overlap
  polynomials, conditioned on the permitted complete base replicas
  from RJ, approach their independent Gaussian expectations in
  \(L^2\) at rate \(O(\sqrt{Q_R})\).
* A centered polynomial kernel of one overlap has operator norm
  \(O(Q_R^{1/4})\). Bounded characteristic kernels satisfy this
  estimate on a fixed small source interval. This gives a
  quantitative version of simultaneous magnetic decoupling against
  arbitrary individually \(L^2\)-bounded one-replica observables.

The new lower estimate uses original-spin GKS directly. It does not
first import RO's one-pair Gaussian limit, overlap association,
or the equivalence with slow variation. The previous qualitative
theorems remain the provenance of the question and of the
four-cycle method. No estimate here proves \(Q_R\to0\), establishes
a magnetic scaling limit, or settles the original magnetic
conformal-limit problem.

## 2. Inputs and a weighted cycle budget

We use the zero-field spin-flip symmetry, nonnegativity and positive
definiteness of \(G\), the original Ising Wick upper bound, GKS,
and the sliding infrared estimate already recorded in RO11/RM6:
\[
 G(z)\le c\,\frac{\chi_N}{N^2|z|_\infty},
       \qquad |z|_\infty\ge N\ge1.
 \tag{QW6}
\]
Harmless integer rounding is understood. In particular, with
\(r=|z|_\infty\ge1\),
\[
 G(z)\le c\,\frac{\chi_r}{r^3}.
 \tag{QW7}
\]
Summing (QW6) on shells, and using cube Cauchy--Schwarz, gives
\[
 \chi_L\le c(L/R)^2\chi_R,\qquad
 B_L\le c(L/R)B_R\qquad(L\ge R\ge1).
 \tag{QW8}
\]
For the second estimate, the outer-shell contribution is bounded
by \(c\chi_R^2L/R^4\), which is at most \(c(L/R)B_R\).
Also
\[
             R^{-3}\le Q_R\le27.
 \tag{QW9}
\]
The lower bound follows from
\((\sum G)^2\ge\sum G^2\), and the upper bound from
\(\chi_R^2\le(2\lfloor R\rfloor+1)^3B_R\).

To handle Schwartz profiles without a cutoff loss, use the
summable positive envelope
\[
                    w_R(x)=(1+|x/R|_2^2)^{-M}.
 \tag{QW10}
\]
It is positive definite on the lattice. Indeed,
\[
 (1+s)^{-M}=\Gamma(M)^{-1}
       \int_0^\infty t^{M-1}e^{-t}e^{-ts}\,dt,
 \tag{QW11}
\]
and every sampled Gaussian is positive definite. Equivalently,
the absolutely convergent lattice Fourier series of \(w_R\) is
nonnegative. The Gaussian Fourier formula, followed by the
positive integral in (QW11), supplies this directly.

If \(H\ge0\) is a lattice covariance and \(w_R\) is this envelope,
then
\[
       \sup_x\sum_yH(x-y)w_R(y)
                  \le\sum_yH(y)w_R(y).
 \tag{QW12}
\]
For completeness, write \(H(x)=\int e^{ix\cdot\theta}\,d\nu_H\)
with its finite positive covariance spectral measure. Since
\(w_R\) is summable, its convolution with \(H\) has spectral
measure \(\widehat w_R\,d\nu_H\ge0\). The modulus of its value
at any \(x\) is bounded by its value at zero. The summands are
nonnegative, giving (QW12). This is the same positive
spectral-domination mechanism used in GS10--GS12; it requires
no summability of \(H\).

Both \(G\) and \(G^2\) are covariances, the latter of two
independent spin replicas. Dyadic shells, (QW8), and \(M\ge4\)
give
\[
 \sum_x w_R(x)\le c_MR^3,\qquad
 \sum_xG(x)w_R(x)\le c_M\chi_R,\qquad
 \sum_xG(x)^2w_R(x)\le c_MB_R.
 \tag{QW13}
\]
For a finite set \(D\subset\mathbb Z^3\), define the positive
semidefinite matrix
\[
 A_D(x,y)=w_R(x)^{1/2}G(x-y)w_R(y)^{1/2}.
 \tag{QW14}
\]
Schur's estimate with the positive vector \(w_R^{1/2}\), using
(QW12)--(QW13), and a separate Hilbert--Schmidt estimate give
\[
 \|A_D\|_{\rm op}\le c_M\chi_R,\qquad
 \operatorname{tr}A_D^2
       \le c_M R^3B_R.
 \tag{QW15}
\]
The second inequality follows by summing
\(w_R(x)\sum_yG(x-y)^2w_R(y)\) and applying (QW12).
All constants are independent of \(D\).

For every integer \(\ell\ge2\), positivity of the eigenvalues
now yields
\[
 \begin{split}
 &(R^3B_R)^{-\ell/2}
    \sum_{x_1,\ldots,x_\ell}
       \prod_{j=1}^{\ell}w_R(x_j)
       \prod_{j=1}^{\ell}G(x_j-x_{j+1})\\
 &\hspace{20mm}\le c_M^\ell Q_R^{(\ell-2)/2},
              \qquad x_{\ell+1}=x_1.
 \end{split}
 \tag{QW16}
\]
First apply
\(\operatorname{tr}A_D^\ell
 \le\|A_D\|_{\rm op}^{\ell-2}\operatorname{tr}A_D^2\)
and then let \(D\) increase to the lattice. Monotone convergence
applies because every summand is nonnegative. The constant has
been enlarged to make its dependence on \(\ell\) exponential.
Replacing each envelope by a profile in absolute value costs
only \(\prod_j a_M(f_j)\). Repeated sites remain in these sums.

## 3. The pointwise lower estimate

Fix \(m\) overlap occurrences, replica-pair labels \(e_j\), and
lattice sites \(x_j\). Their exact spin factor is
\[
 P(\mathbf x)=
       \prod_a E\prod_{\{j:a\in e_j\}}\sigma_{x_j}.
 \tag{QW17}
\]
If a replica has odd incidence, this is zero by spin-flip
symmetry, and the independent Gaussian Wick polynomial is
also zero: pairing within each identical pair label would
force all replica incidences to be even.

Otherwise apply the original Ising Wick bound within each
replica. A choice of all replica matchings gives a colored
multigraph on the occurrence labels. Each occurrence has
degree two, with its two different replica colors. Thus every
component is a cycle of length at least two. A two-cycle joins
occurrences with the same pair label. Let \(\mathcal D\) be
the legal diagrams and \(\mathcal L\subset\mathcal D\) the
all-two-cycle diagrams, writing the same letter for a diagram's
nonnegative product of \(G\)'s. Then
\[
                 0\le P\le\sum_{D\in\mathcal D}D.
 \tag{QW18}
\]
The sum of the spatially integrated \(\mathcal L\)-weights
is precisely the independent Gaussian Wick moment at (QW3).

GKS provides a lower estimate for every individual matching
product: repeated use of its second inequality gives
\[
 E\prod_{j\in I_a}\sigma_{x_j}
       \ge\prod_{\{j,k\}\in\pi_a}G(x_j-x_k).
 \tag{QW19}
\]
It applies also to repeated site occurrences. Multiplying the
replica inequalities proves
\[
                         P\ge\max_{L\in\mathcal L}L.
 \tag{QW20}
\]
If \(\mathcal L\) is empty, its sum is zero and (QW18) already
suffices. Otherwise the elementary inequality
\[
 \sum_i L_i-\max_iL_i
                   \le\sum_{i<j}\sqrt{L_iL_j}
 \tag{QW21}
\]
holds for nonnegative numbers: each nonmaximal term is at most
its geometric mean with a maximal one.

The geometric means in (QW21) are legal Wick diagrams. To see
this, describe an all-two-cycle diagram by its matching
\(\pi_e\) on the occurrences of each identical pair label
\(e=\{a,b\}\), with \(a<b\). For two such diagrams \(L,L'\),
use \(\pi_e\) in replica \(a\) and \(\pi'_e\) in replica \(b\).
Different pair-label occurrence sets are disjoint within
every replica, so these choices assemble legitimate replica
matchings. Their product is exactly \(\sqrt{LL'}\).
Within each pair-label group the resulting cycles alternate
between the two matchings. All are even, and if \(L\ne L'\)
at least one has length at least four.

Combining the upper and lower estimates gives the pointwise bound
\[
 \left|P-\sum_{L\in\mathcal L}L\right|
 \le
 \sum_{D\in\mathcal D\setminus\mathcal L}D
       +\sum_{\substack{L,L'\in\mathcal L\\L<L'}}
                         \sqrt{LL'}.
 \tag{QW22}
\]
An arbitrary ordering of \(\mathcal L\) is used only to count
each unordered pair once.

For one overlap label this mechanism has a simple special case.
If \(c=E\prod_{j=1}^{2n}\sigma_{x_j}\) and
\(a_\pi=\prod_{\{j,k\}\in\pi}G(x_j-x_k)\), then GKS and Wick
give \(\max_\pi a_\pi\le c\le\sum_\pi a_\pi\), whence
\[
 \left|c^2-\sum_\pi a_\pi^2\right|
               \le\sum_{\pi\ne\pi'}a_\pi a_{\pi'}.
 \tag{QW23}
\]
Every cross-matching union has an even cycle of length at
least four. Equation (QW22) extends that finite observation
to the whole pair array.

## 4. Mixed moment bounds, with factorial constants

A diagram with component lengths \(\ell_1,\ldots,\ell_k\)
has, by (QW16), the total \(Q_R\)-power
\[
       \sum_i(\ell_i-2)/2=m/2-k.
 \tag{QW24}
\]
For a non-two-cycle diagram this exponent is at least one
when \(m\) is even, and at least \(1/2\) when \(m\) is odd.
In particular odd cycles occur an even number of times in
an even-order diagram. Every hybrid in (QW22) has exponent
at least one. The universal upper bound in (QW9) absorbs
larger powers at a cost exponential in \(m\).

Here is a useful explicit count. If replica \(a\) has degree
\(d_a\), the number of legal matching choices is
\(\prod_a(d_a-1)!!\), with \(d_a\) even,
\(d_a\le m\), and \(\sum_a d_a=2m\). The double factorial
is log-convex as a function of the even degree: transferring
two incidences from a smaller positive degree to a larger
degree never decreases the product, until the latter is
maximal. Therefore the largest product is
\([(m-1)!!]^2\) for even \(m\), and
\([(m-2)!!]^2\) for odd \(m\ge3\), the latter with degrees
\(m-1,m-1,2\). In either case it is at most \(m!\).
There are at most \((m-1)!!\) leading diagrams, so at most
\(m!/2\) hybrids. Counting all terms by \(2m!\) is sufficient.

Multiply (QW22) by the absolute profile product, sum over
sites, and use (QW16). This proves
\[
 \boxed{
 \begin{split}
 &\left|E\prod_{j=1}^m\mathcal O_R^{e_j}(f_j)
             -E\prod_{j=1}^m Z_R^{e_j}(f_j)\right|\\
 &\qquad\le
       2m!c_M^m\prod_{j=1}^m a_M(f_j)
       \begin{cases}
         Q_R,&m\ge4\text{ even},\\
         \sqrt{Q_R},&m\ge3\text{ odd}.
       \end{cases}
 \end{split}}
 \tag{QW25}
\]
Orders zero, one and two are exact. The constant does not
need to depend on the number of unused replicas. Signed
profiles require no positivity decomposition: (QW22) is
pointwise before taking the absolute coefficient product.
Absolute convergence follows from the same envelope bounds.

This strengthens RJ's asymptotic lower argument and its
general \(O(\sqrt{Q_R})\) upper remainder. It is a finite
estimate at the actual covariance, valid before taking a
limit or invoking the RO white-noise characterization.

## 5. Quantitative concentration of the covariance

Define the lattice cross-correlation
\[
 K_R^{f,g}(u)=R^{-3}\sum_xf(x/R)g(x/R+u).
 \tag{QW26}
\]
Uniform shifted lattice-sum estimates and Schwartz decay give
\[
 |K_R^{f,g}(u)|\le c_M a_M(f)a_M(g)(1+|u|_2^2)^{-M},
 \qquad
 \sup_{|u|\le2}\|\nabla^2K_R^{f,g}(u)\|
       \le c_M b_M(f)b_M(g).
 \tag{QW27}
\]
For the decay estimate, split the sum according as
\(|x/R|\ge|u|/2\) or \(|x/R+u|\ge|u|/2\), use the pointwise
decay of that factor, and sum the other factor on its shifted
mesh. Also the symmetric-cell quadrature estimate gives
\[
 |K_R^{f,g}(0)-\textstyle\int fg|
       \le c_Mb_M(f)b_M(g)R^{-2}.
 \tag{QW28}
\]
Indeed, Taylor-expand \(fg\) around the center of every
mesh cube. The linear term integrates to zero and its
integrable second derivatives bound the summed remainder.

From (QW3),
\[
                  C_R(f,g)=B_R^{-1}
                  \sum_zG(z)^2K_R^{f,g}(z/R).
 \tag{QW29}
\]
Inside \(|z|_\infty\le R\), the normalized \(G^2\)-mass is
exactly one. Its symmetry under \(z\mapsto-z\) cancels the
linear displacement term. Thus its difference from
\(K_R^{f,g}(0)\) is bounded by a constant times
\[
 T_R=B_R^{-1}\sum_{|z|_\infty\le R}
                  G(z)^2(|z|_\infty/R)^2.
 \tag{QW30}
\]
For \(1\le L\le R\), the inner part is at most \((L/R)^2\).
For the outer part use (QW7) and \(\chi_{|z|_\infty}\le\chi_R\).
There are \(O(r^2)\) sites on a cube shell of radius \(r\), so
\[
        T_R\le(L/R)^2+
          c\,\frac{\chi_R^2}{B_RR^2}
                   \sum_{r>L}r^{-2}
       \le(L/R)^2+cQ_RR/L.
 \tag{QW31}
\]
If \(Q_R\le1\), choose \(L=RQ_R^{1/3}\). By (QW9) this
lies in \([1,R]\), and (QW31) is \(O(Q_R^{2/3})\).
If \(Q_R\ge1\), the trivial \(T_R\le1\) gives the same bound.

Outside the cube, (QW6) at scale \(R\), followed by (QW27),
gives
\[
 \begin{split}
 B_R^{-1}\sum_{|z|_\infty>R}
          G(z)^2|K_R^{f,g}(z/R)|
 &\le c_Ma_M(f)a_M(g)
       \frac{\chi_R^2}{B_RR^4}
            \sum_{r>R}(1+r/R)^{-2M}\\
 &\le c_Ma_M(f)a_M(g)Q_R.
 \end{split}
 \tag{QW32}
\]
Combining (QW28)--(QW32) first gives
\[
 |C_R(f,g)-\textstyle\int fg|
    \le c_Mb_M(f)b_M(g)
              (Q_R^{2/3}+Q_R+R^{-2}).
 \tag{QW33}
\]
Now (QW9) absorbs both the \(Q_R\) and mesh terms into
\(cQ_R^{2/3}\), proving (QW5).

Replacing the covariance in a fixed Gaussian Wick polynomial
costs \(O(Q_R^{2/3})\), since all individual covariances are
uniformly bounded by (QW16). Thus (QW25) gives the following
errors relative to independent unit white noises:
\[
 \left|E\prod_{j=1}^m\mathcal O_R^{e_j}(f_j)
               -E\prod_{j=1}^m W^{e_j}(f_j)\right|
 \le C_{m,\mathbf f}
       \begin{cases}
         Q_R^{2/3},&m\text{ even},\\
         \sqrt{Q_R},&m\text{ odd}.
       \end{cases}
 \tag{QW34}
\]
The orders zero and one remain exact. Even order two is
covered by (QW5). These rates assert no sharpness.

## 6. A small complex-source estimate

Let \(\mathcal E\) be a finite set of replica-pair labels,
take real Schwartz \(f_e\), and set
\[
 Y_R=\sum_{e\in\mathcal E}\mathcal O_R^e(f_e),\quad
 A=\sum_{e\in\mathcal E}a_M(f_e),\quad
 v_R=\sum_{e\in\mathcal E}C_R(f_e,f_e).
 \tag{QW35}
\]
Distinct pair labels have exactly zero covariance, so \(v_R\)
is also the exact variance of \(Y_R\). Expanding by labels
and using (QW25) gives the factorial error bound
\[
 |EY_R^m-E\mathcal N(0,v_R)^m|
       \le2m!(c_MA)^m Q_R^{\nu_m},\qquad
 \nu_m=\begin{cases}1,&m\ge4\text{ even},\\
                    1/2,&m\ge3\text{ odd}.
       \end{cases}
 \tag{QW36}
\]
Absolute exponential moments on a uniform small disk also
follow from the same diagram budget. For even \(k\), bound
the absolute coefficient product in the Wick upper bound
and use the legal-diagram count to get
\(E|Y_R|^k\le k!(c_MA)^k\), enlarging \(c_M\) if needed.
For odd \(k\), Cauchy--Schwarz between the adjacent even
moments adds at most a factor \(\sqrt2\). Hence the
exponential series is absolutely integrable whenever
\(|z|c_MA<1\).

Choose \(c_M\) to cover all these estimates. For complex \(z\)
with \(r=c_MA|z|<1/2\), termwise subtraction is justified and
\[
 \boxed{
 |Ee^{zY_R}-e^{z^2v_R/2}|
       \le2\,\frac{\sqrt{Q_R}\,r^3+Q_Rr^4}{1-r^2}.}
 \tag{QW37}
\]
If the replica graph with edges \(\mathcal E\) is bipartite,
flipping every replica in one part sends \(Y_R\) to \(-Y_R\).
All its odd moments vanish exactly, improving this to
\[
 \boxed{
 |Ee^{zY_R}-e^{z^2v_R/2}|
                  \le2Q_R\,\frac{r^4}{1-r^2}.}
 \tag{QW38}
\]
This includes one pair, stars, forests, and four-cycles.
For a triangle there is in general a nonzero third moment,
whose cycle budget is \(O(\sqrt{Q_R})\), as already
displayed in RJ14.

On the same small disk, (QW5) permits replacing \(v_R\)
by \(\sum_e\int f_e^2\), at an additional cost bounded by
\[
             C_{M,\mathbf f,z}|z|^2Q_R^{2/3}.
 \tag{QW39}
\]
This is a local analytic source estimate. No bound at
arbitrarily large real exponential source is asserted.

## 7. Quantitative conditioning on complete base replicas

Use exactly the admissible conditioning from RJ: fix a set
of base replicas and observed pair labels, each containing
at least one additional replica. Let \(\mathscr B\) be the
sigma-field of the complete base spin configurations.
For a fixed polynomial \(P\) in finitely many Schwartz
probes of the observed overlaps, put
\[
                 g_R=E P((Z_R^e)_e).
 \tag{QW40}
\]
Then
\[
 \boxed{\left\|E[P((\mathcal O_R^e)_e)\mid\mathscr B]
                         -g_R\right\|_2
                    \le C_P\sqrt{Q_R}.}
 \tag{QW41}
\]

To prove this, first take a monomial \(P\) of degree \(m\).
Duplicate only the additional replicas, keeping the base
ones fixed. Conditional independence identifies the square
of the conditional expectation with the mixed product of
the original monomial and its cloned copy. Original and
cloned pair-label sets are disjoint because every observed
label includes an additional replica. The corresponding
Gaussian monomials are therefore independent. The product
has total degree \(2m\), so (QW25) gives
\[
 E[P(\mathcal O_R)\overline{P(\mathcal O'_R)}]
                           =|g_R|^2+O(Q_R).
 \tag{QW42}
\]
If \(m\) is even, the original expectation is
\(EP(\mathcal O_R)=g_R+O(Q_R)\), and \(g_R\) is uniformly
bounded. Substitution into the centered square gives
\(O(Q_R)\). If \(m\) is odd, \(g_R=0\), so the cross term
vanishes and (QW42) already gives the same bound. Degree
zero is exact. Degrees one and two use the exact low-order
identities when needed. Sum the finitely many monomials in
\(L^2\); this also treats complex polynomial coefficients.

Replacing \(g_R\) by the independent unit-white-noise
expectation costs \(O(Q_R^{2/3})\), by (QW5). Since \(Q_R\)
is bounded, (QW41) retains rate \(O(\sqrt{Q_R})\) for that
target as well.

This is an \(L^2\) conditional-expectation estimate for fixed
polynomials. It asserts neither almost-sure quenched
convergence nor conditioning on all constituent replicas.

## 8. Four-cycle operator bounds and magnetic tests

Let \(\mu\) be the full critical spin law and write
\(\mathcal O_R(s,t)\) for the overlap formed from two full
configurations. For a fixed polynomial \(P\) in finitely
many one-overlap probes, define
\[
 k_{P,R}(s,t)=P(\mathcal O_R(s,t))-g_R,\qquad
 (K_{P,R}F)(s)=\int k_{P,R}(s,t)F(t)\,d\mu(t),
 \tag{QW43}
\]
where \(g_R\) is its one-pair Gaussian expectation at (QW3).
The kernel is Hilbert--Schmidt by the moment bounds above.
It satisfies
\[
                     \boxed{\|K_{P,R}\|_{\rm op}
                                      \le C_PQ_R^{1/4}.}
 \tag{QW44}
\]

Decompose \(P=P_++P_-\) into its even and odd parts under
simultaneous sign change of all its probe arguments. Center
the even part by \(g_R\); the odd Gaussian mean is zero.
For either corresponding kernel \(k_\pm\), the four-cycle
trace identity is
\[
 \operatorname{Tr}[(K_\pm K_\pm^*)^2]
  =E[k_\pm^{12}\overline{k_\pm^{32}}\,
                   k_\pm^{34}\overline{k_\pm^{14}}].
 \tag{QW45}
\]
Every term in the polynomial expansion has even total
degree: each factor is even in the plus case, and there
are four odd factors in the minus case. Equation (QW25)
therefore bounds its error by \(O(Q_R)\). Under the
independent Gaussian pair array, the right side is zero
because the four distinct pair-label kernels are centered
and independent. Thus the nonnegative trace is at most
\(C_PQ_R\). The fourth root bounds the operator norm.
Adding the two parity parts proves (QW44).

For a bounded characteristic test, fix a real Schwartz
profile \(h\) and define
\[
 k_{h,R}(s,t)=e^{i\mathcal O_R(s,t)(h)}
                     -e^{-C_R(h,h)/2}.
 \tag{QW46}
\]
There is \(\varepsilon_M>0\), independent of \(R,h\),
such that
\[
 a_M(h)\le\varepsilon_M
 \quad\Longrightarrow\quad
 \boxed{\|K_{h,R}\|_{\rm op}
                      \le c_Ma_M(h)Q_R^{1/4}.}
 \tag{QW47}
\]
Expand its four-cycle trace into the sixteen subsets of
the four-cycle. Every subset graph is bipartite; its
characteristic expectation differs from the independent
same-covariance Gaussian one by at most
\(c_M a_M(h)^4Q_R\), by (QW38). Take
\(4c_Ma_M(h)<1/2\) to ensure the common source radius.
The centering coefficients have modulus at most one.
The Gaussian trace cancels exactly. Taking the fourth
root proves (QW47). Multiple probes in the same
characteristic kernel are absorbed into their real linear
combination \(h\).

Now let \(\mathcal E\) be any fixed finite simple replica
graph, with profiles \(h_e\) satisfying the individual
smallness condition in (QW47). Let \(F_{a,R}\) be arbitrary
functions of the complete configuration of replica \(a\),
with finite \(L^2(\mu)\) norms; they may depend on \(R\).
The edge telescope from RJ, with (QW47), gives
\[
 \boxed{
 \begin{split}
 &\left|
 E\left[\prod_aF_{a,R}(\sigma^{(a)})
                 e^{\,i\sum_{e\in\mathcal E}\mathcal O_R^e(h_e)}
       \right]
 -\left(\prod_a EF_{a,R}\right)
                  e^{-\frac12\sum_e C_R(h_e,h_e)}
 \right|\\
 &\qquad\le
 c_MQ_R^{1/4}\left(\sum_ea_M(h_e)\right)
                         \prod_a\|F_{a,R}\|_2 .
 \end{split}}
 \tag{QW48}
\]
To see the norm estimate directly, replace one edge test
at a time by its Gaussian expectation. Condition on all
replicas except its two endpoints. All other edge
characteristic factors have modulus at most one. Their
products with each endpoint function have \(L^2\) norm
at most the endpoint's original norm. Apply the centered
kernel operator bound, then integrate the other vertices
using \(\|F\|_1\le\|F\|_2\). Sum the edge errors.

Finally (QW5) permits replacing the exponential on the
second line of (QW48) by
\(\exp(-\frac12\sum_e\int h_e^2)\), at cost
\[
 c_MQ_R^{2/3}
            \left(\sum_e b_M(h_e)^2\right)
                         \prod_a\|F_{a,R}\|_2 .
 \tag{QW49}
\]
For fixed profiles this is absorbed in an overall
\(O(Q_R^{1/4})\) estimate by (QW9).

In particular each \(F_{a,R}\) may be any magnetic
characteristic function of its full replica, at any
fixed magnetic source strength. No restriction on that
strength is used because the vertex function is bounded
by one. The overlap sources in this quantitative statement
must lie in the stated small box. RJ supplies qualitative
joint independence for general fixed bounded continuous
tests on the branch \(Q_R\to0\); the present argument
does not attach this rate to all such tests or to arbitrary
nonseparable functions of all complete configurations.

## 9. Provenance and remaining research direction

All notation and original-model inputs are inherited from
this unit, at the starting commit named above:

* [replica-overlap-normalization.md](replica-overlap-normalization.md):
  RO's original overlap construction, original-spin Wick
  inequalities, RO11 sliding infrared estimate, moment
  bounds, and qualitative one-pair white-noise theorem.
  The proof snapshot before the ninth-batch continuation
  pointer had Git blob 6afcfc725a445cc3bbcec32325d850c510d7aded.
* [replica-joint-decoupling.md](replica-joint-decoupling.md),
  Git blob 065a4774ffe191279b3305a19d53e66735e0f29f:
  RJ7 compact cycle budget, RJ's colored Wick diagrams,
  actual-covariance Gaussian leading terms, permitted
  replica cloning, and four-cycle operator telescope.
* [radial-mass-normalization.md](radial-mass-normalization.md),
  proof blob 88b4451700687dc760121d75b32420b3dc9a0218:
  RM6 original sliding infrared input.
* [gaussian-scalar-projection.md](gaussian-scalar-projection.md),
  Git blob 2c51a5fd286ac99cca625f0f41e6691e2ec8e3ed:
  GS10--GS12 positive spectral domination as a related
  finite-quadratic-form method.
* The original-spin correlation and spatial estimates were
  sourced in these notes to Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/abs/1912.07973v4),
  equations (3.10)--(3.11), Proposition 5.1 and Theorem 5.6.
  Only those finite correlation/spatial inputs are used;
  no four-dimensional Gaussian-limit theorem is imported.

The new steps are the GKS maximum/hybrid lower bound,
the Schwartz envelope version of the cycle budget with
factorial constants, symmetry-based covariance rate,
and their finite conditional and operator consequences.
They were developed from the tenth batch's proposed
quantitative replica direction. They are author proofs,
not a claim that these estimates are absent from the
literature.

The branch condition \(Q_R\to0\) remains a hypothesis.
The rate \(Q_R^{2/3}\) arises by balancing the inner
quadratic displacement against the annular bound
\(Q_RR/L\); its optimality is not established. The
fourth-root operator rate arises from a four-cycle trace,
and its optimality is likewise open. A useful subsequent
direction is to determine whether additional original-spin
information improves either bound, or yields a rate for
general fixed overlap characteristic sources without
the local-source restriction. None of these quantitative
overlap conclusions resolves magnetic noncollapse,
rotation, or conformal invariance.

## Eleventh-batch continuation: arbitrary sources and Wasserstein bounds

[Replica characteristic propagation](replica-characteristic-propagation.md)
uses these factorial moment errors in a finite Taylor expansion.
It removes the small-source restriction, with arbitrarily small
exponent losses: same-covariance characteristic error
\(O(Q_R^{1/2-\eta})\), or \(O(Q_R^{1-\eta})\) for bipartite
graphs, and four-cycle operator error \(O(Q_R^{1/4-\varepsilon})\)
at arbitrary fixed overlap strengths.
A growing frequency window and moment-paid Fourier smoothing
give Wasserstein error of order
\(\sqrt{\log\log(1/Q_R)/\log(1/Q_R)}\) for the whole finite
overlap vector and its joint comparison with actual magnetic
marginals. CP7 retains arbitrary one-replica \(L^2\) weights.
The condition \(Q_R\to0\) remains unproved.
