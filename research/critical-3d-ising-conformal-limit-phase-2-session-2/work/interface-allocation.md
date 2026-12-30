# Hierarchical gluing pays the explicit interface pressure cost

Date: 2026-10-27. Forward continuation from main
f307c1393ebfc9eb2462b236aa8788f599befbc0. The repository AGENTS.md
and this unit's complete ENTRY.md were read. Only this new note
is written. This is exploration, not an independent audit or a
literature-priority claim.

The original simultaneous-interface quantity BR22 is not proved
here. Instead, a dyadic gluing path between the same free-box and
bulk pressure endpoints pays the entire explicit magnetic
resolvent contribution:

\[
\mathcal A_L^{\rm hier}(h)
\le C P(h)\frac{\log(2+L)}{L}.
\tag{IA1}
\]

The missing unweighted far-normal estimate is absent from this
bound. Every active interface now lies in a finite free rectangle,
so the public reflected-gradient estimate from
[interface-gradient.md](interface-gradient.md) pays its complete
column norm before the next scale is assembled. The dyadic
interface areas make the sum converge.

There is an exact nonnegative collective remainder with

\[
P(h)-p_L^{\rm f}(h)
=\mathcal A_L^{\rm hier}(h)+\mathcal K_L^{\rm hier}(h),
\tag{IA2}
\]

where p_L^f is the field pressure increment per site in the
isolated free cube of side L. Both terms are convergent positive
series, not separate limits being assumed.

The gradient theorem below uses only public switching, GKS,
critical uniqueness and the actual homogeneous infrared bound.
The positive magnetic resolvent/collective split retains the
explicitly adopted Phase 1 signed covariance input used in
BR15--BR16. No new signed theorem is claimed.

Concurrent-work provenance. During integration, main advanced to c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9, whose session-1 [magnetic-interface-01.md](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-interface-01.md) was then read in full and kept read-only. Its RC1--RC2 and RC19--RC25 establish the same finite reflection-cut and dyadic pressure mechanism as IA10 and IA19--IA24 below, with compatible rectangular stages and the same paid explicit cost C P(h) log(2+L)/L. Its Section 8.1 explicitly attributes the public reflected-square inequality to this unit's earlier interface-gradient.md, and uses that inequality as an alternative scalar proof. Its RC5--RC8 also give odd-subspace operator dissipation, a surface resolvent estimate, and a reflection-invariant finite-field extension under the separately adopted signed fourth-form input; those stronger operator statements are outside the public scalar derivation IA8--IA10 here. Its RC32--RC42 formulate scale escape and a current-survival alternative for the remaining collective budget; IA26--IA31 below instead locate a paid collective contribution in a finite scale window. These are concurrent research records with explicit overlapping conclusions and different further consequences, without a priority claim. Both leave the collective pressure-scale upper bound unproved.

## 1. Model and pressure convention

Use the original nearest-neighbor critical model, with
dimensionless field in the exponential. Write P(h)=p(h)-p(0),
M(h)=P'(h), and G(x)=E_mu sigma_0 sigma_x. For a finite free
rectangle Q put

\[
F_Q^{\rm f}(h)=
\log\frac{Z_Q^{\rm f}(h)}{Z_Q^{\rm f}(0)},\qquad
p_Q^{\rm f}(h)=\frac{F_Q^{\rm f}(h)}{|Q|}.
\tag{IA3}
\]

For a cube of side L abbreviate p_Q^f by p_L^f. At each fixed h
the free-box thermodynamic limit is P(h). The actual-state
local-source pressure F_(B_L)(h)=log E_mu exp(h S_(B_L)) obeys

\[
p_L^{\rm f}(h)\le \frac{F_{B_L}(h)}{L^3}\le P(h).
\tag{IA4}
\]

The first comparison is GKS under addition of exterior bonds;
the second is the actual-state tiling comparison already used
in source-growth.md and local-pressure-response.md.

The scalar actual-model inputs used below are

\[
G(x)\le\frac{C}{1+|x|},\qquad
M(h)\longrightarrow0,\qquad
1\le\frac{hM(h)}{P(h)}\le2,\qquad
P(h)\ge c h^{4/3}.
\tag{IA5}
\]

These are the inputs already used in this unit. No new exponent
or field/length relation is imported.

## 2. One finite gluing step

For an integer ell>=1 and r=0,1,2,3 define

\[
Q_{\ell,r}
=\{0,\ldots,2\ell-1\}^{\,r}
\times\{0,\ldots,\ell-1\}^{\,3-r}.
\tag{IA6}
\]

For r>=1, split Q_(ell,r) across the middle of coordinate r.
The two children are translates of Q_(ell,r-1). Keep all
within-child couplings at beta_c and give the joining edges
Pi_(ell,r) coupling s beta_c, 0<=s<=1. All edges outside the
union rectangle are absent. Denote its zero-field covariance
by G_(ell,r,s).

The volume and active interface area are

\[
|Q_{\ell,r}|=2^r\ell^3,\qquad
|\Pi_{\ell,r}|=2^{r-1}\ell^2,\qquad
\frac{|\Pi_{\ell,r}|}{|Q_{\ell,r}|}=\frac1{2\ell}.
\tag{IA7}
\]

Reflection theta in the middle plane exchanges the children
and preserves every graph in the step. An active edge is
e={x,theta x}; write q_e=delta_x-delta_(theta x). At s=0
the children are disconnected; at s=1 the union is the
ordinary free rectangle Q_(ell,r).

## 3. The complete unweighted gradient budget is O(log ell)

The public inequality IG5 applies at every observation site z:

\[
|(G_{\ell,r,s}q_e)(z)|^2
\le \partial_{J_e}G_{\ell,r,s}(z,\theta z).
\tag{IA8}
\]

Its inputs are the zero-field current bound

\[
-U_4(z,\theta z,x,\theta x)
\le2\min\{G(z,x)^2,G(z,\theta x)^2\}
\]

and the derivative identity
partial_(J_e) G(z,theta z)
=G(z,x)^2+G(z,theta x)^2+U_4.
This is the finite-graph switching statement CP20/IG4;
its primary source is
[Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3.2](https://arxiv.org/html/1912.07973v4).
No signed Loewner comparison is needed.

Only the edges in Pi_(ell,r) vary at this step. Sum (IA8),
integrate s, and sum over all z in the component:

\[
\begin{aligned}
\int_0^1\sum_{e\in\Pi_{\ell,r}}
\|G_{\ell,r,s}q_e\|_{\ell^2(Q_{\ell,r})}^2\,ds
&\le\frac1{\beta_c}\sum_{z\in Q_{\ell,r}}
\left[
G_{\ell,r,1}(z,\theta z)-G_{\ell,r,0}(z,\theta z)
\right]\\
&\le\frac1{\beta_c}\sum_{z\in Q_{\ell,r}}
G_{\ell,r,1}(z,\theta z).
\end{aligned}
\tag{IA9}
\]

GKS bounds the endpoint free-rectangle correlations by the
actual infinite critical G. At normal depth n=0,...,ell-1,
the reflected separation is 2n+1, with two layers of
|Pi_(ell,r)| sites. Hence

\[
\boxed{
\frac1{|\Pi_{\ell,r}|}\int_0^1
\sum_{e\in\Pi_{\ell,r}}
\|G_{\ell,r,s}q_e\|_2^2\,ds
\le\frac2{\beta_c}\sum_{n=0}^{\ell-1}G((2n+1)e_r)
\le C\log(2+\ell).
}
\tag{IA10}
\]

The constant is independent of ell and r. This is the full
column norm on the active graph. Its column vanishes on
every other component, since exterior edges remain cut.

The s=0 column estimate alone can be O(ell). It is the
integrated reflected response in (IA9), not an assertion
at each s, that supplies the logarithm.

## 4. Magnetic decomposition on the same finite graph

Put a uniform field h on the rectangle. Write
C_(ell,r,s,h) for the centered covariance and m_i(s,h)
for the means. The adopted finite-graph inverse identity is

\[
C_{\ell,r,s,h}^{-1}
=G_{\ell,r,s}^{-1}
{}+\mathcal D_{\ell,r,s,h}
{}+\mathcal R_{\ell,r,s,h},\qquad
\mathcal R_{\ell,r,s,h}\succeq0,
\]
\[
(\mathcal D_{\ell,r,s,h})_{ii}
=\int_0^h\frac{2m_i(s,u)}{1-m_i(s,u)^2}\,du.
\tag{IA11}
\]

All inverses here are finite matrices. Define

\[
\begin{aligned}
D_{\ell,r,s,h}
&=G_{\ell,r,s}
-(G_{\ell,r,s}^{-1}+\mathcal D_{\ell,r,s,h})^{-1},\\
B_{\ell,r,s,h}
&=(G_{\ell,r,s}^{-1}+\mathcal D_{\ell,r,s,h})^{-1}
-C_{\ell,r,s,h}.
\end{aligned}
\tag{IA12}
\]

Both forms are nonnegative; the sign of B retains the stated
adoption. Reflection equates the means at the active edge's
endpoints, so its actual energy increment is exactly

\[
\begin{aligned}
E_{\ell,r,s,e}(h)
&=\langle\sigma_x\sigma_{\theta x}\rangle_{s,h}
-\langle\sigma_x\sigma_{\theta x}\rangle_{s,0}\\
&=A_{\ell,r,s,e}(h)+K_{\ell,r,s,e}(h),\\
A_{\ell,r,s,e}(h)
&=\tfrac12\langle q_e,D_{\ell,r,s,h}q_e\rangle,\qquad
K_{\ell,r,s,e}(h)
=\tfrac12\langle q_e,B_{\ell,r,s,h}q_e\rangle.
\end{aligned}
\tag{IA13}
\]

Ordinary GKS/GHS also give
0<=E_(ell,r,s,e)(h)<=m_x(s,h)m_(theta x)(s,h)<=M(h)^2.
Set

\[
\begin{aligned}
a_{\ell,r}(h)
&=\frac1{|\Pi_{\ell,r}|}\int_0^1
\sum_{e\in\Pi_{\ell,r}}A_{\ell,r,s,e}(h)\,ds,\\
k_{\ell,r}(h)
&=\frac1{|\Pi_{\ell,r}|}\int_0^1
\sum_{e\in\Pi_{\ell,r}}K_{\ell,r,s,e}(h)\,ds.
\end{aligned}
\tag{IA14}
\]

Use the same homogeneous scalar d(h) as in MS20:

\[
d(h)=\int_0^h\frac{2M(u)}{1-M(u)^2}\,du
\le\frac{2P(h)}{1-M(h)^2}.
\tag{IA15}
\]

Adding exterior bonds and uniform positive fields bounds
m_i(s,u)<=M(u), hence mathcal D<=d(h)I. The elementary
resolvent inequality gives

\[
D_{\ell,r,s,h}
\preceq G_{\ell,r,s}\mathcal D_{\ell,r,s,h}G_{\ell,r,s}
\preceq d(h)G_{\ell,r,s}^2.
\]

Together with (IA10), this proves, uniformly in ell and r,

\[
\boxed{
0\le a_{\ell,r}(h)
\le C d(h)\log(2+\ell)
\le C P(h)\log(2+\ell)
}
\tag{IA16}
\]

for all small h. Also
0<=a_(ell,r)+k_(ell,r)<=M(h)^2.

Differentiating the finite log partition ratio in s gives

\[
\boxed{
p_{Q_{\ell,r}}^{\rm f}(h)
-p_{Q_{\ell,r-1}}^{\rm f}(h)
=\frac{\beta_c}{2\ell}
\left[a_{\ell,r}(h)+k_{\ell,r}(h)\right].
}
\tag{IA17}
\]

The factor 1/(2 ell) comes from (IA7). It is the same for
each of the successive x, y, and z rectangular gluing steps.

## 5. The dyadic series and its exact surviving remainder

Fix an integer L. At scale ell_k=2^k L, perform r=1,2,3
in order; their combined endpoint is the free cube of
side 2 ell_k. For every integer m>=1,

\[
p_{2^mL}^{\rm f}(h)-p_L^{\rm f}(h)
=\frac{\beta_c}{2L}
\sum_{k=0}^{m-1}2^{-k}
\sum_{r=1}^3[a_{2^kL,r}(h)+k_{2^kL,r}(h)].
\tag{IA18}
\]

This can be realized by starting with disconnected L-cubes
inside a free cube of side 2^mL and pairing them successively.
Every local component and normalized summand is independent
of the eventual m.

Define the positive series

\[
\begin{aligned}
\mathcal A_L^{\rm hier}(h)
&=\frac{\beta_c}{2L}
\sum_{k=0}^\infty2^{-k}\sum_{r=1}^3a_{2^kL,r}(h),\\
\mathcal K_L^{\rm hier}(h)
&=\frac{\beta_c}{2L}
\sum_{k=0}^\infty2^{-k}\sum_{r=1}^3k_{2^kL,r}(h).
\end{aligned}
\tag{IA19}
\]

Their partial sums increase and their sum is bounded by
P(h)-p_L^f(h). Both converge separately. Sending m to
infinity at fixed L,h in (IA18) proves the exact (IA2).

Since
sum_(k>=0) 2^(-k) log(2+2^kL)<=C log(2+L), (IA16) pays

\[
\boxed{
0\le\mathcal A_L^{\rm hier}(h)
\le C P(h)\frac{\log(2+L)}L.
}
\tag{IA20}
\]

No unproved normal-tail estimate enters. The active interface
area per unit volume is 3/(2 ell_k) at level k; its dyadic
summability is precisely the factor in (IA18).

For comparison with BR23's per-edge normalization, put

\[
\mathfrak K_L^{\rm hier}(h)
=\frac16\sum_{k\ge0}2^{-k}\sum_{r=1}^3k_{2^kL,r}(h).
\tag{IA21}
\]

These coefficients sum to one, so this is a convex average
of actual finite-rectangle collective bond responses. In
particular

\[
\mathcal K_L^{\rm hier}(h)
=\frac{3\beta_c}{L}\mathfrak K_L^{\rm hier}(h),\qquad
0\le\mathfrak K_L^{\rm hier}(h)\le M(h)^2.
\tag{IA22}
\]

For the original infinite-state local source, (IA4) yields

\[
\boxed{
0\le P(h)-\frac{F_{B_L}(h)}{L^3}
\le C P(h)\frac{\log(2+L)}L
{}+\frac{3\beta_c}{L}\mathfrak K_L^{\rm hier}(h).
}
\tag{IA23}
\]

The unknown is this collective finite-rectangle series.
There is no additional BR22 premise in (IA23).

### Consequence at the pressure length

A sufficient remaining estimate is

\[
\mathfrak K_L^{\rm hier}(h)\le C_*P(h)^{2/3}
\quad\text{for all small h and all }L\ge P(h)^{-1/3},
\tag{IA24}
\]

with one constant C_*. For L=ceil(r P(h)^(-1/3)), it would
imply

\[
0\le1-\frac{F_{B_L}(h)}{L^3P(h)}
\le o(1)+\frac{3\beta_c C_*}{r}.
\tag{IA25}
\]

A sufficiently large fixed r would pay the same
pressure-normalized variance floor as BR24--BR25.
Condition (IA24) is not proved. The advance is that its
explicit-gradient companion is now fully paid on a
valid interpolation path.

## 6. A finite scale window carrying collective pressure

The positive series also gives an actual nonzero budget
without assuming (IA24). Put

\[
u(h)=\frac{\sqrt{P(h)}}h.
\tag{IA26}
\]

The lower pressure bound in (IA5) implies u(h)->infinity.
The free-box infrared covariance estimate and GHS give

\[
\operatorname{Var}_{B_\ell}^{\rm f}S_{B_\ell}\le C\ell^5,
\qquad p_\ell^{\rm f}(h)\le C h^2\ell^2.
\tag{IA27}
\]

For the first inequality, dominate each free correlation
by G and sum (IA5) over differences. The second is the
finite positive-source Gaussian upper bound at zero field.

Conversely, summing the crude bound a+k<=M(h)^2 in
(IA18) gives

\[
0\le P(h)-p_\ell^{\rm f}(h)
\le\frac{3\beta_c M(h)^2}{\ell}
\le\frac{12\beta_c P(h)u(h)^2}{\ell}.
\tag{IA28}
\]

Choose a fixed small c_0>0 and a fixed large C_0. Let
L_0(h)=floor(c_0 u(h)), and let K(h) be the first integer
with L_K=2^K L_0>=C_0 u(h)^2. For small h these choices
can ensure

\[
p_{L_0}^{\rm f}(h)\le\tfrac18P(h),\qquad
p_{L_K}^{\rm f}(h)\ge\tfrac78P(h).
\tag{IA29}
\]

Choose c_0 from the constant in (IA27), and
C_0>=96 beta_c in (IA28). Since u->infinity, the floor
causes no difficulty.

The pressure gain between the two free-box scales is at
least 3P/4. The full explicit contribution starting at
L_0 is o(P) by (IA20). Thus, eventually,

\[
\boxed{
\frac{\beta_c}{2L_0}
\sum_{k=0}^{K(h)-1}2^{-k}
\sum_{r=1}^3 k_{2^kL_0,r}(h)
\ge\frac12P(h).
}
\tag{IA30}
\]

This positive collective pressure budget lives on actual
finite paired rectangles with sides between constants
times u(h) and u(h)^2. No variance lower premise was
added. There are only O(log(2+u(h))) steps, so at least
one scale ell in that window and one direction r obey

\[
k_{\ell,r}(h)
\ge c\,\frac{\ell P(h)}{\log(2+u(h))}.
\tag{IA31}
\]

This is an integrated microscopic-gradient collective
response. The window has not been identified with the
pressure length P(h)^(-1/3) or with a correlation length.

## 7. Relation to the original far-tail problem

BR22 concerns all interfaces weakened at once in finite
tori, followed by a thermodynamic limsup of an unweighted
column norm. That quantity has not been replaced by its
infinite-graph analogue or declared finite here. Its
far-normal tail remains open.

The new path changes the order in which the actual
ferromagnetic bonds are restored. At every finite stage
the graph is a disjoint union of the specified free
rectangles. This removes the far observation region at
that stage; the dyadic interface areas pay the subsequent
larger components. The free exhaustion in (IA18) has the
same bulk pressure endpoint P(h) and isolated L-box
endpoint p_L^f(h). Equation (IA23) is therefore a new
valid pressure localization bound, not a comparison
between the two raw gradient budgets.

The public result is the complete finite-component
gradient bound (IA10). With the already adopted signed
inverse input it yields the exact positive decomposition
(IA2), the paid explicit error (IA20), and the finite
collective window (IA30). The remaining pressure-scale
estimate is (IA24), or a sharper direct upper bound on
that same positive collective series. The original
full-mesh conformal-limit goal remains open.

