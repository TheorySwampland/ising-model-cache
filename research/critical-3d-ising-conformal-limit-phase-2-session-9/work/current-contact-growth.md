# Nonsummable magnetic contacts from the original FK incipient cluster

Date: 2026-10-29 (America/Los_Angeles). Thirteenth exploration batch,
starting from `main@2b532354e5aa6f78bc9cc850e06634421e28062e`.
The complete unit entry was reread. These are author-level exploratory
derivations, not independent review or formal certification. No claim
of literature priority is made.

## 1. Outcome and exact boundary

The positive local contact density introduced in CT5 is not summable
for a nearest-neighbor energy pair in the original critical model:

\[
\boxed{\qquad \sum_{z\in\mathbb Z^3}c_{e_i}(z)=\infty,
                    \qquad i=1,2,3.\qquad}
\tag{CG1}
\]

This statement needs no magnetic normalization premise, proposed
critical exponent, continuum field limit, or two-current collision
condition. Its proof is a local Edwards--Sokal identity followed by
a monotone-coupling argument. The ordinary critical FK configuration
has only finite clusters, whereas the original FK IIC has an infinite
root cluster. Every monotone coupling must add infinitely many edges.
Their expected excess is exactly a constant times the contact mass
in CG1.

A finite-current root-deletion inequality then proves that **at least
one** of the axial-distance-two and face-diagonal contact masses in
the actual tensor is also infinite. Equivalently, the absolute contact
coefficient mass of its complete pair array diverges. This does not
decide whether the axial scalar coefficient `Theta_L` alone diverges:
the face-diagonal masses enter the two plaquette orientations with
opposite signs and their scalar contacts cancel.

The argument gives a non-effective sequence of radii with an explicit
increasing lower bound, but no polynomial or logarithmic rate in the
physical radius. The signed, compensated exterior response in CT35
is still the appropriate Ward quantity.

## 2. Original-model inputs and notation

Let `mu` be the prescribed zero-field, nearest-neighbor critical free
Ising state on `Z^3`. Put

\[
\beta=\beta_c,\qquad t=\tanh\beta,\qquad
p=1-e^{-2\beta},\qquad G(x)=\mu(\sigma_0\sigma_x).
\tag{CG2}
\]

Here `p` is the ordinary Edwards--Sokal FK bond parameter. It is
different from the parameter `t^2` used to complete the parity union
of two original currents.

For any nonzero fixed displacement `d`, retain the original contact
density and add its box sum:

\[
c_d(z)=\lambda_{\sigma_0\sigma_d\sigma_z}-G(d),
\qquad
S_d(L)=\sum_{z\in B_L}c_d(z),\qquad
B_L=[-L,L]^3\cap\mathbb Z^3.
\tag{CG3}
\]

The fixed-odd functional `lambda` is the one adopted in MS3--MS9 and
used in [the collar theorem][CT]. In particular,

\[
\frac{\operatorname{Cov}(\sigma_0\sigma_d,\sigma_z\sigma_y)}{G(y)}
 \longrightarrow c_d(z),\qquad
0\le c_d(z)\le G(z)+G(z-d).
\tag{CG4}
\]

The limit is taken with fixed `d,z`, uniformly in the direction of
`y` tending to infinity. The first statement is CT4--CT5; the
positive upper bound is CT7. Repeated labels remain included.
Set `c_0(z)=0` when a root-deletion formula produces coincident
tensor endpoints.

Let `phi` be the original infinite-volume free FK-Ising measure at
the parameter `p`. Its critical clusters are finite almost surely.
For this model, the needed public input is the vanishing critical
spontaneous magnetization proved by Aizenman, Duminil-Copin and
Sidoravicius, together with the standard Edwards--Sokal relation
between magnetization and wired FK percolation. Free FK is dominated
by wired FK, so it also has no infinite cluster. Countability of the
vertex set makes this simultaneous for every vertex. The relevant
statements are Theorem 1.2 and the nearest-neighbor consequence of
Corollary 1.4 in [ADCS][ADCS].

Panis's [Theorem 1.1][Panis] supplies, in dimension three, the local
all-direction limit

\[
\phi^\infty(F)=\lim_{|y|\to\infty}
                 \phi(F\mid0\leftrightarrow y),
\qquad
\phi^\infty(0\leftrightarrow\infty)=1
\tag{CG5}
\]

for bounded local `F`. These are the only percolation inputs. The
source's results restricted to dimensions above four are not used.

## 3. An exact local FK-edge/contact identity

First work on a finite free graph containing `0,y` and an ordinary
nearest-neighbor edge `e={u,v}`. In its Edwards--Sokal joint law,
conditioning the spins gives

\[
\mathbb E[\omega_e\mid\sigma]
 =p\,\mathbf1_{\{\sigma_u=\sigma_v\}}
 =\frac p2(1+\sigma_u\sigma_v).
\tag{CG6}
\]

Conditioning the bonds instead gives
`E[sigma_0 sigma_y|omega]=1_{0 connected y}`. Applying these two
conditional expectations to the same product yields

\[
\phi_H[\omega_e\mathbf1_{\{0\leftrightarrow y\}}]
 =\frac p2\left\{G_H(y)
             +\mu_H(\sigma_u\sigma_v\sigma_0\sigma_y)\right\}.
\tag{CG7}
\]

Also `phi_H(omega_e)=p(1+G_H(v-u))/2`. Subtract and divide by
`G_H(y)>0`:

\[
\phi_H(\omega_e\mid0\leftrightarrow y)-\phi_H(\omega_e)
 =\frac p2\,
  \frac{\operatorname{Cov}_{\mu_H}
          (\sigma_u\sigma_v,\sigma_0\sigma_y)}{G_H(y)}.
\tag{CG8}
\]

Exhaust the finite graph with `u,v,y` fixed. Then send `|y|` to
infinity. The left side is a one-edge cylinder expectation, so CG5
applies directly. On the right use the fixed-local ratio theorem,
translation invariance of `lambda`, and the fixed-shift ratio
`G(y-u)/G(y)->1`. The result is

\[
\boxed{\quad
\phi^\infty(\omega_{\{u,u+e_i\}})-\phi(\omega_{\{u,u+e_i\}})
       =\frac p2\,c_{e_i}(-u).
\quad}
\tag{CG9}
\]

All collisions, including an edge incident to the IIC root, are
covered by CG7. For example, if `u=0`, the IIC edge probability is
exactly `p`, while its excess is `p(1-G(e_i))/2`.

The identity concerns an actual FK edge. For a pair `0,d` which is
not a nearest-neighbor edge, the same equation with an invented FK
edge is not available in the original model. This distinction is
essential in Section 7.

## 4. Monotone coupling forces infinitely many excess edges

For every bounded increasing cylinder function `F`, FK association
with the increasing event `{0 connected y}` gives

\[
\phi(F\mid0\leftrightarrow y)\ge\phi(F).
\tag{CG10}
\]

The event may first be restricted to a finite box and then increased
to the full connection event. CG5 therefore implies stochastic
domination `phi^infty >= phi`. There is a coupling

\[
(\omega,\omega^\infty)\sim\mathbb Q,
\qquad \omega\le\omega^\infty
\quad\mathbb Q\text{-almost surely},
\tag{CG11}
\]

with the indicated marginals. One can construct it from finite-edge
monotone couplings and compactness of the countable product space;
no special insertion-tolerant coupling is required.

Let `D={e:omega_e=0, omega_e^infty=1}`. If `D` were finite,
every component of `omega^infty` would consist of a finite number
of `omega` components joined by edges in `D`. All such components
would be finite, because every `omega` component is finite. This
contradicts CG5. Hence

\[
\mathbb Q(|D|=\infty)=1,
\qquad
\sum_e[\phi^\infty(\omega_e)-\phi(\omega_e)]
 =\mathbb E_{\mathbb Q}|D|=\infty.
\tag{CG12}
\]

Tonelli is legitimate because each summand is nonnegative. Substitute
CG9 and enumerate each undirected edge as `{u,u+e_i}`, `i=1,2,3`:

\[
\frac p2\sum_{i=1}^3\sum_{u\in\mathbb Z^3}c_{e_i}(-u)=\infty.
\tag{CG13}
\]

The rooted IIC and the original law are invariant under every cubic
symmetry fixing the root. The three directional sums in CG13 are
therefore equal, as extended nonnegative real numbers. This proves
CG1 for each direction.

This is a statement about an expectation difference of local
observables summed over positions. It does not claim that a global
connection event converges under finite-endpoint current laws. Nor
does it use finite energy conditional on the two configurations of
the coupling; that property is not automatic for an arbitrary
monotone coupling.

## 5. A non-effective lower-growth sequence

Let `E(B_r)` contain the nearest-neighbor edges with both endpoints
in `B_r`. Nonpercolation implies, for every fixed `r`,

\[
\phi(B_r\leftrightarrow\partial B_s)\longrightarrow0
                       \quad(s\to\infty).
\tag{CG14}
\]

Indeed, the union of the finitely many clusters meeting `B_r` is
almost surely finite. Choose integers `r_0<r_1<...` such that

\[
\phi(B_{r_k}\leftrightarrow\partial B_{r_{k+1}})\le\frac12.
\tag{CG15}
\]

Under the coupling CG11, the upper configuration has an open path
from the origin to `partial B_{r_{k+1}}`. On the event that the
lower configuration has no connection from `B_{r_k}` to that
boundary, the segment after the path's last visit to `B_{r_k}`
must contain an added edge in
`E(B_{r_{k+1}}) minus E(B_{r_k})`. Otherwise this segment would
be a lower open crossing of the same annulus. Therefore

\[
\mathbb E_{\mathbb Q}
 |D\cap(E(B_{r_{k+1}})\setminus E(B_{r_k}))|\ge\frac12.
\tag{CG16}
\]

These edge annuli are disjoint. Summing CG16 and using CG9 and
cubic symmetry gives

\[
\frac{3p}{2}S_{e_1}(r_k)
 \ge \sum_{e\in E(B_{r_k})}
             [\phi^\infty(\omega_e)-\phi(\omega_e)]
 \ge\frac k2,
\qquad
\boxed{S_{e_1}(r_k)\ge\frac{k}{3p}.}
\tag{CG17}
\]

The first inequality only enlarges the admissible anchors for
directional edges to all of `B_{r_k}`; positivity makes it valid.
No estimate on the growth of `r_k` follows from CG14 alone. In
particular, CG17 is not a logarithmic lower bound at arbitrary
radii.

## 6. A finite-current transfer to the actual tensor pair shapes

For four labelled sites define

\[
K(a,b;z,y)=\operatorname{Cov}
                (\sigma_a\sigma_b,\sigma_z\sigma_y).
\tag{CG18}
\]

The original switching identity CW19 expresses this as the sum
of two crossed positive avoidance terms:

\[
\begin{split}
K(a,b;z,y)={}&G(z-a)G(y-b)
   \mathbb P^{az,by}(a\not\leftrightarrow b)\\
&+G(y-a)G(z-b)
   \mathbb P^{ay,bz}(a\not\leftrightarrow b).
\end{split}
\tag{CG19}
\]

First take a finite free graph containing every neighbor of `a`.
If `z!=a` and `y!=a`, the first current in each term has odd
parity degree at `a`. For `u~a`, on the event that the parity
edge `{a,u}` belongs to that current and the two roots avoid,
delete this parity edge. It changes the first source from `a`
to `u`. The union can only lose an edge, so `u` stays disconnected
from `b`. In the parity representation the exact weight ratio is
`t`; the source partition functions change by
`G_H(u,z)/G_H(a,z)` for the first term, or by its `y` analogue
for the second term. The independent even-count completion has
the same law before and after this source change.

For example, the first crossed term restricted to this odd edge
satisfies

\[
\begin{split}
&G_H(a,z)G_H(b,y)
 \mathbb P_H^{az,by}
       (a\not\leftrightarrow b,\ \{a,u\}\in\zeta_1)\\
&\hspace{7mm}\le
tG_H(u,z)G_H(b,y)
 \mathbb P_H^{uz,by}(u\not\leftrightarrow b).
\end{split}
\tag{CG20}
\]

This is the finite-endpoint counterpart of RT15, with its source
normalizations retained instead of sending both endpoints to
infinity. The case `u=b` contributes zero because the original
odd edge would already connect the roots. The case `u=z` is
permitted: the new first current is then sourceless, as dictated
by parity cancellation.

At least one incident parity edge exists. Sum CG20 over all
neighbors of `a`, apply the same argument to the other crossed
term, and exhaust the finite graph. This proves the actual
spin-covariance inequality

\[
\boxed{\quad
K(a,b;z,y)\le t\sum_{u:\,u\sim a}K(u,b;z,y),
\qquad a\notin\{z,y\}.
\quad}
\tag{CG21}
\]

No derivative of the spin ratio or global IIC avoidance limit has
entered this proof.

Set `a=0,b=e_1`, divide by `G(y)`, and send `|y|` to infinity.
The fixed-shift ratio and CG4 give, for `z!=0`,

\[
c_{e_1}(z)\le t\sum_{u:\,u\sim0}c_{e_1-u}(z-u).
\tag{CG22}
\]

The six terms are one zero coincident-pair term, one axial term,
and four face-diagonal terms. Add the omitted source collision
`c_{e_1}(0)=1-G(e_1)`, sum over `B_L`, and use cubic symmetry:

\[
\boxed{\quad
S_{e_1}(L)\le1-G(e_1)
      +t\{S_{2e_1}(L+1)+4S_{e_1+e_2}(L+1)\}.
\quad}
\tag{CG23}
\]

Consequently,

\[
\boxed{\quad
S_{2e_1}(L)+4S_{e_1+e_2}(L)\longrightarrow\infty.
\quad}
\tag{CG24}
\]

Because both are monotone nonnegative sums, at least one of the
two individual limits is infinite. At the selected scales in CG17,

\[
S_{2e_1}(r_k+1)+4S_{e_1+e_2}(r_k+1)
 \ge\frac1t\left\{\frac{k}{3p}-[1-G(e_1)]\right\}.
\tag{CG25}
\]

For comparison, the previously established coefficientwise FK
thermal envelope EC13 along a two-edge path bounds each of these
distance-two densities above by `t^(-1)` times the two corresponding
translated nearest-neighbor densities. This is an upper envelope;
it cannot reverse CG23 to force either individual distance-two
sum to diverge.

## 7. What this does and does not decide for the stress contacts

Return to the actual symmetric collars
`K_d(L)=B_L union (d+B_L)` and put

\[
S_d^{\rm col}(L)=\sum_{z\in K_d(L)}c_d(z),\qquad
\Theta_L=\frac\beta2 S_{2e_1}^{\rm col}(L).
\tag{CG26}
\]

The box and collar sums have the same finite/infinite total-mass
alternative. The absolute coefficient mass of the unchanged CT2
tensor array is

\[
\begin{split}
\mathcal V_L
&=\sum_t|q_t|S_{d_t}^{\rm col}(L)\\
&=\frac{3\beta}{2}S_{2e_1}^{\rm col}(L)
                         +6\beta S_{e_1+e_2}^{\rm col}(L)\\
&=\frac{3\beta}{2}
  \{S_{2e_1}^{\rm col}(L)+4S_{e_1+e_2}^{\rm col}(L)\}
 \longrightarrow\infty.
\end{split}
\tag{CG27}
\]

The factor `6 beta` counts the two plaquette pair families for
each of the three offdiagonal components, with their actual CT2
coefficients. Thus an absolute summability claim for all actual
microscopic tensor-source contact densities is false in the
prescribed model. The upper bound remains `V_L<=C chi(L+3)`.

This does **not** prove `Theta_L->infinity`. If only the face-diagonal
sum were infinite, its two leading scalar contacts would still
cancel exactly between the `+beta` and `-beta` plaquette families
in CT29. Nor does CG27 by itself show divergence of the complete
tensor response or the original residual: the signed exterior
current term remains present.

The exact object from CT35 is still

\[
\mathcal F_{a,L}(h;f,g)
 =\mathcal E_{a,L}(h;f,g)-\Theta_L B_a(h;f,g).
\tag{CG28}
\]

The present result establishes that one cannot justify the removal
of all local contacts by an absolute finite total contact mass.
It does not change the collar comparison or its slowly growing
radius construction. If a separate argument establishes axial
divergence, CG28 already retains precisely the compensating scalar
term that must then accompany it.

### Why an arbitrary pair is not an FK edge

For a non-nearest-neighbor pair `u,v`, the four-spin function
contains configurations pairing `u` with one magnetic source and
`v` with the other. Consequently it is not generally true that
`c_{v-u}(-u)` equals
`phi^infty(u connected v)-phi(u connected v)`.
An increasing local approximation to the pair-connection event
does give the one-sided bound

\[
c_{v-u}(-u)\ge
 \phi^\infty(u\leftrightarrow v)-G(v-u),
\tag{CG29}
\]

but it does not supply a uniform comparison of axial connection
increments to nearest-neighbor edge increments.

For a two-edge path `(u,w,v)`, one can see the additional terms
without taking any global connection limit. The local
Edwards--Sokal identity is exactly

\[
\begin{split}
&\phi^\infty(\omega_{uw}\omega_{wv})
                   -\phi(\omega_{uw}\omega_{wv})\\
&\qquad=\frac{p^2}{4}
 \{c_{w-u}(-u)+c_{v-w}(-w)+c_{v-u}(-u)\}.
\end{split}
\tag{CG30}
\]

It follows by multiplying the two independent conditional bond
probabilities in the Edwards--Sokal law and expanding
`(1+sigma_u sigma_w)(1+sigma_w sigma_v)`. Subtracting the two
nearest-neighbor terms from this positive path increment is a
signed operation, so positivity alone does not force the axial
term to have infinite total mass.

## 8. Sources, failed shortcuts, and next estimate

The elementary coupling proof uses only the precise public inputs
listed in Section 2. Both primary sources were read in this batch.
The spin/current contact definitions, fixed-local projection and
collision bookkeeping come from [CT][CT], [MS][MS], and [CW][CW]
at the pinned starting main. The parity deletion in CG20 extends
the source transport mechanism of [RT15][RT] to finite remote
endpoints; its finite-volume source weights are shown explicitly.

Two tempting stronger conclusions remain unproved. A finite-energy
bound for one FK configuration does not automatically hold after
conditioning on the other member of a chosen monotone coupling.
Thus locally rerouting an added edge into an axial connection needs
a new, valid measure comparison. Also, a null-event equivalence
between two-root avoidance conditions does not give a quantitative
comparison of these positive contact densities or their divergent
sums.

A simple local-resampling attempt also gives no strict transfer.
For a two-edge path, even a lower bound of the form
`Delta E[omega_e omega_f]>=t Delta E[omega_e]`, with
`Delta E=phi^infty E-phi E`, would combine with CG9 and CG30 only
to give

\[
c_d\ge t\,c_e-c_f,
\qquad \frac{2t}{p}-1=t.
\tag{CG31}
\]

Here the source locations in the three coefficients are the
translated ones specified in CG30. After summing over translations,
the two nearest-neighbor masses agree, so this lower bound has no
positive divergent part. The geometric obstruction is that outside
wiring can already connect the two outer endpoints while changing
the intermediate nearest-neighbor connections. We do not adopt a
uniform comparison from this resampling attempt.

There is an explicit two-edge version of this obstruction. Wire the
outer endpoints of a path `u--w--v` together through the exterior,
leaving `w` separate. The two path edges become parallel FK edges
between the same two vertices. With `q=2`, their normalizing factor
after removing one common factor of `q` is
`D=2(1-p)^2+2p(1-p)+p^2`. If `A` is the event that at least one
path edge is open, direct enumeration gives

\[
\begin{array}{c|cc}
 &\mathbb E\omega_e&\mathbb E(\omega_e\omega_f)\\ \hline
\text{unconditioned}&p/D&p^2/D\\
\text{conditioned on }A&1/(2-p)&p/(2-p).
\end{array}
\qquad
\Delta\mathbb E(\omega_e\omega_f)
 =\frac p2\{\Delta\mathbb E\omega_e+\Delta\mathbb E\omega_f\}.
\tag{CG32}
\]

Both edge increments are strictly positive for `0<p<1`, but the
outer spin product is fixed to one by the wiring. Thus its
response is zero, exactly the equality threshold in CG30. This
finite conditional example rules out a strict positive transfer
uniform over all outside wirings. It is not a counterexample to
axial nonsummability in the original critical infinite-volume law.

The next specific question is whether an original-model estimate
can transfer CG1 or CG24 to axial contact mass alone, for example a
uniform positive comparison after summing a fixed finite family of
root locations. A rate for the already proved nearest-neighbor
nonsummability would require quantitative cluster-radius input
beyond the nonpercolation used in CG14. Neither question is resolved
here. The current collision conditions, signed Ward estimates,
continuum stress construction, and full conformal-limit proposition
remain open.

[ADCS]: https://www.unige.ch/~duminil/publi/Ising3d.pdf
[Panis]: https://arxiv.org/html/2406.15243v2
[CT]: current-stress-local-transport.md
[MS]: matched-scalar-response.md
[CW]: two-source-current-stress.md
[RT]: rooted-current-transport.md

## Fourteenth-batch continuation: axial divergence is resolved

The axial-growth question left open in Sections 1, 7 and 8 is
superseded by [AC1--AC14b](axial-contact-response.md). AC2 proves
a two-sided comparison of `c_u(z)` and `c_v(z)` outside a fixed
microscopic core for every two fixed nonzero pair displacements.
It adopts the published Aizenman--Grimmett local current surgery
and supplies a finite three-state summed-weight bound, retaining
both remote source labels and complete avoidance. Together with
CG1 this proves that every fixed pair contact mass is infinite;
in particular **`Theta_L->infinity`**. Actual collar increments
and ratios are controlled in AC13--AC14b, without a growth exponent
or convergence of those ratios. The failed two-edge outside-wiring
comparison CG32 remains valid and is not the mechanism used by AC.

[TR1/TR9](trace-contact-renormalization.md) then prove that the
bare trace response to `Phi_a(f)^2` and to every fixed nonzero
real source `exp(t Phi_a(f))` tends to negative infinity, for
nonnegative compact `f` at exact variance normalization and
`h=psi I`, with `psi>=0` equal to one on its support.

TR20--TR27 construct a bounded running nearest-neighbor thermal
subtraction, `kappa_L=Theta_L/S_L^nn`, which cancels the complete
leading collar, with the stated QSC error at its explicit radius.
Its signed exterior sum remains in the Ward equation. Neither
a limit of `kappa_L` nor the required exterior Ward estimate is
proved. These continuations resolve axial nonsummability, not
the continuum stress or the original conformal-limit problem.
