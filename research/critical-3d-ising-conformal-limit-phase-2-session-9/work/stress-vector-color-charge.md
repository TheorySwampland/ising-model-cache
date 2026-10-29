# Signed FK color charges of the radius-two stress vector

Date: 2026-10-28 (America/Los_Angeles). Tenth exploration batch, starting from
`main@0b0279a3e709174b94e363dde490f7096df736fb`; the preceding
own-unit publication is `b2c4eaf1`. These are exploratory author
derivations, without independent certification or a literature-priority
claim. The inherited original critical law and magnetic normalization
are unchanged.

**Eleventh-batch continuation.** [Local current dipoles](stress-vector-current-dipole.md)
give a different signed original-law representation, with uniform
count-mark moments and a paid source-collision collar. Its exact
divergence-plus-three-difference decomposition retains a nonzero
algebraic defect and is compatible with the witnesses here. It does
not infer cancellation from spatial or color symmetry.

## 1. What the spatial antisymmetry does and does not cancel

The explicit vector in [the chain-defect reduction][vd] is

\[
\mathcal A_j=V_{j,3}-\kappa V_{j,5},\qquad
V_{j,k}(u)=\frac12\sum_{\substack{A\subset N\\|A|=k}}
\sum_{v\in A}
(\sigma_{u+v+e_j}-\sigma_{u+v-e_j})
\prod_{w\in A\setminus\{v\}}\sigma_{u+w},
\quad N=\{\pm e_1,\pm e_2,\pm e_3\},
\tag{VQ1}
\]

where \(\kappa=2\tanh^2(2\beta_c)/(1+\tanh^2(2\beta_c))\in(0,1)\).
Its fifth FK-color sector is already paid in the enhanced magnetic
response by [the color reduction][vc]. This note explores whether the
remaining colors acquire an additional source gradient directly from
VQ1.

There is an exact signed relation between the three color degrees,
but it is a transfer of charge between degrees, not neutrality in
each degree. A positive-probability local bond event gives first-color
charge \(2\). On a finite torus, an isolated three-site cluster gives
the full spatial color-charge totals

\[
\boxed{(S_1,S_3,S_5)=(-1,\ 1+3\kappa,\ -3\kappa).}
\tag{VQ2}
\]

Thus even summing over all lattice centers does not turn the first or
third color into a universal lattice difference. The original parity
sum has a still simpler one-edge obstruction. These statements rule
out particular exact cancellation mechanisms. They do not rule out
signed cancellation after averaging the critical bond law, a
contact-plus-difference representation, or a descendant limit.

The note also gives an entire signed source-attachment formula for
the remaining first and third colors. It isolates the kernel that
would need a new estimate, without amplifying any qualitative odd
matching error.

The companion [retained-source color bridge](fk-color-retained-source.md)
pays the passage of all actual sectors into the nonlinear retained
mean source. That source-transfer result uses covariance and the full
vector identity; it does not require the per-bond neutrality excluded
here.

## 2. The exact subset-toggle identity

Work first on a finite free graph large enough to contain the record,
or on a sufficiently large even torus for the algebraic statements
below. Let \(\omega\) be the physical FK bonds, \(C(x)\) the cluster of
\(x\), and \(\varepsilon_C\) its fair color under the original
zero-field Edwards--Sokal law. For a finite set \(B\) of cluster labels,
write \(\varepsilon_B=\prod_{C\in B}\varepsilon_C\).

For \(v\in N\), put

\[
M_{u,v}=E_2(N(u)\setminus\{u+v\})
       -\kappa E_4(N(u)\setminus\{u+v\}),\qquad
M_{u,v}=\sum_{|B|\in\{0,2,4\}}m_{u,v,B}(\omega)\varepsilon_B.
\tag{VQ3}
\]

Here \(E_r(S)=\sum_{A\subset S,|A|=r}\sigma_A\). The coefficients
are the fixed fair-color Walsh coefficients of this five-site even
record. They are not recomputed under a magnetic field. Combining
monomials with the same cluster-label set can only reduce the absolute
coefficient sum, so

\[
\sum_B|m_{u,v,B}|\le 10+5\kappa.
\]

Set \(a=C(u+v+e_j)\) and \(b=C(u+v-e_j)\), with their dependence on
\(u,v\) understood. Multiplication by a cluster sign toggles its label.
Consequently

\[
\boxed{
\mathcal A_j(u)
=\frac12\sum_{v\in N}\sum_{|B|\in\{0,2,4\}}
m_{u,v,B}
\big(\varepsilon_{B\mathbin\triangle\{a\}}
     -\varepsilon_{B\mathbin\triangle\{b\}}\big).}
\tag{VQ4}
\]

If the two moved sites belong to the same physical cluster, their
contribution vanishes exactly. Otherwise, the two terms can have
different color degrees: an endpoint already in \(B\) lowers the
degree by one, and an endpoint outside \(B\) raises it by one.
Writing

\[
\mathcal A_j^{[q]}(u)=\sum_{|L|=q}a_{u,L}\varepsilon_L,
\qquad q=1,3,5,
\]

VQ4 gives the fully signed coefficient formula

\[
a_{u,L}=\frac12\sum_{v,B}m_{u,v,B}
\big(\mathbf1_{\{L=B\triangle\{a\}\}}
    -\mathbf1_{\{L=B\triangle\{b\}\}}\big),
\qquad
\sum_L|a_{u,L}|\le60+30\kappa\le90.
\tag{VQ5}
\]

All labels in this formula meet the fixed radius-two support, although
their equalities can depend on remote physical bonds.

Define the net coefficient in each color degree by
\(s_q(u,\omega)=\sum_{|L|=q}a_{u,L}\), and define

\[
Q_r(u,\omega)=\frac12\sum_{v\in N}\sum_{|B|=r}m_{u,v,B}
       \big(\mathbf1_{\{a\in B\}}-\mathbf1_{\{b\in B\}}\big),
\qquad r=2,4.
\]

Counting whether a label is removed or added in VQ4 proves

\[
\boxed{s_1=Q_2,\qquad s_3=-Q_2+Q_4,\qquad s_5=-Q_4.}
\tag{VQ6}
\]

Thus \(s_1+s_3+s_5=0\) pointwise, as also follows by assigning every
cluster color \(+1\) in VQ1. There is no corresponding conclusion
that \(s_1\) or \(s_3\) vanishes separately.

## 3. Why the toggle is not automatically a source gradient

For a nonnegative site field \(h\), write
\(T_C=\sum_{x\in C}h_x\) and \(r_C=\tanh T_C\). Conditional on the
physical bonds in the actual magnetic law, the colors are independent
with these means. Set \(r_B=\prod_{C\in B}r_C\). For distinct labels
\(a,b\), the field average of the toggle in VQ4 is exactly

\[
r_{B\triangle\{a\}}-r_{B\triangle\{b\}}
=\begin{cases}
(r_a-r_b)r_B,&a,b\notin B,\\
(r_b-r_a)r_{B\setminus\{a,b\}},&a,b\in B,\\
(1-r_ar_b)r_{B\setminus\{a\}},&a\in B,\ b\notin B,\\
-(1-r_ar_b)r_{B\setminus\{b\}},&a\notin B,\ b\in B.
\end{cases}
\tag{VQ7}
\]

The crossing cases in the last two lines produce the charge transfer
in VQ6. In particular a degree-two \(B\) produces a linear magnetic
term, and a degree-four \(B\) produces a cubic term; neither carries
a difference between nearby source values.

Even the first two lines contain differences of total cluster
sources, not differences of the site profile at the two moved
vertices. A constant site field gives \(T_C=h|C|\) on a finite
cluster, which can differ between two nearby clusters. Replacing
\(r_a-r_b\) by a site-source gradient would therefore require an
additional transport or signed averaging argument.

For signed or complex fields the underlying identity is the entire
sinh/cosh expression in Section 6. No division by a possibly zero
complex cosh, and no ferromagnetic inequality under a signed tilt,
is needed. VQ7 is used only as an exact algebraic description in the
positive-field experiment.

## 4. A local edge witness, also valid for the parity sum

Fix \(u=0\), write \(e=e_j\), and let
\(T=N\setminus\{e,-e\}\), the four transverse neighbors. The support
of VQ1 is \(S=N\cup(N+e)\cup(N-e)\). Impose the finite bond event
that \(\{0,e\}\) is open and every other edge incident to \(S\) is
closed. It has positive probability under the original FK law at
every finite positive coupling. Within the support the sole
nonsingleton cluster is \(K=\{0,e\}\).

A cubic monomial has color degree one precisely when it contains
both vertices of \(K\). Its moved site must be \(0\), and the
undifferentiated star must contain \(e\). The differentiated
neighbor is therefore \(-e\), moved by \(+e\); choosing the remaining
neighbor \(w\in T\) gives coefficient \(+1/2\). There is no quintic
first-color monomial, since a single identified pair lowers degree
five only to three. Hence on this event

\[
\boxed{\mathcal A_j^{[1]}(0)=\frac12\sum_{w\in T}\varepsilon_{C(w)},
\qquad s_1(0,\omega)=2.}
\tag{VQ8}
\]

For the quintic sector, the affected monomials use the same moved
site and the neighbor \(e\), followed by three of the four transverse
neighbors. Their total coefficient in \(V_{j,5}\) is also \(2\).
Before identifying the pair, the coefficient sum of each
\(V_{j,k}(0)\) is zero. Thus the complete charge vector is

\[
\boxed{(s_1,s_3,s_5)=(2,\ -2(1+\kappa),\ 2\kappa).}
\tag{VQ9}
\]

For example, a field equal to \(h>0\) on \(S\) gives the conditional
first-color source response
\(2\tanh h\prod_C\cosh T_C>0\). The source is constant at every
marked site and on its isolated cluster. This precludes an exact
per-bond representation whose response is forced to vanish whenever
the near-support source is constant. Reflection of the bond event
can cancel its contribution after averaging; VQ8 makes no claim
about that averaged response.

The same event supplies a spatial obstruction for the actual parity
mask. Take an even torus of side at least ten, with only the edge
\(\{0,e\}\) open, and let \(I\) contain \(0\). A monomial centered on
\(I\) that uses both vertices of \(K\) must move the even vertex
\(0\) and leave the odd vertex \(e\) in the star. Its differentiated
neighbor must again be \(-e\). The only common nearest neighbor of
\(-e\) and \(e\) is \(0\), so only the center \(u=0\) contributes
such a contraction. It follows that

\[
\left(\sum_{u\in I}s_1(u,\omega),
      \sum_{u\in I}s_3(u,\omega),
      \sum_{u\in I}s_5(u,\omega)\right)
=(2,-2(1+\kappa),2\kappa).
\tag{VQ10}
\]

In particular the first, third, and combined first-plus-third
observables cannot be universal finite sums of
parity-preserving lattice differences on the joint spin/bond space:
such a sum would telescope on this torus for every assignment of
the cluster colors, whereas evaluating these sector sums at all
colors \(+1\) gives nonzero values.

## 5. The obstruction survives summation over both parities

The one-edge example has zero total first-color charge when both
parities are included. The following three-site example rules out
an automatic repair by that averaging.

Fix \(k\ne j\) and put \(K=\{0,e_j,e_k\}\). On an even torus of side
at least ten, open exactly the two edges from \(0\) to \(e_j,e_k\)
and close all other edges. Thus \(K\) is the only nonsingleton
physical cluster. This is an allowed, positive-probability finite
FK configuration.

Here is a short algebraic count of all spatial coefficients. For
real indeterminates \(t_x\), use the multilinear expressions VQ1 and
write

\[
G_r(t)=\sum_u V_{j,r}(u;t)=\sum_u\mathsf T_jE_r(u;t),
\qquad \mathsf T_j=\sum_xD_jt_x\,\partial_{t_x}.
\]

On the torus \(G_1=G_2=0\). For \(G_1\) this is telescoping. For
\(G_2\), if \(A\) is the nearest-neighbor adjacency convolution,

\[
\sum_uE_2(u;t)=\frac12\langle t,(A^2-6\mathrm{Id})t\rangle,
\qquad
G_2(t)=\langle D_jt,(A^2-6\mathrm{Id})t\rangle=0.
\tag{VQ11}
\]

The last equality uses that \(D_j\) is skew-adjoint and commutes
with the symmetric convolution \(A^2-6\mathrm{Id}\).

For the six-neighbor elementary symmetric polynomial,

\[
E_r(t+c)=\sum_{s=0}^r {6-s\choose r-s}c^{r-s}E_s(t).
\]

Since \(D_j(t+c)=D_jt\), applying \(\mathsf T_j\), summing, and using
VQ11 gives

\[
G_3(t+c)=G_3(t),\qquad
G_5(t+c)=G_5(t)+2cG_4(t)+3c^2G_3(t).
\tag{VQ12}
\]

Write \(G_r(t)=\sum_{|Q|=r}g_{r,Q}t_Q\). No sites collide in these
monomials: the moved site has the opposite lattice parity from all
undifferentiated sites. Comparing the degree-two and degree-three
coefficients of VQ12 with \(c=1\) gives

\[
\sum_{Q\supset B}g_{3,Q}=0\quad(|B|=2),\qquad
\sum_{Q\supset B}g_{5,Q}=0\quad(|B|=2),\qquad
\sum_{Q\supset B}g_{5,Q}=3g_{3,B}\quad(|B|=3).
\tag{VQ13}
\]

For the particular triple \(K\), its two odd vertices are
\(e_j,e_k\), so the moved vertex is \(0\). Their possible star
centers are \(0\) and \(e_j+e_k\). At center zero the unique allowed
term differentiates \(-e_j\) towards \(0\), leaving \(e_j,e_k\),
and has coefficient \(+1/2\). At center \(e_j+e_k\), moving to zero
would differentiate the vertex \(e_j\) that must remain in the
monomial. Thus

\[
g_{3,K}=\frac12.
\tag{VQ14}
\]

If \(r_Q=|Q\cap K|\), a cubic monomial has first color precisely
when \(r_Q\ge2\). Because \(|K|=3\),
\(\mathbf1_{\{r_Q\ge2\}}={r_Q\choose2}-2{r_Q\choose3}\).
Summing this identity with the coefficients and using VQ13--VQ14
shows

\[
\sum_Qg_{3,Q}\mathbf1_{\{r_Q\ge2\}}
=\sum_{\substack{B\subset K\\|B|=2}}\sum_{Q\supset B}g_{3,Q}
 -2g_{3,K}=-1.
\]

The remaining cubic charge is \(+1\), since \(G_3(\mathbf1)=0\).
A quintic monomial has third color exactly when \(r_Q\ge2\), fifth
color otherwise, and cannot have first color for this three-site
cluster. The same count gives

\[
\sum_Qg_{5,Q}\mathbf1_{\{r_Q\ge2\}}
=0-2\sum_{Q\supset K}g_{5,Q}
=-6g_{3,K}=-3.
\]

Its fifth charge is therefore \(+3\). Combining the cubic and
quintic records proves VQ2. In particular the first-color,
third-color, and combined low-color spatial sums take respectively
\(-1\), \(1+3\kappa\), and \(3\kappa\) at all colors \(+1\).
All are nonzero at the actual positive critical coupling.

This excludes a universal finite spatial-divergence identity for
these joint observables, including one using both lattice parities.
The statement concerns identities compatible with finite-volume
periodization. It does not exclude a probabilistically defined
infinite-volume corrector, and it does not convert a positive
finite-volume bond probability into a lower bound on the scaling
response. The fifth sector itself illustrates why these distinctions
matter: it has a nonzero torus charge and nevertheless has a paid
vanishing enhanced magnetic response.

## 6. An exact entire first-/third-color source interface

Return to the original infinite-volume critical free state, obtained
by the same finite-free-volume procedure as in [the color note][vc].
Let

\[
X_R(z)=b_R\sum_yH_z(y/R)\sigma_y,\qquad
H_z=\sum_{\ell=1}^nz_\ell f_\ell,
\qquad T_C=b_R\sum_{y\in C}H_z(y/R),
\qquad \Theta_C=\int_0^1\cosh(sT_C)\,ds.
\]

The functions \(f_\ell\) are fixed real Schwartz tests and \(z\) lies
in a compact complex set. Thus \(\sinh T_C=T_C\Theta_C\), including
at \(T_C=0\). Let \(\phi_0\) denote the original physical-bond
marginal. For an ordered tuple \(\mathbf y=(y_1,\ldots,y_q)\), set
\(B(\mathbf y)=\{C(y_1),\ldots,C(y_q)\}\), and define

\[
\begin{split}
\mathcal K^q_u(\mathbf y;z)
=\mathbb E_{\phi_0}\Big[&
\mathbf1_{\{|B(\mathbf y)|=q\}}a_{u,B(\mathbf y)}
\prod_{C\in B(\mathbf y)}\Theta_C
\prod_{D\notin B(\mathbf y)}\cosh T_D\Big].
\end{split}
\tag{VQ15}
\]

The coefficient is defined to be zero if a selected cluster does not
meet the record. All coefficients are the signed ones in VQ5.
Expanding the selected sinh factors by \(\sinh T_C=T_C\Theta_C\)
gives the exact formula

\[
\boxed{
\mathbb E_0[\mathcal A_j^{[q]}(u)e^{X_R(z)}]
=\frac{b_R^q}{q!}\sum_{y_1,\ldots,y_q}
\prod_{i=1}^q H_z(y_i/R)\,
\mathcal K^q_u(y_1,\ldots,y_q;z).}
\tag{VQ16}
\]

The factor \(q!\) counts the orderings of the distinct selected
clusters. This is an entire formula without tanh denominators.
At zero source, the kernel is also the exact lowest nonvanishing
magnetic moment:

\[
\mathcal K^q_u(\mathbf y;0)
=\mathbb E_0[\mathcal A_j^{[q]}(u)
                 \sigma_{y_1}\cdots\sigma_{y_q}].
\]

Indeed a product of only \(q\) spins can match a degree-\(q\) color
monomial only if all \(q\) physical clusters are distinct.

For the parity mask and a source-weighted Schwartz test \(g\), VQ16
reduces the remaining enhanced response to the signed expression

\[
\begin{split}
&\mathbb E_0\left[Rb_R\sum_{u\in I}g(u/R)
 (\mathcal A_j^{[1]}(u)+\mathcal A_j^{[3]}(u))e^{X_R(z)}\right]\\
&=Rb_R^2\sum_{u\in I,y}g(u/R)H_z(y/R)\mathcal K^1_u(y;z)\\
&\quad+\frac{Rb_R^4}{6}
\sum_{u\in I,y_1,y_2,y_3}g(u/R)
\prod_{i=1}^3H_z(y_i/R)\mathcal K^3_u(\mathbf y;z).
\end{split}
\tag{VQ17}
\]

The omitted fifth-color response is \(O(R^{-1})\) by VC1.
Fixed source derivatives of VQ16--VQ17 are legitimate on enlarged
compact complex source sets. At each fixed mesh, Schwartz sources
are absolutely summable; bounded color coefficients and the
original exponential envelope justify the finite-profile and
free-volume limits exactly as in VC7--VC11.

A reflection in the \(j\) coordinate reverses the sign of these
kernels while reflecting their marked sites and the entire source.
It does not yield a bounded microscopic difference in an attachment
coordinate for a fixed, arbitrary source. Such a difference, with a
summable kernel controlled at the scale of the positive
complete-cluster-deletion estimate, would pay the desired additional
source derivative by summation by parts. VQ6--VQ14 show that this
cannot follow from a universal per-bond neutrality or finite
spatial-divergence identity. A signed bond-averaged estimate or an
additional contact relation remains the precise missing step.

## 7. A paid unamplified consequence, with its limitation

There is a useful response statement for the first-color projection
that does not assert its locality. For any fixed bounded local odd
record \(F\), VC11 divided by \(R\) gives, for every odd \(q\ge3\),

\[
\sup_{z\in K}\left|
\mathbb E_0\left[b_R\sum_x\eta_{R,x}g(x/R)F_x^{[q]}e^{X_R(z)}\right]
\right|
\le C_{F,g,K,M}
\left(\frac{\chi(R)}{R^3}\right)^{(q-1)/2}.
\]

Only finitely many degrees occur. Since \(\chi(R)\le CR^2\), summing
them proves

\[
\boxed{
\mathbb E_0\left[b_R\sum_x\eta_{R,x}g(x/R)
(F_x-F_x^{[1]})e^{X_R(z)}\right]
=O\!\left(\frac{\chi(R)}{R^3}\right)=O(R^{-1}).}
\tag{VQ18}
\]

This includes arbitrary bounded masks and all fixed source
derivatives. Consequently the first-color projection inherits the
ordinary magnetic source matching of its original local record,
with the additional explicit error in VQ18. The full-spin conditional
projection of VC15--VC16 gives the same statement as a spin-source
functional. It remains possibly nonlocal; no oscillation bound,
local contact identity, or strong field convergence follows.

For the vector \(\mathcal A_j\), whose ordinary scalar amplitude is
zero, VQ18 still supplies no enhanced disappearance: multiplying
ordinary qualitative matching by \(R\) would retain the unpaid
\(R\,o(1)\), and its explicit third-color error becomes
\(O(\chi(R)/R^2)\). This note does not make that multiplication.

The new conclusions are the signed color-transfer identity, the
local and spatial obstruction witnesses, the exact low-color
source-attachment interface, and the unamplified response
inheritance. No critical exponent, changed-law ferromagnetic
inequality, or improvement of the remaining enhanced signed
response is asserted.

## Inputs and provenance

- [Boolean chain-defect reduction][vd], VD13--VD19: the exact
  radius-two polynomial and \(0<\kappa<1\); VD21--VD28: the
  derivative-enhanced magnetic obligation.
- [Fifth-color reduction][vc], VC2, VC7--VC12, VC15--VC16: fixed
  original color projections, the entire positive-source envelope,
  the M0 budget \(b_R^2R^3\chi(R)\le C_M\), and the precise scope of
  full-spin projection. Its complete-cluster-deletion input is
  credited there to session 7's sign-score-response note.
- [Quasilocal odd matching][qm]: ordinary original magnetic response
  matching, used only in the unamplified consequence after VQ18.

The small bond examples were found by finite rational enumeration of
the new coefficient question. VQ8--VQ14 give complete algebraic
counts independent of that computation. No independent review of
previous proofs was undertaken.

[vd]: stress-vector-chain-defect.md
[vc]: stress-vector-color-reduction.md
[qm]: quasilocal-odd-matching.md
