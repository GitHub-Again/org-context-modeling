# Organizational Context Modeling

How can the same people, with the same information, make a different collective decision? This skill helps researchers turn organizational rules, interviews and sparse records into a simulation design. It connects what each role can see and do to an observable outcome such as approval, referral or delay.

Start with the organization as one actor. Model internal roles only when their information, goals or authority could change the outcome or its timing. Keep documented procedures, observed practice and modeling assumptions separate.

## Install

In AgentSociety Market, use `GitHub-Again/org-context-modeling` as the source, `skills` as the directory and `org-context-modeling` as the Claude Code skill. For a local project, copy the complete [skill folder](skills/org-context-modeling) to `.claude/skills/org-context-modeling/`, including `references/` and `scripts/`.

## Try one decision

> /org-context-modeling A two-member committee receives a yes vote at step 1 and a no vote at step 3. Votes are final and arrive immediately. Compare a one-vote threshold with unanimity. Close the case as soon as the outcome is certain. Show the decision, closing step and number of model calls for each rule.

| Approval rule | Decision | Closing step | Model calls for decisions |
|---|---|---:|---:|
| One yes vote | Approve | 1 | 0 |
| Both votes required | Reject | 3 | 0 |

The votes are fixed, so code can resolve both cases. To study judgment, give the secretary a choice between requesting missing evidence today and waiting for a scheduled update. Show the secretary the deadline and the cost of asking. Keep future votes hidden.

## Design a simulation

The [entry point](skills/org-context-modeling/SKILL.md) loads guidance by task. Ask for a decision card with the role, trigger, visible facts, constraints and options. The actor returns a proposed action, recipient and supporting evidence IDs.

| Module | Design question |
|---|---|
| [Context](skills/org-context-modeling/references/context.md) | Which facts were available to this role at the time? |
| [Structure](skills/org-context-modeling/references/structure.md) | Who can propose, decide or veto? |
| [Memory](skills/org-context-modeling/references/memory.md) | What survives a handover, and when does feedback change a routine? |
| [Coordination](skills/org-context-modeling/references/coordination.md) | How do queues, capacity and message delivery affect timing? |
| [Validation](skills/org-context-modeling/references/validation.md) | Which predictions can be checked against independent observations? |

Implement the rules and event sequence in a runtime such as AgentSociety. Use code for fixed procedures and at most one model call per discretionary choice. Record the proposal before applying rules, then log the executed action and wait. Keep full manuals and histories outside actor prompts.

## Evaluate a run

Save the two [example CSVs](skills/org-context-modeling/references/validation.md) in the skill folder. From there, run the [offline evaluator](skills/org-context-modeling/scripts/evaluate.py) with Python 3.9+ and no extra packages.

```sh
python3 scripts/evaluate.py run.csv --observed observed.csv --positive refer
```

The synthetic example matches the overall referral rate exactly but gets both individual decisions wrong. Inspect action and recipient matches alongside aggregate scores. The evaluator separates model proposals from rule decisions and reports execution agreement, waiting time errors and token use.

For a benchmark, compare **direct prompting**, **Context Modeling** and **Organizational Context Modeling** on the same held-out cases. Match the model, language, available evidence and budget. Score discretionary proposals on four dimensions adapted from [Zhen et al., section 5](https://aclanthology.org/2026.findings-emnlp.1306.pdf#page=5).

| Dimension | Test |
|---|---|
| Fidelity | Do simulated action frequencies match observations? |
| Validity | Does a preselected factor predict the action as strongly and in the same direction? |
| Robustness | Does the same case receive the same action after equivalent rewording? |
| Consistency | Do independent runs produce similar action distributions? |

Without observed decisions, you can still test robustness and consistency. Synthetic records alone cannot establish empirical accuracy.
