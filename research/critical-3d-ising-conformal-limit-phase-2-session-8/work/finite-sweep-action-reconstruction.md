# Finite auxiliary sweeps reconstruct the complete quadratic action

Date: 2026-10-29, America/Los_Angeles. Eighteenth exploration batch.
Starting main: 14498d1dd732da587d4f1fb170b9e32a9ef8da6e.
Status: forward author derivation from [AGA], [MPA] and [AFI];
not independently reviewed. No literature-priority claim.

## 1. Result and the approximation being constructed

[AGA] and [MPA] preserve conditional covariance under a quadratic
operator budget below one, even when the trace grows. AGA27 shows
that this does not make a single tangent kernel a good approximation
of the complete law. This note replaces that one kernel by finitely
many exact auxiliary sweeps and reconstructs the missing retained
action by thermodynamic integration.

Write q for the conditional quadratic operator budget,
\(\delta=\operatorname{Tr}(AS)\) for its trace, and assume
\(q\le q_0<1\). Starting each sweep from the self-consistent linear
reference, k sweeps and an N-point integration grid give

\[
 \begin{split}
 e_k&=\frac{\delta q^k}{2(1-q_0)},\\
 \sup_\tau|\widehat{\mathcal A}_\tau-\mathcal A_\tau|
    &\le\alpha_{k,N}
      =C_{q_0}\delta(\sqrt{e_k}+e_k)
                              +C_{q_0}\delta^2/N,\\
 D(\widehat\mu\Vert\mu^V)&\le\tfrac12\alpha_{k,N}^2+e_k,\\
 d_{\rm TV}(\widehat\mu,\mu^V)
    &\le\min\{1,\alpha_{k,N}/2+\sqrt{e_k/2}\}.
 \end{split}
 \tag{FSA1}
\]

Here \(\mathcal A_\tau\) is the complete actual retained action,
including every affine term and the microscopic diagonal constant.
The surrogate retains the original retained prior and uses
\(\widehat{\mathcal A}_\tau\) to change that prior. The relative
entropy in FSA1 is directed from the surrogate to the exact law.
No smallness of \(\delta\) is assumed.

For the signed block actions already admitted by MPA, every
polynomial radius \(r=R^\theta\), \(0<\theta<1\), has an explicit
finite-sweep approximation with arbitrary prescribed polynomial
accuracy in complete action, full-law total variation and one-way
entropy. Increasing the work further pays a single surrogate's
entire compact real/complex physical source experiments and all
fixed mixed moments. This is an existence and error statement:
sampling a complete linearly tilted terminal kernel, evaluating its
expectations, and normalizing the retained prior need not be cheap.
The original retained critical problem is still present.

## 2. Actual conditional law and one fixed center

Work first on a finite original Ising graph. Disintegrate its law
as \(\mu(d\sigma)=\nu(d\tau)K^\tau(d\sigma)\) over the declared
retained spins. Let X be a finite vector of linear spin observations.
Suppose that for every record, all real linear backgrounds and all
further pins, the actual conditional covariance satisfies

\[
 \begin{split}
 F_\tau(p)&=\log K^\tau e^{p\cdot X},\qquad
          D^2F_\tau(p)\preceq S,\\
 V_\tau(X)&=c_\tau+b_\tau\cdot X+\tfrac12 X^{\mathsf T}AX,
                  \qquad A\succeq0,\\
 B&=A^{1/2}SA^{1/2},\qquad
 q=\|B\|\le q_0<1,\qquad \delta=\operatorname{Tr}B .
 \end{split}
 \tag{FSA2}
\]

S and A may be singular. For the sparse periodic terminal set,
the covariance premise is the inherited RT/HF input, with its
stated exploratory dependencies. Section 10 gives an exact
checkerboard specialization that does not need that input.
All finite Ising normalizers exist; an extension to unbounded
observations would require its normalizers separately.

Use the AGA/STA self-consistent linear reference:

\[
 \begin{split}
 p_\tau&=b_\tau+A m_\tau,\qquad
 Q_\tau=K^\tau_{p_\tau},\qquad m_\tau=Q_\tau X,\\
 Y_\tau&=X-m_\tau,\qquad
 R_\tau=\tfrac12Y_\tau^{\mathsf T}AY_\tau,\\
 T_\tau&=c_\tau+F_\tau(p_\tau)
                              -\tfrac12m_\tau^{\mathsf T}Am_\tau .
 \end{split}
 \tag{FSA3}
\]

Existence and uniqueness can be seen in the auxiliary coordinates
\(g=A^{1/2}m\): the map
\(g\mapsto A^{1/2}\nabla F_\tau(b_\tau+A^{1/2}g)\) has derivative
norm at most q and is a contraction on the whole finite Euclidean
space. No commutation of A and S, or Euclidean contraction of
the generally nonsymmetric product AS, is used.

For \(0\le t\le1\), define

\[
 \begin{split}
 r_\tau(t)&=\log Q_\tau e^{tR_\tau},\qquad
 \mu_{\tau,t}=e^{tR_\tau-r_\tau(t)}Q_\tau,\\
 \mathcal A_\tau&=\log K^\tau e^{V_\tau}
                           =T_\tau+r_\tau(1),\\
 \mu_{\tau,1}&=K^{\tau,V},\qquad \mu_{\tau,0}=Q_\tau .
 \end{split}
 \tag{FSA4}
\]

The equality follows by expanding the centered quadratic in FSA3.
The same Q and center m are used for the whole t path: the
gradient of \(tR_\tau\) vanishes at m, which is already the
mean under Q. No new nonlinear fixed-point problem is introduced
at each integration point.

For a signed microscopic pair matrix J, first take the exact MPA
completion \(A=J+D\succeq0\) and put
\(-\operatorname{Tr}D/2\) in \(c_\tau\), using
\(\sigma_i^2=1\). The retained-only and hidden-retained terms
remain in \(c_\tau,b_\tau\). This identity is not available for a
diagonal shift in normalized block coordinates.

All results below are uniform if A or the covariance majorant is
record-dependent and q and \(\delta\) are replaced by common
upper bounds. No spatial regularity in that record dependence
is inferred.

## 3. The quadratic remainder and exact auxiliary sweep

The all-field covariance bound, integrated along a real source,
gives \(Q_\tau e^{u\cdot Y_\tau}\le e^{u^{\mathsf T}Su/2}\).
Gaussian integration therefore gives, for \(s\ge0\), \(sq<1\),

\[
 0\le r_\tau(s)
   \le-\tfrac12\log\det(I-sB)
   \le\frac{s\delta}{2(1-sq)}.
 \tag{FSA5}
\]

The lower bound uses \(R_\tau\ge0\). This determinant is an
upper bound, not a replacement of the actual remainder. In
particular the initial entropy is

\[
 D(Q_\tau\Vert\mu_{\tau,t})
   =r_\tau(t)-tQ_\tau R_\tau
   \le\frac{t\delta}{2(1-tq)}
   \le\frac{\delta}{2(1-q_0)}.
 \tag{FSA6}
\]

Let \(\gamma\) be the standard Gaussian in the auxiliary space.
For each t, the joint probability proportional to
\[
 Q_\tau(d\sigma)\gamma(dy)
              e^{\sqrt t\,y\cdot A^{1/2}(X(\sigma)-m_\tau)}
\]
has spin marginal \(\mu_{\tau,t}\). A full spin-to-spin sweep is
the following exact Markov kernel:

\[
 \begin{split}
 y\mid\sigma&\sim
           N(\sqrt t\,A^{1/2}(X(\sigma)-m_\tau),I),\\
 \sigma'\mid y&\sim (Q_\tau)_{\sqrt t\,A^{1/2}y},\\
 G_{\tau,t}(\sigma,d\sigma')
      &=\int T_{\tau,t}(\sigma,dy)
                         (Q_\tau)_{\sqrt t\,A^{1/2}y}(d\sigma').
 \end{split}
 \tag{FSA7}
\]

The second step draws the complete actual conditional spin
configuration at a linear field. It is not a single-spin heat-bath
step. Each kernel is specified without the nonlinear normalizer
\(r_\tau(t)\).

[AFI13][AFI] applies to this exact joint law with budget tq.
For any starting law \(\rho\) and integer \(k\ge0\),

\[
 D(\rho G_{\tau,t}^k\Vert\mu_{\tau,t})
       \le(tq)^kD(\rho\Vert\mu_{\tau,t}).
 \tag{FSA8}
\]

The entropy direction is essential. AFI proves contraction toward
the changed equilibrium, not pairwise contraction between arbitrary
starting references. Starting from Q gives

\[
 \rho_{\tau,t,k}=Q_\tau G_{\tau,t}^k,\qquad
 D(\rho_{\tau,t,k}\Vert\mu_{\tau,t})
       \le e_k=\frac{\delta q^k}{2(1-q_0)} .
 \tag{FSA9}
\]

At \(t=0\) one sweep simply redraws Q and the error is zero.
If \(\delta=0\), then \(A^{1/2}Y_\tau=0\) Q-almost surely,
R is zero, and the construction is exact without a sweep. We
use that convention instead of dividing by \(\delta\).

## 4. A trace-scaled exponential moment, including small trace

A bounded-spin supremum of R can carry an unnecessary volume
factor. The following estimate instead depends only on its trace:
for \(0<\delta<\infty\), put \(a=(1-q_0)/2\). Then

\[
 \boxed{\quad
 \sup_{\tau,\,0\le t\le1}
   \mu_{\tau,t}\exp\{aR_\tau/\delta\}
       \le M_{q_0}
        :=\exp\!\left\{\frac{1+q_0}{2(1-q_0)}\right\}.
 \quad}
 \tag{FSA10}
\]

Here q is positive because \(\delta>0\), and \(q\le\delta\).
Set \(s=a/\delta\), \(h=a/q\); hence \(s\le h\).
Convexity of r, its nonnegativity, and FSA5 imply

\[
 \begin{split}
 r_\tau(t+s)-r_\tau(t)
 &\le\frac{s}{h}\{r_\tau(t+h)-r_\tau(t)\}\\
 &\le\frac q\delta\,r_\tau(t+h)\\
 &\le\frac{tq+a}{2(1-tq-a)}
 \le\frac{1+q_0}{2(1-q_0)}.
 \end{split}
 \tag{FSA11}
\]

The denominator is positive since
\((t+h)q=tq+a\le q_0+a<1\). Exponentiating FSA11 proves
FSA10. The argument covers arbitrarily small or large \(\delta\)
and does not differentiate an upper bound on r.

For constants depending only on \(q_0\), FSA10 gives

\[
 \begin{split}
 \mu_{\tau,t} R_\tau^j&\le C_j\delta^j
                                      \quad(j\ge1),\\
 \operatorname{Var}_{\mu_{\tau,t}}R_\tau&\le C\delta^2,\\
 \log\mu_{\tau,t}
    e^{\lambda(R_\tau-\mu_{\tau,t}R_\tau)}
     &\le C\delta^2\lambda^2
                             \quad(|\lambda|\le c/\delta).
 \end{split}
 \tag{FSA12}
\]

For completeness, the first line follows by comparing powers
with the exponential in FSA10. Centering R still gives a bounded
exponential moment of its absolute value divided by \(\delta\).
In the Taylor expansion of that centered exponential the linear
term vanishes. For \(|\lambda|\le c/\delta\), the remaining
term is at most
\(\lambda^2\mu[(R-\mu R)^2e^{|\lambda||R-\mu R|}]/2
\le C\delta^2\lambda^2\); taking the logarithm proves the last line.

The entropy variational inequality, applied with both signs of
\(\lambda\), now implies, for every \(\rho\ll\mu_{\tau,t}\)
of finite relative entropy d,

\[
 |\rho R_\tau-\mu_{\tau,t}R_\tau|
       \le C\delta(\sqrt d+d),\qquad
                 d=D(\rho\Vert\mu_{\tau,t}).
 \tag{FSA13}
\]

Indeed the bound before optimization is
\(d/\lambda+C\delta^2\lambda\), for \(0<\lambda\le c/\delta\).
Choose a constant multiple of \(\sqrt d/\delta\) when \(d\le1\)
and a constant multiple of \(1/\delta\) otherwise. FSA10 also
ensures integrability under every such \(\rho\) by that same
entropy inequality. Thus FSA13 applies to the full spin law,
not merely a Gaussian auxiliary marginal.

## 5. A finite formula for the missing retained action

Thermodynamic integration along the centered path is exact:

\[
 r_\tau(1)=\int_0^1 f_\tau(t)\,dt,\qquad
 f_\tau(t)=\mu_{\tau,t}R_\tau,\qquad
 f_\tau'(t)=\operatorname{Var}_{\mu_{\tau,t}}R_\tau
                                        \le C\delta^2 .
 \tag{FSA14}
\]

For \(t_i=i/N\), \(i=0,\ldots,N-1\), define the explicit finite
expectation sum

\[
 \widehat r_{\tau;k,N}
       =\frac1N\sum_{i=0}^{N-1}\rho_{\tau,t_i,k}R_\tau,\qquad
 \widehat{\mathcal A}_\tau=T_\tau+\widehat r_{\tau;k,N}.
 \tag{FSA15}
\]

The expectations in FSA15 use only Q and the sweeps FSA7;
the exact nonlinear action is not used as an input. Their numerical
evaluation is not assumed to have a particular complexity or
sampling error bound.

FSA13 and FSA9 pay each replacement of f on the grid.
FSA14 pays the left Riemann-sum error. Uniformly in the record,
all the allowed backgrounds and pins,

\[
 \boxed{\quad
 |\widehat{\mathcal A}_\tau-\mathcal A_\tau|
 \le C\delta(\sqrt{e_k}+e_k)+C\delta^2/N
       =\alpha_{k,N}.
 \quad}
 \tag{FSA16}
\]

If an exact one-dimensional integral over t is used instead
of the finite grid, the last term is absent. The grid version
is convenient because it is a genuinely finite construction.
Increasing N and k pays the entire remainder even if it
grows with the number of blocks or active spins.

## 6. Full law and normalizer, with the retained entropy included

Let \(Z_V=\nu e^{\mathcal A}\) and
\(\widehat Z=\nu e^{\widehat{\mathcal A}}\). Define

\[
 \begin{split}
 \mu^V(d\sigma)
   &=\nu^{\mathcal A}(d\tau)\mu_{\tau,1}(d\sigma),\\
 \widehat\nu(d\tau)
   &=\frac{e^{\widehat{\mathcal A}_\tau}\nu(d\tau)}
                                       {\widehat Z},\\
 \widehat\mu(d\sigma)
   &=\widehat\nu(d\tau)\rho_{\tau,1,k}(d\sigma),\\
 |\log\widehat Z-\log Z_V|&\le\alpha_{k,N}.
 \end{split}
 \tag{FSA17}
\]

The retained measure is not left at \(\nu^T\). Its density
includes the complete approximate correction in FSA15, with
its own normalizer. This is the step that removes the retained
entropy residual left by running conditional sweeps alone.
It does not construct the original retained law \(\nu\)
by an easier method.

Write \(d_\tau=\widehat{\mathcal A}_\tau-\mathcal A_\tau\),
so \(|d_\tau|\le\alpha=\alpha_{k,N}\). Along the retained
interpolation with density proportional to \(e^{s d_\tau}\),
\(\operatorname{Var}(d_\tau)\le\alpha^2\).
Integrating this variance with weights s and \(1-s\) proves

\[
 \begin{split}
 D(\widehat\nu\Vert\nu^{\mathcal A})&\le\alpha^2/2,\\
 D(\nu^{\mathcal A}\Vert\widehat\nu)&\le\alpha^2/2,\\
 D_{\rm sym}(\widehat\nu,\nu^{\mathcal A})&\le\alpha^2 .
 \end{split}
 \tag{FSA18}
\]

The entropy chain rule, FSA9 at \(t=1\), and Pinsker give

\[
 \begin{split}
 D(\widehat\mu\Vert\mu^V)
  &=D(\widehat\nu\Vert\nu^{\mathcal A})
    +\widehat\nu D(\rho_{\tau,1,k}\Vert\mu_{\tau,1})\\
  &\le\alpha^2/2+e_k,\\
 d_{\rm TV}(\widehat\mu,\mu^V)
  &\le\sqrt{\alpha^2/4+e_k/2}
   \le\alpha/2+\sqrt{e_k/2}.
 \end{split}
 \tag{FSA19}
\]

Total variation may always be capped at one. A reverse
full-law entropy bound is not asserted: FSA8 did not pay
\(D(\mu_{\tau,1}\Vert\rho_{\tau,1,k})\). Arbitrary common
retained-record tilts preserve FSA16--FSA19 whenever their
normalizers exist, since every conditional bound is uniform.

## 7. Real backgrounds and one common source family

The construction can be rerun after any additional linear spin
source h, with its retained portion included exactly in \(c_\tau\).
All-field covariance keeps q and \(\delta\) unchanged. Thus for
the exact and reconstructed partition functions at h,

\[
 |\log\widehat Z_h-\log Z_h|\le\alpha,\qquad
 \left|\log\frac{\widehat Z_h}{\widehat Z_0}
             -\log\frac{Z_h}{Z_0}\right|\le2\alpha .
 \tag{FSA20}
\]

The laws obtained by rerunning the finite algorithm at h need
not be exponential tilts of the one law \(\widehat\mu_0\).
FSA20 is an action-reconstruction statement for a family of
computations. A source experiment using one fixed surrogate
requires the following separate comparison.

For any two probabilities P,Q and any bounded real S, write
\(P^S=e^SP/Pe^S\), and similarly for Q. Then

\[
 \begin{split}
 D(P^S\Vert Q^S)&\le e^{\operatorname{osc}S}D(P\Vert Q),\\
 |\log Pe^S-\log Qe^S|
      &\le(e^{\operatorname{osc}S}-1)d_{\rm TV}(P,Q).
 \end{split}
 \tag{FSA21}
\]

For the first line attach a Bernoulli acceptance variable whose
conditional acceptance probability at x is
\(e^{S(x)-\sup S}\). Applying the same channel leaves the joint
entropy equal to \(D(P\Vert Q)\). The entropy chain rule bounds
it below by \(P(\mathrm{accept})D(P^S\Vert Q^S)\), and the
acceptance probability is at least \(e^{-\operatorname{osc}S}\).
For the second line, the difference of the two expectations is
at most \((e^{\sup S}-e^{\inf S})d_{\rm TV}(P,Q)\), whereas
both expectations are at least \(e^{\inf S}\).

Consequently polynomial accuracy in FSA19 does not by itself
pay arbitrary growing physical source oscillations. Section 9
makes an explicit, more costly choice that does.

## 8. Every polynomial block radius, including signed networks

Use the original disjoint variance-normalized block observations
of [MIA] and [MPA], \(r=R^\theta\), \(0<\theta<1\).
The adopted susceptibility lower bound and the growing terminal
period schedule give
\[
 \chi(r)\ge c r^{4/3},\qquad
 H_{L(R)}\le R^{2\theta/3},\qquad
 q_R\le C R^{-\beta},\qquad \beta=2\theta/3 .
\]
Here L increases by a sufficiently slow envelope over its
finite fixed-period constants; no bound at a prescribed
polynomial terminal period is asserted. The same envelope
can include the extra constants needed by AFI and QSL.

For a bounded-operator block quadratic, choose its representation
as follows:

\[
 \begin{array}{c|c|c}
 \text{quadratic representation}&d_R\text{ bound}&d_0\\ \hline
 \text{positive semidefinite block matrix}
       &C(R/r)^3&3(1-\theta)\\
 \text{signed block matrix with microscopic completion}
       &CR^3&3
 \end{array}
 \qquad
 \delta_R\le d_Rq_R\le C R^{d_0-\beta}.
 \tag{FSA22}
\]

In the first row d counts active block coordinates; in the second
it counts active microscopic spins. The latter cost pays the
diagonal completion honestly. The action may couple a diverging
number of blocks and may have large trace. No geometric graph
condition is needed for this entropy construction; spatial decay
requires the stronger hypothesis in [QSL].

For fixed k and sufficiently large R, FSA9 and FSA16 yield,
once \(e_k\le1\),

\[
 \begin{split}
 e_{k,R}&\le C R^{d_0-\beta(k+1)},\\
 \alpha_{k,N,R}
 &\le C R^{3d_0/2-\beta(k+3)/2}
                  +C R^{2(d_0-\beta)}/N .
 \end{split}
 \tag{FSA23}
\]

For any prescribed p>0, choose an integer k satisfying

\[
 \beta(k+1)>d_0+2p,\qquad
 \beta(k+3)>3d_0+2p,\qquad
 N_R\ge R^{2d_0+p}.
 \tag{FSA24}
\]

Then the complete action error and full-law TV are
\(O(R^{-p})\), and
\(D(\widehat\mu_R\Vert\mu_R^V)=O(R^{-2p})\).
The chosen number of full sweeps is independent of R, although
it increases as \(\theta\downarrow0\) or the requested accuracy
increases. Rounding r, k and N preserves these estimates.
The construction applies along all sufficiently large real R.

For example, at \(\theta=1/2\) and p=1, the conservative
choices k=17 and \(N_R=\lceil R^4\rceil\) pay the positive
block representation. The signed microscopic representation is
paid by k=31 and \(N_R=\lceil R^7\rceil\). These are sufficient
bounds, not optimized complexity claims.

## 9. A single surrogate pays all fixed physical source experiments

The finite-spin representation gives a deterministic bound for
every fixed Schwartz test function in the physical coordinates:
\[
 X_R(f)=c_R\sum_x f(x/R)\sigma_x,\qquad
 |X_R(f)|\le C_f c_RR^3\le C_fR^{5/6}.
\]
The last inequality is precisely the original critical
normalization input \(c_R^{-2}\ge cR^{13/3}\) already used in
MPA/MIA. It holds uniformly in the changed law and does not
assert its moments are uniformly bounded.

In the regime FSA22, choose

\[
 k_R=\lceil R\rceil,\qquad
 N_R=\lceil e^R\rceil.
 \quad\Longrightarrow\quad
 \alpha_R\le e^{-cR},\qquad
 D(\widehat\mu_R\Vert\mu_R^V)+
 d_{\rm TV}(\widehat\mu_R,\mu_R^V)\le e^{-c'R}
 \tag{FSA25}
\]

for some positive constants and all sufficiently large R.
Indeed \(q_R^{k_R}\le\exp[-\beta R\log R+O(R)]\);
the grid error is a polynomial times \(e^{-R}\).
The cost is deliberately large but finite. It makes no
unpaid concentration assumption on the retained prior.

Let \(f_1,\ldots,f_m\) be fixed real Schwartz tests and let
\(\zeta\) range over a compact subset of \(\mathbb C^m\).
The same zero-source surrogate in FSA25 satisfies

\[
 \begin{split}
 \sup_{\zeta}
 \left|\widehat\mu_R e^{\sum_j\zeta_jX_R(f_j)}
                  -\mu_R^V e^{\sum_j\zeta_jX_R(f_j)}\right|
       &\longrightarrow0,\\
 \left|\widehat\mu_R\prod_j X_R(f_j)^{n_j}
                  -\mu_R^V\prod_j X_R(f_j)^{n_j}\right|
       &\longrightarrow0
                    \quad(n_j\text{ fixed}),\\
 \sup_{s\in C}
 D\!\left(\widehat\mu_R^{\,\sum_js_jX_R(f_j)}
            \,\middle\Vert\,
          (\mu_R^V)^{\,\sum_js_jX_R(f_j)}\right)
       &\longrightarrow0
             \quad(C\subset\mathbb R^m\text{ compact}).
 \end{split}
 \tag{FSA26}
\]

For the first line bound the integrand's modulus by
\(\exp(CR^{5/6})\) and use twice total variation. For the
second line the deterministic bound grows only as a fixed
power of R. For the last line apply FSA21 with
\(\operatorname{osc}S\le CR^{5/6}\). FSA21 also gives uniform
convergence of the real log-normalizer differences. Thus these
are complete same-prior source experiments, including their
normalizations. The exact target sequence may still have
diverging moments or no limit; FSA26 is an approximation of
that sequence, not a theorem identifying its critical limit.

For a fixed \(q\le q_0<1\) and \(\delta_R\le CR^d\), a less
costly polynomial-accuracy variant is also useful:

\[
 k_R>
 \frac{3d+2p+\epsilon}{|\log q_0|}\log R,\qquad
 N_R\ge R^{2d+p}
 \quad\Longrightarrow\quad
 \alpha_R+d_{\rm TV}(\widehat\mu_R,\mu_R^V)=O(R^{-p}).
 \tag{FSA27}
\]

Here \(0<q_0<1\) and \(\epsilon>0\) is fixed; the q=0 case
is exact. The entropy error is \(O(R^{-2p})\).
For example this covers an admitted fixed small thermal
perturbation in a growing finite region at a fixed terminal
period. It does not make that perturbed action critical.

## 10. Exact checkerboard specialization and the first generated star

Retain one parity of the original nearest-neighbor cubic lattice.
The hidden parity has no internal original edges; conditioned
on the retained spins its law is exactly a product of Bernoulli
spins, with arbitrary external fields. Thus the microscopic
all-field bound is S=I, independently of RT/HF. The complete
linear draws in FSA7 are then product draws.

For disjoint normalized blocks, the covariance majorant in
block coordinates is \(TT^*\), where T is the block averaging
matrix. The same microscopic completion as MPA therefore gives

\[
 q_R\le Ck/\chi(r)\le Ck r^{-4/3}.
 \tag{FSA28}
\]

The reconstruction theorem applies at every positive polynomial
block radius without a hidden-mass premise, with
\(\beta=4\theta/3\) in FSA22--FSA24 and no growing sparse
terminal period. This exact specialization still retains a
nontrivial critical law on one full parity of the lattice.
It is not sparse-record recovery or an autonomous RG map.

There is also a concrete boundary of a tempting positive-latent
representation for that retained action. Eliminating one
zero-field hidden spin with its six retained neighbors produces
the normalized star factor

\[
 C(\tau_1,\ldots,\tau_6)
   =\frac12\sum_{\sigma=\pm1}
          e^{\beta_c\sigma\sum_{i=1}^6\tau_i}
   =\cosh\!\left(\beta_c\sum_{i=1}^6\tau_i\right).
 \tag{FSA29}
\]

Suppose a probability law \(\rho\) on one real auxiliary
coordinate Y reproduces this factor by
\(\int e^{Yt}\rho(dY)=\cosh t\) at every attained
\(t\in\{0,\pm2\beta_c,\pm4\beta_c,\pm6\beta_c\}\).
Set \(a=2\beta_c>0\). Matching both signs at a and 2a implies

\[
 \begin{split}
 \rho\cosh(aY)&=\cosh a,\\
 \rho\cosh(2aY)&=\cosh(2a),\\
 \operatorname{Var}_\rho(\cosh(aY))
 &=\tfrac12\{\cosh(2a)+1\}-\cosh^2a=0 .
 \end{split}
 \tag{FSA30}
\]

Hence \(|Y|=1\) almost surely. Matching the two signs at a
then forces equal probabilities at +1 and -1. Even symmetry
of \(\rho\) was not needed as an assumption. A smooth
positive, uniformly convex continuous auxiliary density
cannot realize this specific scalar linear star lift exactly.

This excludes the pure scalar log-Laplace substitution, with
no field-dependent prefactor. Counterterms or a vector lift
can evade it. For example the scalar mixture
\(\rho_v=\tfrac12N(1,v)+\tfrac12N(-1,v)\), \(v>1\), has
potential \(y^2/(2v)-\log\cosh(y/v)+\mathrm{constant}\)
with second derivative at least \((v-1)/v^2>0\), and
\[
 \cosh h=e^{-vh^2/2}\int e^{hy}\rho_v(dy).
\]
The explicit negative quadratic is part of that representation;
its change to a proposed base kernel needs its own control.

### 10.1 An exact smooth vector lift and its failed critical budget

In fact a six-dimensional lift needs only an exact constant.
Let B be a fair sign and G an independent standard Gaussian
in six dimensions. With \(Y=\beta B\mathbf1+\sqrt v\,G\),

\[
 \begin{split}
 \mathbb E e^{\tau\cdot Y}
     &=e^{3v}\cosh\!\left(\beta\sum_{i=1}^6\tau_i\right)
                           \quad(\tau_i=\pm1),\\
 U_v(y)&=\frac{|y|^2}{2v}
                 -\log\cosh\!\left(\frac{\beta}{v}\mathbf1^Ty\right)
                        +\mathrm{constant},\\
 D^2U_v(y)&\succeq
       D_v=\frac1v I-\frac{\beta^2}{v^2}\mathbf1\mathbf1^T
          \succ0\qquad(v>6\beta^2).
 \end{split}
 \tag{FSA31}
\]

Thus the normalized star is a positive uniformly convex
continuous latent integral, after multiplying by \(e^{-3v}\).
The lower Hessian matrix is attained at y=0. This exact
representation separates existence of a continuous lift
from the small operator budget needed in AGA/AFI.

To see the latter cost, use independent copies of this lift
for all hidden checkerboard stars and use the product
retained-spin reference, whose all-field covariance majorant
is S=I. Let L stack the six-neighbor selector at every star.
On an even periodic cubic graph with distinct six neighbors,
let C map retained spins to their six-neighbor sums at the
hidden sites. Every retained site belongs to six stars,
\(\|C\|=6\), and the constant vector attains that norm.
The exact matrix computation is

\[
 \begin{split}
 D_v^{-1}
   &=vI+\frac{\beta^2v}{v-6\beta^2}\mathbf1\mathbf1^T,\\
 L^*D_v^{-1}L
   &=6vI+\frac{\beta^2v}{v-6\beta^2}C^*C,\\
 q_v&=\|L^*D_v^{-1}L\|
          =\frac{6v^2}{v-6\beta^2},\\
 \inf_{v>6\beta^2}q_v&=144\beta^2
                    \quad\text{at }v=12\beta^2.
 \end{split}
 \tag{FSA32}
\]

The periodic graph here is a convenient exact budget calculation,
not a replacement of the free-state target. In growing free
boxes the same lower limit follows by testing the constant
retained vector and keeping only interior six-neighbor stars;
the omitted boundary fraction tends to zero. Their constants
\(e^{-3v}\), and the analogous factors for boundary stars
with fewer neighbors, are retained in the exact action.

At the original \(\beta_c\), even the elementary bound
\(\beta_c\ge1/6\) gives \(\inf_v q_v\ge4\).
For that bound, a flip of one neighbor changes a single-site
heat-bath probability by at most \(\tanh\beta\le\beta\).
The sum over six neighbors is strictly below one when
\(\beta<1/6\); the elementary disagreement iteration then
has a convergent geometric series and excludes a phase
transition in that range. No numerical critical-temperature
estimate is being used.

Consequently this natural exact continuous lift of the
complete checkerboard action fails the AGA/AFI contraction
budget by a fixed margin at criticality. Its zero-field
posterior Hessian at the origin is exactly
\(\operatorname{diag}(D_v)-LL^*\), so for the regular graph
it is not even positive semidefinite at that point. Choosing
a larger scalar Gaussian smoothing variance cannot repair
this. The conclusion is about this specified lift and product
reference, not every possible auxiliary representation or
conditioned decomposition of the critical action.

## 11. Scope and the next action problem

The constructive improvement over a tangent surrogate is
specific: finite auxiliary sweeps approximate the changed
conditional law, and thermodynamic integration pays the full
record-dependent correction. The error is controlled even
when the trace grows. Nothing is discarded as a determinant,
an irrelevant interaction, or an unnormalized retained factor.

Several separate questions remain:

* Sparse terminal covariance still has the declared RT/HF
  premises. The checkerboard specialization is exact but
  keeps a dense retained set.
* A complete linearly tilted base-kernel draw and an exact
  expectation in FSA15 can themselves require substantial
  computation. No running-time or Monte Carlo error theorem
  is claimed.
* The original retained prior is always present. Conditional
  contraction does not imply contraction of that prior.
* FSA19 controls one entropy direction. Two-sided full
  entropy needs an additional reverse comparison.
* General bounded-Hessian multispin potentials are not
  represented by the Gaussian sweep in this note. Their
  small-trace STA/MIA results remain distinct.
* An actual generated critical action must be decomposed
  into an admitted action class with every remaining
  interaction paid. FSA30 rules out the pure scalar
  substitution; FSA31--FSA32 exhibit an exact smooth vector
  lift and locate its failure in the contraction budget.
* These constructions do not identify different critical
  priors, prove same-model scale Cauchy convergence, establish
  the transverse contraction O1, or settle the conformal limit.

For a fixed finite active action the formulas also pass to
the already constructed infinite terminal kernel by its
finite-volume limits: X and R are bounded, all conditional
budgets are uniform, and the finite-dimensional Gaussian
integrals are dominated by FSA5. Infinite summable linear
sources can be obtained by bounded-source truncation.
No infinite extensive action or infinite retained partition
function is postulated by that extension.

## Sources

[AGA]: auxiliary-gaussian-actions.md
[MPA]: microscopic-pair-action-closure.md
[AFI]: auxiliary-functional-inequalities.md
[STA]: self-consistent-terminal-actions.md
[MIA]: mesoscopic-interaction-actions.md
[QSL]: quadratic-spatial-locality.md
[RT]: robust-terminal-kernels.md

* [AGA15--AGA18][AGA]: self-consistent quadratic center, exact
  retained remainder and Gaussian determinant majorant.
* [AFI12--AFI15][AFI]: exact auxiliary Gibbs sweep, directed
  entropy contraction and the retained entropy residual.
  AFI supplies its continuous log-Sobolev source and derives
  the entropy transfer explicitly.
* [MPA][MPA]: exact microscopic diagonal completion, signed
  block networks and the original physical normalization.
* [STA][STA] and [MIA][MIA]: the earlier small-trace tangent
  approximation and its different scope.
* [QSL][QSL]: the stronger spatial budget and local halo
  predictor, neither of which is inferred from FSA19.
* [RT][RT]: the inherited sparse-terminal all-field covariance
  input and its exploratory dependencies.

FSA10--FSA27 are the trace-scaled energy, finite-action and
complete-law derivations developed here. FSA29--FSA32 use
the exact one-spin Ising sum, Gaussian mixture integration,
the equality case of a variance identity, and an explicit
neighbor-incidence calculation.
