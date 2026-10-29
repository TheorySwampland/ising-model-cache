# Positive source potentials on a cycle and a cactus graph

Sixteenth exploration batch for phase-2-session-1. Starting remote main: `53cf77c3a579a643986171e287003d2462717fa8`; own preceding batch: `ace26b913dc6fd493e4cab078ed273825172ff6d`. The unit `ENTRY.md` was reread in full. Date: 2026-10-29 (UTC). These are author derivations, without an independent review or a claim of literature priority.

The precise inputs are the positive-cone capacity identity in Section 2 of [overlap-signal-13.md](overlap-signal-13.md), published in `56d8b6748f6528c962bb6f63b45124b61c485f04`, and the tree/source/linear-channel statements CM1–CM27 in [overlap-signal-14.md](overlap-signal-14.md), published in the preceding batch. The cycle identities and the one-vertex gluing proof below are developed here. No general inverse-sign theorem is assumed.

## 1. Outcome and scope

The preceding tree no-gain result extends to every finite cactus graph with arbitrary finite nonnegative ferromagnetic pair couplings. Here a cactus graph is a graph whose biconnected blocks are single edges or simple cycles; different cycle blocks may meet at articulation vertices but do not share an edge or a pair of vertices.

For its zero-field free Ising covariance `G`, put `K=G o G`, `g=Gw`, and `C=w^TGw`, where `w>=0` is any nonzero source. The stronger statement is

\[
\boxed{
K^{-1}g^{\circ2}\ge g\circ w
}
\tag{CP1}
\]

coordinatewise. In addition, `K^{-1}` has nonpositive off-diagonal entries. For every observed subset `I`, including sources outside `I`, these facts imply

\[
\boxed{
K_I^{-1}h_I\ge0,
\qquad h_i=g_i^2/C,
\qquad K_I=G_I\circ G_I.
}
\tag{CP2}
\]

Consequently the exact diagonal cone capacity equals the unrestricted signed linear capacity:

\[
\mathcal A_{I,\mathrm{diag}}
=\mathcal A_{I,Z}
=h_I^TK_I^{-1}h_I.
\tag{CP3}
\]

The middle term is the optimal PSD Z-matrix Gaussian initial signal under the normalized covariance condition. Thus a first closed loop does not create a signed-channel escape from the coordinate capacity. The calculation below expresses its extra potential as explicitly positive terms. A possible failure on a more general graph must involve a block with overlapping cycles; the cubic critical lattice itself has such blocks and is not covered by CP1.

This graph-class theorem does not transfer a cactus approximation into the full cubic model. It establishes an exact structural boundary and a gluing principle that can be used if additional non-cactus blocks are controlled. All statements concern the initial source signal; finite-time physical-deficit monotonicity is not restored.

## 2. The rooted potential property and its bilinear sufficient condition

For a finite zero-field covariance `G` with diagonal one, let

\[
p^{xy}_i=G_{ix}G_{iy},\qquad v^{xy}=K^{-1}p^{xy}.
\tag{CP4}
\]

Since `p^{xx}` is column `x` of `K`, one always has `v^{xx}=e_x`. The following sufficient condition implies CP1:

\[
v^{xy}\ge0,
\qquad v^{xy}_x\ge G_{xy}/2,
\qquad v^{xy}_y\ge G_{xy}/2
\quad(x\ne y).
\tag{CP5}
\]

Indeed,

\[
K^{-1}(Gw)^{\circ2}
=\sum_xw_x^2e_x+2\sum_{x<y}w_xw_yv^{xy}.
\tag{CP6}
\]

At coordinate `i`, keeping only the diagonal term and pairs containing `i` gives `w_i^2+w_i sum_{j ne i}G_ij w_j=w_i g_i`. This proves CP1 without treating a nonlinear source as a linear spin observable.

## 3. Exact covariance on an inhomogeneous cycle

Let the cycle have `n>=3` vertices and edge parameters

\[
t_e=\tanh J_e\in(0,1),\qquad T=\prod_et_e\in(0,1),\qquad D=(1+T)^2.
\tag{CP7}
\]

Zero parameters are handled at the end by continuity. For distinct vertices `x,y`, the two simple arcs have products `u,v`, with `uv=T`. The high-temperature expansion has only the empty and full cycle as even subgraphs, while the two odd-boundary subgraphs are the two arcs. Therefore

\[
G_{xy}=\frac{u+v}{1+T}.
\tag{CP8}
\]

Let `H` be the cycle correlation matrix obtained by replacing every `t_e` by `t_e^2`. Squaring CP8 gives the exact rank-one decomposition

\[
\boxed{
K=aH+b\mathbf1\mathbf1^T,
\qquad a=\frac{1+T^2}{D},\quad b=\frac{2T}{D},\quad a+b=1.
}
\tag{CP9}
\]

This holds on the diagonal as well. It is an algebraic identity for the actual cycle covariance, not a claim that a general squared Ising covariance has this form.

### The local precision matrix

For each edge let `theta_e=t_e^2`, and set

\[
\gamma=\frac{1+T^2}{1-T^2}.
\tag{CP10}
\]

Then `Q=H^{-1}` has only neighboring off-diagonal entries:

\[
Q_{ij}=-\gamma\frac{\theta_{ij}}{1-\theta_{ij}^2}
\quad(ij\text{ an edge}),
\]
\[
Q_{ii}=\gamma\left(1+\sum_{j\sim i}
\frac{\theta_{ij}^2}{1-\theta_{ij}^2}\right).
\tag{CP11}
\]

For completeness, remove the factor `gamma` and call the resulting tridiagonal cyclic matrix `A`. Away from a specified column source, each of the two arc products in `H` solves the local recurrence `AH=0`. At the source, direct substitution gives `(AH)_ii=(1-T^2)/(1+T^2)`. Thus `AH=gamma^{-1}I`, proving CP11.

The row vector

\[
r=Q\mathbf1,qquad
r_i=\gamma\left(1-\sum_{j\sim i}\frac{\theta_{ij}}{1+\theta_{ij}}\right)>0,
\qquad s=\mathbf1^Tr
\tag{CP12}
\]

is strictly positive, since a cycle has two neighbors and each displayed fraction is less than `1/2`. Sherman--Morrison applied to CP9 now gives

\[
\boxed{
K^{-1}=a^{-1}Q-\frac{b}{a(a+bs)}rr^T.
}
\tag{CP13}
\]

Every off-diagonal entry is nonpositive. Positive definiteness also follows directly from the actual full-support cycle marginal, or from CP9 and positive definiteness of `H`.

## 4. A weighted identity controls the global correction

For every column `x` of `G`,

\[
\sum_i r_i G_{ix}^2
=r^TKe_x=a+bs.
\tag{CP14}
\]

Here `r^TH=1^T` was used. Thus all original covariance columns have the same squared norm in this positive weighted inner product, even when the edge couplings are inhomogeneous.

For distinct `x,y`, define

\[
m_{xy}=\frac{\sum_i r_iG_{ix}G_{iy}}{a+bs}.
\tag{CP15}
\]

Cauchy--Schwarz and nonnegativity give `0<=m_xy<=1`; indeed

\[
1-m_{xy}=
\frac{\sum_i r_i(G_{ix}-G_{iy})^2}{2(a+bs)}\ge0.
\tag{CP16}
\]

The two columns differ for finite couplings and distinct vertices, so the last quantity is strictly positive in the present nondegenerate cycle. Combining CP13--CP15 gives

\[
v_i^{xy}=a^{-1}(Qp^{xy})_i-\frac{b r_i}{a}m_{xy}.
\tag{CP17}
\]

The remaining local calculation will dominate this exact global subtraction. No inverse entry is discarded.

## 5. Positive potential on the interior of either arc

Fix the two `x,y` arcs with products `u,v`, `uv=T`. For a vertex `i` strictly inside the first arc, let `z` be the edge product from `x` to `i` along that arc. Expanding the two factors gives

\[
p_i^{xy}=
\frac{u+T^2/u+(T/u)z^2+Tu/z^2}{D}.
\tag{CP18}
\]

Under the local matrix `Q`, the variable terms `z^2` and `z^{-2}` solve the homogeneous recurrence, because `H` uses the squared edge parameters. The constant part is

\[
c_1=\frac{u+T^2/u}{D}=\frac{u(1+v^2)}D,
\quad c_1-b=\frac{u(1-v)^2}D\ge0.
\tag{CP19}
\]

Consequently `(Qp)_i=r_i c_1`, and CP17 becomes the explicit positive formula

\[
\boxed{
v_i^{xy}=\frac{r_i}{a}
\left[b(1-m_{xy})+\frac{u(1-v)^2}D\right]\ge0
\quad(i\text{ strictly on the first arc}).
}
\tag{CP20}
\]

For a vertex strictly on the other arc, exchange `u,v`:

\[
v_i^{xy}=\frac{r_i}{a}
\left[b(1-m_{xy})+\frac{v(1-u)^2}D\right]\ge0.
\tag{CP21}
\]

These identities explicitly exhibit the first-loop correction. The global contribution is the positive weighted column-distance term CP16, and each arc has a further nonnegative contribution.

## 6. Endpoint coefficient and the rooted inequality

At endpoint `x`, let `t_+` be the first edge parameter on the `u` arc and `t_-` the first edge parameter on the `v` arc. Put

\[
A_x=\frac1{1+t_+^2},\qquad B_x=\frac1{1+t_-^2},
\quad r_x=\gamma(A_x+B_x-1).
\tag{CP22}
\]

Direct substitution of the two neighbors in CP11 gives

\[
(Qp^{xy})_x
=\frac\gamma D\left[
u(A_x+TB_x-T)+v(B_x+TA_x-T)
\right].
\tag{CP23}
\]

This formula is also valid when one of the arcs is a single edge. Since `G_xy=(u+v)/(1+T)`, the exact difference simplifies to

\[
\boxed{
(Qp^{xy})_x-\frac a2G_{xy}-br_x
=\frac\gamma D\left[
u(1-v)^2(A_x-\tfrac12)
+v(1-u)^2(B_x-\tfrac12)
\right]\ge0.
}
\tag{CP24}
\]

All factors on the right are nonnegative, and `A_x,B_x>1/2`. Combining with CP17 gives the more informative exact representation

\[
\boxed{
v_x^{xy}=\frac12G_{xy}
+\frac{br_x}{a}(1-m_{xy})
+\frac\gamma{aD}\left[
u(1-v)^2(A_x-\tfrac12)
+v(1-u)^2(B_x-\tfrac12)
\right].
}
\tag{CP25}
\]

The analogous formula at `y` uses its two incident edge parameters. Thus CP5 holds on the entire inhomogeneous cycle. Equations CP5--CP6 prove the rooted potential inequality CP1.

When some coupling is zero, approximate it by positive couplings tending to zero. The finite covariance matrices and their inverses vary continuously, because the full-support finite Ising covariance remains positive definite at zero coupling. CP1 and the nonpositive off-diagonal signs therefore persist. Equivalently, a broken cycle is a forest, which was already covered in the preceding batch. Infinite couplings are not needed and are not included.

## 7. Closure under gluing at one vertex

The graph-class extension is best stated as a general lemma. Suppose two finite zero-field ferromagnetic graphs meet in exactly one vertex `o` and have no other edges between them. Assume each graph separately has both properties:

1. `K_j^{-1}` has nonpositive off-diagonal entries.
2. `K_j^{-1}(G_jw)^{circ2} >= (G_jw) circ w` for every nonnegative source on that graph.

Then their union has both properties as well.

**Covariance and precision.** Spin-flip symmetry implies that each component's conditional partition function at `sigma_o=+1` equals its value at `sigma_o=-1`. Thus the marginal on either component is unchanged by the attachment. Conditional independence given `sigma_o` and zero-field binary regression give

\[
G_{xy}=G_{xo}G_{oy}
\quad(x\in V_1\setminus\{o\},\ y\in V_2\setminus\{o\}).
\tag{CP26}
\]

Squaring gives the same one-vertex Markov gluing for `K`. Its exact inverse is

\[
\boxed{
K^{-1}=\operatorname{embed}(K_1^{-1})
+\operatorname{embed}(K_2^{-1})-e_oe_o^T.
}
\tag{CP27}
\]

This is checked by multiplying with the block covariance and using its root variance one. It preserves the required off-diagonal signs.

**Source.** Let `w>=0` on the union and write

\[
s_j=\sum_{x\in V_j\setminus\{o\}}w_xG_{ox},
\qquad g_o=w_o+s_1+s_2.
\tag{CP28}
\]

The restriction of `g=Gw` to `V_1` is the original component correlation applied to a nonnegative effective source whose root weight is `w_o+s_2`; all its other weights stay `w_i`. The second component has root weight `w_o+s_1`.

At a vertex other than `o`, CP27 and the component rooted inequality immediately give `(K^{-1}g^2)_i>=g_iw_i`. At the root they give

\[
(K^{-1}g^{\circ2})_o
\ge g_o(w_o+s_2)+g_o(w_o+s_1)-g_o^2
=g_ow_o.
\tag{CP29}
\]

This proves closure, retaining all source weights and all cross-component correlations.

A single edge has the two properties by the preceding tree theorem; alternatively its mixed product potential is `t/(1+t^2)` at both endpoints, at least `t/2`. A singleton is trivial. Every finite cactus graph can be assembled from edge and cycle blocks by the preceding one-vertex gluing. Therefore CP1 and the Z-matrix property hold on every finite cactus graph with arbitrary finite nonnegative pair couplings.

## 8. Arbitrary observed subset and exact channel consequence

Let `I` be any nonempty observed subset, and let `H` be its complement. Write `L=K^{-1}` on the full cactus graph. It is positive definite with nonpositive off-diagonal entries. A principal block `L_HH` has nonnegative inverse, as follows from the convergent nonnegative Neumann series after subtracting it from a sufficiently large diagonal multiple of the identity. Block multiplication gives

\[
K_{II}^{-1}K_{IH}=-L_{IH}L_{HH}^{-1}\ge0.
\tag{CP30}
\]

The full rooted inequality supplies

\[
v=K^{-1}h\ge(g\circ w)/C\ge0.
\tag{CP31}
\]

Restrict `h=Kv` to `I`. Then

\[
\boxed{
K_{II}^{-1}h_I=v_I+(K_{II}^{-1}K_{IH})v_H
\ge(g_I\circ w_I)/C\ge0.
}
\tag{CP32}
\]

This proves CP2, with a stronger lower bound at any observed source sites. The subset precision `K_II^{-1}` is itself a Z-matrix, since its Schur-complement representation is `L_II-L_IH L_HH^{-1} L_HI`.

The positive-cone capacity theorem from batch 14 therefore applies with the unconstrained maximizer `z=K_II^{-1}h_I`. The exact optimal diagonal strengths are

\[
u_i^2=z_i/h_i
\quad(h_i>0),
\tag{CP33}
\]

with zero coordinates treated as in that theorem. In particular `u_i^2>=w_i/g_i` whenever `w_i>0` and the site is observed. The coefficient `h_I^T K_II^{-1}h_I` is simultaneously the diagonal, Z-matrix, and unrestricted signed initial optimum. No statement about equality of their positive-time posterior responses follows.

## 9. Exact remaining boundary

The proof does not assume a general Ising inverse-M-matrix theorem. It explicitly computes the cycle precision, pays the rank-one correction with the weighted identity CP14, proves the source-potential signs at every vertex, and then uses only one-vertex gluing and principal Schur complements.

The original full cubic lattice has biconnected blocks with overlapping cycles, so the cactus result alone neither proves `K_I^{-1}h_I>=0` there nor extends the diagonal-collapse theorem to all high-rank Z-matrix channels. It does rule out the first-loop mechanism as an escape: trees, inhomogeneous single cycles, and arbitrary cactus assemblies all have exact initial no gain. A next nontrivial block to analyze is a theta graph, or another graph with two articulation terminals rather than one. Such a step requires a genuinely new two-terminal source inequality; the scalar rooted property CP1 pays only one-vertex gluing.

The complete scaling-limit problem and the uniform actual even-response budget remain open. The present result is a finite original-pair-model structural theorem with exact coefficients and source preservation, not a claim of macroscopic non-Gaussianity.

## 10. Two-terminal path gluing: the exact residual overlap and the remaining scalar bounds

This continuation uses CP1–CP33 above. It proves a finite exact reduction for a theta graph, or any finite family of internally disjoint paths with common terminals. It does not assert the two remaining terminal bounds. All sources below are actual nonnegative linear spin sources. No generic positive vector is substituted for their correlation profile.

### 10.1. Original pair model and conditional coefficients

Let the terminals be `a,b`, and write the path interiors as disjoint sets `H_j`. All pair couplings are finite and nonnegative and the external field is zero. A direct edge may be included as a path with empty interior. Put `t_e=tanh J_e` and `p_j=product_{e in path j} t_e`. Summing each path's interior spins gives

\[
r:=G_{ab}=\tanh\!\left(\sum_j\operatorname{arctanh}p_j\right)<1.
\tag{CT1}
\]

For `i in H_j`, let `u_i,v_i` be the edge products along that path from `a` to `i` and from `i` to `b`; thus `u_i v_i=p_j`. Direct conditioning of a chain gives

\[
E[\sigma_i\mid\sigma_a,\sigma_b]=A_i\sigma_a+B_i\sigma_b,
\quad
A_i=\frac{u_i(1-v_i^2)}{1-p_j^2},\qquad
B_i=\frac{v_i(1-u_i^2)}{1-p_j^2}.
\tag{CT2}
\]

Both coefficients are nonnegative. This identity includes zero edge parameters, since the denominator is strictly positive. The path interiors are conditionally independent given the terminal spins.

### 10.2. One residual feature survives the two-terminal conditioning

Take two independent replicas and put `q_i=sigma_i tau_i`, `W=(q_a,q_b)^T`. Define

\[
M=E[WW^T]=\begin{pmatrix}1&r^2\\r^2&1\end{pmatrix},
\quad
\alpha=\frac{2r}{1+r^2},
\quad
Z=\sigma_a\tau_b+\sigma_b\tau_a-\alpha(q_a+q_b).
\]

Then `E[ZW]=0` and

\[
\nu:=E[Z^2]=\frac{2(1-r^2)^2}{1+r^2}>0.
\tag{CT3}
\]

For interior sites set

\[
c_i=A_iB_i,\qquad U_i=(A_i^2+\alpha c_i,\ B_i^2+\alpha c_i).
\]

The conditional overlap mean given all four terminal spins is exactly

\[
E[q_i\mid\sigma_a,\sigma_b,\tau_a,\tau_b]=U_iW+c_iZ.
\tag{CT4}
\]

Let `epsilon_i` be `q_i` minus CT4, and let `D_j=E[epsilon_{H_j} epsilon_{H_j}^T]`. Each `D_j` is positive definite: conditional on any terminal configuration, the interior overlap vector has full support, so every nonzero linear combination has strictly positive conditional variance. Distinct path residuals are uncorrelated by conditional independence. Thus `D=diag(D_j)` is positive definite, and the full squared kernel `K=G circ G`, ordered as terminals followed by interiors, has the exact form

\[
K=\begin{pmatrix}
M&MU^T\\
UM&UMU^T+D+\nu cc^T
\end{pmatrix}.
\tag{CT5}
\]

Its terminal Schur complement is therefore `S=D+nu cc^T`, not the block diagonal matrix `D`. This rank-one term is the part absent from one-vertex gluing.

Put

\[
z_j=D_j^{-1}c_j,\qquad m_j=c_j^TD_j^{-1}c_j\ge0,
\qquad z=(z_j)_j,\quad m=\sum_jm_j.
\]

Sherman–Morrison gives

\[
S^{-1}=D^{-1}-\frac{\nu}{1+\nu m}zz^T.
\tag{CT6}
\]

### 10.3. A sign that is already paid by the cycle theorem

For each path `j`, marginalizing all other paths adds the effective ferromagnetic terminal edge with parameter `tanh(sum_{k neq j} arctanh p_k)`. The marginal on `V_j={a,b} union H_j` is consequently an inhomogeneous cycle or its zero-edge limit. The cactus result applies to that actual marginal.

Apply its nonnegative column-product-potential theorem to

\[
p_i^{ab}=G_{ia}G_{ib}.
\]

On the terminals `p_T^{ab}=r(1,1)^T`, while CT2 gives

\[
p_{H_j}^{ab}-U_jp_T^{ab}=\frac\nu2 c_j.
\tag{CT7}
\]

The marginal interior potential is therefore

\[
(K_{V_j}^{-1}p_{V_j}^{ab})_{H_j}
=\frac{\nu}{2(1+\nu m_j)}z_j\ge0.
\]

Since the prefactor is positive, this proves

\[
\boxed{D_j^{-1}c_j=z_j\ge0\quad\text{for every path}.}
\tag{CT8}
\]

This is an unconditional sign for arbitrary path lengths and inhomogeneous couplings, obtained without assuming that `D_j^{-1}` itself is a Z-matrix.

### 10.4. Endpoint sources: exactly two unpaid scalar inequalities

Define the nonnegative scalars

\[
L_a=\sum_{i\in H}A_i^2z_i,\qquad
L_b=\sum_{i\in H}B_i^2z_i.
\]

Solving CT5 for `v=K^{-1}p^{ab}` and using CT7 yields

\[
\boxed{
v_H=\frac{\nu}{2(1+\nu m)}z\ge0,
\quad
v_a=\frac{r/(1+r^2)-(\nu/2)L_a}{1+\nu m},
\quad
v_b=\frac{r/(1+r^2)-(\nu/2)L_b}{1+\nu m}.
}
\tag{CT9}
\]

The terms containing `alpha m` cancel in both terminal numerators because `alpha/2=r/(1+r^2)`. Hence the full column-product potential is nonnegative if and only if

\[
\boxed{L_a\le\frac{r}{(1-r^2)^2},\qquad
L_b\le\frac{r}{(1-r^2)^2}.}
\tag{CT10}
\]

These are the two remaining endpoint inequalities. They are not established here for three or more paths. The stronger rooted bounds `v_a,v_b >= r/2` hold if and only if

\[
\boxed{L_a+rm\le\frac{r}{2(1-r^2)},\qquad
L_b+rm\le\frac{r}{2(1-r^2)}.}
\tag{CT11}
\]

The cycle theorem gives CT11 with `L_a,L_b,m` replaced by the individual path contributions in its marginal. It does not give their sum with the same right-hand side; adding those local inequalities would spend the terminal allowance once per path.

For the actual positive source `w=x e_a+y e_b`, `x,y>=0`, one has exactly

\[
K^{-1}(Gw)^{\circ2}=x^2e_a+y^2e_b+2xyv.
\tag{CT12}
\]

Thus CT10 is equivalent to nonnegativity of this full-observation source potential for *every* nonnegative endpoint source. Necessity follows by letting one source coefficient tend to zero relative to the other. CT11 is equivalently the stronger rooted inequality for all such sources. For any particular `x,y`, CT12 is the exact test, including possible compensation by its two square terms. Normalizing by `w^TGw>0` changes none of these signs.

### 10.5. Distinguishing inverse signs from source-potential signs

The interior block of `K^{-1}` is `S^{-1}`. By CT8, its entries between distinct path interiors are nonpositive:

\[
(K^{-1})_{H_j,H_k}
=-\frac{\nu}{1+\nu m}z_jz_k^T\le0\qquad(j\ne k).
\tag{CT13}
\]

Within one path, however, comparison with the actual cycle marginal gives

\[
(K^{-1})_{H_j,H_j}
=(K_{V_j}^{-1})_{H_j,H_j}
+\frac{\nu^2(m-m_j)}{(1+\nu m_j)(1+\nu m)}z_jz_j^T.
\tag{CT14}
\]

The first matrix has nonpositive off-diagonal entries by the cactus theorem; the correction is entrywise nonnegative. Formula CT14 identifies the exact term that an inverse-Z extension must control. It proves neither that a positive off-diagonal entry actually occurs nor that all signs remain nonpositive. Separately, CT9 shows that endpoint-source potentials already have nonnegative interior entries regardless of the unresolved inverse signs.

### 10.6. Arbitrary actual positive sources: the exact gluing correction

For `w>=0` let `g=Gw`. Its restriction to the marginal `V_j` is still produced by a nonnegative source. The interior weights are `w_{H_j}`, and the effective terminal weights are

\[
w_a^{(j)}=w_a+\sum_{k\ne j}\sum_{i\in H_k}A_iw_i,
\qquad
w_b^{(j)}=w_b+\sum_{k\ne j}\sum_{i\in H_k}B_iw_i.
\]

Indeed conditional independence and CT2 give `G_{xi}=A_iG_{xa}+B_iG_{xb}` for `x in V_j`, `i` in a different path. Consequently the cactus theorem gives

\[
\ell_j:=(K_{V_j}^{-1}g_{V_j}^{\circ2})_{H_j}
\ge g_{H_j}\circ w_{H_j}\ge0.
\]

Set `beta_j=c_j^T ell_j>=0` and

\[
\bar\beta=\frac{\sum_j(1+\nu m_j)\beta_j}{1+\nu m}.
\]

Then the global actual source potential `v=K^{-1}g^{circ2}` satisfies exactly

\[
\boxed{v_{H_j}=\ell_j+\nu z_j(\beta_j-\bar\beta),
\qquad v_T=M^{-1}g_T^{\circ2}-U^Tv_H.}
\tag{CT15}
\]

To prove this, put `d_j=g_{H_j}^{circ2}-U_j g_T^{circ2}`. Local inversion gives `ell_j=(D_j+nu c_j c_j^T)^{-1}d_j`, whence `D_j^{-1}d_j=ell_j+nu z_j beta_j`. Substitute this identity into CT6 and use `c_j^T D_j^{-1}d_j=(1+nu m_j)beta_j`.

The correction in CT15 need not have a known sign from the already proved local estimates: `bar beta` is not a convex average, since its displayed coefficients sum to more than one when there is more than one nonempty path. This is the precise source-preserving two-terminal closure obstruction. No assertion that an actual source realizes a negative coordinate is made.

The theta block is therefore reduced to finite explicit quantities, with CT8, CT9, CT13, and CT15 proved. The two terminal budgets CT10/CT11 and the additional control needed in CT14/CT15 remain unpaid. The cactus manuscript's capacity conclusion is not extended to all theta graphs or arbitrary observation subsets by this addendum.
