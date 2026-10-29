# Susceptibility history, record-scale mass, and normalization constraints

Date: 2026-10-28, America/Los_Angeles. Exploration from main
c2dee357a8aec69ab20467a588e44bd14622b964. The complete unit entry,
root guide and direction were read. Other units are read-only.
These are deductions from the named actual-model inequalities,
without independent review or a literature-priority claim.

Seventh-batch continuation:
[mass-record-density.md](mass-record-density.md) improves the
mass-good lower density from every value below \(1/2\) to every
value below \(2/3\), proves logarithmic original bubble growth
and its uniform subcritical version up to the sharp length,
and quantifies the earlier peaks forced by endpoint valleys.
The finite inequalities and original attribution below are retained.

## 1. Outcome

Write, in the prescribed critical nearest-neighbor Ising free state,
\[
 G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
 \gamma(n)=G(ne_1),\qquad
 \chi_n=\sum_{|x|_\infty\le n}G(x).
 \tag{SH1}
\]
All quantities remain on the original lattice. The reflected-current
inequality of Duminil-Copin--Panis gives a useful restriction on the
actual susceptibility at one radius and its history at smaller radii.
Define
\[
 J_n=1+\frac n{\chi_n}\sum_{k=1}^n\frac{\chi_k}{k^2}.
 \tag{SH2}
\]
Then there are fixed \(c>0,n_0<\infty\) such that
\[
 \boxed{\chi_n^2J_n\ge c n^3,\qquad n\ge n_0.}
 \tag{SH3}
\]
The factor \(J_n\) is an explicit finite sum of original two-point
observables. A small value of \(\chi_n/n^{3/2}\) requires a large
relative contribution from earlier scales; it cannot coexist with
uniformly controlled growth from those scales.

Three consequences are derived below.

* At every sufficiently large susceptibility record of exponent
  \(s>1\) on a fixed geometric grid, \(\chi_n\ge c_s n^{3/2}\),
  with the grid dependence retained in the constant.
* For every \(0<\delta<1/2\), there is \(c_\delta>0\) such that
  \[
   \liminf_{N\to\infty}\frac1N
    \#\{1\le j\le N:\chi_{2^j}\ge c_\delta 2^{3j/2}\}
   \ge\delta.
   \tag{SH4}
  \]
  This is an unconditional lower-density statement, not an
  all-radius \(n^{3/2}\) bound.
* If the Euclidean cumulative mass \(C(R)=\sum_{|x|_2\le R}G(x)\)
  is regularly varying, its index lies in \([3/2,2]\), and
  \(C(R)\ge cR^{3/2}\) eventually. At index \(3/2\), its slowly
  varying multiplier therefore cannot tend to zero.

In particular, a tight pure-power spin-field family with a nonzero
limit can only have normalization exponent
\[
 \boxed{9/4\le q\le5/2,\qquad
        1/2\le\Delta=3-q\le3/4.}
 \tag{SH5}
\]
This formulation does not assume a pointwise two-point exponent or
rotational invariance. It does not prove existence of such a family.
At the endpoint \(q=9/4\), tightness alone has the stronger conditional
consequence of two-sided \(G(x)\asymp |x|^{-3/2}\) bounds and an
all-mesh Gaussian-source variance floor; no limiting amplitude is
deduced.

The published reflected-current theorem is the substantive Ising
input. The earlier \(n^{4/3}\) all-radius susceptibility bound is
already recorded in Phase 1 and in session 3's NE24--NE25.
The finite record-counting mechanism parallels session 4's existing
pressure-record argument. The additions here are the history
certificate, its susceptibility-record consequences, and their
direct interpretation at the original field normalization.

## 2. Adopted spatial inequalities and the finite history bound

The primary Duminil-Copin--Panis theorem, in dimension three at
\(\beta_I\), states
\[
 \gamma(n)\ge
 \frac{c}{\chi_{4n}
       +n\sum_{k=0}^{4n}(k+2)\gamma(k)},
 \qquad n\ge n_0.
 \tag{SH6}
\]
Its sharp length is infinite at criticality. The fixed factor
\(\beta_I^{-1}\) is absorbed in \(c\).
The original MMS inequalities and infrared bounds give
\[
 \gamma(k)\le C\frac{\chi_k}{k^3},\qquad
 \chi_{4n}\le C\chi_n,\qquad
 \chi_{\lambda n}\le C_{\rm IR}\lambda^2\chi_n
 \quad(\lambda\ge1),
 \tag{SH7}
\]
with harmless integer rounding, and \(\chi_n\le Cn^2\).
The last bound is the sliding-scale infrared comparison already
used in QG10 and RM6, not a continuum covariance law.

For the first inequality in (SH7), retain the cube
\(|x|_\infty\le\lfloor k/3\rfloor\). MMS bounds all its
correlations below by \(\gamma(k)\), and its volume is
comparable to \(k^3\). Small \(k\) is absorbed in the constant.
The same comparison also gives fixed-factor doubling directly.

For \(k\ge1\),
\((k+2)\gamma(k)\le C\chi_k/k^2\). The \(k=0\) term is
absorbed by \(\chi_1\). For \(n<k\le4n\), monotonicity and
fixed-factor doubling give
\[
 \sum_{k=n+1}^{4n}\frac{\chi_k}{k^2}
 \le C\chi_n/n.
 \tag{SH8}
\]
Thus the denominator in (SH6) is at most
\[
 C\left[\chi_n+n\sum_{k=1}^n\chi_k/k^2\right].
 \tag{SH9}
\]
Combine this upper bound with
\(\gamma(n)\le C\chi_n/n^3\). The result is
\[
 c\le \frac{C\chi_n}{n^3}
          \left[\chi_n+n\sum_{k=1}^n\chi_k/k^2\right],
\]
which proves (SH3).

This derivation explains why replacing the smaller-radius sum
by its largest term without a growth premise would be invalid.
The history factor can be large. The theorem retains that cost.

### 2.1 Relation to the existing all-radius lower bound

For clarity, the input
\[
 \chi_n\ge c_v n^{4/3}
 \tag{SH10}
\]
is not new here. The short derivation in session 3's NE24--NE25
uses the same primary theorem. To recall its scope, put
\(L=\lceil\sqrt{\chi_{4n}}\rceil\). The pointwise infrared bound
\(\gamma(k)\le C/(k+1)\) controls the portion \(k\le L\) of
\(\sum(k+2)\gamma(k)\) by \(CL\). On the remaining portion,
MMS gives \(\sum_{k\le4n}(k+1)^2\gamma(k)\le C\chi_{4n}\),
so the bound is \(C\chi_{4n}/L\).
Consequently the denominator of (SH6) is at most
\(Cn\sqrt{\chi_n}\). Inserting the first bound of (SH7)
gives \(\chi_n^{3/2}\ge cn^2\), hence (SH10).
All constants may be adjusted to cover \(n\ge1\).

The stronger prior strict version of (SH10) is not needed.
None of these estimates proves an all-radius \(n^{3/2}\) bound.

## 3. Susceptibility records pay the history factor

Fix an integer \(\lambda\ge2\) and \(s>1\), and put
\[
 n_j=\lambda^j,\qquad
 F_j^{(s)}=\frac{\chi_{n_j}}{n_j^s}.
 \tag{SH11}
\]
Call \(j\ge1\) a strict record if \(F_j^{(s)}\) exceeds all
earlier values, including \(j=0\). At such a record \(n=n_j\),
for every integer \(1\le k\le n\), choose \(i\le j\) with
\(k\le n_i<\lambda k\), allowing equality at grid points.
Monotonicity and the record property give
\[
 \chi_k\le\chi_{n_i}
 \le\chi_n(n_i/n)^s
 \le\lambda^s\chi_n(k/n)^s.
 \tag{SH12}
\]
Therefore
\[
 J_n\le
 1+\lambda^s n^{1-s}\sum_{k=1}^n k^{s-2}
 \le C_s(1+\lambda^s).
 \tag{SH13}
\]
For \(1<s<2\), one can use
\(\sum_{k=1}^n k^{s-2}\le1+n^{s-1}/(s-1)\);
the other fixed values of \(s>1\) are equally elementary.
Equations (SH3) and (SH13) prove
\[
 \boxed{
 \chi_{\lambda^j}\ge c_{s,\lambda}\lambda^{3j/2}
 \quad\text{at every sufficiently large strict record}.}
 \tag{SH14}
\]
Neither a limiting exponent nor a pressure record was used.
These are records of the original cumulative two-point mass.

### 3.1 A finite-prefix record count

Now take \(1<s<3/2\), and write
\[
 M_j=\max_{0\le i\le j}F_i^{(s)},\qquad
 d_\lambda=2+\log_\lambda C_{\rm IR}.
 \tag{SH15}
\]
The sliding infrared estimate gives
\[
 \log_\lambda F_j^{(s)}
       -\log_\lambda F_{j-1}^{(s)}
 \le d_\lambda-s.
 \tag{SH16}
\]
The history inequality itself gives a lower bound on this
running maximum, stronger for the counting purpose than
substituting the earlier all-radius \(n^{4/3}\) estimate.
For every integer \(k\le n_j\), the same interpolation as
(SH12), now using \(M_j\), gives
\(\chi_k\le\lambda^sM_j k^s\).
Also \(\chi_{n_j}\le M_jn_j^s\). Substitute both upper
bounds in the unnormalized form of (SH3). The result is
\[
 c n_j^3
 \le \chi_{n_j}
       \left[\chi_{n_j}+n_j\sum_{k\le n_j}\chi_k/k^2\right]
 \le C_{s,\lambda}M_j^2 n_j^{2s}.
 \tag{SH17}
\]
Consequently \(M_j\ge c_{s,\lambda}n_j^{3/2-s}\) for all
sufficiently large \(j\). Choose \(D_{s,\lambda}\ge0\)
large enough to cover the finite initial range as well:
\[
 \log_\lambda M_N-\log_\lambda M_0
 \ge(3/2-s)N-D_{s,\lambda}.
\]
Let \(\mathcal R_{s,\lambda}(N)\) be the strict records through
\(N\). The running maximum increases only at those indices,
and each increase is at most \(d_\lambda-s\).
The preceding lower bound therefore proves
\[
 \boxed{
 |\mathcal R_{s,\lambda}(N)|
 \ge\frac{(3/2-s)N-D_{s,\lambda}}{d_\lambda-s}.}
 \tag{SH18}
\]
This is the same deterministic maximum-count argument as the
earlier pressure-record lemma, applied to a different actual
observable. It does not assume statistical independence of scales.

### 3.2 Transfer the count to the prescribed dyadic grid

Choose \(\lambda=2^m\), \(m\) a fixed positive integer.
After every sufficiently large record \(j\), all dyadic radii
\(2^k\) with \(mj\le k<m(j+1)\) obey
\[
 \chi_{2^k}\ge\chi_{2^{mj}}
 \ge c_{s,\lambda}2^{-3(m-1)/2}\,2^{3k/2}.
 \tag{SH19}
\]
These length-\(m\) blocks are disjoint for different records.
Discarding the finitely many records below \(n_0\), (SH18)
therefore proves a dyadic lower density at least
\[
 \delta_{s,m}
 =\frac{3/2-s}{2-s+(\log_2 C_{\rm IR})/m}.
 \tag{SH20}
\]
For an explicit finite prefix, put \(J=\lfloor N/m\rfloor-1\).
The number of good dyadic indices through \(N\) is at least
\[
 m\left[
 \frac{(3/2-s)J-D_{s,2^m}}
      {2-s+(\log_2 C_{\rm IR})/m}-j_0
 \right],
 \tag{SH21}
\]
where \(j_0\) pays the initial record exceptions.
A negative right side is simply uninformative.

As \(s\downarrow1\) and then \(m\to\infty\), the lower bound
\(\delta_{s,m}\) approaches \(1/2\).
For each prescribed \(\delta<1/2\), fix \(s,m\) making
\(\delta_{s,m}>\delta\), and retain the resulting fixed
constant from (SH19). This proves (SH4).
No assertion at density exactly \(1/2\) with one common
positive constant is made.

## 4. Consequences for the original pure-power field

Let
\[
 V_G(R)=\operatorname{Var}\sum_x
                    e^{-|x|^2/(2R^2)}\sigma_x.
 \tag{SH22}
\]
The exact heat-sum identity in RM33 and elementary cube
comparison give
\[
 cR^3\chi_{\lfloor R\rfloor}\le V_G(R)\le CR^5.
 \tag{SH23}
\]
The first inequality retains displacements in the cube
\(|z|_\infty\le\lfloor R\rfloor\), where the heat weight is
at least \(e^{-3/4}\). The second is the original infrared
upper bound summed against that weight.

Consider \(Y_a(f)=a^q\sum_xf(ax)\sigma_x\).
If \(q<9/4\), (SH4) and (SH23) imply, along an unbounded
set of dyadic meshes,
\[
 \operatorname{Var}Y_{2^{-j}}(\psi)
 \ge c\,2^{(9/2-2q)j}\longrightarrow\infty.
 \tag{SH24}
\]
Positive-source GHS gives
\(\mathbb E Y_a(\psi)^4\le3[\mathbb EY_a(\psi)^2]^2\).
Paley--Zygmund then assigns probability at least \(1/12\)
to a squared magnitude at least half its second moment.
Thus the scalar Gaussian-source family, and hence the
field family, cannot be tight. No moment-convergence
assumption is required for this exclusion.

If \(q>5/2\), the infrared upper bound and Schwartz-source
comparison instead give
\[
 \|Y_a(f)\|_{L^r}\le C_{f,r}a^{q-5/2}\longrightarrow0,
 \qquad r<\infty.
 \tag{SH25}
\]
The usual fixed negative Hermite norm has the corresponding
vanishing second moment, so the whole field collapses.
This proves (SH5) for any tight pure-power family with a
nonzero limit. A fixed positive field multiplier does not
change the exponent restriction.

### 4.1 What tightness at the lower endpoint would imply

Suppose \(q=9/4\) and the pure-power family is tight.
The same Paley--Zygmund argument makes its Gaussian-source
second moments bounded. By (SH23),
\[
 \chi_n\le Cn^{3/2}.
 \tag{SH26}
\]
Use this bound in (SH9):
\[
 \chi_n+n\sum_{k\le n}\chi_k/k^2
 \le Cn^{3/2}.
 \tag{SH27}
\]
The reflected-current lower bound (SH6) yields
\(\gamma(n)\ge cn^{-3/2}\). The upper bound in (SH7) and
(SH26) give the matching upper estimate. The original MMS
comparison between \(\ell^1\) and \(\ell^\infty\) radii
therefore gives
\[
 \boxed{
 c(1+|x|)^{-3/2}\le G(x)\le C(1+|x|)^{-3/2}.}
 \tag{SH28}
\]
Consequently \(C(R)\asymp R^{3/2}\) and
\[
 0<c\le a^{9/2}V_G(1/a)\le C<\infty
 \quad\text{for all sufficiently small real }a.
 \tag{SH29}
\]
These are conditional two-sided estimates, not an exact
amplitude or angular limit. In particular endpoint tightness
would prevent full-mesh collapse and give nonzero subsequential
field limits, but it is not proved here.

### 4.2 An inherited iid response budget uses \(o(\chi_R)\) visits on good scales

Fix a nonzero, nonnegative compactly supported continuous source
\(f\), positive on a cube, and use its original variance normalization:
\[
 X_R=\sum_iw_i\sigma_i,\qquad
 w_i=\frac{f(i/R)}
 {\sqrt{\operatorname{Var}\sum_xf(x/R)\sigma_x}},\qquad
 W_R=\sum_iw_i .
 \tag{SH29a}
\]
The same fixed-factor spatial comparisons give
\(W_R^2\asymp_f R^3/\chi_{\lfloor R\rfloor}\).
Set \(\eta_R=m_c(W_R\|w\|_\infty)\to0\), with \(m_c\) the
original critical homogeneous magnetization.
Session 3's IP33--IP39 already prove that the ordinary iid
location law \(\Pr(I=i)=w_i/W_R\), retaining the actual
conditional Ising single-pin nonlinear weights, has a prefix of
length
\[
 L_R=\left\lceil4W_R^2\sqrt{\eta_R}\right\rceil
 \tag{SH29b}
\]
whose cumulative nonlinear budget tends to one in \(L^1\).
This is an inherited response theorem, not a new independence
assertion for the spins or the selected response index.

On the dyadic good-scale set in (SH4), its size satisfies
\[
 \frac{L_R}{\chi_R}
 \le C_{f,\delta}\frac{R^3}{\chi_R^2}\sqrt{\eta_R}
       +\chi_R^{-1}
 \le C'_{f,\delta}\sqrt{\eta_R}+\chi_R^{-1}
 \longrightarrow0.
 \tag{SH29c}
\]
Thus almost the complete original nonlinear response budget is
carried by \(o(\chi_R)\) iid visits on a set of dyadic indices
of any prescribed lower density below \(1/2\). The original
normalised source time \(L_R/W_R\) can still diverge. This
does not provide the missing fixed-time response or an
\(O(W_R)\) prefix with positive response.

## 5. Regularly varying mass has no vanishing endpoint multiplier

Suppose the Euclidean cumulative mass \(C\) is regularly
varying with index \(\rho>0\). The known all-radius bounds
first imply \(4/3\le\rho\le2\). Choose \(1<s<\rho\).
There are \(R_0,C_s\) such that for \(R\ge r\ge R_0\),
\[
 C(r)\le C_s C(R)(r/R)^s.
 \tag{SH30}
\]
A direct proof uses the eventual inequality
\(C(2r)\ge2^s C(r)\), iterates it over dyadic radii,
and uses monotonicity between adjacent radii. Enlarging
the constant handles the finitely many smaller radii.
No pointwise correlation asymptotic enters.

Euclidean and cubic sums satisfy
\[
 C(n)\le\chi_n\le C(\sqrt3\,n).
 \tag{SH31}
\]
Regular variation at the fixed factor \(\sqrt3\), followed
by (SH30), gives
\(\chi_k\le C_s\chi_n(k/n)^s\) for \(1\le k\le n\),
after adjusting the finite initial range. Thus \(J_n\)
is bounded, exactly as in (SH13). Equations (SH3) and
(SH31) imply
\[
 \boxed{
 C(R)\ge cR^{3/2}\text{ eventually},\qquad
 3/2\le\rho\le2.}
 \tag{SH32}
\]
This does not assume that the cube mass itself is regularly
varying; ball/cube comparability is all that was used.

At \(\rho=3/2\), write \(C(R)=R^{3/2}\ell(R)\).
Then
\[
 \liminf_{R\to\infty}\ell(R)>0.
 \tag{SH33}
\]
The multiplier may still diverge or oscillate. In particular,
the theorem excludes an endpoint cumulative mass
\(R^{3/2}/(\log R)^\gamma\) with \(\gamma>0\), but it
does not select a finite fixed amplitude.

By RM25--RM34, the same conclusions apply when regular
variation is first established for the original Gaussian
heat sum or for its variance normalizer. The exact
amplitude conversion in that note is unchanged.
The separate pressure-normalizer premise and positive
pressure-variance limit in RM35--RM37 remain necessary
before transferring this conclusion to \(b(a)\).

## 6. Scope and source ledger

The finite history certificate and record count constrain actual
critical two-point mass. They prove neither the full-mesh
\(R^{3/2}\) floor without a further premise nor a regularly
varying exponent. Positive density does not imply bounded gaps
or all-scale noncollapse. The pressure/variance mismatch,
fixed amplitude, full-law uniqueness, non-Gaussianity and
conformal covariance remain open.

* H. Duminil-Copin and R. Panis,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  Theorem 1.3/(1.13), the critical sharp-length statement,
  (1.6)--(1.7) and the stated MMS comparisons, read directly.
  SH6 is the imported theorem. Theorem 1.5 gives the earlier
  conditional pointwise exponent bound; the averaged
  normalization statements above are derived separately.
* Aizenman--Duminil-Copin,
  [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Proposition 5.1 and Theorem 5.6, as used in QG10 and RM6:
  the original spatial monotonicity and sliding infrared
  estimate. No four-dimensional Gaussian conclusion is used.
* Session 3, [native-entrance.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/native-entrance.md),
  NE24--NE25, blob 007cb6a468b2c424e45f52544413cd1eda81a83a:
  the already established \(n^{4/3}\) lower bound and its
  Phase-1 attribution. Its native-current entrance claims
  are not inputs to the present argument.
  Session 3's
  [independent-pin-flow.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/independent-pin-flow.md),
  IP33--IP45, blob 8aef2fcadb512e99c5bfddc6fa7a88bc93ccacc0,
  supplies the complete original iid nonlinear budget and
  its finite-prefix estimate used in Section 4.2. Only the
  comparison of this prefix with \(\chi_R\) on the new good
  scales is added here.
* Session 4, [pressure-scale.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/pressure-scale.md),
  PS6--PS9, blob 50dd2b373a4ff540504fc619380cfebc14f8e193:
  the existing deterministic running-maximum count.
  [annular-variance.md](../../critical-3d-ising-conformal-limit-phase-2-session-4/work/annular-variance.md),
  blob 36dfe2474498650c9f3fd6bc5c37bdff846dfc15, proves a
  different positive-density annular covariance statement
  from the earlier variance growth bound. That statement
  and its conditional boundary consequences are not
  replaced by SH4.
* [radial-mass-normalization.md](radial-mass-normalization.md),
  RM25--RM37: finite radial certificate, classical
  Tauberian equivalence and exact lattice amplitude
  constants. [gaussian-variance-phase.md](gaussian-variance-phase.md),
  GP3--GP13: the original Gaussian heat identity.

All new finite inequalities and the record transfer are
derived above. The source inequalities are not claimed as
new, and none of the conditional consequences is promoted
to an unconditional exponent or amplitude theorem.
