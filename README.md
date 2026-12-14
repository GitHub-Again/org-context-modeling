# Organizational Context Modeling

How do information, authority, and incentives shape what an organization does next?

- [Dynamic skill](skills/org-context-dynamics/SKILL.md) for multi-step decisions and governance experiments.
- [Original Chinese skill](skills/org-context-modeling/SKILL.md) for a single decision. Use it separately as a baseline.

## Use

Set the skill source to `GitHub-Again/org-context-modeling` and the directory to `skills`. Select `org-context-dynamics`. This is a design skill. In AgentSociety, the simulation code must still implement event handling and pass each role its own decision input.

> /org-context-dynamics Simulate a committee vote. A votes yes in round 1. B votes no in round 3. Votes arrive immediately. Compare unanimity with a rule that one yes is sufficient. Close the case as soon as the result is determined. Show the state at each round and identify any discretionary decisions.

Unanimity yields a rejection in round 3. One yes yields approval in round 1. The votes are given, so aggregation needs no model calls. Letting the secretary decide whether to seek outside advice while waiting introduces a discretionary choice.

## Keep inference small

Read the skill once during design. For each live choice, send only the actor's goal, event, relevant facts, constraints, and options. Keep history in the environment. Log calls and tokens separately for setup and decisions.

## Evaluate

Change one mechanism at a time. To compare methods, match language, evidence, model, and budget. Hold out whole organizations or later periods. Score action and recipient jointly, then check routing and delay. Separate proposed actions from enforced outcomes. Synthetic cases test logic. Real records are needed to assess predictive accuracy.

## Foundations

[Galbraith](https://doi.org/10.1287/inte.4.3.28) on information processing, [Sah and Stiglitz](https://www.nber.org/papers/w1334) on decision structures, [Zhen et al.](https://aclanthology.org/2026.findings-emnlp.1306/) on context sampling, and [Qin et al.](https://digitalcommons.mtu.edu/michigantech-p2/2725/) on evaluation.

[Original guide and low-data protocol](https://github.com/GitHub-Again/org-context-modeling/tree/1d002dbad13e1140bed4f6e23e58d30d6d51be23)
