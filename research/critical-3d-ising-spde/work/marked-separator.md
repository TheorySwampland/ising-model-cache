# Four remote sources at a first hit of the separator

Author derivation, 2026-11-30. On the strict two-point records, two fixed remote sources can select the sites at which two other remote sources pay the Kramers curvature. Each selected site is the first point of a separating plane reached by a genuine spatial route between the two selecting sources. The normalization of every new path is bounded uniformly. Halving the cross-covariance needs between \(cR^3/\chi_R\) and \(CR^2\) new records in successively changed free graphs. In the original fixed graph, a single native root component can pay at most \(C(\chi_R/R^2)^2\) in expected deletion loss anywhere on this plane. The distinction yields an exact measurable remainder in the original four-point quantity.

## Reflected source pairs

Take the finite free cube \(\Gamma=Q_{MR}\), centered on the lattice plane \(\Sigma=\Gamma\cap\{x_1=0\}\), with \(M\) sufficiently large and fixed. For the reflection \(\theta\) through that plane, choose \(A\) on the left and \(B\) on the right at macroscopically distinct tangential locations, and set \(C=\theta A,\ D=\theta B\). Use fixed smooth nonnegative probes, with all four supports mutually separated and at a fixed positive macroscopic distance from \(\Sigma\). The coefficients use the same magnetic normalization at every step. The usual interior two-point legs on the strict records give \(c\le g_0=\mu_\Gamma(AB)\le C_0\). One may place the plane through the origin and use the variance of the problem's fixed probe whatever its location. [Finite-box legs and normalization](kinetic-separator.md)

For \(S\subset\Sigma\) write \(H=\Gamma\setminus S\) for the free induced graph and \(g(H)=\mu_H(AB)\). Every such graph retains the reflection pointwise on its remaining plane. Consequently
\[
                    \mu_H(CD)=g(H).
 \tag{1}
\]
For a remaining \(i\in\Sigma\), let \(\delta_H(i)=g(H)-g(H\setminus i)\) and let \(k_H(i)\) denote the signed fourth real-time Kramers derivative for \(A,B\) and the two local position readings at \(i\). In that experiment the kinetic graph is \(H\), with fresh equilibrium position, unit Maxwell momentum and a fixed admissible site coefficient \(s\). The cavity calculation gives \(c_s\delta_H(i)\le k_H(i)\le C_s\delta_H(i)\). We also use
\[
 0\le\delta_H(i)\le F_i^{A,H}F_i^{B,H}\le C h_R,\qquad
 F_i^{A,H}=\mu_H(\sigma_i A),\qquad h_R=\chi_R/R^3 .
 \tag{2}
\]
Indeed conditioning \(\sigma_i=+\) leaves the even product \(AB\) with its original mean and gives conditional means \(F_i^{A,H},F_i^{B,H}\). The resulting conditional covariance is at most \(g(H\setminus i)\) by GHS on that graph with the nonnegative fields from the pinned neighbor. Zero-field GKS gives the lower sign and bounds the individual legs by their original values, which are \(O(\sqrt{h_R})\) throughout the plane. The argument still applies in any intervening deleted graph as long as \(i\) is outside the source supports. [Kramers identities (1)–(4)](kinetic-separator.md)

## First hit by a real heat-bath record

At a stage with \(g(H)>g_0/2\), work with the physical zero-field rate-one spin heat bath on \(H\). There is a positive measure \(\mathcal P_H^{CD}\) with records consisting of two true continuations from a common old nonlinear update, one terminating at a magnetic endpoint of \(C\) and the other at an endpoint of \(D\). With \(T=c_1R^2\) and sufficiently small fixed \(c_1>0\), its mass satisfies
\[
              c_\beta g_0\le Z_H=\mathcal P_H^{CD}(1)\le C_\beta g_0 .
 \tag{3}
\]
Here is the construction and the uniformity needed when many plane sites are missing. Condition on the physical Poisson clock schedule through time zero. For an event \(e\) of age at least \(T\), let \(\Delta_e^F\) be the difference of the terminal means from forcing its site plus and minus, using the same future uniforms within each continuation and the actual incoming spin configuration. Given the clocks, the expected total \(\sum_{\operatorname{age}(e)\ge T}p_e(1-p_e)\Delta_e^C\Delta_e^D\) is the covariance of the two predictions based on marks up to \(-T\) and all clocks. After averaging the clocks it lies between \(g(H)-\sqrt{v^H_{T,C}v^H_{T,D}}\) and \(g(H)\), where \(v^H_{T,F}=\mu_H F^2-\mu_H[(P_T^HF)^2]\). The lower bound is conditional variance monotonicity and Cauchy–Schwarz. The upper follows by discarding the nonnegative chronological covariance increments in the recent interval.

Uniformly over these actual free subgraphs, \(v^H_{T,C}+v^H_{T,D}\le C[(1+T)/R^2]^{(3-p')/2}\), with the fixed record exponent \(p'<3/2\). In the spin-edge localization proof the only geometry entering this upper bound is the full-lattice susceptibility envelope on sets of diameter \(O(\ell)\) and the original squared coefficient norms \(O(1/\chi_R)\). Both upper bounds are preserved after site deletion by free domination and bounded degree. Thus the choice of \(c_1\) works until the stopping threshold in (1). Retain the actual local two-update pattern with nonzero mixed selector difference from the preceding graphical construction. Its two positive response weights retain a fixed fraction of the covariance sum, uniformly in the remaining graph. Every remaining site has a neighbor in this geometry. The constants in the construction use only the maximum degree and \(\beta_c\). [Uniform spin-edge estimate (3)–(4)](noise-chaos.md) · [True two-update mixed differences (11)–(12)](noise-coalescence.md)

To keep the endpoint information, sample the two paired futures independently conditional on their shared prestate and clock schedule. Expand each positive magnetic difference into terminal sites at which the two forced spins still produce different outputs. Trace a disagreement backwards from each selected endpoint to \(e\). At a preceding spin update that creates a different output in the two runs, some neighboring input disagreed just before that update. Choose the first such neighbor in a fixed lattice ordering and continue back through its most recent update. Between events keep the currently traced discrepancy. On the finite time interval in a finite graph the trace terminates at the original forced discrepancy. Joining the two branches gives an actual connected lattice route from \(C\) to \(D\). The older event in the nonlinear input pair certifies the mixed difference at \(e\). The route uses the active branch of that pair. Starting at the \(C\) endpoint, read the first visit of the joined route to \(\Sigma\). It exists since the endpoints lie on opposite sides. It is a remaining site \(i\) because both evolutions run entirely on \(H\). The time bound in (3) applies to the common update \(e\). The first plane visit has the time dictated by the traced branches.

The same first-hit rule also accepts the ordinary local overdamped Langevin response bridge on \(H\). Its site sequence consists of nearest-neighbor steps and holds, and its \(C,D\) root weight has mass exactly \(\mu_H(CD)\). Equation (1) gives the same uniform normalization up to constants. This version uses one two-ended diffusion record and does not assert the two-update mark of the spin implementation. [Positive site sequence, equations (1)–(3)](visited-environment.md)

## Number of records and signed curvature

Start with \(H_0=\Gamma\). While \(g(H_{j-1})>g_0/2\), draw one new normalized record \(\mathcal P_{H_{j-1}}^{CD}/Z_{H_{j-1}}\), read its first plane site \(i_j\), measure \(k_{H_{j-1}}(i_j)\) and remove \(i_j\). Put \(S_j=\{i_1,\ldots,i_j\}\), \(H_j=\Gamma\setminus S_j\), and let \(\tau\) count the draws. Conditional on the graph at that stage each record is freshly prepared in its own equilibrium. The Kramers derivative is an equilibrium expectation on the same graph and can use separate kinetic samples. Neither the previous response environment nor its future trajectory is shared with the next stage. Counting path records does not bound the numerical cost of estimating an equilibrium derivative or sampling a path under its response weight.

For *every* resulting deletion order the last graph with all of \(\Sigma\) removed has zero cross-covariance. Thus the procedure stops, and
\[
\begin{split}
 \frac{g_0}{2}\le L_\Gamma(S_\tau):=g_0-g(H_\tau)
       &=\sum_{j\le\tau}\delta_{H_{j-1}}(i_j)
          \le\frac{g_0}{2}+C h_R,\\
 c_s L_\Gamma(S_\tau)
       &\le\sum_{j\le\tau}k_{H_{j-1}}(i_j)
          \le C_s L_\Gamma(S_\tau),\\
             c_\varphi/h_R&\le\tau\le|\Sigma|\le C_MR^2 .
\end{split}
\tag{4}
\]
The overshoot and lower bound on the number of draws follow from the single-site upper bound (2). The normalization \(1/Z_H\) in each draw is bounded by (3). This is an adaptive four-source experiment in which every charged site was physically reached before selection. The constant is the sum of expected kinetic curvatures over the chosen sites. It does not give an order-one single-draw curvature, and neither force identity nor reflection identifies the sum with the cumulant of an unchanged graph.

## Reusing one original record

There is an exact way to price this distinction for the fixed-graph four-point function. In \(\Gamma\), sample a single zero-field \(C,D\) root pair with weights \(c_xd_yG_\Gamma(x,y)/g_0\). Take one current with these two sources and one independent sourceless current, and let \(K\) be the entire root component in their union. For arbitrary \(U\subset\Gamma\) put \(L_\Gamma(U)=g_0-g(\Gamma\setminus U)\), retaining the original coefficients on the surviving vertices. The mixed deleted-domain and single-visit identities give
\[
 -\kappa_\Gamma(A,B,C,D)=2g_0\,\mathbb E L_\Gamma(K),\qquad
 \mathbb P(i\in K)=\frac{F_i^{C,\Gamma}F_i^{D,\Gamma}}{g_0}.
 \tag{5}
\]
The first identity is the mixed external-field derivative of the rooted deleted-domain formula. The second follows from switching the single visited vertex, equivalently by polarizing the positive-source single-visit identity. This original single-record test has the same physical endpoints as the selector. [Mixed deletion identity (2)](crossed-noise.md) · [Root single-visit formula (3)](deletion-capacity.md)

Couple \(K\) and the adaptive order in *any* way with the specified marginals, including independence. To measure the part payable by this original root, replay the order with \(J_{j-1}=K\cap S_{j-1}\). Only when \(i_j\in K\) take its curvature on \(\Gamma\setminus J_{j-1}\) and actually remove it. These are measurable kinetic quantities on the replayed graphs. Their sum is bounded above and below by the fixed factors of (2) times the exact retained loss
\[
 L_\Gamma(K\cap S_\tau)=
 \sum_{j\le\tau}\mathbf1_{\{i_j\in K\}}\delta_{\Gamma\setminus J_{j-1}}(i_j)
               \le L_\Gamma(K).
 \tag{6}
\]
The graph in each summand is essential. Reusing the earlier value \(\delta_{H_{j-1}}(i_j)\) would also charge deletions absent from \(K\). Thus (5)–(6) give an actual measurable lower bound on the original mixed deficit in terms of the replayed curvatures.

Even optimal coupling cannot recover an order-one fraction by this rule. Indeed (2) holds for every order of deleting the entire trace \(K\cap\Sigma\), and (5) bounds each visit probability by \(C h_R\). It follows that
\[
\begin{split}
 0\le \mathbb E L_\Gamma(K\cap S_\tau)
 &\le \mathbb E L_\Gamma(K\cap\Sigma)
       \le C h_R\sum_{i\in\Sigma}\mathbb P(i\in K)
       \le C R^2h_R^2=C(\chi_R/R^2)^2,\\
 \eta_R&:=\frac{\mathbb E L_\Gamma(K\cap S_\tau)}
                   {\mathbb E L_\Gamma(S_\tau)}
       \le C_\varphi(\chi_R/R^2)^2 .
\end{split}
\tag{7}
\]
The bound tends to zero whenever the classical susceptibility amplitude vanishes, in particular under the unit's recorded logarithmic infrared estimate. Any likelihood bound that dominates the adaptive positive loss measure by this replayed positive loss measure must therefore cost at least \(c(R^2/\chi_R)^2\) in supremum norm, if such domination exists. With \(n\) original root components the expected loss on the union of their plane traces is at most \(Cn(\chi_R/R^2)^2\), even without independence. Likewise an intervening slab of \(w\) lattice layers costs at most \(Cw(\chi_R/R^2)^2\), as long as every layer stays a fixed macroscopic distance from the four sources. This follows by the same site count and single-visit bound; fixed multiples of \(R\) permit the uniform leg upper estimate in the slab. An order-one one-root deletion effect supported there requires \(w\gtrsim(R^2/\chi_R)^2\). This necessary thickness does not give a sufficient effect. [Classical susceptibility amplitude estimate](coulomb-rate.md)

For clarity the exact unused part of the original observable in (5) is
\[
 \frac{-\kappa_\Gamma(A,B,C,D)}{2g_0}
 =\eta_R\,\mathbb E L_\Gamma(S_\tau)+
   \mathbb E\!\left[g(\Gamma\setminus(K\cap S_\tau))
                         -g(\Gamma\setminus K)\right].
 \tag{8}
\]
Both terms are nonnegative and can be measured with a single original root and free-graph two-point functions. One may replace \(S_\tau\) by the entire \(\Sigma\) in the two deletion sets to isolate what comes from sites off the plane. When \(\chi_R/R^2\to0\), the original mixed deficit has a positive upper limit along the selected records exactly when the latter whole-plane residual does. This bound concerns deletion by one original current root. A signed moving-time force on a single unresected Langevin bridge has the existing score formula, and a lower bound for that time-dependent score would require additional information. The adaptive curvature experiment establishes (4) and pays the explicit reuse loss (7). [Fixed-graph Langevin score and endpoint projection](crossed-noise.md)
