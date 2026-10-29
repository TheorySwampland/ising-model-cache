# A boundary cap forces an original bulk fourth-cumulant deficit

Date: 2026-10-28 (America/Los_Angeles). Continuation baseline: `56d8b6748f6528c962bb6f63b45124b61c485f04`. The complete unit `ENTRY.md` and current status were reread. This is a new author derivation, without an independent review or a literature-novelty claim.

## 1. Result

Let `mu` be the specified infinite-volume critical free state, let `Lambda` be a finite box, and let

\[
F=\sum_{x\in\Lambda}f_x\sigma_x,\qquad
G=\sum_{y\notin\Lambda}g_y\sigma_y,
\qquad f_x,g_y\ge0
\tag{BC1}
\]

have finite support. The phrase positive source refers to their coefficients; the random variables themselves take both signs. Put

\[
C=\operatorname{Cov}_{\mu}(F,G),\qquad
M=\mathbb E_{\Lambda,+}F,\qquad
D_4(H)=-\kappa_{4,\mu}(H).
\]

The plus law in `M` has exactly the original physical exterior-neighbor edges. No interior shell is fixed, and no new coupling is introduced. If `C>0`, then `M>0` and

\[
\boxed{
D_4(F+G)\ge\frac{32}{9}\frac{C^3}{M^2}.
}
\tag{BC2}
\]

Both the covariance and the fourth cumulant on the left and right are in the original zero-field free state. The plus state supplies only an upper cap for an actual exterior-source response. This gives a quantitative boundary-to-bulk transfer, rather than another equivalent description of the boundary cap.

The subsequent [mixed-source-response.md](mixed-source-response.md) uses the multivariate Lee--Yang theorem to strengthen the coefficient `32/9` in BC2 to `6`. For the symmetric translated-block experiment BC3 below, the two exchanged mixed terms give coefficient `12` in BC4. The present note retains its complete scalar Lee--Yang finite-difference proof; its weaker coefficient requires no positive-real response representation.

For the concrete interior and exterior blocks

\[
F_R=S_{B_R},\quad
G_R=S_{4Re_1+B_R},\quad
\Lambda=B_{2R},\quad R\in\mathbb N,
\]

define

\[
V_R=\operatorname{Var}_{\mu}(F_R),\quad
u_R=\mathbb E_{B_{2R},+}F_R/\sqrt{V_R},\quad
\theta_R=\frac{\operatorname{Cov}_{\mu}(F_R,G_R)}{V_R}\in(0,1].
\tag{BC3}
\]

Then BC2 reads

\[
\boxed{
\frac{D_4(F_R+G_R)}{V_R^2}
\ge\frac{32}{9}\frac{\theta_R^3}{u_R^2}.
}
\tag{BC4}
\]

Section 5 transfers this to one fixed nonnegative smooth profile. A uniform lower bound for `theta_R` at every radius is not asserted here. The new result isolates that two-point geometric quantity explicitly. It does not prove `u_R` bounded or resolve the complete scaling-limit problem.

## 2. The global scalar Lee--Yang inequality

For every finite nonnegative weighted source `H` in a finite zero-field ferromagnetic Ising graph, the weighted Lee--Yang theorem and Hadamard product give

\[
\mathbb E e^{zH}
=e^{a z^2}\prod_j(1+z^2/\alpha_j^2),
\qquad a\ge0,\quad\alpha_j>0,\quad\sum_j\alpha_j^{-2}<\infty.
\tag{BC5}
\]

This is Newman [P1], Theorem 1 and Proposition 2. In the finite bounded-spin setting the optional Gaussian factor can be omitted, but retaining it makes no difference. Differentiating at zero gives

\[
\tfrac12\operatorname{Var}(H)=a+\sum_j\alpha_j^{-2},
\qquad D_4(H)=12\sum_j\alpha_j^{-4}.
\]

The elementary inequalities `r-r^2/2<=log(1+r)<=r` for `r>=0` therefore prove

\[
\boxed{
\tfrac12\operatorname{Var}(H)-\tfrac1{24}D_4(H)
\le\log\mathbb E e^H
\le\tfrac12\operatorname{Var}(H).
}
\tag{BC6}
\]

The source amplitude is included in `H`. Thus BC6 is global in its amplitude, not a Taylor expansion with an unbounded remainder. It is also the `k=0,1` consequence of Newman, Theorem 4, equation (2.5), and the same lower inequality already used in session 2's pressure-record selection, RS16. No sign of a fourth cumulant at positive field is assumed.

For a fixed finite source, finite free exhaustion gives BC6 in `mu` by convergence of finitely many spin probabilities and moments. The argument below can equivalently be carried out entirely in finite free boxes before taking that limit.

## 3. A finite-difference response bound

For `s,t>=0` set

\[
K(s,t)=\log\mu(e^{sF+tG}),
\qquad m_F(t)=\frac{\mu(F e^{tG})}{\mu(e^{tG})}.
\]

Since the external fields along the `s` interpolation are all nonnegative, GHS gives

\[
\partial_s^2K(s,t)
=\operatorname{Var}_{\mu_{sF+tG}}(F)
\le\operatorname{Var}_{\mu}(F)=V_F.
\tag{BC7}
\]

Integrating twice in `s` yields

\[
K(s,t)\le K(0,t)+s m_F(t)+\tfrac12s^2V_F.
\tag{BC8}
\]

On the other hand, applying BC6 to the nonnegative combined source `sF+tG` gives

\[
K(s,t)\ge
\tfrac12s^2V_F+stC+\tfrac12t^2V_G
-\tfrac1{24}D_4(sF+tG),
\]

whereas `K(0,t)<=t^2 V_G/2`. Comparing these inequalities cancels both pure quadratic terms and gives the exact finite-difference bound

\[
\boxed{
m_F(t)\ge tC-\frac{D_4(sF+tG)}{24s}
\quad(s,t>0).
}
\tag{BC9}
\]

This step differentiates neither an inequality with a nonzero error at `s=0` nor the Lee--Yang product in an independent source direction. Its only differentiation is the ordinary finite-source variance identity in BC7. All uses of GHS have nonnegative fields.

More generally, taking `s=at` for an arbitrary fixed `a>0` gives

\[
m_F(t)\ge tC-\frac{t^3}{24a}D_4(aF+G).
\tag{BC10}
\]

The splitting parameter may be optimized for a particular source geometry, but no optimization is needed for BC2.

## 4. Ordinary boundary domination and its pin interpretation

The source `tG` is supported outside `Lambda`. Conditional on its actual exterior-neighbor spins, the law inside `Lambda` still has the original zero-field interactions. FKG boundary monotonicity consequently gives

\[
0\le m_F(t)\le M=\mathbb E_{\Lambda,+}F
\qquad(t\ge0).
\tag{BC11}
\]

This holds in every finite free ambient box containing the source and `Lambda`, and survives free exhaustion. Sources may be placed in a separated exterior block; the entire exterior layer need not carry a source.

Combining BC9 at `s=t` with BC11 gives

\[
D_4(F+G)\ge
\frac{24(tC-M)_+}{t^3}\qquad(t>0).
\tag{BC12}
\]

For `C>0`, the choice `t=3M/(2C)` gives BC2. If `M=0` while `C>0`, BC9--BC11 for sufficiently small `t` already contradict one another, so the exceptional division does not occur. More generally BC10 proves

\[
\boxed{
\frac{D_4(aF+G)}a\ge\frac{32}{9}\frac{C^3}{M^2}
\qquad(a>0).
}
\tag{BC13}
\]

There is an exact positive-pin interpretation of this exterior-field comparison. For every site in the finite support of `G`, independently select it with probability

\[
p_y(t)=1-e^{-2tg_y},
\]

and denote the selected set's product law by `pi_t`. Then

\[
e^{tG(\sigma)}
=e^{t\sum_y g_y}
\mathbb E_{J\sim\pi_t}\mathbf1_{\{\sigma_y=+\text{ for all }y\in J\}}.
\]

It follows that the actual source-tilted law is the exact mixture

\[
\mu_{tG}(\cdot)
=\sum_J
\frac{\pi_t(J)\mu(\sigma_J=+)}
     {\sum_{J'}\pi_t(J')\mu(\sigma_{J'}=+)}
\mu(\cdot\mid\sigma_J=+).
\tag{BC14}
\]

The mixture weights contain the original joint pin-event probabilities. They are not replaced by independent conditioned bits, and no factor of `2^{|J|}` is dropped. Each positive-pin record in this mixture is outside `Lambda`, so BC11 bounds its interior response by the same ordinary plus endpoint. BC2 therefore converts a cap on the complete allowed boundary response into a fourth deficit of the unconditioned original model.

This complements BR25's quadratic budget. BR25 alone does not bound the sum of many weak pin increments. BC9 instead relates the full source response to an original zero-field fourth cumulant before the boundary cap is applied.

## 5. A fixed smooth source certificate

Return to BC3. The exterior block `4R e_1+B_R` lies outside `B_(2R)` and both blocks lie in `B_(5R)`. The ordinary four-point Lebowitz inequality, including repeated sites, gives

\[
-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})\ge0.
\tag{BC15}
\]

Consequently `D_4(H)` is monotone under coefficientwise increase of a nonnegative source. In particular,

\[
D_4(S_{B_{5R}})\ge D_4(F_R+G_R).
\]

For every positive integer `k`, `B_(kR)` is covered by `k^3` translates of `B_R`: in each coordinate use centers `(2j-k+1)R`, `j=0,...,k-1`. Positivity of the spin covariances and the `L^2` triangle inequality give

\[
V_{kR}\le k^6V_R.
\tag{BC16}
\]

Thus the larger-box Binder deficit obeys the explicit all-radius inequality

\[
\boxed{
\frac{D_4(S_{B_{5R}})}{V_{5R}^2}
\ge\frac{32}{9\,5^{12}}\frac{\theta_R^3}{u_R^2}.
}
\tag{BC17}
\]

For a genuine fixed test function, choose once and for all
`f in C_c^infty(R^3)` with `0<=f<=1`, `f=1` on `[-5,5]^3`, and support in `(-6,6)^3`. Put

\[
H_R(f)=\sum_x f(x/R)\sigma_x,\quad
W_R(f)=\operatorname{Var}_{\mu}(H_R(f)),\quad
\mathfrak b_R(f)=\frac{D_4(H_R(f))}{W_R(f)^2}.
\]

The source dominates `F_R+G_R` coefficientwise, while
`W_R(f)<=V_(6R)<=6^6 V_R`. Therefore

\[
\boxed{
\mathfrak b_R(f)
\ge\frac{32}{9\,6^{12}}\frac{\theta_R^3}{u_R^2}
\qquad(R\in\mathbb N).
}
\tag{BC18}
\]

These coarse constants are explicit and sufficient; no critical exponent or susceptibility asymptotic is used in the transfer.

In particular, on any specified sequence for which `u_R<=U` and `theta_R>=theta>0`, the same smooth source has a strictly positive Binder floor. Its variance-normalized marginals are uniformly sub-Gaussian by BC6 and hence have convergent subsequences with all moments; every such scalar limit has fourth cumulant at most
`-32 theta^3/(9*6^12 U^2)<0`. This statement does not supply tightness or identification of the whole random distribution, nor a fixed pure-power normalization.

Conversely, if `mathfrak b_R(f)` tends to zero along a sequence with `theta_R>=theta>0`, BC18 forces

\[
u_R\ge
\left(\frac{32}{9\,6^{12}}\right)^{1/2}
\frac{\theta^{3/2}}{\sqrt{\mathfrak b_R(f)}}\longrightarrow\infty.
\tag{BC19}
\]

This is a quantitative necessary boundary-load obstruction to Gaussian collapse, in the original model and with its original free-state variance.

## 6. Remaining geometric input

For the particular translated-block experiment BC3, the bridge has two explicit inputs at the same radii: an upper bound for `u_R` and a lower bound for `theta_R`. The latter is a two-point, positive-source geometric quantity; it is not an independent-annulus probability and does not change the boundary condition.

The companion [annular-variance.md](annular-variance.md) now pays the analogous geometric input for a different, explicit exterior annular source. The original variance growth and a finite block tiling give exterior-source covariance at least `V_R` on a positive lower density of prescribed geometric radii. Its application of BC2 is unconditional in that covariance input on those radii; the averaged boundary bound remains unproved. This annular result does not establish an all-scale lower bound for the one fixed translated-block fraction `theta_R` in BC3.

No uniform lower bound for `theta_R` is inferred merely from positivity, susceptibility divergence, or an unrelated subsequence. No mixed-sign source inequality, signed covariance Loewner bound, or positivity of a fourth cumulant at nonzero field is used anywhere in BC2--BC19.

## Source ledger

- [P1] C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee--Yang Theorem*, Communications in Mathematical Physics **41** (1975), 1--9; [primary PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). Theorem 1 covers arbitrary nonnegative weights, Proposition 2 gives the product, and Theorem 4/(2.5) gives the global truncation inequality. These portions were read directly.
- [P2] R. B. Griffiths, C. A. Hurst, S. Sherman, *Concavity of magnetization of an Ising ferromagnet in a positive external field*, Journal of Mathematical Physics **11** (1970), 790--795: the nonnegative-field third-cumulant sign, used to integrate BC7. This is the same input already used in [boundary-response.md](boundary-response.md), BR23--BR25, and the source SB3.
- [P3] The ordinary zero-field Lebowitz four-point sign, as stated and used in session 3's [pin-budget.md](../../critical-3d-ising-conformal-limit-phase-2-session-3/work/pin-budget.md), PB5--PB6, with its original random-current source. Here it is used only for the coefficientwise transfer BC15--BC18; the fundamental response inequality BC2 needs no mixed-fourth sign.
- [R1] Session 2, [pressure-record-selection.md](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md), RS16: the pre-existing scalar quartic Lee--Yang lower bound. This note uses that input in a new two-source finite-difference comparison, not a new scalar Lee--Yang theorem.
- [R2] The new session-3 paired-pin budget and session-1 [retained-response-13.md](../../critical-3d-ising-conformal-limit-phase-2-session-1/work/retained-response-13.md) were read for the distinction between original source weights and a conditioned-record posterior. None of their unpaid positive-time collective estimates is assumed in this proof.
