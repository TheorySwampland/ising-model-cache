# Compact relative shape and a boundary of radial scale selection

Date: 2026-10-28 (America/Los_Angeles). Continuation from main f3af2a10360d98855dff441eec50ba8e9c18fbc2.

The complete root guide and unit ENTRY were read. The actual-model part retains the original critical homogeneous nearest-neighbor free Ising law, all real observation radii, and the prescribed field amplitude. The auxiliary Dirichlet and Student variables below disintegrate its positive fourth tensor; they do not replace the spin law.

The leading addition is quantitative control of the auxiliary variables that were introduced in symmetry-06 and used in symmetry-08–09. In the exact center-averaged lift:

* every Dirichlet coordinate has a uniform inverse moment of every order below \(s-3/2\), and the corresponding joint product bounds also hold;
* the relative dispersion \(Y=d(v,\theta)/R^2\) has a uniform upper tail \(O(M^{-4(s-3/2)})\), on all real scales. In particular its first and second moments are bounded without a Binder floor;
* on the already paid record set with parameter \(\gamma=4\), its lower tail is \(O(u^{2/5}+R^{-4})\). The microscopic atom at zero remains in the finite-scale formula;
* these estimates give joint compactness of an interior Dirichlet parameter, a nonzero finite radial variable, and a normalized relative shape on that record set. The common Student center stays independent.

The final part gives an explicit limitation of radial-only selection. A positive, translation-invariant, cubic-invariant, permutation-symmetric four-tensor satisfying the tested fixed-pair PSD inequalities can have exactly constant pure-power fourth amplitudes for every radial probe, while its tensor blow-downs form a nonconstant logarithmically periodic orbit. This is a counterexample within that tensor-property class, **not** a construction of an Ising spin law or a counterexample to the prescribed nearest-neighbor model.

Basic normalized four-kernel compactness, its simultaneous Schwartz-probe scope, and its exact scale identity were already established in frozen Phase 1. They are explicitly retained as prior results in Section 6 rather than claimed again.

## 1. Actual source, prior joint tail, and the exact lift

Fix
\[
 \frac12<\Delta<1,\qquad s=3-\Delta,\qquad
 \alpha=s-\frac32\in(1/2,1),\qquad
 p_s(x)=(1+|x|^2)^{-s}.
\tag{SH1}
\]
The original source is \(c2^sR^{-s}p_s((i-\zeta)/R)\). Its common positive amplitude cancels from every probability below. Write
\[
 D_4(i_1,i_2,i_3,i_4)
 =-\kappa_4(\sigma_{i_1},\sigma_{i_2},\sigma_{i_3},\sigma_{i_4})\ge0.
\]
The full ordered four-mark law at fractional center \(\zeta\) is the one in (J2):
\[
 \Pi_{R,\zeta}(i_1,\ldots,i_4)
 =\frac{\prod_jp_s((i_j-\zeta)/R)D_4(i_1,\ldots,i_4)}
             {K_s(R,\zeta)}.
\tag{SH2}
\]
Here \(K_s\) is the height-one fourth defect. Center averaging means averaging its unnormalized numerator and denominator, equivalently mixing the probabilities in (SH2) with weights \(K_s(R,\zeta)\,d\zeta\). Denote that probability by \(\overline\Pi_R\), with physical marks \(x_j=(i_j-\zeta)/R\).

The inherited mixed-source inequality and the old Poisson tail comparison give, for every specified subset \(I\) and all \(L_j\ge1\),
\[
 \overline\Pi_R\{|x_j|>L_j\text{ for every }j\in I\}
 \le A_s^{|I|}\prod_{j\in I}L_j^{-2\alpha},
\tag{SH3}
\]
and consequently
\[
 \sup_{R\ge1}
 E_{\overline\Pi_R}\prod_{j=1}^4(1+|x_j|)^{b_j}<\infty
 \quad\text{if every }0\le b_j<2\alpha.
\tag{SH4}
\]
These are (J7)–(J8), including their floor-free normalization and uniform fractional-center scope. Their proofs and the fixed-pair PSD input remain credited to symmetry-06 and its stated frozen sources.

Put \(v_1=0\), \(v_j=i_j-i_1\), and let \(\theta\) initially have Dirichlet \((s,s,s,s)\) law. Define
\[
 \bar v_\theta=\sum_j\theta_jv_j,\qquad
 d(v,\theta)=\sum_j\theta_j|v_j-\bar v_\theta|^2,\qquad
 Y=\frac{d(v,\theta)}{R^2},\qquad Z=\frac1{1+Y}.
\tag{SH5}
\]
In the actual augmented relative law the weight of \((v,\theta)\) is proportional to
\[
 D_4(0,v_2,v_3,v_4)(1+d(v,\theta)/R^2)^{-\beta},
 \qquad \beta=4s-\frac32.
\tag{SH6}
\]
Thus the \(Z\)-marginal is exactly the Stieltjes posterior \(\nu_R\) of symmetry-09. Conditional on \((v,\theta)\), the physical marks are
\[
 \boxed{
 x_j=\frac{v_j-\bar v_\theta}{R}+\sqrt{1+Y}\,W,
 \qquad
 W\ \perp\ (v,\theta),
 }
\]
\[
 \Pr(W\in dw)
 =c_s^{\rm St}(1+|w|^2)^{-4s}\,dw,\qquad
 c_s^{\rm St}=\frac{\Gamma(4s)}
                  {\pi^{3/2}\Gamma(4s-3/2)}.
\tag{SH7}
\]
This is precisely the earlier Feynman–Student construction (J22)–(J24), or (TR25). Averaging the fractional center turns the common integer translate into the full integral, so (SH6)–(SH7) are exact, not a continuum approximation to the spin model.

## 2. Uniform inverse moments of the Dirichlet coordinates

There is a useful second conditional description of the same augmentation. Given all four physical marks, set \(a_j=1+|x_j|^2\). Then
\[
 \boxed{
 \theta_j=\frac{G_j}{G_1+\cdots+G_4},
 \quad
 G_j\text{ independent Gamma}(s,\text{ rate }a_j).
 }
\tag{SH8}
\]
Indeed the change from four independent gamma variables to their sum and proportions gives the density
\[
 \frac{\Gamma(4s)}{\Gamma(s)^4}
 \left(\prod_j a_j^s\theta_j^{s-1}\right)
 \left(\sum_j a_j\theta_j\right)^{-4s}
\]
on the simplex. Its denominator is the original product
\(\prod_j a_j^{-s}\), by the elementary Feynman identity. Integrating the common center then gives (SH6), so (SH8) describes the very same joint measure.

Let \(0\le q_j<\alpha\), and put \(Q=\sum_jq_j\). For nonnegative \(g_j\),
\[
 \left(\sum_jg_j\right)^Q
 \le 4^{(Q-1)_+}\sum_jg_j^Q.
\]
Using the independent gamma moments in (SH8), each term has a finite constant times the rate factor
\[
 a_j^{-(Q-q_j)}\prod_{i\ne j}a_i^{q_i}
 =a_j^{-Q}\prod_i a_i^{q_i}
 \le\prod_i a_i^{q_i}.
\]
Negative gamma moments exist because \(q_i<\alpha<s\). Thus
\[
 E\left[\prod_j\theta_j^{-q_j}\,\middle|\,x_1,\ldots,x_4\right]
 \le C_{s,\boldsymbol q}\prod_j(1+|x_j|^2)^{q_j}.
\]
The old joint physical moment estimate (SH4), with exponents \(2q_j<2\alpha\), now proves the new uniform bound
\[
 \boxed{
 \sup_{R\ge1}
 E\prod_{j=1}^4\theta_j^{-q_j}
 \le C_{s,\boldsymbol q}<\infty,
 \qquad 0\le q_j<s-\frac32.
 }
\tag{SH9}
\]
Every expectation in this section is under the exact actual-model augmentation. There is no reciprocal fourth amplitude on the right.

For \(0<q<\alpha\), (SH9) implies
\[
 E\theta_{\min}^{-q}\le C_{s,q},
 \qquad
 \Pr(\theta_{\min}\le t)\le C_{s,q}t^q.
\tag{SH10}
\]
It also bounds simultaneous approach to any specified faces:
\[
 \Pr(\theta_j\le t_j\text{ for all }j\in I)
 \le C_{s,\boldsymbol q}\prod_{j\in I}t_j^{q_j}.
\tag{SH11}
\]
Choosing slightly larger exponents below \(\alpha\) pays uniform integrability at every strict exponent in (SH9).

In particular, every subsequential joint limit of the augmented laws gives probability one to the open simplex. A Dirichlet face cannot acquire limiting mass merely because the total fourth defect vanishes. This does not assert a density or independence for the limiting Dirichlet parameter.

## 3. A four-mark mechanism gives a stronger upper tail for dispersion

The physical single-mark tail only gives moments below \(2\alpha<2\) for an individual \(x_j\). The dispersion \(Y\) has substantially more integrability.

Choose \(b_s>0\) so small that
\[
 c_s^{\rm St}\operatorname{vol}(B(0,b_s))\le\frac18.
\]
Conditional on \((v,\theta)\) with \(Y\ge M\), (SH7) gives, for each \(j\),
\[
 \Pr(|x_j|\le b_s\sqrt M\mid v,\theta)
 \le c_s^{\rm St}\operatorname{vol}(B(0,b_s))
 \le\frac18.
\]
The centers of these four balls in the \(W\)-coordinate can be arbitrary. Their radii are at most \(b_s\), because \(M/(1+Y)\le1\). The union bound consequently gives
\[
 \Pr(|x_j|>b_s\sqrt M\text{ for all }j\mid v,\theta)
 \ge\frac12
 \quad\text{on }\{Y\ge M\}.
\]
Apply the four-mark version of (SH3). Once \(b_s\sqrt M\ge1\),
\[
 \frac12\Pr(Y\ge M)
 \le \overline\Pi_R(|x_j|>b_s\sqrt M\text{ for all four }j)
 \le A_s^4(b_s\sqrt M)^{-8\alpha}.
\]
Enlarging the constant for the remaining finite range proves
\[
 \boxed{
 \sup_{R\ge1}\Pr(Y\ge M)
 \le C_s M^{-4\alpha},\qquad M\ge1.
 }
\tag{SH12}
\]
This bound uses the simultaneous physical tail of all four marks and the common-center scale in the exact lift. It does not follow by treating the four marks as independent.

Layer-cake integration gives
\[
 \boxed{
 \sup_{R\ge1}E Y^q<\infty
 \quad(0<q<4\alpha),\qquad
 \sup_{R\ge1}E(Y+Y^2)<\infty.
 }
\tag{SH13}
\]
The second statement uses the strict inequality \(s>2\), hence \(4\alpha>2\). In terms of the original Stieltjes posterior,
\[
 \nu_R([0,z])\le C_s z^{4\alpha}\quad(0<z\le1/2),
 \qquad
 \sup_R E_{\nu_R}Z^{-q}<\infty\quad(q<4\alpha).
\tag{SH14}
\]
Strictly subcritical moments are uniformly integrable by choosing a larger exponent. These conclusions hold on every real scale and need no record selection, infrared estimate, or non-Gaussian floor.

The result does not give second moments for the individual physical marks. Large relative displacement of one mark can be accompanied by a small corresponding Dirichlet weight; (SH9) and (SH13) control these two quantities separately.

## 4. The existing record theorem pays the other dispersion endpoint

Let
\[
 \mathcal R(v)=\sum_{j=1}^4|v_j-\bar v|^2,\qquad
 \bar v=\frac14\sum_jv_j.
\]
For every \(0<\gamma<59/12\), the inherited record set \(\mathcal E_\gamma\) from (J35)–(J39) has the previously proved positive lower logarithmic density. On it,
\[
 \overline\Pi_R\{\mathcal R(v)/R^2\le \varepsilon^2\}
 \le C_{s,\gamma}\varepsilon^\gamma
\tag{SH15}
\]
when \(0<\varepsilon\le1\), \(\varepsilon R\ge R_0\), and \(R\) is sufficiently large in that set. This is the existing Gaussian record result and its existing Poisson transfer. No new record density or all-scale collision estimate is claimed.

The deterministic comparison
\[
 d(v,\theta)
 =\sum_j\theta_j|v_j-\bar v_\theta|^2
 \ge\theta_{\min}\sum_j|v_j-\bar v_\theta|^2
 \ge\theta_{\min}\mathcal R(v)
\tag{SH16}
\]
connects that physical theorem to the auxiliary dispersion. Thus, for \(0<t,u\le1\),
\[
 \Pr(Y\le u)
 \le \Pr(\theta_{\min}\le t)
       +\Pr(\mathcal R(v)/R^2\le u/t).
\]
If the scale condition in (SH15) is too small, enlarge its radius to \(R_0/R\). With (SH10), this yields
\[
 \Pr(Y\le u)
 \le C_{s,q,\gamma}
 \left[t^q+(u/t)^{\gamma/2}+R^{-\gamma}\right].
\]
Choose \(t=u^{\gamma/(\gamma+2q)}\). We obtain
\[
 \boxed{
 \Pr(Y\le u)
 \le C_{s,q,\gamma}
 \left[u^{\,\gamma q/(\gamma+2q)}+R^{-\gamma}\right],
 \quad R\in\mathcal E_\gamma,
 \quad0<q<\alpha.
 }
\tag{SH17}
\]
All constants may depend on the selected fixed parameters, never on a defect floor.

The convenient choices \(\gamma=4\), \(q=1/2<\alpha\) give
\[
 \boxed{
 \Pr(Y\le u)\le C_s(u^{2/5}+R^{-4}),
 \quad R\in\mathcal E_4,\quad0<u\le1.
 }
\tag{SH18}
\]
The preexisting density estimate for this set is at least
\((59/12-4)/(9-4)=11/60\). The number \(11/60\) is an inherited record consequence, not a new scale-selection result.

### 4.1 The microscopic atom must remain

At finite \(R\), the all-equal four-mark configuration contributes the atom \(2\) to \(\mu_s\). Therefore \(Y=0\) has strictly positive probability. In particular the unregularized expectation \(EY^{-r}\) is infinite for every \(r>0\). Dropping the \(R^{-4}\) term in (SH18) at arbitrarily small \(u\) would be incorrect.

A uniform and useful finite-scale statement instead is
\[
 \boxed{
 \sup_{\substack{R\in\mathcal E_4\\R\ge R_1}}
 E(Y+R^{-2})^{-r}<\infty,
 \qquad 0<r<2/5.
 }
\tag{SH19}
\]
Indeed integration of (SH18) over \(u\in[R^{-2},1]\) gives a bounded contribution from \(u^{2/5}\), while its atomic error is at most
\(C R^{-4}(R^{-2})^{-r}=C R^{-4+2r}\).
Equivalently the random variable in (SH19) is
\((R^2/(1+d(v,\theta)))^r\).

For general \(\gamma,q\), the same argument gives every
\(r<\gamma q/(\gamma+2q)\); the inequality \(2r<\gamma\) needed for the atomic term is automatic. The translated \(Z\)-statement controls the regularized inverse of \(1-Z\). Every record-scale weak limit has
\[
 \Pr(0<Z<1)=1,\qquad
 E Z^{-q}<\infty\ (q<4\alpha),\qquad
 E(1-Z)^{-r}<\infty\ (r<2/5).
\tag{SH20}
\]
Slightly higher strict exponents give convergence of the corresponding positive moments and regularized inverse moments along any convergent record subsequence. This adds a genuine endpoint-tail payment to the earlier weak posterior compactness.

## 5. A nondegenerate joint relative shape on the paid record set

For \(d(v,\theta)>0\), define
\[
 B_j(v,\theta)=\frac{v_j-\bar v_\theta}{\sqrt{d(v,\theta)}}.
\]
Set all \(B_j=0\) when \(d=0\). On the nonzero-dispersion event,
\[
 \sum_j\theta_jB_j=0,\qquad
 \sum_j\theta_j|B_j|^2=1,\qquad
 |B_j|^2\le\theta_j^{-1}.
\tag{SH21}
\]
Thus (SH9) pays the full family of shape-product moments
\[
 \sup_R E\prod_j(1+|B_j|)^{b_j}<\infty
 \qquad(0\le b_j<2\alpha).
\tag{SH22}
\]
For example expand the four factors into a finite sum of products bounded by the inverse-Dirichlet products. This is a bound on normalized relative shape, distinct from the original physical-mark tail.

Take any sequence \(R_n\to\infty\) in \(\mathcal E_4\). The bounds (SH9), (SH12), (SH18), and (SH22) give a further joint subsequence
\[
 (\theta,B_1,\ldots,B_4,Y,W)
 \ \Longrightarrow\
 (\theta^\infty,B_1^\infty,\ldots,B_4^\infty,Y^\infty,W).
\tag{SH23}
\]
The limit has, almost surely,
\[
 \theta_j^\infty>0,\quad
 0<Y^\infty<\infty,\quad
 \sum_j\theta_j^\infty B_j^\infty=0,\quad
 \sum_j\theta_j^\infty|B_j^\infty|^2=1.
\tag{SH24}
\]
The zero-dispersion probability tends to zero by (SH18), so the second constraint is not lost. The Student variable retains its fixed law and remains independent of all the relative variables, since that product structure is exact before the limit.

The entire physical marked limit is
\[
 \boxed{
 x_j^\infty
   =\sqrt{Y^\infty}\,B_j^\infty
     +\sqrt{1+Y^\infty}\,W.
 }
\tag{SH25}
\]
The already paid all-pair record theorem (J41) further implies
\(B_i^\infty\ne B_j^\infty\) almost surely for \(i\ne j\): the physical difference is
\(\sqrt{Y^\infty}(B_i^\infty-B_j^\infty)\), and \(Y^\infty\) is positive and finite.

This is an actual joint radius/shape compactness statement with no mass on an auxiliary simplex face, no radial endpoint mass, and a normalized nonzero shape. It identifies neither the law of that shape nor its possible dependence on \(Y^\infty\). Cubic symmetry and occurrence permutation symmetry remain; rotational symmetry is not obtained. The total unnormalized fourth defect may still tend to zero.

### 5.1 What this also pays for profile changes

The physical joint tail already implies a useful precise extension of the prior common-tensor interpretation. Keep the same field amplitude and take any finitely many positive Poisson probes
\[
 f_j(x)=(1+|(x-z_j)/r_j|^2)^{-t_j},
 \qquad t_j>3/2,\quad r_j>0.
\]
Their mixed fourth contraction divided by the original \(K_s\) is exactly the expectation under (SH2) of
\[
 L_{\boldsymbol f}(x_1,\ldots,x_4)
   =\prod_j\frac{f_j(x_j)}{p_s(x_j)}.
\tag{SH26}
\]
On a compact set of the parameters it is bounded by a fixed constant times
\(\prod_j(1+|x_j|)^{2(s-t_j)_+}\).
For every \(t_j>3/2\), an exponent \(a>1\) can be chosen with
\(a(s-t_j)_+<\alpha\) for all four \(j\). Equation (SH4) therefore pays uniform integrability of (SH26), including when the new probes have heavier tails.

Consequently along any fixed complete marked-law subsequence, every such mixed profile ratio converges to the corresponding expectation of (SH26) under the same marked limit. If all four probes are equal, their own normalized four-mark law is the positive reweighting by \(L_{\boldsymbol f}\), divided by its expectation. Its denominator is strictly positive, and is uniformly bounded below on compact profile-parameter sets using (SH3) and positivity on a fixed physical ball. This uses one common field amplitude, not a new independently chosen normalization for each profile.

The source-center averaged version is exact. The original-center version has the same weak limiting statement: shifting the fractional center within one lattice cell changes every Poisson weight by a multiplicative \(1+O(R^{-1})\) and physical positions by \(O(R^{-1})\); the just-proved uniform integrability pays (SH26). This observation extends the marked formulation to the polynomial tails explicitly. It is not a new proof of the already existing Schwartz-tensor compactness theorem.

## 6. The older tensor compactness does not supply a homogeneous tangent

Frozen Phase 1 unit 3.3.2 already proved the existence of nonzero positive tempered normalized fourth-kernel tangents, simultaneously on all Schwartz tests, in schwartz-defect-tangent, (SD19)–(SD23). Its normalized-fourth-macroscopic-spread then gave a tangent with mass off the full diagonal. Later fixed-pair record separation supplied the stronger all-pair result used here. Both relevant original unit-3.3.2 manuscripts were read in full for the present bounded provenance comparison.

The exact projective scale identity is already (SD23). In raw fourth notation, if
\[
 \mathfrak T_R
   =K_g(R)^{-1}\sum_{i_1,\ldots,i_4}
       D_4(i_1,\ldots,i_4)\,
       \delta_{(i_1/R,\ldots,i_4/R)},
\]
then, with \(D_L(x)=x/L\),
\[
 \mathfrak T_{LR}
   =\frac{(D_L)_*\mathfrak T_R}
          {\left\langle(D_L)_*\mathfrak T_R,g^{\otimes4}\right\rangle}.
\tag{SH27}
\]
Thus homogeneity would make a tangent a fixed point of this whole scale action. Scalar radial amplitude limits only evaluate part of that action. Neither the old compactness nor the new radius/shape tail control forces such a fixed point.

The following fully explicit tensor construction demonstrates that limitation even after retaining positivity, the tested fixed-pair PSD condition, permutation symmetry, translation invariance and cubic symmetry. It goes beyond an arbitrary one-dimensional Stieltjes measure, while stopping well short of Ising realizability.

## 7. An explicit positive tensor invisible to every common-center radial probe

Choose parameters
\[
 \frac12<\delta<1,\qquad 0<\tau<1,\qquad
 0<\epsilon<1,\qquad \omega>0.
\]
Here \(\delta\) is a construction parameter for this example, not a conclusion about the physical Ising exponent.

For \(n\in S^2\), let
\[
 A_n=I+\tau nn^{\mathsf T},\qquad
 h_n(x)=e^{-x^{\mathsf T}A_nx/2},\qquad
 H(n)=n_1^4+n_2^4+n_3^4-\frac35.
\tag{SH28}
\]
Uniform spherical measure is normalized to one. The function \(H\) has zero mean, is invariant under the cubic orthogonal group, and satisfies \(|H|\le2/5\). In particular
\[
 a(r,n)=1+\epsilon\cos(\omega\log r)H(n)>0.
\]
Define a positive four-variable measure by its density away from the full diagonal:
\[
 \boxed{
 T_\epsilon(x_1,\ldots,x_4)
  =\int_0^\infty r^{-3-4\delta}\frac{dr}{r}
    \int_{\mathbb R^3}dz\int_{S^2}dn\,
      a(r,n)\prod_{j=1}^4h_n((x_j-z)/r).
 }
\tag{SH29}
\]
All its asserted properties follow from this positive integral; no numerical test is used.

### 7.1 Local finiteness, temperedness, and the required positivity

For \(f\in L^1\cap L^4\), write
\[
 F_{r,n}f(z)=\int f(x)h_n((x-z)/r)\,dx.
\]
Young's inequality, uniformly in \(n\), gives
\[
 \int |F_{r,n}f|^4\,dz
 \le C_\tau
 \begin{cases}
    r^{12}\|f\|_4^4,&0<r\le1,\\
    r^3\|f\|_1^4,&r\ge1.
 \end{cases}
\tag{SH30}
\]
After multiplication by \(r^{-3-4\delta}\,dr/r\), the two scale integrals are
\(\int_0^1r^{9-4\delta}\,dr/r\) and
\(\int_1^\infty r^{-4\delta}\,dr/r\).
Both are finite. Compact box indicators therefore prove local finiteness. Taking a product polynomial envelope with each one-variable factor in \(L^1\cap L^4\) proves temperedness on \(\mathbb R^{12}\). More generally, Hölder in \(z\) handles four different test factors. All Poisson probes with exponent \(t>3/2\), and all Schwartz probes, are covered.

Translation invariance follows by shifting \(z\). The four slots are permutation symmetric. Under a cubic rotation or reflection \(C\), change \(z\) to \(Cz\) and \(n\) to \(Cn\); the factor \(H\) is unchanged. These are the stated spatial symmetries.

For nonnegative tests \(f,h\) and any real signed test \(g\), the fixed-pair form is
\[
 T_\epsilon(f,h,g,g)
 =\int r^{-3-4\delta}\frac{dr}{r}\,dz\,dn\,
       a(r,n)(F_{r,n}f)(F_{r,n}h)(F_{r,n}g)^2
 \ge0.
\tag{SH31}
\]
The same rank-one representation proves the fixed-point kernel PSD wherever that pointwise formulation is finite. The tested form (SH31) is the one needed for positive-source fourth-root convexity and the inherited mixed-source inequalities.

This construction is absolutely continuous as a positive Radon measure. Its possible density singularity lies on the full diagonal and is locally integrable; it gives no mass to any pair diagonal.

### 7.2 Every radial mixed probe removes the oscillating part exactly

Suppose \(f_1,\ldots,f_4\) are radial about the same center and belong to \(L^1\cap L^4\). After using translation invariance to set that center to zero, rotation of \(z\) shows that
\[
 \int_{\mathbb R^3}\prod_jF_{r,n}f_j(z)\,dz
\]
is independent of \(n\). Since \(\int H(n)\,dn=0\), the oscillating part in (SH29) integrates to zero at every individual \(r\). Consequently
\[
 T_\epsilon(f_1,\ldots,f_4)=T_0(f_1,\ldots,f_4)
\tag{SH32}
\]
for every such radial family, without a limiting operation.

The \(a\equiv1\) tensor is homogeneous of density degree \(-4\delta\): substitute \(z=Lz'\), \(r=Lr'\) in (SH29). If \(f_R(x)=f(x/R)\), this gives
\[
 T_\epsilon(f_R,f_R,f_R,f_R)
   =R^{12-4\delta}T_0(f,f,f,f).
\tag{SH33}
\]
Thus the pure-power source factor \(R^{-(3-\delta)}\) produces an exactly constant, strictly positive fourth amplitude for every nonzero radial nonnegative probe, including every allowed Poisson exponent. All common-center radial mixed contractions have the same exact homogeneous behavior. This is stronger radial data than the scalar amplitude condition of symmetry-09.

### 7.3 The full tensor has a genuine oscillating angular component

For a non-full-diagonal configuration put
\[
 \bar x=\frac14\sum_jx_j,\qquad
 M=\sum_j(x_j-\bar x)(x_j-\bar x)^{\mathsf T},\qquad
 S=\operatorname{tr}M>0,\qquad
 Q_n=S+\tau n^{\mathsf T}Mn.
\]
The center integral is explicit:
\[
 \int dz\prod_jh_n((x_j-z)/r)
  =C_\tau r^3e^{-Q_n/(2r^2)},\qquad
 C_\tau=(\pi/2)^{3/2}(1+\tau)^{-1/2}.
\]
Performing the one-dimensional scale integral yields
\[
 T_\epsilon(x)=T_0(x)+\epsilon\,\Re T_\omega(x),
\]
\[
 T_\omega(x)=
 C_\tau\,2^{\,2\delta-1-i\omega/2}
 \Gamma(2\delta-i\omega/2)
 \int_{S^2}H(n)Q_n^{-2\delta+i\omega/2}\,dn.
\tag{SH34}
\]
In particular
\[
 T_0(Lx)=L^{-4\delta}T_0(x),\qquad
 T_\omega(Lx)=L^{-4\delta+i\omega}T_\omega(x).
\tag{SH35}
\]

The latter coefficient is not identically zero for an analytic choice of the parameters. To see this, take \(M\) of rank one in the first coordinate direction, absorb \(S\) into an irrelevant nonzero factor, and put \(q=-2\delta+i\omega/2\). The angular integral becomes
\[
 \int H(n)(1+\tau n_1^2)^q\,dn.
\]
Its constant and first-order terms vanish, while the second-order coefficient is
\[
 \frac{q(q-1)}2\tau^2
 \int H(n)n_1^4\,dn
 =\frac{q(q-1)}2\tau^2\frac{16}{1575}.
\tag{SH36}
\]
The value \(16/1575\) follows from the spherical moments
\(E n_1^8=1/9\), \(E n_1^4n_2^4=1/105\), and \(E n_1^4=1/5\).
The coefficient is nonzero. First choose a sufficiently small positive \(\omega\), so the gamma factor stays nonzero by continuity from \(\Gamma(2\delta)>0\), and then a sufficiently small positive \(\tau\). Analyticity of the binomial expansion makes the nonzero quadratic term dominate its \(O(\tau^3)\) remainder. A neighborhood of that configuration, including configurations with all four points distinct, therefore detects \(T_\omega\).

### 7.4 No phase tangent is homogeneous

The density of the normalized tensor blow-down is
\[
 R^{4\delta}T_\epsilon(Rx)
 =T_0(x)+\epsilon\Re\{e^{i\omega\log R}T_\omega(x)\}.
\tag{SH37}
\]
Every sequence of \(R\)'s has a subsequence with convergent phase, and all its tensor tangents lie on this periodic circle. No real phase combination
\(\Re(e^{i\phi}T_\omega)\) can vanish identically: dilating by
\(L=e^{\pi/(2\omega)}\) rotates the complex coefficient by \(i\), so such a vanishing identity would force both real and imaginary parts of \(T_\omega\) to vanish, contrary to (SH36).

Nor can one of these tangents be homogeneous of density degree \(-4\delta\). Otherwise (SH35) would make its oscillating part invariant under every phase rotation, again forcing \(T_\omega=0\). A different homogeneous degree is excluded by the nonzero radial contraction (SH33), which already fixes that degree. Thus there is no homogeneous tangent anywhere on the circle, despite the exact scalar radial amplitude limits.

The example retains the tensor properties stated in Section 7.1, and even has no pair-diagonal mass. It is not asserted to satisfy the full Ising moment hierarchy, the bounded-spin identities, nearest-neighbor DLR relations, current switching constraints, or the target field-law axioms. It therefore rules out only the inference from the displayed tensor properties and radial data to homogeneous tensor selection. Any use of additional actual-model identities remains open.

## 8. Result boundary and the next actual observable

The actual-model improvement is a paid joint radius/shape compactness statement. The auxiliary simplex cannot lose mass to a face; the normalized dispersion has a bounded second moment on all real scales; and on the old record set it also has a uniform regularized inverse moment. These estimates make it legitimate to retain relative shape together with radius, rather than only the bounded posterior variable \(Z\).

The scalar scale identities still leave the law of that shape, its correlation with radius, and its nonradial source responses uncontrolled. The tensor example shows exactly why proving every common-center radial fourth amplitude is insufficient within the positivity class used so far. A useful next estimate must involve a genuinely nonradial mixed source, a signed angular mode of the actual relative tensor, or a further physical identity coupling that mode to the scale evolution. The example does not prove that the critical Ising tensor has such an oscillation.

No nonzero physical Binder limit, fixed pure-power spin-field amplitude, full-sequence field law, or Möbius covariance is obtained. The original problem remains open.

## 9. Source and derivation record

* [symmetry-06.md](symmetry-06.md), (J7)–(J8), (J21)–(J24), and (J35)–(J41): inherited joint physical tails, exact positive Dirichlet–Student lift, and record-set separation. The new bounds (SH9), (SH12), and (SH17) are explicitly derived from those inputs here.
* [symmetry-08.md](symmetry-08.md), (AB34)–(AB37), and [symmetry-09.md](symmetry-09.md), (TR17)–(TR25): the actual Stieltjes posterior and the original pure-power/source-center conventions. Their scalar transport and beta characterization are not newly claimed.
* [magnetic-localization-03.md](magnetic-localization-03.md), (ML31)–(ML38): inherited source Harnack, positive dilation, and the normalized Poisson tail. No tail was obtained by dividing an absolute estimate by an unknown defect.
* Frozen Phase 1 [schwartz-defect-tangent.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-defect-tangent.md), blob 27ef8230523c78b41ca443801188119f90d42d78, read in full: (SD19)–(SD23) already give positive tempered tensor compactness and the real-scale relation. Section 6 records their ownership; it does not repackage them as a new compactness result.
* Frozen Phase 1 [normalized-fourth-macroscopic-spread.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/normalized-fourth-macroscopic-spread.md), blob 8e7b30a201b60e074f42aa5628c495d289e46b01, read in full: the earlier off-full-diagonal tangent and its distinction from complete pair separation.
* The record density and all-pair upgrade remain those of frozen Phase 1 [fourth-block-collision-separation.md](https://github.com/TheorySwampland/ising-model/blob/ad44e35149b82033b1705c47aabe30227b469c73/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fourth-block-collision-separation.md), blob 69b2d6aa2cc34ae6d0581ffad514faed5881eb8b, adopted through the fully written Poisson transfer in symmetry-06. Their constants and selected-scale quantifiers are unchanged.

All new calculations are analytic author derivations. No independent review loop, numerical parameter fit, or change to a frozen or parallel unit is part of this note.
