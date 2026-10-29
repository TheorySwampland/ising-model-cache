# Finite Gaussian correlation windows certify the running exponent

Date: 2026-10-28, America/Los_Angeles. Ninth exploration batch,
starting at main cda7b232ea2e2dd6aaf430f2127e4e5f292209d8.
The complete unit entry and repository guide were reread.
Other units remain read-only. These are author derivations,
without independent review or a literature-priority claim.

## 1. Result and remaining premise

The preceding GC theorem shows that convergence of one actual
mixed Gaussian correlation selects radial regular variation.
Its proof uses compactness and bounded harmonic rigidity.
The FG theorem supplies finite free-box certificates for that
correlation. The present note gives a quantitative finite-window
version of the rigidity step.

Keep the original critical Ising state, and write
\[
 F(R)=\sum_zG(z)e^{-|z|^2/(4R^2)},\quad
 g(t)=\log F(e^t),\quad
 \mathcal R(R)=\operatorname{Corr}(M_R,M_{2R}),
 \quad M_R=\sum_xe^{-|x|^2/(2R^2)}\sigma_x.
 \tag{GW1}
\]
Set
\[
 \alpha=\tfrac12\log(5/2),\quad \beta=\log2,\quad
 d=\alpha-\beta/2=\tfrac12\log(5/4)>0,\quad
 c_\rho=\tfrac{3-\rho}{2}\log(4/5).
 \tag{GW2}
\]
For a center \(T\), logarithmic half-width \(H\), and a
candidate \(\rho\in[3/2,2]\), suppose the actual correlations obey
\[
 \sup_{|s|\le H}
 |\log\mathcal R(e^{T+s})-c_\rho|\le E.
 \tag{GW3}
\]
Require \(T-H\ge0\). Let \(Z(a)\) be the explicit upper bound
for the retained Poisson correction in GC13, so that
\(Z(a)\le C e^{-\pi^2e^{2a}}\) for \(a\ge0\), and put
\[
                       \epsilon=E+Z(T-H).
 \tag{GW4}
\]
For every fixed \(A\ge1\), Section 3 gives a fully finite bound
on
\(\sup_{|s|\le A}|g'(T+s)-\rho|\)
in terms of \(\epsilon\), an integer averaging time, and a
finite irrational-rotation net. In particular, for
\(H\ge2A+20\), a coarse consequence is
\[
 \boxed{
 \sup_{|s|\le A}|g'(T+s)-\rho|
 \le
 \frac{C}{\log\!\left(e+
       [H^{-1/2}+\epsilon^{1/6}]^{-1}\right)}.}
 \tag{GW5}
\]
The constant is absolute; increasing it handles errors larger
than a fixed small threshold. The explicit finite bound below
is usually stronger than this deliberately coarse logarithmic
modulus.

Thus a finite correlation window controls both the actual
running heat exponent and all fixed heat-variance ratios in
its central portion. Section 5 replaces the continuum premise
(GW3) by finitely many physical free-box observables, with
paid interpolation and free/wired errors.

No such increasingly accurate windows have been established
for the original model. In particular this result proves
neither an exponent limit nor convergence of the signed
amplitude series. Its contribution is a quantitative implication
that can be applied to finite observations or to future analytic
control of those windows.

## 2. Uniform heat regularity and the exact difference equation

The already proved heat positivity gives
\[
                  0\le g'(t)\le3,\qquad t\in\mathbb R.
 \tag{GW6}
\]
For the actual positive heat posterior, FG9--FG10 state
\[
 E e^{\theta U}\le(1-\theta)^{-3/2},\quad
 g'=2EU,\quad g''=4\operatorname{Var}U-4EU.
 \tag{GW7}
\]
Taking \(\theta=1/2\), the inequality
\(U^2/8\le e^{U/2}\) gives
\(EU^2\le8\,2^{3/2}\), while \(EU\le3/2\).
Consequently the definite bound
\[
                         |g''(t)|\le K,\qquad K=100
 \tag{GW8}
\]
is valid globally. We use this loose constant to make the
finite estimates independent of any unknown critical exponent.

Define the difference operator
\[
 (\mathcal L f)(s)=
 f(s+\alpha)-\tfrac12f(s)-\tfrac12f(s+\beta).
 \tag{GW9}
\]
GC12 retains the exact lattice identity
\[
 \log\mathcal R(e^t)
 =\tfrac32\log(4/5)+(\mathcal Lg)(t)+\zeta(t).
 \tag{GW10}
\]
Since \(\mathcal L(\rho t)=\rho d\), (GW3)--(GW4) imply
\[
 r(s):=(\mathcal Lg)(T+s)-\rho d,\qquad
 |r(s)|\le\epsilon\quad(|s|\le H),\qquad
 |r''(s)|\le2K.
 \tag{GW11}
\]
The bound on \(r''\) follows from (GW8), not from the small
value of the lattice correction.

For \(0<\epsilon\le1\), use a centered difference of radius
\(h=\sqrt{\epsilon/K}\le1\). At points with distance at least
one from the window endpoints,
\[
 |r'(s)|\le\epsilon/h+Kh
                      =2\sqrt{K\epsilon}=:\eta.
 \tag{GW12}
\]
For \(\epsilon=0\), the same conclusion holds with \(\eta=0\)
because \(r\) vanishes on the interval. Thus the bounded,
\(K\)-Lipschitz function
\[
                         u(s)=g'(T+s)
 \tag{GW13}
\]
is approximately harmonic:
\[
 u(s)=\tfrac12u(s-\alpha)
       +\tfrac12u(s+\beta-\alpha)+e(s),\qquad
 e(s)=r'(s-\alpha).
 \tag{GW14}
\]
Where the displayed shifts stay in the interior window,
\(|e(s)|\le\eta\).
For \(\epsilon>1\), the right side of (GW18) below already
exceeds the trivial bound \(|u-\rho|\le3\); its proof therefore
only needs the case \(0\le\epsilon\le1\).

## 3. A finite harmonic estimate with an explicit rotation net

Fix \(A\ge1\), integers \(n,N\ge1\), and assume
\[
                         H\ge A+n+6.
 \tag{GW15}
\]
This margin contains every shift used below, including the
unit margin needed in (GW12). Define
\[
 \Delta_n=\frac6{\sqrt{n+1}}+(2n+1)\eta.
 \tag{GW16}
\]
Let
\[
 \omega_N=
 \sup_{v\in[0,\beta]}
 \min_{\substack{0\le j\le N\\m\in\mathbb Z}}
                         |v-j\alpha-m\beta|.
 \tag{GW17}
\]
This is the covering radius of the finite set
\(\{j\alpha\bmod\beta:0\le j\le N\}\) on the circle of
length \(\beta\). Sorting this finite set makes \(\omega_N\)
one half of its largest circular gap. Its definition uses only
the two known logarithms, not any Ising input.

The explicit finite estimate is
\[
 \boxed{
 \sup_{|s|\le A}|g'(T+s)-\rho|
 \le
 \frac{\epsilon+
       (\alpha+\beta/2)
       [(2N+1)\Delta_n+K\omega_N]}{d}.}
 \tag{GW18}
\]
Only (GW3) and the inherited uniform heat bounds enter it.

### 3.1 Binomial averaging gives two approximate periods

Iterate (GW14) for \(n\) steps. With
\(p_n(k)=2^{-n}\binom nk\),
\[
 u(x)=\sum_{k=0}^np_n(k)u(x-n\alpha+k\beta)
                   +E_n(x),\qquad |E_n(x)|\le n\eta.
 \tag{GW19}
\]
The endpoint \(x\), its shift \(x+\beta\), and the intermediate
positions all remain within the allowed window when
\(|x|\le A+2\beta\), by (GW15).

Compare the two binomial averages at \(x\) and \(x+\beta\).
Extend \(p_n\) by zero outside its support. Unimodality gives
\(\sum_k|p_n(k-1)-p_n(k)|=2\max_kp_n(k)\).
The elementary bound
\(\max_kp_n(k)\le(n+1)^{-1/2}\), together with
\(\|u\|_\infty\le3\), yields
\[
 |u(x+\beta)-u(x)|
 \le\frac6{\sqrt{n+1}}+2n\eta\le\Delta_n.
 \tag{GW20}
\]
Also \((\mathcal Lu)(x)=r'(x)\), so
\[
 |u(x+\alpha)-u(x)|
 \le\tfrac12|u(x+\beta)-u(x)|+\eta
 \le\Delta_n.
 \tag{GW21}
\]
Negative period steps use the same inequalities at their
shifted base points.

### 3.2 The finite orbit controls local oscillation

Fix \(|s|\le A\) and write \(z_j=j\alpha\bmod\beta\in[0,\beta)\).
To move from \(z_j\) to \(z_{j+1}\), add \(\alpha\), then
subtract \(\beta\) if needed. There is at most one subtraction
because \(0<\alpha<\beta\). Equations (GW20)--(GW21) give
\[
                      |u(s+z_j)-u(s)|\le2j\Delta_n.
 \tag{GW22}
\]
All intermediate positions lie within the fixed enlarged
central interval; their location does not grow with \(j\).
Thus \(N\) need not be smaller than the physical window width.

For \(v\in[0,\beta]\), choose an orbit point within circular
distance \(\omega_N\). At most one additional \(\beta\)-step
unwraps it near \(v\). Use the \(K\)-Lipschitz bound (GW8)
for the remaining displacement. This proves
\[
 \sup_{v\in[0,\beta]}|u(s+v)-u(s)|
                 \le(2N+1)\Delta_n+K\omega_N.
 \tag{GW23}
\]
Finally,
\[
 r(s)=\int_0^\alpha u(s+v)\,dv
             -\tfrac12\int_0^\beta u(s+v)\,dv-\rho d.
 \tag{GW24}
\]
Replace each integrand by \(u(s)\), using (GW23).
The coefficient of \(u(s)-\rho\) is exactly \(d>0\).
Together with \(|r(s)|\le\epsilon\), this proves (GW18).

## 4. A coarse modulus using only integer separation

For these particular \(\alpha,\beta\), the rotation net has
the elementary quantitative bound
\[
                       \omega_N\le\frac{16}{\log(N+2)}.
 \tag{GW25}
\]
Here is a proof retaining its weak but sufficient rate.
For an integer \(m\ge1\), the pigeonhole principle applied to
\(0,\alpha,\ldots,m\alpha\) modulo \(\beta\) supplies
integers \(1\le q\le m\), \(0\le p\le q\), such that
\[
 0<|q\alpha-p\beta|\le\beta/m.
 \tag{GW26}
\]
The strict inequality at zero follows from unique prime
factorization. More quantitatively,
\[
 |q\alpha-p\beta|
 =\tfrac12\left|\log\frac{5^q}{2^{q+2p}}\right|
 \ge\frac1{2\,8^q}\ge\frac1{2\,8^m}.
 \tag{GW27}
\]
Indeed the two integers are unequal and each is at most \(8^q\);
the mean value theorem for the logarithm gives the bound.

Put \(a=|q\alpha-p\beta|\). The points \(ja\), with
\(0\le j\le\lfloor\beta/a\rfloor\), cover the circle within
distance at most \(a\). They are, up to reversing orientation,
the orbit points with indices \(jq\). Their largest index is
at most \(3m8^m\). Therefore
\[
             N\ge3m8^m\quad\Longrightarrow\quad
             \omega_N\le\beta/m.
 \tag{GW28}
\]
For \(N\ge62\), choose
\(m=\lfloor\log(N+2)/(2\log8)\rfloor\ge1\).
Then \(3m8^m\le N\), and \(m\) is at least
\(\log(N+2)/(4\log8)\).
This proves (GW25), with room in its constant.
The remaining finite range follows from \(\omega_N\le\beta/2\).

Now take
\[
 n=\left\lfloor\min\{H-A-6,\epsilon^{-1/3}\}\right\rfloor,
 \qquad
 \delta=H^{-1/2}+\epsilon^{1/6},
 \tag{GW29}
\]
interpreting \(\epsilon^{-1/3}=\infty\) when \(\epsilon=0\).
For \(H\ge2A+20\) and sufficiently small \(\epsilon\),
\(n\ge1\) and
\[
                              \Delta_n\le C\delta.
 \tag{GW30}
\]
Choose \(N=\max\{1,\lfloor\delta^{-1/2}\rfloor\}\).
Then the first error in (GW23) is \(O(\sqrt\delta)\), and
(GW25) bounds the second by
\(C/\log(e+\delta^{-1})\).
Equation (GW18) proves (GW5).
Larger \(\epsilon\) or \(\delta\) are covered by
\(|g'-\rho|\le3\) after increasing the constant.

This argument supplies a finite rate without an irrationality
exponent for a ratio of logarithms. It is not a sharp
Diophantine estimate, and sharper computed rotation nets may be
inserted directly in (GW18).

## 5. A finite physical-source certificate for the window premise

Let
\[
 -H=s_0<s_1<\cdots<s_J=H,\qquad
 \max_j(s_{j+1}-s_j)\le h.
 \tag{GW31}
\]
At each radius \(e^{T+s_j}\), use the FG source truncation and
free/wired variance-gap procedure with tolerance \(\nu>0\).
It supplies a finite free-box correlation
\(\widehat{\mathcal R}_j\) satisfying
\[
 |\log\widehat{\mathcal R}_j
             -\log\mathcal R(e^{T+s_j})|\le2\nu.
 \tag{GW32}
\]
The construction is valid at each real radius, not only at
FG's previously chosen sparse schedule. It retains the
positive sum of the two sources as its common variance-gap
envelope and uses uncentered even free-ghost wired moments.

Let
\[
 E_{\rm fin}=
          \max_{0\le j\le J}
          |\log\widehat{\mathcal R}_j-c_\rho|.
 \tag{GW33}
\]
The actual logarithmic correlation has the uniform second
derivative bound \(C_2\) from FG14. The error of its piecewise
linear interpolant is at most \(C_2h^2/8\).
Consequently (GW3) follows with
\[
 \boxed{
 E=E_{\rm fin}+2\nu+C_2h^2/8,\qquad
 \epsilon=E_{\rm fin}+2\nu+C_2h^2/8+Z(T-H).}
 \tag{GW34}
\]
Combining (GW34) with (GW18) is a finite certificate for an
interval containing every running heat exponent in the central
window. The constants \(K,\alpha,\beta,d\) and the rotation
net are model-independent; \(C_2\) and \(Z\) have the explicit
Gaussian-sum majorants recorded in FG and GC.

The finite Ising partition functions are still at the declared
exact critical coupling. Critical uniqueness proves termination
of each finite free/wired test, but provides no complexity
bound for the ambient boxes or numerical enclosure of
\(\beta_c\). No partition functions or correlation plateaux
have been computed in this note.

## 6. Consequences for variance ratios and finite scale averages

Write the right side of (GW18) as \(\mathcal E\).
For \(|s|\le A\), integration gives the exact heat-ratio bounds
\[
 e^{\rho s-|s|\mathcal E}
 \le\frac{F(e^{T+s})}{F(e^T)}
 \le e^{\rho s+|s|\mathcal E}.
 \tag{GW35}
\]
The original Gaussian variance identity is
\[
 V_R=\pi^{3/2}R^3F(R)(1+\varepsilon_{1,R}).
 \tag{GW36}
\]
Its retained Poisson error and differentiated bound therefore give
\[
 \left|\log\frac{V_{e^{T+s}}}{V_{e^T}}-(3+\rho)s\right|
 \le |s|\mathcal E+C e^{-\pi^2e^{2(T-A)}},
 \tag{GW37}
\]
and
\[
 \left|\frac12\frac{d}{dt}\log V_{e^t}
             -\frac{3+\rho}{2}\right|
 \le\tfrac12\mathcal E+
            C e^{-c e^{2(T-A)}}\qquad(|t-T|\le A).
 \tag{GW38}
\]
Thus the same finite experiment controls the running exponent
of the actual Gaussian standard deviation.
This is a variance-normalization statement. It does not assert
that the pressure-normalized variance has a positive limit.

There is also an unconditional long-interval average estimate.
For \(q(t)=g(t)-\rho t\), the exact primitive GC26--GC27 is
\[
 \mathcal H_\rho(t)=
       \int_0^\alpha q(t+s)\,ds
       -\tfrac12\int_0^\beta q(t+s)\,ds,\qquad
 \mathcal H_\rho'=e_\rho-\zeta.
 \tag{GW39}
\]
Since \(|q'|\le3\) for the stated candidate range,
\[
 |\mathcal H_\rho(t)-dq(t)|
                   \le3(\alpha^2/2+\beta^2/4).
 \tag{GW40}
\]
Hence, for \(b>a\ge0\),
\[
 \left|
 d\,[g(b)-g(a)-\rho(b-a)]
             -\int_a^b e_\rho(t)\,dt
 \right|
 \le3(\alpha^2+\beta^2/2)+\int_a^b|\zeta(t)|\,dt.
 \tag{GW41}
\]
This pays an \(O((b-a)^{-1})\) boundary cost for averaged
exponents without a regular-variation premise. The primitive
identity is inherited; (GW40) is its finite boundary bound.
FG6 further replaces the integral by the existing finite
correlation series at its summable error cost.

A signed amplitude integral still requires its own Cauchy
control. Local exponent bounds, even if tending to zero,
do not automatically make their scale integrals converge.
Neither (GW35) nor (GW41) asserts an angular covariance
or a joint magnetic-field limit.

## 7. Provenance and next target

* [gaussian-correlation-rigidity.md](gaussian-correlation-rigidity.md),
  blob aa265e20873da6e6cb680291b5926511c0f2c2e5 at the starting
  snapshot: GC12--GC19's exact mixed convolution and elementary
  binomial harmonic mechanism; GC26--GC31's signed primitive.
  Their qualitative rigidity and amplitude equivalence are
  inherited results.
* [finite-gaussian-correlation-certificates.md](finite-gaussian-correlation-certificates.md),
  blob 6a99ab0a0184ff7b10fb976c4c9b935f2102688e:
  FG9--FG14's heat-posterior moments and differentiated
  Gaussian-sum bounds, and FG17--FG30's finite physical
  source/volume construction. Critical uniqueness and its
  published source remain credited there.
* The bounded harmonic mechanism is classical; see
  Frisch--Hartman--Tamuz--Vahidi Ferdowsi,
  [Choquet--Deny groups and the infinite conjugacy class property](https://tamuz.caltech.edu/papers/choquet.pdf),
  introduction and Section 1.1. The present finite estimate
  is proved directly from binomial averaging, a finite rotation
  net and elementary separation of unequal integers.

The new obligation is not an interpolation step: one must
establish increasingly accurate actual windows, or control
the signed finite-series drift. The note supplies their
quantitative consequences while leaving those intrinsic
critical Ising estimates open.
