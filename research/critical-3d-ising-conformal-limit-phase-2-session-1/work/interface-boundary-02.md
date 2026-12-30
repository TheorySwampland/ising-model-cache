# Uniform conditional control of the actual two-layer interface film

Date: 2026-10-27 (America/Los_Angeles). Tenth exploration batch, starting from cache main `938e0e7dfd1dc2bce65dcb9296a7456289573e51`. The root `AGENTS.md` and this unit's complete `ENTRY.md` were reread. Other units and frozen Phase 1 were used read-only. This is a forward derivation on the original critical nearest-neighbor model.

## 1. Outcome and scope

The two layers containing the endpoints of an actual reflection cut form a uniformly subcritical **conditional** Ising film, even when all exterior spins have been recorded. The conditional fields can have arbitrary signs. Uniformly over the rectangle, the exterior record, the uniform magnetic field, and the bridge coupling $s\beta_c$, $0\le s\le1$, its covariance satisfies

\[
0\le C^{\rm film}_{b}(x,y)\le G^{\rm film}_0(x,y),\qquad
\sup_x\sum_y C^{\rm film}_{b}(x,y)<1500,
\tag{FL1}
\]

and its covariance row outside distance $r\ge1$ is at most

\[
1500\rho^r,\qquad \rho=1199/1200<1.
\tag{FL2}
\]

These deliberately loose constants are completely paid. In particular, no numerical estimate of the three-dimensional critical temperature is assumed. Section 3 and the accompanying [integer certificate](film-integral-bound.py) prove a sufficient strict gap from the classical infrared bound.

There are two consequences for the actual reflection-cut pressure cost $D_L(h)=P(h)-f_L(h)$.

1. Its exact field derivative splits into an intrinsic film covariance and an exterior-marginal covariance. The entire intrinsic part, summed over all coupling strengths, fields $0\le t\le h$, and dyadic scales, has absolute value at most $C h/L$. At $L=\lceil rP(h)^{-1/3}\rceil$, its ratio to $P(h)$ is $O_r(h^{1/9})\to0$.
2. Replace the film spin sum at each coupling endpoint by its zero-field conditional mean, retaining that endpoint's **actual** exterior marginal. The resulting difference of logarithmic moment generating functions approximates the whole $D_L(h)$ with error at most $4500h^2/L$. Its ratio to $P(h)$ at the same pressure scale is $O_r(h^{10/9})$. Every conditional spin mean can further be replaced by a predictor on a film ball of radius $O(\log(1/h))$, with the same order of error.

The first statement pays a piece of the genuine magnetic response. The second is an actual source replacement with a uniformly small pressure error. Neither identifies the law of the exterior record. The full half-boundary covariance contains the covariance of these conditional means and need not satisfy (FL1). Thus this note does not establish the hypothesis on $q_h$ in [interface-boundary-01.md](interface-boundary-01.md), a deletion-survival estimate, pressure noncollapse, or a conformal limit.

## 2. Adopted inputs and actual geometry

We use three old inputs, with their indicated scopes.

* Fröhlich--Simon--Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Commun. Math. Phys. **50** (1976), 79--95, [DOI 10.1007/BF01608557](https://doi.org/10.1007/BF01608557), Sections 2 and 3. Its Ising specialization gives the upper bound (FL5) on the critical coupling of the homogeneous cubic lattice. The complete Gaussian-domination argument and Theorem 3.1 proof were read. The theorem is adopted; the finite rational integral estimate below is supplied here.
* Ding--Song--Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3, equation (1.4): on any fixed finite ferromagnetic pair graph, connected spin covariance at an arbitrary real field is entrywise bounded by its zero-field correlation. The complete frozen application [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md), blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7`, was read and is an accepted prior result. We use the entrywise arbitrary-field theorem, not an unsupported Loewner comparison with zero field.
* The actual small-field magnetic lower bound $P(h)\ge c h^{4/3}$. The adopted cache source is session 2 [pressure-record-selection.md](https://github.com/TheorySwampland/ising-model-cache/blob/938e0e7dfd1dc2bce65dcb9296a7456289573e51/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/pressure-record-selection.md), (RS3)--(RS4), blob `a8125e087af5d6701542bba39cb2baf09113bfd0`, read in full. Its primary source is Duminil-Copin--Tassion, [arXiv:1502.03050v3](https://arxiv.org/html/1502.03050v3), Proposition 2.3 and Section 2.6, following Aizenman--Barsky--Fernández. That section's argument was also read. Only $0<h\le h_0$ is used. Integrating $M(h)\ge c_0 h^{1/3}$ gives this pressure bound; no exact magnetic exponent is inferred.

The actual cutting identity and the positive full field derivative are the already paid (TF2)--(TF4) of [magnetic-interface-02.md](magnetic-interface-02.md), read in full. Ordinary finite-graph FKG and the high-temperature expansion will be used explicitly below.

Publication coordination: the root also retains the parallel main changes announced at `58b12d3`. The session-2 `surface-mode-response.md` and `interface-depth.md` developments are not premises of this film argument. In particular, its conditional covariance tail is distinct from an estimate on their unconditioned half-boundary modes.

Our convention is

\[
\mu_{D,s,h}(\sigma)\ \propto
\exp\!\left\{\beta_c\sum_{e\in E(D)\setminus F}\sigma_{e_-}\sigma_{e_+}
       +s\beta_c\sum_{e\in F}\sigma_{e_-}\sigma_{e_+}
       +h\sum_{x\in D}\sigma_x\right\}.
\tag{FL3}
\]

Each unoriented bond is counted once. Here $D$ is one of the finite free rectangles in an actual dyadic reflection cut, and $F$ is its complete middle bridge plane. Put $A=|F|$. Let $B\subset D$ be the two layers containing the endpoints of $F$, so $|B|=2A$, and put $U=D\setminus B$.

Condition on the complete exterior spin record $\eta=\sigma_U$. The conditional law $\kappa_{s,h}^{\eta}$ on $B$ has the original tangential bonds, at most four per vertex, and at most one bridge bond per vertex. Its degree is therefore at most five. The conditional site field is exactly

\[
b_i=h+\beta_c\sum_{z\in U:\,z\sim i}\eta_z,
\qquad i\in B.
\tag{FL4}
\]

In these rectangles the sum has at most one term. The outer boundary of $D$ is free. Every assertion below also holds after deleting film vertices or bonds, or reducing any film coupling. Neither the actual exterior record nor its probability is replaced by an independent boundary condition.

For distances we use the potential two-layer nearest-neighbor graph, including a bridge position when its coupling is zero. Deleting its zero-weight paths does not weaken any of the path bounds below.

## 3. A strict critical-coupling gap with an integer certificate

Define the cubic Watson integral by

\[
W_3=\frac{3}{\pi^3}\int_{[0,\pi]^3}
\frac{dx\,dy\,dz}{3-\cos x-\cos y-\cos z}.
\]

In the convention (FL3), the classical infrared bound yields

\[
\beta_c\le\frac{W_3}{6}.
\tag{FL5}
\]

For clarity about the factor, the integral called $I(3)$ in the FSS argument is $W_3/3$. The bound on the nonzero Fourier modes is $1/[2\beta\sum_i(1-\cos k_i)]$. When $\beta>I(3)/2$, the spin-square sum rule forces a nonzero zero-mode contribution. This is the old homogeneous-lattice argument. No infrared inequality is applied to a graph with weakened interface bonds.

### 3.1 A finite upper sum for the integral

Integration in $z$ gives

\[
W_3=\frac3{\pi^2}\int_{[0,\pi]^2}F(x,y)\,dx\,dy,
\quad
F(x,y)=\big[(3-\cos x-\cos y)^2-1\big]^{-1/2}.
\tag{FL6}
\]

The function decreases in each coordinate away from the origin. Partition the square into $N^2$ cells of side $\delta=\pi/N$. Every cell except the origin cell is bounded above by its lower-left value times its area.

On the origin cell, let $u=2-\cos x-\cos y$. Since $1-\cos v\ge2v^2/\pi^2$ for $0\le v\le\pi$,

\[
F(x,y)=\frac1{\sqrt{2u+u^2}}
\le\frac{\pi}{2\sqrt{x^2+y^2}}.
\]

The elementary square integral is

\[
\int_{[0,\delta]^2}\frac{dx\,dy}{\sqrt{x^2+y^2}}
       =2\delta\log(1+\sqrt2).
\]

Consequently

\[
W_3\le\frac3{N^2}
 \sum_{\substack{0\le i,j<N\\(i,j)\ne(0,0)}}F(i\pi/N,j\pi/N)
 +\frac3N\log(1+\sqrt2)
 <\frac3{N^2}\sum' F(i\pi/N,j\pi/N)+\frac{27}{10N}.
\tag{FL7}
\]

The last strict inequality requires no numerical logarithm: $\sqrt2<10/7$, while the first five positive terms of the exponential series give $e^{9/10}>17/7>1+\sqrt2$.

### 3.2 Rational bounds for every summand

The accompanying [film-integral-bound.py](film-integral-bound.py) implements the following finite upper certificate with $N=512$.

1. The 60-term alternating bounds on $\arctan(1/5)$ and $\arctan(1/239)$, combined with Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$, give a rational lower bound $\pi_-$. It is rounded further downward to denominator $10^{30}$.
2. Since cosine decreases on $[0,\pi]$, $\cos(i\pi/N)\le\cos(i\pi_-/N)$. The degree-28 Taylor polynomial, ending with a positive term, bounds the latter from above. The terms following the truncation decrease in absolute value, so the alternating-tail sign supplies the bound. Round this polynomial upward to denominator $c=10^{24}$, obtaining an integer $u_i$ with $\cos(i\pi/N)\le u_i/c$.
3. For each nonorigin pair set $a_{ij}=3c-u_i-u_j$ and $d_{ij}=a_{ij}^2-c^2$. Exact integer comparisons verify $a_{ij}>c$. Since the actual denominator before the square root is at least this rational one,

\[
F(i\pi/N,j\pi/N)
\le\frac{c}{\sqrt{d_{ij}}}
\le\frac{c}{\lfloor\sqrt{d_{ij}}\rfloor}.
\tag{FL8}
\]

Rounding the last expression upward to denominator $10^{12}$ completes an upper bound for every summand. The integer square root and all roundings have the indicated safe direction.

The resulting directed integer sum, with the symmetric off-diagonal pairs counted twice, is $133301078206489299$. Including the origin-cell term in (FL7), the exact final certificate is

\[
\boxed{
W_3\le
\frac{401285634619467897}{262144000000000000}
<\frac{1531}{1000}.
}
\tag{FL9}
\]

The program uses only integer and rational arithmetic for this conclusion. Its decimal display, $1.530783213117477\ldots$, plays no role in a decision. The upper sum is intentionally not a sharp evaluation of the integral.

### 3.3 The nonbacktracking gap

Write $\beta_*=1531/6000$ and

\[
a_*=\frac14+\frac1{3\cdot4^3}+\frac1{5\cdot4^5}
<\operatorname{arctanh}(1/4).
\]

By (FL5)--(FL9), $\beta_c<\beta_*<a_*$. On the interval from $\beta_*$ to $\operatorname{arctanh}(1/4)$, $\operatorname{sech}^2 x\ge15/16$. Therefore

\[
\begin{split}
1-4\tanh\beta_c
&>4\int_{\beta_*}^{\operatorname{arctanh}(1/4)}
               \operatorname{sech}^2x\,dx\\
&>\frac{15}{4}(a_*-\beta_*)
 =\frac{91}{102400}>\frac1{1200}.
\end{split}
\tag{FL10}
\]

In particular $4\tanh\beta_c<\rho=1199/1200$, as required. This is the only critical-temperature information needed for the film estimate.

The saved certificate was run as

```bash
UV_CACHE_DIR=/tmp/ising-phase2-uv uv run --offline python \
  research/critical-3d-ising-conformal-limit-phase-2-session-1/work/film-integral-bound.py
```

It reproduced the two rational values in (FL9) and (FL10). No stochastic calculation, floating-point quadrature, or parameter scan is part of the proof.

## 4. Uniform conditional covariance and every signed linear source

Let $\Gamma$ be any finite subgraph of the two-layer film, with all $0\le J_e\le\beta_c$. At zero field the high-temperature expansion gives, for distinct $i,j$,

\[
G_{\Gamma,0}(i,j)
\le\sum_{\substack{\gamma:i\to j\\\gamma\ {\rm simple}}}
             \prod_{e\in\gamma}\tanh J_e.
\tag{FL11}
\]

Here is the usual cancellation argument to make its scope explicit. Every odd subgraph with boundary $\{i,j\}$ contains a simple $i,j$ path. Summing over all such paths only overcounts. Removing the chosen path leaves an even subgraph avoiding its edges; the sum of those remaining weights is bounded by the complete even-subgraph partition sum. It cancels the denominator. Repeated marks have $G(i,i)=1$ separately. All weights are nonnegative.

There are at most $5\cdot4^{n-1}$ self-avoiding paths of length $n\ge1$ starting at $i$. Thus (FL10) implies

\[
\sum_{j:d(i,j)\ge r}G_{\Gamma,0}(i,j)
\le\frac54\sum_{n\ge r}\rho^n
=1500\rho^r\qquad(r\ge1),
\tag{FL12}
\]

and

\[
\sum_jG_{\Gamma,0}(i,j)
\le1+\frac54\frac{\rho}{1-\rho}
=\frac{5999}{4}<1500.
\tag{FL13}
\]

Adding edges or vertices within the potential film can only increase the zero-field two-point function, by GKS. Hence the same estimates may be used when the actual graph is a smaller film ball.

For arbitrary real $b\in\mathbb R^{\Gamma}$, FKG and the adopted DSS theorem give

\[
0\le C_{\Gamma,b}(i,j)\le G_{\Gamma,0}(i,j).
\tag{FL14}
\]

This proves (FL1)--(FL2), including every mixed conditional field (FL4). No sign condition on $b$ is needed. The entrywise bound and the row estimate imply an operator bound by a scalar multiple of the identity:

\[
0\preceq C_{\Gamma,b}\preceq\chi_* I,
\qquad \chi_*=1500.
\tag{FL15}
\]

Indeed $|v^{\mathsf T}C v|\le\sum_{i,j}|v_i||v_j|C_{ij}\le\chi_*\|v\|_2^2$, by $2|v_i v_j|\le v_i^2+v_j^2$. This step does **not** assert $C_{\Gamma,b}\preceq G_{\Gamma,0}$ for mixed $b$.

For every signed $v\in\mathbb R^{\Gamma}$, all $q\in\mathbb R$, and every real background $b$, integrate (FL15) along the field segment $b+uv$. It gives the centered bound

\[
\boxed{
\log\mathbb E_{\Gamma,b}
 \exp\{q(v\cdot\sigma-\mathbb E_{\Gamma,b}v\cdot\sigma)\}
\le\frac{\chi_*q^2}{2}\|v\|_2^2.
}
\tag{FL16}
\]

The estimate is uniform in the background, so the entire segment is covered even when its field signs change. This supplies the conditional source control used later without a nonnegative-field assumption on the exterior record.

## 5. Bond observables under arbitrary conditional fields

A short association argument avoids applying GHS at mixed fields. For a function $f$ of the spins, define its coordinate oscillation coefficient by

\[
\delta_i(f)=\frac12\sup_{\sigma_{\ne i}}
 |f(\sigma_i=+1,\sigma_{\ne i})-f(\sigma_i=-1,\sigma_{\ne i})|,
\quad L_f(\sigma)=\sum_i\delta_i(f)\sigma_i.
\tag{FL17}
\]

Both $L_f+f$ and $L_f-f$ are coordinatewise increasing. For any two functions $f,g$, apply FKG to the two pairs with matching signs and to the two pairs with opposite signs. Adding the two inequalities in each case cancels the cross terms. The result is

\[
\boxed{
|\operatorname{Cov}(f,g)|
\le\operatorname{Cov}(L_f,L_g)
=\sum_{i,j}\delta_i(f)\delta_j(g)C(i,j).
}
\tag{FL18}
\]

This is an elementary consequence of association. It holds under arbitrary real fields on a ferromagnetic pair graph. In particular,

\[
|\operatorname{Cov}_{\kappa}(\sigma_x\sigma_y,\sigma_z)|
\le C_{\kappa}(x,z)+C_{\kappa}(y,z),
\tag{FL19}
\]

including repeated indices. For the bridge sum and film spin sum

\[
E_B=\sum_{\{x,y\}\in F}\sigma_x\sigma_y,
\qquad S_B=\sum_{i\in B}\sigma_i,
\]

every film site belongs to exactly one bridge, so $\delta_i(E_B)=\delta_i(S_B)=1$. Consequently

\[
\boxed{
|\operatorname{Cov}_{\kappa_{s,h}^{\eta}}(E_B,S_B)|
\le2\chi_* A,
\qquad
\operatorname{Var}_{\kappa_{s,h}^{\eta}}E_B\le2\chi_* A.
}
\tag{FL20}
\]

The covariance in (FL20) is bounded in absolute value. It is not claimed to be nonnegative for every exterior record.

## 6. Exponentially local conditional spin and bond predictors

Let

\[
m_i(\eta;s,h)=\mathbb E_{\kappa_{s,h}^{\eta}}\sigma_i,
\qquad e_{xy}(\eta;s,h)=\mathbb E_{\kappa_{s,h}^{\eta}}\sigma_x\sigma_y.
\]

Field interpolation, (FL14), and (FL19) give

\[
\begin{split}
|m_i(b)-m_i(b')|&\le\sum_j|b_j-b'_j|G_{\Gamma,0}(i,j),\\
|e_{xy}(b)-e_{xy}(b')|&\le\sum_j|b_j-b'_j|
               [G_{\Gamma,0}(x,j)+G_{\Gamma,0}(y,j)].
\end{split}
\tag{FL21}
\]

For example, if two actual exterior records disagree only at outward neighbors whose film positions have distance at least $r$ from $i$, their conditional spin means differ by at most $2\beta_c\chi_*\rho^r$. The corresponding bond estimate uses the sum of the two endpoint tails. These are uniform bounds over every retained record.

There is also a local predictor defined using a finite local graph, rather than a full-film computation. For $r\ge1$, take the film ball

\[
B_i(r)=\{j\in B:d(i,j)\le r\}.
\]

Keep its induced film bonds and its actual fields (FL4), but give it a free film boundary. Write $m_i^{(r)}(\eta;s,h)$ for its central spin mean. This function depends only on the actual exterior record adjacent to this ball.

To compare it with the complete conditional film, condition the latter further on $\sigma_{B\setminus B_i(r)}$. The two laws inside the ball differ only by boundary site fields. Their absolute difference at each boundary vertex is at most $5\beta_c$, and those vertices have distance $r$ from $i$. Apply (FL21) on the induced ball, then (FL12), and average the extra conditioning. This proves

\[
\boxed{
|m_i(\eta;s,h)-m_i^{(r)}(\eta;s,h)|
\le 5\beta_c\chi_*\rho^r.
}
\tag{FL22}
\]

For a bond, use the radius-$r$ neighborhood of its two endpoints. Both endpoint distances to its film boundary are at least $r$, giving

\[
|e_{xy}(\eta;s,h)-e_{xy}^{(r)}(\eta;s,h)|
\le10\beta_c\chi_*\rho^r.
\tag{FL23}
\]

If the ball already fills the film, the error is zero. No condition on the signs of the induced fields entered. Formula (FL18) extends the same field-interpolation argument to every observable with fixed finite support, with its coordinate oscillation coefficients as weights. Thus any two distant film boundary conditions affect such an observable by a quantity tending to zero. These estimates prove uniqueness and uniform local convergence for an infinite two-layer film with a fixed exterior spin record, and the finite-volume covariance bounds pass to that limit. Only finite rectangles are required for the pressure argument below.

At $h=0$, $m_i^{(r)}$ is odd under simultaneous reversal of the retained exterior spins and is monotone in them. It is generally nonlinear. The bond predictor is even under that reversal. No Lee--Yang statement or positive linear-source representation is assigned to these functions.

## 7. Paying the whole intrinsic film part of the magnetic boundary response

Fix an actual cut graph $D_s$, uniform field $t\ge0$, and let $\nu_{s,t}$ be the **actual** marginal of $\mu_{D,s,t}$ on $U$. Set

\[
S_U=\sum_{z\in U}\sigma_z,\quad S=S_U+S_B,
\quad e_{s,t}(\eta)=\mathbb E_{\kappa_{s,t}^{\eta}}E_B,
\quad g_{s,t}(\eta)=\mathbb E_{\kappa_{s,t}^{\eta}}S_B.
\]

The law of total covariance gives the exact identity

\[
\boxed{
\begin{split}
\operatorname{Cov}_{D,s,t}(E_B,S)
={}&\mathbb E_{\nu_{s,t}}
       \operatorname{Cov}_{\kappa_{s,t}^{\eta}}(E_B,S_B)\\
 &+\operatorname{Cov}_{\nu_{s,t}}
       \big(e_{s,t},S_U+g_{s,t}\big).
\end{split}}
\tag{FL24}
\]

The source in the second line includes the conditional film magnetization. Omitting it would change the field derivative of the exterior law. The first line has absolute value at most $2\chi_*A$ by (FL20), uniformly in $s,t,D$.

Now use exactly the dyadic rectangles of (TF2). For $\ell_j=2^jL$, the three stages have multiplicities $n_a=1,2,4$, with

\[
\sum_a n_a |F_{j,a}|=3\ell_j^2.
\tag{FL25}
\]

Insert (FL24) into (TF3), integrate $0\le t\le h$, and sum over $j\ge1$. Denote the sums of its first and second lines by $\mathcal I_L(h)$ and $\mathcal B_L(h)$, respectively. Then

\[
\boxed{
D_L(h)=\mathcal I_L(h)+\mathcal B_L(h),\qquad
|\mathcal I_L(h)|\le6\beta_c\chi_*\frac hL
                       =9000\beta_c\frac hL.
}
\tag{FL26}
\]

Indeed, the absolute first-line sum is at most

\[
2\beta_c\chi_*h\sum_{j\ge1}\ell_j^{-3}
           \sum_a n_a |F_{j,a}|
=6\beta_c\chi_*h\sum_{j\ge1}\ell_j^{-1}
=6\beta_c\chi_*h/L.
\]

All scales and all coupling strengths are included. The same proof bounds any restricted field interval by its length in place of $h$, and any restricted coupling interval by its length as an additional factor.

There is no convergence assumption hidden in this decomposition. Each total full-graph covariance on the left of (FL24) is nonnegative for $t\ge0$, by GKS, and its integrated dyadic sum is $D_L(h)<\infty$. The first-line series is absolutely convergent by the displayed estimate. Pointwise, the absolute second line is at most the nonnegative left side plus the absolute first line, so its integrated dyadic series is also absolutely convergent. Both parts may have signs; neither part separately defines the positive current production measure of (TF5).

For fixed $r>0$, take

\[
L(h)=\lceil rR_P(h)\rceil,\qquad R_P(h)=P(h)^{-1/3}.
\]

The adopted $P(h)\ge c h^{4/3}$ gives

\[
\boxed{
\frac{|\mathcal I_{L(h)}(h)|}{P(h)}
\le\frac{6\beta_c\chi_*}{r}\,hP(h)^{-2/3}
\le C_r h^{1/9}\longrightarrow0.
}
\tag{FL27}
\]

This is an unconditional estimate at the original model's pressure scale. Its constants depend only on $r$, the old magnetic lower-bound constant, and the universal film constants. It assumes neither a magnetic critical exponent nor the spectral condition from HB.

## 8. Exact retained-source replacement and its local version

There is a second use of (FL16) that controls an entire source change rather than one derivative term. Work at zero uniform field on $D_s$, and retain its actual exterior marginal $\nu_{s,0}$. Define

\[
g_s(\eta)=\mathbb E_{\kappa_{s,0}^{\eta}}S_B,
\qquad T_s(\eta)=S_U(\eta)+g_s(\eta),
\]

\[
F_{D,s}(h)=\log\mathbb E_{\mu_{D,s,0}}e^{hS},
\qquad \widehat F_{D,s}(h)=\log\mathbb E_{\nu_{s,0}}e^{hT_s}.
\tag{FL28}
\]

Jensen and (FL16), with $v_i=1$ on $B$, yield for every record and every real $h$

\[
0\le\log\mathbb E_{\kappa_{s,0}^{\eta}}e^{hS_B}-hg_s(\eta)
\le\frac{\chi_*h^2}{2}|B|=\chi_*Ah^2.
\tag{FL29}
\]

Multiply by the same positive exterior weight $e^{hS_U}$, integrate against the same $\nu_{s,0}$, and take logarithms. Thus

\[
\boxed{
0\le F_{D,s}(h)-\widehat F_{D,s}(h)\le\chi_*Ah^2.
}
\tag{FL30}
\]

This is not a comparison between exterior marginals at different couplings. It retains each marginal and its exact zero-field normalization.

For one cut, its magnetic pressure increment is $F_{D,1}(h)-F_{D,0}(h)$. At $s=0$ the full graph consists of its two independent halves. Since both errors in (FL30) lie in the same interval $[0,\chi_*Ah^2]$,

\[
\left|
[F_{D,1}-F_{D,0}]-[\widehat F_{D,1}-\widehat F_{D,0}]
\right|\le\chi_*Ah^2.
\tag{FL31}
\]

In particular the endpoint replacement does not introduce a factor $\beta_c$: the original endpoint free-energy difference already includes the coupling integration. Define

\[
\widehat D_L(h)=\sum_{j\ge1}\ell_j^{-3}
 \sum_a n_a[\widehat F_{D_{j,a},1}(h)-\widehat F_{D_{j,a},0}(h)].
\tag{FL32}
\]

The actual positive increments and the absolutely summable errors in (FL31) make this series well defined. From (FL25),

\[
\boxed{
|D_L(h)-\widehat D_L(h)|
\le3\chi_*h^2/L=4500h^2/L.
}
\tag{FL33}
\]

At the pressure scale above,

\[
\boxed{
\frac{|D_{L(h)}(h)-\widehat D_{L(h)}(h)|}{P(h)}
\le\frac{3\chi_*}{r}h^2P(h)^{-2/3}
\le C_r h^{10/9}.
}
\tag{FL34}
\]

### 8.1 Localizing the predictor without changing the marginal

Replace $g_s$ by

\[
g_s^{(r_0)}(\eta)=\sum_{i\in B}m_i^{(r_0)}(\eta;s,0),
\]

using the actual local film-ball predictors from Section 6. Equation (FL22) gives the deterministic bound

\[
\|g_s-g_s^{(r_0)}\|_\infty
\le10\beta_c\chi_*A\rho^{r_0}.
\tag{FL35}
\]

A bounded pointwise source perturbation changes a log moment generating function by at most $|h|$ times that bound. Keep precisely the same $\nu_{s,0}$ when making this replacement. For $h\ge0$, its two-endpoint and dyadic versions therefore satisfy

\[
|\widehat D_L(h)-\widehat D_L^{(r_0)}(h)|
\le60\beta_c\chi_*\frac{h\rho^{r_0}}L.
\tag{FL36}
\]

Choose, for $0<h<1$,

\[
r_0(h)=\left\lceil\frac{\log(1/h)}{-\log\rho}\right\rceil\vee1.
\tag{FL37}
\]

Then $\rho^{r_0(h)}\le h$. Combining (FL33) and (FL36) proves

\[
\boxed{
|D_L(h)-\widehat D_L^{(r_0(h))}(h)|\le C h^2/L,
\qquad
\frac{|D_{L(h)}(h)-\widehat D_{L(h)}^{(r_0(h))}(h)|}{P(h)}
\le C_r h^{10/9}.
}
\tag{FL38}
\]

These predictors depend on original exterior spins within distance $r_0(h)+1$ of each film site. Since $P(h)\le h$, $R_P(h)\ge h^{-1/3}$, and hence $r_0(h)/R_P(h)\to0$. Their range is microscopic at the pressure scale. The numerical decay constant is inefficient, but fixed and rigorous.

This local source statement does not replace $\nu_{s,0}$ by a product law, a free half-space law, or a finite-range Gibbs law with uniformly bounded interaction norm. At $s=0$ and $s=1$ the exterior marginals differ, and those differences contain the remaining collective boundary effect. The predictor is nonlinear; it is not the positive block source from the preceding normalization notes.

## 9. Why this does not bound the full half-boundary covariance

For any fixed full graph and field, the covariance of its film spins decomposes as

\[
C^{\rm full}_{B,B}
=\mathbb E_{\nu}C^{\rm film}_{b(\eta)}
 +\operatorname{Cov}_{\nu}\big((m_i(\eta))_{i\in B}\big).
\tag{FL39}
\]

The first term is bounded by $\chi_*I$. The second is positive semidefinite and records correlations of the exterior-dependent conditional means. Nothing in the conditional film bound makes that second term small. In particular, integrating over the exterior record is not an operation under which one can simply preserve the film susceptibility upper bound.

This is the exact distinction from the unproved $q_h$ control in HB. Recording the bulk leaves a subcritical film; forgetting the record restores the bulk-mediated critical correlation. Equations (FL24) and (FL39) identify that remaining contribution without imposing a worst spectral norm assumption on it. Equations (FL27) and (FL38) pay the intrinsic response and the local source replacement before any further information about the bulk marginal is supplied.

The large-scale exterior covariance in (FL24), or equivalently the endpoint change of the actual retained laws in (FL32), remains uncontrolled relative to pressure. Its sign is not fixed term by term by the present argument. There is no inference here that the current-deletion survival of the original graph decays, or that the surviving field-and-scale production mass has been bounded away from the collapse scenario.

## 10. Exploration record: an inverse-mean energy that did not close the cut

Before using the degree-five film geometry, the augmented-ghost thermal inverse comparison was considered. The full zero-field thermal inverse flow is already proved in frozen [native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md), blob `7db1748327847662e001bc7c4babf0a05b32af74`, read in full. It is not a new result of this batch.

A useful finite-pressure bound for its natural mean/covariance energy can be proved directly. Let a finite zero-field spin-flip law $\mu_0$ be tilted by $e^{hS}$, with $M(h)=\mathbb E_0e^{hS}=e^{F(h)}$, magnetization vector $m$, and centered covariance $C$ under the tilt. Let

\[
R(\sigma)=M(h)e^{-hS(\sigma)}=\frac{d\mu_0}{d\mu_h}(\sigma).
\]

For every linear spin observable $Z$, $\mathbb E_hR=1$ and $\mathbb E_h[ZR]=\mathbb E_0Z=0$, so

\[
\operatorname{Cov}_h(Z,R)=-\mathbb E_hZ,
\quad
\operatorname{Var}_hR=M(h)M(-h)-1=e^{2F(h)}-1.
\]

Cauchy--Schwarz, optimized over $Z$, gives

\[
m^{\mathsf T}C^{-1}m\le e^{2F(h)}-1.
\tag{FL40}
\]

The finite ferromagnetic law has full support, so the covariance inverse is legitimate. For the actual free critical rectangles, GKS and integration in the uniform field give $F(h)\le|D|P(h)$. Thus (FL40) is uniformly finite on any fixed multiple of the pressure scale, while its bound grows exponentially in $\ell^3P(h)$ over the dyadic tail.

This scalar energy did not provide a proved comparison with the uniform-source bridge response, nor an entrywise sign for $C^{-1}m$, nor a bound uniform in the escaping dyadic scales. Those comparisons are not assumed. The route was set aside in favor of the unconditional film estimates above. The general association argument, high-temperature path bound, source Jensen bound, and classical critical inputs are credited as inputs or elementary identities; the present increment is their complete application to the actual conditional interface geometry and its paid pressure-scale errors.
