# Annealed FK deletion and the single-cluster nonlinear projection

**Ninth-batch continuation.** [cluster-coefficient-response.md](cluster-coefficient-response.md) proves uniform fixed-bond-record amplitude estimates and conditional concentration under the squared-source-mass bias. An exact independent-bond response produces a complete exponentially bond-local coefficient \(\widehat\rho_x=z_{g,\beta}+O_\kappa(g^{-2})\) whose colored field matches the entire physical field at fixed \(g\), with no fixed Taylor error floor. It also pays the locality of all nonselected clusters in the old incidence mark while retaining selected-cluster labels. The remaining empirical coefficient and common scalar are still unproved. Concurrent session-8 full-mean projection overlap is explicitly credited in that note.

**Date:** 2026-10-28 (America/Los_Angeles). **Status:** author derivation,
with inherited estimates and primary sources identified below. No
independent review, formal certification or literature-priority claim
is made. The complete [ENTRY.md](../ENTRY.md) was read on resumption.

This note continues the explicit six-neighbor reduction in
[nonlinear-observable-correctors.md](nonlinear-observable-correctors.md)
(NC). It pays a further part of the actual fixed-strength quartic
projection problem: every sector involving three or more independent
FK cluster colors is a vanishing macroscopic field. For the NC record
there are exactly two such sectors, of color degrees three and five.
Their covariance envelopes are respectively \(C_g(1+|x|)^{-3}\) and
\(C_g(1+|x|)^{-5}\). These are statements under the **actual quartic
law**, with all amplitudes and sign interactions retained.

The remaining susceptibility determinant becomes the variance of an
explicit coefficient sampled from a cluster with probability proportional
to its squared source mass. After a paid smooth-source shift, that
coefficient lies in \([0,3]\). Its concentration and a common limiting
mean are still open. Eliminating the higher **cluster-color** sectors
does not eliminate the degree-three or degree-five **spin** monomials:
those monomials can, and do, have a one-color component.

**Concurrent result.** During final synchronization, session 8 published
[six-neighbor-projection.md](https://github.com/TheorySwampland/ising-model-cache/blob/ee7b1254488cc5b0127ad6350232ca9352404b52/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/six-neighbor-projection.md),
SN1–SN42. The full note was then read. It independently derives the
same complete-cluster radial-penalty comparison, distinct-cluster bound
and higher-color decay, and additionally projects the correction onto
the actual sign space. The overlapping derivations are explicitly
credited as concurrent; no priority is claimed. Section 8 below combines
that conditional-projection observation with the bounded incidence mark
derived here.

## 1. Exact radial and FK laws

First work on a finite graph \(D=(V,E)\), with nonnegative edge
coefficients \(J_e\). Let \(\rho_x\) be product probability measures on
\([0,\infty)\), and assume the partition functions below are finite.
The quartic application has
\(\rho_x(dr)\propto e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr\) and
\(J_e=\beta\). Positive finite-amplitude priors are also allowed.
Write

\[
 Z_D^{\rm I}(r)=
   \sum_{s\in\{-1,1\}^V}
       \exp\!\left\{\sum_{xy\in E}J_{xy}r_xr_y s_xs_y\right\},
 \qquad
 \alpha_D(dr)=\frac{Z_D^{\rm I}(r)}{Z_D}
                         \prod_{x\in V}\rho_x(dr_x).
 \tag{NG1}
\]

Given \(r\), draw the ordinary free FK-Ising law at couplings
\(J_{xy}r_xr_y\), then assign independent fair signs \(\varepsilon_C\)
to its clusters. This gives the exact scalar field
\(\phi_x=r_x\varepsilon_{C(x)}\), its actual sign
\(s_x=\varepsilon_{C(x)}\), and the joint amplitude/bond density

\[
 \mathbb P_D(dr,\omega)\ \propto
   \prod_x\rho_x(dr_x)\,
   2^{k_D(\omega)}
   \prod_{xy\in E}e^{-J_{xy}r_xr_y}
      \bigl(e^{2J_{xy}r_xr_y}-1\bigr)^{\omega_{xy}}.
 \tag{NG2}
\]

The normalization of the fair one-site signs only changes a constant.
For a general prior with an atom at radius zero, \(s\) denotes the
retained Ising label there. In the quartic and positive-amplitude
applications all radii are strictly positive, so this label is exactly
the physical sitewise sign.
In particular,

\[
 G_D^s(x,y):=E_D(s_xs_y)=\mathbb P_D(x\leftrightarrow y).
 \tag{NG3}
\]

This is the amplitude/FK law also used in session 8's
[actual quartic current note, QCP19--QCP23](https://github.com/TheorySwampland/ising-model-cache/blob/50b67e305585cae5550b7b66f0e0ae0fdc65c13c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/quartic-current-projection.md).
No claim about the law remaining after a **physical current source
path** is made. Here an entire FK cluster is revealed, and its changed
radial boundary potential is kept exactly.

### 1.1 Radial association and domain comparison

The radial law \(\alpha_D\) satisfies the lattice condition and is
associated. An explicit derivation makes its scope transparent.
For \(i\ne j\), put
\(A_i=\sum_{u:iu\in E}J_{iu}r_u s_is_u\). Ordinary Ising GKS gives

\[
 \partial_{r_i}\partial_{r_j}\log Z_D^{\rm I}(r)
  =J_{ij}\mathbf1_{ij\in E}\langle s_is_j\rangle_r
                  +\operatorname{Cov}_r(A_i,A_j)\ge0.
 \tag{NG4}
\]

Every coefficient in the two sums defining the covariance is
nonnegative, and GKS applies to the two pair monomials. Integrating
NG4 over coordinate rectangles proves log-supermodularity. Multiplying
by the product prior preserves it. Finite product-grid FKG, followed by
approximation, proves association for the continuous radial law. For a
finite positive alphabet one simply restricts the same log-supermodular
function to its product grid. These arguments allow arbitrary
one-site product measures for which NG1 exists.

Absolute-value FKG itself is an established result: see GPPS,
[Proposition B.2 and the partition-ratio argument in Lemma 2.13](https://arxiv.org/html/2211.00319v2).
NG4 is an explicit zero-field proof suited to the cluster deletion below;
it is not a new claim of priority for radial FKG. The same radial
observation is used independently in this batch's thermal-completion
continuation.

If \(b_x\ge0\), define a suppressed radial prior
\(\rho_x^b(dr)\propto e^{-b_xr}\rho_x(dr)\). Then

\[
 \alpha_D^b(dr)
  =\frac{e^{-\sum_xb_xr_x}}{\alpha_D(e^{-\sum_xb_xr_x})}
                                  \alpha_D(dr),
 \qquad \alpha_D^b\preceq\alpha_D.
 \tag{NG5}
\]

Indeed, an increasing test and the decreasing tilt in NG5 have
nonpositive covariance under the associated \(\alpha_D\).
The conditional FK expectation of any increasing bond functional is
increasing in every \(r_x\), by ordinary FK monotonicity. Consequently
the suppressed-prior **annealed bond law** is stochastically dominated
by the original free bond law.

There is also free-domain monotonicity. For an induced subgraph
\(H\subset D\), fix \(r_{D\setminus H}=t\). If \(i\in H\), the
logarithmic derivative of
\(Z_D^{\rm I}(r_H,t)/Z_H^{\rm I}(r_H)\) is

\[
 \begin{split}
 &\sum_{j\in H:ij\in E}J_{ij}r_j
       \bigl[\langle s_is_j\rangle_{D,r_H,t}
                          -\langle s_is_j\rangle_{H,r_H}\bigr]\\
 &\hspace{12mm}+\sum_{j\notin H:ij\in E}J_{ij}t_j
                             \langle s_is_j\rangle_{D,r_H,t}\ge0.
 \end{split}
 \tag{NG6}
\]

The first difference is nonnegative by adding the omitted
ferromagnetic couplings to \(H\) and independent exterior signs;
the second sum is nonnegative by GKS. Thus the marginal of
\(\alpha_D\) on \(H\) is \(\alpha_H\) tilted by an increasing function.
Radial association gives \(\alpha_H\preceq\alpha_D|_H\).
Couple these amplitudes monotonically and use ordinary FK parameter
and domain monotonicity. With all edges outside \(H\) set to zero
on the smaller side, this proves

\[
                  \mathbb P_H\preceq\mathbb P_D.
 \tag{NG7}
\]

No lattice condition for the annealed bond density is assumed here.
NG5 and NG7 follow from the radial comparison and the conditional
ordinary FK laws.

### 1.2 The exact law outside a revealed cluster

Reveal the complete FK cluster \(C(a)=S\) and its amplitudes
\(r_S=t_S\). The inside bonds may also be revealed; their specific
values do not affect the following conclusion. All edges from \(S\)
to \(H=D\setminus S\) are closed. In NG2 they contribute exactly

\[
 \prod_{\substack{x\in S,\ y\in H\\xy\in E}}
         e^{-J_{xy}t_xr_y}
       =e^{-\sum_{y\in H}b_y r_y},
 \qquad b_y=\sum_{x\in S:xy\in E}J_{xy}t_x\ge0.
 \tag{NG8}
\]

The cluster count splits as \(k_D=1+k_H\), and all factors internal
to \(S\) are constants under this conditioning. Therefore the entire
conditional outside law is exactly the free annealed FK law on \(H\)
with the suppressed product prior \(\rho^b\). In particular its
increasing bond events are dominated by the free law on \(H\), and
then by the original free law on \(D\).

Integrating \(t_S\) gives the same domination if only the cluster
and its inside bonds are recorded. This proves a genuine cluster
deletion statement. The outside law is generally not equal to
the original free law; NG8 is its retained boundary cost.

## 2. A product bound for connections in distinct clusters

For pairs \((a_i,b_i)\), \(1\le i\le q\), let \(\mathcal E_q\) be
the event that \(a_i\leftrightarrow b_i\) for every \(i\), and that
the clusters containing the \(a_i\)'s are mutually distinct. Then

\[
 \boxed{\quad
  \mathbb P_D(\mathcal E_q)
          \le\prod_{i=1}^qG_D^s(a_i,b_i).
 \quad}
 \tag{NG9}
\]

The proof is an induction valid simultaneously for every product
radial prior in NG1. The case \(q=1\) is equality. Reveal \(C(a_1)\)
and its amplitudes. The event is impossible unless it contains \(b_1\)
and excludes every \(a_i,b_i\) with \(i\ge2\). On that event,
NG8 identifies the remaining law as another member of the same class,
on \(H=D\setminus C(a_1)\), with priors \(\rho^b\). Apply the
induction hypothesis **in that changed law**:

\[
 \mathbb P_{H,\rho^b}(\mathcal E_{q-1})
       \le\prod_{i=2}^qG_{H,\rho^b}^s(a_i,b_i)
       \le\prod_{i=2}^qG_D^s(a_i,b_i).
 \tag{NG10}
\]

The last step uses NG5--NG7 only for the individual increasing
connection events. Averaging the indicator
\(\{b_1\in C(a_1)\}\) proves NG9.

This detail matters: \(\mathcal E_q\) is not increasing. Stochastic
domination was not applied to \(\mathcal E_q\) itself. NG9 is a bound
for **distinct clusters**, and is not the generally false ordinary
BK assertion for edge-disjoint witnesses in an FK law.

All finite arguments hold for the actual quartic prior at every
coupling. At its critical free state in dimension three, the canonical
annealed FK law has no infinite cluster, as established in session 8,
QCP Proposition 6. That result was read through its complete Section 5
proof: it uses critical Gibbs mixing, the explicit FK finite-energy
bounds and infinite-cluster uniqueness. It is an inherited author
derivation. Thus all clusters meeting a prescribed finite set are
almost surely finite, and the finite formulas and NG9 pass to the
critical infinite-volume law. One may equally first truncate the
relevant cluster explorations in a large box and then exhaust it.

We now fix a sufficiently large finite \(g\), set
\(\beta=\beta_c(g)\), and work in that actual infinite-volume joint
law. Constants below may depend on this fixed \(g\); no hardening
uniformity is claimed.

## 3. The exact three-sector coloring table for \(R\)

Use the NC record

\[
 R_x=\mathfrak r\!\left(\sum_{y\sim x}s_y\right),\qquad
 \mathfrak r(N)=
 \begin{cases}
   \operatorname{sign}N,&|N|=2\text{ or }6,\\
   0,&|N|=0\text{ or }4.
 \end{cases}
 \tag{NG11}
\]

Condition on the amplitudes and FK bonds. Let
\(C_1,\ldots,C_m\) be the clusters meeting the six neighbors of \(x\),
and let \(n_i=|C_i\cap\{y:y\sim x\}|\). Then
\(n_1+\cdots+n_m=6\) and

\[
 R_x=\mathfrak r\!\left(\sum_{i=1}^m n_i\varepsilon_i\right)
     =R_x^{[1]}+R_x^{[3]}+R_x^{[5]}.
 \tag{NG12}
\]

Here \(R_x^{[q]}\) is the degree-\(q\) Fourier projection in the
independent cluster signs, with zero terms when \(m<q\).
The coefficient for a cluster subset \(A\) is exactly

\[
 2^{-m}\sum_{\varepsilon\in\{-1,1\}^m}
     \mathfrak r\!\left(\sum_i n_i\varepsilon_i\right)
                         \prod_{i\in A}\varepsilon_i.
 \tag{NG13}
\]

The complete list of integer partitions of six gives the following
finite certificate. An empty entry means zero. Within a row the
\(\varepsilon_i\)'s follow the displayed part sizes. In the last two
rows, \(e_j\) is the elementary symmetric polynomial in the indicated
unit-size cluster signs.

| Neighbor partition | \(R_x^{[1]}\) | \(R_x^{[3]}\) | \(R_x^{[5]}\) |
| --- | --- | --- | --- |
| \(6\) | \(\varepsilon_1\) | | |
| \(5,1\) | \((\varepsilon_1+\varepsilon_2)/2\) | | |
| \(4,2\) | \(\varepsilon_1\) | | |
| \(4,1,1\) | \(\varepsilon_1/2\) | \(\varepsilon_1\varepsilon_2\varepsilon_3/2\) | |
| \(3,3\) | \((\varepsilon_1+\varepsilon_2)/2\) | | |
| \(3,2,1\) | \((\varepsilon_1+\varepsilon_3)/2\) | | |
| \(3,1,1,1\) | \(\varepsilon_1/2\) | \(\varepsilon_2\varepsilon_3\varepsilon_4/2\) | |
| \(2,2,2\) | \((\varepsilon_1+\varepsilon_2+\varepsilon_3)/2\) | \(-\varepsilon_1\varepsilon_2\varepsilon_3/2\) | |
| \(2,2,1,1\) | \((\varepsilon_1+\varepsilon_2+\varepsilon_3+\varepsilon_4)/4\) | \([-\varepsilon_1\varepsilon_2(\varepsilon_3+\varepsilon_4)+(\varepsilon_1+\varepsilon_2)\varepsilon_3\varepsilon_4]/4\) | |
| \(2,1,1,1,1\), \(e_j=e_j(\varepsilon_2,\ldots,\varepsilon_5)\) | \((3\varepsilon_1+e_1)/8\) | \((-\varepsilon_1e_2+e_3)/8\) | \(3\varepsilon_1e_4/8\) |
| \(1,1,1,1,1,1\), \(e_j=e_j(\varepsilon_1,\ldots,\varepsilon_6)\) | \(3e_1/16\) | \(-e_3/16\) | \(3e_5/16\) |

NG13 evaluates each entry with finite rational arithmetic. This table
was obtained by that formula using Python through uv; no critical
simulation or fitted coefficient is involved.

Write the first sector as

\[
 R_x^{[1]}=\sum_C a_{x,C}(\omega)\varepsilon_C,
 \qquad k_{x,C}=|C\cap\{y:y\sim x\}|.
 \tag{NG14}
\]

The table, equivalently NC31--NC32, gives the pointwise facts

\[
 a_{x,C}=0\quad(k_{x,C}=0),\qquad
              0\le a_{x,C}\le\tfrac12 k_{x,C}.
 \tag{NG15}
\]

Thus this particular nonmonotone sign record has nonnegative
one-color coefficients. The upper bound is useful for all source
moments, not only its covariance with a spin.

For a source \(w\), put \(R_w^{[q]}=\sum_xw_xR_x^{[q]}\).
Different color degrees are orthogonal under the full joint law:

\[
 E[R_w^{[q]}R_u^{[p]}]=0\quad(q\ne p),\qquad
 E[R_w^{[q]}S_u]=E[R_w^{[q]}\phi_u]=0\quad(q=3,5).
 \tag{NG16}
\]

This is first conditional orthogonality of products of independent
fair colors, then averaging over amplitudes and bonds. Both \(S_u\)
and \(\phi_u\) are exactly color-linear. The auxiliary projections
\(R_x^{[q]}\) are generally not local functions of the signs alone:
their definition retains the actual cluster partition.

## 4. Every higher-color sector is a paid macroscopic null field

Let \(B_x=\{z:z\sim x\}\). For fixed bonds, a nonzero conditional
covariance between \(R_x^{[q]}\) and \(R_y^{[q]}\) requires at least
\(q\) distinct clusters each meeting both \(B_x\) and \(B_y\).
Otherwise no degree-\(q\) color monomial occurs at both points.
Conditional Cauchy--Schwarz and orthogonal projection give

\[
 |E[R_x^{[q]}R_y^{[q]}\mid r,\omega]|
  \le\mathbf1_{\{\text{at least }q\text{ distinct clusters
                                   meet both }B_x,B_y\}},
 \qquad q=3,5,
 \tag{NG17}
\]

because \(E[R_x^2\mid r,\omega]\le1\). Select one representative
of each such cluster in each six-site set. NG9 and a finite union
bound therefore give

\[
 |E[R_x^{[q]}R_y^{[q]}]|
   \le \sum_{\substack{U\subset B_x,\ V\subset B_y\\|U|=|V|=q}}
             \ \sum_{\pi:U\longrightarrow V\ {\rm bijective}}
                      \prod_{u\in U}G_g^s(u,\pi(u)).
 \tag{NG18}
\]

The actual sign infrared bound is

\[
              G_g^s(x,y)\le\frac{C_g}{1+|x-y|_\infty}.
 \tag{NG19}
\]

It follows either from the already used conditional-FK amplitude
lower bound and the physical infrared estimate, or from session 8's
QCP18 sign/physical comparison and the physical bound in
[Duminil-Copin--Panis, (1.6)](https://arxiv.org/html/2404.05700v2).
MMS is applied to the physical field, not to the effective sign action.
Consequently

\[
 \boxed{
 |E[R_x^{[3]}R_y^{[3]}]|
       \le\frac{C_g}{(1+|x-y|_\infty)^3},\qquad
 |E[R_x^{[5]}R_y^{[5]}]|
       \le\frac{C_g}{(1+|x-y|_\infty)^5}.}
 \tag{NG20}
\]

The bounds remain valid at overlapping neighborhoods by increasing
the constants. No separated-end mixing or incipient-cluster limit
has entered their proof.

### 4.1 Source rates

Let \(w_R(x)=f(x/R)\), with \(f\) Schwartz, and \(R\ge2\).
Young's inequality on \(|x-y|\le R\), and the \(\ell^1\) bound on
the complementary part, imply

\[
 \begin{split}
 E(R_{w_R}^{[3]})^2
  &\le C_g\left[\log(2+R)\|w_R\|_2^2
                          +R^{-3}\|w_R\|_1^2\right]
    \le C_{g,f}R^3\log(2+R),\\
 E(R_{w_R}^{[5]})^2
  &\le C_g\|w_R\|_2^2\le C_{g,f}R^3.
 \end{split}
 \tag{NG21}
\]

For a fixed nonzero nonnegative Schwartz shape, write
\(V_R=E S_{w_R}^2\) and \(\chi_R=V_R/\|w_R\|_2^2\).
Then

\[
 \boxed{
 0\le\frac{E(R_{w_R}^{[3]}+R_{w_R}^{[5]})^2}{V_R}
     \le C_{g,f}\frac{\log(2+R)}{\chi_R}
     \le C_{g,f}R^{-4/3}\log(2+R).}
 \tag{NG22}
\]

The last inequality uses the newly inherited actual-sign lower
bound from session 8,
[block-projection-closure.md, PC7--PC9](https://github.com/TheorySwampland/ising-model-cache/blob/50b67e305585cae5550b7b66f0e0ae0fdc65c13c/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/block-projection-closure.md).
Its proof through Section 2 was read in full: the physical
Duminil-Copin--Panis estimate is combined with infrared/MMS
susceptibility interpolation, then the actual physical/sign variance
comparison. It is an author-derived \(R^{4/3}\) lower bound,
not an assumed susceptibility exponent. The earlier OP7 bound
\(\chi_R\ge c_gR\) already suffices for vanishing in NG22.

### 4.2 All fixed moments and full fields

For \(w\ge0\), NG15 bounds the conditional first-color coefficient
by that of \(\tfrac12 S_{\operatorname{Adj}w}\). The even moments
of a Rademacher sum are polynomials with nonnegative coefficients
in the absolute values of its weights. Therefore

\[
 \|R_w^{[1]}\|_{2k}
       \le\tfrac12\|S_{\operatorname{Adj}w}\|_{2k}
       \le3\|S_w\|_{2k}.
 \tag{NG23}
\]

For signed weights use \(|w|\) in the envelope. NC4 also gives
\(\|R_w\|_{2k}\le3\|S_{|w|}\|_{2k}\). Hence both the first-color
field and its discarded part have the same Gaussian moment envelope
as the actual normalized sign field. Interpolation of NG22 with
any fixed higher moment proves

\[
 V_R^{-1/2}(R_{w_R}-R_{w_R}^{[1]})\longrightarrow0
                        \quad\text{in every fixed }L^p.
 \tag{NG24}
\]

For example, a common sub-Gaussian envelope and a normalized
second-moment bound \(\delta_R^2\) give, for \(p\ge2\),

\[
 \left\|V_R^{-1/2}(R_{w_R}-R_{w_R}^{[1]})\right\|_p
  \le C_{g,p,f}\,\delta_R^{2/p}
       [1+\log(1/\delta_R)]^{1/2-1/p},
 \quad
 \delta_R^2=C_{g,f}\frac{\log(2+R)}{\chi_R}\wedge1.
 \tag{NG25}
\]

One obtains this by splitting at a multiple of
\(\sqrt{1+\log(1/\delta_R)}\): use the second moment below
that threshold and the Gaussian tail above it. When the displayed
\(\delta_R\) has not yet become small, enlarge the constant.

For arbitrary Schwartz tests use a common positive reference bump
variance \(v_R\), as in OP59--OP60. The translated-cube bound supplies
\(\|R_{f_R}\|_p+\|R_{f_R}^{[1]}\|_p\le C_{g,p}P(f)\sqrt{v_R}\),
where \(P\) is the inherited continuous Schwartz seminorm. NG21
gives coordinatewise convergence for every \(f\), and the standard
Hermite bound \(P(e_\ell)\le C(1+|\ell|)^3\) is summable in the
oscillator norm \(\mathscr H_{-5}\). Thus, on the **same actual joint
coupling**,

\[
 v_R^{-1/2}\sum_x
       (R_x-R_x^{[1]})\delta_{x/R}
         \longrightarrow0
           \quad\text{in }L^p(\mathscr H_{-5})
           \text{ for every fixed }p<\infty.
 \tag{NG26}
\]

For \(p\ge2\), apply Minkowski to the square sum of the \(L^p\)
coordinate norms and then dominated convergence; smaller \(p\)
follow from \(L^2\). All fixed mixed Schwartz moments are unchanged
if \(R\) is replaced by \(R^{[1]}\), jointly with the sign and physical
fields, whose moment envelopes were already paid. No limiting law
is assumed to exist in this statement.

## 5. The determinant is one-cluster coefficient fluctuation

Take an everywhere-positive summable source \(w\), for example
\(w_R(x)=e^{-|x/R|^2}\). For each finite FK cluster put

\[
 W_C=\sum_{x\in C}w_x>0,\qquad
 A_C=\sum_xw_xa_{x,C},\qquad
 \Gamma_w(\omega,C)=\frac{A_C}{W_C},\qquad
 V_w=E S_w^2=E\sum_CW_C^2.
 \tag{NG27}
\]

Define a probability measure on the joint geometry and a marked
cluster by

\[
 \mathbb Q_w(dr,d\omega,C)
       =\frac{W_C^2}{V_w}\mathbb P(dr,d\omega).
 \tag{NG28}
\]

The sum over the marked cluster is understood. NG16 and conditional
coloring yield the exact identities

\[
 \begin{split}
 r_w:=\frac{E(R_wS_w)}{V_w}
       &=E_{\mathbb Q_w}\Gamma_w,\\
 \frac{E(R_w^{[1]})^2}{V_w}
       &=E_{\mathbb Q_w}\Gamma_w^2,\\
 \boxed{\quad
 \mathscr D_w
   =\operatorname{Var}_{\mathbb Q_w}(\Gamma_w)
       +\frac{E(R_w^{[3]})^2+E(R_w^{[5]})^2}{V_w}.
 \quad}
 \end{split}
 \tag{NG29}
\]

Here \(\mathscr D_w\) is precisely NC51, with its original law and
normalizer. The last two terms are nonnegative and paid by NG22.
In particular the only possible nonzero limiting determinant is
now a variance of a **one-cluster** mark. The second moment of
\(\Gamma_w\) is at most nine by NG23, but it need not be pointwise
bounded for a general source with rapidly varying tails.

Everywhere positivity only avoids a nuisance at clusters with
\(W_C=0\). For a compact positive source, the corresponding exact
identity has the additional nonnegative term
\(V_w^{-1}E\sum_{C:W_C=0}A_C^2\). The relocation below pays this
boundary contribution and gives a bounded mark for either source.

### 5.1 A bounded cluster-density mark and its spatial cost

Set \(\kappa_{x,C}=a_{x,C}/k_{x,C}\) when \(k_{x,C}>0\), and zero
otherwise. For a vertex \(z\), define the color-independent record

\[
 h_z(\omega)=\sum_{x:x\sim z}\kappa_{x,C(z)},
                      \qquad 0\le h_z\le3.
 \tag{NG30}
\]

The mark depends on how neighbors belong to global FK clusters;
it is not declared to be a local function of finitely many bonds.
Define

\[
 \overline A_C=\sum_{z\in C}w_zh_z,\qquad
 \overline\Gamma_w(C)=\overline A_C/W_C\in[0,3],
 \qquad
 \overline R_w=\sum_z w_z h_zs_z.
 \tag{NG31}
\]

Reindexing NG14 gives the exact difference

\[
 R_w^{[1]}-\overline R_w
  =\sum_C\varepsilon_C
          \sum_{z\in C}\sum_{x\sim z}
                     (w_x-w_z)\kappa_{x,C}.
 \tag{NG32}
\]

Let \(u_z=\tfrac12\sum_{x\sim z}|w_x-w_z|\). The absolute
coefficient of \(\varepsilon_C\) in NG32 is at most
\(\sum_{z\in C}u_z\). Conditional Rademacher moment comparison proves

\[
 \|R_w^{[1]}-\overline R_w\|_{2k}\le\|S_u\|_{2k}.
 \tag{NG33}
\]

For a fixed nonnegative smooth Schwartz shape at scale \(R\),
sampled first differences and the translated-cube source estimates
give

\[
 \gamma_R:=
       \frac{\|R_{w_R}^{[1]}-\overline R_{w_R}\|_2}{\sqrt{V_R}}
       \le C_{g,f}R^{-1},\qquad
 \|\Gamma_{w_R}-\overline\Gamma_{w_R}\|_{L^2(\mathbb Q_{w_R})}
       =\gamma_R
 \tag{NG34}
\]

for the everywhere-positive source. NG33 also pays every fixed
higher moment and the full Schwartz-field version of this shift.
It explicitly accounts for zero extension at a smooth compact
support; there is no sharp indicator-boundary estimate hidden in it.

Since both normalized first-color variables in NG34 have \(L^2\)
norm at most three, orthogonal projection away from \(S_w\) gives

\[
 \begin{split}
 |r_{w_R}-E_{\mathbb Q_{w_R}}\overline\Gamma_{w_R}|
       &\le\gamma_R,\\
 \left|\mathscr D_{w_R}
       -\operatorname{Var}_{\mathbb Q_{w_R}}
                        (\overline\Gamma_{w_R})\right|
       &\le6\gamma_R
          +C_{g,f}\frac{\log(2+R)}{\chi_R}.
 \end{split}
 \tag{NG35}
\]

Equivalently, without squaring errors,

\[
 \left|\sqrt{\mathscr D_{w_R}}
       -\sqrt{\operatorname{Var}_{\mathbb Q_{w_R}}
                         (\overline\Gamma_{w_R})}\right|
   \le\gamma_R+
        C_{g,f}\sqrt{\frac{\log(2+R)}{\chi_R}}.
 \tag{NG36}
\]

For compact positive sources define \(\mathbb Q_w\) only on clusters
of positive \(W_C\). The same assertions for the relocated field
hold directly, and NG33 absorbs the extra unrelocated boundary term.
The probability law NG28 remains a probability because such clusters
account for all of \(V_w\).

The already proved NC42 lower bound now has a geometric interpretation:

\[
 E_{\mathbb Q_{w_R}}\overline\Gamma_{w_R}
             \ge\frac1{32}-C_{g,f}R^{-1}
 \tag{NG37}
\]

for sufficiently large fixed \(g\) and large enough \(R\).
The one-cluster mean therefore cannot vanish. Its variance is the
unpaid part; a positive mean does not imply concentration.

## 6. Consequences for the complete physical/sign problem

NC55 can now be combined with NG36. With the exact NC coefficients,
\(v=(8g)^{-1}\), \(d_\beta>0\), and its already defined complete
error \(\Gamma_w^{\rm NC}\), one obtains

\[
 \left|
 \frac{\|m_w-c_wS_w\|_2}{\sqrt{V_w}}
 -d_\beta v^2
       \sqrt{\operatorname{Var}_{\mathbb Q_w}
                         (\overline\Gamma_w)}
 \right|
 \le\Gamma_w^{\rm NC}
     +d_\beta v^2\left[
          \gamma_R+C_{g,f}\sqrt{\frac{\log(2+R)}{\chi_R}}
                      \right]
 \tag{NG38}
\]

for the fixed-shape sources considered above. Every new term on the
right tends to zero as \(R\to\infty\) at fixed \(g\). The complete
NC error still contains \(C_Iv^3\); that fixed-strength remainder
has not been deleted.

At the common reference-bump variance, NC60--NC61 and NG26--NG34
therefore permit the second-order physical matched observable

\[
       z_{g,\beta}^{(2)}s_x-d_\beta v^2h_x(\omega)s_x
 \tag{NG39}
\]

after the two paid Laplacians are omitted. Its physical comparison
has the same complete \(O_g(v^3)\) limiting source and full-field
error as NC, while the added color and source-shift costs vanish.
This is an exact joint-coupling construction with a bounded FK mark,
not a replacement of the probability law by a pair Ising model.

There is also an exact formulation for the **entire** physical
observable, without any hardening expansion. Let

\[
 M_C=\sum_{x\in C}w_xr_x,\qquad
       \mathcal R_{C,w}=M_C/W_C
 \tag{NG40}
\]

for a nonnegative source, on the clusters with \(W_C>0\). Both
\(\phi_w=\sum_C M_C\varepsilon_C\) and
\(S_w=\sum_C W_C\varepsilon_C\) are color-linear, so

\[
 \boxed{
 c_w=\frac{E(\phi_wS_w)}{V_w}
       =E_{\mathbb Q_w}\mathcal R_{C,w},\qquad
 \frac{\inf_cE(\phi_w-cS_w)^2}{V_w}
       =\operatorname{Var}_{\mathbb Q_w}(\mathcal R_{C,w}).}
 \tag{NG41}
\]

The finite-volume identities pass by the already available source
moment bounds. For the infinite summable source, absolute convergence
and \(L^2\) follow from its physical and sign moments. NG41 is a
necessary and sufficient \(L^2\) concentration test at that source,
not merely a one-sided Poisson-energy criterion. It retains both
radial randomness and the bias toward clusters carrying large source
mass. NC58 identifies the separate conditional-sign radial contact;
NG38 resolves the leading remaining macroscopic variance into the
bounded geometric mark.

To obtain one fixed scalar field factor, its common mean and vanishing
variance must be controlled for the relevant joint Schwartz sources.
There is no assertion here that an arbitrary single positive bump
settles every signed source, or that \(\mathbb Q_w\) has a unique
limit. Critical Gibbs mixing of the unweighted state does not by
itself prove concentration under the squared-cluster-mass bias NG28.

## 7. Extension to other odd local records and remaining scope

The argument paying the higher colors is not specific to \(R\).
If \(F_x\) is a bounded odd translate of a function supported in a
fixed finite set \(K\), its color Fourier expansion contains only
odd degrees. For a fixed degree \(q\ge3\), common color monomials
require \(q\) distinct clusters meeting both \(x+K\) and \(y+K\).
NG9 and NG19 give

\[
 |E[F_x^{[q]}F_y^{[q]}]|
                  \le C_{g,F,K}(1+|x-y|)^{-q}.
 \tag{NG42}
\]

For the first sector, a flip of one cluster changes the spins in
\(C\cap(x+K)\), and thus

\[
 |a^F_{x,C}|\le
     \sum_{z\in C\cap(x+K)}\delta_{z-x}F.
 \tag{NG43}
\]

The same conditional Rademacher moment comparison bounds its source
norm by \(\mathcal A(F)\|S_{|w|}\|_{2k}\). Consequently every such
\(F\) differs from its one-color projection by a field tending to
zero in every fixed source moment and in the same full-field norm.
The conclusion also extends qualitatively to an odd quasilocal
record admitting local truncations in the summed oscillation norm:
first fix the truncation, pass \(R\to\infty\), and then remove it
using NG43 and the inherited association bound. No truncation of the
actual sign interaction is made.

For an odd spin monomial \(s_A\), this distinction is especially
explicit. Given the FK partition, it is the product of the colors
of the clusters meeting \(A\) an odd number of times. Its one-color
projection is that single color when exactly one cluster has odd
occupancy, and zero otherwise. A monomial of high spin degree can
therefore survive entirely through one large cluster. This is why
NG42 does not contradict the positive magnetic response in NC42.

The completed advance is the actual-law deletion comparison NG8,
the distinct-cluster product inequality NG9, and the resulting
vanishing of all higher color sectors. The remaining question has
become a concentration problem for one cluster's source-weighted
coefficient. The exact single-cluster identities NG29 and NG41 do
not solve it. In particular, they do not supply quartic local-IIC
uniqueness or endpoint mixing, higher-order thermal matching,
fixed-strength universality, a pure-power field normalization,
non-Gaussianity, rotational invariance or conformal covariance.

## 8. The bounded incidence correction on the actual sign space

The concurrent session-8 SN28–SN40 construction observes that a
joint-space first-color correction can be conditioned back onto the
actual sign configuration. Apply the same conditional expectation to
the bounded relocation NG30, and define

\[
 \bar h_x(s)=E[h_x(\omega)\mid s],\qquad 0\le\bar h_x(s)\le3.
 \tag{NG44}
\]

The conditional expectation can be chosen translation covariant and
even under global sign flip, because the joint law and the
color-independent incidence mark have those symmetries. Since
\(R_w\) and \(s_x\) are sign-measurable, conditional Jensen gives

\[
 \left\|R_w-\sum_xw_x\bar h_x(s)s_x\right\|_p
 \le\|R_w-\overline R_w\|_p.
 \tag{NG45}
\]

NG24–NG26 and NG33 therefore pay this replacement in every fixed
normalized source moment and in the full weighted field, on the
original sign probability space. For the positive smooth sources its
normalized \(L^2\) cost is at most
\(C_{g,f}[R^{-1}+\sqrt{\log(2+R)/\chi_R}]\).
The exact second-order matching NG39 may consequently use
\(z_{g,\beta}^{(2)}s_x-d_\beta v^2\bar h_x(s)s_x\), with the
same complete \(O_g(v^3)\) remainder and vanishing added costs.
For the mean observable this follows directly by conditioning its
joint-space estimate; the physical field retains its already paid
conditional amplitude noise.

The new coefficient is bounded and even, but it is not asserted local
or to have a finite summed coordinate-oscillation norm. It remains a
configuration-dependent coefficient, not a common scalar. The exact
cluster-variance questions in NG29 and NG41 are unchanged.

## Sources and provenance

- [NC](nonlinear-observable-correctors.md), especially NC10, NC31--NC32,
  NC42, NC51--NC61: the actual nonlinear record, its magnetic
  lower bound, complete second-order reduction and source moments.
- [OP](observable-projection-energy.md), OP59--OP60, and
  [QT](quartic-transfer.md): translated-cube, oscillation and
  full-Schwartz-field estimates. Their unchanged proofs are inherited.
- Session 8 at
  [50b67e30](https://github.com/TheorySwampland/ising-model-cache/commit/50b67e305585cae5550b7b66f0e0ae0fdc65c13c),
  quartic-current-projection.md, Sections 1--5 and QCP18--QCP24:
  exact annealed FK law, actual sign/physical comparison and no
  infinite critical FK cluster; and block-projection-closure.md,
  Sections 1--2, PC4--PC9: the actual-sign susceptibility lower bound.
  These were read in the scopes specified above and remain author
  derivations. No current-IIC or current-path residual theorem is
  imported.
- D. G. Kelly and S. Sherman,
  [General Griffiths' inequalities on correlations in Ising ferromagnets](https://doi.org/10.1063/1.1664600),
  J. Math. Phys. **9** (1968), 466--484: ordinary Ising GKS used
  in NG4 and NG6.
- C. M. Fortuin, P. W. Kasteleyn and J. Ginibre,
  [Correlation inequalities on some partially ordered sets](https://doi.org/10.1007/BF01651330),
  Commun. Math. Phys. **22** (1971), 89--103: lattice-condition
  association and ordinary FK monotonicity.
- T. Gunaratnam, C. Panagiotis, R. Panis and F. Severo,
  [Random tangled currents for \(\varphi^4\)](https://arxiv.org/html/2211.00319v2),
  Proposition B.2 and Lemma 2.13: established radial FKG and
  partition-ratio comparisons; critical uniqueness/mixing is the
  primary input in session 8's no-infinite-cluster proof.
- H. Duminil-Copin and R. Panis,
  [New lower bounds for the (near) critical Ising and \(\varphi^4\)
  models' two-point functions](https://arxiv.org/html/2404.05700v2),
  (1.6), its MMS footnote and Theorem 1.3: physical infrared and
  susceptibility inputs, with their quartic scope retained.

All new geometric identities and bounds are derived in the note.
The eleven-row table is a complete finite rational certificate;
there is no independent audit of the inherited research inputs.
The concurrent session-8 note linked at the opening is credited for
the matching cluster argument and the sign-space projection used in
NG44–NG45; its remaining scalar-matching boundary is the same one
retained here.

