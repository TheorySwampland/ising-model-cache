# Finite seam deletion between original buffered states

Use the transverse finite-section transfer conventions of [the slab generator](slab-generator.md). Delete a set of $N$ nearest-neighbor transverse bonds completely, at every time row. Write $P$ for the **original** Perron-normalized positive definite transfer and $Q$ for the Perron-normalized transfer with those bonds removed. The logarithmic charge difference is $\log Q-\log P$. Both buffers in the estimate below are powers of $P$. The cut can be strong on each bond. Its total size enters the estimate.

## Finite propagation and inverse moments

For integer $j\ge0$ the relative operator $Q^j P^{-j}$ is a scalar times a matrix on the $Cj+C$-step transverse neighborhood of the deleted bonds. Also, for each fixed positive integer $s$ and every integer $m\ge s$,
$$
 \|Q^{-s}P^m\|\le e^{C_s N}.
 \tag{1}
$$
The constants depend only on $s$, the coordination number and the coupling. To see this, write the unnormalized row transfers $M$ before deletion and $M'$ after deletion as $M'=W M W$, where $W$ is the product of the $N$ diagonal two-site factors $e^{-\beta_c Z_i Z_j/2}$. Then $M'M^{-1}=W(MWM^{-1})$. Each original factor and each conjugated two-site factor has fixed finite footprint and bounded operator norm and inverse norm. Indeed conjugation by an entire row transfer is conjugation by two layers of commuting diagonal nearest-neighbor gates and one layer of invertible one-site gates. Each diagonal layer expands a footprint by at most one step. For any fixed number of conjugations each original two-site factor therefore has a norm bound independent of the section and the other removed bonds. The same assertions hold with the roles of the two transfer matrices interchanged, and for inverse conjugations. Iterating the relative product gives, for example,
$$
 (M')^j M^{-j}=\prod_{b=0}^{j-1} M^b(M'M^{-1})M^{-b}
$$
in order of increasing $b$. For fixed $s$, the analogous product for $(M')^{-s} M^s$ is obtained by starting with $(M')^{-1}M$ and conjugating it by powers of $M^{-1}$. This bounds its norm by $e^{C_s N}$. The scalar ratios of Perron values obey the perimeter comparison from the slab note (the same two-site product argument works for any set of deleted bonds). Thus the bound holds for the normalized matrices. Finally multiply on the right by the contraction $P^{m-s}$ to get (1).

## A polynomial of local relative operators

Let $n\ge1$ and write
$$
 p_n(x)=-\sum_{k=1}^{n}\frac{(1-x)^k}{k}
       =\sum_{j=0}^{n} b_j x^j,\qquad
 H_n=\sum_{j=1}^{n}\frac1j .
$$
Define $B_n=\sum_{j=0}^{n} b_j Q^j P^{-j}$ and take its Hermitian part $A_n=(B_n+B_n^*)/2$. Both are supported on the indicated $O(n)$-step enlargement, up to identity terms. For $P=Q$ they vanish since $p_n(1)=0$. Products of gates on disconnected pieces can appear: this statement concerns support on the union, not additivity over disconnected seams.

For $m\ge\max(8n,s,2)$ the estimate is
$$
 \boxed{\quad
 \|P^m(\log Q-\log P-A_n)P^m\|
 \le C_s e^{C_s N}n^{-s}+\big((n+1)/m\big)^{n+1} .\quad}
 \tag{2}
$$
To prove it one must retain the cancellations in the relative polynomial. Expanding termwise with the absolute values of $b_j$ would cost an exponential in $n$. Set $U=P^{-1}-I$. Define scalar polynomials $c_r(x)$ as the coefficients of $u^r$ in $p_n(x(1+u))$. The exact identity
$$
 B_n=\sum_{r=0}^{n}c_r(Q)\,U^r
$$
uses the indicated order of the noncommuting factors. On $x\in(0,1]$ and the complex disk $|u|\le1/2$,
$$
 |1-x(1+u)|\le 1-x/2,\qquad
 x^s|p_n(x(1+u))-\log x-\log(1+u)|
 \le\sum_{k>n}k^{-1}\sup_{0<x\le1} x^s(1-x/2)^k\le C_s n^{-s}.
$$
Use the analytic logarithm based at $u=0$; the absolutely convergent scalar series gives the displayed decomposition there. Write $d_0(x)=\log x$, $d_r(x)=(-1)^{r-1}/r$ for $r\ge1$. Cauchy's bound on this disk gives $|x^s(c_r(x)-d_r(x))|\le 2^r C_s n^{-s}$ for every $r\le n$. By the adjoint of (1), $\|P^m Q^{-s}\|\le e^{C_s N}$. For $1\le r<m$ one also has
$$
 \|U^rP^m\|=\sup_{\lambda\in\operatorname{spec}(P)}
      (1-\lambda)^r\lambda^{m-r}\le(r/m)^r .
$$
Thus summing the buffered polynomial errors costs $C_s e^{C_s N} n^{-s}$, since $\sum_{r=1}^n(2r/m)^r$ is uniformly bounded for $m\ge8n$. To restore the full logarithm on the right, the scalar remainder after degree $n$ of $\log(1+u)$ is bounded by $u^{n+1}/(n+1)$ for **all** $u\ge0$, by integrating the exact finite geometric identity for $(1+u)^{-1}$. Hence its operator norm after right multiplication by $P^m$ is at most $((n+1)/m)^{n+1}$. Since $\log(I+U)=-\log P$, this proves (2) for $B_n$. Symmetrization preserves the estimate since the target and both buffers are self-adjoint.

## Physical width and the remaining macroscopic seam

For $a=1/R$, $am\ge h>0$, take $n=\lfloor R^\gamma\rfloor$ with $0<\gamma<1$. The representative $A_n/a$ lives on an $O(R^{\gamma-1})$ physical neighborhood of the actual seam. After dividing (2) by $a$, the error is at most
$$
 C_s e^{C_s N} R^{1-\gamma s}+R\big((n+1)/m\big)^{n+1}.
$$
Choose a fixed integer $s$ with $\gamma s>1$. This goes to zero for any fixed microscopic seam and even for $N\le c\log R$ with $c>0$ sufficiently small depending on $s,\gamma$. The assertion is uniform in finite transverse section; it gives a sandwiched approximation, with no unsandwiched norm claim for the representative. Normalization has removed the change of vacuum energy. Equivalently the unnormalized difference has the computable Perron scalar added, with identity as its representative.

For a single macroscopic patch interface of positive physical length, $N$ is of order $R$. The inverse-moment bound in (1) then costs $e^{C_s R}$. Splitting into short cuts makes intermediate transfers appear in later relative polynomials, whereas (2) uses the original transfer for the particular pair being compared. Summing the small-cut bounds cannot yet estimate the total cut in the original two-sided buffer. The positive result controls a finite coupling change, including the strongly perturbed endpoint, on a growing microscopic set. For a full separating cut the [original-vacuum spectral bound](full-cut-spectrum.md) proves $\langle\Omega_P,-\log Q\,\Omega_P\rangle\ge cN-O(1)$. In contrast $\langle\Omega_P,A_n\Omega_P\rangle=\langle\Omega_P,p_n(Q)\Omega_P\rangle\ge-H_n$ since $P\Omega_P=\Omega_P$ and $p_n(x)\ge-H_n$ on $[0,1]$. Thus this particular polynomial with subexponential $n$ in $N$ provably misses the extensive original vacuum contribution. In fact the same source proves $\|Q^k\Psi\|\le C e^{-cN}$ for some fixed $k$ and all uniformly $L^p$, $p>2$, magnetically prepared endpoint vectors $\Psi$. Hölder for the spectral measure gives an exponential bound for $Q\Psi$ as well. For a left endpoint of this type and a right endpoint $P^m\psi$, $\|\psi\|\le C$, each term with $j\ge1$ in $B_n$ then has matrix element bounded by $|b_j| C'e^{-c'N}$ when $j\le n\le m$. The elementary bound $\sum_j|b_j|\le 2^{n+1}$ shows that for $n=o(N)$ only the scalar $p_n(0)=-H_n$ survives up to an exponentially small error. For the Hermitian part apply the same argument in reverse when both endpoints have the stated preparation and buffer. Subtracting this scalar therefore leaves no order-one response on those tests. The connected response of the *true* finite cut after original-state centering remains to be estimated.

## A one-site conditional expectation of the logarithm

The proof only needs positivity, finite propagation of the relative integer products, and (1). It applies uniformly to $Q=uPu^*$ for any unitary $u$ on a single transverse site $x$. In this case $Q^j P^{-j}=uP^j u^*P^{-j}$ is supported within $2j$ steps of $x$, and $\|Q^{-s}P^m\|\le C_s$ follows by conjugating a one-site unitary through $s$ inverse transfer layers; each conjugation has bounded cost on the resulting fixed finite support. There is no change of Perron value. Haar averaging at $x$ is the normalized one-site partial trace with identity reinserted; denote it by $E_x$. Integrate the corresponding Hermitian representatives over $u$ and reverse the sign to get, for each $x$, an operator on this shrinking neighborhood approximating $(I-E_x)\log P$ in the original sandwich. For a patch containing $O(R^2)$ sites, **even the sum over all sites of the individual Ward-normalized error norms tends to zero** by taking any fixed $s$ with $\gamma s>3$. This does not assume commutation of the cut and original transfers.

For a finite row section the relation to a proposed density is explicit. Expand the logarithm in tensor products of Pauli matrices and identities at the transverse sites. The sum of $(I-E_x)\log P$ over all sites multiplies each Pauli string by its support size. Recovering $\log P$ modulo a scalar from these local approximants would require removing that factor. Algebraically the map inverse to $\sum_x(I-E_x)$ on nonconstant strings can be written in terms of the product channels $\mathcal N_t=\prod_x(E_x+t(I-E_x))$, since on a string of size $b\ge1$ one has $\int_0^1 t^{b-1}dt=1/b$. These channels act *between* the two buffers. The estimate in (2) is for $P^m X P^m$, not for $P^m\mathcal N_t(X)P^m$; the independent one-site twirls need not preserve the original buffered states. Consequently the summable one-site approximation establishes local control of these differences of the true logarithm, while the inverse and a local density for the common plane generator are still open.

### The inverse samples high original energy

This buffer problem is already visible in the original finite-section vacuum. Let $H=-\log P$, $\Omega=\Omega_P$ and $\rho_t=\mathcal N_t(|\Omega\rangle\langle\Omega|)$. On row-diagonal measurements this positive unit-trace density matrix is the original row followed by independent per-site spin randomization: retain a spin with probability $t$, otherwise redraw a uniform sign. Fix $t_0>0$ with $t_0^2\le b/4$, $b=\tanh\beta_c$. Choose $K$ mutually far separated transverse nearest-neighbor pairs as in [the fixed-bridge test](full-cut-spectrum.md), for example $K$ comparable to the area in a large square section. For the noisy row, the conditional product expectation at a new pair, given previous noisy values, has absolute value at most $t^2$ for every $0\le t\le t_0$: conditional on the latent original row the two fresh noise variables are independent. In an *original* bridge of fixed length $2k$ with arbitrary fixed endpoints, each widely spaced original pair still has conditional product expectation at least $3b/4$ after previous pairs are revealed. This follows from the same cubical plus/minus comparison in the fixed-bridge test: earlier pairs and endpoints lie outside the shielding cube, the stationary unconditioned bond expectation is at least $b$, and the difference from any boundary mixture is at most $4m_+(r)\le b/4$.

Let $E$ be the diagonal projection onto rows with empirical mean of these products at most $b/2$. Azuma's inequality gives $\operatorname{Tr}\rho_t(I-E)\le e^{-cK}$ and, entrywise, $0\le(P^k E P^k)_{ij}\le e^{-cK}(P^{2k})_{ij}$. The latter bound gives $\|P^k E\|^2\le e^{-cK}$ by testing absolute vectors. Splitting $P^k\rho_t^{1/2}$ at $E$ and using the Hilbert–Schmidt triangle inequality yields $\operatorname{Tr}(\rho_t P^{2k})\le4e^{-cK}$. Thus for some $\gamma,c'>0$ the spectral projection $X=1_{[\gamma K,\infty)}(H)$ satisfies simultaneously
$$
 \|P^m X P^m\|\le e^{-2m\gamma K},\qquad
 \langle\Omega,\mathcal N_t(X)\Omega\rangle
        =\operatorname{Tr}(\rho_t X)\ge1-4e^{-c'K}\quad(0\le t\le t_0).
$$
Self-adjointness of the depolarizing channel for the trace pairing gives the equality. In particular an interval of the noise parameters used to remove the Pauli support size can expose high-energy errors invisible to the original sandwich. This test is for unrestricted errors; estimating the correlated, signed errors of the particular local representatives is a separate possibility.
