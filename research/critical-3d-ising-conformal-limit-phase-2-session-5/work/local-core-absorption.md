# Exact local absorption and a uniformly contracting distant remainder

Date: 2026-10-29 (UTC). Research continuation for Phase 2, session 5, from `main@56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete unit entry was reread. This is an author derivation. It extends the proved construction in [strong-core-decimation.md](strong-core-decimation.md); it does not claim a critical fixed point or a solution of the original problem.

## 1. What changes from the finite-depth result

The amplification in ST26 came from leaving every generated interaction in the small remainder, including its short-range part. The strong core is already allowed to contain arbitrary range-one many-spin interactions. There is therefore no reason to charge the generated range-one part to the distant remainder.

With this exact reassignment, a sufficiently large but fixed blocking factor gives

\[
\|W_{j+1}\|_a\le\kappa\|W_j\|_a,
\qquad 0<\kappa\le\tfrac12,
\qquad \operatorname{range}_\infty\Phi_j\le1,
\tag{LA1}
\]

for every finite iteration index `j`. The constants and the smallness threshold are independent of the finite alphabet and of the strength of the core. All generated terms remain in the action. This removes the finite-depth restriction on the **distant interaction**, while the core and the alphabet can grow without bound.

An important distinction is maintained throughout: (LA1) contracts a chosen tail representation after allowing an unrestricted local core. It does not contract the whole interaction, compare two critical Gibbs states, identify irrelevant eigenvectors, or produce a limit in a fixed state space. In particular, finite-range models have zero distant remainder from the outset, regardless of their critical behavior.

## 2. The exponent available in the preceding localization proof

Use the conventions of ST3: positive log weights, positive product reference measures, labelled finite supports, infinity diameter, and

\[
\|W\|_a=\sup_i\sum_{X\ni i}e^{a\operatorname{diam}X}\|W_X\|_\infty.
\]

Let the core have range `R`, and choose hidden sites at mutual distance greater than `R`. Set

\[
K_t=\sup_{n\ge0}(n+1)^3e^{-tn},\qquad
\varepsilon_0^*(a)=\min\{1,(4K_{a/2})^{-1}\}.
\tag{LA2}
\]

The proof of ST14--ST21 in fact works with **any** output exponent

\[
0<s<a/4.
\tag{LA3}
\]

Here are the constants, so that this extension does not rely on an unstated change of norm:

\[
\begin{split}
A(a,R,s)&=e^{2sR}(2R+1)^3,\\
B(a,R,s)&=4e^{a/2+2sR}K_{a-s}
 \sum_{r\ge1}[2(r+R)+1]^3e^{-(a/2-2s)r}.
\end{split}
\tag{LA4}
\]

The series converges by (LA3). For two remainders of norm at most `epsilon <= epsilon_0^*(a)`, their exact output action difference has the explicit radius-telescope representation

\[
\|\Psi\|_s\le
\left[A(a,R,s)+
 \frac{B(a,R,s)\varepsilon}{1-2K_{a/2}\varepsilon}\right]
\|\Delta W\|_a.
\tag{LA5}
\]

To see the only exponent-dependent points, the radius-`r` output support has diameter at most `diam X+2(r+R)`, while its shell amplitude is bounded by
`4 epsilon |X| ||Delta W_X|| exp[-a(r-1)/2]/(1-theta)`.
The support count contributes `[2(r+R)+1]^3`, the cardinality factor is absorbed by `K_(a-s)`, and the remaining radius factor is exactly `exp[-(a/2-2s)r]`. The hidden comparison and the exact telescope are unchanged. The entire complete action, rather than a finite Taylor expansion, is represented.

Specialize henceforth to

\[
R=1,\qquad s=3a/16,\qquad \lambda=a/16,
\qquad C_a=A(a,1,s)+2B(a,1,s)\varepsilon_0^*(a).
\tag{LA6}
\]

For an input remainder of norm `epsilon`, take the other input to be zero in (LA5). Its exact correction after integration has a specified labelled representation satisfying

\[
\|\Psi(W)\|_s\le C_a\varepsilon.
\tag{LA7}
\]

This particular representation is the one used for the subsequent support split. Interaction representations are not silently identified with arbitrary gauges.

## 3. Geometry of the exact transformation

Choose a fixed even integer `b>=8`. Integrate the old variables on

\[
A=2\mathbb Z^3,
\qquad U=\mathbb Z^3\setminus A,
\tag{LA8}
\]

and group the survivors in `B_z=bz+{0,...,b-1}^3` into one new variable. The hidden separation is two, so no range-one core term contains two hidden sites. Its conditional core law is an exact product, as required by ST5. Exact integration of the core gives a range-two interaction `Phi'` on the survivors.

Every new block contains exactly

\[
r_b=7b^3/8
\tag{LA9}
\]

surviving old sites. Thus a common input alphabet of size `q` becomes `q^(r_b)`. The same estimates apply to the sparser choice `A=b Z^3`, in which case replace `r_b` by `b^3-1`; using (LA8) removes a fixed fraction `1/8` at each stage.

For a nonempty old visible support `T`, let

\[
\bar T=\{z:T\cap B_z\ne\varnothing\},\quad
n=\operatorname{diam}T,\quad d=\operatorname{diam}\bar T.
\]

Two elementary bounds will be used separately:

\[
d\le1+n/b,\qquad
d>1\ \Longrightarrow\ n\ge b+1.
\tag{LA10}
\]

For the second, two block indices differing by at least two in some coordinate force two old coordinates to differ by at least `b+1`. In particular, the range-two core becomes range one under regrouping.

Let `G_b` denote this exact relabelling of arguments. Split the labelled regrouped correction according to its **permitted coarse support**:

\[
\begin{split}
\Phi_{\rm new}&=G_b\Phi'
   +\mathcal P_{\le1}G_b\Psi(W),\\
W_{\rm new}&=\mathcal P_{>1}G_b\Psi(W).
\end{split}
\tag{LA11}
\]

There is no discarded term in (LA11). An infinite collection of short labelled terms is uniformly summable at each site by (LA7), so it can equally be merged into the finitely many possible range-one supports around that site. Additive scalars are treated as in ST6--ST8.

## 4. Tail contraction

For `b>=8`, one has `a/b+lambda<=s`. On the nonlocal supports in (LA10),

\[
\begin{split}
e^{ad}\mathbf1_{d>1}
&\le e^a e^{an/b}\mathbf1_{n\ge b+1}\\
&\le e^a e^{-\lambda(b+1)}e^{(a/b+\lambda)n}\\
&\le e^a e^{-\lambda(b+1)}e^{sn}.
\end{split}
\tag{LA12}
\]

Sum over the old sites in a fixed new block. There are at most `b^3` of them; this bounds every term whose coarse support contains that block, even if a term is counted more than once. Consequently,

\[
\boxed{\quad
\|W_{\rm new}\|_a\le
e^a b^3 e^{-a(b+1)/16}\|\Psi(W)\|_{3a/16}
\le\kappa(a,b)\|W\|_a,
\quad}
\tag{LA13}
\]

where

\[
\kappa(a,b)=e^a b^3 e^{-a(b+1)/16}C_a.
\tag{LA14}
\]

For fixed `a>0`, the right-hand side tends to zero as even `b` tends to infinity. Choose once and for all an even `b>=8` with `kappa(a,b)<=1/2`. This is a finite choice depending only on `a`; it is independent of the starting separator scale, of the alphabet, and of the core strength.

The local part does not enjoy or need this small factor. It is retained in the core. With `M=||Phi||_0`, the deliberately coarse bound ST7 and the same block count give

\[
\|\Phi_{\rm new}\|_0
\le55b^3M+b^3C_a\varepsilon.
\tag{LA15}
\]

This bound is finite at every finite stage, with no claim that it stays uniformly bounded as the number of stages grows.

## 5. Arbitrarily many exact stages

Start from any complete interaction `Phi_0+W_0` of range-one core and `epsilon_0=||W_0||_a<=epsilon_0^*(a)`. Repeat (LA8)--(LA11), using the same geometry, exponent, and blocking factor at every step. By induction,

\[
\boxed{
\begin{gathered}
\varepsilon_j\le\kappa^j\varepsilon_0,\qquad
\operatorname{range}_\infty\Phi_j\le1,\qquad
q_j=q_0^{r_b^j},\\
M_j\le D^jM_0+
b^3C_a\varepsilon_0\frac{D^j-\kappa^j}{D-\kappa},
\qquad D=55b^3.
\end{gathered}}
\tag{LA16}
\]

The smallness hypothesis is automatic at the next step because the remainder decreases. There is no upper bound on the finite integer `j` in (LA16). The original physical block side grows by `b^j`; the fraction of the original site variables still retained is `(7/8)^j`. Each retained coarse variable is nevertheless an uncompressed record of all its surviving old variables.

For the actual full-cell separator input BIL32 used in ST29, one has

\[
q_0=2^{(m-1)^3},\qquad
\varepsilon_0\le C_0m^3e^{-cm}.
\]

Choose `m` large enough that the latter is at most `epsilon_0^*(a)`. Then, for **every finite** `j`,

\[
\|W_j\|_a\le\kappa^j C_0m^3e^{-cm}.
\tag{LA17}
\]

The first new hidden set consists of the old separator together with the entire cell interiors whose cell indices lie in `2 Z^3`. It therefore genuinely integrates part of the previous strong core. Later integrations use the whole generated action. The result also covers arbitrary small real many-spin perturbations of the initial action, even when no ferromagnetic latent representation exists.

The finite-volume identities pass to infinite-volume specifications exactly as in ST Section 5.1. Conditional hidden uniqueness holds for each retained record, and all relative interaction sums are absolutely convergent. Regrouping and the support split preserve the exact DLR marginal. At stage `j`, the new specification describes the actual marginal obtained by the preceding `j` integrations. No infinite-stage random variable, limiting core, or uniform tightness on the changing alphabets is supplied by this induction.

## 6. What the derivative says, and what it does not

Keep the input core fixed. The specified representation of the exact correction has the decomposition

\[
\Psi(W)=\mathcal L(W)+\mathcal N(W),
\qquad
\|\mathcal L(W)\|_s\le A(a,1,s)\|W\|_a,
\tag{LA18}
\]

where `L` is the actual conditional product average in ST31. Replacing `a/8` by `s` in the proof of ST33--ST35 gives

\[
\|\mathcal N(W)\|_s\le C_a^{\rm nl}\|W\|_a^2,
\qquad
C_a^{\rm nl}=A(a,1,s)K_{a-s}+B(a,1,s).
\tag{LA19}
\]

The radius-zero and radius-shell labels used for (LA19) are the same as for (LA7), so projecting these particular representations is legitimate. With
`F_b=e^a b^3 exp[-a(b+1)/16]`,

\[
\begin{split}
W_{\rm new}
&=\mathcal P_{>1}G_b\mathcal L(W)
  +\mathcal P_{>1}G_b\mathcal N(W),\\
\|\mathcal P_{>1}G_b\mathcal L(W)\|_a
&\le F_b A(a,1,s)\|W\|_a,\\
\|\mathcal P_{>1}G_b\mathcal N(W)\|_a
&\le F_b C_a^{\rm nl}\|W\|_a^2.
\end{split}
\tag{LA20}
\]

Thus the derivative of the distant component at zero is explicitly small. The simultaneous local component is added to the core and is not subject to this contraction. The core changes at the next stage, so (LA20) is not a comparison theorem for two full trajectories. Nor does ST's existence of a small representation for an action difference imply that arbitrary separately gauged tails have a small difference. Neither stronger claim is needed for (LA16).

## 7. Consequence for the next research step

The former depth budget was a consequence of the chosen decomposition, rather than a necessary loss of complete-action locality. Local absorption resolves that issue. The principal remaining difficulty moves fully into the strong variables: their state spaces, the physically relevant observables, and their critical response must be controlled at growing scales.

The companion [surface-fiber-renormalization.md](surface-fiber-renormalization.md) develops a different transformation which also keeps additive block observables and reduces the amount of retained state information. The [boundary-information-barrier.md](boundary-information-barrier.md) identifies an unavoidable area cost when a decoder is asked to reconstruct the complete boundary-conditioned block law. These are distinct from a source-only approximation.

None of (LA1)--(LA20) proves non-Gaussianity of the requested scaling limit, a fixed pure-power field normalization, full-mesh uniqueness, OS positivity in the limit, or special conformal covariance. The result is a complete-action stability statement and a correction of the earlier finite-depth limitation, with the remaining degrees of freedom displayed explicitly.
