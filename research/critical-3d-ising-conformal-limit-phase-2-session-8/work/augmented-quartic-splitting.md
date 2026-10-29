# Common raw-current splitting variables: moment bounds and a two-mark obstruction

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch.
Starting repository revision: d544628bd040d602f735c20fbd9ace3ccf9d4d3a.
Status: author derivations, with inherited inputs identified explicitly;
not independently reviewed or formally certified. No literature novelty
claim is made.

## 1. Result and scope

This continues QCP25–QCP32 in
[quartic-current-projection.md](quartic-current-projection.md).
The model is the actual nearest-neighbour quartic model with
\[
 \rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,\qquad g>0,
\]
at its fixed critical coupling in dimension three. The finite-graph
identities below also hold at any positive coupling on a connected
finite nearest-neighbour graph with free boundary conditions.

The proposed Rao–Blackwellization works: all splitting variables can be
defined on one common pair of raw physical currents. This gives new
uniform bounds, including
\[
 \mathbb E X_u=a_{xy}(u),\qquad
 \mathbb E X_u^p\le C_{g,\beta,p}a_{xy}(u)\quad(p\ge1),
 \qquad
 \mathbb E X_uX_v\le C_{g,\beta}\min\{a_{xy}(u),a_{xy}(v)\}.
 \tag{AQS1}
\]
Here \(a_{xy}(u)=G(x,u)G(u,y)/G(x,y)\), and constants do not depend on
the volume or any of the source locations.

The second-moment estimate itself implies
\[
 \boxed{\quad G(x,u)G(u,y)\le B_{g,\beta}G(x,y).\quad}
 \tag{AQS2}
\]
Consequently QCP's two-source degree bounds become uniform at **every**
vertex, removing their previous finite-distance Harnack factor.
There is also a source-correct density-ratio interpretation after
conditioning on the total current, with an \(L^2\) absolute-continuity
statement in infinite volume.

However, the product of two separately Rao–Blackwellized probabilities
does not equal the natural simultaneous two-site augmented connection
probability. On a minimal path its exact discrepancy is
\[
 \frac{M_4-M_2^2}{2}>0,\qquad
 M_k=\int |t|^k\rho_g(dt).
 \tag{AQS3}
\]
The discrepancy persists at arbitrary separation in this conditional
finite-graph calculation. It invalidates that proposed kernel identity,
not every possible common augmentation. The bounds proved here still
do not give the spatial covariance decay needed for local-IIC uniqueness
or separated-end mixing.

### Source scope

The exact switching input is GPPS,
[*Random tangled currents for \(\varphi^4\)*,
arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
Theorem 3.12/Corollary 3.15. Its Definitions 3.33 and 3.38 supply the
exchangeability of ports of one colour and the product of local tangle
kernels. Krachun–Panagiotis–Panis,
[arXiv:2310.02087v2](https://arxiv.org/pdf/2310.02087),
Corollary 1.4 and Section 4, identify the full local-kernel limits. We
do not infer a source-deletion or projective-consistency theorem from
that convergence. QCP's Wick inequality, endpoint moment bound, and
fixed-source thermodynamic limits are inherited inputs.

## 2. The common probability space and switching orientation

Fix a finite graph and distinct \(x,y\). Set
\[
 A=\delta_x+\delta_y,\qquad
 \mathbb P=\mathsf P^A\otimes\mathsf P^0,
 \qquad N=n_1+n_2.
 \tag{AQS4}
\]
The raw-current weights are
\[
 w^D(n)=\prod_e\frac{\beta^{n_e}}{n_e!}
          \prod_z M_{d_z(n)+D_z},
 \qquad \partial n=\partial D,
 \qquad Z^D/Z^0=\langle\varphi_D\rangle.
\]
For \(u\notin\{x,y\}\), write
\[
 C_u=A+2\delta_u,\quad D_u=\delta_x+\delta_u,\quad
 E_u=\delta_u+\delta_y,\quad
 q(m)=\frac{M_{m+2}}{M_m}.
\]
In the local kernel \(\rho^{C_u,0}_{n_1,n_2}\), designate one of the two
new source labels at \(u\) as \(u_*\). Let \(\mathcal F_u\) be the event
that \(u_*\) and the source label at \(y\) belong to the same tangled
component. Define
\[
 p_u(n_1,n_2)=\rho^{C_u,0}_{n_1,n_2}(\mathcal F_u),\qquad
 X_u(n_1,n_2)=q(d_u(n_1))p_u(n_1,n_2).
 \tag{AQS5}
\]
Every \(X_u\) is now a function on the single raw probability space
(AQS4). Defining their product requires no consistency between different
augmented tangle kernels.

Let \(\mathcal Q_u\) denote the law obtained by sampling the raw pair
under \(\mathbb P\), then the augmented kernel
\(\rho^{C_u,0}_{n_1,n_2}\). The correctly oriented switch is
\[
 \mathcal Q_u\!\left[
   q(d_u(n_1))\mathbf1_{\mathcal F_u}F
 \right]
 =a_{xy}(u)\,\mathbf E^{D_u,E_u}[F],
 \tag{AQS6}
\]
whenever \(F\) is a bounded function of the **unlabelled augmented**
graph. Both sides retain the same total set of source labels.

Indeed, multiplication by \(q(d_u(n_1))\) changes the first raw weight
from \(w^A\) to \(w^{C_u}\). GPPS then changes allocations from
\((C_u,0)\), restricted to \(\mathcal F_u\), to \((D_u,E_u)\).
The normalizer is
\[
 \frac{Z^{D_u}Z^{E_u}}{Z^AZ^0}
 =\frac{G(x,u)G(u,y)}{G(x,y)}=a_{xy}(u).
 \tag{AQS7}
\]
The four-point normalizer for the intermediate law
\(\mathsf P^{C_u}\otimes\mathsf P^0\) cancels only after this full
calculation. Taking \(F=1\) proves \(\mathbb E X_u=a_{xy}(u)\).

One may use (AQS6) with any nonnegative function of \(N\), by truncating
and applying monotone convergence. Such a function is invariant under
the switch. A function of a particular colour current generally is not.

## 3. A switching-invariant envelope pays the extra moment weights

Log-convexity of the absolute moments makes \(q(m)\) increasing over
even \(m\). Quartic integration by parts gives
\[
 m+1=4g\left(\frac{M_{m+4}}{M_m}-q(m)\right).
\]
Since \(M_{m+4}/M_m\ge q(m)^2\),
\[
 q(m)\le\frac{1+\sqrt{1+(m+1)/g}}2
       \le1+\sqrt{\frac{m+1}{4g}}.
 \tag{AQS8}
\]
At the splitting site both raw degrees in (AQS4) are even, so
\[
 q(d_u(n_1))\le q(d_u(N))=:Q_u(N).
 \tag{AQS9}
\]
Unlike the first factor in (AQS5), \(Q_u\) is invariant under switching.

We recall the explicit uniform constants from QCP:
\[
 S=\frac{4g+6\beta+\sqrt{(4g+6\beta)^2+16g}}{8g},
 \qquad K=60gS^2.
 \tag{AQS10}
\]
Thus \(\langle\varphi_z^2\rangle\le S\), and for any distinct source pair
\(a,b\),
\[
 \mathsf E^{ab}(d_a+2)^m
       \le (4g)^m(4m+1)!!S^{2m}
       \quad(m\ge1),\qquad
 \mathsf E^{ab}d_a\le K.
 \tag{AQS11}
\]
These are QCP8 and QCP15, used here without changing their proof.

**Proposition 1 (moments proportional to the splitting mean).** For
every real \(p\ge1\), there is a finite \(C_{g,\beta,p}\) such that
\[
 \mathbb E X_u^p\le C_{g,\beta,p}a_{xy}(u),
 \tag{AQS12}
\]
uniformly in all locations and finite volumes. One may take
\[
 C_{g,\beta,2}=B
 :=1+\sqrt{\frac{2K+1}{4g}}.
 \tag{AQS13}
\]

*Proof.* Since \(0\le p_u\le1\), (AQS9) gives
\[
 X_u^p
 \le q(d_u(n_1))\,p_u\,Q_u(N)^{p-1}.
\]
After disintegrating the left side of (AQS6),
\[
 \mathbb E X_u^p
 \le a_{xy}(u)\,
       \mathsf E^{xu,uy}Q_u(N)^{p-1}.
 \tag{AQS14}
\]
On the right, \(u\) is an endpoint of each of the two independent raw
currents. Equations (AQS8) and (AQS11) bound every displayed moment,
uniformly in \(x,u,y\). For \(p=2\), Jensen gives specifically
\[
 \mathsf E^{xu,uy}Q_u(N)
 \le1+\sqrt{\frac{\mathsf E^{xu,uy}d_u(N)+1}{4g}}
 \le B.
\]
Truncation justifies the unbounded switch before the moment bound is
applied. \(\square\)

This is stronger than merely bounding \(\mathbb E q(d_u(n_1))^p\)
uniformly: it retains the small splitting mean \(a_{xy}(u)\).

### 3.1 A consequence for physical correlations and all local degrees

Jensen and Proposition 1 imply
\[
 a_{xy}(u)^2=(\mathbb E X_u)^2
      \le\mathbb E X_u^2\le B a_{xy}(u).
\]
All relevant correlations are positive, so division proves (AQS2)
with \(B_{g,\beta}=B\). This conclusion holds before taking any
thermodynamic limit and therefore also for the actual infinite-volume
physical correlation function.

Set \(B_*=\max\{B,S\}\). To include a vertex equal to a source, interpret
\[
 \frac{G(a,z)G(z,b)}{G(a,b)}
 =G(a,a)\quad\text{when }z=a,
\]
and similarly at \(b\). The ratio is then bounded by \(B_*\) everywhere.
The same multiplicity-source insertion and Wick pairing count used in
QCP13–QCP14 give, for every vertex \(z\),
\[
 \boxed{\quad
 \mathsf E^{ab}
   \big(d_z+\mathbf1_{z=a}+\mathbf1_{z=b}+1\big)^m
 \le(4g)^m(4m-1)!!S^{2m}
       \left(1+\frac{4mB_*}{S}\right).
 \quad}
 \tag{AQS15}
\]
For clarity, the two pairing classes behind this estimate pair \(a,b\)
together, or pair them separately to two of the \(4m\) labels at \(z\).
Their contributions are bounded by
\[
 (4m-1)!!S^{2m}G(a,b),\qquad
 4m(4m-1)!!S^{2m-1}G(a,z)G(z,b),
\]
respectively. Thus (AQS15) uses the new ratio bound exactly where QCP
used a distance-dependent Harnack estimate.

In particular, the constant
\[
 T=12gS^2+48gSB_*
 \tag{AQS16}
\]
bounds \(\mathsf E^{ab}d_z\) uniformly in \(a,b,z\).
The already established fixed-source current limits and Fatou transfer
these local degree estimates to infinite volume.

### 3.2 An off-diagonal overlap bound

**Proposition 2.** For distinct splitting sites \(u,v\),
\[
 \mathbb E X_uX_v
 \le C\min\{a_{xy}(u),a_{xy}(v)\},\qquad
 C=1+\sqrt{\frac{2T+1}{4g}}.
 \tag{AQS17}
\]

*Proof.* The pointwise bound \(X_v\le Q_v(N)\) gives
\[
 \mathbb E X_uX_v
 \le\mathbb E[X_uQ_v(N)]
 =a_{xy}(u)\,\mathsf E^{xu,uy}Q_v(N).
 \tag{AQS18}
\]
This application of (AQS6) is valid because \(Q_v\) depends on the total
current. Under the split law, (AQS15) bounds the degree at \(v\) in
each colour by \(T\), whether or not \(v\) is an endpoint. Equation
(AQS8) and Jensen bound the remaining expectation by \(C\). Interchanging
\(u,v\) gives (AQS17). \(\square\)

Neither (AQS12) nor (AQS17) contains a factor improving with the
separation of \(u,v\). In particular, the bound on
\(\operatorname{Cov}(X_u,X_v)\) furnished by (AQS17) is not small
relative to \(a_{xy}(u)a_{xy}(v)\) when both means are small.

## 4. Conditioning further on the total current

There is an exact, tangle-independent description of the further
Rao–Blackwellization
\[
 Y_u(N)=\mathbb E[X_u\mid N].
 \tag{AQS19}
\]
Let \(\mu_0\) be the law of \(N\) under \(\mathsf P^{xy,0}\), and let
\(\mu_u\) be its law under \(\mathsf P^{xu,uy}\).
For a fixed total current \(m\), define the finite sums
\[
 W_0(m)=
 \sum_{\substack{n_1+n_2=m\\\partial n_1=xy,\ \partial n_2=0}}
       w^{xy}(n_1)w^0(n_2),
\]
\[
 W_u(m)=
 \sum_{\substack{n_1+n_2=m\\\partial n_1=xu,\ \partial n_2=uy}}
       w^{xu}(n_1)w^{uy}(n_2).
 \tag{AQS20}
\]
Apply (AQS6) with \(F=\mathbf1_{N=m}\), retaining the normalizer
(AQS7). This gives
\[
 \boxed{\quad
 Y_u(m)=\frac{W_u(m)}{W_0(m)}
       =a_{xy}(u)\frac{d\mu_u}{d\mu_0}(m).
 \quad}
 \tag{AQS21}
\]
Terms with \(W_0=0\) can be assigned zero; the same identity proves
\(\mu_u\ll\mu_0\). The orientation is **split total-current law relative
to the original total-current law**.

Conditional expectation and (AQS9) also give
\[
 0\le Y_u(N)\le Q_u(N),\qquad
 \int Y_u^2\,d\mu_0\le B a_{xy}(u).
 \tag{AQS22}
\]
Therefore
\[
 \chi^2(\mu_u\Vert\mu_0)
 \le\frac{B}{a_{xy}(u)}-1.
 \tag{AQS23}
\]
This is finite for fixed source positions; it is not small when the
splitting mean is small.

### 4.1 Infinite-volume total-current absolute continuity

The total-current statement has an infinite-volume interpretation that
does not require passing a nonlocal augmented connection event through
a weak limit. All four fixed-source raw-current laws have local limits
by QCP. For a bounded cylinder function \(F\), (AQS22) implies
\[
 |\mu_u(F)|
 \le \sqrt{\frac{B}{a_{xy}(u)}}\,\mu_0(F^2)^{1/2}.
 \tag{AQS24}
\]
Pass this inequality from finite volume to the fixed-source limits.
Cylinder functions are dense in \(L^2(\mu_0)\), so the resulting
positive functional has a density \(L_u\in L^2(\mu_0)\), with
\[
 \mu_u=L_u\mu_0,\qquad
 \|L_u\|_2^2\le B/a_{xy}(u).
 \tag{AQS25}
\]
Define the infinite-volume total-current variable by
\(Y_u=a_{xy}(u)L_u\).

The pointwise envelope \(Y_u\le Q_u(N)\) also passes to this definition:
test the finite-volume inequality against nonnegative cylinder
functions and use the uniform local degree moments to pass the
unbounded \(Q_u\) term. A monotone-class argument then gives the
envelope almost surely. Since \(\mu_u\ll\mu_0\),
\[
 \int Y_uY_v\,d\mu_0
 =a_{xy}(u)\int Y_v\,d\mu_u
 \le a_{xy}(u)\int Q_v\,d\mu_u
 \le C a_{xy}(u).
 \tag{AQS26}
\]
The symmetric bound follows as before. This proves the analogue of
(AQS17) for the infinite-volume \(Y\)'s without identifying an
infinite-volume canonical \(X\) from nonlocal tangle connectivity.

For nonnegative weights \(w_u\) satisfying
\(\sum_u w_u a_{xy}(u)=1\), one moreover has the exact finite-volume
identity, and the same identity for these infinite-volume densities,
\[
 \sum_u w_uY_u
 =\frac{d\big(\sum_u w_u a_{xy}(u)\mu_u\big)}{d\mu_0}.
 \tag{AQS27}
\]
Thus the variance of this total-current average is the chi-square
divergence of the indicated mixture from \(\mu_0\). This identifies the
remaining distributional quantity; (AQS23) alone does not make it small.

## 5. What Rao–Blackwellization removes from the variance

For a finite collection of splitting sites, sample, **independently
conditional on the common raw pair**, one augmented tangle realization
\(t^{(u)}\) from each kernel \(\rho^{C_u,0}_{n_1,n_2}\). Set
\[
 Z_u=q(d_u(n_1))\mathbf1_{\mathcal F_u(t^{(u)})}.
\]
Then \(\mathbb E[Z_u\mid n_1,n_2]=X_u\). Conditional independence gives,
for arbitrary real weights,
\[
 \operatorname{Var}\left(\sum_u w_uZ_u\right)
 =\operatorname{Var}\left(\sum_u w_uX_u\right)
   +\sum_u w_u^2
       \mathbb E\!\left[q(d_u(n_1))^2p_u(1-p_u)\right].
 \tag{AQS28}
\]
The same switch used in Proposition 1 bounds the second term by
\[
 B\sum_u w_u^2a_{xy}(u).
 \tag{AQS29}
\]
For example, partition the sites into \(k\) disjoint sets with
\(A_j=\sum_{u\in S_j}a_{xy}(u)>0\), and use
\(w_u=1/(kA_j)\) on \(S_j\). The variance contributed solely by the
separate tangle samples is at most
\[
 \frac{B}{k^2}\sum_{j=1}^k A_j^{-1}.
 \tag{AQS30}
\]
The remaining off-diagonal covariance is entirely in the common raw
pair. This is a quantitative removal of augmentation noise, not a
proof that the raw-current contribution concentrates.

## 6. The four-port law and failure of ordinary source deletion

Let \(\pi_4=\rho^{4,0}\) be the single-site GPPS kernel on four ports of
the first colour and no ports of the second. Its possible even
partitions are the one-block partition and the three pairings.
Exchangeability gives a probability \(t_g\) to the one-block partition
and \((1-t_g)/3\) to each pairing.
Both external half-edge ports and inserted source marks become distinct
sources of the same internal Curie–Weiss current in the GPPS block
construction. Thus this exchangeability applies to both kinds of port.

One-site GPPS switching, with two labels assigned to each current,
gives
\[
 \pi_4(\text{two designated labels are connected})
   =\frac{M_2^2}{M_4}=:c_g.
\]
In terms of the four possibilities, the same probability is
\(t_g+(1-t_g)/3\). Therefore
\[
 c_g=\frac{M_2^2}{M_4},\qquad
 t_g=\frac{3c_g-1}{2},\qquad
 \frac{1-t_g}{3}=\frac{M_4-M_2^2}{2M_4}.
 \tag{AQS31}
\]

Consider two original ports \(L,R\) and two inserted source labels
\(u_1,u_*\). Restricting a \(\pi_4\) partition to \(L,R\), by simply
deleting the new labels, leaves two singleton blocks with probability
\[
 \frac{2(1-t_g)}3=1-c_g>0.
 \tag{AQS32}
\]
The original two-port GPPS kernel pairs \(L,R\) with probability one.
Thus ordinary restriction of a larger marked partition does not
recover the smaller kernel; it can even leave the space of even
partitions. Wiring the two removed labels before deletion would change
this operation, and could repair this particular two-port example.
It is an additional construction, not a consequence of ordinary
restriction or of convergence of the local kernels.

## 7. Exact two-site discrepancy on a path

Take the path with vertices \(x,u,v,y\) in this order, and condition the
raw pair on
\[
 n_1(xu)=n_1(uv)=n_1(vy)=1,\qquad n_2=0.
 \tag{AQS33}
\]
All unaugmented local kernels on the path have two ports and are
deterministic. At a singly augmented splitting site there are exactly
four first-colour ports, and its kernel is \(\pi_4\).

For \(X_u\), the designated mark reaches \(y\) exactly when it is
connected to the right-going port at \(u\). Its probability is \(c_g\).
The same description applies to \(X_v\). Since \(q(2)=M_4/M_2\),
\[
 X_u=X_v=q(2)c_g=M_2,\qquad X_uX_v=M_2^2.
 \tag{AQS34}
\]
These are products of probabilities under the **separate** one-site
augmented kernels, evaluated on the same raw pair.

Now use instead the canonical simultaneous kernel
\(\rho^{A+2\delta_u+2\delta_v,0}_{n_1,n_2}\).
Let \(\mathcal H_{uv}\) be the event that both designated marks
\(u_*,v_*\) connect to the source label at \(y\) in this one six-source
graph. The local four-port kernels at \(u,v\) are independent.

At \(v\), the event requires simultaneously that \(v_*\) connect to the
right-going port and that a connection from the left-going port can
pass through to \(y\). A pairing cannot accomplish both: the first
connection consumes the right-going port, whereas a left-right pair
isolates \(v_*\) with the other new label. Thus the partition at \(v\)
must be the one-block partition, of probability \(t_g\). At \(u\), it
is enough that \(u_*\) connect to its right-going port, of probability
\(c_g\). Consequently
\[
 \rho^{A+2\delta_u+2\delta_v,0}_{n_1,n_2}(\mathcal H_{uv})
       =c_gt_g,
\]
\[
 q(2)^2\,\rho^{A+2\delta_u+2\delta_v,0}_{n_1,n_2}(\mathcal H_{uv})
       =M_4t_g=\frac{3M_2^2-M_4}{2}.
 \tag{AQS35}
\]
Subtracting this from (AQS34) proves the exact positive gap (AQS3).
Strict positivity follows from strict Cauchy–Schwarz for the
nonconstant random variable \(|\varphi|^2\) under \(\rho_g\).

This calculation is independent of \(\beta\), since it concerns the
conditional local kernels. It remains unchanged if arbitrarily many
unaugmented degree-two path vertices are inserted between \(u\) and
\(v\). Hence there is no kernel-level error estimate for this
identification that vanishes merely with \(|u-v|\).

The failure is not confined to a pointwise identity that might always
cancel after averaging. On the fixed four-vertex path, as
\(\beta\downarrow0\), the normalized law
\(\mathsf P^{xy}\otimes\mathsf P^0\) concentrates on (AQS33): it is the
unique minimal-degree term in its positive current expansion. The
uniform moment bounds above give uniform integrability of both
quantities in (AQS34)–(AQS35). Their averaged discrepancy therefore
tends to \((M_4-M_2^2)/2\), so the corresponding averaged equality is
also false for all sufficiently small positive \(\beta\).

That last statement concerns this finite-graph family, not a lower
bound on the critical three-dimensional covariance. At criticality
the same conditional calculation still rules out the proposed
universal kernel identification. It does not rule out annular
concentration by another mechanism.

## 8. What is now paid, and what remains

The proposed Rao–Blackwellization pays the common-space problem without
requiring projective consistency of tangles. Switching with a
total-degree envelope pays the unbounded insertion weights and yields
the uniform correlation ratio (AQS2), the global degree bounds
(AQS15), and the overlap bound (AQS17). The further total-current
disintegration supplies the actual infinite-volume source-splitting
density (AQS25). The separate tangle samples contribute only the
explicit diagonal variance in (AQS29).

The canonical simultaneous augmentation does not represent the
off-diagonal product: (AQS34) and (AQS35) distinguish the two quantities
and compute their discrepancy exactly. Ordinary source deletion also
fails by (AQS32). Neither calculation proves that a different
augmentation, a weighted source-erasure operation, or a direct
raw-current estimate is impossible.

What is still missing is a spatial estimate on the actual products
\(\mathbb E X_uX_v\), or on the total-current density products
\(\int Y_uY_v\,d\mu_0\), strong enough to control an annular average
relative to its mean. The moment bounds here contain no such spatial
decay. Therefore the actual quartic local-IIC uniqueness and
separated-end projection claims from QCP32 remain open.
