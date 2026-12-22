# Surface carriers and the retained exterior-source response

**Seventeenth-batch continuation.** [EBR](even-boundary-response.md) proves an actual Ising free-exterior improvement for fixed local even scores: their conditional \(L^1\) fluctuation is \(O(m_I^+(L)^2)\), with \(L^p\) cost \(O(m_I^+(L)^{1+1/p})\). The local spin record modulo a common flip has averaged TV \(O(m^2)\) and chi-square information \(O(m^3)\); one-score entire responses have a nearly quadratic boundary cost. The extensive sum and complete soft-action extension remain unpaid.

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
The complete [ENTRY.md](../ENTRY.md) was reread.
Status: author derivations from the actual-action inputs of
[BRB](block-response-reduction.md), the source normalization of
[MRL](merger-response-localization.md), and the newly read
[GOP1--GOP7][GOP]. This is an exploration, not independent review.

The conditional drift used to pay block resampling lives outside
the integrated block. At the nearest-neighbor Ising endpoint its
support is a shell, and the current insertion cost can be paid
using a connected shell and one path to the anchor. For the
complete sign action the same argument uses an exterior collar.
The relevant count is the carrier's cardinality, not the volume
of the box containing it.

This yields a larger admissible block: order
\(\sqrt{\log\log\log R}\) at Ising for finite-range densities,
and order
\(\sqrt{\log\log\log R/\log\log\log\log R}\) for the complete
small-softness action, with an arbitrarily prescribed polynomial
error in \(\log\log\log R\) in the latter statement. The complete
action also has a surface bound on its conditional exterior
influences. These estimates improve the already paid part of the
response. The remaining score is paired below with an exact even
conditional-source channel; its extensive covariance remains
unpaid.

## 1. Actual models and conditional exterior influences

Use the actual finite free-graph sign laws \(\nu_{\tau,G}\) on the
same critical curve \(\beta=b(\tau)\), \(0\le\tau\le T_*\), as BRB.
The complete even interaction and density satisfy BRB1--BRB2,
with common \(J,A,\kappa>0\). In particular, with the
half-oscillation convention
\[
 \delta_z F=\frac12\sup_s|F(s)-F(s^z)|,\qquad
 \mathcal A(F)=\sum_z\delta_zF,
\]
we have
\[
 \sup_{\tau,G,u}\sum_{S\ni u}|S|^2
       e^{\kappa\operatorname{diam}_\infty S}\|\Phi_{\tau,G,S}\|_\infty
       \le J,\qquad
 \|a_x\|_\infty+\mathcal A(a_x)\le A.
 \tag{ERC1}
\]
The even approximants \(a_x^{[r]}\), supported in \(B_r(x)\cap G\),
have error at most \(Ae^{-\kappa r}\) in both norms. The
coefficients include the actual free-graph boundary corrections.
No pair truncation of the action is made.

Let \(B=B_L(x)\cap G\), \(L\ge1\), and denote by \(H_B\) the
conditional log weight consisting of all interaction terms
meeting \(B\). Only terms crossing from \(B\) to \(G\setminus B\)
affect its exterior sign oscillations. Define
\[
 \begin{split}
 \mathcal J_B&=
   \sum_{\substack{S\cap B\ne\varnothing\\S\cap(G\setminus B)\ne\varnothing}}
                 |S\cap(G\setminus B)|\,\|\Phi_S\|_\infty,\\
 \mathcal J_{B,m}^{\rm tail}&=
   \sum_{\substack{S\cap B\ne\varnothing\\S\not\subset B_{L+m}(x)}}
                    |S|\,\|\Phi_S\|_\infty,\qquad m\ge1 .
 \end{split}
\]
An interaction in the first sum, containing \(u\in B\), has
diameter at least
\(d_\infty(u,\mathbb Z^3\setminus B_L(x))\). In the second sum
this lower bound increases by \(m\), up to an immaterial lattice
unit. Sum first over \(u\in B\), allowing overcounting, and use
ERC1. The layers of a cube give
\[
 \boxed{\quad
 \mathcal J_B\le C J(1+L)^2,\qquad
 \mathcal J_{B,m}^{\rm tail}\le
                 C J(1+L)^2e^{-\kappa m}.
 \quad}
 \tag{ERC2}
\]
Indeed \(\sum_{u\in B_L}e^{-\kappa d_\infty(u,B_L^c)}
\le C_\kappa(1+L)^2\). The same argument bounds the supremum
norm of the removed conditional action and its summed exterior
oscillations. Missing edges at a free graph boundary only reduce
these sums: an exterior site of \(B_L(x)\cap G\), lying in \(G\),
still lies outside the full cube.

This surface estimate uses the exponential interaction norm,
not conditional decay of correlations. It remains valid for
signed many-spin interactions in the actual sign action.

## 2. A collar approximation of each conditional drift

As in BRB6, put
\[
 c_{x,y}=\operatorname{Cov}_{B_L(x)\cap G}(s_y,a_x),
 \qquad
 v_{L,y}=\sum_{x:\,y\in B_L(x)}c_{x,y}.
 \tag{ERC3}
\]
Each summand is odd and exterior measurable. Interpolating an
exterior spin change in its finite conditional integral gives
BRB13; using ERC2 in place of its volume bound yields
\[
 \begin{split}
 \|c_{x,y}\|_\infty&\le 2A,\qquad
 \mathcal A(c_{x,y})\le C A(1+L)^2,\\
 \|v_{L,y}\|_\infty&\le C A(1+L)^3,\qquad
 \mathcal A(v_{L,y})\le C A(1+L)^5.
 \end{split}
 \tag{ERC4}
\]
A third centered moment bounds the change caused by the
conditional Hamiltonian, and the explicit density change costs
its own oscillation. The oscillation at every site of the
integrated block is exactly zero. Constants may depend on the
fixed interaction ball \(J,\kappa\), not on \(L,\tau,G\).

For each \(x\), retain only the interactions meeting \(B_L(x)\)
that are contained in \(B_{L+m}(x)\), and replace the density by
\(a_x^{[L+m]}\). Let \(\widetilde c_{x,y}^{\,L,m}\) be the
resulting finite conditional covariance. The modified conditional
integral defines an approximating observable; the ambient law
in every subsequent expectation remains the actual law
\(\nu_{\tau,G}\). Both truncations preserve global parity.
After its interior spins are integrated,
\[
 \widetilde c_{x,y}^{\,L,m}
   \text{ depends only on }
 S_{L,m}(x)=B_{L+m}(x)\setminus B_L(x).
 \tag{ERC5}
\]
Intersect this collar with \(G\) on finite graphs.

Here the tail is controlled in the norm needed by the odd
field estimate. Interpolate once between the two conditional
Hamiltonians to bound the supremum difference. For its exterior
oscillation, interpolate also the exterior spin change. The
mixed derivative is a fourth cumulant of bounded variables.
ERC2 bounds both the total exterior variation of the full
conditional action and the variation of its tail; the density
tail has both norms bounded by \(Ae^{-\kappa(L+m)}\).
Consequently, for a fixed \(\kappa'\in(0,\kappa)\),
\[
 \begin{split}
 \|c_{x,y}-\widetilde c_{x,y}^{\,L,m}\|_\infty
  +\mathcal A(c_{x,y}-\widetilde c_{x,y}^{\,L,m})
       &\le C A(1+L)^4e^{-\kappa'm},\\
 \|v_{L,y}-\widetilde v_{L,m,y}\|_\infty
  +\mathcal A(v_{L,y}-\widetilde v_{L,m,y})
       &\le C A(1+L)^7e^{-\kappa'm}.
 \end{split}
 \tag{ERC6}
\]
Here \(\widetilde v_{L,m,y}=\sum_{x:y\in B_L(x)}
\widetilde c_{x,y}^{\,L,m}\). For clarity, the largest mixed
term in the first bound is at most
\(CA\,\mathcal J_B\,\mathcal J_{B,m}^{\rm tail}\);
the terms with one density variation are bounded by
\(CA(1+\mathcal J_B+\mathcal J_{B,m}^{\rm tail})e^{-\kappa'm}\)
or by \(CA\mathcal J_{B,m}^{\rm tail}\).
There are at most \(C(1+L)^3\) centers in the second bound.
The approximated drift itself retains the ERC4 influence bound
uniformly in \(m\), since its retained crossing interaction
norm is at most the original absolute norm.

At \(\tau=0\), if \(a_x\) has fixed support in \(B_{r_0}(x)\)
and \(L\ge r_0\), the nearest-neighbor conditional kernel gives
\[
 \widetilde c_{x,y}^{\,L,1}=c_{x,y}.
 \tag{ERC7}
\]
Thus the tail term in ERC6 is exactly zero in this endpoint
case. It must not be retained as an artificial error or removed
at positive softness.

## 3. Current insertions on sparse connected carriers

The new input is the strict-exponent complete-current estimate
GOP4, read together with its insertion proof GOP5--GOP7.
Let \(K,K'\) be finite connected vertex sets containing their
respective anchors, and suppose they lie in radius-\(H\) boxes
about those anchors. If odd bounded sign functions \(O,P\)
depend on subsets of \(K,K'\), respectively, set
\(q=|K|+|K'|+1\). The same insertion argument gives, for every
fixed \(0<a<1/2\),
\[
 \begin{split}
 \left|\frac{E[O_0\phi_y]}{G_\phi(y)}-\ell_\tau(O)\right|
   &\le \|O\|_\infty e^{C_a(|K|+1)}
                       (\log\log N)^{-a},\\
 \left|\frac{E[O_0P_y]}{G_\phi(y)}
                   -\ell_\tau(O)\ell_\tau(P)\right|
   &\le \|O\|_\infty\|P\|_\infty e^{C_aq}
                       (\log\log N)^{-a},
 \qquad |y|_\infty\ge N ,
 \end{split}
 \tag{ERC8}
\]
provided \(H+2\le c(\log N)^{1/4}\). Physical spin units are
the ones of MRL; at Ising \(\phi=s\). Only the actual small-softness
subfamily of GOP's larger normalized family is used here.

To check the support dependence, extend \(O\) as a function
on the spins of \(K\). Its Walsh expansion has at most
\(2^{|K|}\) terms. For an odd Walsh set, its symmetric
difference with the anchor is even. Its \(0/1\) T-join in a
spanning tree of \(K\) uses at most \(|K|-1\) edges and has
vertex degree at most six. Include the complete incident stars
of the vertices of \(K\) in the tested current window. There
are at most \(6|K|\) such edges. GOP2 and the deleted radial
kernel argument of GOP6 bound each fixed insertion moment by
\(\|O\|_\infty e^{C_p|K|}\). GOP4's inversion cost is
exponential in the number of tested edges; its stated
source-free replacement bound has no additional diameter cost.
Choose its strict exponent above \(a\), then a fixed sufficiently
large Hölder order. This proves ERC8. The full box is used
only to fit the endpoint window inside the splitting hole.

This is a carrier-size version of the already read insertion
argument, not a stronger current-splitting theorem. In particular
there is still a spatial-hole condition, and arbitrarily thin
sets of unbounded diameter are not admitted for free.

The cubic collar \(S_{L,m}(x)\), \(m\ge1\), is connected.
Join the anchor \(y\in B_L(x)\) to it by one nearest-neighbor
path of length at most \(C(L+1)\). This gives a carrier
\(K_{x,y}^{L,m}\) containing the support in ERC5 and the anchor,
with
\[
 \begin{split}
 |K_{x,y}^{L,m}|&\le
    C\{(L+1)^2m+m^3+L+1\}=:Cq_{L,m},\\
 K_{x,y}^{L,m}&\subset B_{2L+m+2}(y).
 \end{split}
 \tag{ERC9}
\]
For \(m=1\) this is a surface-sized carrier. For finite graph
approximants the infinite-volume carrier count suffices after
the graph limit; no geometric assumption on an arbitrary
finite free graph is needed.

The supports of different summands in ERC3 need not share one
small carrier. Expand the sums over centers before using ERC8:
there are at most \(n_L\) or \(n_L^2\) terms, and each pair has
two carriers with the ERC9 bound. Replacing their union by
the entire containing box would lose the improvement.

## 4. Improved paid block response

Let \(c_\tau(O)=\ell_\tau(O)/\ell_\tau(s_0)\), as in MRL10.
The denominator and its inverse have common bounds.
MRL11 gives \(|c_\tau(O)|\le\mathcal A(O)\), including the
continuous extension to the quasilocal observables in ERC6.
Thus
\[
 |c_{\tau,L}(a)|\le C A(1+L)^5,\qquad
 |c_\tau(v_L)-c_\tau(\widetilde v_{L,m})|
                   \le CA(1+L)^7e^{-\kappa'm}.
 \tag{ERC10}
\]
The coefficient is linear. It is not differentiated with respect
to softness or block radius.

Use the actual reference sign variance \(W_R=ES_0^2\), the
source fields \(Y_j=S_j/\sqrt{W_R}\), and the drift fields
\(V_j=W_R^{-1/2}\sum_yw_{j,y}v_{L,y}\) of BRB5--BRB6.
Put \(D=R^{1/6}\). For separations at most \(D\), ERC4 and
ERC10 bound the centered drift covariance by
\(CA^2(1+L)^{10}\). Its source sum divided by \(W_R\) costs
\(C D^3/R\). At greater separations, expand into individual
conditional-covariance summands and apply ERC8 to each of
the four terms in the scalar-projected covariance.
The rank-one coefficients cancel. The positive absolute-source
physical variance divided by \(W_R\) is bounded as in MRL14.

Taking square roots and using OP5 for the ERC6 influence tail
therefore proves
\[
 \boxed{\begin{split}
 \|V_j-c_{\tau,L}(a)Y_j\|_2
 \le C A S_4(f_j)\big[
 &(1+L)^7e^{-\kappa'm}\\
 &+(1+L)^5\{
       R^{-1/4}+e^{C_aq_{L,m}}(\log\log R)^{-a/2}\}\big].
 \end{split}}
 \tag{ERC11}
\]
The spatial requirement is
\(2L+m+4\le c(\log D)^{1/4}\); both choices below satisfy it
for all sufficiently large real \(R\).
For the exact Ising case ERC7, delete the tail term in ERC11.
The tail is paid by summed influences and the Gaussian source
envelope. An absolute sitewise sum of supremum errors, which
would cost an extra source-volume factor, is not used.

Define
\[
 \begin{split}
 \mathcal E_{L,m}(R)=&
 (1+L)^7e^{-\kappa'm}\\
 &+(1+L)^5\{
      R^{-1/4}+e^{C_aq_{L,m}}(\log\log R)^{-a/2}\}
        +(1+L)^6/R .
 \end{split}
 \tag{ERC12}
\]
Again omit the first term when ERC7 is exact.
The last term is the actual source and variance contact
BRB9--BRB12; its block-volume convolution cost has not been
replaced by a surface cost.

For
\[
 Q_{L,G}=\sum_x(a_{x,G}-E_{B_L(x)\cap G}a_{x,G}),\qquad
 \mathscr C_G(Q;z)=\operatorname{Cov}(e^Z,Q)
 -\frac{\operatorname{Cov}(S_0^2,Q)}{2W}E[Ze^Z],
\]
the exact identities BRB8 and BRB11, followed by ERC11, give
\[
 \begin{split}
 \left|\lim_{G\uparrow\mathbb Z^3}
                     \mathscr C_G(Q_{L,G};z)\right|
       &\le C_{z,f}A\,\mathcal E_{L,m}(R),\\
 \left|\lim_{G\uparrow\mathbb Z^3}\int_0^{T_*}
                     \mathscr C_G(Q_{L,G};z)\,d\tau\right|
       &\le C_{z,f}T_*A\,\mathcal E_{L,m}(R).
 \end{split}
 \tag{ERC13}
\]
The parameter integral is taken on the finite graph first.
The source-local passage to the graph limit is exactly the one
established in BRB18--BRB19. The reference variance is its
actual finite-graph value until that passage; no uniform lower
bound for every small free graph is inserted. Densities may
depend measurably on \(\tau\) within the common ball ERC1.
All fixed derivatives in the entire source variables have the
same conclusion, by taking a slightly larger complex polydisc.

### 4.1 Exact Ising endpoint

Write
\[
 \Theta_R=\log\log\log(e^{e^e}+R).
\]
For a fixed finite-range density, take \(m=1\) and
\[
 L_R=\max\{r_0,1,\lfloor c\sqrt{\Theta_R}\rfloor\}.
 \tag{ERC14}
\]
The tail is zero and \(q_{L_R,1}=O(c^2\Theta_R+\sqrt{\Theta_R}+1)\).
Choose \(c>0\) small after the fixed strict exponent \(a\).
Then for some \(b>0\),
\[
 \mathcal E_{L_R,1}(R)\le C e^{-b\Theta_R}.
 \tag{ERC15}
\]
The polynomial factors in \(L_R\) are absorbed by a further
decrease of \(b\). This increases BRB27--BRB28's paid
finite-range block radius from order \(\Theta_R^{1/3}\) to
order \(\Theta_R^{1/2}\), while retaining an exponential
error in \(\Theta_R\). It applies, in particular, to each
specified finite-range Ising endpoint score density; it does
not assume existence of a derivative \(b'(0)\).

### 4.2 Complete small-softness action

Fix an arbitrary target exponent \(N>0\). Put
\[
 \begin{split}
 m_R&=\left\lceil b_N\log(2+\Theta_R)\right\rceil,\\
 L_R&=\max\left\{1,\left\lfloor
      c_N\sqrt{\frac{\Theta_R}{\log(2+\Theta_R)}}\right\rfloor\right\}.
 \end{split}
 \tag{ERC16}
\]
Choose \(b_N>(N+9/2)/\kappa'\), and then choose \(c_N>0\)
sufficiently small. Indeed the tail term is bounded by
\(C(1+\Theta_R)^{7/2-\kappa'b_N}\). Also
\[
 q_{L_R,m_R}\le Cc_N^2b_N\Theta_R+o(\Theta_R),
\]
because \(m_R^3=o(\Theta_R)\). Thus the coefficient in the
current exponential can be made smaller than \(a/4\);
all polynomial factors are harmless. Consequently
\[
 \boxed{\qquad
       \mathcal E_{L_R,m_R}(R)
             \le C_N(1+\Theta_R)^{-N}.
 \qquad}
 \tag{ERC17}
\]
Constants depend on the prescribed \(N\); this is not one fixed
schedule asserted to attain every \(N\) simultaneously.
For each fixed choice, \(L_R/\Theta_R^{1/3}\to\infty\).
The locality tail forces the logarithmic divisor, and the
displayed rate is slower than BRB20's rate for its smaller
block. The improvement is in how far the conditional
projection can reach while its error still vanishes.

For the complete actual score \(\mathcal A_{\tau,G}\) and its
exterior representative
\(\mathcal B_{\tau,L,G}=\sum_xE_{\tau,B_L(x)\cap G}a_{\tau,x,G}\)
from BRB21--BRB22, this gives the ordered identity
\[
 \begin{split}
 \lim_{G\uparrow\mathbb Z^3}\int_0^{T_*}
            \mathscr C_G(\mathcal A_{\tau,G};z)\,d\tau
  ={}&\lim_{G\uparrow\mathbb Z^3}\int_0^{T_*}
            \mathscr C_G(\mathcal B_{\tau,L_R,G};z)\,d\tau\\
    &+O_{N,z,f}\big(T_*A(1+\Theta_R)^{-N}\big).
 \end{split}
 \tag{ERC18}
\]
The exterior-score integral exists by subtraction from the
already established actual-score integral, as in BRB23.
There is no assertion of a pointwise infinite-volume score,
and no derivative of a conditional expectation is introduced.

## 5. The exact even source channel left on the exterior

The following finite-graph formula identifies what ERC18 still
has to control. For a block \(B_x=B_L(x)\cap G\), define
\[
 \begin{split}
 b_{x,L}&=E_{B_x}a_x,\qquad
 \alpha_z=\frac{E[Ze^Z]}{2W}
             =\frac{E[Z\sinh Z]}{2W},\\
 C_{x,z}&=E_{B_x}[\cosh Z]-\alpha_z E_{B_x}[S_0^2].
 \end{split}
 \tag{ERC19}
\]
The equalities use only global spin-flip symmetry; \(z\) may
be complex. Both \(b_{x,L}\) and \(C_{x,z}\) are even functions
of the exterior configuration. Since the first is exterior
measurable, conditional expectation gives the exact identity
\[
 \boxed{\qquad
  \mathscr C_G(\mathcal B_{L,G};z)
             =\sum_x\operatorname{Cov}(C_{x,z},b_{x,L}).
 \qquad}
 \tag{ERC20}
\]
Its right side is a sum of ordinary covariances in the actual
finite-graph law, with its actual variance subtraction.
It is neither a response-biased current comparison nor an
odd-observable projection hypothesis.

At nearest-neighbor Ising with the finite-range density of
ERC7, \(b_{x,L}\) depends only on the exterior nearest-neighbor
shell. For shell signs \(\eta\), let
\(Z_{B_x}(t_{B_x};\eta)\) denote the ordinary Ising partition
function on \(B_x\), including its frozen boundary edges and
the indicated linear source. Then
\[
 \begin{split}
 E_{B_x}e^Z&=
 e^{Z_{\bar B_x}}
 \frac{Z_{B_x}(t_{B_x};\eta)}{Z_{B_x}(0;\eta)},\\
 E_{B_x}\cosh Z&=
 \frac12\left[
 e^{Z_{\bar B_x}}
 \frac{Z_{B_x}(t_{B_x};\eta)}{Z_{B_x}(0;\eta)}
 +e^{-Z_{\bar B_x}}
 \frac{Z_{B_x}(-t_{B_x};\eta)}{Z_{B_x}(0;\eta)}
 \right].
 \end{split}
 \tag{ERC21}
\]
The conditional second moment in ERC19 is obtained by twice
differentiating the same expression with the reference source.
Also \(b_{x,L}\) is the derivative, at zero coupling, of the
conditional log partition function with the local perturbation
\(r a_x\). Thus ERC20 pairs a concrete shell score with a
specified conditional-source response, retaining the normalizer.

There is an elementary obstruction to obtaining a small factor
merely from the source inside the block. Put
\(T_x=\sum_{y\in B_x}t_ys_y\) and
\(Z_{\bar B_x}=Z-T_x\). Exactly,
\[
 E_{B_x}\cosh Z
 =\cosh Z_{\bar B_x}\,E_{B_x}\cosh T_x
  +\sinh Z_{\bar B_x}\,E_{B_x}\sinh T_x .
 \tag{ERC22}
\]
Although
\(|E_{B_x}\cosh T_x-1|\le u_x^2e^{u_x}/2\) and
\(|E_{B_x}\sinh T_x|\le u_xe^{u_x}\), where
\(u_x=\sum_{y\in B_x}|t_y|\), the term
\(\cosh Z_{\bar B_x}\) has no such small factor.
Likewise \(E_{B_x}S_0^2\) contains \(S_{0,\bar B_x}^2\).
Both surviving terms are even, so global parity does not
annihilate their covariance with \(b_{x,L}\).
Localizing the score on a shell therefore does not localize the
source channel on that shell.

For the single reference source \(Z=zY_0\), the degree-two
coefficient of the normalized response vanishes identically.
The next even coefficient is
\[
 [z^4]\,\mathscr C_G(\mathcal B_{L,G};z)
 =\frac1{24}\left\{
       \operatorname{Cov}(Y_0^4,\mathcal B_{L,G})
       -2EY_0^4\,\operatorname{Cov}(Y_0^2,\mathcal B_{L,G})
              \right\}.
 \tag{ERC23}
\]
This is one explicit remaining quantity: the response of the
variance-normalized fourth moment. The vanishing quadratic
coefficient must not be mistaken for control of this even
fourth-order channel or of the entire generating function.

## 6. A pointwise Ising boundary modulus and its limit of use

There is a useful uniform amplitude estimate for an individual
Ising shell record. Take a density supported in \(B_{r_0}(x)\)
and \(L\ge r_0+2\). Use the attractive grand coupling of the
finite plus/minus laws, any prescribed sign-boundary law, and
the restriction of the infinite critical Ising law, exactly as
in [SCB3--SCB4](source-weighted-completion-boundary.md).
For a site \(u\) in the density support, the probability that
the two intermediate configurations disagree is at most the
finite plus magnetization at \(u\). Telescoping the bounded
density over the disagreement sites proves
\[
 \begin{split}
 \sup_\eta|b_{x,L}(\eta)-E_{\mu_I}a_x|
 &\le2\sum_{u\in B_{r_0}(x)}
       \delta_u a_x\,m_{B_L(x)}^+(u)\\
 &\le C\mathcal A(a_x)\,
                    m_I^+(L-r_0-1).
 \end{split}
 \tag{ERC24}
\]
Here \(m_I^+(r)\) is the critical Ising magnetization at the
center of the radius-\(r\) cube with plus boundary. Monotonicity
in the domain gives the second inequality. Evenness is not
needed for ERC24; it is needed for ERC19--ERC23.

This estimate supplies an explicit original-Ising boundary
modulus for a single record. It does not square that modulus,
assert a power-law one-arm upper bound, or furnish a summable
spatial covariance estimate. Applying it separately to every
term of ERC20 would still introduce the number of score centers
before the graph limit. Such a bound does not survive the
required order of limits. Even after an informal restriction to
a source-sized volume, the slow block schedule in ERC14 is not
a polynomial relation between the boundary modulus and \(R\).

## 7. Proved scope and the remaining hypothesis

ERC2, ERC4 and ERC6 strengthen the locality estimates for the
complete conditional drift. ERC8--ERC9 replace the enclosing-box
volume cost by a connected-carrier cost. ERC11--ERC18 then give
a quantitatively larger block whose complete normalized
resampling response is paid. ERC19--ERC24 isolate the retained
even boundary/source channel and give a pointwise endpoint
boundary modulus.

The missing estimate is still a bound tending to zero for
\[
 \lim_{G\uparrow\mathbb Z^3}\int_0^{T_*}
   \sum_{x\in G}\operatorname{Cov}_{\tau,G}
        (C_{\tau,x,z},b_{\tau,x,L_R})\,d\tau ,
 \tag{ERC25}
\]
uniformly on the needed complex source compacts, with the actual
critical path, complete score and finite-graph-first convention.
No estimate in this note pays ERC25. At Ising, an effective
even boundary-influence bound for this source-weighted
covariance would be additional information beyond the odd
current projection and beyond ERC24. At positive softness it
must also retain the complete conditional action and its
variance contact.

The larger spatial block is a distinct operation from the
finite-time thermal quotient in the newly read
[TQ](https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/thermal-response-quotient.md).
The subsequent [TBS][TBS] note supplies an actual overlapping-block
semigroup quotient with joint budget
\((L_R+1)^4t_R=o(\Theta_R^{1/3})\). Its retained score
\(\mathcal P_{t_R,L_R,G}\mathcal A_{\tau,G}\) differs from
ERC18's sum of one-step exterior conditional expectations.
No semigroup estimate is re-proved here, and no composition
with the carrier improvement, commutation, or improved joint
budget is assumed. In particular TBS's evolving density norm
and shrinking locality exponent are not the fixed density ball
used in ERC16--ERC18. This comparison adopts no new theorem as
a premise of ERC2--ERC25. This note does not establish endpoint
shape-response decay, a polynomial boundary-arm estimate,
hard/soft universality, non-Gaussianity, or the original
conformal-limit claim.

## Source ledger

- Own-unit BRB1--BRB23 supplies the complete finite conditional
  identities, actual score, contact terms and ordered-limit
  convention. BRB24--BRB28 supplies the original shell
  observation and the previous finite-range block budget.
- Own-unit MRL10--MRL15 supplies the sign coefficient,
  influence-continuity and normalized source summation.
  The surface and carrier refinements are derived above.
- [Session 8 GOP][GOP], pinned to main
  `6a41cfee1244e2ca767db896370cc0484056e14f`,
  blob `2a0cd8a8d852e5859b06fc4aa0be5629fd021f31`,
  was read in full. GOP1--GOP7 is adopted only with its actual
  prior, fixed-source count moments and spatial-hole
  restrictions. The proof of ERC8 states the new support
  modification explicitly.
- Session 8 TQ, same main, blob
  `21eb7aa076bc42319d803cbeb8b9e6bf991c7ab5`, was read to avoid
  duplicating the existing semigroup thermal-response quotient;
  it is not a premise of ERC2--ERC25.
- Session 8 [TBS][TBS], read in full at the later immutable main
  `14498d1dd732da587d4f1fb170b9e32a9ef8da6e`, blob
  `3130f368fe5a5cb1d53f14bb015aff2a16d72961`, is recorded only
  for the distinct joint block/time scope comparison above.
  Its proof is not independently audited or adopted as a new
  premise here.
- Own-unit SCB3--SCB4 provides the already sourced Ising grand
  coupling used in ERC24. No new external correlation
  inequality is assumed here.

[GOP]: https://github.com/TheorySwampland/ising-model-cache/blob/6a41cfee1244e2ca767db896370cc0484056e14f/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/global-growing-odd-projection.md
[TBS]: https://github.com/TheorySwampland/ising-model-cache/blob/14498d1dd732da587d4f1fb170b9e32a9ef8da6e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/thermal-block-semigroup.md

