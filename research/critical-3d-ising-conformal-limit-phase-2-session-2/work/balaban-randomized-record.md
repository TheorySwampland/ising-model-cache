# A stochastic local record with exact source reconstruction

Date: 2026-10-28 (America/Los_Angeles). Continuation from main
`56d8b6748f6528c962bb6f63b45124b61c485f04`; the unit manuscripts at
the preceding checkpoint are unchanged. The complete unit `ENTRY.md`
was reread. This is an author derivation, without an independent audit.

## 1. Result and scope

A positive stochastic mark removes the accumulation of deterministic
mean-quantization and finite-moment source errors. One binary mark
per block, accompanied by independent public uniform randomness,
represents every block-constant real magnetic source **exactly**
through a known local source correction and the true zero-source
conditional decoder. The identity holds for every finite block family,
every original-spin law, and every fixed raw exterior or positive
zero-source restriction. No small-source assumption enters this
exact reconstruction statement.

The natural code obtained by observing the original sourced spin law
has a different joint law from the exponential tilt used to generate
the source. Their difference is explicit: its symmetric relative
entropy is a sum of local quantization-noise terms, bounded by a sum
of squared source coefficients. Thus the actual noisy observation,
followed by the fixed zero-source decoder, also becomes sufficient
when that quadratic budget vanishes.

For the prescribed critical Ising state, a recorded dyadic amplitude
grade improves this budget by a factor equal to the block side L.
The grade plus one bit contains O(1) expected information per block
under the original law and under a stated bounded source-tilt class.
For pressure normalization b(a)<=C a^(9/4), the complete smooth-source
comparison is paid whenever

\[
L=o(a^{-3/4}).
\tag{BRR1}
\]

For a candidate fixed power b(a)=c a^(3-Delta), the zero-source
observable comparison is paid when L=o(a^(-(3/2-Delta))). The
corresponding sourced-experiment comparison retains an explicit
exponential source budget. Neither the exponent nor the fixed-power
limit is constructed here.

The code can be attached to the existing local component kernels as
an additional mark. Summing it out leaves their zero-source masses
and mass-based activity norms unchanged. It does not make the exact
coded posterior a ferromagnetic pair measure, prove locality after
the raw collar is removed, or close the strong critical RG flow.

## 2. An elementary positive one-bit identity

Let m be any real number in [-1,1]. Choose a positive amplitude
r>=|m|, determined before the public random variable is sampled.
Let U be uniform on [-1,1], and define

\[
B=\operatorname{sign}(m/r+U)\in\{-1,1\},\qquad
\widehat m=r(B-U),\qquad E=\widehat m-m.
\tag{BRR2}
\]

The convention at sign zero is immaterial. Conditional on m and r,
E is uniform on [-r,r]. To verify this, write q=m/r. On U>=-q,
E/r=1-U-q runs once over [-q,1]; on U<-q,
E/r=-1-U-q runs once over [-1,-q]. Both branches have slope -1,
and together preserve the uniform density on [-1,1].

Put

\[
\psi(t)=\log\frac{\sinh t}{t},\qquad \psi(0)=0.
\tag{BRR3}
\]

The following identity is pointwise in the signal:

\[
\boxed{
E_U\exp\{h\widehat m-\psi(hr)\}=e^{hm},
\qquad h\in\mathbb R.
}
\tag{BRR4}
\]

The local source weight is positive. The zero-source mark consists
of the amplitude grade defining r, the one bit B, and the public U.
No source parameter is used in choosing that mark.

For fixed r=1, the quantization error is uniform on [-1,1] and
independent of the signal under any signal law. For a signal-dependent
grade, it is uniform conditional on the signal with its recorded
amplitude; unconditional independence is not asserted.

Two elementary bounds will be useful:

\[
0\le\psi(t)\le\frac{t^2}{6},\qquad
0\le t\psi'(t)=t\coth t-1\le\frac{t^2}{3}.
\tag{BRR5}
\]

For the last upper bound at t>=0, the equivalent inequality is
(t^2+3)sinh t-3t cosh t>=0. Its derivative is
t(t cosh t-sinh t)>=0, and both expressions vanish at zero.
Evenness gives the negative half-line. Integrating psi' gives the
first upper bound. Convexity and symmetry give nonnegativity.

## 3. Exact global reconstruction from the zero-source decoder

Let mu be an arbitrary probability measure on the standard Borel
configuration space of a finite or countable collection of original
spins. Start with a finite index set I of local bounded
observables m_i(sigma) in [-1,1]. Let their positive amplitudes
r_i(sigma)>=|m_i(sigma)| be encoded by local discrete grades k_i.
Take independent U_i uniform on [-1,1], independent of sigma under
mu, and form the bits and estimators in BRR2. Additional source-free
marks A(sigma), including old response labels and raw boundary data,
may be retained. Write

\[
R=(A,(k_i,B_i,U_i)_{i\in I}),\qquad
\Pi_0(d\sigma,dR)=\mu(d\sigma)\mathsf K(dR\mid\sigma).
\tag{BRR6}
\]

Here K is a local Markov channel, not an assumed factorization of mu.
Its dithers are conditionally independent given the original spins.
Let eta_0 be its true record marginal and let
K_0(d sigma|R) be its true zero-source posterior. For any real source
vector h define

\[
X_h(\sigma)=\sum_i h_i m_i(\sigma),\qquad
g_h(R)=\sum_i\bigl[h_i\widehat m_i-\psi(h_i r_i)\bigr],
\qquad Z_h=\mu(e^{X_h}).
\tag{BRR7}
\]

The independent-channel version of BRR4 gives

\[
E[e^{g_h(R)}\mid\sigma]
=\mathsf K(e^{g_h}\mid\sigma)=e^{X_h(\sigma)},
\qquad \eta_0(e^{g_h})=Z_h.
\tag{BRR8}
\]

In particular, define the generated joint law and its record marginal
by

\[
Q_h(d\sigma,dR)=Z_h^{-1}e^{g_h(R)}\Pi_0(d\sigma,dR),
\qquad \eta_h(dR)=Z_h^{-1}e^{g_h(R)}\eta_0(dR).
\tag{BRR9}
\]

Then

\[
\boxed{
(Q_h)_\sigma=\mu_h:=Z_h^{-1}e^{X_h}\mu,
\qquad Q_h(d\sigma\mid R)=K_0(d\sigma\mid R),
\qquad K_0\eta_h=\mu_h.
}
\tag{BRR10}
\]

The first identity integrates the channel in BRR8. The second holds
because the density in BRR9 is measurable with respect to R. The
third is their combination. Thus the **same source-independent
decoder** restores the full original-spin source law for every h.
The exact posterior includes the original interior spins constrained
by the observed bits and grades. Replacing it by an independent
zero-source interior draw would generally invalidate BRR10.

Equation BRR8 is also an exact moment interface. Differentiating at
zero is legitimate for the bounded finite system. For one coordinate,

\[
\begin{aligned}
E[\widehat m\mid\sigma]&=m,\\
E[\widehat m^2-r^2/3\mid\sigma]&=m^2,\\
E[\widehat m^3-r^2\widehat m\mid\sigma]&=m^3,\\
E[\widehat m^4-2r^2\widehat m^2+7r^4/15\mid\sigma]&=m^4.
\end{aligned}
\tag{BRR11}
\]

Mixed derivatives of exp(g_h) give all mixed moments. These are
identities for corrected record functions; they do not say that
uncorrected code moments equal the original moments at fixed L.

## 4. Natural observation versus source generation

The natural source observation retains the original channel:

\[
P_h(d\sigma,dR)=\mu_h(d\sigma)\mathsf K(dR\mid\sigma).
\tag{BRR12}
\]

Both P_h and Q_h have spin marginal mu_h. Their conditional mark laws
differ, with exact likelihood ratio

\[
\frac{dQ_h}{dP_h}
=\exp\left\{\sum_i h_i E_i-\psi(h_i r_i)\right\}.
\tag{BRR13}
\]

Under P_h the errors, conditional on sigma, are independent uniforms
on their recorded intervals. Under Q_h these uniforms are tilted by
their indicated sources. Therefore

\[
\begin{aligned}
D(P_h\Vert Q_h)
 &=E_{\mu_h}\sum_i\psi(h_i r_i),\\
D(Q_h\Vert P_h)
 &=E_{\mu_h}\sum_i
   \bigl[h_i r_i\psi'(h_i r_i)-\psi(h_i r_i)\bigr],\\
\boxed{D(P_h\Vert Q_h)+D(Q_h\Vert P_h)}
 &=E_{\mu_h}\sum_i h_i r_i\psi'(h_i r_i)
 \le\frac13\sum_i h_i^2E_{\mu_h}r_i^2.
\end{aligned}
\tag{BRR14}
\]

These are exact finite-family identities before the last inequality.
They use no mixing or independence of the original spins.

Let eta_h^obs=(P_h)_R. Data processing and Pinsker in both directions
give

\[
\boxed{
\|\eta_h^{\rm obs}-\eta_h\|_{\rm TV}
\le\left(\frac1{12}\sum_i h_i^2E_{\mu_h}r_i^2\right)^{1/2},
\qquad
\|K_0\eta_h^{\rm obs}-\mu_h\|_{\rm TV}
\le\left(\frac1{12}\sum_i h_i^2E_{\mu_h}r_i^2\right)^{1/2}.
}
\tag{BRR15}
\]

The corresponding two directional entropy bounds in BRR14 also
survive each data-processing step. This is a genuine recovery bound
for the actual observed record, beyond the exact auxiliary identity.

Exact generation in BRR10 averages the public dither in the **jointly
tilted record law** eta_h. Its dither marginal generally changes with
h. Drawing U once from its uniform law and then separately normalizing
a bit-only tilt at that fixed U is not BRR9. Under the natural law
P_h the public dither stays independent of the original spins;
BRR14--BRR15 quantify the difference. No quenched-in-U exactness or
identification of eta_h^obs with eta_h is asserted.

## 5. Fixed-amplitude information and its elementary window

For r_i=1 the only spin-dependent code is the bit. At zero source,
and also under the natural observation P_h,

\[
I(\sigma;(B_i,U_i)_{i\in I})
=H((B_i)_{i\in I}\mid(U_i)_{i\in I})
\le |I|\log2.
\tag{BRR16}
\]

The public variables have zero information about sigma before the
bits are observed. Their exact real values are not being counted as
free spin-dependent data. For r_i=1 the quadratic entropy budget is
at most sum_i h_i^2/3, for every original law and source.

In particular, if m_B is a mean of L cubed spins and
h_B=b(a)L^3 f_B for the block average of a smooth test, then

\[
\sum_B h_B^2\le C_f b(a)^2a^{-3}L^3.
\tag{BRR17}
\]

This already gives a useful growing-volume criterion. The next
section improves L cubed to L squared using actual Ising moments.

## 6. A dyadic amplitude grade with bounded average information

Now use the original critical state mu, and partition Z cubed into
disjoint ownership cubes B of side L. Put

\[
m_B=L^{-3}\sum_{x\in B}\sigma_x,\qquad
k_B=\min\{k\ge0:|m_B|\le 2^kL^{-1/2}\},\qquad
r_B=2^{k_B}L^{-1/2}.
\tag{BRR18}
\]

The grade is fixed from the zero-source spin observable and is not
redefined after a source is chosen. There are at most
1+ceil((log_2 L)/2) grades, and

\[
|m_B|\le r_B\le2\max\{L^{-1/2},|m_B|\},
\qquad r_B^2\le4(L^{-1}+m_B^2).
\tag{BRR19}
\]

The inherited original-state infrared bound G(x)<=C/(1+|x|)
gives v_B=Var_mu(m_B)<=C/L. Since m_B has nonnegative spin
coefficients, ordinary zero-field GHS and spin-flip symmetry give

\[
\log\mu(e^{tm_B})\le\tfrac12v_Bt^2,
\qquad \mu(m_B^4)\le3v_B^2\le C L^{-2},
\qquad \|m_B\|_{L^p(\mu)}\le C_p L^{-1/2}.
\tag{BRR20}
\]

The first claim follows by integrating the GHS decrease of the
second derivative of the scalar log-MGF on the positive half-line.
The fourth cumulant is nonpositive by differentiating at zero, which
gives the second claim. The sub-Gaussian tail gives the fixed-p
bound. These statements concern the original state. No inequality
is assigned to a grade-, bit-, or hard-magnetization-conditioned
posterior.

For any integrable actual tilt mu_X=e^X mu/mu(e^X), write

\[
A_X=\frac{\mu(e^{2X})^{1/2}}{\mu(e^X)}.
\tag{BRR21}
\]

Cauchy--Schwarz and BRR19--BRR20 imply

\[
\boxed{E_{\mu_X}r_B^2\le \frac{C A_X}{L}.}
\tag{BRR22}
\]

Also, for j>=1, the event k_B>=j implies
|m_B|>2^(j-1)L^(-1/2), so

\[
\Pr_{\mu_X}(k_B\ge j)\le C A_X4^{-j}.
\tag{BRR23}
\]

Only this geometric tail is needed. In particular, when A_X<=A_*,
E k_B<=C_(A_*). Comparing its law with q(j)=2^(-j-1) gives
H(k_B)<=(E k_B+1)log2. Hence the local code has

\[
\boxed{
H_{\mu_X}(k_B,B_B\mid U_B)\le C_{A_*},\qquad
I_{P_X}(\sigma;(k_B,B_B,U_B)_{B\in I})
\le C_{A_*}|I|.
}
\tag{BRR24}
\]

The first bound refers to the natural observation, where U is
independent of sigma. Entropy subadditivity proves the many-block
bound without block independence. Additional retained BM labels or
bad raw records add their actual information cost; their prior
entropy estimate is not erased by this coding step.

Combining BRR14 with BRR22, for X_h=sum_B h_B m_B and A_(X_h)<=A_*,

\[
\boxed{
D(P_h\Vert Q_h)+D(Q_h\Vert P_h)
\le\frac{C A_*}{L}\sum_B h_B^2.
}
\tag{BRR25}
\]

Exact source reconstruction holds without the A_* premise.
That premise is used only for its improved information and
source-observation comparison at the critical scale.

## 7. Direct observable comparison under the original law

Conditional on sigma, the errors E_B are independent, centered,
and uniform on [-r_B,r_B]. For every deterministic finite coefficient
vector h,

\[
E\left[\left(\sum_Bh_BE_B\right)^2\middle|\sigma\right]
=\frac13\sum_Bh_B^2r_B^2.
\tag{BRR26}
\]

The conditional log-MGF is bounded by one sixth of the corresponding
quadratic sum, by BRR5. The usual integration of this Gaussian tail,
followed by Minkowski and BRR19--BRR20, gives for each fixed p>=1

\[
\boxed{
\left\|\sum_Bh_B(\widehat m_B-m_B)\right\|_{L^p(\Pi_0)}
\le C_p L^{-1/2}\left(\sum_Bh_B^2\right)^{1/2}.
}
\tag{BRR27}
\]

For p>=2, the intervening norm is bounded by
C_p||(sum_B h_B^2r_B^2)^(1/2)||_p; Minkowski bounds its square
by sum_B h_B^2||r_B||_p^2<=C_p L^(-1)sum_B h_B^2.
The smaller p follow from L squared. This proves the stated moment
estimate directly; no conditional mixing estimate is involved.

For a finite family of tests, BRR27 applies to every linear
combination with the corresponding coefficient vector. If the
original family has bounded moments of the required orders, the
vanishing error transfers all its fixed mixed moments by Holder.
That is a stability statement, not the missing existence or
non-Gaussianity of the original field limit.

## 8. Smooth field and the enlarged mesoscopic window

Let f be a fixed real Schwartz function and

\[
\begin{aligned}
X_a(f)&=b(a)\sum_x f(ax)\sigma_x,\\
f_B&=L^{-3}\sum_{x\in B}f(ax),\qquad
h_B=b(a)L^3 f_B,\\
X_{a,L}(f)&=\sum_Bh_Bm_B,\qquad
\widehat X_{a,L}(f)=\sum_Bh_B\widehat m_B.
\end{aligned}
\tag{BRR28}
\]

Blockwise Jensen gives

\[
\sum_Bh_B^2\le b(a)^2L^3\sum_x f(ax)^2
\le C_f b(a)^2a^{-3}L^3.
\tag{BRR29}
\]

The already derived neutral block-Neumann flow, CF21--CF23, gives a
Gaussian proxy v_res and its fixed-p consequence:

\[
v_{\rm res}\le C_f b(a)^2a^{-1}L^4,\qquad
\|X_a(f)-X_{a,L}(f)\|_p
\le C_{p,f}b(a)a^{-1/2}L^2.
\tag{BRR30}
\]

Indeed, the residual coefficients have zero sum in each block;
inverting its Neumann Laplacian and applying Poincare a second time
to the test gives flow energy at most C_f L^4 a^(-1).
Original-state Gaussian edge-flow domination then proves BRR30.

Thus BRR27 and BRR29 give the complete original-law comparison

\[
\boxed{
\|X_a(f)-\widehat X_{a,L}(f)\|_{L^p(\Pi_0)}
\le C_{p,f}b(a)
       \bigl(a^{-1/2}L^2+a^{-3/2}L\bigr).
}
\tag{BRR31}
\]

The sum of squared coefficients in BRR25 is paid by

\[
D(P_h\Vert Q_h)+D(Q_h\Vert P_h)
\le C_f A_* b(a)^2a^{-3}L^2.
\tag{BRR32}
\]

For b(a)=c a^(3-Delta), these two variance budgets are

\[
v_{\rm code}\le C_f A_* c^2a^{3-2\Delta}L^2,
\qquad
v_{\rm res}\le C_f c^2a^{5-2\Delta}L^4.
\tag{BRR33}
\]

For every fixed Delta in (1/2,1), L=o(a^(-(3/2-Delta))) makes
both vanish: inserting its endpoint into the residual power leaves
a^(2Delta-1), a positive power. The original-law Lp statement needs
no A_* premise. The sourced statement BRR32 needs that premise
unless it is paid separately. A choice L=o(a^(-1/2)) works for every
Delta in the target interval.

At the existing pressure normalization b(a)<=C a^(9/4),

\[
v_{\rm code}\le C_f A_*a^{3/2}L^2,
\qquad v_{\rm res}\le C_f a^{7/2}L^4,
\qquad
\|X_a-\widehat X_{a,L}\|_p
\le C_{p,f}(a^{7/4}L^2+a^{3/4}L).
\tag{BRR34}
\]

Therefore BRR1 pays the complete error. This concerns one bit plus
an amplitude grade for block means, with the true fine-spin decoder;
it is a different object from a single retained anchor spin.

### Source budget for the actual block-averaged pressure field

The inherited pressure source envelope RI6 bounds
log mu exp(t X_a(f)) uniformly for t in bounded sets and f in a
bounded set of its stated weighted source norm. Put
D=X_a(f)-X_(a,L)(f). By Cauchy--Schwarz and its Gaussian flow bound,

\[
\mu(e^{tX_{a,L}(f)})
\le\mu(e^{2tX_a(f)})^{1/2}
     \mu(e^{-2tD})^{1/2}
\le \exp\{C_{t,f}+C t^2v_{\rm res}\}.
\tag{BRR35}
\]

The denominator mu(exp X_(a,L)) is at least one by spin-flip
symmetry or Jensen. Thus A_(X_(a,L)) is uniformly bounded whenever
v_res is bounded, in particular throughout BRR1. The same argument
applies to all interpolating sources X_t=X_a-tD, 0<=t<=1.
No signed-field covariance theorem is used here.

To compare the full smooth-source and block-source spin laws, the
log-normalizer interpolation gives

\[
\begin{aligned}
D(\mu_{X_a}\Vert\mu_{X_{a,L}})
 +D(\mu_{X_{a,L}}\Vert\mu_{X_a})
 &=\int_0^1\operatorname{Var}_{\mu_{X_t}}(D)\,dt\\
 &\le\sup_t A_{X_t}\,\mu(D^4)^{1/2}
 \le C_fv_{\rm res}.
\end{aligned}
\tag{BRR36}
\]

The generated code tilt therefore restores the block source exactly
and approximates the full smooth source in TV by C_f sqrt(v_res).
If the code is instead naturally observed from the full sourced
model and then passed through K_0, data processing, BRR15 and two
applications of BRR36 give

\[
\boxed{
\|K_0\eta_{X_a}^{\rm obs}-\mu_{X_a}\|_{\rm TV}
\le C_f\bigl(\sqrt{v_{\rm res}}+
                   b(a)a^{-3/2}L\bigr).
}
\tag{BRR37}
\]

Constants are uniform for the indicated bounded pressure-source
family. Finite linear combinations of fixed tests are included by
using their bounded source norm. Compactly supported smooth tests
give finite sums first. For Schwartz tests, at each fixed a the
coefficients h_B are absolutely and square summable; r_B<=2 and
|hat m_B|<=4, so the generating identities extend by dominated
convergence. The square-summable bounds and the CF whole-block
cutoff argument give BRR27--BRR37 with the same Schwartz seminorm
control. A finite total information bound over the whole infinite
lattice is not asserted.

## 9. Attach the channel to the actual local component kernel

The pointwise character of BRR4 is stronger than an identity only
under the unconditioned critical state. Let W_C^omega(d sigma_C,dA)
be any positive finite original-spin kernel for a fixed connected
component and raw exterior omega. It may include the exact CW/BCF
zero-source factors, compatible response labels, a frozen BE bad
event, or a prescribed good halo. Refine its existing hidden
interior integration when needed so the encoded original local
observables m_i are defined. Attach the channel independently:

\[
\widetilde W_C^\omega(d\sigma_C,dA,dR)
=W_C^\omega(d\sigma_C,dA)\mathsf K(dR\mid\sigma_C,\omega).
\tag{BRR38}
\]

It has exactly the same zero-source mass. For every represented
block-constant source supported in the component,

\[
\boxed{
\int e^{g_h(R)}\widetilde W_C^\omega(d\sigma_C,dA,dR)
=\int e^{X_h(\sigma_C,\omega)}
          W_C^\omega(d\sigma_C,dA).
}
\tag{BRR39}
\]

The normalized version gives the exact full original-spin decoder
identity BRR10 on that compatible component fiber. All generated
many-spin dependence stays in W and its actual posterior. This
argument is valid for every fixed exterior because it integrates
the Markov channel pointwise; its O(1) grade-information bound is
not claimed uniformly over arbitrary exterior restrictions.

Because a Markov marking preserves the mass of each positive
kernel pointwise in omega, every previously established activity
norm depending on that mass, including an actual-boundary Lp norm,
is unchanged. Locality is preserved at the level of the marked
kernel: each grade and bit sees only its original block and its
independent dither. No new independence between components or
between the resulting response records is inferred.

For direct compatibility with the ordinary separator geometry,
take ownership blocks B_z=Lz+{0,...,L-1}^3, interiors
Q_z=Lz+{1,...,L-1}^3, and the ordinary separator Sigma_L. Conditional
on S, the owned separator contribution to m_(B_z) is fixed and the
remaining spins are precisely the ordinary interior Q_z. Sampling
that actual interior and then the local dither defines a stochastic
kernel depending only on the adjacent and owned separator spins.
These kernels factor across interiors **conditional on the actual
S**, while the true law of S is retained. With the old dyadic
interior convention, use L=n+1.

The new marks may augment BM/BE labels instead of replacing them.
Their bad event is then exactly the previously fixed zero-source
event. On a bad cell, keeping its raw adjacent separator remains
allowed; the channel can still be applied to the actual encoded
interior. Thus BRR39 restores the represented bulk source without
summing per-cell BM mean-rounding or Taylor errors. It does not
claim that one scalar bulk code represents every source in the
larger BM boundary-profile ball.

## 10. Optional vector version for the projected boundary source

For the full fixed low-mode vector z_L of BM, use independent
uniform D_alpha in [-delta_alpha/2,delta_alpha/2], integer codes

\[
N_\alpha=\operatorname{round}
            ((z_\alpha+D_\alpha)/\delta_\alpha),\qquad
\widehat z_\alpha=\delta_\alpha N_\alpha-D_\alpha.
\tag{BRR40}
\]

The same interval argument makes hat z_alpha-z_alpha uniform on
its quantization interval, independent of z after averaging D.
The positive corrected source is

\[
g_a(N,D)=\sum_\alpha
  \left[a_\alpha\widehat z_\alpha
        -\psi(a_\alpha\delta_\alpha/2)\right],
\qquad E_D e^{g_a}=e^{a\cdot z}.
\tag{BRR41}
\]

All exact decoder identities above follow, with symmetric joint
entropy at most sum_alpha a_alpha^2 delta_alpha^2/12. For several
cells this is the corresponding sum of squares, not the square of
a volume times an individual rounding bound. If |z_alpha|<=M_alpha,
the integer alphabet has at most 3+2M_alpha/delta_alpha points at
each fixed D_alpha. Thus its conditional information is bounded by
sum_alpha log(3+2M_alpha/delta_alpha). BM's finite face range gives
M_alpha<=beta_c sqrt(6n).

This version samples the **actual interior low linear coordinates**.
It needs no finite-moment shape label to represent their complete
projected source family. If only low modes are encoded, omitted
high-mode source dependence still needs its original BM/BE budget
and its legitimate multi-cell allocation. Alternatively full modes
may be coded on the already fixed bad branch, paying their actual
rare information cost. The exact posterior in either case remains
the true constrained original-spin law.

## 11. What is still missing

The stochastic marked representation supplies exact local source
restoration and a finite average information budget with a useful
physical-scale window. It leaves the entire zero-source code law
and its decoder intact. Sampling or analyzing that law is generally
as difficult as analyzing the retained critical interaction. The
code is not a proved finite-range Gibbs state, and its posterior
does not inherit DSS through its hard grade/bit constraints.

No positive lower bound for the non-Gaussian response, fixed
normalization amplitude, all-scale uniqueness, or special conformal
covariance follows from these identities. The enlarged window is
an absolute source/observable preservation statement; it does not
prove relative preservation of a possibly vanishing Binder defect.

## Source and derivation record

* [conditional-fluctuation.md](conditional-fluctuation.md),
  CF13 and CF21--CF25: original-state Gaussian edge-flow domination
  and the neutral block-Neumann replacement, with their stated FSS
  and critical-state identification provenance.
* [retained-interaction-response.md](retained-interaction-response.md),
  RI4--RI7: the original inverse-distance bound, pressure normalization
  upper bound, and pressure source envelope inherited from
  [source-growth.md](source-growth.md).
* [balaban-boundary-mode.md](balaban-boundary-mode.md), Section 5:
  the already used original GKS/GHS scalar source argument. Here it
  is applied to the nonnegative block-mean coefficients; no signed
  posterior comparison is imported.
* [balaban-component-weight.md](balaban-component-weight.md),
  [balaban-buffered-component.md](balaban-buffered-component.md), and
  [balaban-weighted-activity.md](balaban-weighted-activity.md): positive
  component kernels and actual-boundary activity norms to which
  the Markov marking in BRR38 is applied.
* L. Schuchman, *Dither Signals and Their Effect on Quantization
  Noise*, IEEE Transactions on Communication Technology 12(4)
  (1964), 162--165,
  [publisher record](https://ieeexplore.ieee.org/abstract/document/1088973),
  DOI 10.1109/TCOM.1964.1088973: historical attribution for the
  subtractive uniform-dither mechanism. The publisher's indexed
  abstract and metadata were consulted; the full paper was not
  accessed. Every dither identity used here is proved explicitly.

The positive source-generator/decoder formulation, exact joint
entropy identities, amplitude-grade information bound, critical
window and attachment to the fixed-exterior component kernels are
the derivations in this note. They are not asserted to be literature
novelty or an independently verified continuum construction.
