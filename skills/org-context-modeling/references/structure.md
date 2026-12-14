# Decision rights and aggregation

Start with the action visible outside the organization. Represent the organization as one actor unless a difference in local goals, private information, or authority can change that action or its timing. A mandatory sign-off can be a rule even when the signer is a distinct role.

For each retained role, record one row with its local objective, visible evidence, permitted proposals, decision rights, and escalation recipient. Label each entry with a source or assumption. Distinguish formal authority from observed practice. Preserve an unauthorized proposal even if the system blocks execution.

## Compile a voting rule

[Sah and Stiglitz](https://www.nber.org/papers/w1334) show how decision architecture changes selection even with similar individual judgment. For a simple threshold model, assume a fixed roster, one irrevocable binary vote per member, immediate delivery, and no special vetoes.

Let `y` count yes votes, `u` count outstanding votes, and `k` be the number needed. After each delivery, evaluate in code.

| Condition | Status |
|---|---|
| `y >= k` | Approve |
| `y + u < k` | Reject |
| Otherwise | Pending |

Close on the first decisive result. Model quorum, abstention, or deadlines separately if documented.

## Counterfactual check

Replay the same committee votes. A votes yes at step 1 and B votes no at step 3. With `k=2`, the case waits, then fails. With `k=1`, it passes at step 1. B's later vote cannot reopen it. This isolates aggregation while holding preferences fixed.
