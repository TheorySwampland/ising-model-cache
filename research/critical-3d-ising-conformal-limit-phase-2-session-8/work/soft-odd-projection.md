# Fixed-strength odd projection for the resolvent model

Date: 2026-10-28, America/Los_Angeles. Sixth exploration batch.
Starting repository revision: `c2dee357a8aec69ab20467a588e44bd14622b964`.
Status: author derivations, with inherited inputs identified explicitly;
not independently reviewed or formally certified. No literature novelty
claim is made.

## 1. Result and its model boundary

The local-current argument behind the original-model odd projection can
be extended to the **actual critical resolvent pair model** introduced
in session 7. The proof below pays the infinite interaction range: a
backbone need not visit a geometric boundary, so a boundary-vertex sum
is replaced by an entry-edge sum. Critical FK continuity then handles
the remaining loop clusters. The extension is at each fixed coupling;
it supplies no uniform mixing rate as the coupling varies.

Consequently every fixed odd quasilocal observable with summable
coordinate oscillations in this pair model has a scalar spin-field
projection. Applied to its local Gaussian representation, this proves
a previously unpaid conversion: the Gaussian physical field and its
**actual sitewise sign**, as well as the latent Ising labels, have the
same variance-normalized field up to positive constants. The sitewise
sign coefficient differs from the latent-label coefficient by
`O(exp(-c g))` for the small-`1/g` family.

The actual quartic sign marginal is a different, multispin law. Nothing
below identifies its fixed-`g` projection. Sections 8–9 locate two
specific issues in trying to pass through a Griffiths–Simon
approximation. The ordinary parity-insertion constants diverge for the
actual majority observable of the quartic clone block. Conversely, in
the direct quartic current expansion the insertion converting a
physical endpoint to a sign endpoint is **bounded**. Thus an unbounded
sign insertion is not the essential obstruction when the physical
current is used as reference; a three-dimensional mixing/IIC theorem
for that moment-weighted current remains missing from this argument.

The prescribed NN Ising conformal limit, its normalization by a fixed
pure power, and fixed-strength quartic/NN universality remain open.

## 2. Frozen inputs and notation

The following are dependencies, not new claims proved by this note.

* [Session 7, reflection-positive-pair-family.md][RP], especially
  RP6–RP10, RP17, RP22, Section 5.1, and RP35–RP36, gives the actual
  resolvent pair law, its critical continuity, spatial MMS inequalities,
  positive coordinate transfer spectra, and the sliding infrared bound.
  We use its author-proof status without promoting it to an externally
  established theorem.
* [Phase 1, local-odd-projection.md][LO], frozen at
  `TheorySwampland/ising-model@ad44e35149b82033b1705c47aabe30227b469c73`,
  supplies the bounded parity-insertion argument for the original NN
  model. Its underlying primary current input is [Panis][P], Theorems
  2.5 and 3.1. Those stated theorems concern NN Ising; they are **not**
  cited as a theorem about the resolvent interaction.
* [The frozen odd convex-comparison note][LC], Sections 1–4, proves its
  finite-volume inequalities on every zero-field ferromagnetic Ising
  graph. Therefore its moment and covariance bounds apply to the
  present positive pair law. [Session 9, quasilocal-odd-matching.md][QM]
  gives the law-independent truncation argument in the summable
  oscillation norm.
* [Duminil-Copin–Tassion][DT], Section 2.1 and the comment before
  Proposition 2.2, applies to summable translation-invariant positive
  pair interactions, including infinite range. Its finite-size
  criterion is used in Section 3.1.

Fix a sufficiently small positive `tau`, put `g=1/tau`, and use the
parameters of RP:
\[
 a_\tau=1-3\tau/8,\qquad
 q=q_\tau=\frac{\beta_I\tau}{8a_\tau},\qquad
 \lambda_\tau=\frac{a_\tau}{q},\qquad
 C=(I-qA)^{-1},\qquad Z=\sum_yC_{0y}=\frac1{1-6q}.
 \tag{SO1}
\]
Here `A` is NN adjacency on `Z^3`. The critical coupling is the actual
`beta_R(tau)` of the linear-temperature pair family
\[
 j_{xy}=\beta_R(\tau)\lambda_\tau C_{xy},\qquad x\ne y.
 \tag{SO2}
\]
Write `mu_R` for its unique critical state, `s_x` for its Ising labels,
`G(x)=mu_R(s_0s_x)`, and
`chi_r=sum_{x in B_r}G(x)`, where `B_r={|x|_infty<=r}`.
The `j`'s already include inverse temperature. They have a positive NN
backbone and an exponential tail. In particular, for some `kappa>0`,
\[
 \sum_z e^{\kappa|z|_\infty}j_{0z}<\infty,
 \qquad
 \sum_{u\in B_r,v\notin B_r}j_{uv}\le C_j(1+r)^2.
 \tag{SO3}
\]
For the second inequality count, for each displacement `z`, the sites
of `B_r` whose translate exits the box. Their number is at most
`C(1+r)^2 |z|_1`; then sum the first moment of `j`.

For an odd spin function `O`, set
\[
 \delta_iO=\frac12\sup_s|O(s^{i,+})-O(s^{i,-})|,
 \qquad \mathcal A(O)=\sum_i\delta_iO.
 \tag{SO4}
\]
All unspecified constants below may depend on the fixed pair model.
The final exponential bound on a particular coefficient will be
uniform for sufficiently small `tau`; the current mixing scales will
not be asserted uniform.

## 3. The covariance inputs really imply regular scales here

This section verifies the inputs used in the current proof rather than
applying a stated NN theorem to another interaction.

### 3.1 A critical lower bound with the long edges retained

The general-pair finite-size criterion in DT gives, for every finite
`B` containing the origin,
\[
 1\le\sum_{u\in B,v\notin B}
       \tanh(j_{uv})\,\langle s_0s_u\rangle_{B}
 \le\sum_{u\in B,v\notin B}j_{uv}G(u).
 \tag{SO5}
\]
The finite covariance is that of the restriction of the *infinite
pair interaction* to `B`. This use of DT does not involve RP's fresh
auxiliary-box covariance `C_B`.

Let `x` have `|x|_infty=r`, and choose `L=8r`, increasing the constant
if needed for small `r`. For `u in B_{L/2}`, the sum of couplings from
`u` to `B_L^c` is exponentially small. For the other `u in B_L`, MMS
gives `G(u)<=G(x)`: indeed `|u|_infty>=4r>=|x|_1` and the usual axis
sandwich applies. SO3 and SO5 imply
\[
 1\le C L^3e^{-cL}+CL^2G(x).
\]
Absorb the exponential term for large `r` and use positivity on the
remaining finitely many sites. Thus
\[
 \boxed{\frac{c}{(1+|x|_\infty)^2}\le G(x)
              \le\frac{C}{1+|x|_\infty},\qquad
          cr\le\chi_r\le Cr^2.}
 \tag{SO6}
\]
The upper bound and the sliding relation
\[
 \chi_R\le C(R/r)^2\chi_r\qquad(R\ge r\ge1)
 \tag{SO7}
\]
are RP22. No exponent for the model has been assumed.

### 3.2 The gradient estimate uses the latent observable's spectrum

For fixed transverse displacement `v`, the sequence
`G(ne_1)+G(ne_1+v)` is a positive mixture of `t^n`, `0<=t<=1`.
To see the applicability of RP's transfer construction, use bounded
multiplication by `m(z_0)+m(z_v)` on a transverse slice, where
`m(z)=tanh(sqrt(beta_R lambda_tau) z)`. Conditional independence of
the labels given the Gaussian variables adds only a nonnegative
contact at `n=0`. This is an allowed mass at `t=0`. Thus the same
log-convexity holds for the **label** covariance; no equality `s=z`
is used.

Here is the numerical part of the gradient argument. Put
`u_n=G(ne_1)`, `v_n=G(ne_1+v)`, and `w_n=u_n+v_n`. Log-convexity gives
\[
 \frac{w_{n+1}}{w_n}\ge
    1-\frac{2}{n}\log\frac{w_{\lfloor n/2\rfloor}}{w_n}.
\]
MMS gives `0<=v_n<=u_n` and `u_{n+1}<=u_n`; hence
\[
 v_n-v_{n+1}\le
       \frac{C}{n}u_n\log\frac{2u_{\lfloor n/2\rfloor}}{u_n}.
 \tag{SO8}
\]
Coordinate/diagonal MMS comparisons bound a displacement in another
coordinate by a fixed number of displacements in a maximal coordinate.
In particular, whenever
\[
 G(Kr e_1)\ge c_0G(r e_1/K)
 \tag{SO9}
\]
for a fixed sufficiently large geometric `K`, every nearest-neighbor
gradient in `Ann(r/2,8r)` is at most `C(c_0)G(x)/r`. Summing along
paths within a slightly larger annulus yields the corresponding
relative Lipschitz estimate. These are exactly the spectral/MMS
steps in ADC Proposition 5.9; neither the interaction range nor an
Ising-valued transfer variable enters this numerical deduction.

### 3.3 There are arbitrarily many separated regular scales

For clarity, the properties needed below are the following, with fixed
positive constants `c_0,C_0`:

1. Covariances at points of `Ann(r/2,8r)` are comparable within `C_0`.
2. On that annulus, `|G(u)-G(v)|<=C_0 |u-v|G(u)/r`.
3. `chi_{2r}-chi_r>=c_0 chi_r`.
4. `G(v)<=G(u)/2` if `u in B_r` and `v outside B_{C_0r}`.

These are the four regular-scale properties in Panis Definition 5.2,
with harmless enlargements of fixed geometric constants. The proof of
their abundance can be given directly from SO6–SO9. Choose a fixed
large `K` and then a much larger fixed dyadic `T`. Call a dyadic scale
`r` good when
\[
 \chi_{Tr}\ge\chi_{Kr}+\chi_r.
 \tag{SO10}
\]
At a good scale, MMS and SO10 give
\[
 |\operatorname{Ann}(Kr,Tr)|G(Kr e_1)
       \ge\chi_r
       \ge |B_{r/(3K)}|G(r e_1/K),
 \tag{SO11}
\]
after increasing `K` once to cover dimension-dependent factors.
Thus SO9 holds with a fixed positive constant. This proves properties
1–2. The same estimate bounds `G` on `Ann(r,2r)` below by
`c chi_r/r^3`, proving property 3. Finally SO7 and MMS give
`G(v)<=C chi_r/(Rr^3)` for `|v|_infty>=Rr`; SO11 bounds
`G(u)>=c chi_r/r^3` for `u in B_r`. Large fixed `R` proves property 4.

There are as many such good scales as the mixing proof needs. Here is
also the standard counting argument. Along `r_j=T^j n`, SO7 bounds
each ratio `chi_{r_{j+1}}/chi_{r_j}` by `CT^2`. At a bad scale it is
at most `2CK^2`, independent of `T`. For `N>=n^gamma`, `gamma>2`,
SO6 gives
\[
 \frac{\chi_N}{\chi_n}\ge c\frac{N}{n^2}
       \ge c(N/n)^{(\gamma-2)/(\gamma-1)}.
\]
Choose `T` so large that `log_T(2CK^2)` is smaller than half this
positive exponent. Multiplying the good/bad ratio bounds shows that
a positive fraction of the `log_T(N/n)` scales are good, up to an
additive constant. A further fixed thinning makes their ratios exceed
any prescribed geometric constant. In particular, beyond every fixed
inner radius there are arbitrarily long finite lists of well-separated
regular scales. This is the part of ADC Theorem 5.12 used below; its
NN lower bound has been replaced by the paid SO5–SO6.

## 4. Single-current mixing with an exponential pair tail

We prove only the critical single-current statement needed for two
odd insertions. There is no claim about a uniform near-critical
extension or about nonlocal connectivity under an IIC.

Let `P^{xy}` be the critical random-current law with sources `{x,y}`
for the pair interaction SO2, and let `P^emptyset` be its sourceless
law. All combinatorial identities below are first finite-graph
identities with arbitrary positive edge weights, followed by free
limits. Summability pays the limits of edge sums. The usual
current-to-FK coupling and FK monotonicity therefore give, for any
increasing connectivity event `H`,
\[
 P^\varnothing(H)\le\phi_R(H),\qquad
 P^{xy}(H)\le\phi_R(H\mid x\leftrightarrow y).
 \tag{SO12}
\]
Here `phi_R` is the actual critical FK law of SO2. RP's critical
continuity gives
\[
 \phi_R(B_r\leftrightarrow B_L^c)\longrightarrow0
           \quad(L\longrightarrow\infty)
           \quad\text{for each fixed }r.
 \tag{SO13}
\]
For infinite range, connectivity means connectivity of endpoints of
occupied edges. It never means that an edge must visit intermediate
lattice vertices.

### 4.1 The concentration step is independent of edge range

Fix `x in B_n`, `y outside B_N`, and choose well-separated regular
radii `r_1<...<r_k` between `m` and `M/2`, where `m>=1000n` and `N>>M`.
Define
\[
 \begin{split}
 \mathcal B_y(r)=\{u\in\operatorname{Ann}(r,2r):
     &G(y-v)\le[1+C|u-v|/|y-u|]G(y-u)\\
     &\hspace{35mm}\text{for every }v\in B_{r/100}\},\\
 b_{xy}(u)&=\frac{G(u-x)G(y-u)}{G(y-x)},\qquad
 B_{xy}(r)=\sum_{u\in\mathcal B_y(r)}b_{xy}(u).
 \end{split}
 \tag{SO14}
\]
Coordinate and diagonal MMS ensure that `mathcal B_y(r)` contains a
cone box with `c r^3` sites. Put a positive maximal coordinate of `y`
first, using lattice symmetries. Take `3r/2<=u_1<=2r` and
`|u_i|<=r/100` for `i=2,3`. For `v in B_{r/100}`, the displacement
toward `y` in the first coordinate exceeds the sum of the transverse
displacements. Successive coordinate/diagonal MMS reflections, as in
ADC (6.18)–(6.19), give `G(y-v)<=G(y-u)`.
If `y` lies in a regular
annulus and `M/|y|` is small, property 2 gives the full annulus in
SO14. In particular `B_{xy}(r)>0`.

For independent `n_1~P^{xy}`, `n_2~P^emptyset`, put
\[
 U=\frac1k\sum_{j=1}^k\frac1{B_{xy}(r_j)}
       \sum_{u\in\mathcal B_y(r_j)}
           \mathbf1\{u\leftrightarrow x\text{ in }n_1+n_2\}.
 \tag{SO15}
\]
Switching gives `EU=1`. The graph-independent four-point connection
bound used in ADC (A.11) gives
\[
 \begin{split}
 P^{xy,\varnothing}(u,v\leftrightarrow x)
 \le b_{xy}(u)b_{xy}(v)\bigg[
 &\frac{G(y-x)}{G(y-u)}\frac{G(v-u)}{G(v-x)}\\
 +&\frac{G(y-x)}{G(y-v)}\frac{G(v-u)}{G(u-x)}\bigg].
 \end{split}
 \tag{SO16}
\]
This inequality is a switching/Griffiths inequality on an arbitrary
finite positive pair graph. It does not use a nearest-neighbor
backbone. The first term in brackets, for `u` at scale `i<j` of `v`,
is at most `1+C r_i/r_j` by SO14 and the regular gradient property.
The second is at most `C 2^{-(j-i)}` after thinning the radii: iterate
the factor-one-half decrease of property 4 through the intermediate
regular scales, and use property 1 at the two ends. Since also
`r_i/r_j<=C2^{-(j-i)}`, the normalized cross-scale sum is at most
`1+C2^{-(j-i)}`.

For equal scales, split the pairs according to
`G(y-u)<=G(y-v)`. SO16 then bounds the summand by
`C G(v-u)b_{xy}(v)`. Its sum over `u` is at most `C chi_{4r}`.
The cone box in SO14, property 1, and SO14's ratio bound give
`B_{xy}(r)>=c r^3 G(r e_1)`; properties 1 and 3, together with SO7,
give `chi_{4r}<=C r^3G(r e_1)`. The diagonal sum is therefore at most
`C B_{xy}(r)^2`. Summing the diagonal and geometrically decreasing
cross-scale errors proves
\[
 \boxed{E^{xy,\varnothing}(U-1)^2\le C/k.}
 \tag{SO17}
\]
This spells out the proof-level reuse of ADC Proposition 6.6, or
Panis Lemma 5.4: SO16 and the four covariance regularity properties
are its entire inputs. Every one is now available for SO2.

### 4.2 The step changed by long edges

The NN estimate Panis (5.15) sums over a boundary that a backbone must
hit. That formula is not valid for the complete pair graph. We use
the following replacement.

Let `u in mathcal B_y(r_j)`, `r_j>=m`, and choose `r<m/1000`.
The chain rule for the backbone, decomposed at its first entry edge
`(v,w)` into `B_r`, gives
\[
 \begin{split}
 P^{uy}(\Gamma\cap B_r\ne\varnothing)
 &\le\sum_{w\in B_r,v\notin B_r}
     G(u-v)j_{vw}\frac{G(y-w)}{G(y-u)}\\
 &\le C\sum_{w\in B_r,v\notin B_r}G(u-v)j_{vw}.
 \end{split}
 \tag{SO18}
\]
The first inequality is valid on arbitrary pair graphs: the weight of
the selected edge is at most `tanh(j_vw)<=j_vw`, and the two remaining
backbone pieces are bounded by the corresponding full two-point
functions by Griffiths. The last inequality is exactly the defining
property of `mathcal B_y(r_j)` because `w in B_r`.

Split this edge sum into `|v-w|_infty<=m/4` and its complement.
For the first part, `|u-v|_infty>=m/2` after harmless enlargement of
`m/r`; SO6 gives `G(u-v)<=C/m`, and SO3 pays the entire cut. For the
second part use `G<=1` and the exponential tail of `j`. Thus
\[
 \boxed{P^{uy}(\Gamma\cap B_r\ne\varnothing)
       \le C\frac{(1+r)^2}{m}
                    +C(1+r)^3e^{-cm}.}
 \tag{SO19}
\]
This estimate includes paths that jump directly into the inner box.
It is uniform in the remote endpoint `y` and in all selected `u`.

There is a second long-edge issue in the residual-current step.
Backbone exploration removes a set `bar Gamma` of tested edges;
these edges are incident to backbone vertices, but some can carry
positive **even** current without lying on the backbone. An edge
from the inner box to a remote backbone vertex cannot be discarded
for free. We pay it explicitly.

For `w in B_r`, the current insertion identity and the four-point
pairing bound give
\[
 E^{uy}n_{vw}\le j_{vw}\left[
    G(v-w)+G(u-v)\frac{G(y-w)}{G(y-u)}
             +G(u-w)\frac{G(y-v)}{G(y-u)}\right].
\]
The GKS triangle inequality
`G(y-w)>=G(y-v)G(v-w)`, SO14, and SO6 bound the final ratio by
`C/G(v-w)<=C(1+|v-w|)^2`. Consequently
\[
 \begin{split}
 E^{uy}n_{vw}&\le Cj_{vw}(1+|v-w|)^2,\\
 P^{uy}(\exists\text{ occupied edge from }B_r\text{ to }B_{2r}^c)
      &\le C(1+r)^3e^{-cr}.
 \end{split}
 \tag{SO19a}
\]
The constants are uniform in the remote endpoint and the selected
intermediate source. This uses full current occupancy, not only odd
parity. The exact first-moment identity is first finite-volume; its
passage to the free current law follows either by factorial moments
or by the fixed-source exponential tail of each individual count.

Now suppose the full current `n~P^{uy}` has a component meeting both
`B_n` and `B_m^c`, its backbone avoids `B_{2r}`, and the exceptional
edge event in SO19a does not occur. Follow a current path from `B_n`
until it first leaves `B_r` or meets a tested edge. Any tested edge
with an endpoint in `B_r` would have its backbone endpoint outside
`B_{2r}`, and would be the excluded long edge. Thus the path exits
`B_r` entirely in the residual current. Conditional on the backbone,
the residual on the untested edges is sourceless on the edge-deleted
graph. SO12 and FK monotonicity therefore show
\[
 \begin{split}
 P^{uy}(B_n\leftrightarrow B_m^c\text{ in }n)
 \le C(1+r)^2/m+C(1+r)^3(e^{-cm}+e^{-cr})
             +\phi_R(B_n\leftrightarrow B_r^c).
 \end{split}
 \tag{SO20}
\]
First choose `r` by SO13 and SO19a, then `m` by SO19. This makes SO20 as small
as desired. The proof of Panis (5.16)–(5.22) is thus retained with
endpoint connectivity in place of boundary visits. SO19 and SO19a
pay both changed geometric estimates, including the tested edges.

For a current with both sources `x,u in B_M`, SO12 gives
\[
 P^{xu}(B_M\leftrightarrow B_N^c\text{ in }n)
       \le\frac{\phi_R(B_M\leftrightarrow B_N^c)}{G(u-x)}.
 \tag{SO21}
\]
After `M` is fixed, the denominator has a strictly positive minimum
over the finite possible source pairs. SO13 makes SO21 small by
taking `N` large. This is the range-independent content of Panis
(5.23)–(5.24). Sourceless versions follow directly from SO12.

### 4.3 Decoupling, the local IIC, and factorization

Let `E` depend on edges with both endpoints in `B_n`, and let `F`
depend on edges with both endpoints outside `B_N`. For each selected
`u`, let `D_u` be the event that a subcurrent of `n_1+n_2` is zero on
the first edge set, equals `n_1+n_2` on the second, and has sources
`{u,y}`. Under `P^{xu,uy}`, the complements of the two crossing
events in SO20–SO21 imply `D_u`: take components of the first current
touching `B_N^c`, and components of the second touching `B_m^c`.
The first collection has no sources and misses `B_M`; the second
contains both `u,y` and misses `B_n`. On outer edges their sum is
the entire combined current. This is a component statement; it
does not require a literal lattice separator.

The switching principle on `D_u`, followed by SO17, SO20, and SO21,
gives
\[
 \left|P^{xy}(E\cap F)-
       \sum_u\delta_{xy}(u)P^{xu}(E)P^{uy}(F)\right|
       \le Ck^{-1/2}+\epsilon,
 \quad
 \delta_{xy}(u)=\frac{b_{xy}(u)}{kB_{xy}(r_j)}
 \tag{SO22}
\]
for `u in mathcal B_y(r_j)`. The weights sum to one.
This is precisely the finite-graph switching step Panis
(5.7)–(5.9), (5.26)–(5.29); it is algebraic for arbitrary pair weights.
The choices can be made in this order: choose `r`, then a large `m`,
then `k` large and a finite list of regular scales beyond `m`, fixing
`M`, and finally `N`. No rate of SO13, and no interchange of an
infinite clone limit with an endpoint limit, occurs.

For completeness, SO22 implies the two conclusions needed here.
First restrict `y,y'` to regular annuli. On any fixed intermediate
list, `mathcal B_y(r_j)` is its full annulus for remote enough `y`;
regular gradients show that `delta_xy` is within `O(M/|y|)` in total
variation of the weights proportional to `G(u-x)` on each annulus.
The same holds for `y'`. Taking `F` to be the full event in SO22
proves that `P^{xy}(E)` is Cauchy along all regular endpoints, with
one limit `p_x(E)`.

Next choose `m` so large that every regular intermediate endpoint
`u` beyond `m` already satisfies `|P^{xu}(E)-p_x(E)|<=epsilon`.
SO22 with `F` full and arbitrary remote `y` makes `P^{xy}(E)` a
probability-weighted average of those values, with arbitrarily small
error. Consequently
\[
 \boxed{P^{xy}(E)\longrightarrow P^{x\infty}(E)
                  \quad(|y|\longrightarrow\infty),}
 \tag{SO23}
\]
independently of direction. The argument is uniform over events on a
fixed finite edge set; their probability laws are Cauchy in total
variation. This constructs a consistent local current law, rather
than only a limit for selected observables.

Finally make the intermediate endpoints large enough in SO22 that
`P^{xu}(E)` and `P^{xy}(E)` are both close to `p_x(E)`. The version of
SO22 with `E` full identifies `sum delta_xy(u)P^{uy}(F)` with
`P^{xy}(F)` up to the same error. Hence
\[
 \boxed{|P^{xy}(E\cap F)-P^{xy}(E)P^{xy}(F)|\le\epsilon'}
 \tag{SO24}
\]
for every such `E,F` once `N` is sufficiently large, with
`epsilon'` arbitrarily small. This last deduction avoids needing a
separate multiple-current or inner-source-independence theorem.
It is the single-current conclusion of Panis Theorem 2.5, now proved
for SO2 from the paid covariance and long-edge estimates.

## 5. Odd projection in the actual critical pair law

For a finite odd set `D`, choose a finite NN edge set `F_D` with
`partial F_D=D triangle {0}`. Its edges have strictly positive
couplings. With `eta_e=n_e mod 2`, put
\[
 \Psi_D(\eta)=\prod_{e\in F_D}
               \tanh(j_e)^{1-2\eta_e}.
 \tag{SO25}
\]
This is bounded above and below by positive constants. Summing the
counts at fixed parities and toggling `F_D` gives the exact identity
\[
 \frac{\mu_R(s_Ds_x)}{G(x)}=E^{0x}\Psi_D.
 \tag{SO26}
\]
With a second disjoint translated insertion it gives
\[
 \frac{\mu_R(s_Ds_{x+H})}{G(x)}
            =E^{0x}[\Psi_D\Psi_{x+H}].
 \tag{SO27}
\]
SO23–SO24 prove, uniformly in direction,
\[
 \frac{\mu_R(O_0s_x)}{G(x)}\longrightarrow\ell_R(O),\qquad
 \frac{\mu_R(O_0P_x)}{G(x)}
                    \longrightarrow\ell_R(O)\ell_R(P)
 \tag{SO28}
\]
for all fixed local odd `O,P`, by their finite Walsh expansions.
This is the bounded insertion proof of LO, used with the newly proved
current input, not by changing LO's model silently. Positivity gives
`ell_R(s_D)>0`. Reflection and the identity
`[G(-x-u)/G(-x)][G(x)/G(x+u)]=1` show
`ell_R(s_u)=1` for each fixed `u`, hence translation invariance of
`ell_R`. The bounded insertion also gives, for the residual
`D=O-ell_R(O)s_0`,
\[
 |\mu_R(D_0D_x)|\le C_OG(x),\qquad
 \mu_R(D_0D_x)=o(G(x)).
 \tag{SO29}
\]
Overlapping supports are included by symmetric differences of edge
and source sets, as in LO's identity (11).

The arbitrary-pair covariance inequality from LC gives
\[
 |\mu_R(O_0s_x)|\le\sum_i(\delta_iO)G(x-i).
\]
The shifted-spin case of SO28 therefore implies the sharp norm bound
\[
 \boxed{|\ell_R(O)|\le\mathcal A(O),\qquad\ell_R(s_0)=1.}
 \tag{SO30}
\]
Take a fixed smooth nonnegative bump `f_0`, at least one on a cube,
and normalize by
\[
 v_a=\mu_R\left(\sum_xf_0(ax)s_x\right)^2,
 \qquad b_a=v_a^{-1/2}.
 \tag{SO31}
\]
SO6 implies `v_a>=c a^{-4}`, so `b_a^2a^{-3}<=Ca->0`.
Translation invariance and nonnegative covariance give the usual
one-bump Schwartz envelope. In detail, compare each macroscopic
unit-cube sum with the reference bump, then apply the `L^2` triangle
inequality. With
\[
 P(f)=\sum_{z\in\mathbb Z^3}
            \sup_{u\in z+[0,1]^3}|f(u)|,
\]
LC consequently gives
\[
 \left\|b_a\sum_xf(ax)O_x\right\|_p
              \le C\sqrt p\,\mathcal A(O)P(f),\qquad p\ge2.
 \tag{SO32}
\]
For local residuals, split the covariance sum at a fixed displacement
radius `L`. SO29 bounds the far contribution by `epsilon` times the
spin envelope and the near contribution by `C_Lb_a^2a^{-3}`.
Thus it tends to zero in `L^2`; SO32 and interpolation give all fixed
finite `L^p`.

For continuous odd `O` with `mathcal A(O)<infinity`, average its
outside spins against independent fair signs to get local `O_L`.
The elementary truncation argument in QM gives
`mathcal A(O-O_L)->0`; it is a property of the function, independent
of the probability law being studied. SO30 makes `ell_R(O_L)`
Cauchy and SO32 pays the field difference uniformly in `a`. We have
therefore proved the fixed-model theorem
\[
 \boxed{b_a\sum_xf(ax)[O_x-\ell_R(O)s_x]\longrightarrow0
       \quad\text{in every fixed }L^p,\quad f\in\mathcal S.}
 \tag{SO33}
\]
The limit holds along all real meshes. It is uniform on compact sets
of observables in the `mathcal A` norm; a bounded ball alone does not
give a uniform current-mixing rate.

## 6. The proxy's actual physical signs

Let `kappa=sqrt(beta_R lambda_tau)`. RP35 gives the exact infinite
joint realization
\[
 z=\kappa Cs+\xi,\qquad
 \xi\sim N(0,C)\text{ independent of }s,
 \qquad \zeta=z/\kappa.
 \tag{SO34}
\]
Define `u_x=sign z_x`. These are the sitewise signs of the physical
Gaussian-mixture field, not the labels `s_x`. The conditional record is
\[
 O_x(s):=E(u_x\mid s)
       =2\Phi\!\left(\frac{\kappa(Cs)_x}{\sqrt{C_{00}}}\right)-1.
 \tag{SO35}
\]
For fixed `tau` this is continuous, odd, and exponentially quasilocal.
Shrink the allowed interval of `tau` so that
`sum_{y!=0}C_{0y}<=1/3`. Since `C_{00}>=1`,
\[
 s_0(Cs)_0\ge C_{00}-\sum_{y\ne0}C_{0y}\ge2/3
 \tag{SO36}
\]
for every label configuration, including when a single other
coordinate is interpolated between its two signs. Gaussian tails and
the derivative of the Gaussian distribution function give
\[
 \begin{split}
 \delta_0(O-s_0)&\le C e^{-c\kappa^2},\\
 \delta_i(O-s_0)&\le C\kappa C_{0i}e^{-c\kappa^2}
                                      \quad(i\ne0),\\
 \mathcal A(O-s_0)&\le C(1+\kappa q)e^{-c\kappa^2}
                                      \le Ce^{-cg}.
 \end{split}
 \tag{SO37}
\]
The last step uses the actual critical corridor from RP18:
`beta_R` stays in a positive compact interval and
`lambda_tau` is comparable to `g`. The constants in this bound can
be chosen uniformly for large `g`.
Let
\[
 \theta_\tau:=\ell_R(O).
\]
SO30 and SO37 prove
\[
 \boxed{|\theta_\tau-1|\le Ce^{-cg},\qquad\theta_\tau>0
                         \text{ for sufficiently large }g.}
 \tag{SO38}
\]
The coefficient is an actual limit under the critical pair law,
defined by SO28–SO33; SO38 is not the assertion that this small
nonlinear correction has zero magnetic projection.

### 6.1 Conditional sign noise is a contact field in every moment

We give the needed Gaussian inequality to avoid assuming independence
of the physical signs. Let `(X_i)` be a finite standard Gaussian
vector with correlation matrix `R`, and let `D>=1` satisfy `R<=D I`.
For arbitrary bounded coordinate functions `h_i`,
\[
 E\prod_i h_i(X_i)\le
       \prod_i(Eh_i(X_i)^D)^{1/D}\qquad(h_i\ge0).
 \tag{SO39}
\]
Here is a direct proof. Initially take strictly positive smooth
functions and set `v_i(t,x)=D^{-1}log P_t(h_i^D)(x)`, where `P_t`
is the one-dimensional Ornstein–Uhlenbeck semigroup. Then
`partial_t v_i=L_i v_i+D(v_i')^2`. Gaussian integration by parts for
`exp(sum_i v_i(t,X_i))` gives derivative
\[
 E\left[e^{\sum_i v_i}
       \big(D\sum_i(v_i')^2-v'^{T}Rv'\big)\right]\ge0.
\]
Its initial and limiting values are the two sides of SO39.
Approximation proves the bounded measurable case, including hard
thresholds.

For `X_x=xi_x/sqrt(C_00)`, every finite restriction has
`R<=D I`, with `D=Z/C_00`, by the row-sum bound. Conditional on any
`s`, the centered coordinate variable `u_x-O_x(s)` lies in an interval
of length two. Apply SO39 to its exponential and then the scalar
Hoeffding inequality to obtain, uniformly over all `s`,
\[
 \boxed{E\left[\exp\left(t\sum_xw_x[u_x-O_x(s)]\right)
              \middle|s\right]
             \le\exp\left(\frac{Dt^2}{2}\sum_xw_x^2\right).}
 \tag{SO40}
\]
Finite truncation extends this to summable sources. Hence
\[
 \left\|b_a\sum_xf(ax)[u_x-O_x(s)]\right\|_p
       \le C\sqrt p\,b_a\|f(a\,\cdot)\|_2
       \le C_f\sqrt p\,a^{1/2}.
 \tag{SO41}
\]
Combining this with SO33 gives the actual fixed-strength sign theorem
\[
 \boxed{b_a\sum_xf(ax)(u_x-\theta_\tau s_x)
              \longrightarrow0\quad\text{in every fixed }L^p.}
 \tag{SO42}
\]

### 6.2 Physical field, true signs, and the common full-field coupling

The exact filter identity is
\[
 Z^{-1}C-I=-qC(6I-A).
 \tag{SO43}
\]
For a Schwartz test, `sum_x|(6I-A)f(ax)|<=C_f a^{-1}`.
Thus the deterministic label part of
`b_a sum f(ax)(zeta_x-Zs_x)` is at most `C_f q b_a a^{-1}`.
The independent Gaussian part has every fixed `L^p` norm at most
`C sqrt(p) kappa^{-1}b_a a^{-3/2}`. Both vanish. With SO42,
\[
 \boxed{b_a\sum_xf(ax)
       \left(\zeta_x-\frac{Z}{\theta_\tau}\operatorname{sign}z_x\right)
          \longrightarrow0\quad\text{in every fixed }L^p.}
 \tag{SO44}
\]
For the unrescaled physical variable `z`, the scalar is
`kappa Z/theta_tau`. This proves conversion to the physical
**sitewise sign**, which RP35–RP37 alone did not identify.

These comparisons hold on the original common probability space
SO34. They also hold for the full Schwartz fields. Use the Hermite
norm convention
\[
 \|T\|_{\mathscr H_{-s}}^2
       =\sum_\ell(1+|\ell|)^{-2s}|T(e_\ell)|^2.
\]
The seminorm `P(e_ell)<=C(1+|ell|)^3`, with `O(n^2)` modes at level
`n`, makes the squared SO32 bounds summable for `s=5`. For SO40
use the corresponding `L^2` Schwartz seminorm; for the filtered
physical field one can use stationarity and `sum C=Z` to bound its
moments by `Z` times the same label envelope, plus its Gaussian
contact. Coordinate convergence and dominated summation, followed
by Minkowski in `L^{p/2}`, therefore prove
\[
 \boxed{
 \begin{split}
 &\left\|b_a\sum_x(u_x-\theta_\tau s_x)\delta_{ax}
                         \right\|_{L^p(\mathscr H_{-5})}\to0,\\
 &\left\|b_a\sum_x\left(\zeta_x-
               \frac{Z}{\theta_\tau}u_x\right)\delta_{ax}
                         \right\|_{L^p(\mathscr H_{-5})}\to0.
 \end{split}}
 \tag{SO45}
\]
This gives joint moment identification along every scaling
subsequence; it supplies no uniqueness or conformal invariance of
the subsequential field. At any fixed pure-power normalization with
bounded one-bump variance, multiply SO45 by the corresponding
bounded deterministic ratio to `b_a`. No exponent has been selected.

## 7. Exact scope of the long-range extension

The proof used the following verified properties of the particular
pair model: a positive NN backbone, an exponential interaction tail,
critical FK continuity, spatial MMS, positive transfer spectra for
the latent observable, and the sliding infrared bound. Sections
3–4 prove the additional lower bound, regular-scale input, and
single-current decoupling needed to apply the bounded insertion.

The changed NN steps are specifically DT's finite-size lower bound
to SO5–SO6, and Panis (5.15) to the entry-edge bound SO18–SO19.
The explored-edge correction SO19a also pays positive even currents
on long tested edges in the residual-loop part of Panis (5.14)–(5.18).
The switching concentration of ADC Proposition 6.6 is justified
through SO14–SO17; the component switching of Panis (5.7)–(5.9)
and (5.26)–(5.29) is explained in Section 4.3. The residual-loop
and fixed-source estimates Panis (5.16)–(5.24) use the exact
FK law of this pair model, not that of the original NN model.

There is no invocation of a general universality principle. In
particular, positive coefficients, exponential decay, or a small
interaction norm by themselves do not imply all these inputs for
an arbitrary multispin marginal. Nor is this proof an exchange of
`tau->0` with `a->0`: the qualitative current scales are fixed only
after the pair model and the observable have been fixed.

## 8. A concrete failure of the naive Griffiths–Simon bound

This section is an obstruction to a particular passage of estimates,
not a counterexample to physical/sign universality.

For the actual quartic prior `rho_g(dt) proportional
exp[-g(t^2-1)^2]dt`, the standard Griffiths–Simon block has
\[
 \phi_{x,N}=c_N\sum_{i=1}^N\sigma_{x,i},\qquad
 c_N=(12g)^{-1/4}N^{-3/4},\qquad
 d_N=N^{-1}\left(1+\frac{4g}{\sqrt{12gN}}\right).
 \tag{SO46}
\]
The internal pair coupling is `d_N`, and the external clone-pair
coupling is `beta c_N^2`. These are the parameters of GPPS (3.4)
with its quadratic coefficient `a=-2g`. GPPS Proposition 3.24 gives
convergence at each fixed finite physical graph. Take odd `N`, so
`sign phi_{x,N}=Maj_N` has no tie.

Its full-degree Walsh coefficient is exactly
\[
 \widehat {\operatorname{Maj}}_N([N])
   =(-1)^{(N-1)/2}2^{-(N-1)}
                   {N-1\choose (N-1)/2}.
 \tag{SO47}
\]
To verify the identity, group the uniform Walsh average according
to the number of negative coordinates and use
`sum_{j=0}^m (-1)^j binom(N,j)=(-1)^m binom(N-1,m)`.
Stirling's bounds give magnitude at least `c N^{-1/2}`.

Fix a clone as reference spin. An edge set toggling the source set
`[N] triangle {reference}` must contain at least `(N-1)/2` edges,
since it has `N-1` odd-degree vertices. At fixed `g,beta`, every
coupling in this clone graph is at most `C/N` for large `N`.
Therefore the absolute bounded-parity-insertion constant of LO,
for **any** choices of insertion paths for these Walsh terms,
obeys
\[
 \boxed{K_{\operatorname{Maj}_N}
       \ge cN^{-1/2}(c'N)^{(N-1)/2}.}
 \tag{SO48}
\]
Routing through other blocks cannot improve this bound: their
pair couplings are even smaller, and the boundary-cardinality
lower bound on the number of edges still holds.

The better convex-comparison norm does remove this exponential
moment estimate, but it is still not a uniform fixed-observable
completion:
\[
 \mathcal A(\operatorname{Maj}_N)=N,
 \qquad\mathcal A(\phi_{0,N})=Nc_N\asymp_g N^{1/4}.
 \tag{SO49}
\]
Each coordinate can be pivotal for majority, proving the first
identity; the second is immediate. Thus neither SO48 nor the
existing `mathcal A`-completion supplies a uniform clone limit.
The blowup in SO48 is a property of that bound, **not** an intrinsic
lower bound on the majority field's variance or projection error.

There is also a probability-level gap. A current mixing scale at
fixed clone count may depend on the number of clone vertices in
the inner box, on their small connection probabilities, and on
the FK one-arm probabilities appearing in SO20–SO21. The critical
temperature is that of the clone model at that count. A fixed
finite-graph Griffiths–Simon limit does not give any estimate
uniform in all of endpoint distance, thermodynamic volume, and
clone count, or justify interchanging these limits. GPPS explicitly
discuss this infinite-volume issue in its Introduction, just before
the construction of tangled currents. ADC Theorem 7.5 supplies a
uniform quantitative current statement for the GS setting only
in dimensions `d>=4`; it is not a stated `d=3` input here.

## 9. The direct quartic endpoint mark removes one false obstacle

There is a useful exact alternative to the divergent majority
Walsh insertion. Write
\[
 M_k=\int_{\mathbb R}|t|^k\rho_g(dt).
\]
On a finite NN graph at any positive `beta`, let
`d_v(n)=sum_{e incident v}n_e`. The current expansion with physical
sources at distinct `0,x` has positive weight
\[
 W_{0x}(n)=
   \prod_e\frac{\beta^{n_e}}{n_e!}
   \prod_v M_{d_v(n)+\mathbf1_{v\in\{0,x\}}},
 \qquad\partial n=\{0,x\}.
 \tag{SO50}
\]
Use its normalized law `P_phi^{0x}`. At the source degrees, which
are odd, define
\[
 r_g(d)=\frac{M_d}{M_{d+1}}\qquad(d=1,3,5,\ldots).
 \tag{SO51}
\]
Replacing `phi_0` by `sign phi_0` changes only its one-site moment:
`integral sign(t)t^d rho_g(dt)=M_d` for odd `d`. Consequently
\[
 \boxed{
 \begin{split}
 \frac{\langle\operatorname{sign}\phi_0\,\phi_x\rangle}
      {\langle\phi_0\phi_x\rangle}
       &=E_\phi^{0x}r_g(d_0),\\
 \frac{\langle\operatorname{sign}\phi_0\,
                       \operatorname{sign}\phi_x\rangle}
      {\langle\phi_0\phi_x\rangle}
       &=E_\phi^{0x}[r_g(d_0)r_g(d_x)].
 \end{split}}
 \tag{SO52}
\]
Expansion and integration are justified by absolute integrability:
the quartic tails dominate the finite graph's quadratic edge form.
Thus SO52 does not rely on a formal power series or on a clone limit.

Log-convexity of the absolute moments, by Cauchy–Schwarz, makes
`M_{k+1}/M_k` nondecreasing. Therefore
\[
 \boxed{0<r_g(d)\le M_1/M_2<\infty.}
 \tag{SO53}
\]
This is a bounded function of the six incident current counts.
There is no uniform-integrability loss for this sign insertion.
The converse multiplier is unbounded: in fact
\[
 r_g(d)\sim(4g/d)^{1/4}\quad(d\longrightarrow\infty,
                                      \ g\text{ fixed}).
 \tag{SO54}
\]
For a direct verification, under the probability density
proportional to `t^d exp[-g(t^2-1)^2]` on `t>0`, substitute
`t=(d/(4g))^{1/4}y`. Its log-density divided by `d`, apart from a
constant, converges to `log y-y^4/4`, whose unique maximizer is one;
the extra quadratic term is `O(d^{-1/2})` on compact sets and the
quartic term controls the tails. Laplace concentration, also for
the first moment of `y`, gives
`M_{d+1}/M_d~(d/(4g))^{1/4}`, proving SO54.

If a local-IIC and two-end local mixing theorem were proved for
the **actual moment-weighted physical current** SO50 at its
critical coupling, SO52–SO53 would immediately produce its sign
projection coefficient by a bounded local expectation and its
two-end factorization. This observation is a reduction, not that
missing theorem. The Ising source-toggle and concentration
identities used in Section 4 cannot simply be copied into SO50:
the vertex moment weights change when sources are switched.
GPPS resolves the switching algebra by adding local tangles.
Its critical continuity and switching principle do not, by
themselves, supply the uniform separated-end mixing estimate
used in SO23–SO24. A proof using tangles must also control the
appropriate residual clusters and source-conditioned local
laws; neither SO48 nor the finite-graph GS convergence pays it.

The distinction is operational. For the resolvent proxy, SO45 is
a completed fixed-strength physical/true-sign theorem. For the
actual quartic model, SO52 supplies bounded local marks, and SO48
rules out the naive parity-norm passage. The certificate
convergence left open in session 7's
[observable-projection-energy.md][OP] is not claimed here.

## Sources and provenance

* Root `AGENTS.md` and this unit's `ENTRY.md` were read in full before
  this exploration. Only the present note was written by this task.
* R. Panis, [The incipient infinite cluster of the FK-Ising model in
  dimensions d>=3 and the susceptibility of the high-dimensional
  Ising model][P], arXiv:2406.15243v2, 27 November 2025. Theorem 2.5,
  Theorem 3.1, and Section 5 were inspected. Its stated model is NN
  Ising. The exact proof changes used here are identified in Section 7.
* M. Aizenman and H. Duminil-Copin, [Marginal triviality of the scaling
  limits of critical 4D Ising and phi_4^4 models][ADC],
  arXiv:1912.07973v4. Sections 5.5–5.6, Proposition 6.6, and
  Theorem 7.5 were inspected. The covariance and switching proofs,
  rather than an unstated general-interaction theorem, are reused.
* H. Duminil-Copin and V. Tassion, [A new proof of the sharpness of the
  phase transition for Bernoulli percolation and the Ising model][DT],
  arXiv:1502.03050v3. Section 2's general-pair finite-size criterion
  supplies SO5.
* T. S. Gunaratnam, C. Panagiotis, R. Panis, and F. Severo,
  [Random tangled currents for phi^4: translation invariant Gibbs
  measures and continuity of the phase transition][GPPS],
  arXiv:2211.00319v2. Introduction, Section 3.1, Section 3.5.1,
  Theorem 3.12, and Proposition 3.24 distinguish the direct current,
  tangle switching, and fixed-finite-volume clone convergence.
* RP, QM, and OP were read at the starting cache revision above;
  LO and LC were read at the explicitly frozen Phase 1 revision.
  The local odd insertion and convex comparison are credited to
  those notes. The new claims here are the paid fixed-resolvent
  current extension, its true physical-sign consequence, and the
  explicit quartic endpoint/clone-passage analysis.

[RP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md
[QM]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/quasilocal-odd-matching.md
[OP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/observable-projection-energy.md
[LO]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md
[LC]: https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lipschitz-local-odd-moment-comparison.md
[P]: https://arxiv.org/html/2406.15243v2
[ADC]: https://arxiv.org/html/1912.07973v4
[DT]: https://arxiv.org/html/1502.03050v3
[GPPS]: https://arxiv.org/html/2211.00319v2
