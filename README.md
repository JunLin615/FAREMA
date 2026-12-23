# FAREMA

**Flexible Agent Roles and Evidence-based Mission Audits** is a research architecture for teams of autonomous agents. Its first application is sustained optical design in [OS Optics](https://github.com/JunLin615/os-optics).

A design team can find a promising lens, spend the rest of its budget improving a proxy, and discard the only prescription that met the brief. FAREMA separates two questions. An optical reviewer asks which physical change is worth testing next. A mission reviewer asks whether the team's own criteria still serve the original assignment.

The mission reviewer first records a judgment from the brief and raw evidence. The reviewer then sees the team's screening rules, rankings and prior investment. A strategic lead decides what to pursue. Tasks, evidence and unresolved questions persist across changes in staffing.

## Research materials

- [Architecture discussion in OS Optics Agent](https://github.com/JunLin615/os-optics-agent/issues/12)
- [Figure 2 experiment plan v0.4](experiments/fig2-v0.4/README.md) · [中文实验计划](experiments/fig2-v0.4/plan.md)
- [Calibration and launch criteria](experiments/fig2-v0.4/calibration.md) · [Compute and schedule estimates](experiments/fig2-v0.4/compute.md)
- [Figure 2 reference implementation and synthetic tests for v0.2](reference/fig2/README.md)
- [Integration tracking](https://github.com/JunLin615/FAREMA/issues)

The first study asks whether teams can find **and retain** better optical designs under a fixed simulation budget without human intervention. The current material specifies how to evaluate that question. Optical qualification and comparative runs are pending.

## Run the offline checks

With Python 3.11 or later, from the repository root:

```sh
python -B -m unittest discover -s reference/fig2 -v
python -B reference/fig2/stop_rule.py
```

These checks use synthetic events and arithmetic. They require only the Python standard library. They cover the v0.2 examples. See the [v0.4 integration changes](experiments/fig2-v0.4/README.md#what-changes-for-integration) before adapting them for the planned study.
