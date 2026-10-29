# Complete local odd observables share the actual magnetic field

Date: 2026-10-29, America/Los_Angeles. Thirteenth exploration batch.
Starting main: 40a552f42f1e9cab3f39244c310d57bcc18f3796.
Status: author derivations using the stated inherited inputs, without
independent review, formal certification, or a literature-priority claim.
The root guide and the complete unit ENTRY were read.

## 1. Result and the new step beyond endpoint coefficients

Fix the actual critical free nearest-neighbor quartic model on
\(\mathbb Z^3\), with \(g>0\), \(\beta=\beta_c(g)\), and
\(\rho_g(dt)\propto e^{-g(t^2-1)^2}dt\). All constants below
may depend on this fixed model.

For a finite set W and \(t\ge0,\ 0<s<4\), write
\[
 \Psi(\phi_W)=\exp\!\left(t\sum_{u\in W}|\phi_u|^s\right),
 \qquad
 \|O\|_\Psi=\mathop{\rm ess\,sup}_{\phi_W}
                       \frac{|O(\phi_W)|}{\Psi(\phi_W)}.
 \tag{AO1}
\]
Let \(\mathcal U(W,\Psi)\) be the unit ball of real measurable
functions O with \(O(-\phi_W)=-O(\phi_W)\) and
\(\|O\|_\Psi\le1\). This includes discontinuous functions.
Null sets can be taken with respect to the ordinary local physical
law, whose Lebesgue density is strictly positive.

Choose a fixed nonnegative smooth compactly supported \(f_0\),
at least one on a cube, and use the actual physical variance
\[
 V_R=\mu\left(\sum_x f_0(x/R)\phi_x\right)^2,\qquad
 \Phi_R^O=V_R^{-1/2}\sum_x O(\tau_x\phi)\delta_{x/R},
 \qquad
 \Phi_R^\phi=V_R^{-1/2}\sum_x\phi_x\delta_{x/R}.
 \tag{AO2}
\]
Translations mean \(O(\tau_x\phi)=O((\phi_{x+u})_{u\in W})\).
The negative Hermite norms \(\mathscr H_{-m}\) are precisely
LD19; the spatial test norm is
\(\|f\|_{\mathcal H}=\|\langle z\rangle^4f(z)\|_{H^2}\).

The local endpoint functional \(\ell(O)\) is the actual fixed-g
functional already constructed in CI19--CI23. This note proves
\[
 \boxed{\quad
 \sup_{O\in\mathcal U(W,\Psi)}
 \|\Phi_R^O-\ell(O)\Phi_R^\phi\|
                    _{L^p(\mu;\mathscr H_{-6})}\longrightarrow0,
 \qquad 1\le p<\infty .
 \quad}
 \tag{AO3}
\]
The supremum is outside the expectation. It is uniform over the
entire indicated measurable envelope ball, not only a finite or
compact collection of observables. The comparison uses the original
common probability space and every real \(R\to\infty\).

CI had already paid the endpoint functional and the two-ended
correlation ratio. Its explicit whole-field argument treated the
own sign using a Gaussian moment comparison. The additional step
here is a position-uniform moment bound for arbitrary local odd
functions, including nonlinear unbounded functions with AO1's
envelope. A radial Walsh expansion and a Wick graph on the
observable blocks pay that bound. Overlaps and repeated labels
are included.

Further consequences below are the complete linear observable
quotient, uniformity under fixed local defects and finite physical
magnetic tilts, and a summable local-series completion. No real
Laplace envelope is inferred for all functions in AO1.
The concurrent quantitative endpoint theorem [QE] supplies the
explicit inverse-double-logarithmic field rates in Section 9.
The companion [OSC] supplies the additional Gaussian and complete
real-source estimates for bounded or coordinate-Lipschitz odd
observables, and a stronger bounded-quasilocal completion.
Those additional source estimates are not an input to the
general subquartic moment proof here.

### Inputs retained at their original scopes

- [CI], CI19--CI23 and CI31--CI32: finite count marks for local odd
  physical functions, the linear endpoint functional, local-IIC
  convergence, and finite two-endpoint product limits.
- [QMC], QMC5--QMC8: arbitrary fixed-total-mass source maps,
  position-uniform count/radial moments, and their actual kernels.
- [PR], PR5 and PR19--PR20: downward radial moment ratios and
  subquartic envelopes. The finite current shifts used by CI remain
  part of that exact source allocation.
- [LD], LD4--LD6 and LD19--LD24: actual variance bounds, physical
  Wick domination, the fixed Hermite spaces, and local-defect/full-field
  comparison for the physical field.
- [UD], UD10: fixed displacement ratios of G tend to one uniformly
  in the remote endpoint direction.
- The concurrent [QE], read in full after the qualitative argument
  here was written: QE9 gives the source-correct finite-window
  factorization, QE17 its quantitative endpoint product, and
  QE19--QE20 the uniform local-odd covariance rate used in Section 9.

These are adopted results; no independent re-audit of unchanged
proofs is undertaken. Other units are read-only.

## 2. A uniform mixed moment bound that retains overlaps

Write \(\phi_u=r_us_u\). Fix an even integer \(n\ge2\), positions
\(x_1,\ldots,x_n\), and observables \(O_i\in\mathcal U(W,\Psi)\).
Their radial Walsh expansions have only odd channels:
\[
 O_i(\tau_{x_i}\phi)
   =\sum_{\substack{B_i\subset W\\|B_i|\ {\rm odd}}}
              f_{i,B_i}(r_{x_i+W})\,s_{x_i+B_i},
 \qquad |f_{i,B_i}|\le\Psi(r_{x_i+W}).
 \tag{AO4}
\]
For one collection of channels define the integer source map
\[
 A=\sum_{i=1}^n\mathbf1_{x_i+B_i},\qquad
 |A|=\sum_i|B_i|\le n|W|.
 \tag{AO5}
\]
Its total mass is even. Coincident physical sites retain their
full multiplicities in A. Expansion of the physical interaction
gives the exact identity
\[
 \mu\left(\prod_i f_{i,B_i}(r_{x_i+W})s_{x_i+B_i}\right)
 =H_A E_{\nu^A}\left[
           \frac{\prod_i f_{i,B_i}(r_{x_i+W})}
                {\prod_v r_v^{A_v}}\right],
 \qquad H_A=\mu(\phi_A)>0 .
 \tag{AO6}
\]
This is the same positive-current radial identity as LD11, with
all local source labels retained.

Given the full current n, the radial exponent at v under
\(\nu^A\) is \(d_v(n)+A_v\). Lowering it by \(A_v\) leaves
the nonnegative exponent \(d_v(n)\). Log convexity gives
\[
 \prod_v\frac{M_{d_v(n)}}{M_{d_v(n)+A_v}}
        \le K_g^{|A|},\qquad K_g=\max(1,M_1^{-1}).
 \tag{AO7}
\]
The lowered product kernel is stochastically smaller than the
original kernel on increasing radial tests. The product of the
envelopes in AO4 is increasing and is bounded by
\(\exp(nt\sum_{v\in T}r_v^s)\), where
\(T=\bigcup_i(x_i+W)\) has at most \(n|W|\) vertices.
QMC5 and the Gaussian-integral argument of PR19 therefore bound
its expectation uniformly in all positions \(x_i\).
Only the cardinality of T and the total source mass enter this
step; T need not be a connected or bounded-diameter set.

Consequently
\[
 \boxed{\quad
 \left|\mu\prod_{i=1}^n O_i(\tau_{x_i}\phi)\right|
 \le C_{g,n,W,t,s}
       \sum_{\substack{B_i\subset W\\|B_i|\ {\rm odd},\ 1\le i\le n}}
                       H_{\sum_i\mathbf1_{x_i+B_i}} .
 \quad}
 \tag{AO8}
\]
For general \(\|O_i\|_\Psi\), multiply the right side by
\(\prod_i\|O_i\|_\Psi\). Overlapping blocks and equal positions
cause no loss: their multiplicities were present throughout AO5--AO7.
In particular no inverse sampled-radius estimate is being obtained
by an invalid Hölder separation.

## 3. Odd block graphs pay all fixed field moments

Let \(m=|W|\), \(L=\operatorname{diam}_\infty W\), and let
\(Q_R\) be a translated lattice cube of side comparable to R.
Write \(\chi_R=\sum_{|z|_\infty\le R}G(z)\).
Cube overlap and the actual sliding susceptibility bound give
\[
             cR^3\chi_R\le V_R\le CR^3\chi_R,
 \qquad
 \chi_{c_1R+c_2L}\le C_{c_1,c_2,L}\chi_R,\qquad R\ge1.
 \tag{AO9}
\]
The constants in the second relation can grow with L. These
comparisons also follow from the reference-cube comparisons
in LD6 and the fixed-ratio susceptibility bound used in QC11.
They are used only at this fixed W. In addition
\(\chi_R\le C_gR^3\), since \(G(z)\le\mu(\phi_0^2)\).

Apply the multiplicity-correct physical Wick bound to each
moment in AO8. Each Wick pairing makes a multigraph on block
indices \(1,\ldots,n\). A pair of labels in the same block is
a loop; a pair from blocks i,j contributes
\(G(x_i+u-x_j-v)\), \(u,v\in W\).
The external degree at i is odd, because \(|B_i|\) is odd and
each loop consumes two labels. Therefore every connected component
has an even number \(k\ge2\) of block vertices. Isolated vertices
are impossible.

For each component choose a spanning tree. Bound its loops
and all other edges by \(G(0)<\infty\). Summing the root
position in \(Q_R\) costs \(CR^3\); successively summing
each leaf costs at most \(\chi_{CR+L}\).
Thus the component's position sum is bounded by
\[
 C_{g,n,W}R^3\chi_R^{\,k-1}
   =C_{g,n,W}(R^3\chi_R)^{k/2}
                       (\chi_R/R^3)^{k/2-1}
   \le C_{g,n,W}V_R^{k/2}.
 \tag{AO10}
\]
The shift in an edge is \(u-v\), whose size is at most L.
This is why the cube-moment constant can be independent of
a common translation of W. The argument does not require
distinct \(x_i\), disjoint blocks, or a geometric separation
between components of the pairing graph.

There are only finitely many Walsh channels and pairings for
fixed n,W. For arbitrary real coefficients \(|a_x|\le1\)
in \(Q_R\), expansion of the even moment, AO8 and AO10 give
\[
 \boxed{\quad
 \left\|V_R^{-1/2}\sum_{x\in Q_R}
                   a_xO(\tau_x\phi)\right\|_{L^n(\mu)}
       \le C_{g,n,W,\Psi}\|O\|_\Psi .
 \quad}
 \tag{AO11}
\]
All sums here can first be finite-volume sums with their actual
moments. The inherited infinite-volume moment convergence gives
the same estimates in the critical free state.

For a Schwartz profile divide the lattice into cubes of side R.
Weighted Sobolev evaluation gives
\(|f(z)|\le C\langle z\rangle^{-4}\|f\|_{\mathcal H}\).
Minkowski and summability of these cube weights then imply,
for every fixed \(p\ge1\),
\[
 \boxed{\quad
 \sup_{R\ge1}\|\Phi_R^O(f)\|_{L^p(\mu)}
       \le C_{g,p,W,\Psi}\|O\|_\Psi\|f\|_{\mathcal H}.
 \quad}
 \tag{AO12}
\]
For non-even p use any even n greater than p. Infinite source
sums converge in \(L^p\) by the same absolute cube estimate.

As in LD19, \(\|h_\alpha\|_{\mathcal H}\le
C(1+|\alpha|)^3\). Minkowski applied to the squared Hermite
norm and the \(O(j^2)\) indices of order j gives
\[
 \boxed{\quad
 \sup_{R\ge1}\|\Phi_R^O\|_{L^p(\mu;\mathscr H_{-6})}
          \le C_{g,p,W,\Psi}\|O\|_\Psi .
 \quad}
 \tag{AO13}
\]
The constants in AO12--AO13 are for each fixed p. This argument
does not claim a Gaussian \(\sqrt p\) dependence as \(p\to\infty\).

## 4. Uniform endpoint comparison on the entire envelope ball

Choose all the finite paths in CI19 once for the fixed W.
The resulting map \(O\mapsto\tau_O(n)\) is linear.
There is a nonnegative local current function \(H_{W,\Psi}(n)\)
such that
\[
 |\tau_O(n)|\le\|O\|_\Psi H_{W,\Psi}(n),\qquad
 \sup_yE_{\mathsf P^{0y}}H_{W,\Psi}^{\,q}
       +E_{\mathsf P^{0\infty}}H_{W,\Psi}^{\,q}<\infty
                 \quad(q<\infty).
 \tag{AO14}
\]
One may take the sum of the absolute positive count multipliers
times their deleted radial kernels applied to \(\Psi\).
PR19--PR20 and QMC6 are exactly the moment argument. If W
does not contain 0, first include a fixed anchor or translate
the insertion; UD10 removes the fixed displacement in the
normalizing covariance.

It follows at once that
\[
 \ell(O)=E_{\mathsf P^{0\infty}}\tau_O,\qquad
 |\ell(O)|\le C_{g,W,\Psi}\|O\|_\Psi,\qquad
 \ell(\phi_0)=1.
 \tag{AO15}
\]
For two separated windows CI22 identifies the normalized
physical expectation with \(E_{\mathsf P^{0y}}\tau_O\tau_{P,y}\).
The moment budget AO14 is uniform over O,P in their envelope
balls. Hölder's variation inequality and CI13 therefore give
\[
 \sup_{O,P\in\mathcal U(W,\Psi)}
 \left|\frac{\mu(O_0P_y)}{G(y)}-\ell(O)\ell(P)\right|
                         \longrightarrow0,
                  \qquad |y|_\infty\to\infty .
 \tag{AO16}
\]
For example, if \(\delta_W(y)\) is CI13's TV distance on the
two enlarged count windows, the left side is at most
\(C_q\delta_W(y)^{1-1/q}\) for any fixed \(q>1\).
The same statement with either observable equal to \(\phi_0\)
uses its exact count mark 1. Both convergence and constants
are uniform over all endpoint directions.

Define the residual \(Z^O_x=O(\tau_x\phi)-\ell(O)\phi_x\).
AO16 and the analogous one-endpoint limits imply a function
\(\varepsilon(L)\downarrow0\) such that
\[
 \begin{split}
 |\mu(Z^O_0Z^O_y)|&\le C\|O\|_\Psi^2G(y)
                                  &&\text{for every }y,\\
 |\mu(Z^O_0Z^O_y)|&\le\varepsilon(L)\|O\|_\Psi^2G(y)
                                  &&|y|_\infty>L .
 \end{split}
 \tag{AO17}
\]
For the finitely many overlapping displacements, use local
moment bounds and positivity of each \(G(y)\), increasing C.
The ordinary mean is zero by oddness.

Split the variance of \(V_R^{-1/2}\sum_xf(x/R)Z_x^O\)
at displacement L. For the near part use
\(\sum_x|f(x/R)f((x+z)/R)|
 \le\sum_x|f(x/R)|^2\le CR^3\|f\|_{\mathcal H}^2\).
For the far part use the physical absolute-coefficient bound
LD6. Since \(\chi_L\le CL^2\) and \(V_R\ge cR^{13/3}\),
\[
 \boxed{\quad
 \sup_{O\in\mathcal U(W,\Psi)}
 \|\Phi_R^O(f)-\ell(O)\Phi_R^\phi(f)\|_2^2
 \le C\|f\|_{\mathcal H}^2
             [L^2R^{-4/3}+\varepsilon(L)] .
 \quad}
 \tag{AO18}
\]
Take R to infinity and then L. The same summable Hermite
series as in AO13 proves L2 convergence of the
\(\mathscr H_{-6}\) norm, uniformly over this entire ball.
AO13 bounds every larger fixed moment of that norm.
Interpolation proves AO3 for every p.

In particular arbitrary deterministic choices
\(O_R\in\mathcal U(W,\Psi)\) are allowed:
\[
 \Phi_R^{O_R}-\ell(O_R)\Phi_R^\phi\longrightarrow0
                       \quad\hbox{in }L^p(\mathscr H_{-6}).
 \tag{AO19}
\]
If \(\ell(O_R)\to c\), the right scalar can be replaced by c.
No convergence of \(O_R\) itself is needed. W and the envelope
remain fixed in this assertion.

## 5. The actual linear quotient and its nonlinear boundary

For fixed local odd observables, the kernel of \(\ell\) is the
subspace whose fields vanish at this magnetic normalization.
Indeed AO3 proves sufficiency. For necessity evaluate at \(f_0\),
where \(\|\Phi_R^\phi(f_0)\|_2=1\); a nonzero \(\ell(O)\)
cannot have a vanishing L2 field. Thus
\[
 \boxed{\quad
 \Phi_R^O\to0\ \hbox{in }L^2(\mathscr H_{-6})
       \quad\Longleftrightarrow\quad \ell(O)=0 .
 \quad}
 \tag{AO20}
\]
The kernel is closed on every AO1 envelope space by AO15.
The resulting local odd quotient is one dimensional, with
coordinate \(\ell(O)\) and representative \(\phi_0\).
This is a comparison of observables of one fixed critical law.
It is not a construction of a new critical law under rescaling.

For finitely many fixed observables and Schwartz sources, AO3,
AO12 and Hölder give convergence of every mixed moment after
replacing each \(\Phi_R^{O_j}\) by
\(\ell(O_j)\Phi_R^\phi\). The same coupling gives convergence
of finite characteristic functions and Wasserstein comparison
of the complete vector of fields, in every finite order.
No existence or uniqueness of a scaling limit is required.

For the reference source,
\[
 \frac{\mu(\sum_xf_0(x/R)O_x)^2}{V_R}\longrightarrow\ell(O)^2 .
 \tag{AO21}
\]
If \(\ell(O)\ne0\), its own variance normalization is therefore
asymptotically the physical one multiplied by \(|\ell(O)|\).
If \(\ell(O)=0\), a different normalization or a different
infrared sector is not identified by this theorem.

### 5.1 Exact score contacts give a concrete non-module example

The inherited local physical score is
\[
 S_0=4g(\phi_0^3-\phi_0)-\beta\sum_{u\sim0}\phi_u .
 \tag{AO22}
\]
Local integration by parts, as used already in [CS] and [HO], gives
\(\mu(S_0F)=\mu(\partial_0F)\) for the stated polynomial or
subquartic admissible tests. Against a remote \(\phi_y\),
\[
        \ell(S_0)=0,\qquad
        \ell(\phi_0^2S_0)=2.
 \tag{AO23}
\]
The second identity follows from
\(\mu(\phi_0^2S_0\phi_y)=2\mu(\phi_0\phi_y)\) for \(y\ne0\).
All these observables belong to some fixed AO1 envelope.
Thus the null subspace is not stable under multiplication by
even local observables.

More generally, for a smooth even local F with the required
growth bounds on F and its derivative,
\[
             \ell(S_xF)=\ell(\partial_xF).
 \tag{AO24}
\]
AO3 now makes \(S_xF-\partial_xF\) a null **whole field**
at every fixed finite moment order. The integration-by-parts
identity is inherited; the new consequence is its place in
the completed actual fixed-g odd projection. In particular
one cannot quotient out an odd contact and then multiply it
inside a nonlinear action without retaining its derivative
counterterm.

## 6. Fixed local defects and physical magnetic experiments

Let \(B(\phi_U)\) range over the fixed local defect family of
PR21, with
\(|B|\le M+t_0\sum_{u\in U}|\phi_u|^{s_0}\), \(s_0<4\).
Let \(T_R=(\Phi_R^\phi(f_1),\ldots,\Phi_R^\phi(f_k))\), and
let real h range over a fixed compact set. Retain the actual
simultaneous tilted state
\[
 \frac{d\mu_R^{B,h}}{d\mu}
     =\frac{\exp(B+h\cdot T_R)}{\mu\exp(B+h\cdot T_R)}.
 \tag{AO25}
\]
PR19 and the physical Gaussian envelope LD6 give, for every
fixed \(1\le q<\infty\),
\[
 \sup_{R,B,h}
   \left\|\frac{d\mu_R^{B,h}}{d\mu}\right\|_{L^q(\mu)}
                           <\infty .
 \tag{AO26}
\]
The numerator is bounded by Hölder. For the denominator Jensen
gives
\(\mu e^{B+h\cdot T_R}\ge e^{\mu B}\ge c>0\),
since the physical source is centered and \(\mu B\) has a
uniform lower bound. No attractiveness of the tilted law is used.

Applying Hölder to AO3 at a larger fixed moment order proves
\[
 \boxed{\quad
 \sup_{B,h}\sup_{O\in\mathcal U(W,\Psi)}
 \|\Phi_R^O-\ell(O)\Phi_R^\phi\|
                   _{L^p(\mu_R^{B,h};\mathscr H_{-6})}\to0 .
 \quad}
 \tag{AO27}
\]
Thus these true locally modified and physically magnetized
experiments retain the same microscopic coefficient \(\ell(O)\).
This statement evaluates the odd-observable field under a
physical magnetic source. It does not assume that a source
coupled directly to O has a finite normalizer.

Combining AO27 with LD24 and the triangle inequality for
Wasserstein distance gives
\[
 \boxed{\quad
 \sup_{B,h}\sup_{O\in\mathcal U(W,\Psi)}
 W_p^{\mathscr H_{-7}}\!
  \left(\mathcal L_{\mu_R^{B,h}}(\Phi_R^O),
        \mathcal L_{\mu_R^{0,h}}(\Phi_R^O)\right)\to0 .
 \quad}
 \tag{AO28}
\]
To see the middle comparison explicitly, replace each field
by \(\ell(O)\Phi_R^\phi\); AO15 bounds the multiplier
uniformly, and LD24 compares those physical laws. The same
argument applies to any fixed finite vector of such observables.
The full local-defect potential and both normalizers remain present.

## 7. A summable completion for unbounded nonlocal observables

For each local envelope class choose finite constants
\(A_p(W,\Psi)\ge1\), nondecreasing in p, that dominate its
one-site \(L^p\) norm, its coefficient bound AO15, and the
operator bound AO13. These constants are supplied by the
finite radial/Wick estimates above. We make no unsupported
claim about their growth when W grows.

Suppose
\[
 O=\sum_{j\ge1}O_j,\qquad
 O_j\text{ local and odd},\qquad
 \sum_{j\ge1}A_p(W_j,\Psi_j)\|O_j\|_{\Psi_j}<\infty
                         \quad\text{for every fixed }p<\infty .
 \tag{AO29}
\]
The series defines a physical observable in every fixed
\(L^p(\mu)\); by its \(L^1\) absolute sum it also has a
pointwise version almost surely. Set
\[
 \ell(O)=\sum_{j\ge1}\ell(O_j),\qquad
 \Phi_R^O=\sum_{j\ge1}\Phi_R^{O_j}.
 \tag{AO30}
\]
The second sum converges in
\(L^p(\mu;\mathscr H_{-6})\), uniformly in R, by AO13.
It agrees on Schwartz tests with the field of the translated
physical series, by absolute \(L^p\) convergence and the cube
tail estimates. The coefficient is independent of the chosen
admissible decomposition: apply the next limit to the difference
of two decompositions and evaluate at \(f_0\). For a nonlocal
series this defines its continuous **field coefficient**.
A direct point-correlation ratio is not asserted to converge
without a stronger spatial tail condition; Section 7.2 shows
why that qualification is necessary.

For a finite partial sum, AO3 applies after enlarging the
window and envelope. The tails of both the field and its
scalar representative are bounded by the tail in AO29.
Consequently
\[
 \boxed{\quad
       \Phi_R^O-\ell(O)\Phi_R^\phi\longrightarrow0
                \quad\text{in }L^p(\mu;\mathscr H_{-6})
                \text{ for every fixed }p<\infty .
 \quad}
 \tag{AO31}
\]
The comparison is uniform for families whose finite terms
belong to fixed envelope balls and whose AO29 tails vanish
uniformly. Equivalently, it extends uniformly on compact
sets in the resulting weighted local-series topology.
The same completion can be used in AO27 with the corresponding
higher-order tail budget required by Hölder.

### 7.1 An explicit infinite-support example

Let F be one fixed local odd observable with a subquartic
envelope, and let \(a_z\) be any absolutely summable real
sequence on \(\mathbb Z^3\). Put
\[
             O(\phi)=\sum_z a_zF(\tau_z\phi).
 \tag{AO32}
\]
Stationarity makes all one-site and field norm bounds for
\(F\circ\tau_z\) identical. Its endpoint coefficient is
\(\ell(F\circ\tau_z)=\ell(F)\), by translation and UD10's
fixed displacement ratio. The coefficient bound can also
be chosen independent of z: AO3 at \(f_0\) and AO11 bound
\(|\ell(F\circ\tau_z)|\) by that common field moment bound.
Hence AO29 holds with the single condition \(\sum_z|a_z|<\infty\),
and
\[
 \boxed{\quad
 \Phi_R^O-\left(\sum_z a_z\right)\ell(F)\Phi_R^\phi
                   \longrightarrow0
                    \quad\text{in every fixed }
                         L^p(\mathscr H_{-6}) .
 \quad}
 \tag{AO33}
\]
No spatial moment of \(a_z\) is required: first truncate the
fixed absolutely summable sequence, then use its uniform
field-norm tail. If F is bounded, this is also a uniformly
convergent quasilocal observable. If F is unbounded, AO32
has the \(L^p\) and almost-sure meanings just specified.

This example does not permit an arbitrary moving translate
\(F\circ\tau_{z_R}\) with \(|z_R|\) of order R to be
substituted into AO19. The latter's fixed-window assumption
would fail; the continuum source itself can be translated.
The weighted-series tail condition is an actual uniformity
condition, not permission to take arbitrary growing supports.

### 7.2 A bounded quasilocal field can have no pointwise endpoint ratio

Choose distinct sites \(y_j\to\infty\) so that
\(G(y_j)\le2^{-2j}\), possible by the infrared upper bound.
Put \(a_j=\sqrt{G(y_j)}\), and consider
\[
             O(\phi)=\sum_{j\ge1}a_js_{y_j},
             \qquad \sum_j a_j<\infty .
 \tag{AO34}
\]
This is a bounded odd observable, uniformly approximated by its
local partial sums. Its full-site oscillations are summable.
AO33 gives its field coefficient
\(\ell_{\rm field}(O)=\ell_s\sum_j a_j<\infty\).

All mixed correlations \(\mu(s_z\phi_y)\) are nonnegative by
the positive odd-probe current representation in OS. Absolute
summability permits summing their physical expectations. Thus
\[
 \boxed{\quad
 \frac{\mu(O\phi_{y_j})}{G(y_j)}
 \ge\frac{a_j\,\mu|\phi_0|}{G(y_j)}
 =\frac{\mu|\phi_0|}{\sqrt{G(y_j)}}\longrightarrow\infty .
 \quad}
 \tag{AO35}
\]
The complete field coefficient and all AO33 field comparisons
still exist. This is not a failure of the local CI theorem:
the distant test site encounters an increasingly remote term
of the fixed nonlocal observable. It is a concrete obstruction
to extending CI's pointwise ratio merely by an unweighted
summable localization norm. The companion OSC33--OSC36 supplies
a sufficient stronger condition: a finite tenth spatial moment
of the full coordinate oscillations recovers the one- and
two-ended point-correlation ratios. Its proof uses a global
polynomial shift bound for G. The field-series theorem here
does not assume that extra condition.

## 8. Fixed moments do not imply complete real source experiments

Take the one-site odd observable
\[
                  O(\phi_0)=\operatorname{sign}(\phi_0)
                                      e^{t|\phi_0|^s},
                  \qquad t>0,\quad 0<s<4 .
 \tag{AO36}
\]
It has all fixed moments and satisfies AO1. Conditional on
its neighbors, its physical density has quartic decay.
For every real \(h\ne0\), one of its two tails contains
an integral with exponent
\[
             |h|e^{tr^s}-gr^4+O(r^2+r),
\]
which tends to positive infinity. Thus
\[
                         \mu e^{hO}=\infty,\qquad h\ne0.
 \tag{AO37}
\]
AO3 and AO31 remain valid for this observable. They cannot
be upgraded to an unrestricted real Laplace-source theorem
by summing their fixed-order moment bounds. Finite
characteristic functions, all fixed mixed moments, and
the physical-source tilts AO25 are paid.

The companion OSC8 proves stronger Gaussian and entire-source
bounds for its bounded/coordinate-Lipschitz influence class,
by controlling changes under individual FK-cluster color flips.
OSC24 then pays complete tilted-configuration TV and symmetric
relative entropy after replacing the odd source by its calibrated
physical linear source. These are additional estimates, not
properties of the whole subquartic-exponential class here.

For bounded uniformly quasilocal functions, OSC29 completes
the field and source statements in the summable full-coordinate
oscillation norm. OSC32 is uniform on every weighted oscillation
ball with weight exponent greater than three, even for arbitrary
deterministic site- and scale-dependent observable arrays.
OSC35--OSC36 adds the stronger weighted endpoint interpretation.
These results substantially improve the bounded-quasilocal
domain beyond the local-series criterion AO29. The new
sections were read for this integration; AO's arbitrary
unbounded subquartic domain retains its separate fixed-moment
scope and its explicit counterexamples.

## 9. Quantitative field rates from the paid endpoint product

The complete concurrent [QE] proof was read for this addition.
Its finite-window PGF subtraction retains the original source
normalizer, and its endpoint proof keeps the common finite
splitting mixture rather than replacing its nearest components
separately. Thus its QE19--QE20 gives, for every \(0<a<1/2\),
uniformly over the fixed envelope ball,
\[
 \varepsilon(L)
 \le C_{g,W,\Psi,a}
       [\log\log(e^e+L)]^{-a}.
 \tag{AO38}
\]
This is a newly paid quantitative input, not an assumption about
the rate of CI's formerly qualitative complete-exterior modulus.

In AO18 take \(L=\lfloor R^{1/4}\rfloor\). The near contribution
is \(O(R^{-5/6})\), while the far contribution obeys AO38.
The Hermite summation therefore gives L2 field error
\(C_b(\log\log R)^{-b}\) for every \(0<b<1/4\).
Interpolating with an arbitrarily high fixed moment in AO13
proves
\[
 \boxed{\quad
 \sup_{O\in\mathcal U(W,\Psi)}
 \|\Phi_R^O-\ell(O)\Phi_R^\phi\|
                      _{L^p(\mu;\mathscr H_{-6})}
 \le C_{g,W,\Psi,p,b}(\log\log R)^{-b},
 \qquad 0<b<\frac1{2\max\{p,2\}} .
 \quad}
 \tag{AO39}
\]
For \(p\le2\), use L2 monotonicity. For \(p>2\), interpolation
between L2 and Lq has exponent
\(\theta=(1/p-1/q)/(1/2-1/q)\), tending to \(2/p\) as
\(q\to\infty\). Choosing q sufficiently large and reserving
the strict L2 exponent proves exactly the displayed range.
All logarithms are taken at sufficiently large real R.

The uniform likelihood moments AO26 permit the same strict
range in the genuinely tilted experiments:
\[
 \boxed{\quad
 \sup_{B,h}\sup_{O\in\mathcal U(W,\Psi)}
 \|\Phi_R^O-\ell(O)\Phi_R^\phi\|
                  _{L^p(\mu_R^{B,h};\mathscr H_{-6})}
 \le C_{p,b}(\log\log R)^{-b},
 \qquad 0<b<\frac1{2\max\{p,2\}} .
 \quad}
 \tag{AO40}
\]
Indeed Hölder uses AO39 at \(pq'\), where \(q'=q/(q-1)\);
take q large enough that the desired strict b is still below
the resulting threshold. The constants retain all fixed local
defect and physical-source envelope parameters.

Every fixed mixed-moment comparison can retain every
\(b<1/4\), independently of its fixed degree. Expand the
difference of two products; bound its one residual factor
in L2 by AO39 or AO40 and its remaining product in L2
by the corresponding higher moment bounds. Hence, for fixed n
and Schwartz \(f_i\),
\[
 \sup_{B,h,\ O_i\in\mathcal U(W,\Psi)}
 \left|
 E_{\mu_R^{B,h}}\prod_{i=1}^n\Phi_R^{O_i}(f_i)
 -E_{\mu_R^{B,h}}\prod_{i=1}^n
                       [\ell(O_i)\Phi_R^\phi(f_i)]
 \right|
 \le C_{n,\mathbf f,b}(\log\log R)^{-b},
 \qquad 0<b<1/4 .
 \tag{AO41}
\]
Finite characteristic functions have the same family of
rates by their Lipschitz bound. AO40 concerns replacement
within one actual tilted law. AO28 additionally compares
two distinct tilted priors through LD24, whose whole-field
Wasserstein rate is still qualitative. No quantitative rate
is assigned to AO31's general summable completion without
additional control of its approximation budgets.

## 10. Scope and continuation

The new substantive input is the odd-block Wick graph estimate
AO8--AO13, with repeated labels and arbitrary overlaps retained.
It turns the inherited exact endpoint coefficients into uniform
whole-field projection for every fixed local measurable odd
observable with a subquartic envelope. The uniform envelope-ball,
physical-tilt, and summable-series conclusions then follow from
the same controlled operator bounds.

The target is the actual quartic physical field at fixed g and
its own actual variance. No change of critical prior, uniformity
in g, same-model scale-Cauchy convergence, fixed pure-power
normalization, magnetic non-Gaussianity, or conformal covariance
is obtained here. The linear observable quotient is not a
multiplicative quotient; AO23 identifies the precise failure.

[CI]: quartic-current-limit-identification.md
[QMC]: quartic-multisource-comparison.md
[PR]: pinned-current-physical-response.md
[LD]: local-defect-field-decoupling.md
[UD]: unrestricted-source-decoupling.md
[QC]: quartic-splitting-concentration.md
[CS]: continuous-score-source-flow.md
[HO]: heatbath-observable-quotient.md
[QE]: quartic-endpoint-mixing.md
[OSC]: odd-source-contraction.md
