# Direction 6: scaling rigidity and fixed pure-power normalization

This research unit studies the exact critical three-dimensional Ising model
in [input/problem.md](input/problem.md). Read [ENTRY.md](ENTRY.md) in full
on every continuation, then [output/status.md](output/status.md).

**Current conclusion:** the full problem remains open. The continuation adds
spatial bounds on where the leading pressure response is carried, thermal
stability estimates, actual FK geometry and entropy identities, and a
conditional comparison of pressure and variance normalizations. These extend
the first batch's real-mesh interpolation and exact-decimation transfer.
V3, the actual pressure exponent, a fixed nonzero amplitude, and uniqueness
of the limiting field remain unproved.

## Work from the continuation

Starting snapshot: `56d8b6748f6528c962bb6f63b45124b61c485f04`.
Related results from sessions 4, 5, and 7 were consulted read-only.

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
