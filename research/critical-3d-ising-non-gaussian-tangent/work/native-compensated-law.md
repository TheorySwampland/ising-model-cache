# The compensated native law in the infinite free state

This note keeps the same source coefficients and the same attenuation
parameter throughout the vacuum-compensation test. It proves the full
infinite-volume compensated identity, including the weighted passage that
cannot be obtained from bounded convergence alone. It then uses the actual
small-boundary mean estimate to remove that class from the remaining
conditional-mean problem. The remaining estimate is stated explicitly and is
not proved here.

## Exact law

Let \(f,g\ge0\) be fixed, nonzero, finitely supported arrays in two disjoint
source windows. At a fixed temperature \(\beta>0\), write
\[
 V_\beta(f,g)=\sum_{a,c}f(a)g(c)G_\beta(a,c).
 \tag{CL1}
\]
The native law \(Q_\beta^{f,g}\) first chooses the ordered physical marks with
weight \(f(a)g(c)G_\beta(a,c)/V_\beta(f,g)\), then samples the complete odd
source component of the original single current. A fixed source pair is the
special case of two delta arrays. Let its record be
\(\mathscr N=(a,c,S,\xi)\), with \(N=|S|\) and \(M=|\xi|\).

Use exactly
\[
 t_u=e^{-u}t_c,\qquad
 \beta(u)=\operatorname{arctanh}t_u,\qquad
 r_u=\frac{V_{\beta(u)}(f,g)}{V_c(f,g)},\qquad
 X_u=uM-C_u^\infty(S).
 \tag{CL2}
\]
The infinite insertion factor
\(A_{\beta,S}=\lim_H Z_H^{\rm ev}(\beta)/Z_{H\setminus S}^{\rm ev}(\beta)\)
is defined by the finite crossing product in
[native-vacuum-exterior.md, (IT9)](native-vacuum-exterior.md).
Thus \(C_u^\infty(S)=\log A_{c,S}-\log A_{\beta(u),S}\).

For every finite admissible record, the finite parity count is
\[
 Q_{H,\beta}^{f,g}(\mathscr N)
   =\frac{f(a)g(c)t_\beta^M}
          {V_{H,\beta}(f,g)A_{H,\beta,S}}.
 \tag{CL3}
\]
All crossing odd edges are absent, and the unobserved exterior is exactly an
unrestricted even graph on \(H\setminus S\). No auxiliary vacuum has been
added to the sampled native record.

The finite product defining \(A\) gives
\[
 1\le A_{\beta,S}
 \le (1+t_\beta)^{|E(S)|+|\partial_E S|}
 \le (1+t_\beta)^{6N}.
 \tag{CL4}
\]
Indeed bound the internal parity partition by the sum over all internal
edge subsets, and each crossing factor by \(1+t_\beta\). The same product,
GKS, and the monotonicity of \(t_\beta\) show that \(A_{\beta,S}\) increases
with \(\beta\). In particular
\[
 0\le C_u^\infty(S)\le6N\log(1+t_c),\qquad
 (X_u)_+\le uM\le3uN.
 \tag{CL5}
\]

At criticality the complete native-record limit is the inherited one. At
each fixed subcritical \(\beta(u)\), it is also a probability law on finite
records. Here is a direct tightness check. For the sourced-plus-vacuum upper
comparator \(K\), the inherited one-visit identity gives, for each fixed
pair and all sufficiently large free boxes,
\[
 E_{H,\beta}^{ac,\varnothing}|K|
 =\frac{\sum_xG_{H,\beta}(a,x)G_{H,\beta}(x,c)}{G_{H,\beta}(a,c)}
 \le\frac{2\chi_\beta}{G_\beta(a,c)}<\infty.
 \tag{CL6}
\]
The native component is contained in this comparator. A connected component
reaching distance \(T\) from its root has at least \(T\) vertices. Markov's
inequality therefore makes its full record spatially tight. Together with
finite-local current convergence, and the finitely many possible binary
records within a fixed ball, this gives total-variation convergence of the
complete native record. The finite source windows permit the same argument
after mixing endpoints. This augmentation is used only for an upper
tightness bound.

Pass (CL3) record by record, using the finite insertion product and the
positive limiting source denominator. Both temperature laws are supported
on the same countable set of admissible finite records, and their masses
sum to one. Their exact density ratio is therefore
\[
 \boxed{\qquad
 \frac{dQ_{\beta(u)}^{f,g}}{dQ_c^{f,g}}(\mathscr N)
        =\frac{e^{-X_u(\mathscr N)}}{r_u},\qquad
 E_{Q_c^{f,g}}e^{-X_u}=r_u.
 \qquad}
 \tag{CL7}
\]
There is no lost compensated mass at infinity. More explicitly, the finite
weighted measure
\(Q_{H,c}^{f,g}(d\mathscr N)e^{-X_{H,u}(\mathscr N)}\) is precisely
\(r_{H,u}Q_{H,\beta(u)}^{f,g}(d\mathscr N)\). The latter converges in total
variation by (CL6), while its atomic limit is the left side of (CL7).
This proves the weighted passage instead of asserting bounded convergence
for the generally unbounded \(e^{-X_u}\). It also proves, for every event
\(E\) of the complete record,
\[
 E_{Q_c^{f,g}}[\mathbf1_Ee^{-X_u}]
       =r_uQ_{\beta(u)}^{f,g}(E).
 \tag{CL8}
\]

## Removing the small-boundary contribution

Now use the bounded-height SQ subsequence and a fixed separated source sector
as in [native-boundary-tail.md](native-boundary-tail.md). The source arrays,
and the deterministic guard \(W_R\), are chosen before sampling. Fix
\(L,b_0>0\), set \(u_R=Lh_R\log R\), and let
\[
 E_R=\{S\subset W_R,\ N\le b_0/h_R\},\qquad
 F_R=\{\,|\partial_E S|\le\varepsilon N/\log R\,\}.
 \tag{CL9}
\]
Here the boundary belongs to the complete native set, including finite
cavities; it is not the boundary of a clipped set. The constant
\(\varepsilon>0\) is fixed. Write \(Q_0=Q_c^{f,g}\) and \(X_R=X_{u_R}\).
The bound (BT20), uniform in the actual marks and hence valid for this same
source mixture, gives
\[
 E_{Q_0}[\mathbf1_{E_R\cap F_R}(X_R)_+]
 \le \epsilon_R,
 \qquad
 \epsilon_R=C_{L,b_0,\varepsilon}
       \frac{1+\log\log R}{\sqrt{\log R}}\longrightarrow0.
 \tag{CL10}
\]
This is an unconditional estimate under the original critical law. It
does not divide by an unproved probability of a target-mass event.

Define the one remaining localized positive-exponent moment
\[
 J_R=E_{Q_0}\!left[
   \mathbf1_{\{S\subset W_R,\ N\le b_0/h_R,
                     |\partial_E S|>\varepsilon N/\log R\}}
                     (X_R)_+\right].
 \tag{CL11}
\]
Let \(p_R=Q_0(E_R)\). If \(p_R>0\), (CL8) and conditional Jensen give
\[
 \begin{aligned}
 r_{u_R}&\ge p_R
      \exp\left[-\frac{E_{Q_0}[\mathbf1_{E_R}X_R]}{p_R}\right],\\
 \boxed{\quad
 p_R\log\frac{p_R}{r_{u_R}}\le J_R+\epsilon_R.
 \quad}
 \end{aligned}
 \tag{CL12}
\]
For \(p_R=0\) use the continuous convention \(p_R\log p_R=0\).
The first inequality uses only that the probability of \(E_R\) in the
auxiliary law is at most one; the second retains the paid small-boundary
mean (CL10). The compensator and the source ratio in this display have
exactly the same \(u_R\), endpoints, and source coefficients.

The quantitative remaining test can now be stated without an unknown
conditional denominator. Choose constants \(0<r_0<p_0<1\), and first choose
a fixed sufficiently large \(L\) so that the same-source estimate
[SA5](native-source-attenuation.md) gives \(r_{u_R}\le r_0\) on all large
selected scales. It would suffice to prove
\[
 \boxed{\qquad
 \limsup_R J_R<p_0\log(p_0/r_0).
 \qquad}
 \tag{CL13, open}
\]
Indeed \(p\log(p/r_0)\) is increasing for \(p\ge p_0>r_0\); (CL12)
would force \(p_R<p_0\) eventually. If the selected original source sector
has an independently established containment probability
\(Q_0(S\subset W_R)\ge q_*>p_0\), it would then follow that
\[
 Q_0(S\subset W_R,\ N>b_0/h_R)\ge q_*-p_0>0.
 \tag{CL14, conditional}
\]
Such containment must come from the original source law, for example the
actual positive-sector localization used in (62) of
[ope-current.md](ope-current.md); no uniform fixed-pair containment is
inferred from (SA6). When using that sector its positive weights must be
retained, with the bounded SQ density comparison made explicitly.

The present inputs give only the crude \(J_R\le3Lb_0\log R\), not (CL13).
In particular, a large edge boundary does not pay a thermal lower response:
many edges can surround finite cavities, and their responses can overlap.
The new progress is (CL10) and the resulting exclusion of the whole
small-boundary class from this missing moment, not a bound on the remainder.
Even (CL14), if obtained, would only settle the target mass step. The current
two-visit energy estimate on this low-height branch would still give a
collision lower bound of order \(1/\log R\); constant collision would require
an additional energy gain using the same single native arm.

## A failed entropy closure

The likelihood in (CL7) does not itself give the compensation lower bound.
To see the exact cancellation, keep the source coefficients unchanged and
write \(r=r_u\), \(Q_u=Q_{\beta(u)}^{f,g}\). Let
\(E\subseteq\{N\le n\}\) have \(p=Q_0(E)>0\), and put
\(q=Q_u(E)>0\), \(P=Q_0(\cdot\mid E)\), \(Q=Q_u(\cdot\mid E)\).
The common record support ensures \(q>0\). By (CL5), \(X_u\) is bounded
on \(E\), so the following logarithms and expectations are finite. The
conditional density and relative entropy are
\[
 \frac{dQ}{dP}=\frac{p}{rq}e^{-X_u},\qquad
 D(P\Vert Q)=E_PX_u+\log r+\log(q/p).
 \tag{CL15}
\]
Equivalently,
\[
 E_PC_u^\infty
 =uE_PM+\log r-\log(p/q)-D(P\Vert Q).
 \tag{CL16}
\]
Thus entropy nonnegativity gives an upper bound on mean compensation,
whereas the intended argument needs a lower bound. The exact restricted
identity \(rq=pE_Pe^{-X_u}\) and conditional Jensen, after substituting
(CL15), reduce exactly to \(D(P\Vert Q)\ge0\). Discarding \(q\) first
reduces the assertion to \(q\le e^{D(P\Vert Q)}\), already automatic.
Even a conditional entropy upper alone leaves \(p/q\) uncontrolled.
For a source mixture, replacing \(\log r\) by an average of fixed-pair
log ratios would also change the identity. This failed closure supplies
no independent estimate for (CL13).

## Scope

All identities start in finite free graphs. The volume limit is taken at
fixed source windows, \(R\), and \(u\), using the local insertion factor and
complete-record laws. Only then do the SQ scales tend to infinity, with a
fixed positive near/far ratio. No conformal spectrum, critical exponent,
or positive Coulomb amplitude is assumed. The bounded-height branch is
explicitly a case, not an assertion that the actual SQ sequence has bounded
height. Fixed subcritical physical source weights lose their critical
normalization at \(R\gg\xi_\beta\), as recorded in
[SA7](native-source-attenuation.md).

The finite compensated identity is inherited from NMT18 and the handoff's
vacuum note. Its exact infinite compensated passage, the use of (BT20) in
(CL12), and the explicit unresolved test (CL13) are the content of this
note. No constant crossed Wick deficit or non-Gaussian subsequence is
claimed.
