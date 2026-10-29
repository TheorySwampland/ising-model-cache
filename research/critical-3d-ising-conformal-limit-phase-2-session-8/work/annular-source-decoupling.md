# Annular source decoupling and finite local quadratic defects

Date: 2026-10-28, America/Los_Angeles. Tenth exploration batch.
Starting main: cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
Preceding own-unit publication: 632e6fe8f9c0d4ae3abbbc6af4b4994145f82820.
Status: author derivations with stated inherited inputs; no independent
review, formal certification, or literature-priority claim.

## 1. Result and the new endpoint range

Fix \(g>0\), the physical prior
\(\rho_g(dt)\propto e^{-g(t^2-1)^2}dt\), and the actual nearest-neighbor
critical free law in dimension three. Put
\[
 G(x,y)=\langle\phi_x\phi_y\rangle,\qquad
 q(n)=G(0,n e_1),\qquad
 r=\min(|x|_\infty,|y|_\infty),\quad
 R=\max(|x|_\infty,|y|_\infty).
 \tag{AS1}
\]
The sources x,y are distinct. Observation sets stay fixed near the
origin while r tends to infinity.

For a finite set F of existing nearest-neighbor edges, use the
response budget of the companion [local-current note][QSI]:
\[
 \Delta_F(x,y)=
 \frac{\beta_c(g)}{G(x,y)}
 \sum_{\{a,b\}\in F}
       [G(x,a)G(y,b)+G(x,b)G(y,a)].
 \tag{AS2}
\]

The first result removes the cone restriction when the two source
radii are comparable. For every fixed \(A\ge1\) and every
\(0<\eta<1/3\),
\[
 \boxed{
 \Delta_F(x,y)\le C_{g,F,A,\eta}r^{-\eta},
                    \qquad R\le Ar .}
 \tag{AS3}
\]
No angular alignment, regular scale, or critical exponent is assumed.
The strict exponent inequality accommodates the short-distance
anchor in the spectral interpolation.

There is also a growing aspect-ratio range. For
\(1<b<3/2\) and \(0<\eta<1-2b/3\),
\[
 \boxed{
 \Delta_F(x,y)\le C_{g,F,b,\eta}r^{-\eta},
                    \qquad R\le r^b,\quad r\ge2 .}
 \tag{AS4}
\]
Thus the result is not limited to fixed-ratio annuli. It still does
not cover every pair of remote endpoints with arbitrarily different
radii. QSI's separate MMS-cone theorem allows arbitrarily large R
when the endpoint geometry satisfies its bounded-ratio condition.

Combining AS3--AS4 with QSI gives the same exponents, with arbitrarily
small losses already absorbed into \(\eta\), for the TV distance
between the actual sourced and sourceless local current/amplitude/FK
laws. Whole-source-cluster intrusion and independence from the
complete source-cluster record then follow in these larger endpoint
ranges.

A second result upgrades that local comparison to all fixed finite
quadratic defects: arbitrary bounded changes of existing local
ferromagnetic pair couplings and arbitrary bounded local quadratic
site potentials leave a distant two-point function unchanged
asymptotically, uniformly over the whole defect family. The complete
complex local quadratic generating functions and every fixed
derivative are compared, not just their first coupling response.

## 2. Inherited physical inputs

The primary reflection-positive inputs are Aizenman--Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
Section 5, with its stated nearest-neighbor Griffiths--Simon scope:

* Proposition 5.1 supplies the MMS bounds
  \[
   q(|z|_1)\le G(0,z)\le q(|z|_\infty)
  \]
  and monotonicity of q.
* Proposition 5.3 supplies the positive axial spectral representation.
* The physical infrared bound and Corollary 5.8 supply, at criticality,
  \[
   \frac{c_g}{(1+n)^2}\le q(n)\le\frac{C_g}{1+n}.
   \tag{AS5}
  \]

The quartic critical free state has zero spontaneous magnetization
and is the unique physical critical state, by the GPPS input already
adopted in [QCP]. The subcritical spectral representations pass to
criticality. In detail, their measures have bounded total mass
\(G_\beta(0,0)\). Extract a weak limit on the one-point compactification
of \([0,\infty)\); any mass at infinity contributes zero at positive
axial distance. Convergence of the physical correlations as
\(\beta\uparrow\beta_c\) identifies the positive-distance transform.
We may therefore use
\[
 q(t)=\int_{[0,\infty)}e^{-t\lambda}\,\nu_g(d\lambda),
                      \qquad t>0,
 \tag{AS6}
\]
as an extension from integer t. It is decreasing and log-convex.
Bounds AS5 extend to real \(t\ge1\) by neighboring integers.

Only these axial facts and MMS are needed for the new geometric
estimate. We do not use an all-scale relative gradient bound or
assume that all large scales are regular.

For the distributional conclusions we adopt [QSI] in full:

1. QSI3 gives local current TV at most
   \(C_{g,F,\vartheta}\min(1,\Delta_F)^\vartheta\), for every
   \(0<\vartheta<1\).
2. QSI19--QSI21 give its exact common-kernel lift to local amplitudes
   and sprinkled FK edges when both sources are outside that window.
3. QSI29 and QSI35 turn local FK convergence into source-cluster
   avoidance and decoupling from its complete revealed record.

Those are actual quartic current statements. Their source and
moment factors are not replaced by an Ising switching identity.
[QEC], QEC9--QEC15, also supplies every fixed exponential budget for
local degrees and local squared amplitudes, uniformly in the source
positions. These estimates will pay the unbounded defect weights.

## 3. Spectral interpolation at comparable radii

We first state the elementary interpolation without lattice geometry.
Let \(0<t_0<s,t<\ell\). Convexity of \(\log q\) on
\([t_0,\ell]\) gives
\[
 \begin{split}
 q(s)&\le q(t_0)^{(\ell-s)/(\ell-t_0)}
                    q(\ell)^{(s-t_0)/(\ell-t_0)},\\
 q(t)&\le q(t_0)^{(\ell-t)/(\ell-t_0)}
                    q(\ell)^{(t-t_0)/(\ell-t_0)}.
 \end{split}
\]
Consequently, with
\[
 \gamma=\frac{s+t-2t_0}{\ell-t_0},
\]
\[
 \boxed{
 \frac{q(s)q(t)}{q(\ell)}
 \le q(t_0)^{2-\gamma}q(\ell)^{\gamma-1}.}
 \tag{AS7}
\]
The use below has \(0<\gamma<1\), so AS5 bounds the first factor
from above and the second by the lower bound on \(q(\ell)\).

Choose L so that every endpoint of F lies in \(B_L\), and take
\(r>2L+2\). MMS and the triangle inequality give, term by term,
\[
 G(x,a)\le q(r-L),\qquad G(y,b)\le q(R-L),\qquad
 G(x,y)\ge q(3(r+R)).
 \tag{AS8}
\]
If necessary interchange x,y so that \(|x|_\infty=r\).
The same estimates apply to the term with a,b exchanged.

Fix a small \(\epsilon>0\) and put
\[
 t_0=\epsilon r,\quad s=r-L,\quad t=R-L,\quad
 \ell=3(r+R),\qquad
 \gamma_{r,R}=
 \frac{r+R-2L-2\epsilon r}{3(r+R)-\epsilon r}.
 \tag{AS9}
\]
For sufficiently large r these values satisfy the hypotheses of
AS7. From AS5 and AS7,
\[
 \frac{q(r-L)q(R-L)}{q(3(r+R))}
 \le C_g(\epsilon r)^{-(2-\gamma_{r,R})}
                 [3(r+R)+1]^{2(1-\gamma_{r,R})}.
 \tag{AS10}
\]
When \(R\le Ar\), the right side is at most
\[
 C_{g,A,\epsilon}\,r^{-\gamma_{r,R}}.
 \tag{AS11}
\]
Uniformly over \(R\ge r\), the limiting lower value of
\(\gamma_{r,R}\) as \(r\to\infty\) is
\[
 \frac{2-2\epsilon}{6-\epsilon}
                    \longrightarrow\frac13
                    \quad(\epsilon\downarrow0).
 \tag{AS12}
\]
For any \(\eta<1/3\), choose epsilon small and then r large so that
\(\gamma_{r,R}\ge\eta\). Equations AS8--AS11 prove AS3 after
summing the finitely many response terms.

This interpolation uses both numerator correlations together.
Bounding them separately by \(C/r\) and then using only the
critical lower bound \(c/r^2\) on the denominator would give a
constant and miss the decay.

The exponent \(1/3\) here is an estimate for a local source-response
ratio. It is not a magnetic anomalous dimension or a scaling
exponent for G.

## 4. Sources with a growing disparity of radii

A second consequence of the axial spectral representation is useful.

**Ratio lemma.** For every \(C_0>1\) and \(p>C_0\),
\[
 \frac{q(t)}{q(C_0t)}
       \le C_{g,C_0,p}(1+t)^{1-1/p},\qquad t\ge1.
 \tag{AS13}
\]

*Proof.* Set
\(\theta=(p-C_0)/(p-1)\in(0,1)\).
The point t lies between \(\theta t\) and \(C_0t\), and log-convexity
gives
\[
 q(C_0t)\ge\frac{q(t)^p}{q(\theta t)^{p-1}}
          \ge c_{g,C_0,p}t^{p-1}q(t)^p
 \tag{AS14}
\]
for large t. The finitely bounded range is absorbed into the constant.
Also \(q(C_0t)\ge c_{g,C_0}t^{-2}\).
Writing \(u=tq(t)>0\), the two bounds yield
\[
 \frac{q(t)}{q(C_0t)}
       \le C_{g,C_0,p}\min\{tu,u^{1-p}\}
       \le C_{g,C_0,p}t^{1-1/p}.
 \tag{AS15}
\]
For the last inequality split at \(u=t^{-1/p}\). This proves AS13.
\(\square\)

Fix \(b<3/2\) and \(\eta<1-2b/3\). Choose \(p>3\) close enough
to three that
\[
 1-b(1-1/p)>\eta.
 \tag{AS16}
\]
Choose \(3<C_0<p\) and then \(A_0<\infty\) so large that
\(3(1+1/A_0)<C_0\).

When \(R\le A_0r\), AS3 supplies the desired \(r^{-\eta}\) bound,
since \(\eta<1/3\). In the remaining case \(R>A_0r\), for sufficiently
large r the fixed L correction obeys
\[
 \frac{3(r+R)}{R-L}\le C_0.
\]
Apply AS13 at \(t=R-L\) and use \(q(r-L)\le C_g/r\):
\[
 \frac{q(r-L)q(R-L)}{q(3(r+R))}
 \le\frac{C_g}{r}\frac{q(R-L)}{q(C_0(R-L))}
 \le C_{g,C_0,p}\frac{R^{1-1/p}}{r}.
 \tag{AS17}
\]
If \(R\le r^b\), AS16 makes this at most \(C r^{-\eta}\).
Together with AS8 this proves AS4.

The order of choices matters: p, \(C_0\), and \(A_0\) depend only
on b and eta, and are fixed before sending r to infinity.
No radius-dependent constant is treated as uniform.

## 5. Local laws and entire source-cluster records

For a finite vertex set W, let \(D(W)\) contain every edge incident
to W, and let E have both endpoints in W. The actual local data are
\[
 \mathcal L_{W,E}=(n_{D(W)},r_W,\omega_E).
 \tag{AS18}
\]
The notation \(r_W\) here denotes amplitudes; the scalar r in AS1 is
the source distance. Both sources are outside W for all sufficiently
large source distances.

For each \(\eta<1/3\) and fixed A, choose
\(\eta<\eta'<1/3\), and then choose the QSI exponent
\(\vartheta<1\) with \(\eta'\vartheta>\eta\).
AS3 and QSI21 give
\[
 \boxed{
 \|\operatorname{Law}^{xy}(\mathcal L_{W,E})
      -\operatorname{Law}^{0}(\mathcal L_{W,E})\|_{\rm TV}
 \le C_{g,W,E,A,\eta}r^{-\eta},
                  \qquad R\le Ar .}
 \tag{AS19}
\]
The identical exponent-selection argument using AS4 gives, for
\(1<b<3/2\) and \(\eta<1-2b/3\),
\[
 \|\operatorname{Law}^{xy}(\mathcal L_{W,E})
      -\operatorname{Law}^{0}(\mathcal L_{W,E})\|_{\rm TV}
 \le C_{g,W,E,b,\eta}r^{-\eta},
                  \qquad R\le r^b .
 \tag{AS20}
\]
The count window is fixed. These constants do not prove a polynomial
rate for a growing local window.

Let C be the entire sprinkled FK source cluster. QSI29 now gives,
for every fixed \(m<L\), in the comparable-radius case,
\[
 \nu^{xy}(C\cap B_m\ne\varnothing)
       \le\alpha_m(L)+C_{g,L,A,\eta}r^{-\eta},
 \qquad
 \alpha_m(L)=\nu_{\rm FK}^{\rm crit}
                  (B_m\leftrightarrow\partial B_L\text{ in }B_L).
 \tag{AS21}
\]
For the growing-disparity range use the exponent in AS20.
First fix L large using actual critical nonpercolation; then send r
to infinity. Hence the whole source cluster avoids every fixed
observation box uniformly in either endpoint range.

Let \(\mathcal G_C\) retain the complete source cluster, its
amplitudes, internal bonds, and internal current counts. For a fixed
local edge set F, QSI35 and AS3 give
\[
 \begin{split}
 &\|\operatorname{Law}^{xy}(n_F,\mathcal G_C)
          -\mathsf P^0|_F\otimes
                      \operatorname{Law}^{xy}(\mathcal G_C)\|_{\rm TV}\\
 &\quad\le
 \varepsilon_F(n)+\alpha_{n+1}(L)
                       +C_{g,L,A,\eta}r^{-\eta},
 \qquad L>n+1.
 \end{split}
 \tag{AS22}
\]
Choose n, then L, then r. This proves full-record decoupling
uniformly for \(R\le Ar\), and AS4 gives the same qualitative
conclusion for \(R\le r^b\), \(b<3/2\).
The local amplitude/FK version follows by the same incident-edge
enlargement and exact kernel.

The rates in AS19--AS20 do not turn AS21--AS22 into a numerical
power law for intrusion or record decoupling: the one-arm and
suppressed-complement moduli have only their previously proved
qualitative rates.

## 6. Exponentially weighted local comparison

This section records a useful stronger consequence of the joint
local-data comparison. Write
\[
 N_W=\sum_{e\in D(W)}n_e,\qquad
 A_W=\sum_{v\in W}r_v^2,\qquad
 \delta_W=\min\{1,\Delta_{D(W)}(x,y)\}.
 \tag{AS23}
\]
QEC's parity-conditioned radial pressure estimate and exponential
degree bound imply, for every fixed \(s,t>0\),
\[
 \sup_{x,y}E^{xy}e^{sN_W+tA_W}
       +E^0e^{sN_W+tA_W}<\infty.
 \tag{AS24}
\]
For several sites or edges use Hölder; combine the amplitude and
degree budgets by another fixed Hölder power. The sources stay
outside W when using the common local kernel, although the moment
bounds themselves allow arbitrary source positions.

Let \(\lambda_{xy}\) and \(\lambda_0\) be the laws of
\((n_{D(W)},r_W)\). For every \(s,t>0\) and \(0<\vartheta<1\),
\[
 \boxed{
 \int e^{sN_W+tA_W}\,|d\lambda_{xy}-d\lambda_0|
               \le C_{g,W,s,t,\vartheta}\delta_W^\vartheta.}
 \tag{AS25}
\]
Indeed use QSI21 with an exponent \(\vartheta_0>\vartheta\).
Hölder for the finite measure
\(|\lambda_{xy}-\lambda_0|\), followed by AS24, bounds the left side
by a constant times
\((2\|\lambda_{xy}-\lambda_0\|_{\rm TV})^{1-1/p}\).
Choose p large enough that
\(\vartheta_0(1-1/p)\ge\vartheta\).
This pays every fixed polynomial moment as well as the indicated
exponential weights. No spatial mixing under the weighted law is
assumed.

## 7. Complete finite local quadratic defects

Take a finite W and existing nearest-neighbor edges F with endpoints
in W. Define
\[
 B_{z,s}(\phi)=
 \sum_{\{a,b\}\in F}\beta_c(g)(z_{ab}-1)\phi_a\phi_b
                       +\sum_{v\in W}s_v\phi_v^2 .
 \tag{AS26}
\]
For real \(z_e\ge0\) and arbitrary real \(s_v\), this changes only
those pair couplings and onsite quadratic potentials. The resulting
law
\[
 d\mu^{z,s}
       =\frac{e^{B_{z,s}}}{\langle e^{B_{z,s}}\rangle}\,d\mu,
 \qquad G^{z,s}(x,y)=\mu^{z,s}(\phi_x\phi_y)
 \tag{AS27}
\]
is well defined. The original quartic coefficient is unchanged,
so every bounded finite parameter family has the required local
quadratic exponential integrability. This is a specified local
change of the original critical state; no new global critical
parameter is introduced.

The exact current/amplitude weight for AS26 is
\[
 V_{z,s}(n,r)=
          \prod_{e\in F}z_e^{n_e}
                 \exp\left(\sum_{v\in W}s_vr_v^2\right).
 \tag{AS28}
\]
For real nonnegative z, expansion of the finitely modified pair
couplings gives
\[
 \begin{split}
 \mathcal Z_{xy}(z,s)&:=E^{xy}V_{z,s}
       =\frac{\langle\phi_x\phi_y e^{B_{z,s}}\rangle}{G(x,y)},\\
 \mathcal Z_0(z,s)&:=E^0V_{z,s}
       =\langle e^{B_{z,s}}\rangle,\\
 \frac{G^{z,s}(x,y)}{G(x,y)}
       &=\frac{\mathcal Z_{xy}(z,s)}{\mathcal Z_0(z,s)}.
 \end{split}
 \tag{AS29}
\]
The endpoint amplitudes remain in the source current. The equality
does not identify the original signed insertion
\(\phi_x\phi_y/G(x,y)\) with a positive density on all physical
spin events.

For fixed complex compact parameter sets, \(|V_{z,s}|\) is bounded
by \(e^{C N_W+C A_W}\). AS24 makes the two functions in AS29 entire
in these finitely many parameters. The physical generating functions
have the same property by local quartic confinement and moment
bounds. Thus their identity extends from real nonnegative z to
complex z,s, and AS25 proves
\[
 \boxed{
 \sup_{(z,s)\in K}
       |\mathcal Z_{xy}(z,s)-\mathcal Z_0(z,s)|
                 \le C_{g,W,F,K,\vartheta}\delta_W^\vartheta}
 \tag{AS30}
\]
for every fixed complex compact K. Cauchy's formula on a slightly
larger compact set gives the same estimate for every fixed mixed
parameter derivative.

For a compact real family
\[
 0\le z_e\le M,\qquad |s_v|\le M,
\]
the denominator \(\mathcal Z_0\) has a positive uniform lower bound.
For example,
\[
 \mathcal Z_0(z,s)
 \ge E^0\!\left[
       \mathbf1_{\{n_F=0\}}e^{-M A_W}\right]>0.
\]
The event \(n_F=0\) has positive probability: it is the positive
partition-function ratio after deleting finitely many edges.
Therefore AS29--AS30 give the finite-defect theorem
\[
 \boxed{
 \sup_{\substack{0\le z\le M\\|s|\le M}}
 \left|\frac{G^{z,s}(x,y)}{G(x,y)}-1\right|
            \le C_{g,W,F,M,\vartheta}\delta_W^\vartheta.}
 \tag{AS31}
\]
This includes coupling increases, complete deletion of selected
edges, and either sign of the local quadratic site change. The
GKS/Wick comparison used to start QSI only decreased couplings;
the extension here is paid by the actual weighted local-law bound,
not by applying that monotonicity estimate outside its original
range.

In particular AS3 makes AS30--AS31 \(O(r^{-\eta})\) for every
\(\eta<1/3\) at comparable radii, and AS4 makes them
\(O(r^{-\eta})\) for every \(\eta<1-2b/3\) in its growing range.
The usual reserve in the exponents is chosen before the limit.

### 7.1 Local quadratic insertions

At \(z=1,s=0\), parameter differentiation of AS30 gives, for every
fixed polynomial P in the local variables
\[
 \{\phi_v^2:v\in W\}
       \ \cup\
 \{\phi_a\phi_b:\{a,b\}\in F\},
\]
\[
 \left|
 \frac{\langle\phi_x\phi_y P\rangle}{G(x,y)}
                         -\langle P\rangle
 \right|
       \le C_{g,W,F,P,\vartheta}\delta_W^\vartheta.
 \tag{AS32}
\]
It also compares the complete finite local quadratic generating
functions, including mixed onsite/bond insertions. The same statement
around any fixed real defect follows from the zero-free complex
neighborhood of its positive real normalizer.

This is not asserted for arbitrary bounded physical-spin events,
for all even local polynomials outside the displayed algebra, or
for an observation region growing with r. Such extensions require
their own uniform approximation or signed-insertion bounds.

## 8. Consequences and remaining limits

The combined QSI/AS result replaces an endpoint-normalization
obstacle by a proved comparison in three concrete regimes:

1. QSI's MMS cone or any of its uniformly bounded local endpoint-ratio
   sets, with the second source arbitrarily remote.
2. All source directions with fixed comparable radii.
3. All directions with \(R\le r^b\) for any fixed \(b<3/2\).

In all these regimes, a fixed local current/amplitude/FK record
converges to its critical sourceless law, the entire source cluster
avoids fixed boxes, and the local record decouples from the complete
revealed source cluster. Fixed finite local quadratic defects and
their source derivatives are also invisible to the distant
two-point correlation in the precise sense AS30--AS32.

A source that stays at the observation origin is outside every one
of these statements. Thus this note does not construct a local IIC
limit with one source fixed. It also does not compare all exterior
current data with the local record, prove the cyclic splitting
concentration, or identify the complete conditional-amplitude
cluster marks with a scalar.

The full magnetic scale limit, non-Gaussianity, conformal covariance,
and the strict rescaling contraction O1 remain open. The results
here concern the actual model and finite local perturbations, with
all endpoint and window quantifiers displayed.

## References

[QSI]: quartic-source-cluster-intrusion.md
[QCP]: quartic-current-projection.md
[QEC]: quartic-exploration-compression.md

* Aizenman and Duminil-Copin,
  [Marginal triviality, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  Proposition 5.1, Proposition 5.3, the Section 5 infrared estimate,
  and Corollary 5.8. Only the dimension-independent GS/MMS/spectral
  inputs are used.
* Gunaratnam, Panagiotis, Panis and Severo,
  [Random tangled currents, arXiv:2211.00319v2](https://arxiv.org/html/2211.00319v2),
  actual quartic current representation and critical-state inputs,
  at the scope already recorded in QCP.
* The companion QSI proof supplies the distributional conversion.
  The new steps here are the two-numerator spectral interpolation,
  the growing-disparity geometry, and the exponentially weighted
  extension to complete local quadratic defect families.

