# Direction 6: scaling rigidity and fixed pure-power normalization

This research unit studies the exact critical three-dimensional Ising model
in [input/problem.md](input/problem.md). Read [ENTRY.md](ENTRY.md) in full
on every continuation, then [output/status.md](output/status.md).

**Current conclusion:** the full problem remains open. The fifth batch
gives finite free/plus certificates for the intrinsic pressure normalizer,
a quantitative FK entropy-to-Gaussian estimate without a pressure-exponent
assumption, and entropy/collapse equivalence on actual subquadratic
pressure records. A hard-ghost comparison also pays the full bounded
nonnegative physical source in quartic hardening. V3, the intrinsic
normalization drift, a fixed nonzero amplitude, and existence and
uniqueness of the required limiting field remain unproved.

## Work from the fifth batch

Starting snapshot: 15b515e7baef229dc48c925aa722bb5cb84227ca.
The unit entry was reread in full. Related units were consulted read-only.

| Note | Result and scope |
| --- | --- |
| [Finite-volume normalization](work/finite-volume-normalization.md) | Existing magnetic surface bounds lead to finite free/plus certificates for the actual inverse normalizer and its slope. A nested finite-volume schedule pays the thermodynamic correction absolutely summably. The intrinsic finite-pressure drift remains uncontrolled. |
| [Quantitative FK entropy and Gaussian approximation](work/fk-entropy-quantitative-gaussian.md) | At every bounded variance normalization, one compact positive source satisfies \(\mathbb ED_a\le C[\mathcal H_a^{1/3}+a^2]^{1/59}\). Vanishing one-source entropy forces Gaussian approximation for the whole field, without pressure regular variation. Gaussianity alone is not a converse. |
| [Entropy on pressure records](work/entropy-record-normalization.md) | Combining the spatial estimate with session 4's finite Binder theorem gives \(v_a\le C[\mathcal H_a^{1/3}+a^2]^{(2-p)/[59(4-p)]}\) on fixed-\(p\) pressure records. Small entropy is equivalent to whole pressure-field collapse there. Boundary and noisy-endpoint inequalities quantify the alternative. |
| [Physical-source FK pressure comparison](work/physical-source-fk-pressure.md) | A fixed hard ghost extends the radial FK sandwich to bounded nonnegative physical sources, including their full log MGFs. The homogeneous reciprocal-pressure error is \(O(g^{-1})\) uniformly on bounded positive field intervals, also at the respective critical couplings. Fixed-\(g\) universality and the compensated response remain open. |

The new spatial estimate uses session 7's actual relative covariance decay.
The pressure-record theorem and record-counting lemmas are credited to
session 4. Their boundary premises are still hypotheses. No reflection
positivity of the first-order pair truncation is used; session 7 has
shown that this truncation fails bond reflection positivity.

## Work from the fourth batch

Starting snapshot: 82d9df67e7ada7d8c56190158f78e12aea6f51d0.
The unit entry was reread in full. Related units were consulted read-only.
Published in 756b8757d63a79329b7747cb19a0de676afe130b.

| Note | Result and scope |
| --- | --- |
| [Finite even-interaction comparison](work/weak-even-fk-comparison.md) | A positive bond representation gives FK, source and inverse-pressure sandwiches for every sufficiently small exponentially local even action. The full hardening remainder matches the entire first-order pair critical surface to \(O(g^{-2})\); no first critical-shift coefficient is computed. |
| [Magnetic thermal modulus](work/magnetic-thermal-modulus.md) | A uniform infinite-volume pair modulus and a variance-loss coloring coupling compare the actual homogeneous critical soft/hard fields. The exact error uses \(Q(C/g)/Q(a^3)\), \(Q(t)=t/P^{-1}(t)\). Under actual pressure regular variation of index \(p>1\), \(g(a)a^3\to\infty\) suffices for laws and all fixed moments. |
| [FK entropy spatial rigidity](work/fk-entropy-spatial-rigidity.md) | Concentration for one compact positive source forces persistent cluster convolutions to be spatially constant. With pressure regular variation \(1<p<2\), vanishing FK entropy is equivalent to variance collapse; a noncollapsed source must retain a positive geometry response. |
| [Coherent boundary information](work/coherent-boundary-information.md) | Noisy-source endpoint entropy measures the squared ordinary-plus boundary load. An actual uniformly bounded-entropy mean code still leaves its rare plus-code atom's surprisal unpaid. The note gives exact inequalities and a scoped obstruction example. |

During publication, session 7 independently added a stronger hardening
route: \(a^2g(a)\to\infty\) at common variance normalization, with its
stated fixed-power transfer and explicit faster-band consequences.
The magnetic note records this overlap and the additional boundary
inputs. Our pressure-dependent window is a separate route; its uniform
cross-critical thermal modulus does not require those capture estimates.

## Work from the third batch

Starting snapshot: `019237b81ace44cb09e2da689831736680094289`.
The unit entry was reread in full. Related units were consulted read-only.

| Note | Result and scope |
| --- | --- |
| [Pair perturbations and scalar hardening](work/pair-interaction-pressure.md) | A range-independent inverse-pressure bound for summable ferromagnetic pair kernels pays the complete first-order hardening pair action. Keeping the full remainder gives a quantitative homogeneous critical soft/hard pressure and response window; spatial field universality is still open. |
| [Local even interaction response](work/local-even-response.md) | An exact finite-path FK reconstruction bounds every fixed local even response by magnetization squared. At pressure normalization it controls extensive even-score tangents on signed/complex source balls and all fixed moment orders, including the complete zero-source hardening remainder. Nonlinear multispin interpolation remains unpaid. |
| [FK entropy and cluster covariance](work/fk-source-entropy-tangents.md) | A uniform quartic entropy expansion and fixed-source entropy/concentration equivalence identify FK conditional-covariance fluctuations. Quantitative signed Gaussian approximation and a complementary fourth-cumulant certificate retain the cluster fourth mass as a separate observable. |
| [Sparse source normalization](work/sparse-source-normalization.md) | Sparse omissions have small relative Gaussian-variance cost without a noncollapse premise. Entropy and code-information budgets extend the comparison to adaptive sparse masks. These are source-representation estimates, with their stated mask and coding premises. |

## Work from the second batch

Starting snapshot: `56d8b6748f6528c962bb6f63b45124b61c485f04`.
Related results from sessions 4, 5, and 7 were consulted read-only.
Published in `b5775d1ec486153a2fba37a7ec23cbb7b6e922b5`.

| Note | Result and scope |
| --- | --- |
| [Spatial pressure-response escape](work/susceptibility-escape.md) | An exact positive covariance-response probability shows that a fixed pressure fraction requires original-lattice diameter of order at least ell_P(h)=sqrt(P(h))/h. The response-field CDF transfers under exact decimation. A single-field susceptibility version requires an explicit additional lower bound. |
| [Thermal pressure window](work/thermal-pressure-window.md) | A finite-volume inverse-pressure inequality gives pressure, response, and inverse-normalizer stability when the nearest-neighbor temperature change times ell_P squared is small. A joint decimation/thermal window is constructed when the temperature change times L cubed tends to zero. It does not control an arbitrary generated effective action. |
| [Ordinary FK magnetic elasticity](work/fk-magnetic-elasticity.md) | The actual susceptibility splits into conditional-color and changing-geometry contributions. New entropy/Fisher and finite-energy bounds retain the geometry term. Nonnegative pressure-normalized spatial sources have a uniform quartic FK entropy cost. These bounds do not select the critical amplitude. |
| [Boundary cost and normalization exponents](work/pressure-boundary-scaling.md) | Finite-field pressure comparisons and a finite-prefix estimate translate bounds on ordinary plus-boundary means into bounds on the pressure/variance normalizer ratio. The required boundary averages are still hypotheses; a liminf average only controls selected long scale blocks. |

## Work from the first batch

| Note | Result and scope |
| --- | --- |
| [Gaussian variance and full-law phase control](work/gaussian-variance-phase.md) | Actual relative log-mesh bound with asymptotic constant 3, same-spin moment and Hilbert-space coupling estimates, and reduction of full-real-mesh convergence to integer inverse meshes. Convergence on those meshes is still required. |
| [Pressure phase control](work/pressure-phase-control.md) | Actual effective-exponent derivative bounds, quantitative ratio-to-derivative conversion, a finite phase-net inequality, and a necessary-and-sufficient scalar amplitude criterion using one convergent dyadic series and one all-scale ratio at 3. |
| [Pressure amplitude and susceptibility](work/pressure-amplitude.md) | An exact susceptibility primitive criterion, plus a locked-cluster pressure demonstrating that scalar GHS/Lee–Yang properties and convergent exponents need not fix amplitude. The example is not the target model and fails its spatial source comparison. |
| [Decimation drift transfer](work/decimation-drift-transfer.md) | Uses the existing exact scalar-decimation pressure comparison to prove an absolutely integrable error in the effective normalization dimension, with explicit rate. It pays the change of representation, not the retained-law drift toward a fixed point. |
| [Decimation susceptibility transfer](work/decimation-susceptibility.md) | Lee–Yang derivative bounds and symmetric differences transfer the susceptibility primitive criterion to the exact coarse marginal with a logarithmically integrable error. |

The strongest next targets and the precise remaining assumptions are in
[the status record](output/status.md). Other research units and the frozen
navigation remain read-only for this task. New calculations are exploratory
written derivations with their sources stated; no independent verification
or literature-novelty claim is made.
