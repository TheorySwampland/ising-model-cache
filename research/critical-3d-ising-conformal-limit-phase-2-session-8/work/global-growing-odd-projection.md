# Growing physical odd observations over the full hardness family

Date: 2026-10-29, America/Los_Angeles. Fifteenth exploration batch.
Starting main: 72fac8dfd3ce22046613bbb7708529c565556f4f.
Status: author derivations using the inherited input package below;
not independently reviewed or formally certified. No priority claim.
The root guide and the complete unit ENTRY were read.

## 1. What changes beyond the preceding growing-window theorem

Session 7's new [QCM12--QCM13][QCM] recovers an individual
current on the **positive real generating-function cube**.
Its vacuum generating function is bounded below by the vacuum
zero atom there. This avoids the shrinking complex-polydisc
exponent in our preceding [GWR4--GWR5][GWR].
The count dimension now costs an exponential prefactor, without
dividing the accuracy exponent by that dimension.

We adopt that information step and [CIP]'s normalized compact
family. The new consequences here concern arbitrary physical
odd functions, including functions of all spins in a growing
box, rather than QCM's bond marks:

* the endpoint error is \(e^{C_aD_L}(\log\log N)^{-a}\),
  every \(a<1/2\), where \(D_L=O(L^3)\);
* a common spin-flip influence envelope pays complete fields
  and full source experiments on boxes of radius
  \(c(\log\log\log R)^{1/3}\);
* weighted quasilocal physical observations now have explicit
  field/source rates; a common weighted influence envelope
  permits every positive localization weight;
* a GKS bridge and localization interpolation lower the
  sufficient uniform endpoint condition from \(s>13\)
  to \(s>2\).

All comparisons use the same actual critical prior and its
own variance. Uniformity includes the interacting pure-quartic
endpoint in normalized spin units and original Ising at the
hard endpoint. It does not compare different macroscopic
critical priors or establish spatial renormalization closure.

## 2. The normalized family and the adopted input package

For \(g>0\), put \(\alpha(g)=\min(g^{1/4},1)\) and
\(z_x=\alpha(g)\phi_x\). Use the compact parameter set
\(\mathcal K=[0,\infty]\). The actual critical models are
\[
 \begin{array}{c|c|c}
 g&\widehat\rho_g(dz)&\lambda_g\\ \hline
 0&Z_0^{-1}e^{-z^4}\,dz&\kappa_0\\
 0<g\le1&Z_g^{-1}e^{-z^4+2\sqrt g\,z^2}\,dz
                         &\beta_c(g)/\sqrt g\\
 1\le g<\infty&Z_g^{-1}e^{-g(z^2-1)^2}\,dz&\beta_c(g)\\
 \infty&(\delta_{-1}+\delta_1)/2&\beta_c^I .
 \end{array}
 \tag{GOP1}
\]
Here \(\widehat\mu_g\) is the corresponding critical free
state, \(\widehat G_g(y)=\widehat\mu_g(z_0z_y)\), and
\(I_g\) is its one-ended physical current law.
The point zero is a critical interacting pure-quartic model;
it is not a Gaussian or zero-interaction endpoint.

[CIP1--CIP17 and CIP35--CIP37][CIP] supplies:

1. a common corridor \(0<\lambda_-\le\lambda_g\le\lambda_+<\infty\),
   positive lower prior first and second absolute moments,
   and fixed-source radial moments of every fixed order;
2. source-count and vacuum budgets, for every fixed \(k,t\),
   \[
   \sup_{\substack{g\in\mathcal K\\ |A|\le2k}}
       E_{\mathsf P_g^A}e^{t\sum_{e\in F}n_e}
       \le e^{B_k(t)|F|},\qquad
   \inf_g\mathsf P_g^0(n_F=0)\ge e^{-A_*|F|};
   \tag{GOP2}
   \]
3. the complete-current splitting error
   \(C(\log\log N)^{-1/2}\), with intermediate endpoints
   between \(c(\log N)^{1/4}\) and \(2N^{1/8}\), and
   weight error \(CN^{-1/8}\log N\);
4. common source-free single-edge response bounds, the
   infrared bound, the coarse lower correlation bound,
   and the relative neighbor-gradient estimate from UQR5.

The source count in GOP2 is fixed; source positions and the
tested edge locations are unrestricted. The constants are
common before taking any limits. These are adopted author
derivations, including CIP's extension of the tracked
reflected-current proof to the normalized pure-quartic endpoint.
No conclusion about complete marks is used to obtain this
input package.

The exact current is unchanged by the spin-unit transformation:
the source weight acquires \(\alpha^{|A|}\), which cancels
with its normalizer. Likewise the normalized physical field is
unchanged because its numerator and variance square root both
acquire \(\alpha\). Physical endpoint coefficients themselves
have units; these are kept below.

## 3. Real-cube inversion with every strict accuracy exponent

Let \(P,Q,R\) be laws on \(\mathbb N_0^d\), with the
linear-volume exponential moment bounds in GOP2 for \(P,Q\)
and \(R(0)\ge e^{-A_*d}\). Write their generating functions
as \(p,q,r\), and set
\(\epsilon=\|P*R-Q*R\|_{\rm TV}\).
For every \(u\in[0,1]^d\),
\[
 r(u)\ge R(0),\qquad
 |p(u)-q(u)|\le2e^{A_*d}\epsilon .
\]
Apply GWR3, whose total-degree coefficient bound is
\(4^d14^m\), with any fixed \(0<\theta<1\). It uses a
fixed exponential moment order depending on \(\theta\);
GOP2 supplies that order. Thus
\[
 \boxed{\quad
 \|P-Q\|_{\rm TV}\le
          \min\{1,e^{C_\theta(d+1)}\epsilon^\theta\}.
 \quad}
 \tag{GOP3}
\]
If the displayed generating-function discrepancy exceeds
one, enlarge \(C_\theta\) and use the trivial bound.
At \(\epsilon=0\), GWR3 or coefficient uniqueness gives
equality of the laws.

This is QCM's positive-real-cube argument with GWR3's
arbitrary strict exponent; QCM13 states the choice \(1/2\).
It is not a new zero-free complex-analytic assertion.
The availability of every fixed exponential count moment
is essential when \(\theta\) approaches one.

Let \(F,J\) lie in the incident edge sets of boxes \(B_L\)
about the two endpoints, and put \(d=|F|+|J|\).
Assume \(N\ge N_0\) and
\(L+2\le c(\log N)^{1/4}\). Keep the endpoint laws
convolved throughout the splitting comparison, exactly
as GWR7 and QCM20. The source-free window replacements
have total error at most
\[
 q_{N,d}\le e^{C(d+1)}(\log N)^{-c_0}.
\]
This follows by summing the single-edge response estimate
before GWR3. Its constant has no additional diameter cost.
The actual two-window vacuum is compared with the product
vacuum before the final inversion. GOP3 is applied once.
Its splitting contribution has exponent \(\theta/2\);
the remaining terms are powers of \(\log N\) or \(N\)
with exponential-volume prefactors. Hence, for every
\(0<a<1/2\),
\[
 \boxed{\begin{split}
 &\sup_{\substack{g\in\mathcal K\\|y|_\infty\ge N}}
 \|\mathsf P_g^{0y}|_{F,J+y}
                   -I_g|_F\otimes I_g|_J\|_{\rm TV}\\
 &\hspace{35mm}\le
       \min\{1,e^{C_a(d+1)}(\log\log N)^{-a}\}.
 \end{split}}
 \tag{GOP4}
\]
The same estimate holds for one endpoint window.
Choose \(\theta>2a\); absorbing the faster terms then
proves the stated exponent. This derives the strict
exponent version of QCM37 rather than assigning it
without its moment cost.

The complete incident stars permit the exact same-\(g\)
radial/FK kernels. Those Markov kernels contract TV.
GOP4 therefore also compares the complete local
count/radial/FK records with their corresponding product
IIC records. It does not compare continuous radial laws
to the Ising point mass across parameters.

Write \(T_N=\log\log\log N\) for sufficiently large \(N\).
GOP4 has budget \(\exp[C_a(d+1)-aT_N]\), so a sufficiently
small common multiple of \(T_N\) tested edges is allowed.
This replaces GWR's condition \(d^2\lesssim T_N\).

## 4. Physical insertions, including a linear radial envelope

Put \(D_L=1+2|D(B_L)|\le1+12|B_L|\). Consider real
measurable odd observables \(O,P\) on \(B_L\), with
\[
 |O(z)|\le M\left(1+\sum_{u\in B_L}\vartheta_u|z_u|\right),
 \qquad \vartheta_u\ge0,\quad\sum_u\vartheta_u\le1 ,
 \tag{GOP5}
\]
and the analogous bound for \(P\), possibly with different
weights. Bounded observables of norm at most \(M\) are
included. All choices inside this envelope class are
allowed independently at each \(g,L\).

Use the exact radial Walsh mark CI19. For each odd Walsh
set choose its \(0/1\) T-join in a spanning tree of \(B_L\).
It uses at most \(|B_L|-1\) edges and degree at most six.
The downward moment ratios and \(\lambda_-^{-1}\) bound
its count multiplier by
\[
                  e^{CD_L}\prod_{e\ {\rm used}}n_e .
\]
For bounded \(O\), this is GWR10 with the normalized
common constants. GOP5 has the same exponential-volume
cost. Here is the additional radial step.

Every radial Walsh coefficient is bounded by the
right side of GOP5. For \(q\ge1\), convexity bounds its
deleted-kernel \(q\)-th moment by a fixed multiple of
\[
 M^q\left[1+\sum_u\vartheta_u
                  K_{B,n}(|z_u|^q)\right].
\]
The deleted radial exponent at every vertex is at most
the physical source exponent. Radial moment log-convexity
therefore dominates this increasing test by the actual
source radial kernel. Cauchy--Schwarz separates its
single-site \(2q\)-th moment from the polynomial count
multiplier. GOP2 and the uniform source radial moment
bound pay both factors. Summing the weights costs at most
one, and the at most \(2^{|B_L|}\) Walsh terms cost
another \(e^{CD_L}\).

Consequently, for every fixed \(q<\infty\),
\[
 \boxed{\quad
 \|\tau_O\|_{L^q(\mathsf P_g^{0y})}
       +\|\tau_O\|_{L^q(I_g)}
                \le M e^{C_qD_L}.
 \quad}
 \tag{GOP6}
\]
The estimate also holds under any further fixed external
source packet. Products of two endpoint marks have the
same form with the sum of their window volumes.
This argument controls a fixed linear radial envelope;
it does not assert a uniform bound for arbitrary growing
subquartic exponential envelopes.

Define \(\widehat\ell_g(O)=E_{I_g}\tau_O\). The current
identities CI20 and CI22 apply unchanged in normalized
units, including the pure-quartic endpoint. Hölder for
the difference of the laws, GOP4, and GOP6 give, for every
\(a<1/2\),
\[
 \boxed{\begin{split}
 \left|\frac{\widehat\mu_g(O_0z_y)}
                    {\widehat G_g(y)}-\widehat\ell_g(O)\right|
   &\le M e^{C_aD_L}(\log\log N)^{-a},\\
 \left|\frac{\widehat\mu_g(O_0P_y)}
                    {\widehat G_g(y)}
          -\widehat\ell_g(O)\widehat\ell_g(P)\right|
   &\le M^2e^{C_aD_L}(\log\log N)^{-a},
             \qquad |y|_\infty\ge N .
 \end{split}}
 \tag{GOP7}
\]
Choose the count exponent strictly larger than \(a\)
and then a fixed sufficiently high Hölder order. All
constants remain common in \(g,O,P\). This is the
physical insertion step beyond the bounded bond marks
of QCM.

If \(D_L\le c_aT_N\), with a sufficiently small constant,
the right sides are at most \(CM^2e^{-c'_aT_N}\).
Thus the general physical observation radius is
\(L\le c_a' T_N^{1/3}\), instead of GWR's \(T_N^{1/6}\).
For finite \(g>0\), if \(F(\phi)=O(\alpha(g)\phi)\), its
original-unit endpoint coefficient is
\(\ell_g(F)=\alpha(g)\widehat\ell_g(O)\).
No missing unit factor is absorbed into a constant.

## 5. Growing arrays with complete field and source control

At each \(g,R,x\), let \(O_{g,R,x}\) be an odd function
on \(B_{L_R}\). Suppose that at each \(g,R\) there are
common nonnegative relative-coordinate arrays \(a_u,b_u\)
such that
\[
 |O_{g,R,x}(z)-O_{g,R,x}(z^{[u]})|
       \le2(a_u+b_u|z_u|),\qquad
 \sum_u(a_u+b_u)\le M .
 \tag{GOP8}
\]
Here \(z^{[u]}\) flips the sign at \(u\); the arrays have
support in \(B_{L_R}\), may depend on \(g,R\), and must
work for every site \(x\). There is no stationarity or
regularity condition on the chosen observable array.
Oddness gives GOP5 with a changed constant. The common
array condition is stronger than unrelated bounds on
each row sum and is retained for the convolution estimate.

Let \(f_0\) be the fixed positive reference bump and put
\[
 V_{R,g}=\widehat\mu_g\left(\sum_x f_0(x/R)z_x\right)^2,
 \qquad
 Z_{R,g}=V_{R,g}^{-1/2}\sum_x
  [O_{g,R,x}(\tau_xz)-\widehat\ell_g(O_{g,R,x})z_x]
                                      \delta_{x/R}.
 \tag{GOP9}
\]
The physical comparison field and all source normalizers
use this same actual variance.

The normalized first prior moment has a positive minimum.
OSC8--OSC14 therefore has common constants on \(\mathcal K\).
It gives \(|\widehat\ell_g(O)|\le C M\), uniform Gaussian
field envelopes under GOP8, and
\[
 \|Z_{R,g}(f)\|_p\le C_{p,M}\|f\|_{\mathcal H},\qquad
 \mathcal H:\quad
      \|f\|_{\mathcal H}=\|\langle u\rangle^4f\|_{H^2}.
 \tag{GOP10}
\]
The absolute sampled source and its translates use the
same cube-variance bound, so the constants do not depend
on the support radius.

Split the residual covariance sum at separation
\(R^{1/4}\). The uniform coarse lower bound gives
\(V_{R,g}\ge cR^4\); uniform local second moments and
GOP8 bound the near sum by \(CR^{-1/4}\|f\|_{\mathcal H}^2\).
At far separations, expand the two residuals and apply
GOP7 to each term. The bounded coefficient norm prevents
an additional uncontrolled endpoint factor. Thus
\[
 \widehat\mu_g|Z_{R,g}(f)|^2
 \le C_{M,a}\|f\|_{\mathcal H}^2
       [R^{-1/4}+e^{C_{M,a}D_{L_R}}(\log\log R)^{-a}],
                  \qquad 0<a<1/2 .
 \tag{GOP11}
\]
It suffices to require \(D_{L_R}\le cT_R\) below; this
also places the endpoint windows well inside the
splitting hole at cutoff \(R^{1/4}\).

Hermite summation, using the convention of AO/OSC,
preserves the \(L^2\) estimate in \(\mathscr H_{-6}\).
Interpolation with GOP10 at any sufficiently large
fixed moment order gives, for each
\(1\le p<\infty\) and \(b<1/[2\max(p,2)]\),
\[
 \boxed{\quad
 \sup_{g,(O_{g,R,x})}
 \|Z_{R,g}\|_{L^p(\widehat\mu_g;\mathscr H_{-6})}
   \le C_{p,b,M}
        [R^{-c_{p,b}}+
          e^{C_{p,b,M}D_{L_R}}(\log\log R)^{-b}].
 \quad}
 \tag{GOP12}
\]
The displayed constants and a positive \(c_{p,b}\) are
independent of hardness and of the array.
For \(D_{L_R}\le c_{p,b,M}T_R\), reducing this constant
if necessary, the error is \(Ce^{-c'T_R}\).
The statement is valid through all sufficiently large
real \(R\), with no subsequence or convergence assumption
on \(g=g(R)\).

For finitely many such observable fields, let \(A_R\)
be their real source action and \(B_R\) the physical
linear action with the coefficients \(\widehat\ell_g\)
kept at their actual sites. Both are centered and have
uniform Gaussian source envelopes on compact parameter
sets. For \(D_R=A_R-B_R\), exact tilt interpolation gives
\[
 \begin{split}
 |\log\widehat\mu_g e^{A_R}
        -\log\widehat\mu_g e^{B_R}|
   +\|\widehat\mu_g^{A_R}-\widehat\mu_g^{B_R}\|_{\rm TV}
       &\le C_q\|D_R\|_{L^q},\\
 J(\widehat\mu_g^{A_R},\widehat\mu_g^{B_R})
       &=\int_0^1
            \operatorname{Var}_{\widehat\mu_g^{B_R+tD_R}}
                                      (D_R)\,dt
         \le C_q\|D_R\|_{L^{2q}}^2 ,
                    \qquad q>1 .
 \end{split}
 \tag{GOP13}
\]
Here \(J\) is the sum of the two relative entropies.
Jensen bounds the interpolation normalizers below by
one, and the Gaussian envelope pays every fixed
likelihood moment needed by Hölder.

Consequently the full-configuration TV/log-normalizer
error has the GOP12 form with any \(b<1/4\), and
symmetric entropy has that form with any exponent
\(a<1/2\), after changing the volume constant.
There is a common small \(D_{L_R}/T_R\) budget for any
prescribed finite list of these comparisons.
Entire generating functions and their fixed derivatives
converge with the corresponding rates on compact
complex source sets, using the generating functions
themselves rather than logarithms across possible zeros.
The common-density coupling gives the corresponding
fixed-order tilted-field Wasserstein comparisons.

## 6. A smaller sufficient weight for endpoint localization

The preceding rate also makes the quasilocal completion
effective. A short GKS argument improves the deliberately
nonoptimal shift weight ten in OSC33. The multiplicity
form of GKS2 is [GPPS, Proposition 3.18][GPPS].
For the monomials \(z_0z_u\) and \(z_uz_y\), it gives
\[
 \widehat G_g(u)\widehat G_g(y-u)
          \le\widehat\mu_g(z_0z_u^2z_y).
\]
The ratio of the right side to \(\widehat G_g(y)\)
is exactly \(E_{\nu_g^{\delta_0+\delta_y}}r_u^2\)
under the positive physical two-source radial/current
law. CIP7 bounds this by one common \(S_1^*<\infty\),
independently of the source positions. Coincidences
\(u=0,y\), or \(y=0\), retain their actual multiplicities
and satisfy the same fixed-source estimate.
Consequently
\[
 \boxed{\qquad
 \frac{\widehat G_g(y-u)}{\widehat G_g(y)}
       \le\frac{S_1^*}{\widehat G_g(u)}
       \le C(1+|u|_\infty)^2,
       \qquad g\in\mathcal K,\quad u,y\in\mathbb Z^3 .
 \qquad}
 \tag{GOP14}
\]
At the Ising endpoint this is the familiar GKS bridge
with \(z_u^2=1\); there is no radial cost. For the
continuous models the positive source law and its moment
bound are what replace that identity. The last inequality
uses the common coarse lower bound on \(\widehat G_g\).
No relative-gradient estimate, critical exponent or
pointwise comparison of a signed tilted measure is used.

For a bounded odd uniformly quasilocal physical function,
use the full coordinate oscillations
\[
 \delta_u(O)=\sup_{z_v=z'_v\ (v\ne u)}|O(z)-O(z')|,
 \qquad
 \Omega_s(O)=\sum_u(1+|u|_\infty)^s\delta_u(O).
 \tag{GOP15}
\]
Also define the model-aware endpoint weight
\[
       \mathfrak W_g(O)
           =\sum_u\frac{\delta_u(O)}{\widehat G_g(u)}.
\]
Uniform quasilocality excludes arbitrary tail functions
with zero coordinate oscillations. Applying OSC9--OSC10
with \(a_u=\delta_u(O)/2,b=0\), then GOP14, proves
\[
 \frac{|\widehat\mu_g(Oz_y)|}{\widehat G_g(y)}
            \le C\mathfrak W_g(O)\le C'\Omega_2(O),\qquad
 \frac{|\widehat\mu_g(O\,P\circ\tau_y)|}{\widehat G_g(y)}
            \le C\mathfrak W_g(O)\mathfrak W_g(P)
            \le C'\Omega_2(O)\Omega_2(P).
 \tag{GOP16}
\]
For the second bound, apply GOP14 successively to the
shifts \(u\) and \(-v\):
\(\widehat G_g(y+v-u)/\widehat G_g(y)
 \le(S_1^*)^2/[\widehat G_g(u)\widehat G_g(v)]\).
The finite-cylinder estimates pass by uniform approximation
and summable covariance bounds.

Thus any fixed such \(O,P\) with finite \(\mathfrak W_g\)
has the pointwise endpoint coefficient given by its
continuous field-coefficient extension. Indeed OSC27
gives pointwise convergence of the truncation's coordinate
oscillations and domination by twice those of the original
function; dominated summation applies in \(\mathfrak W_g\).
Finite \(\Omega_2\) is a parameter-independent sufficient
condition. This lowers OSC35's sufficient weight ten.
The endpoint interpretation still requires a tail
condition beyond an arbitrary unweighted summable
influence norm.

## 7. Explicit physical quasilocal field and source rates

Let
\[
 \mathcal B_{s,M}
 =\{O:\ O\text{ bounded, odd, uniformly quasilocal},
                                      \ \Omega_s(O)\le M\}.
 \tag{GOP17}
\]
The domains in GOP15--GOP17 are the physical normalized
spin configurations of each \(g\), with the pure-sign
domain at infinity. No continuity of the chosen family
in \(g,R,x\) is needed.

Freeze outside \(B_L\) and odd-symmetrize, as in OSC27,
obtaining \(O_L\). For the hard sign domain this uses
an exterior sign configuration; no value at an inadmissible
zero spin is required. The same calculation gives
\[
 \|O-O_L\|_\infty\le M(1+L)^{-s},\qquad
 \delta_u(O_L)\le\delta_u(O)\mathbf1_{|u|\le L},
\]
\[
 \delta_u(O-O_L)\le
 \begin{cases}
  2M(1+L)^{-s},&|u|\le L,\\
  2M(1+|u|)^{-s},&|u|>L .
 \end{cases}
 \tag{GOP18}
\]
These are common envelopes, which is essential for
site-dependent arrays. For \(s>3\), their total mass
is \(O(M(1+L)^{3-s})\), while the common influence
envelope of the truncations has uniformly bounded mass.

There is a better bound when the weighted influence mass
can be retained before taking a supremum over observables.
For \(0\le q<s\), a bounded uniformly quasilocal \(F\)
satisfies the interpolation inequality
\[
 \Omega_q(F)\le C_{s,q}
       \|F\|_\infty^{(s-q)/(s+3)}
       \Omega_s(F)^{(q+3)/(s+3)} .
\]
To prove it, split at radius \(K\). On the inner box,
\(\delta_u(F)\le2\|F\|_\infty\) gives
\(C\|F\|_\infty K^{q+3}\). The outer sum is at most
\(K^{q-s}\Omega_s(F)\). Choose
\(K\asymp(\Omega_s(F)/\|F\|_\infty)^{1/(s+3)}\)
when this is at least one; the remaining case follows
by \(\Omega_q\le\Omega_s\). Constants cover the lattice
rounding. Zero norms are handled directly.

For \(F=O-O_L\), use
\(\|F\|_\infty\le M(1+L)^{-s}\) and
\(\Omega_s(F)\le2M\). This proves
\[
 \Omega_q(O-O_L)
       \le C_{s,q}M(1+L)^{-s(s-q)/(s+3)},
                         \qquad 0\le q<s.
\]
In particular, every \(s>0\) gives a uniform
\(\Omega_0\) approximation for the individual class
\(\mathcal B_{s,M}\), and every \(s>2\) gives a
uniform \(\Omega_2\) approximation.

For fields with arbitrary site-dependent choices,
an individual norm bound cannot be substituted for
the common convolution envelope of GOP8. Define the
stronger array condition: for each \(g,R\) there is
one \(a_u\ge0\), valid at every site \(x\), with
\[
 \delta_u(O_{g,R,x})\le a_u,\qquad
                      \sum_u(1+|u|_\infty)^s a_u\le M .
\]
A single translated observable, with arbitrary \(g,R\)
dependence in \(\mathcal B_{s,M}\), satisfies this condition.
For this common weighted budget, the tail envelopes are
\(\min\{2a_u,2M(1+L)^{-s}\}\). Applying the same
inner/outer split to this common array gives total
mass \(CM(1+L)^{-s^2/(s+3)}\), for every \(s>0\).
This retains arbitrary site dependence inside the
specified common envelope.

The OSC continuous coefficient extension has uniform
norm \(|\widehat\ell_g(O)|\le C\Omega_0(O)\).
GOP12 and GOP18 therefore give the following explicit
two-budget bound, for arbitrary deterministic
\(O_{g,R,x}\in\mathcal B_{s,M}\):
\[
 \|Z_{R,g}\|_{L^p(\mathscr H_{-6})}
 \le C_{p,s,M,b}\left[
       (1+L)^{3-s}+R^{-c_{p,b}}
       +e^{C_{p,s,M,b}(1+L)^3}(\log\log R)^{-b}
                         \right],
 \quad s>3,\quad b<\frac1{2\max(p,2)} .
 \tag{GOP19}
\]
Here \(Z\) is defined as in GOP9 with the quasilocal
function and its extended coefficient. The tail field
and its coefficient are controlled by the common tail
influence mass; a microscopic sup-norm error alone
would not pay their sum over sites.
Under the common weighted array condition, replace
the first term in GOP19 by
\((1+L)^{-s^2/(s+3)}\) and allow every \(s>0\).

Choose \(L=\lfloor cT_R^{1/3}\rfloor\), with a sufficiently
small fixed constant for the displayed moment order.
Then
\[
 \boxed{\begin{array}{ll}
 \displaystyle
 \sup_{g,\ {\rm common\ weighted\ arrays}}
   \|Z_{R,g}\|_{L^p(\mathscr H_{-6})}
     \le C_{p,s,M}T_R^{-s^2/[3(s+3)]},
       &s>0,\\[1mm]
 \displaystyle
 \sup_{g,\ (O_{g,R,x})\in\mathcal B_{s,M}}
   \|Z_{R,g}\|_{L^p(\mathscr H_{-6})}
     \le C_{p,s,M}T_R^{-(s-3)/3},
       &s>3 .
 \end{array}}
 \tag{GOP20}
\]
Both statements hold for every fixed \(p<\infty\).
The first includes arbitrary scale-dependent homogeneous
observables throughout \(\mathcal B_{s,M}\).
The second allows unrelated sitewise choices from the
whole ball, with no common weighted-mass assumption.
Every fixed moment order may use its own truncation in
the proof of this assertion about the same original
quasilocal field.

The Gaussian source envelopes are uniform for the whole
class in each stated regime. Let \(\epsilon_R\) denote
the corresponding power of \(T_R\) in GOP20.
Consequently complete finite source experiments
have full-configuration TV and log-normalizer errors
\[
 C\epsilon_R,
 \qquad
 J\le C\epsilon_R^2 .
 \tag{GOP21}
\]
Use GOP20 at the fixed \(L^q\) and \(L^{2q}\) orders in
GOP13. Entire compact complex source sets and every fixed
source derivative have the first rate. Exact normalizers
are retained. The corresponding tilted-field errors and
fixed-order Wasserstein comparisons follow from Hölder
and the common-density coupling, with a rate exponent
possibly reduced for that coupling.

For endpoint ratios no sitewise convolution envelope
is needed. Fix \(s>2\); the interpolation bound gives
\(\Omega_2(O-O_L)\le
 C_sM(1+L)^{-s(s-2)/(s+3)}\).
Combine GOP16 with the finite-cylinder GOP7 and the
uniform coefficient norm. Choosing \(L=cT_N^{1/3}\)
now gives
\[
 \boxed{\begin{split}
 \sup_{\substack{g\in\mathcal K,\ O\in\mathcal B_{s,M}\\
                                      |y|_\infty\ge N}}
 \left|\frac{\widehat\mu_g(O_0z_y)}{\widehat G_g(y)}
                      -\widehat\ell_g(O)\right|
                      &\le C_{s,M}T_N^{-s(s-2)/[3(s+3)]},\\
 \sup_{\substack{g\in\mathcal K,\ O,P\in\mathcal B_{s,M}\\
                                      |y|_\infty\ge N}}
 \left|\frac{\widehat\mu_g(O_0P_y)}{\widehat G_g(y)}
                -\widehat\ell_g(O)\widehat\ell_g(P)\right|
                      &\le C_{s,M}T_N^{-s(s-2)/[3(s+3)]},
                       \qquad s>2 .
 \end{split}}
 \tag{GOP22}
\]
The exponent is a sufficient quantitative bound, not a
claim that \(s=2\) is necessary. It is uniform over the
whole indicated weighted ball.

Finally suppose the class instead satisfies the common
exponential oscillation norm
\[
                  \sum_u e^{\kappa|u|_\infty}\delta_u(O)\le M,
                         \qquad\kappa>0 .
 \tag{GOP23}
\]
The weighted truncation errors in every fixed \(\Omega_q\)
are at most \(C_{q,\kappa}M e^{-\kappa L/2}\): the finite
volume powers in GOP18 are absorbed by half the exponential.
The same choice of \(L\) yields the rate
\[
 \boxed{\qquad
                  C\exp[-cT^{1/3}]
 \qquad}
 \tag{GOP24}
\]
for the endpoint comparisons, all fixed whole-field
moments, entire finite source functions and their fixed
derivatives, and full tilted-law TV/log-normalizer
comparisons. Symmetric entropy is bounded by the square
of a possibly changed such modulus.
This is the physical-observable counterpart of QCM's
complete exponentially localized bond-mark result.

## 8. Scope, units and continuation

GOP3's improvement belongs to session 7's real-cube
inversion, combined with the total-degree estimate and
convolved endpoint ordering already in GWR. The new
physical insertion and source consequences here do not
claim a separate derivation of the unchanged splitting
theorem. GOP14 is the additional elementary localization
improvement, identified during root integration: GKS2
and the positive two-source radial moment bound replace
OSC33's relative-gradient localization argument.
The interpolation in Section 7 was likewise identified
during root integration; its array quantifiers retain
the common-influence requirement.

For finite \(g>0\), a normalized observable field built
from \(O(z)\) corresponds in original units to the
observable \(\alpha(g)^{-1}O(\alpha(g)\phi)\), normalized
by the original physical variance. The physical field
itself is invariant under this conversion. An arbitrary
fixed original-unit nonlinear observable need not have
a common GOP8 or GOP17 norm as \(g\downarrow0\);
the theorems do not silently grant it one.

The larger source-free bounded-defect window in GWR16--GWR20
also has common constants on this normalized family:
its proof uses exactly GOP2, the source-free response,
the uniform coupling corridor, and the physical Gaussian
envelope. Its radius remains \(o((\log R)^{1/3})\),
and the bound remains on the whole defect potential.
No new exponent or extensive-interaction statement is
claimed in this normalized extension.

These enlargements still concern observations within one
critical model at one scale. The terminal predictor in
TPI need not remain in any fixed positive weighted
influence class. Neither the improved dimension budget
nor the smaller sufficient quasilocal weight controls
the evolution of the complete critical action. Cross-prior
universality, same-model scale Cauchy convergence, fixed
pure-power normalization and the full conformal target
remain open.

### Inputs read for this continuation

- [CIP], normalized family and source budgets in Sections
  1--4, and the independent quantitative package in
  Section 9; blob
  cc68b5f2b3178a9ff3fe4d0113009a493ca4e7dd at the starting main.
- [QCM], read in full, especially positive-real-cube
  deconvolution, convolved endpoint ordering and the
  global input package; blob
  e3cd23e143355f1d5c6c88e25f1c76fddb129e8c.
- [GWR], Sections 1--9: count budgets, polynomial
  extraction, exact tree T-joins, growing physical
  insertions, and source/defect comparison.
- [CI], Section 6: the actual deleted radial kernels,
  finite physical insertion identities and endpoint
  coefficients.
- [OSC], Sections 2--8: the conditional color
  product-cosh inequality, common influence arrays,
  complete sources, and weighted quasilocal completion.
- [UQR], common spatial and source input statements;
  [LD], the fixed physical variance and Hilbert norms.
- [GPPS], Proposition 3.18: the primary multiplicity
  version of GKS2, opened for the bridge in GOP14.

No unchanged proof is independently re-audited here.

[CIP]: https://github.com/TheorySwampland/ising-model-cache/blob/72fac8dfd3ce22046613bbb7708529c565556f4f/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/compactified-current-projection.md
[QCM]: https://github.com/TheorySwampland/ising-model-cache/blob/72fac8dfd3ce22046613bbb7708529c565556f4f/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quantitative-complete-marks.md
[GWR]: growing-window-current-projection.md
[CI]: quartic-current-limit-identification.md
[OSC]: odd-source-contraction.md
[UQR]: uniform-quartic-rates.md
[LD]: local-defect-field-decoupling.md
[GPPS]: https://arxiv.org/html/2211.00319v2
