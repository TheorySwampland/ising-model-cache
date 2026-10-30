# Block resampling reduces the complete response to exterior scores

**Seventeenth-batch continuation.** [EBR](even-boundary-response.md) uses finite ferromagnetic comparison and actual free-exterior averaging to square the local even boundary mean, and derives information and normalized-source bounds for each retained score. These estimates do not supply a volume-independent bound on the full exterior-score sum or extend automatically to signed higher interactions.

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: 63f1f2ecbcafe84f1d4dcbc75f06dc486e6cc676.
The complete [ENTRY.md](../ENTRY.md) was reread.
Status: author derivations using the complete sign-action and
odd-projection inputs already scoped in MRL; not independent
review, formal certification or a priority claim.

The local-generator quotient in [MRL](merger-response-localization.md)
does not require solving a critical Poisson equation. This note
extends that advantage to **conditional resampling of a whole
block**. An even density minus its exact exterior conditional
expectation has a paid variance-normalized shape response.
The proof uses conditional covariances directly, and its cost is
controlled as the block radius increases.

Applied to the actual complete critical score, this leaves an
exact sum of exterior conditional expectations. At the Ising
endpoint, the local first-hardening density becomes a function
only of a boundary shell. The residual shell response is still
unpaid. Neither small local conditional expectations nor a
surface-size support by itself closes that extensive response.

## 1. The law, the density and the block operator

Retain MRL1--MRL2: \(\nu_{\tau,G}\) is the actual finite free-graph
sign law along \(\beta=b(\tau)\), \(0\le\tau\le T\), with its
complete even sign interaction. After decreasing the exponent,
\[
 \sup_{\tau,G,y}\sum_{S\ni y}|S|^2
       e^{\kappa\operatorname{diam}_\infty S}
                      \|\Phi_{\tau,G,S}\|_\infty\le J.
 \tag{BRB1}
\]
Its infinite critical law, source envelopes and odd-observable
projection are exactly those used by MRL. All parameters below
refer to this same law; there is no conditional pair truncation.

Let \(a_{x,G}\) be real, globally even densities, locally consistent
as the free graph increases and translation covariant in the
infinite-volume limit. Dependence on \(\tau\) may be Borel. Write
\(\mathcal A(f)=\sum_y\delta_y f\), with MRL's half-oscillation
convention. Assume even approximants \(a_{x,G}^{[m]}\)
supported on \(B_m(x)\cap G\), such that
\[
 \begin{split}
 \|a_{x,G}\|_\infty+\mathcal A(a_{x,G})&\le A,\\
 \|a_{x,G}-a_{x,G}^{[m]}\|_\infty
       +\mathcal A(a_{x,G}-a_{x,G}^{[m]})
                                      &\le A e^{-\kappa m}.
 \end{split}
 \tag{BRB2}
\]
Changing the common constant absorbs the finitely many small
values of \(m\). Bounded finite-range even densities satisfy this
condition, with a constant reflecting their fixed support.

For \(L\ge0\), let \(B_x=B_L(x)\cap G\),
\(n_L=|B_L|\), and let \(E_{B_x}\) denote conditional expectation
given all signs in \(G\setminus B_x\). Define
\[
 P_{B_x}=I-E_{B_x},\qquad
 Q_{L,G}=\sum_{x\in G}P_{B_x}a_{x,G},\qquad
 B_{L,G}=\sum_{x\in G}E_{B_x}a_{x,G}.
 \tag{BRB3}
\]
Then
\[
 \sum_xa_{x,G}=Q_{L,G}+B_{L,G},\qquad E Q_{L,G}=0.
 \tag{BRB4}
\]
Here \(P_B\) is a whole-block conditional projection. It is
different from the sum of the single-site heatbath projections
inside that block. In particular BRB3 is not asserted to be
\(H_GK_G\) for a global spin-heatbath operator and a controlled
corrector.

## 2. Exact source transfer without a Poisson inverse

Fix finite sources as in MRL13 and MRL16:
\[
 S_j=\sum_{y\in G}w_{j,y}s_y,\quad W=ES_0^2,\quad
 Y_j=S_j/\sqrt W,\quad
 Z=\sum_jz_jY_j=\sum_yt_ys_y,\quad
 t_y=W^{-1/2}\sum_jz_jw_{j,y}.
 \tag{BRB5}
\]
The \(z_j\) may be complex. For each block put
\[
 T_x=\sum_{y\in B_x}t_ys_y,\quad
 Z_{\bar B_x}=Z-T_x,\quad
 c_{x,y}=\operatorname{Cov}_{B_x}(s_y,a_{x,G}),\quad
 v_{L,y}=\sum_{x:\,y\in B_x}c_{x,y}.
 \tag{BRB6}
\]
Every \(c_{x,y}\) is an exterior-measurable function. Conditional
covariances use the exact conditional sign law, including its
entire interaction and the actual outside signs.

Conditional centering gives, for any finite observable \(F\),
\[
 \operatorname{Cov}(F,Q_{L,G})
       =\sum_x E\operatorname{Cov}_{B_x}(F,a_{x,G}).
 \tag{BRB7}
\]
Set \(V_j=W^{-1/2}\sum_yw_{j,y}v_{L,y}\) and
\(V_z=\sum_jz_jV_j\). Since
\(\operatorname{Cov}_{B_x}(T_x,a_x)=\sum_{y\in B_x}t_yc_{x,y}\),
BRB7 becomes the exact identity
\[
 \begin{split}
 \operatorname{Cov}(e^Z,Q_{L,G})
       &=E[e^ZV_z]+\mathcal E_{L,G}(z),\\
 \mathcal E_{L,G}(z)
       &=\sum_xE\!\left[e^{Z_{\bar B_x}}
          \left\{\operatorname{Cov}_{B_x}(e^{T_x},a_x)
             -(E_{B_x}e^{T_x})
                    \operatorname{Cov}_{B_x}(T_x,a_x)\right\}
                   \right].
 \end{split}
 \tag{BRB8}
\]
There is no replacement of the conditional kernel by a product
kernel in this formula.

Let \(u_x=\sum_{y\in B_x}|t_y|\). Subtracting the constant and
linear terms in \(e^{T_x}\), the expression in braces in BRB8 is
\[
 \operatorname{Cov}_{B_x}(e^{T_x}-1-T_x,a_x)
  -(E_{B_x}(e^{T_x}-1))
                     \operatorname{Cov}_{B_x}(T_x,a_x).
\]
Because \(|T_x|\le u_x\), its absolute value is at most
\(C A u_x^2 e^{u_x}\). Also
\(|e^{Z_{\bar B_x}}|\le e^{u_x}|e^Z|\). Consequently
\[
 |\mathcal E_{L,G}(z)|
 \le C A e^{2\max_xu_x}E|e^Z|\sum_xu_x^2,\qquad
 \sum_xu_x^2\le n_L^2\sum_y|t_y|^2.
 \tag{BRB9}
\]
The last inequality is the \(\ell^2\) convolution bound for the
block indicator; intersecting with \(G\) only decreases its norm.

After the graph limit, \(W_R\ge cR^4\),
\(\sum_y|w_{j,y}|^2\le C_fR^3\), and the common sign Gaussian
source envelope therefore imply
\[
 |\mathcal E_{L,R}(z)|\le C_{z,f} A n_L^2/R
 \tag{BRB10}
\]
whenever \(n_LR^{-2}\) is bounded. This condition bounds the largest
block source \(u_x\). All subsequent block choices satisfy it.
As in MRL, the finite-graph estimate retains its finite source
envelope until the graph limit; no lower bound is imposed on
the variance of every small free graph.

### The matching variance contact

Put \(T_{0,x}=\sum_{y\in B_x}w_{0,y}s_y\) and
\(\bar T_{0,x}=E_{B_x}T_{0,x}\). Applying BRB7 to \(S_0^2\)
gives another exact identity:
\[
 \boxed{\begin{split}
 \lambda_{L,G}
   &:=\frac{\operatorname{Cov}(S_0^2,Q_{L,G})}{2W}\\
   &=E[Y_0V_0]
      +\frac1{2W}\sum_xE\operatorname{Cov}_{B_x}
                ((T_{0,x}-\bar T_{0,x})^2,a_x).
 \end{split}}
 \tag{BRB11}
\]
Indeed, expand \(S_0=S_{0,\bar B_x}+T_{0,x}\) in the conditional
covariance. The linear part agrees with \(2E[S_0
\operatorname{Cov}_{B_x}(T_{0,x},a_x)]\); the difference is the
conditional centered-square covariance displayed in BRB11.
Its absolute value after summation is bounded by
\[
 \left|\lambda_{L,G}-E[Y_0V_0]\right|
       \le C A n_L^2\frac{\sum_y|w_{0,y}|^2}{W}.
 \tag{BRB12}
\]
Thus the variance contact is also \(O(A n_L^2/R)\) in the
infinite critical law. It is retained, rather than suppressed
by a formal first-order source expansion.

## 3. The conditional drift has a controlled locality norm

The drift \(v_{L,y}\) is odd under global sign reversal:
the density and conditional Hamiltonian are even, while
the insertion \(s_y\) is odd. It has zero mean. We next prove
the locality estimates needed for the MRL odd projection.

For a block \(B\), its conditional log weight consists of the
interaction terms meeting \(B\), with exterior signs frozen.
For an exterior site \(z\), set
\[
 J_B(z)=\sum_{\substack{S\cap B\ne\varnothing\\z\in S}}
                              \|\Phi_S\|_\infty.
\]
BRB1 gives
\(\sum_{z\notin B}J_B(z)\le J|B|\). If an exterior spin changes,
interpolate between the two finite conditional log weights.
The derivative of a conditional expectation is its covariance
with that bounded log-weight difference. For the covariance
of \(s_y\) and \(a_x\), the derivative in the conditional action
is the corresponding third centered moment, bounded by
\(C A\) times the supremum norm of the action difference.
The explicit change in \(a_x\) costs \(C\delta_z a_x\). Hence
\[
 |c_{x,y}|\le 2A,\qquad
 \delta_z c_{x,y}\le
       C\delta_z a_x+C A J_{B_x}(z)\quad(z\notin B_x).
 \tag{BRB13}
\]
For \(z\in B_x\), this oscillation is zero because \(c_{x,y}\)
is exterior measurable. Summing first over \(z\), then over
the at most \(n_L\) eligible centers \(x\), proves
\[
 \|v_{L,y}\|_\infty\le2A n_L,\qquad
 \mathcal A(v_{L,y})\le C A n_L(1+n_L).
 \tag{BRB14}
\]
No conditional mixing or spectral gap enters these bounds.

Here is a uniform tail estimate, including the summed influence
norm. Fix \(y\), and for each \(x\) contributing to \(v_{L,y}\)
retain in its conditional action only interactions contained in
\(B_{2L+m}(y)\). Replace \(a_x\) by its approximant supported in
that same ball. All these operations preserve global parity.
The resulting \(v_{L,y}^{[2L+m]}\) is odd and supported there.

Every removed interaction meeting \(B_x\) has diameter at least
\(m\). BRB1 bounds its summed action tail, in both supremum and
summed sign oscillations, by \(C n_Le^{-\kappa m}\).
BRB2 gives the density tail. One interpolation of the conditional
action bounds the covariance difference in supremum norm.
For its summed sign oscillations, use a second interpolation
for the exterior spin change. The mixed derivative is a fourth
cumulant, bounded by the product of the two action
supremum norms times \(C A\); the derivatives of the density
add its own tail and influence bounds. Thus, for one \(c_{x,y}\),
the sum is at most \(C A(1+n_L)^2e^{-\kappa' m}\), where a fixed
decrease of \(\kappa\) absorbs the support factors. Summing over
the eligible centers gives
\[
 \|v_{L,y}-v_{L,y}^{[2L+m]}\|_\infty+
 \mathcal A(v_{L,y}-v_{L,y}^{[2L+m]})
             \le C A(1+n_L)^3e^{-\kappa' m}.
 \tag{BRB15}
\]
This argument is an estimate of a finite conditional integral,
uniform over its exterior signs. It does not assert uniqueness
or a mixing rate for an arbitrarily conditioned infinite system.

For approximation radii below \(2L\), use the zero odd
approximant and BRB14. Therefore the whole drift satisfies
the abstract odd-observable hypotheses used in MRL8--MRL15,
with a common size
\[
 M_L=C A(1+L)^9e^{C_0L}.
 \tag{BRB16}
\]
In particular, the dependence is not an inverse critical
relaxation time or an exponential in the block volume.

## 4. A growing-block normalized-response theorem

Let \(\mathfrak r_c(R)=
\exp\{-c[\log\log\log(e^{e^e}+R)]^{1/3}\}\), with the same
kind of common constants as MRL15. The proof of that estimate
only uses an odd observable's supremum, summed-influence and
locality-tail budgets. Applying it to BRB14--BRB16 gives a
scalar \(c_{\tau,L}(a)\) such that
\[
 \|V_j-c_{\tau,L}(a)Y_j\|_2
       \le C M_L\mathfrak r_c(R)S_4(f_j),\qquad
 |c_{\tau,L}(a)|\le C A n_L(1+n_L).
 \tag{BRB17}
\]
The second bound uses MRL11 and BRB14. The scalar may depend
on the block radius and need not converge as \(L\) increases.

Use the same response functional as MRL22:
\[
 \mathscr C_G(Q;z)
   =\operatorname{Cov}(e^Z,Q)
      -\frac{\operatorname{Cov}(S_0^2,Q)}{2W}E[Ze^Z].
\]
BRB11--BRB12 and \(EY_0^2=1\) show that
\[
 |\lambda_{L,R}-c_{\tau,L}(a)|
       \le C\{M_L\mathfrak r_c(R)+A n_L^2/R\}.
\]
Inserting this and BRB8 into the response functional yields
\[
 \boxed{
 \left|\lim_{G\uparrow\mathbb Z^3}
                    \mathscr C_G(Q_{L,G};z)\right|
       \le C_{z,f}
             \{M_L\mathfrak r_c(R)+A n_L^2/R\}.}
 \tag{BRB18}
\]
The scalar drift cancels because its variance response was
computed before normalization. Cauchy--Schwarz pairs the
\(L^2\) drift residual with the ordinary Gaussian source
envelope. There is no response-biased odd-projection premise.

The thermodynamic limit in BRB18 is defined by the source-local
formulas BRB8 and BRB11. At fixed \(R,L\), only a summable
source family of bounded uniformly quasilocal records occurs.
The complete local kernels, the actual free-law convergence
and the common source envelopes pass this formula to the
limit, as in MRL24. Their uniform parameter versions and
the bounds over the whole density ball BRB2 also allow a
Borel parameter choice. Fixed source derivatives follow from
the bound on a slightly larger complex polydisc and Cauchy's
formula.

If the densities vary along the actual critical interval, the
finite-graph integral is performed first:
\[
 \left|\lim_{G\uparrow\mathbb Z^3}
       \int_0^T\mathscr C_G(Q_{L,G};z)\,d\tau\right|
 \le C_{z,f}T\{M_L\mathfrak r_c(R)+A n_L^2/R\}.
 \tag{BRB19}
\]
There is no derivative of \(E_{B_x}a_x\) in this argument:
BRB4 is a score identity at each frozen parameter.

Set \(\mathcal L_3(R)=\log\log\log(e^{e^e}+R)\). For a
sufficiently small fixed \(a_*>0\), choose
\[
 L_R=\left\lfloor a_*\mathcal L_3(R)^{1/3}\right\rfloor.
\]
BRB16 and \(n_L\le C(1+L)^3\) then imply
\[
 M_{L_R}\mathfrak r_c(R)+A n_{L_R}^2/R
          \le C A e^{-c_*\mathcal L_3(R)^{1/3}}
                   \longrightarrow0.
 \tag{BRB20}
\]
The positive constants are independent of \(\tau\).
The parameter \(L_R\) is fixed while each finite-graph integral
and its graph limit are taken. Thus this is compatible with
GF's required order and with every real source radius.

## 5. Application to the complete actual critical score

The differentiated LE/HF interaction and the Lipschitz
critical curve used by MRL give, almost everywhere in \(\tau\),
\[
 \Xi_{\tau,G,S}
    =\partial_\tau\Phi_{\tau,\beta,G,S}
       +b'(\tau)\partial_\beta\Phi_{\tau,\beta,G,S}
                \big|_{\beta=b(\tau)},\qquad
 a_{\tau,x,G}=\sum_{S\ni x}\frac{\Xi_{\tau,G,S}}{|S|}.
 \tag{BRB21}
\]
Nonempty sets are understood; constants are irrelevant.
The complete exponential interaction and derivative norms
give BRB2 after a fixed decrease of exponent, with a common
\(A\). This includes every action order. The free-graph
coefficients in BRB21 are the actual free-graph coefficients,
including their boundary corrections.

The full finite score is
\(\mathcal A_{\tau,G}=\sum_xa_{\tau,x,G}+\text{constant}\).
Define its exterior-score representative
\[
 \mathcal B_{\tau,L,G}
       =\sum_{x\in G}E_{\tau,B_L(x)\cap G}a_{\tau,x,G}.
 \tag{BRB22}
\]
Then BRB4, linearity of \(\mathscr C_G\), and BRB19 prove
\[
 \boxed{\begin{split}
 &\lim_{G\uparrow\mathbb Z^3}\int_0^T
             \mathscr C_G(\mathcal A_{\tau,G};z)\,d\tau\\
 &\quad=
   \lim_{G\uparrow\mathbb Z^3}\int_0^T
             \mathscr C_G(\mathcal B_{\tau,L_R,G};z)\,d\tau
        +O\!\left(TA e^{-c_*\mathcal L_3(R)^{1/3}}\right).
 \end{split}}
 \tag{BRB23}
\]
GF supplies existence of the first ordered integral.
The second exists by subtracting the separately convergent
block-resampling integral. A pointwise thermodynamic limit
of the extensive exterior score is not required or asserted.
All fixed entire-source derivatives have the same conclusion.

Thus the actual path and all its normalized raw-sign shape
responses have an exact exterior conditional representative,
up to a paid error. The residual retains its own variance
subtraction. There is no recalibration of the critical curve,
no assumed \(b'(0)\), and no discarded finite-softness term.
The representative need not preserve a positive bond-flow
form; GCR's positive representation remains a representation
of the original complete score.

## 6. At Ising the residual is exactly a boundary-shell function

At \(\tau=0\), take an even density \(a_x\) supported in
\(B_{r_0}(x)\), with \(L\ge r_0\). The ordinary nearest-neighbor
Ising Markov specification shows that
\[
 E_{B_L(x)}a_x
       =b_{x,L}(s_{\partial^+B_L(x)}),\qquad
 \partial^+B=\{z\notin B:\operatorname{dist}_1(z,B)=1\}.
 \tag{BRB24}
\]
This is an exact finite boundary-spin function, with
\(|\partial^+B_L|\le C(1+L)^2\) and
\(\|b_{x,L}\|_\infty\le A\). It is globally even.
On a finite free graph, intersect the indicated sets with
the graph and use its actual missing-edge specification.
No graph-boundary term is dropped.

For example, the actual first-hardening score plus any
specified thermal tangent \(h\) has the local density
\[
 a_{\beta,h,x}
   =\frac{h-3\beta/8}{2}\sum_{y\sim x}s_xs_y
      +\frac{\beta^2}{8}
             \sum_{\{y,z\}\subset N(x)}s_ys_z.
 \tag{BRB25}
\]
Summing it gives \(A_\beta+hE\), up to a constant, exactly
as in HF3 and MRL35. Therefore its whole normalized response
at \(\beta=\beta_I\) can be moved to the shell functions in
BRB24. This can also be done after MRL's energy corrector;
its four/six-star residual is another finite-range even
density. A value of the true critical right derivative is
not inferred from either representation.

These shell functions have a finite conditional-partition
description. With the exterior shell fixed to \(\eta\), let
\(Z_{B_L}^{(t,x)}(\eta)\) be the exact Ising conditional
partition function with the additional term \(t a_x\).
Then
\[
 b_{x,L}(\eta)=
          \left.\partial_t\log Z_{B_L}^{(t,x)}(\eta)
                                                    \right|_{t=0}.
 \tag{BRB26}
\]
This makes the retained score concrete, but does not give a
small bound on its macroscopic critical response.

### A faster error for this finite-range endpoint

Here every \(c_{x,y}\) depends only on
\(\partial^+B_L(x)\), so \(v_{L,y}\) is supported on
\(B_{2L+1}(y)\). There is no quasilocal tail to discard.
MRL9 and its near/far summation, using BRB14 as the drift and
coefficient budget, give for \(D=R^{1/6}\)
\[
 \|V_j-c_L(a)Y_j\|_2
 \le C A n_L(1+n_L)S_4(f_j)
       \{R^{-1/4}
           +e^{C(L+1)^3}(\log\log R)^{-1/16}\}.
 \tag{BRB27}
\]
Indeed the bounded near-pair sum is \(O(D^3/R)\) before
the square root, while the far insertion estimate has
\((\log\log D)^{-1/8}\) before that root. The current-window
restriction \(2L+2\le c(\log D)^{1/4}\) holds for the choices
below. All support costs remain explicit.

For \(L_R=\max\{r_0,\lfloor a_*\mathcal L_3(R)^{1/3}\rfloor\}\),
with a sufficiently small \(a_*\), BRB27, the contacts and
the same normalization argument give
\[
 \boxed{
 \left|\lim_{G\uparrow\mathbb Z^3}
          \mathscr C_G(Q_{L_R,G};z)\right|
       \le C_{z,f,a}e^{-b\mathcal L_3(R)}.}
 \tag{BRB28}
\]
Polynomial factors in \(\mathcal L_3(R)\) are absorbed by
decreasing \(b>0\). This improvement concerns the local
Ising-endpoint density. The complete positive-softness
action generally retains the slower rate BRB20.

## 7. The boundary commutator of a block Poisson construction

The preceding proof does not need this construction, but it
identifies a tempting incorrect shortcut. On a fixed finite
graph, with the exterior of \(B\) frozen, define the site
heatbath operator
\[
 H_B^{\mathrm{site}}=\sum_{y\in B}(I-E_y).
\]
Strict positivity and irreducibility of the finite conditional
law allow a uniquely centered solution
\[
 H_B^{\mathrm{site}}K_B=P_Ba,\qquad E_BK_B=0.
 \tag{BRB29}
\]
The solution is a function of the exterior as well as the
interior. Therefore, for the full graph generator,
\[
 \boxed{
 H_GK_B=P_Ba+\sum_{y\notin B}(I-E_y)K_B.}
 \tag{BRB30}
\]
The last term cannot be omitted. For a nearest-neighbor law
and \(a\) supported inside \(B\), \(K_B\) depends on the
outside through \(\partial^+B\), so this commutator sum is
restricted to that shell. Its norm is nevertheless controlled
by the Poisson solution, not by the shell cardinality alone.
For the complete soft sign action it has exterior tails.

Nor is \(P_B\) itself equal to \(H_B^{\mathrm{site}}\).
BRB7--BRB20 bypass both substitutions and all inverse-norm
estimates. They enlarge the directly paid response directions
by estimating a block conditional covariance at its actual
kernel.

## 8. Why conditional-tail decay does not finish the response

For a fixed infinite state and a centered bounded density
\(\bar a_0=a_0-Ea_0\), the exterior expectations form a reverse
conditional-expectation family:
\[
 b_L=E[\bar a_0\mid\mathcal F_{B_L^c}].
 \tag{BRB31}
\]
If that state's tail sigma-field is trivial, then
\(\|b_L\|_p\to0\) for every fixed finite \(p\). In \(L^2\),
the decreasing conditional-expectation projections converge
to the projection onto the intersection of their closed
subspaces; this is the tail conditional expectation.
Boundedness gives the remaining \(L^p\) conclusions.
This elementary observation requires no rate and is not used
as a premise of BRB23.

It does not control the ordered extensive response. Even a
uniform bound \(\|b_L\|_\infty\le\varepsilon_L\to0\) would
give by a direct finite covariance estimate only
\[
 |\mathscr C_G(\sum_xb_{x,L};z)|
                  \le C_{z,f,R}\,|G|\,\varepsilon_L,
 \tag{BRB32}
\]
with a source constant bounded in the prescribed
fixed-\(R\) graph limit but with the displayed volume still
unbounded. The graph limit is taken before \(R\), with \(L_R\)
fixed. Choosing \(L_R\) slowly does not remove that divergence.
An \(L^p\) single-density statement has the same summation issue.

One can also condition the remaining source explicitly:
\[
 \operatorname{Cov}(F,B_{L,G})
       =\sum_x\operatorname{Cov}(E_{B_x}F,E_{B_x}a_x).
 \tag{BRB33}
\]
Both factors now carry their exterior-mediated dependence.
There is still an extensive sum of those covariances.
Neither parity, the boundary-shell support, nor single-density
martingale convergence bounds that sum at a critical point.

The precise remaining estimate is
\[
 \lim_{R\to\infty}\lim_{G\uparrow\mathbb Z^3}
    \int_0^T
       \mathscr C_G(\mathcal B_{\tau,L_R,G};z)\,d\tau=0
 \tag{BRB34}
\]
uniformly on fixed compact complex source sets and bounded
Schwartz test families. By BRB23 and GF, this is an equivalent
criterion for the corresponding normalized hardening shape
comparison. It is not proved here.

The new reduction pays the whole local conditional fluctuation,
including its contacts and scalar amplitude derivative, at
explicit growing block radii. What remains is a concrete
exterior response of the complete actual score. It does not
construct the homogeneous infrared field, identify the fixed
pure-power normalization, or prove the original non-Gaussian
full conformal-limit proposition.

## Sources and read scope

- [MRL](merger-response-localization.md), read in full:
  the exact complete critical sign law, exponential action
  norm, odd insertion/projected-drift estimates and normalized
  source response. BRB17 uses its existing projection theorem
  for a newly constructed odd conditional drift.
- [HF](critical-hardening-flow.md), HF1--HF15:
  actual first-hardening density, complete differentiated
  interaction norm and retained free-boundary terms.
- [GF](critical-geometric-flow.md), Sections 5--8:
  source normalization, the actual Lipschitz path and the order
  of finite integration, graph limit and source-scale limit.
- [CIP](compactified-current-projection.md), the recorded
  critical-family uniqueness and source-envelope scope is
  unchanged. BRB31 is stated with its explicit tail-triviality
  premise and is not needed to establish the new quotient.
- [GCR](geometric-cluster-response.md), its finite-flow scope
  and actual-critical-path convention remain as recorded.
  No merger-law identification is imported into this proof.

The conditional covariance identities, block locality bounds,
growing-block response reduction, exact shell representative
and commutator accounting are derived above. No new external
critical theorem or numerical exponent is used.

**Sixteenth-batch continuation.** [ERC2--ERC25](exterior-response-channel.md) gives surface influence bounds, connected-collar insertion costs and larger paid blocks, then isolates the still-unpaid even exterior-source covariance.
