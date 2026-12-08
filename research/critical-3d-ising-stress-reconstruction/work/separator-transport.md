# The part of plane momentum hidden from the entire Gaussian magnetic field

Suppose an actual window-normalized nearest-neighbor sequence has a Gaussian
magnetic tangent with contact-free covariance \(A|x|^{-p}\), \(1<p<2\).
The exponent of this **tangent** is given here as a hypothesis. In the
notation of the [discussion of short-range transport](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/short-range-transport.zh.md),
a lattice lower decay exponent \(p_*=3/2\) alone does not supply that hypothesis.

Take a fixed real transverse waveform \(f\in C_c^\infty(\mathbb R^2)\),
\(f\ne0\), and \(\psi\ge0\) smooth of integral one supported in \((1,2)\).
At physical depth \(s>0\) use the ordinary volume magnetization with test
\[
           F_{s,f}(x,t)=s^{p/2-2} f(x)\psi'(t/s).
\]
Denote its conditional expectation on the entire **single original lattice
plane** at time zero by \(M_{s,a}(f)\), and its joint limit with the bulk by
\(M_s(f)\). Write \(P\) for conditional expectation on the sigma-field of
the whole continuum magnetic field, including all times on both sides.
Then
\[
 \liminf_{s\downarrow0}
 \frac{\|(1-P)M_s(f)\|_2^2}{\|M_s(f)\|_2^2}
       \ \ge\ \cot^2(\pi p/4).                                           \tag{1}
\]
The denominator tends to an explicitly positive finite constant. At
\(p=3/2\), at least \(3-2\sqrt2\) of this variance is invisible to
the entire continuum magnetic field, even to nonlinear measurements.

This fraction also applies to a native translation charge. If \(D\)
denotes tangential differentiation with the sign chosen so that
\(D M_s(f)=M_s(\partial_1 f)\), then
\[
 \langle M_s(\partial_1 f),D M_s(f)\rangle
 =\langle PM_s(\partial_1 f),D PM_s(f)\rangle
     +\|(1-P)M_s(\partial_1 f)\|_2^2 .                                    \tag{2}
\]
The left side is the limit of the actual two-sided, full-plane relative
translation response. For \(\partial_1 f\ne0\), the second term accounts
for at least the fraction in (1) in the small-depth limit.

## The Gaussian mass representation of an original conditional mean

The microscopic equality behind (2) is nearest-neighbor separation:
the covariance of conditional means prepared from one side equals the
covariance of one preparation with the reflection of the other. Tangential
row shifts commute with that conditioning. A centered one-step tangential
difference divided by the lattice spacing differentiates the smooth
transverse mask in the limit at each fixed \(s\). This follows by moving
the difference to the test in the reflected covariance; the difference
quotient converges in its smooth test topology. Thus the left side of (2)
retains the full native row inner product used for [conditional
momentum](conditional-momentum.md). The analogous two-volume reading follows
before taking any scaling limit.

For the joint law, use the [parallel original-plane theorem](../../critical-3d-ising-plane-readout/work/parallel-plane-gaussian-field.md).
It assumes an actual Gaussian volume tangent in the original critical
model and works with smooth probes at positive clearance from the plane.
Every fixed pulse above has this clearance. Its conclusion identifies
the joint conditional mean and magnetic field with Gaussian linear
observables of independent mass components. In the representation with
transverse momentum \(k\), temporal frequency \(q\), mass \(m\), the
one-particle measure is
\[
 \frac{d^2k}{(2\pi)^2}\frac{dq}{2\pi}
       \frac{c_p m^{p-2}\,dm}{q^2+\omega^2},\qquad
 \omega=\sqrt{m^2+|k|^2},\qquad c_p=4\pi A/\Gamma(p-1).
\]
The Yukawa mixture with this mass density is exactly the assumed power.
Full spacetime magnetic observations span the profiles independent of
\(m\) (take the closure of arbitrary Fourier-transformed bulk tests).
The conditional mean \(M_s(f)\) has profile
\[
 \widehat f(k)h_s(\omega),\qquad
 h_s(\omega)=s^{p/2}\omega L(s\omega),\qquad
 L(v)=\int\psi(u)e^{-uv}\,du .
\]
Indeed the boundary propagation factor is \(e^{-t\omega}\), and integration
by parts in the pulse gives this profile. Projection on the full magnetic
first chaos averages over mass with weights \(m^{p-2}/(q^2+\omega^2)\)
at each \((k,q)\). Joint Gaussianity makes this the optimal prediction
among all measurable functions of the continuum field. Tangential
translations preserve this sigma-field and multiply the Fourier profiles
by phases, which proves (2), including its Hilbert-space derivative.

## Uniform loss in the zero transverse momentum calculation

Set \(k=0\) temporarily and suppress common factors \(c_p\). For a real or
complex mass profile \(h(m)\), the full squared row norm and the squared
bulk-predicted norm are respectively
\[
 V=\tfrac12\int_0^\infty |h(m)|^2m^{p-3}\,dm,\qquad
 V_P=\int_0^\infty\frac{dq}{\pi}
 \frac{\left|\int_0^\infty h(m)m^{p-2}(q^2+m^2)^{-1}dm\right|^2}
      {C_p q^{p-3}},\qquad C_p=\frac{\pi}{2\sin(\pi(p-1)/2)}.
\]
The denominator is the mass integral with \(h=1\).
Write \(v(m)=m^{(p-2)/2}h(m)\), so that \(V=\|v\|^2_{L^2(dm/m)}/2\).
Changing variables \(m=q y\) in the numerator gives
\[
 V_P=\frac1{\pi C_p}\int_0^\infty\frac{dq}{q}
 \left|\int_0^\infty \frac{y^{p/2-1}}{1+y^2}v(qy)\,dy\right|^2
 \le \frac{2}{\pi C_p}
 \left[\frac{\pi}{2\sin(\pi p/4)}\right]^2 V
 =\big[1-\cot^2(\pi p/4)\big]V .                                      \tag{3}
\]
The inequality is the triangle inequality for dilations on
\(L^2(dq/q)\). The coefficient is sharp for general mass profiles at
\(k=0\): functions constant on increasingly long intervals in \(\log m\),
normalized in \(L^2\), asymptotically attain the integral of the
nonnegative convolution kernel. A single prescribed pulse need not
attain this bound.

For the spatially localized experiment set \(v=sm\), \(u=sq\) and
\(\kappa=s|k|\). All powers of \(s\) cancel in both norms. The mass
profile in the rescaled integrals becomes
\(H_\kappa(v)=\sqrt{v^2+\kappa^2}\,L(\sqrt{v^2+\kappa^2})\).
For both norms the density in \(u\), before integration against
\(|\widehat f(k)|^2\), is bounded by a constant times
\[
       \int_0^\infty\frac{v^{p-2}|H_\kappa(v)|^2}{u^2+v^2+\kappa^2}\,dv
                      \le C_p'\min(1,|u|^{-2}).
\]
Use Cauchy–Schwarz for the projected norm and exponential decrease of
\(L\) for the last inequality. For \(u\ne0\) each expression converges
to its \(\kappa=0\) value by dominated mass integration. Integrating
first in \(u\) and then in \(k\) gives exactly the zero-momentum ratio
in the limit for \(h(v)=v L(v)\). Its denominator before taking the
ratio is \((c_p/2)\|f\|_2^2\int_0^\infty v^{p-1}L(v)^2dv>0\).
This proves (1) for a fixed compact transverse waveform.

## How many independent hidden directions occur

For \(s_j=s_0 b^{-j}\), take a fixed sufficiently large \(b>1\) and small
\(s_0>0\). There exist constants \(c,d>0\) independent of \(N\) such
that the covariance matrix of the residuals
\((1-P)M_{s_j}(f)\), \(1\le j\le N\), has at least \(cN\) eigenvalues
above \(d\). Orthogonal linear combinations in these directions are
independent Gaussian variables, jointly independent of the entire
continuum field. They all use the same original lattice plane and the same
transverse waveform. The statement counts directions on depths from
\(s_N\) to \(s_0\), hence grows proportionally to \(\log(s_0/s_N)\).

Here is the uniform upper bound needed for the count. Write
\(C_f(t)=A\int f(x)f(y)(t^2+|x-y|^2)^{-p/2}d^2x\,d^2y\).
For \(t>0\) small,
\[
        C_f''(t)=2\pi A(p-1)\|f\|_2^2 t^{-p}+O_f(1).
\]
For the constant part of the transverse autocorrelation first
differentiate once and integrate the radial kernel, obtaining
\(-2\pi A t^{1-p}\|f\|_2^2\). After the second differentiation the
remainder is bounded: the angular-averaged autocorrelation differs from
its value at zero by \(O_f(|x|^2)\) and is bounded at infinity.
The original row Markov identity therefore gives
\[
 \langle M_s(f),M_t(f)\rangle
 =(st)^{p/2}\int\psi(u)\psi(w)C_f''(su+tw)\,du\,dw .
\]
Hence the diagonal tends to a positive constant, while each off-diagonal
entry is bounded in magnitude by \(C_f b^{-p|i-j|/2}\). The absolute row
sums are uniformly bounded by \(B\); at sufficiently large \(b\) the
unprojected Gram matrix also has a uniform positive lower bound by
diagonal dominance. Positive contraction under \(1-P\) gives the same
upper operator bound \(B\) for the residual Gram matrix. By (1) its trace
is at least \(c_0 N\) for a fixed \(c_0>0\). At least
\(c_0 N/(2B)\) eigenvalues consequently exceed \(c_0/2\), after decreasing
the constants if necessary.

Entire-field prediction here refers to the continuum magnetic sigma-field.
All original spins on the plane remain available in \(M_{s,a}\). The
limits above take the mesh to zero at each finite set of depths; a slow
diagonal allows the number of depths to increase with their smallest
depth still large in lattice units. The hidden term in (2) specifies how
much of the nearest-neighbor separator response must be accounted for if
one projects that response onto magnetic degrees of freedom. A bound on
the norm of an alternative local stress, or a proof excluding the
Gaussian power tangent for the nearest-neighbor model, remains open.

## The common information at finite depth

There is also a positive loss away from the sharp-plane trace at **every**
depth, for arbitrary nonlinear observables. Let \(\mathcal M\) be the
sigma-field generated by the joint limits of all one-plane conditional
means of smooth magnetic volumes, \(\mathcal B\) that of the full spacetime
magnetic distribution, and \(\mathcal L\) that of the magnetic trace at
time zero. For \(c(p)=\cot^2(\pi p/4)\), independent of the transverse test
and physical depth, every \(F\in L^2(\mathcal M)\) obeys
\[
 \mathbb E|F-\mathbb E[F\mid\mathcal B]|^2
       \ge c(p)\,\mathbb E|F-\mathbb E[F\mid\mathcal L]|^2 .             \tag{4}
\]
In particular \(\mathcal B\cap\mathcal M=\mathcal L\) up to null sets.
This concerns the sigma-field generated by these actual conditional
predictions. A limit of additional microscopic plane observables can
contain further information.

The magnetic trace exists since \(p<2\). In the joint Gaussian spectral
space its one-particle profiles are \(h(k)\) constant in both \(q\) and
\(m\), with transverse weight proportional to \(|k|^{p-2}d^2k\).
Spacetime time-mollification gives these profiles in the bulk norm, and
propagations from vanishing positive depths give them in the row norm.
The one-particle space of \(\mathcal M\) contains all square-integrable
profiles \(h(k,m)\) independent of \(q\). Indeed at fixed \(k\ne0\) its
finite mass measure has density proportional to \(m^{p-2}/\omega\);
orthogonality to all separated magnetic windows makes the Laplace
transform in \(\omega\) vanish at every positive depth, by testing
arbitrary transverse windows and a countable dense set of depths. Its
uniqueness gives density. The fiber \(k=0\) is plane-Lebesgue null.

The first-chaos projection from row to bulk acts separately at each
\(k\). For \(k\ne0\) dilation by \(|k|\) identifies all these fibers
unitarily. At \(|k|=1\) use \(q>0\) since the row images are even.
Conjugating the mass and frequency weights into unweighted
\(L^2(dm)\) and \(L^2(dq)\) gives the integral kernel
\[
 T_1(q,m)=\sqrt{\frac{2}{\pi C_p}}\,
 \frac{m^{(p-2)/2}(1+m^2)^{1/4}(1+q^2)^{(3-p)/4}}{1+q^2+m^2}.
\]
The part with \(m\le R\) or \(q\le R\) is Hilbert–Schmidt for each
finite \(R\). Near zero the only possibly singular squared factor is
\(m^{p-2}\); for the other variable large the squared kernel decays as
\(q^{-1-p}\) or \(m^{p-5}\), respectively. On the remaining quadrant
\(T_1\) is bounded pointwise by \((1+O_p(R^{-2}))T_0\), where \(T_0\)
is the positive homogeneous kernel obtained by dropping the ones.
By (3) the norm of \(T_0\) is at most
\(\sqrt{1-\cot^2(\pi p/4)}<1\). Positivity therefore bounds the essential
norm of \(T_1\) by the same number. In the original finite marginal
measures the constants are unit singular directions. They are the only
ones: equality in the conditional-expectation contraction would identify
a function of \(m\) with a function of \(q\) under a joint density strictly
positive on the whole quadrant. Both must be constant. Since the
essential norm is strictly less than one, the norm on the orthogonal
complement of the constants is some \(\rho_p<1\): otherwise one would
have another unit singular direction or essential spectrum at one for
\(T_1^*T_1\). Dilation makes the bound uniform over all nonzero \(k\).

Finally expand \(F\) in Gaussian chaoses of the row space. Conditional
expectation onto the full magnetic Gaussian field applies the
one-particle projection to every factor of a Wick tensor, by the
Gaussian exponential generating formula. The trace factors are fixed
and the other factors project orthogonally to them with norm at most
\(\rho_p\). Consequently every chaos component having at least one
nontrace factor contracts by at least this norm bound, whereas the
sum of the pure-trace components is \(\mathbb E[F\mid\mathcal L]\).
Orthogonality gives (4) with \(c(p)=1-\rho_p^2\). The following spectral calculation determines this constant sharply.

## The sharp angle with the magnetic trace removed

Put \(a=(p-1)/2\), \(b=1/2\), \(c=(2-p)/2\), so that
\(a+b+c=1\). In this paragraph only, use \(x=m^2\) and \(y=q^2\)
at transverse frequency one. The joint probability density of \((x,y)\)
is proportional to \(x^{a-1}y^{b-1}/(1+x+y)\). Its first marginal
is the beta-prime measure \(\pi_a(dx)\propto
 x^{a-1}(1+x)^{-a-c}dx\), and the other marginal interchanges \(a,b\).
Write \(K\) for conditional expectation from \(x\) to \(y\).
The law of \(x\) given \(y\) is that of \((1+y)z\), with density of
\(z\) proportional to \(z^{a-1}/(1+z)\).
Consider
\[
 D_a f=x(1+x)f''+[a+(1-c)x]f'
       =\pi_a^{-1}(x(1+x)\pi_a f')'.
\]
Then \(D_bKf=KD_af\). In the conditional integral their difference,
with the sign reversed, is the expectation of
\((1+y)z(1+z) f''((1+y)z)+[a+az]f'((1+y)z)\). Its integral is the
boundary term of \(z^a f'((1+y)z)\) up to normalization, hence zero
for smooth compactly supported \(f\) and for the eigenvectors below.
The reverse kernel intertwines the operators with the roles exchanged.

Here are details justifying this calculation on a possible isolated
eigenspace. The density of \(y\) conditional on \(x\) is proportional to
\((1+x)^{1-b}y^{b-1}/(1+x+y)\). Each of its first two \(x\)-derivatives
is bounded absolutely by this density times \(C_j(1+x)^{-j}\).
Its squared integral against the reciprocal marginal density in \(y\)
is bounded by \(C(1+x)^c\): writing \(X=1+x\), bound the resulting
integral
\[
 X^{2-2b}\int_0^\infty
       \frac{y^{b-1}(1+y)^{b+c}}{(X+y)^2}\,dy
\]
by scaling \(y=Xv\), using \(2b+c<2\). Schwarz therefore yields
\(|(K^*g)^{(j)}(x)|\le C_j(1+x)^{c/2-j}\|g\|_2\) for \(j=0,1,2\).
These bounds are little-oh of \(x^{c/2-j}\) at infinity: approximate
\(g\) in \(L^2\) by bounded compactly supported functions for which the
bound at infinity is \(O_g(x^{-b-j})\). The same integral bounds also give
\(|D_a K^*g|\le C K^*|g|\), so its \(L^2(\pi_a)\) norm is finite.
All estimates hold for \(K\) with \(a,b\) exchanged.

Suppose \(K^*K\) had a mean-zero eigenvector with eigenvalue strictly
above \(1-\cot^2(\pi p/4)\). Its eigenspace on the mean-zero subspace
is finite dimensional by the essential norm bound. Every vector in it
is in the range of \(K^*\). The derivative bounds show that the
intertwining extends to each such vector and its image under \(K\):
the boundary terms at zero vanish because the derivative is bounded,
and at infinity \(a+c/2-1<0\) (also with \(b\) in place of \(a\)).
Thus \(D_aK^*K=K^*KD_a\) on this space. The divergence-form boundary
terms against constants or another vector in the eigenspace vanish as
well, by the little-oh bounds and \(x(1+x)\pi_a(x)\asymp x^{1-c}\)
at infinity. In particular the eigenspace is invariant under \(D_a\),
which is symmetric and nonpositive there. It would contain a nonzero
mean-zero eigenfunction \(-D_a f=\lambda f\), \(\lambda\ge0\), smooth
at zero with bounded derivative there.

There is no such eigenfunction. The regular solution of the
hypergeometric equation is a multiple of
\({}_2F_1(A,B;a;-x)\), where \(A+B=-c\), \(AB=\lambda\). The other
local solution has a term proportional to \(x^{1-a}\) and unbounded
derivative at zero. For \(\lambda=0\) the regular solution is constant.
For \(0<\lambda<c^2/4\) take \(A<-c/2<B<0\).
The [hypergeometric connection formula at infinity](https://dlmf.nist.gov/15.8#E2) gives coefficient
\(\Gamma(a)\Gamma(B-A)/(\Gamma(B)\Gamma(a-A))\ne0\) on \(x^{-A}\).
That power is not in \(L^2(\pi_a)\) since
\(\pi_a(x)\asymp x^{-1-c}\). At \(\lambda=c^2/4\) the coalescing powers
give a nonzero \(x^{c/2}\log x\) term (the gamma factors at
\(A=B=-c/2\) are finite and nonzero apart from the coalescing pole).
For \(\lambda>c^2/4\) the conjugate powers have modulus \(x^{c/2}\)
and nonzero coefficients; their squared oscillatory sum has positive
average in \(\log x\), again giving infinite norm. This excludes the
isolated eigenvector. Together with compact truncation it proves
\(\rho_p^2\le1-\cot^2(\pi p/4)\) and hence (4) with the claimed constant.

For sharpness at \(|k|=1\), approximate the homogeneous norm in (3) by
compactly supported inputs and restrict its outputs to a sufficiently
large compact subinterval of \(q>0\). Simultaneously dilate these two
intervals to infinity in the unweighted spaces. There \(T_1/T_0\to1\)
uniformly, while the dilated inputs converge weakly to zero and hence
their trace projections vanish. This gives the reverse bound on the
mean-zero norm. Dilation transports these trials to any transverse
frequency annulus. Density of the original separated magnetic
preparations gives sharpness already on the row first chaos.

## The common magnetic observables for a general mass measure

There is also a qualitative consequence on every contact-free actual Gaussian
tangent covered by the parallel-plane theorem, without a power covariance.
Write its mass measure as \(d\eta(m)\). In the joint Gaussian representation
the row predictions have profiles depending on \((k,m)\) and the bulk
field profiles depend on \((k,q)\). For almost every \(k\ne0\), the
joint fiber measure is equivalent to the product of \(d\eta(m)\) and
Lebesgue measure \(dq\), since its weight
\((|k|^2+m^2+q^2)^{-1}\) is strictly positive. A first-chaos profile
belonging to both spaces must therefore depend on \(k\) alone. All such
square-integrable profiles belong to both spaces by the density of true
plane preparations and by bulk time mollification. They give exactly the
ordinary magnetic trace when \(\int (1+m^2)^{-1/2}d\eta(m)<\infty\).
If the integral diverges, the common first-chaos space is zero.

To pass to sigma-fields, let \(T\) denote bulk projection restricted to
the row one-particle space. In chaos of order \(n\), preserving the whole
norm requires spectral value one for \((T^*T)^{\otimes n}\). All factors
in that product have spectrum in \([0,1]\), so a spectral value of one
can carry mass only if every factor is at one. Thus the common measurable
observables are precisely those generated by the shared first-chaos
space, up to completion; if the trace is absent their sigma-field is
trivial. A strictly positive uniform angle in (4) uses the further
pure-power hypothesis proved above.

## Arbitrary observables retained from the original plane

The same sharp inequality (4) holds for all square-integrable observables
of any countable family of jointly retained original plane readouts,
together with \(\mathcal M\). More precisely let \(Y_a\) be real vectors
(or countable sequences with their product topology), measurable on the
single original spin plane. Take any subsequence on which \(Y_a\) converges jointly in distribution
with countable determining families of bulk smears and of the original
magnetic conditional means.
Write \(Y\) for the limiting plane readouts and
\(\mathcal S=\sigma(Y)\vee\mathcal M\). Then
\[
          \mathcal B\ \text{and}\ \mathcal S
                 \quad\text{are conditionally independent given }\mathcal M.
                                                                         \tag{5}
\]
Only joint weak convergence is needed for (5), or for (4) interpreted
in the limiting law for \(F\in L^2(\mathcal S)\). To identify a
specific limiting variance with the limit of its microscopic variances,
one must also have convergence in distribution of that observable and
uniform integrability of its microscopic squares. Finite families of
plane variables always suffice for testing (5).

To see (5), take ordinary smooth volume probes strictly to the left and
right of the plane, initially with positive clearance. Conditionally on
the entire plane the two vectors of probes are independent. On either
side the [original one-plane conditional law, Eq. (1)](../../critical-3d-ising-plane-readout/work/gaussian-interface-rigidity.md)
approximates their centered conditional distribution, in mean
Wasserstein distance, by a Gaussian with deterministic covariance.
Consequently the conditional characteristic function of any joint
linear combination differs in \(L^1\) by \(o(1)\) from the exponential
of its conditional means times the deterministic Gaussian characteristic
factors from the two sides. This error tends to zero after multiplication
by **any** uniformly bounded plane observable. In particular use a
bounded continuous function of finitely many coordinates of \(Y_a\) and
of the retained conditional means. The limiting characteristic function
then has the same identity given \(\mathcal S\) as it does given
\(\mathcal M\), by joint weak convergence and a monotone class argument.
Volume tests crossing the plane follow by first omitting a shrinking
neighborhood of it in the continuum magnetic norm, as in the
parallel-plane theorem. Such two-sided test families generate
\(\mathcal B\), giving (5).

Now take \(G=\mathbb E[F\mid\mathcal M]\), \(F\in L^2(\mathcal S)\).
Equation (5) gives \(\mathbb E[F\mid\mathcal B]=\mathbb E[G\mid\mathcal B]\)
and makes \(F-G\) orthogonal to both \(\mathcal M\)- and
\(\mathcal B\)-measurable functions in \(L^2\). Thus
\[
 \mathbb E\operatorname{Var}(F\mid\mathcal B)
 =\|F-G\|_2^2+\mathbb E\operatorname{Var}(G\mid\mathcal B)
 \ge c(p)\big[\|F-G\|_2^2+\mathbb E\operatorname{Var}(G\mid\mathcal L)\big]
 =c(p)\,\mathbb E\operatorname{Var}(F\mid\mathcal L).
\]
Sharpness is preserved since the row first chaos is already contained in
\(L^2(\mathcal S)\). In particular a jointly retained plane feature that
is fully observable in the continuum magnetic field must be measurable
in its sharp-plane magnetic trace. The conditional-independence argument
also gives the qualitative common-information assertion in the preceding
general-mass section for \(\mathcal S\) in place of \(\mathcal M\).
