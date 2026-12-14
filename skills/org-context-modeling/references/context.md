# Construct a decision context

Follow [Zhen et al., section 4](https://aclanthology.org/2026.findings-emnlp.1306.pdf#page=4) in separating context construction from choice. Replace a generic persona with decision-relevant organizational conditions.

## Compile once

1. Select one choice, decision time, and observable alternatives. Record who bears each outcome's costs and who benefits. A research objective such as maximizing collaboration does not belong in the actor's goals.
2. Attach an ID, source, time available, and audience to each fact. Keep formal rules separate from evidence of actual practice. Exclude private messages, future events, and labels. Test whether removing each remaining field changes a feasible option, consequence, or information set.
3. Draw uncertain attributes jointly from a documented conditional distribution when available. Reuse draws across paired treatments. Without empirical weights, compare named scenarios separately. Never estimate population shares from arbitrary scenario counts.
4. Freeze the context before generating actions. Use the same local facts for the plain-prompt control. Give the decision model only its own packet in a fresh context.

## Example packet

> Secretary seeking timely, fair review | application arrives | E1 one reference missing, E2 deadline tomorrow | R1 may request evidence but cannot waive it | request now at staff cost or await the applicant's scheduled update

Keep any private preference of a reviewer out of this packet. Test leakage by changing only an unseen preference and checking that the packet stays identical. Changing a real deadline is an intervention, not a paraphrase.
