# Source-scale nonlinear transfer: bridge gain, bounded-interface pruning, and pin-flow dilution

Date: 2026-10-29 (UTC). Fifth exploration batch, frozen baseline
`ising-model-cache/main@c2dee357a8aec69ab20467a588e44bd14622b964`.
The current complete unit `ENTRY.md` was read before this work.
Other units were read only. This is an exploratory author derivation,
not an independent review or a claim of literature priority.

**Sixth-batch continuation.**
[cyclic-interface-response.md](cyclic-interface-response.md) extends
the exact edge ledger to arbitrary cyclic graphs and proves a
positive two-bond join inequality. It also supplies a connected
ladder obstruction to a count-independent many-bond extension and
shows that the accumulated microscopic square gains are `o(B_R)`
in the original diffuse-source normalization. The surviving
zero-field interaction-response term is explicit, but its positive
scale-uniform floor remains open. No previous checker was rerun.

## 1. What this adds

The previous [six-neighbor-appell.md](six-neighbor-appell.md), SN54,
retains a positive fraction of the fourth defect in an explicit local
nonlinear/source observable. Its publication clarification SN57--SN58,
adopting session 8's observable quotient, also shows why this alone is
not an amplitude mechanism: the summed local density can have the same
field limit as a multiple of the original spin source.

This note instead follows the source through a genuine change in scale
or interactions. It establishes three complementary statements.

1. **Constructive exact gluing.** Joining two independent zero-field
   ferromagnetic blocks by one physical bond produces an explicit
   nonnegative fourth-cumulant gain, at least three times the square
   of its variance gain. There is also a positive finite-time response
   recursion, with the component clocks and port response made explicit.
2. **A paid many-bond interface obstruction on the actual lattice.**
   Partition the cubic lattice into side-`L` cubes, retain their internal
   couplings, and retain at most `m` physical bonds at each interface of
   an acyclic nearest-neighbor block graph. For the original critical
   variance-normalized diffuse source, its free pruned variance is at
   most

   \[
   C_f e^{12m\beta_c}\frac{\chi_{2L}}{\chi_R}
   \le C_f e^{12m\beta_c}\frac{L^2}{R}.
   \tag{NG1}
   \]

   Thus a bounded-interface block tree with `L=o(sqrt(R))` loses almost
   all of the original variance. This is a bound on an explicit pruning
   class, not on all coarse graphs or all separator constructions.
3. **Exact pin-flow dilution.** For `q` independent copies of a
   variance-one ferromagnetic source, normalization by `sqrt(q)` keeps
   the complete independent-pin nonlinear mass unchanged while
   stretching its response time by `sqrt(q)`. The nonlinear mass in
   any `C W_q` ordinary iid visits is at most `4C/sqrt(q)`. This can be
   realized with large critical cubic tori, retaining the local critical
   model and the scalar small-regression inputs. It is an obstruction
   to an inference from those inputs alone, not a counterexample to the
   prescribed connected infinite cubic lattice.

Together these results identify what a useful finite-scale induction
must carry: actual connected response generated across interfaces,
and enough original source variance to prevent clock dilution. A
three-replica certificate for the old signed local observable does not
automatically pay either condition.

## 2. Exact one-bond gluing

Let `A,B` be disjoint finite zero-field Ising graphs with nonnegative
pair couplings. Their free laws are independent before gluing. Let

\[
X_A=\sum_{i\in A}w_i\sigma_i,\quad
X_B=\sum_{j\in B}w_j\sigma_j,\qquad w\ge0,
\quad v_A=E X_A^2,\quad v_B=E X_B^2.
\tag{NG2}
\]

Choose actual ports `u in A`, `v in B`, and add one bond with
dimensionless coupling `J>=0`. Write `tau=tanh J`. The resulting
graph is `H`; the source remains `X=X_A+X_B` with its original weights.
Define component quantities

\[
\begin{gathered}
c_u=E_A(\sigma_uX_A),\qquad c_v=E_B(\sigma_vX_B),\\
d_u=-\kappa_{4,A}(\sigma_u,X_A,X_A,X_A),\qquad
d_v=-\kappa_{4,B}(\sigma_v,X_B,X_B,X_B),\\
\mathsf D_A=-\kappa_{4,A}(X_A),\qquad
\mathsf D_B=-\kappa_{4,B}(X_B).
\end{gathered}
\tag{NG3}
\]

These quantities are all nonnegative by GKS and the zero-field
fourth-Ursell inequality. All source occurrences, including repetitions
at a port, are retained.

### Theorem NG-A: exact variance and fourth-defect gain

One has

\[
\boxed{
v_H=v_A+v_B+2\tau c_uc_v,
}
\tag{NG4}
\]

\[
\boxed{
\mathsf D_H=\mathsf D_A+\mathsf D_B
 +4\tau(c_vd_u+c_ud_v)+12\tau^2c_u^2c_v^2.
}
\tag{NG5}
\]

In particular, if `Delta=v_H-v_A-v_B`,

\[
\mathsf D_H\ge\mathsf D_A+\mathsf D_B+3\Delta^2.
\tag{NG6}
\]

**Proof.** Spin-flip symmetry in each component makes the exact
Radon--Nikodym derivative of the glued law relative to the product law

\[
\frac{e^{J\sigma_u\sigma_v}}{\cosh J}
=1+\tau\sigma_u\sigma_v.
\tag{NG7}
\]

The denominator has no additional correction since the two port means
are zero. Expanding `X^2` proves NG4. For the fourth moment the only
new terms have odd source degree in both components. Thus

\[
\begin{aligned}
E_HX^4={}&E_AX_A^4+E_BX_B^4+6v_Av_B\\
&+4\tau\big[(3v_Ac_u-d_u)c_v
                       +c_u(3v_Bc_v-d_v)\big].
\end{aligned}
\tag{NG8}
\]

Subtract this from `3 v_H^2`, using NG4. The terms linear in the
variances cancel, giving NG5. Positivity gives NG6. No conditional
covariance, effective Ising approximation, or asymptotic expansion is
used. The formula is exact for finite `J`, including `J=0`. Zero source
variance in one component is handled by the same unnormalized formula.

### 2.1. The normalized amplitude recursion

Suppose the relevant variances and port correlations are positive.
Write

\[
B_H=\frac{\mathsf D_H}{v_H^2},\quad
B_A=\frac{\mathsf D_A}{v_A^2},\quad B_B=\frac{\mathsf D_B}{v_B^2},
\quad
\alpha_A=\frac{v_A}{v_H},\quad \alpha_B=\frac{v_B}{v_H},
\quad \zeta=\frac{2\tau c_uc_v}{v_H}.
\tag{NG9}
\]

Then `alpha_A+alpha_B+zeta=1`. Introduce the port fourth-response
ratios `ell_u=d_u/(c_u v_A)`, `ell_v=d_v/(c_v v_B)`. The ordinary
Lebowitz bound gives `0<=ell_u,ell_v<=2`. Dividing NG5 by `v_H^2`
gives the exact finite-scale relation

\[
\boxed{
B_H=\alpha_A^2B_A+\alpha_B^2B_B
 +2\zeta(\alpha_A\ell_u+\alpha_B\ell_v)+3\zeta^2.
}
\tag{NG10}
\]

Thus the normalization penalty and the positive connected gain are
separate, explicit terms. In particular `B_H>=3 zeta^2`. The port
ratios are not automatically equal to the block Binder deficit. They
obey only the source-weighted identity

\[
B_A=\sum_{i\in A}\frac{w_i c_i}{v_A}
             \frac{-\kappa_{4,A}(\sigma_i,X_A,X_A,X_A)}{c_i v_A},
\qquad \sum_i\frac{w_ic_i}{v_A}=1,
\tag{NG11}
\]

with zero-weight terms omitted. An actual boundary port must therefore
be paid as a port; an average over source locations cannot be assigned
to it without a further comparison.

### 2.2. A merge-tree certificate in the original normalization

Start with disjoint interacting blocks and add physical bonds whose
quotient graph is a forest, one bond per retained quotient edge. Every
such bond joins two components, so NG5 can be iterated in any chosen
order. If `Delta_e` is its variance gain at that stage, then

\[
\mathsf D_{\rm tree}
\ge\sum_{a}\mathsf D_a+3\sum_e\Delta_e^2,
\qquad
v_{\rm tree}=\sum_a v_a+\sum_e\Delta_e.
\tag{NG12}
\]

If a full original graph is obtained by restoring the other
ferromagnetic edges, the inherited coupling monotonicity of `-u_4`
[CJN, Theorem 1] gives `D_full>=D_tree`. Thus in the full original
variance `v_full`,

\[
\boxed{
B_{\rm full}\ge
\frac{\sum_a\mathsf D_a}{v_{\rm full}^2}
 +3\sum_e\left(\frac{\Delta_e}{v_{\rm full}}\right)^2.
}
\tag{NG13}
\]

This uses the known unnormalized Ursell monotonicity; it does not
claim Binder monotonicity. If there are `n` positive gains, their part
is at least
`3[(v_tree-sum_a v_a)/v_full]^2/n`, by Cauchy--Schwarz. Many small
gains can therefore dilute this particular certificate. The next
section keeps the corresponding field clock explicit.

## 3. A positive finite-time response recursion through one bridge

Let `F_A(s)=log E_A exp(s X_A)` and similarly for `B,H`. Let
`p(s)=E_(A,sX_A) sigma_u` and `q(s)=E_(B,sX_B) sigma_v`. NG7 gives
the exact full-field identity

\[
\boxed{
F_H(s)=F_A(s)+F_B(s)+\log(1+\tau p(s)q(s)).
}
\tag{NG14}
\]

For `s>=0`, GKS and GHS give

\[
0\le p,q\le1,\qquad
0\le p'\le c_u,\quad 0\le q'\le c_v,\qquad p'',q''\le0.
\tag{NG15}
\]

Define the unnormalized cumulative variance responses
`L_A(s)=v_A-F_A''(s)` and the analogous quantities in `B,H`. If
`c_u c_v>0`, put

\[
r_u(s)=1-\frac{p'(s)}{c_u},\qquad
r_v(s)=1-\frac{q'(s)}{c_v},\qquad 0\le r_u,r_v\le1.
\tag{NG16}
\]

The port responses are themselves positive mixed-cumulant budgets:
`c_u r_u(s)=integral_0^s[-kappa_(A,tX_A)(sigma_u,X_A,X_A)]dt`.

Differentiating only the final term of NG14 gives

\[
\begin{aligned}
\big[\log(1+\tau pq)\big]''
={}&\frac{\tau(p''q+2p'q'+pq'')}{1+\tau pq}
-\frac{\tau^2(p'q+pq')^2}{(1+\tau pq)^2}\\
\le{}&\frac{2\tau p'q'}{1+\tau pq}\le2\tau p'q'.
\end{aligned}
\tag{NG17}
\]

Combining with NG4 proves the constructive response inequality

\[
\boxed{
L_H(s)\ge L_A(s)+L_B(s)
 +\Delta\,[r_u(s)+r_v(s)-r_u(s)r_v(s)].
}
\tag{NG18}
\]

If one port correlation is zero, its positive-field mean remains zero
by NG15, and NG14 has no bridge contribution; NG18 then holds with
that contribution set to zero. In particular the common-clock
cumulative variance response cannot decrease on adding this single
bridge. This assertion is restricted to the bridge geometry; no
arbitrary-edge response monotonicity is inferred.

### 3.1. Normalization changes the component clocks

For a variance-one normalization of each graph define

\[
\mathcal A_H(T)=1-
\operatorname{Var}_{H,T X/\sqrt{v_H}}(X/\sqrt{v_H}).
\tag{NG19}
\]

Then `A_H(T)=L_H(T/sqrt(v_H))/v_H`. Writing
`s=T/sqrt(v_H)`, NG18 becomes

\[
\boxed{
\mathcal A_H(T)\ge
\alpha_A\mathcal A_A(T\sqrt{\alpha_A})
 +\alpha_B\mathcal A_B(T\sqrt{\alpha_B})
 +\zeta[r_u(s)+r_v(s)-r_u(s)r_v(s)].
}
\tag{NG20}
\]

Thus even a correct finite response bound in both components is
evaluated at **smaller** normalized times after they are combined.
In the absence of interface gain, balanced iteration stretches the
response time by a square root of the number of blocks. A bridge
induction must overcome this effect through its displayed positive
port term; it cannot suppress the clock factors.

One elementary finite deadline is available: concavity gives
`p'(s)<=p(s)/s<=1/s`, so `r_u(s)>=1/2` for `s>=2/c_u`.
At that time the added variance response in NG18 is at least
`Delta/2`. This deadline need not be bounded in normalized units.
For the original diffuse critical source, every microscopic port
correlation tends to zero. There is no fixed-time conclusion from
this observation alone.

The port requirement is also explicit at the component level:

\[
\mathcal A_A(T_A)
=\sum_{i\in A}\frac{w_ic_i}{v_A}
 r_i(T_A/\sqrt{v_A}).
\tag{NG21}
\]

This is the positive-field analogue of NG11. It identifies the new
interface quantities needed for a recursion; it does not assert that
an arbitrary physical boundary port captures their source average.

## 4. Why a microscopic or mesoscopic forest loses critical source variance

### 4.1. A single-bond forest

For a zero-field Ising forest embedded as a nearest-neighbor subgraph
of `Z^3`, with `0<=J_e<=beta_c`, let `t_c=tanh beta_c<1`. The exact
tree correlation formula gives, for connected sites,

\[
G_F(x,y)=\prod_{e\in[x,y]}\tanh J_e
\le t_c^{\|x-y\|_1}.
\tag{NG22}
\]

Disconnected correlations are zero. Hence its covariance row sum is
uniformly at most

\[
\sum_{z\in\mathbb Z^3}t_c^{\|z\|_1}
=\left(\frac{1+t_c}{1-t_c}\right)^3=e^{6\beta_c}.
\tag{NG23}
\]

For any finite source, Schur's bound therefore gives
`Var_F X_w<=e^(6 beta_c) sum_i w_i^2`. It is important that the
physical edges are nearest-neighbor cubic-lattice edges. An abstract
exponentially growing tree, a long edge joining distant source sites,
or a changed coupling convention is not covered by the geometric sum.

The following theorem allows whole interacting blocks and several
physical bonds at each retained interface. It is not limited to a
single-spin tree calculation.

### Theorem NG-B: bounded-interface block-tree variance bound

Partition `Z^3` into the disjoint cubes
`C_z=Lz+{0,...,L-1}^3`, with integer `L>=1`. In a finite union of
these cubes, retain arbitrary original ferromagnetic internal edges
of strength at most `beta_c`. Between neighboring cubes retain at
most `m>=1` original nearest-neighbor bonds, each of strength at most
`beta_c`. Assume that the graph of cube indices with a nonempty
retained interface is a **forest**. Use free boundary and zero field.

Let `chi_(2L)` be the original infinite critical free susceptibility
summed over the centered infinity-norm box of radius `2L`. For every
finite real source `w`,

\[
\boxed{
\operatorname{Var}_{\rm pruned}\sum_iw_i\sigma_i
\le e^{12m\beta_c}\chi_{2L}\sum_iw_i^2.
}
\tag{NG24}
\]

The source may in particular be the original nonnegative diffuse
source; its normalization is not changed on the left.

#### Proof, step 1: contraction across one multi-bond interface

View the entire spin vector in a cube as one finite-state variable.
An interface has potential
`exp(K(x,y))`, where `K=sum_(uv crossing) J_uv x_u y_v` and
`sum J_uv<=m beta_c`. All subtrees can be integrated into positive
one-cube weights. For two parent states `x,x'`, the oscillation in
`y` of `K(x,y)-K(x',y)` is at most `4m beta_c`.

For two probability measures whose unnormalized likelihood ratio has
log oscillation at most `4a`, the usual total-variation distance is
at most `tanh a`. Here is an elementary finite proof. If the normalized
ratio lies in `[r_-,r_+]`, has mean one, and `r_+/r_-<=e^(4a)`, its
positive deviation has expectation at most
`(1-r_-)(r_+-1)/(r_+-r_-)`. Maximizing this expression subject to the
ratio bound gives `tanh a`. Therefore both conditional directions
across the interface have total-variation contraction at most

\[
\rho=\tanh(m\beta_c)<1.
\tag{NG25}
\]

The same number bounds their maximal correlation, in their actual
edge marginal. Indeed, let `P` be conditional expectation from the
second cube to the first and `P*` its reverse conditional kernel in
the corresponding `L^2` spaces. The self-adjoint nonnegative Markov
operator `P P*` contracts oscillation by at most `rho^2`. Every
nonconstant eigenfunction therefore has eigenvalue at most `rho^2`.
Its centered `L^2` operator norm is at most `rho^2`, so the centered
norm of `P` is at most `rho`. This argument is finite dimensional and
does not assume that a block spin is binary.

The block graph is a tree, so the variables along the unique path
between two blocks form a Markov chain after the side branches have
been integrated. Composing the conditional operators gives, for any
centered observables supported in blocks `a,b`,

\[
|\operatorname{Cov}(Y_a,Y_b)|
\le\rho^{d_{m tree}(a,b)}
 \sqrt{\operatorname{Var}Y_a\operatorname{Var}Y_b}.
\tag{NG26}
\]

The same formula with zero right side applies to distinct components.

#### Proof, step 2: compare one block marginal with its free internal law

Remove one block and consider an adjacent subtree without its
interface to that block. Its zero-field free law is spin-flip
symmetric. The interface message at fixed block spin `x` is

\[
M(x)=E_{\rm subtree}e^{K(x,\sigma)}
     =E_{\rm subtree}\cosh K(x,\sigma),
\qquad 1\le M(x)\le e^{m\beta_c}.
\tag{NG27}
\]

There are at most six adjacent blocks. Multiplying these independent
subtree messages and normalizing shows that the actual block marginal
has density at most `e^(6m beta_c)` relative to its internal free
Ising law. Both laws are spin-flip symmetric, so for a linear source
`Y_a=sum_(i in C_a)w_i sigma_i`,

\[
\operatorname{Var}Y_a
\le e^{6m\beta_c}\operatorname{Var}_{C_a,\rm free}Y_a
\le e^{6m\beta_c}\chi_{2L}\sum_{i\in C_a}w_i^2.
\tag{NG28}
\]

For the last inequality, the internal free two-point functions are
bounded by the original critical ones by GKS. The row sum over one
cube is at most `chi_(2L)`. Schur's inequality applies also to signed
weights. This density comparison is used only at zero field; no
hard-pin or arbitrary-field extension is being asserted.

#### Proof, step 3: sum over the physical block geometry

Every retained block edge joins neighboring cube indices, so
`d_tree(a,b)>=||a-b||_1`. With `s_a=sqrt(Var Y_a)`, NG26 and the
Schur bound for the summable lattice kernel imply

\[
\begin{aligned}
\operatorname{Var}\sum_aY_a
&\le\sum_{a,b}\rho^{\|a-b\|_1}s_as_b\\
&\le\left(\frac{1+\rho}{1-\rho}\right)^3\sum_as_a^2
 =e^{6m\beta_c}\sum_a\operatorname{Var}Y_a.
\end{aligned}
\tag{NG29}
\]

Combining NG28 and NG29 proves NG24. All constants are independent of
the number of blocks, their retained forest, the port choices, and the
finite exterior volume. The proof allows more than one bond at an
interface, including cycles in the physical union of two adjacent
blocks. Its acyclicity requirement concerns the **quotient graph of
blocks**, not the internal physical graphs.

For `m=1`, each interface is a bridge and all block marginals remain
their internal free laws exactly. The density factor in NG28 can then
be omitted, giving the improved constant `e^(6 beta_c)` in NG24.

### 4.2. Consequence in the prescribed original normalization

Now use the original infinite critical free state and fixed nonzero
nonnegative `f in C_c^infinity(R^3)`,

\[
V_R=E_\mu\left(\sum_i f(i/R)\sigma_i\right)^2,\qquad
w_i=V_R^{-1/2}f(i/R),\qquad E_\mu X_w^2=1.
\tag{NG30}
\]

The inherited source estimates [PE, PE4--PE5; NS, NS8] give

\[
\sum_iw_i^2\le C_f/\chi_R,
\qquad cR\le\chi_R\le CR^2.
\tag{NG31}
\]

Inserting this in NG24 proves NG1. In particular, for fixed `m`,

\[
L_R=o(\sqrt R)
\quad\Longrightarrow\quad
\operatorname{Var}_{\rm pruned}X_w\longrightarrow0.
\tag{NG32}
\]

More generally the conclusion holds whenever
`exp(12m_R beta_c) chi_(2L_R)/chi_R ->0`, or under the sufficient
condition `exp(12m_R beta_c) L_R^2/R ->0`. These bounds are uniform
over every pruning in the stated class. In particular searching over
many candidate forests cannot improve them. They do not justify
applying the same estimate to a spin-dependent selected conditional
law, which is a different model.

The exact current/FK variance-gap transports now available in sessions
1 and 3 [MT, MT20--MT29] require a small loss of the original source
variance when interactions or domains are removed. NG32 instead
makes that loss tend to one for these prunings. Thus the strong
forest overlap theorem [FT, FT20--FT26] cannot be imported into the
original diffuse problem by first making this particular type of
variance-preserving forest approximation: the necessary variance
preservation fails quantitatively.

### 4.3. What this obstruction leaves unexcluded

For an acyclic nearest-neighbor block graph to retain a fixed original
variance fraction `r_0>0`, NG24 gives the necessary condition

\[
e^{12m\beta_c}\chi_{2L}\ge c_f r_0\chi_R.
\tag{NG33}
\]

For example, with `L=R^alpha`, `alpha<1/2`, the coarse bounds NG31
force

\[
m\ge\frac{1-2\alpha}{12\beta_c}\log R-O_{f,r_0}(1)
\tag{NG34}
\]

if such a pruning is to retain that fraction. This is a necessary
condition from a deliberately nonoptimal constant, not a sufficient
construction. Growing interfaces of this size may still lose variance.

The following mechanisms remain outside the obstruction: quotient
graphs with cycles; interfaces whose number of physical bonds grows
fast enough that NG33 is not violated; blocks large enough that
`chi_(2L)` is comparable with `chi_R`; or genuinely different block
geometry not satisfying the specified adjacent-cube hypotheses.
For fixed `m`, the sufficient loss range proved here is exactly
`L=o(sqrt(R))` using the inherited `chi_R>=cR` and `chi_L<=CL^2`.
No conclusion for all growing block sizes, all forests of arbitrary
embedded long paths, or all coarse graphs is claimed.

## 5. Pin-flow tensorization: an exact finite-count obstruction

The new session-3 [independent-pin-flow.md][IP] supplies a genuine
ordinary iid position experiment. For a variance-one nonnegative
finite Ising source `X=sum_i w_i sigma_i`, let `W=sum_i w_i`. In a
plus-pin background `A`, define

\[
\mathcal K_0(A)=\sum_iw_i
 \frac{-\kappa_{3,\mu_A}(X,X,\sigma_i)}{1+\mu_A\sigma_i}.
\tag{NG35}
\]

This is exactly IP11, with its true pin denominator. Its independent
birth rates are `w_i`, or equivalently its ordinary iid positions have
law `w_i/W`. The inherited uniform finite-graph bound is
`0<=K_0(A)<=4` for every pin background [IP, IP18--IP24]. The complete
nonlinear mass is `n_0=integral E K_0(A_t)dt`; it is the total
variance loss minus the nonnegative regression part. These facts are
adopted rather than re-proved here.

Take `q` independent copies of this entire finite graph and source.
Write

\[
X^{(q)}=q^{-1/2}\sum_{a=1}^q X_a,
\qquad W_q=\sqrt q\,W.
\tag{NG36}
\]

The resulting graph is an actual zero-field ferromagnetic pair-Ising
graph, with zero couplings between components. Its source variance is
one. Its scalar log mgf and fourth deficit are exactly

\[
F_q(s)=qF_1(s/\sqrt q),\quad
v_q(s)=v_1(s/\sqrt q),\quad B_q=B_1/q.
\tag{NG37}
\]

Thus the magnetic response time is multiplied by `sqrt(q)`, not
preserved by normalization.

### Theorem NG-C: the complete independent-pin budget survives, but short prefixes do not

For a pin background `A=(A_1,...,A_q)`, conditional independence and
multilinearity give

\[
\boxed{
\mathcal K_{0,q}(A)
=q^{-3/2}\sum_{a=1}^q\mathcal K_{0,1}(A_a)
\le\frac4{\sqrt q}.
}
\tag{NG38}
\]

Each component birth process is the base process run at time
`s/sqrt(q)`. Consequently

\[
V_{0,q}(s)=V_{0,1}(s/\sqrt q),\qquad
\mathsf I_{0,q}([0,s])
=\mathsf I_{0,1}([0,s/\sqrt q]),\qquad n_{0,q}=n_{0,1}.
\tag{NG39}
\]

The equality of total nonlinear masses does not imply tightness of
their times.

For the ordinary iid position list in the `q`-copy model, let `h_j`
be the actual nonlinear decrement at visit `j`, with repeated visits
having zero increment, as in IP33. Conditional on its current pin set,
its expected next increment is `K_(0,q)(A)/W_q`. Hence, for every
integer `n>=0`,

\[
\boxed{
E\sum_{j=1}^n h_j\le\frac{4n}{W_q\sqrt q},
\qquad
n\le C W_q\Longrightarrow
E\sum_{j=1}^n h_j\le\frac{4C}{\sqrt q}.
}
\tag{NG40}
\]

This also bounds any stopping prefix whose length is at most that
deterministic `n`, by positivity. Markov's inequality converts it to
a probability bound for capturing any fixed positive mass. No
Poisson approximation, clock limit, or response-biased record
replacement is needed in NG40.

**Proof of the scaling in NG38.** A pin at site `i` in component `a`
has the same conditional magnetization as in that component. Its
third cumulant with two total-source slots is `q^(-1)` times the
component cumulant, since the other components are independent.
Its source weight is `q^(-1/2) w_i`. Multiplying and summing gives
NG38. The variance and each nonlinear decrement scale by `q^(-1)`
in that component, while its clock is slowed by `sqrt(q)`. Integrating
gives NG39. This proves the full statement.

### 5.1. The previously retained local observable tensorizes too

For any fixed odd component-local density `g_i`, define the signed
observable in the same form as SN3,

\[
Q_1=-\sum_iw_iE[g_i W_{X-w_i\sigma_i}].
\tag{NG41}
\]

Use the same density in every independent component, with source
weights divided by `sqrt(q)`. Independence and centering of the
other components give exactly

\[
E[g_i W_{X^{(q)}-q^{-1/2}w_i\sigma_i}]
=q^{-3/2}E[g_i W_{X-w_i\sigma_i}],
\quad Q_q=Q_1/q.
\tag{NG42}
\]

The contribution `3 E[g_iX]` times the variance of the other
components cancels against the same term in the third Appell
polynomial. In particular `Q_q/B_q=Q_1/B_1` when `B_1>0`.
The same positive scaling preserves the favorable/adverse part ratios
of SN42. Thus even the complete relative six-neighbor retention
certificate cannot on its own rule out the clock dilution in NG39.
This is consistent with the spin-field mixing in SN57--SN58, rather
than a separate macroscopic cubic or quintic field.

### 5.2. Locally critical degree-six models can realize the obstruction

The example need not use isolated spins or a subcritical coupling.
Let the base graph be the nearest-neighbor cubic torus of side `L>=3`,
all bonds at the original `beta_c`, and use its uniform total spin
normalized to variance one. Let `N=L^3`, and let `chi_L^tor` be its
uniform zero-field covariance row sum. Then

\[
v_{\rm sum}=N\chi_L^{\rm tor},\qquad
W_L=\sqrt{N/\chi_L^{\rm tor}},\qquad
c_i=1/W_L,\qquad M_LW_L=1,
\qquad W_L\|w_L\|_\infty=1/\chi_L^{\rm tor}.
\tag{NG43}
\]

Critical magnetization continuity, already used in [PE], gives
uniqueness of the zero-field critical state. Any local subsequential
limit of these tori is that state. Therefore every fixed local moment
converges to its prescribed critical value. Also
`chi_L^tor ->infinity`: for every fixed finite ball its correlations
converge to the critical ones, whose susceptibility diverges, and all
terms are nonnegative.

Let `eta_L` be the torus uniform-field magnetization at field
`1/chi_L^tor`. This tends to zero. Indeed that field tends to zero;
any subsequential local limit of the finite torus laws in those fields
is again a zero-field critical Gibbs state, hence the same unique
state with zero magnetization. This is a finite-volume/local-limit
argument, not an assumed finite-size exponent.

The finite-source argument in IP14--IP15, using only GHS, the uniform
field bound and `MW=1`, consequently gives

\[
0\le a_{0,L}\le3\eta_L\longrightarrow0,
\qquad n_{0,L}\ge1-3\eta_L\longrightarrow1.
\tag{NG44}
\]

For `q=q_L ->infinity` independent copies, these total budgets are
unchanged by NG39, whereas the expected nonlinear mass before
`C W_(q,L)` iid visits tends to zero by NG40. Their normalized fourth
deficit is at most `2/q_L`, using the ordinary Ising bound `B<=2`.
The maximum single jump is divided by `q_L`, so small jumps do not
prevent the failure of fixed-prefix capture either.

One can also retain the positive local-observable ratio itself in this
example. Let `lambda_L=6b_(1,L)` be the actual-law coefficient on the
torus. The fixed-neighbor identities and contact bounds SN43--SN46
apply unchanged. The source is uniform, so its torus discrete
Laplacian is zero. Since `sum_i w_i^2 c_i^2=1/N`, they give

\[
Q_L=(1-\lambda_L)B_L+O(N^{-1}).
\tag{NG45}
\]

The finite-source argument of PE12, using this torus's own `eta_L`,
gives `B_L>=3/(8W_L^2 eta_L^2)=3 chi_L^tor/(8N eta_L^2)` for large
`L`. Therefore the relative contact error in NG45 is at most
`C eta_L^2/chi_L^tor ->0`. Local moment convergence makes
`lambda_L ->lambda_c`, and the same coefficient gap SN34 holds on
the torus: in its proof the uniform source with the root omitted has
`c_s=chi_L^tor-G_is >=chi_L^tor-1=c_i`. Thus

\[
\frac{Q_L}{B_L}\longrightarrow1-\lambda_c>0,
\qquad
\frac{Q_{q,L}}{B_{q,L}}=\frac{Q_L}{B_L},\qquad
B_{q,L}\le\frac2q.
\tag{NG46}
\]

This use of the already proved contact estimate calibrates the new
tensorization example; it is not a new proof of relative retention.

All local finite conditional heat-bath identities have the actual
six-neighbor coupling `beta_c`. The torus local moments tend to the
critical lattice moments, and `MW=1`, `H->0`, vanishing regression,
and complete independent nonlinear mass all hold in this construction.
It deliberately does **not** have the prescribed connected infinite
`Z^3` geometry or its actual full-source normalization. It therefore
does not refute the research problem. It proves that those local and
scalar pin-flow inputs alone do not imply the missing finite-prefix
lower bound. A source-scale interaction condition is essential.

## 6. Consequences for the next finite-scale certificate

The positive recursion NG20 is one concrete answer to what a transfer
step must certify. Its new terms are the actual variance fraction
created by the interface and the port covariance responses in the
appropriate component clock. NG10 is its exact zero-field
fourth-cumulant counterpart. Both distinguish the connected gain
from the ordinary normalization penalty.

The favorable graph class is too restrictive to approximate the
original critical source for free: NG24--NG34 show exactly where its
variance-gap cost becomes order one. Even bounded many-bond
interfaces do not remove that obstruction for sub-`sqrt(R)` cubes on
an acyclic quotient. A useful extension must retain enough growing
interface complexity or a network of quotient cycles while paying
the changed source variance and response clock. No bound for arbitrary
multi-terminal cyclic quotients is proved here.

The independent-pin formulation gives a matching lower-bound target:
a fixed fraction of the actual nonlinear budget within `O(W_R)` iid
visits. IP39's longer prefix and CT24's calibrated count transfer
are valuable interfaces, but NG38--NG44 demonstrate why neither
complete mass nor accurate time/count conversion forces this target.
The physical connected-response surplus supplied by a successful
gluing step must be used; the local Appell response ratio can persist
unchanged under the exact dilution example.

This note proves no scale-uniform positive Binder amplitude on the original
critical cubic lattice, no fixed-time response floor there, and no
closure of the six-neighbor degree-five family under block
elimination. It supplies an exact finite response/amplitude recursion,
a quantitative obstruction for a broad explicit bridge-based
implementation, and a locally critical finite-model obstruction to
replacing the missing connected input by the current scalar pin-flow
facts.

## 7. Sources, adoption record, and computation scope

- [six-neighbor-appell.md](six-neighbor-appell.md), SN54 and the
  publication clarification SN57--SN58. The latter adopts session 8,
  `heatbath-observable-quotient.md`, HO11/HO15 and HO18--HO19, at
  `0576d407b26890734014f58d8faff8e5e15fffc7`.
- **[IP]** Session 3, [independent-pin-flow.md][IP], read in full at
  this batch's baseline; blob `8aef2fcadb512e99c5bfddc6fa7a88bc93ccacc0`.
  Adopted definitions IP10--IP11/IP33, the all-background bound IP24,
  and the finite-source regression argument IP14--IP15. The new
  tensorization and finite-prefix upper bound are NG38--NG40.
- **[MT]** Session 3, [marked-response-transfer.md][MT], read in full;
  blob `1da7fcde2ec3ce0da3d8707c62f129e502819abd`. MT20--MT29 retain
  the original normalization and pay an actual free-domain change
  by its variance loss. Its pair-marked source-mask theorem is not
  being silently applied to interaction deletion.
- **[CT]** Session 3, [response-count.md][CT], read in full; blob
  `6bb2a8848093933d65f305f083fa0035e33c85fc`. Its calibrated Gamma
  clocks and threshold transfer keep the actual response-count
  marginal; NG40 concerns the different ordinary iid experiment of
  IP33--IP35.
- **[FT]** Session 1, [overlap-source-16.md][FT], blob
  `5911b46f53d800360b8f66a1a2c563af916968e1`. The forest comparison
  FT20--FT26 and its scope were read to distinguish them from the new
  original-lattice pruning estimate. Its exact overlap kernel is not
  assumed for block trees with internal cycles or for general cubic
  free complements.
- **[PE]** Session 3, [pin-evolution.md][PE], PE4--PE5 and
  PE12--PE13: original fixed-source normalization, susceptibility
  comparisons and critical magnetization continuity. The continuity
  input and its original primary attribution are inherited; no
  critical exponent is assumed for the torus construction.
- **[NS]** Session 3, [native-separator.md][NS], NS8, records the
  original all-scale susceptibility bounds used in NG31.
- **[CJN]** Camia--Jiang--Newman,
  [Monotonicity of Ursell functions in the Ising model,
  arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), Theorem 1:
  `-u_4` is increasing in every ferromagnetic coupling, with repeated
  marks allowed. This inherited theorem is used only to restore
  deleted edges in NG13, not to infer normalized Binder monotonicity.
- Ordinary nonnegative-field GHS and zero-field fourth-cumulant
  inequalities have the same pair-ferromagnetic hypotheses as in
  the preceding manuscript; see Lebowitz,
  [GHS and other Inequalities, CMP 35 (1974), 87--92](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf).

All new claims above are proved by the displayed finite identities,
conditional-kernel estimates, and specified limiting arguments. No
new numerical experiment was needed, no inherited checker was rerun,
and no numerical critical-temperature fit or graph search is used.

[IP]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md
[MT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/marked-response-transfer.md
[CT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/response-count.md
[FT]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-source-16.md
[PE]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-evolution.md
[NS]: https://github.com/TheorySwampland/ising-model-cache/blob/c2dee357a8aec69ab20467a588e44bd14622b964/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-separator.md

## 8. Publication source synchronization

At `2b4400ed76ca5dc281ce0b6d05c7d4be92691549`, session 4's current
status and directly relevant new statements were read. Its
[quenched-deletion-pressure.md](https://github.com/TheorySwampland/ising-model-cache/blob/2b4400ed76ca5dc281ce0b6d05c7d4be92691549/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/quenched-deletion-pressure.md),
QD17--QD23, whose hypotheses and displayed derivation were read,
isolates a positive physical interaction-cut pressure on the retained
original current component. Its bounded average reproduces the
fixed-time variance loss up to the paid direct-source error
`2t^2 M_R^2`; no lower floor for that cut pressure is proved. This is
a sharper description of the connected input still needed above.
The new independent-birth Schur-slack result remains at a growing
horizon. The sparse physical face has small selection parameter but
diverging normalized source cost `sqrt(R^3/chi_R)`, and its supplied
Gaussian loss certificate is absorbed by regression. The newly closed
averaged FK energy sign pays a thermal interval whose displayed
normalized lower budget vanishes. Thus none supplies the fixed
`O(W_R)` prefix mass or connected interface floor missing here. No
proof above was revised and no checks were rerun for this scope sync.
