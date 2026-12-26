# Sky Dive and Dot adjudication | An operator workflow

As the portfolio grew, I wanted to spend my attention on product judgment rather than repeating setup, switching windows and copying state. The controller Dot defines a bounded engineering increment; Codex executes it. Sky Dive can help operate the interface and return evidence of exactly what happened. The owner initiates the handoff.

## Four rules for the operator

1. **Precise target:** identify the intended project, existing writer or independent session, and model configuration. Confirm the target before dispatch.
2. **Stop on ambiguity:** if the correct session, project or permissions cannot be established, stop and return the specific blocker. Dispatch once; do not retry an uncertain submission.
3. **Measure the handoff:** record the observed start, verified dispatch, elapsed operator time, actions, retries or interruptions. Keep operator elapsed time separate from the Codex run time.
4. **Return one receipt:** bring the result to the controller Dot. Include the selected session, actual settings where visible, run status and next action. Unknown fields stay unknown.

### Compact reusable instruction

```text
Locate the approved project and target session. Resume the existing writer unless the task explicitly requires an independent session. Verify the current state and selected model/settings before sending the exact approved prompt once. Stop if the target is ambiguous or a prior dispatch may already be active.

Return a short receipt: project/session, dispatch timestamp, observed configuration, elapsed operator time, relevant actions or interruptions, actual run status, and next action. If the run is ongoing, report that rather than claiming completion. Send the receipt back to the controller.
Title new sessions using the agreed lane and task label; preserve existing writer titles.
```

Three owner-initiated Sky Dive trials recorded approximately 19–51 seconds to verified dispatch. They covered project registration, session naming and prompt delivery, with human interventions disclosed. These observations illustrate the workflow and are separate from Codex execution time.

## Adjudicate before the next increment

"Adjudicate" is a working convention in the controller process. It means reviewing a receipt against the owner's intent, the actual candidate and the evidence of what changed.

- **Owner / controller:** defines the product decision, appropriate effort and acceptance gate.
- **Sole writer:** implements the bounded increment, preserves prior work and records a recoverable checkpoint.
- **Independent receiver:** when useful, tests a frozen candidate with fresh inputs and returns a separate finding.
- **Controller adjudication:** resolves conflicting findings, decides whether to continue, curate or hold, and checks that the first actual artifact matches the approved decision.

A reviewer can inspect the [runnable continuation receipt helper](https://github.com/kpb-research/continuation-receipt-reviewer) for the predecessor, duplicate-receipt and candidate consistency checks. GitHub CI provides a separate reproducibility layer for six released reviewer editions. This operator process uses directed actions, readbacks and explicit review gates; the offline validator demonstrates only its included mechanics.

[Portfolio workflow](WORKFLOW.md) · [Product direction and engineering milestones](PRODUCT-DIRECTION.md)
