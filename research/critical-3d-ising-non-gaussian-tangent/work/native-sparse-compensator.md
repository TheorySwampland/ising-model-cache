# Sparse approximation of the native compensated exponent

This continues the remaining positive-exponent moment in [the compensated-law note, CL11–CL13](native-compensated-law.md). It pays an additional class beyond the previously removed small-boundary event: records whose native mass is concentrated in locally dense regions, even if many cavities or gaps make their full boundary proportional to their mass. The estimate also removes the dense edge contribution from every other record, with an explicit vanishing error. All expectations retain the original critical source law. A relative deletion bound below also replaces the full compensator by that of the retained set, with a vanishing mean error.

Deleting heavy regions of the original native component using a two-visit bound is already studied in [native-energy.md](native-energy.md), including optimization of its scale thresholds and the failure of that argument to pay the required capacity. The density deletion below uses that same basic counting mechanism. Its use here is to control the change in the actual compensated exponent, rather than to claim an improvement of the covariance energy or the collision scale. The global kernel-energy obstacle in that earlier note is unchanged.

## Original law and the density test

Use the bounded-height SQ subsequence, the same separated source sector, and the same deterministic guard \(W_R\) as in [the boundary-tail note](native-boundary-tail.md). Thus \(h_R\asymp R^{-3/2}\). A fixed source pair \(a,c\), or a fixed nonnegative mixture supported in that sector, is allowed. Write \(Q_0\) for its actual original native law and \((S,\xi)\) for the complete sampled component. Put \(N=|S|\), \(M=|\xi|\), and
\[
 u_R=Lh_R\log R,\qquad
 X_R=u_RM-C_{u_R}^{\infty}(S),
 \tag{DT1}
\]
where \(L>0\) is fixed. The infinite compensator is the one in [the exterior note](native-vacuum-exterior.md); it is nonnegative.

The one geometric input is the unconditioned ordered-pair estimate BT6:
\[
 E_{Q_0}\sum_{x,y\in S\cap W_R}
        \mathbf1_{\{|x-y|_\infty\le r\}}
 \le C R^{3/2}r^{3/2},\qquad 1\le r\le c_0R.
 \tag{DT2}
\]
It includes coincident points and holds uniformly in the actual source marks. No mass or density event is conditioned upon in DT2.

For all sufficiently large \(R\), choose the following one deterministic test:
\[
 \ell_R=\lceil(\log R)^2\rceil,\qquad
 \theta_R=(\log R)^{-1/4},\qquad
 r_j=2^j\ell_R\quad(0\le j\le j_{\max}(R)),
 \tag{DT3}
\]
where \(j_{\max}(R)\) is the largest integer with \(2^j\ell_R\le c_0R\).

For each sampled record, define
\[
\begin{aligned}
 D_r(S)&=\left\{x\in S\cap W_R:
        |S\cap W_R\cap Q_r(x)|
                       \ge\theta_R(2r+1)^3\right\},\\
 D(S)&=\bigcup_{r=r_j}D_r(S),\qquad T(S)=S\setminus D(S),\\
 M_T(S,\xi)&=|\{e\in\xi:e^-\in T(S),\ e^+\in T(S)\}|.
\end{aligned}
 \tag{DT4}
\]
The region \(Q_r(x)\) is the lattice sup-norm cube. The definition is measurable from the original complete record. The set \(T\) can be disconnected and is not assigned a new native law; \(M_T\) counts retained edges of the original \(\xi\).

## The dense edge budget has vanishing mean cost

For each fixed tested radius,
\[
 \theta_R(2r+1)^3|D_r(S)|
 \le \sum_{x,y\in S\cap W_R}
                   \mathbf1_{\{|x-y|_\infty\le r\}}.
\]
Taking expectation in DT2 and summing the dyadic geometric series gives
\[
 \boxed{\quad
 E_{Q_0}|D(S)|
 \le {CR^{3/2}\over\theta_R\ell_R^{3/2}}
 \le {CR^{3/2}\over(\log R)^{11/4}}.
 \quad}
 \tag{DT5}
\]
The sum over scales has no additional logarithmic loss, since \(\sum_{j\ge0}2^{-3j/2}<\infty\).

Every discarded odd edge touches \(D\). Degree at most six therefore gives the samplewise estimate
\[
 0\le M-M_T\le6|D|.
 \tag{DT6}
\]
Define the retained-cost exponent using the **unchanged full compensator**,
\[
 \widetilde X_R=u_RM_T-C_{u_R}^{\infty}(S).
\]
The positive-part function is increasing and one-Lipschitz. It follows exactly that
\[
 0\le (X_R)_+-(\widetilde X_R)_+
       \le u_R(M-M_T)\le6u_R|D|.
\]
Combining with DT5 and bounded SQ height proves
\[
 \boxed{\quad
 0\le E_{Q_0}\!left[
       \mathbf1_A\bigl((X_R)_+-(\widetilde X_R)_+\bigr)\right]
       \le C_L(\log R)^{-7/4}
       \longrightarrow0
       \quad}
 \tag{DT7}
\]
for **every event \(A\)** of the original record. The event may depend on the record and on \(R\); no lower bound on its probability is needed. This is an unconditional weighted estimate, not a statement that the probability of encountering any dense vertex tends to zero.

There is a corresponding bound on a whole geometrically bad class. For a fixed \(\eta>0\), let
\[
 H_R(\eta)=\{S\subset W_R,\ |D(S)|\ge\eta N\}.
\]
Using \((X_R)_+\le3u_RN\) and \(N\mathbf1_{H_R(\eta)}\le|D|/\eta\), one obtains
\[
 \boxed{\quad
 E_{Q_0}\bigl[\mathbf1_{H_R(\eta)}(X_R)_+\bigr]
       \le C_{L,\eta}(\log R)^{-7/4}
       \longrightarrow0.
 \quad}
 \tag{DT8}
\]
No upper or lower mass restriction was used in DT7–DT8. They therefore apply in particular to the small-record event \(N\le b_0/h_R\) from CL9.

## The remaining vertices are sparse at every tested macroscopic subscale

On \(\{S\subset W_R\}\), every retained vertex \(x\in T\) satisfies
\[
 { |S\cap Q_r(x)|\over(2r+1)^3}
       \le8\theta_R=8(\log R)^{-1/4},
 \qquad \ell_R\le r\le c_0R/2.
 \tag{DT9}
\]
Indeed choose a dyadic tested radius \(r_j\) with \(r\le r_j<2r\). Because \(x\notin D_{r_j}\), the count in the larger cube is less than \(\theta_R(2r_j+1)^3\); the ratio of cube volumes is at most eight. The count in DT9 is the mass of the **original \(S\)** near the retained vertex, not merely the smaller mass of \(T\).

The smallest radius is still growing. DT9 is not a bound on fixed-radius local structure and does not itself give an exterior thermal lower response. In particular no comparison between the source laws of \(S\) and \(T\) is available or required here.

## Preserved mass and an additional class with large boundary

The trimming preserves nearly all of the already paid native mass in probability. For every fixed \(a_0,\eta>0\), Markov's inequality and DT5 give
\[
 \begin{aligned}
 &Q_0\left(S\subset W_R,\quad
       N\ge {a_0\over h_R\log R},\quad |D|\ge\eta N\right)\\
 &\hspace{2cm}\le
       {h_R\log R\over a_0\eta}E_{Q_0}|D|
       \le C_{a_0,\eta}(\log R)^{-7/4}
       \longrightarrow0.
 \end{aligned}
 \tag{DT10}
\]
If a localized event at that paid mass has a fixed positive original probability, the same is true after retaining any prescribed fixed fraction of its mass in \(T\), up to an \(o(1)\) probability loss. This does not upgrade the mass scale to \(h_R^{-1}\).

A full boundary proportional to mass does not exclude these dense records.
The explicit forest-cavity family in [native-vacuum-cavity.md](native-vacuum-cavity.md)
has exactly this property, has positive probability at each fixed scale in
the actual infinite source law, and leaves a positive logarithmic effective
exponent. Its native density stays bounded below on almost all of a cube of
side comparable to \(\sqrt R\), so \(|D|/N\to1\) for the present test.
Thus DT8 controls its entire dense class, while its pointwise obstruction
remains valid. No lower bound on that class probability is asserted.

## Relative deletion changes the full score by a vanishing amount

The full compensator can be changed from \(S\) to \(T\) at a controlled
cost. This is the step not supplied by a mass-only heavy-region estimate.
For a lattice subgraph \(B\) and a finite vertex set \(U\), let
\(C_u^B(U)\) be its vacuum compensator, defined by the finite insertion
product and the free limit exactly as in (IT9)–(IT10) of
[the exterior note](native-vacuum-exterior.md). All present couplings are
\(\beta_c\) before attenuation; the graph \(B\) is fixed while its
temperature is varied. The background may have arbitrarily many missing
edges and need not be connected.

The local modulus (IT2) was uniform in such subgraphs. On this bounded-height
branch the global critical bound \(G_c(x)\le C(1+|x|)^{-3/2}\) therefore
gives, by exactly the same finite crossing product,
\[
 0\le C_u^B(U)
 \le 3p_*u|U|+C|\partial_B U|u\log(2/u)
 \le C u\log(2/u)|U|,
 \qquad 0<u\le u_*.
 \tag{SP1}
\]
Here \(p_*=t_c/(1+t_c)\) and \(|\partial_B U|\le6|U|\). This uses
homogeneous full-lattice correlations only as an upper comparator for the
deterministic background. It uses no reflection positivity of a random
deleted domain.

For arbitrary finite \(T\subseteq S\), factor the finite partition ratios
before taking a free limit:
\[
 \frac{Z_H^{\rm ev}}{Z_{H\setminus S}^{\rm ev}}
 =\frac{Z_H^{\rm ev}}{Z_{H\setminus T}^{\rm ev}}
   \frac{Z_{H\setminus T}^{\rm ev}}{Z_{H\setminus S}^{\rm ev}}.
\]
Subtracting the logarithms at the two temperatures and passing at fixed
\(S,T,u\) gives the exact identity and bound
\[
 \boxed{\quad
 C_u^\infty(S)-C_u^\infty(T)
    =C_u^{\mathbb Z^3\setminus T}(S\setminus T),\qquad
 0\le C_u^\infty(S)-C_u^\infty(T)
    \le C u\log(2/u)|S\setminus T|.
 \quad}
 \tag{SP2}
\]
The nonnegative direction follows from the compensator of the fixed
remainder graph. It does not assert subadditivity in the full-lattice
background or monotonicity of sourced component laws.

Apply (SP2) to the actual density deletion (DT4), and define
\[
 Z_R=u_RM_T-C_{u_R}^\infty(T).
 \tag{SP3}
\]
The set \(T\) may be empty or disconnected; set \(C_u(\varnothing)=0\).
No parity source condition is imposed on the retained edges. Pointwise,
\[
 |X_R-Z_R|
 \le u_R(M-M_T)+C_{u_R}^\infty(S)-C_{u_R}^\infty(T)
 \le C u_R\log(2/u_R)|D|.
 \tag{SP4}
\]
This is a comparison of two observables of the original record, not a new
record probability or a new source model. Equations (DT5), \(h_R\asymp
R^{-3/2}\), and \(\log(2/u_R)=O(\log R)\) now prove
\[
 \boxed{\qquad
 E_{Q_0}|X_R-Z_R|
 \le C_L\frac{(\log R)^2}{\theta_R\ell_R^{3/2}}
 \le C_L(\log R)^{-3/4}\longrightarrow0.
 \qquad}
 \tag{SP5}
\]
In particular, on every event \(A\) of the original record,
\[
 \left|E_{Q_0}[\mathbf1_A(X_R)_+]
       -E_{Q_0}[\mathbf1_A(Z_R)_+]\right|
       \le C_L(\log R)^{-3/4}.
 \tag{SP6}
\]
There is no condition on \(Q_0(A)\), and the relative deletion constant is
uniform in the actual sampled shape. The expectations in (SP5) are finite
even if the individual untruncated score means are not: their difference
is controlled by the integrable local density count \(|D|\).

## The remaining moment on a sparse retained set

Let \(\mathcal A_R\) be exactly the event in CL11,
\[
 \mathcal A_R=\{S\subset W_R,\ N\le b_0/h_R,
                       b(S)>\varepsilon N/\log R\},\qquad
 A_R^*=\mathcal A_R\cap\{|D|<N/4\}.
 \tag{SP7}
\]
The source law, the mass cutoff, and the boundary in this definition still
refer to the complete original \(S\). By (DT8), the omitted dense-mass
event costs \(O((\log R)^{-7/4})\) in the original positive score.
Combining with (SP6) gives
\[
 \boxed{\quad
 J_R=E_{Q_0}[\mathbf1_{A_R^*}(Z_R)_+]
           +O_{L,b_0}((\log R)^{-3/4}).
 \quad}
 \tag{SP8}
\]
On \(A_R^*\), \(|T|>3N/4\), and every retained vertex satisfies (DT9)
at every radius between \((\log R)^2\) and \(c_0R/2\). Thus the remaining
compensator is evaluated on a set of vanishing density at all those
radii, while almost all of the current mass in the record has been
retained. The original single native source law has not been replaced.

For the signed version, put
\[
 K_R=E_{Q_0}[\mathbf1_{A_R^*}Z_R],\qquad
 r_R=V_{\beta(u_R)}(f,g)/V_c(f,g).
 \tag{SP9}
\]
The exact likelihood (CL7) for the **full** score \(X_R\) implies
\[
 E_{Q_0}[\mathbf1_A(X_R)_-]
 =r_R E_{Q_{\beta(u_R)}}
       [\mathbf1_A(X_R)_-e^{X_R}]
 \le r_R/e
 \tag{SP10}
\]
for any event \(A\), since \(y e^{-y}\le1/e\) for \(y\ge0\).
The negative-part function is also one-Lipschitz, so (SP5) bounds the
negative part of \(Z_R\) by this quantity plus \(O((\log R)^{-3/4})\).
Consequently
\[
 J_R\le K_R+r_R/e+O_{L,b_0}((\log R)^{-3/4}).
 \tag{SP11}
\]
No likelihood identity is claimed for \(Z_R\) or for a sourced law on
\(T\). The only change of measure in (SP10) uses the actual complete
record and its original source coefficients.

With \(p_R\) and \(\epsilon_R\) from (CL9)–(CL12), the paid consequence is
\[
 p_R\log(p_R/r_R)
 \le K_R+r_R/e+\epsilon_R+O_{L,b_0}((\log R)^{-3/4}).
 \tag{SP12}
\]
For fixed \(0<r_0<p_0<1\), choose the same \(L\) as in CL13 to ensure
\(r_R\le r_0\). The new remaining sufficient test is
\[
 \limsup_R K_R
       <p_0\log(p_0/r_0)-r_0/e.
 \tag{SP13, open}
\]
The right side can be made positive, for example with \(r_0=p_0/4\).
The current estimates do not prove (SP13). Large scale density control
does not yet provide the lower vacuum response needed to compare
\(C_{u_R}^\infty(T)\) to \(u_RM_T\). In particular this reduction gives
neither the target mass upgrade nor a constant collision probability.

All limits follow the same order as CL7: fix the source sector, \(R\),
the finite density test, and \(u_R\), then take free-volume exhaustion.
Only afterward let the selected scales grow. The earlier small-boundary
estimate remains separate: the larger minimum radius here does not
assert inclusion of every record with \(b(S)\le\varepsilon N/\log R\).
The new quantitative claim is the full compensated-score approximation
(SP5), together with its use in (SP8)–(SP12). The existing failure of
mass-only heavy-box pruning to establish enough covariance capacity is
unchanged.

## A subcritical law for the remaining signed estimate

The endpoint rate and controlled temperature transfer in
[native-thermal-score.md, (TS7)–(TS31)](native-thermal-score.md) now give a
further concrete form of the same remaining moment. They prove
\(B_{\beta(s)}\le C\log(2/s)\) on this bounded-height branch and a
nonnegative vacuum heat-loss rate \(D_s^{\mathbb Z^3}(T)\) satisfying
\(C_u(T)=\int_0^u D_s^{\mathbb Z^3}(T)\,ds\). The definition uses a
finite crossing product and absolutely convergent subcritical covariance
sums, not a subtraction of two infinite total occupations.

Fix
\[
 \tau_R=\frac{u_R}{(\log R)^3},\qquad
 v_R=\frac{u_R}{(\log R)^4}<\tau_R.
\]
For definiteness, choose the base law \(\widehat Q_{v_R}\) that first
uses exactly the original critical mark prior
\(\pi_0(a,c)=f(a)g(c)G_c(a,c)/V_c(f,g)\), then samples its ordinary
single current at \(\beta(v_R)\). On the entire class
\(N\le b_0/h_R\), its density relative to \(Q_0\) is
\(1+O((\log R)^{-2})\), uniformly in the record and its marks.
The proof of (TS28) retains the explicit pair ratio
\(G_{\beta(v_R)}(a,c)/G_c(a,c)\); no source normalization is dropped.

Using the same event \(A_R^*\) and deterministic functions \(T,M_T\) of
the complete sampled record, define
\[
 \mathcal K_R=
 u_R E_{\widehat Q_{v_R}}[\mathbf1_{A_R^*}M_T]
 -\int_{\tau_R}^{u_R}
   E_{\widehat Q_{v_R}}
      [\mathbf1_{A_R^*}D_s^{\mathbb Z^3}(T)]\,ds.
 \tag{SP14}
\]
All sampled currents in this formula are at the one base temperature
\(\beta(v_R)\); only the vacuum response rate inside the observable is
evaluated at \(\beta(s)\). The set \(T\) has not become a separately
sampled current component. Since \(|T|\le N\) and \(M_T\le M\), the
origin cutoff and weighted transfer in (TS31) apply directly and give
\[
 |K_R-\mathcal K_R|\le C_{L,b_0}/\log R.
 \tag{SP15}
\]
The expectation cost uses the actual bound
\(E_0[\mathbf1_{\{N\le b_0/h_R\}}C_{u_R}(S)]=O(\log R)\)
from the exact likelihood; using only the worst-case
\(O((\log R)^2)\) bound would not yield (SP15).

Equations (SP12) and (SP15) yield the paid original-law inequality
\[
 p_R\log(p_R/r_R)
 \le \mathcal K_R+r_R/e+\epsilon_R
     +O_{L,b_0}((\log R)^{-3/4}).
 \tag{SP16}
\]
The ratio \(r_R=V_{\beta(u_R)}(f,g)/V_c(f,g)\) is still the upper
attenuation relative to the original critical source. It has not been
replaced by a ratio normalized at \(\beta(v_R)\).
Thus a sufficient remaining inequality, in this specified subcritical
experiment with the original mark prior, is
\[
 \boxed{\qquad
 \limsup_R\mathcal K_R
     <p_0\log(p_0/r_0)-r_0/e,
 \qquad}
 \tag{SP17, open}
\]
with the same fixed \(p_0,r_0,L\) as in (SP13).

This is a controlled change of the averaging law and a paid removal of the
critical temperature endpoint. It does not prove the lower heat loss
needed in (SP17). The outstanding issue is to compare the integrated
response of the sparse actual retained set with its retained native edge
mass to within the displayed constant budget. The known local witnesses
pay only a fixed small fraction and do not perform that comparison.

