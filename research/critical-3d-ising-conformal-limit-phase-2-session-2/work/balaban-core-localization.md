# Local core output after lifting to the massive separator kernel

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`53cf77c3a579a643986171e287003d2462717fa8`; the complete unit ENTRY was
read again. The unit's preceding batch is `27f53a4`. These are author
derivations, without an independent audit or a solution of the original
conformal-limit problem.

## 1. Outcome and change of conditional object

Condition on **all original open-cell interior spins**. The remaining
separator spins then form the uniformly massive ordinary pair graph
of the separator-mass manuscript. A response mark on a bad core is
an output of this kernel; it is not used to define a hard posterior
to which a correlation inequality is subsequently assigned.

For a core `A` and its buffered domain `D=N_r^infinity(A)`, the full
core boundary spin vector has a local positive law depending only on
the original interior spins adjacent to `U_D`. Its likelihood ratio
with the actual conditional core law lies between

\[
\exp(-\varepsilon_{n,r}|A|)
\quad\hbox{and}\quad
\exp(\varepsilon_{n,r}|A|),
\qquad
\varepsilon_{n,r}
=432\beta_c^2\chi n^2\rho^{(n+1)r-2},
\quad
\chi=105,\quad\rho=2895/2956.
\tag{BCL1}
\]

This comparison is uniform over all retained interior records, all
raw exterior separator records, and all common real magnetic fields.
It includes arbitrarily rare core outputs, because it is proved by
a log-partition-function oscillation, without division by an output
probability. Original BM/BRQ core marks inherit the same comparison.

The exact strong interior marginal remains the common measure in
the lifted construction. Integrating the original conditional
interior posterior recovers the previous CW kernel exactly. Keeping
that posterior and the exact remaining-spin decoder yields a
controlled approximation to complete bad/halo-mark subkernels.
The error is summable in the buffered actual-law activity norm and
is exponentially small in the microscopic buffer thickness `nr`.

Only the core factor is localized. The full halo decoder and the
strong interior law retain their dependence. This distinction is
necessary when returning from the lifted kernel to the compressed
response law.

## 2. Fixed geometry and the adopted hidden mass

Use CW1--CW3: `m=n+1>=3`, open interiors
`Q_z=mz+{1,...,n}^3`, separator blocks `S_z`, and
`S=union_z S_z`. Let `I=Z^3\setminus S` be the union of all original
open-cell interiors, and write `tau` for the original spins on `I`.
No interior configuration is replaced by its mean or response code.

The graph on `S` is the intersecting separator network. The inherited
separator theorem gives, on every finite induced hidden subgraph
`G subset S`, every weakened bond `0<=J<=beta_c`, and every real field,

\[
0\le\operatorname{Cov}_{G,J,h}(\sigma_x,\sigma_y)
\le G_{G,J,0}(x,y),\qquad
\sum_{y:|y-x|_1\ge L}G_{G,J,0}(x,y)
\le\chi\rho^L\quad(L\ge1).
\tag{BCL2}
\]

The same theorem constructs the unique infinite separator kernel
`K_infinity^tau` for every retained record and every fixed real
background field. The original DLR state has the disintegration

\[
\mu(d\tau,dS)=\nu_I(d\tau)K_\infty^\tau(dS).
\tag{BCL3}
\]

Here `nu_I` is the actual marginal of all interior spins. It is a
strong critical law, not a product measure. With an original real
linear spin source `X`, use its exact marginal `nu_(I,X)` and the
corresponding sourced separator kernel throughout.

The constants and graph scope are from BM2--BM3 and BM16 of
[balaban-separator-mass.md](balaban-separator-mass.md), read at the
current main. Their adopted FSS critical-coupling certificate and
finite-pair-graph DSS comparison are retained at that scope. No
new mass estimate is assumed for a response-label posterior.

## 3. A core lies far from the raw boundary of its buffer

Let `A` be any finite nonempty set of coarse cells, and let

\[
D=N_r^\infty(A),\qquad r\ge1,\qquad
U_D=\bigcup_{z\in D}S_z,\qquad
F_A=\bigcup_{a\in A}\Gamma_a.
\tag{BCL4}
\]

The set `F_A` contains all raw separator spins needed to compute
the original local response marks and bad flags on the core. It has

\[
|F_A|\le6n^2|A|,\qquad F_A\subset U_D,
\qquad
\operatorname{dist}_1(F_A,S\setminus U_D)\ge mr.
\tag{BCL5}
\]

For the last inequality, fix a face spin of a cell `a`. Every block
outside `D` lies outside the coarse cube `N_r^infinity({a})` in at
least one coordinate. The face spin's coordinate is between `ma_i`
and `m(a_i+1)`. A block beyond the positive side starts no earlier
than `m(a_i+r+1)`; one beyond the negative side ends no later than
`m(a_i-r)-1`. The separation in that coordinate is therefore at
least `mr`. This also proves the weaker ambient `ell^1` assertion
used in (BCL2).

For fixed `tau` and a raw exterior `xi` on `S\setminus U_D`, let
`K_D^(tau,xi)` be the actual ordinary separator pair kernel on `U_D`.
Let `K_D^(tau,0)` use the same hidden bonds and the same actual fields
from `tau` and from the common magnetic background, but omit all
separator bonds crossing out of `U_D`. The superscript `0` means a
free hidden-graph boundary, not zero retained fields.

This free kernel sees only

\[
P_D=\{x\in I:\exists y\in U_D,\ x\sim y\}
\tag{BCL6}
\]

of the retained interior spins. Its dependence on `tau` is therefore
local. The exact conditional law of the remaining interiors is not
changed in making this definition.

## 4. Relative localization by two field interpolations

Here is the complete finite argument, allowing arbitrary common
real fields. Put `F=F_A` and `G=U_D\setminus F`. For a raw core
configuration `s`, write the fields on `G` as

\[
h_i(\tau)+a_i(s)+d_i(\xi),\qquad
a_i(s)=\sum_{x\in F:x\sim i}J_{ix}s_x,
\qquad
d_i(\xi)=\sum_{y\in S\setminus U_D:y\sim i}J_{iy}\xi_y.
\tag{BCL7}
\]

All terms supported inside `F` are identical in the free and actual
boundary kernels, because `dist(F,S\setminus U_D)>=3`. The only
change in the unnormalized core log weight is therefore

\[
\Delta_\xi(s)=
\log Z_G(h+a(s)+d(\xi))-\log Z_G(h+a(s)).
\tag{BCL8}
\]

For two core configurations `s,s'`, apply the fundamental theorem
of calculus once in `a(s)-a(s')` and once in `d(xi)`. The mixed second
derivative of `log Z_G` is the covariance on the same hidden graph.
The fields along both interpolations are arbitrary real fields, so
(BCL2) applies. Thus

\[
\begin{aligned}
|\Delta_\xi(s)-\Delta_\xi(s')|
&\le\sum_{i,j\in G}|a_i(s)-a_i(s')|\,|d_j(\xi)|\,
G_{G,J,0}(i,j)\\
&\le2\beta_c^2\sum_{i\in G}N_F(i)
\sum_{j\in G}N_{\rm ext}(j)G_{G,J,0}(i,j),
\end{aligned}
\tag{BCL9}
\]

where `N_F(i)` and `N_ext(j)` count the corresponding adjacent spins.
For every nonzero summand, `i` is adjacent to `F` and `j` to the raw
exterior. Their distance is at least `mr-2`. Since
`N_ext<=6` and `sum_i N_F(i)<=6|F|`, the row tail gives

\[
\operatorname{osc}_s\Delta_\xi(s)
\le\kappa_A,
\qquad
\kappa_A=72\beta_c^2\chi|F_A|\rho^{mr-2}
\le\varepsilon_{n,r}|A|.
\tag{BCL10}
\]

This is the same two-field mechanism as the concurrent complete
marked-ratio derivation, specialized to removing the outside
separator field. There is no output-probability denominator and no
finite-energy lower bound on a rare spin configuration in the proof.

Normalize the two core weights. The difference of log normalizers
lies between the minimum and maximum of `Delta_xi`; hence

\[
\boxed{
e^{-\kappa_A}\le
\frac{d(K_D^{\tau,\xi})_{F_A}}
     {d(K_D^{\tau,0})_{F_A}}(s)
\le e^{\kappa_A}.
}
\tag{BCL11}
\]

All raw core atoms have positive weight. Impossible response labels
can still have zero weight, but their support is the same after
pushing either core law through the same deterministic map.

Define the local core law

\[
L_A^\tau=(K_D^{\tau,0})_{F_A}.
\tag{BCL12}
\]

Averaging (BCL11) over the actual exterior conditional on `tau`
and using uniqueness of the separator kernel gives

\[
\boxed{
e^{-\kappa_A}L_A^\tau
\le(K_\infty^\tau)_{F_A}
\le e^{\kappa_A}L_A^\tau.
}
\tag{BCL13}
\]

The same conclusion follows by finite-volume limits. These are
inequalities of measures, uniform in `tau`. They apply to every
positive core insertion and every deterministic output mark.
For instance there is a coupling of the actual and local raw core
vectors, and therefore of their response marks, whose mismatch
probability is at most

\[
\min\{1,e^{\kappa_A}-1\}
=O\bigl(n^2|A|\rho^{mr-2}\bigr)
\quad\text{when }\kappa_A\le1.
\tag{BCL14}
\]

The relative form (BCL13) remains useful even for larger `|A|`.

## 5. Original core marks and the actual-law activity norm

Let `M_A(S_F)` contain all original BM or BRQ response marks on the
core. The bad flags remain those fixed under the original zero-source
law. Let `E_A` be the event that every cell of `A` is bad. Define
complete marked subkernels

\[
\mathsf B_A^\tau(dt)
=K_\infty^\tau\bigl({\bf1}_{E_A}\delta_{M_A}(dt)\bigr),
\qquad
\mathsf L_A^\tau(dt)
=L_A^\tau\bigl({\bf1}_{E_A}\delta_{M_A}(dt)\bigr).
\tag{BCL15}
\]

All generated compatibility between the core marks remains. The
second kernel is a positive local function of `tau|P_D`; it does
not condition on a hard response record. Equation (BCL13) gives

\[
e^{-\kappa_A}\mathsf B_A^\tau
\le\mathsf L_A^\tau\le e^{\kappa_A}\mathsf B_A^\tau,
\qquad
\|\mathsf L_A^\tau-\mathsf B_A^\tau\|_{\rm TV}
\le(e^{\kappa_A}-1)m_A(\tau),
\quad m_A(\tau)=\mathsf B_A^\tau(1)\le1.
\tag{BCL16}
\]

Here total variation of a signed subkernel is its variation norm;
for a positive kernel it is its mass. Ordinary probability distance
in (BCL14) uses the conventional factor one half.

The BE joint bound, integrated under the **same exact** strong
interior marginal (BCL3), states

\[
\int m_A(\tau)\,\nu_I(d\tau)=\mu(E_A)\le q^{|A|},
\qquad
q=(\sqrt2e^{-K/8})^{1/64}.
\tag{BCL17}
\]

Consequently, for every finite `p>=1`,

\[
\boxed{
\left\|\|\mathsf L_A^\tau-\mathsf B_A^\tau\|_{\rm TV}
\right\|_{L^p(\nu_I)}
\le(e^{\varepsilon_{n,r}|A|}-1)q^{|A|/p},
\qquad
\|\mathsf L_A^\tau(1)\|_{L^p(\nu_I)}
\le e^{\varepsilon_{n,r}|A|/p}q^{|A|/p}.
}
\tag{BCL18}
\]

For the second bound use that the local mass is at most one and
its first moment is at most `exp(kappa_A)q^|A|`. Under an original
linear source `X`, retain the exact `nu_(I,X)`, exact sourced hidden
kernels and unchanged zero-source labels. The same bounds hold
with the factor `A_X^(1/p)`. Arbitrary common real fields do not
change the constants in (BCL9)--(BCL13).

This supplies a local positive core activity on the original
interior-spin variables, with a quantitative actual-law error. It
does not factor different core activities under `nu_I`. That
critical correlation is retained rather than assigned a product law.

## 6. Complete halo output through the exact decoder

Let `R_A^tau(dS_(F^c)|s)` be the exact remaining-separator conditional
kernel under `K_infinity^tau`, after pinning the raw spins of `F_A`
to `s`. This kernel exists for every `s`; pinning original spins
leaves an ordinary pair graph. Define

\[
\widetilde K_A^\tau(dS)
=L_A^\tau(ds)R_A^\tau(dS_{F_A^c}\mid s).
\tag{BCL19}
\]

It is a probability kernel, and

\[
e^{-\kappa_A}K_\infty^\tau
\le\widetilde K_A^\tau\le e^{\kappa_A}K_\infty^\tau.
\tag{BCL20}
\]

Thus an arbitrary common positive halo weight, the exact good-buffer
and maximality constraints, and every complete output mark may be
appended to both sides before integration. Their marked subkernel
comparison still has the factor `exp(plus/minus kappa_A)`; restricting
and then normalizing within a nonempty common event costs at most
`exp(plus/minus 2kappa_A)`. No rare-event denominator is estimated.

This does **not** make the halo local. In (BCL19) it remains inside
the exact decoder, which can depend on the distant interior record
and on the core state. The core law after subsequently conditioning
on a halo output need not be `L_A^tau`; the halo's likelihood may
change it. Only the unconditioned core factor has been localized.

The lifted full law

\[
\widetilde\mu_A(d\tau,dS)
=\nu_I(d\tau)\widetilde K_A^\tau(dS)
\tag{BCL21}
\]

keeps the exact strong interior marginal, and obeys the same full
measure comparison with `mu`. This statement holds for a specified
deterministic core and buffer. A state-dependent family must be
handled sector by sector as below; replacing its geometry without
that accounting is not justified by (BCL21).

## 7. Exact bridge back to the previous CW kernel

The CW kernel integrates the open-cell interiors before integrating
separator spins; it is not the massive kernel used above. Fix the
raw separator exterior `xi` of `U_D`, and let

\[
\pi_D(d\tau\mid\xi)
=\mu(d\tau\mid S_{U_D^c}=\xi)
\tag{BCL22}
\]

be its exact conditional interior law. The ordinary DLR
disintegration gives the original CW separator kernel exactly as

\[
k_D^{\rm CW}(du\mid\xi)
=\int K_D^{\tau,\xi}(du)\,\pi_D(d\tau\mid\xi).
\tag{BCL23}
\]

No approximation or independence assertion occurs in this identity.
In particular, all the strong many-spin factors in CW7 are encoded
by this precise interior posterior.

In each integrand, replace only its core marginal by `L_A^tau`,
keeping the exact finite decoder
`K_D^(tau,xi)(du_(F^c)|u_F)`. Denote the resulting probability kernel
by `tilde K_(D,A)^(tau,xi)`. Integrate it against the unchanged
`pi_D`. By (BCL11), the resulting `tilde k_(D,A)^CW` satisfies

\[
\boxed{
e^{-\kappa_A}k_D^{\rm CW}(\cdot\mid\xi)
\le\widetilde k_{D,A}^{\rm CW}(\cdot\mid\xi)
\le e^{\kappa_A}k_D^{\rm CW}(\cdot\mid\xi).
}
\tag{BCL24}
\]

This comparison preserves every full mark and common halo constraint
after they are pushed forward. Although the core factor `L_A^tau`
sees no `xi`, the mixture still depends on `xi` through the exact
interior posterior and the decoder. Hence (BCL24) does not assert
locality of the old core marginal after the interiors are forgotten.

For separated deterministic buffered domains, first condition on
the same `tau` and common raw exterior. The ordinary pair kernels
on their disjoint separator regions factor; replacing their core
marginals and keeping their exact decoders gives a likelihood-ratio
bound `exp(plus/minus sum_A kappa_A)`. The same true conditional
interior law is then averaged in both constructions. Complete halo
constraints are assigned as in BCF15, or retained as common exterior
factors. This is not a factorization of unrestricted core marginals
under the strong interior law.

## 8. A buffered domain whose actual core is not specified in advance

For a fixed admissible domain `D`, separate its exact maximal-component
weight into sectors indexed by its actual bad core `A`. In each
sector, `A` is connected in the radius-`2r+2` core graph,
`D=N_r^infinity(A)`, all flags in `D\setminus A` are good, and all
the required outer good-halo constraints are retained. These sectors
are disjoint; their output already determines the core flags.

Use (BCL24) in each sector before summing. Since `|A|<=|D|=d`, the
exact complete domain kernel `mathsf B_D` and its resulting positive
approximation satisfy, for every raw exterior,

\[
e^{-\varepsilon_{n,r}d}\mathsf B_D
\le\widetilde{\mathsf B}_D
\le e^{\varepsilon_{n,r}d}\mathsf B_D,
\qquad
\|\widetilde{\mathsf B}_D-\mathsf B_D\|_{\rm TV}
\le(e^{\varepsilon_{n,r}d}-1)\mathsf B_D(1).
\tag{BCL25}
\]

The actual kernels retain their full normalizing denominators.
Summing sectors adds no witness entropy or probability factor:
the comparison is between positive measures in each sector, and
the exact masses sum back to the original complete domain weight.

Use the BCF witness-counted activity rate

\[
\theta_r\ge\frac{-\log q-\log v-1}{v},\qquad
v=(2r+1)^3,\qquad
F_v(t)=\frac{t(124^2t)^{v-1}}{1-124^2t}.
\tag{BCL26}
\]

For `t=exp(a-theta_r/p)` and `124^2 t exp(epsilon_(n,r))<1`, the
rooted complete localization error is therefore

\[
\boxed{
\sum_{D\ni z}e^{a|D|}
\left\|\|\widetilde{\mathsf B}_D-\mathsf B_D\|_{\rm TV}
\right\|_{L^p(\nu_{U_D^c})}
\le F_v(te^{\varepsilon_{n,r}})-F_v(t).
}
\tag{BCL27}
\]

Under a source, multiply the right side by `A_X^(1/p)` and use the
same exact sourced exterior in both constructions. On a fixed
activity gap the right side is `O(epsilon_(n,r))`, uniformly in `v`.
For a fixed separated family, the corresponding product error has
the factor `exp(epsilon_(n,r) sum_D|D|)-1` times its actual joint
mass, before averaging over the common exterior.

On the previous growing-buffer schedule `r_n^3` proportional to
`log n` and `K_n` proportional to `log n`,

\[
\varepsilon_{n,r_n}
=O\!\left(n^2\exp[-c n(\log n)^{1/3}]\right),
\qquad c>0.
\tag{BCL28}
\]

Thus the new core-localization error is much smaller than BRQ's
logarithmic source-coding error. That improvement concerns a lifted
conditional core factor; it does not pay removal of the exact
interior posterior or halo decoder.

## 9. Remaining obligation and provenance

The new theorem provides an ordinary-spin local core law, uniform
relative control of its entire response output, and an error that
retains the actual exceptional-activity payment. It does so on a
precisely specified lifted object whose hidden graph is massive.
The exact strong law of the original interior spins is never replaced.

To remove the collar from the compressed response law, one would
still need to control the dependence carried by that strong
interior law and by the remaining halo decoder. Conditioning a hard
halo output may select a different interior posterior. Core
localization before that selection does not prove its contraction.
The absolute non-Gaussian response, fixed pure-power normalization,
full-law uniqueness and complete conformal covariance are unchanged
open requirements.

The imported inputs are the separator-mass manuscript's uniform
pair-graph covariance tail and unique conditional kernel, the CW
geometry and exact original kernel, the BCF buffered activity sum,
and the fixed-zero-source BE bound. The two-field oscillation method
was developed concurrently in the marked-locality task; the present
note specializes it to a free buffered patch, writes its constants,
and derives the exact lifted/CW bridge and summed localization error.
The integrations, output comparisons and sector sums above are
finite conditional identities and their stated limits. No new
public theorem, hard-posterior DSS extension or independent
certification is claimed.
