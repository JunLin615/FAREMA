# Figure 2 · Sustained optical design under a fixed budget

**Protocol v0.4 · calibration pending.** Can a team keep improving its lenses and retain a robust design without a person prompting it to continue? The study compares FAREMA with a fixed four-role team and a single designer. Each receives the same editable starting lens, optical CPU allowance and wall-clock limit within its matched block.

[中文实验计划](plan.md) · [定标第一优先级](calibration.md) · [算力与工期估算](compute.md)

## Study documents

The full methods are in Chinese. The shared brief and role instructions are also provided in English.

| Document | What it specifies |
| --- | --- |
| [Study plan](plan.md) | Primary comparison, hypotheses and interpretation of Figure 2 |
| [Optical tasks](optics.md) | Wide-angle, fast compact and telephoto designs, tolerances, field sampling and focus compensation |
| [Team conditions](organization.md) | Shared brief, decision rights, review isolation and stopping rules |
| [Measurements and analysis](analysis.md) | Signed hypervolume change, retained and lost coverage, robust delivery and human dependence |
| [Calibration and launch criteria](calibration.md) | Long-context concurrency, service stability, budget selection and independent evaluation |
| [Allocation](allocation.md) | Matched blocks, order balance and the pre-run fallback decision |
| [Compute and schedule](compute.md) | Capacity assumptions, separate model queues and the cost of evaluating sealed portfolios |

## What changes for integration

Use v0.4 for new work. [Issue #1](https://github.com/JunLin615/FAREMA/issues/1) describes the earlier v0.3 integration requirements. The [synthetic examples](../../reference/fig2/README.md) exercise v0.2 behavior. Where settings differ, use the following protocol.

- **Concurrency comes first.** On one eight-A100 node, qualify DeepSeek v4.1 Flash and Qwen-4 separately. Test one team, then two, then three if two are stable. Each team can have four model requests in flight. Check long histories, KV cache, handoff recovery and the slowest team's time. Model names refer to candidate deployments.
- **Keep the current portfolio.** Allow up to 10 complete prescriptions including the removable starting lens. Score all runs at 0%, 50% and 100% of the original optical CPU allowance. An early stop carries the final portfolio forward. Historical designs do not receive extra delivery slots.
- **Qualify the optical settings first.** Test 17 field directions, a single validated pupil grid and nine candidate sensor positions against denser references. Reuse image-space rays only after comparison with full retracing. Keep all 128 common held-out assemblies per task.
- **Separate search from acceptance.** Reserve four physical CPU cores per search. Once a run is sealed, independent evaluation can overlap subsequent searches. Keep scores and evaluation progress inaccessible to teams. Preserve raw events, portfolio changes, measured budgets and intercepted requests. Derive secondary labels offline.
- **Choose the full matrix before launch.** The default is 180 runs across three tasks, four model–host pairings, three arms and five repeats. The 108-run fallback requires a measured need for four-hour runs, a hard seven-day deadline and a feasible schedule. The decision precedes the first assignment.

These documents describe a planned comparison. Deployment capacity, optical qualification and comparative performance remain unmeasured. The research team retains the assignment ledger, search seeds, task-construction notes, witness lenses and held-out samples separately. Study agents receive only their authorized task materials.
