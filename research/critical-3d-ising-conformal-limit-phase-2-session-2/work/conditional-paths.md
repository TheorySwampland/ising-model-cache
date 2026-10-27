# Actual conditional locality through a two-replica cluster measure

Date: 2026-10-27. Exploration of CF26/CL16. The root-cluster uniform-integrability estimate identified below remains open. All identities and bounds in Sections 1--6 hold in the exact finite torus; no infinite full-record posterior limit is assumed. The final conformal-limit problem is unchanged.

## 0. Results

The exact dimer conditional model has fields of both signs. Duplicating its spins removes those fields from a suitable disagreement variable. This gives:

* an exact representation of the averaged absolute conditional covariance as twice a connection probability in a specified mixture of zero-field FK measures;
* equivalence of CF26 to uniform integrability of one rooted disagreement-cluster size;
* a Gaussian occupancy bound for the largest cluster intersection with any deterministic set;
* an explicit weighted-path sufficient criterion, including the precise conditional overlap probabilities it needs;
* a concrete failure of Ising moment-structure closure: the actual one-site disagreement variable has a strictly **positive** fourth cumulant and fails the Lee--Yang imaginary-zero property.

The last point matters if Gaussian/Wick or Lee--Yang estimates from the original Ising field are proposed for the averaged eliminated field. The original field's own Lee--Yang statements are unaffected. The exact mixture contains an inverse conditional partition function, so it is not obtained simply by sampling two independent original Ising configurations and conditioning their records to match.

## 1. Exact finite model and duplication

Use the finite system of CL1: coarse torus T_L=(Z/LZ)^3, even L>=4; fine torus with side lengths (2L,L,L); zero field and nearest-neighbor coupling beta>0. In particular beta may be the original infinite-lattice beta_c. The retained q, eliminated p, and staggered tau=(-1)^(z_1)p are exactly those of CF1--CF4. Let A=A(q)={z:q_z=0} and let nu(q) be the actual retained marginal.

For S contained in the coarse torus write

\[
Z_S(K,g)=\sum_{\xi\in\{-1,1\}^S}
 \exp\left(\sum_{e=\{z,w\}\subset S}K_e\xi_z\xi_w
                  +\sum_{z\in S}g_z\xi_z\right).
\tag{CP1}
\]

Empty partition functions are one. The conditional law pi^q of tau on A has edge couplings J_e=beta in direction 1 and J_e=2 beta in directions 2,3, with

\[
h_z(q)=\beta(-1)^{z_1}(q_{z-e_1}-q_{z+e_1}).
\]

All restrictions to an induced subgraph retain these same edge and field values. Inactive tau variables are zero.

Given q, sample tau and tau' independently from pi^q, and define

\[
\delta_z=\frac{\tau_z-\tau'_z}{2},\qquad
\eta_z=\frac{\tau_z+\tau'_z}{2},\qquad
\mathcal D=\{z\in A:\tau_z\ne\tau'_z\}.
\tag{CP2}
\]

On D, delta is a plus/minus spin and eta is zero. On A\D their roles are reversed. The identity

\[
\tau_z\tau_w+\tau'_z\tau'_w
 =2\delta_z\delta_w+2\eta_z\eta_w,
\qquad h_z(\tau_z+\tau'_z)=2h_z\eta_z
\tag{CP3}
\]

has no cross term. Consequently, conditional on q and D,

\[
\boxed{
 \delta|_{\mathcal D}\sim\text{zero-field Ising on }\mathcal D
       \text{ with couplings }2J,
 \quad
 \eta|_{A\setminus\mathcal D}\sim\text{Ising}(2J,2h),
}
\tag{CP4}
\]

and these two conditional laws are independent. This removes the signed-field difficulty without replacing h by its absolute value or assuming a covariance comparison for arbitrary signed fields.

The exact distribution of the disagreement set is

\[
\Pr(\mathcal D=D\mid q)
 =\frac{Z_D(2J,0)Z_{A\setminus D}(2J,2h)}{Z_A(J,h)^2}.
\tag{CP5}
\]

Indeed the map (tau,tau') to (D,delta,eta) is bijective, and summing (CP3) over delta and eta gives the numerator. In particular the sum of these numerators over D is exactly Z_A(J,h)^2.

## 2. The actual FK mixture and the normalization that must be retained

For the zero-field Ising model in (CP4), sample the free q=2 random-cluster measure on D, with edge parameters

\[
p_e=1-e^{-4J_e}.
\tag{CP6}
\]

Conditional on its bond configuration, give each open cluster an independent fair sign and set delta equal to that sign on the cluster. This is the usual finite Edwards--Sokal identity. It follows immediately by expanding each edge factor as

\[
e^{2J_e\delta_z\delta_w}
 =e^{-2J_e}\left[1+(e^{4J_e}-1)
                         \mathbf1_{\{\delta_z=\delta_w\}}\right]
\]

and summing spin assignments, which contributes two for each connected component, including isolated vertices.

Let P_L^rep denote the probability law that first samples q from nu, then D from (CP5), and then these FK bonds. A root absent from D has an empty cluster. Write C_z for its cluster, with this convention. Since

\[
\mathbb E[\delta_z\delta_w\mid q]
 =\tfrac12\operatorname{Cov}_{\pi^q}(\tau_z,\tau_w),
\]

the actual averaged conditional kernel of CL1 has the exact representation

\[
\boxed{
K_L(w-z)=2\mathbb P_L^{\rm rep}(w\in C_z).
}
\tag{CP7}
\]

This includes w=z: K_L(0)=2 Pr(z in D). It uses the fixed staggered sign from CF5 to identify K with the absolute conditional p-covariance.

The q,D marginal of the mixture is explicit. CF7 gives nu(q)=Z_fine^(-1)e^(beta E_q(q))Z_A(J,h), hence

\[
\boxed{
\mathbb P_L^{\rm rep}(q,D)
 =\frac{e^{\beta E_q(q)}}{Z_{\rm fine}}
   \frac{Z_D(2J,0)Z_{A\setminus D}(2J,2h)}{Z_A(J,h)}.
}
\tag{CP8}
\]

The denominator Z_A(J,h) is part of the actual law. It depends on the entire retained record and cannot be removed when averaging paths or clusters.

Equivalently, if original fine configurations sigma,sigma' have the same record q, their desired joint weight is

\[
\frac{\mu(\sigma)\mu(\sigma')}{\nu(q)}
 \mathbf1_{\{q(\sigma)=q(\sigma')\}}.
\tag{CP9}
\]

Its total mass is one. Conditioning two independent original samples only on equal records would instead weight records proportionally to nu(q)^2. That alternative measure does not compute K_L. Thus a local double-Ising Gibbs description cannot be assumed for (CP8) merely because each of its conditional fibers is familiar.

## 3. CF26 is exactly root-cluster uniform integrability

Let X_L=|C_0|, including X_L=0 when the root is absent. Equation CP7 and CF17 give

\[
\boxed{\mathbb E_L^{\rm rep}X_L
 =\tfrac12\sum_wK_L(w)\le\frac1{8\beta}.}
\tag{CP10}
\]

Write B_R for the coarse torus ball in shortest-representative sup norm and

\[
T_L(R)=\sum_{|w|_{L,\infty}>R}K_L(w)
      =2\mathbb E_L^{\rm rep}|C_0\setminus B_R|.
\tag{CP11}
\]

An open cluster is connected by nearest-neighbor edges. If it reaches outside B_R, it has more than R vertices. Therefore

\[
T_L(R)\le2\mathbb E_L^{\rm rep}
                 [X_L\mathbf1_{\{X_L>R\}}].
\tag{CP12}
\]

Conversely, on {X_L>2|B_R|}, at least half its vertices lie outside B_R, so

\[
\mathbb E_L^{\rm rep}
       [X_L\mathbf1_{\{X_L>2|B_R|\}}]\le T_L(R).
\tag{CP13}
\]

For fixed R the ball contains at most (2R+1)^3 sites. The finitely many sizes L<=4R cause no problem for uniform integrability, because their cluster sizes are bounded by (4R)^3. Combining CP12--CP13 with that observation proves

\[
\boxed{
\text{CF26}\quad\Longleftrightarrow\quad
\lim_{n\to\infty}\sup_{L\text{ even}}
 \mathbb E_L^{\rm rep}[X_L\mathbf1_{\{X_L>n\}}]=0.
}
\tag{CP14}
\]

This is equivalent to the Fourier modulus CL16, but gives a geometric scalar target. For example the stronger, still unproved estimate

\[
\sup_L\mathbb E_L^{\rm rep}X_L^{1+\epsilon}<\infty
\quad\text{for some }\epsilon>0
\tag{CP15}
\]

would give T_L(R)<=C R^(-epsilon). A de la Vallee Poussin bound with any superlinear increasing convex function would also suffice. The first-moment bound CP10 alone does not supply either condition.

## 4. A cluster occupancy estimate from the original Gaussian domination

There is a stronger available statement than a bound on K_L. For real coefficients t_z put F=sum_z t_z tau_z. CF14, applied to the signed coefficients (-1)^(z_1)t_z, gives

\[
\mathbb E_\mu e^{sF}\le
 \exp\left(\frac{s^2}{8\beta}\sum_z t_z^2\right).
\tag{CP16}
\]

For the replica difference, conditional independence and two applications of Cauchy--Schwarz give

\[
\begin{aligned}
\mathbb E_{\rm rep}e^{s\sum_z t_z\delta_z}
 &=\mathbb E_\nu\left[
       \pi^q(e^{sF/2})\pi^q(e^{-sF/2})\right]\\
 &\le\mathbb E_\nu
       \sqrt{\pi^q(e^{sF})\pi^q(e^{-sF})}\\
 &\le\sqrt{\mathbb E_\mu e^{sF}\mathbb E_\mu e^{-sF}}\\
 &\le\exp\left(\frac{s^2}{8\beta}\sum_z t_z^2\right).
\end{aligned}
\tag{CP17}
\]

The sharper variance coefficient follows separately from total variance:

\[
\operatorname{Var}_{\rm rep}\!\left(\sum_z t_z\delta_z\right)
 =\tfrac12\mathbb E_\nu\operatorname{Var}_{\pi^q}(F)
 \le\frac1{8\beta}\sum_z t_z^2.
\tag{CP18}
\]

After averaging the independent FK cluster colors, CP17 is the exact inequality

\[
\boxed{
\mathbb E_L^{\rm rep}
 \prod_{C}\cosh\left(s\sum_{z\in C}t_z\right)
 \le\exp\left(\frac{s^2}{8\beta}\sum_z t_z^2\right).
}
\tag{CP19}
\]

It is valid for arbitrary deterministic source coefficients, not only constant sources. Here the expectation is over q,D and bonds; the colors have already been integrated out.

### Theorem CP-A: Gaussian control of cluster occupancy

For every nonempty deterministic set B of coarse vertices and every m>0,

\[
\boxed{
\mathbb P_L^{\rm rep}
   \left(\max_C|C\cap B|\ge m\right)
 \le\min\left\{1,\,2\exp\left(-\frac{2\beta m^2}{|B|}\right)\right\}.
}
\tag{CP20}
\]

**Proof.** Take t=1_B. On the indicated event, the product in CP19 is at least cosh(sm), because all its other factors are at least one. Thus the probability is at most

\[
\frac{\exp(s^2|B|/(8\beta))}{\cosh(sm)}
 \le2\exp\left(\frac{s^2|B|}{8\beta}-sm\right).
\]

Choose s=4 beta m/|B|. This proves CP20. No union bound over clusters is required.

For a deterministic marked set S, the event that every vertex of S belongs to one open cluster satisfies

\[
\mathbb P_L^{\rm rep}(S\text{ lies in one cluster})
 \le2e^{-2\beta|S|}.
\tag{CP21}
\]

For the entire torus of N=L^3 sites, the largest cluster therefore has a tail bounded by 2 exp(-2 beta m^2/N). Equation CP18 also gives

\[
\mathbb E_L^{\rm rep}\sum_C|C|^2\le\frac N{8\beta}.
\tag{CP22}
\]

These bounds exclude a typical volume-order disagreement cluster. They do not by themselves prove CP14: the bound for a box of side R permits cluster mass of order R^(3/2), while nearest-neighbor connectivity across that box requires only order R vertices. A further estimate on the geometry and frequency of sparse long clusters is needed to close the argument. In particular CP20 must not be presented as a uniform exponential tail for X_L independent of L.

## 5. A weighted-path criterion with its exact overlap input

The zero-field high-temperature expansion on a fixed induced D gives

\[
\langle\delta_z\delta_w\rangle_{D,2J,0}
 \le\sum_{\substack{\gamma:z\to w\text{ self-avoiding}\\
                         V(\gamma)\subset D}}
                  \prod_{e\in\gamma}\tanh(2J_e).
\tag{CP23}
\]

This is valid at every beta in finite volume. An odd-boundary edge subset contains a simple z-to-w path. Remove a selected such path; the remaining edges have even boundary. Dropping the disjointness restriction bounds their weight sum by the full even partition sum, which cancels the denominator. Summing all paths only overcounts and gives CP23.

Average in the exact law of CP8 to obtain

\[
\boxed{
K_L(w-z)\le
 2\sum_{\gamma:z\to w\text{ self-avoiding}}
       \left(\prod_{e\in\gamma}\tanh(2J_e)\right)
       \mathbb P_L^{\rm rep}(V(\gamma)\subset\mathcal D).
}
\tag{CP24}
\]

Thus the environmental input can be specified without pretending independent site dilution. For a nonempty S contained in A(q), its exact conditional overlap probability is

\[
\begin{aligned}
\Pr(S\subset\mathcal D\mid q)
 &=\sum_{\xi\in\{-1,1\}^S}
        \pi^q(\tau_S=\xi)\pi^q(\tau_S=-\xi)\\
 &=2^{-|S|}\sum_{B\subset S}(-1)^{|B|}
                     \langle\tau_B\rangle_{\pi^q}^{2}.
\end{aligned}
\tag{CP25}
\]

It is zero if S is not contained in A. The second line follows by expanding product_(z in S)(1-tau_z tau'_z)/2. This is where all conditional spin-product moments enter. The terms of odd degree cannot be dropped when the conditional fields are nonzero.

Suppose one could prove, for all such torus paths, a uniform bound

\[
\mathbb P_L^{\rm rep}(V(\gamma)\subset\mathcal D)
 \le A\rho^{|V(\gamma)|}.
\tag{CP26}
\]

Put u=tanh(2 beta), v=tanh(4 beta). The positive nonbacktracking path-transfer matrix has Perron eigenvalue

\[
\lambda_\beta
 =\frac{u+3v+\sqrt{(u+3v)^2+20uv}}2.
\tag{CP27}
\]

To see this, group its positive eigenvector by the three coordinate directions and their equal signs. Its eigenvalue equation is 2u/(lambda+u)+4v/(lambda+v)=1. Weighted self-avoiding paths are bounded by weighted nonbacktracking paths, whose total weight at length n is at most C_beta lambda_beta^n. Hence

\[
\rho\lambda_\beta<1
 \quad\Longrightarrow\quad
\sup_{L>4R}T_L(R)\le C A\rho
                  (\rho\lambda_\beta)^R.
\tag{CP28}
\]

This is a valid sufficient criterion for the actual averaged locality problem. The hypothesis CP26 with such a rho is not proved here.

### The finite-energy estimate does not pay this criterion at criticality

For any probability distribution on the configurations of a nonempty S,

\[
\sum_\xi p(\xi)p(-\xi)\le\tfrac12.
\]

Pair xi with -xi and use 2ab<=(a+b)^2/2, then sum. Thus CP25 and CF12 supply only

\[
\mathbb P_L^{\rm rep}(S\subset\mathcal D)
 \le\tfrac12\Pr_\nu(S\subset A)
 \le\tfrac12r_+(\beta)^{|S|},\qquad
r_+(\beta)=\frac{\cosh(10\beta)}{e^{2\beta}+\cosh(10\beta)}.
\tag{CP29}
\]

The parameter r_+ does not satisfy CP28 at beta_c. The elementary nonbacktracking high-temperature bound for the original model gives beta_c>=atanh(1/5). Throughout that interval, r_+>=1/2 and v>=65/97, while lambda_beta>=3v by restricting paths to two transverse directions. Therefore

\[
r_+(\beta_c)\lambda_{\beta_c}
 \ge\frac{195}{194}>1.
\tag{CP30}
\]

For the assertion r_+>=1/2, use cosh(10 beta)>=e^(10 beta)/2 and e^(8 beta)>2 for beta>=atanh(1/5). The high-temperature bound uses at most six initial directions and five subsequent directions with edge weight tanh beta, so its convergent regime is 5 tanh beta<1. No numerical critical temperature is needed in CP30.

### Small one-site activity cannot be substituted for the path overlap

Even conditional on the positive-probability record q identically zero, the replicas are interacting. Their conditional means vanish and

\[
\Pr(z,w\in\mathcal D\mid q=0)
 =\tfrac14\left(1+
        \langle\tau_z\tau_w\rangle_{A,J,0}^{2}\right)>\tfrac14
\tag{CP31}
\]

for connected z,w. The two individual probabilities are one half. Thus product bounds for the disagreement indicators cannot be assumed even in this simplest fiber.

A fully averaged finite example has the same warning. Take two adjacent dimers forming a four-spin free square, all four original bonds of coupling beta, and use the same retained variable. Set y=e^(4 beta), Z=2y+12+2/y. Directly summing the four q-activity patterns gives

\[
p:=\Pr(1\in\mathcal D)=\Pr(2\in\mathcal D)=\frac{3+1/y}{Z},
\qquad
\Pr(1,2\in\mathcal D)=\frac{y^2+1}{y(y+1)Z},
\]

\[
\Pr(1,2\in\mathcal D)-p^2
 =\frac{(y-1)^2(2y^2+7y+1)}{y^2(y+1)Z^2}>0
 \qquad(\beta>0).
\tag{CP32}
\]

This example is only a finite nearest-neighbor comparison demonstrating failure of a general independence argument. It is not a counterexample to CF26 on the critical three-dimensional torus family.

## 6. The actual averaged residual law fails Ising moment closure

There is a particularly sharp obstruction to importing original-field moment technology into this replica field. At a fixed coarse site, let a_z=Pr_rep(delta_z!=0). Replica exchange makes delta_z symmetric, with values -1,0,1. Its activity is

\[
a_z=\tfrac12\mathbb E_\nu
       [\mathbf1_{\{z\in A\}}(1-m_z(q)^2)],
\qquad m_z(q)=\langle\tau_z\rangle_{\pi^q}.
\tag{CP33}
\]

Since the original zero-field nearest-neighbor correlation is nonnegative,

\[
0<a_z\le\tfrac12\Pr(q_z=0)
 =\tfrac14(1-\langle\sigma_{x_z^-}\sigma_{x_z^+}\rangle)
 \le\tfrac14.
\tag{CP34}
\]

Strict positivity holds in every finite volume at finite beta: an active record has positive probability and its conditional spin is not deterministic. Therefore

\[
\boxed{
\kappa_4(\delta_z)
 =a_z-3a_z^2=a_z(1-3a_z)>0.
}
\tag{CP35}
\]

In particular the original Ising one-test Wick inequality E X^4<=3(E X^2)^2 and a Gaussian mgf bound with the **exact variance** both fail for this actual averaged residual variable. This does not contradict the larger-proxy Gaussian domination CP17.

Its moment generating function is

\[
M_z(t)=1-a_z+a_z\cosh t.
\tag{CP36}
\]

It has no imaginary zeros, since M_z(i theta)>=1-2a_z>0, but it has the explicit off-axis zeros

\[
t=\pm\operatorname{arcosh}\frac{1-a_z}{a_z}
          +(2k+1)i\pi,\qquad k\in\mathbb Z.
\tag{CP37}
\]

Thus it fails the Lee--Yang pure-imaginary-zero property as well. This conclusion holds for the exact auxiliary variable at beta_c, not merely for a hypothetical covariance example. It places a concrete restriction on a proposed inductive class of effective measures: variance control is preserved here, while the original Ising moment/zero structure is not.

## 7. Next usable target and limits

The mixed conditional fields have now been removed in an exact auxiliary representation. The remaining locality issue is the uniform integrability CP14 of its rooted FK cluster size under the specific inverse-partition-weighted law CP8. A uniform extra cluster moment CP15 or the path-overlap criterion CP26--CP28 would suffice. The actual Gaussian occupancy estimate CP20 is available immediately and may be combined with a further bound on sparse long disagreement clusters.

Three shortcuts are now explicitly excluded:

* replacing the q,D law by an independently conditioned double-Ising law drops the factor in CP9;
* replacing the path overlap by a product of one-site disagreement probabilities ignores CP25 and the correlations in CP31--CP32;
* using the original field's Wick/Lee--Yang inequalities for the averaged residual conflicts with the actual one-site calculation CP35--CP37.

No uniform-integrability estimate, infinite-posterior transfer, higher connected response bound, or second-step RG closure is claimed. The new outcome is a concrete exact graphical object, a scalar equivalent target, and an additional occupancy estimate that uses the original exponential Gaussian domination beyond its covariance consequence.

## Sources and work record

* Read root AGENTS.md, this unit's complete ENTRY.md and input/problem.md, and the complete current conditional-fluctuation.md and conditional-locality.md. No independent review task was assigned and no frozen source was modified.
* [conditional-fluctuation.md](conditional-fluctuation.md), CF1--CF17: actual dimer conditional specification, Gaussian domination, and finite-energy bound. [conditional-locality.md](conditional-locality.md), CL1--CL16: precise compatible finite system and existing locality target.
* R. G. Edwards and A. D. Sokal, *Generalization of the Fortuin--Kasteleyn--Swendsen--Wang representation and Monte Carlo algorithm*, Phys. Rev. D 38 (1988), 2009--2012, [doi:10.1103/PhysRevD.38.2009](https://doi.org/10.1103/PhysRevD.38.2009). The finite coloring identity needed here is reproduced in Section 2.
* J. Froehlich, B. Simon, T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking* (1976), [author-hosted PDF](https://math.caltech.edu/SimonPapers/65.pdf), as used and normalized in CF13--CF14. CP17--CP22 are consequences derived here.

All new deductions are finite algebra, probability identities, or displayed inequalities. No simulation, formal verification, or claim of literature novelty is made.
