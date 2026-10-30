# A finite-step source-stable Gaussian aggregation lemma

Date: 2026-10-30. Unit: phase-2-session-5. Status: a limited constructive continuation, not critical RG closure.

## Statement

Let a retained discrete record C have any law ν, and let, conditionally on C, independent Gaussian vectors Z_i have laws N(0,G_i(C)), with positive semidefinite covariance matrices. Let a physical source statistic be

T(C,Z)=M(C)+sum_i A_i(C) Z_i,

where all sums are finite and M and A_i are measurable. Partition the indices into groups B. Set W_B=sum_{i in B} A_i Z_i and K_B(C)=sum_{i in B} A_i G_i A_i^T. Then, conditional on C, the W_B are independent centered Gaussians with covariance K_B(C). In particular, the pushforward of the complete source family exp(theta·T)/Z(theta) is exactly the family exp(theta·[M+sum_B W_B])/Z(theta). The source normalizer is

Z(theta)=E_ν exp(theta·M(C)+(1/2)sum_B theta^T K_B(C) theta).

Under source theta, the retained-record law has precisely this quadratic factor and W_B has conditional mean K_B theta and covariance K_B. All cross-coordinate covariances within each group are retained.

Proof: Conditional characteristic functions multiply, giving the covariance sum. Gaussian completion of squares gives the conditional source normalizer and shifted means. Disintegration then gives equality of the normalized source laws, not merely an approximation. Repeated grouping is associative because covariance sums are associative. No assumption on the strength, locality, or ferromagnetic nature of ν is used.

## Information loss from discarding Gaussian details

At fixed C, write W=(W_B)_B and Z=(Z_i)_i. The conditional law of Z given (C,W) under the zero-source family is also its conditional law under every theta-source above, since the likelihood exp(theta·T) depends on Z only through (C,W). Thus a source-independent posterior kernel reconstructs the complete Gaussian-mark source experiment **exactly**. If additional source observables distinguish details inside a group, this sufficiency statement no longer applies. In that case the discarded conditional score is the orthogonal Gaussian regression residual; its Fisher information is the conditional variance of the discarded linear statistic, and cannot be declared zero.

## Relation to the Ising route

This lemma applies to the already constructed block Gaussian energy marks, once the retained record C is kept unchanged. It permits repeated **aggregation of existing Gaussian marks** without generating cubic Gaussian source terms. It does not integrate out or compress C, construct the next critical boundary prior, bound the spatial norm of that prior, or replace the original Ising conditional kernel at a new scale. Thus it is a source-stable substep, not a closed critical RG orbit.

A useful next target is to pair the exact aggregation with a source-independent conditional kernel for a genuinely coarser boundary record C', and bound the conditional source normalizer error uniformly over C' while tracking the full generated interaction. In the absence of that estimate, no claim of scale-uniform action control or conformal scaling limit follows.
