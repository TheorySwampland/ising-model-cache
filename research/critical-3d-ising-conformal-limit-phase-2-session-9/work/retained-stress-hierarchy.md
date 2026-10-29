# A finite retained-source formula for every fixed stress hierarchy

Date: 2026-10-29 (America/Los_Angeles). Eleventh exploration batch,
starting from main@40a552f42f1e9cab3f39244c310d57bcc18f3796.
The preceding own-unit publication is
bdf7ba540c5ba530bb1db3799097986b972278f5.
The complete entry and root guide were reread. These are author-level
exploratory derivations, without independent certification or a
literature-priority claim.

**Twelfth-batch continuation.** [Conditional stress noise](conditional-stress-noise.md),
SN4/SN16, evaluates a positive microscopic contribution to the
conditional tensor covariance kept below. SN10--SN11 records
its next random even-field correction at the Gaussian noise
scale. Neither estimate permits deleting the covariance contacts
or amplifying a normalized-noise error by raw tensor powers.

## 1. Result and its limit

[JW][joint] pays one raw tensor or one Ward residual against a joint
magnetic/local-even source. The same conditional mechanism can pay
**every fixed number of raw tensor insertions**, including all their
coincident-site conditional cumulants. Increasing the retained source
degree by one pays each additional tensor insertion.

For \(N\) centered actual tensors, keep conditional source cumulants
through degree \(N+1\), and the scalar mean of degree \(N+2\).
The resulting explicit retained Bell-polynomial formula differs from
the original \(N\)-tensor source moment by \(O(a^2)\). For one original
Ward residual together with \(N\) tensors, retain degrees through
\(N+2\), and the scalar mean of degree \(N+3\); its complete finite
conditional-response formula again has error \(O(a^2)\).

The result holds on all sufficiently small real meshes, on the
original joint source domains, and after every fixed magnetic/even
source derivative. It does not require a trace susceptibility deficit.
The tensor count is fixed before \(a\) tends to zero. No bound uniform
in that count, raw stress tightness, or vanishing Ward residual is
proved. These are finite source reductions for the actual lattice
observables, not a construction of a continuum tensor hierarchy.

## 2. Actual tensors and a small auxiliary source

Keep the original state \(\mu=\nu K\) and checkerboard conditional
product kernel of JW1. All conditional cumulants below are computed
under the independent integrated spins \(I\), with retained spins
\(J\) held fixed. Write \(\kappa_k^K\) for the symmetric conditional
joint cumulant; for \(k=1\), \(\kappa_1^K(B)=KB\).

The tensor \(\mathcal T_a^0(h)\) has precisely the axial and plaquette
pair coefficients and grids in SP2--SP3/JW5. For fixed smooth compact
or Schwartz tests \(h_1,\ldots,h_N\), set

\[
T_{a,i}=\mathcal T_a^0(h_i)-\mu\mathcal T_a^0(h_i).
\tag{RH1}
\]

There is no \(a^3\) prefactor in these tensors. Centering removes
only their scalar vacuum mean; no thermal subtraction is implicit.
Repeated tensor tests are allowed, and their supports may intersect.

For the fixed joint source \(X_a(z,s)\) of JW2, introduce independent
auxiliary variables \(t_1,\ldots,t_N\):

\[
U_a(t;z,s)=X_a(z,s)+a^2\sum_{i=1}^N t_iT_{a,i}.
\tag{RH2}
\]

Every tensor is a finite linear combination of local even pair
records with the correct shifted profiles. Thus the \(a^2\) source
in RH2 lies in the original even-field Laplace class. Choose a fixed
complex polydisc in \(t\), and a smaller fixed even-source
neighborhood, with the Hölder reserve used below. Magnetic parameters
still range over arbitrary fixed complex compacts. These domains
are independent of \(a\).

The inherited M0 consequence \(b_a\le C_Ma^{13/6}\) implies
\(\lambda_a:=|b_a|+a^2=O(a^2)\). Conditional Jensen and the original
odd/even envelopes give

\[
\nu e^{r\operatorname{Re}KU_a}\le
\mu e^{r\operatorname{Re}U_a}\le C_r
\tag{RH3}
\]

on the reserved domains. No covariance theorem for a nonlinear
tilted retained law is being asserted.

## 3. Centered conditional cumulants at every fixed order

For \(k\ge1\), define

\[
C_{a,k}(U)=\frac1{k!}\kappa_k^K(U,\ldots,U),\qquad
V_a(U)=\log Ke^U.
\tag{RH4}
\]

Use the conditional logarithm continued from zero. The rooted
dependency-graph expansion in JW12--JW13 and FS5--FS9 gives

\[
\left\|\sum_{k\ge p}C_{a,k}(U)\right\|_\infty
\le C_p\lambda_a^pa^{-3},\qquad p\ge2.
\tag{RH5}
\]

It identifies \(e^{V_a}=Ke^U\) on the stated source domains for
small \(a\). For fixed \(k\), only connected overlapping integrated-spin
source labels contribute. Their union has bounded diameter depending
on \(k\); the coefficient is a specified local retained function.

After taking out the scalar mean there is a better estimate:

\[
\boxed{\quad
\|C_{a,k}(U)-\nu C_{a,k}(U)\|_{L^p(\nu)}
\le C_{k,p}a^{2k-2},\qquad k\ge2.
\quad}
\tag{RH6}
\]

The same order holds with the fixed exponential weights needed in
RH3, by Hölder. Its proof uses spin parity, rather than an unproved
high-moment tracefree tensor bound.

Expand the fixed-order connected tuples by the number \(r\) of
magnetic factors. Their coefficient is \(b_a^r a^{2(k-r)}\).
For even \(r\), the centered retained record can be written as

\[
b_a^r a^{2(k-r)-2}
\left[a^2\sum_x w_a(ax)(F_{a,x}-\mu F_{a,x})\right].
\tag{RH7}
\]

The brackets form a finite family of bounded local-even fields with
bounded smooth-profile seminorms. The coefficient is
\(O(a^{2k-2})\). For odd \(r\), the record is odd with zero mean.
Factor instead

\[
b_a^{r-1}a^{2(k-r)}
\left[b_a\sum_x w_a(ax)O_{a,x}\right].
\tag{RH8}
\]

The brackets have the inherited odd-field moments and exponential
envelope, and the coefficient is again \(O(a^{2k-2})\).
Terms with \(b_a=0\) and \(r>0\) are absent. Actual grid shifts,
periodic masks and connected offsets only enlarge this finite family.
Equations RH7--RH8 prove RH6. The infinite tail uses RH5; no
support-uniform even-field bound is assumed for growing cumulant order.

For fixed degree \(M\ge1\), set

\[
\begin{split}
Z_{a,M}(U)&=\sum_{k=1}^M C_{a,k}(U),\\
P_{a,M+1}(U)&=\nu C_{a,M+1}(U),\\
Q_{a,M}(U)&=Z_{a,M}(U)+P_{a,M+1}(U),\\
R_{a,M}(U)&=V_a(U)-Q_{a,M}(U).
\end{split}
\tag{RH9}
\]

The first omitted centered term is
\(C_{a,M+1}-\nu C_{a,M+1}\). The \(k\ge M+2\) tail has
supremum norm \(O(a^{2M+1})\). Hence

\[
\boxed{\begin{split}
|P_{a,M+1}|&\le C_Ma^{2M-1},\\
\|R_{a,M}\|_{L^p(\nu)}&\le C_{M,p}a^{2M},\\
\|R_{a,M}\|_\infty&\le C_Ma^{2M-1},\\
|\partial_xR_{a,M}|&\le C_Ma^{2M+2}p_x .
\end{split}}
\tag{RH10}
\]

The last line roots a connected tuple at a source label near the
retained site \(x\); \(p_x\) is a fixed rapidly decaying envelope.
Scalar means have zero Boolean derivative. Polynomial order factors
from the root choice are absorbed in the conditional series.

Since \(Q_{a,M}-KU_a=O_\infty(a)\), RH3 also bounds the exponential
of \(Q_{a,M}\). The supremum estimate in RH10 bounds every fixed
\(e^{r|R_{a,M}|}\), while RH6 supplies the extra centered power.
The exact identity \(\mu e^U=\nu e^{Q_{a,M}+R_{a,M}}\) therefore gives

\[
\boxed{\quad
\mu e^{U_a}-\nu e^{Q_{a,M}(U_a)}=O(a^{2M}).
\quad}
\tag{RH11}
\]

It holds uniformly on slightly enlarged source domains; every fixed
derivative in \(z,s,t\) has the same order by Cauchy's formula.
Keeping \(P_{a,M+1}\) inside the effective exponential includes all
its tensor-source derivatives.

## 4. The complete tensor formula

For a nonempty \(B\subset\{1,\ldots,N\}\), put \(r=|B|\).
For \(M\ge N\), define

\[
\begin{split}
H_{a,B}^{[M]}(X)
={}&\sum_{\ell=0}^{M-r}\frac1{\ell!}
 \kappa_{r+\ell}^K\bigl((T_{a,i})_{i\in B},X^{\otimes\ell}\bigr)\\
&+\frac1{(M+1-r)!}\,
 \nu\kappa_{M+1}^K
 \bigl((T_{a,i})_{i\in B},X^{\otimes(M+1-r)}\bigr).
\end{split}
\tag{RH12}
\]

This is exactly \(a^{-2r}\partial_{t_B}Q_{a,M}(U_a)|_{t=0}\).
The last term is the scalar-pressure derivative. Repeated tensor
tests still have distinct source labels, fixing all multiplicities.

For any set \(A\), let

\[
\mathfrak B_{a,A}^{[M]}(X)=
\sum_{\pi\in\operatorname{Part}(A)}
          \prod_{B\in\pi}H_{a,B}^{[M]}(X),\qquad
\mathfrak B_{a,\varnothing}^{[M]}=1.
\tag{RH13}
\]

Differentiate RH11 in the \(N\) distinct auxiliary variables and
divide by \(a^{2N}\). This proves

\[
\boxed{\quad
\mu\!\left[\left(\prod_{i=1}^N T_{a,i}\right)e^{X_a}\right]
=\nu\!\left[e^{Q_{a,M}(X_a)}
             \mathfrak B_{a,\{1,\ldots,N\}}^{[M]}(X_a)\right]
 +O(a^{2(M-N)}).
\quad}
\tag{RH14}
\]

Degree \(M=N+1\) gives error \(O(a^2)\). The uniform auxiliary-source
estimate pays the complete Bell-polynomial sum; no separate bound
on each large raw term or Gaussian high-moment stress estimate is used.

The cumulants in RH12 are concrete finite sums. A conditional
two-tensor cumulant includes overlapping pair records, repeated
sites and shared edges. No separated-insertion restriction or
diagonal deletion is present.

At \(X=0\), \(Q_{a,M}(0)=0\) and
\(H_{a,B}^{[M]}(0)=\kappa_r^K((T_{a,i})_{i\in B})\).
RH14 is then the exact conditional moment/cumulant identity, with
zero remainder. The approximation concerns the induced source.

### Two actual tensors

For \(N=2\), \(M=3\), put

\[
Q_{a,3}=KX+\frac12\kappa_2^K(X,X)
 +\frac16\kappa_3^K(X,X,X)
 +\frac1{24}\nu\kappa_4^K(X,X,X,X).
\tag{RH15}
\]

The first-response fields and their contact are

\[
\begin{split}
D_i={}&KT_i+\kappa_2^K(T_i,X)
 +\frac12\kappa_3^K(T_i,X,X)
 +\frac16\nu\kappa_4^K(T_i,X,X,X),\\
D_{12}={}&\kappa_2^K(T_1,T_2)
 +\kappa_3^K(T_1,T_2,X)
 +\frac12\nu\kappa_4^K(T_1,T_2,X,X).
\end{split}
\tag{RH16}
\]

Thus

\[
\boxed{\quad
\mu[T_1T_2e^X]
=\nu[(D_1D_2+D_{12})e^{Q_{a,3}}]+O(a^2).
\quad}
\tag{RH17}
\]

The conditional covariance \(D_{12}\) is indispensable even at
zero source. Multiplying one-tensor mean-source formulas would
omit it. Scalar-pressure derivatives magnified by raw tensor
differentiation are also retained.

## 5. Connected tensor responses

On a common zero-free source neighborhood, RH11 gives

\[
\log\mu e^{U_a}-\log\nu e^{Q_{a,M}(U_a)}=O(a^{2M}).
\tag{RH18}
\]

Such neighborhoods exist around the origin and locally around fixed
real source compacts inside the declared Laplace domain. The original
real partition function is positive, its derivatives are uniformly
bounded, and RH11 keeps the effective partition function close.
No normalized assertion crosses arbitrary complex partition zeros.

Taking \(N\) tensor derivatives of RH18 gives the connected response
with error \(O(a^{2(M-N)})\). In the case RH17, write
\(\nu_Q(\cdot)=\nu[(\cdot)e^Q]/\nu e^Q\). Then

\[
\boxed{\quad
\operatorname{Cov}_{\mu_X}(T_1,T_2)
=\operatorname{Cov}_{\nu_{Q_{a,3}}}(D_1,D_2)
 +\nu_{Q_{a,3}}D_{12}+O(a^2).
\quad}
\tag{RH19}
\]

This follows by differentiating the logarithm, rather than
multiplying approximate large one-point functions. No correlation
inequality under the effective retained measure is used.

## 6. The retained score at arbitrary finite source degree

Keep SL17--SL18/JW33:

\[
\mathscr S_a^I(v)=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)\Pi_{xj},
\qquad
\nu[\Pi_{xj}G]=\nu[d_{xj}\partial_xG],\qquad |d_{xj}|\le1.
\tag{RH20}
\]

Let \(v\) be fixed smooth compact, or fixed rapidly decreasing.
For \(\theta_x=\partial_xZ_{a,M}(U)\), the Boolean identity gives

\[
\nu[\mathscr S_a^I(v)e^{Q_{a,M}}]
=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)
 \nu\!\left[d_{xj}e^{Q_{a,M}}
       \frac{1-e^{-2\sigma_x\theta_x}}{2\sigma_x}\right].
\tag{RH21}
\]

The scalar pressure has zero spin derivative. Each
\(\theta_{x,k}:=\partial_xC_{a,k}(U)\) has source degree \(k\)
and size \(O(a^{2k}p_x)\). Define the finite polynomial

\[
J_a^{[M]}(v;U)=\frac1a\sum_{x\in J,j}\bar v_{j,a}(ax)d_{xj}
 \sum_{\ell=1}^M[r^\ell]\,
 \frac{1-\exp[-2\sigma_x\sum_{k=1}^M r^k\theta_{x,k}]}
      {2\sigma_x}.
\tag{RH22}
\]

Here \([r^\ell]\) is ordinary coefficient extraction. Its first
two degrees are \(\partial_xKU+\partial_xC_{a,2}
-\sigma_x(\partial_xKU)^2\), exactly JW36, including the Boolean
collision sign.

The omitted source degrees in RH21 are \(O(a^{2M+2}p_x)\).
The score sum costs \(a^{-4}\), whence

\[
\nu[\mathscr S_a^I(v)e^{Q_{a,M}}]
=\nu[J_a^{[M]}(v;U)e^{Q_{a,M}}]+O(a^{2M-2}).
\tag{RH23}
\]

Replacing \(V_a\) by \(Q_{a,M}\) before this step has the same
error. Apply RH20 to \(e^{Q_{a,M}}(e^{R_{a,M}}-1)\).
The first Boolean product-difference term has size
\(O(a^2)O_{L^p}(a^{2M})=O_{L^p}(a^{2M+2})\).
The second contains \(\partial_xR_{a,M}=O(a^{2M+2}p_x)\).
Changing one retained spin changes the exponential modulus by at
most \(e^{Ca^2p_x}\), preserving RH3's weights. After summation,

\[
\boxed{\quad
\mu[\mathscr S_a^I(v)e^U]
=\nu[J_a^{[M]}(v;U)e^{Q_{a,M}(U)}]+O(a^{2M-2}).
\quad}
\tag{RH24}
\]

The score identity saves two powers compared with a raw supremum
bound; this saving is used before taking tensor derivatives.

## 7. The original residual with any fixed tensor multiplicity

Let the unchanged residual be

\[
\mathcal R_a^0(v)=\mathcal P_a^{\rm e}(v)
                 -\mathcal T_a^0(\mathcal S_a v),\qquad
K\mathcal R_a^0(v)=\mathscr S_a^I(v)
                 -K\mathcal T_a^0(\mathcal S_a v).
\tag{RH25}
\]

For compact \(v\), the tensor mean is exactly zero: its diagonal
mean multiplies a telescoping discrete divergence, and its
offdiagonal mean is zero by reflection. Its \(L^2\) norm is
\(O(a^{-2})\) by the original even-field estimate.

For \(\ell\ge1\), set

\[
B_{a,\ell}(v;U)=\frac1{\ell!}
 \kappa_{\ell+1}^K(\mathcal R_a^0(v),U^{\otimes\ell}).
\tag{RH26}
\]

These are finite connected-tuple formulas rooted at an original
score/tensor record. The conditional tree count of JW39 yields

\[
\|B_{a,\ell}\|_\infty\le C_\ell\lambda_a^\ell a^{-4},\qquad
\left\|\frac{K[\mathcal R_a^0(v)e^U]}{Ke^U}
-K\mathcal R_a^0(v)-\sum_{\ell=1}^M B_{a,\ell}\right\|_\infty
\le C_M\lambda_a^{M+1}a^{-4}.
\tag{RH27}
\]

The \(a^{-4}\) cost includes the score's actual inverse mesh.
The tensor root has the smaller \(a^{-3}\) cost.
Define the retained insertion

\[
W_a^{[M]}(v;U)=J_a^{[M]}(v;U)
-K\mathcal T_a^0(\mathcal S_a v)
+\sum_{\ell=1}^M B_{a,\ell}(v;U).
\tag{RH28}
\]

For \(M\ge2\), RH10, RH24 and RH27 prove

\[
\boxed{\quad
\mu[\mathcal R_a^0(v)e^U]
=\nu[W_a^{[M]}(v;U)e^{Q_{a,M}(U)}]+O(a^{2M-2}).
\quad}
\tag{RH29}
\]

The rooted conditional tail is \(O(a^{2M-2})\).
The tensor's source-change error is
\(a^{2M}\|K\mathcal T_a^0\|_2=O(a^{2M-2})\).
For \(B_{a,\ell}\), the centered exponential remainder times its
supremum costs \(O(a^{2M+2\ell-4})\), largest at \(\ell=1\).
The score is paid by RH24. Thus no uncentered pressure error is
multiplied by an uncontrolled raw insertion.

For \(U=U_a(t)\), write

\[
\mathscr D_B=a^{-2|B|}\partial_{t_B}\big|_{t=0}.
\tag{RH30}
\]

Leibniz and RH13 give the complete hierarchy

\[
\boxed{\begin{split}
&\mu\!\left[\mathcal R_a^0(v)
                  \left(\prod_{i=1}^N T_{a,i}\right)e^{X_a}\right]\\
&\quad=\nu\!\left[e^{Q_{a,M}(X_a)}
 \sum_{B\subset\{1,\ldots,N\}}
   \bigl(\mathscr D_B W_a^{[M]}(v;U_a)\bigr)
   \mathfrak B_{a,\{1,\ldots,N\}\setminus B}^{[M]}(X_a)\right]
 +O(a^{2(M-N-1)}).
\end{split}}
\tag{RH31}
\]

Choose \(M=N+2\) for \(O(a^2)\). Every derivative is a finite
derivative of the displayed conditional cumulants and RH22.
Derivatives hitting the rooted response and those hitting the
source are both present. All overlaps of the residual, tensors,
and magnetic/even source records are retained. Removing the
nonempty \(B\) terms would remove actual Ward collisions.

For \(N=0,M=2\), RH29 is JW40 with its scalar factor
\(e^{P_{a,3}}\) retained. The new result is the complete fixed-\(N\)
hierarchy, not a changed one-insertion normalization.

## 8. Degree budgets and the remaining estimate

| Original response | Retained degree | Scalar degree | Error |
| --- | --- | --- | --- |
| Generating function | \(M\) | \(M+1\) | \(O(a^{2M})\) |
| \(N\) raw tensors | \(M\ge N\) | \(M+1\) | \(O(a^{2(M-N)})\) |
| One residual and \(N\) raw tensors | \(M\ge N+2\) | \(M+1\) | \(O(a^{2(M-N-1)})\) |

Degree \(N+1\) suffices for \(N\) tensors; degree \(N+2\)
suffices for one residual plus \(N\) tensors, both with
\(O(a^2)\) error. These are sufficient schedules, without an
optimality claim for arbitrary \(N\). JW30a supplies a sharp
trace obstruction for the specific one-insertion linear shortcut.

All test families and tensor counts are fixed. No growing
conformal-cutoff schedule is assigned to RH31 without paying its
additional tensor-source domains and collision weights. The
previous one-insertion cutoff windows keep their scope.
Nor is there a fixed neighborhood for an unscaled raw tensor
exponential: the auxiliary probe RH2 carries \(a^2\).

The effective insertions can be large and cancel. RH14 and RH31
do not establish stress tightness, uniform raw stress moments,
or convergence of the signed retained expectation. Proving the
Ward identity still requires an estimate of that specified
expectation. At every fixed hierarchy level its conditional
source tail is now removed with vanishing error, with all
finite connected collision terms kept.

## 9. Provenance

- [Joint retained stress sources][joint], JW1--JW17 and JW31--JW40:
  source domains, conditional cumulants, scalar pressure,
  and the full one-insertion quadratic formula.
- [Even-core Laplace control][even], EA2--EA4 and EA26--EA30:
  all fixed moments and a small original exponential neighborhood.
- [Quasilocal odd matching][odd]: the previously adopted fixed-local
  odd moment/source comparison. No matching rate is used here.
- [Fixed-strength contact transport][strength], FS5--FS9:
  conditional connected-tuple summation.
- [Stress contact projection][stress], SP2--SP3, and
  [linear stress reduction][linear], SL4 and SL17--SL18:
  the actual tensor/residual and exact retained score.

The parity budget RH6, auxiliary-source construction, Bell-polynomial
and connected-response formulas, and residual hierarchy are the
derivations of this continuation. The original signed stress and
conformal-limit conclusions remain open.

[joint]: joint-retained-stress-source.md
[even]: even-core-laplace-control.md
[odd]: quasilocal-odd-matching.md
[strength]: fixed-strength-contact-transport.md
[stress]: stress-contact-projection.md
[linear]: stress-linear-reduction.md
