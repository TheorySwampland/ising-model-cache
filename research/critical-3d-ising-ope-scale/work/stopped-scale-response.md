# A stopped scale comparison for the original Ising response

Status: exact identities in the original nearest-neighbor zero-field Ising law. The new lemma compares a near-cell response with a shell response at separations between r and 2r, while keeping the same far magnetic square. It isolates one signed nonlinear response; the averaged repeated-site contribution is O(1/r). It does not prove a fixed-ratio Binder floor. The only walk introduced below is a deterministic representation of an exact lattice equation; it does not replace an Ising current law or change the underlying spin measure.

## 1. The same far source and the same normalization

Fix a finite nonnegative far source \(M=\sum_a w_a\sigma_a\), not identically zero, and a zero-field infinite-volume free Ising state at \(0<\beta\le\beta_c\). Put
\[
 F_x=\mu(\sigma_xM)>0,\qquad
 Q(X,Y)=-\kappa_4(X,Y,M,M),\qquad
 K_{xy}=\frac{Q(\sigma_x,\sigma_y)}{2F_xF_y}.
 \tag{N1}
\]
The far source is unchanged throughout this note. In particular
\[
 Q(X,Y)=2\mu(XM)\mu(YM)-\operatorname{Cov}(XY,M^2)
 \tag{N2}
\]
for odd \(X,Y\). For linear spin sources the [Ding–Song–Sun inequality](https://arxiv.org/abs/2107.09243), as used in the pinned [same-source construction](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/ope-even-flow.md#8-a-signed-sibling-comparison-and-where-its-scale-energy-escapes), makes \(Q/2\) positive semidefinite. Lebowitz and GKS give \(0\le K_{xy}\le1\), and \(\sigma_x^2=1\) gives \(K_{xx}=1\). Write \(K_{xy}=\langle v_x,v_y\rangle\), where \(\|v_x\|=1\). No DSS assertion for general nonlinear odd variables will be used.

All statements can first be proved in finite free volumes containing the finite sources and then passed to the free thermodynamic limit. The conditional-spin formula below is a local DLR identity, so it survives that limit directly.

For the fixed-ratio criterion, one concrete geometry is
\[
A_R=\bigl([-3R,-2R-1]\times[0,R-1]^2\bigr)\cap\mathbb Z^3,
\]
with a fixed nonzero \(m\ge0\) in \(C_c^\infty((2,3)\times(0,1)^2)\) and
\[
M_R=\frac{\sum_a m(a/R)\sigma_a}{\sum_a m(a/R)}.
\]
Take \(R\) dyadic and \(\rho\le1/8\) a fixed positive dyadic fraction. Partition \(A_R\) into side-\(r=\rho R\) cells. Their threefold buffers and exit neighbors remain separated from the far source by a fixed multiple of \(R\). A single nonnegative \(g\in C_c^\infty((-4,4)\times(-1,2)^2)\), with positive plateau covering these supports, is an admissible outer envelope. All relevant displacement lengths fit the inherited SQ record margins (enlarge a fixed record-to-radius factor if needed). No geometry is chosen after observing spin configurations.

## 2. Exact local equation, including its contact term

At a site outside \(\operatorname{supp}M\), define
\[
 T_x=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right),\quad
 A_x=1-T_x^2,\quad
 H_x=\sum_{z\sim x}F_z,\quad
 \theta_x=F_x/H_x,
\]
\[
 B_x=T_x-\theta_x\sum_{z\sim x}\sigma_z,
 \qquad P(x,z)=\frac{F_z}{H_x}{\bf1}_{\{z\sim x\}}.
 \tag{N3}
\]
Here all six physical neighbors occur, including neighbors outside a later killed domain. The local observable \(B_x\) depends on the actual far source through the scalar \(\theta_x\). It is odd, bounded, and satisfies
\[
 \mu(B_xM)=0.
 \tag{N4}
\]
Indeed \(E[\sigma_x\mid\sigma_{\{x\}^c}]=T_x\) and the source omits \(x\), so \(\mu(T_xM)=F_x\).

**Conditional-spin lemma.** For \(x\notin\operatorname{supp}M\),
\[
 \boxed{
 K_{xy}-\sum_zP(x,z)K_{zy}
 =-\frac{\operatorname{Cov}(B_x\sigma_y,M^2)}{2F_xF_y}
 -{\bf1}_{\{x=y\}}\frac{\operatorname{Cov}(A_x,M^2)}{2F_x^2}.}
 \tag{N5}
\]

For \(y\ne x\), conditioning at \(x\) gives
\(\mu(\sigma_x\sigma_yM^2)=\mu(T_x\sigma_yM^2)\) and
\(\mu(\sigma_x\sigma_y)=\mu(T_x\sigma_y)\). Hence
\(Q(\sigma_x,\sigma_y)=Q(T_x,\sigma_y)\). Insert the decomposition of \(T_x\) in (N3), use (N4) and (N2), and divide by \(2F_xF_y\). The coefficient of \(K_{zy}\) is exactly \(\theta_xF_z/F_x=F_z/H_x\), proving (N5) off the diagonal.

On the diagonal one cannot replace both copies of \(\sigma_x\) by \(T_x\). Instead
\[
 Q(\sigma_x,\sigma_x)=2F_x^2,\qquad
 Q(T_x,\sigma_x)=2F_x^2-\operatorname{Cov}(T_x^2,M^2).
\]
Their difference is \(-\operatorname{Cov}(A_x,M^2)\), which is precisely the second term of (N5). This checks the repeated-site contact without assigning an unproved sign to \(\operatorname{Cov}(A_x,M^2)\).

The matrix \(P\) is stochastic. Its reversible measure and edge conductance are
\[
 m_x=F_xH_x,\qquad m_xP(x,z)=F_xF_z=c_{xz}=c_{zx}.
 \tag{N6}
\]
These identities use no criticality. On a critical SQ observation window where \(F_x\asymp h_R\), the actual conductances satisfy \(c_{xz}\asymp h_R^2\). This is the useful critical input: it holds on arbitrarily large chosen windows with constants independent of their radius. The existence of \(P\) itself is not a critical assertion.

### The residual consists of compensated local triples and quintuples

Let \(\mathcal N_x\) be the six nearest neighbors, \(\sigma_A=\prod_{z\in A}\sigma_z\), and \(F_A=\mu(\sigma_AM)\) for odd \(A\subset\mathcal N_x\). Define the actual local composite with zero response to the far source by
\[
 Z_{A,x}=\sigma_A-\frac{F_A}{H_x}\sum_{z\sim x}\sigma_z,
 \qquad \mu(Z_{A,x}M)=0.
 \tag{N6a}
\]
The Walsh expansion of the six-spin conditional mean gives the exact formula
\[
 \boxed{B_x=a_3(\beta)\sum_{\substack{A\subset\mathcal N_x\\|A|=3}}Z_{A,x}
                  +a_5(\beta)\sum_{\substack{A\subset\mathcal N_x\\|A|=5}}Z_{A,x},}
 \tag{N6b}
\]
where
\[
 a_1=\frac{\tanh(6\beta)+4\tanh(4\beta)+5\tanh(2\beta)}{32},
\]
\[
 a_3=\frac{\tanh(6\beta)-3\tanh(2\beta)}{32},\qquad
 a_5=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}.
 \tag{N6c}
\]
For verification, spin-flip symmetry eliminates even Walsh orders and permutation symmetry makes the coefficient depend only on the cardinality. Averaging \(2^{-6}\tanh(\beta\sum_{j=1}^6s_j)\prod_{j=1}^ks_j\) over the \(64\) configurations, grouped by their number of positive spins, gives (N6c) for \(k=1,3,5\). Thus \(T_x=a_1\sum\sigma_z+a_3\sum_{|A|=3}\sigma_A+a_5\sum_{|A|=5}\sigma_A\). Taking its response to \(M\) and dividing by \(H_x\) expresses \(\theta_x\) as the same coefficient combination with \(F_A/H_x\). Subtracting \(\theta_x\sum\sigma_z\) cancels the entire linear Walsh part and proves (N6b).

There are \(20\) triples and \(6\) quintuples. With \(t=\tanh(2\beta)\),
\[
 a_3=-\frac{t^3}{4(1+3t^2)}<0,\qquad
 a_5=\frac{t^5}{2(1+t^2)(1+3t^2)}>0.
 \tag{N6d}
\]
These signs follow by substituting the double- and triple-angle identities for \(\tanh\). They do not give the sign of \(J_{xy}\): each \(Z_{A,x}\) has a compensating linear term, so GKS for positive spin monomials does not apply to the needed covariance as a whole.

## 3. Stop at the repeated site instead of estimating its contact covariance

Let \(\Omega\) be a finite near domain disjoint from the far source, and let \(y\in\Omega\). Let \(X_n\) have the transition matrix (N3), and set
\[
 \tau=\inf\{n\ge0:X_n=y\text{ or }X_n\notin\Omega\},\qquad
 J_{zy}=-\frac{\operatorname{Cov}(B_z\sigma_y,M^2)}{2F_zF_y}\quad(z\ne y).
 \tag{N7}
\]
The expected stopping time is finite: this is a finite-domain nearest-neighbor chain with strictly positive transition probabilities. Apply (N5) only before \(\tau\), where the contact term is absent, and iterate the identity. The result is
\[
 \boxed{
 K_{xy}=H_y(x)+D_y(x)+V_y(x),}
 \tag{N8}
\]
where
\[
 H_y(x)=\mathbb P_x(X_\tau=y),\qquad
 D_y(x)=E_x[K_{X_\tau,y};X_\tau\notin\Omega],
\]
\[
 V_y(x)=E_x\sum_{n<\tau}J_{X_n,y}
       =\sum_{z\in\Omega\setminus\{y\}}G_{\Omega\setminus\{y\}}^P(x,z)J_{zy}.
 \tag{N9}
\]
At \(x=y\), the first term is one and the other two are zero. Thus the formula includes the diagonal exactly. A finite-volume geometric-series argument, or optional stopping of the bounded stopped recurrence, proves (N8); neither independence of spin events nor an altered current denominator enters.

For a probability weight \(\mu_x\) on \(\Omega\), write
\[
 D(\mu)=\sum_{x,y}\mu_x\mu_yK_{xy}
       =\left\|\sum_x\mu_xv_x\right\|^2.
\]
Averaging (N8) yields the exact decomposition
\[
 \boxed{D(\mu)=\mathcal H(\mu)+\mathcal D(\mu)+\mathcal V(\mu),}
 \tag{N10}
\]
with the corresponding three positive-weight averages of (N9). The first two terms are nonnegative. The final term is a signed covariance of an explicitly specified original-model observable:
\[
 \mathcal V(\mu)=
 -\sum_y\frac{\mu_y}{2F_y}
 \operatorname{Cov}\!\left(
 \sigma_y\sum_{z\ne y}\frac{g_y(z)}{F_z}B_z,M^2\right),\qquad
 g_y(z)=\sum_x\mu_xG_{\Omega\setminus\{y\}}^P(x,z)\ge0.
 \tag{N11}
\]
All sums in (N11) are finite. The Green coefficient is deterministic and is computed from the actual two-point response to the same far source.

The companion [contact estimate](contact-bound.md) proves
\(\mathcal H(\mu)\le C/r\) when \(\mu_x\le Ar^{-3}\), the source occupies a radius-\(O(r)\) window, and \(c_{xz}\asymp h_R^2\) on the killed domain and its exit edges. In particular the repeated-site condition \(K_{yy}=1\) supplies only a vanishing averaged contribution at \(r=\rho R\). A diagonal microscopic deficit has not been relabeled as a macroscopic one.

## 4. What the native equation controls, and what it does not

Since both \(K_{xy}\) and its \(P\)-average lie in \([0,1]\), the off-diagonal equation gives the exact bound
\[
 |J_{xy}|\le1.
 \tag{N12}
\]
For a radius-\(O(r)\) cube with the conductance comparison above, the killed Green operator has norm \(O(r^2)\), by the ordinary Dirichlet Poincare inequality and comparison of the two conductance forms. Taking absolute values before summing (N11) therefore costs up to \(O(r^2)\). The signed potential itself lies in \([-1,1]\), because (N8) gives \(V_y=K_{xy}-H_y-D_y\) and \(0\le H_y+D_y\le1\). Thus the available entrywise estimate loses the cancellation that matters.

There is also a native second-moment identity. Set
\[
 r_x=\sigma_x-\theta_x\sum_{z\sim x}\sigma_z,
 \qquad \mu(r_xM)=0.
\]
In the DSS Hilbert space the vector of \(r_x/F_x\) is \(v_x-\sum_zP(x,z)v_z\). Conditional expectation at \(x\) gives
\[
 E[r_x^2\mid\sigma_{\{x\}^c}]=A_x+B_x^2.
\]
Consequently
\[
 \left\|v_x-\sum_zP(x,z)v_z\right\|^2
 =-\frac{\operatorname{Cov}(A_x+B_x^2,M^2)}{2F_x^2}\ge0.
 \tag{N13}
\]
This proves the sign only for the displayed combination. It gives no separate sign to \(A_x\), \(B_x^2\), or \(\operatorname{Cov}(B_x\sigma_y,M^2)\). Cauchy–Schwarz in the DSS form controls \(|J_{xy}|\) by the square root of (N13), but does not turn that unsigned control into a positive lower bound for (N11).

Finally, for every original edge \(\{x,z\}\) away from the source, let \(s_{xz}\) denote its dimensionless coefficient in the Gibbs exponent (equal to \(\beta\) in the prescribed model). Differentiation with respect to this coefficient, holding the source coefficients fixed, gives
\[
 \frac{\partial}{\partial s_{xz}}\mu(M^2)
 =\operatorname{Cov}(\sigma_x\sigma_z,M^2)
 =F_xF_z\|v_x-v_z\|^2.
 \tag{N14}
\]
Thus the conductance-weighted spatial DSS energy is exactly a local thermal response. Critical one-spin flux controls \(F\), while (N11), (N13), and (N14) concern additional nonlinear or thermal responses. None of these identities transfers a lower bound on one-spin flux to the signed potential.

## 5. An exact stopped-scale comparison with the far source unchanged

Take a lattice cube \(\tau_r\) of side \(r\ge2\), let \(\mu\) be its uniform probability weight, and let \(\Omega_r\) be the concentric cube of side \(3r\) (integer placement may be fixed as \(\tau_r=[0,r-1]^3\), \(\Omega_r=[-r,2r-1]^3\)). The entire buffered cube and its exit neighbors remain in the near observation window. Set
\[
 \eta_{\rm in}=1-D(\mu),\quad
 H=\mathcal H(\mu),\quad A=\mathcal D(\mu),\quad N=\mathcal V(\mu).
 \tag{N15}
\]
Define the output even response using the same stopped walk and the same far square:
\[
 \eta_{\rm out}=
 \frac{\displaystyle\sum_{x,y}\mu_x\mu_y
 E_x[1-K_{X_\tau,y};X_\tau\notin\Omega_r]}{1-H}.
 \tag{N16}
\]
The denominator is positive. There is at least one starting site different from \(y\), and it has a positive-probability path to the exit avoiding \(y\). In the SQ geometry it also tends to one because \(H\le C/r\). The bound \(0\le K\le1\) gives \(0\le\eta_{\rm out}\le1\). Every output pair consists of \(y\in\tau_r\) and an exit vertex of \(\Omega_r\); its \(\ell^\infty\) separation lies in \([r+1,2r]\). Indeed one exit coordinate equals \(-r-1\) or \(2r\), while every coordinate of \(y\) lies in \([0,r-1]\); all other exit coordinates still lie in \([-r,2r-1]\). Thus the input pair scale is at most \(r\), the output pair scale is a comparable larger scale, and the far source \(M_R\) is literally unchanged. The output is a positive weighted pair response; it is not asserted to equal a square of a uniform \(2r\)-block.

The total exit probability in (N16) is \(1-H\), so \((1-H)\eta_{\rm out}=1-H-A\). Substitution into (N10) yields the exact comparison
\[
 \boxed{\eta_{\rm in}=(1-H)\eta_{\rm out}-N.}
 \tag{N17}
\]
No coefficient mass has been changed inside this identity: all entries are normalized by their own \(F_xF_y\), relative to the same \(M_R\). The physical near source realizing the input is \(\sum_x\mu_x\sigma_x/F_x\), with unit crossed gain; its positive coefficient-mass normalization is restored when comparing to a fixed macroscopic magnetic envelope.

For the physical test, partition a fixed near parent cube into equal cells of side \(r\), and apply this construction in each cell with its own threefold buffer. All cells use the same \(M_R\), \(F_x\), \(B_x\), and \(P\). Average \(H,N,\eta_{\rm in}\) uniformly over cells. Define the averaged output by weighting each cell's \(\eta_{\rm out}\) with its exit probability \(1-H\) and then normalizing. Equation (N17) still holds exactly for these averages. The averaged output remains in \([0,1]\), and the contact bound is still \(H\le C/r\). In (N18)–(N19), the quantities mean this cell-averaged construction.

Take a dyadic physical scale parameter comparable to the inherited SQ radius, so that the near parent has side \(R\) and \(r=\rho R\) is integral for a fixed positive dyadic fraction \(\rho\). Such a bounded rescaling preserves the stated SQ geometry. The single new inequality
\[
 \boxed{N_{\beta_c}(r,R)\ge\delta\,\eta_{{\rm in},\beta_c}(r,R)
 \qquad\text{on unbounded SQ scales, with }\delta>0\text{ fixed}}
 \tag{N18}
\]
would therefore imply
\[
 \eta_{{\rm in},\beta_c}(r,R)
 \le\frac{1-H}{1+\delta}\,\eta_{{\rm out},\beta_c}(r,R)
 \le\frac1{1+\delta}<1.
 \tag{N19}
\]
This is a strict fixed-far-readout scale estimate, using a stopped pair distribution instead of an exact uniform doubling. If \(\eta_{\rm in}=0\), the input deficit already equals one, and no division by \(\eta_{\rm in}\) is needed; (N18) is then consistent with the identity \(N=(1-H)\eta_{\rm out}\ge0\). An \(o(1)\) additive error in (N18) gives the same limiting gap. At fixed \(\rho\), the [physical-weight lemma](critical-scale-weight.md) proves, for one fixed smooth positive envelope \(g\),
\[
B_R(g)\ge c\rho^3\overline D_r
\ge c\rho^3\frac{\delta}{1+\delta}>0.
\tag{N20}
\]
The first inequality is proved unconditionally at the inherited SQ scales; the second is conditional on (N18). Thus no source-dependent variance is substituted for the problem's original normalization. The output's surface-supported hitting weights are not separately inserted into the Binder sum; only its bound \(\eta_{\rm out}\le1\) is used.

Formula (N11), with the explicit compensated local composites (N6b), is the exact signed quantity in (N18). The microscopic contact has already been paid as \(O(R^{-1})\), and all output pairs have a controlled larger separation. No positive Coulomb amplitude, critical exponent, or CFT is used.

## 6. Criticality, dilation, and the precise limit order

The conditional-spin equation and the stopped-scale identity hold at every fixed \(0<\beta\le\beta_c\). Exact criticality enters the proved part through the inherited SQ input \(F_x\asymp h_R\), \(\operatorname{Var}X_R\asymp h_R\), available on arbitrarily large windows; see the [fixed input, §3](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-non-gaussian-tangent/work/critical-ope-cutoff.md#3-the-critical-input-paid-so-far-and-the-one-that-is-still-missing). This pays uniform conductance comparison, contact removal, and macroscopic source weight. It does not pay (N18). The finite-set criterion \(\varphi_{\beta_c}(S)\ge1\) for all finite \(S\ni0\), from [Duminil-Copin–Tassion, §2.2](https://arxiv.org/abs/1502.03050), is a scalar magnetic statement and supplies no sign for the compensated composites (N6b).

The [finite dilation-chain lemma](critical-scale-weight.md#finite-dilation-chain) shows that every fixed number of copies \((r,R)\mapsto(2r,2R)\) can have its physical weight paid inside a sufficiently large record, with constants allowed to depend on that fixed number. The far source changes under those simultaneous dilations. No comparison between their signed potentials \(N\) has been proved, and no arbitrarily long iteration with a common strict-contraction constant is claimed. Within one outer scale, the exact identity (N17) does keep the far source unchanged and moves the output pair into the explicit \([r+1,2r]\) shell.

At a fixed \(\beta<\beta_c\), the same broad separated sources satisfy the inherited bound
\[
\frac{W_\beta(r,R)}{\operatorname{Var}(X_R)^2}
\le C e^{-cR/\xi_\beta},\qquad R\ge C_0\xi_\beta.
\]
A small normalized response or a local residual sign therefore need not produce a macroscopic Binder contribution. The pointwise ratio and its physical weight are different quantities. This does not exclude near-critical behavior at \(r,R\ll\xi_\beta\). No ordered phase is used.

Take the free thermodynamic limit first at each fixed \(\beta,R,r\). Then fix \(\rho>0\), and only then send \(R\to\infty\) along the critical record sequence. A later limit \(\rho\downarrow0\) is optional and is not used to establish a positive Binder bound. The covariance in (N2) has already removed the same-pair identity term. The [physical-weight lemma](critical-scale-weight.md#the-fixed-ratio-contribution-survives-separation) also removes all pairs at distance \(o(r)\) from a positive averaged deficit; the remaining pairs have separation a fixed positive fraction of \(R\).

Finally, use the inherited [field interface, §2–3](https://github.com/TheorySwampland/ising-model-cache/blob/963928ab8445ebc76d2e48413411afc271d107d8/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md): for this one fixed \(g\ge0\),
\[
\Psi_R(f)=\frac{\sum_x f(x/R)\sigma_x}
 {\sqrt{\mu[(\sum_x g(x/R)\sigma_x)^2]}}
\]
is tight and its mixed moments converge along field subsequences. Since multiplying the magnetic sum by \(R^{-3}\) does not change its Binder ratio, (N20), if (N18) is proved, gives a non-Gaussian tangent with exactly this normalization. No complete CFT construction or exponent is inserted.

## 7. The attempted closure and its failure

The first attempt was to make \(K_{xy}\) superharmonic away from \(y\) by proving \(\operatorname{Cov}(B_x\sigma_y,M_R^2)\le0\). The [explicit finite Ising counterexample](residual-sign.md) disproves that universal local sign even when the root has all six nearest neighbors: the residual is strictly positive for every \(\beta>0\), including when the coupling is set to the actual \(\beta_c(\mathbb Z^3)\). At one rational high-temperature parameter, moving only \(y\) gives the opposite sign. These are finite free subgraphs, so they do not disprove a global critical averaged inequality; they do disprove the proposed local shortcut. Even a nonnegative forcing alone would not give the uniform positive coefficient required in (N18).

The second attempt was to use the actual DSS square identity (N13), or the thermal derivative (N14), to control the Green average. Both provide unsigned energy bounds. The nearest-neighbor conditional equation only gives \(|J_{xy}|\le1\). On a buffered \(r\)-cube, form comparison with the simple conductance Laplacian and the Dirichlet Poincare inequality give \((I-P)^{-1}\) operator norm \(O(r^2)\) in \(\ell^2(m)\). For a uniform cell starting law, Cauchy–Schwarz with \(m_x\asymp h_R^2\) shows that the average exit time is at most \(Cr^2\). Replacing the signed summand in (N11) by this absolute bound therefore leaves an \(O(r^2)\) estimate, whereas (N18) needs a fixed positive signed contribution. It does not even determine the required sign. The compensating linear parts in (N6a) prevent applying GKS term by term and preserving the needed cancellation.

What remains on this line is exactly (N18), for the displayed native, Green-weighted combination of compensated three- and five-spin responses. The local equation, diagonal treatment, shell geometry, physical-weight transfer, and limit order are paid. The critical nonlinear lower bound is not.
