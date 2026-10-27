# Defect reflection positivity fails, and angular selection can change sign

Date: 2026-10-26 (America/Los_Angeles). Exploration with complete author-level derivations below; no independent review or historical priority is claimed. The root `AGENTS.md` and this unit's full `ENTRY.md` were reread before continuing. Only this new work file is modified by this branch.

## 1. Result and provenance

The main result is an exact obstruction to a possible next step in the Poisson-source route. Although the covariance loss is entrywise nonnegative and positive semidefinite in the ordinary quadratic-form sense, it need not be reflection positive. A reflection-symmetric four-spin ferromagnetic chain proves failure for each of the following:

* the finite-strength covariance-loss kernel;
* its positive-strength integral, hence the integrated deficit pair measure of `symmetry-02.md`;
* the initial fourth-defect pair kernel, hence the fourth-angle measure of `scale-pressure-02.md`.

The chain can have equal positive nearest-neighbor couplings and the exact symmetric positive Poisson weights. Thus the obstruction is inside the actual finite ferromagnetic model class, with the same source geometry. It is not a counterexample to the infinite homogeneous critical three-dimensional problem.

A second exact obstruction concerns the sign of the angular selection error itself. On one fixed two-spin ferromagnet with exact antipodal Poisson directions, that error is positive at one finite source strength and negative at another. Ferromagnetism and Poisson weights alone therefore cannot impose either universal sign needed by the scale resolvent. Translation invariance and the critical spatial geometry remain possible additional inputs; they are absent from the finite counterexample.

For completeness, Sections 6–7 record the useful Markov-kernel consequences of the ordinary PSD structure and a quantitative finite-support improvement from the already proved one-leg current transport. These do not supply a scale-uniform angular gap. In fact two widely separated spins in the prescribed critical free state rule out a source-uniform gap for arbitrary finite positive sources.

**Provenance correction retained.** The full signed envelope/positive-field Loewner comparison and positive-source fourth-root Minkowski theorem were already proved in frozen Phase 1 `3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md`, Sections 3 and 7. The current `normalization-02.md` offers a conditional-projection presentation and useful notation; those underlying inequalities are prior inputs, not new results of this batch. None of the counterexamples below refutes those inequalities.

## 2. Ordinary PSD and reflection positivity are different tests

Let \(\theta\) be a graph reflection interchanging two halves. For a covariance kernel C, the linear reflection-positivity test is

\[
\sum_{i,j\in V_+}z_i z_j C(i,\theta j)\ge0
\quad\text{for every real }z.
\tag{R1}
\]

The matrix in R1 is a cross block whose columns have been reflected. It is not the principal covariance matrix indexed by \(V_+\). Ordinary positive semidefiniteness of the full covariance matrix does not imply R1.

For a positive symmetric field h, put

\[
K_h(i,j)=C_0(i,j)-C_h(i,j).
\tag{R2}
\]

The retained Ising comparison gives both \(K_h(i,j)\ge0\) and \(K_h\succeq0\). Each of \(C_0,C_h\) can itself be reflection positive. Their difference still need not pass R1. The following example computes the failure without relying on a general statement about differences of positive matrices.

## 3. A four-spin chain with a negative reflected covariance loss

Consider the path

\[
1\;{-}\;2\;{-}\;3\;{-}\;4,
\]

with equal outer couplings J and central coupling \(J_c\), both strictly positive and finite. Write

\[
\rho=\tanh J\in(0,1),\qquad
\rho_c=\tanh J_c\in(0,1).
\tag{R3}
\]

The reflection is \(\theta1=4,\ \theta2=3\). Apply a symmetric field \((h_o,h_i,h_i,h_o)\), with \(h_o>0\) and \(h_i\ge0\). The special ray used later is

\[
h_o=t\alpha,\qquad h_i=t\beta,qquad \alpha,\beta>0.
\tag{R4}
\]

The exact conditional leaf mean is affine in its neighbor:

\[
E_h[\sigma_1\mid\sigma_2]
=b+a\sigma_2,
\qquad
a=\frac{\tanh(h_o+J)-\tanh(h_o-J)}2
=\frac{\rho(1-v^2)}{1-\rho^2v^2},
\quad v=\tanh h_o.
\tag{R5}
\]

The same coefficients apply to leaf 4. Since \(h_o>0\) and \(0<\rho<1\),

\[
0<a<\rho.
\tag{R6}
\]

Conditional on the two inner spins the leaves are independent. If

\[
c_h=\operatorname{Cov}_h(\sigma_2,\sigma_3)>0,
\tag{R7}
\]

the reflected covariance block, indexed by \((1,2)\) on the left and \((4,3)\) on the right, is consequently

\[
C_h^\theta
=c_h\begin{pmatrix}a^2&a\\a&1\end{pmatrix}
=c_h(a,1)^{\mathsf T}(a,1).
\tag{R8}
\]

Strict positivity in R7 can also be checked directly. Integrating out the two leaves leaves a two-spin model with coupling \(J_c\) and equal effective field

\[
H=h_i+\operatorname{artanh}(\rho\tanh h_o).
\]

With \(v_H=\tanh H\), its covariance is

\[
c_h=\frac{\rho_c(1-v_H^2)^2}{(1+\rho_c v_H^2)^2}>0.
\tag{R9}
\]

At zero field, \(a=\rho\) and \(c_0=\rho_c\). Hence

\[
\boxed{
K_h^\theta
=\rho_c(\rho,1)^{\mathsf T}(\rho,1)
-c_h(a,1)^{\mathsf T}(a,1),
\qquad
\det K_h^\theta=-\rho_c c_h(\rho-a)^2<0.
}
\tag{R10}
\]

An explicit fixed witness is \(z=(1,-\rho)\):

\[
\boxed{z^{\mathsf T}K_h^\theta z=-c_h(a-\rho)^2<0.}
\tag{R11}
\]

Thus R1 fails even though the full four-by-four K is PSD and has nonnegative entries. The two reflected covariance blocks in R8 and at zero field are individually PSD; their rank-one directions differ under the actual field.

### Exact rational instance

Take all three couplings equal with \(\rho=\rho_c=1/2\), and take every site field equal to \(\operatorname{artanh}(1/2)\). Then

\[
a=\frac25,\qquad \tanh H=\frac23,
\qquad c_h=\frac{25}{242},
\]

\[
\boxed{
K_h^\theta
=\begin{pmatrix}
105/968&101/484\\[2pt]
101/484&48/121
\end{pmatrix},
\quad \det K_h^\theta=-\frac1{1936},
\quad (1,-\tfrac12)K_h^\theta(1,-\tfrac12)^{\mathsf T}
=-\frac1{968}.
}
\tag{R12}
\]

All fractions follow by substituting into R5 and R9. They are an exact certificate, not a numerical sampling argument.

## 4. Integrated loss and the fourth-order kernel also fail

Use the ray R4 and write \(a_t,c_t,K_t\). Integrating R11 gives

\[
\boxed{
z^{\mathsf T}\left(\int_0^tK_u^\theta\,du\right)z
=-\int_0^t c_u(a_u-\rho)^2\,du<0
\quad(t>0),\qquad z=(1,-\rho).
}
\tag{R13}
\]

Thus integration in source strength does not repair reflection positivity.

Let

\[
X=\alpha(\sigma_1+\sigma_4)+\beta(\sigma_2+\sigma_3),
\qquad
F_{ij}=-\kappa_4(\sigma_i,\sigma_j,X,X).
\tag{R14}
\]

Spin flip gives \(K_t=\tfrac12t^2F+O(t^4)\). The reflected coefficient is explicitly indefinite too. Put

\[
u=(\rho,1)^{\mathsf T},\quad e=(1,0)^{\mathsf T},
\quad B=\rho(1-\rho^2)\alpha^2>0.
\]

From R5,

\[
a_t=\rho-Bt^2+O(t^4),\qquad
c_t=\rho_c-C_2t^2+O(t^4)
\tag{R15}
\]

for some finite real \(C_2\). Substitution into R10 yields

\[
\boxed{
F^\theta=2\{C_2uu^{\mathsf T}
+\rho_cB(eu^{\mathsf T}+ue^{\mathsf T})\},
\qquad
\det F^\theta=-4\rho_c^2B^2<0.
}
\tag{R16}
\]

The determinant does not depend on \(C_2\), so no uncomputed field susceptibility is being assigned a sign. For example, at uniform source \(\alpha=\beta=1\) and \(\rho=\rho_c=1/2\), R9 gives \(C_2=27/8\), while \(B=3/8\). Hence

\[
\boxed{
F^\theta=\begin{pmatrix}33/16&15/4\\15/4&27/4\end{pmatrix},
\quad\det F^\theta=-\frac9{64},
\quad(1,-\tfrac59)F^\theta(1,-\tfrac59)^{\mathsf T}
=-\frac1{48}.
}
\tag{R17}
\]

For the integrated measure \(\widehat\nu_t\), the instantaneous measure \(\Pi_t\), and the fourth pair measure, source weighting multiplies the reflected blocks on both sides by the same positive diagonal matrix \(\operatorname{diag}(\alpha,\beta)\). Normalization divides by a positive scalar. Neither operation removes the negative quadratic direction. Therefore all three source-weighted pair kernels fail R1 on this example.

### Exact Poisson realization

Place the four vertices at consecutive lattice positions \((0,0,0),(1,0,0),(2,0,0),(3,0,0)\), keep equal nearest-neighbor couplings on this path, and center the Poisson source at the midpoint \(z=(3a/2,0,0)\), with any fixed \(r>0\). Its weights are precisely

\[
\alpha=ca^s\left(\frac{2r}{r^2+(3a/2)^2}\right)^s>0,
\qquad
\beta=ca^s\left(\frac{2r}{r^2+(a/2)^2}\right)^s>0.
\tag{R18}
\]

They obey R4 for every \(t>0\), so R10, R13, and R16 apply without changing the kernel shape. Uniform couplings are allowed, including any prescribed finite positive value. This is a finite path model; its law is not the four-site marginal of the infinite three-dimensional model, whose exterior interactions cannot be deleted in this calculation.

The implication excluded is precisely: reflection positivity of the original and positively tilted Ising covariances, plus ordinary Loewner positivity of their difference, would imply reflection positivity of the difference. That implication is false. A successful use of reflection positivity for the critical angular problem must retain a different positive object or additional original-model terms.

## 5. One actual Poisson pair changes the angular selection sign

The finite-scale equation in `scale-pressure-02.md` requires the sign of
\(s^2\eta\vartheta-\lambda\), where

\[
\mathscr H(t)=\tfrac12t^2V-P(t),\quad
\vartheta(t)=\frac{t\mathscr H_{tt}}{\mathscr H_t},
\qquad \lambda=s\Delta.
\tag{R19}
\]

Consider two neighboring vertices with a single ferromagnetic coupling and zero-field correlation \(\rho\in(0,1)\). Choose the Poisson center at their midpoint and the height r equal to half their physical separation. The two boundary directions are antipodal spatial vectors, with radial component zero. The two source weights are equal; choose the allowed common normalization so that \(X=\sigma_1+\sigma_2\).

Put \(p=(1+\rho)/2\), \(q=(1-\rho)/2\), \(C=\cosh(2t)\), and \(S=\sinh(2t)\). The unchanged two-spin law gives

\[
M(t)=pC+q,\qquad
m(t)=\frac{2pS}{pC+q},\qquad
V=2(1+\rho),\qquad
g_t=E_t\sigma_1\sigma_2=\frac{pC-q}{pC+q}.
\tag{R20}
\]

Let \(K_d,K_o\) be the diagonal and off-diagonal covariance losses. Then

\[
K_d=(m/2)^2,\qquad K_o=K_d-(g_t-\rho),
\]

\[
\mathscr H_{tt}=2(K_d+K_o),\qquad
\eta=\frac{K_d-K_o}{K_d+K_o}
=\frac{q(pC+q)}{p(C+1)-q(pC+q)}.
\tag{R21}
\]

The denominator is positive for t>0. The endpoint limits are

\[
\eta(t)\vartheta(t)\longrightarrow
\frac{3(1-\rho)}{1+3\rho}\quad(t\downarrow0),
\qquad
\eta(t)\vartheta(t)\longrightarrow
\frac{1-\rho}{1+\rho}\quad(t\to\infty).
\tag{R22}
\]

Here \(\vartheta\to3\) at zero because the source has a nonzero fourth deficit, and \(\vartheta\to1\) at infinity because m tends to 2 while \(m'\to0\).

For any permitted construction exponent, let \(\delta=\Delta/s\in(1/5,1/2)\). Choosing

\[
\frac{1-\delta}{1+\delta}
<\rho<\frac{3-\delta}{3(1+\delta)}
\tag{R23}
\]

is possible: the interval has positive length \(2\delta/[3(1+\delta)]\). Equations R22–R23 force the selection error \(\eta\vartheta-\delta\) to be positive at sufficiently small positive t and negative at sufficiently large finite t, for the same graph and source.

There is a fully explicit finite-strength instance. Take

\[
\Delta=\tfrac34,\quad s=\tfrac94,\quad\delta=\tfrac13,
\qquad \rho=\tfrac35\quad(J=\log2).
\tag{R24}
\]

Since \(\mathscr H_t>0\), R20–R21 show that the sign of \(\eta\vartheta-1/3\) is the sign of

\[
t\eta\mathscr H_{tt}-\tfrac13\mathscr H_t
=\frac{8}{15(4C+1)}\{5S-2t(C+4)\}.
\tag{R25}
\]

At \(t=\log2\), the braces equal

\[
\frac{75-98\log2}{8}>0.
\]

For example \(\log2<3/4\) follows from the first four terms of the positive exponential series at 3/4. At \(t=3\), the braces satisfy

\[
5\sinh6-6(\cosh6+4)<-\cosh6-24<0.
\tag{R26}
\]

This excludes either proposed universal sign of angular selection based only on pairwise ferromagnetism and the Poisson kernel. The finite graph lacks the infinite lattice's translation invariance; its center Laplacian must be retained in the full geometric equation. R25 is not a claim about the sign of the prescribed critical lattice's original-scale drift.

## 6. What ordinary PSD does give: a reversible positive Markov kernel

Let P be any symmetric nonnegative normalized pair array arising here: the instantaneous covariance-loss measure, its integrated version, or the fourth-defect pair measure. Let \(\nu_i=\sum_jP_{ij}>0\) on its support and

\[
T_{ij}=P_{ij}/\nu_i.
\tag{R27}
\]

Then T is a reversible Markov operator on \(L^2(\nu)\). Its PSD follows from that of P. Jensen's inequality gives its operator norm at most one, so

\[
0\preceq T\preceq I,\qquad T1=1.
\tag{R28}
\]

For sphere directions u, define

\[
b=E_\nu u,\quad M=E_\nu uu^{\mathsf T},\quad
C=E_P[u(i)u(j)^{\mathsf T}].
\]

Center each coordinate by its \(\nu\)-mean. R28 then gives the matrix bounds

\[
\boxed{bb^{\mathsf T}\preceq C\preceq M,
\qquad |b|^2\le\eta=\operatorname{tr}C\le1.}
\tag{R29}
\]

These are ordinary Markov/PSD statements and are compatible with the reflection failure above.

For the actual fourth source, \(\mathcal K=-\kappa_4(X^4)>0\), symmetry of its four marked occurrences gives

\[
\nabla_H\log\mathcal K=4s b,
\qquad
\boxed{\eta_0\ge\frac{|\nabla_H\log\mathcal K|^2}{16s^2}.}
\tag{R30}
\]

At the original centered lattice source, the spatial components vanish by reflection symmetry, so R30 includes \(\eta_0\ge (\partial_\ell\log\mathcal K)^2/(16s^2)\). Combined with the exact fourth equation it also gives

\[
(\Delta_H+\lambda)\mathcal K^{1/4}\ge0.
\tag{R31}
\]

This last consequence is also the direct chain rule from the already established positive-source fourth-root convexity and the Poisson eigen-equation. It is recorded as an angular formulation of that prior input, not counted as a new fourth-root theorem.

For the instantaneous finite-strength measure, with \(\mathscr H=t^2V/2-P\), its first angular moment is

\[
b_{\rm inst}
=\frac{\nabla_H\mathscr H_t-(\nabla_H\mathscr H)/t}
{s t\mathscr H_{tt}}.
\tag{R32}
\]

To verify R32, differentiate \(\mathscr H_t=tV-m\) and \(\mathscr H\) in q. Their displayed difference equals
\(t[\operatorname{Cov}_0(X,\nabla_HX)-\operatorname{Cov}_t(X,\nabla_HX)]\), exactly the first marginal numerator. Therefore R29 gives

\[
\eta\ge
\frac{|\nabla_H\mathscr H_t-(\nabla_H\mathscr H)/t|^2}
{s^2t^2\mathscr H_{tt}^{\,2}}.
\tag{R33}
\]

Equivalently, this is the Schur complement of the ordinary covariance-loss matrix on the directions \((X,\nabla_HX)\). It retains the finite-scale derivatives; it does not assign their signs.

## 7. A finite-support current transport improvement, with its exact limitation

At fourth order, let

\[
F_{ij}=-\kappa_4(\sigma_i,\sigma_j,X,X),\quad
v_i=\sum_jw_jF_{ij},\quad
\mathcal K=\sum_iw_iv_i,
\quad P_{ij}=w_iw_jF_{ij}/\mathcal K.
\tag{R34}
\]

The frozen one-leg transport theorem applies with the other three occurrences fixed, including all coincidences. Contracting two of them against w gives

\[
F_{ij}\ge G_{ik}F_{kj},\qquad
G_{ik}v_k\le v_i\le G_{ik}^{-1}v_k
\quad(G_{ik}>0).
\tag{R35}
\]

Consequently the actual fourth-defect Markov rows obey

\[
\boxed{T_i(j)=\frac{w_jF_{ij}}{v_i}
\ge G_{ik}^2 T_k(j).}
\tag{R36}
\]

Suppose the positive source support is finite and
\(g_*:=\min_{i,k\in\operatorname{supp}w}G_{ik}>0\). Average R36 over the stationary distribution of k to obtain the genuine minorization

\[
T_i(j)\ge g_*^2\nu_j.
\tag{R37}
\]

Subtracting the constant projection shows that every centered eigenvalue lies in \([0,1-g_*^2]\). More explicitly, \(T=g_*^2\Pi+(1-g_*^2)S\) for a reversible Markov S; on centered functions S is PSD because T is. Hence

\[
\boxed{
bb^{\mathsf T}\preceq C
\preceq(1-g_*^2)M+g_*^2bb^{\mathsf T},
\qquad
|b|^2\le\eta_0\le1-g_*^2(1-|b|^2).
}
\tag{R38}
\]

This is a quantitative finite-support improvement over R29 derived from the actual one-leg current transport, not from an invented stochastic ordering of currents. In the full Poisson source on the infinite critical lattice, the infimum of G over the support is zero. On a fixed macroscopic truncation whose diameter grows in lattice units, this g_* also degenerates. R38 therefore does not provide the macroscopic strict gap needed in the scale equation.

There is an exact obstruction to a source-uniform gap even within the prescribed critical free state. Take two distinct spins with correlation \(g=G(x,y)\) and the positive source \(X=\sigma_x+\sigma_y\). Their two-spin marginal is fixed by spin flip and g. Direct repeated-spin cumulant algebra gives

\[
F=\begin{pmatrix}
2(1+g)^2&4g(1+g)\\
4g(1+g)&2(1+g)^2
\end{pmatrix},
\quad
T=\frac1{1+3g}
\begin{pmatrix}1+g&2g\\2g&1+g\end{pmatrix}.
\tag{R39}
\]

The nonconstant eigenvalue is

\[
\boxed{\lambda_2(T)=\frac{1-g}{1+3g}.}
\tag{R40}
\]

The critical free two-point function tends to zero at large separation, as used in the frozen actual-state construction in `spherical-response.md`. Thus \(\lambda_2(T)\to1\) for two increasingly separated original spins. No positive gap uniform over all finite nonnegative sources follows from being in the actual critical law. The full Poisson family has a fixed extended shape rather than these selected two-site supports, so this statement does not exclude a shape-specific gap or a more refined angular estimate for that family.

## 8. Remaining target and source record

The new finite examples remove two overly broad routes: reflection positivity cannot simply be transferred to the difference kernel, and its angular selection error has no universal sign across positive source strengths. The ordinary positive Markov structure remains intact. Its centered correlation and finite-support current minorization yield R29–R38, while R40 explains why a uniform general-source gap is unavailable.

For the actual all-site Poisson source, the unresolved estimate must use its extended critical geometry in a way that survives the macroscopic support and retains the exact tilted current/covariance normalization. Nothing here establishes \(\nu_t(Q)=0\), the signed scale-tail integral, a non-Gaussian floor, or the original full scaling limit.

Sources consulted at the fixed Phase 1 commit `ad44e35149b82033b1705c47aabe30227b469c73`:

* `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md`, read in full: the signed field-envelope order, fourth PSD form, tree formula, and fourth-root Minkowski input. The present R10–R17 concern a different reflected cross block.
* `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md`, read in full: Theorem 1, including repeated occurrences and critical free passage, supplies R35. Its exact current proof is used with its stated scope; no remote-source support domination is assumed.
* `research/critical-3d-ising-conformal-limit-3/work/spherical-response.md`: the prior actual-state far-separated-spin argument and the recorded critical two-point decay input.
* Own [scale-pressure-02.md](scale-pressure-02.md), read in full: the instantaneous angular selection target and its conditional all-real-scale consequences.
* Own [symmetry-02.md](symmetry-02.md): the distinct integrated angular measure and the complete finite-mesh drift terms.

The new examples are analytic finite calculations; their rational certificates are supplied explicitly. An exploratory check for a stronger nonnegative Gram factorization of covariance loss did not produce a proof or counterexample and is not used. In particular ordinary PSD, complete positivity of a matrix, and spatial reflection positivity have not been identified with one another.
