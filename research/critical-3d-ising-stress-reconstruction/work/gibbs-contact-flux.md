# Removing the white part of the Ward problem on the original magnetic sequence

Use the window and magnetic normalization in [the foundation](../input/foundation.md). Let the actual law along an arbitrary sequence of real meshes converge to $X$, and let its covariance be $c\delta+C_0$. The [Gibbs cell splitting theorem](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/gibbs-contact-splitting.md) constructs fields on those very spins,
$$
 Y_j(f)=\mathbb E[X_j(f)\mid\mathcal G_j],\qquad Z_j(f)=X_j(f)-Y_j(f),
 \qquad (Z_j,Y_j)\longrightarrow(W_c,Y).
$$
All finite joint smooth-test moments converge along the constructed full sequence, $W_c$ is independent centered white noise of strength $c$, and $Y$ is a random field with the regular moment densities $s_n$ of $X$. A predicted coefficient in a cell depends only on its boundary spins by finite-volume DLR. Thus replacing a compact smear of $Y$ or $W_c$ by one of $Y_j$ or $Z_j$ enlarges its support by at most a cell diameter and one lattice step, tending to zero. The cell sizes are first fixed in physical units and finally decreased by the diagonal prescribed in the cited theorem. The field itself outside a new tensor insertion will always be $X_j$.

## Scalar flux at overlapping and crossing sources

Suppose $c>0$. Choose smooth nonnegative compact unit mollifiers $h_{\ell,\pm,x}$ in disjoint balls of radius $\ell$ about $x\pm 2\ell e$ for one fixed unit vector $e$. Define the ordinary spin tensor
$$
 U^{\ell,j}_{\mu\nu}(x)=-\frac{\delta_{\mu\nu}}{2c}
             Z_j(h_{\ell,+,x})Z_j(h_{\ell,-,x}).                         \tag{1}
$$
Once the cell diameter is smaller than the separation of the balls, the two innovations never use the same cell interior. Each is a sum of centered finite-cell innovations. Condition on the full exterior of all interiors contributing to one of the two factors. Conditional independence and the cell Gibbs specification give it exactly zero conditional mean, while the other factor and any observable supported outside these interiors are measurable. In particular (1) is already centered and has zero pairing with any spin word avoiding its footprint; its norm in a lattice reflection plane at a positive distance from that footprint is exactly zero for sufficiently fine meshes. This argument even allows reflections that do not preserve the chosen grid, whenever the original lattice reflection is defined and the two full footprints are disjoint.

Write $M_J=\mathbb E\prod_{i\in J}X(f_i)$. At fixed $\ell$, put $\bar f_{i,\pm}(x)=\int h_{\ell,\pm,x}(y)f_i(y)\,dy$. Joint moment convergence and Gaussian contraction in the independent white variable give
$$
 \lim_j\mathbb E\big[U^{\ell,j}_{\mu\nu}(x)\prod_{i\in I}X_j(f_i)\big]
   =-\tfrac12 c\delta_{\mu\nu}\sum_{i\ne k}
         \bar f_{i,+}(x)\bar f_{k,-}(x) M_{I\setminus\{i,k\}} .
$$
There is no internal contraction of the two white legs. The spectators are moments of the **full** field and can be interacting. The limit is uniform on compact sets of $x$ for fixed smooth external tests: translated smooth profiles range over compact families and the uniform smooth-test moment bounds for $X_j,Y_j,Z_j$ give equicontinuity. Letting $\ell\downarrow0$ gives the mixed distribution
$$
 U_{\mu\nu,I}(x;\mathbf y)=-c\,\delta_{\mu\nu}\!
      \sum_{i<k}\delta(x-y_i)\delta(x-y_k)M_{I\setminus\{i,k\}}(\mathbf y_{\widehat{i,k}}).
                                                                        \tag{2}
$$
For $c=0$ use $U=0$. The divergence in $x$ of each term is the Ward derivative at both ends of the corresponding white pair. In distribution notation
$$
 \partial_{x^\nu}[\delta(x-y_i)\delta(x-y_k)]
 =\delta(x-y_i)\partial_{y_i^\nu}\delta(y_i-y_k)
   +\delta(x-y_k)\partial_{y_k^\nu}\delta(y_i-y_k).
$$
This follows by evaluating both sides on a smooth joint test and integrating a total derivative on the common diagonal. In particular this component gives a native face flux for all fixed magnetic orders, including magnetic profiles crossing the face. For a compact oriented piecewise smooth surface $S$, the limiting $\nu$ flux with a tangential weight $v$ is
$$
       -c\sum_{i<k}M_{I\setminus\{i,k\}}
                  \int_S v(x)n_\nu(x)f_i(x)f_k(x)\,dS(x).                     \tag{3}
$$
Here one tests unchanged smooth volume fields. The approximation is uniform in $x$ on compacta, including when magnetic supports overlap, so (3) applies also by surface quadrature; opposite common faces cancel. In particular the finite-mesh reflected-vacuum nullity of (1) does not bound this signed contact on faces. Formula (3) determines the complete white contribution even on an interacting tangent. It uses no sharp-time magnetic field and no regularity bound on $C_0$ beyond the splitting theorem.

## Lifting a regular-field construction

The following transfer specifies which remaining part would suffice. Suppose for the law of $Y$ there are local tensor templates $P_N(x;Y)$ made of finite polynomials of compact smooth smeared $Y$ fields, with supports shrinking to $x$, whose one-insertion mixed distributions with the $Y$-fields converge at all finite orders to $R_{\mu\nu,J}$ and obey the unit Ward identity for the regular moments $s_J$. Coefficients and polynomial degrees may depend on $N$, and centering constants may be taken from that law. Ordinary fixed finite smooth position quadratures are allowed instead of a continuous center integral. Then on the original magnetic sequence the ordinary local spin insertion
$$
                    P_N(x;Y_j)+U^{\ell_N,j}(x)                              \tag{4}
$$
realizes the one-stress Ward identity for $X$ after a common slow choice of $N=N(j)\to\infty$, $\ell_N\downarrow0$. In particular there is no new interacting white–regular contact to estimate. More generally, for any distributional limiting defect of the regular construction the same transfer gives *precisely* its contractions with pure white spectator pairs as the defect for the full field.

In detail let $\pi$ run over partial matchings of the labelled external slots, $J$ be its unmatched set, and $D_\pi=\prod_{(k,l)\in\pi}c\delta(y_k-y_l)$. At a fixed stage the limiting moments of the first term of (4) are those of $P_N(Y)$ together with $Y+W_c$. Independence gives the finite expansion $\sum_\pi D_\pi \mathbb E[P_N(Y)\prod_{i\in J}Y(y_i)]$ in mixed distributions. Integrating out a spectator pair along its diagonal is a continuous map on the compact smooth test space. Hence the first term's limit is $\sum_\pi D_\pi R_{\mu\nu,J}$. Its divergence supplies the Ward derivative on every unmatched external slot of $M_I=\sum_\pi D_\pi s_J$. The remaining differentiated slots are exactly the ends of each white pair. Mark this pair in the sum, sum all other pairs into $M_{I\setminus\{i,k\}}$, and use (2). This proves the identity and the defect statement, including multiple distinct white collisions at the same time. The product distributions involve disjoint spectator coordinates, with the usual simultaneous pushforward over the two slots meeting $x$ in (2).

For clarity about the diagonal, compact smooth translated templates at each stage have uniformly bounded finite moment norms over $x$ in each compact. Fixed-stage convergence of mixed product tests is uniform over compact families. One can enforce convergence on general compact smooth joint tests with a distribution order independent of the stage. On a larger periodic box expand the external coordinates of the test in Fourier series with a fixed smooth cutoff on every coordinate. Each cutoff exponential as an external smear has all original magnetic $L^p$ norms bounded independently of frequency, by the Ising pairing bound with its nonnegative envelope. The same holds for $Y_j$ by conditional Jensen. Hölder with the fixed-stage local polynomial or with (1) therefore bounds every Fourier coefficient readout uniformly by a stage-dependent constant, over the compact center set. Truncate the series: for every fixed magnetic order $n$, the summable tails are uniform on the unit ball of $C^k$ for, say, $k>3n+2$, by integration by parts. Choose the finite-mode cutoff after the stage is fixed, and then the mesh threshold by joint moment convergence uniformly in the center. This gives a fixed-stage error at most the joint $C^k$ norm divided by $N$ on the first $N$ boxes and orders, against a center integral of bounded total variation. Finite quadratures cost only their stage total variation. For (3) the same construction gives convergence uniform in the center of product tests and thus any fixed compact surface. In (4) choose the thresholds also to separate the innovation footprints and absorb the sizes of all fixed polynomial coefficients and any quadrature. No additional subsequence of the magnetic law is required.

The condition on $P_N$ is a construction on the **specific residual law**. The splitting theorem does not say that $Y$ is another normalized critical Ising tangent or that it has a $|x|^{-3/2}$ covariance envelope. Estimates proved using those additional facts must be established for $Y$ before applying (4). In the pure-white case $s_n=0$ for $n>0$ and one simply takes $P_N=0$, giving the full one-insertion identity. With a nonzero regular sector, (1)–(3) give a completed native contribution while determination of $R$ remains the stress problem in that sector.
