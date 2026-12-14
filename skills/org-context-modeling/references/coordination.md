# Coordination under limited capacity

[Galbraith](https://doi.org/10.1287/inte.4.3.28) links uncertainty to organizational information-processing demands. Represent an exception as work for a specific recipient. Measure when and where it waits.

For each task, specify prerequisites, owner, arrival time, service demand, and recipient. Record the source of capacity, priority, and delivery rules. If unknown, compare explicit scenarios.

## Advance the clock

1. Deliver due messages. Release tasks whose prerequisites are complete. Keep unavailable inputs out of the recipient's view.
2. Rank eligible work by the stated priority and tie-break rule. Assign work up to each role's remaining capacity. Carry unfinished work forward. Measure queue delay from eligibility to service start.
3. Freeze a snapshot for simultaneous choices. Allow one action per actor per step. Apply mandatory routes in code. For a discretionary choice, use at most one model call. If a documented routine accepts the first satisfactory option, preserve the search order and threshold.
4. Resolve actions, schedule deliveries and completions, then advance to the next event. Never poll an idle role. If blocked tasks remain with no future event, check for circular dependencies or missing inputs. Report unresolved cases unless an explicit escalation rule applies.

## Queue check

Assume a secretary handles one request per round in arrival order. Two requests become eligible in round 1, with A first. A starts immediately. B waits one round. Doubling capacity eliminates B's wait. Replaying this comparison requires no model decisions.
