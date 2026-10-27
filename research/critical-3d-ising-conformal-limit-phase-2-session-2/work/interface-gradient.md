# A public switching bound for the integrated interface gradient

Date: 2026-10-27. Forward continuation from main
c2e894f5e02b5b57601a2571180929ef1dd008fd. The complete ENTRY.md was
read. This note derives a new estimate on the actual cutting path
of [bond-response.md](bond-response.md); it does not audit earlier
proofs or claim literature novelty.

The part of BR22 coming from observation sites within normal
distance L of their cut plane is O(log L), after the coupling
interpolation is integrated. This includes all transverse
distances. The proof uses public random-current switching and
GKS, and uses the homogeneous infrared bound only at the
fully restored endpoint. It does not use the adopted signed
Loewner comparison.

The full unweighted normal tail remains open. A weighted
all-space theorem and a precise coupling-derivative allocation
criterion below identify what is still needed for BR22.

## 1. Keep the actual finite cutting geometry

Let T=NL, N>=3, and work on the three-dimensional torus of side T.
As in BR14--BR20, split it into cubes of side L. Let C_(N,L) be
the 3N T^2 crossing bonds. Their couplings are s beta_c,
0<=s<=1, and every other nearest-neighbor coupling is beta_c.
The external field is zero. Write G_s for this finite covariance.

The cut bonds form 3N coordinate planes. For a plane P normal
to coordinate j, reflection theta_P through P preserves every
coupling along the entire path. A bond e={x,y} in P has
y=theta_P x. Set q_e=delta_x-delta_y.

For z on the torus let n_P(z) be its normal depth from P:
the circular graph distance of z_j from the two layers of
vertices incident to P. Thus n_P=0 on those two layers.
For any nonnegative weight w on the nonnegative integers define

\[
\mathscr V_{N,L}[w]
=\frac1{3NT^2}\int_0^1
\sum_{e\in C_{N,L}}\sum_z
w(n_{P_e}(z))\,|(G_sq_e)(z)|^2\,ds.
\tag{IG1}
\]

In particular mathscr V_(N,L)[1] is exactly BR20. No
interpolation graph or order of limits has been changed.

The homogeneous critical infinite-state two-point function is
denoted G. The public endpoint inputs are critical uniqueness
and the existing pointwise infrared estimate

\[
G(x)\le\frac{C}{1+|x|}.
\tag{IG2}
\]

For the four-point input use the finite-graph switching identity
recorded as CP20 of [current-pressure.md](current-pressure.md).
Its primary source is Aizenman--Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
Section 3.2, equation (3.11), together with its finite-volume
switching formulation in Section 3.1. Those displayed identities
were read. Their use here is a finite ferromagnetic graph fact,
not an import of that paper's four-dimensional scaling theorem.

## 2. A reflected square is paid by a bond derivative

Consider any finite zero-field ferromagnetic graph with a
reflection theta, and an edge e={x,theta x} whose endpoints are
exchanged by theta. For another site z, put

\[
a=G(z,x)=G(\theta z,\theta x),\qquad
b=G(z,\theta x)=G(\theta z,x).
\]

Differentiating with respect to the dimensionless coupling J_e
on this one edge gives

\[
\partial_{J_e}G(z,\theta z)
=a^2+b^2+U_4(z,\theta z,x,\theta x).
\tag{IG3}
\]

The zero-field current identity, applied to each pairing,
implies

\[
0\le-U_4(u,v,x,y)
\le2\min\{G(u,v)G(x,y),G(u,x)G(v,y),G(u,y)G(v,x)\}.
\tag{IG4}
\]

Thus at the reflected configuration,

\[
\boxed{
\partial_{J_e}G(z,\theta z)
\ge |a^2-b^2|
\ge(a-b)^2
=|(Gq_e)(z)|^2.
}
\tag{IG5}
\]

All quantities in (IG5) are on the same graph at the same
couplings. No monotonicity of a signed covariance form is used.
Coincident spin labels satisfy the same inequality by the
elementary identities sigma_x^2=1; for example z=x gives
1-G(x,theta x)^2>=(1-G(x,theta x))^2. If z is fixed by theta,
both sides in the last bound are zero.

### Allocated versus total coupling derivative

Apply (IG5) to the cutting graph at each fixed s. GKS says that
every derivative partial_(J_f) G_s(z,theta_P z) is nonnegative,
including derivatives for cut bonds f outside P. Consequently

\[
\sum_{e\in P}|(G_sq_e)(z)|^2
\le
\sum_{e\in P}\partial_{J_e}G_s(z,\theta_Pz)
\le \frac1{\beta_c}\frac{d}{ds}G_s(z,\theta_Pz).
\tag{IG6}
\]

The first sum of derivatives is allocated to one specified
plane. The last derivative follows the full simultaneous
interpolation of every cut bond. These are an inequality,
not an equality.

Integrating gives the central finite-volume estimate:

\[
\boxed{
\int_0^1\sum_{e\in P}|(G_sq_e)(z)|^2\,ds
\le\frac{
G_1(z,\theta_Pz)-G_0(z,\theta_Pz)}{\beta_c}
\le\frac{G_1(z,\theta_Pz)}{\beta_c}.
}
\tag{IG7}
\]

At s=1 the graph is the full critical torus. The nonnegative
s=0 term has simply been discarded. In particular the proof
does not require it to vanish; an odd number of tiles can
have a reflected tile at the opposite side of the torus.

The same argument also bounds the stronger integral with
|G_s(z,x)^2-G_s(z,theta_Px)^2| replacing the squared
difference in (IG7).

## 3. Normal windows cost only a logarithm

For a fixed plane P, multiply (IG7) by w(n_P(z)), sum z,
and divide by its T^2 bonds. At the restored endpoint,
translation invariance makes G_1(z,theta_Pz) depend only on
the normal coordinate. Averaging over the 3N cut planes gives
the exact finite-volume upper bound

\[
\mathscr V_{N,L}[w]
\le\frac1{\beta_c}
\sum_{t\in\mathbb Z/T\mathbb Z}
w(n(t))\,G_T^{\rm per}((2t+1)e_1).
\tag{IG8}
\]

Here a representative cut plane lies between coordinates -1
and 0, and n(t) is its circular depth. The argument (2t+1)e_1
is understood modulo T. This formula also retains any
finite-volume zero-mode contribution; no uniform torus
infrared estimate has been assumed.

For fixed R and all sufficiently large N, the depths
0,...,R occur in two layers each. Critical uniqueness gives
the local torus limit at every one of those separations.
Therefore (IG2) and (IG8) imply

\[
\boxed{
\limsup_{N\to\infty}
\mathscr V_{N,L}[\mathbf1_{\{n\le R\}}]
\le\frac2{\beta_c}\sum_{n=0}^R G((2n+1)e_1)
\le C\log(2+R).
}
\tag{IG9}
\]

The constant is independent of L and R. The order is to fix
L,R, take the thermodynamic limsup, and then choose R as a
function of L. In particular,

\[
\boxed{
\limsup_{N\to\infty}
\mathscr V_{N,L}[\mathbf1_{\{n\le L\}}]
\le C\log(2+L)=o(L).
}
\tag{IG10}
\]

This controls the full transverse plane, not merely an
L-sized ball around the source bond. It uses the integration
in s; it is not obtained by replacing every weakened G_s
with the homogeneous endpoint in a signed gradient.

Likewise every dyadic normal window has a bounded budget:

\[
\limsup_{N\to\infty}
\mathscr V_{N,L}[\mathbf1_{\{R<n\le2R\}}]\le C,
\qquad R\ge1.
\tag{IG11}
\]

The bound in (IG11) cannot be summed over infinitely many
windows without a further estimate.

## 4. A weighted all-space theorem with the torus limsup retained

For every nonnegative summable w, the full right side of
(IG8) has a limit. To see this, first keep finitely many
depths and use local torus convergence. The remaining terms
are bounded by 2 sum_(n>R) w(n), since 0<=G_T^per<=1.
Thus

\[
\boxed{
\limsup_{N\to\infty}\mathscr V_{N,L}[w]
\le\frac2{\beta_c}\sum_{n\ge0}w(n)G((2n+1)e_1)
\le C\sum_{n\ge0}\frac{w(n)}{1+n}.
}
\tag{IG12}
\]

This passage does not exchange the thermodynamic limit with
an unweighted infinite normal sum. Summability of w pays
both the distant layers and those close to the reflection's
opposite fixed plane.

Take

\[
w_{L,\eta}(n)=(1+n/L)^{-\eta},\qquad \eta>1.
\]

Splitting the last series in (IG12) at n=L proves

\[
\boxed{
\limsup_{N\to\infty}\mathscr V_{N,L}[w_{L,\eta}]
\le C_\eta\log(2+L).
}
\tag{IG13}
\]

### The infinite periodic graph is a separate statement

For each fixed L,s, the infinite weakened periodic graph has
a unique zero-field Gibbs state. Its plus magnetization is
bounded by the full critical plus magnetization, which is
zero; the usual ferromagnetic monotone coupling then equates
its plus and minus states. Denote its covariance by G_(L,s).

There is consequently an infinite-graph gradient budget,
averaged over the L^2 bonds in one fundamental cell of a
specified interface, with the sum over all observation sites.
Call it mathscr V_L^infinity[w]. First pass to this graph for
finite source/observation sets using local convergence and
Fatou, then exhaust those sets. Formula (IG9) survives for
every finite normal window. Monotone convergence in that
window therefore proves

\[
\mathscr V_L^\infty[w]
\le\frac2{\beta_c}\sum_{n\ge0}w(n)G((2n+1)e_1)
\tag{IG14}
\]

for every nonnegative w for which the right side is finite.
In particular (IG14) permits w_(L,eta) with any eta>0.

That relaxation of eta does not identify
mathscr V_L^infinity[1] with limsup_N mathscr V_(N,L)[1].
Possible loss to arbitrarily distant observation sites must
still be paid for the original BR22.

## 5. BR22 is now a far-normal-tail question

Keep the original finite-torus definition and put

\[
\mathscr T_L(R)
=\limsup_{N\to\infty}
\mathscr V_{N,L}[\mathbf1_{\{n>R\}}],
\qquad
\overline{\mathscr V}_L
=\limsup_{N\to\infty}\mathscr V_{N,L}[1].
\tag{IG15}
\]

Splitting the nonnegative sum and using (IG9) gives

\[
\boxed{
\mathscr T_L(R)\le\overline{\mathscr V}_L
\le C\log(2+R)+\mathscr T_L(R).
}
\tag{IG16}
\]

In particular the original condition BR22 is equivalent to

\[
\boxed{\mathscr T_L(L)=o(L).}
\tag{IG17}
\]

More generally it suffices to find R_L with log(2+R_L)=o(L)
and mathscr T_L(R_L)=o(L). All transverse distances within
the normal window have already been included in the paid
part.

Combining (IG16) with the finite-resolvent bound BR21 also
gives the explicit magnetic interface estimate

\[
\overline{\mathscr A}_L(h)
\le \frac{d(h)}2
\left[C\log(2+L)+\mathscr T_L(L)\right].
\tag{IG18}
\]

Thus the contribution from the paid window has relative
pressure cost O(log L/L), uniformly as h tends to zero.
The remaining obstruction for that explicit term is the
far-normal gradient tail, not the original O(L) estimate
from the free-box endpoint.

## 6. A concrete coupling-response allocation criterion

The proof supplies a way to state a sufficient far-tail
estimate without postulating an infrared bound for G_s.
For a plane P and site z, define at each finite N,L

\[
\begin{aligned}
g_z(s)&=G_s(z,\theta_Pz),\\
D_{P,z}(s)&=\sum_{e\in P}\partial_{J_e}g_z(s),\\
D_{C,z}(s)&=\sum_{e\in C_{N,L}}\partial_{J_e}g_z(s),
\qquad g_z'(s)=\beta_c D_{C,z}(s).
\end{aligned}
\tag{IG19}
\]

All derivatives in (IG19) are nonnegative. Let Delta g_z
=g_z(1)-g_z(0). For Delta g_z>0 set

\[
\alpha_{N,L,P,z}
=\frac{\beta_c\int_0^1D_{P,z}(s)\,ds}{\Delta g_z}
=\frac1{\Delta g_z}\int_0^1
\frac{D_{P,z}(s)}{D_{C,z}(s)}\,dg_z(s),
\tag{IG20}
\]

with zero ratios where D_(C,z)=0. Set alpha=0 if Delta g_z=0.
Then 0<=alpha<=1. It is the fraction of the mirror-correlation
response allocated to this particular plane, averaged in the
positive response measure dg_z.

The stronger form of (IG7) is

\[
\int_0^1\sum_{e\in P}|(G_sq_e)(z)|^2\,ds
\le \frac{\alpha_{N,L,P,z}}{\beta_c}\,\Delta g_z.
\tag{IG21}
\]

Consequently the following is a sufficient actual-model
estimate for the full BR22. Suppose there exist C and eta>1,
independent of L and all sufficiently large N, such that

\[
\boxed{
\alpha_{N,L,P,z}
\le C(1+n_P(z)/L)^{-\eta}
}
\tag{IG22}
\]

for every cut plane P and observation site z. Substitute
(IG22) in (IG21), discard g_z(0)>=0, and apply the same
summable-weight passage as in Section 4. One obtains

\[
\overline{\mathscr V}_L\le C_\eta\log(2+L),
\tag{IG23}
\]

which pays BR22 and makes the explicit part in BR19
negligible relative to bulk pressure.

Condition (IG22) is not proved here. Counting intervening
cut planes alone does not bound their separate shares of a
correlation derivative. A current or interface estimate
must show that a distant single plane cannot retain too
large a share of the total simultaneous response. The
power eta>1 is sufficient for the finite-torus passage
without assuming a rate for its zero mode; on the separate
infinite graph any positive power would be summable after
using (IG2).

## 7. Status

The new paid results are the reflected bond derivative
inequality (IG5), the finite simultaneous-path budget
(IG7), the O(log L) normal-window estimate (IG10), and the
weighted torus-limsup theorem (IG12)--(IG13). Their signs
come from public switching and GKS, without the signed
Loewner adoption used elsewhere for inverse covariance.

The full unweighted BR22 is not proved. It has been reduced
to the far-normal residual (IG17), with the more structural
coupling-allocation estimate (IG22) as a sufficient route.
Even proving BR22 would still leave the separate collective
interface bound BR23, or an alternative direct estimate of
the complete cutting cost. The original conformal-limit
goal remains open.
