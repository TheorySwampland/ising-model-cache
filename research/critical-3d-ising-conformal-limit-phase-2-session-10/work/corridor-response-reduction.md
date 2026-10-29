# Contracting source-free corridors before paying a collective return

Date: 2026-10-29 (America/Los_Angeles). Research baseline:
`main@5a8bc8259e5afcd988be58adbaf1f8c40a8467b2`.
The repository guide, complete unit ENTRY and the three input documents
were read. This is a new author derivation using the coefficient and
pairing theorems already adopted in
[collective-response-certificate.md](collective-response-certificate.md)
(RC12--RC19). No independent review of those inherited results is
claimed, and no unchanged computation is rerun.

## 1. Outcome and its limit

The earlier return certificate RC26 pays the Gaussian variance of the
whole physical cut. That quantity includes the two local cut-bond
self-contractions of every possible excursion, even when propagation
between its two endpoints is very weak. This note removes that cost
for a selected family of disjoint source-free corridors by integrating
their interiors exactly first.

The reduced model retains the entire actual free complement and its
unchanged source. Each corridor becomes a nonnegative pair coupling
between its two complement endpoints. A Gaussian comparison for an
*internal quadratic interaction* then gives a determinant certificate
and the simpler bound

\[
 \boxed{\quad I_C\geq
 \frac{\sum_p\lambda_p\ell^D_{u_pv_p}(X_D)}
 {16\max\{1,P+H\}},\qquad
 P=\frac12\operatorname{tr}T,\quad
 H=\|T\|_{\rm HS},\quad
 T=G_D^{1/2}L G_D^{1/2}.\quad}
 \tag{CP1}
\]

Here \(L\) is the symmetric matrix of the induced pair couplings,
and \(I_C\) is the same pure fourth-response loss as RC2. The
determinant is \(\det(I-sT)\), rather than the bipartite cut
determinant \(\det(I-s^2TT^*)\) in RC19. Negative eigenvalues of
the present symmetric matrix are retained; no false positivity of
\(L\) or \(T\) is assumed.

A finite comparison family shows a factor proportional to the number
of weak corridors over RC26's uncontracted relay. This is a gain for
the certificate, not a lower bound on how often the needed corridor
geometry occurs under the original component law. The original-law
expectation bound of order \(B_R^{3/2}\) still applies. A growing-scale
Binder floor and the conformal-limit proposition remain open.

## 2. The physical lower comparison and exact contraction

Work on a finite free zero-field pair-ferromagnetic graph \(H\).
Fix a realized vertex set \(C\), put \(D=H\setminus C\), and let
\(X_D=\sum_{x\in D}w_x\sigma_x\), \(w_x\geq0\). The coefficients
are fixed. Define

\[
 \mathscr D_G(Y)=-\kappa_{4,G}(Y),\qquad
 I_C=\mathscr D_H(X_D)-\mathscr D_D(X_D).
 \tag{CP2}
\]

In the application, \(C\) is the complete component sampled from
the original sourced-plus-vacuum current law in RC1. The statements
in this section hold separately for every realized \(C\); its law
is not changed.
"Source-free" refers throughout to the restricted source \(X_D\).
The sampled component can contain original source marks; their
coefficients have already been removed in the definition of \(I_C\).

Choose finitely many self-avoiding paths \(p\) in the physical graph
such that:

1. The endpoints \(u_p\ne v_p\) lie in \(D\).
2. All other vertices of \(p\) lie in \(C\); in particular a path
   has at least two bonds.
3. The interiors of different paths are vertex-disjoint. Endpoints
   in \(D\) may be shared, and different paths may have the same
   unordered endpoint pair.

Retain every original bond of the induced graph \(D\), retain the
chosen path bonds at their original couplings, and delete all other
bonds touching \(C\). Unused vertices of \(C\) become isolated.
This is a lower pair-ferromagnetic graph, denoted \(H_{\mathcal P}\).
Zero-field fourth-Ursell monotonicity gives

\[
 I_C\geq
 \mathscr D_{H_{\mathcal P}}(X_D)-\mathscr D_D(X_D).
 \tag{CP3}
\]

No source is removed at this comparison step: both sides use the
already restricted source \(X_D\). Deleting the extra bonds is
essential for the factorization below; the original sampled
component need not itself be a union of disjoint paths.

For one chosen path put

\[
 r_p=\prod_{e\in p}\tanh J_e,\qquad
 \lambda_p=\operatorname{arctanh}r_p.
 \tag{CP4}
\]

Summing its internal spins with its endpoint spins fixed gives a
positive spin-independent constant times
\(1+r_p\sigma_{u_p}\sigma_{v_p}\), equivalently a constant times
\(\exp(\lambda_p\sigma_{u_p}\sigma_{v_p})\). This follows by
expanding each factor
\(e^{J_e\sigma_x\sigma_y}=\cosh J_e(1+\tanh J_e\sigma_x\sigma_y)\):
the only terms with even internal degrees are the empty path and
the full path. Interior disjointness lets these factors multiply.
All spin-independent constants cancel from normalized source
moments.

Define the symmetric matrix

\[
 L_{uv}=\sum_{p:\{u_p,v_p\}=\{u,v\}}\lambda_p
 \quad(u\ne v),\qquad L_{uu}=0,
 \qquad
 Y=\frac12\sigma^{\mathsf T}L\sigma
   =\sum_p\lambda_p\sigma_{u_p}\sigma_{v_p}.
 \tag{CP5}
\]

The source law in \(H_{\mathcal P}\) is exactly the law on the full
original graph \(D\), with these additional pair couplings. If an
endpoint pair already has a bond in \(D\), its coupling is increased
by \(L_{uv}\). Parallel corridor contributions are summed. Thus

\[
 I_C\geq\mathscr D_{D+L}(X_D)-\mathscr D_D(X_D).
 \tag{CP6}
\]

The virtual long bonds only describe exact integration in a physical
lower graph. This is not a claim that the original model contains
those bonds, or that arbitrary many-terminal integration preserves
a pair-Ising representation.

More generally a finite source-free subgraph with exactly two
terminals can replace a path when its effective coupling is paid.
Spin-flip symmetry makes its terminal weight a constant times
\(1+r\sigma_u\sigma_v\), and ferromagnetism gives \(r\geq0\).
Different such interiors must still be disjoint. Paths supply CP4
without an additional finite partition calculation.

## 3. A Gaussian bound for the reduced internal interaction

For this section any symmetric entrywise nonnegative zero-diagonal
matrix \(L\) is allowed. Let \(\mu_D\) be the actual free law of
\(D\), set \(G=G_D\), and interpolate by

\[
 \mu_s(d\sigma)=\frac{e^{sY}}{\mu_De^{sY}}\mu_D(d\sigma),
 \quad 0\leq s\leq1,\qquad
 F(s)=\log\mu_De^{sY}.
 \tag{CP7}
\]

For finite couplings, \(G\) is positive definite: the spin law has
full support, so a nonzero real linear spin combination cannot have
zero second moment. Put

\[
 T=G^{1/2}LG^{1/2},\qquad
 P=\mu_DY=\tfrac12\operatorname{tr}T
   =\sum_{u<v}L_{uv}G(u,v)\geq0,
 \qquad H=\sqrt{\operatorname{tr}T^2}.
 \tag{CP8}
\]

The symbol \(H\) in CP8 is a scalar norm; when graph labels could
cause ambiguity write \(H_T\) for it. In particular \(T\) is a
real symmetric matrix, but it need not be positive semidefinite.

Let \(\xi\) be a centered Gaussian vector with covariance \(G\).
Expanding \(Y^k\) gives nonnegative coefficients multiplying even
spin lists, with repetitions allowed. The Gaussian pairing upper
bound RC18 gives, for every integer \(k\geq0\),

\[
 0\leq\mu_DY^k
 \leq E\big(\xi^{\mathsf T}L\xi/2\big)^k.
 \tag{CP9}
\]

For \(0\leq s<\|T\|_{\rm op}^{-1}\), both exponential series are
absolutely convergent. Diagonalizing \(T\) and integrating independent
Gaussian coordinates proves

\[
 \boxed{\quad
 \mu_De^{sY}\leq
 E e^{s\xi^{\mathsf T}L\xi/2}
 =\det(I-sT)^{-1/2}.\quad}
 \tag{CP10}
\]

This proof uses the nonnegative entries of \(L\) in the original
spin coordinates, not positivity of its eigenvalues. No conditional
covariance domination or unproved signed-moment inequality is used.

For later finite certification, expansion of the determinant gives

\[
 \begin{split}
 F(s)&\leq-\tfrac12\log\det(I-sT)
       =sP+\sum_{k\geq2}\frac{s^k}{2k}\operatorname{tr}T^k\\
 &\leq sP+
 \frac{s^2H^2}{4(1-s\|T\|_{\rm op})}.
 \end{split}
 \tag{CP11}
\]

Indeed, \(|\operatorname{tr}T^k|\leq H^2\|T\|_{\rm op}^{k-2}\)
and \(1/(2k)\leq1/4\) for \(k\geq2\). Thus the last line is
valid even without discarding any negative eigenvalue.

## 4. The determinant and rational lower certificates

Write

\[
 \ell_{uv}^D(X_D)=
 \left.\partial_{J_{uv}}\mathscr D_D(X_D)\right|_{\text{actual }D},
 \qquad
 a(L)=\sum_{u<v}L_{uv}\ell_{uv}^D(X_D)\geq0.
 \tag{CP12}
\]

An absent pair bond is differentiated at zero. All derivatives in
CP12 belong to the same original free complement before any corridor
is added. Along CP7, the adopted positive-numerator theorem RC12--RC14
gives

\[
 \frac{d}{ds}\mathscr D_{\mu_s}(X_D)
 \geq e^{-3F(s)}a(L).
 \tag{CP13}
\]

Combining CP10 and CP13 and integrating up to the Gaussian stability
boundary proves

\[
 \boxed{\quad
 \mathscr D_{D+L}(X_D)-\mathscr D_D(X_D)
 \geq a(L)\int_0^{\min\{1,\|T\|_{\rm op}^{-1}\}}
                 \det(I-sT)^{3/2}\,ds.\quad}
 \tag{CP14}
\]

If \(T=0\), read the upper limit as one and the conclusion as zero.
At a singular endpoint use the increasing limit of shorter intervals.
The response on the unintegrated portion of \([0,1]\) is nonnegative
by fourth-Ursell coupling monotonicity. The lower comparison CP6 then
transfers CP14 to \(I_C\).

For a simple finite acceptance rule set

\[
 A=\max\{1,P+H\},\qquad s_*=(2A)^{-1}.
 \tag{CP15}
\]

Since \(\|T\|_{\rm op}\leq H\), every \(0\leq s\leq s_*\)
satisfies \(sP\leq1/2\), \(s\|T\|_{\rm op}\leq1/2\) and
\(s^2H^2\leq1/4\). Hence CP11 yields \(F(s)\leq5/8\).
Equations CP6 and CP13 therefore imply the sharper intermediate form
and its rational consequence

\[
 \boxed{\quad
 I_C\geq\frac{e^{-15/8}}{2A}a(L)
       >\frac{a(L)}{16A}\quad\text{when }a(L)>0.\quad}
 \tag{CP16}
\]

For \(a(L)=0\) use the weak inequality in CP1. The rational constant
uses only \(e^{15/8}<e^2<8\). For example, the exponential series
through degree four sums to seven, and its tail from degree five is
at most \((4/15)/(1-1/3)=2/5\), proving \(e^2<8\).

Every induced coupling can be decreased. For a path this follows
by continuously weakening one of its physical bonds in CP4. Thus any
choice \(0\leq\widehat\lambda_p\leq\lambda_p\) is a valid lower
physical comparison before contraction. A finite convex certificate
is consequently

\[
 \boxed{\quad
 I_C\geq\frac1{16}
 \sup_{\substack{0\leq\widehat\lambda_p\leq\lambda_p\\
        P(\widehat L)+\|G^{1/2}\widehat L G^{1/2}\|_{\rm HS}\leq1}}
 \sum_p\widehat\lambda_p\ell_{u_pv_p}^D(X_D).\quad}
 \tag{CP17}
\]

The objective is linear, the box is convex, and the last constraint
is a nonnegative linear functional plus a norm of a linear map.
No optimization needs to be executed: any feasible choice pays a
valid lower bound. A source-dependent choice of paths or weights is
also allowed when made separately for each realized \(C\), because
the comparison precedes averaging and does not reweight its law.

### Finite moment cells

The normalizing quantities have entrywise nonnegative expansions

\[
 P=\tfrac12\operatorname{tr}(GL),\qquad
 H^2=\operatorname{tr}(GLGL).
 \tag{CP18}
\]

Certified upper bounds on the entries of the actual \(G_D\) therefore
give safe upper bounds on both. To avoid square roots it suffices to
certify \(P\leq p\), \(H^2\leq h^2\) for nonnegative rational
\(p,h\) with \(p+h\leq1\). Nonnegative lower bounds on the true
pair responses give the objective in CP17. The response has its
ordinary-moment expression

\[
 \ell_{uv}^D(X_D)=
 6V_D\{\mu_D(X_D^2\sigma_u\sigma_v)-V_DG_D(u,v)\}
 -\{\mu_D(X_D^4\sigma_u\sigma_v)-\mu_D(X_D^4)G_D(u,v)\}.
 \tag{CP19}
\]

It is a polynomial of degree at most three in ordinary moments.
The response sign is inherited from the physical pair-Ising model;
an arbitrary moment relaxation must contain every additional
constraint used to certify it. The quotient and optimization in
CP1/CP17 are not mislabeled as single affine moment rows.

For a uniform coupling enclosure with
\(\tanh\beta\geq t_->0\), the rational choice
\(\widehat\lambda_p=t_-^{|p|}\) is automatically below CP4,
since \(\operatorname{arctanh}r\geq r\). A fixed rational choice
can therefore be validated over the entire enclosure without a
numerical critical coupling or an unproved endpoint-extremum rule.

## 5. An explicit square and a many-corridor comparison

### 5.1 A four-spin physical cycle

Take a square with source at two adjacent vertices \(u,v\), each
of weight one. Let \(D\) retain their direct bond at coupling
\(\beta\), and let \(C\) consist of the other two vertices.
The other three square edges form one source-free corridor.
For \(t=\tanh\beta\), its induced coupling and the final endpoint
correlation are exactly

\[
 \lambda=\operatorname{arctanh}(t^3),\qquad
 g=\frac{t+t^3}{1+t^4}.
 \tag{CP20}
\]

The zero-field pair source obeys

\[
 V(\sigma_u+\sigma_v)=2+2g,\qquad
 \mathscr D(\sigma_u+\sigma_v)=4+16g+12g^2,
 \qquad
 \ell_{uv}^{D}=(16+24t)(1-t^2).
 \tag{CP21}
\]

For this two-terminal matrix,
\(P=\lambda t\) and
\(H=\lambda\sqrt{2(1+t^2)}\). On
\(101/500\leq t\leq1/4\),

\[
 P+H\leq\tfrac74\lambda
 \leq\frac{112}{4095}<1.
\]

Thus CP16 gives the entirely rational lower certificate

\[
 \boxed{\quad
 I_C\geq t^3(1+\tfrac32t)(1-t^2)>0.\quad}
 \tag{CP22}
\]

The companion
[corridor-response-certificate.py](corridor-response-certificate.py)
and [report](corridor-response-certificate.json) preserve the new
finite square calculation, its reduced pair formula, and the
whole-enclosure polynomial check. They check this finite consequence;
they do not certify corridor abundance in the original current law
or independently review the Gaussian/CJN premises.

### 5.2 Why contraction can remove a large artificial cost

Consider a finite comparison family of \(m\) disjoint homogeneous
paths of length \(q\geq2\). Their \(2m\) endpoints form \(D\),
with no internal bonds; all interiors are source-free. Give each
endpoint source weight one. Write

\[
 t=\tanh\beta,\qquad r=t^q,\qquad
 \lambda=\operatorname{arctanh}r.
\]

In the actual free complement \(G_D=I\), and each endpoint-pair
response is \(\ell_{uv}^{D}=16\). Therefore

\[
 a=16m\lambda,\qquad P=0,\qquad H=\lambda\sqrt{2m},
 \qquad
 I_C\geq\frac{m\lambda}{\max\{1,\lambda\sqrt{2m}\}}.
 \tag{CP23}
\]

In particular when \(\lambda\sqrt{2m}\leq1\), the certificate
retains order \(m t^q\). Direct pair independence also gives the
exact gain

\[
 I_C=m(16r+12r^2).
 \tag{CP24}
\]

For comparison, applying the uncontracted RC26 relay to the same
cut has

\[
 Q_C=2m\beta^2,\qquad
 a_1=32m\beta^2t^{q-2},\qquad
 \gamma_C=\frac{32m\beta^2t^{q-2}}
                  {5\max\{1,2m\beta^2\}}.
 \tag{CP25}
\]

When \(2m\beta^2\geq1\), this is only
\((16/5)t^{q-2}\). The contracted bound in the weak-corridor
regime is at least \(m t^q\), so its ratio to CP25 is at least
\((5/16)mt^2\). The improvement grows proportionally to \(m\).
The two costs are different: CP25 charges two local cut bonds per
corridor, while CP23 only charges the weak transmitted endpoint
interaction after the spin-independent factors have canceled.

This is a deterministic finite comparison family, not a claim that
these disconnected interiors themselves are a single component
sampled by \(\mathbb Q\). Inside one connected sampled component,
the same lower graph is allowed only if the selected corridors
exist; the additional source-free connections between them must be
deleted as in CP3. No lower probability for that event is supplied.

Normalizing the endpoint source does not change the comparison
ratio. For example, if \(r\) is of order \(m^{-1/2}\), the exact
gain after normalization by the joined variance squared is of
order \(m^{-3/2}\), while the Binder deficit is of order \(m^{-1}\).
This illustrates a response scale compatible with the inherited
\(B^{3/2}\) upper budget; it does not contradict it.

## 6. Original-law use, amplitude ceiling, and next geometric target

Let \(\Gamma_C\) denote any lower certificate from CP1, CP14 or
CP17, with a measurable selection of paths in each finite realized
component. Empty path sets contribute zero. Then

\[
 0\leq\Gamma_C\leq I_C.
 \tag{CP26}
\]

For the unchanged original component experiment RC1, the inherited
upper bound RC3 gives

\[
 E_{\mathbb Q}\Gamma_C\leq
 \frac5{\sqrt3}\frac{K_H^{3/2}}v,
 \qquad
 E_{\mathbb Q}\Gamma_C\geq\theta K_H
 \ \Longrightarrow\
 \frac{K_H}{v^2}\geq\frac{3\theta^2}{25}.
 \tag{CP27}
\]

Likewise, under the original loss-selected law of RC11, a
probability at least \(p>0\) of
\(\Gamma_C\geq av\delta_C\) forces
\(K_H/v^2\geq3a^2p^2/100\). These are consequences of RC27--RC28
with a stronger class of finite lower certificates. They do not
prove their lower premises. The free outer exhaustion must still
precede the scale limit for the prescribed critical source.

There is a useful limit on what the simplified CP1 certificate can
gain. Suppose every complement source row is at most \(M\), and
its variance is at most \(v\). The inherited pair-response upper
bound gives \(\ell_{uv}\leq16vM^2\). If \(m\) distinct unordered
endpoint pairs have positive aggregate coupling, entrywise
nonnegativity in CP18 and \(G(u,u)=1\) imply

\[
 H^2=\operatorname{tr}(GLGL)
 \geq\operatorname{tr}L^2
 =2\sum_{u<v}L_{uv}^2,
 \qquad
 \sum_{u<v}L_{uv}\leq\sqrt{m/2}\,H.
\]

Consequently

\[
 \boxed{\quad
 \frac{a(L)}{16\max\{1,P+H\}}
 \leq vM^2\sqrt{m/2}.\quad}
 \tag{CP28}
\]

The same ceiling holds for every feasible choice in CP17. It is a
ceiling for those stated simple certificates, not an upper bound
on the full physical response or on CP14's sharper determinant
integral. Thus a bounded set of corridors is still negligible
relative to \(B_R\) when \(M_R^2/B_R\to0\). An order-\(B_R\)
simple certificate requires at least order
\((B_R/M_R^2)^2\) distinct terminal pairs, up to the displayed
constants. In the cubic lattice, an interior-disjoint path family
has at most six paths incident to any endpoint; this packing
restriction is another actual geometric constraint.

The concrete next question is now whether a component selected by
the original current experiment supports sufficiently many weak
two-terminal excursions whose transmitted interaction matrix has
small \(P+H\) but a nonnegligible contraction with the original
free-complement response matrix. Source-free connections can be
discarded in the lower comparison, but the needed path packing,
response amplitudes and positive original-law probability have not
been established. The local cut self-energy is no longer an
unavoidable obstacle for this selected corridor class.

## Sources and attribution

- [collective-response-certificate.md](collective-response-certificate.md),
  RC12--RC14: the adopted nonnegative coefficient theorem for
  \(Z^3\partial_e\mathscr D\), including repeated source marks;
  RC18: the Gaussian pairing upper bound for even occurrence lists;
  RC3 and RC26--RC30: the original-current upper budget, earlier
  relay and its scope. That manuscript gives the primary CJN source
  and the proofs of its finite repeated-mark extensions.
- [collective-response-flow.md](collective-response-flow.md),
  CR5--CR8: exact binary coupling updates, used by the square check.
- Exact two-terminal contraction, the internal quadratic determinant
  bound, the rational constant, and the finite corridor comparison
  are derived in full above. They are new finite mechanisms; no
  external scaling exponent, CFT assumption or fitted critical
  coupling is used.
