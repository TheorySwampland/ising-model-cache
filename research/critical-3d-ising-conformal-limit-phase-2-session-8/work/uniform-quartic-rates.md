# Uniform quantitative current limits through Ising hardening

Date: 2026-10-29, America/Los_Angeles. Fourteenth exploration batch.
Starting main: 2b532354e5aa6f78bc9cc850e06634421e28062e.
Status: author derivations from the inherited and primary inputs
specified below; not independently reviewed or formally certified.
No literature-priority claim is made.

## 1. The quantitative gap and the family under consideration

[CQ] proved qualitative current and physical/own-sign uniformity
on every compactified half-line \([g_0,\infty]\). Its finite-cover
argument deliberately did not presume a uniform constant in
the strong critical bubble lower bound. This note supplies that
constant by tracking the reflected-current proof of
Duminil-Copin--Panis [DP], including its inverse-temperature
factors. The weighted shells of [QC] then have a common
inverse-double-logarithmic budget.

Fix \(g_0>0\). For finite \(g\ge g_0\), use the actual critical
nearest-neighbor quartic law
\[
 \rho_g(dt)\propto e^{-g(t^2-1)^2}dt,\qquad
 \beta_g=\beta_c(g),\qquad G_g(x)=\mu_g(\phi_0\phi_x).
\]
At \(g=\infty\) use the original critical nearest-neighbor
Ising law, with \(\phi=s\), \(M_j=1\), and its ordinary current.
Let \(I_g=\mathsf P_g^{0\infty}\), already identified by CI/CQ.
All fields use their own model's actual physical reference
variance, as in CQ30--CQ34.

The new uniform conclusions are:

* Complete total-current splitting has
  \(\chi^2\le C_{g_0}/\log\log N\).
* One and two fixed endpoint current windows have TV error
  \(C_{g_0,F,J,a}(\log\log N)^{-a}\), every \(0<a<1/2\).
* Fixed local odd subquartic envelope balls project in
  \(L^p(\mathscr H_{-6})\) with every exponent
  \(b<1/[2\max\{p,2\}]\), uniformly in g. The proof also
  permits deterministic site- and scale-dependent choices
  inside the same envelope ball.
* The controlled influence classes of OSC have uniform
  complete-source TV/log-normalizer rates \(b<1/4\) and
  symmetric-entropy rates \(a<1/2\). Weighted quasilocal
  completions have uniform two-budget bounds.

The comparison of an endpoint current and its limiting
amplitude/FK lift always uses the same g. No TV continuity of
continuous amplitudes across \(g=\infty\) is asserted. No
comparison between different macroscopic critical laws follows.
The constants are finite and uniform as mathematical constants;
they are not numerically certified critical parameters.

## 2. An explicit uniform input package

CQ4, CQ8 and its actual hard-endpoint input give constants
\[
 0<\beta_-\le\beta_g\le\beta_+<\infty,\qquad
 m_1:=\inf_{g\in[g_0,\infty]}M_{1,g}>0,\qquad
 m_2:=\inf_{g\in[g_0,\infty]}M_{2,g}>0 .
 \tag{UQR1}
\]
The prior moment bounds follow either from compactified
continuity or directly from the one-site integrals. These
constants are fixed before any source placement or scale.

For an even source multiplicity map \(|A|\le2k\), QMC4--QMC5
have the common constants
\[
 \begin{split}
 S_k^*&=
 \frac{4g_0+6\beta_+
       +\sqrt{(4g_0+6\beta_+)^2+16g_0(2k+7)}}{8g_0},\\
 E_{\nu_g^A}\exp\left(t\sum_{v\in W}r_v^2\right)
   &\le
 \exp\left\{|W|\left(S_k^*t+\frac{t^2}{4g_0}\right)\right\},
                  \qquad t\ge0 .
 \end{split}
 \tag{UQR2}
\]
Indeed \(S_k(g,\beta)\) increases with beta and decreases with
g after dividing its formula by g. The hard endpoint satisfies
the same bound with \(r_v=1\). Optimizing this quadratic
exponential estimate gives uniform quartic tails, and hence
uniform moments of every fixed local subquartic envelope.

For later use it is better to sum the parity-Poisson estimate
directly than to apply Hölder with order proportional to the
number of tested edges. Let F be any finite edge set and
\(V(F)\) its incident vertices. With
\(c_t=3\beta_+(e^t-1)\), conditioning on the full parity and
radii, then applying UQR2, gives
\[
 \boxed{
 E_{\mathsf P_g^A}\exp\left(t\sum_{e\in F}n_e\right)
 \le
 \exp\left\{|F|t+
        |V(F)|\left(S_k^*c_t+\frac{c_t^2}{4g_0}\right)\right\}.}
 \tag{UQR3}
\]
To verify it, the conditional product of cosh/sinh ratios is
at most
\(\exp\{|F|t+(e^t-1)\sum_{ab\in F}J_{ab}r_ar_b\}\).
Young's inequality and maximum degree six bound its second
term by \(c_t\sum_{V(F)}r_v^2\). The logarithm in UQR3 is
linear in \(|F|\), since \(|V(F)|\le2|F|\); the positions of
F and A do not enter. The same improvement was found
concurrently in this batch's [growing-window work][GWR].

CI's vacuum atom also has a common, dimension-explicit bound:
\[
 \mathsf P_g^0(n_F=0)
 \ge\exp\left[-\beta_g\sum_{ab\in F}G_g(a-b)\right]
 \ge\exp[-\beta_+S_0^*|F|].
 \tag{UQR4}
\]
These are statements for complete source laws, not arbitrary
histories conditioned on previously revealed counts.

The remaining spatial constants used by QC/QE can be chosen
uniformly:
\[
 \begin{split}
 &G_g(0)\le S_0^*,\qquad
 \frac{c}{(1+n)^2}\le q_g(n):=G_g(ne_1)
                         \le\frac{C}{1+n},\\
 &\chi_g(R)\le C(R/r)^2\chi_g(r),
                         &&R\ge r\ge1,\\
 &\sup_{|z|_\infty\ge N}
       \left|\frac{G_g(z+e)}{G_g(z)}-1\right|
          \le C_p\log(2+N)N^{-1/p},
                         &&p>3 .
 \end{split}
 \tag{UQR5}
\]
Here and below constants depend on \(g_0\) and fixed displayed
parameters, never on g. CQ16--CQ17 already pay the coarse
lower bound and the absolute-gradient argument. For the
sliding susceptibility statement, [ADC, Theorem 5.6][ADC]
has the actual nearest-neighbor real-spin scope used by QC.
Its inverse-beta factor, and any absorption of the diagonal
term in its Fourier proof, are bounded using UQR1. Equivalently
retain the proof's additive \(C/\beta\) term and use
\(\chi_g(r)\ge G_g(0)\ge m_2\).
This does not require a common set of regular scales.

## 3. Tracking the strong lower-bound constant

The following is a parameter accounting of the published
reflected-current argument, not a new bubble-divergence theorem.
We record the accounting because merely citing its pointwise
corollary would leave the gap in CQ unresolved.

Use the GS Ising-type approximants in DP Section 3 at a fixed
subcritical coupling in \([\beta_-/2,\beta_+]\). In its notation,
\(B_x\) is the fiber over x and \(\mathcal S_n\) is the set of
fibers excluded from all six reflected boundary clusters.
DP Lemma 3.5(i), a union bound and the off-diagonal infrared
bound give
\[
 \mathsf P^0(0\notin\mathcal S_n)
 \le C\beta\sum_{u\sim0}G(0,\mathcal R_nu)
 \le \frac{C'}{n},\qquad n\ge2 .
 \tag{UQR6}
\]
The infrared bound is used in the form
\(G(x)\le C/(\beta|x|)\); thus the tested coupling cancels.
The constants in this step do not involve the number of
GS spins per fiber. Fix \(n_0\) so that the right side is
at most \(1/2\).

On a sharp-length window, every eligible finite set containing
0 has its boundary sum at least \(1/4\). We use the \(1/4\)
version \(L'\) of DP Remark 2.6, which is stable in the
GS approximation. Consequently its unmultiplied boundary
expectation, and then one of its six directional upper
bounds, satisfy
\[
 E\left[\mathbf1_{\{0\in\mathcal S_n^1\}}
       \sum_{\substack{x\in\mathcal S_n^1\\y\sim x,\ y\in B_n}}
       \mathbf1_{\{B_y\leftrightarrow\mathbb H_n\}}
               G_{\mathcal S_n^1}(0,x)\right]
       \ge\frac{c}{\beta}.
 \tag{UQR7}
\]
This is the same sharpness and symmetry step as DP
(2.10)--(2.16), with fibers retained.
DP Lemma 3.6 bounds the expectation by beta times the
three-index reflected product sum. Therefore
\[
 \beta^2
 \sum_{\substack{x\in B_n\\y\sim x\\y'\sim y}}
       [G(0,x)-G(0,\mathcal R_nx)]G(y,\mathcal R_ny')
                      \ge c .
 \tag{UQR8}
\]
Retaining these two beta factors is useful: no invariance of
a dimensionful lower-bound constant under arbitrary changes
of field units is being assumed.

For clarity the extra neighbor \(y'\) does not change the
spectral reduction. If \(x_1\le n/2\), then
\(|y-\mathcal R_ny'|_\infty\ge n-3\); MMS bounds the second
factor by \(q(\lfloor n/4\rfloor)\) for \(n\ge8\).
The first part of the sum costs
\(Cq(\lfloor n/4\rfloor)\chi_n\).
For \(x_1>n/2\), the absolute spectral gradient bound is
\[
 G(0,x)-G(0,\mathcal R_nx)
 \le C\frac{n-x_1}{n}q(\lfloor n/4\rfloor).
\]
There are \(O(n^2)\) sites on each layer, and
the second correlation is bounded by
\(q(\max\{0,2(n-x_1)-3\})\).
Summing the layers costs
\(Cnq(\lfloor n/4\rfloor)\sum_{k\le4n}(k+2)q(k)\).
The finitely many offset layers use \(q(0)\).

For each fixed actual quartic model and each fixed n, take
the GS approximation limit first, using DP Proposition 3.7
and its \(L'\) formulation. Then let beta increase to the
actual critical value. All constants just obtained are common,
so no uniformity of those limits has to be assumed. Replacing
n by \(4n\), and using \(\beta\le\beta_+\), yields
\[
 \boxed{
 q_g(n)\ge
 \frac{c_{g_0}}{\chi_g(4n)+nH_g(4n)},\qquad
 H_g(R)=\sum_{k\le R}(k+2)q_g(k),\quad n\ge n_0'.}
 \tag{UQR9}
\]
The Ising endpoint follows either by its original reflected
argument or by CQ's local hard limit. DP's Theorems 1.2--1.3
and Remark 3.4 are the published mechanism; UQR6--UQR9
identify a sufficient common initial scale and parameter
corridor for this application.

## 4. The same finite weighted shells now work with common budgets

Use precisely QC's notation
\[
 b_{g,j}=2^{3j}q_g(2^j)^2,\qquad
 \mathcal B_{g,j}=1+q_g(0)^2+\sum_{i=0}^j b_{g,i}.
\]
The Cauchy--Schwarz and dyadic comparisons QC12--QC15 use
only geometry and the diagonal bounds. UQR9 consequently
gives, uniformly in g,
\[
 b_{g,j}\mathcal B_{g,j}\ge c,\qquad
 c\sqrt{1+j}\le\mathcal B_{g,j}\le C2^j .
 \tag{UQR10}
\]
The common finite initial segment is absorbed using UQR5.
For the lower growth, sum
\(\mathcal B_{g,j}^2-\mathcal B_{g,j-1}^2
 \ge b_{g,j}\mathcal B_{g,j}\).
The upper growth uses \(q_g(2^j)\le C2^{-j}\).
This is the parameter-uniform form of the already credited
DP bubble estimate, not a new critical exponent.

Fix QC's width \(\ell\), small regularity constant \(c_0\)
and residue spacing M independently of g. An index j is good
when \(q_g(2^{j+\ell})\ge c_0q_g(2^{j-\ell})\), and
\(D_{g,j}=1+\mathcal B_{g,j+\ell}/b_{g,j}\).
QC31--QC32 then have common constants:
\[
 \sum_{\substack{m+\ell\le j\le n\\j\ {\rm good\ for}\ g}}
             D_{g,j}^{-1}
 \ge c\log\frac{\mathcal B_{g,n}}{\mathcal B_{g,m+2\ell}}-C .
 \tag{UQR11}
\]
The bad-window recurrence has coefficient
\(2^{6\ell}c_0^2<1\); its starting accumulator is retained.
All quantities used to absorb its finitely many initial
terms are uniformly bounded by UQR10.

Set \(m_N=\lfloor\log_2((\log N)^{1/4})\rfloor\) and
\(n_N=\lfloor(\log_2N)/8\rfloor\). The ratio in UQR11 is
at least \(c(\log N)^{1/4}\). Choose the residue class
carrying the largest reciprocal budget in this finite interval.
Its choice may depend on g and N; continuity of this choice is
unnecessary. The finite support \(S_{g,N}\) and exact QC weights
then satisfy
\[
 \begin{split}
 &S_{g,N}\subset
       B_{2N^{1/8}}\setminus B_{c(\log N)^{1/4}},\\
 &W_{g,N}:=\sum_{j\in I_{g,N}}D_{g,j}^{-1}
                         \ge c\log\log N .
 \end{split}
 \tag{UQR12}
\]
The geometric inner and outer support bounds are common.

QPC's exact finite-current inequality has no parameter error.
The diagonal constant in AQS is uniformly bounded by UQR2,
and all QC within- and cross-shell constants use only UQR5,
the fixed regularity width, and the retained bubble costs.
Thus QC27--QC28, with UQR5 at \(p=4\), proves
\[
 \boxed{\begin{split}
 &\sup_{\substack{g\in[g_0,\infty]\\|y|_\infty\ge N}}
 \chi^2\!\left(
    \sum_{u\in S_{g,N}}\alpha_{g,N,y}(u)
          [\mathsf P_g^{0u}*\mathsf P_g^{uy}]
       \,\middle\Vert\,\mathsf P_g^{0y}*\mathsf P_g^0\right)
                         \le\frac{C}{\log\log N},\\
 &\sup_{\substack{g\in[g_0,\infty]\\|y|_\infty\ge N}}
 \|\alpha_{g,N,y}-\alpha_{g,N,\infty}\|_1
                         \le C N^{-1/8}\log N .
 \end{split}}
 \tag{UQR13}
\]
The source-shift ratio error is bounded by summing at most
\(CN^{1/8}\) relative-gradient steps. The complete-law density
passage is the already paid QC8--QC9 cylinder-duality argument.
No equality between the distinct raw-pair and total-current
splitting variables is used.

## 5. Uniform endpoint products and weighted odd coefficients

CI's fixed-dimensional deconvolution has common constants by
UQR3--UQR4. The local source replacement error used in CI
has common constants by CQ17/UQR5. Therefore its reference
mixture argument, applied to UQR13, gives the first line
below. QE's source-correct two-window PGF subtraction uses
only these same moment bounds and explicit correlation
budgets. Keeping the first-end mixture until deconvolution
as in QE12--QE17 gives the second:
\[
 \boxed{\begin{split}
 \sup_{\substack{g\in[g_0,\infty]\\|y|_\infty\ge N}}
 \|\mathsf P_g^{0y}|_F-I_g|_F\|_{\rm TV}
          &\le C_{F,a}(\log\log N)^{-a},\\
 \sup_{\substack{g\in[g_0,\infty]\\|y|_\infty\ge N}}
 \|\mathsf P_g^{0y}|_{F,J+y}-I_g|_F\otimes I_g|_J\|_{\rm TV}
          &\le C_{F,J,a}(\log\log N)^{-a},
             \qquad 0<a<\tfrac12 .
 \end{split}}
 \tag{UQR14}
\]
The already identified IIC at each g is used when the endpoint
is sent to infinity in the finite reference-mixture comparison.
The bound is common before taking the supremum in g. No
exchange of a parameter limit and an endpoint limit is needed.

All windows remain fixed in this theorem. UQR3--UQR4 expose
the inputs needed for a separate growing-dimensional inversion;
UQR14 by itself is not such an inversion.
Adjoining incident stars and applying the exact same-g radial
and FK kernels contracts TV. Fixed count/radial weights retain
every strict exponent through Hölder and their uniform higher
moments. This includes g equal to infinity; the kernel there
has deterministic unit amplitudes.

For a fixed support W and envelope
\(\Psi=\exp(t\sum_W|\phi|^s)\), \(s<4\), let O,P range over
all measurable local odd functions with absolute value at most
\(\Psi\). The finite insertion paths for the Walsh subsets are
chosen once, independently of g and of O,P. PR's downward
moment ratios use \(M_{1,g}^{-1}\le m_1^{-1}\), and UQR2--UQR3
bound every fixed moment of their insertion marks. Hence
\[
 \boxed{\begin{split}
 \sup_{g,O,\ |y|\ge N}
   \left|\frac{\mu_g(O_0\phi_y)}{G_g(y)}-\ell_g(O)\right|
       &\le C_a(\log\log N)^{-a},\\
 \sup_{g,O,P,\ |y|\ge N}
   \left|\frac{\mu_g(O_0P_y)}{G_g(y)}
                         -\ell_g(O)\ell_g(P)\right|
       &\le C_a(\log\log N)^{-a},
                    \qquad 0<a<\tfrac12 .
 \end{split}}
 \tag{UQR15}
\]
There is no continuity requirement on the choices \(O=O_g\).
This compares each observable with its coefficient at the same
parameter. It is not a cross-parameter convergence theorem for
arbitrary measurable tests at the hard endpoint.

## 6. Uniform whole-field and finite source rates

Let \(V_{R,g}\) be CQ's fixed reference variance and put
\(c_{R,g}=V_{R,g}^{-1/2}\). At each g,R,x one may choose an
odd observable \(O_{g,R,x}\) on the same translated finite
window, with the same envelope \(\Psi\). Define
\[
 Z_{R,g}
 =c_{R,g}\sum_x
       [O_{g,R,x}(\tau_x\phi)
                    -\ell_g(O_{g,R,x})\phi_x]\,\delta_{x/R}.
 \tag{UQR16}
\]
The choice is deterministic; no regularity in x,R or g is
needed. AO's odd-block moment graph already bounds products
of different functions at different sites. UQR2 makes all its
fixed-moment constants common, including overlaps and repeated
labels. UQR15 gives its mixed residual covariance uniformly.

For completeness a coarse uniform near-diagonal estimate
suffices. From UQR5 and MMS,
\(\chi_g(R)\ge cR\), while \(\chi_g(L)\le CL^2\);
cube overlap gives \(V_{R,g}\ge cR^3\chi_g(R)\).
Consequently, for Schwartz f,
\[
 E_{\mu_g}|Z_{R,g}(f)|^2
 \le C_a\|\langle z\rangle^4f\|_{H^2}^2
       \left[\frac{L^2}{R}
                +(\log\log L)^{-a}\right],
             \qquad 0<a<\tfrac12 .
 \tag{UQR17}
\]
The far term uses the absolute-coefficient variance bound
CQ31. The finite set of overlapping displacements is paid by
the uniform local moments and lower correlations. This
weaker polynomial near-diagonal estimate is enough; it avoids
requiring a sharper susceptibility exponent for this passage.

Take \(L=\lfloor R^{1/4}\rfloor\), sum in the same negative
Hermite norm as AO/OSC, then interpolate with an arbitrarily
high fixed moment. This proves
\[
 \boxed{
 \sup_{g\in[g_0,\infty]}
       \|Z_{R,g}\|_{L^p(\mu_g;\mathscr H_{-6})}
 \le C_{p,b}(\log\log R)^{-b},
             \qquad 0<b<\frac1{2\max\{p,2\}} .}
 \tag{UQR18}
\]
The supremum includes all arrays in UQR16. Every fixed mixed
moment and finite characteristic-function comparison retains
every exponent \(b<1/4\): bound one residual factor in L2
and all remaining factors with the uniform higher moments.

Fixed local defects and compact physical magnetic sources
have the uniform likelihood moments of AO25--AO26, by
UQR2 and CQ31. Hölder with a strict exponent reserve therefore
preserves UQR18 and those mixed-moment rates within each
actual tilted law. Comparing two different local-defect field
laws still uses LD's separate theorem.

For complete odd-source experiments impose OSC's common
sign-flip influence condition
\[
 |O(\phi)-O(\phi^{[u]})|
       \le2(a_u+b_u|\phi_u|),\qquad
       \sum_u(K_*a_u+b_u)<\infty,\qquad
 K_*=\max(1,m_1^{-1}).
 \tag{UQR19}
\]
For fixed finite support, OSC8 then has a common Gaussian
source envelope after replacing \(K_g\) by \(K_*\). Let
\(\mathcal A\) be any fixed finite field-source action from
such arrays, and \(\mathcal B\) its calibrated physical linear
source, with the real source coefficients in a fixed compact
set. OSC21--OSC24 now gives
\[
 \boxed{\begin{split}
 \sup_g\{|\log Z_{\mathcal A}-\log Z_{\mathcal B}|
                  +\|\mu_g^{\mathcal A}
                           -\mu_g^{\mathcal B}\|_{\rm TV}\}
       &\le C_b(\log\log R)^{-b},
                           &&0<b<\tfrac14,\\
 \sup_g\{D(\mu_g^{\mathcal A}\Vert\mu_g^{\mathcal B})
                  +D(\mu_g^{\mathcal B}\Vert\mu_g^{\mathcal A})\}
       &\le C_a(\log\log R)^{-a},
                           &&0<a<\tfrac12 .
 \end{split}}
 \tag{UQR20}
\]
These are TV and entropy of the full tilted configuration
laws. The Gaussian bound also pays entire generating functions
and fixed derivatives on compact complex source sets.
Uniform fixed local-defect versions follow exactly as in
OSC's density argument. None of these statements assigns a
finite real source normalizer to AO's general
subquartic-exponential observable class.

For bounded uniformly quasilocal arrays in a common weighted
oscillation ball \(\Omega_s\le M\), \(s>3\), OSC31 is already
parameter independent. Combining it with UQR18 yields the
explicit two-budget bound
\[
 \sup_g\|Z_{R,g}\|_{L^p(\mathscr H_{-6})}
       \le C_{p,s,M}L^{3-s}
                         +C_{L,p,b}(\log\log R)^{-b}.
 \tag{UQR21}
\]
The complete-source TV/log-normalizer bound has the same form
with \(b<1/4\). The symmetric-entropy bound follows by applying
OSC23 to the corresponding variance budget with any exponent
below one. First choose L and then R; the constants
\(C_{L,p,b}\) are not claimed bounded as L grows.

The endpoint interpretation is also jointly uniform on every
\(\Omega_s\le M\) ball with \(s>13\): OSC33's global shift
constant is common by UQR5, and its endpoint error has the
two-budget form
\[
 C_{s,M}L^{13-s}+C_{L,a}(\log\log N)^{-a},
                         \qquad 0<a<\tfrac12 .
 \tag{UQR22}
\]
The unweighted sparse-sign counterexample in AO is unaffected.

## 7. A quantitative simultaneous hardening comparison

In particular UQR18 gives
\[
 \boxed{
 \sup_{g\in[g_0,\infty]}
 \|\Phi_{R,g}^{\phi}-c_g\Phi_{R,g}^{s}\|
            _{L^p(\mu_g;\mathscr H_{-6})}
       \le C_{p,b}(\log\log R)^{-b},
 \quad 0<b<\frac1{2\max\{p,2\}} .}
 \tag{UQR23}
\]
CQ29 bounds both \(c_g\) and its inverse uniformly. The
physical/own-sign complete finite source experiments satisfy
UQR20 with the same uniformity.

Unit 6's concurrently published [FA26--FA34][FA] identifies
the complete-mark amplitude and proves
\[
 A_I=\frac{6\beta_c^I-3/2}{8},\qquad
 |c_g-1-A_I/g|\le Cg^{-2}
                  \quad(g\text{ sufficiently large}).
 \tag{UQR24}
\]
This is an adopted amplitude expansion, not a new coefficient
calculation here. Its proof retains the actual complete
quadratic mark and uses only the already paid Lipschitz
hard-endpoint critical curve; it does not differentiate a
spatial asymptotic.

Combining that expansion with UQR23 and the uniform sign
moment bound makes FA43's formerly qualitative spatial
term quantitative:
\[
 \boxed{\begin{split}
 \|\Phi_{R,g}^{\phi}-\Phi_{R,g}^{s}\|_{L^p(\mathscr H_{-6})}
        &\le C_{p,b}[(\log\log R)^{-b}+g^{-1}],\\
 \|\Phi_{R,g}^{\phi}-(1+A_I/g)\Phi_{R,g}^{s}\|
                         _{L^p(\mathscr H_{-6})}
        &\le C_{p,b}[(\log\log R)^{-b}+g^{-2}],
 \qquad 0<b<\frac1{2\max\{p,2\}} .
 \end{split}}
 \tag{UQR25}
\]
The same replacement in a fixed finite physical/sign
experiment gives TV/log-normalizer error
\(C_b[(\log\log R)^{-b}+g^{-2}]\), \(b<1/4\), when the
first-order scalar is used. This follows directly by applying
the Gaussian envelope and OSC21 to the sum of the spatial
residual and the deterministic scalar error. Every path
\(g_R\to\infty\) is allowed, with both costs displayed.

These remain comparisons on each changing model's own
physical/sign coupling at the same radius. In particular,
UQR25 does not compare \(\Phi_{R,g_R}^s\) with the field of
the original Ising law at radius R.

## 8. Rooted bulk consequences and remaining scope

QE21--QE28 use only the finite two-window estimate, uniform
count/radial moments and the root-distance bound \(G_g(u)\le
C(1+|u|)^{-1}\). Their root/bulk factorization and ordinary
spatial averaging therefore have common constants too:
\[
 \sup_g E_{I_g}\left|
       |B_R|^{-1}\sum_{u\in B_R}f_{g,u}
                       -E_{\mathsf P_g^0}f_g\right|^2
       \le C_\eta R^{-\eta},\qquad 0<\eta<1 .
 \tag{UQR26}
\]
Here \(f_g\) is a fixed-window family with uniform moments
at every fixed order under the stated local source laws.
No parameter continuity is needed. This is ordinary spatial
averaging, not a root-cluster-selected average.

The main newly paid input is UQR9's uniform constant, which
turns QC's actual weighted experiment into UQR13. The
remaining fixed-window rate chain is inherited with its
constants displayed. UQR3 additionally records a sharper
finite-window moment envelope useful when the dimension
changes. The companion [GWR] carries out that separate
inversion and tracks the growing physical insertion cost;
neither step is hidden in the fixed-window statements here.

Concurrent unit 7 [GF36][GF] and unit 6 [FA42--FA43][FA]
use CQ's qualitative compact theorem for varying complete
marks and amplitude transport. Those scopes were read
before this extension. UQR25 quantifies FA43. Complete marks
whose support grows still require a truncation budget such
as UQR21, or a separately paid dependence on the window.

Unit 7 [CH2--CH14][CH] also compactifies all positive hardness
after a specified scalar change of field units, adjoining
the pure-quartic endpoint at zero. That distinct normalized
family is credited; this note retains the original physical
units and the stated half-line \(g\ge g_0>0\). No uniform
statement as \(g_0\downarrow0\) is inferred.

The source-free complete-exterior modulus, full sourced-exterior
mixing, tail triviality, spatial renormalization closure,
cross-prior macroscopic comparison, same-model scale convergence,
and the full conformal-limit proposition remain separate.
All unchanged finite-current and deconvolution proofs were
adopted rather than independently re-audited.

[CQ]: compact-quartic-projection.md
[QC]: quartic-splitting-concentration.md
[CI]: quartic-current-limit-identification.md
[QE]: quartic-endpoint-mixing.md
[QMC]: quartic-multisource-comparison.md
[AO]: actual-local-odd-projection.md
[OSC]: odd-source-contraction.md
[GWR]: growing-window-current-projection.md
[DP]: https://arxiv.org/html/2404.05700v2
[ADC]: https://arxiv.org/html/1912.07973v4#S5.SS3
[FA]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/fixed-scalar-amplitude-transport.md
[GF]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/critical-geometric-flow.md
[CH]: https://github.com/TheorySwampland/ising-model-cache/blob/2b532354e5aa6f78bc9cc850e06634421e28062e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/completion-compactified-hardness.md
