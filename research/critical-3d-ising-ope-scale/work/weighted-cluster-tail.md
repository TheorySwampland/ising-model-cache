# An exponential tail bound in the actual weighted cluster response

Status: a proved uniform-integrability estimate for the complete native response under the actual remote-pair weights and throughout the finite tilt interval. Large far-cluster square mass and large near conditional variance can be removed with an error \(C\rho^{-3}e^{-L/4}\), independent of the critical radius. The proof needs no variance bound for the surface-supported exit source. It does not prove a positive response on the retained configurations or the floor in (BT27).

The state, source, and geometry are those of [tilt-binder-transfer](tilt-binder-transfer.md): the infinite-volume free nearest-neighbor state at the exact \(\beta_c\), the same smooth positive unit-mass \(M=M_R\), a fixed admitted \(\rho>0\), a uniform inner cell of side \(r=\rho R\), and its threefold buffer. All input from the earlier backend stays pinned. No new backend result is used.

## 1. Sum the actual remote pairs before estimating

Write
\[
v=\langle M^2\rangle_0,\qquad
s=\lambda/v,\qquad 0<\lambda\le1/4,
\qquad d\mu_u\propto e^{uM^2/2}d\mu_0
\quad(0\le u\le s).
\tag{WT1}
\]
The frozen sources are
\[
U=\sum_{x\in\tau}\frac{\mu_x}{F_x}\sigma_x,
\qquad W=\sum_{z\in\partial_{\rm out}\Omega}
\frac{\omega_z}{F_z}\sigma_z,
\qquad D=W-U,
\qquad \mu_x=r^{-3}{\bf1}_{\{x\in\tau\}},
\tag{WT2}
\]
where \(\omega\) is the original native exit law. Thus
\(\langle UM\rangle_0=\langle WM\rangle_0=1\). Neither coefficients nor exit law change with \(u\).

Let \(\phi_u\) be the FK law of the actual tilted Ising model, including its remote pair couplings \(u w_aw_b\). For an FK cluster \(C\), let \(m_C\) be its total \(M\)-coefficient and \(X_C\) its total coefficient from a linear source \(X\). Define
\[
\begin{split}
A_{XY}&=\sum_CX_CY_C,\qquad S=\sum_Cm_C^2,\\
K_{XY}&=\sum_CX_CY_Cm_C^2,\\
J_{XY}&=A_{XM}A_{YM}-K_{XY}
       =\sum_{C\ne C'}X_Cm_CY_{C'}m_{C'}.
\end{split}
\tag{WT3}
\]
For positive \(X,Y\), all four displayed quantities are nonnegative. Write
\(v_u=\langle M^2\rangle_u=E_{\phi_u}S\).

Summing the exact remote-edge identity (TC4) of [thick-block-cluster-test](thick-block-cluster-test.md) over all original \(w_aw_b\) gives
\[
\frac{d}{du}\langle XY\rangle_u
=\frac12\operatorname{Cov}_{\phi_u}(A_{XY},S)
  +E_{\phi_u}J_{XY}.
\tag{WT4}
\]
Indeed \(\sum_{a<b}w_aw_b{\bf1}_{\{a\leftrightarrow b\}}
=(S-\sum_aw_a^2)/2\), and its last term is deterministic. The direct joining sum is exactly \(J_{XY}\); no extra factor two occurs.

Introduce the uncentered positive conditional moment
\[
H_{XY}=A_{XY}S+2J_{XY}
       =E_\varepsilon[XYM^2\mid\omega],
\tag{WT5}
\]
where the cluster signs \(\varepsilon\) are independent fair signs. To verify the formula, first pair the two signs belonging to \(X,Y\) within one cluster. The remaining nonzero possibilities put one magnetic sign in each of their two distinct clusters, with two orders for those magnetic slots. Repeated site labels and source overlaps are included.

The full centered score is therefore
\[
\mathcal R_{XY}(u,\omega)
=\frac12\bigl(H_{XY}-v_uA_{XY}\bigr)
=\frac12A_{XY}(S-v_u)+J_{XY},
\tag{WT6}
\]
and the actual complete response is
\[
\boxed{\quad
\mathcal T_\lambda
=\frac1s\int_0^s E_{\phi_u}
\bigl[\mathcal R_{WU}-\mathcal R_{UU}\bigr]\,du.
\quad}
\tag{WT7}
\]
Both direct joining and reweighting remain in this formula. The centering \(v_u\) always refers to the full actual law at \(u\).

## 2. The needed exit moment has a volume budget

Set
\[
g=(1-\lambda)^{-1},\qquad
K=\max\{1,\ v\langle U^2\rangle_0,
                \ v\langle WU\rangle_0\},
\qquad K'=K+\lambda g.
\tag{WT8}
\]
The existing critical SQ comparisons give \(F_x,F_z\asymp h_R\),
\(v\asymp h_R\), and \(\chi(CR)\le C'R^3h_R\), within the pinned record margins. The familiar volume estimate gives
\(v\langle U^2\rangle_0\le C\rho^{-3}\).

The mixed exit moment has the same bound without estimating \(\langle W^2\rangle\). Since \(\sum_z\omega_z=1\) and, for each exit vertex \(z\), all displacements \(x-z\), \(x\in\tau\), lie in a ball of radius \(Cr\),
\[
\begin{split}
v\langle WU\rangle_0
&=v\sum_z\omega_z\sum_{x\in\tau}
\frac{G(z-x)}{r^3F_zF_x}\\
&\le\frac C{r^3h_R}\sum_z\omega_z
  \sum_{x\in\tau}G(z-x)\\
&\le\frac{C\chi(Cr)}{r^3h_R}
\le C\rho^{-3}.
\end{split}
\tag{WT9}
\]
Thus
\[
\boxed{\qquad K,K'\le C\rho^{-3}.\qquad}
\tag{WT10}
\]
The constants can depend on the fixed source shapes and pinned SQ margins, but not on \(R\) or the cell. There is no pointwise harmonic-measure bound, replacement of the exit source by a volume source, or surface variance in this estimate.

The finite-tilt comparison [quadratic-tilt-response, (Q4)](quadratic-tilt-response.md) gives, uniformly in \(u\in[0,s]\),
\[
v_u\le gv,\qquad
F_U(u):=\langle UM\rangle_u\le g,\qquad
F_W(u):=\langle WM\rangle_u\le g,
\tag{WT11}
\]
\[
a_u:=\langle U^2\rangle_u\le K'/v,
\qquad b_u:=\langle WU\rangle_u\le K'/v.
\tag{WT12}
\]
The addition \(\lambda g\) in \(K'\) pays the full finite perturbation, not a Taylor approximation.

## 3. Conditional GKS controls every weighted mass moment

On a fixed FK configuration, the cluster-sign law is a zero-field independent-spin law. For polynomials with nonnegative spin-monomial coefficients it obeys GKS. This can be checked directly: the expectation of a cluster-sign monomial is one if each sign occurs an even number of times, and zero otherwise. If the two separate expectations are one, the expectation of their product is one; in all other cases their product of expectations is zero. Expanding with nonnegative coefficients proves the covariance inequality.

For \((X,Y)=(U,U)\) or \((W,U)\), conditional GKS and conditional Jensen consequently give, for every integer \(k\ge0\),
\[
\begin{split}
H_{XY}A_{UU}^k
&\le E_\varepsilon[XYU^{2k}M^2\mid\omega],\\
A_{XY}A_{UU}^k
&\le E_\varepsilon[XYU^{2k}\mid\omega],\\
H_{XY}S^k
&\le E_\varepsilon[XYM^{2k+2}\mid\omega],\\
A_{XY}S^k
&\le E_\varepsilon[XYM^{2k}\mid\omega].
\end{split}
\tag{WT13}
\]
For example, \(E_\varepsilon U^{2k}\ge(E_\varepsilon U^2)^k=A_{UU}^k\), and conditional GKS bounds the product of \(E_\varepsilon[XYM^2]\) with \(E_\varepsilon U^{2k}\) by their joint moment. All polynomials here have nonnegative monomial coefficients even when their values for a particular sign assignment are negative. Conditional GKS, rather than pointwise positivity of \(WU\), is the needed fact.

Define the dimensionless nonnegative variables
\[
P=\frac{vA_{UU}}{K'},\qquad Q=\frac{S}{gv}.
\tag{WT14}
\]
They are evaluated under each actual \(\phi_u\), with the same fixed normalizing constants. The moment estimate that will control the score is
\[
\boxed{\displaystyle
E_{\phi_u}\bigl[(H_{XY}+v_uA_{XY})\,\xi^k\bigr]
\le 2(2k+1)!!\bigl[gK'+(2k+2)g^2\bigr],
\quad \xi=P\text{ or }Q.
}
\tag{WT15}
\]
This is uniform over the tilt interval. Its proof uses only mixed spin moments containing at most one \(W\).

### The near-mass moment

For clarity, suppress the index \(u\) temporarily and write
\(a=\langle U^2\rangle\), \(b=\langle WU\rangle\),
\(f=\langle UM\rangle\), \(\widetilde f=\langle WM\rangle\), and \(v_u=\langle M^2\rangle\).
The positive-source recursive Gaussian inequality from [common-green-response, (C2)](common-green-response.md) gives
\[
\begin{split}
\langle U^{2k+2}M^2\rangle
&\le(2k+1)!!\bigl[v_u a^{k+1}+(2k+2)f^2a^k\bigr],\\
\langle WU^{2k+1}M^2\rangle
&\le(2k+1)!!\bigl[bv_u a^k
 +2k\,bf^2a^{k-1}+2\widetilde f f a^k\bigr],\\
\langle U^{2k+2}\rangle
&\le(2k+1)!!a^{k+1},\\
\langle WU^{2k+1}\rangle
&\le(2k+1)!!ba^k.
\end{split}
\tag{WT16}
\]
The term with factor \(2k\) is zero when \(k=0\), so no negative power is used then. In the second line, isolate the single \(W\) in Newman's recursion: it either pairs with one of the \(2k+1\) copies of \(U\) or with one of the two copies of \(M\). Expanding the remaining mixed Gaussian bound yields precisely its three terms. In particular no \(WW\) pairing, and hence no \(\operatorname{Var}W\), appears.

Multiply the first two bounds by \((v/K')^k\), use (WT11)–(WT12), and use (WT13). This bounds the term containing \(H_{XY}\) by
\((2k+1)!![gK'+(2k+2)g^2]\).
The last two bounds, multiplied also by \(v_u\), bound the term containing \(v_uA_{XY}\) by \((2k+1)!!gK'\). Their sum is bounded by the right side of (WT15). This proves the case \(\xi=P\).

### The far-mass moment

For either source pair let \(c_{XY}=\langle XY\rangle_u\) and
\(F_X=\langle XM\rangle_u\), \(F_Y=\langle YM\rangle_u\). Recursive Gaussian domination gives
\[
\langle XYM^{2k+2}\rangle_u
\le(2k+1)!!\bigl[c_{XY}v_u^{k+1}
                 +(2k+2)F_XF_Yv_u^k\bigr].
\tag{WT17}
\]
For \(k\ge1\),
\[
\langle XYM^{2k}\rangle_u
\le(2k-1)!!\bigl[c_{XY}v_u^k
                      +2kF_XF_Yv_u^{k-1}\bigr].
\tag{WT18}
\]
At \(k=0\) this moment is just \(c_{XY}\). Multiplying by \((gv)^{-k}\), using (WT11)–(WT12), and applying (WT13) bounds each of the \(H_{XY}\) and \(v_uA_{XY}\) terms by
\((2k+1)!![gK'+(2k+2)g^2]\).
For the latter term use \((2k-1)!!\le(2k+1)!!\) and \(2k\le2k+2\). This proves (WT15) for \(\xi=Q\), including the additional crossed pairings in (WT18).

## 4. Sum the moments and truncate under the actual tilted law

All terms in the following exponential series are nonnegative, so monotone convergence and (WT15) apply. The elementary sums are
\[
\sum_{k\ge0}\frac{(2k+1)!!}{k!}t^k=(1-2t)^{-3/2},
\]
\[
\sum_{k\ge0}\frac{(2k+1)!!(2k+2)}{k!}t^k
=2(1+t)(1-2t)^{-5/2}.
\]
At \(t=1/4\), they give the uniform weighted exponential moment
\[
\boxed{\displaystyle
E_{\phi_u}\bigl[(H_{XY}+v_uA_{XY})e^{\xi/4}\bigr]
\le4\sqrt2\,[gK'+5g^2],
\quad \xi=P\text{ or }Q.
}
\tag{WT19}
\]
This controls the response weight itself, not merely the probability of a large cluster event.

For \(L\ge0\), let
\[
\mathcal G_L=\{P\le L,\ Q\le L\},
\]
and define the truncated actual score by
\[
\mathcal T_\lambda^{\le L}
=\frac1s\int_0^s E_{\phi_u}
\left[\mathbf1_{\mathcal G_L}
\frac{H_{WU}-H_{UU}-v_u(A_{WU}-A_{UU})}{2}\right]du.
\tag{WT20}
\]
The centering \(v_u\) has not been conditioned on \(\mathcal G_L\), and the probability law has not been renormalized after truncation. Both changes would produce additional terms that are absent from the actual response.

For positive \(X,Y\), (WT6) gives
\(2|\mathcal R_{XY}|\le H_{XY}+v_uA_{XY}\).
The union bound for \(\{P>L\}\cup\{Q>L\}\), exponential Markov inequality weighted by these nonnegative quantities, and (WT19) therefore show
\[
\boxed{\displaystyle
\left|\mathcal T_\lambda-\mathcal T_\lambda^{\le L}\right|
\le8\sqrt2\,[gK'+5g^2]e^{-L/4}
\le C\rho^{-3}e^{-L/4}.
}
\tag{WT21}
\]
The first constant includes two cutoff variables, two source pairs, and the factor \(1/2\) in the score. The estimate is uniform in \(u\) before integration, so it applies to the actual complete finite tilt. It also holds after the prescribed uniform average over cells. Since taking a positive part is Lipschitz with constant one,
\[
\left|\overline{(\mathcal T_\lambda)_+}
-\overline{(\mathcal T_\lambda^{\le L})_+}\right|
\le C\rho^{-3}e^{-L/4}.
\tag{WT22}
\]

## 5. What this estimate removes, and what it leaves

At fixed \(\rho,\lambda\), any chosen error \(\epsilon>0\) is paid by one finite cutoff \(L\), independent of \(R\), with \(C\rho^{-3}e^{-L/4}\le\epsilon\). Equations (WT21)–(WT22) exclude an uncontrolled contribution from large \(S/v\) or large \(vA_{UU}\), with the actual remote-pair weights, gain normalization, and tilted FK laws all retained. This is stronger than a base-state probability estimate for a selected rare configuration. It does not require a new hypothesis about cluster tails.

The retained score in (WT20) is still signed. Only \(P,Q\) have been cut off; the exit source remains as its actual linear weight, with no pointwise bound on its cluster masses and no proved surface variance bound. The estimate does not compare the interior and exit masses on \(\mathcal G_L\), does not make its reweight term nonnegative, and does not show that its positive part has a positive average. The weighted comparison on this retained region remains necessary to obtain the lower floor in (BT27). A fixed cutoff also leaves the original far source and native exit law unchanged; it is not a replacement source geometry or a simultaneous scale dilation.

All finite-model moment inequalities used here are the GKS and Newman inputs already proved or cited in the unit. They pass to the free thermodynamic limit at fixed \(R,u\). More explicitly, finite-volume FK connectivity indicators converge under the free increasing-volume monotone coupling, and the finite sources make the fixed-order moments bounded. The nonnegative moment series then proves (WT19) in the limit as well. Frozen infinite-volume positive coefficients have finite-volume crossed gains at most one and \(v_\Lambda\le v\), so (WT11)–(WT12) also hold uniformly before taking that limit.

Exact criticality is used in (WT9)–(WT10): the pinned unbounded SQ windows provide the same gain and susceptibility normalization. The algebraic bound (WT21) before its last inequality holds at other temperatures with their actual value of \(K\). At fixed \(\beta<\beta_c\) and \(R\gg\xi(\beta)\), there is no critical uniform bound on that inverse-gain quantity and the original separated physical weight is cut off. Nothing here excludes the regime \(r,R\ll\xi(\beta)\). The original outer-envelope variance has not been replaced by \(\operatorname{Var}(U)\operatorname{Var}(M)\), and no ordered-state argument is used.
