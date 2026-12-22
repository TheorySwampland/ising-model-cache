# Actual weak observations on arbitrary-depth forests

Twenty-second exploration batch for phase-2-session-1. Date: 2026-10-29 (UTC). Starting published main: 32083393201365103a4f30769edec0cf21c25e83. The unit ENTRY.md was reread in full. This is an author derivation, without an independent review or a claim of literature priority. The original positive source, its variance, the actual overlap distribution, and the same coordinate allocation are retained throughout.

## Outcome

On every finite free zero-field ferromagnetic forest, an admissible allocation gives a contraction for the actual observation of **every** square-integrable overlap observable:
\[
V_f^{\mathrm E}(su_i^2)\le s\,\operatorname{Var}(f),
\qquad
V_f^{\mathrm G}(t)\le (1-e^{-t})\operatorname{Var}(f).
\]
The first inequality uses the prescribed independent coordinate mask; the second uses the original Gaussian channel at the stated time. Their proof controls normalized conditional correlations under all pinning records and all external fields. It neither replaces the observed distribution nor requires a bounded collective spin covariance.

When every vertex is available to the allocation optimization, the original positive source also satisfies the reverse comparison
\[
\delta_X\le A_*,
\qquad
A_*=\max_{D_uKD_u\preceq I}\sum_i u_i^2g_i^4/C^2.
\]
Together with the previously proved forest full-response estimate, this gives, for the optimal allocation and \(L=e^{2J_*}\),
\[
\boxed{
\begin{aligned}
V_m^{\mathrm E}(su_{*,i}^2)&\le (L-1)s A_*,\\
V_m^{\mathrm G}(t)&\le (L-1)(1-e^{-t})A_*,\\
\Delta_t^{\mathrm G}
&\ge
\left[\frac{t}{1+t}-(L-1)(1-e^{-t})\right]A_*.
\end{aligned}}
\]
The Gaussian estimate holds for all \(t\ge0\), and the independent-mask estimate for \(0\le s\le1\).

In particular, if
\[
\theta_*=\tanh J_*<\frac13,
\qquad
t_0=\frac{2-L}{L}=\frac{1-3\theta_*}{1+\theta_*}>0,
\]
then the same original Gaussian experiment obeys
\[
\boxed{\qquad
\Delta_t^{\mathrm G}\ge
\frac{2-L}{2}\,t A_*,
\qquad 0<t\le t_0.
\qquad}
\]
The analogous lower bound holds for independent reveals with \(s\le t_0\).

This is an arbitrary-depth, arbitrary-positive-source forest theorem. It replaces the previously needed quadratic even-response estimate by a sufficiently small first-order coefficient. It does not prove a uniform \(O(t^2A)\) remainder. A fixed-degree family below certifies a positive signal floor and a diverging collective spin eigenvalue within this scope. A separate exact star calculation shows why the availability of all vertices cannot be replaced by availability of all source sites.

The note also identifies a precise failure of the proposed rooted source-insertion profile: even on a bounded-coupling path, a normalized source insertion can be exponentially larger than its proposed one-visit \(K\)-weighted budget. That obstruction concerns a prospective proof norm; it does not contradict the response theorem.

## 1. Original model, common normalization, and observations

Let \(\mathcal T=(V,E)\) be a finite forest, with free boundary condition, zero external field, and finite nonnegative couplings \(J_e\). Zero-coupling edges can be removed. Write
\[
\theta_e=\tanh J_e,\qquad r_e=\theta_e^2,
\qquad
G_{ij}=E[\sigma_i\sigma_j],
\qquad K_{ij}=G_{ij}^2.
\]
Within a component, \(G_{ij}\) is the product of the \(\theta_e\)'s on the unique path; it is zero between distinct components. The matrix \(K\) is positive definite. Let
\[
X=\sum_{x\in V}w_x\sigma_x,\quad w_x\ge0,\quad
C=EX^2>0,\quad
g_i=EX\sigma_i,\quad h_i=\frac{g_i^2}{C}.
\tag{FC1}
\]
Let \(\tau\) be an independent original replica, \(X'=\sum_xw_x\tau_x\), and \(q_i=\sigma_i\tau_i\). Define the full-overlap observables
\[
m(q)=E[X^2/C\mid q],
\qquad
r(q)=E[XX'/C\mid q].
\tag{FC2}
\]
Here \(Em=1\), \(Er=0\). The original deficit is
\[
\delta_X=-\frac{\kappa_4(X)}{2C^2}
=\frac{3C^2-EX^4}{2C^2}
=Er^2-\operatorname{Var}(m).
\tag{FC3}
\]
The last equality is the original full-overlap physical identity. It can also be seen directly: conditional on \(q\), the agreement and disagreement spin domains are independent. Hence \(X+X'\) and \(X-X'\) are conditionally independent, and the product of their conditional second moments has expectation \(E(X^2-X'^2)^2\). Expanding this expression gives FC3.

For a deterministic nonnegative allocation \(u\), impose
\[
D_uKD_u\preceq I,\qquad
A(u)=\sum_i u_i^2h_i^2.
\tag{FC4}
\]
In particular \(u_i^2\le1\). The available observation set may be any subset of \(V\), represented by putting \(u_i=0\) outside it. In Sections 2–3 no source positivity or full observation set is needed.

The independent reveal experiment chooses \(J\subset V\), independently of the spins, with independent indicators
\[
P(i\in J)=su_i^2,\qquad 0\le s\le1,
\]
and outputs \(O_s^{\mathrm E}=(J,q_J)\). The Gaussian experiment outputs
\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i,\qquad t\ge0,
\]
with independent standard Gaussian \(Z_i\)'s. For either output \(O\), let
\[
m_O=E[m\mid O]=E[X^2/C\mid O],\qquad
r_O=E[r\mid O]=E[XX'/C\mid O],
\]
\[
V_m(O)=\operatorname{Var}(m_O),
\qquad
\Delta(O)=Er_O^2-V_m(O).
\]
The equalities use the actual joint law. No source-biased expectation appears in these definitions.

## 2. Conditional correlation domination on a forest

### 2.1 The overlap is a tree Ising model with squared edge parameters

In the original free forest, the component root spins are unbiased independent signs, and the edge variables \(\sigma_i\sigma_j\) are independent with means \(\theta_e\). For the two replicas, the overlap edge variables \(q_iq_j\) are therefore independent with means \(r_e\). Thus \(q\) is exactly the free forest Ising law with edge couplings
\[
\widehat J_e=\operatorname{arctanh}(r_e).
\tag{FC5}
\]
This assertion is particular to the forest; a general overlap marginal is not being identified with a pair-Ising model.

After conditioning on any subset of \(q\)'s, the unpinned variables form independent forest components with the same remaining edge couplings and induced fields. Multiplication by a Gaussian likelihood also only adds fields, since \(q_i^2=1\).

### 2.2 A field-uniform normalized two-spin bound

Consider two neighboring spins under any forest Ising law with arbitrary finite external fields. Integrating all side branches gives a two-spin distribution with weights
\[
A=P(+,+),\quad B=P(+,-),\quad
C_0=P(-,+),\quad D=P(-,-),
\]
up to a common positive normalization, and
\[
AD/(BC_0)=e^{4\widehat J_e}.
\]
Its Pearson correlation is
\[
\operatorname{Corr}(q_i,q_j)
=\frac{AD-BC_0}
 {\sqrt{(A+B)(C_0+D)(A+C_0)(B+D)}}.
\]
The two products under the square root are each at least
\((\sqrt{AD}+\sqrt{BC_0})^2\), by the arithmetic-geometric mean inequality. Consequently
\[
0\le\operatorname{Corr}(q_i,q_j)
\le
\frac{\sqrt{AD}-\sqrt{BC_0}}
     {\sqrt{AD}+\sqrt{BC_0}}
=\tanh\widehat J_e=r_e.
\tag{FC6}
\]
The same bound holds under pins, on every edge of an unpinned component. The remaining fields are finite because the graph and original couplings are finite.

For a binary Markov chain, centered normalized conditional expectation across one edge is multiplication by the edge Pearson correlation. Applying this successively proves that endpoint Pearson correlations multiply along a path. Side branches only alter the fields. Hence, under any record of pins and any added fields,
\[
0\le
\operatorname{Corr}(q_i,q_j\mid O)
\le K_{ij}
\quad\text{for unpinned }i,j.
\tag{FC7}
\]
If a pinned vertex separates \(i\) and \(j\), the conditional covariance is zero, which also satisfies FC7. Spins in distinct original components are likewise independent under such conditioning.

Let \(C_O^{\mathrm{corr}}\) be the conditional Pearson matrix on unpinned vertices. Entrywise domination is not itself a Loewner inequality. The needed operator conclusion follows instead from nonnegativity: for every real vector \(z\),
\[
z^{\mathsf T}D_uC_O^{\mathrm{corr}}D_uz
\le |z|^{\mathsf T}D_uKD_u|z|
\le \|z\|_2^2.
\]
Thus
\[
D_uC_O^{\mathrm{corr}}D_u\preceq I.
\tag{FC8}
\]
Under fields without pins, the same argument applies to the raw conditional covariance matrix, because the conditional variances are at most one and FC7 gives
\[
0\le\operatorname{Cov}(q_i,q_j\mid O)\le K_{ij}.
\]

## 3. Actual observation contraction for every overlap observable

Let \(f=f(q)\) be square integrable. In the finite model it is bounded. The conclusions also apply to an original latent variable \(F\) by setting \(f=E[F\mid q]\), since the observation uses only \(q\).

### 3.1 Conditional Bessel inequality

Fix a pin record \(O=(J,q_J)\). For \(i\notin J\), let
\[
z_i=\frac{q_i-E[q_i\mid O]}
          {\sqrt{\operatorname{Var}(q_i\mid O)}}.
\]
The Gram matrix of \(u_i z_i\) in conditional \(L^2\) is
\(D_uC_O^{\mathrm{corr}}D_u\), whose operator norm is at most one by FC8. The adjoint of the map
\(a\mapsto\sum_i a_i u_i z_i\) is therefore a contraction. Applying it to \(f-E[f\mid O]\) gives
\[
\boxed{
\sum_{i\notin J}u_i^2
 \frac{\operatorname{Cov}(f,q_i\mid O)^2}
      {\operatorname{Var}(q_i\mid O)}
\le \operatorname{Var}(f\mid O).
}
\tag{FC9}
\]
This conditional Hilbert-space step keeps the actual source covariance and the actual binary denominator.

### 3.2 The same independent coordinate mask

Put
\[
V_f^{\mathrm E}(s)
=\operatorname{Var}(E[f\mid J,q_J]),
\qquad P(i\in J)=su_i^2.
\]
For a deterministic reveal set \(J\) not containing \(i\), binary regression and total variance give
\[
\operatorname{Var}(E[f\mid q_{J\cup\{i\}}])
-\operatorname{Var}(E[f\mid q_J])
=
E\!\left[
\frac{\operatorname{Cov}(f,q_i\mid q_J)^2}
     {\operatorname{Var}(q_i\mid q_J)}
\right].
\tag{FC10}
\]
Differentiate the finite Bernoulli-mask average in \(s\). Writing the expectation under the current random record gives the exact identity
\[
\frac{d}{ds}V_f^{\mathrm E}(s)
=
\sum_i\frac{u_i^2}{1-su_i^2}
 E\!\left[
 1_{\{i\notin J\}}
 \frac{\operatorname{Cov}(f,q_i\mid J,q_J)^2}
      {\operatorname{Var}(q_i\mid J,q_J)}
 \right],
\qquad 0\le s<1.
\tag{FC11}
\]
The mask is independent of the spins; an absence conveys no spin information. Since \(u_i^2\le1\), FC9 yields
\[
\frac{d}{ds}V_f^{\mathrm E}(s)
\le
\frac{\operatorname{Var}(f)-V_f^{\mathrm E}(s)}{1-s}.
\tag{FC12}
\]
If \(W(s)=\operatorname{Var}(f)-V_f^{\mathrm E}(s)\), then
\(W'(s)\ge-W(s)/(1-s)\), so \(W(s)/(1-s)\) is nondecreasing. Since \(V_f^{\mathrm E}(0)=0\),
\[
\boxed{
V_f^{\mathrm E}(su_i^2)
\le s\,\operatorname{Var}(f),
\qquad 0\le s\le1.
}
\tag{FC13}
\]
The endpoint follows by continuity of the finite mask average. This is an actual-law contraction for the prescribed mask, not a comparison to independently distributed overlap bits.

### 3.3 Direct Gaussian contraction at every time

The Gaussian posterior density of \(q\), relative to its original forest law, is proportional to
\[
\exp\!\left(\sum_i \sqrt t\,u_iY_i(t)q_i\right).
\]
Thus it has the same forest edges and arbitrary random fields. By FC7–FC8,
\[
D_u\operatorname{Cov}(q\mid Y(t))D_u\preceq I
\quad\text{for every output}.
\tag{FC14}
\]
This pathwise covariance conclusion is paid here by the forest calculation. It is not inferred from the prior allocation alone on a general graph.

Conditional Bessel, now for the unnormalized centered coordinates \(u_i(q_i-E_tq_i)\), gives
\[
\sum_i u_i^2\operatorname{Cov}_t(f,q_i)^2
\le \operatorname{Var}_t(f).
\tag{FC15}
\]
Use the actual Gaussian filtering identity GA13,
\[
\frac{d}{dt}\operatorname{Var}(E[f\mid Y(t)])
=
E\sum_i u_i^2\operatorname{Cov}_t(f,q_i)^2.
\]
For completeness, one can couple the channels by
\(dO_i(t)=u_iq_i\,dt+dW_i(t)\). The conditional-mean martingale has innovation differential
\(dE_t f=\sum_i u_i\operatorname{Cov}_t(f,q_i)\,dB_i(t)\).
Its quadratic variation proves the displayed derivative; the finite model justifies the expectation and differentiation. FC15 therefore implies
\[
\frac{d}{dt}V_f^{\mathrm G}(t)
\le \operatorname{Var}(f)-V_f^{\mathrm G}(t).
\]
Integration gives
\[
\boxed{
V_f^{\mathrm G}(t)
\le (1-e^{-t})\operatorname{Var}(f),
\qquad t\ge0.
}
\tag{FC16}
\]
The earlier erasure comparison ER6–ER7 also gives the weaker
\(V_f^{\mathrm G}(t)\le t\operatorname{Var}(f)\) for \(t\le1\).
FC16 is a direct improvement for this actual forest law. The Gaussian and reveal outputs have not been identified.

## 4. A source-pair potential and the reverse full-vertex comparison

This section requires that the allocation optimization has the entire original vertex set \(V\) available. The source is still the original \(w\ge0\).

### 4.1 Nonnegative potentials supported on the marked path

For two marks \(a,b\), define
\[
p_i^{ab}=G_{ia}G_{ib}.
\]
If \(a,b\) belong to different components, this vector vanishes. Otherwise let \(P=[a,b]\) and let \(\pi(i)\) be the first point of \(P\) reached from \(i\). Tree factorization gives
\[
p_i^{ab}=G_{ab}K_{i,\pi(i)}.
\tag{FC17}
\]
For \(i\in P\), this says \(p_i^{ab}=G_{ab}\).

The full tree covariance inverse has diagonal and edge entries
\[
(K^{-1})_{ii}
=1+\sum_{e\ni i}\frac{r_e^2}{1-r_e^2},
\qquad
(K^{-1})_{ij}=-\frac{r_e}{1-r_e^2}\quad(e=ij),
\tag{FC18}
\]
with all other off-diagonal entries zero. Multiplication by the path-product matrix verifies this formula; equivalently it is the precision matrix of independent unit-variance tree innovations with edge regression coefficients \(r_e\).

Let \(K_P\) be the restriction to the path. Define
\[
v_P^{ab}=G_{ab}K_P^{-1}{\bf1},
\qquad v_i^{ab}=0\quad(i\notin P).
\]
For \(i\) outside \(P\) and \(j\in P\),
\(K_{ij}=K_{i,\pi(i)}K_{\pi(i),j}\). It follows that
\[
(Kv^{ab})_i=G_{ab}K_{i,\pi(i)}=p_i^{ab}.
\]
Thus \(v^{ab}=K^{-1}p^{ab}\) exactly.

The entries of \(K_P^{-1}{\bf1}\) are explicit. On a nontrivial path, an endpoint incident to parameter \(r\) has weight \(1/(1+r)\). An interior vertex with adjacent parameters \(r_-,r_+\) has weight
\[
\frac{1-r_-r_+}{(1+r_-)(1+r_+)}.
\]
For a one-vertex path its weight is one. Therefore
\[
\boxed{
v^{ab}=K^{-1}p^{ab}\ge0,
\qquad \operatorname{supp}(v^{ab})\subseteq[a,b].
}
\tag{FC19}
\]
For \(a=b\), \(p^{aa}=K_{\cdot a}\) and \(v^{aa}=e_a\). All repeated-mark cases are included.

### 4.2 Coefficientwise comparison to the original fourth cumulant

Set
\[
D^{ab}_{cd}
=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d).
\]
For \(a,b,c,d\) in one component, let \(u=\pi(c)\), \(v=\pi(d)\) on \(P=[a,b]\). The original tree fourth-cumulant identity is
\[
\frac12D^{ab}_{cd}
=G_{ab}G_{cu}G_{dv}G_{uv}.
\tag{FC20}
\]
This is FT17, and its direct proof is short. If \(u=v\), the fourth moment cancels the \(ab,cd\) pairing because the conditional expectation of \(\sigma_c\sigma_d\) given the path is constant. The other two pairings each equal the right side. If the path order is \(a,u,v,b\), write
\(A=G_{cu}\), \(B=G_{dv}\), \(x=G_{au}\), \(y=G_{uv}\), \(z=G_{vb}\).
Then
\[
G_{ab}G_{cd}=ABxz\,y^2,\quad
E[\sigma_a\sigma_b\sigma_c\sigma_d]=ABxz,
\]
and the other two pair products sum to \(ABxz(1+y^2)\).
This gives FC20. Reversing \(u,v\) is symmetric. The formula includes zero-length legs and repeated marks. Cumulants vanish when the marks split into independent components.

For \(i\in P\), factorization and the path triangle inequality give
\[
p_i^{cd}
=G_{cu}G_{dv}G_{iu}G_{iv}
\ge G_{cu}G_{dv}G_{uv}K_{iu}.
\tag{FC21}
\]
Indeed \(G_{iv}\ge G_{iu}G_{uv}\), since the product on the right traverses any repeated path segments twice and all edge correlations lie in \([0,1]\). Contracting FC21 with the nonnegative path potential FC19 yields
\[
\begin{aligned}
(p^{ab})^{\mathsf T}K^{-1}p^{cd}
&=\sum_{i\in P}v_i^{ab}p_i^{cd}\\
&\ge
G_{cu}G_{dv}G_{uv}\sum_{i\in P}v_i^{ab}K_{iu}\\
&=G_{cu}G_{dv}G_{uv}p_u^{ab}\\
&=\frac12D^{ab}_{cd}.
\end{aligned}
\tag{FC22}
\]
If the marks are in different components, the right side is zero and the same inequality follows componentwise. In particular no sign reversal is hidden in the off-diagonal entries of \(K^{-1}\): the contraction uses the explicitly nonnegative potential \(v^{ab}\).

### 4.3 Contracting the original positive source and optimizing the allocation

Let \(z_i=g_i^2\). Since \(g_i=\sum_aw_aG_{ia}\),
\[
z=\sum_{a,b}w_aw_b p^{ab}.
\]
Nonnegativity of all \(w_aw_b\) and FC19 imply
\[
K^{-1}z=\sum_{a,b}w_aw_bv^{ab}\ge0.
\]
Contracting FC22 with the four original source coefficients gives
\[
z^{\mathsf T}K^{-1}z
\ge
-\frac12\kappa_4(X)
=C^2\delta_X.
\tag{FC23}
\]

The exact diagonal optimizer is the SG3–SG10 positive-cone optimizer. Here its sign condition is paid by FC19. A direct verification makes the allocation explicit. Put
\[
v=K^{-1}h\ge0,\qquad
u_{*,i}^2=
\begin{cases}
v_i/h_i,&v_i>0,\\
0,&v_i=0.
\end{cases}
\tag{FC24}
\]
For active \(i\), \(h_i=(Kv)_i\ge v_i>0\), so \(u_{*,i}^2\le1\). The matrix \(D_{u_*}KD_{u_*}\) has, on its active support, the positive eigenvector
\(\sqrt{h_iv_i}\) with eigenvalue one. The weighted Schur argument therefore bounds its operator norm by one. Explicitly, apply
\(2z_iz_j\le(p_j/p_i)z_i^2+(p_i/p_j)z_j^2\)
with \(p_i=\sqrt{h_iv_i}\) after replacing \(z\) by \(|z|\); inactive rows vanish.

Conversely, for any feasible \(u\),
\(K^{1/2}D_u^2K^{1/2}\preceq I\), because it has the same nonzero spectrum as \(D_uKD_u\). Thus \(D_u^2\preceq K^{-1}\), giving
\(A(u)\le h^{\mathsf T}K^{-1}h\). The allocation FC24 attains this value. Consequently
\[
\boxed{
A_*:=\max_{D_uKD_u\preceq I} A(u)
=h^{\mathsf T}K^{-1}h,
\qquad
\delta_X\le A_*\le1.
}
\tag{FC25}
\]
The upper bound one follows from the original projection:
\(E[(XX'/C-v^{\mathsf T}q)^2]=1-h^{\mathsf T}K^{-1}h\)
at \(v=K^{-1}h\).

The tree positivity \(K^{-1}h\ge0\) was already proved in CM22–CM25 by a branch-source expansion. The new ingredient here is the coefficientwise comparison FC22 and its reverse deficit consequence FC23–FC25. It uses all vertices in the inverse and all vertices on every marked path.

## 5. Positive actual response from the optimal full-vertex allocation

Assume now \(J_e\le J_*<\infty\), and put \(L=e^{2J_*}\). The previously proved forest full-response theorem FT21–FT22 states
\[
Er^2\le L\delta_X,
\qquad
\operatorname{Var}(m)\le(L-1)\delta_X.
\tag{FC26}
\]
Its complete proof uses the exact source-pair Gram kernel on the marked path, with doubled-coupling path covariance, and the path precision comparison
\(G_P^{(2J)}\preceq e^{2J_*}G_P^{(J)}\).
No global degree or covariance-operator bound enters that result. The full needed proof, including repeated marks and arbitrary positive sources, was read before use here.

Combining FC13, FC16, FC25 and FC26 gives, for the allocation FC24,
\[
\boxed{
\begin{aligned}
V_m^{\mathrm E}(su_{*,i}^2)
&\le (L-1)sA_*,
&&0\le s\le1,\\
V_m^{\mathrm G}(t)
&\le (L-1)(1-e^{-t})A_*,
&&t\ge0.
\end{aligned}}
\tag{FC27}
\]
In fact the intermediate bounds retain \(\delta_X\) in place of \(A_*\). The source normalization in each line is exactly \(C\).

For the Gaussian odd response, the actual output covariance and source cross-covariance are
\[
\operatorname{Cov}(Y)=I+tD_uKD_u,\qquad
E[(XX'/C)Y_i]=\sqrt t\,u_ih_i.
\]
Linear projection therefore gives the inherited GA19 bound
\[
Er_{Y(t)}^2
\ge t(D_uh)^{\mathsf T}(I+tD_uKD_u)^{-1}(D_uh)
\ge\frac{t}{1+t}A(u).
\tag{FC28}
\]
For \(u=u_*\), the linear-projection expression equals \(tA_* /(1+t)\), because the optimizing vector is an eigenvector of \(D_{u_*}KD_{u_*}\) with eigenvalue one. Only the linear projection is identified; the full conditional odd response may be larger.

The same lower bound for the independent mask has a direct actual-law proof. For \(p_i=su_i^2>0\), set
\[
Z_i=1_{\{i\in J\}}q_i/\sqrt{p_i}.
\]
The zero coordinates can be omitted. These are functions of the record and satisfy
\[
\operatorname{Cov}(Z)
=I-D_p+D_{\sqrt p}KD_{\sqrt p}
\preceq(1+s)I,\qquad
E[(XX'/C)Z_i]=\sqrt{p_i}h_i.
\]
Linear projection, or Cauchy–Schwarz with their source-aligned linear combination, gives
\[
Er_{O_s^{\mathrm E}}^2
\ge\frac{s}{1+s}A(u).
\tag{FC29}
\]
The indicators remain independent, while the revealed \(q_i\)'s retain their actual correlated law.

Subtract the actual even bounds FC27 from these actual odd bounds. For the same optimized allocation,
\[
\boxed{
\begin{aligned}
\Delta_t^{\mathrm G}
&\ge
\left[\frac{t}{1+t}-(L-1)(1-e^{-t})\right]A_*,
&&t\ge0,\\
\Delta_s^{\mathrm E}
&\ge
s\left[\frac1{1+s}-(L-1)\right]A_*,
&&0\le s\le1.
\end{aligned}}
\tag{FC30}
\]
These are two separately proved bounds for two actual experiments. No Gaussian/reveal equality or time identification is used.

If \(L<2\), equivalently \(\theta_*=\tanh J_*<1/3\), define
\[
t_0=\frac{2-L}{L}
=\frac{1-3\theta_*}{1+\theta_*}.
\]
For \(0<t\le t_0\),
\[
\frac1{1+t}-(L-1)
\ge \frac L2-(L-1)=\frac{2-L}{2}.
\]
Since \(1-e^{-t}\le t\), FC30 yields
\[
\boxed{
\Delta_t^{\mathrm G}\ge\frac{2-L}{2}\,tA_*,
\quad 0<t\le t_0;
\qquad
\Delta_s^{\mathrm E}\ge\frac{2-L}{2}\,sA_*,
\quad 0<s\le t_0.
}
\tag{FC31}
\]
The constants are independent of the vertex count, source support, depth, degree, and collective spin covariance. The stated coupling cap and full-vertex optimization remain hypotheses.

These bounds do not use a uniform second-order remainder. Each fixed finite even experiment still has zero first derivative at time zero, but FC27 bounds its whole response by a small enough first-order coefficient. The original quadratic even-response target remains distinct.

## 6. A fixed-degree arbitrary-depth class with positive signal

Choose a fixed \(0<\theta<1/3\) and a fixed integer \(b\) with \(b\theta^2>1\). Let \(\mathcal T_R\) be the rooted \(b\)-ary tree of depth \(R\), with every edge coupling \(J=\operatorname{arctanh}\theta\). All vertices are available to the allocation, and the original source is
\[
X_R=\sum_{x:\,|x|=R}\sigma_x.
\]
The maximum degree is \(b+1\), independent of \(R\), while the depth and number of observations are unbounded.

Let
\[
M_R=E[X_R\sigma_{\mathrm{root}}]=(b\theta)^R,\qquad
C_R=EX_R^2,\qquad a=(b\theta^2)^{-1}<1.
\]
Independence of the relative configurations in the \(b\) branches gives
\[
C_R=bC_{R-1}+b(b-1)\theta^2M_{R-1}^2.
\]
Consequently
\[
\frac{C_R}{M_R^2}
=a^R+\frac{b-1}{b}\frac{1-a^R}{1-a}
\le \frac{(b-1)\theta^2}{b\theta^2-1}.
\tag{FC32}
\]
A unit allocation at the root is admissible. Therefore
\[
A_{*,R}\ge h_{\mathrm{root},R}^2
\ge
\left[
\frac{b\theta^2-1}{(b-1)\theta^2}
\right]^2>0.
\tag{FC33}
\]
The leaf all-ones Rayleigh quotient is
\[
\|G_{\mathcal T_R}\|_{\mathrm{op}}
\ge \frac{C_R}{b^R}
=(b\theta^2)^R\,\frac{C_R}{M_R^2}
\longrightarrow\infty.
\tag{FC34}
\]
Thus FC31 supplies a fixed positive physical margin for an arbitrary-depth bounded-degree family with a growing collective spin covariance.

This family does have a nonvanishing root source factor \(h_{\mathrm{root},R}\). It is not offered as a class in which all individual source factors vanish. Its role is to certify that the new arbitrary-depth theorem permits an unbounded collective spin eigenvalue, without fixing a finite core or a maximum number of observations per articulation branch.

## 7. Why observing all source sites is insufficient

The full-vertex scope of FC25 cannot be weakened merely by requiring the source support to be observed.

Take a star with \(n\) leaves, common edge correlation
\(\theta_n=n^{-a}\), where \(1/4<a<1/2\), source
\[
X_n=\sum_{i=1}^n\sigma_i,
\]
and only the leaves available for observation. The hub is hidden. The couplings are eventually below every fixed positive cap, including a cap with \(\tanh J_*<1/3\).

The exact original variance and half-negative fourth cumulant are
\[
C_n=n+n(n-1)\theta_n^2,
\]
\[
F_n:=-\frac12\kappa_4(X_n)
=(n\theta_n)^4+n(1-\theta_n^4)
+4n(n-1)\theta_n^2(1-\theta_n^2).
\tag{FC35}
\]
To verify the second identity, write
\(\sigma_i=\sigma_0\varepsilon_i\) with independent signs of mean \(\theta_n\). Then \(X_n^2=(\sum_i\varepsilon_i)^2\). For
\(\mu=n\theta_n\) and \(v=n(1-\theta_n^2)\), the centered sum has third moment
\(-2n\theta_n(1-\theta_n^2)\) and fourth cumulant
\(-2n(1-\theta_n^2)(1-3\theta_n^2)\).
Expanding its fourth raw moment and subtracting from \(3(\mu^2+v)^2\) gives FC35.

On the observed leaves,
\[
K=(1-\theta_n^4)I+\theta_n^4{\bf1}{\bf1}^{\mathsf T},
\qquad
h_i=\frac{1+(n-1)\theta_n^2}{n}.
\]
The positive constant eigenvector gives the exact diagonal optimum
\[
A_{\mathrm{leaves},n}
=
\frac{[1+(n-1)\theta_n^2]^2}
     {n[1+(n-1)\theta_n^4]}.
\tag{FC36}
\]
Here \(n\theta_n^2\to\infty\) while \(n\theta_n^4\to0\). Hence
\[
\delta_{X_n}=\frac{F_n}{C_n^2}\longrightarrow1,
\qquad
A_{\mathrm{leaves},n}\sim n\theta_n^4\longrightarrow0.
\tag{FC37}
\]
Thus there is no uniform comparison \(\delta_X\le cA_I\) for arbitrary observed subsets \(I\), even when \(I\) contains every source vertex and all couplings obey a fixed weak cap.

If the hub is made available, its normalized source factor is
\[
h_0=\frac{n^2\theta_n^2}{C_n}\longrightarrow1.
\]
The full-vertex optimum then has \(A_*\ge h_0^2\to1\), consistent with FC25. The obstruction is the restricted observation set, not a change of source or a normalization failure.

## 8. A precise rooted source-insertion obstruction

The preceding contraction route avoids an insertion estimate that in fact fails on a path. This section records the exact failure and its scope.

Consider the original free path \(0,1,\ldots,R\), with constant edge correlation \(0<\theta<1\), and put \(r=\theta^2\). Use the positive source
\[
X=\sigma_R,\qquad C=1,
\]
and make \(I=\{1,\ldots,R\}\) available; the root \(0\) is unobserved. On \(I\),
\[
K_{ij}=r^{|i-j|}.
\]
The constant allocation
\[
u_i^2=\frac{1-r}{1+r}
\]
is admissible, since every finite row sum of \(K\) is at most \((1+r)/(1-r)\). For a fixed \(s\in(0,1]\), the prescribed mask has a constant probability
\[
p=s\frac{1-r}{1+r}>0.
\tag{IN1}
\]

For the actual record \(O=(J,q_J)\), define
\[
A_J=E[\sigma_0\sigma_R\mid O],\qquad
B_J=E[\sigma_R\tau_0\mid O],\qquad
R_J=E[q_0\mid O].
\tag{IN2}
\]
If \(J=\{j_1<\cdots<j_N\}\ne\varnothing\), put \(d_k=j_{k+1}-j_k\). Marginalizing the unobserved original path spins gives exact effective original couplings with correlations \(\theta^{d_k}\). Given the observed overlaps, each interval contributes
\[
E[\sigma_{j_k}\sigma_{j_{k+1}}
   \mid q_{j_k},q_{j_{k+1}}]
=
\frac{2\theta^{d_k}}{1+r^{d_k}}\,
 1_{\{q_{j_k}=q_{j_{k+1}}\}}.
\]
The two outer path segments give their ordinary factors. Thus
\[
A_J
=\theta^R
 \prod_{k=1}^{N-1}\frac{2}{1+r^{d_k}}\,
 1_{\{q_{j_1}=\cdots=q_{j_N}\}},
\]
\[
B_J=q_{j_1}A_J,\qquad
R_J=r^{j_1}q_{j_1}.
\tag{IN3}
\]
For the mixed-source identity, condition first on the replica spins at \(j_1\): the unobserved root segment supplies \(\theta^{j_1}\tau_{j_1}\), while
\(\tau_{j_1}=q_{j_1}\sigma_{j_1}\); this gives \(B_J=q_{j_1}A_J\). If \(J=\varnothing\), then \(A_J=\theta^R\) and \(B_J=R_J=0\).

Under the actual overlap marginal, the probability that the revealed path spins all agree is
\(\prod_k(1+r^{d_k})/2\). Consequently
\[
E[B_J^2\mid J]
=r^R\prod_{k=1}^{N-1}\frac{2}{1+r^{d_k}}
\quad (N\ge1).
\tag{IN4}
\]
Set \(\alpha=2/(1+r)>1\). Every factor in IN4 is at least \(\alpha\), while \(N\) has the original binomial law \(\operatorname{Bin}(R,p)\). Therefore
\[
EB_J^2\ge
\frac{r^R}{\alpha}
\left[(1+p(\alpha-1))^R-(1-p)^R\right].
\tag{IN5}
\]

The proposed rooted source profile has
\[
g_i=\theta^{R-i},\quad h_i=r^{R-i},\quad
\sum_{i=1}^R pK_{0i}h_i=pRr^R.
\tag{IN6}
\]
Dividing IN5 by IN6 shows exponential divergence at every fixed \(p>0\). There is no constant independent of path length in
\[
E\!\left[E(X\tau_0\mid O)^2\right]
\le \text{constant}\cdot\sum_i pK_{0i}h_i.
\]
This is an original positive-source, bounded-coupling path calculation with the prescribed mask.

The normalized, centered binary insertion does not repair this profile. Put \(Y=\sigma_0\sigma_R\) and define
\[
\mathcal H_J
=\frac{\operatorname{Cov}(Y,q_0\mid O)}{1-R_J^2}
=\frac{B_J-R_JA_J}{1-R_J^2}.
\]
For \(J\ne\varnothing\), IN3 gives
\[
\mathcal H_J=\frac{B_J}{1+r^{j_1}},
\qquad
E\mathcal H_J^2\ge\frac{EB_J^2}{(1+r)^2}.
\tag{IN7}
\]
The denominator is the actual conditional binary variance, bounded below by \(1-r^2\). Thus the failure does not arise by dropping a normalization factor or by approaching deterministic root prediction.

Indeed the root information itself is controlled:
\[
ER_J^2
=
pr^2\,\frac{1-[(1-p)r^2]^R}{1-(1-p)r^2}
\le s,
\tag{IN8}
\]
in agreement with TI4. The last inequality also follows directly from the admissible root-information budget; explicitly the displayed expression is at most \(pr^2/(1-r^2)=s\,r^2/(1+r)^2\).

Here \(X^2=1\), so the actual even response vanishes identically. IN5–IN7 therefore refute only the proposed insertion-profile estimate. They do not refute a physical lower bound, a quadratic even-response theorem, or the arbitrary-depth theorem of Section 5.

### A true, coarser source-variance replacement

The same contraction proof gives a useful replacement with the full centered-source variance, although it does not retain the failed fine profile. For any forest root \(v\), let
\[
Y=\sigma_vX,\quad g=EY,\quad
Z_e=E[Y-g\mid O],\quad
Z_o=E[(Y-g)q_v\mid O].
\]
The two original latent variables have mean zero and variance \(C-g^2\). For the odd one, its mean is zero by replica flip symmetry, and multiplication by \(q_v\) preserves its square. Conditional projection onto full \(q\), followed by FC13, therefore yields
\[
EZ_e^2\le s(C-g^2),\qquad
EZ_o^2\le s(C-g^2).
\tag{IN9}
\]
If the actual root posterior obeys \(|E[q_v\mid O]|\le r_*<1\), then the centered binary insertion
\[
\mathcal H
=\frac{Z_o-E[q_v\mid O]Z_e}
       {1-E[q_v\mid O]^2}
\]
satisfies, by the \(L^2\) triangle inequality,
\[
E\mathcal H^2
\le
\frac{s(C-g^2)}{(1-r_*)^2}.
\tag{IN10}
\]
This is a paid uniform source-dependent bound. It costs the whole variance \(C-g^2\), and it is not substituted for the much smaller one-visit profile IN6. The physical theorem instead uses the original full even variance together with FC25–FC26.

## 9. Provenance and exact boundary

The starting manuscript [retained-response-20.md](retained-response-20.md) proves HC finite-core response control and TI arbitrary-forest root information. The present conditional-correlation/Bessel argument extends that root-information input to every overlap observable, while IN1–IN10 specify what it does and does not pay for source insertions.

The source normalization, full physical identity, Gaussian filtering derivative, and Gaussian odd projection are the inherited GA1–GA3, GA7–GA9, GA13 and GA19 from the frozen [gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md). The complete manuscript was read in earlier batches, and the exact derivative and projection arguments used here were read again as needed for this new consequence. The actual Gaussian/reveal comparison is ER6–ER7 and ER27 in [retained-response-13.md](retained-response-13.md); only its upper comparison is mentioned here, and the stronger Gaussian conclusion FC16 has its direct proof.

The full-response forest theorem is FT17–FT22 of [overlap-source-16.md](overlap-source-16.md). Its complete proof was read in this batch. The exact positive-cone optimization is SG1–SG13 of [overlap-signal-13.md](overlap-signal-13.md), and the existing tree positivity and inverse formulas are CM22–CM27 of [overlap-signal-14.md](overlap-signal-14.md); their complete needed arguments were read. The full-vertex reverse comparison FC22–FC25 was proposed by the root contributor and developed jointly with the present conditional-response argument. The explicit missing-hub boundary FC35–FC37 was supplied by the root contributor and its full original-source calculation is given above. These are overlapping research contributions, not independent audits.

The new paid chain is:
\[
\text{forest conditional correlations}
\ \Longrightarrow\
\text{actual response contraction},
\]
\[
\text{nonnegative marked-path potentials}
\ \Longrightarrow\
\delta_X\le A_*,
\]
\[
\text{contraction + FT + optimal allocation}
\ \Longrightarrow\
\text{fixed positive weak-observation physical margin}.
\]
The theorem requires a free forest, a fixed edge cap with \(\tanh J_*<1/3\), the original nonnegative source, and availability of the full vertex set for the stated optimization. It imposes no depth, cardinality, degree, or collective-covariance bound. Its even estimate is first order with a paid coefficient; no uniform second-order remainder is claimed.

There is no extension here to arbitrary cyclic graphs or to the fixed critical cubic model. In particular, the arbitrary-field conditional-correlation domination, the full-vertex path potential, and the FT full-response comparison each use the forest geometry. No compact critical source-scale signal floor, full-sequence field limit, fixed pure-power normalization, or conformal covariance follows from this manuscript.

