# Odd surface sources: Gaussian domination and a paid mode budget

Date: 2026-10-27. Forward continuation from main
6dac6b3e2dbe314e1fee6ca8ca0a2b71496d0434. The repository AGENTS.md
and the complete unit ENTRY.md were read. This note is a new
derivation on the actual finite reflection-gluing graphs; it is
not an independent audit or a literature-priority claim.

## 1. What is paid

The finite reflection cuts of [interface-allocation.md](interface-allocation.md)
permit a public Gaussian-domination argument for every odd source
on the active face. If the bridge coupling is J=s beta_c>0 and

\[
\eta_x=\sigma_x-\sigma_{\theta x},\qquad x\in F,
\]

then, under any identical fields on the two reflected halves,

\[
\boxed{\quad
\log E\exp\langle f,\eta\rangle
\le \frac{\|f\|_2^2}{2s\beta_c},
\qquad
\operatorname{Cov}(\eta)\preceq(s\beta_c)^{-1}I.
\quad}
\tag{SMR1}
\]

The finite Fourier calculation below proves this directly. It
does not assign a homogeneous infrared multiplier to a weakened
graph, or require the adopted signed covariance inequality.

For a nonnegative uniform magnetic field, the latter adopted
inequality does make the field-induced loss of odd surface
covariance positive semidefinite. Combining that positivity
with (SMR1) gives two paid pressure allocations.

* On s in [delta,1], any rank-r set of odd surface modes costs
  at most C r log(1/delta)/ell^3 in one finite gluing step.
* Across all s and all dyadic steps ell>=L, a specified collection
  of low tangential modes costs at most C/(L R^2). The collection
  depends explicitly on s; its definition is (SMR17). At
  R=P(h)^(-1/3), this is exactly the target boundary scale
  C P(h)^(2/3)/L.

There is also a paid bound for the constant mode excluded at
very small s:

\[
\boxed{\quad
\mathcal P_L^{0}(h;R)
\le \frac{C}{L^3}
 \log\!\left[1+R^2\min\{M(h)^2,L^{-1}\}\right].
\quad}
\tag{SMR2}
\]

At a fixed physical ratio L/R, this last estimate can retain a
logarithm growing with R. The remaining positive part is
specified by the higher tangential eigenvalues
lambda>s/R^2. No bound on that part is asserted.

These estimates complement the real-space and field-response
allocation of [interface-survival.md](interface-survival.md).
They do not imply pressure-scale noncollapse. In particular a
uniform magnetic source is reflection even, and its influence
on the odd covariance is additional information. Section 7
gives an exact finite-graph example of that distinction.

## 2. A finite Fourier-square proof

Let H and theta H be disjoint identical finite half graphs.
Let F be a set of boundary vertices in H. The only bridges are
{x,theta x}, x in F, with common coupling J>0. Internal
interactions and site fields on the two halves are reflected
copies. For this section the half measures only need positive
weights; their fields need not have one sign.

After integrating each half's interior separately, let nu be
the common probability law of its F-spin vector
tau in {-1,1}^A, where A=|F|. The two boundary vectors have law

\[
\frac{1}{Z_J}\,
 \nu(\tau)\nu(\tau')
 \exp[J\,\tau\cdot\tau'].
\tag{SMR3}
\]

Their difference eta=tau-tau' has mean zero by exchange of the
halves. Since both vectors have squared length A,

\[
e^{J\tau\cdot\tau'}
=e^{JA}\exp[-J\|\tau-\tau'\|_2^2/2].
\]

Define, for a real vector a,

\[
H_\nu(a)
=\sum_{\tau,\tau'}\nu(\tau)\nu(\tau')
 \exp[-J\|\tau-\tau'-a\|_2^2/2].
\]

Completing the square in the actual source gives

\[
E e^{f\cdot\eta}
=\exp[\|f\|_2^2/(2J)]
 \frac{H_\nu(f/J)}{H_\nu(0)}.
\tag{SMR4}
\]

Write phi_nu(k)=sum_tau nu(tau)e^{ik dot tau}. The elementary
Gaussian Fourier formula gives

\[
H_\nu(a)
=(2\pi J)^{-A/2}
 \int_{\mathbb R^A}
 e^{-\|k\|_2^2/(2J)}
 |\phi_\nu(k)|^2\cos(k\cdot a)\,dk.
\tag{SMR5}
\]

The measure multiplying the cosine is nonnegative. Hence
H_nu(a)<=H_nu(0), and (SMR4) proves (SMR1). All integrals are
ordinary finite-dimensional Gaussian integrals; the spin sums
are finite.

For the normalized odd face vector Y=eta/sqrt(2), put

\[
S_{s,h}
=\operatorname{Cov}_{s,h}(Y)
=\tfrac12 Q_F^{\mathsf T}C_{s,h}Q_F,
\quad Q_F e_x=\delta_x-\delta_{\theta x}.
\]

Consequently the exact normalization is

\[
\boxed{\quad
\log E_{s,h}e^{v\cdot Y}
\le\frac{\|v\|_2^2}{4s\beta_c},
\qquad
S_{s,h}\preceq\frac{I}{2s\beta_c}.
\quad}
\tag{SMR6}
\]

For example, Chernoff's inequality yields

\[
\Pr(|v\cdot Y|\ge u)
\le 2\exp[-s\beta_c u^2/\|v\|_2^2],
\qquad
E|v\cdot Y|^{2p}
\le 2p!\left(\frac{\|v\|_2^2}{s\beta_c}\right)^p.
\tag{SMR7}
\]

The bounds are uniform over the half volume, its fields, and
the half-boundary law nu. They are sub-Gaussian bounds, not an
assertion of coefficient-by-coefficient Gaussian moment
domination.

This result is for the unconditioned pair of half measures.
Fixing every pair average
(sigma_x+sigma_(theta x))/2 generally couples the two half
configurations through the conditioning event. The product
nu(tau)nu(tau') in (SMR3) is then lost. Thus (SMR1) is not a
uniform mass bound on every pair-average fiber and does not
remove the obstruction in
[conditional-fluctuation.md](conditional-fluctuation.md),
CF1--CF5 and its subsequent all-zero-record example.

## 3. Actual gluing geometry and the adopted positive split

Retain the rectangles and stages of IA6:

\[
Q_{\ell,j}
=\{0,\ldots,2\ell-1\}^{j}
 \times\{0,\ldots,\ell-1\}^{3-j},
\qquad j=0,1,2,3.
\tag{SMR8}
\]

At stage j>=1 the two children are reflected copies of
Q_(ell,j-1). All their internal couplings are beta_c and their
common-face couplings are s beta_c. There are no exterior
bonds. The face F has two side lengths between ell and 2ell,
and

\[
A_{\ell,j}=|F|=2^{j-1}\ell^2,\qquad
|Q_{\ell,j}|=2\ell A_{\ell,j}.
\]

Let G_s be the zero-field covariance, C_(s,h) the covariance in
uniform field h>=0, and S_(s,h) their odd face covariance as in
(SMR6). The named adopted input is the finite-graph signed
magnetic inverse decomposition used in MS20, BR15--BR16, and
IA11--IA13:

\[
C_{s,h}^{-1}
=G_s^{-1}+\mathsf D_{s,h}+\mathsf R_{s,h},
\qquad \mathsf D_{s,h}\succeq0,\quad
\mathsf R_{s,h}\succeq0.
\tag{SMR9}
\]

Here the diagonal entries of D are the previously specified
integrals of 2m_x/(1-m_x^2). Define the bulk explicit and
collective losses

\[
\mathsf A_{s,h}
=G_s-(G_s^{-1}+\mathsf D_{s,h})^{-1},
\qquad
\mathsf B_{s,h}
=(G_s^{-1}+\mathsf D_{s,h})^{-1}-C_{s,h}.
\]

Their odd face compressions and their sum are

\[
A^-_{s,h}=\tfrac12Q_F^{\mathsf T}\mathsf A_{s,h}Q_F,
\quad
B^-_{s,h}=\tfrac12Q_F^{\mathsf T}\mathsf B_{s,h}Q_F,
\quad
T_{s,h}=A^-_{s,h}+B^-_{s,h}=S_{s,0}-S_{s,h}.
\tag{SMR10}
\]

Every matrix in (SMR10) is positive semidefinite under the
adopted input. In particular, (SMR6) implies

\[
0\preceq A^-_{s,h},B^-_{s,h}
\preceq T_{s,h}
\preceq S_{s,0}
\preceq(2s\beta_c)^{-1}I.
\tag{SMR11}
\]

Ordinary GHS supplies a separate public scalar bound.
Reflection gives equal endpoint means, so for e={x,theta x},

\[
(T_{s,h})_{xx}
=\langle\sigma_x\sigma_{\theta x}\rangle_{s,h}
 -\langle\sigma_x\sigma_{\theta x}\rangle_{s,0}
=E_e(s,h),\qquad
0\le E_e(s,h)\le M(h)^2.
\tag{SMR12}
\]

Thus Tr T<=A M(h)^2. The equality and this entrywise estimate
do not by themselves make T positive semidefinite. The
mode-by-mode nonnegative allocations below retain (SMR9).

The finite pressure gain and its dyadic telescope are

\[
g_{\ell,j}(h)
=\frac{\beta_c}{|Q_{\ell,j}|}
 \int_0^1\operatorname{Tr}T_{\ell,j,s,h}\,ds,
\qquad
P(h)-p_L^{\rm f}(h)
=\sum_{k\ge0}\sum_{j=1}^3g_{2^kL,j}(h).
\tag{SMR13}
\]

These are the actual finite-graph identities IA17--IA19.
Their thermodynamic exhaustion is taken at fixed h,L.

## 4. A fixed-coupling rank bound

For any orthogonal projection Pi on the face coefficient space
with rank at most r, even if it is chosen separately at each s,

\[
\frac{\beta_c}{|Q_{\ell,j}|}
 \int_\delta^1
 \operatorname{Tr}(\Pi_s T_{s,h})\,ds
\le\frac{r}{2|Q_{\ell,j}|}\log(1/\delta),
\quad 0<\delta<1.
\tag{SMR14}
\]

The same inequality holds with T replaced by A^- or B^-.
It follows directly by multiplying (SMR11) by the positive
projection and taking the trace. The projection need not
commute with the covariance.

For a geometric specialization, use the Neumann graph
Laplacian Delta_F on the rectangular face. If its side lengths
are n_1,n_2, its eigenvalues are

\[
\lambda_{a,b}
=4\sin^2\frac{\pi a}{2n_1}
 +4\sin^2\frac{\pi b}{2n_2},
\quad
0\le a<n_1,\ 0\le b<n_2.
\]

For bounded face aspect ratio, elementary counting gives

\[
N_F^+(\lambda)
:=\#\{0<\lambda_{a,b}\le\lambda\}
\le C A\lambda,\qquad \lambda\ge0.
\tag{SMR15}
\]

Indeed sin(pi a/(2n))>=a/n. Counting the resulting ellipse
gives C(1+A lambda), and if a nonzero mode exists then
A lambda is bounded below by a positive aspect-ratio constant.
This absorbs the additional one. Below the first positive
eigenvalue the count is zero.

For R>=1 and Lambda>=0 let
\(\Pi_{\Lambda,R}=\mathbf1_{[0,\Lambda^2/R^2]}(\Delta_F)\).
Its rank is at most 1+C A Lambda^2/R^2. Summing (SMR14) over
the actual dyadic rectangles proves

\[
\boxed{\quad
\sum_{k,j}\frac{\beta_c}{|Q_{2^kL,j}|}
 \int_\delta^1
 \operatorname{Tr}(\Pi_{\Lambda,R}T_{s,h})\,ds
\le C\log(1/\delta)
 \left[L^{-3}+\frac{\Lambda^2}{LR^2}\right].
\quad}
\tag{SMR16}
\]

Again B^- can replace T. At R=P(h)^(-1/3) and L>=qR, its ratio
to P(h) is at most
C log(1/delta)(q^(-3)+Lambda^2/q).
This is uniform in h and in the full dyadic exhaustion.
For fixed delta,Lambda it can be made small by a large fixed
physical box ratio q.

The Laplacian is only a chosen orthogonal basis on the finite
face. No assertion that it diagonalizes G_s or C_(s,h) enters.

## 5. A full-coupling low-mode budget

There is a useful allocation without a fixed positive lower
cutoff in s. Assume L>=R>=1 and let e_0=A^(-1/2)1_F,
Pi_0=|e_0><e_0|. At each face set tau_F=R^2/A<=1 and define

\[
\begin{aligned}
\Pi^{\rm low}_{s,R}
 &=1_{(0,s/R^2]}(\Delta_F)
   +1_{\{s\ge\tau_F\}}\Pi_0,\\
\Pi^{0}_{s,R}
 &=1_{\{s<\tau_F\}}\Pi_0,\\
\Pi^{\rm high}_{s,R}
 &=1_{(s/R^2,\infty)}(\Delta_F).
\end{aligned}
\tag{SMR17}
\]

Except for immaterial endpoints, these are three orthogonal
projections whose sum is I. By (SMR15),

\[
\operatorname{rank}\Pi^{\rm low}_{s,R}
\le C A s/R^2.
\]

The zero mode is included only when 1<=A s/R^2. Combining this
rank estimate with (SMR11) cancels the apparent 1/s singularity:

\[
\operatorname{Tr}(\Pi^{\rm low}_{s,R}T_{s,h})
\le\frac{C A}{R^2},
\qquad 0<s\le1.
\tag{SMR18}
\]

Define P_L^low, P_L^0, P_L^high by inserting the corresponding
projection into (SMR13), and summing the same actual stages.
Their nonnegative series converge, and

\[
\boxed{\quad
P(h)-p_L^{\rm f}(h)
=\mathcal P_L^{\rm low}(h;R)
 +\mathcal P_L^0(h;R)
 +\mathcal P_L^{\rm high}(h;R),
\qquad
\mathcal P_L^{\rm low}(h;R)
\le\frac{C}{LR^2}.
\quad}
\tag{SMR19}
\]

For the last estimate use |Q|=2ell A in each stage, and sum
sum_k(2^kL)^(-1)<=2/L.

The same projections give an exact three-part split of the
already defined collective pressure contribution
K_L^hier. Each collective part is bounded above by the
corresponding part in (SMR19). In particular

\[
\mathcal K_L^{\rm low}(h;P(h)^{-1/3})
\le C P(h)^{2/3}/L.
\tag{SMR20}
\]

One may replace the sharp positive-eigenvalue projector by
\(\exp[-R^2\Delta_F/s](I-\Pi_0)\); its trace is at most C A s/R^2
by (SMR15). Weighting the zero mode by min(1,A s/R^2) preserves
the same bound. This gives a smooth positive mode allocation
if a sharp spectral cutoff is inconvenient.

The statement controls a specified part of the actual
response; it does not require a conjectured mode-decay estimate.
The retained higher modes have lambda>s/R^2, and the constant
mode at s<R^2/A is treated next.

## 6. The remaining constant-mode cost is logarithmic

The actual homogeneous zero-field infrared bound and GKS
give, on each finite rectangle,

\[
|(S_{s,0})_{xy}|
\le G_s(x,y)+G_s(x,\theta y)
\le \frac{C}{1+|x-y|_{\rm tangential}}.
\]

The harmless first inequality has an unused constant factor.
Summing a two-dimensional row gives
||S_(s,0)||_op<=C ell. Together with (SMR11)--(SMR12),

\[
0\le\langle e_0,T_{s,h}e_0\rangle
\le \min\{A M(h)^2,\ C\ell,\ (2s\beta_c)^{-1}\}.
\tag{SMR21}
\]

Here the trace upper bound uses positivity of T, while the
infrared row sum is on the actual critical model and its
finite-graph GKS comparison.

For B>0 and 0<tau<=1, elementary integration gives

\[
\int_0^\tau\min\{B,c/s\}\,ds
\le C_c\log(1+B\tau).
\tag{SMR22}
\]

Apply this with B=min(A M(h)^2,C ell) and tau=R^2/A.
The face area is comparable to ell^2. Dividing by the finite
component volume gives

\[
\frac{\beta_c}{|Q_{\ell,j}|}
 \int_0^{R^2/A}
 \langle e_0,T_{s,h}e_0\rangle\,ds
\le\frac{C}{\ell^3}
 \log\!\left[1+R^2\min\{M(h)^2,\ell^{-1}\}\right].
\tag{SMR23}
\]

The logarithmic factor is nonincreasing with ell. Summing the
geometric volume weights proves (SMR2). It also proves the
same upper bound for the excluded collective constant mode.

For R=P(h)^(-1/3) and L=ceil(qR), the two paid allocations obey

\[
\frac{\mathcal P_L^{\rm low}+\mathcal P_L^0}{P(h)}
\le\frac{C}{q}
 +\frac{C}{q^3}
  \log\!\left[1+\min\{R^2M(h)^2,R/q\}\right].
\tag{SMR24}
\]

The right side need not stay small for fixed q as h goes to
zero. For example, bounding the logarithm by C log(2+R) still
leaves that growth. Taking q much larger than
[log(2+R)]^(1/3) pays the constant-mode term, but such a growing
physical radius does not provide a variance lower bound on a
fixed continuum test.

One can combine this allocation with IA20 to obtain the exact
quantitative lower budget

\[
\begin{aligned}
\mathcal K_L^{\rm high}(h;R)
\ge{}&P(h)-p_L^{\rm f}(h)
 -C P(h)\frac{\log(2+L)}{L}
 -\frac{C}{LR^2}\\
&{}-\frac{C}{L^3}
  \log\!\left[1+R^2\min\{M(h)^2,L^{-1}\}\right].
\end{aligned}
\tag{SMR25}
\]

When its right side is positive, this is an actual forced
collective response in the specified higher surface modes.
It is not asserted to be positive at every fixed pressure
ratio. The obstruction in (SMR24) is retained explicitly.

## 7. Why an odd surface gap does not control the even field

Here is an exact finite ferromagnetic example. Join two
arbitrary identical zero-field finite half graphs by a single
bridge J between roots x and theta x. Let m_H(h) be the root
magnetization of one isolated half in a uniform field h. Put
t=tanh J and m=m_H(h). Summing the two root spins gives

\[
\frac{Z_{\rm joined}(h)}
 {Z_H(h)^2\cosh J}=1+t m^2,
\qquad
\langle\sigma_x\sigma_{\theta x}\rangle_h
=\frac{t+m^2}{1+t m^2}.
\tag{SMR26}
\]

At h=0 the root marginal of every finite half is uniform. Thus
for every J the zero-field odd surface covariance is exactly

\[
S_{J,0}=1-\tanh J,
\]

independently of the size, susceptibility, or geometry of H.
The full field-induced odd covariance loss is nevertheless

\[
\boxed{\quad
T_{J,h}
=\frac{(1-t^2)m_H(h)^2}{1+t\,m_H(h)^2},
\qquad
F_{\rm joined}(h)-2F_H(h)
=\log[1+t\,m_H(h)^2].
\quad}
\tag{SMR27}
\]

Consequently knowledge of the entire zero-field odd surface
covariance as a function of J, including its surface
Schur-complement resolvent and (SMR1), does not determine the
uniform-field response. The omitted datum is the isolated
half's response to an even magnetic source.

For an explicit sequence, take each H to be a star with N
leaves, each root-leaf coupling K>0. Directly summing the
leaves gives

\[
m_H(h)
=\tanh\!\left[h+N\,\operatorname{arctanh}
                  (\tanh K\,\tanh h)\right].
\tag{SMR28}
\]

At h_N=c/N with c>0 fixed, this tends to
tanh(c tanh K)>0. Hence (SMR27) has a positive limit although
h_N tends to zero, while its zero-field odd surface data are
unchanged for every N. The public Gaussian bound (SMR1) holds
throughout.

The star is a finite-ferromagnet obstruction to an inference
from these surface data alone. Its growing degree is not the
geometry of the original three-dimensional rectangles. It is
not a counterexample to pressure noncollapse or to the
conformal-limit proposition. The full bulk covariance and
half-field response do distinguish these graphs; the example
does not discard those quantities in a proposed model bound.

The example also explains the parameter roles. Bridge
couplings act directly on odd differences; the homogeneous
magnetic source is even. A uniform odd-source covariance
upper bound does not supply a uniform upper bound on the
change of that covariance when the even source is tilted.

## 8. Provenance and remaining task

The finite rectangles, their pressure telescope, and the
explicit/collective magnetic split are IA6--IA20 of
[interface-allocation.md](interface-allocation.md), with the
named Phase 1 signed input retained in (SMR9).

The concurrent session-1
[magnetic-interface-01.md at c0d38e2](https://github.com/TheorySwampland/ising-model-cache/blob/c0d38e2a8e0560f0d374e1418b33b0aaad3b8ae9/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/magnetic-interface-01.md)
was previously read in full and is kept read-only. Its
RC5--RC8 give odd-sector operator dissipation, a surface
resolvent, and a finite-field extension under its stated
signed fourth-form input. The Fourier-square proof (SMR3)--(SMR6)
here gives a direct public Gaussian bound for all odd sources
on the active face. It controls their exponential moments as
well as their covariance. No priority claim is made for this
finite reflection-positivity mechanism.

During integration, session-1 [interface-boundary-01.md at 938e0e7](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-01.md) was read in full and kept read-only. Its HB9--HB19 give the complementary even-sector inverse-covariance comparison and half-boundary magnetization feedback, with the actual-field threshold q_h=J||C_(H,h)|_(F x F)||_op below Q_J=2J/(1-e^(-2J)); HB22--HB29 identify a finite-graph obstruction to a graph-independent extension beyond that threshold. Those statements retain their named signed fourth-form input and their unproved critical-rectangle spectral hypothesis. The present public odd-source Gaussian bound does not imply that even-sector hypothesis. The one-bridge partition identity (SMR26) is an elementary one-edge instance of its complete boundary-subset formula HB5; here it is used only to exhibit the specific information absent from zero-field odd surface data, without a claim of a new bridge expansion.

The new paid statements are (SMR1), (SMR14)--(SMR20), and the
logarithmic remainder (SMR2)/(SMR23). The exact response split
in (SMR19) stays on the same finite gluing graphs at every
step; no periodic-torus limsup is replaced by a different
limit. In particular this note does not solve the old BR22
periodic far-normal problem by substitution.

A Bałaban-style separation now has a concrete limited form:
a specified set of modes can be integrated in the pressure
budget with an explicit summable cost, and the untouched
positive collective response is retained exactly. The
remaining estimate concerns the response of the higher
tangential modes to the even magnetic source, together with
the logarithmic weak-coupling constant mode if a fixed physical
box size is required. Neither follows from the odd Gaussian
bound alone. No fixed-power normalization, nonzero full-mesh
limit, or conformal covariance is claimed.

