# Evaluate organizational decisions

Freeze the choice set, coding, decision unit, group, and test split before seeing outcomes. Hold out whole organizations or later periods. Match evidence, language, model, and budget across methods. Separate setup usage from decision usage. Never let the actor read evaluation files.

## Run locally

From the skill directory, use Python 3.9+ with no packages or model calls.

```sh
python3 scripts/evaluate.py run.csv
python3 scripts/evaluate.py run.csv --observed observed.csv --positive refer --perturbed paraphrase.csv --repeat repeat.csv
```

The first command audits usage and blocked attempts. Optional inputs enable only their corresponding estimates. Output is JSON. Keep full diagnostics in a file for large runs. Read counts before rates.

## CSV contract

One UTF-8 file per run. Use the same event key `case_id,step,actor` across files. Label a decision opportunity consistently even if its time changes. Use a separate step for a second action. The following minimal fixture is synthetic.

**run.csv**, also the schema for paraphrase and repeat runs

```csv
case_id,step,actor,mode,action,recipient,executed,blocked,wait,calls,tokens,group,x
A,1,desk,llm,refer,panel,refer,0,2,1,80,standard,1
B,1,desk,llm,retain,SELF,retain,0,0,1,65,standard,0
C,1,desk,rule,route,panel,route,0,1,0,0,standard,0
```

**observed.csv**, independent labels in a real study

```csv
case_id,step,actor,action,recipient,executed,wait
A,1,desk,retain,SELF,retain,1
B,1,desk,refer,panel,refer,1
C,1,desk,route,panel,route,1
```

- Record the proposed action and recipient, including blocked attempts. Use SELF for internal actions. If only execution was observed, leave both proposal cells empty. Leave unknown execution and waiting times blank. Use consistent time units.
- Mark hard blocks as 1, otherwise 0. Calls and total tokens are nonnegative integers or blank when unknown. Include retries. Rule calls above zero and model calls above one are flagged.
- Optional prediction columns are group and x. Use one decision type per analysis or stratify by comparable choice sets. Keep group and x fixed in paired files. Supply a numeric pre-decision variable x and preselect a focal action for validity.

## Context Modeling metrics

Adapted from [Zhen et al., section 5, equations 9–13](https://aclanthology.org/2026.findings-emnlp.1306.pdf#page=5). Score discretionary proposals only, overall and by group. Each metric uses its own matched rows. JS is Jensen–Shannon divergence in natural-log units, not its square root.

| Metric | Inputs and computation | Better |
|---|---|---|
| Fidelity | JS between actual and simulated action frequencies on the union of labels | 0 |
| Validity | Absolute Pearson correlation gap for x and the binary focal-action indicator | 0 |
| Robustness | Paired action agreement after meaning-preserving rewording | 1 |
| Consistency | 1 − JS / ln(2) between action distributions of independent runs with unchanged settings | 1 |

In the fixture, using `--observed observed.csv --positive refer`, JS is 0 but joint model accuracy is 0/2 and the correlation gap is 2. The rule matches 1/1. Reusing the same file as a repeat is only a software check.

Check coverage and missing or extra keys. Joint hits require both action and recipient. Execution agreement and wait MAE cover both modes. Null means undefined, including constant correlations. No labels means no fidelity or validity test. A policy change is a counterfactual, never a robustness test. When paths diverge, also compare terminal outcomes on all assigned cases. Do not interpret matched events alone as the full policy effect.

Following [Qin et al.](https://digitalcommons.mtu.edu/michigantech-p2/2725/), also rerun the full pipeline with recorded model version, settings, sampling seed, and rule version. Report whether the substantive conclusion persists. This study-level check is separate from the four numerical scores.
