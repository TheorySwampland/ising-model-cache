# Synchronizing infrared exponents, fixed amplitudes and all real scales

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: 6a41cfee1244e2ca767db896370cc0484056e14f.
The complete [ENTRY.md](../ENTRY.md) was read.
Status: author derivations from the stated ICC/IHS/SW inputs;
not independent review, formal certification or a priority claim.

[ICC](infrared-certificate-compatibility.md) synchronized separate
infrared candidates while assuming a common exponent. This note
allows each certified model to have its own fixed exponent.

There are two different normalization questions. Candidate-law
synchronization already forces exponent convergence, because an
actual all-radius infrared limit has exact dilation covariance.
A fixed microscopic amplitude needs more information: an exponent
error is multiplied by \(\log R\) when the models are compared
at radius \(R\).

Two overlap radii quantify this effect exactly. Their logarithmic
separation determines an explicit extrapolation factor. Summability
of the factor times the overlap error supplies a common exponent,
a finite nonzero amplitude, and a fixed pure-power all-real-mesh
Ising limit. The same weighted tail pays the diagonal factor
\(R^{\Delta_j-\Delta_\infty}\); it is not inferred from exponent
convergence alone.

A counterexample below uses homogeneous Gaussian tempered fields.
Its exponents and normalized candidates converge, and its
unweighted two-scale overlap errors are summable, but its
amplitudes oscillate. It retains Gaussian envelopes and the
hardening comparison of the stated strength. It is an obstruction
to an abstract inference, not a counterexample to the Gibbs problem.

The actual homogeneous infrared certificates remain unconstructed.

## 1. Separate fixed exponents and the law-only input

Use the actual homogeneous quartic critical free states, in
original spin units, and the specified critical free Ising state.
For a source radius \(R\), write
\[
 U_{R,j}(f)=R^{-3}\sum_x\phi_xf(x/R),\qquad
 U_{R,I}(f)=R^{-3}\sum_x\sigma_xf(x/R).
\]
Suppose the certified hardnesses and exponents satisfy
\[
 g_j\uparrow\infty,\qquad
 \Delta_j\in[\Delta_-,\Delta_+]\Subset(1/2,1),\qquad
 c_j>0,\quad L_j\ge1.
 \tag{IES1}
\]
The positive lower gap \(\Delta_->1/2\) is explicit. Without it,
the argument need not produce an exponent strictly above \(1/2\).

Fix the usual nonnegative reference bump \(f_0\), at least one
on \([-2,2]^3\). Assume separate random tempered distributions
\(\Theta_j\), normalized at that bump, and the uniform law estimate
\[
 \boxed{
 E\Theta_j(f_0)^2=1,\qquad
 d_{\rm BL}\bigl(\mathcal L(c_jR^{\Delta_j}U_{R,j}^{F}),
                         \mathcal L(\Theta_j^{F})\bigr)
      \le C_F\rho(L_j/R),\quad R\ge L_j.}
 \tag{IES2}
\]
It holds for every fixed finite real Schwartz family \(F\).
The constants do not depend on \(j,R\).
The modulus is nondecreasing, positive for positive arguments,
and tends to zero at zero. Each \(c_j,\Delta_j\) is fixed for its
own model. No common exponent, amplitude limit or common candidate
is assumed.

### Dilation covariance is already forced by the input

For \(\lambda>0\), set \(D_\lambda f(x)=f(x/\lambda)\).
The finite lattice sources obey
\[
 c_j(\lambda R)^{\Delta_j}U_{\lambda R,j}(f)
   =\lambda^{\Delta_j-3}
                 c_jR^{\Delta_j}U_{R,j}(D_\lambda f).
\]
Let \(R\to\infty\) at fixed \(j,\lambda\), applying IES2 to
the relevant finite family. Thus, jointly for all fixed tests,
\[
 \boxed{
 \Theta_j^F\ \stackrel{\rm law}=
       \lambda^{\Delta_j-3}\Theta_j^{D_\lambda F},
 \qquad
 E\Theta_j(D_\lambda f_0)^2
                       =\lambda^{2(3-\Delta_j)}.}
 \tag{IES3}
\]
The second identity follows after the Gaussian envelope below
has supplied moment convergence. This is dilation covariance,
not an assertion of the other conformal transformations.

The unit-bump convention gives a common candidate tail bound.
As in ICC4, transfer that bound at sufficiently small \(L_j/R\),
use the actual positive-source GHS inequality and Paley--Zygmund,
then use the positive cube-source argument. It gives
\[
 \|c_jR^{\Delta_j}U_{R,j}(f)\|_{\psi_2}
       +\|\Theta_j(f)\|_{\psi_2}\le CP(f),
 \quad
 P(f)=\sum_{z\in\mathbb Z^3}
          \sup_{x\in z+[0,1]^3}|f(x)|,
 \tag{IES4}
\]
for \(L_j/R\le u_0\), with common \(u_0,C\).
The proof does not need a bound on the amplitudes or a common
exponent. It also gives common Hermite-space tightness.

Each fixed model has arbitrarily large radii in IES2.
The fixed-model test IHS8 therefore forces \(\Delta_j\le3/4\)
for every actual instance of these hypotheses. This restriction
is inherited; no inference from a moving-hardness diagonal is used.

## 2. One radius controls an affine logarithmic normalization

Put
\[
 s_j=3-2\Delta_j,\qquad G_j=c_j^2g_j,\qquad
 h_j(R)=\left(\frac{R^{s_j}}{G_j}\right)^{1/6},\qquad
 D_j(R)=h_j(R)+m(\rho(L_j/R)),
 \quad m(u)=u\log(e/u).
 \tag{IES5}
\]
Use \(m\) at small arguments, with \(m(0)=0\).
The effective hardness \(G_j\) retains the input amplitude.

At a good scale, where \(L_j/R\le u_0\) and
\(R^{s_j}/G_j\le v_0\), ICC's susceptibility bootstrap and
SW21 give
\[
 \begin{split}
 &\|c_jR^{\Delta_j}(U_{R,j}-U_{R,I})\|
                         _{L^2(\mathcal H_q^*)}
                \le C_qh_j(R),\qquad q\ge7/2,\\
 &u_j(R):=c_jR^{\Delta_j}q_R,\quad
 q_R=(EU_{R,I}(f_0)^2)^{1/2}>0,\qquad
 |u_j(R)-1|\le CD_j(R).
 \end{split}
 \tag{IES6}
\]
Indeed IES4 bounds the soft susceptibility by
\(CR^{s_j}/c_j^2\). SW's minimum-susceptibility parameter
is therefore at most \(CR^{s_j}/G_j\). The variance-ratio
comparison is paid before converting the reference-normalized
coupling. The exponent range in IES1 makes all fixed changes
of radius uniform.

Let \(Y_R=U_{R,I}/q_R\), and write
\(a_j=\log c_j\), \(t=\log R\). Shrink the good-scale
thresholds once so that \(u_j(R)\in[1/2,3/2]\).
Exactly as in ICC9--ICC11, a simultaneous good scale for \(j,k\)
then gives
\[
 \boxed{\begin{split}
 |a_j-a_k+(\Delta_j-\Delta_k)t|
                &\le C[D_j(R)+D_k(R)],\\
 d_{\rm BL}(\mathcal L(\Theta_j^F),\mathcal L(Y_R^F))
                &\le C_FD_j(R),\\
 d_{\rm BL}(\mathcal L(\Theta_j^F),\mathcal L(\Theta_k^F))
                &\le C_F[D_j(R)+D_k(R)].
 \end{split}}
 \tag{IES7}
\]
The first bound is a bound on an affine function at \(t\).
It is not a separate bound on its intercept and slope.

## 3. Two radii and the exact logarithmic extrapolation factor

For consecutive indices choose two simultaneous good scales
\(1<R_j^-<R_j^+\). Set
\[
 t_j^\pm=\log R_j^\pm,\qquad
 w_j=t_j^+-t_j^->0,\qquad
 \lambda_j=\frac{t_j^++t_j^-}{w_j}\ge1 .
 \tag{IES8}
\]
The cost is
\[
 \epsilon_j
   =\max_{\varsigma\in\{-,+\}}
        \{D_j(R_j^\varsigma)+D_{j+1}(R_j^\varsigma)\}.
 \tag{IES9}
\]
All statements below concern the eventual small-cost regime.

Let \(b_j(t)=a_{j+1}-a_j+(\Delta_{j+1}-\Delta_j)t\).
The first inequality in IES7 bounds its absolute value
by \(C\epsilon_j\) at both endpoints. Linear interpolation gives
\[
 \boxed{
 |\Delta_{j+1}-\Delta_j|\le\frac{2C\epsilon_j}{w_j},
 \qquad
 |a_{j+1}-a_j|\le C\lambda_j\epsilon_j.}
 \tag{IES10}
\]
More generally,
\[
 \boxed{\quad
 \sup_{0\le t\le t_j^+}|b_j(t)|
                         \le C\lambda_j\epsilon_j.\quad}
 \tag{IES11}
\]
For \(t\in[t_j^-,t_j^+]\) the interpolation coefficients
are nonnegative and sum to one. For \(0\le t<t_j^-\),
their absolute sum is
\((t_j^++t_j^--2t)/w_j\le\lambda_j\).
This proves both assertions.

Thus two radii separated by a fixed multiplicative factor can
have a large amplitude-extrapolation cost: \(w_j\) is fixed
while \(t_j^\pm\) increase. A power-sized separation in radius
can keep this factor bounded.

### Candidate synchronization itself already identifies an exponent

Suppose only \(\sum_j\epsilon_j<\infty\), and set
\(E_j=\sum_{n\ge j}\epsilon_n\).
IES7, the common Gaussian envelopes and Hermite tightness
give one random tempered distribution \(\Theta_\infty\), with
\[
 \begin{split}
 d_{\rm BL}(\mathcal L(\Theta_j^F),
                    \mathcal L(\Theta_\infty^F))
                           &\le C_FE_j,\\
 |\Delta_j-\Delta_\infty|
                           &\le C\,m(E_j),\qquad
 \Delta_\infty\in[\Delta_-,3/4].
 \end{split}
 \tag{IES12}
\]
To obtain the second statement, fix \(\lambda=2\) and use
the second moment of \(D_2f_0\). By IES3 it equals
\(2^{2(3-\Delta_j)}\). IHS14 converts the first bound for
that test to a variance error \(O(m(E_j))\).
The variances stay in a fixed positive compact interval,
so taking their logarithms identifies \(\Delta_\infty\).
The common limit has dilation covariance with that exponent,
by IES3 and convergence of the parameters and finite test laws.

This already rules out an arbitrary independent limiting
exponent. It still does not identify a fixed amplitude.
Nor does \(m(E_j)\to0\) imply \(m(E_{j(R)})\log R\to0\).

## 4. A weighted overlap theorem for a fixed pure-power limit

Assume in addition that \(R_j^+\) increase strictly to infinity
and that
\[
 \boxed{\qquad
 \sum_j\lambda_j\epsilon_j<\infty,\qquad
 A_j=\sum_{n\ge j}\lambda_n\epsilon_n .
 \qquad}
 \tag{IES13}
\]
Then IES10 shows that \(a_j\to a_\infty\in\mathbb R\), hence
\(c_j\to c_\infty=e^{a_\infty}\in(0,\infty)\).
The exponent is the \(\Delta_\infty\) identified in IES12.
The direct slope estimate also gives
\[
 |\Delta_j-\Delta_\infty|
       \le2C\sum_{n\ge j}\epsilon_n/w_n.
\]
Most importantly, IES11 yields the simultaneous bound
\[
 \boxed{
 \sup_{0\le t\le t_j^+}
 |a_\infty-a_j+(\Delta_\infty-\Delta_j)t|
                  \le CA_j.}
 \tag{IES14}
\]
For every \(n\ge j\), monotonicity of the upper radii gives
\(t\le t_j^+\le t_n^+\). Sum IES11 over that tail.
The convergent intercept and slope series justify the limit.
This pays the exact normalization factor at all the radii
where model \(j\) will be used.

Choose an increasing, all-real-radius selection by
\[
 j(R)=j\quad\hbox{when}\quad R_{j-1}^+\le R<R_j^+ .
 \tag{IES15}
\]
Finitely many initial radii are immaterial.
For such \(R\), monotonicity of the two error terms gives
\[
 h_j(R)\le h_j(R_j^+)\le\epsilon_j,\qquad
 m(\rho(L_j/R))
    \le m(\rho(L_j/R_{j-1}^+))\le\epsilon_{j-1}.
 \tag{IES16}
\]
Here the lower endpoint is a good scale for indices \(j-1,j\).
In particular \(L_j/R\to0\) and \(R^{s_j}/G_j\to0\)
uniformly in each selected band. No ordered-onset premise
is required beyond the existence of the ordered good
overlap radii.

Define the original fixed-normalization Ising fields
\(\Phi_{R,I}=c_\infty R^{\Delta_\infty}U_{R,I}\).
By IES14 the ratio between this normalization and the
\(j\)-th certificate's normalization is \(e^{O(A_j)}\).
The actual SW coupling, the infrared certificate and
candidate synchronization therefore give
\[
 \boxed{
 d_{\rm BL}(\mathcal L(\Phi_{R,I}^F),
                       \mathcal L(\Theta_\infty^F))
 \le C_F[\epsilon_{j-1}+\epsilon_j+A_j],
 \quad R_{j-1}^+\le R<R_j^+.}
 \tag{IES17}
\]
The Ising fields in this display have common Gaussian
Schwartz-source envelopes, because their normalization
ratio to the good \(j\)-th field is bounded and tends to one.
The associated Hermite-space tightness promotes the
cylinder conclusion to \(\mathcal S'\) convergence
on every real mesh, without subsequence extraction.

Let \(\delta_j=\epsilon_{j-1}+\epsilon_j+A_j\).
The IHS analytic conversion, applied once to IES17, gives
for each fixed finite source family, complex radius \(H\),
and monomial \(p\) of degree \(k\),
\[
 \begin{split}
 \sup_{\|z\|_1\le H}
 |Ee^{z\cdot\Phi_{R,I}^F}-Ee^{z\cdot\Theta_\infty^F}|
     &\le C_{F,H}\delta_j
          e^{C_{F,H}\sqrt{\log(e/\delta_j)}},\\
 |Ep(\Phi_{R,I}^F)-Ep(\Theta_\infty^F)|
     &\le C_{F,k}\delta_j[\log(e/\delta_j)]^{k/2}.
 \end{split}
 \tag{IES18}
\]
All fixed entire-source derivatives follow by Cauchy's
formula on a slightly enlarged polydisc.
There is no need to sum these larger analytic costs
over separate overlap edges.

This is a conditional fixed-power bridge from different
exponents, amplitudes and candidate laws. IES2 and IES13
are unproved for the actual model family. Non-Gaussianity,
the remaining OS requirements, off-diagonal regularity,
two-point normalization and full Möbius covariance still
need their own established inputs.

## 5. A usable window geometry and its cost

If the overlap interval has a common logarithmic aspect ratio,
for example
\[
 t_j^-\le\vartheta t_j^+,\qquad 0\le\vartheta<1,
 \quad\hbox{then}\quad
 \lambda_j\le\frac{1+\vartheta}{1-\vartheta}.
 \tag{IES19}
\]
In that case ordinary summability of the two-endpoint errors
is enough for the fixed amplitude as well as the exponent.
The condition concerns powers of radius, not a merely fixed
ratio \(R_j^+/R_j^-\).

Here is an explicit construction when
\(\rho(u)\le Cu^\omega\), \(\omega>0\).
For each adjacent pair put
\[
 L_j^*=\max(L_j,L_{j+1}),\qquad
 H_j=\min\{G_j^{1/s_j},G_{j+1}^{1/s_{j+1}}\},\qquad
 \xi_j=L_j^*/H_j .
\]
Choose any fixed \(0<\theta<1/2\), and set
\[
 \begin{gathered}
 R_j^-=H_j^\theta(L_j^*)^{1-\theta},\qquad
 R_j^+=H_j^{1-\theta}(L_j^*)^\theta,\\
 \lambda_j
   =\frac{\log H_j+\log L_j^*}
            {(1-2\theta)(\log H_j-\log L_j^*)},\\
 \epsilon_j\le C\left[
       \xi_j^{\theta s_{\min}/6}
       +\xi_j^{\theta\omega}\log(e/\xi_j)\right],
 \qquad s_{\min}=3-2\Delta_+>1.
 \end{gathered}
 \tag{IES20}
\]
These estimates hold for sufficiently small \(\xi_j\).
The hardening term is largest at the upper endpoint;
the infrared term is largest at the lower endpoint.
At both endpoints the relative distance from the
corresponding bad boundary is a power \(\xi_j^\theta\).
This proves the displayed estimate directly.

If the computed \(R_j^+\) are increasing to infinity
and the right side times the displayed \(\lambda_j\)
is summable, IES13 applies. Their monotonicity is an
explicit check: \(g_j\uparrow\infty\) alone does not
make \(G_j^{1/s_j}\) monotone before normalization is
synchronized.

If \(L_j^*\le H_j^\vartheta\) for one \(\vartheta<1\),
the factors \(\lambda_j\) are uniformly bounded.
This supplies a concrete sufficient power separation
between the certified infrared onset and hardness scale.
It is not claimed to be necessary or optimal. One may
optimize the choice of the two good radii directly in
IES8--IES9.

## 6. Summable unweighted errors do not pay the amplitude

We now give an abstract comparison family that preserves
the candidates' dilation covariance. It is not a family
of Gibbs measures and imports no continuum existence
claim into the Ising problem.

### A common Gaussian coupling of homogeneous candidates

For \(\delta\) in a fixed compact subinterval of \((1/2,3/4)\),
let \(W(dk)\) be Gaussian white noise in Fourier space,
with the reality convention for real test functions.
Define centered real Gaussian tempered distributions by
\[
 \Theta_\delta(f)
   =N_\delta^{-1/2}
       \int_{\mathbb R^3}\widehat f(k)
                     |k|^{\delta-3/2}W(dk),\qquad
 N_\delta=\int|\widehat f_0(k)|^2|k|^{2\delta-3}\,dk .
 \tag{IES21}
\]
Harmless Fourier constants cancel in the normalization.
The integral defining \(N_\delta\) is finite and positive,
with bounded derivatives on a compact parameter interval.
The candidates have unit variance at \(f_0\), and Fourier
rescaling proves exactly IES3 with exponent \(\delta\).

For every fixed finite Schwartz family their Gaussian
envelopes are uniform. They also have a common coupling
satisfying
\(\|\Theta_\delta-\Theta_{\delta'}\|_{L^2(\mathcal H_q^*)}
 \le C_q|\delta-\delta'|\), \(q\ge7/2\).
Here are the required summability facts.
The squared dual norm of \(e^{ik\cdot x}\) in
\(\mathcal H_q^*\) is at most \(C_q(1+|k|)^{-4}\);
write the dual functional as
\(\langle x\rangle^{-q}e^{ik\cdot x}\) in \(H^{-2}\)
and use its Fourier convolution.
All derivatives of \(\langle x\rangle^{-q}\) are integrable
when \(q>3\), which supplies that bound.
The parameter derivative of the Fourier multiplier costs
\(1+|\log|k||\), and
\[
 \int |k|^{2\delta-3}(1+|\log|k||)^2
                           (1+|k|)^{-4}\,dk<\infty
\]
uniformly on compact subsets of \(0<\delta<2\).
The Hilbert-valued Gaussian isometry proves the claimed
coupling and existence as random tempered distributions.
Also the covariance is bounded by
\(C(\|f\|_1^2+\|f\|_2^2)\le CP(f)^2\), by splitting
the Fourier integral at \(|k|=1\).
Thus this construction has the same type of common
Schwartz-source Gaussian envelope.

### Oscillating intercepts hidden by a distant overlap

Fix \(0<\alpha\le1/100\), and, for \(j\ge1\), put
\[
 t_j=2^j,\qquad a_j=\alpha\sin(\log(j+2)),\qquad
 c_j=e^{a_j},\qquad \Delta_1=5/8,\qquad
 \Delta_{j+1}=\Delta_j-\frac{a_{j+1}-a_j}{t_j}.
 \tag{IES22}
\]
Since \(|a_{j+1}-a_j|\le\alpha/(j+2)\),
the exponent series is absolutely convergent and stays
inside \((3/5,13/20)\). Write its limit as
\(\Delta_\infty\), set \(s_j=3-2\Delta_j\), and let
\(\Theta_j=\Theta_{\Delta_j}\) in the common coupling above.
The candidates converge, are homogeneous, and have
unit reference-bump variance. The amplitudes are bounded
above and away from zero but do not converge.

Define
\[
 T_j=e^{t_j},\qquad b_j=\frac1{(j+2)t_j},\qquad
 g_j=c_j^{-2}T_j^{s_j}b_j^{-6},\qquad
 L_{j+1}=T_jb_j^{1/\omega}.
 \tag{IES23}
\]
Set \(T_0=L_1=1\) for the finite initial part.
The \(g_j\) increase to infinity; directly,
\(\log g_{j+1}-\log g_j
 =s_jt_j+2(a_{j+1}-a_j)+6\log(b_j/b_{j+1})>0\).
The \(L_j\) increase eventually and
\(T_{j-2}<L_j<T_{j-1}\). Discard finitely many indices
to ensure these statements and \(L_j\ge1\).

For \(T_{k-1}\le R<T_k\), define the abstract hard field
and the \(j\)-th soft field by
\[
 H_R=c_k^{-1}R^{-\Delta_k}\Theta_k,\qquad
 S_{R,j}=
 \begin{cases}
 H_R,&R<T_{j-1},\\
 c_j^{-1}R^{-\Delta_j}\Theta_j,&R\ge T_{j-1}.
 \end{cases}
 \tag{IES24}
\]
These play the role of the unnormalized density fields \(U_R\),
not of actual microscopic spin configurations.
All comparisons use the common Gaussian coupling.

For \(R\ge T_{j-1}\), the normalized soft field is
exactly its candidate. If \(L_j\le R<T_{j-1}\), write
\(d=t_{j-1}-\log R\). Then the hard field lies in band
\(j-1\), and its normalized amplitude discrepancy is
\[
 a_j-a_{j-1}+(\Delta_j-\Delta_{j-1})\log R
             =\frac{a_j-a_{j-1}}{t_{j-1}}d.
\]
The exponent difference is \(O(b_{j-1})\). Consequently
the common coupling gives an \(L^2(\mathcal H_q^*)\)
error at most \(Cb_{j-1}(1+d)\), after enlarging constants.
Since \(d\le\omega^{-1}\log(1/b_{j-1})\),
and \((1+d)\le C_\omega e^{\omega d}\), this proves
\[
 d_{\rm BL}\bigl(\mathcal L(c_jR^{\Delta_j}S_{R,j}^{F}),
                           \mathcal L(\Theta_j^F)\bigr)
               \le C_F(L_j/R)^\omega,\qquad R\ge L_j .
 \tag{IES25}
\]
The normalized soft fields have common Gaussian envelopes
throughout this certified range.

The abstract hardening estimate has the same strength as
IES6:
\[
 \boxed{
 \|c_jR^{\Delta_j}(S_{R,j}-H_R)\|_{L^2(\mathcal H_q^*)}
       \le C_q
            \left(\frac{R^{s_j}}{c_j^2g_j}\right)^{1/6}
                 \quad\hbox{for every }R\ge1.}
 \tag{IES26}
\]
For \(R<T_j\), the fields agree exactly.
For \(R\ge T_j\), put \(d=\log R-t_j\) and let \(k>j\)
be its band. Their logarithmic amplitude ratio is
\[
 a_j-a_k+(\Delta_j-\Delta_k)\log R
       =\sum_{n=j}^{k-1}(a_{n+1}-a_n)
                              (\log R/t_n-1).
\]
Its absolute value is at most \(2\alpha b_jd\), while
\(|\Delta_j-\Delta_k|\le2\alpha b_j\).
The coupled field difference is thus at most
\(C_qb_j(1+d)e^{C b_jd}\).
The right side of IES26 is exactly
\(b_j e^{s_jd/6}\). Since the \(s_j\) are bounded below
and \(b_j\to0\), a common constant bounds the former
by the latter. Finitely many starting indices may again
be discarded.

Choose the two overlap radii
\(R_j^\pm=T_je^{\pm1/2}\).
For the common power modulus \(\rho(u)=u^\omega\),
the costs IES5 and IES9 satisfy
\[
 \epsilon_j\le Cb_j\log(e/b_j)=O(2^{-j}),\qquad
 \sum_j\epsilon_j<\infty,\qquad
 \lambda_j=2t_j.
 \tag{IES27}
\]
The adjacent hardening and infrared errors at both
endpoints tend to zero, and the upper radii are ordered.
In fact the modulus term for index \(j+1\) makes
\(\epsilon_j\asymp b_j\log(e/b_j)\), so
\(\sum_j\lambda_j\epsilon_j=\infty\).
Thus the weighted hypothesis is absent although the
unweighted one holds.

For \(T_{k-1}\le R<T_k\), the exponent tail satisfies
\(|\Delta_\infty-\Delta_k|\log R\le2\alpha/(k+2)\).
Hence, for any fixed \(c>0\),
\[
 cR^{\Delta_\infty}H_R
              =c\,e^{-a_k+o(1)}\Theta_k.
 \tag{IES28}
\]
The candidates converge to a nonzero Gaussian field,
but \(a_k=\alpha\sin(\log(k+2))\) has distinct
subsequential limits. The fixed-amplitude hard laws
therefore fail to converge. Choosing another fixed
exponent gives either a zero limit or a non-tight
reference bump, not a nonzero normalized full limit.

This counterexample has candidate dilation covariance,
a common power infrared modulus, common Gaussian
envelopes, the full Hilbert-space hardening comparison,
convergent exponents, ordered overlap coverage, and
summable unweighted two-scale costs. Those conditions
alone do not imply a finite nonzero fixed amplitude.
Additional structure of the actual Gibbs models could
still pay the missing constraint.

### The factor is sharp for the two-value information

For a single interval \(0<t^-<t^+\), take an affine
function \(b\) with \(b(t^-)=\epsilon\) and
\(b(t^+)=-\epsilon\). Then
\[
 |b(0)|=\epsilon\,\frac{t^++t^-}{t^+-t^-},
 \qquad |b'|=\frac{2\epsilon}{t^+-t^-}.
 \tag{IES29}
\]
Thus the extrapolation factor and slope denominator
in IES10 cannot be reduced using only those two
endpoint error bounds. Centering at a moving radius
would estimate a running amplitude; it would not
supply the fixed microscopic amplitude in the target.

## 7. Research consequence and remaining obligations

The new sufficient interface permits different model-wise
exponents, amplitudes and candidate laws. Full candidate-law
synchronization supplies the exponent through dilation
covariance. Quantitative two-scale overlaps with IES13
add a fixed nonzero amplitude and control its conversion
on every real mesh, including the exponent-times-log-radius
term.

The theorem does not construct IES2, pay its weighted
overlap budgets, or establish the target's non-Gaussian
and full conformal properties. The exponent interval's
strict lower gap is an explicit hypothesis; IHS supplies
only its upper restriction. The Gaussian examples isolate
an information deficit in the interface and make no
claim about a failure of physical universality.

### Sources and read scope

- [ENTRY.md](../ENTRY.md) was read in full.
- [ICC](infrared-certificate-compatibility.md) was read
  in full. Its law-only Gaussian bootstrap, amplitude-sensitive
  SW comparison and candidate-law tightness are retained.
  The common-exponent assumption is the part relaxed here.
- [IHS](infrared-hardening-selection.md), Sections 3--5,
  were read directly for the law-to-moment/entire conversion.
  Its fixed-model upper restriction on \(\Delta\) is adopted
  with its recorded premise, without re-auditing that proof.
- [SW](susceptibility-adaptive-window.md), SW20--SW30,
  were read for the full-field coupling, source envelopes
  and susceptibility bootstrap.
- The exact dilation identity, affine overlap accounting,
  weighted tail theorem, radius selection and Gaussian
  counterexample are derived in this note. No new external
  infrared existence, mixing or boundary theorem is imported.

