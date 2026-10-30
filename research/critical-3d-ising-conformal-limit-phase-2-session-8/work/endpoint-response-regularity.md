# Actual endpoint response atoms from an anchored diffuse average

Date: 2026-10-29, America/Los_Angeles. Seventeenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
Status: author derivations from the inherited inputs below; not
independently reviewed or formally verified. No priority claim.
The root guide and complete unit ENTRY were read.

## 1. The fixed-threshold regularity gate can genuinely fail

[SOC] completes standardized odd observations on radii
\(L_R=o(T_R)\), \(T_R=\log\log\log(e^{e^e}+R)\). Its
fixed sharp-clipping argument additionally requires that the
endpoint response measures put vanishing mass near the prescribed
threshold. This note proves that this condition cannot hold
uniformly over the admitted nonnegative probability kernels.
The obstruction occurs in the original critical nearest-neighbor
Ising free state, without changing the prior or adding an action.

Mix a fixed finite positive average, carrying mass a, with a
diffuse positive average, carrying mass \(1-a\), whose support
recedes from the fixed window. The diffuse average tends to zero
in ordinary mean square. Its magnetic endpoint coefficient remains
one. These two facts give the exact response-measure limit
\[
 \nu_{p_n}\ \Longrightarrow\
       a\nu_r+(1-a)\operatorname{Law}_\mu
          \left(M_r/\sqrt{\mu M_r^2}\right),\qquad 0<a<1.
 \tag{ERR1}
\]
Here r is the fixed anchor kernel and \(p_n=ar+(1-a)q_n\).
The second measure is discrete for Ising spins. It creates actual
response atoms although every finite-block response measure has
a Lebesgue density. Every prescribed threshold \(K>1\) can occur
as an atom location for a suitable fixed anchor.

This is a negative result for uniform endpoint regularity and for
the proposed smoothing argument. It does not refute fixed-clipping
field projection itself, a scaling limit, or the full original
conformal-limit target. A proof of fixed clipping for all these
kernels would have to retain or resolve the response boundary layer.
For spatially diffuse kernels without an anchor, response regularity
remains a separate open question.

## 2. Actual model and inherited inputs

Throughout this note
\(\mu=\mu_{\beta_c}^{\mathrm f}\) is exactly the original
three-dimensional nearest-neighbor Ising free state, and
\(G(x,y)=\mu(\sigma_x\sigma_y)\). No quartic parameter-uniform
extension is claimed. For a fixed local odd F write
\[
 \ell(F)=\lim_{|y|\to\infty}
              \frac{\mu(F\sigma_y)}{G(0,y)},\qquad
                       \ell(\sigma_u)=1.
 \tag{ERR2}
\]
This is the already constructed physical endpoint functional.
The second identity uses the inherited fixed-shift correlation
ratio. The limit in ERR2 is taken with the support of F fixed;
the n-limit in ERR1 is taken afterward.

The following existing inputs are used at their stated scopes.

* SBR2--SBR7: for every finite nonnegative probability kernel p,
  \(M_p=\sum p(u)\sigma_u\), \(v_p=\mu M_p^2\), the symmetric
  response probability \(\nu_p\) has a Lebesgue density, and
  \(\ell(\sqrt{v_p}\psi(M_p/\sqrt{v_p}))
  =\int\psi'\,d\nu_p\) for odd Lipschitz functions and for
  fixed odd polynomials.
* PR26, equivalently LD7 at the Ising endpoint: a fixed bounded
  local test H on W decouples, relatively, from every remote
  even source packet of fixed total mass. In particular, for
  \(u,y\notin B_N\) and \(0<\eta<1/3\),
  \[
   |\mu(H\sigma_u\sigma_y)-\mu(H)G(u,y)|
            \le C_{W,\eta}\|H\|_\infty N^{-\eta}G(u,y).
   \tag{ERR3}
  \]
* The physical Wick upper bound with repeated labels retained,
  and the infrared estimate
  \(G(x,y)\le C(1+|x-y|)^{-1}\).
  The latter is also stated as (1.6) of [DCP], in dimension three.

The current limit and PR26 remain inherited exploratory results;
this note adds the anchored construction and its consequences.
No terminal-kernel covariance or thermal-response premise is used.

## 3. A receding diffuse average and two endpoint estimates

Fix a nonnegative probability kernel r on a finite window
\(W\subset B_{R_0}\). Put
\[
 A=M_r=\sum_{u\in W}r(u)\sigma_u,\quad
 v_r=\mu A^2>0,\quad
 D_n=3n e_1+\{-n,\ldots,n\}^3,\quad
 B_n=\frac1{|D_n|}\sum_{u\in D_n}\sigma_u .
 \tag{ERR4}
\]
Take \(n\ge R_0+1\), so the two supports are disjoint and
separated by order n. Let \(q_n=\mathbf1_{D_n}/|D_n|\).
The infrared bound, summed over a cube, gives
\[
 w_n:=\mu B_n^2\le Cn^{-1},\qquad
 c_n:=\max_{x\in W}\mu(\sigma_xB_n)\le C_Wn^{-1}.
 \tag{ERR5}
\]
For the first bound each covariance row in \(D_n\) sums to
at most \(Cn^2\), and \(|D_n|\asymp n^3\). The second
bound uses the distance between W and \(D_n\). In particular
\(B_n\to0\) in \(L^2(\mu)\), while \(\ell(B_n)=1\)
exactly for every n.

If H is even and supported on W, ERR3, division by \(G(0,y)\),
and the fixed-u correlation ratio imply
\[
 \ell(HB_n)=\mu(H)+O_{W,\eta}
                   (\|H\|_\infty n^{-\eta}),
                         \qquad 0<\eta<1/3.
 \tag{ERR6}
\]
Indeed first fix n and u in \(D_n\), take the endpoint limit,
and then average u. All coefficients are nonnegative and sum
to one. Only the two remote labels u and y are used in ERR3.
There is no interchange of an infinite endpoint sum with a limit.

For later Taylor terms one also has, for every fixed \(k\ge2\),
\[
 |\ell(HB_n^k)|
       \le C_{k,W}\|H\|_\infty(w_n+c_n)
       \le C_{k,W}\|H\|_\infty n^{-1},
 \tag{ERR7}
\]
provided H has the parity making \(HB_n^k\) odd.
Here is the complete bound. Expand H in its finite Walsh basis,
\(H=\sum_{J\subset W}\widehat H(J)\sigma_J\), keeping only
the appropriate parity. The coefficients are bounded by
\(\|H\|_\infty\). Expand \(B_n^k\) as a nonnegative sum
over k labeled sites. Apply Wick to
\(\mu(\sigma_J\sigma_{u_1}\cdots\sigma_{u_k}\sigma_y)\).
In each pairing the y-label is paired to an anchor or to one
diffuse label. After division by \(G(0,y)\) and the endpoint
limit that factor tends to one. Since \(k\ge2\), at least
one diffuse label remains. It is paired either with another
diffuse label, producing \(w_n\) after summation, or with
an anchor, producing at most \(c_n\). All other summed
covariance factors are at most one. There are only finitely
many pairings, depending on k and W. This proves ERR7,
including repeated labels and arbitrary signs of H.

These estimates do not treat
\(\mu(\sigma_u\sigma_y\,\cdot)/G(u,y)\) as a positive
probability on the full spin space. ERR6 uses PR26's signed
local comparison; ERR7 uses positive monomial correlations
before bounding the signed Walsh coefficients.

## 4. Complete derivation of the response limit

Fix \(a\in(0,1)\), put \(b=1-a\), and define
\[
 p_n=ar+bq_n,\quad M_n=aA+bB_n,\quad v_n=\mu M_n^2.
 \tag{ERR8}
\]
Nonnegative correlations and ERR5 give
\[
 v_n=a^2v_r+2ab\mu(AB_n)+b^2w_n
           =a^2v_r+O(n^{-1}),\qquad v_n\ge a^2v_r>0.
 \tag{ERR9}
\]
Thus \(M_n/\sqrt{v_n}\to A/\sqrt{v_r}\) in ordinary
mean square. The response limit will have an additional part.

Let \(\psi\) be an odd polynomial and set
\(F_n(t)=\sqrt{v_n}\psi(t/\sqrt{v_n})\). Its finite Taylor
identity around \(aA\) is
\[
 F_n(M_n)=F_n(aA)+bF_n'(aA)B_n
       +\sum_{k=2}^{\deg\psi}\frac{b^k}{k!}
                                      F_n^{(k)}(aA)B_n^k.
 \tag{ERR10}
\]
The functions of A in this formula live on the fixed window W.
Their sup norms stay bounded because \(v_n\ge a^2v_r\)
and \(|A|\le1\). Their parity is exactly the one required
in ERR6 and ERR7.

For the first term, ERR9 and the finite dimension of functions
on W give
\[
 \ell(F_n(aA))
       =a\,\ell(\sqrt{v_r}\psi(A/\sqrt{v_r}))+O(n^{-1})
       =a\int\psi'\,d\nu_r+O(n^{-1}).
 \tag{ERR11}
\]
Continuity of \(\ell\) on this one fixed finite-dimensional
space follows, for example, by the same finite Walsh/Wick
bound as in ERR7 with no diffuse labels. No growing-window
sup-norm continuity is assumed.

The linear term is, by ERR6 and ERR9,
\[
 b\ell(F_n'(aA)B_n)
      =b\mu\!\left[\psi'(A/\sqrt{v_r})\right]
                  +O_{\psi,r,a,\eta}(n^{-\eta}).
 \tag{ERR12}
\]
ERR7 makes the sum of all higher terms \(O_{\psi,r,a}(n^{-1})\).
SBR7 now proves, for every fixed j and \(0<\eta<1/3\),
\[
 \boxed{\quad
 \int s^{2j}\nu_{p_n}(ds)
   =a\int s^{2j}\nu_r(ds)
       +b\,\mu\!\left[(A/\sqrt{v_r})^{2j}\right]
       +O_{j,r,a,\eta}(n^{-\eta}).
 \quad}
 \tag{ERR13}
\]
For j=0 the equality of masses is exact. The constants are
fixed-degree constants; no uniform bound in j is asserted.

All \(M_n\) lie in \([-1,1]\), so their response densities
vanish outside
\([-1/\sqrt{v_n},1/\sqrt{v_n}]\). Consequently all
\(\nu_{p_n}\) lie in the common compact interval
\([-1/(a\sqrt{v_r}),1/(a\sqrt{v_r})]\). They are symmetric.
The even moment convergence ERR13 identifies every subsequential
weak limit by polynomial approximation on that interval. This
proves ERR1 along the full n-limit. There is no assumption that
the sequence of endpoint measures already converges.

More generally ERR1 holds for any receding finite positive
probability kernels \(q_n\) for which
\(\mu B_n^2\to0\), the anchor-to-diffuse covariances tend to
zero, and the minimum distance from W tends to infinity.
The proof uses these three costs in ERR6--ERR7. The explicit
cube choice gives the displayed fixed-moment power rates.

## 5. An explicit two-anchor response law

Take \(r=(\delta_0+\delta_d)/2\), where \(d\ne0\) is fixed.
Write
\[
 c=G(0,d)\in(0,1),\qquad
 v_r=(1+c)/2,\qquad K_* =\sqrt{2/(1+c)}\in(1,\sqrt2).
 \tag{ERR14}
\]
The strict bounds on c follow from positive coupling and finite
energy. The anchor A takes values \(-1,0,1\), with probabilities
\((1+c)/4,(1-c)/2,(1+c)/4\). For every odd \(\psi\),
\(\sqrt{v_r}\psi(A/\sqrt{v_r})
 =\sqrt{v_r}\psi(K_*)A\). Since \(\ell(A)=1\), SBR7 gives
\[
                         \nu_r=\operatorname{Unif}[-K_*,K_*].
 \tag{ERR15}
\]
Thus ERR1 is completely explicit:
\[
 \boxed{\quad
 \nu_{p_n}\Longrightarrow
 a\operatorname{Unif}[-K_*,K_*]
 +b\left\{\frac{1+c}{4}(\delta_{-K_*}+\delta_{K_*})
                    +\frac{1-c}{2}\delta_0\right\}.
 \quad}
 \tag{ERR16}
\]
In particular the two clipping-boundary atoms have combined
mass \(b(1+c)/2>0\). There is also a zero atom; SBR's finite
densities and Gaussian response moment bounds do not exclude it.

For a smooth erf derivative \(\psi'(s)=e^{-t s^2}\),
\(t\ge0\), the endpoint coefficients converge to
\[
 \frac{a}{2K_*}\int_{-K_*}^{K_*}e^{-t s^2}\,ds
      +b\left[\frac{1-c}{2}+
                         \frac{1+c}{2}e^{-t K_*^2}\right].
 \tag{ERR17}
\]
For clipping at threshold \(\kappa>0\), weak convergence gives
\[
 \lim_n\ell\!\left(\sqrt{v_n}
             C_\kappa(M_n/\sqrt{v_n})\right)
  =\begin{cases}
      a\kappa/K_*+b(1-c)/2,&0<\kappa<K_*,\\
      1,&\kappa>K_*.
    \end{cases}
 \tag{ERR18}
\]
The value at exactly \(\kappa=K_*\) is deliberately not
assigned by this argument: the limiting measure charges its
boundary. The actual finite-n coefficient stays well defined.
ERR18 shows the discontinuity which any uniform threshold
smoothing argument must account for.

## 6. Every prescribed positive clipping boundary above one can occur

Fix any \(K>1\). We can choose a fixed finite positive kernel r
such that
\[
                 v_r=K^{-2},\qquad
                 \mu(A=1)=\mu(A=-1)=:\pi_r>0.
 \tag{ERR19}
\]
Choose an integer \(N>K^2\) and N sites whose pairwise
distances are at least D. For their uniform kernel \(r^{(1)}\),
the infrared bound gives
\(\mu M_{r^{(1)}}^2\le N^{-1}+C/D\). Take D large enough
that this is below \(K^{-2}\). Interpolate kernels by
\(r^{(t)}=(1-t)\delta_{x_1}+t r^{(1)}\). Their variance is
a continuous quadratic function of t, equal to one at zero
and below \(K^{-2}\) at one. An intermediate value supplies
a \(t\in(0,1)\) with the desired variance. Every weight of
this r is positive. Hence A equals one exactly when all anchor
spins are plus, and equals minus one exactly when all are minus.
Both finite patterns have positive probability by the bounded
nearest-neighbor conditional fields; spin reversal gives equal
probabilities. This proves ERR19 without an exponent assumption.

The measure \(\nu_r\) has a density, while the ordinary
standardized anchor law has atoms of mass \(\pi_r\) at
\(\pm K\). ERR1 therefore implies
\[
 \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
  \nu_{p_n}\{s:||s|-K|\le2\epsilon\}
                         =2b\pi_r>0.
 \tag{ERR20}
\]
For sufficiently small positive epsilon, except finitely many
possible boundary values from the finite anchor spectrum,
the displayed set is a continuity set of the explicit limiting
measure. Its mass tends to the two atom masses as epsilon
decreases. This justifies both the lower bound and the equality.

The obstruction lies inside SOC's full real-scale radius regime.
For example let \(n(R)=\lfloor\sqrt{T_R}\rfloor\), after a
fixed initial cutoff, and take \(p_R=p_{n(R)}\). Its support
has radius \(L_R\le4n(R)+R_0=o(T_R)\), with \(n(R)\to\infty\).
The prior remains \(g=\infty\) for all R. Then
\[
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
  \nu_{p_R}\{s:||s|-K|\le2\epsilon\}=2b\pi_r>0.
 \quad}
 \tag{ERR21}
\]
Thus SOC19 fails for an admitted changing positive kernel path
at every prescribed K greater than one, after choosing that
path for K. The construction does not assert one path with
atoms at every K.

## 7. Which density and threshold bounds are ruled out

An atom of positive limiting mass rules out uniform absolute
continuity of this family of response measures. It also rules
out any common \(L^p\) bound, \(p>1\), for their Lebesgue
densities: Hölder would otherwise give
\[
              \nu_{p_n}(J)\le C|J|^{1-1/p}
 \tag{ERR22}
\]
for every interval J, and weak limits would be nonatomic.
The same conclusion rules out a common bounded density.
One can choose shrinking intervals around K whose masses
stay bounded below, so this failure is concentration of
the actual finite response densities, not only a formal
failure to identify their limit.

There is also an explicit obstruction to deriving fixed-threshold
control from the existence of good nearby thresholds alone.
Let \(\nu_\infty=a\nu_r+b\operatorname{Law}(A/\sqrt{v_r})\)
and use the r from ERR19. A diagonal choice of continuity
points on the two sides of K gives
\[
 \begin{split}
 K_n^-&\longrightarrow K,\qquad K_n^+\longrightarrow K,\\
 \nu_{p_n}((-K_n^+,K_n^+))
       -\nu_{p_n}((-K_n^-,K_n^-))
                         &\longrightarrow2b\pi_r>0.
 \end{split}
 \tag{ERR23}
\]
To construct the choices, first fix thresholds at distance
\(\delta_j\downarrow0\) on either side, use weak convergence
at each pair, and then keep those thresholds until the next
chosen n-cutoff. This gives full sequences, with no assumption
on convergence of the exact-K coefficient.

The physical clipped functions themselves differ in sup norm
by at most \(\sqrt{v_n}|K_n^+-K_n^-|\to0\), while their
endpoint coefficients differ by a positive amount. This is a
concrete sequence strengthening SBR12's warning about
growing-window sup-norm control. It does not contradict any
fixed-window continuity theorem.

## 8. Ordinary zero bias is a different, uniformly regular measure

The response measure in ERR1 must not be replaced by the
ordinary zero-bias law of the block magnetization. This can
be seen without invoking a zero-bias theorem. For a symmetric
mean-zero variance-one random variable Y, define
\[
                 q_Y(s)=E[Y\mathbf1_{\{Y>s\}}].
 \tag{ERR24}
\]
This is a nonnegative probability density, symmetric almost
everywhere (values at atoms of Y are immaterial): integrate
on the positive half-line and use symmetry to obtain
\(\int q_Y=EY^2=1\). Integration of an absolutely continuous
function gives
\(E[Yf(Y)]=\int f'(s)q_Y(s)\,ds\) whenever the two sides
are integrable. For \(s\ge0\),
\[
          0\le q_Y(s)\le E[Y\mathbf1_{\{Y>0\}}]
                          =\tfrac12E|Y|\le\tfrac12.
 \tag{ERR25}
\]
Symmetry gives the same bound for all real s. Thus these
ordinary zero-bias densities are uniformly bounded even
when the ordinary magnetization is discrete.

For \(Y=M_p/\sqrt{v_p}\), write \(C_u=\mu(M_p\sigma_u)\)
and let \(\rho_u\) be SBR3's finite-spin response density.
The exact relation is
\[
 q_Y(s)=\sum_u\frac{p(u)C_u}{v_p}\rho_u(s),\qquad
              \sum_u\frac{p(u)C_u}{v_p}=1.
 \tag{ERR26}
\]
Indeed substitute
\(\rho_u(s)=\sqrt{v_p}\mu(\mathbf1_{\{M_p>\sqrt{v_p}s\}}
\sigma_u)/C_u\) and sum. ERR26 is a weighted average of
responses to spins inside the block. The endpoint measure
\(\nu_p\) takes a remote-spin limit instead. It need not be
bounded by the inside-block average, or by any constant
multiple of its density: ERR1 and ERR20 would contradict
such a common comparison.

For the constructed path the ordinary standardized block law
converges to \(A/\sqrt{v_r}\), and its zero-bias measures
converge to that variable's zero-bias law. This follows by
the displayed integration identity and bounded support.
They retain the common ERR25 density bound. Their behavior
is therefore entirely compatible with the endpoint atoms.

## 9. Consequences and remaining work

The note establishes a full, explicit response-measure limit
for an actual growing family of original-Ising block kernels,
including a fixed-degree rate. It shows that fixed-threshold
regularity is not merely missing from the present estimates:
it is false uniformly over the positive-kernel class used in
SOC. Arbitrarily large prescribed threshold locations can
be reached by a finite anchor followed by a receding diffuse
component. A purported all-kernel bounded-density argument,
or an ordinary-zero-bias substitution, would fail on this
construction.

The conclusions of SOC for smooth odd Lipschitz observations,
averaged thresholds and selected thresholds remain intact.
The conditional fixed-threshold theorem remains correct as
stated; ERR21 exhibits paths which do not meet its hypothesis.
The exact-K clipped field may still project after a more
specific boundary-layer analysis. No nonprojection theorem
for that field has been proved here.

The natural regularity question should therefore specify the
geometry of the kernel, for example genuinely diffuse cube
averages with no fixed anchor. Neither a no-atom theorem for
that class nor a necessary and sufficient diffuseness
criterion is supplied. Polynomial-radius projection still
requires SBR29's relative fixed-degree packet comparison;
ERR13 is an endpoint coefficient calculation with the remote
endpoint limit taken first, not that two-block spatial theorem.
The original spatial scale-Cauchy and conformal-limit targets
remain open.

[SBR]: standardized-block-response.md
[SOC]: standardized-observable-completion.md
[PR]: pinned-current-physical-response.md
[LD]: local-defect-field-decoupling.md
[DCP]: https://arxiv.org/html/2404.05700v2
