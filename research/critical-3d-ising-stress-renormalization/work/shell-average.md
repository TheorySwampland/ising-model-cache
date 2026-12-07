# First-order shear after averaging the point-splitting radius

A growing interval of mesoscopic radii admits an exact reduction on the original lattice. After the $R/b$ amplification, every smooth radial shell gives the same signed matrix element multiplied by one radial moment, up to $O(1/\log R)$ and the vanishing flux-assembly error. In particular, an entire class of smooth, contact-normalized shells has vanishing first-order shear for every fixed magnetic product. The matrix element common to positive shells remains undetermined.

## One candidate at each cutoff

Use the cubic score and running coefficient of [running-shear.md](running-shear.md), $q_b=qRb/\chi_R$. Fix $2/3<\alpha<\gamma<1$, for example $\alpha=7/10,\ \gamma=3/4$. Take $b_-=R^\alpha$, $b_+=R^\gamma$, $L=\log(b_+/b_-)$. At cutoff $R$ average the actual microscopic score, its specified symmetric traceless flux and the associated signed residual against $db/(bL)$ on this interval. This single candidate is the same for all magnetic probes and has lattice support $O(b_+)$, hence physical radius tending to zero. Real $b$ here is directly the positive scale in the normalized lattice samples $J(|v|/b)$, with the sum over $v\in\mathbb Z^3$ unchanged.

Take a fixed $C_c^\infty$ radial profile $J$ supported inside $0<r_0<r<r_1<\infty$, with $4\pi\int r^2 J(r)\,dr=1$. It may have either sign. Its sampled mass tends to one superpolynomially, and all estimates for the derivatives and absolute kernel weights in the running construction remain uniform. The proofs there apply uniformly on this interval. For example the upper bounds for short-range and twice-Laplacian fluxes include $O(\chi_R/b_-^3+R/b_-^2)=o(1)$ and $O(\chi_R/b_-^4+R/b_-^3)=o(1)$. The unsummed contact errors from [two-cross-contact.md](two-cross-contact.md) tend to zero uniformly. For the running correction the kernel bounds gain $b^{-2}$ after shifting its Laplacian, and $(1+|\alpha_b|)/b^2=O(b_-^{-2}+R/(b_-\chi_R))=o(1)$. Midpoint and finite-difference errors after amplification are $O(b_+/R+1/b_-+R/b_-^3)=o(1)$ for fixed smooth windows. Thus the averaged score still produces the unit translation contact at every fixed magnetic order. Finiteness of the lattice sums at each $R$ permits the indicated integral before taking any limit.

## What the annular integral measures

Fix a smooth compact traceless tensor test $H$ and a product $\mathcal F$ of finitely many smooth magnetic probes. Let $E_R(x,v)$ be the normalized original mixed centered-pair response minus its cubic-orbit mean:
$$
E_R(x,v)=u_R^{-2}
\left(\langle P_v(x)\mathcal F\rangle-
          |\mathcal C|^{-1}\sum_{O\in\mathcal C}\langle P_{Ov}(x)\mathcal F\rangle\right).
$$
It is independent of the chosen shell at fixed $x,v,R$. The [folded comparison](reflected-shear.md) gives $|E_R(x,v)|\le C|v|/R$ for $|v|\lesssim b_+$ in this sum. For two sources one can use instead the orbit-subtracted $\kappa_4/u_R^2$, since the midpoint cross-pair terms give $o(1)$ uniformly after amplification.

Write $Y_{i\nu}(t)=\widehat t_i\widehat t_\nu-\delta_{i\nu}/3$ and
$$
W_J(r)=2(J''-J'/r)+(r/2)(J''+2J'/r)' .
$$
Removing the fixed factor $q/\bar w_*$, the kernel contribution of radius $b$ is exactly
$$
S_{R,b}(J)=\frac1{R^3}\sum_{x,v\ne0}
       H(ax):Y(v)\ E_R(x,v)\frac{R}{b^4}W_J(|v|/b).
$$
All claims below for this kernel expression precede the uniform $o(1)$ matching of the actual flux. The change of variable $r=|v|/b$ gives **at finite $R$**
$$
\frac1L\int_{b_-}^{b_+} S_{R,b}(J)\frac{db}{b}
=\frac1{R^3 L}\sum_{x,v\ne0} H(ax):Y(v)\,
    \frac{R E_R(x,v)}{|v|^4}
       \int_{|v|/b_+}^{|v|/b_-}r^3W_J(r)\,dr.
\tag{1}
$$
For $r_1 b_-\le |v|\le r_0 b_+$ the innermost integral is its entire mass. Three integrations by parts with compact support give
$$
\int_0^\infty r^3 W_J(r)\,dr=12\int_0^\infty rJ(r)\,dr=:m_J .
\tag{2}
$$
Indeed $W_J=3J''-3J'/r+(r/2)J'''$. In each of the two endpoint annuli the absolute contribution before dividing by $L$ is $O(1)$: $R|E_R(x,v)|/|v|^4\le C/|v|^3$ and $\sum_{cB<|v|<CB}|v|^{-3}=O_{c,C}(1)$. Changing the two interior endpoints by any fixed factors costs the same amount. Consequently put
$$
A_R(H,\mathcal F)=
 \frac1{R^3 L}\sum_{x,\ b_-\le |v|\le b_+}
  H(ax):Y(v)\frac{R E_R(x,v)}{|v|^4}.
$$
Then $|A_R|\le C$ and
$$
\left|\frac1L\int_{b_-}^{b_+} S_{R,b}(J)\frac{db}{b}
                         -m_J A_R\right|\le C_J/L.
\tag{3}
$$
This applies on the original sequence of cutoffs with no scaling hypothesis or limit exchange. It retains an explicit common **signed** matrix element for every choice of radial profile. Only subsequences for the already bounded $A_R$ are needed if a numerical limit is subsequently desired.

## A contact-normalized sector with vanishing actual shear

Starting from any nonnegative radial shell $J$ of unit three-dimensional mass, set $J_2(r)=2^{-3}J(r/2)$ and $J^\flat=2J_2-J$. It still has unit three-dimensional mass, while $\int r J^\flat(r)\,dr=0$. Equation (3) gives $O(1/\log R)$ for its averaged first-order kernel and hence $o(1)$ for the actual averaged traceless flux, at every fixed magnetic order and on all cutoffs. All normalized signed smooth shells with this vanishing moment have the same conclusion. The terminal shell radius is only a fixed multiple of $b_+$. Equivalently, for this particular profile the kernel identity $S_{R,b}(J^\flat)=S_{R,2b}(J)-S_{R,b}(J)$ holds exactly, so the two endpoint intervals alone survive log averaging.

On any actual magnetic tangent with a nonzero separated relative-translation contact, a compact solenoidal displacement translating one window and fixing the other has this same nonzero right hand side. For $J^\flat$, its actual averaged shear contributes zero in the limit, and the full residual of the averaged microscopic identity carries the entire contact. For two positive normalized shells, (3) fixes the ratio of their averaged responses on a subsequence where $A_R$ has a nonzero limit. Their contact is unchanged as the shell varies. For the fixed common factor $q/\bar w_*$ at most one value of $m_J$ can match a specified nonzero Ward test on that subsequence. This does not determine $A_R$ or the sign for a positive shell. Nor is a claim about an unaveraged, fixed prescribed $b=R^{3/4}$ implied by (3).

## A positive-shell test on a Gaussian magnetic tangent

There is a separate positive-shell failure criterion which uses the actual rate of convergence of an ordinary fourth magnetic moment. Fix any of the smooth unit-mass shells above, including the positive ones. Choose a smooth nonnegative compact $\varphi$ which dominates the absolute values of both magnetic windows and is at least one on the compact stress region enlarged by a fixed physical buffer. Define $\delta_R=-\kappa_4(X_a(\varphi),X_a(\varphi),X_a(\varphi),X_a(\varphi))$. By the Ising four-point sign, every sitewise summand of this quantity is nonnegative. In the kernel $S^c_{R,b}$ formed using the two-source connected four-point function, the orbit-mean part drops out. Majorizing the two probe weights by $\varphi$, the pair $x,x+v$ over the annulus and all anchor positions can be included in the full $\varphi$ integral. Its unrestricted lattice sum equals $A_R^2\delta_R$ after the two external legs are already smeared. Thus
$$
|S^c_{R,b}(H,F,G)|\le C_{J,H}(R/b)^4\delta_R .
\tag{4}
$$
Here $A_R$ in $A_R^2=R^3\chi_R$ denotes the magnetic normalization, distinct from $A_R(H,\mathcal F)$ in (3). Indeed $A_R^2/(R^3 b^3u_R^2)=(R/b)^3$; one further $R/b$ is the actual first-order amplification. At the fixed previously used radius $b=R^{3/4}$, nonvanishing first-order shear requires $\delta_R\gtrsim R^{-1}$ on the testing sequence. Conversely, $\delta_R=o(R^{-1})$ forces the complete traceless two-probe response to vanish at that radius, including the already controlled cross pairings.

On any actual *Gaussian* magnetic moment tangent the qualitative convergence $\delta_R\to0$ suffices if the radius can follow the tangent. Choose a growing countable collection of nonnegative compact cutoffs $\varphi_N\ge1$ on the radius-$N$ physical ball. Their fourth deficits $\delta_{R,N}$ tend to zero separately. By a diagonal choice take $N_R\to\infty$ with $\max_{N\le N_R}\delta_{R,N}\to0$, and set
$$
\rho_R=\max\left\{R^{-1/4},\max_{N\le N_R}\delta_{R,N}^{1/5}\right\},\qquad
b_R=\lceil R\rho_R\rceil .
$$
This is one scale choice for every fixed smooth test, independent of any particular pair. The physical radius tends to zero, $b_R\ge R^{3/4}$, and all running contact, higher-derivative and midpoint estimates still tend to zero (their error expressions above apply directly without a fixed upper power). For any fixed compact test family, eventually one of the $\varphi_N$ dominates the support and, after a fixed rescaling, the absolute magnetic weights. For that $N$, (4) tends to zero, bounded by $C\delta_{R,N}^{1/5}$ whenever $\delta_{R,N}>0$, and equals zero if the deficit vanishes. Thus the actual amplified traceless response of a **positive** shell vanishes on every such two-source test for this scale choice. If the Gaussian tangent has a nonzero relative-translation contact, the native quartic residual on the solenoidal test pays that contact. A Gaussian tangent is an explicit hypothesis for the adaptive result; the finite-cutoff inequality (4) has no such hypothesis.
