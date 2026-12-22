# Relative comparison of the native spatial and axial spectral slopes

Use the heat-weighted susceptibility $H_R=\sum_zG(z)e^{-|z|^2/R^2}$ and $h_R=(\partial_{\log R}\log H_R)/2$ from [the finite-mesh endpoint estimate](white-endpoint.md). Write $u=R^{-2}$ and
$$
 S(u)=d+\int_{[0,\infty)}\frac{\rho(dy)}{u+y},\quad
 B(u)=-uS'(u),\qquad \alpha_R=2B(u)/S(u).
$$
Here $g_c(se_1)=S(2(1-\cos s))$ is the canonical critical axial Fourier covariance. The [native momentum theorem](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) supplies this Stieltjes representation; [relative momentum profile, (2) and its proof](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md) gives $H_R\asymp S(R^{-2})$ and the coordinate comparison below. For all sufficiently large real $R$,
$$
                   c\alpha_R\le h_R\le C\alpha_R .                    \tag{1}
$$
In particular this comparison is relative even when both sides approach zero, including at zero spectral residue. It concerns their sizes and does not identify their limiting values in the interior.

## Positive scale differences in position and momentum

For $U=|z|^2/R^2$ the inequality $e^{-U/4}-e^{-U}\ge(3/4)Ue^{-U}$ gives $H_{2R}-H_R\ge(3/4)h_R H_R$. On $|z|_\infty\le\lfloor R\rfloor$ the same integrand is bounded above by $C Ue^{-U}$. Outside this cube, MMS gives $G(z)\le q(\lfloor R\rfloor)$ and $R^3q(\lfloor R\rfloor)\le C h_R H_R$ by summing the inner shell $\lfloor R\rfloor/2\le |z|_1\le\lfloor R\rfloor$. The sum of $e^{-U/4}$ costs at most $C R^3$. Thus
$$
                     H_{2R}-H_R\asymp h_R H_R.                      \tag{2}
$$

Normalize $\gamma(k)=(4\pi)^{-3/2}\exp(-|k|^2/4)$. Periodically extend $g_c$ from the Fourier torus. The Fourier transform of the Gaussian gives the exact identities
$$
 H_R=\int_{\mathbb R^3}\gamma(k)g_c(k/R)\,dk,\qquad
 H_{2R}-H_R=\int\gamma(k)[g_c(k/(2R))-g_c(k/R)]\,dk .
$$
The first follows equivalently by the torus Fourier series of the periodized Gaussian; $G(0)=1$ bounds the total spectral mass and the series for the test is absolutely convergent. Fix a sufficiently small $\epsilon>0$. The contribution to either integral involving a single $g_c$ from $|k|>\epsilon R$ is $O(R^3e^{-c_\epsilon R^2})$: tile by the corresponding periodic cells, use bounded mass in each after the change of variables, and sum the Gaussian supremum over cells, also truncating the central cell. On $|k|\le \epsilon R$ the bracket is nonnegative by coordinate monotonicity and cubic symmetry. The same [coordinate comparison](../../critical-3d-ising-uniqueness-source-flow/work/relative-momentum-profile.md) bounds $g_c(p)$ between $S(\omega(\|p\|_1))-C$ and $S(\omega(\|p\|_\infty))$, with $\omega(s)=2(1-\cos s)$.

Put $r=|k|$. On that ball the bracket is at most
$$
 S(c_1 r^2u)-S(c_2 r^2u)+C,\qquad 0<c_1<c_2<\infty ,
$$
with absolute constants independent of $R,k$. For any $y\ge0$ the ratio of the corresponding positive resolvent difference to $u/(u+y)^2$ is
$$
 (c_2-c_1)r^2\frac{(u+y)^2}{(c_1r^2u+y)(c_2r^2u+y)}
 \le C\max(r^2,r^{-2}).
$$
This last bound is integrable against $\gamma(k)\,dk$ in three dimensions. For a lower bound keep a fixed ball of small positive radius around $e_1$. There, with constants $0<b_1<b_2$, one has $\omega(\|k\|_1/(2R))\le b_1u < b_2u\le\omega(\|k\|_\infty/R)$ for all large $R$. Thus the bracket is at least $S(b_1u)-S(b_2u)-C$, and the ratio of this resolvent difference to $u/(u+y)^2$ has a uniform positive lower bound for $y\ge0$. Integration, using the positivity on the rest of the small-momentum region, yields
$$
                  cB(u)-C\le H_{2R}-H_R\le C B(u)+C .             \tag{3}
$$
The additive constants become negligible. In fact (2), the native $h_R\gtrsim R^{-2/5}$ from the finite-mesh endpoint estimate and $H_R\gtrsim R^{4/3}$ imply $H_{2R}-H_R\to\infty$. Equations (2)–(3) and $H_R\asymp S(u)$ give (1). Alternatively (7) of the endpoint note and the critical reflected lower bound with $q(k)\le C/(1+k)$ already yield $h_RH_R\gtrsim R$ directly. Thus (1) is independent of the refined floor below.

## Symmetric intervals of nearly constant heat susceptibility

Under the positive spectral probability (the constant term $d$ contributes at $z=0$), let $z=u/(u+y)$. Then $\alpha_R=2Ez$ and
$$
 \partial_{\log R}\alpha_R=8\operatorname{Var}(z)-\alpha_R(2-\alpha_R).
$$
Use $0\le\operatorname{Var}(z)\le Ez(1-Ez)$. This gives $|\partial_{\log R}\log\alpha_R|\le2$, so (1) implies the genuine cross-mesh estimate
$$
 h_{sR}\le C\max(s^2,s^{-2})h_R\qquad(R,sR\text{ sufficiently large}).       \tag{4}
$$
The constant is uniform even when $s$ varies with $R$.

If $h=h_R\le1/4$, set $R_-=R\sqrt h,\ R_+=R/\sqrt h$. Both tend to infinity with $R$ by the existing floor. Integration of $\partial_{\log R}\log H_R=2h_R$ and (4) yields
$$
              H_{R_-}\asymp H_R\asymp H_{R_+}                       \tag{5}
$$
with absolute constants: the forward integral is at most $2C h\int_1^{h^{-1/2}}s^2 ds/s\le C$, and the backward integral has the same bound. The finite-mesh endpoint estimate therefore applies uniformly over $[Rh^\theta,Rh^{-\theta}]$, for every $0<\theta<1/2$, with $h_{sR}\le C h^{1-2\theta}$. The endpoints in (5) concern comparable susceptibilities; the white-noise error vanishes on the stated smaller interval when $h_R\to0$.

Define $p_-=\liminf_{R\to\infty}\log H_R/\log R$, $p_+=\limsup_{R\to\infty}\log H_R/\log R$. These exponents are also those of the box susceptibility. Write $\delta=\limsup_{R\to\infty}(-\log h_R)_+/\log R$. Along a sequence achieving $\delta>0$, (5) bounds the difference of the logarithms of the two endpoint susceptibilities by a constant, while $\log R_\pm/\log R\to1\pm\delta/2$. Hence
$$
             p_-(1+\delta/2)\le p_+(1-\delta/2),\qquad
             \delta\le\frac{2(p_+-p_-)}{p_++p_-}.                  \tag{6}
$$
In particular, any polynomially deep sequence of heat-weighted white-noise excursions would force different upper and lower susceptibility growth exponents. Existence of the susceptibility exponent at any admissible value suppresses such excursions, even without regular variation. The [strict all-scale growth input](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) yields $H_{R_+}/R_+^{4/3}\to\infty$, whereas the infrared bound gives $H_{R_-}\le C R_-^2$. With (5) this improves the unconditional floor to
$$
                              R^{2/5}h_R\longrightarrow\infty.     \tag{7}
$$
Neither (4) nor (7) excludes slowly deepening excursions. The original full-law terminal comparison still requires selection at late scales.

## Two fixed characteristic measurements detect the heat slope

For the unit's radial plateau $\psi$, put $f(x)=\psi(x)\cos x_1$, $g(x)=\psi(x)\sin x_1$, and write $\phi_a(q)=\mathbb E e^{iX_a(q)}$. There are a fixed $\tau>0$, constants $c,C>0$, and $R_0$ such that on every original mesh $R=1/a\ge R_0$,
$$
 c h_R\le \phi_a(\tau f)\phi_a(\tau g)-e^{-\tau^2/2}\le C h_R .    \tag{8}
$$
This is a measurement on the full signed characteristic functional. The reference value is its product on the normalized white field, since $\|f\|_2^2+\|g\|_2^2=\|\psi\|_2^2$.

Indeed, with $k_R(y)=R^{-3}\sum_x\psi(x/R)\psi(x/R+y)$, the normalization at $\psi$ and the trigonometric addition formula give
$$
 J_R=1-\mathbb E X_a(f)^2-\mathbb E X_a(g)^2
 =\frac{\sum_zG(z)k_R(z/R)[1-\cos(z_1/R)]}{H_R v_R(\psi)} .
$$
The expression is nonnegative and at most one. Positivity of $\psi$ and its fixed compact plateau imply $k_R(y)\ge c_\psi$ on $|y|\le d$ for a fixed $0<d<1$ and all large $R$. Here $v_R(\psi)=b_R^{-2}/(R^3 H_R)$. Its bound $v_R(\psi)\asymp1$ follows from the native variance comparison with $R^3\chi_R$ and $H_R\asymp\chi_R$. By the cubic symmetries of $G$ and $k_R$, the numerator equals one third of the same sum with $\sum_{i=1}^3(1-\cos(z_i/R))$. On the support of $k_R$ this angular factor is bounded by $C |z/R|^2e^{-|z/R|^2}$, and on $|z|\le dR$ it is bounded below by $c|z/R|^2$.

The latter ball carries a fixed share of the full heat second moment. Put $n=\lfloor dR/\sqrt3\rfloor$; on $|z|>dR$ one has $G(z)\le q(n)$ by MMS. The outer contribution to $\sum G(z)|z/R|^2e^{-|z/R|^2}$ is therefore at most $C R^3q(n)$. On $n/2\le |z|_1\le n$, every $G(z)\ge q(n)$, the heat weight and $|z/R|^2$ are bounded below by fixed positive constants, and there are at least $c_dR^3$ sites. The shell is inside $|z|\le dR$. These bounds together give
$$
                          c_0 h_R\le J_R\le C_0 h_R.                 \tag{9}
$$

The product of Gaussian characteristic functions with the two actual variances is $e^{-\tau^2(1-J_R)/2}$. Its excess over the white value is between $c_1 \tau^2 h_R$ and $C_1\tau^2 h_R$ for $0<\tau\le1$, using (9). The fourth-current and repaired Lee–Yang bounds give, for the two original characteristic functions, a total product approximation error of at most $C'\tau^4(\sqrt{h_R}+R^{-1})^3$: each factor has modulus at most one, and $v_R(\psi)$ is bounded above and below. Since $h_R$ is bounded (also by $J_R\le1$ and (9)) and $R^{-3}=o(h_R)$ by the native floor, this is at most $C''\tau^4 h_R$ uniformly at large $R$. Choosing $\tau>0$ once to make $C''\tau^2<c_1/2$ proves (8). In particular no faster small-$h_R$ rate against white can hold for all fixed compact characteristic measurements together. This two-probe statement does not identify a general nonwhite limiting field.
