# One-sided deletion of the native thermal cost

The lower response required in [SP17](native-sparse-compensator.md) is
still unproved. This note removes a specific obstacle in attempting it:
an upper bound on the original signed score needs only a **one-sided**
deletion comparison. It need not pay the change of the vacuum compensator
in absolute value. This saves one logarithm in the deletion budget and
allows a stronger test of local mass than the old volume-density test.

The test is used below, not just proposed. It discards both explicit
full-lattice counterexamples in
[native-sparse-obstruction.md](native-sparse-obstruction.md), including
parallel thin slabs which survive a volume-density test beginning below
\(\log R\). The discarded class has a vanishing cost under the original
source law. These results remove those mechanisms from the mean
estimate; they do not establish the lower heat response of the records
that remain.

## The one-sided error contains only deleted native edges

Keep the bounded-height SQ subsequence, the original separated source
law \(Q_0\), its deterministic guard \(W_R\), and
\[
 h_R\asymp R^{-3/2},\qquad u_R=Lh_R\log R,\qquad
 X_R=u_RM-C_{u_R}^{\infty}(S).
 \tag{OD1}
\]
Either a fixed actual source pair or the same fixed source coefficients
\(f,g\) are allowed. The finite crossing-product definition of the
infinite compensator and all limits remain those of
[the exterior note](native-vacuum-exterior.md).

For any measurable deletion \(D(S)\subseteq S\), put \(T=S\setminus D\),
and let \(M_T\) count original odd edges with both endpoints in \(T\).
Write \(Y_R=u_RM_T-C_{u_R}^{\infty}(T)\).
The exact relative-deletion identity SP2 says
\(C_u(S)-C_u(T)\ge0\). Consequently, sample by sample,
\[
\begin{aligned}
 X_R-Y_R
 &=u_R(M-M_T)-[C_{u_R}(S)-C_{u_R}(T)]\\
 &\le u_R(M-M_T)\le6u_R|D|.
\end{aligned}
 \tag{OD2}
\]
In particular,
\[
 (X_R)_+\le(Y_R)_++6u_R|D|,\qquad
 (Y_R)_-\le(X_R)_-+6u_R|D|.
 \tag{OD3}
\]
There is **no** absolute-value estimate in OD2. The deleted compensator
has the favorable sign for this upper bound, and is retained with that sign.

For the actual small-record event
\[
 E_R=\{S\subset W_R,\ N\le b_0/h_R\},\qquad p_R=Q_0(E_R),
\]
let \(r_R=V_{\beta(u_R)}(f,g)/V_c(f,g)\), with the fixed-pair version when
appropriate. The exact complete-record likelihood CL7 and conditional
Jensen give
\[
 p_R\log(p_R/r_R)\le E_0[\mathbf1_{E_R}X_R].
\]
Combining this with OD2 proves
\[
 \boxed{\quad
 p_R\log(p_R/r_R)
 \le E_0[\mathbf1_{E_R}Y_R]+6u_R E_0|D|.
 \quad}
 \tag{OD4}
\]
Use \(p\log(p/r)=0\) at \(p=0\). All signed expectations on \(E_R\)
are finite by TS13 and \(M\le3N\). No positive-part replacement,
negative-score penalty, or probability lower bound on \(E_R\) is
needed for OD4.

The previous two-sided approximation SP5 paid
\(u_R\log(2/u_R)E|D|\). OD2 pays \(u_RE|D|\).
This difference allows the finer test below. It is not a claim that
the old two-sided error becomes small at the new cutoff.

## A test of the actual \(r^{3/2}\) local mass

The geometric input is the already proved original-law estimate
\[
 E_0\sum_{x,y\in S\cap W_R}
       \mathbf1_{\{|x-y|_\infty\le r\}}
       \le C R^{3/2}r^{3/2},
       \qquad 1\le r\le c_0R.
 \tag{OD5}
\]
This is BT6/DT2. Counting heavy neighborhoods with this input is the
same basic mechanism as the older mass pruning in
[native-energy.md](native-energy.md). The new use here is its
one-sided cost in the compensated score, not an improvement of the
covariance-energy estimate.

Choose \(q_R=(\log R)^{1/32}\). Test every dyadic radius
\(r_j=2^j\le c_0R\), and define
\[
\begin{aligned}
 a_j&=q_R\log R\,(1+j)^2 r_j^{3/2},\\
 D_j&=\{x\in S\cap W_R:
             |S\cap W_R\cap Q_{r_j}(x)|\ge a_j\},\\
 D^{\mathrm{pair}}&=\bigcup_jD_j,\qquad
 T^{\mathrm{pair}}=S\setminus D^{\mathrm{pair}}.
\end{aligned}
 \tag{OD6}
\]
The threshold may exceed the number of vertices in a cube; the
corresponding \(D_j\) is then empty. This is a deterministic function
of the complete original record. It assigns no new current law to \(T\).

Charging every deleted vertex to its near pairs gives
\[
 E_0|D_j|\le
 \frac{CR^{3/2}}{q_R\log R\,(1+j)^2}.
\]
Since \(\sum_{j\ge0}(1+j)^{-2}<\infty\), summing over all scales gives
\[
 \boxed{\quad
 E_0|D^{\mathrm{pair}}|
 \le\frac{CR^{3/2}}{q_R\log R},\qquad
 u_RE_0|D^{\mathrm{pair}}|
 \le C_Lq_R^{-1}=O((\log R)^{-1/32})=o(1).
 \quad}
 \tag{OD7}
\]
These estimates are unconditioned under the actual source law and
uniform in its marks. Additional record restrictions cost nothing.

On a localized record, every retained vertex satisfies
\[
 \boxed{\quad
 |S\cap Q_r(x)|
 \le Cq_R\log R\,[1+\log(2+r)]^2r^{3/2},
 \quad x\in T^{\mathrm{pair}},\quad
 1\le r\le c_0R/2.
 \quad}
 \tag{OD8}
\]
Choose the next larger tested dyadic radius to prove this formula.
Its local mass is that of the original \(S\), not only of the retained set.

In particular, uniformly for
\((\log R)^{3/4}\le r\le c_0R/2\),
\[
 \frac{|S\cap Q_r(x)|}{(2r+1)^3}
 \le C(\log R)^{-3/32}(\log\log R)^2
 =o((\log R)^{-1/16}).
 \tag{OD9}
\]
The envelope \([1+\log(2+r)]^2r^{-3/2}\) decreases for sufficiently
large \(r\), so its largest value in this range is at the lower endpoint.
OD8 includes a volume-density check beginning below \(\log R\) and is
stronger at larger radii. The earlier absolute error bound would give
only \(O(\log R/q_R)\) for this deletion. OD2 instead gives OD7.

## Application to the actual failure mechanisms

For fixed \(\eta>0\), let
\[
 H_R(\eta)=\{S\subset W_R,\ |D^{\mathrm{pair}}|\ge\eta N\}.
\]
Using \((X_R)_+\le3u_RN\), OD7 gives
\[
 \boxed{\quad
 E_0[\mathbf1_{H_R(\eta)}(X_R)_+]
 \le C_{L,\eta}q_R^{-1}\longrightarrow0.
 \quad}
 \tag{OD10}
\]
This pays a whole original-law class without a union bound over shapes.
It is not only a probability estimate for a prescribed record.
At the already paid mass scale it also gives
\[
 Q_0(S\subset W_R,\ N\ge a_0/(h_R\log R),\
                         |D^{\mathrm{pair}}|\ge\eta N)
 \le C_{a_0,\eta}q_R^{-1}.
 \tag{OD11}
\]

The separated perforated blocks in SG3–SG17 have side
\(w\asymp(\log R)^{3/2}\). At a dyadic radius comparable to \(w\),
every block vertex sees at least \(cw^3\) original vertices.
Its ratio to the OD6 threshold tends to infinity:
\[
 \frac{w^3}{q_R\log R[1+\log w]^2w^{3/2}}
 \asymp\frac{(\log R)^{39/32}}{(\log\log R)^2}\longrightarrow\infty.
\]
Almost all native vertices are therefore discarded. This family passed
DT3–DT4 and had a positive logarithmic score; OD10 pays its entire
containing class.

The parallel slabs in SG21–SG30 pass even the sublogarithmic
volume-density check. Their thickness is \(k\asymp(\log\log R)^2\)
and their gaps have width \(w\asymp(\log R)^2\), but their true
infinite-exterior heat loss is still too small. OD8 detects what
volume density missed.

Take a tested \(r\) between \((\log R)^3\) and \(2(\log R)^3\).
This is much smaller than either long dimension of the slab array
and much larger than its gap. At every slab vertex a fixed fraction
of a cube of this radius lies in the array, even at its outer corners,
and contains at least \(c(k/w)r^3\) native vertices.
The ratio to the OD6 threshold is at least
\[
 c\,\frac{(k/w)r^{3/2}}
 {q_R\log R[1+\log r]^2}
 \asymp(\log R)^{47/32}\longrightarrow\infty.
\]
Slab vertices comprise \(1-o(1)\) of its mass. This example therefore
also belongs to \(H_R(\eta)\), for any fixed \(\eta<1\), and its
whole containing class is paid by OD10. Separately, SG31–SG32 pay
all records with enough two-dimensional local mass at the shorter
gap scale.

These applications distinguish the two tests: reducing the minimum
radius of a volume-density test does **not** remove the slab
obstruction; the original-law pair-mass test does.

## Use in the justified subcritical experiment

Set \(Y_R=u_RM_{T^{\mathrm{pair}}}-C_{u_R}(T^{\mathrm{pair}})\).
The temperature transfer TS31 applies because it requires only
\(T\subseteq S\), \(M_T\le M\), and \(C_u(T)\le C_u(S)\).
Thus, with exactly the critical-prior-preserving law
\(\widehat Q_{v_R}\), \(v_R=u_R/(\log R)^4\), and
\(\tau_R=u_R/(\log R)^3\), OD4 and OD7 imply
\[
\begin{aligned}
 p_R\log(p_R/r_R)
 \le{}&
 u_R E_{\widehat Q_{v_R}}
       [\mathbf1_{E_R}M_{T^{\mathrm{pair}}}]\\
 &-\int_{\tau_R}^{u_R}
  E_{\widehat Q_{v_R}}
       [\mathbf1_{E_R}D_s^{\mathbb Z^3}(T^{\mathrm{pair}})]\,ds\\
 &+O_{L,b_0}((\log R)^{-1/32}).
\end{aligned}
 \tag{OD12}
\]
The ratio \(r_R\) remains attenuation relative to the original critical
source. The event still refers to the full original component.
The error includes the \(O(1/\log R)\) origin-cutoff and
temperature-transfer costs. No source normalization is omitted.

OD12 specifies where the paid deletion is used; it is not itself a
lower response estimate. No bound below a constant threshold has
been proved for its right side. The substantive results are the
smaller one-sided cost OD2/OD7, the stronger actual local-mass test
OD8, and its use in OD10 to remove both explicit compensator-poor
classes. The required heat-response lower bound on the remaining
records, the target-mass upgrade, and the constant collision floor
remain unproved.

