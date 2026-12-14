---
name: org-context-modeling
description: Design, simulate, or evaluate organizational decisions from rules, observations, and sparse records. Use for role-specific context, information flow, decision rights, learning, coordination, and Context Modeling benchmarks.
---

# Organizational Context Modeling

Work at the smallest level that can change the observed decision. Keep the study hypothesis and held-out outcomes outside the actor's view. Use one of these entry points.

| Task | Read only what applies |
|---|---|
| Build decision inputs | [Context](references/context.md) |
| Define authority or combine judgments | [Structure](references/structure.md) |
| Carry state across events | [Memory](references/memory.md) |
| Schedule interacting roles | [Coordination](references/coordination.md) |
| Score traces | [Validation](references/validation.md) and [local evaluator](scripts/evaluate.py) |

## Run lean

1. Define the target action, unit, time, and plausible alternative mechanism. Distinguish evidence, assumptions, and unknowns. Freeze inputs before generating choices.
2. Use rules for deterministic work. Activate only affected actors. For each discretionary decision use at most one fresh model call with the compact input below. Keep this manual, private records, and full history out of the prompt.
3. Log the proposal before enforcement. Deliver only confirmed changes to their recipients. Stop at resolution, the stated budget, or no remaining events. Report pending cases.

Actor input — role and local goal | trigger | visible evidence IDs with facts | constraints | feasible options and tradeoffs

Actor output — action | recipient | evidence IDs

Return the model design or decision card unless simulation was requested. Label simulated records as synthetic. In a benchmark seal predictions before scoring. Never claim empirical accuracy from a synthetic test.
