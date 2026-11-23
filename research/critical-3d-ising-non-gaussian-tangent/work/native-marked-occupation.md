# A marked occupation tail and finer native deletion

The replica coupling in [native-replica-occupation.md](native-replica-occupation.md)
gives an exponential moment for the mass of the actual native component in
a predetermined region. Here a four-spin insertion retains the cost of
visiting the centre of that region. This distinction matters: summing the
marked tail costs the actual source envelope, of order \(R^{3/2}\), rather
than the number \(R^3\) of possible centres.

The resulting deletion has a negative power of \(\log R\) cost, while its
local mass threshold involves \(\log\log R\). It is used below both in the
original signed-score inequality and in a pointwise bound for the square
kernel on the retained set. No independent augmentation supplies a lower
bound on native mass.

## Source and auxiliary law

Keep the bounded-height SQ branch and the actual separated marks of
[OD1](native-one-sided-deletion.md). Write
\[
 g(z)=(1+|z|_\infty)^{-3/2},\qquad
 G_c(x,y)\le Cg(x-y),\qquad
 G_c(a,c)\asymp h_R\asymp R^{-3/2},\qquad |a-c|_\infty\ge d_0R.
 \tag{MO1}
\]
Let \(W_R\) be the original deterministic guard, of diameter \(O(R)\).
For \(x\in W_R\), put
\[
 w_x=g(a-x)+g(c-x),\qquad
 \sum_{x\in W_R}w_x\le CR^{3/2}.
 \tag{MO2}
\]
The comparison function \(g\) is an upper envelope; it is not a replacement
for the actual source denominator in any change of law.

Let \(Q_0^{ac}\) be the original critical native law, with complete odd
source component \(S\). Fix
\[
 A=Q_r(x),\quad 1\le r\le c_0R,\quad c_0<d_0/16,
 \qquad V_r=r^3\log(2+r).
\]
All balls below are lattice cubes for the infinity norm. The claimed
marked moment is
\[
 \boxed{\quad
 E_{Q_0^{ac}}\!\left[\mathbf1_{\{x\in S\}}
             e^{\varepsilon|S\cap A|}\right]
 \le Cw_x\exp(C\varepsilon^2V_r),
 \qquad 0\le\varepsilon r^{3/2}\le c_*.
 \quad}
 \tag{MO3}
\]
Constants are uniform over the original marks, \(x\in W_R\), and the
tested radii. In particular MO3 can be averaged using exactly the fixed
critical mark prior.

## The four-spin insertion retains the marked visit

Work first in a finite free graph \(H\) containing the source marks and
\(A\). Take two independent Ising copies, and couple \(y_1\) to \(y_2\)
with strength \(\varepsilon\), for \(y\in A\). Denote their partition
ratio by \(R_\varepsilon=\langle\exp(\varepsilon\sum_{y\in A}
\sigma_{y,1}\sigma_{y,2})\rangle_{H}^{\otimes2}\), and their normalized
correlation by \(G_\varepsilon\). Define the unnormalized four-spin
quantity
\[
 H_\varepsilon(x)=
 \left\langle\sigma_{a,1}\sigma_{x,1}\sigma_{x,2}\sigma_{c,2}
     e^{\varepsilon\sum_{y\in A}\sigma_{y,1}\sigma_{y,2}}
 \right\rangle_H^{\otimes2}.
 \tag{MO4}
\]

Expand the exponential, let \(B\) be the set of sites carrying an odd
number of vertical insertions, and switch the two horizontal currents.
Their sources before switching are \(\{a,x\}\triangle B\) and
\(\{c,x\}\triangle B\), whose symmetric difference is \(\{a,c\}\).
In the switched law \(P_H^{ac,\varnothing}\), let \(K\) be the component
of the sources, let \(C_x\) be the component of \(x\), and set
\(m_C=|C\cap A|\). If \(x\in K\), every component must carry an even
number of vertical insertions. If \(x\notin K\), precisely \(K\) and
\(C_x\) must carry an odd number. Summing the insertion counts proves
the exact identity
\[
\begin{aligned}
 {H_\varepsilon(x)\over G_H(a,c)}
 =E_H^{ac,\varnothing}\Big[&
 \mathbf1_{\{x\in K\}}\prod_C\cosh(\varepsilon m_C)\\
 &+\mathbf1_{\{x\notin K\}}
     \sinh(\varepsilon m_K)\sinh(\varepsilon m_{C_x})
     \prod_{C\ne K,C_x}\cosh(\varepsilon m_C)\Big].
\end{aligned}
 \tag{MO5}
\]
Only finitely many factors differ from one. Coincident \(x=a\) or \(x=c\)
are allowed, with the usual cancellation of repeated spins and sources.

The second term is nonnegative. The native odd component of the first
current is contained in \(K\), and \(e^z\le2\cosh z\) for \(z\ge0\).
Consequently
\[
 E_{Q_{H,c}^{ac}}\!\left[
       \mathbf1_{\{x\in S\}}e^{\varepsilon|S\cap A|}\right]
 \le {2H_\varepsilon(x)\over G_H(a,c)}.
 \tag{MO6}
\]
This use of augmentation is an upper comparison for a marked occupation
moment. It does not change the native law on the left.

## Bounding the insertion in the coupled model

Write \(C_A=(G_H(y,z))_{y,z\in A}\). The finite positive-matrix comparison
proved in [the replica note](native-replica-occupation.md) gives
\[
 q:=\varepsilon\sup_z\sum_{y\in A}G_H(z,y)
       \le C\varepsilon r^{3/2},\qquad
 \log R_\varepsilon
       \le -\tfrac12\log\det(I-\varepsilon^2C_A^2)
       \le C\varepsilon^2V_r,
 \tag{MO7}
\]
when \(q\le q_0<1\). The last inequality uses
\(\operatorname{Tr}C_A^2\le CV_r\). It follows directly by shell summation
of \(G_c^2\), including the diagonal.

The same matrix series has a useful endpoint bound. For any two physical
vertices \(b,z\) and either choice of layers,
\[
 G_\varepsilon(b_i,z_j)\le C_{q_0}g(b-z).
 \tag{MO8}
\]
Indeed a term with \(n\) vertical edges contains \(n+1\) horizontal
two-point factors. One has displacement at least \(|b-z|_\infty/(n+1)\).
Bound this factor by \(C(n+1)^{3/2}g(b-z)\), choose its position in
\(n+1\) ways, and sum the two remaining pieces towards their endpoints.
They cost at most \(q^n\). Summing
\(C\sum_{n\ge0}(n+1)^{5/2}q^n\) proves MO8. Vertical edges have zero
physical displacement, so there is no omitted large-\(n\) case.

There are two sharper cross-layer estimates needed for the third Wick
pairing. Since \(x\in A\), positivity and the spectral decomposition of
\(C_A\) give
\[
 G_\varepsilon(x_1,x_2)
 \le \left[\varepsilon C_A^2
                 (I-\varepsilon^2C_A^2)^{-1}\right]_{xx}
 \le C\varepsilon\log(2+r).
 \tag{MO9}
\]
Also at least one source, say \(c\), has distance at least \(d_0R/2\)
from \(x\). It then has distance at least \(d_0R/4\) from every point
of \(A\), so its last horizontal factor is at most \(Ch_R\). The
elementary power-kernel average satisfies
\[
 \sum_{y\in A}G_H(a,y)
       \le C\sum_{y\in Q_r(x)}g(a-y)
       \le Cr^3g(a-x).
\]
An odd number of vertical edges is necessary to connect opposite layers.
Summing the rest of this series therefore proves
\[
 G_\varepsilon(a_1,c_2)
       \le C\varepsilon h_R r^3 w_x.
 \tag{MO10}
\]
If \(a\) is the distant source, reverse the two ends. These estimates
keep the same physical source pair.

Lebowitz's four-spin upper bound in the coupled, zero-field ferromagnet
now gives
\[
\begin{aligned}
 {H_\varepsilon(x)\over R_\varepsilon}
 \le{}&G_\varepsilon(a_1,x_1)G_\varepsilon(x_2,c_2)
       +G_\varepsilon(a_1,x_2)G_\varepsilon(x_1,c_2)\\
       &+G_\varepsilon(a_1,c_2)G_\varepsilon(x_1,x_2).
 \tag{MO11}
\end{aligned}
\]
MO8 bounds each of the first two terms by \(Ch_Rw_x\). MO9–MO10
bound the last one by \(Ch_Rw_x\varepsilon^2V_r\). Absorb
\(1+C\varepsilon^2V_r\) into the exponential in MO7, and apply MO6.

At fixed \(R,r,A\), exhaust the free graphs. For all sufficiently large
graphs the actual denominator \(G_H(a,c)\) is at least a fixed multiple
of \(h_R\). The native complete-record limit is the inherited one;
the random variable in MO6 is bounded by \(e^{\varepsilon|A|}\).
The coupled-spin expressions are finite local perturbations, so their
limits follow from the ordinary finite-spin free-state limit. Thus MO3
holds in the required infinite critical free state. No uniform rate of
volume exhaustion as \(R\to\infty\) is required.

## A rooted tail with its actual source factor

Optimize Markov's inequality in MO3 over
\(0\le\varepsilon\le c_*r^{-3/2}\). There are fixed constants \(c,C>0\)
such that, for every \(n\ge0\),
\[
 \boxed{\quad
 Q_0^{ac}(x\in S,\ |S\cap Q_r(x)|\ge n)
 \le Cw_x\exp\left[-c\min\left\{
       {n^2\over r^3\log(2+r)},\ {n\over r^{3/2}}
                                  \right\}\right].
 \quad}
 \tag{MO12}
\]
In particular, after adjusting fixed constants, the threshold
\[
 a(r,z)=C r^{3/2}\left[\sqrt{\log(2+r)\,z}+z\right]
 \tag{MO13}
\]
has upper tail at most \(Cw_xe^{-z}\), for \(z\ge1\).

The factor \(w_x\) is the essential addition to the unmarked replica
bound. An unweighted union over possible centres would instead require
\(z\) of order \(\log R\). Here summing deleted native vertices costs
\(\sum_xw_x\), exactly the original source-envelope scale in MO2.

## Applying the tail to one-sided deletion

Put \(\ell_R=\log\log(e^e+R)\). Test dyadic radii
\(r_j=2^j\le c_0R\), and take
\[
 z_{R,j}=4\log\log(e^e+R)+2\log(2+j)+z_*,\qquad
 a_j=a(r_j,z_{R,j}).
\]
Define, from the complete original record,
\[
\begin{aligned}
 D_j&=\{x\in S\cap W_R:\ |S\cap Q_{r_j}(x)|\ge a_j\},\\
 D^{\exp}&=\bigcup_jD_j,\qquad T^{\exp}=S\setminus D^{\exp}.
 \tag{MO14}
\end{aligned}
\]
The count inside the cube is the original \(S\), not the clipped or
already pruned set. A threshold exceeding the cube volume simply gives
an empty deletion set.

Sum MO12 over \(x\in W_R\), then over the tested radii. The summable
factor \((2+j)^{-2}\) gives
\[
 \boxed{\qquad
 E_0|D^{\exp}|\le {CR^{3/2}\over(\log R)^4},\qquad
 u_RE_0|D^{\exp}|\le {C_L\over(\log R)^3},
 \qquad u_R=Lh_R\log R.
 \qquad}
 \tag{MO15}
\]
Uniformity in the actual source marks makes this valid under the
unchanged critical prior. These are unconditional bounds, so additional
restrictions on the complete record may be inserted in the left sides.

For a localized record, every retained \(x\in T^{\exp}\) satisfies
\[
 \boxed{\quad
 |S\cap Q_r(x)|\le
 C r^{3/2}\left[
      \sqrt{\log(2+r)\,\ell_R}+\ell_R\right],
 \quad 1\le r\le c_0R/2.
 \quad}
 \tag{MO16}
\]
Use the next larger tested radius and
\(z_{R,j}\le C\ell_R\) to obtain this bound. At the microscopic end,
MO16 becomes a nontrivial density bound already at
\(r=\ell_R^{2/3+\eta}\), for any fixed \(\eta>0\): the density there
is \(O(\ell_R^{-3\eta/2})\). The old OD8 envelope required a scale
growing as a power of \(\log R\).

This change is used in the score, not only in a geometric reformulation.
Let \(E_R=\{S\subset W_R,\ |S|\le b_0/h_R\}\),
\(p_R=Q_0(E_R)\), and retain the same source attenuation ratio \(r_R\)
and temperatures \(v_R,\tau_R,u_R\) as OD12. The exact one-sided
deletion inequality OD2 and MO15, followed by the already justified
thermal cutoff and critical-prior transfer, prove
\[
\begin{aligned}
 p_R\log(p_R/r_R)\le{}&
 u_RE_{\widehat Q_{v_R}}[\mathbf1_{E_R}M_{T^{\exp}}]\\
 &-\int_{\tau_R}^{u_R}
       E_{\widehat Q_{v_R}}[\mathbf1_{E_R}D_s(T^{\exp})]\,ds
       +O_{L,b_0}((\log R)^{-1}).
\end{aligned}
 \tag{MO17}
\]
The remaining error is dominated by TS's temperature operations, rather
than the deletion cost. The event and source ratio still concern the
complete original native component. No law is assigned to the retained
set itself.

For example, for any fixed \(\eta>0\), the entire class on which this
new deletion removes at least \(\eta|S|\) has
\[
 E_0[\mathbf1_{\{S\subset W_R,\ |D^{\exp}|\ge\eta|S|\}}
                         (X_{u_R})_+]
       \le C_{L,\eta}(\log R)^{-3}.
 \tag{MO18}
\]
This is the original positive-score mean of the class, not a claim that
a prescribed shape has small probability after renormalizing its source.

## A square-kernel budget at each retained vertex

MO16 has another direct use in the vacuum overlap problem. Combine its
mass envelope with the deterministic volume bound \(|Q_r|\le Cr^3\).
For each localized retained set,
\[
 \boxed{\quad
 \sup_{x\in T^{\exp}}\sum_{y\in T^{\exp}}G_c(x,y)^2
       \le C\,[1+\log(2+\ell_R)].
 \quad}
 \tag{MO19}
\]
To check this, put \(r_*=\ell_R^{2/3}\). For dyadic \(r\le r_*\),
the volume bound and \(G_c^2\le C(1+r)^{-3}\) cost a constant per
shell, hence \(O(1+\log\ell_R)\). For \(r\ge r_*\), MO16 gives
the summable shell bound
\[
 C r^{-3/2}\left[\sqrt{\ell_R\log(2+r)}+\ell_R\right].
\]
The sum is bounded at its lower endpoint; the remaining macroscopic
separations cost at most \(CR^{-3}|T^{\exp}|\le C\), even using only
\(|T^{\exp}|\le |W_R|=O(R^3)\). The diagonal is bounded separately.

In particular, VL7 now gives, conditional on this retained native set,
\[
 E_{\phi_s}\sum_{\{x,y\}\subset T^{\exp}}
        \mathbf1_{\{A_x\cap A_y\ne\varnothing\}}
       \le C|T^{\exp}|[1+\log(2+\ell_R)],
       \qquad s>0.
 \tag{MO20}
\]
This keeps the full independent vacuum exterior. It is a pointwise
geometric improvement over charging the overlap solely to the actual
event mass and its source-envelope entropy. It does not by itself
establish that a single-vertex or blockwise cycle certificate has
enough strength to compensate the retained native edge mass.

## Remaining strength and physical scope

MO3 and MO12 are new marked, native occupation estimates obtained from
a positive auxiliary Ising coupling. MO15–MO20 actually apply them:
the original signed-score deletion error improves, the retained native
mass envelope begins at a much shorter scale, and its independent-vacuum
overlap budget falls to \(O(1+\log\log\log R)\) per retained vertex.

None of these upper bounds supplies the missing lower thermal strength
in MO17. In particular, a small square-kernel row sum is not a theorem
that the full blockwise destroyed-cycle credit equals the native edge
mass. The remaining set may be disconnected after deletion, just as in
OD; the comparison deliberately uses only \(T\subseteq S\).

The two Ising replicas are an auxiliary device for an upper bound under
the original exact-critical source law. The physical sources, their
positive normalized weights, and the fixed positive near/far ratio are
unchanged. No self-similar limit or OPE spectrum is assumed. The required
nonvanishing Wick deficit, the target native mass upgrade, and SP17
remain open.
