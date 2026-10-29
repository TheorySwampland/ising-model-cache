# A local dense-block chart under arbitrary far positive reweighting

Date: 2026-10-29 (UTC). Forward derivation after the 3d11196 batch.
The complete ENTRY and repository guide were reread. This note
develops a new geometric cut; it does not independently audit the
original bad-flag or separator inputs.

## 1. What becomes local

BRD controls the actual retained and composite bad density when the
finite tilt volume is comparable to the observation volume. Here
a raw nearest-neighbor Markov cut removes the total far volume from
the estimate. The price is an explicit surface energy, so the new
uniformly rare events are **dense bad blocks of sufficiently large
side L**, rather than individual bad cells.

The block estimate holds conditional on every raw exterior. It
therefore gives joint block tails, exponential connected dense-block
counts, and exceptional-field deletion under arbitrary finite far
reweighting or any compatible infinite Gibbs state. The coefficients
must have a fixed local range so that factors outside the cut really
cancel. No conditional original-law rarity is assumed; the original
unconditional joint tail is used only after paying the cut energy.

Keep the original zero-source flags b_x and c_x from BPC, its balanced
choice delta=sqrt(q), and d_x=c_x vee b_x. Write
\[
 r=\delta e^{\epsilon+\eta}=Q_{\rm ret}^8,\qquad
 r_d=2r-r^2<1,\qquad
 c_2=\log[1+q(e^{2U}-1)]\le(e^{2U}-1)r^2.
 \tag{BRL1}
\]
Here q is BPC3's original joint b-flag parameter, epsilon and eta
are the original localization errors, and U is a fixed amplitude
cap. All spins, flags and energies below refer to the same chart.

## 2. Full raw supports and the actual local specification

Let m=n+1 and use the ownership cubes of all original lattice sites
\[
 C_x=mx+\{0,\ldots,m-1\}^3,\qquad
 C_B=\bigcup_{x\in B}C_x.
 \tag{BRL2}
\]
These include both the retained interiors and separator sites.
Choose a fixed integer R_0>=1 so that b_x, c_x and the factor
energy F_x are supported on C_(N_R0(x)). Assume
\[
 0\le F_x(\sigma)\le U b_x(\sigma).
 \tag{BRL3}
\]
In particular, F_x=u_x(tau)b_x with
0<=u_x(tau)<=U 1_G(tau) is allowed if u_x has that local range.
Constant amplitudes on the BPC good chart have a fixed such range.
More general complete local energies satisfying BRL3 are allowed
for this probability theorem. A coefficient depending on unboundedly
distant retained spins is outside its scope.

For a finite factor set Lambda, retain exactly
\[
 W_\Lambda=\exp\!\left(\sum_{x\in\Lambda}F_x\right),\qquad
 \mu_\Lambda^+=W_\Lambda\mu/\mu(W_\Lambda),
 \tag{BRL4}
\]
where mu is the original critical nearest-neighbor Ising state.
Its retained marginal is the actual marginal of BRL4. The theorem
also permits a locally finite infinite collection of these factors:
in a finite raw region Omega, the conditional specification includes
exactly the F_x whose supports meet Omega, and the original Ising
bonds meeting Omega. This is a bounded finite-range specification.
Write it as gamma_(Omega,+)^xi for raw exterior xi. Factors omitted
from a collection may simply be set to zero.

## 3. Exact cancellation and the finite-energy comparison

Let A be a coarse cube of side L. Take the raw buffer and internal
factor set
\[
 \Omega=C_{N_{R_0}(A)},\qquad I=\Lambda\cap A.
 \tag{BRL5}
\]
For the infinite factor field take I=A, allowing zero energies.
All target flags in A and all factors in I are supported in Omega.
Every factor centered outside N_(2R0)(A) is independent of the raw
spins in Omega. Conditional on xi, their product cancels between
the numerator and denominator of the actual conditional law.

The remaining crossing factors have centers in
N_(2R0)(A) minus A. Their product W_cross satisfies
\[
 1\le W_{\rm cross}\le e^{U N_{\rm cross}},\qquad
 N_{\rm cross}\le(L+4R_0)^3-L^3.
 \tag{BRL6}
\]
This includes every factor that can cross the cut, even when its
retained coefficient changes with the inside spins.

Let gamma_Omega^xi be the original Ising conditional law and let
gamma_(Omega,I)^xi be its normalization after inserting W_I. For
two raw exterior assignments xi and xi', their common internal
energies and W_I cancel from the density ratio. The remaining
energy difference has oscillation at most
4 beta_c |partial_e Omega|. Therefore, for every nonnegative
Omega-measurable H,
\[
 \gamma_{\Omega,I}^{\xi}(H)
 \le e^{4\beta_c|\partial_e\Omega|}
                 \gamma_{\Omega,I}^{\xi'}(H).
 \tag{BRL7}
\]
Indeed each boundary edge contributes
beta_c sigma_i(xi_j-xi'_j), whose oscillation is at most 4 beta_c;
normalizing a positive weight costs its oscillation, not a lower
bound on the probability of H.

The exact global finite-tilt law mu_I^+=W_I mu/mu(W_I) is a mixture
of gamma_(Omega,I)^xi' with its actual exterior distribution. This
follows from the original raw-spin DLR identity. Integrating BRL7
over that mixture, and using BRL6 in the actual conditional law,
gives the geometric-cut estimate
\[
 \boxed{
 \gamma_{\Omega,+}^{\xi}(H)
 \le e^{B_{L,n}}\mu_I^+(H),\qquad H\ge0,
 }
 \tag{BRL8}
\]
where
\[
 \begin{split}
 B_{L,n}&=24\beta_c m^2(L+2R_0)^2
                  +U\big[(L+4R_0)^3-L^3\big],\\
 B_{L,n}&\le C_nL^2,\qquad
 C_n=96\beta_c m^2+52UR_0,\qquad L\ge2R_0.
 \end{split}
 \tag{BRL9}
\]
There are exactly 6[m(L+2R0)]^2 original bonds crossing the raw
cube. The second inequality follows by expanding the cubic
difference and using R0<=L/2. The near positive factors cost U
per crossing factor, since their conditional normalizer is at
least one. No far partition function remains in BRL8.

This proof applies to every exterior assignment in the finite
specification. It also applies after conditioning any compatible
Gibbs state on that exterior. It has not replaced the original
critical retained interaction by an independent or mixing law.

## 4. A quantitative uniform conditional block tail

The original-law one-color estimates in BRD10 and BRD20 imply
\[
 \mu\exp\!\left(t\sum_{x\in A}h_x\right)
 \le(1-s+se^{8t})^{|A|/8},\quad t\ge0,\qquad
 (h,s)=(c,r)\ \hbox{or}\ (d,r_d).
 \tag{BRL10}
\]
This uses Holder across eight parity classes, without independence.
Let D(b||s) denote binary relative entropy. For s<=b<=1, the
original count tail is at most exp[-|A|D(b||s)/8]. Independently,
BRL3 and the original joint b-flag tail give
mu(W_I^2)<=exp(c_2|I|), while mu(W_I)>=1. Cauchy--Schwarz hence
gives
\[
 \mu_I^+\!\left(\sum_{x\in A}h_x\ge bL^3\right)
 \le\exp\!\left(\tfrac12c_2|I|-\tfrac1{16}L^3D(b\Vert s)\right).
 \tag{BRL11}
\]
There is no requirement that A lie in I; in fact |I|<=L^3. Thus
define
\[
 J_s(b)=\tfrac1{16}D(b\Vert s)-\tfrac12c_2,\qquad
 p_L(s,b)=\min\{1,\exp[B_{L,n}-L^3J_s(b)]\}.
 \tag{BRL12}
\]
For every exterior xi and every finite or infinite allowed factor
field, the actual conditional law satisfies
\[
 \boxed{
 \gamma_{\Omega,+}^{\xi}\!\left(
        \sum_{x\in A}h_x\ge bL^3\right)\le p_L(s,b).
 }
 \tag{BRL13}
\]
It is uniform in the number, arrangement and amplitude choices of
all far factors. In particular it applies to their separately
normalized actual retained marginal when h=c.

If J_s(b)>0, L>=2R0 and L>=2C_n/J_s(b), then
p_L(s,b)<=exp[-J_s(b)L^3/2]. For fixed n and U, every b with
D(b||s)>8c_2 therefore gives a nontrivial local chart once L is
large enough. The surface penalty is substantive: this is not an
assertion of uniformly rare individual flags under raw pinning.

## 5. Joint conditional blocks and connected dense-block counts

Tile coarse space by A_z=Lz+{0,...,L-1}^3 and let
Omega_z=C_(N_R0(A_z)). Set
E_z={sum_(x in A_z)h_x>=bL^3} and p=p_L(s,b). Assume L>=2R0.
Color the block indices z modulo two in each coordinate. Buffers
Omega_z of distinct blocks in one color are disjoint.

For a finite set D of block indices put
U_D=union_(z in D)Omega_z. The full conditional specification on
U_D obeys, for every raw exterior xi,
\[
 \boxed{
 \gamma_{U_D,+}^{\xi}\!\left(\bigcap_{z\in D}E_z\right)
 \le p^{\lceil|D|/8\rceil}\le p^{|D|/8}.
 }
 \tag{BRL14}
\]
For the proof, retain a largest parity subclass D_0. Its events
have disjoint raw buffers. Inside gamma_(U_D,+)^xi, condition on
the complement of one such buffer. Every other event from D_0 is
measurable there, and the remaining single-buffer conditional
kernel is precisely gamma_(Omega_z,+) with that complete exterior.
BRL13 bounds its probability by p for every such exterior.
Iterating gives p^|D0|. Dropping the other events proves BRL14.
This is conditional iteration, not independent block sampling.

Any actual finite tilted law or compatible infinite Gibbs state
inherits BRL14 after averaging its raw U_D exterior. The same
statement remains true conditional on that exterior, including
retained data measurable there. The whole union U_D may contain
overlapping buffers from different colors; no disjointness of
those unselected buffers is needed.

On the 26-neighbor graph of block indices, a rooted connected set
of k blocks has at most 676^(k-1) possible shapes. Let C(0) be the
connected component of dense blocks containing the origin, empty
when E_0 fails. With q_L=p^(1/8),
\[
 \boxed{
 \Pr\{|C(0)|\ge k\}
 \le q_L(676q_L)^{k-1},\qquad k\ge1.
 }
 \tag{BRL15}
\]
Any component of size at least k contains a rooted connected
k-subset, so no sum over larger shapes is needed. When 676q_L<1,
there are almost surely no infinite dense-block components. Under
the criterion after BRL13, it suffices that
J_s(b)L^3>16 log 676. The result is uniform in total far tilt volume.

## 6. A shrinking physical scale without a total-volume restriction

Use the composite choice (h,s)=(d,r_d). Let the microscopic spacing
a tend to zero, and take a dyadic n comparable to a^{-zeta}, with
the original balanced threshold K_n=kappa log n+O(1). BRD23 gives
\[
 p_c=\kappa/1024,\qquad
 r_d=a^{\zeta p_c+o(1)},\qquad c_2=O_U(r_d^2).
 \tag{BRL16}
\]
Keep U and the raw coarse support radius R0 fixed. For a proposed
field exponent 0<=Delta_phi<1, choose vartheta>0 and put
d=Delta_phi+vartheta. Choose zeta and lambda with
\[
 \boxed{
 \zeta p_c>d,\qquad 3\zeta+d<1,\qquad
 2\zeta+d<\lambda<1-\zeta.
 }
 \tag{BRL17}
\]
Such a choice exists for every Delta_phi<1 if kappa is sufficiently
large: first choose Delta_phi<d<1, then p_c>3d/(1-d), and choose
d/p_c<zeta<(1-d)/3. Now take
\[
 L_a=\lceil a^{-\lambda}\rceil,\qquad b_a=a^d,
 \qquad \ell_a=a m L_a\asymp a^{1-\zeta-\lambda}\longrightarrow0.
 \tag{BRL18}
\]
The enlarged raw buffer also has physical diameter tending to zero.

Since b_a/r_d tends to infinity, the inequality
D(b||s)>=b log(b/s)-b gives
J_(r_d)(b_a)>=c b_a log(1/a) for small a. Moreover,
\[
 \frac{B_{L_a,n}}{L_a^3 b_a\log(1/a)}
 \le C\frac{n^2+UR_0}{L_a b_a\log(1/a)}\longrightarrow0.
 \tag{BRL19}
\]
The strict inequality lambda>2zeta+d pays the original raw cut,
not only its crossing insertions. Hence uniformly over every far
factor field and every compatible Gibbs state,
\[
 \boxed{
 \Pr(E_z)\le p_a:=
 \exp[-c a^{-(3\lambda-d)}\log(1/a)]
 }
 \tag{BRL20}
\]
for all small a. Here 3lambda-d>0. The same bound holds conditional
on the full raw exterior of the corresponding block buffer.

Let f be bounded and supported in a fixed physical box. The number
N_a(f) of L_a-blocks meeting that box is at most
C_f(1+ell_a^{-3}). Therefore the probability that any such block
is dense is at most N_a(f)p_a, which beats every power of a.

The original composite exceptional contribution is
\[
 \Phi_a^{\rm bad}(f)=c_*a^{3-\Delta_\phi}
     \sum_x d_x\sum_{i\in C_x}\sigma_i f(ai).
 \tag{BRL21}
\]
On the event that all observation blocks are nondense, their total
bad-cell fraction is at most b_a. Ownership avoids multiple counting,
and a^3m^3 L_a^3 N_a(f)=O_f(1), so
|Phi_a^bad(f)|<=C_f a^{-Delta_phi}b_a=C_f a^vartheta.
Everywhere it is at most C_f a^{-Delta_phi}. Consequently for
each fixed 1<=k<infinity,
\[
 \boxed{
 \sup_{\text{allowed actual laws}}
 \mathbb E|\Phi_a^{\rm bad}(f)|^k
 \le C_{f,k}a^{k\vartheta}
       +C_{f,k}a^{-k\Delta_\phi}N_a(f)p_a
 \longrightarrow0.
 }
 \tag{BRL22}
\]
The supremum includes arbitrary finite far positive reweighting,
with no comparison between its total volume and the observation
volume, and any infinite Gibbs state of an allowed local factor
field. It also includes arbitrary raw boundaries for finite
specifications containing the observation block buffers.

If one instead deletes all original spins in entire dense blocks,
the corresponding field difference vanishes off the same rare
union event and satisfies BRL22 without its first term. Finite
vectors of compact tests are covered by the same argument. Full
and deleted vectors share their subsequential distributional limits
whenever these exist. Transfer of full polynomial moments requires
appropriate uniform moments of the undeleted fields.

For good-chart products additionally satisfying BPG/BNR, the common
regime can impose kappa>16384. BRL17 already gives zeta<1/3, hence
the BNR condition zeta<3/5. Thus its centered hidden-noise deletion
and the present actual-law exceptional deletion can use one power
schedule. Neither conclusion removes the retained conditional mean.

## 7. Scope of the new locality

The theorem controls dense coarse blocks and connected unions of
such blocks. It does not give an exponential component tail for
the original cell flags c_x or d_x. A one-cell-thick path can cross
every L-block while occupying only order L cells in each block;
its fraction is order L^{-2}. In BRL17--BRL18, b_a L_a^2 tends to
infinity, so such a path can pass through blocks that are all
nondense. A thin-path theorem would require an additional estimate
that pays thin raw interfaces or retained conditional propagation.

The global factor specification can have multiple Gibbs states.
BRL13--BRL22 hold for each; they assert neither full-law uniqueness
nor contraction of the original critical retained model. They do
not redefine flags under a source or presume sourced rarity. The
locality assumption on F_x and the original boundary-energy cost
are essential to the exact geometric cut.

## Source and derivation record

* [balaban-posterior-chart.md](balaban-posterior-chart.md),
  BPC2--BPC12 and BPC19--BPC22: original zero-source flags, their
  finite raw support, exact retained disintegration and joint tails.
* [balaban-retained-density.md](balaban-retained-density.md),
  BRD10, BRD14, BRD20--BRD23: color-preserving count moments,
  original-law second-moment budget, composite density parameter
  and the balanced threshold exponent.
* [balaban-core-localization.md](balaban-core-localization.md):
  ownership and finite-patch geometry; the raw nearest-neighbor
  Ising DLR identity is used before any separator integration.
* [balaban-nonlinear-response.md](balaban-nonlinear-response.md),
  BNR30--BNR36: the separate centered hidden-noise result used
  only for the common-regime observation following BRL22.

The raw cut with its explicit surface and crossing-factor costs,
uniform conditional dense-block law, joint buffered-block bound,
connected count and unrestricted-far-volume field deletion are
derived here. The original unconditional tail retains its source
provenance; it has not been assumed after arbitrary raw pinning.
