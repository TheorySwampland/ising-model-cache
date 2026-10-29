# Unrestricted remote sources in the actual quartic current

Date: 2026-10-29, UTC. Eleventh exploration batch.
Starting main: 89a25c04e947ccdd0e4eee49ca8d233b15c1842e.
Preceding own-unit publication: 581647a3f1438600ed03cb349662f6169a96bf9d.
Status: author derivations with the inherited inputs stated below;
not independently reviewed or formally certified. No literature
priority claim is made.

## 1. The endpoint restriction is removed

Fix \(g>0\), the actual nearest-neighbor quartic prior
\(\rho_g(dt)\propto e^{-g(t^2-1)^2}dt\), and its critical free state
in dimension three. Throughout,
\[
 G(z)=\langle\phi_0\phi_z\rangle,\qquad
 q(n)=G(ne_1),\qquad
 r=\min(|x|_\infty,|y|_\infty),\quad
 R=\max(|x|_\infty,|y|_\infty).
 \tag{UD1}
\]
The endpoints x,y are distinct. All observation sets are fixed.

For every fixed finite vertex set U and every \(0<\eta<1/3\),
\[
 \boxed{\quad
 \mathcal D_U(x,y):=
 \frac{\displaystyle\sum_{u,v\in U}G(x-u)G(y-v)}{G(x-y)}
 \le C_{g,U,\eta}(1+r)^{-\eta}
 \quad}
 \tag{UD2}
\]
when the two endpoints are outside a sufficiently large fixed box.
There is **no restriction on R/r or the endpoint directions**.
The bound also applies term by term with different fixed sets for
u and v.

For a finite edge set F, the previously used response budget is
\[
 \Delta_F(x,y)=\frac{\beta_c(g)}{G(x-y)}
 \sum_{\{a,b\}\in F}
       [G(x-a)G(y-b)+G(x-b)G(y-a)].
 \tag{UD3}
\]
Consequently \(\Delta_F=O(r^{-\eta})\) for every \(\eta<1/3\),
uniformly over **all** pairs with both endpoints remote.
This removes the aspect-ratio and cone restrictions from the
local-current, local amplitude/FK, source-cluster intrusion, and
complete source-cluster record conclusions of [QSI] and [AS].

The new step is an additive gradient comparison. For very unequal
endpoint radii, the path length needed to move the remote endpoint
is canceled by the infrared decay of the nearer endpoint. Iterating
a relative gradient bound would retain an exponential displacement
cost and would miss this cancellation.

This is a two-remote-source theorem. A source held at the observation
origin is outside its hypotheses. The companion multisource note
supplies a separate averaged comparison with the complete exterior
record in a source-free observation region. One-fixed-source local
IIC uniqueness remains open.

## 2. Inputs and provenance

The following are inherited and retain their original scope.

1. [AS], AS5--AS6, supplies the positive axial spectral
   representation and the critical bounds
   \[
    c_g(1+n)^{-2}\le q(n)\le C_g(1+n)^{-1}.
    \tag{UD4}
   \]
   Their primary source is Aizenman--Duminil-Copin [ADC], Section 5,
   for nearest-neighbor Griffiths--Simon variables. The subcritical
   transfer representation passes to the unique critical quartic
   state as recorded in AS.
2. The same transfer representation applies to every finitely
   supported transverse vector. In particular,
   \(q(n)+G((n,z_\perp))\) is a positive Laplace transform in n.
   This is [ADC], Proposition 5.3 and the construction in (5.47).
3. MMS gives both
   \(q(|z|_1)\le G(z)\le q(|z|_\infty)\) and the coordinate/diagonal
   reflection consequence
   \[
    G(Y)\le G(X)\quad\text{if}\quad
    X_1\ge0,\qquad
    Y_1-X_1\ge\sum_{j>1}|Y_j-X_j|.
    \tag{UD5}
   \]
   The latter is QSI25, with its source in [ADC], (6.18)--(6.19).
4. [AS], AS13--AS15, proves, for every \(C_0>1\) and \(p>C_0\),
   \[
    \frac{q(t)}{q(C_0t)}
       \le C_{g,C_0,p}(1+t)^{1-1/p},\qquad t\ge1.
    \tag{UD6}
   \]
   This uses only axial log-convexity and UD4.
5. [AS], AS7--AS12, proves the termwise bound in UD2 when
   \(R\le Ar\), for every fixed A and every \(\eta<1/3\).
   The endpoints of an observed edge play no role in that argument:
   any two fixed local vertices satisfy the same estimate.
6. [QSI] proves the local count-law comparison, its exact
   amplitude/FK lift, and the source-cluster conditional comparison.
   [QEC] supplies the all-fixed-order exponential moment budgets
   and the suppressed-complement local recovery modulus.

We use the **absolute** gradient argument in [ADC], (5.47)--(5.50),
and give its needed form below. We do not invoke the displayed
relative prefactor in (5.45): the proof's absolute estimate suffices,
irrespective of the orientation of the axial ratio printed there.
This is a new use of the existing spectral and MMS inputs, not a
new critical two-point exponent.

## 3. A uniform absolute gradient estimate

For \(z=(n,z_\perp)\), put
\[
 u_n=q(n),\qquad v_n=G((n,z_\perp)),\qquad w_n=u_n+v_n.
\]
The positive spectral representation makes \(w_n\) decreasing and
log-convex. Take integers \(n\ge2\) and \(m=\lfloor n/2\rfloor\).
Monotonicity of the successive slopes of \(\log w_n\) gives
\[
 \frac{w_{n+1}}{w_n}
 \ge \left(\frac{w_n}{w_m}\right)^{1/(n-m)}
 \ge 1-\frac{\log(w_m/w_n)}{n-m}.
 \tag{UD7}
\]
MMS gives \(0\le v_j\le q(j)\) for every positive j, even when
some transverse coordinate is larger than j. Thus
\[
 w_n\le2q(n),\qquad w_n\ge q(n),\qquad w_m\le2q(m).
\]
Since \(u_n-u_{n+1}\ge0\), UD7 implies
\[
 \begin{split}
 0\le v_n-v_{n+1}
 &\le w_n-w_{n+1}\\
 &\le \frac{4q(n)}n
       \log\!\left(\frac{2q(\lfloor n/2\rfloor)}{q(n)}\right)
 \le C_g\,\frac{\log(2+n)}n q(n).
 \end{split}
 \tag{UD8}
\]
The first nonnegativity is coordinate MMS. The last inequality is
UD4. In particular the constant is uniform in \(z_\perp\).

To control an arbitrary coordinate step at z, use a cubic symmetry
so that \(z_1=n=|z|_\infty\ge4\). For \(i\ne1\), UD5 places each
of \(G(z)\) and \(G(z\pm e_i)\) between
\(G(z-e_1)\) and \(G(z+e_1)\). For \(i=1\) the same interval
already contains the desired two values. Telescoping two instances
of UD8 gives
\[
 \boxed{\quad
 |G(z\pm e_i)-G(z)|
       \le C_g\,\frac{\log(2+n)}n\,q(n-1),
       \qquad n=|z|_\infty\ge4 .
 \quad}
 \tag{UD9}
\]
All uses of reflection and transfer positivity are for the physical
two-point function. No current source-deletion or Ising-only
switching identity enters UD9.

### 3.1 A relative bound, with its actual displacement limit

For completeness, UD9 and UD6 also imply, for every \(p>3\),
after choosing \(3<C_0<p\),
\[
 \frac{|G(z\pm e_i)-G(z)|}{G(z)}
      \le C_{g,p}\log(2+n)\,n^{-1/p}.
 \tag{UD10}
\]
Indeed \(G(z)\ge q(3n)\), and \(3n/(n-1)\le C_0\) for large n.
In particular every exponent below \(1/3\) gives a vanishing
relative neighbor-gradient bound, and bounded displacement ratios
tend to one uniformly in direction.

An iteration of UD10 only gives a useful near-one ratio for path
length \(o(n^{1/p}/\log n)\). The proof of UD2 below does **not**
require that restriction.

## 4. Additive comparison closes every aspect ratio

Fix u,v in a box \(B_L\), and by symmetry suppose
\(|x|_\infty=r\le|y|_\infty=R\).
Fix \(0<\eta<1/3\). Choose
\[
        3<p<1/\eta,\qquad 3<C_0<p.
 \tag{UD11}
\]
Next choose a fixed A so large that
\[
       \frac{3(1+1/A)}{1-1/A}<C_0 .
 \tag{UD12}
\]
Increasing A if necessary makes \(A>4\).
The region \(R\le Ar\) is already paid by AS's termwise annular
interpolation. It remains to treat \(R>Ar\).

Use a coordinate path from \(y-v\) to \(y-x\). It has length at
most \(3(r+L)\); every vertex of the path has infinity norm in
\([R-r-L,R+r+L]\). With
\[
             s=R-r-L-1,\qquad \ell=3(R+r),
\]
UD9 therefore gives, for r sufficiently large,
\[
 |G(y-v)-G(y-x)|
       \le C_{g,L}\,r\,\frac{\log(2+R)}R\,q(s).
 \tag{UD13}
\]
The condition \(R>Ar\) keeps all denominators comparable to R.
All fixed offsets are absorbed after A,p,\(C_0\) have been chosen.

Now compare additively before dividing:
\[
 \begin{split}
 \frac{G(x-u)G(y-v)}{G(y-x)}
 &\le G(x-u)
     +G(x-u)\frac{|G(y-v)-G(y-x)|}{G(y-x)}\\
 &\le \frac{C_{g,L}}r+
      C_{g,L}\frac{\log(2+R)}R\,\frac{q(s)}{q(\ell)} .
 \end{split}
 \tag{UD14}
\]
Here \(G(x-u)\le C_{g,L}/r\) is the physical infrared bound, and
\(G(y-x)\ge q(|y-x|_1)\ge q(\ell)\) is MMS. The r in UD13 has
canceled.

By UD12, \(\ell/s\le C_0\) for all sufficiently large r. Monotonicity
and UD6 give
\[
 \frac{q(s)}{q(\ell)}
      \le\frac{q(s)}{q(C_0s)}
      \le C_{g,C_0,p}R^{1-1/p}.
 \tag{UD15}
\]
Consequently
\[
 \frac{G(x-u)G(y-v)}{G(y-x)}
       \le C_{g,L,p}
          \left(r^{-1}+\log(2+R)R^{-1/p}\right)
       \le C_{g,L,\eta}r^{-\eta}.
 \tag{UD16}
\]
The last step uses \(1/p>\eta\) and \(R\ge r\); the logarithm is
absorbed by the fixed exponent reserve. Combining UD16 with the
comparable-radius bound and summing over U proves UD2.

The order of the choices is eta, then p and \(C_0\), then A, then
the source distances. No constant is allowed to grow with R/r.
This is why the conclusion is uniform even when the farther
endpoint is arbitrarily distant relative to the nearer one.

## 5. Local distributions and the complete source cluster

Let W be finite, let \(D(W)\) contain every edge incident to W,
and let E be a set of edges with both endpoints in W. Denote the
actual source-coupled local data by
\[
             \mathcal L_{W,E}=(n_{D(W)},r_W,\omega_E).
 \tag{UD17}
\]
The middle entry denotes amplitudes, not the scalar distance r.
For every \(0<\eta<1/3\),
\[
 \boxed{\quad
 \|\operatorname{Law}^{xy}(\mathcal L_{W,E})
          -\operatorname{Law}^{0}(\mathcal L_{W,E})\|_{\rm TV}
       \le C_{g,W,E,\eta}(1+r)^{-\eta}.
 \quad}
 \tag{UD18}
\]
To prove this, choose \(\eta<\eta'<1/3\) and a QSI exponent
\(\vartheta<1\) with \(\eta'\vartheta>\eta\). Apply UD2--UD3
and QSI21. The same argument covers any fixed local current
record and every fixed exponential count/amplitude weight
from AS25.

Let C be the entire FK source cluster in QEC's positive
amplitude/current/FK coupling. Both endpoints belong to C.
For fixed \(m<L\), QSI29 now gives
\[
 \nu^{xy}(C\cap B_m\ne\varnothing)
 \le \alpha_m(L)+C_{g,L,\eta}(1+r)^{-\eta},
 \tag{UD19}
\]
where \(\alpha_m(L)\) is the ordinary critical FK probability of
an arm from \(B_m\) to \(\partial B_L\) inside \(B_L\).
Actual critical nonpercolation gives \(\alpha_m(L)\to0\).
First choose L and then send r to infinity. Thus
\[
 \lim_{r_0\to\infty}
 \sup_{\substack{x\ne y\\
       \min(|x|_\infty,|y|_\infty)\ge r_0}}
       \nu^{xy}(C\cap B_m\ne\varnothing)=0 .
 \tag{UD20}
\]

Let \(\mathcal G_C\) retain C and all its revealed amplitudes,
internal bonds, and internal current counts. For a fixed edge
record F and \(L>n+1\), QSI35 becomes
\[
 \begin{split}
 &\|\operatorname{Law}^{xy}(n_F,\mathcal G_C)
       -\mathsf P^0|_F\otimes
                    \operatorname{Law}^{xy}(\mathcal G_C)\|_{\rm TV}\\
 &\hspace{8mm}\le
       \varepsilon_F(n)+\alpha_{n+1}(L)
                 +C_{g,L,\eta}(1+r)^{-\eta}.
 \end{split}
 \tag{UD21}
\]
Choose n, then L, then r. The complete source-cluster record
therefore decouples from every fixed local current record,
uniformly over all remote source pairs. The joint amplitude/FK
version uses the same incident-edge enlargement and common kernel.

Only the final local-law term has the displayed power rate.
The inherited arm and suppressed-complement moduli are qualitative,
so UD20--UD21 do not assert a power rate for whole-cluster
intrusion or full-record decoupling.

## 6. Finite defects and the remaining current problem

AS30--AS32 now hold at arbitrary endpoint aspect ratio. In particular,
all fixed compact families of finite local quadratic mass changes
and nonnegative changes of existing pair couplings satisfy
\[
 \sup_{\substack{0\le z_e\le M\\ |s_v|\le M}}
 \left|\frac{G^{z,s}(x,y)}{G(x,y)}-1\right|
       \le C_{g,W,F,M,\eta}(1+r)^{-\eta},
       \qquad \eta<1/3 .
 \tag{UD22}
\]
The complete complex generating functions and every fixed parameter
derivative have the same exponent range. The weighted-current
proof of AS pays coupling increases and either sign of the mass
change; UD supplies the previously missing endpoint uniformity.

The companion [local physical-response note][LP] extends the
observable class to all local physical monomials, complete finite
magnetic-source experiments, and bounded local physical functions.
The companion [multisource note][QM] uses UD2 for fixed even
remote source packets, with their source multiplicities retained.
Its QMC24--QMC25 also upgrades the finite source-cluster revelation
to averaged independence from the complete exterior amplitude,
current, and FK record in a source-free bulk window.

The following distinctions remain essential.

* UD20 concerns the whole **selected FK source cluster**.
  UD21 concerns its revealed record. Neither conditions on the
  entire exterior current configuration. QMC's separate averaged
  exterior factorization uses larger finite-seed cluster unions;
  it is not a bound for every conditioned exterior history.
* Both endpoints leave every fixed observation set. There is no
  one-fixed-source local-IIC uniqueness theorem here.
* The corrected splitting ratios still involve the parity-mixture
  covariance studied in QCA and the new parity-mixture note.
  A sourceless local limit for remote pairs does not itself
  concentrate their normalized splitting densities.
* All windows and local defect families in UD18 and UD22 are fixed.
  Their constants are not extensive critical-response estimates
  for a rescaled retained interaction.

The full fixed-g scalar projection, original-model scale uniqueness,
magnetic non-Gaussianity, and conformal-limit target remain open.

## 7. Provenance and continuation

This note advances the tenth-batch AS theorem without modifying it.
The additive-gradient cancellation was developed in the lead's
geometry route and also identified by the multisource contributor.
The primary source was read at its nearest-neighbor GS scope.
The compact spectral and MMS inputs, the QSI/QEC local-current
arguments, and the critical nonpercolation result were adopted;
unchanged arguments were not independently re-audited.

Next steps should use UD18--UD21 as completed remote-pair inputs.
The remaining current question is a valid source-allocation or
splitting-concentration mechanism that pays one-fixed-source
uniqueness and the corresponding source-anchored product limit.
QMC pays the source-free bulk/exterior comparison and isolates
the remaining global connectivity factor and its small
normalization. Restricting again to comparable annuli is no
longer necessary for the local remote-pair law.

[ADC]: https://arxiv.org/html/1912.07973v4
[AS]: annular-source-decoupling.md
[QSI]: quartic-source-cluster-intrusion.md
[QEC]: quartic-exploration-compression.md
[LP]: local-physical-response.md
[QM]: quartic-multisource-comparison.md
