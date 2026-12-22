# Integrating the native thermal score at the critical endpoint

This note continues the same vacuum-compensation calculation. On the
bounded-height SQ branch, the inherited two-point envelope controls the
**actual auxiliary subcritical bubble** logarithmically all the way to the
critical endpoint. This supplies a uniform, integrable thermal-score bound
in arbitrary deleted backgrounds. It justifies a restricted signed-score
integral under the original critical record law and removes its very small
temperature interval at an explicit \(o(1)\) cost.

The exact likelihood also controls the negative part of the effective
exponent by the same source ratio. It therefore converts the remaining
positive-part target into a signed integral over a specified temperature
interval. A still lower subcritical base law approximates all the relevant
restricted expectations with a vanishing error, including the sparse
compensated observable. The requisite lower bound on the mean heat loss
in that interval is not proved here.

## The auxiliary bubble on the bounded-height branch

Assume the unbounded bounded-height SQ subsequence of
[native-vacuum-exterior.md, (IT15)](native-vacuum-exterior.md). Fixing any
lattice distance and then sending the selected scale beyond it gives
\[
 G_c(x)\le C(1+|x|_\infty)^{-3/2}
 \qquad(x\in\mathbb Z^3).
 \tag{TS1}
\]
This is the global upper already used after (IT21) of that note, not a
claimed two-sided power law or an assumed critical exponent.

For \(0<\beta<\beta_c\), let
\[
 \chi_\beta=\sum_xG_\beta(x),\qquad
 B_\beta=\sum_xG_\beta(x)^2,\qquad d=\beta_c-\beta.
\]
Here \(G_\beta\) is the full-lattice subcritical free two-point function.
GKS gives \(G_\beta\le G_c\). For any integer \(T\ge1\), (TS1) gives
\[
 \begin{aligned}
 \sum_{|x|_\infty\le T}G_\beta(x)^2
      &\le C\log(2+T),\\
 \sum_{|x|_\infty>T}G_\beta(x)^2
      &\le C(1+T)^{-3/2}\chi_\beta .
 \end{aligned}
 \tag{TS2}
\]
Choose \(T=\lceil\chi_\beta^{2/3}\rceil\); \(\chi_\beta\ge1\) includes
the on-site contribution. Thus
\[
 \boxed{\quad B_\beta\le C\log(2+\chi_\beta).\quad}
 \tag{TS3}
\]

Use the inherited **same-temperature** susceptibility inequality NMT11,
\[
 \beta B_\beta\chi_\beta'
       \ge\chi_\beta(\chi_\beta-B_\beta),
 \tag{TS4}
\]
together with the inherited critical free-state divergence
\(\chi_\beta\uparrow\infty\). These inputs, including the infinite derivative
and the free-state endpoint, are stated and proved in NMT
§3.2; no extra comparison between critical and subcritical bubbles is
inserted.

Choose a fixed sufficiently large \(H_0\) so that
\(C\log(2+x)\le x/2\) for \(x\ge H_0\).
When \(\chi_\beta\ge H_0\), (TS3)--(TS4) give
\[
 \chi_\beta'\ge
       c\,\frac{\chi_\beta^2}{\log(2+\chi_\beta)}.
\]
Define
\[
 F(x)=\int_x^\infty\frac{\log(2+t)}{t^2}\,dt.
\]
Then \(F\) decreases to zero and
\(F(x)\le C\log(2+x)/x\) for \(x\ge1\). The chain rule gives
\[
 \frac{d}{d\beta}F(\chi_\beta)\le-c.
\]
Once the threshold holds, susceptibility monotonicity preserves it up to
\(\beta_c\). Integrating to that endpoint therefore yields
\[
 d\le C\,\frac{\log(2+\chi_\beta)}{\chi_\beta}.
 \tag{TS5}
\]
For small \(d>0\), the decreasing function
\(\log(2+x)/x\) in its large-\(x\) range can be inverted. Explicitly, take
\(K(d)=A d^{-1}\log(2/d)\); for a sufficiently large fixed \(A\), the
right side of (TS5) at \(K(d)\) is less than \(d\), uniformly for small
\(d\). Consequently \(\chi_\beta\le K(d)\).
The bounded-susceptibility region is absorbed by increasing the constant.
Combining with (TS3),
\[
 \boxed{\quad
 \chi_\beta\le \frac{C}{d}\log(2/d),\qquad
 B_\beta\le C\log(2/d)
 \quad(0<d\le d_*).
 \quad}
 \tag{TS6}
\]
This is an endpoint specialization of the inherited response inequality
under (TS1), not a new unconditional near-critical exponent statement.
One can also obtain the first bound by applying NMT15 at Gaussian width
\(d^{-2/3}\), using
\(\lambda_R\le CR^{3/2}\) and \(\mathcal B_R\le C\log(2+R)\).

In the exact attenuation parameter
\[
 t_s=e^{-s}t_c,\qquad \beta(s)=\operatorname{arctanh}t_s,
\]
one has \(c s\le\beta_c-\beta(s)\le Cs\) for all sufficiently small
\(s>0\). Hence
\[
 \boxed{\quad B_{\beta(s)}\le C\log(2/s).\quad}
 \tag{TS7}
\]
The right side is integrable at zero. This conclusion uses the global
bounded-height implication (TS1); it does not follow by integrating the
earlier fixed-Gaussian bubble estimate with its nonintegrable remainder.

## A heat-loss rate in any deleted background

Let \(D\) be any finite or infinite nearest-neighbor subgraph of
\(\mathbb Z^3\), with free exhaustion and common coupling \(\beta(s)\) on
its present edges. Isolated vertices may be retained. Let \(S\) be a
finite set of its vertices, \(N=|S|\), and let \(b_D(S)\) be the number of
present edges crossing from \(S\) to its complement.

Use the finite insertion factor from (IT9),
\[
 A_{D,S}(s)
 =Z_{D[S]}^{\rm ev}(s)
      \prod_{j=1}^{b_D(S)}
      \bigl[1+t_sG_{D_j,\beta(s)}(p_j,q_j)\bigr],
 \tag{TS8}
\]
where \(f_j=\{p_j,q_j\}\) runs through the crossing edges in any fixed
order and \(D_j=D\setminus\{f_1,\ldots,f_j\}\).
For infinite \(D\), each correlation in this finite product is its free
limit. In particular no ratio of separately infinite partition functions
is used.

In a finite graph, differentiate (TS8). Since
\(-\beta'(s)=t_s/(1-t_s^2)\), the nonnegative rate
\(D_s^D(S)=-\partial_s\log A_{D,S}(s)\) equals
\[
 \begin{aligned}
 D_s^D(S)
 ={}&E_{D[S],s}^{\rm ev}|\eta|\\
 &+\sum_{j=1}^{b_D(S)}
 \left[
 \frac{t_sG_{D_j,\beta(s)}(p_j,q_j)}
      {1+t_sG_{D_j,\beta(s)}(p_j,q_j)}
 \right.\\[-2mm]
 &\hspace{32mm}\left.
 +\frac{t_s^2}
 {(1-t_s^2)\,[1+t_sG_{D_j,\beta(s)}(p_j,q_j)]}
 \sum_{e\in E(D_j)}
 \operatorname{Cov}_{D_j,\beta(s)}
       (\sigma_{p_j}\sigma_{q_j},\sigma_{e^-}\sigma_{e^+})
 \right].
 \end{aligned}
 \tag{TS9}
\]
All covariances are nonnegative by GKS. The internal term is at most
\(3p_*N\), where \(p_*=t_c/(1+t_c)\), as in (IT11)--(IT12).

For any nearest-neighbor pair \(p,q\), whether or not its own edge is
present in a subgraph \(D'\), the zero-field Lebowitz inequality gives
\[
 \begin{aligned}
 0\le
 \sum_{e\in E(D')}
 \operatorname{Cov}_{D',\beta}
       (\sigma_p\sigma_q,\sigma_{e^-}\sigma_{e^+})
 &\le
 \sum_{e\in E(D')}
 [G_\beta(p,e^-)G_\beta(q,e^+)
  +G_\beta(p,e^+)G_\beta(q,e^-)]\\
 &\le C B_\beta .
 \end{aligned}
 \tag{TS10}
\]
The first upper bound uses GKS to dominate the subgraph correlations by
the full-lattice correlations at the **same** \(\beta\).
For the second, apply \(2ab\le a^2+b^2\), sum over edges, and use degree at
most six and translation invariance of \(G_\beta\). Coincident indices
are included. Every factor \(1+t_sG\) in (TS9) is at least one, and
\(1-t_s^2\ge1-t_c^2>0\). Therefore
\[
 \boxed{\quad
 0\le D_s^D(S)
 \le3p_*N+C b_D(S)\log(2/s)
 \le C N\log(2/s).
 \quad}
 \tag{TS11}
\]
The constant is independent of the shape of \(S\), of the deleted
background \(D\), and of its finite outer approximation.

For completeness, the infinite-graph rate has a direct legitimate
meaning. In (TS9), replace each covariance by its free-state limit and
take the absolutely convergent sum. At fixed \(s>0\), (TS10) supplies a
summable majorant. On a compact interval \(\delta\le s\le u\), all the
majorants can also use the full-lattice correlation at
\(\beta(\delta)<\beta_c\); its bubble is finite (subcritical exponential
decay is more than sufficient). Local even-spin moments converge by
free exhaustion, so dominated convergence passes the finite derivative
identity in integral form. Thus
\[
 \log A_{D,S}(\delta)-\log A_{D,S}(u)
          =\int_\delta^u D_s^D(S)\,ds .
 \tag{TS12}
\]
This also identifies (TS9) with the derivative almost everywhere; no
derivative of an infinite total vacuum occupation is invoked.

Free-state GKS and continuity on each finite graph give
\[
 G_{D,\beta_c}(p,q)
  =\sup_{H\Subset D}\sup_{\beta<\beta_c}G_{H,\beta}(p,q)
  =\sup_{\beta<\beta_c}G_{D,\beta}(p,q).
\]
Hence \(A_{D,S}(\delta)\to A_{D,S}(0)\) in the finite product (TS8).
Using (TS11), then sending \(\delta\downarrow0\) in (TS12), proves
\[
 \boxed{\quad
 C_u^D(S):=\log A_{D,S}(0)-\log A_{D,S}(u)
     =\int_0^u D_s^D(S)\,ds,\qquad
 C_\delta^D(S)\le C N\delta\log(2/\delta).
 \quad}
 \tag{TS13}
\]
Changing the fixed small upper range of \(\delta\) changes only the
constant. In finite graphs the rate agrees with the vacuum occupation
lost on deleting \(S\). Formula (TS9) is its definition in the infinite
free exterior, where the two separate infinite vacuum totals need not
exist as finite quantities.

## Restricted critical expectation and the origin cutoff

Return to the original critical native law \(Q_0=Q_c^{f,g}\), with exactly
the source coefficients of
[native-compensated-law.md, (CL1)--(CL8)](native-compensated-law.md).
For a fixed measurable event \(E\subseteq\{N\le n\}\), put
\[
 m_E=E_0[\mathbf1_E M],\qquad
 d_E(s)=E_0[\mathbf1_E D_s^{\mathbb Z^3}(S)].
\]
Both the event and the expectation remain under the original critical
law while \(s\) varies. In particular \(d_E(s)\) is not an expectation
under a resampled lower-temperature native law.

Since \(0\le d_E(s)\le C E_0[\mathbf1_E N]\log(2/s)\), Tonelli and
(TS13) give the finite exact signed expectation
\[
 \boxed{\quad
 I_E(u):=E_0[\mathbf1_E X_u]
       =u m_E-\int_0^u d_E(s)\,ds .
 \quad}
 \tag{TS14}
\]
No exchange of an unbounded signed integrand at zero is needed: the two
nonnegative terms are finite separately on \(E\).

At the selected scale, take fixed \(L,b_0>0\), and set
\[
 u_R=Lh_R\log R,\qquad
 n_R=b_0/h_R,\qquad
 s_{\min,R}=\frac{u_R}{(\log R)^3}
           =\frac{Lh_R}{(\log R)^2}.
 \tag{TS15}
\]
For every event \(E_R\subseteq\{N\le n_R\}\), (TS13) gives
\[
 \begin{aligned}
 0\le\int_0^{s_{\min,R}}d_{E_R}(s)\,ds
 &\le C n_Rs_{\min,R}\log(2/s_{\min,R})\\
 &\le \frac{C_{L,b_0}}{\log R}\longrightarrow0.
 \end{aligned}
 \tag{TS16}
\]
Here \(h_R\asymp R^{-3/2}\), so
\(\log(2/s_{\min,R})\le C_L\log R\) for large \(R\).
This estimate is unconditional and uniform over the chosen event; no
positive lower bound on \(Q_0(E_R)\) is required.

Define the truncated signed integral with the **full** mass term,
\[
 I_{E_R}^{\rm cut}
   =u_Rm_{E_R}
       -\int_{s_{\min,R}}^{u_R}d_{E_R}(s)\,ds .
 \tag{TS17}
\]
Then
\[
 0\le I_{E_R}^{\rm cut}-I_{E_R}(u_R)
           \le C_{L,b_0}/\log R .
 \tag{TS18}
\]
The retained temperature interval has ratio
\(u_R/s_{\min,R}=(\log R)^3\). Removing its lower complement loses
\(o(1)\) in the actual restricted compensated mean, including for the
large-boundary remainder in (CL11).

## Negative exponent and the signed target

Let \(Q_u=Q_{\beta(u)}^{f,g}\) and
\(r_u=V_{\beta(u)}(f,g)/V_c(f,g)\), with the same deterministic coefficients
at both temperatures. The exact restricted likelihood (CL8) implies, for
every complete-record event \(E\) and every \(t\ge0\),
\[
 Q_0(E\cap\{X_u\le-t\})
       \le r_u e^{-t}Q_u(E).
 \tag{TS19}
\]
For any \(k>0\), \(x^k\le(k/e)^k e^x\) on \(x\ge0\).
On the event \(X_u<0\), apply this to \(x=-X_u\) and use (CL8):
\[
 \boxed{\quad
 E_0[\mathbf1_E(X_u)_-^k]
        \le r_u(k/e)^k Q_u(E).
 \quad}
 \tag{TS20}
\]
For \(k=1\), this is the uniform overshoot bound
\[
 E_0[\mathbf1_E(X_u)_-]\le r_uQ_u(E)/e\le r_u/e.
 \tag{TS21}
\]
It also gives the actual restricted heat-loss upper
\[
 \int_0^u d_E(s)\,ds
       \le u m_E+r_uQ_u(E)/e
 \quad\text{when }E\subseteq\{N\le n\}.
 \tag{TS22}
\]
This upper bound is sharper than integrating the worst-case
\(C n\log(2/s)\) rate, but it has the opposite direction to the missing
compensation lower bound.

Put \(J_E(u)=E_0[\mathbf1_E(X_u)_+]\). Since
\(J_E=I_E+E_0[\mathbf1_E(X_u)_-]\), (TS18) and (TS21) yield
\[
 \boxed{\quad
 I_{E_R}^{\rm cut}-\frac{C_{L,b_0}}{\log R}
 \le J_{E_R}(u_R)
 \le I_{E_R}^{\rm cut}
       +\frac{r_{u_R}}e Q_{u_R}(E_R)
 \le I_{E_R}^{\rm cut}+\frac{r_{u_R}}e .
 \quad}
 \tag{TS23}
\]
At the same \(u_R\), the same-source attenuation estimate SA5 gives
\(r_{u_R}\le C/L\) after \(L\) is fixed sufficiently large. Thus the
negative-part correction costs \(O(1/L)\), and the origin cutoff costs
\(o(1)\). Neither requires conditional native monotonicity.

Apply (TS23) with exactly the event in (CL11), or with a fixed measurable
subevent supplied by the geometric pruning. To prove (CL13), it suffices
to give the corresponding upper bound on the signed expression (TS17),
with the explicit \(r_{u_R}/e\) allowance. Its unresolved content is a
**lower** bound on
\[
 \int_{s_{\min,R}}^{u_R}
   E_0[\mathbf1_{E_R}D_s^{\mathbb Z^3}(S)]\,ds
\]
relative to \(u_RE_0[\mathbf1_{E_R}M]\).
The rate bound (TS11) is an upper bound and cannot supply that input.
A fixed small coefficient of \(u_RN\) from local witnesses still leaves
a possible order-\(\log R\) positive exponent at \(N\asymp1/h_R\).

For comparison, monotonicity of \(C_u(S)\) alone gives only, for
\(0\le v\le u\) and \(E\subseteq\{M\le m\}\),
\[
 r_uQ_u(E)\ge e^{-(u-v)m}r_vQ_v(E).
 \tag{TS24}
\]
Indeed \(X_u\le X_v+(u-v)M\) pointwise. At
\(m\asymp1/h_R\) and \(u-v\asymp h_R\log R\), this still pays an
exponential of order \(\log R\). No improvement of the native lower-tail
scale follows from this two-temperature transport by itself.

## A controlled subcritical base law

The same bounds give more than an origin cutoff. They allow the
restricted score to be evaluated under a genuinely subcritical native
law, with an \(o(1)\) error and an explicit accounting of its mark prior.

First, the argument of (TS10) applies to **any** fixed spin pair \(x,y\):
nearest-neighbor separation of that pair was not needed for
Cauchy--Schwarz. On a finite free graph it gives
\(\partial_\beta G_{H,\beta}(x,y)\le C B_\beta\).
Integrate between two strictly subcritical temperatures, pass by free
exhaustion, and then approach the critical endpoint. Equations (TS6)--(TS7)
and free-state continuity from below justify the last passage. Uniformly
in \(x,y\),
\[
 \boxed{\quad
 0\le G_c(x,y)-G_{\beta(v)}(x,y)
       \le Cv\log(2/v).
 \quad}
 \tag{TS25}
\]
The same proof works in any fixed deleted background, although only the
full-lattice version is needed for the source comparison below.

All actual source pairs in the chosen separated SQ sector satisfy
\(G_c(a,c)\ge ch_R\). Write
\[
 r_v(a,c)=\frac{G_{\beta(v)}(a,c)}{G_c(a,c)},\qquad
 r_v=\frac{V_{\beta(v)}(f,g)}{V_c(f,g)}.
\]
Positivity of the unchanged coefficients and (TS25) give simultaneously
\[
 1-C\frac{v\log(2/v)}{h_R}
        \le r_v(a,c)\le1,\qquad
 1-C\frac{v\log(2/v)}{h_R}
        \le r_v\le1.
 \tag{TS26}
\]

Now fix the lower base parameter
\[
 v_R=\frac{u_R}{(\log R)^4}
     =\frac{Lh_R}{(\log R)^3},
 \qquad
 \mathcal A_R=\{N\le b_0/h_R\}.
 \tag{TS27}
\]
It lies below the earlier cutoff \(s_{\min,R}=u_R/(\log R)^3\).
On the whole class \(\mathcal A_R\), (TS13), \(M\le3N\), and
\(\log(2/v_R)\le C_L\log R\) imply
\[
 |X_{v_R}|\le v_RM+C_{v_R}(S)
                  \le C_{L,b_0}(\log R)^{-2}.
\]
Together with (TS26) and the exact density (CL7), this yields the
samplewise comparison
\[
 \boxed{\quad
 \sup_{\mathscr N\in\mathcal A_R}
 \left|
  \frac{dQ_{v_R}^{f,g}}{dQ_0^{f,g}}(\mathscr N)-1
 \right|
 \le C_{L,b_0}(\log R)^{-2}.
 \quad}
 \tag{TS28}
\]
This is not a stochastic monotonicity assertion. The source arrays remain
\(f,g\). The mark prior of \(Q_{v_R}^{f,g}\), as defined in (CL1), is
explicitly proportional to \(f(a)g(c)G_{\beta(v_R)}(a,c)\), and its change
is included in the denominator \(r_{v_R}\) of (CL7).

There is also an exact version that keeps the **critical mark prior**
itself. Sample \((a,c)\) from
\(\pi_0(a,c)=f(a)g(c)G_c(a,c)/V_c(f,g)\), then sample its ordinary
single sourced current at \(\beta(v_R)\). Denote this complete-record law
by \(\widehat Q_{v_R}\). The fixed-pair likelihood gives
\[
 \frac{d\widehat Q_{v_R}}{dQ_0}(\mathscr N)
      =\frac{e^{-X_{v_R}(\mathscr N)}}{r_{v_R}(a,c)}.
\]
Consequently (TS28) holds for \(\widehat Q_{v_R}\) as well, by the
pairwise part of (TS26). Both choices retain the physical endpoint labels;
neither samples an independently augmented native arm.

Let \(\mathbb E_v\) mean expectation in either of these explicitly
specified base laws. For every nonnegative measurable \(F_R\) supported
on \(\mathcal A_R\), (TS28) implies
\[
 \boxed{\quad
 \bigl|\mathbb E_vF_R-E_0F_R\bigr|
 \le C_{L,b_0}(\log R)^{-2}E_0F_R.
 \quad}
 \tag{TS29}
\]
For signed \(F_R\), the same bound holds with \(E_0|F_R|\) on the
right. The statement is applied below only to finite expectations.

For any \(E_R\subseteq\mathcal A_R\), the mass bound and (TS22) give
\[
 \begin{aligned}
 u_RE_0[\mathbf1_{E_R}M]&\le3Lb_0\log R,\\
 E_0[\mathbf1_{E_R}C_{u_R}(S)]
      &\le u_RE_0[\mathbf1_{E_R}M]+r_{u_R}/e
       \le C_{L,b_0}\log R.
 \end{aligned}
 \tag{TS30}
\]
Thus changing the base law costs only \(O((\log R)^{-1})\) for the
full mass term, full heat loss, signed score, or positive score on the
actual small-mass event. The \(O(\log R)\) heat expectation here is an
actual-law bound from the likelihood. The pointwise worst-case bound
\(C_{u_R}(S)=O((\log R)^2)\) would not suffice for this conclusion.

This transfer also applies to the sparse observable in
[native-sparse-compensator.md, (SP2)--(SP3)](native-sparse-compensator.md).
More generally, let \(T=T(\mathscr N)\subseteq S\) be any measurable
retained set and let \(0\le M_T\le M\) be a retained edge count from the
original record. Set
\[
 Z_R=u_RM_T-C_{u_R}(T).
\]
The exact relative deletion identity (SP2) gives
\(0\le C_{u_R}(T)\le C_{u_R}(S)\), so
\[
 |Z_R|\le u_RM+C_{u_R}(S),\qquad
 0\le\int_{s_{\min,R}}^{u_R}D_s^{\mathbb Z^3}(T)\,ds
          \le C_{u_R}(S).
\]
Consequently all of these restricted observables satisfy the
\(O((\log R)^{-1})\) expectation transfer by (TS29)--(TS30).
Also \(|T|\le N\), so the origin estimate (TS16) applies to \(T\).
Combining these facts gives the concrete signed-score formula
\[
 \boxed{\quad
 E_0[\mathbf1_{E_R}Z_R]
   =u_R\mathbb E_v[\mathbf1_{E_R}M_T]
     -\int_{s_{\min,R}}^{u_R}
       \mathbb E_v[\mathbf1_{E_R}D_s^{\mathbb Z^3}(T)]\,ds
     +O_{L,b_0}((\log R)^{-1}).
 \quad}
 \tag{TS31}
\]
The set \(T\) and the event remain the same measurable functions of the
sampled complete record. There is no claim that \(T\) itself has a native
current law. Its heat loss is computed in the original full background;
the subcritical change concerns only which complete records are averaged.

For clarity, the source ratio in the original criterion remains
\(r_{u_R}=V_{\beta(u_R)}(f,g)/V_c(f,g)\).
Using the coefficient-preserving law \(Q_{v_R}^{f,g}\), the exact
two-temperature likelihood is
\[
 \frac{dQ_{u_R}^{f,g}}{dQ_{v_R}^{f,g}}
  =\frac{\exp[-(X_{u_R}-X_{v_R})]}
         {r_{u_R}/r_{v_R}}.
 \tag{TS32}
\]
It has the displayed ratio; it is not silently identified with
\(r_{u_R}\). If the critical-prior law \(\widehat Q_{v_R}\) is used,
(TS31) already supplies the needed controlled expectation transfer, and
no new unweighted global source-ratio formula is asserted for it.

The gain in (TS31) is a legitimate subcritical base for the remaining
signed estimate. The heat-loss lower bound matching the retained native mass term up to
an adequate fixed constant is still absent. Source attenuation at the upper
temperature, closeness to criticality at the lower base, and the
geometric sparsity condition do not by themselves imply it.


## Source and scope

The exact infinite compensated likelihood, including its weighted
passage, is (CL7)--(CL8) of the companion note. The finite insertion
product and the global bounded-height envelope are (IT9) and the
paragraph before (IT21a) of the exterior note. The same-temperature
susceptibility differential inequality, its differentiation scope, and
the critical free-state divergence are NMT11--NMT12 in
[the directly read upstream NMT file at commit
36e3c9e22d37d20ee714ba5ce6797b92056a3e5d](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/native-mass-lower-tail-and-short-range-energy.md).
The handoff's older upstream ref was unavailable as documented in the
companion notes; this link does not assert byte identity to that ref.

All temperature comparisons retain the original source coefficients.
The infinite exterior is taken first at each fixed source scale and
temperature parameter; only afterward are the selected SQ scales sent
to infinity. The new use here is the integrable endpoint rate, its explicit
restricted cutoff, the negative-part conversion, and the controlled
subcritical base for the same complete-record observables.
There is no native mass upgrade, constant crossed Wick deficit, or
non-Gaussian subsequence claim.

