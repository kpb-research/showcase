# KPB | From ideas to working outcomes

I design AI-assisted systems that turn economic judgment into decisions people can inspect, correct and use. I define the product and domain logic, set the acceptance criteria and steer the work; AI coding agents implement and test it.

[**Open the reviewer experience**](https://kpb-evidence.kukuh-pujo-basuki.chatgpt.site/current-portfolio-20261230.html) · [Quickstart](#quickstart) · [Products](#seven-work-samples) · [Engineering system](#engineering-system) · [Timeline & efficiency](HISTORY.md) · [Contributions](CONTRIBUTIONS.md) · [Source map](SOURCE-MAP.md) · [Release evidence](RELEASE-EVIDENCE.md) · [Changelog](CHANGELOG.md)

<p align="center">
  <img src="https://kpb-evidence.kukuh-pujo-basuki.chatgpt.site/evidence/20261230/A1/reopened.png" alt="Public Outcome OS A reviewer edition: reopened fictional print-shop workroom with corrected capacity and approved editable Word output" width="76%">
</p>

**One correction. A different decision.** A print shop loses 30 minutes of press time. Fifteen spare minutes become a fifteen-minute shortfall. Contribution remains $257.50. The previous approval expires; a fresh process produces the newly approved editable Word file. [See the recorded case and files](https://kpb-evidence.kukuh-pujo-basuki.chatgpt.site/current-portfolio-20261230.html).

**New private engineering checkpoint:** [One economic WorkRecord, three decision engines and three editable formats](cases/outcome-os.md#1-january-2027--one-economic-workrecord-private-engineering-checkpoint). Producer integration passed within scope; a later [independent blind review failed](cases/outcome-os.md#2-january-2027--independent-blind-first-pass-fail), exposing semantic admission limits. The public runnable edition is unchanged.

## Quickstart

The recorded print-shop example above is separate from the local Quickstart. The first runnable exercise demonstrates the same correction and approval pattern with fictional counts: 56 → 62 → 60 against capacity 60.

Run eight fictional exercises locally from the public integrated reviewer. Requires Python 3.12, Node.js 24, Git and a modern browser. No account, model key or paid API.

```sh
git clone https://github.com/kpb-research/portfolio-reviewer.git
cd portfolio-reviewer
git checkout ff25fd773b0af1c08ef6966166bed097d1801345
python3.12 review.py setup
python3.12 review.py doctor
python3.12 review.py serve
```

First setup fetches exact public source pins; subsequent exercises run offline. Open the printed loopback address. Change one fact, run it again, and compare the result or editable file. Ctrl+C stops the local reviewer. [Setup and troubleshooting](INSTALL.md) · [Full launcher instructions](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345) · [Reviewer guide](REVIEW.md)

## Seven work samples

| Product | What to try | Source & evidence |
| --- | --- | --- |
| **Outcome OS A** | Correct a work request, retire approval, approve and reopen an editable document. | [Standalone source](https://github.com/kpb-research/outcome-os-a-reviewer/tree/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b) · [Integrated exercise source](https://github.com/kpb-research/outcome-os-a-reviewer/tree/512a6ee43aab4271ceecf1c89d6cf77b0a22dfdc) · [Case](cases/outcome-os.md) |
| **Buying decisions** | Change one offer's requirement; keep capability, price, uncertainty and other offers distinct. | [Run / source](https://github.com/kpb-research/buyer-constraints-reviewer/tree/a60e306dd715bb038a0c7d984c5153ee7d7a6614) · [Case](cases/poc-1.md) |
| **Applicant cash** | Change a fee without changing recurring cash affordability. | [Run / source](https://github.com/kpb-research/applicant-cash-reviewer/tree/520a9eec000475279990ff29e3695ace2509f9fb) · [Case](cases/poc-2.md) |
| **SME cash timing** | Move a receipt across a due date; inspect the funding gap. | [Run / source](https://github.com/kpb-research/sme-cash-timing-reviewer/tree/f704080d7092ff0f7a023df4069a03c0ba141ebb) · [Case](cases/poc-3.md) |
| **Trading process** | Lock a decision before revealing its payoff. A profitable outcome can still follow poor process. | [Run / source](https://github.com/kpb-research/trading-process-reviewer/tree/643f9683579ba4a9837cdac092635837a34bb572) · [Case](cases/poc-5.md) |
| **Quantitative trade review** | Separate actual fills, balance, cash flows and equity; withhold unsupported numbers. | [Run / source](https://github.com/kpb-research/ledger-reconciliation-reviewer/tree/48c5e621a3a24ea609f6e698d6e02cdc23507c49) · [Case](cases/quant-tear-sheet.md) |
| **Reviewer front door** | Change a decision and check that the first Word or JSON file matches current approval. | [Run / source](https://github.com/kpb-research/reviewer-front-door/tree/162b91f3a260d91fd93d077c983cbe8e575eb6f2) · [Case](cases/reviewer-web.md) |

These are runnable, scoped public reviewer editions, not claims of the full private applications or production deployment. The integrated harness connects eight exercises across ten pinned repositories and retains its own [dependency contract](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/contracts/integration.txt). These dependency pins can differ from the corresponding standalone release.

## Engineering system

The same delivery discipline applies across products: bind the intended outcome and relevant sources; use reasoning effort suited to the task; keep one implementation writer; checkpoint material progress; independently verify the decision-changing result; preserve working components when a change fails.

- [Continuation receipt](https://github.com/kpb-research/continuation-receipt-reviewer/tree/848b472f79b967087c010a4a3cfe2c1509abbee8) — replay, stale-predecessor and candidate-identity checks.
- [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer/tree/a9332d27fea0f34ad369442986d23edd08aa09ab) — compare the economic cost of different work paths.
- [Workflow and handoff method](WORKFLOW.md) · [Operator trials](SKYDIVE.md) · [Engineering status](ENGINEERING-STATUS.md) · [Product direction](PRODUCT-DIRECTION.md).

The cleared public tools are inspectable and runnable within their documented scope. The broader private production system, original source history and independent test material are retained separately.

## 30 December 2026 · Final reviewer edition

**10 runnable reviewer repositories, 30 merged reviewer PRs and all ten repositories with passing hosted CI on exact main revisions.** [Exact release evidence](RELEASE-EVIDENCE.md) · [Machine-readable pins](RELEASES.json).

December development and the January publication of recovered evidence are separate events. The original sprint prioritized runnable work and preservation across sessions; the subsequent Showcase documentation makes that history inspectable without changing the ten product pins. [Product engineering vs evidence publication (dated ledger)](GIT-CONTRIBUTION-20270101.md#2-january-2027--separate-the-engineering-and-publication-ledgers).

**Documentation:** [Engineering tools](tools/README.md) · [Workflow](WORKFLOW.md) · [Project history](HISTORY.md) · [Changelog](CHANGELOG.md).

**Evidence:** [Historical and economic results](EVIDENCE-20270101.md) · [Engineering case notes](ENGINEERING-CASE-NOTES.md) · [Long-horizon evidence](LONG-HORIZON-EVIDENCE.md).

## The bigger product direction

A small business owner should be able to describe an idea, understand its economics, decide what to buy, prepare financing options and leave with useful editable work. The individual engines contribute different kinds of economic judgment. The shared work record, corrections and approval should make those tools work together without requiring the user to orchestrate them. [Read the product direction](PRODUCT-DIRECTION.md).

## 1 January 2027 · Measured activity update

The two owner-reported profile displays totalled 20.3B tokens on 1 January; the mixed-date 14-profile estimate is 32.6B. This is not a unique-token census or a measure of engineering efficiency. The dated reconciliation also identifies 1,072 recovered commit SHAs and 146,734 nonblank lines in 11 selected trees. [Scope, skill counters and exact measurement notes](EVIDENCE-20270101.md#1-january-2027--measured-activity-update) · [Public Git contribution snapshot](GIT-CONTRIBUTION-20270101.md).

## 1 January 2027 · Subsequent live model pilots

A workshop's corrected rent changed profit of $192 to a loss of $68; a revised editable Excel reopened after approval and restart. A separate buying trial changed capability ranking without changing the value leader. [Recorded model calls, outcomes and limits](EVIDENCE-20270101.md#1-january-2027--subsequent-live-model-pilots).

## 28 December 2026 · Live AI pilot evidence

[Earlier actual model calls, outcomes and failures](EVIDENCE-20270101.md#28-december-2026--live-ai-pilot-evidence). External pilot evidence is separate from native product acceptance.

## Historical multi-format delivery milestone — December 2026

[Historical Word, Excel and PowerPoint correction and renewed approval](EVIDENCE-20270101.md#historical-multi-format-delivery-milestone--december-2026). A separate scoped producer record, not the current public runtime.

### Separate historical Outcome B resource donor

[Historical resource donor and recovery evidence](EVIDENCE-20270101.md#separate-historical-outcome-b-resource-donor). This was not established as adopted into the flagship.

## Historical Codex app-server integration milestone — November 2026

[Historical local Codex app-server/MCP tool execution, role checks and replay](EVIDENCE-20270101.md#historical-codex-app-server-integration-milestone--november-2026). No hosted or human acceptance claim.

## Economic decision evidence beyond the public exercises

[Detailed buying, credit, SME, trading and quantitative examples](EVIDENCE-20270101.md#economic-decision-evidence-beyond-the-public-exercises). These include an economic decision that changes even though nominal cost or closing cash stays unchanged, and a trading PF change attributable to composition rather than within-regime performance.
