# A spectral budget for the actual retained boundary action

Date: 2026-10-28 (America/Los_Angeles). Forward exploration from main
f3af2a10360d98855dff441eec50ba8e9c18fbc2. The root AGENTS.md and the
complete unit ENTRY.md were read. This note concerns the actual thick
cube boundary interaction. It complements the source counterterm and
thin-interface constructions; it does not claim a closed critical RG
trajectory or an independent review.

## 1. Result and scope

For an original Ising cube of side m, let F_m(t;h) be its log partition
function as a function of real boundary amplitudes t, with an arbitrary
real interior field h. Write H_m(t;h)=D_t^2 F_m(t;h). The earlier
entrywise boundary estimate implies the following dimension-sensitive
spectral bound:

\[
\boxed{\qquad
\operatorname{tr} H_m(t;h)^3\le C m^3,
\qquad
\#\{i:\lambda_i(H_m(t;h))>\epsilon m\}
\le C\epsilon^{-3}.
\qquad}
\tag{BA1}
\]

The constant is uniform in m, every boundary record and every signed
real background. Thus only a uniformly bounded number of boundary
response directions can have strength comparable to the cube side.
This is a statement about the actual Hessian, obtained without a signed
covariance comparison.

There is also an exact multiscale form. Fix the outer boundary and
integrate interior spins through any nested sequence of retained spin
sets, including the nested separator sets already used in this unit.
The outer-boundary Hessian splits into positive response matrices
Q_j, one for each integration stage, such that

\[
\boxed{\qquad
H_m=\sum_j Q_j,\qquad
\sum_j\operatorname{tr}(Q_j/m)^3\le C,
\qquad
\sum_j\#\{i:\lambda_i(Q_j)>\epsilon m\}
\le C\epsilon^{-3}.
\qquad}
\tag{BA2}
\]

The bound has no factor equal to the number of stages. Each Q_j is
positive semidefinite and entrywise nonnegative. The latter property
uses monotonicity of actual conditional Ising predictors, not a
ferromagnetic pair representation of the effective action.

One boundary-dependent subspace of dimension at most C epsilon^(-3)
captures all stages' total quadratic response to operator error
epsilon m. The subspace may depend on the outer record and background;
no fixed Fourier or wavelet subspace is obtained. Section 7 gives an
explicit matrix obstruction to extracting such a fixed subspace from
the available inequalities alone. The estimates control response, not
the total variation or entropy cost of replacing the boundary state.

## 2. Exact finite model and input

Take

\[
I_m=\{1,\ldots,m-1\}^3,\qquad
S_m=\{u\notin I_m:u\sim x\text{ for some }x\in I_m\}.
\]

The boundary S_m is a union of six faces, with at most C m^2 sites.
Let N(u)=\{x\in I_m:x\sim u\}. Define

\[
F_m(t;h)=\log\sum_{\sigma_{I_m}}
\exp\left\{
\beta_c\sum_{\substack{x\sim y\\x,y\in I_m}}\sigma_x\sigma_y
+\sum_{x\in I_m}h_x\sigma_x
+\sum_{u\in S_m}t_u B_u(\sigma)
\right\},
\qquad
B_u(\sigma)=\beta_c\sum_{x\in N(u)}\sigma_x.
\tag{BA3}
\]

No exterior-exterior bond is included in F_m. For actual separator
records t_u is plus or minus one. The real extension is the ordinary
finite Ising model with boundary-induced fields, so all real t,h are
allowed. Its boundary Hessian is exactly

\[
H_m(t;h)_{uv}
=\operatorname{Cov}_{t,h}(B_u,B_v).
\tag{BA4}
\]

The input already used in retained-interaction-response.md, RI26--RI29,
is

\[
H_m\succeq0,\qquad
0\le(H_m)_{uv}\le C K_m(u,v),\qquad
K_m(u,v)=\frac1{1+|u-v|}.
\tag{BA5}
\]

The entrywise lower bound is FKG. The upper bound follows from
[Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3),
which bounds arbitrary-field connected correlations by the zero-field
two-point function on the same finite graph, followed by zero-field
GKS and the already used homogeneous infrared bound
G(x)<=C/(1+|x|). The finite-graph scope and arbitrary-field statement
were consulted directly. Bounded boundary incidence only changes C.
No assertion H_m<=C K_m in the Loewner order is used.

The geometry needed below is simply

\[
|S_m|\le C m^2,\quad
\operatorname{diam}S_m\le Cm,\quad
|S_m\cap B_r(u)|\le C(1+r)^2.
\tag{BA6}
\]

The same proofs work for a uniformly bounded union of comparable flat
faces with these constants. They do not require translation invariance
of the actual finite-volume covariance.

## 3. The cubic trace estimate

For u,v in S_m, put r=1+|u-v|. A direct two-dimensional shell sum gives

\[
\sum_{w\in S_m}K_m(u,w)K_m(w,v)
\le C\log\left(2+\frac m{1+|u-v|}\right).
\tag{BA7}
\]

Here is the geometric proof. If |u-v| is bounded, dyadic shells around
u contribute a bounded amount each, giving O(log(2+m)). Otherwise,
the ball around u of radius |u-v|/2 contributes at most
C r^(-1) sum_(|u-w|<=r) (1+|u-w|)^(-1)<=C, by BA6. The corresponding
ball around v has the same bound. The rest of a ball of radius 2r
around u has O(r^2) sites and both factors are O(1/r), so it costs O(1).
On each further dyadic shell of radius R>=2r, both distances are
comparable to R, and the cost is again O(1). There are at most
C log(2+m/r) such shells. This proves BA7, including face edges and
corners because only BA6 was used.

All entries in BA5 are nonnegative. Therefore ordinary matrix
multiplication, not matrix ordering, gives

\[
\begin{aligned}
\operatorname{tr}H_m^3
&=\sum_{u,v,w}(H_m)_{uv}(H_m)_{vw}(H_m)_{wu}\\
&\le C\sum_{u,v}K_m(u,v)
       \log\left(2+\frac m{1+|u-v|}\right).
\end{aligned}
\tag{BA8}
\]

For each fixed u, the last sum over v is at most Cm. Indeed, a dyadic
shell of radius R contributes at most
C R log(2+m/R), and
sum_(k>=0) m 2^(-k)(1+k)<=Cm.
Multiplication by |S_m| proves BA1's first assertion.

For comparison, the same calculation gives

\[
\operatorname{tr}H_m\le Cm^2,\qquad
\operatorname{tr}H_m^2\le Cm^2\log(2+m),\qquad
\|H_m\|_{\mathrm{op}}\le Cm.
\tag{BA9}
\]

The last estimate is the earlier Schur bound. The logarithm in the
quadratic trace is why the cubic trace is useful: after division by
the natural m^3, it gives a bound independent of the boundary area.

Let lambda_1>=lambda_2>=...>=0 be the eigenvalues of H_m. BA8 implies

\[
\lambda_{k+1}(H_m)
\le C m(k+1)^{-1/3},\qquad
N_m(\epsilon):=\#\{i:\lambda_i(H_m)>\epsilon m\}
\le C\epsilon^{-3}.
\tag{BA10}
\]

These are operator-norm approximation and eigenvalue-count estimates.
They do not bound the trace discarded by a fixed-rank projection;
the total trace can still be order m^2.

## 4. Exact allocation through nested integrations

Fix t,h and choose deterministic interior spin sets

\[
I_m=T_0\supset T_1\supset\cdots\supset T_J=\varnothing.
\]

Let G_j be the sigma-algebra of spins in T_j, and use expectation in
the finite measure BA3 throughout this section. Define the boundary
predictor vector and its reverse-martingale increment by

\[
b_j=E[B\mid G_j],\qquad
d_j=b_{j-1}-b_j,\qquad
Q_j=E[d_jd_j^{\mathsf T}]
    =E\operatorname{Cov}(b_{j-1}\mid G_j).
\tag{BA11}
\]

The increments are centered and orthogonal at different levels. For
j<k, d_k is G_j-measurable and E[d_j|G_j]=0. Since b_0=B and
b_J=E B, this proves

\[
H_m=\operatorname{Cov}(B)=\sum_{j=1}^JQ_j,
\qquad Q_j\succeq0.
\tag{BA12}
\]

This is the actual boundary interaction response generated when
integrating each intermediate retained record. To make the connection
explicit, the partial partition sum with sigma_(T_j)=r_j fixed has
logarithmic boundary derivative E[B|G_j=r_j]. Differentiating its
next log-sum-exp gives a conditional mean of the old Hessian plus
the covariance of these derivatives. Averaging the latter over the
remaining record yields precisely Q_j. All many-spin terms of the
partial action are retained in this identity.

There is a useful sign beyond positive semidefiniteness. Each
coordinate of b_(j-1), as a function of the spins in T_(j-1), is
increasing: B_u is a positive sum of original spins, and increasing
any fixed spin increases every conditional interior magnetization
in a ferromagnetic Ising model. Given G_j, the distribution of the
remaining spins is still ferromagnetic with ordinary real fields;
its marginal on T_(j-1)\T_j is FKG. Consequently

\[
(Q_j)_{uv}\ge0\qquad\text{for all }u,v,j.
\tag{BA13}
\]

This proof permits signed h and signed fixed boundary records. It
would not permit arbitrary hard block-moment constraints or an
arbitrary non-FKG weight on internal retained spins.

For any two positive semidefinite matrices A,B,

\[
\operatorname{tr}(A+B)^3
=\operatorname{tr}A^3+\operatorname{tr}B^3
 +3\operatorname{tr}(A^2B)+3\operatorname{tr}(AB^2)
\ge\operatorname{tr}A^3+\operatorname{tr}B^3.
\tag{BA14}
\]

The mixed traces are nonnegative by cyclicity and positive
semidefiniteness; no commutation is assumed. Iterating BA14 in BA12
and applying BA8 proves

\[
\sum_j\operatorname{tr}Q_j^3\le Cm^3,
\qquad
\sum_j\|Q_j\|_{\mathrm{op}}^3\le Cm^3.
\tag{BA15}
\]

Markov counting of the eigenvalues gives the last assertion of BA2.
Thus the number of stages with any response eigenvalue above epsilon m
is also at most C epsilon^(-3), irrespective of J.

The normalization here is the outer cube side m at every level. This
does not imply a summable budget after separately dividing Q_j by
each integration stage's smaller cell side. The outer-scale statement
is the proved one.

For a fixed outer record, let P_k be a spectral projection onto k
largest eigenvalues of H_m. The same subspace controls the combined
discarded response of every stage:

\[
\begin{aligned}
\sum_j(I-P_k)Q_j(I-P_k)
&=(I-P_k)H_m(I-P_k),\\
\left\|\sum_j(I-P_k)Q_j(I-P_k)\right\|_{\mathrm{op}}
&\le Cm(k+1)^{-1/3}.
\end{aligned}
\tag{BA16}
\]

Equivalently, for every boundary direction q perpendicular to P_k,
sum_j E(q dot d_j)^2<=Cm(k+1)^(-1/3)||q||_2^2.
Thus stage-dependent rotations of eigenvectors do not require a new
subspace at every layer once the outer record and its total Hessian
are fixed. Changing that outer record remains a separate issue.

## 5. Stability under averaging of the background

Let rho be any probability measure on real boundary/interior
backgrounds (t,h), with a fixed cube. Define

\[
\overline H_m=\int H_m(t;h)\,d\rho(t,h).
\tag{BA17}
\]

The uniform domination BA5 makes this integral well-defined.
The matrix remains positive semidefinite, entrywise nonnegative and
bounded by the same K_m. Therefore BA8--BA10 apply unchanged to
overline H_m. If the nested spin sets are fixed, the averaged matrices
overline Q_j integrate BA11 and satisfy BA12--BA16 with H,Q replaced
by their averages. This is a response-class stability result under
arbitrary averaging of backgrounds, not a reweighted Gibbs theorem.

One instance is the exact Bregman remainder along a real boundary
source path. For q real, set

\[
\overline H_{t,q}
=2\int_0^1(1-r)H_m(t+rq;h)\,dr.
\]

Then

\[
F_m(t+q;h)-F_m(t;h)-D F_m(t;h)[q]
=\tfrac12q^{\mathsf T}\overline H_{t,q}q,
\tag{BA18}
\]

and overline H_(t,q) obeys the same eigenvalue count, uniformly in the
entire real path. The symmetric relative entropy of the two interior
laws uses instead the unweighted average integral of H along the
path, which obeys the same bound. The spectral subspace obtained from
such an average is specific to that average; it is not a common
pointwise bound for all backgrounds in its support.

## 6. A finite quadratic boundary-source approximation

There is a local nonlinear consequence that makes the spectral
statement concrete. Fix t,h and put

\[
A_q=q\cdot(B-E B),\qquad
D(q)=C\sum_{u,v}|q_u|K_m(u,v)|q_v|
\le Cm\|q\|_2^2.
\tag{BA19}
\]

Applying BA5 along t+rq for every real r and integrating twice gives
E exp(r A_q)<=exp(r^2D(q)/2). The elementary zero-free-disk lemma in
fiber-counterterm.md, FC7--FC11, therefore applies directly to this
boundary source. In particular, if sqrt(D(q)) is below a universal
constant,

\[
\left|
F_m(t+q;h)-F_m(t;h)-D F_m(t;h)[q]
-\tfrac12q^{\mathsf T}H_m(t;h)q
\right|
\le C D(q)^{3/2}.
\tag{BA20}
\]

Let H_m^(k)=P_k H_m P_k. Combining BA10 and BA20 gives the uniform
finite-rank quadratic approximation

\[
\boxed{
\left|
F_m(t+q;h)-F_m(t;h)-D F_m(t;h)[q]
-\tfrac12q^{\mathsf T}H_m^{(k)}q
\right|
\le Cm(k+1)^{-1/3}\|q\|_2^2
 +C m^{3/2}\|q\|_2^3.
}
\tag{BA21}
\]

It holds, in particular, throughout ||q||_2<=r/sqrt(m) for a fixed
sufficiently small r. The error there is at most
C[(k+1)^(-1/3)r^2+r^3], uniformly in m and the record. The linear term
is exact, and only k directions enter the quadratic correction.

This small real source ball is not the whole binary boundary
configuration space. A macroscopic number of spin flips lies far
outside it. BA21 consequently supplies a boundary-source jet with a
controlled local error, not a compression of the full retained law.
Higher local source coefficients exist by the same analytic lemma;
their common finite-rank approximation is not proved here.

## 7. Why a fixed subspace needs a new Ising input

The combination of entrywise inverse-distance domination, positivity
and the cubic trace bound does not force one deterministic low-mode
subspace to work for all backgrounds. This can be seen without a
physical-model counterexample.

Take one m by m face, with m a power of two and n=m^2. Let
u=n^(-1/2)(1,...,1), and choose the n-1 nonconstant normalized Walsh
vectors v_alpha, all with entries plus or minus n^(-1/2). They are
orthonormal and orthogonal to u. Define

\[
A_\alpha=\frac m2
 (u u^{\mathsf T}+v_\alpha v_\alpha^{\mathsf T}).
\tag{BA22}
\]

Every entry is either zero or m/n=1/m. Since the face diameter is
O(m), these entries obey A_(alpha,xy)<=C/(1+|x-y|), with a fixed C.
The matrices are positive semidefinite with two eigenvalues m/2;
tr A_alpha^3=m^3/4. They therefore satisfy all the structural bounds
used above, with uniform constants, even though one strong mode can
be any Walsh frequency.

For any fixed rank-k orthogonal projection P,
sum_alpha ||P v_alpha||^2<=k. Some alpha consequently has
||P v_alpha||^2<=k/(n-1), and

\[
\|(I-P)A_\alpha(I-P)\|_{\mathrm{op}}
\ge\frac m2\left(1-\frac{k}{n-1}\right).
\tag{BA23}
\]

Thus no rank bounded independently of m approximates this entire
admissible family to o(m) operator error. These are abstract matrices,
not asserted Ising Hessians. Their role is to identify the missing
logical input: a deterministic Fourier/wavelet reduction would need
additional spatial regularity, gradient control, or a restriction on
how actual Ising Hessians vary with the retained record. It cannot
be read off from the currently available kernel envelope alone.

## 8. Constructive implication and remaining work

The exact thick-block action now has a uniformly controlled
scale-normalized spectral response class. The class survives
averaging of real backgrounds, and the actual response generated by
nested integrations has a cubic budget without a depth penalty.
This is compatible with the critical noncontraction obstruction in
retained-interaction-response.md, RI39--RI45: finitely many strong
directions may persist, and no strict contraction of the entire
retained specification is asserted.

The full retained action also contains its explicit separator bonds.
Those form a bounded-degree quadratic interaction with operator norm
O(1); they are kept separately. The full action is not asserted to
have a positive semidefinite Hessian. The estimates here apply to the
induced block log partition functions, the exact positive pieces
appearing in the separator representation.

The next mathematical task is specific. Either prove regularity of
the actual strong response subspace under changes of the outer
record, or construct a record-adapted integration scheme whose change
of subspace has a controlled cost. The present fixed-record common
subspace already handles arbitrarily many intermediate stages;
the unresolved cost concerns changing the record and preserving the
full nonlinear interaction. No pure-power normalization, nonzero
fourth-cumulant limit, full-sequence convergence or special conformal
covariance follows from the spectral budget.

## Source and derivation record

* [retained-interaction-response.md](retained-interaction-response.md),
  RI22--RI32: exact local action, boundary derivative and uniform
  inverse-distance response envelope; RI39--RI45: strict-contraction
  obstruction.
* [Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3/(1.4): finite-graph covariance comparison at arbitrary
  real fields. Only its entrywise conclusion is used.
* [fiber-counterterm.md](fiber-counterterm.md), FC7--FC11: the
  elementary implication from a real sub-Gaussian source bound to a
  complex zero-free disk and the cubic Taylor remainder.

The geometric cubic trace estimate, exact positive stage allocation,
common fixed-record response subspace, averaging stability, finite
quadratic approximation and abstract fixed-subspace obstruction are
derived in this note. No numerical experiment or independent
mathematical audit is claimed.
