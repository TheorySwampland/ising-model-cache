# Two source-bearing centers, and a depth obstruction for an auxiliary odd budget

Date: 2026-10-27 (America/Los_Angeles). Phase 2, session 1. Author derivation; independent review is pending. The root guide and the complete unit entry were reread for this continuation. This manuscript advances the actual-response route; it does not independently re-audit the previous manuscripts. No numerical search or numerical certificate is a premise.

## Result

The all-strength even-response bound extends from one star to two adjacent source-bearing centers, each with arbitrarily many source leaves. The observation can be anywhere in the surrounding original tree. The constant is independent of both leaf counts, exterior branch sizes, observation count, source coefficients and edge couplings.

Let \(T\) be a finite free zero-field ferromagnetic tree with finite couplings. Its chosen core consists of an edge \(ab\), a set \(L\) of other neighbors of \(a\), and a set \(R\) of other neighbors of \(b\). Let

\[
 X=w_a\sigma_a+w_b\sigma_b+
      \sum_{i\in L}w_i\sigma_i+
      \sum_{j\in R}w_j\sigma_j,
 \qquad w_v\ge0,\qquad C=EX^2>0.
 \tag{DS1}
\]

There is no source outside this core in the initial theorem. Exact unobserved source decorations are included in §8.

For two independent original replicas set \(q_v=\sigma_v\tau_v\), and observe any deterministic set \(I\subseteq T\) through

\[
 O_j(t)=t u_jq_j+B_j(t),\qquad u_j\ge0.
 \tag{DS2}
\]

Keep the original definitions

\[
 G_{jk}=E\sigma_j\sigma_k,\qquad
 M=D_u(G_I\circ G_I)D_u,\qquad
 h_j=EX\sigma_j,\qquad
 A=C^{-2}\sum_{j\in I}u_j^2h_j^4.
 \tag{DS3}
\]

If \(\|M\|_{\mathrm{op}}\le1\), then the actual original even response obeys

\[
 \boxed{\operatorname{Var}(m_t)\le64t^2A
 \quad\text{for every }t\ge0,\qquad
 m_t=E[X^2/C\mid\mathscr Y_t].}
 \tag{DS4}
\]

The constant is not optimized. The preceding one-center \(8t^2A\) theorem and single-edge \(t^2A/8\) theorem retain their sharper constants in their stated classes.

The proof pays two new features. The output density is a mixture indexed by two correlated center signs, and the central edge carries source from both sides. The latter contribution cannot be bounded by revealing both center signs at zero cost. We handle it with one revealed center and an explicitly retained binary-prior density on the other side.

There is also a concrete obstruction to a tempting extension to arbitrary depth. On a homogeneous finite path, an auxiliary odd root-to-source response can exceed its proposed original root-weighted linear budget by an exponential factor, at one fixed Gaussian strength satisfying the original \(M\) condition. The proof in §9 uses an actual observation statistic. This rejects that auxiliary gluing estimate, not the even-response bound with \(A\); its original source is a single spin and has constant even response.

The older physical-deficit theorem remains broader: [frozen Phase 1 unit 3.3.4, tree-allocation-linear-budget-batch24.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tree-allocation-linear-budget-batch24.md) already proves \(\delta_X\ge A/2\) for arbitrary nonnegative forest sources. That result is credited, and is not a new consequence claimed here. The present increment concerns the actual Gaussian even response.

## 1. Observation branches and unchanged source budgets

The original tree edge products are independent with means \(\rho_e=\tanh J_e\). Consequently the overlap is exactly the pair Ising tree whose edge transmissions are \(\rho_e^2\), and

\[
 c_{jk}:=Eq_jq_k=G_{jk}^2.
 \tag{DS5}
\]

Delete every core edge. For a core vertex \(v\), let \(T_v\) be its resulting exterior component, and \(I_v=I\cap T_v\). In its independent free overlap experiment define

\[
 r_v=E_{T_v}[q_v\mid Y_v],\qquad
 B_v=\sum_{j\in I_v}u_j^2c_{vj}^2
     =\sum_{j\in I_v}u_j^2G_{vj}^4.
 \tag{DS6}
\]

Write \(P_v\) for that component's actual time-\(t\) output law. Its endpoint channel is symmetric, and its conditional likelihood is exactly

\[
 \frac{dP_v(\,\cdot\mid q_v=\varepsilon)}{dP_v}
 =1+\varepsilon r_v,\qquad \varepsilon=\pm1.
 \tag{DS7}
\]

The original tree has independent component channels conditional on the core spins. The product \(\bigotimes_vP_v\) will only be an auxiliary integration law for an exact original density.

Put

\[
 \rho=\tanh J_{ab},\quad s=\rho^2,\qquad
 \rho_i=\tanh J_{\mathrm{center}(i),i},\quad
 s_i=\rho_i^2
 \quad(i\in L\cup R).
 \tag{DS8}
\]

For the channel bookkeeping define
\(\alpha_a=\alpha_b=1\) and \(\alpha_i=s_i\) on leaves. These \(\alpha_v\)'s are not source-variance ratios and do not add physical edges.

The original matrix condition gives

\[
 \boxed{
 B_v\le1,\qquad
 T_L:=B_a+\sum_{i\in L}s_i^2B_i\le1,\qquad
 T_R:=B_b+\sum_{j\in R}s_j^2B_j\le1.}
 \tag{DS9}
\]

The compression is the one from the preceding star manuscript, and applies to any connected tree core: use the disjoint unit observation vectors
\((u_jc_{vj}/\sqrt{B_v})_{j\in I_v}\). Their off-diagonal compressed entries equal
\(\sqrt{B_vB_w}c_{vw}\), and their diagonal entries are at least \(B_v\), because
\(c_{j\ell}\ge c_{vj}c_{v\ell}\) within \(T_v\). Hence

\[
 D_{\sqrt B}c_{\mathrm{core}}D_{\sqrt B}\preceq I.
 \tag{DS10}
\]

Each principal star block has the rank-one component
\((1,s_i)_{i\in L}(1,s_i)_{i\in L}^{T}\), or its right analogue, giving (DS9). One may also retain
\(T_L+s^2T_R\le1\) and \(T_R+s^2T_L\le1\) by taking the \(aa\) and \(bb\) entries of
\(c_{\mathrm{core}}D_Bc_{\mathrm{core}}\preceq c_{\mathrm{core}}\). Only \(T_L+T_R\le2\) is needed below.

For an observation \(j\in T_v\), all source-to-\(j\) paths pass through \(v\), so

\[
 h_j=h_vG_{vj},\qquad
 A=A_L+A_R,
 \quad
 A_L=C^{-2}\sum_{v\in\{a\}\cup L}B_vh_v^4,\quad
 A_R=C^{-2}\sum_{v\in\{b\}\cup R}B_vh_v^4.
 \tag{DS11}
\]

Thus no observation in an exterior branch is dropped and no signal is renormalized.

### The paid endpoint moment input

The preceding manuscript proves, for these actual branch channels, that

\[
 dr_v=(1-r_v^2)\sum_{j\in I_v}u_j\theta_j\,dW_j,
 \qquad 0\le\theta_j\le c_{vj}.
 \tag{DS12}
\]

It follows from multiplying the exact conditional transition slopes along a tree path. In particular

\[
 E_{P_v}r_v^2\le tB_v,\qquad
 E_{P_v}\frac{r_v^2}{\sqrt{1-r_v^2}}
 \le x(tB_v),\qquad
 x(t)=\frac23(e^{3t/2}-1).
 \tag{DS13}
\]

These are [retained-response-04.md](retained-response-04.md), SR14–SR21, reused without a new review. For clarity, the integrability estimate comes from applying the stopped generator to
\(g(r)=r^2/\sqrt{1-r^2}\):
\(\mathcal Lg\le B_v(1+\tfrac32g)\), then Gronwall and Fatou.

## 2. Exact original source decomposition across the central edge

Define the two one-sided original source potentials

\[
 F_L=w_a+\sum_{i\in L}w_i\rho_i,\qquad
 F_R=w_b+\sum_{j\in R}w_j\rho_j.
 \tag{DS14}
\]

Then

\[
 h_a=F_L+\rho F_R,\qquad h_b=F_R+\rho F_L,\qquad
 h_i=w_i+\rho_i(h_{\mathrm{center}(i)}-\rho_iw_i).
 \tag{DS15}
\]

For any core edge \(e\), write

\[
 U_e=q_xq_y,\qquad
 \kappa_e=\frac{\rho_e}{1+\rho_e^2},\qquad
 \xi_e=E[\sigma_x\sigma_y\mid U_e]-\rho_e
      =\kappa_e(U_e-\rho_e^2).
 \tag{DS16}
\]

These centered variables are independent under the free core overlap law. Let \(\xi_c\) denote the central one, and define

\[
 k_e=\rho_e(1-\rho_e^2),\qquad
 v_e=E\xi_e^2=
       \frac{\rho_e^2(1-\rho_e^2)}{1+\rho_e^2}.
 \tag{DS17}
\]

Let

\[
 L_1=\sum_{i\in L}w_i\xi_i,\quad
 R_1=\sum_{j\in R}w_j\xi_j,\qquad
 H_L=F_L+L_1,\quad H_R=F_R+R_1.
 \tag{DS18}
\]

The \(H\)'s are the original conditional source-to-center means. For example
\(H_L=w_a+\sum_{i\in L}w_i\kappa_i(1+U_i)\ge0\).

Direct expansion of \(X^2\) gives

\[
 m(q)-1=N_0(q)+N_c(q),
 \tag{DS19}
\]

\[
 \begin{aligned}
 N_0=\frac2C\bigg[
 &\sum_{i\in L\cup R}b_i\xi_i
 +\sum_{\substack{i<j\\i,j\text{ on the same side}}}
          w_iw_j\xi_i\xi_j
 +\rho\sum_{\substack{i\in L\\j\in R}}w_iw_j\xi_i\xi_j
 \bigg],\\
 b_i&=w_i(h_{\mathrm{center}(i)}-\rho_iw_i),\qquad
 N_c=\frac2C\,\xi_cH_LH_R.
 \end{aligned}
 \tag{DS20}
\]

Both \(N_0\) and \(N_c\) have mean zero. The first term is independent of \(\xi_c\); the second retains the source-bearing central edge. This decomposition is exact under the same original two-replica law.

For example, the original cross-side contribution is
\(2(\rho+\xi_c)(F_L+L_1)(F_R+R_1)\).
The terms \(2\rho F_RL_1\) and \(2\rho F_LR_1\) have been included in the global \(b_i\)'s in (DS20). No source cross term has been omitted.

The useful coefficient estimates are

\[
 b_ik_i\le h_i^2/4,\qquad
 w_i\le h_i,\qquad
 h_i\ge\rho_i h_{\mathrm{center}(i)}.
 \tag{DS21}
\]

They follow immediately from (DS15), nonnegative weights, and arithmetic–geometric mean. All formulas include zero couplings without division by a transmission.

## 3. The two-center output density

For the left and right groups of component messages put

\[
 P_L^\pm=\prod_{v\in\{a\}\cup L}(1\pm\alpha_vr_v),
 \qquad
 P_R^\pm=\prod_{v\in\{b\}\cup R}(1\pm\alpha_vr_v).
 \tag{DS22}
\]

The actual output density relative to \(P_\otimes=\bigotimes_vP_v\) is

\[
 \boxed{
 D=
 \frac{1+s}{4}(P_L^+P_R^++P_L^-P_R^-)
 +\frac{1-s}{4}(P_L^+P_R^-+P_L^-P_R^+).}
 \tag{DS23}
\]

It is positive at every finite Gaussian time. Each simultaneous-flip pair in this formula has geometric mean
\(\prod_v\sqrt{1-\alpha_v^2r_v^2}\), so

\[
 D\ge\prod_v\sqrt{1-\alpha_v^2r_v^2}.
 \tag{DS24}
\]

To describe the numerator, let \(\mathcal E_L,\mathcal O_L\) denote even and odd projection under simultaneous reversal of all left messages; define the right projections similarly. The two-center expectation acts on monomials through

\[
 \mathcal T_s=\mathcal E_L\mathcal E_R+
                  s\,\mathcal O_L\mathcal O_R.
 \tag{DS25}
\]

Thus it retains even-even monomials with coefficient one, odd-odd monomials with coefficient \(s\), and kills the other two parity classes.

Set \(P_{\mathrm{all}}=\prod_v(1+\alpha_vr_v)\), and form

\[
 \begin{aligned}
 \mathcal L&=\sum_{i\in L\cup R}b_ik_ir_i
                     \prod_{v\ne i}(1+\alpha_vr_v),\\
 \mathcal Q_\rho
 &=\sum_{\substack{i<j\\i,j\in L\cup R}}
      \gamma_{ij}w_iw_jk_ik_jr_ir_j
                     \prod_{v\ne i,j}(1+\alpha_vr_v),
 \end{aligned}
 \tag{DS26}
\]

where \(\gamma_{ij}=1\) on the same side and \(\gamma_{ij}=\rho\) across sides. For each side also put

\[
 \begin{aligned}
 \mathcal U_L&=
 F_LP_L^+ +
 \sum_{i\in L}w_ik_ir_i
              \prod_{\substack{v\in\{a\}\cup L\\v\ne i}}
                    (1+\alpha_vr_v),\\
 \mathcal U_R&=
 F_RP_R^+ +
 \sum_{j\in R}w_jk_jr_j
              \prod_{\substack{v\in\{b\}\cup R\\v\ne j}}
                    (1+\alpha_vr_v).
 \end{aligned}
 \tag{DS27}
\]

Then the exact centered-source numerator is

\[
 \boxed{
 \mathcal N=
 \frac2C\left[
 \mathcal T_s(\mathcal L+\mathcal Q_\rho)
 +k_c(\mathcal O_L\mathcal U_L)
       (\mathcal O_R\mathcal U_R)
 \right],\qquad k_c=\rho(1-\rho^2).}
 \tag{DS28}
\]

To see the central factor, use the exact cancellation

\[
 (1+s q_aq_b)\xi_c
 =\kappa_c(1-s^2)q_aq_b
 =k_cq_aq_b.
 \tag{DS29}
\]

Every ordinary leaf insertion gives
\(E[\xi_i(1+r_iq_i)\mid q_{\mathrm{center}}]
 =k_ir_iq_{\mathrm{center}}\).
These identities applied to (DS20) prove (DS28).

In particular, under the actual original output law,

\[
 m_t-1=\mathcal N/D,\qquad
 \boxed{\operatorname{Var}(m_t)
 =E_{P_\otimes}\frac{\mathcal N^2}{D}.}
 \tag{DS30}
\]

The reciprocal denominator is present in every subsequent bound.

## 4. A weak-strength bound independent of both leaf counts

Use the even component weights

\[
 W_v=E_{P_v}(1-\alpha_v^2r_v^2)^{-1/2},\qquad
 dP_v^\#=W_v^{-1}(1-\alpha_v^2r_v^2)^{-1/2}dP_v,
 \qquad \tau_v=E_{P_v^\#}r_v^2.
 \tag{DS31}
\]

The endpoint input (DS13), the same convexity estimate used in the preceding manuscript, and (DS9) give

\[
 \tau_v\le x(t)B_v,\qquad
 \prod_vW_v\le
 \exp\!\left(x(t)\sum_v\alpha_v^2B_v\right)
 \le e^{2x(t)}.
 \tag{DS32}
\]

Together with (DS24) and (DS30),

\[
 \operatorname{Var}(m_t)
 \le\left(\prod_vW_v\right)
          E_{\otimes P_v^\#}\mathcal N^2.
 \tag{DS33}
\]

The weighted laws are independent and symmetric. Multiaffine squared norms can therefore be computed by replacing \(r_v\) with \(\sqrt{\tau_v}\varepsilon_v\), where the \(\varepsilon_v\)'s are independent fair signs.

Write

\[
 x_v=\alpha_v\sqrt{\tau_v},\qquad
 y_i=b_ik_i\sqrt{\tau_i},\qquad
 z_i=w_ik_i\sqrt{\tau_i}
 \quad(i\in L\cup R),
 \tag{DS34}
\]

with \(y_a=y_b=z_a=z_b=0\), and set

\[
 \mathsf P=\prod_v(1+x_v^2),\qquad
 \mathsf X=\sum_vx_v^2,\qquad
 \mathsf H=\sum_v\tau_vh_v^4.
 \tag{DS35}
\]

Their left and right partial sums are denoted by subscripts \(L,R\). The original budgets imply

\[
 \mathsf X\le2x(t),\qquad
 \mathsf H\le x(t)C^2A,\qquad
 \mathsf P\le e^{2x(t)}.
 \tag{DS36}
\]

### Noncentral polynomial

The source coefficient bounds give

\[
 \sum_i y_i^2\le\mathsf H/16,\qquad
 \left(\sum_i z_i^2\right)^2\le\mathsf X\mathsf H.
 \tag{DS37}
\]

The second inequality follows from
\(z_i^2\le h_i^2\alpha_i\tau_i\) and Cauchy–Schwarz.

The shared-coordinate polynomial estimates from SR33–SR34 of the preceding manuscript now give

\[
 \left\|\mathcal T_s(\mathcal L+\mathcal Q_\rho)\right\|_2
 \le
 \sqrt{\mathsf P\mathsf X\mathsf H}\,
 c_1(\mathsf X),
 \qquad
 c_1(z)=\frac1{2\sqrt2}+
                   \sqrt{\frac12+z+\frac{z^2}{4}}.
 \tag{DS38}
\]

Their use here does not assume positive actual posterior Gram entries. Under the auxiliary independent signs, \(\mathcal T_s\) is a diagonal contraction on the globally even monomials. The coefficients of \(\mathcal Q_\rho\) lie between zero and those of the complete quadratic insertion polynomial, since \(0\le\gamma_{ij}\le1\). The squared-norm calculation for that complete polynomial explicitly sums coincident pairs, pairs sharing one index, and disjoint pairs; its upper bound is
\(\mathsf P(\tfrac12+\mathsf X+\mathsf X^2/4)(\sum z_i^2)^2\).
The linear insertion has even squared norm at most
\(2\mathsf P\mathsf X\sum y_i^2\).
One triangle inequality between these two entire polynomials gives (DS38).

### Central polynomial

For one side, the odd part of the ordinary product has squared norm at most
\(\mathsf P_L\mathsf X_L\). The complete linear insertion with coefficients \(z_i\) has squared norm at most
\(\mathsf P_L(1+\mathsf X_L)\sum_{i\in L}z_i^2\).
Thus

\[
 \|\mathcal O_L\mathcal U_L\|_2
 \le
 \sqrt{\mathsf P_L}\left[
 F_L\sqrt{\mathsf X_L}
 +\sqrt{(1+\mathsf X_L)\sum_{i\in L}z_i^2}
 \right].
 \tag{DS39}
\]

These two elementary product identities include the center channel as an ordinary coordinate.

The last estimate in (DS21), also at the center itself, implies

\[
 \mathsf H_L\ge h_a^4\mathsf X_L\ge F_L^4\mathsf X_L,
 \qquad
 \sum_{i\in L}z_i^2\le
               \sqrt{\mathsf H_L\mathsf X_L}.
 \tag{DS40}
\]

Consequently

\[
 \|\mathcal O_L\mathcal U_L\|_2
 \le
 \sqrt{\mathsf P_L}\,
 (1+\sqrt{1+\mathsf X_L})
 (\mathsf H_L\mathsf X_L)^{1/4}.
 \tag{DS41}
\]

The right analogue has exactly the same form. The two auxiliary component groups are independent. Since
\(\mathsf H_L\mathsf H_R\le\mathsf H^2/4\) and
\(\mathsf X_L\mathsf X_R\le\mathsf X^2/4\),

\[
 k_c\|(\mathcal O_L\mathcal U_L)
            (\mathcal O_R\mathcal U_R)\|_2
 \le
 \sqrt{\mathsf P\mathsf X\mathsf H}\,
 \frac{k_c}{2}(1+\sqrt{1+\mathsf X})^2.
 \tag{DS42}
\]

The central coupling does not create a singular factor. Indeed
\(k_c^2=\rho^2(1-\rho^2)^2\le4/27\), so \(k_c\le2/5\).

Combining (DS28), (DS32)–(DS42) proves, for every finite \(t\),

\[
 \boxed{
 \operatorname{Var}(m_t)\le F_D(t)A,}
 \tag{DS43}
\]

\[
 F_D(t)=8e^{4x(t)}x(t)^2
 \left[
 \frac1{2\sqrt2}+
 \sqrt{\frac12+2x(t)+x(t)^2}
 +\frac15(1+\sqrt{1+2x(t)})^2
 \right]^2.
 \tag{DS44}
\]

This is a dimension-free bound with the original \(A\). Its quadratic small-strength behavior will be combined with a less expensive large-strength argument.

## 5. A large-strength bound for the noncentral contribution

Let \(N_{0,t}=E[N_0\mid\mathscr Y_t]\), and similarly \(N_{c,t}\). First enlarge the observation by both center signs for \(N_0\) only:

\[
 E N_{0,t}^2
 \le E\big(E[N_0\mid Y,q_a,q_b]^2\big).
 \tag{DS45}
\]

This is valid without a zero-strength cost because \(N_0\) is independent of the central edge variable and has conditional mean zero given the two centers.

Given the centers, the predicted leaf variables
\(\widehat\xi_i=E[\xi_i\mid Y_i,q_{\mathrm{center}(i)}]\)
are independent and centered. Their variances, denoted \(d_i\), are independent of the signs of the centers. Let
\(\eta_i=E_{P_i}r_i^2\le tB_i\). The exact symmetric binary-channel comparison from SR39–SR40 gives

\[
 d_i\le v_i\eta_i.
 \tag{DS46}
\]

It retains the biased-output density \(1+s_ir_i\): the explained variance fraction for an input of mean \(s_i\) is
\((1-s_i^2)E_{\mathrm{fair}}[r_i^2/(1-s_i^2r_i^2)]\le\eta_i\).

The linear and distinct quadratic monomials in the \(\widehat\xi_i\)'s are orthogonal. Since the cross-side coefficient \(\rho\) is at most one,

\[
 E N_{0,t}^2
 \le\frac4{C^2}\left[
 \sum_i b_i^2d_i+
 \frac12\left(\sum_i w_i^2d_i\right)^2
 \right].
 \tag{DS47}
\]

The first term is at most \(tA/4\), because \(b_i^2v_i\le h_i^4/16\). For the second, \(v_i\le s_i\), \(w_i\le h_i\), and (DS9) give

\[
 \left(\sum_i w_i^2d_i\right)^2
 \le
 \left(\sum_i\eta_i h_i^4\right)
 \left(\sum_i\eta_i s_i^2\right)
 \le2t^2C^2A.
 \tag{DS48}
\]

Therefore

\[
 \boxed{E N_{0,t}^2\le(t/4+4t^2)A.}
 \tag{DS49}
\]

No actual covariance between \(N_{0,t}\) and \(N_{c,t}\) has been assigned a sign.

## 6. The central contribution: one center reveal and a real density

Revealing both center signs for \(N_c\) would already reveal \(\xi_c\) at zero Gaussian strength. That would leave an observation-independent term and would not pay the required source budget. Instead reveal only \(q_a\).

Given \(q_a\), the left and right experiments are independent, and

\[
 E[N_c\mid Y,q_a]
 =\frac2C\,\widehat H_L(Y_L,q_a)\,
       E[\xi_cH_R\mid Y_R,q_a].
 \tag{DS50}
\]

The left factor satisfies

\[
 E[\widehat H_L^2\mid q_a]=F_L^2+Z_L,\qquad
 Z_L=\sum_{i\in L}w_i^2d_i
 \le tC\sqrt{A_LT_L}.
 \tag{DS51}
\]

The last bound uses (DS46), Cauchy–Schwarz, and the original signal identity (DS11).

### Removing the right-root bias with its correct reciprocal

Consider the actual free experiment on the right tree after cutting \(ab\). Let

\[
 r_b^{\,R}=E_R[q_b\mid Y_R],\qquad
 \mathcal B_R=E_R[q_bH_R\mid Y_R].
 \tag{DS52}
\]

Both are odd under simultaneous output reversal. Conditional on \(q_a=+1\), the right prior is tilted by \(1+s q_b\); its output density relative to the free right output is exactly \(1+s r_b^{\,R}\). Algebra gives

\[
 E[\xi_cH_R\mid Y_R,q_a=+1]
 =\frac{k_c\mathcal B_R}{1+s r_b^{\,R}}.
 \tag{DS53}
\]

For \(q_a=-1\), use the corresponding sign reversal. Squaring under the actual biased output law, then using free-output symmetry, gives

\[
 \begin{aligned}
 E\big[E[\xi_cH_R\mid Y_R,q_a]^2\mid q_a\big]
 &=k_c^2 E_R\frac{\mathcal B_R^2}
                         {1-s^2(r_b^{\,R})^2}\\
 &\le v_c E_R\mathcal B_R^2,\qquad
 v_c=\frac{k_c^2}{1-s^2}
    =\frac{\rho^2(1-\rho^2)}{1+\rho^2}.
 \end{aligned}
 \tag{DS54}
\]

Thus the reciprocal is controlled by the actual central-edge source coefficient. It is not replaced by an unweighted free output at the outset.

### Why the odd response is paid on this geometry

On the right star one has the exact identity

\[
 q_bH_R
 =\left(w_b+\sum_{j\in R}w_j\kappa_j\right)q_b
   +\sum_{j\in R}w_j\kappa_j q_j.
 \tag{DS55}
\]

This is a nonnegative linear source for the overlap pair Ising tree. Its arbitrary-field covariance with an observed overlap spin is nonnegative by FKG and bounded by its zero-field covariance by DSS. The innovation equation consequently gives

\[
 E_R\mathcal B_R^2\le tJ_R,
 \tag{DS56}
\]

\[
 J_R=\sum_{j\in I\text{ on the right}}
         u_j^2(G_{bj}h_j^R)^2
     =\sum_{v\in\{b\}\cup R}B_vG_{bv}^2(h_v^R)^2.
 \tag{DS57}
\]

Here \(h_j^R=E_R[X_R\sigma_j]\) refers to the original source restricted to the right tree. The zero-field covariance in (DS56) is
\(E_R[(q_bH_R)q_j]=G_{bj}h_j^R\), either from (DS55) or directly from the two independent original replicas. The second equality in (DS57) restores all exterior observations exactly.

Two source-sensitive estimates now suffice:

\[
 J_R\le C\sqrt{A_RT_R},
 \qquad
 v_cF_L^2J_R\le C^2A_R/16.
 \tag{DS58}
\]

For the first use \(h_v^R\le h_v\) and Cauchy–Schwarz. For the second use

\[
 h_v=h_v^R+\rho F_LG_{bv}
 \quad(v\text{ on the right}),
\]

and \(v_c\le\rho^2\). Each summand satisfies
\(v_cF_L^2G_{bv}^2(h_v^R)^2\le h_v^4/16\).
This is where the influence of the source on the opposite side is paid by the original \(A\).

From (DS50)–(DS58),

\[
 \begin{aligned}
 E N_{c,t}^2
 &\le\frac4{C^2}(F_L^2+Z_L)v_ctJ_R\\
 &\le tA_R/4+
       4v_ct^2\sqrt{A_LA_RT_LT_R}\\
 &\le(t/4+2t^2)A.
 \end{aligned}
 \tag{DS59}
\]

The last line uses \(v_c\le1\), \(T_L,T_R\le1\), and
\(\sqrt{A_LA_R}\le A/2\). Cases with zero couplings or zero one-sided source are included by the undivided expressions.

Finally, retain the possible cross term by the elementary bound
\(E(U+V)^2\le2EU^2+2EV^2\). Equations (DS19), (DS49), and (DS59) prove

\[
 \boxed{\operatorname{Var}(m_t)\le(t+12t^2)A
       \quad\text{for every }t\ge0.}
 \tag{DS60}
\]

This large-strength estimate and the weak bound concern the same actual response and the same original signal.

## 7. The explicit all-strength constant

For \(0<t\le1/16\),

\[
 x(t)/t\le32/29,\qquad x(t)\le2/29,\qquad
 e^{4x(t)}\le29/21.
 \tag{DS61}
\]

These follow from \(e^z\le(1-z)^{-1}\). At
\(0\le z=2x(t)\le4/29\),

\[
 c_1(z)\le\frac38+\frac56=\frac{29}{24}.
 \tag{DS62}
\]

Indeed \(1/(2\sqrt2)\le3/8\) and
\(\tfrac12+z+z^2/4\le25/36\). Also

\[
 \frac15(1+\sqrt{1+z})^2
 \le\frac15(2+z/2)^2
 \le\frac{720}{841}<\frac78.
 \tag{DS63}
\]

Thus the square bracket in (DS44) is at most \(25/12\), giving the exact bound

\[
 F_D(t)/t^2
 \le8\frac{29}{21}
           \left(\frac{32}{29}\right)^2
           \left(\frac{25}{12}\right)^2
 =\frac{320000}{5481}<64.
 \tag{DS64}
\]

For \(t\ge1/16\), (DS60) is at most \(28t^2A\). At zero the response is constant. This proves (DS4). More precisely, the proof retains

\[
 \operatorname{Var}(m_t)\le
       \min\{F_D(t),\,t+12t^2\}A.
 \tag{DS65}
\]

## 8. Exact enlargements of the model class

The one-terminal source reduction used in the preceding manuscripts remains exact. Suppose an original finite ferromagnetic graph has a retained tree, all observations lie on that tree, and every removed connected component attaches to at most one retained vertex. Removed components may contain cycles and positive source. Their exact source means are nonnegative multiples of the sole terminal spin, their conditional variances are constant, and their partition factors preserve the retained free pair tree.

If the resulting projected source \(P=E[X\mid\sigma_T]\) is supported on a two-center core of the form (DS1), write \(C_*=EP^2\), \(\alpha=C_*/C\). Then

\[
 m_t-1=\alpha(m_{*,t}-1),\qquad
 A=\alpha^2A_*,\qquad M=M_*.
 \tag{DS66}
\]

The \(64t^2A\) bound therefore transfers to the original source with no additional factor. At \(C_*=0\), both the retained response and \(A\) are zero in the relevant centered sense.

Unobserved source-free corridors can be integrated into effective core edges when this removes neither declared observations nor unprojected source. An observed vertex in a corridor cannot be discarded this way. Independent forest components satisfying the two-center hypothesis add with the same squared source-variance weights in their response variance and their \(A\).

The fixed finite source and finite observation theorem also passes to the free state on a locally finite tree. This is a statement about that tree state, not the critical cubic state.

## 9. A genuine depth obstruction for the auxiliary odd estimate

The linear identity (DS55) is special to one source shell. A natural attempted iteration would replace (DS56) on an arbitrary source-bearing tree by

\[
 E\!\left(E[q_oE(X\sigma_o\mid q)\mid Y_t]^2\right)
 \ \le\ Kt\sum_{j\in I}u_j^2G_{oj}^2(EX\sigma_j)^2
 \tag{DS67}
\]

with a universal \(K\). This candidate is false even on homogeneous paths with bounded degree, fixed finite coupling and one fixed observation strength.

### Actual path, source and admissible observation

Take the original path with vertices \(0,\ldots,n\), every edge transmission
\(\rho=1/2\), and the positive source \(X=\sigma_n\). The overlap transmission is \(s=1/4\). Observe every path vertex with

\[
 u_j^2=3/5,\qquad t=20/3.
 \tag{DS68}
\]

Since \(c_{jk}=s^{|j-k|}\), every row sum is at most
\((1+s)/(1-s)=5/3\). Therefore the original matrix \(M=(3/5)c\) has norm at most one.

Define the actual odd root-to-source variable

\[
 \begin{aligned}
 F_n(q)&=q_0E[\sigma_n\sigma_0\mid q]\\
 &=q_0\left(\frac{2\rho}{1+\rho^2}\right)^n
       1_{\{q_0=q_1=\cdots=q_n\}}
 =q_0(4/5)^n1_{\{\mathrm{all\ overlaps\ equal}\}}.
 \end{aligned}
 \tag{DS69}
\]

Its covariance with any single overlap is

\[
 E[F_nq_j]=G_{0j}G_{nj}=\rho^n.
 \tag{DS70}
\]

The candidate budget on the right of (DS67), without its proposed \(K\), is exactly

\[
 t\sum_{j=0}^n u_j^2G_{0j}^2G_{nj}^2
 =4(n+1)\rho^{2n}.
 \tag{DS71}
\]

### A finite-strength observation statistic

At the fixed time in (DS68), the standardized Gaussian observations are
\(2q_j+Z_j\). Let \(\widehat q_j\) be their signs and let
\(p=P(\widehat q_j=q_j)\). Conditional on \(q\), the errors are independent. Gaussian symmetry and the variance-one Chebyshev bound give

\[
 p\ge7/8.
 \tag{DS72}
\]

Indeed \(P(Z\le-2)=\tfrac12P(|Z|\ge2)\le1/8\). No decimal normal-tail approximation is needed.

Use the bounded actual-output statistic

\[
 T_n(Y)=
 1_{\{\widehat q_0=\cdots=\widehat q_n=+1\}}
 -
 1_{\{\widehat q_0=\cdots=\widehat q_n=-1\}}.
 \tag{DS73}
\]

Put \(a=(1+s)/2=5/8\), the overlap edge agreement probability. The event of all original overlaps being equal has probability \(a^n\). Hence

\[
 E[F_nT_n]
 =\rho^n\{p^{\,n+1}-(1-p)^{\,n+1}\}.
 \tag{DS74}
\]

We also have the exact upper bound

\[
 ET_n^2\le a^n.
 \tag{DS75}
\]

Here is a short transfer-matrix derivation. For the stationary overlap chain let
\[
 P=\begin{pmatrix}a&1-a\\1-a&a\end{pmatrix},
 \quad D=\operatorname{diag}(p,1-p),
 \quad K=D^{1/2}PD^{1/2},
 \quad v=2^{-1/2}(\sqrt p,\sqrt{1-p})^T.
 \]
Then \(P(\widehat q_j=+1\ \forall j)=v^TK^nv\).
The matrix \(K\) is positive semidefinite, has trace \(a\), and
\(\|v\|^2=1/2\), so this probability is at most \(a^n/2\).
The all-minus event has the same probability, proving (DS75).

Projecting the actual conditional expectation of \(F_n\) onto \(T_n\), and using (DS72)–(DS75), now gives

\[
 \begin{aligned}
 E\big(E[F_n\mid Y_t]^2\big)
 &\ge\frac{\rho^{2n}
        \{p^{\,n+1}-(1-p)^{\,n+1}\}^2}{a^n}\\
 &\ge\frac9{16}\rho^{2n}
                 \left(\frac{49}{40}\right)^n.
 \end{aligned}
 \tag{DS76}
\]

For the second line,
\(p^{n+1}-(1-p)^{n+1}\ge
(7/8)^{n+1}(1-7^{-(n+1)})\ge(7/8)^{n+1}(6/7)\).

Dividing (DS76) by the actual proposed budget (DS71) yields

\[
 \boxed{
 \frac{E(E[F_n\mid Y_{20/3}]^2)}
      {(20/3)\sum_j u_j^2G_{0j}^2G_{nj}^2}
 \ge\frac9{64(n+1)}
        \left(\frac{49}{40}\right)^n\longrightarrow\infty.}
 \tag{DS77}
\]

Thus no universal \(K\) makes (DS67) true. This is an analytic finite-model family and a finite Gaussian observation, with the unchanged original \(M\) condition. It is not merely a full-observation or zero-strength calculation.

### What this obstruction does and does not say

The original source here is \(X=\sigma_n\), so \(X^2=1\) and the actual even response is identically one. The example therefore does not disprove
\(\operatorname{Var}(m_t)\le Ct^2A\), on trees or elsewhere. It disproves the narrower odd-root budget that would extend (DS56) without new source terms.

The mechanism is explicit: a noisy observation of an entire long aligned path detects an odd root-to-source event more efficiently than the sum of its individual root-weighted covariances. A general-tree proof must retain additional source contributions or a different budget; it cannot iterate the root-weighted linear estimate as if (DS55) remained linear.

## 10. Remaining scope and source record

This manuscript proves a genuine larger actual-source class: two adjacent centers, arbitrarily many leaves on either side, and arbitrary exterior observation trees. Its constants do not grow with the two leaf counts. It does not prove a constant independent of the number of source-bearing branching levels in an arbitrary tree.

The source-bearing central edge is the new issue relative to the previous star theorem. Its response is paid by (DS53)–(DS59), including the actual biased-output reciprocal and the opposite-side contribution to the original \(h_v\). Revealing both centers for that term, or inserting a general odd-source covariance domination, would be unjustified. The latter shortcut is now ruled out by (DS77).

The critical cubic retained marginal and its nonlinear source predictor remain outside the pair-tree representation. The small discarded-response budgets in [retained-response-02.md](retained-response-02.md) are unchanged. The surviving original-grid predictor estimate, an original macroscopic \(A\) floor, fixed pure-power amplitude, full-sequence high-order limits and full Möbius covariance are not proved.

Inputs and attribution:

* [retained-response-04.md](retained-response-04.md), SR9–SR21 and SR33–SR34: the original observation-branch compression, normalized endpoint filtering bound, reciprocal-weight integrability, and the explicit polynomial shared-coordinate sums. These are previous local results reused here; their proof was not reclassified as a new batch result.
* [retained-response-03.md](retained-response-03.md): the exact pair-tree overlap representation, the entrywise DSS/Perron scope, and the earlier single-edge response class.
* [Frozen Phase 1 unit 3.3.6, gaussian-allocation-observation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), GA1–GA20: the original Gaussian experiment, innovation calculus, signal \(A\), and the even-response interface. These definitions and prior identities are preserved.
* Ding, Song and Sun, [A New Correlation Inequality for Ising Models with External Fields, Corollary 1.3](https://arxiv.org/pdf/2107.09243): the already adopted entrywise arbitrary-field spin covariance bound. It is applied in (DS56) only after (DS55) identifies a positive linear source in the actual overlap pair Ising tree.
* [Frozen Phase 1 unit 3.3.4, tree-allocation-linear-budget-batch24.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tree-allocation-linear-budget-batch24.md): the broader, older forest physical-deficit theorem \(\delta_X\ge A/2\). It does not assert the Gaussian even-response estimate proved here.
* [provenance-01.md](provenance-01.md) records the prior status of the full signed field-envelope Loewner theorem from frozen Phase 1 unit 3.3.2. No new Loewner theorem is claimed or used to infer higher source-cumulant signs.

Every frozen Phase 1 link is at ad44e35149b82033b1705c47aabe30227b469c73. No session-2 result is required for this proof. All new two-center formulas and the path obstruction are derived above. Only this new manuscript was written in this continuation; no status or earlier manuscript was changed.
