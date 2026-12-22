# Magnetic pressure and the independent Gaussian part of the original field

Write $b_R=b(1/R)$, $V_R(\psi)=b_R^{-2}$, and $K_R=R^3P(b_R)$, with $P$ the thermodynamic pressure increment in a homogeneous dimensionless magnetic field at $\beta_c$. For a compact real source set $X_R(f)=b_R\sum_x f(x/R)\sigma_x$. The positive Gaussian envelope $w$, cluster marks $m_C(f)$, $u_C=m_C(w)$, and deterministic covariance $B_{\delta,R}$ have the conventions in [the joint FK limit](deterministic-tail.md). The following bounds use the original infinite free measure.

## Finite cutoff directly from the magnetic response

For $|f|\le w$, $0<\delta\le1$,
$$
 B_{\delta,R}(f,f)\le C\delta^2\log\mathbb E e^{X_R(f)/\delta}
        \le C\delta^2\sum_{x\in\mathbb Z^3}
                        P\!\left(\frac{b_R|f(x/R)|}{\delta}\right).       \tag{1}
$$
Indeed $B_{\delta,R}=\mathbb E\sum_C d_C m_C(f)^2$, where $d_C=\min(1,\delta/u_C)$, with zero marks omitted. Since $|m_C(f)|\le u_C$,
$$
 d_C m_C(f)^2
 \le\min(m_C(f)^2,\delta |m_C(f)|)
 \le C\delta^2\log\cosh(m_C(f)/\delta).
$$
The latter comparison follows from the quadratic behavior on $[-1,1]$ and the linear growth outside. Sum over clusters, then average. Conditional on FK, the signs of clusters meeting the compact source are independent and fair, so Jensen bounds the expected sum of the logarithms by the log of the original spin Laplace transform. The final bound is the [source-growth inequality SG1](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/source-growth.md). Its assumptions here are the nearest-neighbor ferromagnet, zero background field, critical infinite free state and a finitely supported dimensionless field on the lattice. The compact support of $f$ supplies the latter at each mesh. SG1 treats signed fields by comparison with their absolute values, single-site chessboard on dyadic tori, and passage from finite free graphs. No independence between spatial boxes is used in (1). Any compact $f$ is covered by scaling with a fixed envelope constant.

The finite plus-box estimate SG28 in the same source gives the following alternative in terms of the actual wired one-arm observable $m_s^+=\langle\sigma_0\rangle_{\Lambda_s,\beta_c,0}^{+}$ and free-state $\chi_s$. For $s\ge1$ integral,
$$
 B_{\delta,R}(f,f)\le C_f\!\left(\delta R^3 b_R m_s^+
                          +\frac{\chi_s}{\chi_{\lfloor R\rfloor}}\right).       \tag{2}
$$
It follows by applying $P(h)\le h m_s^++h^2\chi_s/2$ to (1), and $R^3 b_R^2\asymp1/\chi_{\lfloor R\rfloor}$. The two terms can be optimized in the same $s$; a matching wired one-arm upper bound is not available from these estimates.

## A bound by the contact coefficient

Let $X$ be a field-law tangent along real $R_j\to\infty$, normalized to variance one at $\psi$. Suppose $X=G_D+Z$ in law, with $G_D$ a centered Gaussian field of covariance $D$, independent of the centered $Z$. The joint FK construction supplies one such decomposition. For any $\lambda>0$ put $M(\lambda)=\mathbb E X(\psi_\lambda)^2$, where $\psi_\lambda(x)=\psi(x/\lambda)$. This is strictly positive. For every compact real $f$,
$$
 D(f,f)\ \le\
  2\|f\|_2^2\,\lambda^{-3}M(\lambda)
            \liminf_{j\to\infty}K_{\lambda R_j}.                         \tag{3}
$$
If the limit inferior is infinite, this particular bound is vacuous. To see (3), first consider a tangent $Y$ taken along any $S_j\to\infty$, with $K=\liminf K_{S_j}<\infty$. Pass to a subsequence attaining this value. Convexity and GHS give $P(b s)\le\max(s,s^2)P(b)$ for $b,s\ge0$, so SG1 and Riemann summation give, at each fixed $t$,
$$
 \log\mathbb E e^{tY(v)}\le
       K(|t|\|v\|_1+t^2\|v\|_2^2).
$$
The inequality passes by lower semicontinuity of the nonnegative exponential. Any independent centered Gaussian summand of $Y$ with variance $d(v)$ contributes at least $t^2d(v)/2$ to this log expectation, by Jensen on its independent centered complement. Thus $d(v)\le2K\|v\|_2^2$. For $S_j=\lambda R_j$ the exact fixed-window dilation flow gives $Y(v)=X(v_\lambda)/\sqrt{M(\lambda)}$ in law. Its independent Gaussian part transported from the chosen decomposition has variance $D(v_\lambda,v_\lambda)/M(\lambda)$, regardless of FK ordering under dilation. Set $v=f_{1/\lambda}$ with $\|v\|_2^2=\lambda^{-3}\|f\|_2^2$ to get (3).

For a tangent with displacement covariance $c_X\delta_0+C_0(z)\,dz$, the known local integrability gives
$$
 \lambda^{-3}M(\lambda)=c_X\|\psi\|_2^2+
 \int C_0(z)\!\int\psi(x)\psi(x+z/\lambda)\,dx\,dz
 \ \longrightarrow\ c_X\|\psi\|_2^2\qquad(\lambda\downarrow0).
$$
The inner integral is bounded and supported on $|z|\le C_\psi\lambda$. Consequently, if $K_R$ is bounded above by $K_*$ on all sufficiently late scales, then
$$
 \boxed{ D(f,f)\le 2K_*\,c_X\|\psi\|_2^2\|f\|_2^2. }                    \tag{4}
$$
In particular the *entire* independent FK Gaussian remainder vanishes on each contact-free tangent in this branch, including its previously undetermined covariance between separated regions. Only a sequence $\lambda_i\downarrow0$ with bounded $\liminf_j K_{\lambda_i R_j}$ is needed for this zero conclusion. Conversely, if $c_X=0$ and $D(f,f)>0$, (3) forces $\liminf_j K_{\lambda R_j}$ to grow at least as a constant times $\lambda^3/M(\lambda)$ when $\lambda\downarrow0$. No scaling dimension of $X$ is assumed.

## What the actual lower pressure selects

The [critical pressure record theorem RS3–RS8](https://github.com/TheorySwampland/ising-model-cache/blob/4420b49c6f7c14967434b02254c5b3f5a324e0a8/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md) uses the native lower bound $P(h)\ge c h^{4/3}$ to select $h_j\downarrow0,\ p_j\downarrow4/3$ such that $P(h_js)/P(h_j)\le s$ for $0\le s\le1$, and is at most $s^{p_j}$ for $1\le s\le h_0/h_j$. Keep these records and choose the real observation radii by $b_{R_j}=h_j$, which is possible by continuity, positivity and $b_R\to0$. This matches the record to the *specified* field normalization. Define $K_j=R_j^3P(h_j)$.

If $\liminf K_j<\infty$, select a bounded subsequence, then extract the field and marked FK geometry there. For fixed compact $f$ with $|f|\le w$ and fixed $\delta>0$, the record upper cutoff $h_j\|f\|_\infty/\delta\le h_0$ eventually holds. Equation (1), the two record bounds, and Riemann sums give
$$
 \limsup_j B_{\delta,R_j}(f,f)
 \le C(\sup_j K_j)\bigl(\delta\|f\|_1+
                                  \delta^{2/3}\|f\|_{4/3}^{4/3}\bigr).       \tag{5}
$$
Sending $\delta\downarrow0$ after this bound proves $D=0$ in the FK decomposition. The same pressure estimate applied directly to the MGF shows that the limiting field has a log Laplace upper bound of order $|t|+|t|^{4/3}$ on compact sources, which rules out any independent Gaussian summand. The original target window has variance one along this subsequence.

If $K_j\to\infty$, the pressure-inverse normalization $\widehat b_R=P^{-1}(R^{-3})$ at *these same* radii has $\widehat b_{R_j}/b_{R_j}\le K_j^{-1/2}$ by the GHS ratio bound. Its $\psi$ variance thus tends to zero. The lower pressure bound selects the scalar record unconditionally; it does not establish the bounded-$K_j$ branch or control the Gaussian remainder of the variance-normalized law in the collapse alternative. The two normalizations use the same lattice state in both comparisons.

The covariance decomposition and fixed-window flow used in (3)–(4) are supplied by [the foundation](../input/foundation.md); [deterministic-tail.md](deterministic-tail.md) supplies the actual FK Gaussian summand and the fixed-threshold passage used in (5).

A direct geometric obstruction also follows from (2). For a contact-free tangent $X$ along $R_j$, the arbitrary-tangent covariance theorem gives
$$
 \lim_{\lambda\downarrow0}\limsup_{j\to\infty}
      \frac{\chi_{\lfloor\lambda R_j\rfloor}}{\chi_{\lfloor R_j\rfloor}}=0 .
$$
Indeed the normalized positive displacement measures have uniformly bounded masses on compact sets and their possible vague limits are fixed positive multiples of the contact-free displacement covariance; their mass on cubes shrinking to zero vanishes (or extract further and use normalization on the unit cube). If $D(f,f)>0$, choose $\lambda_0>0$ so that for each $0<\lambda\le\lambda_0$ the second term of (2), including its constant, has limit superior below $D(f,f)/2$. Along the geometry subsequence the fixed-cutoff limits of $B_{\delta,R_j}(f,f)$ dominate $D(f,f)$, since the total random pair measure contains $D$ in addition to the retained-cluster contributions, and soft removal retains at most their full squares. If $R_j^3 b_{R_j}m^+_{\lfloor\lambda R_j\rfloor}$ had a bounded subsequence, apply (2) on it and send $\delta\downarrow0$ to contradict $D(f,f)>0$. Thus a nonzero independent **FK** remainder on a contact-free tangent forces
$$
 R_j^3 b_{R_j}\,m_{\lfloor\lambda R_j\rfloor}^{+}\longrightarrow\infty
                  \quad\text{for each fixed }0<\lambda\le\lambda_0.       \tag{6}
$$
This compares the actual wired one-arm amplitude to the free-field fluctuation scale on the same sequence. Merely bounding the ratio along subsubsequences at arbitrarily small fixed $\lambda$ excludes this remainder; a power law for either observable is unnecessary.
