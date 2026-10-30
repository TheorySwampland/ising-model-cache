# A coherent local lift of the adaptive response law

Date: 2026-10-30 (UTC). Forward continuation of the unit publication
e452aaf074acf517e4fafc26c3fc84aec0c2c291, with main intake
976572e071455ab92ea5c0dc8cb0996f9274673a. The complete ENTRY and root
guide were read. This is an author derivation using the already
established ordinary-separator susceptibility bound, not a new mass
certificate or an independent audit.

## 1. Result and retained strong object

The adaptive BRS response code now has a coherent constructive
zero-source representation as a local random output of the autonomous
BSG stopping-record Gibbs law. The hidden decoder is sampled on the
whole lattice using shared randomness. Its coding radius has a
uniform exponential tail, including at admissible records with
infinite hidden components. Neither a finite-component hypothesis
nor an actual-law exceptional-component probability enters this
sampling theorem.

A spatially local truncation produces one full raw spin configuration
in the same rectangular stopping fiber. Its response labels are
therefore globally compatible. The truncation has local failure
certificates whose complete positive connected costs are paid
uniformly over the retained law. Under the actual critical retained
law, the adaptive code keeps its subarea entropy and a graded joint
depth bound. The latter uses Cauchy--Schwarz and explicitly loses
part of the original rarity exponent.

Combining this channel with a finite-range BSG action gives an
explicit finite-range *latent* weight: the stopping record, independent
randomness and deterministic local output constraints. The strong
stopping record remains part of this representation. No summable
code-only interaction, hard response-posterior mass, or compressed
critical RG closure is asserted.

## 2. Fixed ordinary hidden kernel

Use the BSG fixed phase and cell side \(n=2^N\ge2\), with \(m=n+1\).
Write \(\mathcal R\in\Omega\) for its admissible timed record and
\(\mathcal T_{\rm stop}\) for the stopping map, to distinguish it
from the adaptive response map \(C\). All open-cell interiors and
every revealed separator spin are visible. Its hidden set is
\[
 H(\mathcal R)=\bigcup_{z:v_z=\infty}S_z
       \subset\Sigma_m .
 \tag{BRL1}
\]
BSG5 gives the pointwise rectangular identity
\[
 \mathcal T_{\rm stop}^{-1}\{\mathcal R\}
 =\{\sigma:\sigma_{H(\mathcal R)^c}
                    =\mathcal R_{\rm visible}\}.
 \tag{BRL2}
\]
Let \(K_{\mathcal R}^h\) be the unique ordinary ferromagnetic pair
kernel on \(H(\mathcal R)\), with original bonds, all visible pins,
and the prescribed real one-spin field \(h\). Each \(h_i\) is finite;
the bounded-field premise is needed when invoking BSG's action norm,
not for the coupling estimate below.

The adopted BM/BLD input supplies a common nonnegative covariance
envelope \(\mathcal G(i,j)\) on the original separator such that
\[
 0\le {\rm Cov}_{D,b}(\sigma_i,\sigma_j)
       \le\mathcal G(i,j),\qquad
 \sup_i\sum_j\mathcal G(i,j)\le\chi=105.
 \tag{BRL3}
\]
This holds on every finite induced hidden subgraph \(D\), after
arbitrary additional raw pins and at every real field \(b\).
For example one can take the zero-field infinite-separator
correlation envelope obtained by increasing finite volumes; the
inherited finite row bound passes to that limit. Only its row sum,
rather than its previously proved exponential spatial tail, is
used in the new dynamics argument.

## 3. An attractive block update with a uniform contraction

Choose an odd integer \(\ell=2L+1\) and put
\[
 B_z=z+\{-L,\ldots,L\}^3,\quad
 V=\ell^3,\quad b=6\ell^2,\quad
 a=\frac{6\beta_c\chi}{\ell}<1,\quad \gamma=1-a.
 \tag{BRL4}
\]
Here \(b\) counts the exterior nearest-neighbor boundary sites of a
full cube. At every \(z\in\mathbb Z^3\) put an independent Poisson
clock of rate \(V^{-1}\). A ring replaces all spins of
\(H(\mathcal R)\cap B_z\) by their exact conditional ordinary pair
law, keeping visible pins and the current hidden exterior fixed.
An empty hidden intersection has no effect. Every hidden site is
updated at total rate one, irrespective of the mask.

The inherited bound \(\beta_c\le1531/6000\) allows the concrete
choice \(\ell=323\); it gives \(a<1/2\), hence \(\gamma>1/2\).
The result also holds for any odd \(\ell>6\beta_c\chi\).
These constants establish finiteness and uniformity; they are not
intended as an efficient implementation.

Each update has a shared-randomness realization monotone in its
hidden boundary spins. A direct finite construction is enough:
inside the block run a fixed-order single-site heat-bath chain
using common uniforms. Those maps are monotone because the
couplings are nonnegative. Use the same entire past for all
finitely many block boundary configurations. Since all local
fields are finite, a full sweep has a strictly positive chance
to force every updated spin to plus, uniformly over its initial
state and those finitely many boundary configurations. Such a
sweep occurs in the past almost surely. The resulting common
limit has the exact block Gibbs marginal and is monotone in
the boundary. One independent uniform tape at each Poisson
ring implements this block map. No finite-time efficiency bound
for the internal sampler is needed.

For ordered hidden exteriors \(\eta^-\le\eta^+\), consider the
two coupled outputs of a block ring. Flipping one exterior
spin at \(j\) changes the field at its internal neighbors by
\(2\beta_c\). Finite field differentiation, BRL3, and monotonicity
therefore give, for \(i\in H\cap B_z\),
\[
 \Pr\{\sigma_i^{z,+}\ne\sigma_i^{z,-}\}
 \le
 \sum_{\substack{j\in H\setminus B_z\\
                 \eta_j^-\ne\eta_j^+}}
   \beta_c\sum_{\substack{k\in H\cap B_z\\ k\sim j}}
                          \mathcal G(i,k).
 \tag{BRL5}
\]
For an ordered Bernoulli coupling the disagreement probability is
half the difference of spin means. This accounts for the coefficient
\(\beta_c\), rather than \(2\beta_c\), in BRL5. The bound concerns
the ordinary block law at every interpolating real field.

Let \(p_i(t)\) be the disagreement probability for two ordered
versions of the entire block dynamics. Averaging BRL5 over the
clocks gives a nonnegative influence matrix \(A\) with
\[
 \dot p_i(t)\le-p_i(t)+\sum_jA_{ij}p_j(t),\qquad
 \sup_i\sum_jA_{ij}\le a.
 \tag{BRL6}
\]
The row estimate has a simple geometric proof. For each oriented
nearest-neighbor edge \(k\sim j\), exactly \(\ell^2\) cube centers
have \(k\in B_z,j\notin B_z\). Requiring \(i\in B_z\) can only
decrease their number. Consequently
\[
 \begin{split}
 \sum_jA_{ij}
 &\le \frac{\beta_c}{\ell^3}
    \sum_k\mathcal G(i,k)
       \sum_{j\sim k}
          \#\{z:i,k\in B_z,\ j\notin B_z\}\\
 &\le\frac{6\beta_c}{\ell}
                 \sum_k\mathcal G(i,k)\le a .
 \end{split}
 \tag{BRL7}
\]
Missing vertices and visible pins only remove terms. The integral
form of BRL6 and Gronwall's inequality yield
\[
 \sup_i p_i(t)\le e^{-\gamma t}
 \quad\hbox{when initially }p_i(0)\le1.
 \tag{BRL8}
\]
One can first derive this in finite hidden volumes with a common
fixed exterior. The same graphical construction below defines the
infinite dynamics and passes the bound to it.

## 4. Finite causal cones and exact simultaneous sampling

Attach all clocks and their internal uniform tapes on the negative
time half-line, independently between centers; call the resulting
product randomness \(U\). For fixed \(t<\infty\), evaluating one spin
at time zero requires only a finite backward causal cone almost
surely. At an update a queried site is replaced by at most \(b\)
possible boundary ancestors, each at sup-norm distance at most
\(\ell\) from it. Each queried site encounters clocks at total
rate one. The ancestor exploration is bounded by a finite-rate
branching process with mean size at most \(e^{bt}\), so it is
nonexplosive.

A more useful explicit bound counts ordered update paths. The
expected number of possible paths of \(k\) successive updates
in a time interval of length \(t\) is at most
\[
 \frac{(bt)^k}{k!}.
 \tag{BRL9}
\]
Indeed the sum of rates of clocks containing a given site is one,
each update has at most \(b\) next boundary choices, and the ordered
time simplex has volume \(t^k/k!\). Repeated clock centers cause no
problem: distinct chronologically ordered Poisson rings have the
same factorial moment calculation. This is an upper bound on the
full potential cone, before deleting any visible or absent vertex.

Run the dynamics from time \(-t\) with every hidden spin initially
minus, and again with every hidden spin initially plus, using the
same \(U\) and the same visible record. Denote the outputs at time
zero by \(\sigma^{-,t}\le\sigma^{+,t}\). For increasing past times
the lower outputs increase and the upper outputs decrease. BRL8
gives
\[
 \Pr_U\{\sigma_i^{-,t}\ne\sigma_i^{+,t}\mid\mathcal R\}
       \le e^{-\gamma t}.
 \tag{BRL10}
\]
Thus each site coalesces after a finite past time almost surely.
For a fixed record this holds simultaneously for all countably
many sites. Define \(\sigma(\mathcal R,U)\) by these coalesced
values, copying the visible spins.

Every ordinary Gibbs measure \(K_{\mathcal R}^h\) is invariant under
each exact block update. Starting an independent sample from this
kernel at time \(-t\) and using the same clocks sandwiches it
between \(\sigma^{-,t}\) and \(\sigma^{+,t}\). Their probability of
disagreement on a finite target set tends to zero by BRL10.
It follows that
\[
 {\cal L}_U(\sigma(\mathcal R,U))=K_{\mathcal R}^h,\qquad
 \mathcal T_{\rm stop}(\sigma(\mathcal R,U))=\mathcal R.
 \tag{BRL11}
\]
The second identity is pointwise on the set where the sampler is
defined, by BRL2. On its null nontermination set one may choose
the visible-plus completion to define a measurable map everywhere.
The probability-one set may depend on \(\mathcal R\); no single
universal null-set assertion over all records is required.

For a quantitative spatial version take
\[
 t_k=\frac{k}{4eb},\qquad
 r_k=(k+1)\ell,\qquad
 \epsilon_k=e^{-\gamma t_k}+4^{-k}
       \le2e^{-\gamma k/(4eb)},\quad k\ge1.
 \tag{BRL12}
\]
The factorial bound \(k!\ge(k/e)^k\) makes BRL9 at \(t=t_k\)
at most \(4^{-k}\). Check coalescence at the successive times
\(t_1,t_2,\ldots\). If it has occurred by \(t_k\), and the causal
cone has no path of \(k\) updates, the output is determined from
the visible record, mask and prescribed fields within radius
\(r_k\), and from clock seeds centered in that radius. The extra
one-block margin in \(r_k\) covers the entire block parameters
and its adjacent pins. Therefore the exact sampler has a coding
radius \(\mathscr C_i\) satisfying
\[
 \sup_{\mathcal R\in\Omega}
   \Pr_U\{\mathscr C_i>r_k\mid\mathcal R\}
       \le\epsilon_k .
 \tag{BRL13}
\]
This proves an exponential tail in microscopic distance with
constants independent of \(n\), the mask, component size and
finite real background fields. The exact field is a factor of
the strong record together with independent noise, not a factor
of independent noise alone.

## 5. A finite-range channel preserving the whole stopping fiber

For each site explore only to time \(-t_k\), aborting if an
ancestral path reaches \(k\) updates. If there is no abort and
the two extreme initializations agree, use that common output.
Otherwise output plus at that hidden site. Copy every visible
spin in all cases. Denote this local map by
\(\sigma^{[k]}(\mathcal R,U)\) and its local failure indicator by
\(E_i^{[k]}\); it is zero at visible sites.

The complete array is defined using the same global seeds for
every site. Its definition is independent of a later observation
window. Both the output and the failure indicator read only
radius \(r_k\) of their record and noise inputs, and
\[
 \begin{split}
 \mathcal T_{\rm stop}(\sigma^{[k]}(\mathcal R,U))&=\mathcal R,\\
 {\bf1}_{\{\sigma_i^{[k]}\ne\sigma_i\}}
     &\le E_i^{[k]},\\
 \sup_{\mathcal R}\Pr_U(E_i^{[k]}=1\mid\mathcal R)
     &\le\epsilon_k .
 \end{split}
 \tag{BRL14}
\]
In particular this gives, for every finite raw target \(F\),
\[
 \sup_{\mathcal R}
 \|K_{\mathcal R}^h|_F-
        {\cal L}_U(\sigma^{[k]}_F\mid\mathcal R)\|_{\rm TV}
       \le\min\{1,|F\cap H(\mathcal R)|\epsilon_k\}.
 \tag{BRL15}
\]
Any common complete output channel from these raw spins satisfies
the same bound by coupling and projection. There is no output
alphabet factor. The fallback can change support, so a uniform
two-sided relative-entropy assertion is not made here.

## 6. Complete adaptive codes and local failure activities

Return to \(h=0\). Let \(C_Q(S)\) be the actual BRS adaptive code:
its first-success resolution, rounded low means and finite centered
shape label, computed from the original six faces \(B_Q\).
Those faces contain \(6n^2\) sites. The entire map is fixed before
sampling or tilting. Put
\[
 C_Q=C_Q(\sigma_{\Sigma_m}),\quad
 C_Q^{[k]}=C_Q(\sigma^{[k]}_{\Sigma_m}),\quad
 E_Q=\max_{i\in B_Q}E_i^{[k]},\quad
 p_k=\min\{1,6n^2\epsilon_k\}.
 \tag{BRL16}
\]
Then \(C_Q^{[k]}=C_Q\) whenever \(E_Q=0\). Both complete code
fields are obtained from one full separator configuration, and
all deterministic code compatibility is preserved.

For a safe coarse support radius and number of colors use
\[
 a_k=3+\left\lceil r_k/m\right\rceil,\qquad
 c_k=(2a_k+1)^3.
 \tag{BRL17}
\]
Grouping clock centers by ownership blocks, \(E_Q\) depends on
noise in \(N_{a_k}(Q)\). A residue coloring modulo \(2a_k+1\)
makes these noise families disjoint within each color. Conditional
on the entire stopping record they are independent, and every
one-cell conditional probability is at most \(p_k\). Choosing
the color containing the largest number of requested cells gives
\[
 \Pr_U(E_Q=1\ \forall Q\in I\mid\mathcal R)
       \le p_k^{|I|/c_k}.
 \tag{BRL18}
\]
This survives averaging over **any** law of \(\mathcal R\).
It does not assume independence of the record itself.

Let \(\mathcal M_D(\mathcal R,U,d\omega)\) be any normalized
positive kernel retaining, if desired, the whole output and code.
For a connected cell set \(D\) define
\[
 {\cal A}_D(d\omega)
   =E\left[{\bf1}_{\{E_Q=1,\ Q\in D\}}
                  \mathcal M_D(\mathcal R,U,d\omega)\right].
 \qquad \|{\cal A}_D\|_{\rm var}\le p_k^{|D|/c_k}.
 \tag{BRL19}
\]
Additional maximal-component or neighboring-success restrictions
only reduce this mass. With coarse sup-norm adjacency of degree
26, the inherited elementary animal count gives
\[
 \sum_{D\ni Q_0\atop D\ {\rm connected}}
       e^{\alpha|D|}\|{\cal A}_D\|_{\rm var}
 \le \frac{z_k}{1-676z_k},\qquad
 z_k=e^\alpha p_k^{1/c_k},\quad676z_k<1.
 \tag{BRL20}
\]
These are complete positive error submeasures. They are not a
signed logarithmic expansion or a factorization of disconnected
activities after averaging the strong record.

## 7. Actual code entropy and the mixed graded cost

Sample the exact zero-source stopping law
\(\nu_{\rm stop}=(\mathcal T_{\rm stop})_*\mu\), independently of
\(U\). BRL11 and BSG's physical reconstruction give
\[
 (\sigma(\mathcal R,U))_*\bigl(\nu_{\rm stop}\otimes P_U\bigr)
        =\mu .
 \tag{BRL21}
\]
Thus \(C\) has precisely the BRS code law. For a finite family
\(\Lambda\), the coupling above yields a joint estimate retaining
the entire strong input record:
\[
 \|{\cal L}(\mathcal R,C_\Lambda)-
       {\cal L}(\mathcal R,C_\Lambda^{[k]})\|_{\rm TV}
       \le\min\{1,|\Lambda|p_k\}.
 \tag{BRL22}
\]
Although the formal mean/shape alphabet is large, the image of a
single local map has at most \(2^{6n^2}\) elements. If
\(\delta_Q=\Pr(C_Q^{[k]}\ne C_Q)\le p_k\), elementary conditional
entropy bounds under this coupling give
\[
 |H(C_Q^{[k]})-H(C_Q)|
       \le h_2(\delta_Q)+6n^2(\log2)\delta_Q.
 \tag{BRL23}
\]
For instance, conditional on the mismatch indicator and the other
code, the original code is known on agreement and has at most
\(2^{6n^2}\) possibilities otherwise. Applying this in both
directions proves BRL23. If \(p_k\le1/2\), it may be used on the
right in place of \(\delta_Q\).

There is also a joint graded bound, with an explicit loss. Write
\(D_Q,D_Q^{[k]}\) for the two BRS excess depths and
\(D_{\max}=N-J_0\). Recall BRS6--BRS8 at \(X=0\):
\[
 q=2^{1/256}e^{-K/512},\quad r=e^{-\kappa/512},\quad
 w(v)=\frac{q e^v(1-r)}{1-re^v},\qquad
 E\prod_{Q\in I}e^{vD_Q}{\bf1}_{D_Q\ge1}
       \le w(v)^{|I|}.
 \tag{BRL24}
\]
For \(u\ge0\) assume \(re^{2u}<1\). Put
\(Y_Q=e^{uD_Q}{\bf1}_{D_Q\ge1}\).
Pointwise,
\[
 e^{uD_Q^{[k]}}{\bf1}_{D_Q^{[k]}\ge1}
       \le Y_Q+e^{uD_{\max}}E_Q.
 \tag{BRL25}
\]
After expanding the product, the term with failures on \(J\subset I\)
is bounded using Cauchy--Schwarz:
\[
 \begin{split}
 E\left[\prod_{Q\in I\setminus J}Y_Q\prod_{Q\in J}E_Q\right]
 &\le
 \left(E\prod_{Q\in I\setminus J}Y_Q^2\right)^{1/2}
       \Pr(E_Q=1\ \forall Q\in J)^{1/2}\\
 &\le w(2u)^{|I\setminus J|/2}p_k^{|J|/(2c_k)}.
 \end{split}
 \tag{BRL26}
\]
Conditional seed independence does **not** give independence
between failures and the exact decoded depths. BRL26 is the
step that pays their dependence. Summing all subsets gives
\[
 E\prod_{Q\in I}e^{uD_Q^{[k]}}{\bf1}_{D_Q^{[k]}\ge1}
       \le \widehat w_k(u)^{|I|},\qquad
 \widehat w_k(u)=\sqrt{w(2u)}
             +e^{uD_{\max}}p_k^{1/(2c_k)}.
 \tag{BRL27}
\]
Complete positive graded component submeasures consequently obey
the BRS11 rooted bound with \(w(u)\) replaced by
\(\widehat w_k(u)\). This statement uses the actual critical
retained law in BRL21. It is not automatically assigned to every
Gibbs state of a truncated strong action or to an arbitrary
noise-dependent source tilt.

### A bounded coarse range with the complete adaptive grade paid

Take the BRS19 schedule, \(K=k_0\log n\),
\(\kappa=16\cdot64(M_n+2)\log4\), and
\(u_n=(M_n+1)\log4\). Then
\[
 re^{2u_n}=4^{-2},\qquad
 \sqrt{w(2u_n)}=n^{-k_0/1024+o(1)},\qquad
 e^{u_nD_{\max}}\le n^{2(M_n+1)}.
 \tag{BRL28}
\]
Here \(M_n=O(\log\log n/\log\log\log n)\). Fix \(s_0>0\), set
\(c_*=9^3=729\), and choose
\[
 \Lambda_n=2c_*[\,2(M_n+1)+s_0\,],\qquad
 k_n=\left\lceil\frac{4eb}{\gamma}
             [(\Lambda_n+2)\log n+\log12]\right\rceil .
 \tag{BRL29}
\]
Then \(k_n=O(M_n\log n)\) and \(r_{k_n}=o(n)\). For sufficiently
large \(n\), \(a_{k_n}=4,c_{k_n}=c_*\), and BRL12 gives
\(p_{k_n}\le n^{-\Lambda_n}\). In particular
\[
 \widehat w_{k_n}(u_n)
       \le n^{-k_0/1024+o(1)}+n^{-s_0}\longrightarrow0,
 \qquad
 H(C_Q^{[k_n]})=n^{o(1)}=o(n^2).
 \tag{BRL30}
\]
The entropy assertion follows from BRS20 and BRL23. Every
representative code function still has BRS's deterministic
all-record source error, since the approximate code is computed
from an actual full separator configuration. The displayed small
graded parameter loses half the original \(q\) exponent; that loss
has not been hidden in a prefactor.

## 8. An explicit finite-range latent weight

Let \(\Phi^{[R]}_0\) be the BSG radius-\(R\) truncation, on its same
finite local constraint space \(\Omega\), and choose any Gibbs state
\(\lambda_R\) for it. Independently sample the product noise \(U\),
and form \(\sigma^{[k]}\) and \(C^{[k]}\) as above.

The selected joint law is specified without an initial true-spin
sample by
\[
 \widehat\Pi_{R,k}
   =\lambda_R(d\mathcal R)\,P_U(dU)\,
       \delta_{\sigma^{[k]}(\mathcal R,U)}(d\widehat\sigma)\,
       \delta_{C(\widehat\sigma_{\Sigma_m})}(d\widehat C).
 \tag{BRL31}
\]
For fixed \(R,k,n\) this has an explicit finite-range latent
interaction: the strong record interaction \(\Phi^{[R]}_0\),
its BSG local admissibility equations, independent seed priors,
and the deterministic local equations defining
\(\widehat\sigma_i,\widehat C_Q\). In a finite volume, every
crossing interaction and every output constraint touching that
volume is included. Relative to the record counting measure and
product seed measure, the weight consists exactly of their
exponential record weight times these indicator constraints.
Summing over all outputs is one for each input.

The seed at a clock center is a Poisson timetable with uniform
marks, a standard Borel variable; only its bounded time interval
\([-t_k,0]\) is used. Grouping seeds by ownership blocks gives
independent coarse-site priors. The output constraints have radius
at most \(a_k\). This is not claimed to be a finite-alphabet latent
encoding of the randomness or a polynomial-time sampler.

For the untruncated strong state \(\nu_{\rm stop}\), replacing
\(\sigma^{[k]}\) by the exact finitary map in BRL31 gives precisely
the original joint spin and response law. Thus BRL31 is a
consistent local approximation to a specified exact object, not
a collection of separately normalized window decoders.

There is a direct quantitative connection to BTT. Let
\[
 t_R=Cw_n(1+R/m)^3\rho^{R/2},\qquad
 \delta_R=C_Tt_R,\qquad C_T=(2d_T+1)^3,
 \tag{BRL32}
\]
with the BSG/BTT constants and coding radius \(d_T\). The exact
physical decoder of \(\lambda_R\) is a Gibbs state of the original
raw Ising interaction plus the pulled-back tail perturbation.
BTT's field sandwich couples it to \(\mu\) with per-site
disagreement at most \(m_+(\delta_R)\). Gluing that coupling to
BRL14 gives, for every finite raw set \(F\),
\[
 \|(\widehat\Pi_{R,k})_{\widehat\sigma_F}-\mu_F\|_{\rm TV}
 \le
 \min\{1,|F|m_+(\delta_R)+|F\cap\Sigma_m|\epsilon_k\}.
 \tag{BRL33}
\]
For a finite response family the analogous bound is
\(6n^2|\Lambda|[m_+(\delta_R)+\epsilon_k]\).
This applies to every chosen truncation state. The remaining
critical response modulus is exactly BTT's original one; the
new decoder construction does not manufacture a power law for it.
Consequently BRL30's entropy and graded-tail statements, proved
with the exact retained law, are not silently promoted to arbitrary
\(\lambda_R\). Their transfer requires paying BRL33 at the
appropriate growing-window or growing-alphabet scale.

## 9. The exact source experiment and limits of the lift

The exact lifted zero-source separator law is still \(\nu\).
For any finite family of represented ordinary-cell sources, write
\(\Gamma(S)=\sum_Q\Gamma_{Q,S}(a_Q)\) and
\(g(C)=\sum_Qg_{C_Q}(a_Q)\). BRS gives
\[
 |\Gamma(S)-g(C(S))|\le E_{\rm src}:=\sum_Q\varepsilon_Q
       \quad\hbox{on every record}.
 \tag{BRL34}
\]
Tilting the **same exact lifted zero-source law** respectively
by \(e^\Gamma\) and \(e^g\) therefore gives both directed relative
entropies at most \(E_{\rm src}^2/2\), by the same finite
log-normalizer interpolation as BRS22. Projecting to the separator
and appending the same exact source-dependent interior kernels
preserves the comparison and produces the stated physical source
experiment. The auxiliary original interior record need not be the
stopping record of these newly sourced interior draws.

The independent noise is a prior used to resample hidden spins.
After a response-dependent source tilt it generally is no longer
independent of the record, and its failure probabilities cannot be
reused without paying that change of measure. The estimates for
the exact channel do not justify keeping its seed prior fixed
after such a tilt.

There are three separate retained objects:

- The exact strong stopping law and its uniformly finitary
  ordinary decoder.
- Its locally truncated decoder, with compatible full outputs,
  uniform failure activities and, under the actual critical law,
  paid adaptive depth and entropy.
- The finite-range strong-action truncation together with that
  local decoder, whose physical error retains BTT's critical
  response modulus.

Eliminating the strong record from the last representation can
generate long-range or hard interactions among response codes.
No bound in this note controls that elimination. The code-only
zero-source weight, arbitrary hard code-posterior locality,
critical flow closure and the original conformal-limit
proposition remain open.

## Derivation inputs

- [BSG](balaban-stopping-gibbs.md), BSG1--BSG5 and BSG42--BSG52:
  the local timed record, rectangular fibers, autonomous strong
  Gibbs law and exact physical state correspondence.
- [BM](balaban-separator-mass.md), BM2--BM3, and
  [BLD](balaban-local-decoder.md), sections 2--4: the common
  ordinary hidden-graph covariance envelope, arbitrary real-field
  scope and the inherited critical-temperature certificate.
- [BRS](balaban-resolution-stopping.md), BRS6--BRS8 and
  BRS13--BRS22: the actual adaptive code, its mixed depth moments,
  source error and complete actual entropy.
- [BTT](balaban-truncation-transport.md), BTT9--BTT27:
  exact perturbation transport and the original field-response
  modulus.

The block contraction, simultaneous backward sampling, local
failure activities, mixed graded cost and latent representation
are derived here from those inputs and elementary finite
conditional probabilities. The backward construction is the
usual monotone coupling-from-the-past mechanism; no external
finitary-coding theorem or new literature novelty claim is used.
