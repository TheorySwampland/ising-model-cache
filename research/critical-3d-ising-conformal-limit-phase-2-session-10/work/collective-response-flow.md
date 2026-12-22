# Collective response along a physical reflection cut

Eighth-batch continuation:
[collective-response-certificate.md](collective-response-certificate.md)
uses CJN's coefficient theorem to prove a normalized signed response
balance, pays a many-bond gain and a source-free return certificate,
and bounds the full cut response in the original current experiment.
The negative channel and microscopic curvature ceilings below remain
valid. The new original response lower bound is of order \(B_R^2\);
the geometric premise needed for a Binder floor remains open.

## Outcome and scope

This note continues the interface response calculation in
[cyclic-interface-response.md](cyclic-interface-response.md), without
changing the source coefficients or replacing an intermediate graph
law by the final law. The research baseline is
main@32083393201365103a4f30769edec0cf21c25e83. The bounded source
synchronization in Section 7 uses
main@150eea200aa9a1db5d78485121f9ad0b0a77b930.

There are four completed advances.

1. The mixed fourth deficit has an exact single-bond curvature
   identity. For a reflection-fixed physical cut bond, the connected
   Binder slack \(H_b\) from SA21 is convex in the normalized
   binary-tilt coordinate. Its finite update and its minimum on a
   prescribed coupling cell are explicit.
2. On the same physical cut, the averaging loss
   \(\mathcal J=-\operatorname{Cov}((X-Y)^2,(X+Y)^2)\) is concave in
   that coordinate. The sign follows from an exact disagreement-set
   law with doubled internal couplings; all partition functions and
   the changed conditional laws are retained.
3. Transporting a positive single-edge fourth response across another
   edge exposes a definite four-spin channel. A homogeneous six-edge
   rectangular cycle, with every retained bond exactly \(\beta_c\),
   gives a strictly negative value of this channel, with a rational
   analytic certificate. This is a physical nearest-neighbor subgraph
   obstruction, not a counterexample in the full critical
   \(\mathbb Z^3\) state.
4. With the original diffuse source normalization, the accumulated
   favorable curvature terms in both the slack and averaging-loss
   identities are \(o(B_R)\). The unpaid quantity is a genuinely
   collective first-order response in the correct intermediate
   laws. Its sign cannot be repaired by assigning a nonnegative
   three-replica cut to every four-spin channel.

The elementary binary-tilt algebra is inherited, and the underlying
partition-function recurrence is already explicit in
Hou--Jiang--Newman [HJN], Lemma 3 and equations (27)--(30).
Camia--Jiang--Newman [CJN], Theorem 1, supplies monotonicity of the
alternating zero-field Ursell functions in each pair coupling,
including repeated marks. The applications, curvature identities,
and exact obstruction below are derived here. The fixed-pair cone
and the interpretation of \(\mathcal J\) are credited to the
concurrent [source-cone-propagation.md](source-cone-propagation.md).
No old checker was rerun and no new numerical claim is used.

## 1. The correct single-edge response

Let \(\mu_{\mathbf K}\) be a finite zero-field Ising measure with
pair couplings \(K_e\geq0\). All source coefficients in this note are
fixed while couplings vary. A positive source means
\(X=\sum_x w_x\sigma_x\) with \(w_x\geq0\). Put

\[
 V(X)=\mu X^2,\qquad
 D(X)=-\kappa_4(X)=3V(X)^2-\mu X^4,\qquad
 Y_e=\sigma_{e_-}\sigma_{e_+},\quad g_e=\mu Y_e.
 \tag{CR1}
\]

For any fixed observable \(F\), binary tilting at a single edge gives

\[
 \partial_e\mu F=\operatorname{Cov}(F,Y_e),\qquad
 \left(\partial_e^2+2g_e\partial_e\right)\mu F=0,
 \qquad \partial_e g_e=1-g_e^2.
 \tag{CR2}
\]

Indeed, differentiation twice gives
\(\partial_e^2\mu F
=\operatorname{Cov}(F,Y_e^2)-2g_e\operatorname{Cov}(F,Y_e)\),
and \(Y_e^2=1\). This is the normalized-observable version of
[HJN, Lemma 3]; it does not require connectedness or a statement
about simple Lee--Yang zeros.

For four positive sources, not necessarily supported on distinct
sites, set
\(v_{ij}=\mu(X_iX_j)\) and
\(h_{ij,e}=\partial_e v_{ij}\). At zero field,
\[
 D_{1234}
 =v_{12}v_{34}+v_{13}v_{24}+v_{14}v_{23}
   -\mu(X_1X_2X_3X_4).
\]
The product rule in CR2 gives the exact identity

\[
 \boxed{
 (\partial_e^2+2g_e\partial_e)D_{1234}
 =2(h_{12,e}h_{34,e}
    +h_{13,e}h_{24,e}
    +h_{14,e}h_{23,e})\geq0.}
 \tag{CR3}
\]

Every \(h_{ij,e}\) is nonnegative by GKS after expansion in the
nonnegative source weights. Separately, \(\partial_eD_{1234}\geq0\)
is the contracted [CJN] coupling-monotonicity theorem. These are
different signs: CR3 concerns a damped second derivative, whereas
CJN concerns the first derivative.

For one source write \(v=V(X)\), \(h_e=\partial_ev\), and
\(\ell_e=\partial_eD(X)\). Then

\[
 \partial_eh_e=-2g_eh_e,\qquad
 \partial_e\ell_e=-2g_e\ell_e+6h_e^2,\qquad
 \partial_e\!\left(\frac{\ell_e}{h_e}-6v\right)=0
 \quad\hbox{if }h_e>0.
 \tag{CR4}
\]

Thus the ratio \(\ell_e/h_e\) has an exact evolution while the
*same* edge is varied. It does not authorize transporting that
ratio when a different edge is varied.

For a finite increase \(\delta K\geq0\), let the subscript 0 denote
the law before the increase and define

\[
 \tau=\tanh\delta K,\qquad
 \alpha=\frac{\tau}{1+\tau g_{e,0}},\qquad
 \mu_\alpha F=\mu_0F+
     \alpha\operatorname{Cov}_0(F,Y_e).
 \tag{CR5}
\]

Every raw moment is affine in \(\alpha\). Consequently

\[
 \begin{split}
 D_{1234}(\alpha)
 &=D_{1234}(0)+\alpha\,\partial_eD_{1234}(0)\\
 &\quad+\alpha^2
 (h_{12,e}h_{34,e}+h_{13,e}h_{24,e}+h_{14,e}h_{23,e}),\\
 D_X(\alpha)&=D_X(0)+\alpha\ell_{e,0}
                         +3\alpha^2h_{e,0}^2.
 \end{split}
 \tag{CR6}
\]

The scalar line is CI11. The mixed line is its exact contracted
counterpart, with all derivatives evaluated before this edge
increase.

There is also a useful endpoint form of the scalar response ledger.
For the law 1 after the increase, put
\(\alpha_{\rm back}=\tau/(1-\tau g_{e,1})\). Direct differentiation
of CR5 gives

\[
 A=\frac{1-\tau^2}{(1+\tau g_{e,0})^2},\qquad
 h_{e,1}=Ah_{e,0},\qquad
 \ell_{e,1}=A(\ell_{e,0}+6\alpha h_{e,0}^2),\qquad
 \alpha_{\rm back}A=\alpha.
 \tag{CR7}
\]

Hence

\[
 \boxed{
 D_X(1)-D_X(0)
 =\frac12\{\alpha\ell_{e,0}
                 +\alpha_{\rm back}\ell_{e,1}\},\qquad
 V_X(1)-V_X(0)=\alpha h_{e,0}
                         =\alpha_{\rm back}h_{e,1}.}
 \tag{CR8}
\]

Both endpoint responses in the first equality are nonnegative by
CJN. This is an exact identity between the two adjacent physical
laws. Replacing either endpoint by an unrelated final graph law
would require an additional estimate.

## 2. Convexity of the connected Binder slack at a cut bond

Assume a reflection exchanges two disjoint halves of the finite
graph and exchanges positive sources \(X,Y\). The state is
reflection invariant. Use
\[
 v=V(X)=V(Y),\quad c=\mu(XY),\quad
 d=D(X)=D(Y),\quad e=-\kappa_4(X,X,X,Y),\quad
 f=-\kappa_4(X,X,Y,Y).
\]
For \(S=X+Y\), the connected slack introduced in SA21 is

\[
 \begin{split}
 H_b
 &=D(S)-bV(S)^2-2\{D(X)-bv^2\}\\
 &=8e+6f-b(2v^2+8vc+4c^2).
 \end{split}
 \tag{CR9}
\]

Let \(e_0\) now denote a bond fixed by the reflection, joining a
site to its reflected partner. Varying this one bond preserves the
reflection symmetry. To avoid confusing the mixed defect \(e\)
with this bond, all response subscripts below are suppressed.
Write \(h_X=\partial_{e_0}v\),
\(h_c=\partial_{e_0}c\), and \(h_S=\partial_{e_0}V(S)\).
GKS gives \(h_X,h_c\geq0\), and
\(h_S=2h_X+2h_c\). Applying CR2 to the variance squares gives

\[
 \boxed{
 (\partial_{e_0}^2+2g_{e_0}\partial_{e_0})H_b
 =2(3-b)(h_S^2-2h_X^2)\geq0,\qquad 0\leq b\leq3.}
 \tag{CR10}
\]

Only \(0\leq b\leq2\) is relevant to a nontrivial Binder threshold,
but the identity has the stated larger algebraic range. In the
coordinate CR5,

\[
 \boxed{
 H_b(\alpha)=H_b(0)+\alpha H_b'(0)
       +(3-b)\alpha^2(h_S^2-2h_X^2).}
 \tag{CR11}
\]

All quantities on the right belong to the initial law of that
single update. This is coordinate convexity, not joint convexity
in a family of cut couplings and not monotonicity of \(H_b\).

For completeness, on a prescribed interval
\(0\leq\alpha\leq\bar\alpha\), let
\(p=H_b'(0)\) and \(q=(3-b)(h_S^2-2h_X^2)\).
If \(q>0\), the minimum is exactly

\[
 \min_{\alpha\in[0,\bar\alpha]}H_b(\alpha)
 =H_b(0)+p\alpha_*+q\alpha_*^2,\qquad
 \alpha_*=\min\{\bar\alpha,\max\{0,-p/(2q)\}\}.
 \tag{CR12}
\]

If \(q=0\), the minimum is attained at an endpoint. Thus an actual
moment cell can certify this one coupling interval without a
discretization of its interior. The initial value and the
first-order coefficient still have to be certified.

In particular the signed first-order coefficient is

\[
 H_b'
 =\ell_S-2\ell_X
   -2b\{V(S)h_S-2vh_X\}.
 \tag{CR13}
\]

The mixed-defect derivative \(\ell_S-2\ell_X=8e'+6f'\) is
nonnegative by CJN. The subtracted variance response is also
nonnegative. Their difference has no sign from those two facts.
CR10 therefore does not prove the induction premise \(H_b\geq0\).

## 3. Concavity of the averaging loss: an exact disagreement law

For this section assume the finite graph consists of a left half
\(L\), its reflected copy, identical internal couplings \(J_{ij}\),
and cross bonds only between \(i\) and its reflected partner, with
couplings \(K_i\geq0\). This is the exact structure of a cubic box
split across a bond reflection plane. There are no fixed vertices,
no fields, and no additional nonmatching cross bonds.

Write the two spins at a reflected pair as \(\sigma_i,\tau_i\).
Let
\(A=\{i\in L:\sigma_i\ne\tau_i\}\).
On \(A\), set \(q_i=(\sigma_i-\tau_i)/2\); on \(A^c\), set
\(t_i=(\sigma_i+\tau_i)/2\). Conditional on \(A\), \(q\) and \(t\)
are independent zero-field Ising models on the induced graphs
\(A,A^c\), with couplings \(2J_{ij}\). Their exact set law is

\[
 \boxed{
 \nu_{\mathbf K}(A)
 =\frac{Z_A(2J)Z_{A^c}(2J)
             \exp(-2\sum_{i\in A}K_i)}
        {\sum_{B\subset L}Z_B(2J)Z_{B^c}(2J)
             \exp(-2\sum_{i\in B}K_i)}.}
 \tag{CR14}
\]

Indeed, an internal edge joining agreement to disagreement has
zero total energy from the two halves. Edges within either set
have twice the original coupling. A matching cross bond contributes
\(K_i\) on agreement and \(-K_i\) on disagreement, giving the tilt
in CR14 after cancelling the common factor \(\exp(\sum_iK_i)\).
No original-law critical estimate is applied to these doubled
conditional couplings.

Here is a self-contained proof that \(\nu_{\mathbf K}\) is FKG.
Normalize \(\widehat Z_A=2^{-|A|}Z_A(2J)\), and view it as the
partition function divided by \(2^{|L|}\) on the fixed vertex set
\(L\), with every coupling outside the induced graph \(A\) set to
zero. The first coupling derivatives of \(\log Z\) are nonnegative
two-point correlations; its mixed coupling derivatives are
nonnegative edge-product covariances by GKS. Thus \(\log Z\) is
increasing and supermodular in the nonnegative coupling array.
The coordinatewise meet of the arrays for \(A,B\) is the array
for \(A\cap B\), and their join is bounded by the array for
\(A\cup B\). It follows that

\[
 \widehat Z_{A\cap B}\widehat Z_{A\cup B}
       \geq\widehat Z_A\widehat Z_B.
 \tag{CR15}
\]

The powers of two are modular and cancel. The same inequality
holds for the complement factor in CR14. Multiplying by a
one-site exponential tilt preserves the lattice condition.
Hence \(\nu_{\mathbf K}\) is positively associated. This is the
standard disagreement-set mechanism behind the Lebowitz
inequalities [L], stated with the present exact law.

For reflected sources \(X=\sum_{i\in L}w_i\sigma_i\),
\(Y=\sum_{i\in L}w_i\tau_i\), put \(U=X-Y\), \(S=X+Y\), and
\[
 F(A)=V_{A,2J}\Big(\sum_{i\in A}w_iq_i\Big),\qquad
 G(A)=V_{A^c,2J}\Big(\sum_{i\in A^c}w_it_i\Big).
\]
GKS and addition of nonnegative source terms show that \(F\)
increases with \(A\), whereas \(G\) decreases. Conditional
independence gives

\[
 E[U^2\mid A]=4F(A),\qquad
 E[S^2\mid A]=4G(A),\qquad
 E[U^2S^2\mid A]=16F(A)G(A).
 \tag{CR16}
\]

Consequently

\[
 \mathcal J
 :=V(U)V(S)-E[U^2S^2]
 =-16\operatorname{Cov}_{\nu_{\mathbf K}}(F,G)\geq0.
 \tag{CR17}
\]

The identity \(\mathcal J=2(d-f)\) and the exact fixed-pair cone
are supplied by
[source-cone-propagation.md](source-cone-propagation.md).
In its notation,
\(5\mathcal J\leq16d-D(S)\leq7\mathcal J\).
Thus \(\mathcal J\) directly measures the possible deficit lost by
averaging two correlated source blocks; it is not an unrelated
disagreement statistic.

At the matching bond \(i\), differentiation of CR14 yields

\[
 \begin{split}
 h_-:=\partial_{K_i}V(U)
   &=-8\operatorname{Cov}_{\nu_{\mathbf K}}(F,1_{\{i\in A\}})
       \leq0,\\
 h_+:=\partial_{K_i}V(S)
   &=-8\operatorname{Cov}_{\nu_{\mathbf K}}(G,1_{\{i\in A\}})
       \geq0.
 \end{split}
 \tag{CR18}
\]

The two variances and \(E[U^2S^2]\) are raw observables, so CR2
and CR5 now imply

\[
 \boxed{
 (\partial_{K_i}^2+2g_i\partial_{K_i})\mathcal J
       =2h_-h_+\leq0,\qquad
 \mathcal J(\alpha)=\mathcal J(0)
       +\alpha\mathcal J'(0)+\alpha^2h_-h_+.}
 \tag{CR19}
\]

In particular
\(\mathcal J(\alpha)\leq\mathcal J(0)+\alpha\mathcal J'(0)\).
The coordinate is again the normalized binary-tilt coordinate.
This does not sign \(\mathcal J'(0)\), assert joint concavity, or
permit replacement of the conditional \(2J\) models in CR14 by
independent original-\(J\) half models.

## 4. Cross-edge transport and the collective curvature channel

For two distinct physical bonds \(e,f\), differentiation of an
arbitrary raw observable gives

\[
 \partial_f\partial_e\mu F
 +g_f\partial_e\mu F+g_e\partial_f\mu F
       =\operatorname{Cov}(F,Y_eY_f).
 \tag{CR20}
\]

For any fixed spin observable \(Z\), define the linear functional
\[
 \ell_Z(X)
 =6V(X)\operatorname{Cov}(X^2,Z)
                 -\operatorname{Cov}(X^4,Z).
\]
It equals \(\ell_e\) when \(Z=Y_e\). Applying CR20 to the raw
moments defining \(D(X)\) gives

\[
 \boxed{
 \partial_f\ell_e+g_f\ell_e+g_e\ell_f
       =6h_eh_f+\ell_{Y_eY_f}(X).}
 \tag{CR21}
\]

This is an exact differential constraint for the positive response
ledger itself. The two terms \(\ell_e,\ell_f\) are nonnegative by
CJN. The last term is not generally a pair-coupling response.

More generally, for an affine coupling path
\(K_e(s)=K_e(0)+sr_e\) with \(r_e\geq0\), put
\(Y=\sum_e r_eY_e\), \(m=\mu Y\), and \(h=\partial_sV(X)\).
For a raw observable,
\((\partial_s^2+2m\partial_s)\mu F
=\operatorname{Cov}(F,Y^2)\). Therefore

\[
 \boxed{
 D''+2mD'
 =6h^2+\ell_{Y^2}(X)
 =6h^2+2\sum_{e<f}r_er_f\ell_{Y_eY_f}(X).}
 \tag{CR22}
\]

The diagonal terms vanish because \(Y_e^2=1\) and
\(\ell_1=0\). If \(e,f\) share a vertex \(u\), say
\(e=uv,f=uw\), then

\[
 Y_eY_f=\sigma_v\sigma_w,\qquad
 \ell_{Y_eY_f}(X)\geq0.
 \tag{CR23}
\]

This is CJN applied to the pair \(v,w\), adding its coupling at
zero if necessary. Thus a star of physical bonds has a
nonnegative collective residual in CR22. A cubic star has at most
six edges and does not by itself escape the microscopic budget.
A physical plane cut, by contrast, consists of matching bonds.
Every two distinct cut bonds are disjoint, leaving four spin marks
in CR21.

One can see the loss of a universal sign without computation.
At independent zero-field spins, four distinct endpoints give
\[
 \ell_{\sigma_u\sigma_v\sigma_x\sigma_y}(X)
       =-24w_uw_vw_xw_y.
\]
For a matching of active bonds,
\(h_e=2w_{e_-}w_{e_+}\), and the negative cross terms exactly
cancel the cross terms in \(6h^2\):

\[
 6h^2+2\sum_{e<f}r_er_f\ell_{Y_eY_f}(X)
 =24\sum_e r_e^2w_{e_-}^2w_{e_+}^2.
 \tag{CR24}
\]

This algebra explains why one cannot simply assign the apparent
square gain of a whole interface to its independent pieces.
Section 5 strengthens the negative-channel observation to a
connected homogeneous physical subgraph at the exact critical
coupling. Neither observation asserts that the entire right side
of CR22 is negative.

For the slack \(H_b\), summing the same raw-moment identity gives
an analogous residual. If the whole affine path preserves
reflection symmetry, let \(h_S=\partial_sV(S)\),
\(h_X=\partial_sV(X)\), and write
\(h_Z(T)=\operatorname{Cov}(T^2,Z)\). With
\[
 \mathfrak H_Z=
 \ell_Z(S)-2\ell_Z(X)
       -2b\{V(S)h_Z(S)-2v h_Z(X)\},
\]
one obtains
\[
 (\partial_s^2+2m\partial_s)H_b
 =2(3-b)(h_S^2-2h_X^2)
       +2\sum_{e<f}r_er_f\mathfrak H_{Y_eY_f}.
\]
The single-coordinate convexity CR10 therefore has a precise
additional term under a collective interpolation. No sign is
assigned to that residual.

## 5. An exact critical six-cycle with a negative cross channel

Consider the rectangular cycle with corner vertices
\[
 a=(0,0,0),\quad b=(1,0,0),\quad
 c=(0,2,0),\quad d=(1,2,0)
\]
and intermediate side vertices \((0,1,0),(1,1,0)\).
Retain the two rungs \(ab,cd\) and the two length-two side paths
from \(a\) to \(c\) and from \(b\) to \(d\). These are six
nearest-neighbor bonds, all with coupling exactly \(\beta_c\).
Give the four corners source weight one and the two intermediate
vertices weight zero:
\(X=\sigma_a+\sigma_b+\sigma_c+\sigma_d\).
The two rungs are disjoint and fixed by the reflection exchanging
the left and right sides.

Let \(t=\tanh\beta_c\). Summing each intermediate spin produces
an exact four-corner Ising cycle with rung high-temperature
weight \(t\) and side weight \(t^2\). Its even-subgraph
normalization is \(1+t^6\). Put
\(Z=\sigma_a\sigma_b\sigma_c\sigma_d=Y_{ab}Y_{cd}\),
\(a_2=\sum_{i<j}G_{ij}\), and \(b_4=\mu Z\), where the sum is
over the four corners. The elementary cycle expansion gives

\[
 \begin{split}
 a_2&=\frac{2\{t(1+t^4)+t^2(1+t)^2\}}{1+t^6},\\
 b_4&=\frac{t^2+t^4}{1+t^6}.
 \end{split}
 \tag{CR25}
\]

For clarity, each rung correlation is
\((t+t^5)/(1+t^6)\), each side correlation is
\((t^2+t^4)/(1+t^6)\), and each diagonal correlation is
\(2t^3/(1+t^6)\). There are two of each. The two four-source
subgraphs have weights \(t^2\) and \(t^4\), proving the second
line without a fitted critical parameter.

For any flip-symmetric law on four spins, the identities
\[
 X^2=4+2\sum_{i<j}\sigma_i\sigma_j,\qquad
 X^4=40+32\sum_{i<j}\sigma_i\sigma_j+24Z
\]
imply

\[
 \begin{array}{ll}
 V(X)=4+2a_2,&\mu X^4=40+32a_2+24b_4,\\
 \mu(ZX^2)=4b_4+2a_2,&
 \mu(ZX^4)=24+32a_2+40b_4.
 \end{array}
 \tag{CR26}
\]

Substitution into the definition of \(\ell_Z\) gives the exact
formula

\[
 \boxed{
 \ell_Z(X)=8(1-b_4)\{2a_2+3a_2^2-3(1+b_4)\}.}
 \tag{CR27}
\]

The rigorous inherited critical input is \(0<t_c<1/4\), not the
numerically fitted value of \(\beta_c\). Session 1
[interface-boundary-02.md, FL9--FL10][FL] proves the stronger
\(4t_c<1199/1200\) from its certified Watson-integral upper
bound; that certificate is not rerun here. For every
\(0<t\leq1/4\), CR25 gives
\[
 0\leq a_2
 \leq2\{t(1+t^4)+t^2(1+t)^2\}
 \leq\frac{357}{512},\qquad
 0\leq b_4\leq\frac{17}{256}.
\]
Since \(2a+3a^2\) increases for \(a\geq0\),

\[
 \begin{split}
 2a_2+3a_2^2-3(1+b_4)
 &\leq
 2\frac{357}{512}
    +3\left(\frac{357}{512}\right)^2-3
 =-\frac{38517}{262144},\\
 \ell_{Y_{ab}Y_{cd}}(X)
 &\leq-8\frac{239}{256}\frac{38517}{262144}<0.
 \end{split}
 \tag{CR28}
\]

This completes an analytic rational certificate at the exact
critical coupling. Normalizing \(X\) by its variance in this
reference law only divides \(\ell_Z\) by a positive constant
\(V(X)^2\); that normalizing constant must then be held fixed
when derivatives are taken.

The example rules out a universal nonnegative four-spin response
cut for connected homogeneous nearest-neighbor subgraphs at
\(\beta_c\). It does not give the sign in the full infinite
critical cubic state, and it does not disprove a more selective
geometric or averaged lower estimate there. No bound on the
full-state nearest-neighbor correlation is assumed.

## 6. The original source budget and the replica interface

Return to a fixed nonzero nonnegative smooth compact profile in
the infinite critical free state. As in CI32--CI34, use

\[
 X_R=\sum_xw_{R,x}\sigma_x,\quad
 w_{R,x}=
 \frac{f(x/R)}
 {\sqrt{\mu(\sum_yf(y/R)\sigma_y)^2}},\quad
 \mu X_R^2=1,\quad B_R=D(X_R),
 \quad M_R=\sup_{x\in\mathbb Z^3}\mu(\sigma_xX_R).
 \tag{CR29}
\]

The supremum is over all sites, not only the source support.
The inherited critical continuity estimates give
\(M_R^2/B_R\to0\). In a finite free outer box containing the
support, start from a subgraph and add physical bonds once, or
increase each coupling by at most \(\beta_c\), while keeping
the coefficients \(w_{R,x}\) unchanged. Every intermediate
source variance is at most one. CI35--CI36 prove

\[
 0\leq\delta v_e\leq2t_cM_R^2,\qquad
 \sum_e\delta v_e\leq1,\qquad
 3\sum_e(\delta v_e)^2\leq6t_cM_R^2=o(B_R).
 \tag{CR30}
\]

The bounds are uniform in the number of edges and in the outer
box. At fixed \(R\), free exhaustion is taken before \(R\) grows.
No change of source normalization in intermediate laws is made.

Suppose in addition that the source and outer box are reflection
symmetric and the added edges are matching bonds on the
reflection plane. Take \(S=X_R\), with \(X,Y\) its two reflected
halves. At every step CR10 and CR18 hold. Since
\(h_-+h_+=4h_X\geq0\), we have \(0\leq-h_-\leq h_+\).
Therefore the complete favorable curvature budgets satisfy

\[
 \begin{split}
 0&\leq\sum_e(3-b)\alpha_e^2
           (h_{S,e}^2-2h_{X,e}^2)
 \leq3\sum_e(\delta v_e)^2
 \leq6t_cM_R^2=o(B_R),\qquad 0\leq b\leq3,\\
 0&\leq-\sum_e\alpha_e^2h_{-,e}h_{+,e}
 \leq\sum_e(\delta v_e)^2
 \leq2t_cM_R^2=o(B_R).
 \end{split}
 \tag{CR31}
\]

Each derivative and \(\alpha_e\) here belongs to the law immediately
before its own update. CR31 pays these two *new signed curvature
budgets* using the inherited original-source estimate CR30.
It proves no lower bound on their accompanying first-order sums.
In particular, it does not turn coordinate convexity or concavity
into a scale-uniform positive Binder floor.

The old nonnegative fourth-response ledger is
\[
 \mathcal L_R=\sum_e\alpha_e\ell_e
 =D_{\rm final}-D_{\rm start}
                   -3\sum_e(\delta v_e)^2.
\]
CR8 provides its exact endpoint-balanced form, while CR21
describes what is required to compare responses across different
steps. The first-order slack response CR13 and the first-order
averaging-loss response CR19 are concrete additional collective
observables; their favorable quadratic corrections are now paid
by CR31. A successful induction must control the first-order
mixed surplus or the averaging loss at the actual source scale.

For any fixed monomial \(Z\), the new cross-channel functional has
ordinary-moment degree at most three:

\[
 \ell_Z(X)
 =6\mu(X^2)\mu(ZX^2)-6\mu(Z)\mu(X^2)^2
       -\mu(ZX^4)+\mu(Z)\mu(X^4).
 \tag{CR32}
\]

Thus it is an affine observable after the usual independent
three-replica lift. Source expansions include repeated marks,
with the usual parity reductions \(\sigma_x^2=1\). For a
two-spin \(Z\), CJN supplies its nonnegative target-valid cut.
For a four-spin \(Z=Y_eY_f\), CR28 proves that the same sign cut
is invalid in general. An LP may retain its signed value or
certify a quantitative balance in CR21; it must not impose the
false universal inequality \(\ell_Z\geq0\).

The curvature products \(h_eh_f\), \(h_-h_+\), and the coefficients
in CR11 can have ordinary-moment degree four. Their factored
forms are not all advertised as three-copy affine cuts. The
finite-cell minimum CR12 also needs certified coefficients and
its actual tilt denominator. These distinctions preserve the
physical product-law target of the existing replica hierarchy.

## 7. Source synchronization and the remaining collective cost

The following session-3 files were read in full at the research
baseline. They are used only at their proved scope.

- [cascade-field-stability.md][CF], blob
  80eae021dddb88137610406c86a445176c308dba, controls the entire
  original current-deletion cascade and predictable magnetic
  changes of that full history. Its variance-clock and entropy
  bounds preserve a growing adaptive union; they do not compress
  its variance capture into boundedly many components or into a
  uniformly controlled physical cut response.
- [native-screening-geometry.md][SG], blob
  93fef8cfe3b02203e7658cda8f04e4bf637461f3, proves that the sparse
  cascade union has strong mesoscopic contact with appropriately
  conditioned original-current probes. The conditioning mass
  can vanish. This does not replace the actual intermediate
  zero-field response in CR21 by an unconditioned final-state
  quantity.
- [pin-driver-onset.md][PO], blob
  5daba4214195bc3773be9982034d9dc7a9726c74, supplies an early
  positive nonlinear contribution on the unchanged iid source-pin
  path, with explicit lower bounds depending on \(B_R\) and
  \(M_R\). Those bounds can vanish. Its positive-field driver is
  not the zero-field coupling derivative \(\ell_e\).
- [relative-complement-response.md][RR], blob
  2c6c0e6d039dfe40814d63030136a3627b60c0f9, pays relative
  one-component feedback and interaction-removal errors in its
  specified growing field window. It keeps the source law and
  source-loss terms explicit. Relative accuracy of that
  possibly vanishing feedback is not an absolute floor for
  \(\mathcal L_R\), \(H_b\), or a fixed pin-time response.

At the bounded synchronization head, session 4 provides a
substantive improvement to the earlier collective deletion
certificate. [fk-cut-contact.md][KC], blob
f3fddd017d03051cfcfd1f3b30e9cd6ebc3261df, KC13--KC24, compares
the *normalized* full FK law with independent free internal
graphs joined by independent cut bonds of probability
\(\theta_e=\tanh J_e\). Its singleton-connector specialization
requires no susceptibility bound inside the deleted set \(C\).
For free FK clusters \(a,b\) of the surviving graph \(D\), source
cluster masses \(m_a,m_b\), and the number \(n_C(a,b)\) of deleted
vertices adjacent to both distinct surviving clusters, it proves
the finite lower certificate
\[
 \delta v_C\ \geq\
 E_{\phi_D}\sum_{a\ne b}m_am_b\,
       \frac{\theta^2 n_C(a,b)}
            {1+\theta^2 n_C(a,b)}.
\]
Its contact-retention losses and quadratic repeated-contact
overlap remain explicit and unpaid. KC35, adopting session 6's
mass-record-density theorem, pays a positive reference contact
on a set of dyadic scales of any prescribed lower density
strictly below \(2/3\), with a threshold depending on that
chosen density. It does not pay the remaining contact losses,
give bounded gaps, or supply an all-scale lower floor.

[current-survival-clock.md][CS], blob
8d32d8d314515ac26b8c4caf9e81f93442ce05e5, CS17--CS25, proves a
whole-time original-current/iid-pin survival clock, and writes
its conditional source-mean deficit as a positive integral of
physical-cut covariances in the correctly pinned intermediate
laws. The clock is not a fixed \(O(W_R)\) response floor and
those positive-field covariances are not the zero-field fourth
responses in CR21. The companion
[response-covariance-level.md][CL] identifies the response-selected
variance/covariance level, without locating it at a fixed source
time. [screened-cluster-susceptibility.md][SC] pays ordinary wired
FK avoidance and formation terms but supplies no missing
fractional interaction-removal lower bound.

These are meaningful collective constructions. None signs the
four-spin residual disproved in CR28, pays the first-order
slack surplus in CR13, or proves a scale-uniform positive Binder
floor. The remaining target is an averaged lower balance in
CR21 or CR13, or a quantitative bound on the averaging loss
whose first-order cost is paid in the same actual laws. A
growing current union, a positive local derivative, or the sign
of a single-coordinate curvature cannot be substituted for
that source-scale estimate.

## References and attribution

- [HJN] Q. Hou, J. Jiang and C. M. Newman,
  [Motion of Lee-Yang zeros](https://arxiv.org/pdf/2208.00917),
  Lemma 3 and equations (27)--(30): the partition-function
  binary-tilt recurrence. The present note uses its elementary
  \(Y_e^2=1\) mechanism, not its simple-zero theorem.
- [CJN] F. Camia, J. Jiang and C. M. Newman,
  [Monotonicity of Ursell functions in the Ising model](https://arxiv.org/html/2207.12247v2),
  equations (4)--(6) and Theorem 1: zero-field ferromagnetic
  pair-coupling monotonicity, including repeated occurrences.
- [L] J. L. Lebowitz,
  [GHS and other inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf):
  the classical doubled-spin/disagreement method. CR14--CR18
  include the full finite-law proof needed here.
- [cyclic-interface-response.md](cyclic-interface-response.md),
  CI11, CI33--CI41: the earlier positive single-edge ledger,
  the original diffuse-source budget, and its replica lift.
- [source-aggregation-gate.md](source-aggregation-gate.md),
  SA21--SA22: the connected Binder slack \(H_b\).
- [source-cone-propagation.md](source-cone-propagation.md):
  the fixed-pair cone and the exact averaging-loss interpretation
  of \(\mathcal J\). The coupling-coordinate curvature of that
  quantity is the present continuation, not a new attribution
  of the cone or of its sign.

[FL]: https://github.com/TheorySwampland/ising-model-cache/blob/32083393201365103a4f30769edec0cf21c25e83/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-02.md
[CF]: https://github.com/TheorySwampland/ising-model-cache/blob/32083393201365103a4f30769edec0cf21c25e83/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/cascade-field-stability.md
[SG]: https://github.com/TheorySwampland/ising-model-cache/blob/32083393201365103a4f30769edec0cf21c25e83/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/native-screening-geometry.md
[PO]: https://github.com/TheorySwampland/ising-model-cache/blob/32083393201365103a4f30769edec0cf21c25e83/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-driver-onset.md
[RR]: https://github.com/TheorySwampland/ising-model-cache/blob/32083393201365103a4f30769edec0cf21c25e83/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/relative-complement-response.md
[KC]: https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/fk-cut-contact.md
[CS]: https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/current-survival-clock.md
[CL]: https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/response-covariance-level.md
[SC]: https://github.com/TheorySwampland/ising-model-cache/blob/150eea200aa9a1db5d78485121f9ad0b0a77b930/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/screened-cluster-susceptibility.md
