# Original-core strong modes: information, decoding and finite certificates

Date: 2026-10-28 (America/Los_Angeles). Sixth exploration batch, frozen main
d544628bd040d602f735c20fbd9ace3ccf9d4d3a. The complete local
ENTRY.md was reread. Other units are read-only. These are forward
author derivations, with no independent audit, numerical scan or
literature-priority claim.

**Seventh-batch continuation.**
[original-covariance-compression.md](original-covariance-compression.md)
constructs codes for an explicitly permutation-averaged version of
the original Hessian. It also gives a hard-spin comparison family
satisfying the current covariance envelopes and averaged neutral
source bound, but requiring surface-order information to retain its
microscopic spike. The family changes the core interactions and is
not an original-cubic counterexample. The actual unsymmetrized
operator decoder required below remains unconstructed.

## 1. Result and the unpaid original-law premise

This note returns to the unchanged original critical Ising law.
It does not enlarge the core-law class as in CT. It proves a
rank-sensitive information bound for selecting conditional response
subspaces, and a gap-free implication from a boundary matrix decoder
to the actual strong spectrum.

The principal encoder implication is as follows. In a deterministic
high-frequency source space contained in the complement of level J,
let a record code T decode the original conditional covariance with
mean operator error at most e. Then the expected sum of its largest
k eigenvalues is at most

\[
 2ke+4c_\beta2^{-J}
       \left[I(T;S)+\frac{k\log2}{2}\right].
\]

Here S is the actual adjacent exterior-spin record and
\(c_\beta=5\beta_c/4\). The covariance, information and error are
all evaluated under the same original law. There is no eigengap
assumption. A four-common-record-replica polynomial certifies a
sufficient squared decoder error; see OM22--OM23.

At a fixed microscopic tile size, \(2^J\) is proportional to the cube
side n. A persistent k-dimensional strong subspace therefore requires
order kn information to track at fixed small distortion. Conversely,
a suitable decoder with polylogarithmic information and vanishing
full-band operator error would eliminate the strong spectrum of that
microscopic band.

**Such an inexpensive decoder of the actual full high-band Hessian
has not been constructed.** Existing smooth-source and scalar
Gaussian-emission codes do not supply its premise. A uniform
log-Laplace approximation cannot simply be differentiated into that
premise; both the derivative certificate and the source-norm
conversion must be paid.

There are two further conclusions. First, the local form of the
inherited BA cubic-trace calculation gives a deterministic
surface-order spread of every actual strong mode, at every ordinary
exterior record. Second, a paid information budget for the actual
strong projector gives averaged source regularity below order
one-half, including a logarithmically weakened endpoint. It does
not give the SP norm with \(s>1/2\). These separate what is already
controlled from the remaining orientation-information problem.

## 2. Original-law setting and inherited inputs

Let \(n=2^N\), \(I_n=\{1,\ldots,n\}^3\), and let \(\mu\) be the
specified original zero-field critical state. Use the six face
coordinates of BM/CH/SP, with bounded edge/corner repetitions:

\[
 B_u=\beta_c\sigma_{x(u)},\qquad
 Z=n^{-1/2}B,\qquad d_n=6n^2,\qquad
 C_S=\operatorname{Cov}_\mu(Z\mid S).
 \tag{OM1}
\]

The finite adjacent exterior record S has \(6n^2\) binary spins.
The cube kernel conditional on the complete exterior G depends
only on S, so \(C_G=C_S\). In particular all selection below is
selection from the actual original record. Natural logarithms and
information in nats are used throughout.

The original pair-kernel bounds RI27--RI28 and BA5--BA10 give
constants independent of n and S such that

\[
 \begin{split}
 &0\preceq C_S\preceq C_0 I,\qquad
   0\le(C_S)_{uv}\le\frac{K_0}{n(1+|u-v|)},\\
 &\operatorname{tr}C_S^3\le B_3,\qquad
   \operatorname{rank}\mathbf1_{[\tau,\infty)}(C_S)
                      \le B_3\tau^{-3}.
 \end{split}
 \tag{OM2}
\]

These are ordinary-pair estimates, valid at every real linear
background. No signed Loewner domination by a zero-field kernel is
used. The entrywise input includes positivity; the scalar and cubic
bounds are its geometric consequences.

Fix the BM polynomial degree p and write \(P_J\) for its nested
dyadic source projections, \(Q_J=I-P_J\), and
\(R_j=P_{j+1}-P_j\). The decisive probabilistic input is BM10:
for every deterministic \(a\in\operatorname{ran}Q_J\),

\[
 E_\mu e^{a\cdot Z}\le
     \exp\!\left(\frac{v_J\|a\|_2^2}{2}\right),
 \qquad v_J=c_\beta2^{-J},\quad
 c_\beta=\frac{5\beta_c}{4},\quad 0\le J<N.
 \tag{OM3}
\]

Indeed a source in this complement has zero sum on each face tile
of side \(L=n2^{-J}\). BM's disjoint outward flows give their joint
quadratic Laplace bound. OM3 is an original unconditioned-law
estimate, not an MGF inequality on each fixed exterior fiber.
It is stronger in this signed source space than the absolute-source
Schur bound. Its scope is kept distinct from OM2.

## 3. A local form of the existing BA mode-count bound

This preliminary consequence is credited to BA's existing argument;
it is not a new comparison mechanism. BA7 bounds the convolution of
the two-dimensional inverse-distance kernel by
\(\log(2+n/(1+|u-v|))\). Therefore its fixed-u cubic sum, before
the final sum over u in BA8, gives

\[
 \begin{split}
 (C_S^3)_{uu}
 &\le \frac{K}{n^3}
       \sum_v\frac{1}{1+|u-v|}
          \log\!\left(2+\frac{n}{1+|u-v|}\right)
 \le \frac{K_3}{n^2}.
 \end{split}
 \tag{OM4}
\]

The last sum is \(O(n)\): a dyadic shell of radius \(n2^{-a}\)
contributes at most \(Kn2^{-a}(a+1)\). The bounded union of faces
and their bounded multiplicity have the same geometric constants.
Only the inherited entrywise nonnegative bound was multiplied.

Let \(E_\tau(S)=\mathbf1_{[\tau,\infty)}(C_S)\). Spectral calculus
gives \(E_\tau\preceq\tau^{-3}C_S^3\), so

\[
 \boxed{
 (E_\tau)_{uu}\le\frac{K_3}{\tau^3n^2},\qquad
 \|f\|_\infty\le\frac{\sqrt{K_3}}{\tau^{3/2}n}
 \quad\text{for every unit }f\in\operatorname{ran}E_\tau .
 }
 \tag{OM5}
\]

Consequently every physical-coordinate set A, even one chosen after
seeing S, satisfies

\[
 \operatorname{tr}(\mathbf1_AE_\tau)
       \le\frac{K_3|A|}{\tau^3n^2},\qquad
 \|\mathbf1_Af\|_2^2
       \le\frac{K_3|A|}{\tau^3n^2}.
 \tag{OM6}
\]

This already requires surface-order support for a fixed fraction of
a strong mode. A weaker probabilistic statement about small spatial
windows would not improve this benchmark.

OM5 does not impose regularity of the orientation across neighboring
coordinates. For a unit frame vector supported on an L-square,
its strong-space leverage is at most
\(K\tau^{-3}L^2/n^2\), by its \(L^1\) norm and the positive
semidefinite entry bound for \(E_\tau\). There are order
\((n/L)^2\) such coordinates in a nondegenerate fixed-width detail
band. Summing these estimates therefore gives no decaying
high-frequency mass. This is the separate role of information below.

## 4. Joint projector Laplace bounds and actual record selection

Let A be a deterministic orthogonal projector with range in
\(\operatorname{ran}Q_J\), and write \(r=\operatorname{rank}A\).
Gaussian integration of OM3 gives

\[
 E_\mu\exp\!\left(\frac{\|AZ\|_2^2}{4v_J}\right)
       \le 2^{r/2}.
 \tag{OM7}
\]

To see this directly, integrate the source \(g/\sqrt{2v_J}\)
over a standard Gaussian g in the range of A. OM3 bounds its
expectation by \(E_g e^{\|g\|^2/4}=2^{r/2}\).
No independence of the spin coordinates is asserted.

Because
\(\operatorname{tr}(AC_S)\le E_\mu[\|AZ\|^2\mid S]\),
conditional Jensen then gives the matrix-response version

\[
 E_\mu\exp\!\left(\frac{\operatorname{tr}(AC_S)}{4v_J}\right)
       \le 2^{r/2}.
 \tag{OM8}
\]

Now allow A to be selected by an arbitrary probability kernel
depending only on S, with rank allowed to vary. If its marginal
law is \(\pi\), the joint law of the spins and A has relative
entropy \(I(A;S)\) with respect to \(\mu\otimes\pi\).
Under that product reference, integrate OM7 for each A and subtract
\((\log2/2)\operatorname{rank}A\) in the exponent. Entropy variation
proves

\[
 \boxed{
 E\,\operatorname{tr}(A C_S)
 \le E\|AZ\|_2^2
 \le4v_J\left[I(A;S)+
                    \frac{\log2}{2}E\,\operatorname{rank}A\right].
 }
 \tag{OM9}
\]

All expectations here use the actual joint selection experiment.
Given S and A, the interior law is still the original cube kernel.
That fact identifies its conditional covariance in the first term.

This is the rank-sensitive extension of the scalar selector
calculation ES24a--ES24b. It charges information once for the whole
subspace, rather than charging it separately for each selected
direction. The joint Gaussian integral OM7 is the additional step.
No new scalar entropy-transfer theorem is claimed.

For a deterministic dictionary \(A_t\), with prior weights
\(\pi_t>0\), \(\sum_t\pi_t=1\), OM8 also gives, outside an event of
probability at most \(\delta\), simultaneously for every t,

\[
 \operatorname{tr}(A_tC_S)
 \le4v_J\left[
       \frac{\operatorname{rank}A_t}{2}\log2+
       \log\frac1{\pi_t}+\log\frac1\delta\right].
 \tag{OM10}
\]

Thus nonuniform description lengths and adaptive choice from the
dictionary are already paid. These formulas concern the actual
conditional response; they do not replace the record law.

## 5. A gap-free covariance decoder controls the strong spectrum

Let \(\mathcal E\subseteq\operatorname{ran}Q_J\) be any fixed
d-dimensional space, with projector \(\Pi_{\mathcal E}\), and set
\[
 C_{\mathcal E,S}=\Pi_{\mathcal E}C_S\Pi_{\mathcal E}
                       \big|_{\mathcal E}.
\]
First there is a useful full-band benchmark. Applying OM8 to
\(\Pi_{\mathcal E}\) gives

\[
 \Pr_\mu\{\lambda_k(C_{\mathcal E,S})\ge\tau\}
 \le\min\left\{1,\,
       \exp\!\left(\frac{d\log2}{2}
                    -\frac{k\tau}{4v_J}\right)\right\},
 \qquad 1\le k\le d .
 \tag{OM11}
\]

The expected trace is at most \(dv_J\), directly by differentiating
OM3 in a fixed orthonormal basis. Thus an unrestricted deterministic
band of dimension much smaller than \(k2^J\) has a useful k-mode
exclusion bound. This dimension condition is explicit; it is not
satisfied by an entire fine two-dimensional detail band.

Let T be any actual record code and let \(\widehat C_T\) be its
decoded symmetric d by d matrix. Define
\[
 e_S=\|C_{\mathcal E,S}-\widehat C_T\|_{\rm op},
 \qquad
 F_k(C)=\sum_{i=1}^k\lambda_i(C).
\]
Choose \(A_T\) to be the top-k spectral projector of the decoded
matrix, with a deterministic tie convention. The variational
principle gives, pointwise,
\[
 F_k(C_{\mathcal E,S})
          \le \operatorname{tr}(A_TC_S)+2k e_S.
\]
Indeed each of the two rank-k trace errors between the true and
decoded matrix is at most \(ke_S\). Applying OM9 and data
processing \(I(A_T;S)\le I(T;S)\) yields

\[
 \boxed{
 E F_k(C_{\mathcal E,S})
 \le 2kE e_S+
      4c_\beta2^{-J}
          \left[I(T;S)+\frac{k\log2}{2}\right].
 }
 \tag{OM12}
\]

There is no spectral gap or eigenvector-continuity hypothesis.
This also applies to a randomized code seeing only S. For a
deterministic finite code, its information is \(H(T)\), which can
be smaller than \(\log|\mathcal T|\).

If T has at most M labels and \(e_S\le e\) for every record, then
the same pointwise variational inequality and OM8 give

\[
 \boxed{
 \Pr_\mu\{\lambda_k(C_{\mathcal E,S})\ge\tau\}
 \le\min\left\{1,\,
       M2^{k/2}
       \exp\!\left[-\frac{k(\tau-2e)2^J}{4c_\beta}\right]\right\},
 \qquad \tau>2e.
 }
 \tag{OM13}
\]

A certified exceptional set for the operator error adds its
probability to this upper bound. A mean-error certificate is
already covered by OM12 without declaring such a set.

### Source norm and band size are part of the premise

For \(\mathcal E=V_K\ominus V_J\), a quadratic Hessian error bounded
by \(\eta\|a\|_{p,s}^2\) on the BM source space gives only

\[
 e_S\le 2^{2sK}\eta
 \tag{OM14}
\]

as a safe Euclidean operator bound on this band. A decoded
log-Laplace function must first have the required Hessian error
justified, for example by CH's centered second-moment construction
on its represented coordinates. OM14 cannot be omitted, and
uniform error in a function alone is not that derivative estimate.

The full band has dimension at most
\(6r_p(4^K-4^J)\), \(r_p=(p+1)(p+2)/2\), by summing the BM detail
counts. For a fixed-width nondegenerate band it is of order
\(4^J\), not \(2^J\). Thus OM11 does not automatically exclude its
strong spectrum as J grows. When the tile side L is fixed and
large enough for nondegenerate polynomial evaluations, \(2^J=n/L\)
and the full band dimension is of surface order \(n^2\).

The useful decoder criterion at that scale is
\[
 E e_S\longrightarrow0,\qquad I(T;S)=o(n/L).
\]
It would imply \(E\lambda_1(C_{\mathcal E,S})\to0\) by OM12.
The cheap scalar and smooth-source codes in the repository have
not been shown to satisfy this full-band criterion.

## 6. Orientation rate and a finite Grassmann benchmark

There is a complementary lower bound on information needed to track
an actual strong subspace. Let \(\mathcal A\) be a record event of
probability a. On \(\mathcal A\), choose an actual rank-k projector
P in \(\mathcal E\) for which
\(C_{\mathcal E,S}\succeq\tau P\); off the event set \(P=0\).
Let the code include the event flag and decode a rank-k projector
\(\widehat P_T\) on the event and zero off it. Suppose
\[
 E[\|P-\widehat P_T\|_F^2\mid\mathcal A]\le \rho^2 k.
\]
By OM2, trace duality and Cauchy--Schwarz,
\[
 E\,\operatorname{tr}(\widehat P_TC_S)
 \ge ak\tau-C_0\sqrt{2ak}\,
             \{E\|P-\widehat P_T\|_F^2\}^{1/2}
 \ge ak(\tau-\sqrt2 C_0\rho).
\]
Consequently OM9 proves

\[
 \boxed{
 I(T;S)\ge
 ak\left[
       \frac{(\tau-\sqrt2 C_0\rho)2^J}{4c_\beta}
                         -\frac{\log2}{2}\right].
 }
 \tag{OM15}
\]

The event flag's information is included. No conditional entropy
of a changed interior law appears here.

For fixed small distortion
\(\rho\le\tau/(2\sqrt2 C_0)\), and microscopic L, OM15 becomes

\[
 I(T;S)\ge
 ak\left[\frac{\tau n}{8c_\beta L}
                         -\frac{\log2}{2}\right].
 \tag{OM16}
\]

Persistent high-band strong directions therefore require order
\(kn/L\) information to track at that precision. In contrast, the
raw adjacent record has the general bound
\(H(S)\le6n^2\log2\). The latter is much too large to exclude such
orientations. An original-law orientation-code bound is an
additional Ising statement, not a consequence of the finite record.

For calibration, the Grassmann family of rank-k projectors in a
d-dimensional real space has a finite relative Frobenius net with

\[
 \|P-\widehat P\|_F\le\rho\sqrt k,\qquad
 M\le(4/\rho)^{dk},\qquad 0<\rho\le1.
 \tag{OM17}
\]

Here an elementary covering suffices: take a \(\rho/\sqrt2\)-net
of the unit sphere, approximate each vector of an orthonormal
k-frame, and take the span of the approximating vectors, extended
canonically to rank k. Its distance satisfies
\(\|P-\widehat P\|_F^2
 =2\sum_i\operatorname{dist}(u_i,\operatorname{ran}\widehat P)^2
 \le\rho^2k\). The sphere packing bound gives OM17.
No efficient search of this net is claimed.

Thus a generic orientation code costs order dk at fixed precision,
whereas OM15 requires order \(k2^J\) for a persistent strong band.
For a full detail band \(d\asymp4^J\), the generic code is not cheap
enough. The full-band trace bound OM11 is preferable for an
unstructured band; OM12--OM16 become useful when a genuinely smaller
record code is available.

For predetermined candidate dictionaries there is also an explicit
all-scale consequence. At fixed microscopic L, fixed k and
\(\tau>2e\), any dictionaries with \(\log M_n=o(n/L)\) have
exponentially small OM13 bounds. Along dyadic n these probabilities
are summable, so those decoded candidate subspaces cannot repeatedly
certify k strong high-band modes. No independence between scales
is required. This is a dictionary/decoder statement, not an
exclusion of all record-selected directions.

## 7. Information gives regularity below one-half

Let P be any record-selected orthogonal projector satisfying
\(C_S\succeq\tau P\), for example the full strong projector
\(E_\tau(S)\). Put
\[
 \bar r=E\,\operatorname{rank}P,\qquad
 b=I(P;S),\qquad h=b+\tfrac12(\log2)\bar r.
\]
The canonical full strong projector depends only on finite S, so
its information is finite; the general area bound is not a useful
uniform budget.

For each J, let \(A_J\) project onto
\(\operatorname{ran}(Q_JP)\). It lies in \(\operatorname{ran}Q_J\),
has rank at most that of P, and is a deterministic function of P.
Compressing \(C_S\succeq\tau P\) and then tracing on this image gives
\[
 \operatorname{tr}(A_JC_S)
 \ge\tau\operatorname{tr}(A_JQ_JPQ_J)
 =\tau\operatorname{tr}(Q_JP).
\]
OM9 and data processing therefore prove

\[
 \boxed{
 E\,\operatorname{tr}(Q_JP)
 \le\frac{4c_\beta}{\tau}2^{-J}
       \left[I(A_J;S)+\frac{\log2}{2}
                         E\,\operatorname{rank}A_J\right]
 \le\frac{4c_\beta h}{\tau}2^{-J}.
 }
 \tag{OM18}
\]

This is a bound on the actual strong subspace, not on a probe fixed
before observing S. BA already supplies \(\bar r\le B_3\tau^{-3}\);
the unpaid quantity is its orientation information b.

Extend the SP weight definition algebraically to any \(s>0\):
\[
 W_s^2=P_0+\sum_{j=0}^{N-1}2^{\lceil2sj\rceil}R_j.
\]
Since \(R_j\preceq Q_j\), OM18 gives

\[
 \boxed{
 E\,\operatorname{tr}(W_s^2P)
 \le\bar r+\frac{8c_\beta h}{\tau}
                 \sum_{j=0}^{N-1}2^{(2s-1)j}.
 }
 \tag{OM19}
\]

It also bounds \(E\|W_sP\|_{\rm op}^2\). Explicitly the geometric
factor is at most
\[
 \begin{cases}
 (1-2^{2s-1})^{-1},&0<s<1/2,\\
 N,&s=1/2,\\
 (n^{2s-1}-1)/(2^{2s-1}-1),&s>1/2.
 \end{cases}
\]
Thus a scale-independent orientation-information budget gives a
uniform averaged strong source norm below one-half. For the desired
\(s>1/2\), this argument gives a growing bound, not uniform
regularity. It does not prove that the true norm diverges.

A logarithmically weakened endpoint is available. For \(q>1\), set
\[
 \widetilde W_q^2
   =I+\sum_{j=0}^{N-1}\frac{2^j}{(j+1)^q}R_j.
\]
Then
\[
 E\,\operatorname{tr}(\widetilde W_q^2P)
 \le\bar r+\frac{4c_\beta h}{\tau}
                         \left(1+\frac1{q-1}\right).
 \tag{OM20}
\]

No identification of these dyadic weights with an ordinary Sobolev
space outside the frame's stated range is made. The threshold is
the explicit competition between OM3's \(2^{-J}\) variance proxy
and the desired squared source weight \(2^{2sJ}\).

### Approximate orientation codes have a distortion cost

Suppose instead that T decodes any orthogonal projector
\(\widehat P_T\), and let
\(\delta=E\|P-\widehat P_T\|_F^2\). Use the image projector of
\(Q_J\widehat P_T\). Since its orthogonal complement annihilates
\(Q_J\widehat P_T\),
\[
 \|Q_JP\|_F^2
 \le2\|A_JP\|_F^2+2\|P-\widehat P_T\|_F^2.
\]
Strongness bounds the first term by
\(2\tau^{-1}\operatorname{tr}(A_JC_S)\). Hence

\[
 E\,\operatorname{tr}(Q_JP)
 \le\frac{8c_\beta}{\tau}2^{-J}
     \left[I(T;S)+\frac{\log2}{2}
                       E\,\operatorname{rank}\widehat P_T\right]
     +2\delta .
 \tag{OM21}
\]

The additive floor cannot be omitted. Summing it against the
positive source weights costs order \(\delta n^{2s}\).
Alternatively scale-dependent codes must pay their corresponding
weighted distortion series. A fixed Euclidean accuracy does not
give a growing-mode source-norm certificate.

## 8. A four-replica decoder-residual target for finite bootstrap

Fix the finite matrix decoder \(\widehat C_{T(S)}\) in Section 5.
Under the original common-record law
\[
 \eta(dS)K_S^{\otimes4}
\]
let
\(D_{12}=\Pi_{\mathcal E}(Z^{(1)}-Z^{(2)})\) and
\(D_{34}=\Pi_{\mathcal E}(Z^{(3)}-Z^{(4)})\).
The differences are centered and independent only conditional on S,
each with covariance \(2C_{\mathcal E,S}\). Direct multiplication
gives the exact identity

\[
 \boxed{
 E\|C_{\mathcal E,S}-\widehat C_{T(S)}\|_F^2
 =
 E\left[
   \frac14(D_{12}^{\mathsf T}D_{34})^2
   -D_{12}^{\mathsf T}\widehat C_{T(S)}D_{12}
   +\operatorname{tr}\widehat C_{T(S)}^2
   \right].
 }
 \tag{OM22}
\]

The cross term is correct because its conditional expectation is
\(2\operatorname{tr}(\widehat C_T C_{\mathcal E,S})\).
The first term has conditional expectation
\(\operatorname{tr}C_{\mathcal E,S}^2\). Positivity belongs to the
conditional expectation of the complete expression; its pointwise
polynomial need not be nonnegative.

A valid upper certificate of OM22 by \(e^2\) implies
\(E e_S\le e\). For a decoder of at most M labels, OM12 therefore
gives the concrete finite spectral certificate

\[
 \boxed{
 E F_k(C_{\mathcal E,S})
 \le2ke+4c_\beta2^{-J}
                  \left[\log M+\frac{k\log2}{2}\right].
 }
 \tag{OM23}
\]

All original core DLR constraints must be retained. The conditional
four-copy construction and the physical record marginal are the
ones in SP16--SP20; ordinary independent full-state replicas do not
represent OM22. A known finite code table is a finite function of
the adjacent spins and can be expanded in their spin monomials.
For rational source projections and rational decoded matrices, the
resulting coefficients are finite algebraic data, with the existing
coupling-parameter enclosure handled as in the LP framework.

This is a certificate target, not a completed all-size bound.
A physical-copy marginal and the auxiliary mixed interior DLR
equations are needed for the original record average. Finite-collar
replacement retains its moment and coefficient-sum costs. A
relaxation that keeps only shell DLR admits CT's altered core laws
and is not sufficient. No inexpensive decoder table, uniform
decoder-residual estimate, or growing-dimension collar cost is
silently supplied by OM22.

## 9. What the original-law gap now asks for

The known ordinary-pair kernel already gives bounded strong rank
and the pointwise spread OM5. The original neutral-flow estimate
controls fixed sources jointly and yields the rank-sensitive
selection budget. The missing issue is spatial orientation under
the actual core law.

A concrete sufficient next input is a family of actual high-band
matrix decoders with mean operator error tending to zero and
information \(o(2^J)\); OM12 would then remove that strong band.
OM22 offers a finite common-record way to certify a sufficient
error. A different sufficient input is a direct weighted spectral
certificate of the type SP34. Neither has been proved here.

The information result does not erase the distinction between a
complete high-band covariance code and an observable-source code.
At a microscopic band the generic projector family has
surface-order coding complexity, whereas exclusion needs a budget
smaller than order n. It also does not make sub-half-order
regularity into the \(s>1/2\) source norm required in SP/SH.
Even a bounded information budget in OM19 leaves that stronger
weighted summation unpaid.

## 10. Provenance and the current-source boundary

The adopted inputs and the new deductions are separated as follows.

* Session 2, balaban-retained-action.md, BA5--BA10, and
  retained-interaction-response.md, RI27--RI28, supply OM2 and
  the geometric calculation used in OM4. OM5--OM6 are its local
  spectral consequence, explicitly credited here.
* Session 2, balaban-boundary-mode.md, BM5--BM10 and BM13--BM19,
  supplies the original joint neutral-source Laplace estimate and
  the deterministic polynomial source frame. Its BM37--BM38
  supplies the ordinary-pair scalar Hessian scope.
* [entropy-controlled-boundary-stencils.md](entropy-controlled-boundary-stencils.md),
  ES16--ES24c, supplies the scalar entropy/selector method.
  OM7--OM10 keep its original-law scope and add the full-rank
  quadratic integration. The rank information, decoder,
  rate-distortion and actual-projector consequences are derived
  above rather than identified with the earlier scalar statement.
* [response-code-hessian.md](response-code-hessian.md) supplies
  the represented-coordinate Hessian decoder mechanisms and its
  source-space warning.
  [response-spectral-certificates.md](response-spectral-certificates.md),
  SP8--SP20, supplies the weighted source notation and correct
  common-record replica framework.
  [response-spectral-shell.md](response-spectral-shell.md),
  SH18, still transfers the source question to true nonlinear
  core predictors with a paid error.
  [response-core-tilt-obstruction.md](response-core-tilt-obstruction.md)
  explains why unrestricted changes of that core law cannot
  supply the missing original-law estimate.

The following relevant new sources were read at the frozen main
specified in the header, without retesting their proofs:

* Session 5,
  [source-adapted-action-localization.md](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/source-adapted-action-localization.md),
  blob ecd8f9e3440aa905e540358c2aeee8373b94b8bc, Section 11,
  improves complete finite-probe source comparison by a paid,
  finite-window source-dependent modification of the approximating
  action. Growing probe families retain their dimension and source
  budgets. It does not decode the original unsmoothed high-band
  conditional Hessian.
* Session 5,
  [whole-field-source-barriers.md](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/whole-field-source-barriers.md),
  blob 5f3b196e7102f559254369a94115b07d4ca2c992, HB25--HB28,
  supplies a whole Hilbert-source-ball comparison using an actual
  exponential-square field budget and an added finite-window radial
  potential. Its complete law/source metric is stronger than a
  fixed finite-probe claim, but its output source surrogate,
  modified action and negative field norm are distinct from the
  conditional strong-direction source norm in OM18--OM21.
* Session 8,
  [block-projection-closure.md](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-projection-closure.md),
  blob 94b6443c8263b1722849eb6f316647bd41be2441, PC29--PC34
  and its concurrent scalar-frontier paragraph, distinguishes
  actual averaged response, all-boundary predictor defects and
  the separate spatial null class. Its Poisson obstruction and
  improved contact-scale budget do not supply orientation
  information for a growing conditional matrix.
* Session 8,
  [uniform-resolvent-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-resolvent-projection.md),
  blob b56f60188af1d20bfb660494d694ba286fc06606, UP21--UP33,
  makes odd projection uniform on a compact critical resolvent
  parameter interval including the original NN endpoint. Its
  observable family is precompact in summed oscillations, with
  the supremum outside the moment norm; it explicitly retains
  the separate entropy requirement for a random supremum.
  It compares observables within each actual reference model,
  not arbitrary record-dependent orientations of the cube Hessian.

All new claims in this note are the finite analytic deductions
displayed above or explicitly conditional certificate implications.
No numerical certificate or all-size orientation encoder is claimed.
The original non-Gaussian conformal scaling-limit problem remains open.

### Bounded publication-time source synchronization

At main 9d328408537c028a3687382f527a8eb20de97dbd, the latest
session-2 status and directly relevant BNK/BRP scope sections were
read. The BPG/BNK module now controls all insertion shapes and the
complete nonlinear hidden spin kernel on the original retained-good
chart, under its explicit activity condition
\(t=Z_*Qe^{2\epsilon_n}\) and spatial column bound. This removes
the earlier maximum-core-size restriction at that fixed scale.
[balaban-nonlinear-kernel.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-nonlinear-kernel.md),
BNK1--BNK3 and Section 9, conditions on the retained interiors and
integrates the separator, keeping the same exact strong retained
law. Its canonical nonlinear kernel and local complete outputs do
not supply a low-information code of the oppositely conditioned
cube-interior covariance in OM1. The status also records BAG's
separate, rarity-free amplitude range of order \(n^{-1}\); that
scope is not silently extended to the order-one chart module.

[balaban-resampling-path.md](https://github.com/TheorySwampland/ising-model-cache/blob/9d328408537c028a3687382f527a8eb20de97dbd/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-resampling-path.md),
BRP6--BRP8 and Section 10, does establish legitimate complete
multistep local-reference control: exact stationary heat baths pay
additive forward path entropy, and a separately paid higher moment
controls reverse path entropy for the stated schedules. It is no
longer appropriate to describe this frontier as only one-step
control. Its true initialization and any exact interscale decoders
remain present. These trajectory results do not themselves bound
the high-band orientation code or the OM22 decoder residual. The
unpaid premise of OM12 and OM23 is therefore unchanged. This is
a scope update only; no new exploration or retesting was performed.
