# Exterior coupling decreases the single-site conditional variance

Status: a sign theorem in the actual Ising law, valid for arbitrary
vertex degree and arbitrary exterior ferromagnetic geometry. It signs
the previously unsigned local thermal response and gives a one-sided
finite-tilt innovation estimate with error \(O(r^{-1})\) on the critical
SQ windows. This contribution remains of contact order and does not
provide the positive bulk floor in (BT27).

## 1. The local sign theorem

Consider a finite zero-field Ising model with dimensionless couplings
\(J_{ij}\ge0\) and free boundary. Fix a vertex \(x\), and keep every
coupling incident to \(x\) fixed. Write
\[
T_x=\tanh\!\left(\sum_zJ_{xz}\sigma_z\right),\qquad
A_x=1-T_x^2
=\operatorname{Var}(\sigma_x\mid\sigma_{V\setminus\{x\}}).
\tag{TV1}
\]

**Single-site theorem.** The expectation \(\langle A_x\rangle\) is
nonincreasing when any coupling whose endpoints both differ from
\(x\) is increased. Adding a previously absent exterior edge is allowed.
Equivalently, at any such ferromagnetic coupling array,
\[
\boxed{\qquad
\operatorname{Cov}(A_x,\sigma_a\sigma_b)\le0,
\qquad a,b\ne x.
\qquad}
\tag{TV2}
\]
Repeated endpoints give zero. No degree-two or equal-degree-three
restriction is present; in particular the theorem covers the full
six-neighbor star in the intended three-dimensional model.

### Exterior bond expansion

For each edge let \(p_e=1-e^{-2J_e}\). The elementary identity
\[
e^{J_e\sigma_i\sigma_j}
=e^{J_e}\bigl[(1-p_e)+p_e\mathbf1_{\{\sigma_i=\sigma_j\}}\bigr]
\tag{TV3}
\]
defines the usual Edwards--Sokal expansion. Expand only the edges
with both endpoints in \(V\setminus\{x\}\), and denote their open-bond
configuration by \(\omega\). Given the exterior spins, these bonds are
sampled independently of \(\sigma_x\). Therefore
\[
\operatorname{Var}(\sigma_x\mid\sigma_{V\setminus\{x\}},\omega)
=A_x.
\tag{TV4}
\]

Let \(C\) range over the connected components of the exterior open
bonds, including isolated vertices, and put
\[
a_C=\sum_{z\in C}J_{xz}\ge0.
\]
All exterior spins in \(C\) have one common sign \(\varepsilon_C\).
Conditional on \(\omega\), the remaining spin weight is proportional to
\[
\exp\!\left(\sigma_x\sum_Ca_C\varepsilon_C\right).
\]
Summing the cluster signs gives \(\prod_C2\cosh a_C\), independent of
\(\sigma_x\). Thus \(\sigma_x\) is uniform and independent of
\(\omega\), and conditional on \(\sigma_x=b\) the cluster signs are
independent, with
\[
\mathbb P(\varepsilon_C=e\mid\sigma_x=b,\omega)
=\frac{e^{be a_C}}{2\cosh a_C},\qquad b,e\in\{-1,1\}.
\tag{TV5}
\]
This is a binary symmetric observation channel of reliability
\(\tanh a_C\). Components with \(a_C=0\) convey no information.

Let \(f(\omega)\) be the mean squared error of estimating this uniform
binary spin from all observations in (TV5), using conditional
expectation. Equation (TV4) gives the exact identity
\[
\langle A_x\rangle=\mathbb E_\omega f(\omega).
\tag{TV6}
\]
No exterior bonds have been added to the conditioning information of
the original observable without accounting for them: their conditional
independence in (TV4) is what permits (TV6).

### A cluster merge improves this binary observation experiment

Suppose an added open exterior bond merges two components whose
strengths are \(a,b\ge0\). The two old observations
\(o=(e_1,e_2)\) are replaced by a single observation of strength
\(a+b\). Set
\[
t=\tanh(a+b),\qquad
p(o)=\frac{\cosh(ae_1+be_2)}{4\cosh a\cosh b},\qquad
r_o=\tanh(ae_1+be_2).
\]
The old output has marginal probability \(p(o)\), and its posterior
mean for the uniform hidden spin is \(r_o\). In particular
\(|r_o|\le t\) and \(\sum_op(o)r_o=0\). When \(t>0\), define the
explicit garbling kernel
\[
\boxed{\qquad
K(o\mid z)=p(o)\left(1+\frac{z r_o}{t}\right),
\qquad z\in\{-1,1\}.
\qquad}
\tag{TV7}
\]
Its entries are nonnegative and each row sums to one. The new
observation satisfies
\(\mathbb P(z\mid\sigma_x=b_0)=(1+b_0zt)/2\), and direct summation
shows
\[
\sum_z\frac{1+b_0zt}{2}K(o\mid z)
=p(o)(1+b_0r_o),
\]
which is exactly the old two-observation law conditional on
\(\sigma_x=b_0\). If \(t=0\), both strengths vanish and one simply
generates the old independent fair outputs without using \(z\).

Retain every other observation, which is independent of this pair
conditional on the hidden spin. The old full experiment is then a
garbling of the new one, by a kernel independent of the hidden spin.
For completeness, if \(Y\) denotes the retained observations,
\[
\begin{aligned}
&\mathbb E\operatorname{Var}(\sigma_x\mid o,Y)
-\mathbb E\operatorname{Var}(\sigma_x\mid z,Y)\\
&\qquad=
\mathbb E\left[
\left(\mathbb E(\sigma_x\mid z,Y)-\mathbb E(\sigma_x\mid o,Y)\right)^2
\right]\ge0.
\end{aligned}
\tag{TV8}
\]
The equality follows by conditioning the first posterior mean on
\((o,Y)\). Thus \(f(\omega)\) is nonincreasing under every exterior
cluster merge, and therefore under open-bond inclusion.

### The exterior partition increases under exterior coupling

Expanding all edges in (TV3) and summing spins gives the free
random-cluster law
\[
\phi(\omega_{\rm full})\propto
2^{k(\omega_{\rm full})}
\prod_e p_e^{\omega_e}(1-p_e)^{1-\omega_e}.
\tag{TV9}
\]
The law of the exterior bonds used above is exactly its marginal:
summing the root-incident bond variables reverses (TV3) on those
edges and gives the partial expansion already used in (TV4)--(TV6).

Here the needed monotonicity can be checked directly. In (TV9), an
edge's conditional open probability, given all other bonds, is
\[
p_e\quad\hbox{if its endpoints are already connected},\qquad
\frac{p_e}{2-p_e}\quad\hbox{otherwise}.
\tag{TV10}
\]
Both quantities increase with \(p_e\), and the connected case has the
larger value. Connectedness itself is increasing in the other open
bonds. Couple two finite edge heat-bath chains by the same edge updates
and uniform random numbers, starting from the all-closed state.
Increasing the specified edge parameters preserves bond inclusion at
every update. Passing to their stationary laws gives stochastic
domination. Parameters equal to zero cause no problem: the corresponding
edge is fixed closed in the lower chain. This also proves monotonicity
when a previously absent edge is added.

Keeping the incident parameters at \(x\) fixed, an exterior coupling
increase consequently makes the exterior bond marginal stochastically
larger. The decreasing function in (TV8) and (TV6) then prove the stated
monotonicity of \(\langle A_x\rangle\). Differentiating in an exterior
dimensionless coupling proves (TV2). This argument derives the FK and
observation comparisons it needs; no unproved ordering of nonlinear
conditional observables is used.

## 2. Positive remote quadratic tilts

For \(M=\sum_aw_a\sigma_a\) with \(w_a\ge0\) and \(w_x=0\), set
\[
\langle\cdot\rangle_s
=\frac{\langle\cdot\,e^{sM^2/2}\rangle_0}
{\langle e^{sM^2/2}\rangle_0}.
\]
Apart from a constant, this adds the exterior couplings
\(s w_aw_b\ge0\) for each distinct pair \(a,b\). Thus the theorem applies
to the entire perturbation, including its newly created edges, and
\[
\boxed{\qquad
\frac{d}{ds}\langle A_x\rangle_s
=\frac12\operatorname{Cov}_s(A_x,M^2)\le0,
\qquad s\ge0.
\qquad}
\tag{TV11}
\]
The function \(A_x\) is unchanged: none of the perturbed couplings is
incident to \(x\). At each fixed finite-source scale, the identities and
inequalities pass through free finite-volume limits. The infinite-volume
application here is the zero-field free state at or below \(\beta_c\);
no ordered-state mixture is used as an additional physical input.

In particular, for the notation of
[common-green-response, (C4), (C13)](common-green-response.md),
\[
t_x:=\operatorname{Cov}_0(A_x,M^2)\le0,
\qquad d(\mu)\le0.
\tag{TV12}
\]
The earlier magnitude estimate remains valid. The new assertion is the
sign, so (C14) now also has the exact one-sided consequence
\[
N_0\ge-\tfrac12\operatorname{Cov}_0(B_GU,M^2).
\tag{TV13}
\]

## 3. A finite frozen innovation comparison

Use the actual native construction on a critical SQ cell and its buffer,
with all coefficients fixed at the unperturbed state:
\[
F_x=\langle\sigma_xM\rangle_0,\quad
\nu=G_\Omega^{\mathsf T}\mu,\quad
U=\sum_x\frac{\mu_x}{F_x}\sigma_x,
\]
\[
\xi_x=\sigma_x-T_x,\qquad
\Xi_G=\sum_{x\in\Omega}\frac{\nu_x}{F_x}\xi_x,
\qquad U-U_{\rm out}=B_G+\Xi_G.
\tag{TV14}
\]
The last equality is the exact observable identity (C11). The remote
support is separated from the near stars, so the tilt changes none of
the near \(T_x,\xi_x,A_x\). Conditional spin integration at every
perturbed law gives
\[
\langle\xi_x\sigma_y\rangle_s
=\mathbf1_{\{x=y\}}\langle A_x\rangle_s.
\]
Consequently
\[
\langle\Xi_GU\rangle_s
=\sum_{x\in\Omega}\frac{\nu_x\mu_x}{F_x^2}\langle A_x\rangle_s.
\tag{TV15}
\]
This includes the repeated-site term explicitly; coefficients with
\(x\notin\operatorname{supp}\mu\) vanish.

Let \(v=\langle M^2\rangle_0\), \(0<\lambda<1\), and \(s=\lambda/v\).
The finite native response in (Q13) therefore decomposes exactly as
\[
\mathcal T_\lambda
=-\frac{\langle B_GU\rangle_s-\langle B_GU\rangle_0}{s}
+I_\lambda,
\]
\[
I_\lambda
=\frac1s\sum_x\frac{\nu_x\mu_x}{F_x^2}
\bigl[\langle A_x\rangle_0-\langle A_x\rangle_s\bigr]\ge0.
\tag{TV16}
\]
The final sign uses (TV11) and the nonnegative occupation and starting
weights.

The same local constant as in (C4) applies under every intermediate
tilt. Its proof uses a fixed finite Walsh expansion of \(A_x\), the
recursive Gaussian correlation inequality, and nearest-neighbor GKS
comparison. The local star couplings remain equal to \(\beta\), while
all newly added remote couplings are ferromagnetic. Therefore
\[
|\operatorname{Cov}_u(A_x,M^2)|
\le C_\beta F_u(x)^2,
\qquad F_u(x)=\langle\sigma_xM\rangle_u.
\tag{TV17}
\]
This is precisely the proof already supplied in (C1)--(C4), with the
same local coefficients; the fixed star remains disjoint from \(M\).
The positive-source comparison (Q4) in
[quadratic-tilt-response](quadratic-tilt-response.md) gives
\(F_u(x)\le F_x/(1-uv)\) for \(0\le u\le s\). Integrate (TV11) and
(TV17) to obtain
\[
\begin{aligned}
0\le\langle A_x\rangle_0-\langle A_x\rangle_s
&\le\frac{C_\beta F_x^2}{2}
\int_0^s\frac{du}{(1-uv)^2}\\
&=\frac{C_\beta F_x^2}{2}\frac{s}{1-\lambda}.
\end{aligned}
\tag{TV18}
\]
The factor \(1/2\) is the derivative of the quadratic tilt; the last
integral is exactly \(s/(1-sv)\).

Substitute (TV18) into (TV16). The base-state gain factors cancel, and
the already proved common-Green estimate (C16) pays the remaining sum:
\[
\boxed{\qquad
0\le I_\lambda
\le\frac{C_\beta}{2(1-\lambda)}\sum_x\mu_x\nu_x
\le\frac{C}{(1-\lambda)r}.
\qquad}
\tag{TV19}
\]
Equivalently, the exact finite compensated potential is a one-sided
approximation to the original native response:
\[
\boxed{
\begin{aligned}
-\frac{\langle B_GU\rangle_s-\langle B_GU\rangle_0}{s}
\;&\le\mathcal T_\lambda\\
&\le
-\frac{\langle B_GU\rangle_s-\langle B_GU\rangle_0}{s}
+\frac{C}{(1-\lambda)r}.
\end{aligned}}
\tag{TV20}
\]
Every \(\nu,\mu,F_x\) in these formulas is unperturbed. The estimate
survives the prescribed uniform average over parent cells. It uses no
Taylor approximation in \(\lambda\) and introduces no additive
\(O(\lambda)\) threshold.

## 4. The independent-set extension and the interacting-block limit

If a block \(\Omega\) is an independent set of the original graph,
its spins are conditionally independent given the exterior. For any
linear source \(U=\sum_{x\in\Omega}a_x\sigma_x\), including signed
coefficients,
\[
\operatorname{Var}(U\mid\sigma_{\Omega^c})
=\sum_{x\in\Omega}a_x^2 A_x.
\tag{TV21}
\]
Every exterior coupling increase is exterior to every one of these
sites. The theorem therefore makes the expectation of (TV21)
nonincreasing. The conditional covariance matrix is diagonal, so there
is no cross term hidden in this extension.

For an interacting thick block this argument does not apply. Expanding
only its exterior bonds gives cluster fields
\[
H_C(\sigma_\Omega)
=\sum_{x\in\Omega,z\in C}J_{xz}\sigma_x.
\]
After summing the cluster signs, the hidden-spin prior is proportional
to
\(e^{H_\Omega(\sigma)}\prod_C2\cosh H_C(\sigma)\).
Merging two exterior clusters changes this prior by the factor
\[
\frac{\cosh(H_C+H_D)}{2\cosh H_C\cosh H_D}
=\frac12\bigl[1+\tanh H_C\tanh H_D\bigr].
\tag{TV22}
\]
For a single hidden spin this factor is independent of that spin,
which is the binary-prior fact used in (TV5)--(TV8). For an interacting
hidden vector it generally is not constant. The observation experiment
also changes in ways that can lose information about different hidden
spin directions. The same-prior binary garbling in (TV7) cannot be
reused without a new argument. Nor does the proof apply to nonlinear
observables created by iterating conditional means; the source in
(TV21) is linear and its conditional covariance is diagonal.

The companion [conditional-variance block calculation](conditional-variance-loss.md) treats the
additional two-port case separately. Nothing in (TV1)--(TV22) asserts
the required sign for a general interacting thick block with many
exterior clusters.

## 5. Relation to the critical target

The new sign is valid independently of criticality. Exact \(\beta_c\)
enters (TV19) through the inherited common SQ window: it gives
\(F_xF_z\asymp h_R^2\) throughout the buffer and hence
\(\sum\mu_x\nu_x\le C/r\), uniformly on arbitrarily large records.
With \(r=\rho R\), fixed \(\rho>0\) and fixed \(\lambda<1\), the
nonnegative innovation contribution tends to zero. It cannot be the
uniform positive floor required by (BT27).

The stronger contact calculation in
[contact-coercivity-test](contact-coercivity-test.md) already shows that
even the full diagonal-hit term, weighted by the actual outer variance
and summed over every dyadic near layer at the same remote readout,
has total physical size \(O(R^{-1})\). The present sign theorem does
not change that budget. At fixed \(\beta<\beta_c\) the local sign still
holds, while the separated-source physical weight is exponentially
suppressed for \(R\gg\xi_\beta\); no uniformly elliptic macroscopic
subcritical Green comparison is assumed.

Thus (TV20) pays a concrete term of the original finite response, with
its sign and exact scale factor. A positive bulk lower bound for the
remaining compensated response is still required. No numerical critical
coupling, critical exponent, CFT, changed far readout, or new physical
normalization has entered the proof.
