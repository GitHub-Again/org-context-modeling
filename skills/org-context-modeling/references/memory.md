# State, feedback, and learning

Keep three stores outside the prompt. Index every entry by case, owner, evidence ID, and effective time.

| Store | Retain | Send to the actor |
|---|---|---|
| Organization | authorized routines and effective versions | applicable rule only |
| Role | delivered facts, open commitments and private beliefs | still-relevant items visible now |
| Environment | queued events, receipts, capacity and raw trace | only the visible event |

## Update after execution

Record proposals before applying rules. Attach each receipt to its originating event. Apply each receipt once. A blocked request consumes no resource unless specified. A message sent at time 1 and delivered at time 3 cannot inform the recipient at time 2. Retain open obligations across summaries. Close them only on completion, cancellation, or expiry. Preserve the original trace for audit.

A replacement role inherits shared routines and documented handovers, not the predecessor's private beliefs. Reset all stores between independent replications.

## Test one learning rule

[March (1991)](https://doi.org/10.1287/orsc.2.1.71) distinguishes exploration from exploitation. As an illustrative extension, let a team reuse the last successful routine until two consecutive confirmed failures trigger a search. Treat the threshold as an assumption. Compare it with fixed routines on identical events. Measure switches and subsequent outcomes. If feedback never arrives, no failure is counted and the routine stays unchanged.
