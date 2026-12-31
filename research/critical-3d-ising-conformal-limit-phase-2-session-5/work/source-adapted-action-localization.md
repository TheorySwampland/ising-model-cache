# Source-adapted complete actions with the original Ising variance budget

Date: 2026-10-28 (America/Los_Angeles). Session-5 batch-6 forward
exploration at `TheorySwampland/ising-model-cache@cc76a93ecf8eb9eecfefd60f5b6348d2a19e5200`.
The current unit entry was read in full. Published CA, QL, TH, GT,
and FE are used as established inputs, without an independent audit
or retesting of their unchanged proofs. This is an author derivation,
not a claim of literature priority. The original conformal-limit
proposition remains open.

## 1. Results and the modification being made

There are two improvements to the previous complete-source comparison.

First, Ding--Song--Sun's **boundary-influence theorem**, applied to
the original spins under the actual magnetic source, improves QL's
final Ising-boundary comparison. Its normalized physical-source
error is bounded uniformly over real source strengths. The source
mass ratio costs the boundary magnetization multiplied by the
physical source coefficients; it does not cost the exponential of
their full `L^1` norm.

Second, one can remove that exponential cost from the remaining CA
comparison by modifying the approximating action. For a specified
finite family of physical probes, add a positive smooth cutoff
factor depending on their observed values. Its parameters are chosen
using the **actual original-model DSS quadratic source budget**.
The resulting law is a complete finite-range Gibbs perturbation of
CA. Its corrected source Hellinger and weighted density errors are
bounded by the zero-source Hellinger error and a controlled original
tail. No source-moment hypothesis is imposed on the unmodified CA
approximant.

For a fixed finite probe family with bounded variance budgets, the
additional source cost in the required action range is
`exp(O(sqrt(log(1/epsilon))))`, in place of
`exp(K_L ||h||_1)`. The original boundary collar and geometric
zero-source range cost remain. The added action term is supported
on the chosen finite observation window. It is smooth, has bounded
first derivatives, and is unbounded below with at most linear
growth. It breaks translation invariance and depends on the chosen
source family. This is not a theorem that the original CA action
already has the improved source budget, nor a translation-invariant
construction for all field sources at once.

## 2. Model and original source budgets

Keep the original zero-field critical Ising state and normalized
Gaussian block coordinate:

\[
 X_z=M_{B_z}/s_L,\qquad |X_z|\le K_L=L^3/s_L,
 \qquad Y=X+\sqrt t\,Z,
 \qquad P=P_{L,t}.
 \tag{SL1}
\]

For finite coarse coefficient vectors `v`, let

\[
 C^X_{zw}:=E[X_zX_w],\qquad
 A(v):=\sum_{z,w}|v_zv_w|C^X_{zw},\qquad
 V_t(v):=A(v)+t\|v\|_2^2.
 \tag{SL2}
\]

The matrix `C^X` is the actual original block covariance. Its entries
are nonnegative and it is positive semidefinite. FE's application of
Ding--Song--Sun Corollary 1.3 to the original spins gives

\[
 \log E_Pe^{v\cdot Y}\le\tfrac12V_t(v),\qquad
 \sqrt{V_t(v+w)}\le\sqrt{V_t(v)}+\sqrt{V_t(w)}.
 \tag{SL3}
\]

The second inequality follows from
`|v+w|<=|v|+|w|`, nonnegative covariance entries, and
Cauchy--Schwarz for `C^X+tI`. These facts do not assume that the
block posterior or a CA approximant is ferromagnetic.

For a finite source `h`, write

\[
 w_h(Y):=e^{h\cdot Y-t\|h\|_2^2/2},\qquad
 G_P(h):=E_Pw_h=E e^{h\cdot X},\qquad
 1\le G_P(h)\le e^{A(h)/2}.
 \tag{SL4}
\]

This is the corrected positive source measure used by GT. Its
normalization, followed by translation by `-t h`, gives the true
observation of the original spins tilted by `exp(h dot X)`.

### Why a new ingredient is needed

Closeness in unweighted density or relative entropy, together with
source bounds only for `P`, does not by itself transfer source
bounds to an arbitrary approximant. For example, on any finite
output window let `P` be a true Gaussian convolution, let `v` be a
unit vector, and put

`Q_epsilon=(1-epsilon)P+epsilon T_(Mv)P`.

Then `TV(P,Q_epsilon)<=epsilon`, and convexity plus the Gaussian
channel give
`D(Q_epsilon||P)<=epsilon M^2/(2t)`, while
`D(P||Q_epsilon)<=-log(1-epsilon)`. But its source-mass ratio at `h`
is `1-epsilon+epsilon exp(M h dot v)`. Taking
`M=2 log(1/epsilon)/(h dot v)` when `h dot v>0` makes this ratio
diverge while both entropy errors vanish. This is not asserted to
be a CA counterexample; it explains why the general inference from
weak error bounds and the reference source budget is insufficient.

## 3. A direct improvement to the original Ising boundary comparison

Let `B` be a finite original spin region containing the physical
support of an output window `A`. Write
`m_B^+(x)=E_(gamma_B^+) sigma_x`, and let
`R_B^pi` be the true Gaussian observation of an arbitrary mixture
of the original Ising kernels `gamma_B^eta`, with mixing law `pi`
on the finite spin boundary. This includes the boundary mixture in
QL. Let `P_A` be the actual output marginal.

For the physical source `h dot X`, write its fine-spin coefficients
as `w_x=h_z/s_L` for `x in B_z`. Define

\[
 q_B(A):=\min\{1,\sum_{x\in V_A}m_B^+(x)\},\qquad
 b_B(h):=\sum_{x\in V_A}|w_x|m_B^+(x).
 \tag{SL5}
\]

Ding--Song--Sun Theorem 1.1, or its boundary form (1.2), says that
the difference of the plus- and minus-boundary spin means under
any fixed signed interior field is at most its zero-field value.
Apply it to the source `u h dot X`, for every `0<=u<=1`.
Original Ising monotone coupling therefore compares **any two**
boundary mixtures at that source with disagreement probability at
site `x` at most `m_B^+(x)`.

Physically tilting `R_B^pi` merely reweights its boundary mixing law
and replaces each inside kernel by `gamma_B^(eta,h)`. The actual
physically tilted state has the same inside kernels with another
boundary mixing law. Consequently

\[
 \|\mathcal C_h R_B^\pi-\mathcal C_h P_A\|_{\rm TV}
       \le q_B(A),\qquad
 |\log G_{R_B^\pi}(h)-\log G_P(h)|\le2b_B(h).
 \tag{SL6}
\]

The first bound is uniform over all real `h`. The second follows
by integrating, from zero to one, the difference of expectations
of `h dot X`: each original spin mean differs by at most
`2m_B^+(x)`. No posterior covariance estimate is used.

Suppose each target spin has a radius-`r` fine cube inside `B`.
Then `m_B^+(x)<=m_+(r)` as in QL, and the same source-dependent
coupling gives

\[
 H^2(\mathcal C_hR_B^\pi,\mathcal C_hP_A)
 \le D_B(A,t):=
 \min\{2q_B(A),\ K_L^2|A|m_+(r)/t\}.
 \tag{SL7}
\]

For the Gaussian option, couple the physically tilted latent
vectors using the same monotone coupling. Their mean-square output
mean difference is at most `4K_L^2 |A| m_+(r)`. Gaussian Hellinger
distance is bounded by this quantity divided by `4t`.

Let `mathfrak H_(t,h)` denote the corrected source Hellinger
distance of QL17/GT15. For finite measures of masses `a,b`, its
square decomposes as
`(sqrt(a)-sqrt(b))^2+sqrt(ab) H^2(normalized laws)`.
Combining (SL4), (SL6), and (SL7) yields

\[
 \boxed{\quad
 \mathfrak H_{t,h}(R_B^\pi,P_A)^2
 \le e^{A(h)/2}
   \left[(e^{b_B(h)}-1)^2+e^{b_B(h)}D_B(A,t)\right].
 \quad}
 \tag{SL8}
\]

In particular `b_B(h)<=K_L||h||_1 m_+(r)`. This replaces the
unattenuated `K_L||h||_1` in QL's last comparison by a boundary
error. It improves that leg for the unchanged CA comparison, but
does not supply a moment bound for the remaining CA or tiled-lift
legs. The construction below handles those legs by modifying the
approximating action.

## 4. Choose a finite probe family and a smooth positive cutoff

Let `v_1,...,v_m` be nonzero finite coefficient vectors supported in
a finite observation window `A`. They represent physical probes
`U_j=v_j dot X`; their observed versions are
`F_j(Y)=v_j dot Y`. Protect the entire source box

\[
 h_\theta=\sum_{j=1}^m\theta_jv_j,\qquad
 |\theta_j|\le a_j,\quad a_j>0.
 \tag{SL9}
\]

For later polynomial responses, this box can be chosen strictly
larger than the requested source box. Define finite budgets

\[
 V_j:=V_t(v_j),\qquad
 A_*:=\sup_{\theta\text{ in (SL9)}}A(h_\theta),\qquad
 V_*:=\sup_{\theta\text{ in (SL9)}}V_t(h_\theta),\qquad
 S:=\sum_ja_j\sqrt{V_j}.
 \tag{SL10}
\]

One may use the explicit upper bounds
`A_*<=(sum_j a_j sqrt(A(v_j)))^2` and `V_*<=S^2`.
All budgets refer to the actual original model. They do not involve
the a priori bound `K_L||h||_1`.

Choose numbers `s_j>0` and set

\[
 \lambda_j=\frac{s_j}{\sqrt{V_j}},\qquad
 M_j=\sqrt{V_j}(\sqrt{V_*}+s_j),\qquad
 \psi_j(x)=\frac1{\lambda_j}
       \log\big(1+e^{\lambda_j(x-M_j)}
                   +e^{\lambda_j(-x-M_j)}\big).
 \tag{SL11}
\]

Every `V_j` is positive because `t>0` and `v_j` is nonzero.
The functions are smooth, even, and nonnegative. They satisfy

\[
 \psi_j(x)\ge(|x|-M_j)_+,\qquad
 |\psi_j'(x)|\le1,\qquad
 \psi_j(x)\le |x|+\frac{\log3}{\lambda_j}.
 \tag{SL12}
\]

Define a single full finite-window action term and its positive
factor by

\[
 \Psi_A(Y):=-\sum_ja_j\psi_j(F_j(Y)),\qquad
 \chi(Y):=e^{\Psi_A(Y)}\in(0,1],\qquad
 Q^\chi:=\frac{\chi Q}{Z_\chi},\quad Z_\chi:=E_Q\chi.
 \tag{SL13}
\]

Here `Q` may be any CA Gibbs choice on the full coarse lattice;
the comparison below uses its marginal on `A`. The same cutoff
works for every source in (SL9), and the complete nonlinear term
`Psi_A` is retained without expansion or truncation.

## 5. The original DSS budget pays the cutoff bias

Let

\[
 u:=\sum_j\frac{2a_j\sqrt{V_j}}{s_j}e^{-s_j^2/2},\qquad
 \mathsf C:=e^{A_*/4},\qquad
 \mathsf B:=\sum_ja_jM_j.
 \tag{SL14}
\]

The exact source estimates needed below are

\[
 \boxed{\quad
 E_P(1-\chi)\le u,\qquad
 \sup_{\theta\text{ in (SL9)}}E_P[w_{h_\theta}(1-\chi)]
      \le\mathsf C^2u,\qquad
 w_{h_\theta}\chi\le e^{\mathsf B}\quad\text{pointwise}.
 \quad}
 \tag{SL15}
\]

Here is the full calculation. Since
`1-exp(-sum a_j psi_j)<=sum a_j psi_j` and `log(1+x)<=x`,

`1-chi <= sum_j (a_j/lambda_j) exp(-lambda_j M_j)
                         [exp(lambda_j F_j)+exp(-lambda_j F_j)]`.

For any protected `h`, the triangle property in (SL3) gives

\[
 E_P[w_h e^{\pm\lambda_jF_j}]
 \le\exp\left\{\tfrac12A(h)
       +\lambda_j\sqrt{V_t(h)V_j}
       +\tfrac12\lambda_j^2V_j\right\}.
 \tag{SL16}
\]

After multiplication by `exp(-lambda_j M_j)`, the last two terms
are at most `-s_j^2/2`. Summing gives the weighted assertion in
(SL15); at `h=0`, its factor `mathsf C^2` can be replaced by one.
Finally, `|theta_j|<=a_j` and (SL12) give

`theta_j F_j-a_j psi_j(F_j)<=a_j M_j`.

The Gaussian correction in `w_h` is nonpositive, so this proves
the pointwise bound. This argument uses the true original source
moments only. No moment estimate for the unmodified `Q` occurs.

## 6. Corrected Hellinger, normalization, and weighted density comparison

Let

\[
 \delta:=H(P_A,Q_A),\qquad
 d:=\|P_A-Q_A\|_{\rm TV}\le\delta,\qquad
 b:=1-u-d>0,\qquad z:=e^{\mathsf B/2}\delta.
 \tag{SL17}
\]

Because `0<=chi<=1`, its expectations under `P` and `Q` differ by
at most `d`. Hence

\[
 b\le Z_\chi\le1.
 \tag{SL18}
\]

For a protected source, compare the three square-root densities
`sqrt(w_h chi q)`, `sqrt(w_h chi p)`, and `sqrt(w_h p)`.
Their first distance is at most `z` by the pointwise bound in
(SL15). Their second distance is at most `mathsf C sqrt(u)`, since
`(1-sqrt(chi))^2<=1-chi`. The square-root norm of `w_h p` is at
most `mathsf C`. Normalizing `chi q` by `Z_chi` therefore gives

\[
 \boxed{\quad
 \sup_{\theta\text{ in (SL9)}}
 \mathfrak H_{t,h_\theta}(Q_A^\chi,P_A)
 \le\frac{z+\mathsf C\sqrt u+\mathsf C(u+d)}{\sqrt b}.
 \quad}
 \tag{SL19}
\]

The last term pays the normalization: since `Z_chi<=1`,
`1-sqrt(Z_chi)<=1-Z_chi<=u+d`. Thus the normalizer is not treated
as fixed or omitted.

There is also a weighted `L^1` bound useful for source responses.
The masses of `w_h chi p` and `w_h chi q` have square roots at
most `mathsf C` and `mathsf C+z`, respectively. Cauchy--Schwarz
therefore bounds
`integral w_h chi |q-p|` by `z(2 mathsf C+z)`.
Use

`chi q-Z_chi p = chi(q-p)+(chi-1)p+(1-Z_chi)p`

and (SL15)--(SL18) to obtain

\[
 \boxed{\quad
 \sup_{\theta\text{ in (SL9)}}
 V_{t,h_\theta}(Q_A^\chi,P_A)
 \le\frac{z(2\mathsf C+z)+\mathsf C^2(2u+d)}b,
 \quad}
 \tag{SL20}
\]

where `V_(t,h)(P,Q)=integral w_h |p-q|`. In particular, the same
bound controls the difference of corrected source masses. Since
`G_P(h)>=1`, it also bounds the total variation of the normalized
true physical-source law and the specified positive source
surrogate, after their common source translation.

Equations (SL19)--(SL20) are complete-density comparisons. They
modify the base action; they do not claim that the unmodified CA
law has inherited DSS source moments.

## 7. The modified law has the claimed full DLR action and tails

The definition of `Q^chi` is on the full lattice, with a finite
observable `chi` supported in `A`. Since `chi` is everywhere
positive and at most one, `0<Z_chi<=1` without any small-error
assumption. For any finite region `Delta`, disintegration gives

\[
 Q^\chi(dy_\Delta\mid y_{\Delta^c})
 =\frac{\chi(y_\Delta y_{\Delta^c})
             \gamma_\Delta^Q(dy_\Delta\mid y_{\Delta^c})}
        {\int\chi(uy_{\Delta^c})
             \gamma_\Delta^Q(du\mid y_{\Delta^c})}.
 \tag{SL21}
\]

The denominator is finite and strictly positive for every finite
exterior record needed by the finite-range specification. If `A`
does not meet `Delta`, the factor cancels. Otherwise (SL21) is
exactly the DLR kernel for the full CA interaction plus the one
potential `Psi_A` in (SL13). This proves the Gibbs assertion
directly; no existence theorem for arbitrary unbounded potentials
has been invoked.

The added potential is nonpositive and, by (SL12), grows at most
linearly in its finitely many coordinates. It strengthens, rather
than destroys, integrability. More explicitly, put

\[
 c_i:=\sum_ja_j|v_{j,i}|,\qquad
 |\partial_i\Psi_A|\le c_i,\qquad
 \left|S_i^{Q^\chi}(y)+\frac{y_i}{t}\right|
       \le\frac{K_L}{t}+c_i.
 \tag{SL22}
\]

The last inequality is CA9 plus the complete new force. Integrating
it and normalizing gives the same Gaussian one-site envelopes as
CA10, with `K_L` replaced at site `i` by `K_L+t c_i`. They hold
for every exterior record; outside `A`, `c_i=0`. In particular the
modified laws have finite exponential moments of every finite
linear probe.

The interaction range is at most
`max(n-1,diam_infinity(A))`. The new term has infinite supremum
norm, so it is not included in CA's old bounded-interaction norm
estimate without modification. It is a finite-window perturbation,
not a translation-invariant added potential at every translate.

## 8. The added force is small in the true law, including the correct source shift

The explicit derivative in (SL11) obeys

\[
 |\psi_j'(F_j)|^2
 \le e^{-\lambda_jM_j}
             (e^{\lambda_jF_j}+e^{-\lambda_jF_j}).
 \tag{SL23}
\]

Apply (SL16) to obtain the source-weighted estimate

\[
 \sup_{\theta\text{ in (SL9)}}
 E_P[w_{h_\theta}|\psi_j'(F_j)|^2]
       \le2\mathsf C^2 e^{-s_j^2/2}.
 \tag{SL24}
\]

At zero source the factor `mathsf C^2` can be replaced by one.
For any finite output direction `b`, Minkowski therefore gives

\[
 \left(E_P[w_h|\partial_b\Psi_A(Y)|^2]\right)^{1/2}
 \le\sqrt2\,\mathsf C
       \sum_ja_j|b\cdot v_j|e^{-s_j^2/4}.
 \tag{SL25}
\]

The corresponding vector-force bound replaces `|b dot v_j|` by
`||v_j||_2` and uses the `L^2(P;ell^2(A))` norm. These are norms
of the full assembled added force; no independence of the probes
or cancellation of their correlations is assumed.

The distinction between observed and physical source laws matters.
The positive source operation is

`C_hQ=T_(-t h)(exp(h dot Y)Q/E_Q exp(h dot Y))`.

The new force in `C_h(Q^chi)` relative to `C_hQ` is consequently
`grad Psi_A(y+t h)`, rather than `grad Psi_A(y)`. Since
`G_P(h)>=1`, the exact identity

\[
 E_{\mathcal C_hP}
     |\partial_b\Psi_A(Y+t h)|^2
 =\frac{E_P[w_h|\partial_b\Psi_A(Y)|^2]}{G_P(h)}
 \tag{SL26}
\]

shows that (SL25) is also a true physical-source force bound, with
the correct translated argument. A claim about the unshifted
`partial_b Psi_A(Y)` under `C_hP` would require paying the additional
probe shifts `t v_j dot h`; no such substitution is made here.

If desired, the existing CA force error can be added to this new
term. Write `J=E_P|S_i^Q-s_i^P|^2`. The ordinary output-tilt
likelihood is `w_h/G_P(h)` and has `L^3(P)` norm at most
`exp(3A(h)/2+t||h||_2^2)`. CA's Gaussian conditional-expectation
bound gives `||S_i^Q-s_i^P||_6<=2||Z||_6/sqrt(t)`. Hölder and
`L^2/L^6` interpolation then yield

\[
 E_{\mathcal C_hP}
   |S_i^Q(Y+t h)-s_i^P(Y+t h)|^2
 \le2\|Z\|_6 t^{-1/2}
           e^{3A(h)/2+t\|h\|_2^2}\sqrt J.
 \tag{SL27}
\]

The linear source terms in the two complete source scores cancel.
Combining (SL25)--(SL27) therefore controls the full modified
source-score difference by the established CA error and the new
small cutoff force. For summed directions the corresponding
coefficient norm must still be paid.

## 9. Explicit error and range choices without K_L times the source L1 norm

Here is one uniform choice of the cutoff parameters. Let
`0<epsilon<=1/2`, use the common value

\[
 s_j=s:=\sqrt{2\log\frac{128\mathsf C^2(1+S)}{\epsilon^2}},
 \qquad
 \mathsf B=S(\sqrt{V_*}+s),\qquad
 \delta_\epsilon:=\frac{\epsilon}{16\mathsf C}
                                      e^{-\mathsf B/2}.
 \tag{SL28}
\]

Then `s>1` and
`u<=(2S/s)exp(-s^2/2)<=epsilon^2/(64 mathsf C^2)`.
If the base approximant satisfies

\[
 H(P_A,Q_A)\le\delta_\epsilon,
 \tag{SL29}
\]

then `u+d<1/2`, and direct substitution in (SL19)--(SL20) gives

\[
 \boxed{\quad
 \sup_{\theta\text{ in (SL9)}}
       \mathfrak H_{t,h_\theta}(Q_A^\chi,P_A)\le\epsilon,
 \qquad
 \sup_{\theta\text{ in (SL9)}}
       V_{t,h_\theta}(Q_A^\chi,P_A)\le\epsilon.
 \quad}
 \tag{SL30}
\]

For the weighted `L^1` substitution it is useful that
`mathsf B>=V_*>=A_*`, since `S>=sqrt(V_*)`. Thus the normalization
contribution `mathsf C^2 d` is also controlled by the selected
`delta_epsilon`; the large source mass is not left unpaid.

QL24 now supplies an explicit sufficient action range. Suppose `A`
fits in a coarse cube of side `a`, set

`D_A=min(2L^3|A|,K_L^2|A|/t)`,

and choose a fine boundary collar with

\[
 \begin{split}
 &m_+(r)\le\frac{\delta_\epsilon^2}{9D_A},\qquad
      \ell=a+2\lceil r/L\rceil,\\
 &n\ge\max\left\{a,
       9\delta_\epsilon^{-2}
            \max\{2s(A),c_*L^2(\ell+1)^3\}\right\}.
 \end{split}
 \tag{SL31}
\]

Here `s(A)` is the sum of coordinate spans and
`c_*=6 log 2+18 beta_c`, as in QL. QL's three zero-source
Hellinger terms are then each at most `delta_epsilon/3`.
The added cutoff support has diameter at most `a-1<=n-1`, so it
does not increase this chosen range.

At a given collar, the second-line sufficient size is

\[
 n\ge2304\,\mathsf C^2\epsilon^{-2}e^{\mathsf B}
            \max\{2s(A),c_*L^2(\ell+1)^3\},
 \quad\text{together with }n\ge a.
 \tag{SL32}
\]

If the number of probes, their source-box widths, and their original
variance budgets remain bounded across scales, then
`S,A_*,V_*` remain bounded and

`mathsf B=O(sqrt(log(1/epsilon)))`.

This removes the previous exponential in `K_L||h||_1`. For an
inverse-polynomial target error in a physical scale, the explicit
multiplicative source factor in (SL32) is subpolynomial in that
scale. This statement is conditional on the stated variance
budgets, which FE supplies for suitable fixed finite collections
of variance-normalized probes. It is not a claim for every source
coefficient vector on the full window.

The original boundary radius is still specified through
`m_+(r;beta_c)`. No power law, algorithm for `beta_c`, or stability
estimate for the inverse of that boundary modulus is asserted.
In particular, the effect of a changed error tolerance on that
implicit collar must still be retained.

The same explicit cutoff has a simple force budget. From
(SL25)--(SL28),

\[
 \sup_{\theta\text{ in (SL9)}}
 \|\nabla\Psi_A(Y+t h_\theta)\|_{L^2(\mathcal C_{h_\theta}P;\ell^2(A))}
 \le\frac{\epsilon}{8\sqrt{1+S}}
                          \sum_ja_j\|v_j\|_2
 \le\frac{\epsilon S}{8\sqrt{t(1+S)}}.
 \tag{SL33}
\]

Thus the complete additional force can vanish with the source metric
error, without an all-record smallness claim for the potential.

For one common positive noise interval, all parameters can instead
be selected using `V_(t_+)` for the variance budgets and `t_-` in
the boundary constant `D_A`. The same proof then works at every
noise in that interval. Existing TH/CA almost-every-noise force
selection can be intersected with these uniform source estimates;
the finite-window perturbation and its scale dependence must still
be kept in the description of the resulting actions.

## 10. Enlarged source boxes give polynomial responses of the protected probes

Suppose the requested source box is `|theta_j|<=H_j`. Protect
instead `a_j=H_j+rho_j` with fixed margins `rho_j>0`, and include
the resulting larger `A_*,V_*,S` in all preceding formulas.
For any multi-index `alpha`,

`|F^alpha| <= product_j(alpha_j! rho_j^(-alpha_j))
                                      exp(sum_j rho_j |F_j|)`.

The last exponential is bounded by the sum over the `2^m` signed
corners. If `E_*` is the right side of (SL20), this yields the
explicit bound

\[
 \begin{split}
 &\int |F^\alpha|w_{h_\theta}
                  |dQ_A^\chi-dP_A|\\
 &\quad\le
 \left(\prod_j\alpha_j!\rho_j^{-\alpha_j}\right)
 \sum_{\varepsilon\in\{\pm1\}^m}
 e^{\frac t2(\|h_{\theta+\varepsilon\rho}\|_2^2
                         -\|h_\theta\|_2^2)}E_*.
 \end{split}
 \tag{SL34}
\]

Every shifted coefficient lies in the protected box. The Gaussian
correction ratio is displayed and can be bounded by the finite
coefficient-norm budget of that larger box.

For corrected physical-source derivatives, let
`Gamma_(ij)=v_i dot v_j`. Differentiating the corrected weight
produces the finite polynomial specified by

\[
 \partial_\theta^\alpha
 e^{\theta\cdot F-t\theta^{\mathsf T}\Gamma\theta/2}
 =\mathcal H_\alpha(F-t\Gamma\theta;t\Gamma)
             e^{\theta\cdot F-t\theta^{\mathsf T}\Gamma\theta/2},
 \quad
 \mathcal H_\alpha(z;\Sigma)
 :=\left.\partial_u^\alpha
            e^{u\cdot z-u^{\mathsf T}\Sigma u/2}\right|_{u=0}.
 \tag{SL35}
\]

Applying (SL34) to its finitely many monomials bounds every fixed
mixed source derivative, uniformly on the requested smaller box.
Normalization and quotient rules then give the corresponding fixed
normalized responses, since the true corrected mass is at least
one and the approximating mass stays bounded away from zero by
(SL30) and GT17--GT18. This pays the enlarged source box and the
polynomial order explicitly. An extra observable outside the
protected probe family must be added to the family and its budget
paid; it is not controlled for free.

## 11. Interpretation and remaining requirements

The new law `Q^chi` is an approximation with a source-adapted full
action. It is generally not a Gaussian convolution of a positive
hidden spin law. Accordingly `C_h Q^chi` remains the positive GT
source surrogate. The comparison in (SL30) is with the true
physically tilted Ising observation, and never identifies the
surrogate with a nonexistent latent spin tilt.

All translated arguments and Gaussian source corrections are
retained. Adding the cutoff does not discard any CA multi-body
factor. Its full derivative is included, and (SL21) proves the
modified DLR law. The operation is a finite-window perturbation;
replicating it at every translate would define a different model
and is not justified by the proof above.

The construction controls a specified finite family of probes, or
a growing family only after paying the displayed `m,S,A_*,V_*`
and source-margin costs. Taking one probe for every coordinate of
a large window can make those budgets large. No uniform statement
over arbitrary Schwartz sources, a whole field-space ball, or an
unbounded collection of test functions is inferred here. The companion
[whole-field source barrier](whole-field-source-barriers.md) supplies a
separate Hilbert-ball construction with its explicit exponential-square
budget and finite-window action cost.

The source comparison is materially better than QL's original
all-record amplitude estimate when the physical variance budgets
are bounded while `K_L||h||_1` grows. The source-independent
geometric localization cost and the critical plus-boundary modulus
remain. These results do not provide a fixed-range critical RG,
a uniform bounded-potential norm, reflection positivity, or the
non-Gaussian conformal scaling limit.

## Sources and dependencies

1. Own-unit `work/gaussian-field-equivalence.md` (FE), FE8--FE12:
   the original signed-source quadratic bound. It is applied only
   to the original ferromagnetic Ising system.
2. Own-unit `work/complete-action-score-localization.md` (CA):
   complete Gibbs action and score, Gaussian integrability, and
   the true-law Gaussian score moment bounds.
3. Own-unit `work/quantitative-action-localization.md` (QL),
   especially QL24: the zero-source finite-window Hellinger modulus
   and its explicit original boundary costs.
4. Own-unit `work/gaussian-source-transport.md` (GT): corrected
   source Hellinger distance, normalization, deterministic source
   translation, and the distinction between true physical sources
   and positive source surrogates.
5. Jian Ding, Jian Song, and Rongfeng Sun, *A New Correlation
   Inequality for Ising models with external fields*,
   [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
   Theorem 1.1 and equation (1.2) for uniform original boundary
   influence under arbitrary signed fields; Corollary 1.3 for the
   original covariance bound underlying (SL3). These primary
   theorem statements were read at the scope used here.

The cutoff, its exact DLR perturbation, the normalization estimates,
and the source-shift force bounds are derived in this note. No
numerical experiment or unchanged proof was retested.
