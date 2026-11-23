# Ordinary-field mixture of the frozen remote perturbation

Status: a new uniform bound pays the magnetization term in the
Hubbard--Stratonovich representation of the native directional response.
An exact three-spin readout test shows that this term has both signs even
for the native exit law and a uniform starting measure. The test does
not give a negative native directional response, and the critical lower
bound remains open.

## 1. The mixture uses the field partition function as a weight

Keep the unperturbed zero-field ferromagnetic Ising law, the same positive
remote source \(M\), and the frozen coefficients of \(U,U_{\rm out}\) from
[quadratic-tilt-response, (Q12)](quadratic-tilt-response.md). In particular
\[
v=\langle M^2\rangle_0,\qquad
\langle UM\rangle_0=\langle U_{\rm out}M\rangle_0=1,\qquad
R_U=U-U_{\rm out},\quad \langle R_UM\rangle_0=0.
\tag{F1}
\]
For an ordinary field \(hM\), write
\[
L(h)=\langle e^{hM}\rangle_0,\qquad
\langle A\rangle^{h}=\frac{\langle Ae^{hM}\rangle_0}{L(h)},\qquad
m_X(h)=\langle X\rangle^{h},
\]
\[
C_h(X,Y)=\operatorname{Cov}^{h}(X,Y),\qquad
D_h(X,Y)=C_0(X,Y)-C_h(X,Y).
\tag{F2}
\]
These ordinary fields do not redefine any source coefficient or exit
probability. For \(s>0\), let \(\gamma_s\) be the centered Gaussian law
of variance \(s\), and set
\[
Z_s=\langle e^{sM^2/2}\rangle_0,
\qquad
\nu_s(dh)=Z_s^{-1}L(h)\gamma_s(dh).
\tag{F3}
\]
The Gaussian identity \(\int e^{hM}\gamma_s(dh)=e^{sM^2/2}\) proves
\[
\langle A\rangle_s=\int\langle A\rangle^h\,\nu_s(dh).
\tag{F4}
\]
The factor \(L(h)\) in (F3) is essential: mixing ordinary-field laws
against the unweighted Gaussian measure would give a different spin law.
The measure \(\nu_s\) is even. Covariances are even in \(h\), and the
magnetizations are odd, so every integrand below can equivalently be
integrated over the positive field ray with the folded measure.

For frozen linear sources, the law of total covariance gives
\[
G_{XY}(s)-G_{XY}(0)
=\int\bigl[-D_h(X,Y)+m_X(h)m_Y(h)\bigr]\,\nu_s(dh).
\tag{F5}
\]
Put \(\lambda=sv<1\), \(a_s=s/(1-\lambda)\), and keep the Gaussian
comparison defect \(E_s\) of (Q8). Equation (F5) yields
\[
\begin{split}
E_s(X,Y)={}&\int D_h(X,Y)\,\nu_s(dh)\\
&+\bigl[a_s-\mathbb E_{\nu_s}h^2\bigr]F_XF_Y\\
&+\int\bigl[h^2F_XF_Y-m_X(h)m_Y(h)\bigr]\,\nu_s(dh).
\end{split}
\tag{F6}
\]
For nonnegative sources \(X,Y\), all three terms in (F6) are
nonnegative. The required facts are proved below; no matrix positivity
of \(D_h\) is assumed.

In the native direction, the middle rank-one term vanishes exactly.
The response \(\mathcal T_\lambda=E_s(R_U,U)/s\) therefore satisfies
\[
\boxed{\qquad
\mathcal T_\lambda
=\frac1s\int D_h(R_U,U)\,\nu_s(dh)
-\frac1s\int m_{R_U}(h)m_U(h)\,\nu_s(dh).
\qquad}
\tag{F7}
\]
This is the covariance-suppression versus magnetization-gain split for
the actual frozen native direction.

## 2. The magnetization term has a scale-independent paid bound

For positive \(X,Y\) and \(h\ge0\), GHS makes \(C_h(X,Y)\)
nonincreasing in \(h\); DSS bounds it by \(C_0(X,Y)\). See
[Ding--Song--Sun, Corollary 1.3 and Remark 1.4](https://arxiv.org/pdf/2107.09243).
In particular
\[
0\le m_X(h)\le hF_X,
\qquad 0\le m_M(h)\le hv,
\qquad 1\le L(h)\le e^{vh^2/2}.
\tag{F8}
\]
For the last upper bound integrate
\((\log L)'=m_M\) from zero. There is also a useful lower bound for
each positive-source magnetization. Spin-flip symmetry and the
nonnegative zero-field moments in GKS give
\[
\langle X\sinh(hM)\rangle_0
=hF_X+\sum_{k\ge1}\frac{h^{2k+1}}{(2k+1)!}
\langle XM^{2k+1}\rangle_0\ge hF_X.
\]
Together with (F8), this proves
\[
\boxed{\qquad hF_Xe^{-vh^2/2}\le m_X(h)\le hF_X.
\qquad}
\tag{F9}
\]
All series here are justified directly for finite sources, whose spin
observables are bounded.

The mixture moments have the uniform bound
\[
\mathbb E_{\nu_s}h^{2k}
\le(2k-1)!!\left(\frac{s}{1-\lambda}\right)^k,
\qquad k\ge1.
\tag{F10}
\]
Indeed the logarithmic derivative of its density is
\(-h/s+m_M(h)\). Integration by parts, followed by (F8), gives
\[
\mathbb E_{\nu_s}h^{2k}
=s(2k-1)\mathbb E_{\nu_s}h^{2k-2}
+s\mathbb E_{\nu_s}[h^{2k-1}m_M(h)]
\le s(2k-1)\mathbb E_{\nu_s}h^{2k-2}
+\lambda\mathbb E_{\nu_s}h^{2k}.
\]
The tails justify the integration by parts, and induction proves (F10).
For \(k=1\) one also has the exact identity
\[
\mathbb E_{\nu_s}h^2=s+s^2\langle M^2\rangle_s\le a_s.
\tag{F11}
\]
It follows either by another Gaussian integration by parts or by using
the Gaussian conditional law \(h\mid\sigma\sim N(sM,s)\) of the joint
measure underlying (F4).

GKS under the positive field also gives
\(\langle XY\rangle^h\ge\langle XY\rangle_0\). Hence
\[
0\le D_h(X,Y)\le m_X(h)m_Y(h)\le h^2F_XF_Y.
\tag{F12}
\]
Equations (F8), (F11), and (F12) prove the three asserted signs in (F6).
They concern positive sources separately, not their signed difference.

Now both \(U\) and \(U_{\rm out}\) have gain one. Equation (F9) puts
their magnetizations in the same interval
\([he^{-vh^2/2},h]\), so
\[
|m_{R_U}(h)m_U(h)|
\le h^2(1-e^{-vh^2/2})\le\tfrac12vh^4.
\]
Apply (F10) with \(k=2\) in (F7). This proves the new paid estimate
\[
\boxed{\quad
\left|\mathcal T_\lambda-
\frac1s\int D_h(R_U,U)\,\nu_s(dh)\right|
\le\frac{3\lambda}{2(1-\lambda)^2}.
\quad}
\tag{F13}
\]
Its constant is independent of the source scale, the killed-domain
size, the coefficients of its exit source, and the volume. In
particular no \(O(r^2)\) occupation budget appears. The estimate passes
to the free thermodynamic limit at each fixed finite-source scale.
At fixed \(\lambda>0\), its right side is an explicit constant, not an
\(o_R(1)\) term.

## 3. An exact test with the native law and three readout spins

The two-spin equal-weight readout is inadequate for testing the last
term of (F7): if \(M=\sigma_a+\sigma_b\), then \(M^3=4M\), and
\(m_X(h)/F_X\) is the same function of \(h\) for every linear source.
Thus \(m_{R_U}\equiv0\) in that special case.

For a nondegenerate test use the same twelve-site induced
nearest-neighbor graph as [residual-sign](residual-sign.md):
\(i=3u+v\) labels \((u,v,0)\), \(0\le u,v\le2\), and sites
\(9,10,11\) are \((3,1,0),(2,1,1),(2,1,-1)\). Set
\(\tanh\beta=1/5\), take the killed domain \(\Omega=\{6,7\}\), and
start with \(\mu_6=\mu_7=1/2\). For each specified readout compute the
native walk and freeze it at the base law:
\[
P(x,z)=\frac{F_z}{\sum_{w\sim x}F_w},\quad
\nu_6=\frac{1+P(7,6)}{2[1-P(6,7)P(7,6)]},\quad
\nu_7=\frac{1+P(6,7)}{2[1-P(6,7)P(7,6)]},
\]
\[
\omega_z=\sum_{x=6,7}\nu_xP(x,z){\bf1}_{\{z\notin\Omega\}},
\quad U=\frac{\sigma_6}{2F_6}+\frac{\sigma_7}{2F_7},
\quad U_{\rm out}=\sum_z\frac{\omega_z}{F_z}\sigma_z.
\tag{F14}
\]
No arbitrary comparator replaces this exit source.
The exit support here is \(\{3,4,8,9,10,11\}\). The second readout
below includes site \(4\), so it overlaps that exit support. Such
overlap is allowed in the field-mixture identities and in this frozen
native-walk algebra. These tests are not far-separated buffer
certificates for the target macroscopic geometry.

For \(M=\sigma_a+\sigma_b+\sigma_c\), set
\[
C_2=\langle\sigma_a\sigma_b+\sigma_a\sigma_c+
\sigma_b\sigma_c\rangle_0,\qquad
H_R=\langle R_U\sigma_a\sigma_b\sigma_c\rangle_0.
\]
Expanding \(\prod_{j\in\{a,b,c\}}(1+u\sigma_j)\), with
\(u=\tanh h\), and using the zero initial gain gives the exact all-field
formula
\[
\boxed{\qquad m_{R_U}(h)=\frac{u^3H_R}{1+u^2C_2}.
\qquad}
\tag{F15}
\]
Two exact rational enumerations give opposite signs:

| Readout support | \(H_R\) |
|---|---:|
| \(\{0,1,2\}\) | \(-194367729600/4050982850274787\) |
| \(\{2,4,5\}\) | \(9930077712000/436896434862655741\) |

In the second case, for example, the genuine positive field
\(h=\operatorname{atanh}(1/5)\) gives
\[
m_{R_U}(h)=
\frac{581075047447200}{3260558093379999795083}>0.
\tag{F16}
\]
Therefore the implication
\[
F_U=F_{U_{\rm out}},\quad h\ge0,
\quad\hbox{native uniform starting law}
\quad\Longrightarrow\quad
m_U(h)\le m_{U_{\rm out}}(h)
\]
is false. The first row reverses the strict ordering. Since \(m_U(h)>0\)
for every \(h>0\) and the mixture density is positive, the integrated
magnetization correction
\(-s^{-1}\int m_{R_U}m_U\,d\nu_s\) itself has opposite strict signs
in these two examples, for every \(s>0\). This sign assertion does not
use numerical quadrature of the mixture.

The complete native response remains positive in both certificates.
For the first and second readouts, respectively,
\[
N_0=\frac{4049357242854003840}{39954843852260224181}>0,
\qquad
N_0=\frac{681700725780659968320}{6353784852207602441363}>0.
\tag{F17}
\]
This also determines its finite-tilt sign exactly. With three equal
weights, \(M^2\) takes only the values \(1,9\). If
\(p_*=P_0(|M|=3)=(v-1)/8\) and \(d=e^{4s}-1\), then
\[
s\mathcal T_\lambda
=\langle R_UU\rangle_0-\langle R_UU\rangle_s
=\frac{d}{4(1+dp_*)}\,N_0>0.
\tag{F18}
\]
For \(e^{4s}=11/10\), all spin weights in this test are rational and
\(\lambda=sv<9/40<1/4\). The proof uses
\(\log(11/10)<1/10\), not the false identification of \(s\) with a
rational number. The exact finite changes in (F18) are
\[
\frac{17771616599575509352800}{7270360330237187544396133},
\qquad
\frac{598362812053974287192880}{231487443520479579746178179}.
\]
Thus these examples refute dropping the magnetization correction on
sign grounds; they do not refute a nonnegative or strictly positive
full native response. A targeted finite-graph search did not produce
a negative native \(\mathcal T_\lambda\), and supplies no theorem about
its sign.

The graph, its two-site starting window, and its three-site far source
do not satisfy the critical three-dimensional bulk geometry or the
positive normalized-weight acceptance condition. They are exact tests
of an asserted consequence of GHS plus the native construction. No
finite-graph sign is transferred to the infinite-volume critical state.

## 4. The remaining field-ray comparison

After (F13), GHS still supplies only the two separate monotonicities
\[
D_h(U,U)\ge0,\qquad D_h(U_{\rm out},U)\ge0.
\]
The required integral contains their difference. No ordering between
these different positive-source pairs has been proved. A lower bound
for that signed difference must also pay the explicit (F13) error,
or retain the exact magnetization term in (F7). Fixed \(\lambda\) does
not make this error disappear as \(R\) grows.

The direct physical acceptance test uses the exact \(\mathcal T_\lambda\)
and does not require an additive threshold. The separate
[tilt--Binder transfer, (BT22) and (BT27)](tilt-binder-transfer.md) proves
\[
B_R(g)\ge c\rho^{9/2}
\overline{(\mathcal T_{\lambda,\tau})_+},
\qquad 0<\lambda\le1/4,
\]
on the critical SQ windows. Thus a uniform positive floor for the
exact native response on unbounded scales would suffice. The error in
(F13) is a budget for discarding one term of the field representation;
it is not an error in that direct physical transfer.

The finite-volume identities do not single out a temperature; the
infinite-volume application here stays in the zero-field free state at
or below \(\beta_c\). Exact criticality enters when the SQ and physical-weight
lemmas make a native positive directional response relevant on
arbitrarily large three-dimensional windows. This note keeps the
original readout fixed during the near comparison and claims no
iteration after simultaneously dilating that readout.

Run `uv run python script/verify_field_mixture.py` for the rational
certificate. It checks the ordinary-field covariance split, the native
exit law, the all-field numerator (F15), and the finite quadratic law.
The analytic Gaussian mixture identity and the uniform bound (F13)
are proved above; no numerical integration is used as a proof.
