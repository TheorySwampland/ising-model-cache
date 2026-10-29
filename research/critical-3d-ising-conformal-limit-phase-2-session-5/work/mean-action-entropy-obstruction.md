# A positive entropy-density floor for every prescribed scalar interaction range

**Date:** 2026-10-28 (America/Los_Angeles).  
**Unit:** critical-3d-ising-conformal-limit-phase-2-session-5.  
**Continuation baseline:** main at acebc241cb3cc1fc21336081b420549786dfc6c3.  
**Status:** new forward derivation from the published MP corridor and QL finite-separator method. The full ENTRY and root guide were reread. No unchanged proof, numerical value of the critical inverse temperature, or independent review is used.

## 1. Result

Let \(P_L\) be the actual stationary prior of the exact inner-boundary conditional means
\[
m_z=E_\mu[M_{B_{L,z}}/s_L\mid \sigma_{\partial_{\rm in}B_{L,z}}],
\qquad s_L^2=\operatorname{Var}_\mu M_{B_L},
\]
at the prescribed original critical nearest-neighbor Ising state. Fix \(L\ge2\). Every complete scalar Gibbs action whose interaction supports have block-lattice \(\ell^\infty\) diameter at most \(r\), for an integer \(r\ge1\), has a strictly positive relative-entropy-density error against this prior. The lower bound is uniform over the strength and signs of all its interaction terms and over its Gibbs phases.

Writing \(c_{L,r}>0\) for the magnitude of the endpoint covariance on the MP corridor with \(r\) intermediate blocks,
\[
 \boxed{\quad
 d(P_L\Vert Q)\ \ge\
 \frac{\varepsilon_\beta^{\,a_L(5r+10)}}{(3r+2)^3}
 \frac{c_{L,r}^{\,2}}{2K_L^4}>0,
 \quad
 a_L=6L^2-12L+8,\quad
 K_L=L^3/s_L,\quad
 \varepsilon_\beta=(1+e^{12\beta})^{-1}.
 \quad}
 \tag{MA1}
\]
Here \(\beta=\beta_c\). The argument actually applies to any stationary original zero-field nearest-neighbor Ising Gibbs state at finite \(\beta>0\). It does not use critical uniqueness, association of the scalar prior, or the value of an exponent.

For positive finite-alphabet actions the displayed specific relative entropy exists and is the usual free-energy excess. For a more general scalar Gibbs reference the same lower bound holds for the lower limiting relative-entropy density whenever the finite-volume comparisons are meaningful; a continuous reference with no atoms at the actual scalar values gives infinite relative entropy.

The new step is a finite packing inequality: a conditional-information witness in a fixed collar costs a positive amount of entropy in each of a positive-density family of separated cells. Full-exterior conditional entropy is not inserted into an entropy-density formula.

At fixed \(L\), an explicit version of MA1 is a positive constant times
\[
 (3r+2)^{-3}\exp[-\omega_L(r-1)].
\]
Consequently a requested entropy-density error tending to zero requires an interaction range at least logarithmic in the inverse error. This does not require a macroscopic physical range. The existing SI construction, adapted to this finite scalar alphabet, gives an upper bound of order \(L^2/r\), so finite-range approximation remains possible.

## 2. Finite packing of a conditional defect

### 2.1 Geometry and assumptions

Let \(P\) be a stationary law on \(\mathcal A^{\mathbb Z^3}\), with \(\mathcal A\) finite. Let \(Q\) be a Gibbs measure for a translation-covariant specification \(\gamma\) coming from a complete interaction of range at most \(r\). Range means that every interaction support has \(\ell^\infty\) diameter at most \(r\). Arbitrary multibody terms are allowed.

Initially take a strictly positive one-site reference on \(\mathcal A\) and finite interaction values. Thus all finite conditional kernels are positive. Neither a small interaction norm nor uniqueness of \(Q\) is assumed. The extension when relative entropy can be infinite is described below.

Choose an integer \(k\ge1\) with \(k+1>r\), and set
\[
 B=k+2r+2,\qquad D=\{0,\ldots,B-1\}^3,\qquad
 u=(r,r,r),\qquad
 U=\{u,u+(k+1)e_1\},\qquad V=D\setminus U.
 \tag{MA2}
\]
Both endpoints have their entire \(r\)-neighborhood inside \(D\). No interaction support meets both endpoints. In particular the two-site specification factors:
\[
 \gamma_U(dx_U\mid x_V)
 =\gamma_u(dx_u\mid x_V)\,
   \gamma_{u+(k+1)e_1}(dx_{u+(k+1)e_1}\mid x_V).
 \tag{MA3}
\]
The notation on the right permits redundant conditioning on all of \(V\); each kernel actually uses only its local interaction neighborhood.

Define the finite-collar conditional defect
\[
 \kappa_{U,V}(P,\gamma)
 =E_{P_V}D\big(P(dx_U\mid x_V)\Vert
                         \gamma_U(dx_U\mid x_V)\big).
 \tag{MA4}
\]
All conditioning in this definition is finite.

### 2.2 Exact finite-volume inequality

Tile the cube \(C_n=\{0,\ldots,n-1\}^3\) by the
\[
 M_n=\lfloor n/B\rfloor^3
\]
complete translates \(D_j\) of \(D\) on the \(B\mathbb Z^3\) grid; leave the remainder unselected. Let \(U_j,V_j\) be the translated endpoint pairs and collars, and put
\[
 U_{\rm sel}=\bigcup_{j=1}^{M_n}U_j,\qquad
 S=C_n\setminus U_{\rm sel}.
\]
Every \(V_j\) lies in \(S\). The distance between selected endpoints in distinct cells exceeds \(r\): the smallest separation in the corridor direction is \(B-(k+1)=2r+1\). All their interaction neighborhoods lie inside their own cells.

The DLR conditional kernel of \(Q\) on \(U_{\rm sel}\), given the entire exterior of this finite set, is therefore the product of the translated kernels in MA3. That product is already a function of \(x_S\). Taking a conditional expectation under \(Q\) proves the finite conditional identity
\[
 Q(dx_{U_{\rm sel}}\mid x_S)
   =\bigotimes_{j=1}^{M_n}\gamma_{U_j}(dx_{U_j}\mid x_{V_j}).
 \tag{MA5}
\]
This is valid for any Gibbs phase. Long-range correlations between phases or between distant coordinates do not change it: the selected sites are surrounded by their fixed finite neighborhoods.

Apply the finite relative-entropy chain rule with \(S\) first:
\[
 \begin{split}
 D(P_{C_n}\Vert Q_{C_n})
 &\ge E_{P_S}
 D\left(P(dx_{U_{\rm sel}}\mid x_S)\,\middle\Vert\,
       \bigotimes_j\gamma_{U_j}(dx_{U_j}\mid x_{V_j})\right)\\
 &\ge \sum_j E_{P_S}
 D\left(P(dx_{U_j}\mid x_S)\Vert
                         \gamma_{U_j}(dx_{U_j}\mid x_{V_j})\right)\\
 &\ge \sum_j E_{P_{V_j}}
 D\left(P(dx_{U_j}\mid x_{V_j})\Vert
                         \gamma_{U_j}(dx_{U_j}\mid x_{V_j})\right)\\
 &=M_n\kappa_{U,V}(P,\gamma).
 \end{split}
 \tag{MA6}
\]
For the second line, relative entropy to a product equals the sum of the marginal relative entropies plus the nonnegative total correlation of those marginals. For the third line, mix the conditional \(P\) distributions over \(S\setminus V_j\), with \(V_j\) fixed, and use convexity of relative entropy. The reference kernel is unchanged in this mixing. The last line uses stationarity of \(P\) and translation covariance of the specification.

No chain rule involving the entropy of an infinite exterior has been used. In particular there is no claim that a one-site full-exterior conditional defect is bounded directly by the specific relative entropy.

Dividing MA6 by \(n^3\) gives the general finite-collar bound
\[
 \boxed{\qquad
 \underline d(P\Vert Q):=\liminf_{n\to\infty}
             n^{-3}D(P_{C_n}\Vert Q_{C_n})
 \ \ge\ B^{-3}\kappa_{U,V}(P,\gamma).
 \qquad}
 \tag{MA7}
\]

### 2.3 A lower bound independent of the reference interaction

For any probability \(\pi\) on a product of two finite alphabets and any product \(q_1\otimes q_2\),
\[
 D(\pi\Vert q_1\otimes q_2)
   =I_\pi(X_1;X_2)+D(\pi_1\Vert q_1)+D(\pi_2\Vert q_2).
\]
Apply this identity at each value of \(x_V\), using MA3. It gives
\[
 \boxed{\qquad
 \underline d(P\Vert Q)\ \ge\
 \frac{1}{(k+2r+2)^3}
 I_P(X_u;X_{u+(k+1)e_1}\mid X_V).
 \qquad}
 \tag{MA8}
\]
The right side is entirely a property of \(P\). It holds uniformly over all strengths of the reference interaction and all its phases.

In fact MA8 uses less than a bounded finite-alphabet Gibbs action. It remains valid for a proper finite-range product-reference specification on a standard Borel scalar space: the finite entropy chain rule, the product decomposition, and convexity have the same form. If some \(P_{C_n}\) is not absolutely continuous with respect to \(Q_{C_n}\), all larger finite-volume relative entropies are infinite by projection, and the assertion is immediate. Otherwise the \(Q\)-almost-sure finite conditional identity MA5 also holds at \(P_S\)-almost every conditioning record. Thus no unspecified non-nullness assertion at a \(Q\)-null boundary is needed.

For the actual finite alphabet, strict positivity and finite potentials are a convenient sufficient setting. If a proposed hard constraint excludes a finite scalar pattern which has positive \(P\) probability, its error is infinite. Hard constraints cannot evade MA8 by forbidding the corridor.

## 3. The density is the free-energy excess for finite-alphabet actions

This section establishes the thermodynamic interpretation, rather than assuming an entropy variational formula.

Use a positive probability reference \(\rho\) on \(\mathcal A\). Write the interaction as bounded log potentials \(\Phi_A\), translation covariant and of range at most \(r\), with
\[
 J_\Phi=\sum_{A\ni0}\|\Phi_A\|_\infty<\infty,\qquad
 e_\Phi(x)=\sum_{A\ni0}\frac{\Phi_A(x)}{|A|}.
\]
For finite range on a finite alphabet this norm is finite for each proposed action, however large its value. Define the free-boundary Gibbs measure
\[
 G_{C_n}^{\rm f}(dx)
   =\frac{1}{Z_{C_n}^{\rm f}}
       \exp\left\{\sum_{A\subset C_n}\Phi_A(x)\right\}
             \rho^{\otimes C_n}(dx).
 \tag{MA9}
\]
If \(\partial_r C_n\) is the inner layer of sites at distance at most \(r\) from the complement, the total absolute value of the interaction terms crossing the boundary is at most \(J_\Phi|\partial_r C_n|\). Comparing both the energy and its normalizer gives, uniformly in the Gibbs exterior,
\[
 \left|\log\frac{dQ_{C_n}^{\,\eta}}{dG_{C_n}^{\rm f}}\right|
    \le2J_\Phi|\partial_r C_n|.
\]
The same bound holds after mixing the exterior under any Gibbs phase:
\[
 \left|
 D(P_{C_n}\Vert Q_{C_n})
 -D(P_{C_n}\Vert G_{C_n}^{\rm f})
 \right|\le2J_\Phi|\partial_r C_n|.
 \tag{MA10}
\]

For completeness, the needed limits follow from elementary tiling.

* Stationarity and entropy subadditivity give
  \[
  h(P)=\lim_{n\to\infty}\frac{H(P_{C_n})}{n^3}
       =\inf_{m\ge1}\frac{H(P_{C_m})}{m^3}.
  \]
  To prove the upper limit bound for fixed \(m\), cover \(C_n\) by complete \(m\)-cubes, and bound each leftover site's entropy by \(\log|\mathcal A|\). Then let \(n\) tend to infinity and take the infimum over \(m\).
* The difference between the log partition function of a large cube and the sum of log partition functions of its \(m\)-cube tiles is bounded by a constant times \(J_\Phi r/m\) per site, plus a vanishing outer remainder. Every affected term meets an interface layer. Letting \(m\) tend to infinity proves existence of
  \(p(\Phi)=\lim_n n^{-3}\log Z_{C_n}^{\rm f}\).
* Translation covariance and boundedness of the interaction give
  \[
  n^{-3}E_P\sum_{A\subset C_n}\Phi_A\ \longrightarrow E_P e_\Phi.
  \]
  Only terms meeting the boundary layer differ from the evenly allocated energy density.

Expanding the finite relative entropy to MA9 and using MA10 now proves
\[
 \boxed{\quad
 d(P\Vert Q)
 =-h(P)-E_P\log\rho(X_0)-E_Pe_\Phi+p(\Phi).
 \quad}
 \tag{MA11}
\]
It is independent of the Gibbs phase of \(\Phi\). Its nonnegativity follows directly from its finite-volume relative-entropies representation.

Thus MA7 is exactly a finite-collar defect bounded above by cell volume times free-energy excess. The derivation does not require constructing a resampled stationary competitor or invoking an infinite-volume entropy chain rule. The boundary error in MA10 need not be uniform over arbitrarily strong actions: for each fixed action it vanishes after division by volume, while MA8 itself is already independent of \(J_\Phi\).

## 4. The actual mean corridor is a finite-collar information witness

The following are the published MP inputs, used at their stated scope.

Let \(a_L=6L^2-12L+8\), \(K_L=L^3/s_L\), and
\[
 \varepsilon_\beta=(1+e^{12\beta})^{-1},\qquad
 N_L=12L-16,\qquad p_L=4L-4,\qquad
 q_\beta=e^{4\beta},\qquad \lambda_\beta=q_\beta-1.
 \tag{MA12}
\]
Every finite assignment of original boundary spins has probability at least the corresponding power of \(\varepsilon_\beta\). The actual finite mean alphabet therefore has full product support.

For the corridor with endpoints \(0,(k+1)e_1\), MP specifies the event \(\mathcal E_{L,k}\) that every face-adjacent shell block has its maximal mean and each of the \(k\) intermediate blocks has the immediately lower mean. The shell has \(4k+10\) blocks. The event contains no endpoint coordinate and
\[
 P_L(\mathcal E_{L,k})
   \ge\varepsilon_\beta^{\,a_L(5k+10)}.
 \tag{MA13}
\]
The maximal mean pins the complete original boundary of that block to plus. The second mean value corresponds exactly to one unresolved original edge-or-corner minus spin.

The finite pinned shell separates the physical corridor from all more distant original spins. Consequently the conditional distribution of the endpoint pair, after fixing the shell and intermediate scalar values, is the same finite corridor distribution \(\pi_{L,k}\), independently of any further scalar values outside the corridor. In particular, translating the event into the cell of MA2 gives
\[
 P_L(dx_U\mid x_V)=\pi_{L,k}(dx_U)
       \quad\text{on }\mathcal E_{L,k},
 \tag{MA14}
\]
almost surely. The whole shell fits in \(V\) because \(r\ge1\). This uses the finite isolation assertion of MP11--MP13, rather than replacing a finite conditional by a full-exterior conditional without justification.

The covariance under \(\pi_{L,k}\) is
\[
 \operatorname{Cov}_{\pi_{L,k}}(m_0,m_{(k+1)e_1})
   =(-1)^k c_{L,k},\qquad
 c_{L,k}=
 \frac{\alpha_0^2D_L^2[p_L\lambda_\beta]^{k-1}}{Z_{L,k}^2}>0.
 \tag{MA15}
\]
All endpoint partition sums are the actual finite original-model sums of MP16--MP26. No endpoint energy or generated term has been omitted.

For two variables bounded in absolute value by \(K\), their covariance \(c\) and mutual information obey
\[
 |c|
 =\left|\int xy\,d(\pi-\pi_1\otimes\pi_2)\right|
 \le2K^2\|\pi-\pi_1\otimes\pi_2\|_{\rm TV}
 \le K^2\sqrt{2I_\pi(X;Y)}.
\]
Therefore, using MA14 only on its positive-probability event,
\[
 I_{P_L}(m_u;m_{u+(k+1)e_1}\mid m_V)
 \ge
 \varepsilon_\beta^{\,a_L(5k+10)}
             \frac{c_{L,k}^2}{2K_L^4}.
 \tag{MA16}
\]
Combining MA16 with MA8 proves MA1 after choosing \(k=r\). This step turns the existing conditional-information witness into a uniform approximation lower bound.

## 5. Explicit range dependence and its inversion

The elementary MP31 response bound is
\[
 c_{L,k}\ge
 \frac{p_L^2 d_\beta^2}{N_L^2q_\beta^4s_L^2}
        \theta_L^{\,k-1},
 \qquad
 d_\beta=2\beta\operatorname{sech}^2(6\beta),\qquad
 \theta_L=\frac{p_L\lambda_\beta}{(N_L+\lambda_\beta)^2}\in(0,1).
 \tag{MA17}
\]
The row-sum estimate in MP31 retains all endpoint factors. We use it as an input, not as a new evaluation of those partition sums.

Since \(K_L^4=L^{12}/s_L^4\), the actual variance normalization cancels from the information bound. Define
\[
 A_L=\frac{p_L^4d_\beta^4}
                 {2N_L^4q_\beta^8L^{12}}>0.
\]
Then every reference in MA1 obeys
\[
 \boxed{\quad
 d(P_L\Vert Q)\ge
 \frac{A_L}{(3r+2)^3}
   \varepsilon_\beta^{\,a_L(5r+10)}
   \theta_L^{\,2(r-1)}.
 \quad}
 \tag{MA18}
\]
The formula uses no pure-power replacement for \(s_L\), and no numerical estimate of \(\beta_c\).

Let
\[
 C_L=A_L\varepsilon_\beta^{15a_L},\qquad
 \omega_L=5a_L\log(\varepsilon_\beta^{-1})
                   +2\log(\theta_L^{-1}).
\]
Then
\[
 d(P_L\Vert Q)\ge
       \frac{C_L e^{-\omega_L(r-1)}}{(3r+2)^3}.
 \tag{MA19}
\]
Define \(\mathfrak d_L(r)\) as the infimum of this entropy density over all positive translation-invariant complete finite-alphabet actions of range at most \(r\) and all their translation-invariant Gibbs states. The same positive bound holds for \(\mathfrak d_L(r)\). In particular, even a sequence of arbitrarily strong actions of one fixed range cannot make this infimum zero.

If some such action has \(d(P_L\Vert Q)\le\delta\), the exact necessary condition is
\[
 \omega_L(r-1)+3\log(3r+2)
            \ge\log(C_L/\delta).
 \tag{MA20}
\]
For an elementary explicit inverse, \(3r+2\le5e^{r-1}\) for \(r\ge1\), so
\[
 r\ge 1+
 \frac{\big[\log(C_L/(125\delta))\big]_+}{\omega_L+3}.
 \tag{MA21}
\]
Along any attainable sequence \(\delta\downarrow0\), MA20 also implies
\[
 \liminf_{\delta\downarrow0}
       \frac{r(\delta)}{\log(1/\delta)}\ge\omega_L^{-1}.
\]
This is a necessary bound at fixed \(L\); no optimality of its constant or exponent is asserted. The cylinder probability and response constants are very small and deteriorate with \(L\). The conclusion cannot be promoted to a scale-independent critical locality obstruction.

## 6. Comparison with the SI upper construction on the same alphabet

The published SI theorem concerns a Gaussian observation. Its finite-alphabet mechanism also applies directly to the exact mean prior; the required adaptation is recorded here so that the upper and lower bounds concern the same law.

This argument works for any finite-valued deterministic function of the original spins in each disjoint \(L\)-cube. In particular it also applies to the fixed hierarchical readouts in Section 7.

Let \(\rho_L\) be the distribution of the chosen scalar block map under the original isolated \(L\)-cube free-boundary Ising law. Every value in its actual alphabet has positive \(\rho_L\) mass. Comparing the \(6L^2\) crossing original bonds and their normalizers, then pushing forward by this deterministic map, gives
\[
 e^{-12\beta L^2}\le
 \frac{P_L(m_0=a\mid m_F)}{\rho_L(a)}
 \le e^{12\beta L^2}
 \tag{MA22}
\]
for every finite collection \(F\) of other coarse sites and every conditioning record. Conditional laws given other scalar records are mixtures of the original microscopic exterior kernels, so both bounds survive. This is the finite-alphabet version of SI17--SI18; no posterior ferromagnetic inequality is required.

Let \(\mathcal P\) be the lexicographic past and
\[
 \mathcal P_R=\mathcal P\cap[-R,R]^3,\qquad
 h_R=H(m_0\mid m_{\mathcal P_R}),\qquad
 h_\infty=H(m_0\mid m_{\mathcal P}),\qquad
 g_R=h_R-h_\infty.
\]
Finite-alphabet conditional entropy decreases to its infinite-past value. The entropy chain rule in cubes gives \(h(P_L)=h_\infty\), just as in SI9.

For a coarse \(n\)-cube, the actual scalar variables are local functions of its original spins. Original nearest-neighbor separation and data processing give
\[
 I(m_{C_n};m_{C_n^c})
 \le H(\sigma_{\partial_{\rm in}B_{Ln}})
 \le6L^2n^2\log2.
\]
The finite-entropy chain rule, first with finite exterior sets and then with increasing exterior sets, gives
\[
 0\le H(m_{C_n})-n^3h_\infty\le6L^2n^2\log2.
\]
Taking \(n=R+1\), every within-cube predecessor lies in the corresponding truncated past. Thus
\[
 0\le g_R
 \le \min\left\{\log|\mathcal A_L|,
                    \frac{6L^2\log2}{R+1}\right\}.
 \tag{MA23}
\]

Use the full normalized conditional factors
\[
 \Psi_z^{(R)}(m)
   =\log\frac{P_L(m_z\mid m_{z+\mathcal P_R})}{\rho_L(m_z)}.
 \tag{MA24}
\]
This is a complete bounded translation-invariant interaction, with support diameter at most \(2R\) and factor bound \(12\beta L^2\). Finite-alphabet compactness supplies Gibbs states, and averaging translations supplies a stationary one.

The product of the conditional kernels anchored inside a finite cube, with any exterior parent values fixed, sums to one in reverse lexicographic order. The factors whose support touches the boundary have a surface-size total bounded log energy. Hence the thermodynamic pressure of MA24 relative to \(\rho_L\) is zero. Its expected anchored factor is
\[
 E_{P_L}\Psi_0^{(R)}
   =-h_R-E_{P_L}\log\rho_L(m_0).
\]
Substitution in MA11 gives, for every Gibbs phase of this interaction,
\[
 d(P_L\Vert Q^{(R)})=g_R
       \le\frac{6L^2\log2}{R+1}.
 \tag{MA25}
\]
This argument is the discrete version of SI19--SI22, including the Gibbs realization and the boundary comparison. A directed finite-window product has not been silently identified with the Gibbs state's marginal.

Consequently, for integers \(r\ge2\),
\[
 \boxed{\quad
 \frac{C_L e^{-\omega_L(r-1)}}{(3r+2)^3}
 \ \le\ \mathfrak d_L(r)\
 \le\
 \min\left\{\log|\mathcal A_L|,
       \frac{6L^2\log2}{\lfloor r/2\rfloor+1}\right\}.
 \quad}
 \tag{MA26}
\]
The product prior gives the first upper bound; take \(R=\lfloor r/2\rfloor\) for the second. If the coarse cubic symmetries are requested, the action averaging argument of SI22a--SI22d gives the same upper error bound.

Thus the quantitative gap remains substantial:
\[
 \text{necessary range at fixed }L:
       \ \Omega_L(\log(1/\delta));
 \qquad
 \text{available sufficient range}:
       \ O(L^2/\delta).
 \tag{MA27}
\]
Neither side proves a sharp range-error law. In particular, the entropy upper bound is still a weak metric and does not by itself control growing physical source experiments.

## 7. Plug-in corollary for the actual hierarchical scalar readouts

The companion HM note identifies the relevant fibers for the actual RM scalar recursion and for the mean readout of the current RC decoder. Its statements are used as inputs here; the hierarchy or decoder is not reconstructed or rechecked.

Fix a finite homogeneous hierarchy with initial block side \(l\ge2\), terminal block side \(L=\chi l\), and terminal scalar map \(F\). Apply the same finite-schedule map in every terminal block of the infinite original lattice, as specified in HM Section 6; its pushforward \(P_F\) is stationary. Its finite-window restriction is the current scalar construction with those fixed parameters.

Let the uniform error from the exact fine-skeleton predictor be \(\mathcal B\), including any terminal scalar rounding. HM requires
\[
 2s_L\mathcal B<g_\beta,\qquad
 g_\beta=\min\{2,d_\beta\}.
\]
Write
\[
 A_{\rm skel}=\chi^3(6l^2-12l+8),\qquad
 N=\chi^3(12l-16),\qquad
 p=\chi^2(4l-4),\qquad
 d_{\rm eff}=d_\beta-2s_L\mathcal B>0.
 \tag{MA28}
\]
HM20 and HM26 supply a finite isolating cylinder \(\mathcal E_k^F\) with probability at least
\(\varepsilon_\beta^{A_{\rm skel}(5k+10)}\). The endpoint covariance magnitude and scalar range obey HM28 and HM27:
\[
 c_k^F\ge
 \frac{p^2d_{\rm eff}^2}{N^2q_\beta^4s_L^2}
       \left[\frac{p\lambda_\beta}{(N+\lambda_\beta)^2}\right]^{k-1},
 \qquad |F|\le L^3/s_L+\mathcal B.
 \tag{MA29}
\]
Because the pinned scalar shell isolates the original corridor, the same law holds when conditioning only on the finite collar used in MA2.

Apply MA8 and MA16 with these inputs and choose \(k=r\). Define
\[
 \theta_F=\frac{p\lambda_\beta}{(N+\lambda_\beta)^2},\qquad
 A_F=\frac{p^4d_{\rm eff}^4}
            {2N^4q_\beta^8(L^3+s_L\mathcal B)^4}.
\]
Then every complete scalar Gibbs action of terminal-block range at most \(r\ge1\) satisfies
\[
 \boxed{\quad
 d(P_F\Vert Q)\ge
 \frac{A_F}{(3r+2)^3}
   \varepsilon_\beta^{A_{\rm skel}(5r+10)}
   \theta_F^{\,2(r-1)}>0.
 \quad}
 \tag{MA30}
\]
The same statement with lower limiting density applies in the general-reference setting of Section 2.3. The alphabet is finite and has full product support because each local readout is a function of a finite original spin record and the original finite-energy bound applies.

For the published \(d_j=W^{-3}\) hierarchy, HM30--HM32 show that its required microscopic precision holds for all sufficiently large physical scales. Thus MA30 applies to each fixed member of that actual construction. The upper construction in Section 6 also applies to \(F\), using its terminal side \(L\), so there is no contradiction with arbitrarily accurate finite-range approximation.

The constants in MA30 depend on the entire fixed hierarchy, and the paid cylinder cost uses the whole retained fine skeleton. No lower bound uniform along the growing-depth limit is claimed. In particular MA30 does not force a physical range comparable to the observation scale.

This is a statement about the current scalar mean readout. It is not a statement about the full RC code, whose retained bad tuples can reveal hidden defect locations, or about a mean readout with fresh Gaussian noise. Those are different state variables and require their own conditional-information witnesses.

## 8. Consequences and limits

The new conclusion is stronger than the exact non-Markov assertion of MP/HM: at any prescribed finite range, every complete scalar Gibbs action has a quantitatively positive entropy-density error, even if its interaction strengths are unrestricted. The finite-collar witness is the part of the argument that survives packing at positive density.

The conclusion remains much narrower than non-Gibbsianness or failure of summable interactions. The exhibited memory is exponentially decaying along one rare corridor, and the lower bound decays exponentially with allowed range. Infinite-range summable actions, useful range-growing approximations, and local augmented states remain open.

The favorable magnetic field and source reconstruction results of RM/MS are unchanged. Source sufficiency does not impose a finite-range scalar prior; the source-independent reconstruction kernel in MS can remain global. Nor does MA26 turn an entropy-density approximation into a source-preserving growing-window approximation.

No conformal limit, fixed pure-power normalization, reflection positivity of the scalar action, or contraction of a complete interaction norm is established.

## Inputs and proof record

1. [mean-prior-spatial-obstruction.md](mean-prior-spatial-obstruction.md), MP6, MP11--MP13, MP16--MP26, MP30--MP31: the actual finite-energy cylinder, its finite original-spin isolation, exact endpoint covariance, and explicit response lower bound. These are adopted results. In particular the covariance estimate MA17 is MP31.
2. [quantitative-action-localization.md](quantitative-action-localization.md), QL4--QL8: the earlier finite-separator conditional-entropy method. MA2--MA8 generalize it to sparse endpoint pairs and arbitrary finite-range reference actions, then remove the reference kernel through its product structure.
3. [spatial-information-localization.md](spatial-information-localization.md), SI10--SI22d: the original area information bound, normalized directed factors, Gibbs realization, and optional symmetry average. Section 6 supplies their direct finite-alphabet application to the same prior appearing in the new lower bound.
4. [Hierarchical mean spatial obstruction](hierarchical-mean-spatial-obstruction.md), Sections 1, 6, and 7, HM20 and HM26--HM32: fixed-hierarchy stationarity, exact finite isolating fibers, scalar range, response, and precision. This companion forward derivation supplies the actual scalar hierarchy used in Section 7.
5. [retained-mean-field-renormalization.md](retained-mean-field-renormalization.md), RM27--RM32, and [mean-coordinate-sufficiency.md](mean-coordinate-sufficiency.md): scope of the actual scalar recursion and complementary magnetic source reconstruction.

The packing, entropy-density/free-energy identification, range inversion, and plug-in entropy lower bounds are derived in this note. No external theorem beyond the listed established inputs is needed: all new entropy steps use finite chain rules, product factorization, convexity, and elementary finite-range boundary comparisons.

