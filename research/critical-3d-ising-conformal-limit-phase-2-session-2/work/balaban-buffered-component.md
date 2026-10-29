# Buffered anomalous integration with a growing good collar

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`56d8b6748f6528c962bb6f63b45124b61c485f04`; the complete unit ENTRY was
read again. The unit's preceding integration and coding batch is
`9612789`. These are author derivations, without independent review or
a claim to have completed the original conformal-limit problem.

## 1. Result and purpose

A bad core can be integrated together with a growing layer of good
cells while preserving the complete marked conditional weight. The
new domain is a union of coarse cubes. Its exposed boundary divided
by its volume is at most `6/(2r+1)`, where `r` is the buffer width.
On the actual maximal-component event, every straddling label and
every coarse cell carrying the raw outer collar is good; bad marks
are at depth at least `r` inside the domain.

Enlarging the integrated region dilutes exceptional probability. The
correct payment is a count of **all possible bad witnesses**, not an
assignment of badness to the good buffer. For `v=(2r+1)^3`, the complete
marked activity has actual-law decay per integrated cell at least

\[
\theta_r\ge\frac{-\log q-\log v-1}{v},
\tag{BCF1}
\]

where `q` is the previous joint bad-event parameter. Conditional
factorization uses the same true raw exterior for all components.
The output includes all generated interactions and the finite BRQ
response code; no product reference or hard-posterior correlation
inequality is introduced.

With `K_n=kappa log n+O(1)` and sufficiently small
`(2r_n+1)^3/log n`, the buffer width tends to infinity and the rooted
complete activity sums remain uniformly controlled. They in fact
tend to zero because every integrated domain then has volume at
least `(2r_n+1)^3`. The existing source approximation can be composed
in the same activity norm with error `O(epsilon_n)`.

The remaining raw-collar action is still strong. Its cost per
integrated cell is `O(n^2/r_n)`, which diverges on this schedule.
Good-cell source coding does not yet replace that zero-source action.

## 2. Fixed chart, bad core and enlarged domain

Use the ordinary separator geometry (CW1)--(CW3) of
[balaban-component-weight.md](balaban-component-weight.md), at one
common interior side `n=2^N`. Fix the same zero-source BE chart for all
cells, including its common `J,p,s,K`. Write `b_z` for its bad flag.
The true original separator marginal is `nu`; the flags are not
recomputed after choosing a source.

The sole exceptional input is WA3, inherited from BE13a--BE18:

\[
\mu_X\{b_z=1\text{ for every }z\in A\}
\le A_Xq^{|A|},\qquad
q=\left(\sqrt2e^{-K/8}\right)^{1/64}=e^{-\lambda},
\quad
\lambda=\frac K{512}-\frac{\log2}{128},
\quad
A_X=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)}.
\tag{BCF2}
\]

At zero source `A_X=1`. The probability argument allows any source
with finite displayed Laplace budget. When using sourced conditional
factorization, restrict to original linear spin sources or another
specified source that factorizes over the integrated regions after
conditioning on their common exterior, as in WA2--WA7.

Fix an integer `r>=1`, and put

\[
\ell=2r+1,\qquad v=\ell^3,\qquad R=2r+2,
\qquad
N_t^\infty(A)=\{z:\operatorname{dist}_\infty(z,A)\le t\}.
\tag{BCF3}
\]

Give bad core sites the graph joining sites at coarse `ell^infinity`
distance at most `R`. For any finite nonempty connected bad core `A`,
its buffered domain is

\[
D=N_r^\infty(A)=\bigcup_{a\in A}
\bigl(a+\{-r,\ldots,r\}^3\bigr).
\tag{BCF4}
\]

Initially all statements can be made in a finite cell window. The
large-domain bound below also rules out infinite core components in
the parameter range used for the growing-buffer construction.

Two distinct maximal bad core components have mutual distance greater
than `R`. Their buffered domains therefore have mutual `ell^infinity`
distance at least three. Each domain is connected in the fixed graph
\(\mathcal G_2^\infty\) joining sites at `ell^infinity` distance one or
two: two core cubes with centers at distance at most `2r+2` have mutual
distance at most two. This graph has degree

\[
D_0=5^3-1=124.
\tag{BCF5}
\]

Thus the graph used to count integrated-domain shapes does not grow
with the buffer width. The core graph does grow; its entropy is paid
through the witness estimate below, not silently ignored.

## 3. Exposed boundary and the good outer layer

Let `d=|D|`, and let `b(D)` count ordinary coarse nearest-neighbor edges
crossing `D` and its complement, as in CW27. Fix any line parallel to
one coordinate axis. Its intersection with `D` is a union of integer
intervals; every connected interval has length at least `ell`, because
it contains a full contributing cube slice. If the line contains `m`
sites of `D`, it has at most `m/ell` such intervals and therefore at
most `2m/ell` boundary edges. Sum over lines in all three directions:

\[
\boxed{\mathfrak b(D)\le\frac{6|D|}{2r+1}.}
\tag{BCF6}
\]

No convexity or absence of holes is required. Every core site `a` has
the whole cube `N_r^infinity({a})` inside `D`, so its distance to the
complement is at least `r+1`.

For an actual maximal core component, `A` is exactly the bad set
inside `D`. Any extra bad site there would be at distance at most
`r<=R` from a core site and hence join the same component. Maximality
also gives

\[
b_z=0\quad\text{for }z\in N_R^\infty(A)\setminus A,
\qquad
N_R^\infty(A)=N_{r+2}^\infty(D).
\tag{BCF7}
\]

The affected cell factors are `I(D)`, and fully internal ones are
`J(D)`, in the notation of CW5 and CW27. Since `r>=1`, every core cell
belongs to `J(D)`. All straddling cells `H(D)=I(D)\setminus J(D)` are
therefore good on the maximal-component event. The separator collar
uses only blocks outside `D` at coarse distance at most two, so every
such block's cell flag is also good by (BCF7).

The complete integration theorem CW27--CW33 now applies to `D`:

\[
\begin{aligned}
|\partial_SU_D|&\le8n^2\mathfrak b(D)
                    \le\frac{48n^2d}{\ell},\\
W_D&=W_D^{\rm int}W_D^{\rm bd},\qquad
|\log W_D^{\rm bd}|\le9\beta_cn^2\mathfrak b(D)
                    \le\frac{54\beta_cn^2d}{\ell},\\
e^{-18\beta_cn^2\mathfrak b(D)}
&\le\frac{d\mathsf K_D}{d\kappa_D^{\rm int}}
\le e^{18\beta_cn^2\mathfrak b(D)}.
\end{aligned}
\tag{BCF8}
\]

Here the raw kernel integrates all separator spins in `U_D`, including
the internal intersection lines, and the full interior partition
functions. Its strong interior reference is the same ordinary free
Ising marginal as in CW31--CW33. The marked reference retains all hard
support. A raw spin explicitly stored by a bad output reappears as a
mark; integrating its raw variable does not discard that output.

## 4. Counting every possible bad witness

For a deterministic finite domain `D` of the form (BCF4), let `E_D`
be the event that at least one connected all-bad set `A subset D`
satisfies `D=N_r^infinity(A)`. This is a union event, not a sum of
activities counted repeatedly for different witnesses. There is one
marked kernel per domain; core flags or a canonical witness can be
included in its output.

Every witness obeys

\[
|A|\ge |D|/v,
\qquad
N_B(D):=\sum_{z\in D}b_z\ge |D|/v\quad\text{on }E_D.
\tag{BCF9}
\]

An explicit crude count of all witnesses is
`sum_(k>=ceil(d/v)) binom(d,k) q^k`; connectivity and the exact
thickening requirement only reduce this count. A useful sharper
bound includes all these possibilities through the positive
generating polynomial. For any finite `L` and `z>=1`, expansion and
(BCF2) give

\[
\begin{aligned}
\mu_X(z^{N_B(L)})
&=1+\sum_{\varnothing\ne A\subseteq L}
(z-1)^{|A|}\mu_X\{A\text{ all bad}\}\\
&\le1+A_X\bigl([1+q(z-1)]^{|L|}-1\bigr)\\
&\le A_X[1+q(z-1)]^{|L|}.
\end{aligned}
\tag{BCF10}
\]

The last inequality uses `A_X>=1`. No independent bad flags are
introduced.

For pairwise disjoint domains `D_1,...,D_k`, the joint witness event
forces at least `sum_i|D_i|/v` bad sites in their union. If `vq<1`,
choose `z=(vq)^(-1)>1` in Markov's inequality and (BCF10). Writing
`d_tot=sum_i|D_i|`, obtain

\[
\boxed{
\mu_X\left(\bigcap_iE_{D_i}\right)
\le A_X\rho_r^{d_{\rm tot}},\qquad
\rho_r=(vq)^{1/v}(1+v^{-1}-q),\qquad
\theta_r=-\log\rho_r
\ge\frac{\lambda-\log v-1}{v}.
}
\tag{BCF11}
\]

The lower bound follows from `log(1+v^(-1)-q)<=v^(-1)`. There is one
source factor `A_X`, not one for each component or witness. This is
the payment for the growing good buffer. The set `D` is not treated
as all bad.

## 5. Complete marked kernels and simultaneous maximality

For a deterministic domain `D`, use the exact conditional kernel

\[
k_D(du\mid\xi)=\frac{W_D(u;\xi)}{\sum_wW_D(w;\xi)}
\tag{BCF12}
\]

on the separator spins `U_D`, and push it to all response labels with
indices in `I(D)`. The map can be either BM's exact-mean record or the
finite BRQ record; both retain the same bad flag. Multiplying by the
indicator of `E_D`, and by any additional admissible local label
constraint, gives a complete positive subkernel `mathsf B_D^xi`.
Its mass is at most

\[
p_D(\xi)=k_D(E_D\mid\xi)\in[0,1].
\tag{BCF13}
\]

All exact source-free cell factors and all label compatibility are
inside this kernel. The original reference remains in its
denominator; (BCF8)'s large strong factor is not charged a second
time in the activity estimate.

For a finite family with pairwise domain distance greater than two,
condition on the **same** raw exterior of `U=union_i U_Di`. No
separator edge, interior factor, or local label can touch two
integrated regions. The raw kernels factor conditionally. Therefore
the full marked masses obey

\[
\boxed{
\int\prod_i\|\mathsf B_{D_i}^\xi\|_{\rm TV}
\,\nu_{U^c}(d\xi)
\le\nu\left(\bigcap_iE_{D_i}\right)
\le\rho_r^{\sum_i|D_i|}.
}
\tag{BCF14}
\]

The sourced version has the right side multiplied by `A_X` and uses
the exact sourced conditional kernels and common sourced exterior.
Bad flags remain defined at zero source. Total variation of a
positive subkernel here means its mass.

An exact maximal-component event is more restrictive than `E_D`.
It requires that `A_D={z in D:b_z=1}` itself be connected, have
`D=N_r^infinity(A_D)`, and that every flag in
`N_(r+2)^infinity(D)\setminus D` be good. The first two requirements
are functions of the output labels in `D subset I(D)`. Each individual
good-halo flag touches at most one integrated region. Assign it to
that unique kernel if it touches one, and otherwise keep it as a
factor of the common exterior. Repeated constraints are inserted
once. Shared halos can produce a zero weight, which causes no
problem. Thus exact maximal-component weights, their complete
marks and all good buffers have the form

\[
\int F_{\rm ext}(\xi)
\prod_i\mathsf B_{D_i}^{\rm max,\xi}(dt_i)
\,\nu_{U^c}(d\xi),\qquad
0\le F_{\rm ext}\le1,\qquad
\|\mathsf B_{D_i}^{\rm max,\xi}\|_{\rm TV}\le p_{D_i}(\xi).
\tag{BCF15}
\]

Far halo flags are exterior factors, not a new long-range factor
inside (BCF12). They must not be silently dropped. No FKG, DSS or
mixing theorem is assigned to these hard-constrained marked kernels.

For `p>=1`, since each mass is at most one, (BCF14) also gives

\[
\left\|\prod_i\|\mathsf B_{D_i}^\xi\|_{\rm TV}\right\|_{L^p(\nu_{U^c})}
\le\rho_r^{\sum_i|D_i|/p}.
\tag{BCF16}
\]

With a source, the right side has `A_X^(1/p)`. An essential supremum
bound smaller than one is not asserted.

## 6. A summed activity norm and a large-domain tail

Allow an arbitrary complete local interaction insertion `V_D`, real
or complex, with `|V_D|<=b|D|`. It multiplies the kernel norm by at
most `exp(b|D|)`. For `a,b>=0`, define the rooted collection norm by
summing `exp(a|D|)` times that norm in actual-exterior `L^p`, over
distinct admissible domains through a fixed root. Every such domain
is connected in the degree-124 graph (BCF5) and has at least `v`
sites. A fixed spanning-tree traversal bounds the number of domains
of size `d` through the root by `D_0^(2(d-1))`. Consequently, if

\[
t=\exp(a+b-\theta_r/p),\qquad D_0^2t<1,
\qquad
F_v(t)=\frac{t(D_0^2t)^{v-1}}{1-D_0^2t},
\tag{BCF17}
\]

then

\[
\boxed{\mathfrak B_{p,a,b}^{(r)}(z)\le F_v(t).}
\tag{BCF18}
\]

The sourced norm has the factor `A_X^(1/p)`. This explicitly counts
domain shapes as well as the bad witnesses already paid in (BCF11).
The threshold is

\[
\theta_r>p\,[a+b+2\log124].
\tag{BCF19}
\]

For compatible families touching a finite root window `Lambda`,
the same one-common-exterior bound yields

\[
\sum_{\mathcal F\ \mathrm{compatible}}
\int\prod_{D\in\mathcal F}
e^{a|D|}\|\mathsf B_{D,V_D}^{\xi}\|_{\rm TV}\,d\nu_{U^c}
\le\exp\{|\Lambda|F_v(e^{a+b-\theta_r})\}.
\tag{BCF20}
\]

Assign each domain one root in the window when defining this family
sum. Dropping incompatibility only enlarges the sum. Under a source
the right side is replaced by
`1+A_X(exp{|Lambda|F_v(exp(a+b-theta_r))}-1)`. The exterior marginal
still depends on the integrated family; this is an absolute positive
activity estimate, not a connected logarithmic expansion.

Similarly, for the actual domains meeting `Lambda`,

\[
\mu_X\{\exists D:\ D\cap\Lambda\ne\varnothing,\ |D|\ge L\}
\le A_X|\Lambda|\,
\frac{\rho_r(D_0^2\rho_r)^{\max\{L,v\}-1}}
{1-D_0^2\rho_r}.
\tag{BCF21}
\]

The same estimate applies to existence of any witness-generated
domain with these properties. An infinite bad core through a given
site would contain finite connected bad subsets of arbitrarily
large size. Their buffered domains witness the latter event at
arbitrarily large `L`. Thus, when `theta_r>2log124`, no such infinite
core component occurs almost surely. This justifies the global
maximal-component construction in this regime.

## 7. A growing buffer compatible with the finite response code

Fix a desired norm with finite `p>=1`, `a,b>=0`, and choose

\[
\theta_*>p\,[a+b+2\log124],\qquad
K_n=\kappa\log n+K_0,
\qquad \kappa>0.
\tag{BCF22}
\]

For all sufficiently large dyadic `n`, take

\[
r_n=\left\lfloor
\frac12\left(\frac{\kappa\log n}{1024\theta_*}\right)^{1/3}
-\frac12\right\rfloor,
\qquad v_n=(2r_n+1)^3.
\tag{BCF23}
\]

Increase the starting `n` so that `r_n>=1`. Then
`v_n<=kappa log n/(1024theta_*)`, `r_n` tends to infinity, and
`v_n/log n` tends to `kappa/(1024theta_*)`. Equations (BCF2) and (BCF11)
give

\[
\liminf_{n\to\infty}\theta_{r_n}\ge2\theta_*,
\qquad
\theta_{r_n}\ge\theta_*\quad\text{eventually},
\qquad
r_n^3\sim\frac{\kappa}{8192\theta_*}\log n.
\tag{BCF24}
\]

The activity gap is therefore uniform. With
`t_*=exp(a+b-theta_*/p)`, the norm in (BCF18) is bounded by
`A_*^(1/p) F_(v_n)(t_*)`, which tends to zero as a fixed negative
power of `n`, up to an `n^(o(1))` factor. This stronger conclusion
uses the minimum buffered volume, not an assumed bad-cell
independence.

For compatibility with BRQ's subarea record-information result,
choose the slope `kappa=8(h+2)` for any desired bad-information decay
power `h>0`, and the constant `K_0` prescribed by BRQ16 for a fixed
source class `A_X<=A_*`. The BRQ schedule
`epsilon_n=(log(n+e))^(-gamma)`, `J_n=O(log log n)`, its finite shape
label and mean quantization remain unchanged. The bad flag is the
same one used in the buffered construction. Thus the per-cell
actual-law entropy remains `n^(o(1))` and its all-record source error
is `epsilon_n`, while (BCF23) gives a growing buffer. No entropy bound
conditioned on an individual rare buffered output is inferred from
the unconditional BRQ estimate.

## 8. Source error in the good buffer

The buffered domain is not all bad, so CW34's boundary-only source
error cannot be assigned to it. Its affected set satisfies

\[
|I(D)|\le |D|+\tfrac12\mathfrak b(D)
\le c_r|D|,\qquad c_r=1+3/\ell.
\tag{BCF25}
\]

For cell-source errors bounded by `epsilon`, the safe error for the
full conditional normalizer is therefore `E_D^full<=c_r d epsilon`.
After restricting both kernels to a fixed witness or actual maximal
event and normalizing within that same event, all bad cells there
have exact source functions. Since there are at least `d/v` of them,

\[
\boxed{
E_D^{\rm restricted}
\le\left(|I(D)|-N_B(D)\right)\epsilon
\le\left(1+\frac3\ell-\frac1v\right)d\epsilon.
}
\tag{BCF26}
\]

For a specified actual core `A`, the sharper first bound is
`[d-|A|+b(D)/2]epsilon`. The good buffer contributes volume-order
error even though the external collar is good. BM interpolation
gives symmetric relative entropy at most the squared deterministic
error and total variation at most half that error in the restricted
normalized comparison.

For subprobability kernels normalized by the full denominator, keep
the safe `E_D^full`. WA21--WA23 then give the positive measure
comparison and actual-law difference bound

\[
\left\|\widehat{\mathsf B}_D^{X,\xi}
-\mathsf B_D^{X,\xi}\right\|_{\rm TV}
\le(e^{2c_r d\epsilon}-1)p_D^X(\xi),
\tag{BCF27}
\]

and the analogous tensor-product estimate for a separated family
with `d` replaced by its total domain volume. The exact sourced
common exterior is the same in both expressions.

This error is summable in the activity norm. With
`t=exp(a-theta_r/p)` and `D_0^2 t exp(2c_r epsilon)<1`, sum (BCF27)
over domains through a root to obtain

\[
\boxed{
\sum_{D\ni z}e^{a|D|}
\left\|\left\|\widehat{\mathsf B}_D^{X,\xi}
-\mathsf B_D^{X,\xi}\right\|_{\rm TV}\right\|_{L^p}
\le A_X^{1/p}
\bigl[F_v(te^{2c_r\epsilon})-F_v(t)\bigr].
}
\tag{BCF28}
\]

On any fixed activity gap the bracket is `O(epsilon)`, uniformly in
`r>=1` and `v`: the series has positive coefficients and its
derivative is bounded by the derivative of `F_1(t)=t/(1-D_0^2t)`.
Hence BRQ's logarithmically vanishing local error remains vanishing
after the buffered component sum, for any fixed `gamma>0`.

This is a collection-of-kernels norm. It is not a volume-free total
variation statement for an arbitrary growing physical experiment.
Original-spin reconstruction still uses the exact source-dependent
interior decoder. Changing the common exterior law or substituting
an unsourced interior decoder is a separate operation.

## 9. What is paid and what remains

The new module integrates a bad core and a growing good buffer on
the true zero-source law. It has an exact complete marked kernel,
all-good straddling output, boundary/volume ratio tending to zero,
an explicit witness-counted activity bound, simultaneous-component
control and a source error summable in that norm. It is compatible
with the finite response code without adding a new bad event or
assuming that the retained critical mean is small.

The normalization continues to contain the complete strong interior
law. If one attempted to remove its remaining boundary factor by
the deterministic estimate (BCF8), the per-domain exponent would
contain a term of order `n^2 d/r_n`. On (BCF23), the activity decay per
cell is of order one while `n^2/r_n` diverges. The available estimates
therefore do not pay that replacement. Boundary goodness controls
the prescribed bounded source experiment, not the full zero-source
Boltzmann weight under an arbitrary raw boundary field.

The remaining constructive task is a dependence estimate through
this genuinely growing good buffer, or a stable representation that
continues to retain its strong collar. Hard response constraints do
not preserve the hypotheses of the ordinary-pair-graph DSS theorem.
Actual-law small activities alone still do not imply a summable
connected logarithm after the critical exterior is integrated.
The original non-Gaussian lower response, fixed pure-power
normalization, full-law uniqueness and complete conformal covariance
remain separate unresolved requirements.

## Source and derivation record

The imported inputs are BE13a--BE18's fixed-zero-source joint bound,
CW1--CW34's complete local kernel and exposed-boundary factor,
WA2--WA23's common-exterior norm and source normalization scope, and
BRQ13--BRQ26's finite code. Their original-state and public-input
provenance remains as recorded in those manuscripts. The buffered
geometry, interval-slice boundary estimate, witness generating bound,
growing-width schedule and summed good-buffer source estimate are
derived here by finite conditional factorization, positivity and
explicit counting. No additional public theorem or independent
certification is claimed.
