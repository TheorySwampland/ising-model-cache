# Cut-interface response through current deletion and magnetic survival

Date: 2026-10-27 (America/Los_Angeles). Forward exploration from main `c2e894f5e02b5b57601a2571180929ef1dd008fd`. The unit `ENTRY.md` was read in full. This note concerns the original nearest-neighbor critical Ising model and the explicitly weakened finite graphs used to cut it into boxes. It is a written derivation, not an independent audit, formal verification, or literature-priority claim. Only this new file was written.

## 1. The paid part of the interface cost

Let P(h) and M(h)=P'(h) be the actual critical homogeneous pressure increment and magnetization. The total cut-interface response of [bond-response.md](bond-response.md) has a decomposition into near and far magnetic insertions. At the particular insertion radius

\[
r(t)=\left\lceil P(t)^{-1/6}\right\rceil,
\tag{IC1}
\]

the near contribution is unconditionally at most C P(h)^(2/3). This is the desired surface-pressure scale, already paid for this whole part of the response. The far contribution has an exact current-deletion representation, retaining the suppression discarded by the crude estimate E_e<=m_x m_y.

The remaining geometric quantity combines two effects: reduced magnetization near a weakened interface, and reduced survival of a magnetization connection after deleting a ghost-free source-current cluster. A uniform bound for that quantity would control the entire interface cost and therefore would not require the separate explicit-gradient condition BR22.

No such uniform far-survival bound is proved here. Sections 5--6 give a concrete sufficient estimate and a power-law version with explicit pressure assumptions and scale cutoffs. They involve current geometry and one-point attenuation on the actual weakened graphs, rather than a presumed pressure-normalized variance. The full conformal-limit goal and pressure-scale noncollapse remain open.

## 2. Finite graphs, ghosts, and the exact cavity identity

Let G be any finite ferromagnetic graph, with a uniform dimensionless field t>0 on its physical vertices. No translation or reflection symmetry is assumed. Put

\[
m_x=\langle\sigma_x\rangle_{G,t},\qquad
H(x,z)=\langle\sigma_x\sigma_z\rangle_{G,t},\qquad
C(x,z)=H(x,z)-m_xm_z.
\]

Adjoin a ghost vertex g, coupling every physical vertex to g with strength t, and use the zero-field current representation on this augmented graph. Fixing the ghost spin to +1 gives the original field state; the relevant even correlations agree without fixing it. Superscripts on P denote independent currents with the indicated source sets.

For distinct physical vertices x,y,z, switching and the two disjoint pairings of four sources give

\[
\begin{aligned}
\operatorname{Cov}_{G,t}(\sigma_x\sigma_y,\sigma_z)
={}&H(x,z)m_y\,
 \mathbf P^{xz,yg}_{G,t}(x\not\leftrightarrow y)\\
 &+H(y,z)m_x\,
 \mathbf P^{yz,xg}_{G,t}(y\not\leftrightarrow x).
\end{aligned}
\tag{IC2}
\]

All connectivity events in (IC2) use the sum of the two displayed currents, including ghost edges. One way to derive the formula is to write the covariance as the four-source/sourceless weight for which x and y are disconnected. Every such configuration pairs x with z and y with g, or pairs x with g and y with z. Switching within each pairing gives its corresponding term in (IC2).

Let T be the cluster of x under P^(xz,empty) on the augmented graph. The source-removal identity, Lemma A.1/(A.1) of Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), implies

\[
H(x,z)m_y\mathbf P^{xz,yg}_{G,t}(x\not\leftrightarrow y)
=H(x,z)\mathbf E^{xz,\varnothing}_{G,t}
 \left[\mathbf1_{\{g\notin T\}}m_y^{G\setminus T}(t)\right].
\tag{IC3}
\]

Here the deleted-domain magnetization is set to zero if y belongs to T. On the indicated event the ghost remains present, and every undeleted physical vertex still has field t. The identity follows by conditioning on T and using the ratio of the remaining yg correlation to its undepleted value, exactly as in that lemma. Its finite-graph form permits arbitrary nonnegative couplings, including the weakened interfaces below.

The ordinary switching identity also gives

\[
C(x,z)=H(x,z)\mathbf P^{xz,\varnothing}_{G,t}(g\notin T).
\tag{IC4}
\]

For C(x,z)>0 define the conditional law

\[
\mathbf Q_{G,t}^{xz}
=\mathbf P^{xz,\varnothing}_{G,t}(\,\cdot\mid g\notin T),
\qquad
a_{G,t}(x,z;y)
=\mathbf E_{\mathbf Q_{G,t}^{xz}}
       \frac{m_y^{G\setminus T}(t)}{m_y(t)}.
\tag{IC5}
\]

Set a=0 when C(x,z)=0. Since t>0, m_y(t)>0; GKS under vertex and edge deletion gives 0<=a<=1. Equations (IC2)--(IC5) yield the exact formula

\[
\boxed{
\operatorname{Cov}_{G,t}(\sigma_x\sigma_y,\sigma_z)
=m_y C(x,z)a_{G,t}(x,z;y)
 +m_x C(y,z)a_{G,t}(y,z;x).
}
\tag{IC6}
\]

The far insertions used below always have z distinct from x,y, so no repeated-source convention is needed there. For all insertions, including z=x or y, ordinary GHS gives the upper bound

\[
0\le\operatorname{Cov}_{G,t}(\sigma_x\sigma_y,\sigma_z)
\le m_y C(x,z)+m_x C(y,z).
\tag{IC7}
\]

The first inequality is GKS. The second follows by expanding the third cumulant and using its GHS sign. Discarding a from (IC6) recovers this familiar estimate; retaining it identifies the precise missing suppression.

### FK interpretation of the retained factor

For a fixed deleted set T not containing y or g, the two magnetizations in (IC5) are ghost-connection probabilities in the FK-Ising models on G\T and G. Couple these models monotonically by restoring the deleted edges and vertices. The event y connected to g in the deleted graph is contained in its full-graph counterpart. Consequently

\[
\frac{m_y^{G\setminus T}(t)}{m_y(t)}
=\mathbb P\bigl(y\leftrightarrow g\text{ survives deletion of }T
       \mid y\leftrightarrow g\text{ in the full graph}\bigr)
\tag{IC8}
\]

under this coupling. The current cluster T is first sampled from the explicitly conditioned law in (IC5). This is a deletion-and-survival experiment on the same weakened graph, not replacement by a homogeneous FK law. The ghost and switching conventions also appear in Duminil-Copin's primary [random-current lecture](https://www.ihes.fr/~duminil/publi/2016EMS_proceedings.pdf), Sections 2--3.

## 3. The complete cutting path stays explicit

Use a free box Lambda_(N,L)={0,...,NL-1}^3, tiled into N^3 cubes of side L, with N>=2. Let C_(N,L) be the set of bonds between tiles; its size is

\[
b_{N,L}=3(N-1)N^2L^2.
\]

Keep within-tile couplings at beta_c and set every crossing coupling to s beta_c, 0<=s<=1. Denote this finite graph by G_(N,L,s). For a crossing bond e={x,y}, define

\[
E_{s,e}(h)=\langle\sigma_x\sigma_y\rangle_{G_{N,L,s},h}
             -\langle\sigma_x\sigma_y\rangle_{G_{N,L,s},0},
\]
\[
\mathscr E_{N,L}(h)=\frac1{b_{N,L}}\int_0^1
                      \sum_{e\in\mathcal C_{N,L}}E_{s,e}(h)\,ds.
\tag{IC9}
\]

Finite differentiation gives

\[
\partial_t E_{s,e}(t)
=\sum_z\operatorname{Cov}_{G_{N,L,s},t}
                  (\sigma_x\sigma_y,\sigma_z).
\tag{IC10}
\]

All terms in (IC10) are nonnegative. By GHS and GKS, uniformly in N,L,s,

\[
C_{G_{N,L,s},t}(x,z)
\le G_{G_{N,L,s},0}(x,z)
\le G_{\mathbb Z^3,\beta_c,0}(x-z)
\le\frac{C}{1+|x-z|},\qquad
m_x(s,t)\le M(t).
\tag{IC11}
\]

The first comparison changes fields on the same graph, the second restores missing ferromagnetic edges and exhausts the lattice, and only the last is the homogeneous infrared bound. No weakened covariance is assigned a homogeneous Fourier multiplier. A primary reference for the final spatial bound is (1.6) and the MMS discussion in Duminil-Copin--Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2).

The finite cutting identity and its thermodynamic passage are

\[
P_{NL}^{\rm free}(h)-\frac{F_{B_L}^{\rm free}(h)}{L^3}
=\frac{3\beta_c(N-1)}{NL}\mathscr E_{N,L}(h),
\]
\[
\boxed{
\lim_{N\to\infty}\mathscr E_{N,L}(h)
=\frac{L}{3\beta_c}\left[P(h)-\frac{F_{B_L}^{\rm free}(h)}{L^3}\right].
}
\tag{IC12}
\]

Thus the thermodynamic total response is the same as the sum of the two periodic-torus interface terms in BR18. Working with free exhaustions makes (IC11) immediate. Reflection symmetry at individual bonds is unnecessary for this total response.

## 4. Near magnetic insertions already have the required scale

For r>=1 set N_e(r)=B_r(x) union B_r(y). Separate (IC10) according to whether z belongs to N_e(r(t)), with r(t) given by (IC1). Let mathscr N_(N,L)(h) and mathscr T_(N,L)(h) be the corresponding field integrals, averaged over s and crossing bonds as in (IC9). They are nonnegative, and

\[
\mathscr E_{N,L}(h)=\mathscr N_{N,L}(h)+\mathscr T_{N,L}(h).
\tag{IC13}
\]

Equations (IC7) and (IC11), together with the d=3 lattice sum of (1+|z|)^(-1), give

\[
\sum_{z\in N_e(r)}
\operatorname{Cov}_{G_{N,L,s},t}(\sigma_x\sigma_y,\sigma_z)
\le C M(t)(1+r)^2.
\tag{IC14}
\]

Take h_0 small enough that P(h_0)<=1. Since r(t)<=2P(t)^(-1/6) for 0<t<=h_0 and dP/dt=M(t), integration proves the actual uniform estimate

\[
\boxed{
0\le\mathscr E_{N,L}(h)-\mathscr T_{N,L}(h)
=\mathscr N_{N,L}(h)
\le C\int_0^h M(t)P(t)^{-1/3}\,dt
\le C P(h)^{2/3}.
}
\tag{IC15}
\]

The constants do not depend on N,L or the weakening parameter. If r(t) exceeds the graph diameter, all insertions are near and the far contribution is zero. This handles the small-t endpoint at each finite volume; no condition comparing L to P(t)^(-1/3) is silently used.

More generally, choosing r(t)=ceil(P(t)^(-alpha)), with 0<alpha<1/2, gives a paid near contribution at most C_alpha P(h)^(1-2alpha). The choice alpha=1/6 is exactly the one matching the required surface exponent 2/3.

The far contribution in (IC15) has the explicit representation

\[
\begin{aligned}
\mathscr T_{N,L}(h)
=\frac1{b_{N,L}}\int_0^1ds\int_0^hdt
\sum_{e=\{x,y\}}\sum_{z\notin N_e(r(t))}
\bigl[&m_y C(x,z)a_{G_{N,L,s},t}(x,z;y)\\
 &+m_x C(y,z)a_{G_{N,L,s},t}(y,z;x)\bigr].
\end{aligned}
\tag{IC16}
\]

All means, covariances, and current laws in this formula are those of G_(N,L,s) at field t. In particular its cavity magnetizations are not replaced by the homogeneous endpoint energy response. The integral is finite: directly from (IC13) and the old GHS bound, T<=E<=M(h)^2. The stronger envelope used next need not be integrable unless its stated condition is supplied.

## 5. A geometric estimate that would bound the entire cut cost

For an oriented crossing bond x to y, define

\[
\delta_{s,e,x}(r,t)
=\sup_{\substack{z\notin N_e(r)\\ C(x,z)>0}}
       a_{G_{N,L,s},t}(x,z;y),
\tag{IC17}
\]

with supremum zero if the index set is empty. Define delta_(s,e,y) by reversing x,y. These numbers lie in [0,1]. The combined interface quantity is

\[
\boxed{
\Gamma_{N,L}(r,t)=\frac1{2b_{N,L}}\int_0^1
\sum_{e=\{x,y\}}m_x(s,t)m_y(s,t)
     [\delta_{s,e,x}(r,t)+\delta_{s,e,y}(r,t)]\,ds.
}
\tag{IC18}
\]

This averages the weakening path before estimating it. It retains small boundary magnetizations where the tiles are weakly coupled, and small survival probabilities where a source-current cluster strongly obstructs a second magnetic connection. A supremum over all s, or substitution of M(t)^2 for the whole product before this averaging, would discard the first mechanism.

Let chi_x(s,t)=sum_z C_(s,t)(x,z)=partial_t m_x(s,t). Finite-graph GHS concavity gives t chi_x(s,t)<=m_x(s,t). Hence (IC16)--(IC18) imply

\[
\mathscr T_{N,L}(h)
\le 2\int_0^h\frac{\Gamma_{N,L}(r(t),t)}t\,dt.
\tag{IC19}
\]

The right side may be infinite without a further estimate; finiteness is not inferred from M(t)->0 alone.

Here is one precise sufficient condition, stated at finite volume to avoid an unsupported interchange of a limsup and the field integral:

> There exist L_0,h_0,C_* such that, for every N>=2, L>=L_0, and 0<t<=h_0,
> \[
> \Gamma_{N,L}(\lceil P(t)^{-1/6}\rceil,t)
> \le C_*P(t)^{2/3}.
> \tag{IC20}
> \]

This is a condition on the deletion-survival experiment (IC5), (IC8), averaged on the specified weakened graphs. It is not established here. Its field range includes t with pressure length larger than L; that range cannot be dropped merely because the eventual target box satisfies L>=P(h)^(-1/3).

Convexity gives P(t)<=tP(h)/h for t<=h, so

\[
\int_0^h\frac{P(t)^{2/3}}t\,dt\le\frac32P(h)^{2/3}.
\]

Consequently (IC15), (IC19), and (IC20) would give

\[
\boxed{
\mathscr E_{N,L}(h)\le (C+3C_*)P(h)^{2/3},
\qquad
P(h)-\frac{F_{B_L}^{\rm free}(h)}{L^3}
\le\frac{C'P(h)^{2/3}}L.
}
\tag{IC21}
\]

This bounds the total interface cost. Therefore it also bounds BR's collective interface limsup, under that note's positive decomposition, and makes a separate BR22 estimate unnecessary for pressure localization. The derivation of (IC21) itself requires only scalar GKS/GHS and current switching, with no adopted signed covariance comparison.

Taking L=ceil(q P(h)^(-1/3)) with fixed q sufficiently large gives F_(B_L)^free(h)>=L^3P(h)/2. Restoring exterior bonds and using directional GHS then yield

\[
h^2\operatorname{Var}_\mu S_{B_L}
\ge 2F_{B_L}(h)\ge L^3P(h).
\tag{IC22}
\]

At h=b(a), a fixed positive smooth bump dominating a physical box of side q inherits a nonzero uniform variance. Thus the implication to pressure-family noncollapse is complete if (IC20) is proved.

## 6. A more concrete survival-rate criterion and its pressure cost

One way to prove (IC20), distinct from directly bounding an energy increment, would be a geometric estimate of the form

\[
\Gamma_{N,L}(r,t)\le
C M(t)^2(1+r)^{-\theta}
\quad\left(1\le r\le\lceil P(t)^{-1/6}\rceil\right),
\tag{IC23}
\]

uniformly on the same finite graphs and field range. The upper cutoff on r is essential: a fixed positive field does not justify an arbitrary-distance survival decay. At the endpoint radius, (IC23) gives

\[
\Gamma_{N,L}(r(t),t)\le C M(t)^2P(t)^{\theta/6}.
\tag{IC24}
\]

For 0<=theta<=4, a sufficient additional scalar condition is therefore

\[
M(t)^2\le C P(t)^{(4-\theta)/6}.
\tag{IC25}
\]

These are sufficient conditions, not asserted properties of the model. Their separation is useful: (IC23) is a current/FK survival estimate with an explicit mesoscopic range, while (IC25) is an actual pressure/magnetization comparison.

For example theta=2 requires M(t)^2<=C P(t)^(1/3). The concrete pressure upper bound P(t)<=C t^(6/5) would suffice, because GHS gives M(t)<=2P(t)/t and hence M(t)^2/P(t)^(1/3)<=4P(t)^(5/3)/t^2. Neither this pressure upper bound nor the quadratic survival estimate is assumed to be paid by earlier notes. With theta=4, (IC25) follows simply from M<=1, but the required geometric estimate is stronger.

The formulation allows the attenuation of m_x m_y on weak interfaces to help the averaged estimate (IC23); it does not require a separate uniform survival exponent at every bond and every s. This is relevant near s=0, where disconnected finite tiles can have a survival ratio of order one while their magnetizations are much smaller than M(t).

## 7. An obstruction to a tempting shortcut

Replacing the deleted-domain magnetization in (IC5) by t times its full zero-field susceptibility is generally unhelpful. Even when T is a finite set, deleting T from the infinite critical lattice does not make the susceptibility of a vertex in its infinite component finite. One finite-energy FK justification is to surround T and the chosen vertex by a fixed box, then force open a finite tree in the undeleted graph connecting that vertex to every vertex of a slightly larger boundary shell. Such a tree exists because the vertex belongs to the infinite component and the outer shell is connected. Its probability is bounded below by a positive constant independent of the distant test vertex. Conditional on the tree, the exterior sees a wired shell, which dominates the exterior wiring of the undeleted original model. Thus the deleted-domain connection probabilities dominate a fixed positive multiple of the corresponding full-lattice probabilities, and their sum still diverges. This argument can first be made in finite FK boxes and then exhausted. A random finite hole is therefore not automatically a positive mass perturbation.

The positive-field deletion quantity in (IC5) avoids that invalid substitution. It asks whether a magnetic connection survives a random extended obstacle, with its actual field scale and its current conditioning retained. Likewise, the zero-field homogeneous mixing estimates from current-pressure and pressure-adaptive-scale do not prove (IC20) or (IC23): these graphs have weakened interfaces, their currents include a ghost, and the needed event is deletion-survival of a magnetic connection.

The completed actual-model advances in this note are the exact current/cavity identity (IC6), the averaged cut representation (IC12), and the unconditional target-scale near-insertion bound (IC15). The remaining far contribution has been isolated as the specific positive geometric budget (IC16)--(IC18). A uniform upper bound for that budget remains the open step; the note does not claim that summing interface bonds alone supplies it.
