# Quartic path bias: an admissible exploration, a defect bound, and a uniform-domination obstruction

Date: 2026-10-28, America/Los_Angeles. Eighth exploration batch.
Starting repository revision: `d544628bd040d602f735c20fbd9ace3ccf9d4d3a`.
Status: author derivations, with frozen inputs stated below; not
independently reviewed or formally certified. No literature novelty claim
is made.

## 1. Outcome and scope

For the actual fixed-strength critical quartic model, a natural raw-current
exploration can be defined without presuming an Ising residual law. Reveal
complete edge counts while tracing an odd-edge trail from one source to the
other. Its exact conditional residual is a sourceless current on the
edge-deleted graph, with an explicitly known finite collection of even
moment insertions.

This gives two new conclusions.

1. **A paid finite-defect bound.** Every terminal history of this
   exploration has an explicit density relative to an ordinary sourceless
   current. Its local arm probability is bounded by the square root of the
   original critical FK arm probability, multiplied by an explicit
   insertion cost. If the moment increment at each affected vertex is
   bounded, that cost grows at most exponentially in the number of
   affected vertices. The estimate is uniform over the geometry and the
   revealed zero edges.
2. **A strict obstruction to a history-uniform bound.** For every fixed
   separation and every positive error, there is a positive-probability
   history of one fixed greedy exploration whose entire source trail
   stays outside the outer box, but whose residual connects the origin
   to that trail with conditional probability greater than one minus
   the error. The large revealed counts bias amplitudes strongly enough
   to make every edge of an arbitrary finite untouched branch occupied.
   Consequently no fixed nonpercolating bond law can dominate all these
   residual histories.

The second conclusion is stronger than the single-star comparison in
QCP30--QCP31. It is an obstruction to a specific conditional domination
strategy, not to the desired current IIC or odd-projection theorem.
Exceptionally biased histories can be rare. An averaged estimate or an
exploration that does not reveal these full counts remains possible.

This note does not address the common augmented tangle construction or
its two-site covariance; that is a separate eighth-batch route. It also
does not replace the actual quartic law by a resolvent reference.

### Frozen inputs

[QCP], read in full at the starting snapshot, supplies the physical-current
normalization QCP1--QCP3, the multiplicity Wick bound QCP4, uniform free-volume
moments QCP7--QCP8, fixed-source local limits QCP16, and the annealed
current/FK coupling and critical nonpercolation QCP19--QCP24. Those author
proofs retain their stated status. The source-current density in QCP22
is extended through the fixed-source thermodynamic limit explicitly below.

We use the ordinary finite-graph Ising GKS inequalities and the FKG lattice
criterion [FKG]. The necessary amplitude monotonicity, including even
moment insertions, is proved here through conditional Ising laws.
[GPPS], Proposition B.2, is a primary-source statement of the corresponding
absolute-value FKG property for the unmodified quartic model; the proof
below also covers the modified single-site weights needed after exploration.
No extension of a three-dimensional Ising current mixing theorem is assumed.

## 2. Model, moment insertions, and amplitude monotonicity

Fix \(g>0\) and \(\beta=\beta_c(g)>0\). Write
\[
 \rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,\qquad
 M_k=\int |t|^k\rho_g(dt),\qquad \rho_g^+=\mathcal L_{\rho_g}(|t|).
 \tag{PB1}
\]
Initially work on a finite NN graph H with maximum degree six, allowing
edge couplings \(0\le J_e\le\beta\). For a nonnegative integer map A,
\[
 w_H^A(n)=\prod_{e\in H}\frac{J_e^{n_e}}{n_e!}
                   \prod_v M_{d_v(n)+A_v},\qquad
 \mathsf P_H^A=\frac{w_H^A}{Z_H^A},\quad
 \partial n=\partial A.
 \tag{PB2}
\]
For \(A=2b\), the parity is sourceless, although the measure is not
\(\mathsf P_H^0\). In the associated spin integral it is the ordinary
quartic measure tilted by \(\prod_v|\varphi_v|^{2b_v}\). All b's used
below have finite support.

### 2.1 Positive association of the modified amplitudes

Conditionally on \(r_v=|\varphi_v|\), the signs form the Ising model with
couplings \(j_e=J_e r_{e^-}r_{e^+}\). Put
\[
 Z_{\rm I}(j)=2^{-|V|}\sum_\sigma e^{\sum_e j_e\sigma_{e^-}\sigma_{e^+}},
 \qquad
 \mu_{H,b}^{\rm amp}(dr)=
 \frac{\prod_v r_v^{2b_v}\,Z_{\rm I}(Jrr)}
      {\int\prod_v r_v^{2b_v}\,Z_{\rm I}(Jrr)\prod_v\rho_g^+(dr_v)}
                   \prod_v\rho_g^+(dr_v).
 \tag{PB3}
\]
The amplitude density satisfies the FKG lattice condition. To verify it,
write \(\sigma_e=\sigma_{e^-}\sigma_{e^+}\). For distinct vertices i,j,
\[
 \begin{split}
 \partial_{r_i}\partial_{r_j}\log Z_{\rm I}(Jrr)
 ={}&J_{ij}\langle\sigma_i\sigma_j\rangle_j\\
 &+\sum_{e\ni i}\sum_{f\ni j}
   J_e r_{e\setminus i}\,J_f r_{f\setminus j}\,
                 \operatorname{Cov}_j(\sigma_e,\sigma_f)\ \ge0.
 \end{split}
 \tag{PB4}
\]
The first term is zero if ij is not an edge. Both inequalities are
ordinary Ising GKS; coincident e,f are permitted. Single-site factors,
including \(r_v^{2b_v}\), add no mixed derivative. Restricting amplitudes
to compact product intervals, applying the finite-grid FKG criterion,
and passing by integration and truncation proves positive association
for PB3. Quartic confinement makes every integral used here finite.

Increasing any b-coordinate multiplies the density by an increasing
function of r, so it increases the amplitude law stochastically.
Increasing a coupling has the same effect. Indeed,
\[
 \partial_{J_e}\log Z_{\rm I}(Jrr)
       =r_{e^-}r_{e^+}\langle\sigma_e\rangle_j
 \tag{PB5}
\]
is increasing in every amplitude coordinate: its direct derivatives are
nonnegative, and the derivatives through the Ising couplings are GKS
covariances. Integrating PB5 along a componentwise increasing coupling
path makes the likelihood ratio an increasing function of r. Association
then proves the claimed stochastic comparison. These arguments allow
zero couplings and arbitrary nonnegative integer b.

### 2.2 Two monotonicities used below

First, let \(\nu_{H,b}^{\rm FK}\) be obtained by sampling PB3 and then
the Ising FK field with \(p_e=1-e^{-2J_e r_{e^-}r_{e^+}}\). Conditional
FK monotonicity and the amplitude comparison just proved imply
\[
 J\le J',\ b\le b'
 \quad\Longrightarrow\quad
 \nu_{H,b}^{\rm FK}\preceq\nu_{H',b'}^{\rm FK},
 \tag{PB6}
\]
where absent edges or added isolated vertices are represented by zero
couplings. This pays the annealed monotonicity needed for edge deletion;
conditional FK monotonicity alone would not suffice.

Second, a useful current statement holds for **one edge vacancy**. Under
PB3, sample an ordinary Ising sourceless current with couplings j.
Integrating r gives exactly \(\mathsf P_H^{2b}\), and
\[
 \mathsf P_H^{2b}(n_e=0)
   =\int V_e(j(r))\,\mu_{H,b}^{\rm amp}(dr),\qquad
 V_e(j)=\frac{Z_{\rm I}(j\text{ with }j_e=0)}{Z_{\rm I}(j)}.
 \tag{PB7}
\]
For \(f\ne e\),
\[
 \partial_{j_f}\log V_e
   =\langle\sigma_f\rangle_{j_e=0}-\langle\sigma_f\rangle_j\le0,
 \qquad
 \partial_{j_e}\log V_e=-\langle\sigma_e\rangle_j\le0.
 \tag{PB8}
\]
Thus \(V_e\) decreases with all amplitudes and couplings. Combining this
with PB3--PB5 proves
\[
 \boxed{\mathsf P_{H',\,b'}^{\rm even}(n_e=0)
             \le\mathsf P_{H,\,b}^{\rm even}(n_e=0)
         \quad\text{when }J'\ge J,\ b'\ge b,}
 \qquad \mathsf P_{H,b}^{\rm even}:=\mathsf P_H^{2b}.
 \tag{PB9}
\]
We do not assert stochastic domination of the entire raw-current
configuration. Single-edge vacancy monotonicity, followed by a union
bound on finitely many edges, is all that the later construction uses.

## 3. A genuine exploration and its exact residual law

### 3.1 Greedy odd-edge trail

Fix deterministic orders of the incident edges at each vertex. Start at
the source x under \(\mathsf P^{xy}\). At the current vertex, inspect
previously unrevealed incident edges in that order, revealing their
**complete integer counts**. Skip an edge whose count is even. Upon
finding an odd edge, mark it revealed, traverse it, and repeat at its
other endpoint. Stop upon reaching y. Revealed edges are never reused.

Before stopping, the odd edges already traversed have boundary consisting
of x and the current position. All skipped edges have even count. The
unrevealed odd graph therefore has odd degree at the current position
unless it is y, so the algorithm cannot get stuck elsewhere. On a
finite graph it terminates. It is an edge-simple trail; vertices can be
revisited. Loop erasure is not used to hide any revealed counts.

At the actual critical infinite-volume law it also terminates almost
surely. Here is the limit argument needed for that assertion. PB6 and
the QCP sourceless coupling give free-volume FK domination by the full
critical annealed FK law. QCP22 in a finite volume says that the
source-coupled FK density is
\[
 \frac{r_xr_y\mathbf1_{\{x\leftrightarrow y\}}}{G(x,y)}.
 \tag{PB10}
\]
For fixed x,y, its probability of an arm from a fixed finite B is at
most a fixed constant times the square root of the full critical FK
arm probability, by Cauchy--Schwarz and QCP8. The denominator stays
bounded below along sufficiently large volumes. Finite-connection
events can consequently be approximated uniformly by connection inside
a large finite box; the amplitude factors are uniformly integrable.
Passing the finite-volume coupling to the QCP fixed-source local limit
therefore gives PB10 with the actual infinite FK law. Its density is
integrable, and that FK law has no infinite cluster by QCP Proposition 6.
The sourced raw current is contained in this FK graph, so its occupied
components, and hence its odd components, are finite almost surely.
Parity puts x,y in the same finite odd component. The greedy trail is
therefore finite.

### 3.2 Conditioning is paid, including the tested even counts

Let \(\mathfrak h=(F,k)\) be a terminal history, with F the revealed
edges and k their actual counts. An adaptive revealing rule uses only
past revealed counts and independent auxiliary choices. Thus, after
fixing those choices, the event of a particular history imposes exactly
the specified count conditions; it imposes no further condition on
unrevealed counts. For the greedy trail,
\[
 \partial k=\{x,y\},\qquad
 A=\delta_x+\delta_y,\qquad
 2b_v=A_v+d_F(k)_v,\qquad
 B:=\sum_v b_v=1+\sum_{e\in F}k_e .
 \tag{PB11}
\]
The equality is an ordinary integer equality, not just a parity
calculation. In particular, positive even counts on skipped edges
contribute to b.

Factoring PB2 with the revealed counts held fixed gives
\[
 \boxed{
 \mathcal L(n_{E\setminus F}\mid\mathfrak h)
                =\mathsf P_{H}^{2b},\qquad H=E\setminus F.}
 \tag{PB12}
\]
This identity holds for any finite adapted count history with
\(\partial k=\partial A\), not only for the displayed algorithm.
Its density relative to the ordinary sourceless current on H is
\[
 R_b(n):=\frac{d\mathsf P_H^{2b}}{d\mathsf P_H^0}(n)
 =\frac{\displaystyle\prod_v
             M_{d_v(n)+2b_v}/M_{d_v(n)}}
        {\displaystyle\langle\varphi_{2b}\rangle_H}.
 \tag{PB13}
\]
The finite-volume proof is direct cancellation of all factors on F.
For the actual infinite-volume current, QCP16 passes each finite
count-conditioning identity to the limit. Equivalently, finite edge
deletion and the finite polynomial \(\varphi_{2b}\) produce local
spin-density changes; QCP8 supplies uniform integrability for the
polynomial times the finite-edge exponential. This also identifies the
limits of the deleted-graph measures used in PB12--PB13.

Every finite history with these parities that is consistent with its
revealing rule has positive probability. Specifically QCP16 writes its
probability as a positive count prefactor times
\[
 \frac{\left\langle
      e^{-\sum_{e\in F}J_e\varphi_{e^-}\varphi_{e^+}}
                             \varphi_{2b}\right\rangle}
      {G(x,y)}.
 \tag{PB14}
\]
The numerator is now a strictly positive integrand almost surely,
because every source multiplicity is even. It is finite by the same
moment bound. This will certify the exceptional histories constructed
later in the actual infinite-volume model.

## 4. Explicit control at a finite defect budget

### 4.1 A density bound that retains the real residual

Under the joint amplitude/current construction for \(\mathsf P_H^0\),
the amplitudes conditional on n are independent, with single-site
densities \(r^{d_v(n)}\rho_g^+(dr)/M_{d_v(n)}\). Hence the numerator
in PB13 is
\[
 E\left[\prod_v r_v^{2b_v}\mid n\right].
\]
Conditional Jensen gives
\[
 \|R_b\|_{L^2(\mathsf P_H^0)}
    \le
 \frac{\langle\varphi_{4b}\rangle_H^{1/2}}
      {\langle\varphi_{2b}\rangle_H}.
 \tag{PB15}
\]
The amplitude comparison with all couplings set to zero gives
\(\langle\varphi_{2b}\rangle_H\ge\prod_vM_{2b_v}\ge M_2^B\).
The QCP Wick estimate and the uniform second-moment bound S from QCP7
give \(\langle\varphi_{4b}\rangle_H\le(4B-1)!!S^{2B}\). Thus
\[
 \boxed{\|R_b\|_2\le
 C_B:=\sqrt{(4B-1)!!}\left(\frac{S}{M_2}\right)^B.}
 \tag{PB16}
\]
The convention for B=0 is \(C_0=1\). This bound is independent of the
positions of the defects, the number of revealed zero edges, and the
remaining graph.

### 4.2 An exponential cost when each local increment is bounded

The factorial in PB16 is unnecessarily costly for a long path with
bounded local increments. A local pressure estimate improves it.
Let \(D=\{v:b_v>0\}\), and add \(s\sum_{v\in D}\varphi_v^2\) to the
unmodified spin action on H. More generally allow different site
coefficients between zero and s. Integration by parts at a vertex
whose second moment is maximal gives
\[
 4g m^2\le1+(4g+2s+6\beta)m,\qquad
 S(s):=\frac{4g+2s+6\beta+
             \sqrt{(4g+2s+6\beta)^2+16g}}{8g}.
 \tag{PB17}
\]
Indeed the neighbour term is bounded by \(6\beta m\) using
Cauchy--Schwarz, and the fourth moment is at least \(m^2\).
Consequently, with \(\mathcal P(t)=\int_0^tS(s)\,ds\),
\[
 \log\left\langle e^{t\sum_{v\in D}\varphi_v^2}\right\rangle_H
       =\int_0^t\sum_{v\in D}
                 \langle\varphi_v^2\rangle_{H,sD}\,ds
       \le |D|\mathcal P(t).
 \tag{PB18}
\]
This is a direct local insertion bound; no transport between critical
actions or continuum normalization is used.

For \(b\ge1\) and \(t>0\),
\[
 r^{4b}\le \left(\frac{2b}{et}\right)^{2b}e^{tr^2}.
\]
Insert this into PB15 and retain the product lower bound on its
denominator:
\[
 \boxed{\|R_b\|_2\le
 e^{|D|\mathcal P(t)/2}
       \prod_{v\in D}\frac{(2b_v/(et))^{b_v}}{M_{2b_v}},
          \qquad t>0.}
 \tag{PB19}
\]
In particular, if \(1\le b_v\le d\) on D, define
\[
 L_{g,\beta,d}(t)=
 \max\left\{1,\ e^{\mathcal P(t)/2}
           \max_{1\le j\le d}\frac{(2j/(et))^j}{M_{2j}}\right\}.
\]
Then \(\|R_b\|_2\le L_{g,\beta,d}(t)^{|D|}\), uniformly in the
volume and geometry. For a simple source path with count one on each
traversed edge and zero on every skipped edge, \(b_v=1\) exactly on
its vertices. Positive tested even counts are allowed by PB19 but
must be charged at their actual endpoints.

### 4.3 The conditional arm theorem

Write
\[
 \alpha_n(R)=
 \nu_{\rm FK}^{\rm crit}(B_n\leftrightarrow B_R^c),
       \qquad \alpha_n(R)\longrightarrow0
                       \quad\text{for each fixed }n.
 \tag{PB20}
\]
This is the actual critical annealed quartic FK law from QCP, not the
FK law of a proxy or of a model with a globally strengthened potential.

Here the residual arm event \(\mathcal A_{n,R}\) means that a path of
positive counts using **only edges of \(H=E\setminus F\)** joins a
vertex of \(B_n\) to a vertex outside \(B_R\). Revealed edges cannot
serve as parts of that path. For this event, PB13 and
Cauchy--Schwarz give
\[
 \mathsf P_H^{2b}(\mathcal A_{n,R})
       \le\|R_b\|_2
                    \mathsf P_H^0(\mathcal A_{n,R})^{1/2}.
\]
The QCP conditional-Ising sprinkling coupling dominates the unmodified
sourceless support on H by \(\nu_{H,0}^{\rm FK}\). PB6 then dominates
that annealed FK law by the full critical one. Passing finite graph
inequalities to the local limits gives the proved bound
\[
 \boxed{
 \mathsf P^{xy}(\mathcal A_{n,R}
                 \text{ in the residual}\mid\mathfrak h)
 \le \min\{1,\mathcal C(b)\sqrt{\alpha_n(R)}\},}
 \tag{PB21}
\]
where \(\mathcal C(b)\) may be either PB16 or any value of PB19.
This holds for every positive-probability terminal history of the
admissible exploration, with its actual b.

For a fixed bound on B, PB21 supplies uniform conditional no-arm decay.
For bounded local increments it supplies the explicit cost
\(L^{|D|}\). For an arbitrary event \(\mathcal H_{\rm good}\) of
histories on which \(\mathcal C(b)\le K\), it also gives
\[
 \mathsf P^{xy}(\mathcal A_{n,R}
                    \text{ in the residual})
 \le \mathsf P^{xy}(\mathcal H_{\rm good}^c)
                     +K\sqrt{\alpha_n(R)}.
 \tag{PB22}
\]
This is a bound with a computed defect cost, not a presumed residual
mixing condition. It does not by itself make the error small for a
source trail whose length diverges: PB11 already makes B at least the
trail length plus one, and no exponential critical arm decay has been
assumed.

## 5. High revealed counts can force an untouched long branch

This section proves that the dependence on the revealed defects cannot
simply be removed from PB21.

### 5.1 A finite chain with a large even insertion at one end

Let \(\gamma=(v_0,\ldots,v_\ell)\) be a simple finite chain, with coupling
\(\beta\) on every edge, and consider \(\mathsf P_\gamma^{2K\delta_{v_0}}\).
On a tree every sourceless current edge has even count. Its amplitude
law is
\[
 \frac{1}{\mathcal Z_{\ell,K}}\,
 r_0^{2K}\prod_{i=1}^{\ell}\cosh(\beta r_{i-1}r_i)
                          \prod_{i=0}^{\ell}\rho_g^+(dr_i).
 \tag{PB23}
\]
Conditionally on these amplitudes the counts are independent even
Poisson laws:
\[
 \mathsf P(n_{v_{i-1}v_i}=2m\mid r)
      =\frac{(\beta r_{i-1}r_i)^{2m}}
                  {(2m)!\cosh(\beta r_{i-1}r_i)},\qquad
 \mathsf P(n_{v_{i-1}v_i}=0\mid r)
                  =\operatorname{sech}(\beta r_{i-1}r_i).
 \tag{PB24}
\]

For positive \(T,B,t\), define the one-dimensional integrals
\[
 \begin{split}
 a_K(T)&=
       \frac{\int_0^T r^{2K}\rho_g^+(dr)}{M_{2K}},\\
 h(B,t)&=
       \frac{\int_0^B\cosh(\beta tr)\rho_g^+(dr)}
            {\int_0^\infty\cosh(\beta tr)\rho_g^+(dr)}.
 \end{split}
 \tag{PB25}
\]
The conditional density of \(r_0\) in PB23 has an additional increasing
\(\cosh\) factor, so
\(\mathsf P(r_0<T)\le a_K(T)\). For \(i\ge1\), conditioning on all
other amplitudes gives a density proportional to
\[
 \rho_g^+(dr_i)\cosh(\beta r_{i-1}r_i)
       \cosh(\beta r_i r_{i+1}),
\]
with the last factor absent at the terminal vertex. That last factor
is increasing. Also \(\cosh(\beta tr)/\cosh(\beta sr)\) increases
with r when \(t\ge s\), since \(t\tanh(\beta tr)\) increases with t.
One-dimensional monotone likelihood comparison therefore gives
\[
 \mathsf P(r_i<T_i,\ r_{i-1}\ge T_{i-1})
                          \le h(T_i,T_{i-1}).
 \tag{PB26}
\]
For any positive thresholds \(T_0,\ldots,T_\ell\), a union bound on
the first failed amplitude threshold and then PB24 give the explicit
estimate
\[
 \boxed{
 \mathsf P_\gamma^{2K\delta_{v_0}}
                  (\exists e\in\gamma:n_e=0)
 \le a_K(T_0)+\sum_{i=1}^{\ell}h(T_i,T_{i-1})
           +2\sum_{i=1}^{\ell}e^{-\beta T_{i-1}T_i}.}
 \tag{PB27}
\]
The right side is a finite collection of convergent one-dimensional
integrals. It is not an unquantified large-field comparison.

For explicit elementary upper bounds, set
\[
 C_g(B)=
 \frac{2\rho_g^+([0,B])}{\rho_g^+([B+1,B+2])}<\infty.
\]
The numerator of h is at most
\(e^{\beta tB}\rho_g^+([0,B])\), while its denominator is at least
\(\tfrac12e^{\beta t(B+1)}\rho_g^+([B+1,B+2])\). Similarly, comparing
the moment integral below T with its part on \([T+1,T+2]\) gives
\[
 h(B,t)\le C_g(B)e^{-\beta t},\qquad
 a_K(T)\le
 \frac{\rho_g^+([0,T])}{\rho_g^+([T+1,T+2])}
              \left(\frac{T}{T+1}\right)^{2K}.
 \tag{PB28}
\]
To make PB27 smaller than any prescribed epsilon, choose thresholds
backwards from \(T_\ell\), making each \(T_{i-1}\) large enough for
the associated two terms, then choose K large enough for the first
term. This is a finite explicit procedure. In particular,
\[
 \boxed{\mathsf P_\gamma^{2K\delta_{v_0}}
                  (\forall e\in\gamma:n_e>0)\longrightarrow1
                          \quad(K\to\infty).}
 \tag{PB29}
\]
The chain length is fixed before K is taken large. No bound uniform
in length at a fixed K is asserted.

### 5.2 Moving the chain estimate into the actual residual graph

Suppose an actual terminal history leaves every edge of the chain
\(\gamma\) unrevealed and has \(b_{v_0}\ge K\). Its residual graph H
has at least the couplings of that chain, and its moment map b is at
least \(K\delta_{v_0}\). PB9 therefore gives, for each chain edge,
\[
 \mathsf P_H^{2b}(n_e=0)
       \le\mathsf P_\gamma^{2K\delta_{v_0}}(n_e=0).
 \tag{PB30}
\]
Thus a union bound and PB29 show that the entire chain is occupied
with conditional probability tending to one as K increases. If a
numerical bound is wanted directly from PB27, its right side multiplied
by \(\ell\), and capped at one, bounds the probability that some chain
edge is vacant in H. The harmless factor is necessary here: PB9
compares individual vacancies, not the joint current law.

All comparisons are first finite graph statements. Fixed finite b,
finite deletion, and the local moment envelopes let them pass to the
actual infinite current. No infinite-volume Gibbs uniqueness of a
globally moment-enhanced model is required.

### 5.3 A remote admissible trail with almost certain residual arm

Fix the global greedy ordering with direction \(+e_2\) first. For an
integer \(R>n\), put
\[
 x=(R+1,-1,0),\quad u=(R+1,0,0),\quad
 y=(R+1,L,0),\quad L\ge1.
 \tag{PB31}
\]
The vertical simple path \(\Gamma\) from x to y stays entirely outside
\(B_R\). The branch \(\gamma\) from u straight along \(-e_1\) to the
origin has length \(R+1\), and shares no edge with \(\Gamma\).
Reveal the history
\[
 n_e=K\quad\text{for every }e\in\Gamma,\qquad
               K\text{ a positive odd integer}.
 \tag{PB32}
\]
Because \(+e_2\) is tested first, the algorithm traverses exactly
\(\Gamma\), tests no branch edge, and stops at y. This is a terminal
history for one fixed deterministic exploration, not an event defined
by looking at future residual counts. PB14 makes its probability
strictly positive in the actual critical source-current law.

At the interior vertex u, PB11 gives \(b_u=K\). PB30 therefore makes
the whole untouched branch occupied with conditional probability
tending to one. It connects \(0\in B_n\) to \(u\notin B_R\) using only
unrevealed branch edges; u remains a vertex of H even though its
vertical path edges were deleted. For the sources in PB31, at every
fixed \(R>n\) and \(L\ge1\), we have proved
\[
 \boxed{\sup_{\substack{
       \mathfrak h:\,\mathsf P^{xy}(\mathfrak h)>0\\
       \Gamma(\mathfrak h)\cap B_R=\varnothing}}
       \mathsf P^{xy}(\mathcal A_{n,R}\mid\mathfrak h)=1.}
 \tag{PB33}
\]
The remote endpoint y may be placed arbitrarily far away by increasing
L. For each such fixed geometry, a sufficiently large odd K still
works. Large counts can thus overcome every fixed spatial separation;
spatial remoteness of the revealed trail alone is not a uniform
conditional no-arm estimate.

### 5.4 No fixed nonpercolating reference can dominate all histories

The branch in the construction need not be straight. Any finite simple
NN path disjoint from the revealed vertical source path can be used
in PB23--PB30. Given any lattice edge e, place the source path suitably
far away and choose such an untouched branch containing e. This gives
positive-probability histories with residual
\(\mathsf P(n_e>0\mid\mathfrak h)\) arbitrarily close to one.

Consequently, if a single bond law Q were to stochastically dominate
the raw residual support for **every** such terminal history and
source placement, then
\[
 \boxed{\forall e:\ Q(\omega_e=1)=1,\qquad
             Q(\text{every lattice edge is open})=1.}
 \tag{PB34}
\]
Countability gives the second conclusion. In particular no nonpercolating Q can
have this domination property. The conclusion does not need
stationarity or a finite-energy hypothesis on Q.

A history-dependent enlarged law is not ruled out by this statement.
What is ruled out is a fixed critical nonpercolating envelope whose
arm bound could be applied uniformly after revealing arbitrary full
counts. The original QCP star showed that the ordinary sourceless law
was too small; PB33--PB34 rule out every fixed
nonpercolating replacement for this class of histories.

## 6. What this changes in the mixing program

The raw exploration is now a defined finite procedure with a proved
conditional law. It cannot be used as an Ising backbone by declaring
the residual sourceless in the original single-site measure. Its
finite defects can nevertheless be controlled through PB21, including
their exact local increments and an exponential cost at bounded
increments.

The construction in PB33 shows why a proof cannot make the residual
crossing error small uniformly over all revealed counts. Any successful
continuation using this exploration must average its defect cost,
discard large-count histories with a quantified loss, or retain less
amplitude information. A successful tangled exploration could have a
different conditional law and is not contradicted. The same distinction
applies to an exploration of an entire annealed FK cluster: its revealed
closed boundary edges can impose suppressing radial penalties. PB12
concerns an exact-count path history, so the obstruction does not assert
that such a whole-cluster residual is enhanced, or that it lacks a
nonpercolating envelope. Neither type of residual estimate alone proves
the required sourced-current endpoint mixing.

For orientation, QCP13--QCP15 already imply by optimizing the moment
order a stretched-exponential degree tail on each fixed neighbourhood
of a source. That local tail does not control the multiplicative cost
over a trail whose length diverges, and no such implication is claimed
here. The present note therefore supplies an actual finite-defect
theorem and a rigorous obstruction to a natural uniform domination,
while leaving the needed averaged long-trail estimate and the
three-dimensional quartic current IIC/mixing theorem open.

## 7. References

[QCP]: https://github.com/TheorySwampland/ising-model-cache/blob/d544628bd040d602f735c20fbd9ace3ccf9d4d3a/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-projection.md
[GPPS]: https://arxiv.org/html/2211.00319v2
[FKG]: https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf
