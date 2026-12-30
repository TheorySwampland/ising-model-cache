# A local effective law and a local nonlinear predictor on sparse point records

Date: 2026-10-28 (America/Los_Angeles). Twelfth exploration batch, starting from main `c57b8aa9f61e0632805d176b9c71d14f48c480ec`. The complete unit `ENTRY.md` was reread. This is an author-level forward derivation, not an independent mathematical review or a priority claim.

## 1. Result and source boundary

The preceding batch preserved the complete nonlinear source response on a sparse point record, but did not give a uniform local backward kernel on its connected complement. The present result supplies that missing locality once the companion [periodic-perforation mass theorem](normalization-10.md) is applied. Connectedness of the unobserved graph does not prevent a mass gap.

Fix an integer spacing \(m\ge2\), write
\[
Q_m=(m\mathbb Z)^3,\qquad H_m=\mathbb Z^3\setminus Q_m,
\]
and let \(\nu_m\) be the actual \(Q_m\)-marginal of the prescribed critical free Ising state. The only new geometric input used in this note is the companion theorem
\[
G_{H_m,0}(x,y)\le A_m e^{-a_m|x-y|},\qquad A_m<\infty,\quad a_m>0.
\tag{QL1}
\]
Here \(G_{H_m,0}\) is the zero-field free correlation on the original induced nearest-neighbor graph at the same \(\beta_c\). The companion proves the strict critical-temperature shift before applying quasitransitive sharpness. No polynomial estimate for \(A_m\), \(a_m^{-1}\), or the susceptibility is assumed here.

The completed companion draft was read in full: (PM2)--(PM16) provide the strict gap and exponential tail; (PM17)--(PM19) provide the public-DSS conditional covariance and signed-source Gaussian bounds. Its proof keeps all couplings in a compact positive band while applying the Aizenman--Grimmett local two-current comparison, and performs the final periodic deletion by Griffiths monotonicity. Its sharpness input is explicitly quasi-transitive. This is the precise provenance of (QL1); an arbitrary diluted-graph monotonicity theorem or a homogeneous infrared multiplier on the hidden graph is not substituted for it.

Under (QL1), the actual backward kernel exists uniquely for **every** point record and every real physical field. It is uniformly exponentially local in the record. The actual marginal \(\nu_m\) has an explicit absolutely summable effective interaction, with an exponential diameter norm for this fixed \(m\). The interaction may be strong; there is no mixing assertion for the retained law itself.

For a summable source \(X=\sum_xw_x\sigma_x\), the exact conditional predictor
\(M_m=E[X\mid\sigma|_{Q_m}]\) has a finite-range version \(M_m^{[r]}\), made from actual finite hidden-graph conditional means, satisfying
\[
\|M_m-M_m^{[r]}\|_\infty
\le C_m\|w\|_1e^{-c_mr}.
\tag{QL2}
\]
The zero-field version is odd under record spin reversal. A general bounded-perturbation lemma below then transfers the **entire real-strength compensated pressure**, and every complete \(2<p<4\) Mellin functional, from the true predictor to this genuinely local nonlinear observable. It does not assign a Lee--Yang representation to either predictor.

For sufficiently slowly increasing dyadic \(m=m(R)\to\infty\), one can choose \(r=r(R)=o(R)\) so that all of the following hold simultaneously: the point density tends to zero; the local effective-law approximation is accurate on every fixed macroscopic box; the source experiment has a uniformly local backward kernel; and the local predictor preserves the complete nonlinear pressure of the original positive broad source. The original pure-power normalization is unchanged. The rate in \(m\) is qualitative and is not substituted for the previously proved polynomial sparse-source window.

The adopted analytic inputs are public arbitrary-field covariance comparison in the exact scope of [interface-boundary-02.md](interface-boundary-02.md), and the original-source Gaussian bound and Lee--Yang lower envelope in [retained-response-10.md](retained-response-10.md), (WS28)--(WS31). For the explicit broad-profile application, the already attributed variance and Binder inputs are [normalization-09.md](normalization-09.md), (SP9), (SP27). The conditional-pressure compensation T28 of [normalization-05.md](normalization-05.md) is used with its hypotheses verified below. Sections 3--6 of normalization-09 and Section 9 of retained-response-10 were read for this continuation. The uniform conditional theorem here does not follow from their averaged reverse-entropy estimate; it uses the distinct mass input (QL1).

The earlier film construction in [interface-boundary-03.md](interface-boundary-03.md), read in full, supplies a useful finite-graph pattern for the locality argument. Its high-temperature film constants are not assigned to \(H_m\). The constants in the present note are new fixed-\(m\) constants obtained from (QL1), and may deteriorate arbitrarily fast with \(m\).

## 2. The actual hidden kernel at every record

Let \(\eta\in\{-1,1\}^{Q_m}\). Conditional on this record, the hidden spins have the original couplings on \(H_m\), and fields
\[
b_x(\eta)+h_x,
\qquad b_x(\eta)=\beta_c\sum_{q\in Q_m:q\sim x}\eta_q,
\quad x\in H_m.
\tag{QL3}
\]
The physical fields \(h_x\) can have either sign. Each individual \(h_x\) is finite; bounded fields already cover all applications below.

Finite-volume GKS comparison and (QL1) dominate the hidden free zero-field correlations in every finite induced domain. Ding--Song--Sun then bounds every connected covariance, for arbitrary real fields and arbitrary fixed boundary records, by the same zero-field kernel. In particular there are constants \(C_m,c_m>0\) and \(\chi_m<\infty\) such that
\[
\begin{split}
0\le C_{\eta,h}^{\Lambda}(x,y)&\le G_{H_m,0}(x,y),\\
\sup_x\sum_yG_{H_m,0}(x,y)&\le\chi_m,\\
\sup_x\sum_{|y-x|\ge r}G_{H_m,0}(x,y)&\le C_me^{-c_mr}.
\end{split}
\tag{QL4}
\]
The last estimate follows from (QL1) by counting three-dimensional shells and reducing the exponent, if necessary. Constants will be enlarged finitely many times below.

Changing one exterior hidden spin changes the fields on at most six hidden sites by at most \(2\beta_c\). Interpolation in those fields bounds the change of a hidden mean by the corresponding sum of the covariance majorant in (QL4). Apply this to the plus and minus hidden boundary conditions outside a growing domain. For every fixed interior site the difference tends to zero exponentially with the distance to that boundary. Monotone coupling then gives a unique infinite hidden Gibbs law
\[
\kappa_{m,h}^{\eta}(d\sigma_{H_m})
\tag{QL5}
\]
for every \(\eta\), uniformly in the signs and values of the physical fields. This argument does not demand a small Dobrushin row sum.

Every regular conditional law of the original full state given its point record satisfies the hidden DLR equations almost surely. Uniqueness identifies it with (QL5). Thus this construction is a version of the **actual** backward kernel, extended continuously to all records, rather than a separately chosen replacement law.

For a finite hidden set \(A\), let records \(\eta,\eta'\) agree at all points at distance less than \(r\) from \(A\). Bracket their induced fields by the coordinatewise minimum and maximum and use a monotone coupling between the corresponding hidden laws. The probability of a disagreement at \(x\) is one half of the difference of its two means. Field interpolation, (QL4), and a union bound therefore give
\[
\left\|\kappa_{m,h}^{\eta}|_A-
             \kappa_{m,h}^{\eta'}|_A\right\|_{\rm TV}
\le \min\{1,C_m|A|e^{-c_mr}\}.
\tag{QL6}
\]
The convention for total variation is supremum over events. The same proof compares (QL5), on \(A\), with the finite hidden domain containing the radius-\(r\) neighborhood of \(A\), endowed with its actual record fields and a free hidden boundary. Uniformity in every record is essential here; no probability of a favorable record appears.

For every real finitely supported hidden coefficient vector \(z\), the entrywise majorant and Schur's bound give
\[
\operatorname{Var}_{\kappa_{m,h}^{\eta}}
           \left(\sum_xz_x\sigma_x\right)
\le \sum_{x,y}|z_x||z_y|G_{H_m,0}(x,y)
\le\chi_m\sum_xz_x^2.
\tag{QL7}
\]
Apply this at fields \(h+uz\), and integrate the logarithmic moment generating function twice. The centered result is
\[
E_{\kappa_{m,h}^{\eta}}
\exp\left\{u\left(\sum_xz_x\sigma_x-
                     E_{\kappa_{m,h}^{\eta}}\sum_xz_x\sigma_x\right)\right\}
\le \exp\{\chi_m u^2\|z\|_2^2/2\},
\qquad u\in\mathbb R.
\tag{QL8}
\]
Summable coefficients follow by truncation. This signed-source statement uses the absolute-value Schur estimate in (QL7), not an entrywise-to-Loewner upgrade of DSS.

## 3. The retained specification and an explicit local action

### 3.1 Actual single-site conditional odds

Because \(m\ge2\), no two points of \(Q_m\) are nearest neighbors. Fix all retained spins except one point \(q\). Let \(\kappa^{\eta,u}_{m,h}\) denote the hidden law with the six fields created by \(q\) set to \(\beta_cu\), \(-1\le u\le1\), while every other point record is held fixed. The conditional log odds of the actual retained spin are
\[
\boxed{
\ell_{q,h}(\eta)=
\log\frac{\nu_{m,h}(\eta_q=+1\mid\eta_{Q_m\setminus\{q\}})}
              {\nu_{m,h}(\eta_q=-1\mid\eta_{Q_m\setminus\{q\}})}
=2h_q+\beta_c\int_{-1}^{1}
          \sum_{x\sim q}E_{\kappa_{m,h}^{\eta,u}}\sigma_x\,du.
}
\tag{QL9}
\]
The equality follows first by taking the ratio of two finite hidden partition functions and integrating their logarithmic derivative in \(u\). Hidden uniqueness and (QL6) pass it to the infinite specification. In particular,
\[
|\ell_{q,h}(\eta)-2h_q|\le12\beta_c.
\tag{QL10}
\]
There is consequently a uniform finite-energy bound at bounded physical fields. The exact conditional probability depends continuously on every record.

In this formula \(\nu_{m,h}\) denotes the retained marginal of a full Gibbs state at the stated fields; the specification is independent of which such full state is considered. The applications here use either the prescribed zero-field state, its summable-source tilt, or a specified finite free-volume law. The notation does not choose an additional infinite-volume state at an arbitrary inhomogeneous field.

Let \(\ell_{q,h}^{[r]}\) be (QL9) computed in the finite hidden ball of radius \(r\) around \(q\), with its actual inside record fields and free hidden boundary. This is a specified finite Ising calculation. Enlarging \(C_m\) and changing \(r\) by an immaterial fixed number yields
\[
\|\ell_{q,h}-\ell_{q,h}^{[r]}\|_\infty
\le C_me^{-c_mr}.
\tag{QL11}
\]
The approximation is uniform over physical fields as well as point records. It depends only on points within radius \(r+1\) of \(q\). No consistency is claimed for the collection of truncated single-site odds by itself; the next construction gives consistent finite-range probability laws.

### 3.2 Exact finite action and consistent truncation

Work first in a finite induced full-spin domain \(D\), with its original free exterior boundary, and retain \(Q_D=Q_m\cap D\). The same construction applies with any fixed full-spin exterior condition. Order \(Q_D\) lexicographically as \(q_1,\ldots,q_N\), and use the all-plus record as a reference. For a record \(\eta\), put
\[
u_{q_i,D,h}(\eta)=
-\mathbf1_{\{\eta_{q_i}=-1\}}\,
\ell_{q_i,D,h}
       (\eta_{q_1},\ldots,\eta_{q_{i-1}},+_{q_{i+1}},\ldots,+_{q_N}).
\]
Successive single-spin flips give the exact identity
\[
\boxed{
\log\frac{\nu_{D,h}(\eta)}{\nu_{D,h}(+)}
=U_{D,h}(\eta):=\sum_{i=1}^Nu_{q_i,D,h}(\eta).
}
\tag{QL12}
\]
Here every log odds conditions on the **entire** remaining record. Unassigned future points are fixed to the reference value; they are not integrated into a larger hidden critical graph.

Replace each log odds in this formula by its finite hidden-ball value. The resulting function \(U_{D,h}^{[r]}\) is a sum of terms with record support diameter at most \(2r+2\), and defines a consistent finite probability law
\[
\nu_{D,h}^{[r]}(\eta)=
\frac{e^{U_{D,h}^{[r]}(\eta)}}{\sum_{\zeta}e^{U_{D,h}^{[r]}(\zeta)}}.
\]
Uniformly in \(D,h\),
\[
\|U_{D,h}-U_{D,h}^{[r]}\|_\infty
\le\epsilon_{D,m,r}:=C_mN e^{-c_mr}.
\tag{QL13}
\]
Hence, without an assumption on the retained correlations,
\[
\begin{split}
\left|\log\frac{d\nu_{D,h}}{d\nu_{D,h}^{[r]}}\right|
&\le2\epsilon_{D,m,r},\\
D(\nu_{D,h}\Vert\nu_{D,h}^{[r]}),\quad
D(\nu_{D,h}^{[r]}\Vert\nu_{D,h})
&\le2\epsilon_{D,m,r},\\
\|\nu_{D,h}-\nu_{D,h}^{[r]}\|_{\rm TV}
&\le\min\{1,e^{2\epsilon_{D,m,r}}-1\}.
\end{split}
\tag{QL14}
\]
For every common real observable \(F\), also
\[
\left|\log E_{\nu_{D,h}}e^F-
       \log E_{\nu_{D,h}^{[r]}}e^F\right|
\le2\epsilon_{D,m,r}.
\tag{QL15}
\]
This last assertion follows from the likelihood-ratio bound and is not inferred from total variation alone.

There is an equally important infinite-state version. Fix a finite retained window \(\Delta\subset Q_m\), condition on an arbitrary actual point record \(\xi\) on \(Q_m\setminus\Delta\), and order only the points of \(\Delta\). In (QL12), keep \(\xi\) fixed throughout the flips, and use the infinite hidden conditional odds (QL9). This is the exact action of \(\nu_m(\,\cdot\mid\xi)\) on \(\Delta\). Its localized version obeys (QL13)--(QL15), with \(N=|\Delta|\), uniformly in \(\xi\). It only reads the exterior record within distance \(r+1\) of \(\Delta\). Integrating both finite conditional laws against the same actual exterior marginal therefore also gives a TV approximation of the original infinite-state restriction to \(\Delta\). This integration keeps the actual exterior correlations; it does not replace them by a free boundary condition. The separately normalized finite conditional approximations are not asserted to form a mutually consistent specification as \(\Delta\) varies; the exact interaction (QL16)--(QL17) is the consistent infinite object.

At zero field, \(U_{D,0}(-\eta)=U_{D,0}(\eta)\), because the exact marginal is spin-flip symmetric and the two constant reference records have equal probability. Symmetrizing each approximate term, or the total approximate action, preserves locality and the error (QL13), and makes every retained interaction term even. The finite-range approximation need not inherit every FKG inequality of the exact marginal.

### 3.3 An absolutely summable infinite interaction

The preceding finite construction also specifies an infinite-volume potential. Use the translation-covariant lexicographic past on \(Q_m\), place the actual configuration on that past, and put the plus reference on its future. Formula (QL9) defines the infinite term \(u_{q,h}\). Its localized versions \(u_{q,h}^{[r]}\) satisfy (QL11). Decompose
\[
u_{q,h}=u_{q,h}^{[1]}+
\sum_{r\ge2}\bigl(u_{q,h}^{[r]}-u_{q,h}^{[r-1]}\bigr).
\tag{QL16}
\]
Each term has support in the retained ball of radius \(r+1\) about \(q\); each difference has norm at most \(C_me^{-c_m(r-1)}\). Terms with the same support may be combined. The one-point physical field is separated off.

For a given retained point \(p\), at most \(C(1+r/m)^3\) centers \(q\) have supports at level \(r\) containing \(p\). Therefore, for some \(\alpha_m>0\), the interaction obtained from (QL16) obeys
\[
\sup_{p\in Q_m}\sum_{A\ni p}
e^{\alpha_m\operatorname{diam}A}\|\Phi_{m,h;A}\|_\infty
<\infty
\tag{QL17}
\]
when the physical field is uniformly bounded. The part other than the separated one-point physical field has a bound uniform in that field. For example, any \(2\alpha_m<c_m\), with the radius-to-diameter constants absorbed, suffices.

For completeness, the potential really has the specified conditional odds. Fix one record point \(p\) and flip it. The change of every finite action (QL12) equals the exact conditional log odds. In its sum over centers, terms whose support does not reach \(p\) cancel; the remaining far-center contribution is bounded uniformly by an exponentially summable function of \(|q-p|\), from (QL11). Each fixed-center term converges along a free-volume exhaustion, by hidden uniqueness. Dominated convergence therefore identifies the infinite potential's flip energy with (QL9). Positive finite-energy specifications on binary spins are determined by these odds, so the actual retained law is Gibbs for this potential. Zero-field symmetrization gives an even version of the same interaction without increasing its norm.

Neither (QL17) nor its exponential tail says that the retained interaction is small. Criticality remains in its collective response. This distinction is the same one made for the earlier two-layer film, but it now applies to an isolated-point record with a connected hidden complement.

## 4. The exact source action and information experiment

Let \(w\in\ell^1(\mathbb Z^3)\), initially real, and write
\[
X=X_Q+X_H,\quad X_Q=\sum_{q\in Q_m}w_q\eta_q,
\quad M(\eta)=X_Q+E_{\kappa_{m,0}^{\eta}}X_H,
\quad D_m(w)=\chi_m\sum_{x\in H_m}w_x^2.
\tag{QL18}
\]
The quantity \(M\) is the true original conditional predictor. From (QL8),
\[
W_t(\eta):=\log E_{\kappa_{m,0}^{\eta}}
          e^{t(X_H-E_{\kappa_{m,0}^{\eta}}X_H)}
\quad\text{satisfies}\quad
0\le W_t(\eta)\le D_m(w)t^2/2
\tag{QL19}
\]
for every \(\eta\) and every real \(t\). This is the uniform-record bound that was not available in the preceding averaged point-record argument.

The actual retained marginal of the original source tilt is exactly
\[
\boxed{
\frac{d\nu_{tX}}{d\nu_m}(\eta)
=\frac{\exp\{\mathcal L_{t,w}(\eta)\}}
       {E_{\nu_m}\exp\{\mathcal L_{t,w}\}},
\quad
\mathcal L_{t,w}=tX_Q+
\log E_{\kappa_{m,0}^{\eta}}e^{tX_H}
=tM+W_t.
}
\tag{QL20}
\]
The conditional law given that record is \(\kappa_{m,tw}^{\eta}\). In particular, source-dependent reconstruction uses the actual field-dependent hidden kernel, while source-independent reconstruction uses \(\kappa_{m,0}^{\eta}\). They are different kernels.

The matched source derivative is
\[
\partial_t\mathcal L_{t,w}(\eta)
=X_Q+\sum_{x\in H_m}w_x
                     E_{\kappa_{m,tw}^{\eta}}\sigma_x,
\quad
0\le\partial_t^2\mathcal L_{t,w}(\eta)\le D_m(w).
\tag{QL21}
\]
This keeps the field dependence of the effective action rather than replacing it by its zero-field linear term. For a finite list of signed sources, the same argument gives the joint Hessian bound by \(\chi_m\) times their \(\ell^2\) Gram matrix.

The exponential-family remainder in each fixed hidden record gives, in both directions,
\[
D(\kappa_{m,tw}^{\eta}\Vert\kappa_{m,0}^{\eta}),\quad
D(\kappa_{m,0}^{\eta}\Vert\kappa_{m,tw}^{\eta})
\le D_m(w)t^2/2.
\tag{QL22}
\]
For the bare predictor tilt \(\nu_{tM}=e^{tM-P_M(t)}\nu_m\), (QL19)--(QL20) also imply
\[
\left|\log\frac{d\nu_{tX}}{d\nu_{tM}}\right|
\le D_m(w)t^2/2,
\qquad
\|\nu_{tX}-\nu_{tM}\|_{\rm TV}
\le\min\{1,e^{D_m(w)t^2/2}-1\}.
\tag{QL23}
\]
The entropy chain rule consequently bounds the loss in the actual source-independent reconstruction \(\nu_{tX}\kappa_{m,0}\) by \(D_m(w)t^2/2\). These estimates hold at all strengths as inequalities; their small-error regime requires the displayed quadratic budget to be small.

Localize each hidden mean in the integral of (QL21), using the finite hidden ball of radius \(r\) around that hidden site. Let \(\mathcal L_{t,w}^{[r]}\) be the resulting integral, with the same direct point source. Equation (QL6) gives
\[
\|\mathcal L_{t,w}-\mathcal L_{t,w}^{[r]}\|_\infty
\le C_m |t|\|w_H\|_1e^{-c_mr}.
\tag{QL24}
\]
Each summand depends only on point records within distance \(r+1\) of its source site. The sum is absolutely convergent for \(w\in\ell^1\), so this is a local density perturbation even for a noncompact Poisson source. Normalization gives the analogue of (QL14)--(QL15) with the right side of (QL24) replacing \(\epsilon\), on the **same actual infinite retained base law** \(\nu_m\). It is not a total-variation comparison between two distinct infinite-volume equilibrium laws obtained by changing the interaction everywhere.

## 5. Local nonlinear observables preserve the complete pressure

### 5.1 Constructing the finite-range predictor

For each \(x\in H_m\), let \(m_x^{[r]}(\eta)\) be its zero-field mean in the finite hidden ball of radius \(r\) around \(x\), with the actual local point fields and free hidden boundary. Define
\[
M^{[r]}(\eta)=X_Q+\sum_{x\in H_m}w_xm_x^{[r]}(\eta).
\tag{QL25}
\]
The defining sum converges absolutely. Each summand is a nonlinear function of a finite local point record. Since hidden and record spins reverse together at zero field, \(m_x^{[r]}(-\eta)=-m_x^{[r]}(\eta)\). The same is true of \(M^{[r]}\), regardless of the signs of \(w\). Equations (QL6) and (QL25) prove (QL2).

The phrase finite-range refers to the dependence radius of the summands. A noncompact source still has summands throughout space, exactly as the original source does.

### 5.2 A compensated-pressure stability lemma

Here is a general lemma, independent of the geometry and of the Gibbs construction. Let \(U,V\) be symmetric real random variables on the same probability space, let
\[
Ee^{tU}\le e^{t^2/2}\quad(t\in\mathbb R),
\qquad |U-V|\le\delta\le1\quad\text{almost surely}.
\]
Define \(H_Y(t)=t^2EY^2/2-\log Ee^{tY}\). There is a numerical constant \(C\) such that
\[
\boxed{
|H_U(t)-H_V(t)|
\le C\delta\min\{t^4,t^2\},\qquad t\in\mathbb R.
}
\tag{QL26}
\]
The joint law need not be invariant under simultaneous reversal; symmetry of each variable is sufficient. In the intended application both properties hold.

For \(|t|\ge1\), the deterministic error and \(EU^2\le1\) give
\[
|EU^2-EV^2|\le\delta E(|U|+|V|)\le3\delta,
\quad |P_U(t)-P_V(t)|\le|t|\delta.
\]
Thus the left side of (QL26) is at most \(5\delta t^2/2\).

For \(|t|\le1\), all needed exponential polynomial moments are uniformly bounded: the sub-Gaussian assumption gives
\(E(1+|U|)^ke^{2|U|}\le C_k\) for every fixed \(k\), and \(|V|\le|U|+1\). For \(0\le k\le4\), the mean-value theorem, applied to \(y\mapsto y^ke^{ty}\), consequently bounds
\[
|E(U^ke^{tU})-E(V^ke^{tV})|\le C_k\delta.
\]
Both moment generating functions are at least one by symmetry. Their tilted raw moments of orders at most four are uniformly bounded and differ by at most \(C_k\delta\). The fourth tilted cumulant is a fixed polynomial in these four raw moments; therefore
\[
\sup_{|t|\le1}|P_U^{(4)}(t)-P_V^{(4)}(t)|\le C\delta.
\tag{QL27}
\]
The difference \(H_U-H_V\) and its first three derivatives vanish at zero: its second derivative vanishes by the variance compensation, and its odd derivatives vanish by symmetry. Four integrations of (QL27) prove the quartic part of (QL26). No differentiation of a uniform pressure approximation without a derivative estimate is used.

Now let \(X_0\) be an original positive Ising source with variance one and fourth defect \(B=-\kappa_4(X_0)>0\). The inherited Lee--Yang envelope is
\[
H_{X_0}(t)\ge
\frac{B t^4}{24(1+\sqrt{B/12}\,t^2)},
\qquad0<B\le2.
\tag{QL28}
\]
For \(|t|\le1\), use the quartic part of (QL26); for \(|t|\ge1\), use its quadratic part. In both ranges (QL28) yields
\[
\boxed{
\sup_{t\ne0}
\frac{|H_U(t)-H_V(t)|}{H_{X_0}(t)}
\le C\frac{\delta}{B}.
}
\tag{QL29}
\]
The denominator belongs only to \(X_0\). In particular, neither \(U\) nor \(V\) is assumed to have Lee--Yang zeros, a nonnegative fourth defect, or positive compensated pressure before the comparison is made.

### 5.3 The original source, true predictor, and local predictor

Let \(X\) now be a nonnegative original source, with \(S=EX^2>0\), \(K=-\kappa_4(X)>0\), and \(B=K/S^2\). The zero-field source has sub-Gaussian proxy \(S\); conditional Jensen gives the same proxy for \(M\). Equation (QL19) gives the actual residual \(X-M\) an unconditional proxy \(D_m(w)\), and
\[
0\le P_X(t)-P_M(t)\le D_m(w)t^2/2,
\qquad0\le S-EM^2\le D_m(w).
\]
If \(D_m(w)\le S\), the already proved T28 conditional-projection compensation, with its constant \(512e\), gives
\[
|H_X(t)-H_M(t)|
\le\min\{512e\,D_m(w)S\,t^4,\ D_m(w)t^2/2\}.
\]
The maximization with the original fourth-scale envelope, as in WS46--WS47, therefore yields
\[
\sup_{t\ne0}\left|\frac{H_M(t)}{H_X(t)}-1\right|
\le C\frac{D_m(w)}{SB}.
\tag{QL30}
\]
This use of T28 supplies the generic fourth compensation. The larger finite-cell \(3/8\) separator window from WS3 is not being asserted for point records.

Set
\[
\delta_{m,r}(w)=\frac{C_m\|w\|_1}{\sqrt S}e^{-c_mr}.
\]
Apply (QL29) with \(U=M/\sqrt S\), \(V=M^{[r]}/\sqrt S\), and \(X_0=X/\sqrt S\). For \(\delta_{m,r}(w)\le1\), combination with (QL30) gives the new complete-axis local-observable estimate
\[
\boxed{
\sup_{t\ne0}\left|\frac{H_{M^{[r]}}(t)}{H_X(t)}-1\right|
\le C\left\{\frac{D_m(w)}{SB}
             +\frac{\delta_{m,r}(w)}{B}\right\}.
}
\tag{QL31}
\]
There is also an alternative with the first term replaced by the preceding SP35 / WS48 error \(C_fm^3R^{-4/3}/B\), when that explicitly attributed averaged-source theorem is used. This alternative retains its signed-covariance premise. The conditional argument (QL30) itself uses (QL1), DSS with the Schur bound, the original source Gaussian/Lee--Yang inputs, and the existing T28 lemma.

When the right side of (QL31) tends to zero, \(H_{M^{[r]}}\) is eventually nonnegative on the whole real axis. Multiplication by the positive weight \(t^{-p-1}\) and integration gives simultaneous relative preservation of
\[
\int_0^\infty H_Y(t)t^{-p-1}\,dt,
\qquad2<p<4,
\tag{QL32}
\]
with the same error, uniformly over this complete range of \(p\). The integrals converge by their quartic behavior at zero and quadratic bound at infinity. The fourth coefficient is also preserved by taking \(t\to0\).

Finally, \(|\operatorname{Var}M^{[r]}-S|/S\) is at most
\(D_m(w)/S+2\delta_{m,r}+\delta_{m,r}^2\). Thus own-variance normalization is allowed as well: combine (QL31), at the rescaled strength, with the original Lee--Yang radial elasticity between two and four. No pressure comparison is differentiated to assert a complete-axis covariance-deficit comparison for the nonlinear local predictor.

## 6. A slowly diluted record with submacroscopic dependence range

Take the original broad positive source of SP2--SP3,
\[
w_x=b f((x-c)/R),
\]
in a profile class for which the already attributed bounds are
\[
\sum_xw_x^2\le C_fb^2R^3,\quad
\|w\|_1\le C_fbR^3,\quad
S\ge c_fb^2R^{13/3},\quad
g_R:=\inf_c R^{3/4}\log(2+R)B_{R,c}\longrightarrow\infty.
\tag{QL33}
\]
Gaussian, the stated Poisson sources, and nonzero nonnegative compact smooth profiles are among the previously established classes. No new variance or Binder theorem is proved by this note. It follows that
\[
\frac{D_m(w)}{S}\le C_f\chi_m R^{-4/3},
\quad
\delta_{m,r}(w)\le C_fC_m R^{5/6}e^{-c_mr}.
\tag{QL34}
\]

Here is an explicit diagonal choice, in terms of the finite constants. Choose \(m_j=2^j\). Enlarge \(C_{m_j}\) to cover (QL6), (QL11), (QL13), and (QL24)--(QL25), and put
\[
r_j(R)=\left\lceil c_{m_j}^{-1}
            \{\log(C_{m_j}+1)+4\log(2+R)\}\right\rceil+3.
\]
Choose increasing thresholds \(R_j\to\infty\) so large that, for every \(R\ge R_j\),
\[
m_j\le R^{1/12},\qquad
\chi_{m_j}\le R^{1/12},\qquad
r_j(R)\le R/j.
\tag{QL35}
\]
Each choice is possible because \(m_j,\chi_{m_j},C_{m_j},c_{m_j}\) are finite for fixed \(j\), and \(\log R/R\to0\). If desired choose larger thresholds so \(R_{j+1}>2R_j\). For \(R_j\le R<R_{j+1}\), set \(m(R)=m_j\), \(r(R)=r_j(R)\). Then
\[
m(R)\to\infty,\quad r(R)/R\to0,\quad
\frac{D_m(w)}{SB}\le
C_f\frac{R^{-1/2}\log(2+R)}{g_R}\to0,
\quad
\frac{\delta_{m,r}(w)}{B}
\le C_f\frac{R^{-29/12}\log(2+R)}{g_R}\to0.
\tag{QL36}
\]
The exponent \(-29/12\) is \(5/6-4+3/4\). The bounds are uniform in the real center and unchanged positive amplitude. The point record occupies a fraction \(m(R)^{-3}\to0\) of the lattice, while every summand in the local nonlinear observable depends on a record of physical radius \((r(R)+1)/R\to0\).

For any full-spin box \(D_R\) of side at most a fixed multiple of \(R\), the number of retained points is at most \(C R^3\). Thus (QL13) with this same diagonal gives
\[
\epsilon_{D_R,m(R),r(R)}\le C R^{-1}\to0.
\tag{QL37}
\]
The actual finite-box retained law therefore has the TV, entropy, and source-pressure approximation (QL14)--(QL15). This is uniform in the physical fields in that box. It does not identify a finite free-box marginal with the restriction of the infinite critical law; each actual law has its stated boundary prescription.

For the actual infinite-state record restricted to a retained window of the same size, the conditional version following (QL15) gives the same error uniformly in every exterior point record. Mixing with its actual exterior marginal gives the corresponding TV approximation of that restriction. Thus both finite-free and infinite-state statements are available, with their boundary laws explicitly kept distinct.

For the infinite retained source experiment, the localized density (QL24) has a vanishing normalized-strength error on every fixed \(|t|\le T\), by (QL34). In conjunction with (QL23), this gives the actual tilted point record, its bare predictor tilt, and its local predictor/source-action approximations on one original retained law. The complete-axis result is (QL31), whose stronger small-strength compensation was paid separately.

There is also an unconditional statement at the original candidate amplitude \(b=cR^{-3+\Delta}\), \(1/2<\Delta<1\). The conditional sub-Gaussian residual and (QL2) give, for every fixed \(p<\infty\),
\[
\|X-M^{[r]}\|_p
\le C_p\sqrt{\chi_m}\,bR^{3/2}
       +C_m bR^3e^{-c_mr}
\longrightarrow0
\tag{QL38}
\]
on the same diagonal. Indeed the first squared term is at most
\(C R^{1/12-3+2\Delta}\to0\), and the second term is at most \(C R^{\Delta-4}\). Signed Schwartz tests and any fixed finite list of them satisfy the same residual conclusion by (QL7)--(QL8). This does not assume or prove tightness of the original fields; it shows that these exact pure-power observables and their local sparse nonlinear versions have the same subsequential behavior whenever such behavior is established.

## 7. Nested point decimation can leave the previous hidden network

Let \(m\mid M\), so \(Q_M\subset Q_m\) and \(H_m\subset H_M\). The second decimation genuinely adds \(Q_m\setminus Q_M\) to the hidden set. Define \(K_{\mathrm{fine}\leftarrow m}\) as the actual zero-field reconstruction of all original spins from \(Q_m\), and \(K_{m\leftarrow M}\) as the actual conditional law of the \(Q_m\) record given \(Q_M\). The latter is exactly the \(Q_m\)-restriction of the full reconstruction from \(Q_M\). Thus the actual laws and kernels obey
\[
\boxed{
\nu_M=(\pi_{M\leftarrow m})_*\nu_m,
\qquad
K_{\mathrm{fine}\leftarrow M}
=K_{m\leftarrow M}K_{\mathrm{fine}\leftarrow m}.
}
\tag{QL39}
\]
Kernel composition means first sample the finer record, then the hidden original spins. These are conditional-expectation identities for the actual regular conditional laws.

Every locality or conditional-source estimate for this **second** transition is paid by returning to the original induced graph \(H_M\), using (QL1)--(QL8) with terminal spacing \(M\). For example, the conditional covariance of any two spins in \(Q_m\setminus Q_M\), under the generally multispin \(\nu_m\) and conditional on \(Q_M\), is bounded by \(G_{H_M,0}\). A signed linear source on these newly eliminated point spins has conditional sub-Gaussian proxy at most \(\chi_M\) times the squared \(\ell^2\) coefficient norm. The transition kernel is uniformly quasilocal in its terminal record, with the terminal constants \(C_M,c_M\). None of these statements applies DSS directly to the generated multispin Hamiltonian; its law is lifted to the original pair model on \(H_M\) before using DSS.

For the same original source \(X\), write
\(\mathcal L^{(m)}_{t,w}=\log E[e^{tX}\mid\mathcal Q_m]\), exactly the source action in (QL20). Its full, source-dependent composition is
\[
\boxed{
\mathcal L^{(M)}_{t,w}
=\log E_{\nu_m}\!
       \left[e^{\mathcal L^{(m)}_{t,w}}\mid\mathcal Q_M\right],
\qquad
E_{\nu_m}[M_m\mid\mathcal Q_M]=M_M.
}
\tag{QL40}
\]
This retains the nonlinear source counterterm and the actual intermediate law. It is not a linearization of the effective action. The same identities iterate over any finite nested spacing list. The exact final specification has the potential (QL16)--(QL17) at its terminal spacing; truncating that terminal specification or predictor once has the corresponding terminal bound, without a factor counting the preceding stages.

This is a local closure statement under genuine further point decimation, beyond repeating an integration order within one fixed hidden network. Its constants depend on the terminal spacing and may grow without a known rate. It does not give a norm that is uniform under rescaling, control a strong core's critical trajectory, or establish the transverse contraction sought by a constructive RG argument. Approximation errors from separately truncating every intermediate law are not asserted to cancel.

## 8. What the advance does and does not supply

The new geometric input in normalization-10 and the explicit construction here remove a concrete obstruction left in the previous batch: the connected point-deleted graph now has a uniform local conditional theory at every fixed spacing. The actual point marginal has a local effective interaction; the complete source action keeps its field dependence; and the local nonlinear predictor preserves the full real-strength non-Gaussian pressure budget on a vanishing-density diagonal. This conclusion is stronger than an averaged reconstruction estimate with an unspecified nonlocal backward kernel.

The effective interaction is not proved weak, scale stable, or convergent as \(m\to\infty\). Its fixed-\(m\) exponential norm may diverge rapidly. The diagonal construction consequently gives no new polynomial spacing window, no uniform mass measured in coarse-lattice units, and no finite retained-state alphabet per macroscopic continuum box. It also does not pay the earlier half-boundary magnetic feedback condition HB20 or the collective exterior pressure in EA23. The initial attempt to obtain those estimates from an unproved Dirichlet-type half-space domination was not used; ordinary bulk infrared comparison only gives the previously insufficient face kernel.

The nonlinear budget preserved by (QL31) may still tend to zero. A positive macroscopic fourth defect, selection of the fixed exponent and amplitude, full-real-mesh uniqueness, all mixed Schwinger limits, and the Möbius/SCT identities remain separate requirements of the unchanged original problem. The present result gives a local actual effective description of sparse records and a complete-axis local-observable transfer, not a solution of those remaining requirements.

The same-batch companions develop further consequences, and are not premises of (QL1)--(QL40). The actual physical record family in [retained-response-11.md](retained-response-11.md) has a source-dependent score \(E_t[X\mid\mathcal Q]-E_tX\). Its (RF5) proves complete-axis relative Fisher-deficit retention directly from that score, (RF36) bounds the two record-family relative entropies, (RF43) controls full signed-source Fisher matrices, and (RF49) gives a parameter-independent local decoder of each macroscopic finite box. The stated portions were read for this linkage; their Fisher claim is not the derivative of (QL31), and is not transferred to the local predictor's own tilt.

The complete [symmetry-11.md](symmetry-11.md) was also read. Its (SF13) strengthens the scalar residual estimate to uniform-record exponential concentration in a fixed weighted negative Sobolev norm. Its (SF17) constructs one source-independent local field supported only at the retained points; (SF25)--(SF26) prove all-finite-\(L^p\) field approximation and equality of the full \(\mathcal S'\)-limit question on a further slowed diagonal, and (SF30) transfers every fixed mixed Schwartz moment on a tight sequence. The additional cell-displacement condition there is paid by enlarging thresholds to ensure \(m(R)\le\log R\). Those are field-level extensions of the local-kernel construction, not tightness or conformal conclusions supplied by this note.

Concurrent provenance: the route documents [constructive RG](https://github.com/TheorySwampland/ising-model-cache/blob/fd62b489/sidecar/03-constructive-rg.md), blob `d0157ae9190d1453b0cfc5446f076d4c31238e49`, and [observable RG](https://github.com/TheorySwampland/ising-model-cache/blob/fd62b489/sidecar/06-observable-rg.md), blob `08680042555141b900def123bb44aff9910c7c92`, were read in full at the concurrent `fd62b489` main. They explicitly give non-authoritative strategy rather than new theorems. Their adopted fixed-network locality concerns the previously massive separator network, not the point-deleted graph in (QL1). Their remaining strong-core two-step stability and cross-marginal transverse contraction are not consequences of this note's diagonal approximation. Neither route document is an additional premise of a displayed result here.
