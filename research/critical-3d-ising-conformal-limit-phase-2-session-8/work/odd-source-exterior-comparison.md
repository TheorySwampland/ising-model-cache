# Own-sign and positive odd sources: complete exterior comparison

Date: 2026-10-28, America/Los_Angeles. Twelfth exploration batch.
Starting main: b9a2b376ce246b89cb4991a86884643f8e1ee4e7.
The root guide and complete unit ENTRY were reread.
Status: author derivations from the identified inherited inputs;
no independent review, numerical certification, or priority claim.

## 1. Result and the source-law distinction it pays

The physical source law in [QMC](quartic-multisource-comparison.md)
weights an FK connection by its endpoint amplitudes. The own-sign
source law weights the connection alone. Session 6's new
[annular scalar certificate, AM][AM], correctly retains that
distinction in AM1--AM3. This note pays a uniform bridge between
those two source laws in a region containing no source.

For every fixed finite even packet of distinct source sites:

1. Its own-sign source current is a bounded positive tilt of the
   physical source current, with a normalizer bounded away from
   zero uniformly in the source positions. In particular, physical
   and own-sign two-point functions are pointwise comparable at
   every fixed positive quartic strength.
2. The complete source-free bulk/exterior factorization in QMC
   transfers to the own-sign source current, amplitudes, and FK
   bonds. Working first with current counts avoids a loss of a
   Hölder exponent in this transfer.
3. The same theorem holds for a fixed family of positive odd
   endpoint probes of at most linear growth. These need not be
   monotone or polynomial. Local moment bounds, remote even-source
   removal, and bulk averaging survive this change of source.

The result does not replace a connected endpoint by an ordinary
point. The local region remains free of every odd source.
The companion [weighted splitting theorem](quartic-splitting-concentration.md)
and [current-limit identification](quartic-current-limit-identification.md)
now separately establish local-IIC uniqueness, finite two-endpoint
product limits, and fixed physical/own-sign scalar matching.
They use an additional normalized total-current concentration and
deconvolution argument. That continuation does not change the
source-free hypothesis of the theorem proved here.

Throughout, fix the actual critical nearest-neighbor quartic model
at any fixed \(g>0\), with \(\beta=\beta_c(g)\),
\[
 \rho_g(dt)=Z_g^{-1}e^{-g(t^2-1)^2}\,dt,\qquad
 M_a=\int_0^\infty r^a\rho_g^+(dr),\quad a>-1.
 \tag{OS1}
\]
Here \(\rho_g^+\) is the law of the absolute value under the
one-site prior. The infinite-volume state is the stipulated critical
free state. The general moment and fixed-source constructions in
QMC1--QMC8 are adopted with their stated source bound.

## 2. Exact odd-probe currents and their radial kernels

Let \(S\) be a set of distinct vertices, \(|S|=2\ell\le2k\).
At each \(v\in S\), choose a measurable function \(\psi_v\) on
\((0,\infty)\) such that
\[
 0\le\psi_v(r)\le C(1+r),\qquad
       \rho_g^+\{r:\psi_v(r)>0\}>0.
\]
Write its odd extension as
\[
 O_v(t)=\operatorname{sign}(t)\psi_v(|t|),\qquad
 H_\psi(S)=\left\langle\prod_{v\in S}O_v(\phi_v)\right\rangle.
 \tag{OS2}
\]
Its value at zero is immaterial. Constants below are uniform when
the \(\psi_v\)'s belong to one fixed finite catalogue \(\Psi\)
of such functions. A uniformly controlled family can also be used,
with the finite moment lower bound specified in Section 3.
The choices \(\psi(r)=r\) and \(\psi(r)=1\) are respectively
the physical spin and its actual sitewise sign.

For \(j\ge0\), put
\[
 M_j[\psi]=\int_0^\infty r^j\psi(r)\rho_g^+(dr).
\]
Expanding every pair Boltzmann factor and summing the spin signs
gives the positive current weights
\[
 w_\psi^S(n)=
 \prod_e\frac{\beta^{n_e}}{n_e!}
 \prod_{v\notin S}M_{d_v(n)}
 \prod_{v\in S}M_{d_v(n)}[\psi_v],\qquad
                         \partial n=S.
 \tag{OS3}
\]
This is first an identity in a finite free graph containing the
source sites; all relevant source moments are positive. In
particular, the normalization relative to the ordinary partition
function is exactly \(H_\psi(S)\). No correlation inequality for
the nonpolynomial functions \(O_v\) has been used.

Let \(A=\mathbf1_S\), and let \(\mathsf P^S\) denote the
physical source law \(\mathsf P^A\) of QMC. At a source site,
\(d_v(n)\) is odd and at least one. Comparing OS3 with QMC1 gives
\[
 a_\psi(j)=\frac{M_j[\psi]}{M_{j+1}},\qquad
 L_{\psi,S}(n)=\prod_{v\in S}a_{\psi_v}(d_v(n)),
\]
\[
 \boxed{
 \frac{d\mathsf P_\psi^S}{d\mathsf P^S}
       =\frac{L_{\psi,S}}{a_{\psi,S}},\qquad
 a_{\psi,S}:=E_{\mathsf P^S}L_{\psi,S}
       =\frac{H_\psi(S)}{H_A}.}
 \tag{OS4}
\]
The likelihood depends only on the complete current stars at the
source sites. These are finitely many local count variables,
even when the sites are very far apart.

Given the complete current under \(\mathsf P_\psi^S\), the
amplitudes are independent, with kernels
\[
 r_v\mid n\ \sim\
 \begin{cases}
 r^{d_v(n)}\rho_g^+(dr)/M_{d_v(n)},&v\notin S,\\
 r^{d_v(n)}\psi_v(r)\rho_g^+(dr)/M_{d_v(n)}[\psi_v],&v\in S.
 \end{cases}
 \tag{OS5}
\]
Sprinkle a zero-count edge independently with probability
\(1-e^{-\beta r_ur_v}\), and declare positive-count edges open,
as in QMC. Denote this joint law by \(\nu_\psi^S\).

For own-sign insertions, \(\psi_v=1\), OS5 is the same radial
kernel \(r^{d_v}\rho_g^+/M_{d_v}\) at **every** site, including
the sources. It differs from the physical source kernel
\(r^{d_v+1}\rho_g^+/M_{d_v+1}\) at those sites. This change is
retained below; it is not a common physical-source kernel there.

The parity summation in QMC19--QMC20 gives the exact amplitude/FK
marginal
\[
 \boxed{
 \nu_\psi^S(dr,d\omega)=
 \frac{\prod_{v\in S}\psi_v(r_v)\,
                \mathbf1_{\mathcal F_S(\omega)}}{H_\psi(S)}
                         \nu^0(dr,d\omega),}
 \tag{OS6}
\]
where every FK cluster must contain an even number of sites of
\(S\). In the pair own-sign case this is precisely
\(\nu^0(dr,d\omega\mid x\leftrightarrow y)\).
It is a positive source law on counts, amplitudes, and bonds;
physical spin colors are not included in that statement.

## 3. Uniform normalizers and pointwise correlation comparison

### 3.1 The endpoint likelihood is uniformly bounded

The positive moments \(M_j\) are log convex. Equivalently,
tilting a positive radial measure by a higher power of \(r\)
increases the expectation of every increasing function. Thus
\[
 \frac{M_j}{M_{j+1}}\le\frac{M_1}{M_2}=:K_g,
                  \qquad j\ge1.
 \tag{OS7}
\]
For the allowed probes,
\[
 0<a_\psi(j)\le C(1+K_g),\qquad j\ge1,
 \quad
 0<L_{\psi,S}\le B_{g,k,\Psi}<\infty.
 \tag{OS8}
\]
The strict positivity follows from the positive-measure condition
in OS2. The bound is independent of the source locations, source
separation, and the current counts.

To obtain a uniform lower normalizer, use QMC6 at \(t=1\).
Choose an integer \(D\ge1\) with
\(2k e^{\Lambda_k(1)-D}\le1/2\). Then
\[
 \mathsf P^S\{d_v\le D\text{ for every }v\in S\}\ge1/2.
\]
There are only finitely many relevant positive numbers
\(a_\psi(j)\), with \(\psi\in\Psi\) and odd \(1\le j\le D\).
Let \(b_*\) be their minimum, decreased to one if necessary.
On this event, \(L_{\psi,S}\ge b_*^{2k}\), so
\[
 \boxed{
 0<c_{g,k,\Psi}:=\tfrac12 b_*^{2k}
       \le a_{\psi,S}\le B_{g,k,\Psi},\qquad
 \frac{d\mathsf P_\psi^S}{d\mathsf P^S}
                         \le C_{g,k,\Psi}.}
 \tag{OS9}
\]
For the empty source packet use likelihood and normalizer one.
For an infinite catalogue, the same proof works if its linear
growth bound and these finitely many moment lower bounds are
uniform. No compactness assertion for arbitrary nonzero probes
is intended.

All statements so far are uniform in finite graphs of degree at
most six with couplings in \([0,\beta]\), whenever the source
normalizer is positive. QMC's physical fixed-source local limit,
the bounded finite-star likelihood, and OS9 give the own-probe
current local limit in total variation. Applying OS5 and the
sprinkle gives the corresponding joint local limit. To identify
the normalizer even for merely measurable probes, use the
ordinary amplitude/FK law: its fixed local joint records converge
in total variation by the common radial and sprinkle kernels.
For a fixed finite source set, truncate the exploration of its
whole FK clusters and then remove that truncation using critical
nonpercolation, as in QMC19. This identifies
\(H_\psi(S)=E_{\nu^0}[\prod_S\psi_v(r_v)\mathbf1_{\mathcal F_S}]\).
Truncating the amplitudes and using QMC's uniform moments pays
the at-most-linear growth. Thus measurability of a probe, rather
than continuity, is sufficient. The same argument passes the FK
density OS6 to the limit. In particular all source FK clusters
remain finite almost surely at every fixed source set.

### 3.2 A physical-to-own-sign pointwise comparison

For the own-sign choice, OS4 becomes
\[
 L_{s,S}(n)=\prod_{v\in S}\frac{M_{d_v(n)}}{M_{d_v(n)+1}},
 \qquad
 a_{s,S}=\frac{\langle\prod_{v\in S}s_v\rangle}
                     {\langle\prod_{v\in S}\phi_v\rangle}.
 \tag{OS10}
\]
It follows from OS9 that, for every even packet of at most
\(2k\) distinct sites,
\[
 \boxed{
 c_{g,k}\left\langle\prod_{v\in S}\phi_v\right\rangle
 \le\left\langle\prod_{v\in S}s_v\right\rangle
 \le C_{g,k}\left\langle\prod_{v\in S}\phi_v\right\rangle.}
 \tag{OS11}
\]
In particular, writing \(H(x-y)=E(s_xs_y)\) and
\(G(x-y)=E(\phi_x\phi_y)\),
\[
 \boxed{c_gG(x-y)\le H(x-y)\le C_gG(x-y).}
 \tag{OS12}
\]
The diagonal case, absent from the distinct-source construction,
is included by changing the constants using \(H(0)=1\) and
\(0<G(0)<\infty\).

Thus the inherited critical bounds for \(G\) imply
\[
 \frac{c_g}{(1+|x-y|_\infty)^2}
 \le H(x-y)\le\frac{C_g}{1+|x-y|_\infty}.
 \tag{OS13}
\]
This pays a pointwise sign comparison that AM14 had not needed
for its aggregate sign-susceptibility estimate. It also makes
the physical and own-sign variances comparable for every
nonnegative weight array. Entrywise comparison has not been
promoted to a covariance-matrix inequality for arbitrary signed
arrays. Neither OS11 nor OS12 asserts that these ratios converge
to a common scalar or factor into identical endpoint amplitudes.

More generally OS9 proves the same uniform comparability of
\(H_\psi(S)\) to \(H_A\) for the allowed positive odd probes.

### 3.3 The reciprocal-amplitude route and its precise moment scope

The physical source kernel QMC8 is independent over vertices.
At every source in \(S\), its radial exponent is \(d_v+1\ge2\).
For \(0<p<3\), monotone power tilting therefore gives
\[
 E_{\nu^S}(r_v^{-p}\mid n)
   =\frac{M_{d_v+1-p}}{M_{d_v+1}}
   \le\frac{M_{2-p}}{M_2}.
\]
Conditional independence pays the product directly:
\[
 \boxed{
 E_{\nu^S}\prod_{v\in S}r_v^{-p}
      \le\left(\frac{M_{2-p}}{M_2}\right)^{|S|},
                          \qquad0<p<3.}
 \tag{OS14}
\]
There is no extra Hölder division of the exponent by the number
of sources. In particular
\[
 a_{s,S}=E_{\nu^S}\prod_{v\in S}r_v^{-1}
       \ge\left(E_{\nu^S}\prod_{v\in S}r_v\right)^{-1}
       \ge c_{g,k}>0,
 \tag{OS15}
\]
by Jensen and QMC5. This supplies an alternative lower-normalizer
proof specifically for signs. The range \(p<3\) comes from the
integrability of \(r^{2-p}\) at zero. It cannot be extended
uniformly over the finite source-current graphs by this argument:
a degree-one source current has this exact radial behavior.

Directly tilting an amplitude/FK comparison by the reciprocal
product would give only a variation power \(1-1/p<2/3\).
The next section integrates those endpoint amplitudes first and
uses the bounded count likelihood OS10 instead. That retains the
entire QMC exterior modulus.

The joint density relative to the physical source law is
\(a_{\psi,S}^{-1}\prod_{v\in S}\psi_v(r_v)/r_v\). Its fixed
\(L^p(\nu^S)\) norm is uniformly bounded for \(1<p<3\), by
OS14 and \(\psi(r)/r\le C(1+r^{-1})\).
Combining this with QMC5 by Hölder proves every fixed local
quadratic-amplitude exponential moment under \(\nu_\psi^S\),
uniformly in the sources. All fixed exponential count moments
follow more directly from OS9 and QMC6. These bounds apply also
at the source sites; no recordwise amplitude bound is asserted.

## 4. Complete exterior transfer with no exponent loss

Use the local and exterior records of QMC15 and QMC22:
\[
 X_K=(n_{D(K)},r_K,\omega_{E(K)}),\qquad
 O_N=(r_v:v\notin B_N; n_e,\omega_e:e^-,e^+\notin B_N).
 \tag{OS16}
\]
Let \(K\subset B_n\) be fixed and \(N\ge n+3\). Every odd
source site lies outside \(B_N\). The QMC modulus
\(\xi_{k,K}(N)\) is the supremum of its complete-exterior
factorization error over physical source maps of total mass at
most \(2k\); QMC25 proves that it tends to zero.

**Theorem.** Uniformly over the permitted source locations and
probe assignments,
\[
 \boxed{
 \left\|\mathcal L_{\nu_\psi^S}(X_K,O_N)
  -\mathcal L_{\nu^0}(X_K)\otimes
                  \mathcal L_{\nu_\psi^S}(O_N)\right\|_{\rm TV}
        \le C_{g,k,\Psi}\,\xi_{k,K}(N-1)
                  \longrightarrow0.}
 \tag{OS17}
\]
The one-layer shift is needed to reconstruct complete radial
stars in the exterior. The result includes all exterior current
events, exterior FK connectivity events, and their joint
dependence on the exterior amplitudes. It is an averaged joint
variation estimate, not a bound at every exterior record.

### 4.1 Bounded exterior tilting preserves a product comparison

Here is the elementary measure statement used in the proof.
Suppose \(\mu\) is the law of \((L,E)\), and
\(\lambda=\mu_0^L\otimes\mu^E\). Let \(T=T(E)\ge0\), with
\(\|T\|_\infty\le B\) and \(a=E_\mu T>0\).
The two measures have the same \(E\)-marginal, so their
normalizers after multiplying by \(T\) are exactly equal.
Consequently
\[
 \boxed{
 \|\mu^T-\mu_0^L\otimes(\mu^E)^T\|_{\rm TV}
                   \le(B/a)\|\mu-\lambda\|_{\rm TV}.}
 \tag{OS18}
\]
Indeed their signed difference is \(T(\mu-\lambda)/a\).
This calculation retains the normalizer. If \(T\) were a rare
event indicator, the factor \(1/a\) would remain; such arbitrary
conditioning is not made harmless by the lemma.

### 4.2 Apply the tilt on counts before adding amplitudes and bonds

Let \(L=n_{D(K)}\), and let \(E\) contain **all** current
counts on edges with both endpoints outside \(B_{N-1}\).
Project QMC24--QMC25 for the physical source \(A=\mathbf1_S\)
onto this pair. It gives
\[
 \|\mathcal L_{\mathsf P^S}(L,E)
      -\mathcal L_{\mathsf P^0}(L)\otimes
                    \mathcal L_{\mathsf P^S}(E)\|_{\rm TV}
                       \le\xi_{k,K}(N-1).
 \tag{OS19}
\]
Every complete star at a source outside \(B_N\) belongs to
\(E\). Therefore \(L_{\psi,S}\) is \(E\)-measurable.
Apply OS18, OS8 and OS9 to get
\[
 \|\mathcal L_{\mathsf P_\psi^S}(L,E)
      -\mathcal L_{\mathsf P^0}(L)\otimes
                    \mathcal L_{\mathsf P_\psi^S}(E)\|_{\rm TV}
                   \le C_{g,k,\Psi}\xi_{k,K}(N-1).
 \tag{OS20}
\]

The two count records contain everything needed to reconstruct
\((X_K,O_N)\) by a product stochastic kernel:

- At vertices in \(K\), use the ordinary radial kernel from
  \(L\), followed by the internal sprinkle. There is no source
  there, so this is exactly the local kernel of \(\nu^0\).
- At every vertex outside \(B_N\), its complete incident
  star is in \(E\). Apply OS5, with the modified kernel at
  the odd source sites, and then sprinkle the edges whose
  endpoints both lie outside \(B_N\).

Given all counts, the two radial families and their sprinkle
variables are independent. They remain governed by these same
kernels after the unobserved middle counts are integrated out,
because their required stars are already in \(L,E\).
The output exterior law is exactly
\(\mathcal L_{\nu_\psi^S}(O_N)\); it is not the exterior
physical-source law with unmodified endpoint amplitudes.
Applying this product kernel to OS20 proves OS17 by contraction
of total variation.

The explicit inherited three-scale version is, for
\(n+2\le R\), \(R+2<L<N-1\), and any fixed \(\eta<1/3\),
\[
 \begin{split}
 &\left\|\mathcal L_{\nu_\psi^S}(X_K,O_N)
   -\mathcal L_{\nu^0}(X_K)\otimes
                   \mathcal L_{\nu_\psi^S}(O_N)\right\|_{\rm TV}\\
 &\quad\le C_{g,k,\Psi}
       [\epsilon_K(R)+a_{R+1}(L)
                       +C_{g,k,L,\eta}(1+N)^{-\eta}].
 \end{split}
 \tag{OS21}
\]
Choose \(R\), then \(L\), then \(N\), exactly as in QMC25.
This does not assert a power rate for the whole exterior
modulus, since the first two costs presently have no such rate.
It holds at every endpoint direction and aspect ratio.

Exogenous mixtures of the source sets and probe assignments
also obey OS17, including the chosen data in the exterior
record. Selection from an already sampled current is not
included.

## 5. Remote even packets retain their exact local law

Let \(b\) be a fixed nonnegative integer map supported on
\(W\subset K\), and let \(f_b=r^{2b}\). Define
\(\nu_\psi^{S;2b}\) by inserting these additional even powers
in the joint source weights. Its parity is unchanged, and
\[
 \frac{d\nu_\psi^{S;2b}}{d\nu_\psi^S}
      =\frac{f_b}{m_{\psi,S;b}},\qquad
 m_{\psi,S;b}=E_{\nu_\psi^S}f_b,
 \qquad m_b=E_{\nu^0}f_b=H_{2b}>0.
 \tag{OS22}
\]
The moment bounds at the end of Section 3 apply uniformly.
There is also a uniform positive denominator without assuming
GKS for the arbitrary odd probes. Since \(W\cap S=\varnothing\),
OS5 and monotone power tilting give
\[
 E(f_b\mid n)=\prod_{v\in W}
           \frac{M_{d_v+2b_v}}{M_{d_v}}
                  \ge\prod_{v\in W}M_{2b_v}>0.
 \tag{OS23}
\]
This is a prior-moment lower bound, not an identification of
the limiting interacting moment \(m_b\).

For any \(0<\theta<1\), weighted variation in OS17 gives
\[
 |m_{\psi,S;b}-m_b|
              \le C_{g,k,\Psi,b,\theta}\xi_{k,K}(N-1)^\theta,
\]
\[
 \boxed{
 \left\|\mathcal L_{\nu_\psi^{S;2b}}(X_K,O_N)
  -\mathcal L_{\nu^{2b}}(X_K)\otimes
                  \mathcal L_{\nu_\psi^S}(O_N)\right\|_{\rm TV}
       \le C_{g,k,\Psi,b,\theta}\xi_{k,K}(N-1)^\theta.}
 \tag{OS24}
\]
To see the payment, use Hölder against the variation measure
in OS17 and the uniform fixed moments of \(f_b\); then
normalize using OS23. The product measure's local tilt is
exactly \(\nu^{2b}\). The scalar difference in OS24 is bounded
in absolute value; no monotonicity in the general odd probes
has been asserted.

In particular the complete exterior law with the even packet
approaches its law without that packet. On raw currents the
exact multiplier remains
\[
 q_b(n)=\prod_{v\in W}\frac{M_{d_v(n)+2b_v}}{M_{d_v(n)}},
 \qquad
 \frac{d\mathsf P_\psi^{S;2b}}{d\mathsf P_\psi^S}
                      =\frac{q_b}{E_\psi^Sq_b}.
 \tag{OS25}
\]
Projecting the weighted variation estimate onto the exterior
raw-current sigma-field \(\mathscr E_N^n\) gives
\[
 \boxed{
 E_{\mathsf P_\psi^S}
  \left|E_{\mathsf P_\psi^S}(q_b\mid\mathscr E_N^n)-m_b\right|
         \le C_{g,k,\Psi,b,\theta}\xi_{k,K}(N-1)^\theta.}
 \tag{OS26}
\]
For an exterior record that retains amplitudes or FK bonds,
the corresponding density uses \(f_b\), not \(q_b\).

## 6. Bulk averaging under connected own-sign source laws

Let \(f(X_K)\) be a fixed local observable with every fixed
absolute moment uniformly bounded under these source laws and
under \(\nu^0\). Bounded observables, fixed count/amplitude
polynomials, and \(q_b\) meet this condition. Put
\(m_f=E_{\nu^0}f\). For a finite deterministic set \(V\) with
\(\operatorname{dist}_\infty(V,S)>N\), the QMC36 argument,
now using OS17, gives
\[
 \boxed{
 E_{\nu_\psi^S}
  \left|\frac1{|V|}\sum_{u\in V}f_u-m_f\right|^2
 \le C_{g,k,\Psi,f,\theta}
   \left[\frac{|B_{N+c_K}|}{|V|}
                      +\xi_{k,K}(N-1)^\theta\right],
                    \quad0<\theta<1.}
 \tag{OS27}
\]
Here \(c_K\) is a fixed support collar and \(N\) is sufficiently
large compared with that support. For far pairs, the second
observable belongs to the first one's complete exterior record;
its product comparison has mean zero in the centered first
factor. Hölder pays the weighted variation. Near pairs are
counted by \(|B_{N+c_K}|\) and bounded by their uniform second
moments. This proves OS27 without selecting sites from a cluster.

Consequently, whenever \(|V_j|\to\infty\) and
\(\operatorname{dist}(V_j,S_j)\to\infty\), these averages
converge in \(L^2\) to \(m_f\), uniformly over allowed source
packets. In particular, under the actual own-sign connection
bias for a pair,
\[
 \frac1{|V_j|}\sum_{u\in V_j}
             \frac{M_{d_u(n)+2}}{M_{d_u(n)}}
                  \longrightarrow\langle\phi_0^2\rangle
                         \quad\text{in }L^2.
 \tag{OS28}
\]
The limit is the interacting second moment, not \(M_2\).

For a bounded uniformly quasilocal bond mark, first approximate
it uniformly by a cylinder mark, apply OS27, and then remove
that fixed approximation. Thus the conclusion includes the
complete corrected marks \(q\) and \(q^{[2]}\) of
[SC](cluster-mark-spectral-constraints.md) at the sufficiently
large fixed \(g\) where those marks are defined. It concerns
averages over the displayed deterministic bulk sites and their
ordinary mark means. A cluster-selected weighted average is a
different random object.

## 7. Source-cluster avoidance and the limits of conditioning

Let \(C_S\) be the union of all FK clusters meeting \(S\).
For fixed \(m<L<N\), if \(C_S\) enters \(B_m\), one of its
paths to an outside source crosses \(\partial B_L\) inside
\(B_L\). Applying the local projection of OS17 at \(B_L\)
gives
\[
 \nu_\psi^S(C_S\cap B_m\ne\varnothing)
 \le a_m(L)+C_{g,k,\Psi}\xi_{k,B_L}(N-1).
 \tag{OS29}
\]
First choose \(L\) using ordinary FK nonpercolation and then
send \(N\) to infinity. This proves uniform avoidance for the
own-sign and allowed odd-probe source clusters. No growth rate
for \(L\) is inferred.

Conditioning on the opposite, rare event remains costly.
For a pair, the event that its source cluster enters \(B_m\)
forces the same local arm as in AM35--AM36. At a source endpoint
itself, connection to every intermediate boundary is forced.
OS17 excludes that observation region. In particular, uniform
normalizer control in OS9 does not divide out the probability
of a subsequent rare intrusion or a long tangled connection.

## 8. Complete local physical response for the odd source family

The concurrent companion
[finite current insertion, PR](pinned-current-physical-response.md)
proves an exact local Walsh reconstruction, PR15--PR20. Its
kernel extends to the source family here without changing the
source amplitudes or source functionals. Define the signed local
functional
\[
 \lambda_{\psi,S;W}(F)=
  \frac{\mu[(\prod_{v\in S}O_v(\phi_v))F(\phi_W)]}{H_\psi(S)}.
 \tag{OS30}
\]
This is distinct from the positive uncolored law \(\nu_\psi^S\).
For an even Walsh subset \(B\subset W\), choose the same fixed
current shift \(m_B\) as in PR16. Let \(K\) contain \(W\) and
all those fixed paths. If \(S\cap K=\varnothing\), expanding
the pair interactions with the additional local sign insertion
and mapping \(n'\mapsto n'+m_B\) leaves every endpoint factor
\(M_{d_v}[\psi_v]\), \(v\in S\), untouched. Therefore
\[
 \boxed{
 \lambda_{\psi,S;W}(F)
  =\sum_{\substack{B\subset W\\|B|\ {m even}}}
     E_{\mathsf P_\psi^S}
        [T_B^{m_B}(n)K_{B,n}^{\rm del}(f_B)].}
 \tag{OS31}
\]
Here \(f_B\), \(T_B^{m_B}\), and \(K_{B,n}^{\rm del}\)
are exactly PR15--PR17: a finite Walsh coefficient, a positive
polynomially bounded count multiplier, and the local product
radial kernel with the deleted degrees. This repeats the
source-cancellation argument, not the proof of that kernel.
Terms of odd \(|B|\) vanish by global spin-flip symmetry.

The fixed moment bounds needed by PR20 remain uniform. Counts
are controlled by OS9. On \(W\), the source-free radial kernel
is unchanged, and PR19's subquartic envelope follows under the
new law either by the bounded count tilt for this local record
or by OS14 and Hölder. Apply OS20 on the finite stars at \(K\),
then the weighted-variation argument of PR11. For every fixed
\(0<s<4\), \(t\ge0\), and \(0<\theta<1\), this proves
\[
 \boxed{
 \sup_{S\subset B_N^c,\,|S|\le2k}
 \int e^{t\sum_{v\in W}|z_v|^s}
            d|\lambda_{\psi,S;W}-\mu_W|(z)
       \le C_{g,k,\Psi,W,t,s,\theta}
                         \xi_{k,K}(N-1)^\theta\longrightarrow0.}
 \tag{OS32}
\]
The supremum includes the allowed probe assignments, and only
even source sets occur. The dependence on the fixed connecting
paths is included in the constant and \(K\).

In particular, for every fixed subquartic envelope on local
potentials \(B_W\), normalization exactly as in PR21--PR22
gives
\(\mu^{B_W}(\prod_S O_v)/H_\psi(S)\to1\), uniformly over
that class and all remote source sets. This includes distant
own-sign correlation ratios and arbitrary bounded local physical
tests. The conclusion has the inherited qualitative exterior
modulus in OS32. It is not assigned PR3's power rate: the bounded
endpoint tilt was paid using the complete exterior theorem.

## 9. Contribution, remaining gates, and provenance

The physical/own-sign distinction is now paid for complete
source-free bulk/exterior records: the own-sign source does
not require an unproved reciprocal-amplitude estimate or an
exponent-losing tilt. More general positive odd probes have
the same local limiting law and factorization. These statements
use the exact actual quartic source law and retain every
amplitude moment; they do not substitute an Ising reference
law or a finite hardening expansion.

The standalone application to the scalar problem is a scope
improvement. AM's endpoint conditional covariance and endpoint-mean
variation occur at connected roots. SC's exact finite-cluster zero
atom samples source-mass weighted cluster means. Neither is a
deterministic bulk average of OS27. In particular:

- OS17 alone does not prove one-fixed-source local-IIC uniqueness
  or a two-endpoint product law. Those are now paid by the
  separate QC/CI continuation cited above.
- The fixed scalar and its amplitude are selected by that
  continuation. The complete \(O(g^{-3})\) remainder in
  \(q^{[2]}\) is retained; no individual remainder is discarded
  merely because it is small at large g.
- The AQS raw-pair variable X retains its global connection
  event and potentially small mean. Local-compensator averaging
  does not control it. QC instead concentrates its further
  total-current conditional mean Y with the exact normalizer.
- No same-model scale-Cauchy theorem, transverse contraction
  O1, or full non-Gaussian conformal limit is claimed.

Adopted inputs and new steps:

- [QMC](quartic-multisource-comparison.md), published in
  5246e077dba8354740739c7d0d27eec7e71ed3ac, blob
  e16d70bb356a1b4b9164a7a659689b34722750d7: QMC1--QMC8 give
  the source moments, all fixed exponential budgets, local
  limits, and conditional radial kernels; QMC19--QMC29 give
  the exact FK density and complete exterior theorem. These
  are adopted at their stated source-free observation scope.
  OS4--OS15 and the bounded exterior tilt followed by the
  explicitly changed radial kernel are the new bridge.
- [AM], read at the starting revision, blob
  8b8dd209603ae4da732240fa2ed01a603e410f32: AM1--AM3 distinguish
  physical and sign source laws; AM11 and AM21--AM33 retain
  the connected-endpoint determinant and its finite certificate;
  AM35--AM36 pay the actual intrusion-conditioning obstruction.
  OS17 does not erase that obstruction.
- [UD](unrestricted-source-decoupling.md) supplies the unrestricted
  remote-source rate used by QMC25 and hence OS21. No new
  two-point gradient argument is asserted here.
- [SC](cluster-mark-spectral-constraints.md), SC12--SC16 and
  SC46--SC49: the exact scalar zero atom and the complete
  alternative mark. Their vanishing has not been assumed.
- [PR](pinned-current-physical-response.md), read in the
  concurrent batch: PR15--PR20 supply the fixed finite current
  shift and complete local physical reconstruction. OS31 checks
  that its shift leaves the new remote endpoint factors intact;
  OS32 applies it to the local count law actually established here.

The new arguments are exact positive expansions, moment
comparisons, and measure transformations. No simulation or
independent re-audit of unchanged proofs was performed. Only
this new own-unit note was written.

[AM]: https://github.com/TheorySwampland/ising-model-cache/blob/b9a2b376ce246b89cb4991a86884643f8e1ee4e7/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/annular-scalar-matching.md
