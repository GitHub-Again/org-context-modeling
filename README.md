# Organizational Context Modeling

Build and test models of decisions within and across organizations. Start with an observable action, specify who knows and controls what, then simulate only the choices that require judgment.

## Install

Set the source to `GitHub-Again/org-context-modeling`, directory `skills`, and select **org-context-modeling**. For a local install copy the entire [skill directory](skills/org-context-modeling), including references and scripts. The evaluator needs Python 3.9+ and no extra packages.

Use the [main skill](skills/org-context-modeling/SKILL.md) once during design. A simulation runtime such as AgentSociety still needs to implement the rules and pass each actor its own input. Keep reference documents out of actor calls. Use code for deterministic events and at most one model call per discretionary decision.

## Example

> /org-context-modeling Compare a committee requiring two yes votes with one requiring a single yes. A votes yes at step 1. B votes no at step 3. Votes arrive immediately. Close each case when the result is determined. Show only state changes and decision calls.

The first rule yields rejection at step 3. The second yields approval at step 1. No vote needs to be generated. To study discretion, let the secretary choose whether to seek clarification while waiting.

## Modules

| Load when needed | Question |
|---|---|
| [Context](skills/org-context-modeling/references/context.md) | What evidence can the actor use now? |
| [Structure](skills/org-context-modeling/references/structure.md) | How do local choices become binding decisions? |
| [Memory](skills/org-context-modeling/references/memory.md) | What persists after a handover or feedback? |
| [Coordination](skills/org-context-modeling/references/coordination.md) | What creates delay or triggers escalation? |
| [Validation](skills/org-context-modeling/references/validation.md) | Do distributions, relationships and actions match? |

[Evaluate CSV traces](skills/org-context-modeling/scripts/evaluate.py) locally. The [worked example](skills/org-context-modeling/references/validation.md) shows how a perfect distributional match can hide two wrong decisions. Test fidelity, validity, robustness and consistency separately. Never use evaluation labels when constructing actor contexts.

For comparisons, retain the [compact dynamic skill](skills/org-context-dynamics/SKILL.md) or [original single-decision baseline](https://github.com/GitHub-Again/org-context-modeling/tree/1d002dbad13e1140bed4f6e23e58d30d6d51be23/skills/org-context-modeling). Match language, evidence, model and budget before attributing differences to architecture.
