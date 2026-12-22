# The stress vector as a local current dipole and a discrete chain defect

Date: 2026-10-29 (America/Los_Angeles). Eleventh exploration batch,
starting from main at 40a552f42f1e9cab3f39244c310d57bcc18f3796.
The complete unit entry was read. These are author-level exploratory
derivations, not independently reviewed or formally certified results.
No literature-priority claim is made.

**Twelfth-batch continuation.** [Reflection-folded dipole response](rooted-dipole-response.md),
DP1--DP33, bounds the actual vector's one-spin correlation by
a positive reflected Green dipole. It pays an \(O(1)\)
derivative-scale two-point response and the larger one-source
collar \(\chi(L)/\chi(R)\). A qualitative relative dipole limit
would then suffice for the single-spin descendant relation.
That limit is open, and the full-exponential collar and
all-packet current remainder below retain their separate scope.
[Root transport](rooted-current-transport.md), RT6--RT8, also
identifies the exact Poisson marginal and zero mean of the
rooted count dipole, without a quantitative descendant estimate.

**Thirteenth-batch continuation.** [Reflected boundary estimates](reflected-current-boundary.md)
pay the entire near-plane slab and reduce the one-spin descendant
hypothesis to a normal-height relative dipole limit. [Folded source
hierarchy](folded-source-hierarchy.md) adds a restricted magnetic
source sector. The arbitrary-source current marks and collision
budget in this note retain their broader source scope; the full
nonlinear enhanced dipole estimate remains unresolved.

## 1. What is newly paid

There are two complementary original-law representations of the
remaining vector in [VD]. Neither assigns a descendant coefficient
from cubic symmetry.

First, every fixed local odd spin record has an exact **local count
mark** under an original Ising current with one source at the record
and the other sources in the magnetic experiment. The spin derivative
has an explicit two-edge dipole mark. The part of the enhanced
experiment whose magnetic source packet enters a growing microscopic
collar is quantitatively negligible:
\[
|\operatorname{Coll}_{R,L}|
\le C_K\left\{
 R\frac{\chi(L)}{\chi(R)}+\frac{L^3}{R^2}\right\}
\le C_K\{R^{-1/3}L^2+L^3/R^2\}.
\tag{CD1}
\]
Thus \(L=\lfloor R^{1/12}\rfloor\) gives \(O(R^{-1/6})\), for
complete complex magnetic sources and every fixed source derivative.
The original M0 budget is used; no matching rate is amplified.

Second, averaging the two parity reductions in the **original**
source permits exact summation by parts for the full Boolean
translation derivative. Its difference from a true lattice divergence
is an explicit sum of products with at least three microscopic spin
differences. The divergence is matched only after summation by parts,
without an inverse-mesh loss. The remaining signed response is still
unestimated.

The new session-8 power-rate theorem concerns a source-free local
window and a remote **even** packet. It does not pay the one-root
odd-packet dipole expectation below.

## 2. Exact local marks under the original current

Let \(\mu\) be the critical free nearest-neighbor Ising law in the
problem. For an even finite set \(A\), let \(\mathsf P^A\) be its
ordinary one-current law, first in a finite free graph and then
under its fixed-source local limit:
\[
w(n)=\prod_e\frac{\beta_c^{n_e}}{n_e!},
\qquad \partial n=A,\qquad H_A=\mu(\sigma_A).
\tag{CD2}
\]
For repeated source labels the current boundary is parity reduced;
the occurrences remain distinct in source expansions.
Every even \(H_A\) is positive, and \(H_\varnothing=1\).

Write a fixed local odd record in its finite spin Walsh expansion,
\(O=\sum_{B\subset W,\ |B|\ {\rm odd}}c_B\sigma_B\).
Choose a finite integer current \(m_B\) with
\(\partial m_B=B\triangle\{0\}\), by pairing that even set with
fixed lattice paths. Define
\[
R_B(n)=\mathbf1_{\{n\ge m_B\}}
       \prod_{e\in\operatorname{supp}m_B}
           \frac{(n_e)_{(m_B)_e}}{\beta_c^{(m_B)_e}},
\qquad M_O(n)=\sum_B c_BR_B(n).
\tag{CD3}
\]
Here \((n)_k=n(n-1)\cdots(n-k+1)\). The mark is a polynomially
bounded function of a fixed finite set of counts, not a macroscopic
connection event or a conditional projection onto the entire spin
configuration.

For every odd finite source list \(A\), with arbitrary coincidences,
\[
\boxed{\quad
\mu(O\,\sigma_A)
=H_{\{0\}\triangle A}\,
       E_{\mathsf P^{\{0\}\triangle A}}M_O.
\quad}
\tag{CD4}
\]
For one Walsh term map \(n'\), of boundary \(B\triangle A\), to
\(n=n'+m_B\), of boundary \(\{0\}\triangle A\).
This is a bijection onto \(n\ge m_B\), and its weight ratio is
\(w(n')/w(n)=R_B(n)\). Summing proves CD4. In Ising the weights
contain no local source-multiplicity factors, so \(A\) need not be
disjoint from the insertion paths. Different path choices have
exactly the same expectation in CD4.

### 2.1 A source-number-uniform moment budget

Given all edge parities, counts on a fixed edge set are independent
parity-restricted Poisson variables of parameter \(\beta_c\).
For \(t\ge0\),
\[
\frac{\cosh(\beta_c e^t)}{\cosh\beta_c}
 \le e^{\beta_c(e^t-1)},\qquad
\frac{\sinh(\beta_c e^t)}{\sinh\beta_c}
 \le e^t e^{\beta_c(e^t-1)}.
\]
The inequalities integrate
\((\log\cosh s)'\le1\) and
\((\log(\sinh s/s))'=\coth s-1/s\le1\), respectively.
The boundary constraint only changes the parity law. Therefore,
for every fixed finite edge set \(E\),
\[
\sup_A E_{\mathsf P^A}
 \exp\!\left(t\sum_{e\in E}n_e\right)
\le \exp\{|E|t+\beta_c|E|(e^t-1)\}.
\tag{CD5}
\]
The supremum includes every finite even boundary, without a bound
on its cardinality. Consequently, for fixed \(p<\infty\),
\[
\sup_A E_{\mathsf P^A}|M_O|^p\le C_{O,p},
\qquad
|\mu(O\,\sigma_A)|\le C_O H_{\{0\}\triangle A}.
\tag{CD6}
\]
The second inequality holds for every odd source list, with a
constant independent of its length and locations. Uniform
integrability from the first inequality pays the infinite-volume
limit in CD4. This source-number uniformity will pay an entire
exponential, not just a fixed-order moment.

### 2.2 The spin derivative is an exact dipole

For \(O=\sigma_{e_j}\), choose the edge \(\{0,e_j\}\) once.
Its mark is \(n_{\{0,e_j\}}/\beta_c\). Hence
\[
D_j\sigma_0=\frac{\sigma_{e_j}-\sigma_{-e_j}}2
\quad\longleftrightarrow\quad
d_j(n)=\frac{n_{\{0,e_j\}}-n_{\{0,-e_j\}}}{2\beta_c}.
\tag{CD7}
\]

For the actual
\(\mathcal A_j=V_{j,3}-\kappa_{\beta_c}V_{j,5}\), CD3 uses
the explicit radius-two spin coefficients in VD17--VD18.
Path choices can respect reflection \(\vartheta_j\): paired Walsh
shapes have opposite coefficients, and reflection-fixed shapes
have coefficient zero. Choose one set of paths and reflect it for
the other. Then
\[
M_{\mathcal A_j}(\vartheta_jn)=-M_{\mathcal A_j}(n),
\qquad d_j(\vartheta_jn)=-d_j(n).
\tag{CD8}
\]
This exact signed symmetry is not an estimate under a current whose
remote sources have not been reflected.


### 2.3 Explicit budgets for the actual vector

VD17 has \(k\binom6k\) terms after summing the absolute values
of its two half-coefficients. Hence the spin Walsh coefficient
budget of \(\mathcal A_j\) is at most
\[
\| \mathcal A_j\|_{\rm Walsh,1}
 \le60+30\kappa_{\beta_c}\le90.
\tag{CD8a}
\]
Each monomial has one moved vertex of lattice distance zero or
two, and its other vertices are neighbors of the origin. Connect
each nonzero vertex to the origin. For a moved vertex \(v\pm e_j\)
use \(0\to v\to v\pm e_j\), omitting the path when that vertex is
zero. The sum of these paths has the desired boundary, and its
total multiplicity is at most \(k+1\le6\).

All these paths lie in the sixteen-edge set consisting of the six
origin-star edges and the ten outward edges
\(\{v,v\pm e_j\}\), \(v\in N\), with \(v\pm e_j\ne0\).
Denote its total count by \(T_j\). A termwise mark, or a mark after
combining identical Walsh monomials, may therefore be chosen with
\[
|M_{\mathcal A_j}|
\le90\max(1,\beta_c^{-6})(1+T_j)^6.
\tag{CD8b}
\]
This is an explicit fixed support and coefficient bound; it does
not grow with the source count or the mesh. For example CD5 gives
\[
\sup_A E_{\mathsf P^A}|M_{\mathcal A_j}|
\le90\max(1,\beta_c^{-6})\,6!\,
                 \exp\{17+16\beta_c(e-1)\}.
\tag{CD8c}
\]
The constant is intentionally crude. Fixed integer \(p\)-moments
follow by replacing \(6!\) by \((6p)!\), and taking the \(p\)-th
root where appropriate. The same edge set supports \(d_j\).
Reflection-compatible paths described above fit this budget.

## 3. Entire sources and a paid growing collision collar

Write \(R=a^{-1}\), \(b_R=b_a>0\), and
\[
\Phi_R(f)=b_R\sum_xf(x/R)\sigma_x,\qquad
X_R(z)=\Phi_R(H_z),\qquad H_z=\sum_{\ell=1}^m z_\ell f_\ell.
\tag{CD9}
\]
The tests are fixed real Schwartz functions, and \(z\) lies in a
fixed compact \(K\subset\mathbb C^m\). The original input is
\[
b_R^2R^3\chi(R)\le C_M,\qquad
cR^{4/3}\le\chi(R)\le CR^2,\qquad
\chi(s)=\sum_{|x|_\infty\le s}G(x).
\tag{CD10}
\]
These are the previously adopted same-mesh M0 and susceptibility
bounds, not a critical exponent.

Let \(q(y/R)\) be a fixed nonnegative Schwartz-decaying envelope
for \(\sup_{z\in K}|H_z(y/R)|\). VC10's sliding convolution bound
gives
\[
s_u=b_R\sum_yq(y/R)G(u-y)\le C_Kb_R\chi(R).
\tag{CD11}
\]
The original Gaussian moment envelope pays the exponential and
variance bounds for \(X_+=\Phi_R(q)\); absolute sampled coefficients
are allowed.

For a deterministic mask \(|\eta_{R,u}|\le1\), set
\[
\mathscr I_R^\eta(O,g;z)
=Rb_R\sum_u\eta_{R,u}g(u/R)\mu(O_u e^{X_R(z)}).
\tag{CD12}
\]
For \(L\ge1\), define the far-packet functional
\[
\begin{split}
\mathfrak M_{R,L}^{\eta}(M_O;g,z)
={}&Rb_R\sum_u\eta_{R,u}g(u/R)
\sum_{\substack{n\ge1\\n\ {\rm odd}}}\frac{b_R^n}{n!}
\sum_{\substack{y_1,\ldots,y_n\\
                  |y_i-u|_\infty>L\ \forall i}}
\prod_{i=1}^n H_z(y_i/R)\\
&\hspace{8mm}\cdot
H_{\{u\}\triangle A(\mathbf y)}
E_{\mathsf P^{\{u\}\triangle A(\mathbf y)}}M_{O,u}.
\end{split}
\tag{CD13}
\]
Here the mark is translated to \(u\). Every current law remains
an original positive fixed-source law; complex coefficients are
outside its expectation. CD4 gives CD12 with the same sum without
the distance restriction. CD6 and the magnetic envelope make the
expansion absolutely convergent, first for finite spatial sources
and then for Schwartz sources.

The indicator of an omitted packet is bounded by its number of
labels in \(B_L(u)\). Marking one occurrence in the odd exponential
series gives, by CD6 and positivity,
\[
|\operatorname{Coll}_{R,L}|
\le C_ORb_R^2\sum_u|g(u/R)|
 \sum_{|y-u|_\infty\le L}q(y/R)
              \mu(\sigma_u\sigma_y e^{X_+}).
\tag{CD14}
\]
The multiplicity-correct Ising Wick bound sums to
\[
\mu(\sigma_u\sigma_y e^{X_+})
\le \{G(u-y)+s_us_y\}
           \exp\!\left(\tfrac12\mu(X_+^2)\right).
\tag{CD15}
\]
Indeed either \(u\) pairs with \(y\), or each pairs with a source
label; the remaining pairings exponentiate. Coincidences, including
\(u=y\), cause no problem.

Use \(\sum_u|g(u/R)|\le C_gR^3\), CD11, and the collar volume.
For \(1\le L\le R\),
\[
|\operatorname{Coll}_{R,L}|
\le C_K\{b_R^2R^4\chi(L)
                 +b_R^4R^4L^3\chi(R)^2\}.
\tag{CD16}
\]
CD10 proves CD1. In particular,
\[
\boxed{\quad
\mathscr I_R^\eta(O,g;z)
=\mathfrak M_{R,\lfloor R^{1/12}\rfloor}^{\eta}
       (M_O;g,z)+O_K(R^{-1/6}).
\quad}
\tag{CD17}
\]
This is uniform on enlarged compact complex source sets, hence
holds with every fixed source derivative by Cauchy's formula.
A source-dependent \(g=v_jH_z\) is allowed under the already
recorded uniform source-weighted Schwartz bounds, including the
conformal-cutoff families. No mixing statement in a tilted current
law has been used.

## 4. A precise rooted-current descendant gate

Fix a real candidate coefficient \(d_*\) and define
\[
\mathfrak r_j=M_{\mathcal A_j}-d_*d_j.
\tag{CD18}
\]
The number \(d_*\) is unknown; it is distinct from the explicit
Walsh ratio \(\kappa_{\beta_c}\) in VD.

For the parity mask \(I\), direct reindexing gives
\[
Rb_R\sum_{u\in I}g(u/R)D_j\sigma_u
=-\Phi_R^J(D_{j,R}g),\qquad
D_{j,R}g(z)=\frac R2[g(z+e_j/R)-g(z-e_j/R)],
\tag{CD19}
\]
where \(J=I^c\). Applying CD17 to both records in CD18 yields
\[
\boxed{\begin{split}
\mathscr I_R^I(\mathcal A_j,g;z)
={}&-d_*\mu[\Phi_R^J(D_{j,R}g)e^{X_R(z)}]\\
&+\mathfrak M_{R,\lfloor R^{1/12}\rfloor}^{I}
       (\mathfrak r_j;g,z)+O_K(R^{-1/6}).
\end{split}}
\tag{CD20}
\]
Only after CD19 use the ordinary parity fraction and
\(D_{j,R}g=\partial_jg+O(R^{-2})\). The first line becomes
\(-d_*\mu[\Phi_R(\partial_jg)e^{X_R}]/2+o(1)\).

Thus the standalone derivative-scale response with coefficient
\(d_*\) is **equivalent** to vanishing of the explicit weighted
rooted-current remainder in CD20. Its collision part and ordinary
spin-dipole contribution are already paid.

One stronger sufficient condition would be
\[
\sup_{\substack{A\ {\rm finite\ odd}\\
       \operatorname{supp}A\cap B_{R^{1/12}}=\varnothing}}
\left|E_{\mathsf P^{\{0\}\triangle A}}\mathfrak r_j\right|
\le \epsilon_R/R,\qquad \epsilon_R\longrightarrow0.
\tag{CD21}
\]
Uniformity in the number of sources is part of this criterion.
The positive source sum without a mark is bounded by
\[
Rb_R\sum_u|g(u/R)|\mu(\sigma_u\sinh X_+)
=R\mu[\Phi_R(|g|)\sinh X_+]\le C_KR.
\]
Hence CD21 makes CD20's remainder at most \(C_K\epsilon_R\).
The weighted signed gate can hold without this stronger
pointwise condition.

A corresponding \(o(R^{-1})\) bound for each fixed number of labels
would give every fixed moment separately. It does not, without a
uniform enhanced Taylor-tail budget, give convergence for entire
sources. CD6 gives uniform boundedness, not the missing \(R^{-1}\).

For a single remote endpoint, the exact marks read
\[
E_{\mathsf P^{0y}}M_{\mathcal A_j}
=\frac{\mu(\mathcal A_j(0)\sigma_y)}{G(y)},\qquad
E_{\mathsf P^{0y}}d_j
=\frac{G(y-e_j)-G(y+e_j)}{2G(y)}.
\tag{CD22}
\]
Their ordinary endpoint amplitudes vanish by inherited
translation/reflection covariance. This does not estimate their
difference at first derivative order. The exact dipole is paid by
CD19 rather than an assumed two-point gradient exponent.

This standalone descendant condition is sufficient for simplifying
the vector in CB25. It is not necessary for vanishing of CB25's
**combined** tensor/low-color response: those terms may cancel
without a separately convergent vector coefficient.

## 5. An exact chain rule with at least three differences

For a finite set \(Q\) of \(k\) sites, \(k\) odd, put
\(f_v(x)=\sigma_{x+v}\), \(F_Q=\prod_{v\in Q}f_v\), and
\[
f_v^+=\tau_{e_j}f_v,\qquad
\delta_jf_v=f_v^+-f_v,\qquad \bar f_v=(f_v^++f_v)/2.
\]
Define the local odd flux
\[
B_{Q,j}=\sum_{v\in Q}f_v\prod_{w\ne v}f_w^+,\qquad
\mathcal J_{Q,j}=\frac{2-k}{2}F_Q
                         +\frac12\tau_{-e_j}B_{Q,j},
\tag{CD23}
\]
and the chain defect
\[
\mathcal H_{Q,j}
=\sum_{\substack{3\le r\le k\\r\ {\rm odd}}}
 \frac{r-1}{2^{r-1}}
 \sum_{\substack{S\subset Q\\|S|=r}}
 \prod_{v\in S}\delta_jf_v
 \prod_{w\in Q\setminus S}\bar f_w.
\tag{CD24}
\]
Then, pointwise as a spin-polynomial identity,
\[
\boxed{\quad
\mathsf T_jF_Q=(\tau_{e_j}-1)\mathcal J_{Q,j}
                                         +\mathcal H_{Q,j}.
\quad}
\tag{CD25}
\]

To prove it, let \(A_{Q,j}=\sum_vf_v^+\prod_{w\ne v}f_w\).
Then
\[
\mathsf T_jF_Q
=\tfrac12(A_{Q,j}-B_{Q,j})
+\tfrac12(B_{Q,j}-\tau_{-e_j}B_{Q,j}).
\]
Expand in \(\bar f_v\) and \(d_v=(f_v^+-f_v)/2\).
In \(A-B\), an odd subset \(S\) has coefficient
\(2(2|S|-k)\); even subsets have coefficient zero.
Also
\(\tau_{e_j}F_Q-F_Q=2\sum_{|S|\ {\rm odd}}d_S\bar f_{S^c}\).
Subtracting \((2-k)(\tau_{e_j}F_Q-F_Q)\) cancels the singleton
subsets and leaves \(4(|S|-1)\) for each odd \(|S|\ge3\).
Division by two and CD23 prove CD25.
Repeated spin factors can subsequently be simplified with
\(\sigma_x^2=1\); the identity does not require such simplification.

For the two degrees actually present,
\[
\mathcal H_{Q,j}
=\frac12\prod_{v\in Q}\delta_jf_v,\qquad |Q|=3,
\tag{CD26}
\]
\[
\mathcal H_{Q,j}
=\frac12\sum_{\substack{S\subset Q\\|S|=3}}
  \prod_{v\in S}\delta_jf_v\prod_{w\notin S}\bar f_w
 +\frac14\prod_{v\in Q}\delta_jf_v,\qquad |Q|=5.
\tag{CD27}
\]
Sum CD23--CD27 over the three- and five-subsets of the six-site
star, with coefficients \(1\) and \(-\kappa_{\beta_c}\).
The resulting fixed local records \(\mathcal J_j,\mathcal H_j\)
satisfy
\[
\boxed{\quad
\mathcal A_j=(\tau_{e_j}-1)\mathcal J_j+\mathcal H_j.
\quad}
\tag{CD28}
\]


The coefficient and support budgets are finite and explicit:
\[
\|\mathcal J_j\|_{\rm Walsh,1}
 \le20\cdot2+6\kappa_{\beta_c}\cdot4
 =40+24\kappa_{\beta_c}\le64,
\tag{CD28a}
\]
because CD23 costs \((k-2)/2+k/2=k-1\) per monomial.
Using CD28 and CD8a,
\[
\|\mathcal H_j\|_{\rm Walsh,1}
 \le(60+30\kappa_{\beta_c})
        +2(40+24\kappa_{\beta_c})
 =140+78\kappa_{\beta_c}\le218.
\tag{CD28b}
\]
The displayed product formulas also give the alternative bound
\(80+288\kappa_{\beta_c}\). Both norms dominate the supremum norm.
The flux has support in \(N\cup(N-e_j)\); the defect has support
in \(N\cup(N+e_j)\), all within lattice distance two. Every
monomial has degree at most five, so its root-path construction
uses at most ten edge traversals in the same sixteen-edge union.
In particular CD3 can be chosen so that
\[
|M_{\mathcal H_j}|
 \le218\max(1,\beta_c^{-10})(1+T_j)^{10}.
\tag{CD28c}
\]
Thus the current-source and collision estimates apply to the
chain defect with a fully specified finite support and budget.

Each displayed summand of \(\mathcal H_j\) contains at least three
microscopic spin differences. This is an algebraic assertion, not
a critical dimension bound. Absolute values would erase their
signed structure, and the products can still carry first FK color.
The earlier orbit and color-charge witnesses remain compatible
with CD28.

Reflection in coordinate \(j\) sends \(\mathcal H_j\) to
\(-\tau_{-e_j}\mathcal H_j\). Translation invariance and reflection
covariance of the ordinary matching functional give
\(\lambda_{\mathcal H_j}=0\), which still is not an enhanced estimate.

## 6. Averaging the original parity gates pays the divergence

A one-step divergence in CD28 changes parity. It cannot be summed
by parts inside one parity and then treated as a smooth masked
field. Apply VD27 once eliminating \(I\) and once eliminating \(J\),
and average the two identities in their common **original**
source. Both have the same original residual on their left.
Let \(\widehat C_a=(C_a^I+C_a^J)/2\), with both conditional cores
regarded as functions on the original spin space. Then
\[
\begin{split}
\mu[\mathcal R_a^0(v)e^{X_a}]
={}&\mu\!\left[\left(\widehat C_a(v)
 +\frac{c_{\beta_c}}2\sum_j\frac{b_a}{a}
       \sum_u(v_jH_z)(au)\mathcal A_j(u)\right)e^{X_a}\right]\\
&+\left(3a_1-\frac12\right)
       \mu[\Phi_a(\operatorname{div}(vH_z))e^{X_a}]\\
&+\frac{\omega+\beta_c\alpha_{\rm ax}}2
       \mu[\Phi_a(H_z\operatorname{div}v)e^{X_a}]
       +o(1)+O(a^{1/3}).
\end{split}
\tag{CD29}
\]
This is an average of two identities in \(\mu\), not a mixture
or identification of the two distinct retained laws.

Now CD28 has an exact unrestricted summation by parts:
\[
\frac{b_a}{a}\sum_u g(au)\mathcal A_j(u)
=-b_a\sum_u\frac{g(au)-g(au-ae_j)}a\mathcal J_j(u)
 +\frac{b_a}{a}\sum_u g(au)\mathcal H_j(u).
\tag{CD30}
\]
The first field is unamplified and its test tends to
\(\partial_jg\) in Schwartz seminorms. The established local matching
therefore gives
\[
\begin{split}
\mu\!\left[\frac{b_a}{a}\sum_u g(au)\mathcal A_j(u)e^{X_a}\right]
={}&-\lambda_{\mathcal J_j}
              \mu[\Phi_a(\partial_jg)e^{X_a}]\\
&+\mu\!\left[\frac{b_a}{a}\sum_u g(au)
                                  \mathcal H_j(u)e^{X_a}\right]+o(1).
\end{split}
\tag{CD31}
\]
No qualitative error has been multiplied by \(a^{-1}\).

Cubic covariance makes the three \(\lambda_{\mathcal J_j}\) equal;
call this value \(\lambda_{\mathcal J}\).
It is the ordinary amplitude of the explicitly given local flux,
not an asserted complete descendant coefficient of \(\mathcal A_j\).
Substitution in CD29 yields the alternative signed stress gate
\[
\begin{split}
\mu[\mathcal R_a^0(v)e^{X_a}]
={}&\mu\!\left[\left(\widehat C_a(v)
 +\frac{c_{\beta_c}}2\sum_j\frac{b_a}{a}
       \sum_u(v_jH_z)(au)\mathcal H_j(u)\right)e^{X_a}\right]\\
&+\left(3a_1-\frac12-\frac{c_{\beta_c}\lambda_{\mathcal J}}2\right)
       \mu[\Phi_a(\operatorname{div}(vH_z))e^{X_a}]\\
&+\frac{\omega+\beta_c\alpha_{\rm ax}}2
       \mu[\Phi_a(H_z\operatorname{div}v)e^{X_a}]
       +o(1)+O(a^{1/3}).
\end{split}
\tag{CD32}
\]
CD3--CD20 apply to each fixed \(\mathcal H_j\) as well.
The three-difference representative and its paid source-collision
removal may thus be used together. The tensor and the signed
chain-defect response remain unestimated.

## 7. The new parallel-unit rate and the exact remaining scope

At the source snapshot, session 8 [PR], PR26--PR27, gives for a
fixed local \(W\), remote even packets \(A\) of bounded total size,
and \(\eta<1/3\),
\[
\left\|
 \frac{\mu[\sigma_A\,\mathbf1_{\{\sigma_W\in\cdot\}}]}{H_A}
 -\mu_W\right\|_{\rm var}
\le C_{k,W,\eta}\operatorname{dist}(W,A)^{-\eta}.
\tag{CD33}
\]
Its finite count shift is the same mechanism as CD3--CD4 for
even local insertions, and its Ising count bound is CD5.

CD33 compares a source-free local window with vacuum. In CD13 and
CD20 the reference current has a **fixed odd root in that window**
and an odd remote packet. A finite current cannot have a single
odd boundary, so an even local insertion cannot remove this root.
PR explicitly keeps that distinction.

Even a comparable rooted local convergence exponent below \(1/3\)
would not be the first-derivative remainder in CD21. A successful
argument could instead estimate the weighted signed average in
CD20, compare its dipole directly, or bound the combined
tensor/chain-defect expression CD32.

Session 8 [LD] gives fixed-order local-defect/field rates below
\(1/6\), with complete sources qualitatively. It does not cover an
enhanced extensive sum of translated defects. No changed-law or
whole-exterior rate is imported from it.

## Inputs and provenance

- [VD], VD13--VD19 and VD27--VD28: actual cubic/quintic vector,
  paid contacts, and both parity versions of the original-source
  stress interface.
- [VC], VC9--VC10: same-mesh M0 susceptibility budget, the sliding
  convolution bound, and the original source envelopes. The
  already adopted lower bound \(cR^{4/3}\) is used only in CD1.
- [QM]: ordinary fixed-local matching, parity fractions, and
  translation/cubic covariance of \(\lambda\). Qualitative errors
  are used only after exact summation by parts.
- [CB], CB25: the combined retained-source gate; its signed tensor
  response is not supplied by either alternative here.
- Current session-8 [PR], read at
  40a552f42f1e9cab3f39244c310d57bcc18f3796, blob
  6396b9cbdd473656fc1108b117813927af3272f2, PR1--PR14 and
  PR25--PR27: finite insertion mechanism and source-free remote
  even-packet response. The odd record here is represented relative
  to an odd root; no rooted mixing estimate is claimed.
- Current session-8 [LD], same commit, blob
  290b5e96d0737c367109ff853c1a156fcd13ba54: the local-defect
  whole-field interface and its scope.

All new identities concern the prescribed original hard-spin law.
The collision error and the exact divergence contribution are paid.
The rooted dipole remainder, the three-difference signed response,
the combined stress cancellation, and the full conformal-limit
problem remain open.

[VD]: stress-vector-chain-defect.md
[VC]: stress-vector-color-reduction.md
[QM]: quasilocal-odd-matching.md
[CB]: fk-color-retained-source.md
[PR]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/pinned-current-physical-response.md
[LD]: https://github.com/TheorySwampland/ising-model-cache/blob/40a552f42f1e9cab3f39244c310d57bcc18f3796/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/local-defect-field-decoupling.md

