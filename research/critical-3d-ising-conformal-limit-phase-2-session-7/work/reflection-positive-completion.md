# Positive finite-amplitude completions of the quartic sign action

**Ninth-batch continuation.** [completion-critical-threshold.md](completion-critical-threshold.md) proves the own-threshold statement \(\limsup_N\beta_c^{[N]}(g)\le\beta_c(g)\) at every fixed \(g>0\). The proof transfers a strict finite physical variance witness above the lattice Gaussian bound; compact-prior reflection positivity, regular-temperature state identification and left continuity pay the completion's free-state infrared bound. No completion GHS or two-sided critical convergence is assumed. [conditional-completion-transport.md](conditional-completion-transport.md) improves the physical finite-alphabet and shrinking-source calibration windows while retaining the complete kernels.

**Eighth-batch continuation.** [uniform-quadrature-completion.md](uniform-quadrature-completion.md) removes the order-dependent threshold below. Gaussian quadrature underestimates the centered quadratic exponential, so the same complete amplitude disk works for every \(N\): \(\|\Delta_{g,N}\|_\kappa\le C(A/g)^N\), with constants and a large-hardness threshold independent of \(N\). Its physical-field theorem permits fixed hardness and \(N=O(\log(1/a))\), at the actual quartic critical coupling in fresh finite boxes. The fixed-order construction and coefficients below are retained; the historical absence of a uniform-in-order claim is superseded by that note.

**Seventh-batch continuation.** [positive-completion-comparison.md](positive-completion-comparison.md) uses the attractiveness of the actual spin laws to obtain a valid magnetic comparison at the full \(O(g^{-N})\) action accuracy. Its finite-box relative-entropy and whole-sign-law bounds retain the actual quartic susceptibility. These comparisons are at a common physical temperature and do not assert \(O(g^{-N})\) accuracy of the completion's own critical temperature. [nonlinear-observable-correctors.md](nonlinear-observable-correctors.md) uses RC26 to construct an optimal explicit local observable correction with a complete \(O(g^{-3})\) remainder.

Date: 2026-10-29 (UTC), sixth exploration batch, continuing from
`f8102f02981797fdbdfc5f18def78cb9b39d9a94`. Status: author derivations,
not independently reviewed or formally certified.

This note gives a finite-state, nearest-neighbor approximation that
retains exact bond reflection positivity. For every fixed integer
\(N\ge1\), it has \(N\) positive amplitudes and its complete conditional
sign action differs from the quartic action by \(O(g^{-N})\) in a
volume-uniform connected-interaction norm. The estimate includes
bounded complex physical sources. Three amplitudes reproduce the full
second-order action, including a concrete term repairing the negative
four-spin reflection direction in
[pair-truncation-reflection.md](pair-truncation-reflection.md).

The finite-amplitude model is kept exactly; its effective action is
not truncated to make the reflection-positivity assertion. Arbitrary
order in the local action is not asserted to give the same order of
critical-temperature matching. A justified \(O(g^{-2})\)
susceptibility-threshold comparison is given separately below.

## 1. Model and main theorem

Normalize the radial one-site prior as

\[
 \rho_g(dr)=z_g^{-1}e^{-g(r^2-1)^2}\mathbf1_{r>0}\,dr,
 \qquad t=(8g)^{-1/2},\qquad v=(r-1)/t.
 \tag{RC1}
\]

Let

\[
 Q_{g,N}=\sum_{j=1}^N p_j(g)\delta_{r_j(g)}
 \tag{RC2}
\]

be its positive \(N\)-node Gaussian quadrature: its nodes and weights
match the moments of \(\rho_g\) through degree \(2N-1\). In particular,
\(p_j>0\), \(\sum_jp_j=1\), and \(r_j>0\). The construction is
spelled out in section 2 and involves only one-site integrals.

For a finite graph \(G=(V,E)\), use the physical spin alphabet
\(\{\pm r_1,\ldots,\pm r_N\}\) and the measure

\[
 d\mu^{[N]}_{g,J,h}(\phi)\propto
 e^{\sum_{xy\in E}J_{xy}\phi_x\phi_y+\sum_xh_x\phi_x}
 \prod_{x\in V}\left\{\frac12\sum_{j=1}^Np_j
            (\delta_{r_j}+\delta_{-r_j})(d\phi_x)\right\}.
 \tag{RC3}
\]

This has the same nearest-neighbor physical coupling as the quartic
model; only the independent one-site radial measure is replaced.
The retained spin is still the sitewise sign \(s_x=\operatorname{sign}
\phi_x\).

For a radial prior \(\rho\), write its normalized fixed-sign weight as

\[
 W^\rho(s,h)=\mathbb E_{\rho^{\otimes V}}
    e^{\sum_{xy}J_{xy}s_xs_yr_xr_y+\sum_xh_xs_xr_x}.
 \tag{RC4}
\]

**Finite-amplitude approximation theorem.** Fix \(N,D,B,H,\kappa\).
For graphs of maximum degree at most \(D\), complex couplings
\(|J_{xy}|\le B\), and complex sources \(|h_x|\le H\), there are
\(g_0,C<\infty\), independent of the graph and sign record, such that
for \(g\ge g_0\)

\[
 \log W^{\rho_g}(s,h)-\log W^{Q_{g,N}}(s,h)
       =\sum_{S\subseteq V}\Delta_{g,N,S}(s_S;h_S),
 \tag{RC5}
\]

with holomorphic connected-support terms and

\[
 \boxed{\quad
 \|\Delta_{g,N}\|_\kappa:=
 \sup_x\sum_{S\ni x}e^{\kappa|S|}
       \sup_{s,\,|J|\le B,\,|h|\le H}|\Delta_{g,N,S}|
               \le Cg^{-N}.\quad}
 \tag{RC6}
\]

The logarithms here are the branches supplied by the amplitude
expansion, continued from zero fluctuation, as in section 3. Both
actions have the common leading Ising term. Each full correction to
that term has norm \(O(g^{-1})\). Fixed source derivatives and
derivatives in a homogeneous bounded coupling parameter satisfy the
corresponding bounds on smaller parameter domains. In particular the
derivative of the difference remains \(O(g^{-N})\); differentiating a
bare real error estimate is not being used.

For real ferromagnetic nearest-neighbor couplings on a
reflection-invariant box, RC3 and its exact sign marginal are **bond
reflection positive for every \(N\) and every \(g>0\)**. This
positivity statement has no large-\(g\) approximation in it.

All constants and the hardening threshold may depend on the fixed
order \(N\) and support weight \(\kappa\). There is no uniform claim
as \(N\to\infty\) at fixed \(g\).

## 2. Positive quadrature and its scale

Here is a self-contained existence argument for RC2. Let \(P_N\) be
the monic degree-\(N\) polynomial orthogonal to all lower-degree
polynomials in \(L^2(\rho_g)\). Its moment Gram matrix is strictly
positive, so \(P_N\) exists uniquely. It has exactly \(N\) simple
zeros in \((0,\infty)\): otherwise the product of its interior
sign-changing factors has degree less than \(N\), and its product
with \(P_N\) has one fixed sign and a nonzero integral, contradicting
orthogonality.

Let \(r_j\) be these zeros, \(\ell_j\) their Lagrange interpolation
polynomials, and \(p_j=\int\ell_j\,d\rho_g\). Division by \(P_N\)
shows that the resulting rule integrates every polynomial of degree
at most \(2N-1\) exactly: the quotient has degree at most \(N-1\)
and its integral against \(P_N\) vanishes. Applying exactness to
\(\ell_j^2\) gives

\[
 p_j=\int\ell_j(r)^2\rho_g(dr)>0.
 \tag{RC7}
\]

Exactness for the constant polynomial gives \(\sum_jp_j=1\).
This is also a constructive moment-matrix prescription. The
symmetric tridiagonal eigenvalue implementation is the standard
Golub–Welsch construction [GW]; the positivity and exactness needed
here have just been proved.

The scaled prior \(\nu_g\) of \(v\) has density proportional to

\[
 e^{-v^2/2-tv^3/2-t^2v^4/8}\mathbf1_{v>-1/t}.
 \tag{RC8}
\]

Since
\(v^2/2+tv^3/2+t^2v^4/8=(v^2/2)(1+tv/2)^2\ge v^2/8\)
on that half-line, all its fixed moments converge, with uniformly
Gaussian-dominated tails, to those of a standard normal variable.
The coefficients of its monic orthogonal polynomial therefore
converge to the coefficients of the probabilists' Hermite polynomial
\(\operatorname{He}_N\). Its limiting zeros are simple. Hence, for
fixed \(N\),

\[
 r_j=1+t\{z_j+O_N(t)\},\qquad
 |r_j-1|\le C_Nt,
 \tag{RC9}
\]

where \(z_j\) are the zeros of \(\operatorname{He}_N\). The weights
converge to the positive normal-quadrature weights. The same moment
argument, or the local Laplace expansion, gives these asymptotics to
any fixed further order.

### The three-amplitude model explicitly

For \(N=3\), the scaled orthogonal polynomial starts as

\[
 P_3(v;t)=v^3-3v+
       t\left(\frac{27}{2}v^2-\frac{21}{2}\right)+O(t^2).
 \tag{RC10}
\]

Indeed \(\mathbb E v^{2k}=(2k-1)!!+O(t^2)\) and
\(\mathbb E v^{2k+1}=-(t/2)(2k+3)!!+O(t^3)\);
orthogonality against \(1,v,v^2\) gives RC10. Root perturbation and
the first three moment equations then give

\[
 \begin{array}{c|c|c}
 j&r_j&p_j\\\hline
 -&1-\sqrt3t-5t^2+O(t^3)
       &\frac16-\frac{5}{4\sqrt3}t+O(t^2)\\
 0&1-\frac72t^2+O(t^3)&\frac23+O(t^2)\\
 +&1+\sqrt3t-5t^2+O(t^3)
       &\frac16+\frac{5}{4\sqrt3}t+O(t^2).
 \end{array}
 \tag{RC11}
\]

The model used in the theorem uses the **exact moment-defined nodes
and weights**, not just the displayed truncations of RC11. Keeping
only those displayed terms would not, without additional error
estimates, establish RC6 at order \(g^{-3}\).

## 3. Why matching finitely many moments controls the full local action

This argument does not expand the retained Ising partition function.
All signs are fixed, with arbitrary long-range correlations allowed
when they are subsequently averaged.

Set

\[
 u_x=r_x-1,\qquad
 K_{xy}=J_{xy}s_xs_y,\qquad
 b_x=s_xh_x+\sum_{y\sim x}K_{xy}.
\]

Introduce a complex bookkeeping parameter \(\lambda\) through

\[
 \mathcal A^\rho(\lambda;s,h)
 =\log\mathbb E_{\rho^{\otimes V}}
      \exp\left\{\lambda\sum_xb_xu_x
                +\lambda^2\sum_{xy}K_{xy}u_xu_y\right\}.
 \tag{RC12}
\]

At \(\lambda=1\), this is the correction to
\(H_{\rm Is}(s,h)=\sum_{xy}K_{xy}+\sum_xh_xs_x\) in RC4. The
factor \(\lambda^2\) on an edge counts its two fluctuation variables.

### A common large analytic disk

Write \(\eta=\lambda t\). For both the scaled continuous measure
\(\nu_g\) and its scaled quadrature, the following hold uniformly in
large \(g\): bounded fixed moments, Gaussian exponential moments
for a sufficiently small quadratic exponent, and bounded
\(\mathbb E[|v|e^{a|v|}]\) for each fixed \(a\). For the quadrature
these follow from its bounded nodes RC9.

Choose a sufficiently small \(c>0\), depending on
\(N,D,B,H,\kappa\). For \(|\eta|\le c\) and
\(|b|\le H+DB\), the one-site factor
\(M(\eta b)=\mathbb E e^{\eta bv}\) differs from one by less than
\(1/2\). Its logarithm and reciprocal are analytic. The normalized
complex tilted measure has uniform total-variation bounds

\[
 \int |v|^k e^{Lc^2v^2}|d\nu_{\eta b}(v)|\le C_k
 \quad(0\le k\le D),
 \tag{RC13}
\]

for the fixed \(L\) needed below, after decreasing \(c\) if necessary.

Factor these one-site measures and expand the residual edge factors
\(e^{\eta^2K_{xy}v_xv_y}-1\). A connected edge set \(F\) with
\(m\) edges contributes in absolute value at most

\[
 (B c^2 M^2)^m.
 \tag{RC14}
\]

This uses
\(|e^z-1|\le|z|e^{|z|}\),
\(|v_xv_y|\le(v_x^2+v_y^2)/2\), and RC13. At a specified site there
are at most \(D^{2m}\) connected \(m\)-edge sets, by the doubled-edge
walk count in LE19. Thus \(c\) can be chosen so that the weighted
polymer activities satisfy the hard-core cluster criterion with
control function \(|Q|\), including the factor
\(e^{[\kappa(D+1)+1]|Q|}\). Ueltschi's rooted bound [U], exactly as
in LE20–LE22, then gives an absolutely convergent connected expansion
for RC12, uniformly on

\[
 |\lambda|\le R_g:=c/t.
 \tag{RC15}
\]

Assign a one-site logarithm to \(N_G[x]\) and a cluster to the closed
neighborhood of the union of its amplitude supports. These sets are
connected. The total interaction satisfies

\[
 \sup_{|\lambda|\le R_g}
           \|\mathcal A^\rho(\lambda)\|_\kappa\le C_0
 \tag{RC16}
\]

for each prior, with \(C_0\) independent of volume and \(g\). The
construction uses the same support-assignment rule for both priors.

### Identical coefficients and a Cauchy tail

The coefficient of \(\lambda^k\) in a one-site, polymer, or cluster
term is a polynomial in moments \(\mathbb E u^j\) with \(j\le k\).
This follows directly from RC12: every power of \(\lambda\) counts
one power of \(u\); expansion of tilted normalizing denominators
preserves that degree count. At a fixed order only finitely many
edge/cluster terms can contribute. Because the two priors match
moments through \(2N-1\), their assigned coefficients agree through
that order, support by support.

Cauchy's estimate in the connected-interaction norm now gives, for
\(R_g\ge2\),

\[
 \begin{split}
 \|\mathcal A^{\rho_g}(1)-\mathcal A^{Q_{g,N}}(1)\|_\kappa
 &\le2C_0\sum_{k\ge2N}R_g^{-k}\\
 &\le4C_0(t/c)^{2N}=O(g^{-N}).
 \end{split}
 \tag{RC17}
\]

This proves RC5–RC6, including every generated interaction. The
complex parameter domains can first be enlarged by a fixed amount;
Cauchy estimates then give the claimed coupling and source
derivatives. Polynomial support-size factors from derivatives are
absorbed by a slightly larger initial \(\kappa\).

For completeness the first coefficient in RC12 is
\(\mathbb E u\sum_xb_x=O(g^{-1})\), and the remaining Cauchy tail
from degree two is also \(O(t^2)\). This proves the separate
\(O(g^{-1})\) bound for each full correction to the Ising action.

The order is generally sharp. In one site at a fixed nonzero real
\(b\), the limiting normal-quadrature defect in degree \(2N\) is
\(N!\): subtract the square of the monic
\(\operatorname{He}_N\), whose normal squared norm is \(N!\), and
use exactness of the remaining polynomial of degree at most
\(2N-1\). Hence

\[
 \log\mathbb E_{\rho_g}e^{bu}
       -\log\mathbb E_{Q_{g,N}}e^{bu}
 =\frac{N!}{(2N)!}b^{2N}t^{2N}+o(t^{2N}).
 \tag{RC18}
\]

## 4. Exact reflection positivity and bounded-source consequences

Across a nearest-neighbor bond reflection plane, the physical cross
weight for RC3 is

\[
 \prod_{x\in\partial\Lambda_-}
       e^{J_x\phi_x\phi_{\theta x}}
 =\sum_{\boldsymbol n\ge0}
       \prod_x\frac{J_x^{n_x}}{n_x!}
       \prod_x\phi_x^{n_x}\prod_x\phi_{\theta x}^{n_x}.
 \tag{RC19}
\]

For real \(J_x\ge0\), the half measures are identical positive
measures. Integrating a left test and its reflected conjugate yields
a sum of nonnegative multiples of squared half integrals. The spin
alphabet is finite, so absolute convergence is immediate. The sign
map is sitewise and commutes with reflection, hence the exact sign
marginal inherits the same property. This proves the theorem's
positivity assertion. The argument also allows reflected real
one-body fields.

At a fixed sign record, let \(m^\rho_x(s)\) and
\(C^\rho_{xy}(s)\) be the conditional physical mean and covariance.
Subtract RC5 at zero source and differentiate on a smaller source
polydisc. The derivative version of RC6 gives

\[
 \sup_{s,x}|m^{\rho_g}_x(s)-m^{Q_{g,N}}_x(s)|\le Cg^{-N},
 \qquad
 \sup_{s,x}\sum_y|C^{\rho_g}_{xy}(s)-C^{Q_{g,N}}_{xy}(s)|
       \le Cg^{-N}.
 \tag{RC20}
\]

Fixed higher conditional cumulant rows have the analogous bound.
These are comparisons at the same sign record; the unconditional
sign laws are different measures.

For real physical sources \(|h_x|\le H\), summing RC6 and using
positive partition functions gives

\[
 \left|\log\mathbb E_{\mu_g}e^{\sum h_x\phi_x}
       -\log\mathbb E_{\mu_g^{[N]}}e^{\sum h_x\phi_x}\right|
       \le2C|V|g^{-N}.
 \tag{RC21}
\]

The same bound holds for arbitrary real linear sources on the signs:
one simply multiplies both zero-physical-source weights by the same
positive sign-source factor. The zero-source sign laws also have
total-variation distance at most
\(\min\{1,e^{2C|V|g^{-N}}-1\}\). Thus \(|V|g^{-N}\to0\) is a
sufficient finite-volume comparison window that preserves exact RP
in the approximating model. The continuous and finite-alphabet
**physical** measures are singular; no total-variation assertion
about those measures is intended.

## 5. The full second-order action, including physical sources

The quadrature theorem is constructive at every fixed order. For
\(N=3\), it also permits an explicit description of what is being
completed. Put

\[
 P_1(b)=\frac12b^2-\frac32b,
 \qquad
 P_2(b)=-\frac12b^3+\frac{15}{4}b^2-\frac{87}{8}b.
 \tag{RC22}
\]

For the exact quartic model, and for its exact three-amplitude
completion with an error of the same order, the normalized
fixed-sign logarithm is

\[
 \begin{split}
 \log W(s,h)={}&H_{\rm Is}(s,h)
        +t^2\sum_xP_1(b_x)\\
 &+t^4\left\{\sum_xP_2(b_x)
       +\sum_{xy\in E}
          \left[K_{xy}(b_x-\tfrac32)(b_y-\tfrac32)
                    +\tfrac12K_{xy}^2\right]\right\}
       +\sum_S\mathcal E_S(s;h),
 \qquad \|\mathcal E\|_\kappa\le Ct^6.
 \end{split}
 \tag{RC23}
\]

The bound is complete and uniform on bounded complex source and
coupling domains. Constants independent of the signs have been kept
in RC23 so that the source formula remains unambiguous.

### Derivation of the coefficients and local remainder

For a standard normal \(v\), write
\(A_b=bv-v^3/2\) and \(B=-v^4/8\). Expanding the one-site integral
\(\mathbb E e^{tA_b+t^2B}\), odd powers integrate to zero. Its
degree-two and degree-four coefficients are

\[
 c_2(b)=\frac12(b^2-3b+3),\qquad
 c_4(b)=\frac18b^4-\frac54b^3
               +\frac{45}{8}b^2-\frac{105}{8}b+\frac{105}{8}.
 \tag{RC24}
\]

Taking the logarithm and subtracting the value at \(b=0\) gives
\(t^2P_1(b)+t^4P_2(b)+O(t^6)\). A symmetric saddle cutoff
\(|tv|\le1/2\), followed by Taylor expansion through degree five,
justifies the remainder: intermediate-parameter derivatives are
polynomials times a fixed integrable Gaussian, and the excluded
tails are exponentially small, as in CN8. The statement is uniform
on bounded complex \(b\) domains.

Under the normalized one-site tilt by \(bu\),

\[
 \mathbb E_bu=t^2(b-\tfrac32)+O(t^4),\qquad
 \mathbb E_bu^2=t^2+O(t^4).
\]

Consequently a single edge has activity

\[
 \mathbb E[e^{K_{xy}u_xu_y}-1]
 =t^4\left[K_{xy}(b_x-\tfrac32)(b_y-\tfrac32)
                         +\tfrac12K_{xy}^2\right]+O(t^6).
 \tag{RC25}
\]

Two distinct edges meeting at a vertex have endpoint first moments,
so their lowest contribution is
\(O(t^2)O(t^2)O(t^2)=O(t^6)\). Three or more distinct edges have
total absolute degree at least six. Products of two smallest
polymer activities start at order \(t^8\). There are no other
order-four connected edge contributions.

To make this power counting a complete interaction-norm statement,
use RC12–RC16 for the continuous prior and retain the Taylor
coefficients through degree five in \(\lambda\); its Cauchy tail
has norm \(O(t^6)\). In the finitely many remaining local coefficient
types use the one-site moment expansions above. Every odd total
fluctuation degree gains an additional power of \(t\), because an
odd one-site moment of degree \(k\) is \(O(t^{k+1})\). The only
degree-four edge type with all vertices of even degree is the
repeated single edge already in RC25. This proves that all omitted
assigned coefficients have norm \(O(t^6)\), and establishes RC23.
RC6 with \(N=3\) transfers the same formula to the exact
three-amplitude model.

For example, differentiating RC23 yields the conditional physical
mean

\[
 \begin{split}
 m_x(s;h)=s_x\bigg[1+t^2(b_x-\tfrac32)
   +t^4\bigg\{-\frac32b_x^2+\frac{15}{2}b_x-\frac{87}{8}
       +\sum_{y\sim x}K_{xy}(b_y-\tfrac32)\bigg\}\bigg]
          +O(g^{-3}),
 \end{split}
 \tag{RC26}
\]

uniformly in the sign record, with a local derivative remainder.
The first correction is
\(s_x+(2\sum_yJ_{xy}s_y-3s_x)/(16g)\) at zero source. The covariance
through this order is

\[
 C_{xy}(s;h)
 =t^2\delta_{xy}
  +t^4\left[(\tfrac{15}{2}-3b_x)\delta_{xy}+J_{xy}\right]
  +R_{xy},\qquad \sup_x\sum_y|R_{xy}|\le Cg^{-3},
 \tag{RC27}
\]

where \(J_{xx}=0\). Thus the completion matches the physical source
amplitude and the covariance contact terms, not just a zero-source
spin interaction.

## 6. Explicit repair of the four-site reflection direction

Take the four-site path \(a-b-c-d\), with reflection exchanging
\(a\leftrightarrow d\) and \(b\leftrightarrow c\), all physical
couplings equal to \(\beta>0\), and zero source. Here letters also
denote the signs. Substitution in RC23 gives, through order \(t^4\),
a pair action with coefficients

\[
 \begin{aligned}
 J_{ab}=J_{cd}
    &=\beta-3\beta t^2
         -\left(\frac{39}{2}\beta+\frac12\beta^3\right)t^4,\\
 J_{bc}&=\beta-3\beta t^2
         -\left(\frac{39}{2}\beta+\beta^3\right)t^4,\\
 J_{ac}=J_{bd}&=\beta^2t^2+\frac92\beta^2t^4,\\
 J_{ad}&=\beta^3t^4=\frac{\beta^3}{64g^2}.
 \end{aligned}
 \tag{RC28}
\]

The remaining constant at order \(t^4\) is \(15\beta^2t^4\).
For instance, writing the three nearest-neighbor sign products as
\(q_1=ab,q_2=bc,q_3=cd\), the last coupling comes from the term
\(\beta^3q_1q_2q_3=\beta^3ad\) in the edge sum of RC23. This
coefficient calculation was also evaluated with exact rational
Walsh-polynomial arithmetic using Python through `uv`.

Write \(A=J_{bc}\), \(B=J_{ac}=J_{bd}\), \(C=J_{ad}\),
\(u=\tanh A\), \(v=\tanh B\), \(w=\tanh C\), and
\(L=\cosh A\cosh^2B\cosh C\). The cross kernel is

\[
 e^{Abc+B(ac+bd)+Cad}.
\]

In the odd Walsh basis \((b,a)\), \((c,d)\), its block is

\[
 L\begin{pmatrix}
      u+wv^2&v+uvw\\
      v+uvw&uv^2+w
   \end{pmatrix}.
 \tag{RC29}
\]

For the previously negative test \(f=a-(v/u)b\), the normalized
counting form is now

\[
 L\left\{v^2(u-u^{-1})
             +w(1-2v^2+v^4/u^2)\right\}.
 \tag{RC30}
\]

Substituting RC28 gives

\[
 \boxed{\quad
 t^4\cosh\beta\,\beta^3
     \left[1-\frac{\beta}{\sinh\beta\cosh\beta}\right]
       +O_\beta(t^6)>0
 \quad}
 \tag{RC31}
\]

for each fixed \(\beta>0\) and sufficiently small \(t\).
The bracket is positive because
\(\sinh\beta\cosh\beta>\beta\). The corresponding determinant
of the odd block has leading term
\(\cosh^2\beta\,\beta^3t^4
[\tanh\beta-\beta\operatorname{sech}^2\beta]>0\).
Using the original first-order \(u,v\) in the test changes only the
\(O(t^6)\) remainder.

As in PR9, symmetric half weights can be canceled by the test.
The complete action remainder on this fixed graph changes the form
by \(O(t^6)\), so RC31 applies to the exact quartic and exact
three-amplitude sign laws as well, up to their positive partition
prefactors. This identifies a specific second-order repair; it does
not claim that truncating RC23 on arbitrary graphs preserves RP.
The exact positive-amplitude representation is what supplies RP at
all orders and in every reflected box.

## 7. A justified critical consequence and its order

For fixed \(N\ge2\), RC6 and LE3–LE4 show that the complete
zero-source sign action of RC3 has the same first-order pair action
as the quartic model, with an even connected remainder of norm
\(O(g^{-2})\). Apply session 6's
[WE30–WE35 at 756b875](https://github.com/TheorySwampland/ising-model-cache/blob/756b8757d63a79329b7747cb19a0de676afe130b/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md)
to that remainder. On a fixed compact positive \(\beta\) interval,
the surrogate sign correlations are bracketed by the first-order
ferromagnetic pair family at \(\beta\pm C_Ng^{-2}\).

Here are the state and susceptibility points needed for this use,
rather than assuming them from proximity of actions.

First, any even bounded scalar one-site measure satisfies the
monomial GKS inequalities for nonnegative pair couplings. An
elementary doubled-variable proof suffices: for independent
one-site variables \(\phi,\psi\), every integral of
\((\phi+\psi)^a(\phi-\psi)^b\) is zero if an exponent is odd and
nonnegative if both are even. If \(b\) is odd, exchange the replicas;
if \(b\) is even and \(a\) odd, flip both signs. Expand
\((\phi_A-\psi_A)(\phi_B-\psi_B)\) in the sum/difference variables;
all coefficients are nonnegative. The doubled pair weight is
\(\exp\{\frac12\sum J_{xy}(X_xX_y+Y_xY_y)\}\), whose expansion
also has nonnegative coefficients. The covariance is thus
nonnegative. Absolute convergence follows from bounded spins.

Consequently physical monomials increase with the coupling and
when a finite free graph is enlarged. They are bounded for RC3, so
their limits exist. On its finite alphabet, polynomials determine
all local probabilities; this constructs the free state and its
sign marginal. Its physical susceptibility is nondecreasing in
\(\beta\).

Second, the canonical amplitude/Edwards–Sokal representation gives

\[
 \langle s_xs_y\rangle=\mathbb P(x\leftrightarrow y),\qquad
 \langle\phi_x\phi_y\rangle
       =\mathbb E[r_xr_y\mathbf1_{x\leftrightarrow y}].
\]

Since \(r_{\min}>0\) and \(r_{\max}<\infty\),

\[
 r_{\min}^2\langle s_xs_y\rangle
 \le\langle\phi_x\phi_y\rangle
 \le r_{\max}^2\langle s_xs_y\rangle.
 \tag{RC32}
\]

The physical and sign susceptibilities have the same finiteness
threshold in the free state. Denote it by \(\beta_c^{[N]}(g)\);
no equality with a separately defined magnetization threshold is
needed. Passing the pair envelopes to the free limits and summing
two-point functions proves

\[
 |\beta_c^{[N]}(g)-\beta_c^{(1)}(g)|\le C_Ng^{-2},
 \qquad
 |\beta_c^{[N]}(g)-\beta_c(g)|\le C'_Ng^{-2}.
 \tag{RC33}
\]

The second inequality uses WE35 for the actual quartic model. The
first-order pair threshold lies in the compact interval for large
\(g\), as in that comparison. No convention about susceptibility
at the threshold is required.

This obtains a finite-state, finite-range, exactly RP reference with
the already paid critical accuracy. It does **not** improve RC33
to \(O(g^{-N})\). Separate envelopes around the common pair action
lose the higher-order cancellation. Nor does a same-bond-record
Lipschitz estimate on conditional odds order two generally
non-attractive perturbed bond laws. A legitimate relative comparison
would be an additional theorem.

The companion
[reflection-positive-pair-family.md](reflection-positive-pair-family.md)
constructs a different RP completion from an all-walk resolvent pair
kernel with a nearest-neighbor Gaussian auxiliary representation.
Its leading third-axial-distance coefficient
\(\beta^3/(64g^2)\) agrees with RC28. The present completion instead
retains a finite physical alphabet and the original nearest-neighbor
geometry, and achieves arbitrary fixed order for the full local
action and bounded physical-source response.

## 8. Limits that matter for later imports

The source domain in RC6 is fixed in physical units. It does not
include sources of size \(\sqrt g\). Already in one site at
\(N=3\), the scaled radial fluctuation converges to the three-point
normal quadrature, whose generating function is

\[
 \frac23+\frac13\cosh(\sqrt3z),
 \tag{RC34}
\]

rather than \(e^{z^2/2}\). Their sixth moments are respectively
\(9\) and \(15\). Thus a fixed finite number of amplitudes cannot
match the full microscopic Gaussian noise law on its natural scale;
this is compatible with arbitrarily high fixed accuracy for bounded
physical sources by choosing a larger fixed \(N\).

RP and the monomial GKS argument above do not supply GHS or a
Lee–Yang theorem for the surrogate one-site prior. Those properties
would need their own verification if used. The approximation also
does not establish a nonzero scaling limit, a positive Binder lower
bound, fixed-strength hard-spin universality, or conformal
covariance. Its deliverables are the exact positive representation,
the complete local approximation with a specified norm and source
domain, and the explicit repair of the finite reflection defect.

## Sources and derivation record

- [GW] Gene H. Golub and John H. Welsch, *Calculation of Gauss
  quadrature rules*, Mathematics of Computation **23** (1969),
  221–230, [doi:10.1090/S0025-5718-69-99647-1](https://doi.org/10.1090/S0025-5718-69-99647-1).
  The standard positive quadrature construction is used; section 2
  supplies the required exactness/positivity proof directly.
- [U] Daniel Ueltschi, *Cluster expansions and correlation
  functions*, Moscow Mathematical Journal **4** (2004), 511–522,
  [arXiv:math-ph/0304003v3](https://arxiv.org/abs/math-ph/0304003v3),
  Theorem 1 and its rooted bound. Section 3 checks its hypotheses on
  the enlarged bookkeeping disk.
- [local-effective-action.md](local-effective-action.md), LE13–LE23:
  amplitude factorization, connected support assignment, and the
  first-order pair action.
- [conditional-noise-transfer.md](conditional-noise-transfer.md),
  CN6–CN9: Gaussian-dominated one-site saddle estimates. The fixed
  scaled-source noise theorem there has a different source domain
  from RC6.
- [pair-truncation-reflection.md](pair-truncation-reflection.md): the
  exact negative four-spin form repaired in section 6.

The new connected-action comparison, explicit second-order
coefficients, and finite-amplitude completion are author
derivations recorded here, not claims of independent certification
or literature novelty.
