# A conditional variance loss for a block with two exterior ports

Status: a proved field-comparison lemma, an entrywise monotonicity theorem for the mean conditional covariance of an arbitrary two-port block, and a nonnegative finite response for its symmetric native exit geometry. An exact four-port test identifies a failed extension step. No uniform positive critical many-port response or non-Gaussian subsequence is proved.

All spin systems below are actual zero-field ferromagnetic Ising laws unless an external field is explicitly specified. The classical finite-model inputs are [Kelly--Sherman's GKS inequalities](https://doi.org/10.1063/1.1664600) for nonnegative spin-monomial couplings, and [Fortuin--Kasteleyn--Ginibre, Proposition 1](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf) for association of a positive log-supermodular law on a finite distributive lattice. All partition-function comparisons and applications below are proved explicitly. No numerical conformal spectrum or assumed continuum field is used. The original source coefficients and native exit law stay frozen during the remote perturbation.

## 1. A field comparison proved by colored replicas

For a finite Ising graph with couplings \(J_{ij}\ge0\), let \(C_h(i,j)\) denote its spin covariance in field \(h\). Then
\[
\boxed{\qquad H_i\ge |h_i|\text{ for every }i
\quad\Longrightarrow\quad C_h(i,j)\ge C_H(i,j)\text{ for every }i,j.
\qquad}
\tag{CV1}
\]
This is entrywise comparison. No order of covariance matrices on arbitrary signed vectors is claimed. Positive linear combinations of the two spin indices are permitted.

### Vertex-set partition functions are log-supermodular

First fix nonnegative couplings \(K\) and fields \(q\), and define the ordinary unnormalized partition function \(Z_A(K,q)\) on the induced vertex set \(A\). For occupancy parameters \(r_i\in[0,1]\), use the normalized full-spin sum
\[
\mathscr Z(r)=2^{-|V|}\sum_\sigma
\exp\left\{\sum_{i<j}K_{ij}r_ir_j\sigma_i\sigma_j
+\sum_iq_ir_i\sigma_i\right\}.
\tag{CV2}
\]
Writing the exponent as \(\mathscr H_r\), for distinct \(i,j\) one has
\[
\partial_i\partial_j\log\mathscr Z
=K_{ij}\langle\sigma_i\sigma_j\rangle_r
+\operatorname{Cov}_r(\partial_i\mathscr H_r,\partial_j\mathscr H_r)\ge0.
\tag{CV3}
\]
Every \(\partial_i\mathscr H_r\) is a nonnegative linear combination of spin monomials, and the interpolating model has nonnegative fields and couplings. Both signs in (CV3) therefore follow from GKS, including repeated labels after cancelling spin squares. Integrating these mixed derivatives over coordinate rectangles proves supermodularity on the occupancy cube. At a vertex of that cube,
\[
\mathscr Z({\bf1}_A)=2^{-|A|}Z_A(K,q).
\]
The absent-spin factors thus add only the modular term \(|A|\log2\). Consequently
\[
Z_{A\cup B}Z_{A\cap B}\ge Z_AZ_B.
\tag{CV4}
\]

### The two colors have negatively correlated means

Take independent replicas \(\sigma\sim\mu_h\), \(\tau\sim\mu_H\), and set
\[
u=(\sigma+\tau)/2,\qquad v=(\tau-\sigma)/2.
\]
At each vertex exactly one of \(u_i,v_i\) is \(\pm1\), the other being zero. If \(A\) is the set carrying color \(u\), the doubled exponent is
\[
2\sum_{i<j}J_{ij}(u_iu_j+v_iv_j)
+\sum_i(h_i+H_i)u_i+\sum_i(H_i-h_i)v_i.
\tag{CV5}
\]
Both color fields are nonnegative. Given \(A\), the color systems are independent, with partition functions on \(A\) and \(A^c\). Hence
\[
\mathbb P(A)\ \propto\
Z_A(2J,h+H)Z_{A^c}(2J,H-h).
\tag{CV6}
\]
Equation (CV4) shows that this law is log-supermodular: taking complements merely interchanges union and intersection in its second factor. FKG therefore makes it associated.

The conditional mean \(f_i(A)=E[u_i\mid A]\) is increasing in \(A\). It is zero when \(i\notin A\), nonnegative when \(i\in A\), and adding vertices and their nonnegative incident couplings can only increase the existing magnetizations by GKS. Similarly \(g_j(A)=E[v_j\mid A]\) is decreasing in \(A\). Conditional independence then gives
\[
\operatorname{Cov}(u_i,v_j)
=\operatorname{Cov}(f_i(A),g_j(A))\le0.
\tag{CV7}
\]
Finally \(\sigma=u-v\), \(\tau=u+v\), so
\[
C_h(i,j)-C_H(i,j)
=-2\operatorname{Cov}(u_i,v_j)-2\operatorname{Cov}(v_i,u_j)\ge0.
\tag{CV8}
\]
This proves (CV1). It applies in particular to \(h=A-B\), \(H=A+B\) for any nonnegative field vectors \(A,B\), without applying a positive-field theorem at a mixed-sign field.

## 2. Mean conditional covariance decreases for any two-port block

Let \(\Omega\) be a finite connected block whose exterior vertex boundary is exactly \(\{a,b\}\). The internal graph may branch or have loops. The rest of the ferromagnetic graph is arbitrary. There is no external field. Let \(\mathscr F\) be all exterior spins, and put
\[
A_x=J_{xa}\ge0,\qquad B_x=J_{xb}\ge0\qquad(x\in\Omega).
\]
Conditioned on \(\mathscr F\), the block fields are \(\sigma_aA+\sigma_bB\). Global spin flip and (CV1) imply
\[
\Gamma^+_{ij}:=C_{A+B}(i,j)
\le \Gamma^-_{ij}:=C_{A-B}(i,j).
\tag{CV9}
\]
Thus, with the fixed entrywise nonnegative matrix \(D=\Gamma^- -\Gamma^+\),
\[
\operatorname{Cov}(\sigma_i,\sigma_j\mid\mathscr F)
=\frac{\Gamma^+_{ij}+\Gamma^-_{ij}}2-\frac{D_{ij}}2\sigma_a\sigma_b.
\tag{CV10}
\]
For every exterior ferromagnetic edge \(cd\), while internal and cross-boundary couplings are held fixed,
\[
\frac{\partial}{\partial J_{cd}}
E\bigl[\operatorname{Cov}(\sigma_i,\sigma_j\mid\mathscr F)\bigr]
=-\frac{D_{ij}}2\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)\le0.
\tag{CV11}
\]
The final sign is GKS in the actual full zero-field model. The edge need not be close to either port.

For a positive exterior linear source \(M\), the tilt \(e^{sM^2/2}\) only adds nonnegative exterior pair couplings. The function in (CV10) and its matrix \(D\) do not change. At every \(s\ge0\),
\[
\frac{d}{ds}E_s\bigl[\operatorname{Cov}(\sigma_i,\sigma_j\mid\mathscr F)\bigr]
=-\frac{D_{ij}}4\operatorname{Cov}_s(\sigma_a\sigma_b,M^2)\le0.
\tag{CV12}
\]
In particular, for any positive linear source \(U\) inside the block, let
\(v_+=\operatorname{Var}(U\mid\sigma_a=1,\sigma_b=1)\) and
\(v_-=\operatorname{Var}(U\mid\sigma_a=1,\sigma_b=-1)\).
Then \(v_-\ge v_+\), and
\[
\boxed{\quad
E_0\operatorname{Var}(U\mid\mathscr F)
-E_s\operatorname{Var}(U\mid\mathscr F)
=\frac{v_--v_+}{2}
\bigl[\langle\sigma_a\sigma_b\rangle_s-\langle\sigma_a\sigma_b\rangle_0\bigr]\ge0.
\quad}
\tag{CV13}
\]
Here \(v_\pm\) mean conditional variances at fixed port signs, not the variance in the mixture of the two globally flipped assignments. This distinction is essential when the conditional means are nonzero.

These finite-source identities pass to free thermodynamic limits at fixed \(\Omega,M,s\), since the conditional specification and all observables are bounded. No Gaussian-envelope restriction \(s\langle M^2\rangle<1\) is needed for (CV11)–(CV13).

## 3. The exact native response and the symmetric corollary

For an arbitrary block, let \(U\) be the original positive unit-gain source, \(W=U_{\rm out}\) its frozen native exit source, and
\[
V=E[U\mid\mathscr F],\qquad v=\operatorname{Var}(U\mid\mathscr F).
\]
The exterior tilt leaves \(V\) and \(v\) unchanged as functions. Conditioning gives the exact finite-response decomposition
\[
\boxed{\quad
\mathcal T_\lambda
=\frac{E_0v-E_sv}{s}
-\frac{E_s[(V-W)V]-E_0[(V-W)V]}s,
\qquad s=\lambda/\langle M^2\rangle_0.
\quad}
\tag{CV14}
\]
The second term has its displayed sign. It is a response of a nonlinear conditional mean; no DSS matrix sign or positive-source Binder bound is asserted for it.

There is a genuine native case in which this term vanishes. Suppose the **full graph and its entire coupling array** have an automorphism preserving \(\Omega\) while exchanging \(a,b\). Suppose also that the positive remote \(M\) and the uniform starting cell \(\tau\subset\Omega\) are invariant under that same automorphism. For the original gains \(F_x=\langle\sigma_xM\rangle_0\), this full-law symmetry makes \(F_a=F_b\) and the native walk equivariant. Its two exit probabilities are therefore each \(1/2\), so
\[
W=\frac{\sigma_a+\sigma_b}{2F_a}.
\]
The source \(U=|\tau|^{-1}\sum_{x\in\tau}\sigma_x/F_x\) is invariant and odd. Its conditional mean is an odd function of two signs, hence linear in them; port exchange makes its two coefficients equal. Its gain \(\langle VM\rangle=1\) fixes that coefficient. Consequently
\[
V=W=\frac{\sigma_a+\sigma_b}{2F_a},\qquad
\boxed{\quad \mathcal T_\lambda
=\frac{v_--v_+}{2s}
\bigl[\langle\sigma_a\sigma_b\rangle_s-\langle\sigma_a\sigma_b\rangle_0\bigr]\ge0.\quad}
\tag{CV15}
\]
This covers symmetric branching or loop blocks, not only a degree-two path. The remote source can be farther away than the ports; it is not replaced by a boundary readout. The corollary proves a sign, not an \(R\)-independent positive factor.

## 4. Conditioning the other port signs does not extend the theorem

For a many-port block, fixing the remaining port signs creates a mixed background field. The comparison needed after that conditioning is false. The following exact six-spin model isolates this failure while keeping the full averaged conclusion separate.

Take hidden spins \(x,y\) and four exterior ports \(a,b,c,d\), with only the five edges
\[
\tanh J_{xy}=1/3,\qquad
\tanh J_{xa}=\tanh J_{xc}=1/2,\qquad
\tanh J_{yb}=\tanh J_{yd}=2/3.
\tag{CV16}
\]
Let \(U=\sigma_x\), \(v=\operatorname{Var}(U\mid a,b,c,d)\). All original fields vanish. First fix \(c=-1,d=+1\). Exact summation of \(x,y\) gives
\[
E[v\mid a=b,c=-1,d=+1]=\frac9{13},\qquad
E[v\mid a=-b,c=-1,d=+1]=\frac{33}{49}.
\]
Wiring the remaining ports therefore increases the conditional-variance mean by
\[
\boxed{\frac9{13}-\frac{33}{49}=\frac{12}{637}>0.}
\tag{CV17}
\]
This is a counterexample to a pointwise-in-the-other-signs merge inequality. It is not a counterexample to the zero-field mean conditional-variance monotonicity with all exterior signs averaged.

Indeed, retain the actual zero-field distribution of \(c,d\). Let \(R_\pm=E[v\mid a=1,b=\pm1]\), \(T_\pm=\operatorname{Var}(U\mid a=1,b=\pm1)\), and \(W_\pm=\operatorname{Var}(E[U\mid a,b,c,d]\mid a=1,b=\pm1)\). The exact values are
\[
\begin{array}{c|cc}
&+&-\\\hline
R&31/65&435/637\\
T&231/400&231/256\\
W&523/5200&35787/163072
\end{array}
\]
and the total-variance identity gives
\[
R_+-R_-=(T_+-T_-)-(W_+-W_-)
=-\frac{2079}{6400}+\frac{484643}{4076800}
=-\frac{656}{3185}<0.
\tag{CV18}
\]
The absolute-field lemma controls the negative total-covariance difference. The nonlinear explained-mean difference has the same negative sign and is subtracted; it cancels part of the loss. Omitting it would give the wrong quantitative estimate. In this example the complete average is still favorable.

For a symbolic check of (CV17), replace the three edge parameters by \(j=uv,u,v\), respectively, with \(0<u,v<1\). With \(c=-1,d=+1\), the four unnormalized boundary weights divided by four, and the corresponding hidden means, are
\[
\begin{array}{c|c|c}
(a,b)&Z/4&E[\sigma_x\mid a,b,c=-1,d=+1]\\\hline
(+,+)&(1-u^2)(1+v^2)&2uv^2/(1+v^2)\\
(-,-)&(1+u^2)(1-v^2)&-2u/(1+u^2)\\
(+,-)&(1-u^2)(1-v^2)&0\\
(-,+)&1+u^2+v^2-3u^2v^2&-2u(1-u^2v^2)/(1+u^2+v^2-3u^2v^2)
\end{array}
\]
Weighted averaging of one minus the squared means gives the positive difference
\[
\frac{4u^4v^2(1-u^2)(1-v^2)}
{(1+u^2)(1+v^2)(1+u^2+v^2-3u^2v^2)}.
\tag{CV19}
\]
The last denominator factor is positive, for example by writing it as
\((1-u^2)(1+v^2)+2u^2(1-v^2)\).

This failed step also has a homogeneous induced nearest-neighbor realization at every finite positive \(\beta\). Set \(t=\tanh\beta\), \(u=t^2\), \(v=t\), \(j=t^3\). Use the length-three path from \(x=(0,0,0)\) to \(y=(3,0,0)\), length-two arms from \(x\) to \(a=(0,2,0)\), \(c=(0,-2,0)\), and length-one arms from \(y\) to \(b=(3,1,0)\), \(d=(3,-1,0)\). Include every intermediate vertex in the hidden block. This ten-vertex induced tree has no extra nearest-neighbor edges. Integrating the hidden degree-two vertices gives exactly the preceding parameters, and (CV19) becomes
\[
\frac{4t^{10}(1-t^2)}{(1+t^4)(1+2t^2+3t^4)}>0.
\tag{CV20}
\]
It remains a counterexample to the conditioned-other-signs step only. Taking its parameter equal to \(\beta_c(\mathbb Z^3)\) neither supplies the critical bulk state nor a positive normalized macroscopic weight.

## 5. What has been paid for the critical application

Equations (CV1), (CV11)–(CV13), and (CV15) are the proved new tools. They turn a two-port block's conditional covariance response into a signed, explicit exterior two-spin response. They apply at all temperatures and do not manufacture critical strictness from a universally nonnegative sign.

The separate [single-site thermal-variance theorem](thermal-variance-sign.md) proves the corresponding one-site sign with arbitrarily many exterior neighbors by a different conditional-observation argument. Its native Green contribution is explicitly bounded there by \(O(r^{-1})\); it does not supply the missing many-site conditional comparison in (CV14).

A three-dimensional buffered cube has many exterior ports. Neither the mean conditional-variance monotonicity for that many-port block nor control of the nonlinear term in (CV14) has been proved here. The countertest shows why conditioning the remaining signs does not reduce that problem to (CV9). The positive-coefficient Binder lemma in [tilt-binder-transfer](tilt-binder-transfer.md) applies to linear sources, so it cannot simply be applied to \(V-U_{\rm out}\).

This latter difficulty was also tested quantitatively. The connected homogeneous family in [conditional-mean-obstruction](conditional-mean-obstruction.md) has positive optimal regression equal to its actual uniform-start native exit, but its relative nonlinear conditional-mean error stays positive while its positive-envelope Binder quantity tends to zero. Its exact native response is zero. Thus smallness of that Binder quantity alone cannot supply the missing projection estimate as a general ferromagnetic fact. That family has no growing thick block and no admissible separated critical geometry; it does not settle the many-port critical question.

The fixed-source critical SQ comparisons remain the ones inherited from the pinned backend. They would pay the physical weight of a uniform positive native response, but no such many-port floor is supplied by this theorem. The earlier exact two-port path in [block-projection-response](block-projection-response.md) already shows that a favorable conditional-variance sign and an exact native boundary readout can have a vanishing strict-loss ratio and vanishing physical weight. At fixed subcritical temperature the separated crossed weight is cut off for \(R\gg\xi_\beta\); this does not exclude \(r,R\ll\xi_\beta\). No ordered-state argument is used.

Run `uv run python script/verify_conditional_loss.py` for independent rational spin-sum checks of the colored identity, its set association, the two-port covariance comparison and symmetric native corollary, and (CV17)–(CV20). The proof above establishes the general statements; finite enumeration checks their algebra and the counterexample.
