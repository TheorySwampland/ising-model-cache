# A dilation band reconstructs finite scale changes without source derivatives

Date: 2026-10-29, America/Los_Angeles. Sixteenth exploration batch.
Starting main: be6c1ea5ccd12b4ccfa116efdbdd802a6073b5f1.
The complete unit entry and original problem were read.
Other units remain read-only. These are exploratory author derivations,
without independent certification or a literature-priority claim.

## 1. New finite-window and amplitude statements

Use the prescribed original critical free nearest-neighbor Ising state.
Keep the actual Gaussian probes and heat mass of GC and BD:
\[
 M_R=\sum_x e^{-|x|^2/(2R^2)}\sigma_x,\qquad
 F(R)=\sum_zG(z)e^{-|z|^2/(4R^2)},\qquad
 g(t)=\log F(e^t),\qquad u(t)=g(t)-\rho t.
 \tag{BR1}
\]
Here the candidate \(\rho\in[3/2,2]\) is not assumed to be a
known limiting exponent. The inherited positive heat representation
gives \(0\le g'\le3\) on the whole real line and a uniform bound
on \(g''\). These are unconditional properties of the actual
two-point function.

Fix a smooth probability density \(\vartheta\), supported in a
fixed interval \(0<\beta_0<\beta_1<\infty\), and positive on
some open interval. Write \(d\nu(\beta)=\vartheta(\beta)d\beta\).
Set
\[
\begin{split}
 a_\beta&=\tfrac12\log[(1+e^{2\beta})/2],&
 d_\beta&=a_\beta-\beta/2=\tfrac12\log\cosh\beta,\\
 e_\beta(t)&=\log\operatorname{Corr}(M_{e^t},M_{e^{t+\beta}})
                         +(3-\rho)d_\beta,&
 q_\beta(t)&=e_\beta(t)-\zeta_\beta(t)
             =u(t+a_\beta)-\tfrac12u(t)-\tfrac12u(t+\beta).
\end{split}
\tag{BR2}
\]
The exact lattice correction \(\zeta_\beta\) is retained.
BD9 supplies a uniform superexponentially small bound
\(Z(T)\) for it on \(t\ge T\ge0\), and an integrable tail
\(\Theta(T)\) for that bound.

For a logarithmic window define
\[
 E_\rho(T,H)=
 \int \sup_{|t-T|\le H}|e_\beta(t)|\,d\nu(\beta).
 \tag{BR3}
\]
The supremum is taken before averaging in \(\beta\).
This order matters because the reconstruction samples slanted
curves \(t-a_\beta\), not only horizontal slices.

For every fixed \(A\ge1\), and
\(T\ge H\ge A+\beta_1+1\), the new finite-window conclusion is
\[
 \boxed{\quad
 \sup_{|s|\le A}
 \left|\log\frac{F(e^{T+s})}{F(e^T)}-\rho s\right|
 \le C_{\nu,A}
 \left[E_\rho(T,H)+Z(T-H)
                    +e^{-c_\nu(H-A-\beta_1)}\right].
 \quad}
 \tag{BR4}
\]
Thus a band of actual correlation values controls every bounded
scale phase with a linear error and an exponentially small
window-end loss. No scale derivative of a correlation is an
input. In particular this avoids the arithmetic inverse and
logarithmic modulus used for GW's single dilation.

Writing the bracket in (BR4), with \(A+1\) in place of \(A\),
as \(\delta\), and taking \(H\ge A+\beta_1+2\), the inherited
heat regularity also gives
\[
 \sup_{|s|\le A}|g'(T+s)-\rho|
          \le C_{\nu,A}\min\{1,\sqrt{\delta}\}
 \quad\hbox{after increasing the fixed constant.}
 \tag{BR5}
\]
The expression on the right is understood with that fixed
constant large enough to cover \(\delta\ge1\).
The finite scale-ratio conclusion (BR4) is stronger than
what one obtains by first applying this derivative bound.

Let \(V_R=\mu M_R^2\) and
\(\mathfrak b(R)=V_R^{-1/2}\), the Gaussian variance normalizer.
The exact Gaussian completion from BD36 yields
\[
 \sup_{|s|\le A}
 \left|\log\frac{\mathfrak b(e^{T+s})}{\mathfrak b(e^T)}
                         +\frac{3+\rho}{2}s\right|
                 \le C_{\nu,A}\delta .
 \tag{BR6}
\]
This is a statement about the variance normalizer, not an
identification with the pressure normalizer.

There is also a derivative-free quantitative amplitude theorem.
Define the actual band error tail
\[
 \mathcal A_\rho(T)=\int d\nu(\beta)\int_T^\infty
                                      |e_\beta(t)|\,dt.
 \tag{BR7}
\]
If \(\mathcal A_\rho(0)<\infty\), then for some
\(A_F\in(0,\infty)\),
\[
\begin{split}
 F(R)&\sim A_FR^\rho,\\
 \left|\log\frac{F(e^T)}{A_Fe^{\rho T}}\right|
 &\le C_\nu\left[
    \mathcal B(T/4)+\sqrt{\mathcal B(T/4)}
          +e^{-c_\nu T}\{1+\mathcal B(0)\}\right],
 \qquad
 \mathcal B(T)=\mathcal A_\rho(T)+\Theta(T).
\end{split}
\tag{BR8}
\]
This has no small smoothing parameter and needs no measured
error derivative. For example, an exponential tail in
logarithmic radius gives a positive power amplitude error
in physical radius. The theorem does not assert absolute
integrability of the unsmoothed exponent drift; BD's
stronger defect-and-derivative criterion retains that role.

Neither the small-window hypothesis nor the integrable
actual error tail is proved here. The new results are
quantitative implications for the original model's
observables, not selection of its exponent or amplitude.

## 2. Adopted band inverse and two different reconstruction inputs

Use convolution on the real logarithmic-radius line, with
\((k*f)(t)=\int k(s)f(t-s)\,ds\). The kernels from BD are
\[
 k_\beta=\mathbf1_{[-a_\beta,0]}
                       -\tfrac12\mathbf1_{[-\beta,0]},
 \qquad
 \ell_\beta=Dk_\beta
       =\delta_{-a_\beta}-\tfrac12\delta_0-\tfrac12\delta_{-\beta}.
 \tag{BR9}
\]
The star denotes reflection. Since \(w=u'\) is bounded,
\(q_\beta=k_\beta*w=\ell_\beta*u\). Define
\[
 h=\int k_\beta^**q_\beta\,d\nu(\beta),\qquad
 Q=\int\ell_\beta^**q_\beta\,d\nu(\beta).
 \tag{BR10}
\]
These are bounded functions. They use only correlation
defects, not their derivatives.

The unchanged BD14--BD26 theorem gives
\[
\begin{gathered}
 A=\int k_\beta^**k_\beta\,d\nu,\qquad
 B=\int\ell_\beta^**\ell_\beta\,d\nu=-D^2A,\qquad
 S=A+B=(I-D^2)A,\\
 \mathscr R*S=\delta_0,\qquad
 \mathscr R=\tfrac23\delta_0+r(t)\,dt,\qquad
 |r(t)|\le C_\nu e^{-c_\nu|t|}.
\end{gathered}
\tag{BR11}
\]
Its proof uses the strictly positive averaged multiplier
and its common zero-free complex strip. That proof is
adopted at its stated scope and is not repeated here.

Let \(K_0(t)=\tfrac12e^{-|t|}\), the integrable fundamental
solution of \(I-D^2\). The identities in (BR11) imply
\[
 \mathscr R*A=K_0,\qquad
 \mathscr R*B=\delta_0-K_0,\qquad
 \mathscr R*h=K_0*u',\qquad
 \mathscr R*Q=u-K_0*u.
 \tag{BR12}
\]
For the first identity, the Fourier multiplier is
\((1+\xi^2)^{-1}\); uniqueness of Fourier transforms of
finite measures gives the claimed kernel. The second follows
by subtracting from \(\mathscr R*S=\delta_0\).
The last two follow from \(h=A*u'\) and \(Q=B*u\).
Although \(u\) need not be bounded, it grows at most linearly.
Every kernel used against it has a finite first absolute
moment, so these convolutions and their associativity are
legitimate. No integrable-drift premise is used.

Subtract the final identity at two times and integrate the
preceding identity. The exact new reconstruction formula is
\[
 \boxed{\quad
 u(t+s)-u(t)
   =\int_t^{t+s}(\mathscr R*h)(v)\,dv
       +(\mathscr R*Q)(t+s)-(\mathscr R*Q)(t).
 \quad}
 \tag{BR13}
\]
The same formula holds for negative \(s\), with the oriented
integral. It recovers actual unsmoothed increments.
BD32 instead differentiated the local correction to recover
the unsmoothed drift in absolute integral norm.

## 3. Finite-window bounds and all scale phases

Because \(|u'|\le3\), the finite kernels give the global bounds
\[
 |q_\beta(t)|\le3\beta_1/2,\qquad
 \|h\|_\infty+\|Q\|_\infty\le C_\nu,\qquad t\in\mathbb R.
 \tag{BR14}
\]
In particular, observations outside a finite window can
be discarded at the exponential cost supplied by
\(\mathscr R\), without an assumption about their behavior.

Both reflected kernels \(k_\beta^*\) and \(\ell_\beta^*\)
have support in \([0,\beta_1]\). For
\(|v-T|\le A\), split the convolution by \(\mathscr R\)
at \(|r|=H-A-\beta_1\). In its inner portion, every input
\(q_\beta(v-r-s)\), \(0\le s\le\beta_1\), lies in
\([T-H,T+H]\). Equations (BR3) and (BR2) bound that portion
by \(C_\nu[E_\rho(T,H)+Z(T-H)]\).
The outer portion is bounded by (BR14) and the exponential
tail. Consequently
\[
 \sup_{|v-T|\le A}
 \left(|(\mathscr R*h)(v)|+|(\mathscr R*Q)(v)|\right)
 \le C_\nu\left[E_\rho(T,H)+Z(T-H)
                       +e^{-c_\nu(H-A-\beta_1)}\right].
 \tag{BR15}
\]
Inserting this in (BR13) proves (BR4).

For (BR5), use the bound on increments of length
\(0<\varepsilon\le1\) at any point of the smaller central
window. The uniform bound \(|u''|\le K\) gives
\[
 |u'(t)|\le C_\nu\delta/\varepsilon+K\varepsilon/2.
\]
Choose \(\varepsilon\) proportional to \(\sqrt\delta\)
when \(\delta\) is small, and use \(|u'|\le3\) otherwise.
This uses known heat regularity, not an observed source
derivative.

The exact variance identity is
\[
 V_R=\pi^{3/2}R^3F(R)e^{\upsilon(\log R)},\qquad
 |\upsilon(t)|\le Ce^{-c e^{2t}},\quad t\ge0.
 \tag{BR16}
\]
Take its logarithm at \(e^{T+s}\) and \(e^T\).
Equation (BR4) and the displayed theta bound prove (BR6).
The conclusion is uniform in all real \(s\) in the
central interval, not only a discrete set of radii.

For instance, if \(H(T)\to\infty\), \(T-H(T)\to\infty\),
and \(E_\rho(T,H(T))\to0\), then \(F\) is regularly
varying with exponent \(\rho\), with the explicit finite
phase modulus above. These actual-model premises remain
unproved.

## 4. An absolute correlation tail pays amplitude without derivatives

Write
\[
 b_\beta(T)=\int_T^\infty |q_\beta(t)|\,dt,\qquad
 \overline b(T)=\int b_\beta(T)\,d\nu(\beta)
                                  \le\mathcal B(T).
 \tag{BR17}
\]
The global identity \(q_\beta'=\ell_\beta*u'\) gives a
uniform Lipschitz constant in \(t\). A one-sided triangular
area estimate then gives, including zero tail values,
\[
 \sup_{t\ge T}|q_\beta(t)|
       \le C_\nu\sqrt{b_\beta(T)},\qquad
 \int\sup_{t\ge T}|q_\beta(t)|\,d\nu(\beta)
       \le C_\nu\sqrt{\overline b(T)}.
 \tag{BR18}
\]
For the first inequality, integrate to the right of any
point on which \(|q_\beta|\) has value \(a>0\);
the Lipschitz bound retains at least \(a/2\) on an
interval of length proportional to \(a\).
The second inequality is Cauchy--Schwarz and uses that
\(\nu\) has total mass one.

Finite kernel support, Fubini and (BR18) imply, for
\(T\ge2\beta_1+2\),
\[
\begin{split}
 \int_T^\infty(|h(t)|+|Q(t)|)\,dt
                             &\le C_\nu\overline b(T-\beta_1),\\
 \sup_{t\ge T}|Q(t)|
                             &\le C_\nu\sqrt{\overline b(T-\beta_1)}.
\end{split}
\tag{BR19}
\]
These statements account for the beta-dependent time shifts
inside \(Q\); a bound only on a horizontal band average
would not suffice for its supremum.

Set \(z=\mathscr R*h\) and \(v=\mathscr R*Q\).
Split their convolutions into inputs above and below \(T/2\).
For the upper inputs use (BR19), and for the lower inputs
use (BR14) and the exponentially decaying density in
\(\mathscr R\). The atom does not connect separated inputs.
This gives
\[
 \int_T^\infty|z(t)|\,dt+|v(T)|
 \le C_\nu\left[
      \overline b(T/4)+\sqrt{\overline b(T/4)}
        +e^{-c_\nu T}\{1+\overline b(0)\}\right].
 \tag{BR20}
\]
The fixed bounded interval between zero and the shifted
kernel supports is included in the constant.
The bounded negative half-line causes only an exponential
tail, because both \(h\) and \(Q\) are globally bounded.

Under \(\mathcal A_\rho(0)<\infty\), \(z\) is integrable
on the positive half-line and \(v(T)\to0\). Equation
(BR13) therefore proves that \(u(T)\) has a finite limit
\(u_\infty\). Moreover,
\[
 |u(T)-u_\infty|
       \le\int_T^\infty|z(t)|\,dt+|v(T)|.
 \tag{BR21}
\]
This proves (BR8) with \(A_F=e^{u_\infty}\). It also
identifies the variance amplitude:
\[
 V_R\sim\pi^{3/2}A_FR^{3+\rho},\qquad
 \mathfrak b(R)\sim(\pi^{3/2}A_F)^{-1/2}
                                      R^{-(3+\rho)/2}.
 \tag{BR22}
\]
The inverse may be signed, but only its total variation
and exponential tail were used.

This proof does not give \(\int|u'|<\infty\). Differentiating
(BR13) gives \(u'=z+v'\), and an integrable \(Q\) does not
by itself pay the absolute integral of \(v'\).
Thus this amplitude theorem and BD's unsmoothed
absolute-drift theorem have different conclusions.

If one separately proves convergence to a positive finite
value of the pressure-normalized Gaussian variance
\(b(a)^2V_{1/a}\), then (BR22) gives a fixed power amplitude
for that same pressure normalizer by taking square roots.
That additional variance limit is not supplied here.
No high-order magnetic-law uniqueness or conformal
covariance follows from (BR22).

## 5. Finite positive-probe data certify the new window premise

The window bound can be stated entirely in terms of finitely
many terminating free-box certificates. This is a new
reconstruction rule applied to the unchanged FG boundary
and source-tail estimates.

Take a time mesh \(t_i\) covering \([T-H,T+H]\) with
maximal gap \(h_t\), and a beta mesh \(\beta_j\) covering
\([\beta_0,\beta_1]\) with maximal gap \(h_\beta\).
Let \(\lambda_j(\beta)\) be the continuous piecewise linear
hat functions for the latter mesh, and use the positive
weights
\[
 \omega_j=\int\lambda_j(\beta)\,d\nu(\beta),\qquad
 \omega_j\ge0,\quad\sum_j\omega_j=1,\qquad
 \widehat E_\rho=
    \sum_j\omega_j\max_i|\widehat e_{ij}|.
 \tag{BR23}
\]
Here \(\widehat e_{ij}\) is a finite-box approximation to
the actual \(e_{\beta_j}(t_i)\), with certified error at
most \(\epsilon\). The maximum is inside the weighted
sum, preserving the order in (BR3).

The heat bounds and exact identity (BR2) give a uniform
bound on both \(\partial_t^2e_\beta(t)\) and
\(\partial_\beta^2e_\beta(t)\) for \(t\ge0\).
For the beta derivative, differentiate \(a_\beta\) in
the displayed identity and use bounded \(u'\), \(u''\)
and the compact-band differentiated theta estimate.
Piecewise linear interpolation in each variable therefore
gives
\[
 E_\rho(T,H)\le
       \widehat E_\rho+\epsilon+C_\nu(h_t^2+h_\beta^2).
 \tag{BR24}
\]
Indeed, interpolate the signed errors first and then use
the triangle inequality. Interpolating their absolute
values directly is unnecessary.

For each grid pair, FG's positive Gaussian truncation and
free/free-ghost variance-gap rule approximate the
correlation at that pair. Their constants are uniform
because \(\beta\) stays in a compact positive interval.
The actual correlation has a uniform positive lower
bound there, so the same statement holds for its
logarithm. For finitely many pairs, use the largest of
their terminating ambient boxes.
The complete source support may be kept inside
\[
 |x|_\infty\le
 C_\nu e^{T+H+\beta_1}\sqrt{\log(C_\nu/\epsilon)}.
 \tag{BR25}
\]
The selected ambient box may be larger; no uniform
numerical convergence rate for that box is asserted.
Its termination is the unchanged critical continuity
input used in FG.

Combining (BR24) with (BR4) certifies every central real
scale phase at a known error. This requires no measured
correlation derivative and no increasingly fine
irrational-rotation net. It does not establish that the
finite observed defects become small along the actual
critical orbit.

## 6. Scope and source record

The new contribution is the derivative-free increment
identity (BR13), its linear finite-window estimate with
an exponential collar loss, the no-smoothing amplitude
tail bound, and the corresponding finite-data rule.

- [Band dilation drift](band-dilation-drift.md), BD7--BD26:
  exact compact-band lattice identity, global heat
  regularity, and the finite inverse measure with
  exponential tail. BD32 and BD4 concern absolute
  unsmoothed drift and are not silently weakened.
- [Gaussian correlation rigidity](gaussian-correlation-rigidity.md)
  and [Gaussian window rigidity](gaussian-window-rigidity.md):
  the earlier one-dilation identities and conditional
  exponent/amplitude conclusions. The present note uses
  more dilation data and obtains a different finite
  quantitative bound.
- [Finite Gaussian correlation certificates](finite-gaussian-correlation-certificates.md),
  FG17--FG32 and its compact-band extension in BD:
  positive source truncation, the exact free/free-ghost
  variance bracket and termination of each finite
  observable certificate.
- [Gaussian renewal drift](gaussian-renewal-drift.md):
  the earlier fixed-smoothed drift and amplitude modulus.
  Its single-ratio small denominators are not used in
  (BR13).

The original critical band defects remain uncontrolled.
The full fixed-power, non-Gaussian conformal-limit
proposition remains open.
