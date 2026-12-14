---
name: org-context-dynamics
description: Model organizational decisions over time. Use for simulations of information flow, delegation, coordination, learning, or governance experiments within and across organizations.
---

# Organizational context dynamics

For model design, return the rules, initial state, and first decision input. Simulate only when asked. Label generated actions as synthetic.

## Define once

Choose an observable outcome and a competing explanation. Treat each organization as one actor unless differences in knowledge, interests, or authority can change its actions.

Express each relevant mechanism as a trigger, a state change, and an observable consequence. Cite evidence or flag assumptions.

- **Information processing** Specify who receives what and when. Queue work beyond known capacity. Route exceptions to authorized roles.
- **Decision structure** Separate proposals, vetoes, and execution. Apply the stated aggregation rule. A missing vote is not a rejection.
- **Bounded rationality** Preserve local goals and costs. Use ordered search or a stopping threshold only when justified.

Store shared routines, private role states, and pending events separately. Sample uncertain conditions jointly where evidence supports it. Otherwise compare explicit scenarios without assigning frequencies. Freeze the context before choosing.

## Advance by event

1. Activate only roles affected by a delivery, state change, or deadline. For simultaneous choices use one snapshot, then resolve effects in the specified order.
2. Use code for arithmetic, mandatory routing, and waiting. For discretionary choices allow at most one model call per active role per decision. In a fresh call send only relevant visible facts with short evidence IDs. Keep full logs and held-out outcomes outside the prompt.

   Input | role and goal | event | visible state and constraints | options and consequences

   Output | action | recipient | evidence IDs

3. Record proposals separately from execution. Enforce hard limits and log blocked attempts. Do not assume compliance with norms. Without confirmation mark the action pending. Update each role only on delivery. Retain open commitments. Change routines only under an explicit learning rule.
4. Skip idle periods. Stop when no events remain or the time or cost budget is reached. Report unresolved items. Avoid automatic debate and reflection.

## Test

Hold initial conditions and external events fixed. Vary one mechanism and compare paths as well as outcomes. Report rule executions, model choices, and measured usage separately. Without observed behavior, report mechanism checks only.
