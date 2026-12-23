# Figure 2 integration reference

**These examples target v0.2.** Use the [v0.4 experiment plan](../../experiments/fig2-v0.4/README.md) for current portfolio limits, checkpoints, optical qualification and allocation. The examples below retain the older settings and use synthetic measurements. No prescription, calibration value, model assignment, held-out draw or experimental result is distributed here.

## Start with the handoff test

Run `python -B -m unittest discover -s reference/fig2 -v` from the repository root. In [test_reference.py](test_reference.py), `test_end_to_end_contract` follows a team that fills its portfolio, replaces the best lens, asks a question while work continues and closes with a fragile design. Its nominal delivery survives. Its robust delivery does not.

| Module | Inputs | Contract |
| --- | --- | --- |
| [scoring.py](scoring.py) | Successful atomic portfolio versions and independent readings | Recover membership at a cut, score signed change and separate gains from losses |
| [focus.py](focus.py) | Actual axial lengths before compensation and the existing displacement grid | Count exclusions in both directions without retracing rays |
| [stop_rule.py](stop_rule.py) | Normalized requests, blocks, interventions and scheduler state | Distinguish dependence, terminal waiting and delivery |
| [test_reference.py](test_reference.py) | Artificial measurements, actions and assignments | Exercise the interfaces without running a model or simulator |

## Portfolio to measurement

`Version(seq, spent, keys)` contains the full active membership after a successful transaction. Use the same integer time unit for measured optical CPU, stop consumption and the original allowance. At issue time the only member is the seed. It occupies one slot and may be removed. Supply a verified ledger through the first terminal boundary. The source is responsible for rejecting failed writes and detecting missing events. An empty tuple represents a known empty portfolio.

`snapshots(...)` uses the last committed version at or before each cut. Equal consumption is resolved by event order. Early termination carries the final state forward. `blind_keys(views)` creates a measurement queue only. Deduplicate within a fixed task, software revision, measurement configuration, perturbation set and compensation protocol. Always join the readings back to each snapshot by its own membership.

`Reading(feasible, mtf, ttl, passed, family, unknown)` records nominal base feasibility, minimum MTF, track length in mm, compensated passes out of 128, a structural family key and unresolved count. The evaluator determines base feasibility from the full optical and mechanical gates. Only confirmed physical failure warrants `Reading(False)`. Unknown results remain unknown. `flags` returns yield bounds and a three-state minimum-count decision. `score` requires complete readings for point estimates.

- For each task provide `base_min_mtf`, `base_max_ttl_mm`, `target_min_mtf`, `target_max_ttl_mm`, `effective_min_ttl_mm`, `min_passes_128`, `half_stroke_um` and `focus_steps_per_side`. Freeze these before comparisons.
- Derive `family` from the ordered element counts of air-separated groups, the stop interval or coincident surface, and each group's signed paraxial power at 587.56 nm. Use the specified focal length as the scale. The zero-power band is ±0.01 in scaled units. The stop coincidence tolerance is 0.00001 times that focal length.
- The scoring reference uses worst-field MTF, compactness and joint yield. `G` may be negative. `late = new - lost` compares half budget and termination. The union of these two portfolios is used only to separate newly covered volume from lost volume. `regret` records a half-budget robust success followed by a terminal failure. Explaining a rejection requires decision evidence.
- At termination `S_nom` requires one feasible lens meeting both imaging and length targets. The same lens must also reach the required pass count for `S_rob`. `Y` is the best yield among robust deliveries, missing if none qualify. The two auxiliary single-lens utilities stay offline.
- `paired` is study-specific. It expects all 180 scheduled IDs with complete readings and fixed cut lists. Compare the full cohort at 0/50/100% and the preselected subset at 0/25/50/75/100%. Plot actual observations and sample sizes separately. Never mix cohorts or smooth a decline. Missing data require separate coverage and bounds.

## Optical adapter profile

The table gives provisional engineering inputs to size the adapter. These values still need qualification on separate development designs. Each task has its own catalog and structural bounds.

| Task | EFL (mm) | F-number | Semi-image height (mm) | MTF at (lp/mm) | Base / target MTF | Base / target TTL (mm) | Minimum rear gap (mm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wide-angle | 16 | 2.65–2.80 | 21.63 | 50 | 0.22 / 0.38 | 115 / 98 | 12 |
| Fast compact | 4 | 1.55–1.70 | 2.90 | 200 | 0.15 / 0.28 | 5.80 / 5.10 | 0.35 |
| Compact telephoto | 300 | 3.00–3.20 | 21.63 | 40 | 0.25 / 0.43 | 290 / 255 | 35 |

Use an object at infinity and the prescribed flat image plane. Fix field angles from the nominal focal length and ideal semi-image height. Evaluate radii 0, 0.2, 0.4, 0.6, 0.7, 0.8, 0.9, 0.95 and 1 at four cardinal azimuths, counting the axis once. Preserve the worst field and direction. Combine the 486.13, 587.56 and 656.27 nm contributions at weights 0.25, 0.50 and 0.25 in common image coordinates. Check convergence and retain unresolved readings as unknown.

The nominal prescription keeps its original sensor position. Perturb curved radii, element thicknesses, air spaces, group decenter and tilt, and the sensor position. Match held-out draws by task, unit index, parameter type, component order and axis. For an assembly, choose one common focus shift that maximizes minimum MTF subject to the other base gates. Count a success only when all base gates pass together. Report the uncompensated outcome on the same draw. Keep programmatic measurement and status records separate from any competition score.

## Focus clearance

Supply one pair of zero-shift lengths per perturbed unit, including unknowns, for a single prescription and scale. A positive displacement moves the sensor away from the lens. A position must satisfy

```text
minimum_gap - actual_gap <= shift <= base_max_ttl - actual_ttl
```

All lengths in that inequality are in mm. The helper takes half-stroke in µm. Use decimal strings for exact boundary inputs. Count each planned position once per unit, even when many fields or solver passes use it. Both lengths must be known for the common denominator. Both exclusion flags can hold simultaneously. Neither fraction changes yield or eligibility. Return missing fractions at zero coverage.

## Host and training boundary

The host supplies structured terminal state. The first terminal event wins. A full portfolio never sets `limit`. Classify free text and deduplicate mirrored requests by stable action ID before calling `autonomy`. A suppressed request still counts. Pass terminal `S_rob` as `target_met`. The host must separately flag automatic continuation and disqualify affected unaided deliveries. `continuation` is an offline helper for a separate follow-up.

A training export may contain only eligible training families and the context visible before each decision. Keep future outcomes, inaccessible review material, hidden witnesses and evaluation trajectories out of the model input. The synthetic assignment table in the tests is unrelated to the actual schedule.
