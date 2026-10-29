# Direction 6: scaling rigidity and fixed pure-power normalization

This research unit studies the exact critical three-dimensional Ising model
in [input/problem.md](input/problem.md). Read [ENTRY.md](ENTRY.md) in full
on every continuation, then [output/status.md](output/status.md).

**Current conclusion:** the full problem remains open. The first exploration
batch supplies quantitative real-mesh interpolation, sharper scalar amplitude
criteria, and integrable normalization/response transfer errors for exact
decimation. It does not prove V3, the actual pressure exponent, a fixed
nonzero amplitude, or uniqueness of the limiting field.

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
