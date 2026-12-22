# Current Palm identities and compensated thermal response

Date: 2026-10-30 (UTC).
Continuation baseline: main@dbd7f421b826bcaad5a90c724d0bde2847fcf375.
The unit ENTRY was read in full. This is new exploration after
[CDS]'s finalized positive-surplus certificate; that manuscript is
not changed here.

## 1. Outcome and scope

There are four finite results. First, conditioning the original
marked component to visit a vertex has an exact two-current Palm
description. Second, a polarized row identity identifies the
positive quadratic terms discarded by the coarse CE subtraction.
Third, keeping the actual restricted source in CDS's mixed
cumulant envelope gives a stronger positive surplus, bounded by
the pure interaction loss rather than the total deletion loss.
Fourth, differentiating the exact component weights in an
existing physical bond gives a normalized thermal balance.

The count term in that balance can be paid by the original fourth
budget. If nonnegative bond weights can be allocated to their
endpoints with loads \(L_i\) satisfying \(L_i c_i\le A w_i\), then
\[
 E_Q\mathcal T_{\alpha,D}
 \le \mathcal T_\alpha+
             \frac{2\coth J_{\min}}v A K .
\]
Here both thermal quantities use the original source coefficients,
and the retained quantity uses the actual induced free complement.
The proof retains the parity-conditioned current counts; it does
not assume independence of the component and its remaining rows.

These statements do not give a lower bound on the new surplus.
The necessary original thermal signal, its cancellation against
interaction row loss, and the sign needed for a lower transfer
remain explicit. The physical-bond score is not silently applied
at a zero-coupling virtual bond.

## 2. One unchanged original current law

Let \(H\) be a finite pair graph, with free, zero-field Ising law
and finite positive couplings \(J_e\) on its present edges.
Fix nonnegative source coefficients, not all zero, and write
\[
 \begin{gathered}
 X=\sum_iw_i\sigma_i,\qquad
 v=\mu_HX^2>0,\qquad K=-\kappa_{4,H}(X),\\
 c_i=\mu_H(X\sigma_i),\qquad
 d_{ij}=-\kappa_{4,H}(X,X,\sigma_i,\sigma_j),\\
 b_i=-\kappa_{4,H}(X,X,X,\sigma_i),\qquad
 \mathcal T_{ij}=\operatorname{Cov}_H(X^2,\sigma_i\sigma_j)
                         =2c_ic_j-d_{ij}.
 \end{gathered}
 \tag{CTP1}
\]
In particular \(b_i,d_{ij},\mathcal T_{ij}\ge0\) and
\(\sum_iw_ib_i=K\). The last thermal sign follows from GKS,
after expanding \(X^2\) with nonnegative coefficients.

The law \(Q=Q_{H,w}\) first chooses ordered marks \(a,b\) with
probability \(w_aw_bG_H(a,b)/v\), and then independent currents
of boundaries \(a\triangle b\) and the empty set. Their complete
marked union component is \(C\); repeated marks retain their
marked vertex. Put \(D=H\setminus C\), \(F=X_D\), and
\[
 \begin{gathered}
 g_{ij}^D=\mathbf1_{\{i,j\in D\}}G_D(i,j),\qquad
 r_{ij}=G_H(i,j)-g_{ij}^D,\qquad I_i=\mathbf1_{\{i\in C\}},\\
 c_i^D=\sum_jw_jg_{ij}^D,\qquad r_i=c_i-c_i^D,\qquad
 v_D=\mu_DF^2,\qquad \delta_C=v-v_D.
 \end{gathered}
 \tag{CTP2}
\]
All these losses are nonnegative, and \(r_{ii}=I_i\).
The source is restricted, never renormalized.

Let \(Z_0(H)\) be the vacuum-current partition function and
\(w_J(n)=\prod_eJ_e^{n_e}/n_e!\). The joint density, on the
prescribed current boundaries, is exactly
\[
 Q(a,b,n_1,n_2)=
        \frac{w_aw_b}{vZ_0(H)^2}w_J(n_1)w_J(n_2).
 \tag{CTP3}
\]
The two-source-current normalizer has cancelled against the
original mark probability. In particular no retained record or
successful exposure is used to reweight the law below.

## 3. Exact Palm description at a visited vertex

Fix \(x\) with \(c_x>0\). Under \(Q\), conditional on \(I_x=1\),
the joint law of the two marks and the *total integer current*
\(N=n_1+n_2\) is the following:

1. Choose \(a,b\) independently, each with probability
   \(w_aG_H(a,x)/c_x\).
2. Given the marks, sample independent currents of boundaries
   \(a\triangle x\) and \(b\triangle x\).
3. Retain their complete union component containing \(x\).

Thus, for every bounded function \(\Phi(a,b,N)\),
\[
 E_Q[I_x\Phi(a,b,N)]
 =\frac{c_x^2}{v}\,
   E_{\mathrm{Palm},x}\Phi(a,b,N),\qquad
 Q(I_x=1)=\frac{c_x^2}{v}.
 \tag{CTP4}
\]
The old component is the \(x\)-component on both sides, so this
also identifies its actual induced complement. It is a conditional
description of the same law, not a new deletion experiment.

**Proof.** For fixed marks apply switching between the source pairs
\((a\triangle b,\varnothing)\) and
\((a\triangle x,b\triangle x)\). The switching condition on the
first side is \(b\leftrightarrow x\) in the union. Since \(a\)
and \(b\) already belong to the same sourced component, including
the repeated-mark convention, this is precisely \(I_x=1\).
On the second side the condition holds automatically: each
nonempty source pair is connected in its own current. Switching
preserves \(N\). The summed weights on that side are
\(Z_0(H)^2G_H(a,x)G_H(b,x)\). Multiplication by CTP3's mark
factor and summation proves CTP4, including repeated endpoints.

## 4. Polarized row loss and its compensated pair form

The fixed-\(Q\) ghost identity of [MC] and [CE], with arbitrarily
many nonnegative field coordinates, is
\[
 \frac{\partial_h^2\mathcal F_H(h,\mathbf t)}v
 =E_Q\exp\{-2(\mathcal F_H-\mathcal F_D)(h,\mathbf t)\},
 \qquad
 \mathcal F_H=\log\mu_H
       e^{hX+\sum_jt_j\sigma_j}.
 \tag{CTP5}
\]
Directions absent from \(D\) are extended by zero. On ghost
avoidance the complement carries its restricted field with its
full partition function, twice. Finite analyticity permits
coefficient comparison at the origin.

For any \(x,y,z\), define
\(e_{x;yz}=-\kappa_{4,H}(X,\sigma_x,\sigma_y,\sigma_z)\).
There is the uncontracted identity
\[
 \boxed{\quad
 E_Q[I_xr_{yz}+r_{xy}r_{xz}]
                  =\frac{c_x}{v}e_{x;yz}.
 \quad}
 \tag{CTP6}
\]
It keeps the loss at a visited vertex and the quadratic row
correction together.

Here is an explicit coefficient derivation. Use independent field
coordinates \(s,t,q\) in the spin directions \(x,y,z\).
The binary-spin identity
\(\partial_s^2\mathcal F_H=1-m_x^2\) gives
\[
 \kappa_{6,H}(X,X,\sigma_x,\sigma_x,\sigma_y,\sigma_z)
 =4c_xe_{x;yz}
           +2G_H(x,y)d_{xz}+2G_H(x,z)d_{xy}.
 \tag{CTP7}
\]
Indeed the relevant terms of \(m_x\) are
\[
 c_xh+G_H(x,y)t+G_H(x,z)q
 -e_{x;yz}htq-\tfrac12d_{xy}h^2t
                       -\tfrac12d_{xz}h^2q.
\]
On the right of CTP5, the coefficient of \(s^2tq\) is
\[
 E_Q\{2[G_H(x,y)G_H(x,z)-g_{xy}^Dg_{xz}^D]
                   +2I_xr_{yz}+4r_{xy}r_{xz}\}.
\]
Expand the difference of products and use
\(E_Qr_{ij}=d_{ij}/(2v)\), the quadratic coefficient of CTP5.
The first moments cancel those in CTP7, leaving CTP6.
The argument also allows repeated spin directions.

Contracting CTP6 with \(w_y\), and then with \(w_z\), recovers
\[
 E_Q[I_xr_z+r_xr_{xz}]=\frac{c_xd_{xz}}v,\qquad
 E_Q[I_x\delta_C+r_x^2]=\frac{c_xb_x}v.
 \tag{CTP8}
\]
These are CE11 and MC3 at their original-law scopes.

For a fixed pair \(y,z\), introduce the untruncated average
\[
 \Gamma_{x;yz}
 =E_Q[I_x(2c_y^Dc_z^D-d_{yz})].
\]
Expansion of the row product, followed by CTP8, gives the exact
compensated identity
\[
 \boxed{\begin{split}
 \Gamma_{x;yz}
 ={}&\frac{c_x^2}{v}\mathcal T_{yz}
       -\frac{2c_x}{v}(c_yd_{xz}+c_zd_{xy})\\
    &+2E_Q[c_yr_xr_{xz}+c_zr_xr_{xy}+I_xr_yr_z].
 \end{split}}
 \tag{CTP9}
\]
The three terms on the second line are nonnegative. Dropping
them is exactly the sort of overpayment in the coarse row bound;
their size is not asserted to be small.

The actual surviving-pair average is slightly stronger:
\[
 \begin{split}
 \widehat\Gamma_{x;yz}
 &:=
 E_Q[I_x\mathbf1_{\{y,z\in D\}}
                         (2c_y^Dc_z^D-d_{yz})]\\
 &=\Gamma_{x;yz}
        +d_{yz}Q(x\in C,\ y\in C\text{ or }z\in C).
 \end{split}
 \tag{CTP10}
\]
This correction removes the negative contribution of an absent
port; it is not a claim that exposure and retained rows factor.

## 5. Keep the restricted source in the surplus

For the rest of this section take an induced nearest-neighbor
cubic graph with uniform coupling \(\beta>0\). For each record
write \(U=X_C\), so \(X=F+U\), and distinguish
\[
 \delta_C^{\mathrm{src}}=v-\mu_HF^2,\qquad
 \delta_C^{\mathrm{int}}=\mu_HF^2-v_D,\qquad
 \delta_C=\delta_C^{\mathrm{src}}+
                         \delta_C^{\mathrm{int}}.
 \tag{CTP11}
\]
All three are nonnegative by GKS. With
\(M=\max_{w_i>0}c_i\), the original visit identity gives
\[
 0\le E_Q\delta_C^{\mathrm{src}}
 \le 2E_Q\mu_H(XU)
 =\frac2v\sum_iw_ic_i^3\le2M^2.
 \tag{CTP12}
\]

Use \(d_H(A,B;y,z)=-\kappa_{4,H}(A,B,\sigma_y,\sigma_z)\).
Nonnegative source coefficients give the exact nonnegative
omitted-source correction
\[
 \begin{split}
 B_{C;yz}
 &:=
 d_{yz}-d_H(F,F;y,z)\\
 &=2d_H(F,U;y,z)+d_H(U,U;y,z)\ge0 .
 \end{split}
 \tag{CTP13}
\]
This is coefficientwise fourth-Ursell sign, not an inference
from a scalar polynomial comparison.

Put \(\bar c_i=\mu_H(F\sigma_i)\) and
\(\eta_i=\bar c_i-c_i^D\ge0\). Then the improved raw surplus is
\[
 \begin{split}
 2c_y^Dc_z^D-d_H(F,F;y,z)
 ={}&\operatorname{Cov}_H(F^2,\sigma_y\sigma_z)\\
 &-2(\bar c_y\eta_z+\bar c_z\eta_y-\eta_y\eta_z).
 \end{split}
 \tag{CTP14}
\]
The row charge in this expression is pure interaction row loss.
The omitted source has not been charged as if it were an
interaction defect.

For deterministic connectors \(T\), define
\[
 \begin{gathered}
 s_x^\dagger(C)=
 \max\left(\{0\}\cup
 \{2c_y^Dc_z^D-d_H(F,F;y,z):
        y\ne z,\ y,z\in N_H(x)\cap D\}\right),\\
 \mathfrak S_T^\dagger(C)=\sum_{x\in C\cap T}s_x^\dagger(C),
 \qquad \lambda_\beta=\operatorname{arctanh}(\tanh^2\beta).
 \end{gathered}
 \tag{CTP15}
\]
This dominates CDS27 pointwise.

Choose one maximizing positive pair at each selected connector.
The exact two-edge integration in CDS retains the selected
physical stars, all edges of \(D\), and no other edges touching
deleted vertices. At parameter \(\lambda\in[0,\lambda_\beta]\)
each effective pair coupling has a physical two-edge
realization with cut coupling
\(\operatorname{arctanh}\sqrt{\tanh\lambda}\le\beta\).
Shared terminals and repeated endpoint pairs keep their
multiplicity. Along this normalized simultaneous path, GKS gives
\(c_i(\lambda)\ge c_i^D\), and occurrence-wise zero-field
fourth-Ursell monotonicity gives
\[
 d_\lambda(F,F;y,z)\le d_H(F,F;y,z).
 \]
Hence every selected derivative is at least its initial
positive surplus. Integration proves
\[
 \boxed{\quad
 \lambda_\beta\mathfrak S_T^\dagger(C)
 \le \Delta_C^\dagger\le\delta_C^{\mathrm{int}},\qquad
 E_Q\mathfrak S_T^\dagger
 \le\frac1{\lambda_\beta}
       \left(\frac{K}{2v}-E_Q\delta_C^{\mathrm{src}}\right).
 \quad}
 \tag{CTP16}
\]
The bound throughout the physical path pays simultaneous
compression; there is no additional overlap denominator.
For \(v\le1\), CDS's original-source pressure transfer also gives
\[
 1-\operatorname{Var}_{\mu_{H,tX}}X/v
 \ge b_t\lambda_\beta E_Q\mathfrak S_T^\dagger,\qquad
 b_t=1-\left(1+\tfrac12t^2e^{-t^2/2}\right)^{-2},\quad t>0.
 \]

There is an explicit sufficient moment target which retains all
the corrections above:
\[
 \begin{gathered}
 \widehat\Gamma^\dagger_{x;yz}
 =\Gamma_{x;yz}
    +d_{yz}Q(x\in C,\ y\in C\text{ or }z\in C)
    +E_Q[I_x\mathbf1_{\{y,z\in D\}}B_{C;yz}],\\
 E_Q\mathfrak S_T^\dagger
 \ge\sum_{x\in T}
       \max\left(\{0\}\cup
          \{\widehat\Gamma^\dagger_{x;yz}:
                       y\ne z,\ y,z\in N_H(x)\}\right).
 \end{gathered}
 \tag{CTP17}
\]
The first line is exactly the surviving-pair average of the
improved raw surplus. The second uses expectation of a maximum
at least the maximum of the expectations. A positive lower
bound for this expression has not been proved.

There is also a necessary original thermal budget. GKS gives
\(\operatorname{Cov}_H(F^2,\sigma_y\sigma_z)
\le\mathcal T_{yz}\), since \(X^2-F^2=2FU+U^2\) has
nonnegative spin-product coefficients. Therefore
\[
 E_Q\mathfrak S_T^\dagger
 \le\frac1v\sum_{x\in T}c_x^2
          \max_{\substack{y\ne z\\y,z\in N_H(x)}}\mathcal T_{yz}.
 \tag{CTP18}
\]
An empty maximum is zero. A lower thermal floor alone is not
sufficient: CTP14 still requires retention against the
interaction row charge.

## 6. A normalized component score in an existing bond

Return to general positive couplings, and fix a present edge
\(e=\{u,v\}\) with \(J_e>0\). Every derivative in this section
holds \(w\), and therefore its original normalization, fixed.
For a component set \(C\), let \(\mathcal W_C\) be the sum of
the two internal current weights, including all ordered mark
weights in \(C\), with complete marked union equal to \(C\).
For a singleton the zero-current marked record is allowed.
Exact decomposition gives
\[
 Q(C)=\frac{\mathcal W_C Z_0(D)^2}{v Z_0(H)^2}.
 \tag{CTP19}
\]
In particular the unused components have their full
two-vacuum-current partition function.

Define the conditional internal count intensity and retained
thermal response by
\[
 \begin{gathered}
 \ell_e(C)=
 E_Q\left[\frac{n_1(e)+n_2(e)}{J_e}
                      \mathbf1_{\{u,v\in C\}}\ \middle|\ C\right],
 \qquad r_e=G_H(u,v)-g_{uv}^D,\\
 \mathcal T_{e,D}=
 \mathbf1_{\{u,v\in D\}}
          \operatorname{Cov}_D(F^2,\sigma_u\sigma_v).
 \end{gathered}
 \]
Differentiation of the internal weight, the two complement
partition factors, and both normalizers in CTP19 gives
\[
 \boxed{\quad
 \partial_{J_e}\log Q(C)
      =\ell_e(C)-2r_e(C)-\frac{\mathcal T_e}{v}.
 \quad}
 \tag{CTP20}
\]
This is for component sets of positive probability. At positive
coupling their support does not change locally. The derivative
of \(\mathcal W_C\) is the conditional internal count; the
complement derivative is \(2g_{uv}^D\).

Taking expectation and using \(E_Qr_e=d_{uv}/(2v)\) yields
\[
 E_Q\ell_e=\frac{2c_uc_v}{v},\qquad
 \partial_{J_e}E_Q A_C
 =E_Q\partial_{J_e}A_C+
       E_Q A_C(\ell_e-2r_e-\mathcal T_e/v)
 \tag{CTP21}
\]
for every differentiable finite component observable.
The conditional count can equivalently be left inside the
expectation; no independence from \(A_C\) is assumed.

Apply this to \(A_C=v_D\). Its fixed-component derivative is
\(\mathcal T_{e,D}\), while \(E_Qv_D=v-K/(2v)\). Elementary
differentiation and cancellation of the variance-normalizer
terms prove the exact thermal balance
\[
 \boxed{\quad
 \mathcal T_e-E_Q\mathcal T_{e,D}
 =\frac{\partial_{J_e}K}{2v}
       -E_Q[\delta_C\ell_e]+2E_Q[\delta_Cr_e].
 \quad}
 \tag{CTP22}
\]
For example, one intermediate equality is
\[
 \partial_{J_e}E_Qv_D
 =E_Q\mathcal T_{e,D}-E_Q(\delta_C\ell_e)
           +2E_Q(\delta_Cr_e)+\frac{K\mathcal T_e}{2v^2}.
 \]
Comparing it with the derivative of \(v-K/(2v)\) proves CTP22.
All terms in the equivalent balance
\[
 E_Q\mathcal T_{e,D}+\frac{\partial_{J_e}K}{2v}
              +2E_Q(\delta_Cr_e)
       =\mathcal T_e+E_Q(\delta_C\ell_e)
 \]
are nonnegative; the sign of \(\partial_{J_e}K\) is the
zero-field fourth-Ursell monotonicity adopted in CDS.

For deterministic \(\alpha_e\ge0\), freeze these coefficients at
the reference graph and write
\(\partial_\alpha=\sum_e\alpha_e\partial_{J_e}\),
\(\ell_\alpha=\sum_e\alpha_e\ell_e\), and similarly for
\(\mathcal T_{\alpha,D},\mathcal T_\alpha,r_\alpha\).
Summation gives
\[
 \mathcal T_\alpha-E_Q\mathcal T_{\alpha,D}
 =\frac{\partial_\alpha K}{2v}
        -E_Q(\delta_C\ell_\alpha)
                      +2E_Q(\delta_Cr_\alpha).
 \tag{CTP23}
\]

## 7. The count correction is paid by a local fourth budget

Fix the marks and both currents off \(e\). Each edge count then
has a prescribed parity. With
\(Z_{\mathrm{even}}(J)=\cosh J\) and
\(Z_{\mathrm{odd}}(J)=\sinh J\), their conditional weights are
the product of the two parity-conditioned Poisson weights.
Let \(N_e=n_1(e)+n_2(e)\). Direct differentiation of those
partition factors gives
\[
 E[N_e\mid N_e>0,\text{ outside record}]
 =\begin{cases}
 2J_e\coth J_e,&\text{the two parities agree},\\
 2J_e\coth(2J_e),&\text{the two parities differ}.
 \end{cases}
 \tag{CTP24}
\]
For even-even parity the denominator after restricting to
\(N_e>0\) is \(\cosh^2J_e-1=\sinh^2J_e\);
for odd-odd parity it is already \(\sinh^2J_e\).
The mixed-parity normalizer is \(\cosh J_e\sinh J_e\).
These give all three cases, with no current-count truncation.

On \(N_e>0\) the complete marked component depends only on the
fixed outside union and the fact that the bond is occupied,
not on the positive count magnitudes. Define
\[
 \mathcal E_e^{\rm even/odd}
 =\{N_e>0,\ u\in C,\ N_e\text{ even/odd}\}.
 \]
Both endpoints then belong to \(C\). Consequently, for every
nonnegative function \(A(C)\), CTP24 implies the exact identity
\[
 \begin{split}
 E_Q[A(C)\ell_e(C)]
 ={}&2\coth J_e\,E_Q[A(C)\mathbf1_{\mathcal E_e^{\rm even}}]\\
   &+2\coth(2J_e)\,
                 E_Q[A(C)\mathbf1_{\mathcal E_e^{\rm odd}}].
 \end{split}
 \tag{CTP25}
\]
In particular this also yields the paid occupation bounds
\[
 \tanh J_e\,\frac{c_uc_v}{v}
 \le Q(N_e>0,\ u\in C)
 \le\tanh(2J_e)\,\frac{c_uc_v}{v}.
 \]
They concern an actual occupied edge of the one original
component, not a free-FK contact.

Taking \(A=\delta_C\), then using CTP8, gives
\[
 \boxed{\begin{split}
 E_Q(\delta_C\ell_e)
 &\le2\coth J_e
             \min\{E_Q(\delta_C I_u),E_Q(\delta_C I_v)\}\\
 &\le\frac{2\coth J_e}{v}
                           \min\{c_ub_u,c_vb_v\}.
 \end{split}}
 \tag{CTP26}
\]
The sharper first line retains
\(E_Q(\delta_C I_i)=c_ib_i/v-E_Qr_i^2\).
Thus the payment can itself preserve a quadratic correction.

Here is a useful source-weighted summation. Allocate each
\(\alpha_e\) between its endpoints:
\[
 \gamma_{e,u},\gamma_{e,v}\ge0,\qquad
 \gamma_{e,u}+\gamma_{e,v}=\alpha_e,\qquad
 L_i=\sum_{e\ni i}\gamma_{e,i}.
 \]
Suppose \(J_e\ge J_{\min}>0\) on the weighted edges and, for
some finite \(A\),
\[
                         L_ic_i\le A w_i\quad\text{for every }i.
 \tag{CTP27}
\]
This is an explicit restriction on the thermal profile. In
particular a positive load at an unweighted source vertex with
\(c_i>0\) is not automatically allowed. Since
\(\sum_iw_ib_i=K\), CTP26 gives
\[
 \boxed{\quad
 E_Q(\delta_C\ell_\alpha)
       \le\frac{2\coth J_{\min}}v A K,\qquad
 E_Q\mathcal T_{\alpha,D}
       \le\mathcal T_\alpha+
                         \frac{2\coth J_{\min}}v A K.
 \quad}
 \tag{CTP28}
\]
For the second inequality use CTP23 and discard the two
nonnegative quantities \(\partial_\alpha K/(2v)\) and
\(2E_Q(\delta_Cr_\alpha)\). The direction is an upper bound
on the retained thermal response. A lower transfer would
also have to pay those quantities; CTP28 does not do so.

## 8. Original critical normalization and the remaining target

For the compact nonnegative critical source used in CE and CDS,
retain the normalization by its infinite critical free variance:
\[
 X_R=\frac{\sum_i f(i/R)\sigma_i}
             {\sqrt{\operatorname{Var}_{\mu_c}
                          (\sum_i f(i/R)\sigma_i)}}.
 \]
Use this same coefficient vector in every finite free outer
graph \(H_n\). At fixed \(R\),
\(v_n\to1\), \(K_n\to B_R=-\kappa_{4,\mu_c}(X_R)\).
No variance normalization is differentiated in CTP20--CTP23.

There is a direct critical-scale instance of the load criterion.
Choose physical edges with both endpoints in a fixed positive
source core, and put
\(\alpha_{ij}=c_i^\infty c_j^\infty\), where the rows are those
of the infinite original critical law. Allocate half to each
endpoint. The inherited source-core comparisons are
\[
 w_i\ge\frac{c_f}{\sqrt{R^3\chi_R}},\qquad
 c_i^{(n)}\le c_i^\infty
             \le C_f\sqrt{\frac{\chi_R}{R^3}},
 \qquad
 \chi_R=\sum_{\|z\|_\infty\le R}G(z).
 \]
The degree bound gives, uniformly in the outer graph,
\[
 \frac{L_i c_i^{(n)}}{w_i}
                       \le C_f\,\frac{\chi_R^2}{R^3}.
 \tag{CTP29}
\]
Thus this source-weighted physical thermal profile has
\(A_R\le C_f\chi_R^2/R^3\), and CTP28 yields
\[
 \limsup_{n\to\infty}
 E_{Q_{H_n,w_R}}\mathcal T_{\alpha,D}
 \le \mathcal T_{\alpha,\infty}
                       +C_f\frac{\chi_R^2}{R^3}B_R .
 \tag{CTP30}
\]
All expectations on the left remain in their actual finite
original component laws. The right-side original moments
converge at fixed \(R\); no infinite marked component is needed.
Along a hypothetical sequence \(B_R\to0\), the score error in
this comparison is \(o(\chi_R^2/R^3)\). This is not a lower
bound for either thermal quantity and does not give a Binder
floor.

The surplus statements likewise pass through finite outer
graphs as liminf certificates with the original normalization.
For the score balance, all terms are finite and, at fixed \(R\)
and a fixed bond, uniformly bounded: for example
\(E_Q(\delta_C\ell_e)\le vE_Q\ell_e=2c_uc_v\).
Any needed joint limit of its retained quantities can therefore
be taken subsequentially without claiming an infinite-component
construction.

There are two distinct remaining issues. CTP17 asks for a
positive compensated original-current surplus, with the actual
complement rows. CTP28 pays a count correction for existing
positive physical bonds, but not the lower-transfer terms in
CTP23. Moreover CDS's two surviving neighbors are usually a
zero-coupling pair in the original graph. At a zero bond,
turning on the coupling can create component sets having zero
probability before the change; CTP20's ordinary likelihood score
would then need an additional creation measure. We do not
replace that measure by the original \(Q\), or use the
positive-bond payment to claim a bound on every CDS pair.

## 9. Provenance and concurrency

- [CE], especially CE3--CE13, and [MC], especially MC2--MC6,
  supply the unchanged original component identity and the
  contracted row formulas. CTP4 is the visited-component
  switching description; CTP6--CTP10 retain their polarized
  and compensated consequences. No current law is selected
  after observing a successful local geometry.
- [CDS], CDS25--CDS28, supplies the physical simultaneous star
  path and its adopted occurrence-wise fourth-Ursell order.
  CTP13--CTP18 keep \(F=X_D\) in that envelope and separate
  direct source removal from interaction loss.
- The monotonicity input is Camia--Jiang--Newman,
  [Monotonicity of Ursell functions in the Ising model][CJN],
  Theorem 1 and its nonnegative weighted contraction. It is
  used for zero-field pair ferromagnets, including repeated
  spin occurrences. No centered-plus or arbitrary-field
  cumulant order is asserted.
- Session 10's [EA] and [RA] were read in full at
  main@976572e071455ab92ea5c0dc8cb0996f9274673a, blobs
  d3b8cf3730950d42c10f28de9bcfeefe66c3a1d6 and
  92cc75d8f97794e25a5206d755b690c7faaca60d.
  EA proves the stronger coarse obstruction
  \((10/\tanh\beta)\mathcal L_T\ge4E_QR_T\).
  RA preserves the old complement on a paid bypass event
  and transports its actual source contact through normalized
  pendant-FK edges. Its joint bypass/contact mass remains
  unpaid. Neither statement supplies the lower surplus here;
  the present identities keep the cancellation instead of
  seeking smallness of that coarse adjacent tensor.
- CTP19--CTP30 are the new finite component-score,
  parity-count payment, and source-weighted consequences.
  There is no numerical experiment or unchanged-proof audit
  in this note. No fixed-time capture, all-scale Binder floor,
  pure scaling exponent, or conformal-limit conclusion follows.

[CE]: https://github.com/TheorySwampland/ising-model-cache/blob/dbd7f421b826bcaad5a90c724d0bde2847fcf375/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-exposure-budget.md
[CDS]: https://github.com/TheorySwampland/ising-model-cache/blob/dbd7f421b826bcaad5a90c724d0bde2847fcf375/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-star-decimation.md
[MC]: https://github.com/TheorySwampland/ising-model-cache/blob/e04d90de706a4a82e89c797d242ee8eb73fbcca2/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/mixed-current-budget.md
[CJN]: https://arxiv.org/html/2207.12247v2
[EA]: https://github.com/TheorySwampland/ising-model-cache/blob/976572e071455ab92ea5c0dc8cb0996f9274673a/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/exposure-amplitude-obstruction.md
[RA]: https://github.com/TheorySwampland/ising-model-cache/blob/976572e071455ab92ea5c0dc8cb0996f9274673a/research/critical-3d-ising-conformal-limit-phase-2-session-10/work/retained-contact-amplitude.md
