# Public source map

[Run the reviewer](REVIEW.md) · [Setup](INSTALL.md) · [Exact release evidence](RELEASE-EVIDENCE.md) · [Machine-readable map](SOURCE-MAP.json)

Start with the product and then inspect the specific function that changes the result. The function and test tables below map the separately released public repository revisions. The integrated Quickstart retains an earlier dependency contract; inspect the exact exercise source before attributing a result to a standalone implementation. The named functions are reading entrypoints, not promises of a stable public API. The test links identify verification sources, not new test executions.

## Read the portfolio as a tree

The repository is an index and a small tooling workbench, not a monolithic application. The ten product repositories below hold the actual public reviewer implementations. A logical reading tree for this repository is:

```text
Showcase
  README.md                    What this is; run the first exercise
  INSTALL.md / REVIEW.md       Set up, change an input, inspect the first file
  cases/                       User-facing questions, decision rules, limits
  SOURCE-MAP.md / .json        Exact public source paths and entrypoints
  tools/                       Three local engineering tool families
  WORKFLOW.md                  Human/controller/writer/receiver roles
  ENGINEERING-CASE-NOTES.md    Failure, repair and observed verification
  EVIDENCE-20270101.md          Dated product and historical evidence
  LONG-HORIZON-EVIDENCE.md      Resource use, oversight and stopping
  HISTORY.md / CHANGELOG.md    Origin chronology / public milestones
  RELEASE-EVIDENCE.md          Exact released source pins and hosted checks
  scripts/ / tests/            Navigation and source-map consistency checks
  .github/                     Verification workflow and reviewer report form
```

These entries are grouped by reading purpose, not a dependency graph. Follow a product case to its own repository, then inspect the relevant rule, adapter, test and artifact. The workflow helpers do not replace the domain engines or grant authority. Publication here updates this public index or a separately approved reviewer repository; it is not a deployment of the private product or a live financial service.

## Source and verification

### Outcome OS A

**Integrated exercise:** [exact executed tree 512a6ee](https://github.com/kpb-research/outcome-os-a-reviewer/tree/512a6ee43aab4271ceecf1c89d6cf77b0a22dfdc) · [launcher dependency contract](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/contracts/integration.txt#L3). The count-based Quickstart uses this earlier source.

**Standalone release (the map below):** [Run and read the pinned README](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/README.md) · [Exact tree](https://github.com/kpb-research/outcome-os-a-reviewer/tree/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b)

| Source path | Entry points |
| --- | --- |
| [kernel.js](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/kernel.js) | `capacityIntake`, `capacityCorrect`, `capacityCommand` |
| [replay.cjs](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/replay.cjs) | `run`, `resume` |
| [workroom/record.py](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/workroom/record.py) | `apply`, `download` |

**Verify:** [tests/reproducibility.py](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/tests/reproducibility.py) · [workroom/test_work.py](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/workroom/test_work.py).

Count-based work and bounded revision/approval behavior; not a general semantic or native workroom claim.

### Applicant preparation

[Run and read the pinned README](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/README.md) · [Exact tree](https://github.com/kpb-research/applicant-cash-reviewer/tree/520a9eec000475279990ff29e3695ace2509f9fb)

| Source path | Entry points |
| --- | --- |
| [p2slice/loan_math.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/p2slice/loan_math.py) | `_loan_math` |
| [preparation/review.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/preparation/review.py) | `review` |
| [preparation/sheet.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/preparation/sheet.py) | `prepare`, `correct`, `reopen` |

**Verify:** [tests/test_review.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/tests/test_review.py) · [tests/test_corrections.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/tests/test_corrections.py) · [tests/test_preparation.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/tests/test_preparation.py) · [tests/test_worksheet_io.py](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/tests/test_worksheet_io.py).

Synthetic funding and affordability, versioned preparation; not lender decisions.

### Buying decisions

[Run and read the pinned README](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/README.md) · [Exact tree](https://github.com/kpb-research/buyer-constraints-reviewer/tree/a60e306dd715bb038a0c7d984c5153ee7d7a6614)

| Source path | Entry points |
| --- | --- |
| [rd1/order_cost.py](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/rd1/order_cost.py) | `parse`, `assess` |
| [rd1/buyer_policy.py](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/rd1/buyer_policy.py) | `extract` |
| [examples/buying/decisions.py](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/examples/buying/decisions.py) | `evaluate` |

**Verify:** [tests/test_constraints.py](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/tests/test_constraints.py) · [tests/test_evidence_boundaries.py](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/tests/test_evidence_boundaries.py) · [checks/test_value.py](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/checks/test_value.py).

Bounded offer constraints, cost and comparisons; not live purchasing or market completeness.

### SME cash timing

[Run and read the pinned README](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/README.md) · [Exact tree](https://github.com/kpb-research/sme-cash-timing-reviewer/tree/f704080d7092ff0f7a023df4069a03c0ba141ebb)

| Source path | Entry points |
| --- | --- |
| [smecash/order.py](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/smecash/order.py) | `compute` |
| [smecash/term_core.py](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/smecash/term_core.py) | `quote`, `peak` |
| [smecash/check.py](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/smecash/check.py) | `check` |

**Verify:** [tests/test_review.py](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/tests/test_review.py) · [examples/browser_check.py](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/examples/browser_check.py).

Synthetic cash rights, payment ordering and timing; collateral evaluation not included.

### Reviewer front door

[Run and read the pinned README](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/README.md) · [Exact tree](https://github.com/kpb-research/reviewer-front-door/tree/162b91f3a260d91fd93d077c983cbe8e575eb6f2)

| Source path | Entry points |
| --- | --- |
| [Open_local.py](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/Open_local.py) | `main` |
| [kit/launch.py](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/kit/launch.py) | `verify`, `serve`, `stop_all` |

**Verify:** [tests/test_launcher.py](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/tests/test_launcher.py) · [tests/static_check.py](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/tests/static_check.py) · [tests/browser_check.py](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/tests/browser_check.py).

Local reader/launcher; first-file and revision exercise, not a hosted service.

### Trading process

[Run and read the pinned README](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/README.md) · [Exact tree](https://github.com/kpb-research/trading-process-reviewer/tree/643f9683579ba4a9837cdac092635837a34bb572)

| Source path | Entry points |
| --- | --- |
| [asof/episode.py](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/asof/episode.py) | `visible`, `geometry`, `process` |
| [asof/manual.py](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/asof/manual.py) | `evaluation` |
| [asof/risk.py](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/asof/risk.py) | `full_fill`, `sampled_decline` |

**Verify:** [test_review.py](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/test_review.py) · [test_timeline.py](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/test_timeline.py).

Staged synthetic observations and risk/process evidence; no brokerage or advice.

### Integrated reviewer

[Run and read the pinned README](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/README.md) · [Exact tree](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345)

| Source path | Entry points |
| --- | --- |
| [review.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/review.py) | `main` |
| [desk/pins.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/desk/pins.py) | `verify_sources`, `setup` |
| [desk/runner.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/desk/runner.py) | `run`, `reopen`, `verify_folder` |
| [desk/evidence.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/desk/evidence.py) | `smoke`, `verify` |

**Verify:** [tests/test_harness.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/tests/test_harness.py) · [tests/browser.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/tests/browser.py) · [decisions/test_decisions.py](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/decisions/test_decisions.py).

Public harness, pinned source and replay; separate from private application slices.

### Ledger and quantitative evidence

[Run and read the pinned README](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/README.md) · [Exact tree](https://github.com/kpb-research/ledger-reconciliation-reviewer/tree/48c5e621a3a24ea609f6e698d6e02cdc23507c49)

| Source path | Entry points |
| --- | --- |
| [ledger.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/ledger.py) | `compute` |
| [verify.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/verify.py) | `ledger_check`, `compare_correction`, `review` |
| [tear_sheet/engine.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/tear_sheet/engine.py) | `analyze` |
| [tear_sheet/equity.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/tear_sheet/equity.py) | `analyze_equity` |

**Verify:** [test_reviewer.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/test_reviewer.py) · [test_verify.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/test_verify.py) · [tear_sheet/test_analysis.py](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/tear_sheet/test_analysis.py).

Synthetic cash and equity coverage; no invented NAV or incomplete-data return.

### Decision Studio

[Run and read the pinned README](https://github.com/kpb-research/decision-studio-reviewer/blob/a9332d27fea0f34ad369442986d23edd08aa09ab/README.md) · [Exact tree](https://github.com/kpb-research/decision-studio-reviewer/tree/a9332d27fea0f34ad369442986d23edd08aa09ab)

| Source path | Entry points |
| --- | --- |
| [model.mjs](https://github.com/kpb-research/decision-studio-reviewer/blob/a9332d27fea0f34ad369442986d23edd08aa09ab/model.mjs) | `calculate`, `crossover`, `timeWindow` |
| [snapshot.mjs](https://github.com/kpb-research/decision-studio-reviewer/blob/a9332d27fea0f34ad369442986d23edd08aa09ab/snapshot.mjs) | `snapshot`, `fromFile` |
| [report.mjs](https://github.com/kpb-research/decision-studio-reviewer/blob/a9332d27fea0f34ad369442986d23edd08aa09ab/report.mjs) | `report` |

**Verify:** [test_studio.mjs](https://github.com/kpb-research/decision-studio-reviewer/blob/a9332d27fea0f34ad369442986d23edd08aa09ab/test_studio.mjs).

Synthetic economic work-path comparison and portable state.

### Continuation receipt

[Run and read the pinned README](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/README.md) · [Exact tree](https://github.com/kpb-research/continuation-receipt-reviewer/tree/848b472f79b967087c010a4a3cfe2c1509abbee8)

| Source path | Entry points |
| --- | --- |
| [continuation/update.py](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/continuation/update.py) | `validate`, `propose` |
| [checks/model.py](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/checks/model.py) | `binding`, `attempt`, `verify` |

**Verify:** [continuation/test_update.py](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/continuation/test_update.py) · [continuation/test_cli.py](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/continuation/test_cli.py) · [checks/test_checks.py](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/checks/test_checks.py).

Offline proposal checks only; no live dispatch, identity or authority.

## Maintaining this map

At assembly, all ten public trees were inventoried and each listed path and named source entrypoint was checked against its exact pinned source. The local documentation validator guards repository coverage, pin consistency and the matching links. It does not re-fetch those sources or execute the named functions. If a public release pin changes, inspect the replacement source and update both the human and machine-readable maps together.

The separate [engineering tools](tools/README.md) have their own run and test instructions. Full private source, independent test material, broker records and account details are excluded. No additional license is granted.
