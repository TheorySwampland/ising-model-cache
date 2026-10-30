# Nonlinear scalar observations collapse with the original signal

Twenty-sixth exploration batch, continuing CA and PX. Date: 2026-10-30 (Asia/Shanghai). The preceding batch was published as cf97ea70f331d1354eb3f069ea4cafaa6b868d29; research resumed from remote main 976572e071455ab92ea5c0dc8cb0996f9274673a while its interrupted publication was being recovered. The root AGENTS.md and unit ENTRY.md were read in full. This is a new author derivation, not an independent audit of previous results or a claim of literature priority.

## Outcome

The previous scalar theorem CA pays the complete even response by a multiple of the original signal plus an absolute exponentially small remainder. This note removes that fixed absolute remainder in a different sense: it gives a dimension-independent modulus tending to zero with the original signal, at every bounded observation time. The modulus is logarithmic, not linear in the signal.

Both the complete scalar even predictor and the complete scalar odd predictor satisfy the result. Thus nonlinear processing of the actual positive collective readout cannot recover a nonvanishing amount of these source observables when its original signal tends to zero. The conclusion remains true at observation times growing more slowly than the logarithm of the logarithm of the inverse signal.

The proof uses the original Ising moment hierarchy, an additional odd inserted hierarchy, analytic continuation inside a bounded strip, and Fourier smoothing by the actual added Gaussian noise. It does not replace the scalar input by a Gaussian or independent spins. It does not control the full coordinate predictor, prove a linear-in-signal response estimate, or repair the physical comparison lost under compression in PX.

## 1. Original variables and the source parameter

Keep a finite free zero-field ferromagnetic pair-Ising model, independent original replicas \(\sigma,\tau\), and the unchanged positive source
\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
C=EX^2>0,\qquad
F=X^2/C,\qquad R=XX'/C.
\]
Let \(I\) be any finite observation set, \(q_i=\sigma_i\tau_i\), and
\[
G_{ij}=E\sigma_i\sigma_j,\qquad
h_i=(EX\sigma_i)^2/C.
\]
For a deterministic nonnegative vector \(d\), put
\[
V=\sum_{i\in I}d_iq_i,\qquad
s^2=EV^2=d^{\mathsf T}(G\circ G)d\le1,\qquad
H=E[RV]=\sum_i d_ih_i.
\tag{SM1}
\]
Cauchy--Schwarz and \(ER^2=1\) give \(0\le H\le s\le1\). The actual scalar experiment is
\[
S_t=Z+\sqrt t\,V,\qquad Z\sim N(0,1)
\]
with independent noise. Define the two complete source responses
\[
\mathcal V_{\rm ev}(t)=E\big(E[F-1\mid S_t]\big)^2,\qquad
\mathcal V_{\rm od}(t)=E\big(E[R\mid S_t]\big)^2.
\tag{SM2}
\]

The application to the preceding optimal-direction construction is exact. Given an original diagonal allocation \(UKU\preceq I\), \(K=G_I\circ G_I\), and
\[
A=\sum_i u_i^2h_i^2>0,
\]
choose
\[
d_i=\frac{u_i^2h_i}{\sqrt A},\qquad
S_t=\frac{(Uh)^{\mathsf T}Y_t}{\sqrt A}.
\tag{SM3}
\]
Then \(s^2\le1\) and \(H=\sqrt A\), as in CA1--CA3. All source weights, original variance, and allocation remain fixed as the observation time varies.

## 2. An odd inserted moment hierarchy

CA7 already supplies
\[
EV^{2k}\le[(2k-1)!!]^2s^{2k},
\qquad
0\le E[(F-1)V^{2k}]
\le2k[(2k-1)!!]^2Hs^{2k-1}.
\tag{SM4}
\]
Odd moments of \(V\), and odd moments with the even insertion \(F-1\), vanish by flipping the second replica.

For the odd source insertion there is the companion estimate
\[
\boxed{\quad
0\le E[R V^{2k+1}]
\le[(2k+1)!!]^2Hs^{2k},
\qquad k\ge0.
\quad}
\tag{SM5}
\]
All even moments with \(R\) inserted vanish. The case \(k=0\) is the equality \(E[RV]=H\).

To prove SM5, expand the nonnegative source weights and observation weights. In each replica use the anchored recursive Gaussian inequality CA4 on the original moment containing one source occurrence and \(2k+1\) observation occurrences. Choosing the partner of the source produces an endpoint \(EX\sigma_i/\sqrt C=\sqrt{h_i}\); the remaining \(2k\) observation occurrences are paired.

There are \((2k+1)(2k-1)!!=(2k+1)!!\) choices in each replica. Superposing the two pairings produces one alternating open path with an even number of edges, possibly zero, and otherwise alternating even cycles. With
\[
M=D_{\sqrt d}GD_{\sqrt d},\qquad
z_i=\sqrt{d_i h_i},
\]
the budgets are \(\operatorname{tr}(M^2)=s^2\) and \(\|z\|^2=H\). A path of length \(\ell\) contributes \(z^{\mathsf T}M^\ell z\le Hs^\ell\); every cycle contributes the corresponding trace bounded by its power of \(s\). There are \(2k\) edges in total. Each term is therefore at most \(Hs^{2k}\), and the number of pairing pairs is \([(2k+1)!!]^2\). The zero-length path is the case where both source partners select the same observation occurrence. Repeated physical labels cause no change: the labeled recursive inequality already allows them.

Define the entire functions
\[
\mathcal N(w)=E[(F-1)e^{wV}],\qquad
\mathcal R(w)=E[R e^{wV}].
\]
The binomial series, SM4 and SM5 give
\[
\boxed{\quad
|\mathcal N(w)|\le
\frac{H|w|^2}{(1-|w|^2)^{3/2}},\qquad
|\mathcal R(w)|\le
\frac{H|w|}{(1-|w|^2)^{3/2}},
\qquad |w|<1.
\quad}
\tag{SM6}
\]
For the odd series use
\[
\frac{[(2k+1)!!]^2}{(2k+1)!}
=(2k+1)\frac{\binom{2k}{k}}{4^k},
\qquad
\sum_{k\ge0}(2k+1)\frac{\binom{2k}{k}}{4^k}x^k
=(1-x)^{-3/2}.
\]
These bounds concern actual source insertions, not cumulants divided by a potentially small overlap moment-generating function.

## 3. Bounded strip and propagation along the imaginary axis

CA's ordinary source Wick bounds and the two-replica independence give
\[
E(F-1)^2\le2,\qquad E(F-1)^4\le106,\qquad
ER^2=1,\qquad ER^4\le9.
\tag{SM7}
\]
Also \(Ee^{aV}\le(1-a^2)^{-1/2}\) for real \(|a|<1\). Consequently, for either \(\mathcal T=\mathcal N\) or \(\mathcal T=\mathcal R\),
\[
|\mathcal T(a+ib)|
\le E[|B|e^{aV}]
\le(EB^2)^{1/2}(Ee^{2aV})^{1/2}
\le2
\quad\text{if }|a|\le1/4,
\tag{SM8}
\]
where \(B=F-1\) or \(B=R\). There is no restriction on \(b\).

Here is an explicit elementary propagation bound. Put \(r_0=1/16\). SM6 gives
\[
\sup_{|w|\le r_0}|\mathcal T(w)|\le H/4.
\]
At a center on the imaginary axis, its disk of radius \(4r_0\) lies in the strip of SM8. The maximum principle on the annulus between radii \(r_0\) and \(4r_0\), applied with a harmonic function affine in \(\log|w-w_0|\), gives the three-circles estimate
\[
\sup_{|w-w_0|\le2r_0}|\mathcal T(w)|
\le
\left(
2\sup_{|w-w_0|\le r_0}|\mathcal T(w)|
\right)^{1/2}.
\]
The next disk of radius \(r_0\), whose center is shifted by \(ir_0\) or \(-ir_0\), lies in this disk of radius \(2r_0\). Iterating therefore gives
\[
\boxed{\quad
|\mathcal T(ib)|
\le2(H/8)^{2^{-n}}
\quad\text{whenever }|b|\le n/16,\qquad n\ge1.
\quad}
\tag{SM9}
\]
The recursion is \(M_{j+1}\le\sqrt{2M_j}\), \(M_0\le H/4\), hence \(M_j\le2(H/8)^{2^{-j}}\). The same argument in the lower half-plane covers negative \(b\). If \(H=0\), the functions vanish on a disk and therefore identically; all the source responses below are then zero.

The loss of exponent in SM9 is explicit. This proof does not provide an \(O(H)\) estimate throughout the strip.

## 4. A modulus for the complete actual output response

Let \(p_t\) be the actual density of \(S_t\). For \(B=F-1\) or \(B=R\), define its signed output density
\[
j_{B,t}(y)=E[B\varphi(y-\sqrt t\,V)],
\]
where \(\varphi\) is the standard Gaussian density. Then
\[
E[B\mid S_t=y]=j_{B,t}(y)/p_t(y),\qquad
E(E[B\mid S_t])^2=\int_{\mathbb R}\frac{j_{B,t}(y)^2}{p_t(y)}\,dy.
\tag{SM10}
\]
No surrogate output law is introduced.

The Fourier transform of \(j_{B,t}\) is
\[
e^{-\xi^2/2}\mathcal T(i\sqrt t\,\xi).
\]
It is integrable by SM8 at real part zero. Split the Fourier inversion integral at \(|\xi|=n/(16\sqrt t)\), apply SM9 inside and SM8 outside, and use the standard Gaussian tail bound. This proves
\[
\boxed{\quad
\|j_{B,t}\|_\infty
\le\frac2{\sqrt{2\pi}}\epsilon_n(H,t),\qquad
\epsilon_n(H,t)=
(H/8)^{2^{-n}}+2e^{-n^2/(512t)}.
\quad}
\tag{SM11}
\]
In particular this is a bound on the signed density of the complete scalar predictor, including all its nonlinear terms.

The actual likelihood lower bound CA13 gives
\[
p_t(y)=\varphi(y)E e^{\sqrt t\,yV-tV^2/2}
\ge e^{-t/2}\varphi(y).
\tag{SM12}
\]
For an arbitrary output radius \(L>0\), SM11--SM12 yield
\[
\int_{|y|\le L}\frac{j_{B,t}(y)^2}{p_t(y)}\,dy
\le\frac{8L}{\sqrt{2\pi}}\,
e^{(t+L^2)/2}\epsilon_n(H,t)^2.
\]

The complementary outputs are paid under the actual law. The moment-generating-function bound at \(a=1/2\) gives \(P(|V|>x)\le(8/3)e^{-x/2}\). Hence
\[
P(|S_t|>L)\le2e^{-L^2/8}+\frac83e^{-L/(4\sqrt t)}.
\]
Conditional Jensen, Cauchy--Schwarz, and SM7 imply, for both choices of \(B\),
\[
E\!\left[(E[B\mid S_t])^2\mathbf1_{\{|S_t|>L\}}\right]
\le15e^{-L^2/16}+17e^{-L/(8\sqrt t)}.
\tag{SM13}
\]
For example \(\sqrt{106}\sqrt2<15\) and \(\sqrt{106}\sqrt{8/3}<17\). The odd source has the smaller fourth moment, so the same constants apply.

Combining the compact and tail terms gives the uniform theorem
\[
\boxed{\quad
\max\{\mathcal V_{\rm ev}(t),\mathcal V_{\rm od}(t)\}
\le
\frac{8L}{\sqrt{2\pi}}\,
e^{(t+L^2)/2}
\left[(H/8)^{2^{-n}}+2e^{-n^2/(512t)}\right]^2
+15e^{-L^2/16}+17e^{-L/(8\sqrt t)}
\quad}
\tag{SM14}
\]
for every \(t>0\), integer \(n\ge1\), and \(L>0\). It may always be combined with the trivial upper bound two. All constants are independent of the original graph, observation count, source support, original covariance norm, and largest individual source factor.

## 5. Explicit collapse at bounded and slowly growing times

For \(0<H\le1\), write \(\Lambda_H=\log(8/H)\). If
\[
2^n n^2\le512t\Lambda_H,
\tag{SM15}
\]
then \(\epsilon_n(H,t)\le3e^{-n^2/(512t)}\). Choose \(L=n/(16\sqrt t)\) in SM14. The resulting concrete bound is
\[
\boxed{\quad
\max\{\mathcal V_{\rm ev}(t),\mathcal V_{\rm od}(t)\}
\le
\frac{9n}{2\sqrt{2\pi t}}\,
e^{t/2-n^2/(512t)}
+15e^{-n^2/(4096t)}
+17e^{-n/(128t)}.
\quad}
\tag{SM16}
\]

For fixed \(T>0\), the set of integers satisfying SM15 with \(t=T\) contains arbitrarily large \(n\) as \(H\downarrow0\). Both source responses are nondecreasing in \(t\): a smaller-time observation can be obtained from a larger-time one by attenuation and independent Gaussian noise, while retaining the same latent variable and source. Thus SM16 proves
\[
\boxed{\quad
\lim_{H\downarrow0}
\ \sup_{0\le t\le T}
\max\{\mathcal V_{\rm ev}(t),\mathcal V_{\rm od}(t)\}=0,
\qquad T<\infty.
\quad}
\tag{SM17}
\]
The limit is uniform over all original experiments obeying SM1.

There is also a direct logarithmic rate. For every
\[
0<p<\frac1{128T\log2}
\]
there exists a finite \(C_{T,p}\), independent of the experiment, such that
\[
\sup_{0\le t\le T}
\max\{\mathcal V_{\rm ev}(t),\mathcal V_{\rm od}(t)\}
\le C_{T,p}[\log(8/H)]^{-p}.
\tag{SM18}
\]
Indeed choose \(n=\lfloor(1-\eta)\log_2\Lambda_H\rfloor\), with \((1-\eta)/(128T\log2)>p\). For sufficiently large \(\Lambda_H\), SM15 follows from \(\Lambda_H^{-\eta}(\log\Lambda_H)^2\to0\). The first two terms in SM16 decay faster than every negative power of \(\Lambda_H\), and the last has exponent \((1-\eta)/(128T\log2)\). The trivial bound two absorbs the remaining compact range of \(H\).

The same explicit inequality allows some growth of observation time. If a sequence of original experiments has \(H_j\to0\) and
\[
T_j=o\!\left(\log\log(8/H_j)\right),
\]
then
\[
\boxed{\quad
\sup_{0\le t\le T_j}
\max\{\mathcal V_{{\rm ev},j}(t),
      \mathcal V_{{\rm od},j}(t)\}\longrightarrow0.
\quad}
\tag{SM19}
\]
To see this, replace \(T_j\) by \(\max\{1,T_j\}\) and set
\(n_j=\lfloor\tfrac12\log_2\Lambda_{H_j}\rfloor\).
Condition SM15 holds for large \(j\). Moreover \(T_j=o(n_j)\), so \(n_j/T_j\to\infty\), \(n_j^2/T_j\to\infty\), and
\(T_j/2-n_j^2/(512T_j)\to-\infty\) sufficiently fast to dominate the prefactor in SM16. Each of its three terms tends to zero.

For the source-aligned readout SM3, replace \(H\) by \(\sqrt A\) throughout. In particular, nonlinear scalar source information at bounded time cannot rescue \(A\to0\). A nonvanishing response along a vanishing-signal sequence requires observation times that are not \(o(\log\log(8/\sqrt A))\). This is a necessary delay for the scalar experiment, not a sufficiency result for larger times.

## 6. Meaning for the original critical mesh and the remaining gap

On the original VG/MP critical mesh, the allocation is fixed and \(A_R\asymp Q_R\), while the individual source factors vanish. If a sequence belongs to the \(Q_R\to0\) branch, SM17 and SM19 show that both complete source predictors of its positive collective scalar readout vanish at the stated times. This uses the actual correlated scalar input. MP's separation from independent inputs remains compatible with this conclusion: the input can retain an observable collective dependence while losing information about these particular normalized source insertions.

The new modulus does not assert \(\mathcal V_{\rm ev}(t)\le Ct^2A\), nor a lower bound for \(\mathcal V_{\rm od}(t)/A\) beyond the inherited linear projection. When \(A\) stays positive, CA's small-time bound remains stronger for producing a positive scalar contrast. When \(A\to0\), SM17 removes CA's fixed absolute error, but its logarithmic rate is much larger than \(A\) and cannot pay a physical odd-minus-even comparison by subtraction.

PX supplies a further independent limitation: a positive scalar contrast need not be bounded above by the original physical fourth deficit. Nothing in this note removes the discarded-even cost in PX20. The complete coordinate output also contains information absent from the scalar; no bound here transfers upward to that richer sigma-field.

The proof applies directly to each fixed finite source and observation set in the prescribed infinite critical free state by finite-volume convergence of the joint spin law. Its constants do not depend on the finite-volume approximation. It does not establish a full field limit or exchange an infinite observation limit with a noiseless one.

## Provenance

The original scalar construction, even inserted moment hierarchy, source moments, and actual likelihood lower bound are CA1--CA14 in [retained-response-24.md](retained-response-24.md). The anchored pairing input retains the primary-source attribution given there. SM5 is the added odd inserted hierarchy, with its full path/cycle contraction above. SM9 follows from the elementary annular maximum principle, whose iteration is included explicitly. SM11--SM19 are the new Fourier-smoothing and source-collapse consequences.

The original critical observation mesh and its collective dependence are VG in [overlap-signal-23.md](overlap-signal-23.md) and MP in [overlap-signal-24.md](overlap-signal-24.md). The physical compression obstruction and corrected bookkeeping are PX in [overlap-compression-24.md](overlap-compression-24.md). The divergent crude full cumulant sum in AP10 of [overlap-appell-24.md](overlap-appell-24.md) is consistent with this proof: no such sum is used.

The companion [overlap-compression-25.md](overlap-compression-25.md) develops the signed-envelope and fixed-rank extension of this analytic-continuation mechanism. The scalar growing-time estimate SM19 is proved here with its explicit original source parameter.

No independent audit of an unchanged theorem, numerical example scan, remote write, or existing-file edit was performed. The original critical full-coordinate response, scale-uniform positive signal, fixed pure-power normalization, full real-spacing field convergence, all Schwartz mixed moments, complete OS property, and Möbius/SCT covariance remain open.

