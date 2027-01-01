# Receipt-driven AI-assisted engineering

I started with manual steering: describe an intended outcome, test the implementation, correct misunderstandings and check the actual result. As the portfolio grew, repeated context reconstruction and handoffs became a bottleneck.

The current workflow separates three steps:

1. **Plan and bind evidence.** Specify the intended user outcome, exact relevant sources and acceptance gate before implementation.
2. **Route by task complexity.** Decompose work at meaningful boundaries. Use smaller reasoning efforts for well-defined changes and greater effort for difficult integration and ambiguity. Reuse the same checkout and relevant context where possible; avoid parallel writers.
3. **Execute and read back.** Use an operator to select the correct project and session, dispatch once, and return a checkpoint. The controller reviews the receipt before the next increment. The receipt records observed identity, results, limitations and recovery state. Independent receivers evaluate frozen candidates when the acceptance question warrants it.

In the late-stage portfolio sprint, I estimate roughly 80–90% of project-run decisions were directed through Dots, with Codex carrying out the engineering. Chat and Work were used when they added value. This is an operational estimate, separate from the measured Work/Codex profile and run totals.

Different assistant conversations can act as controller and engineering reviewer. Scheduled receipt checks and a shared queue reduce copy/paste and allow handoffs between authorized environments. Responses have sometimes been delayed or absent. The queue therefore uses an explicit checkpoint and verifies delivery rather than assuming native agent-to-agent coordination. Dispatch, recipient-readable receipt custody and candidate acceptance are separate checks. When a controller cannot reach a cleared receipt, an authorized decision-critical summary and the missing locator preserve continuity without inventing an acceptance result. Before closing a lane, the controller asks one concrete question: what fresh counterexample or user-facing defect could still change the decision? A useful answer becomes a bounded next increment; otherwise the existing evidence supports stopping.

## Public release gate

For new public reviewer releases I require hosted CI PASS on the exact PR head before merge, verify the intended target and expected-head guard, then read back the merged tree and confirm hosted main CI. Eight latest reviewer PRs followed this process. [Current exact release evidence](RELEASE-EVIDENCE.md) records ten green public main revisions; earlier milestones without hosted CI remain accurately labeled. A green build is a reproducibility gate, not human or native product acceptance.

## Bounded operator observations

Three Sky Dive-assisted operator trials on December 26 reached their intended local curation or advisory outputs. Operator-reported setup through verified dispatch was approximately 19–51 seconds; the corresponding Codex turns completed in 81–88 seconds. The trials had different setup requirements and included human intervention. These are descriptive observations, not a controlled speed or reliability benchmark. The owner initiated these operator handoffs. [Sky Dive and Dot adjudication protocol](SKYDIVE.md) shows the compact operator instruction, stop conditions and receipt used to keep the next step verifiable.

Stable context and focused receipts may also reduce costly repeated source discovery. A recorded receiver run reported 98.3% input cache reuse. A separate measured sample of nine execution profiles reported 97.2% weighted input cache reuse. Neither figure is a portfolio-wide current cache ratio, and the causal savings from the receipt workflow have not been isolated in a controlled experiment.

The goal is useful, verifiable work per unit of time and compute, not artificially increasing token, commit or task counts. [Selected long-horizon run measurements and failure-to-repair evidence](LONG-HORIZON-EVIDENCE.md) explain the measured scope and remaining first-pass convergence gap. Private source records, account details and test oracles remain excluded.

## Runnable supporting evidence

[Continuation receipt reviewer](https://github.com/kpb-research/continuation-receipt-reviewer) publishes the original offline proposal helper and seven original unit tests, a fictional lane index, one fresh-process CLI test covering replay and rejection controls, and the static AI Field Lab exhibit. The helper checks a receipt predecessor and exact candidate IDs, rejects changed duplicate receipts, and prevents a review-stage proposal from naming a different candidate. It does not dispatch agents, authenticate evidence, inspect actual Git objects, persist state or establish native collaboration. The Field Lab appendix uses illustrative examples and has no measured telemetry or external resources.
