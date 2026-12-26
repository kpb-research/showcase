# Product direction | From judgment to working evidence

I look for the failure that matters to the user: a wrong economic decision, a correction applied to the wrong offer, a file from the wrong revision, or a confident number without evidence. I define the product logic and the condition that would change the decision. AI coding agents implement and test those ideas; I steer the work as the evidence evolves.

## The seven product questions

| Lane | Product judgment and intervention | Inspectable engineering evidence |
| --- | --- | --- |
| Outcome OS | A person needs useful editable work, not just a convincing answer. Clarify the relevant facts, delegate a scoped correction, preserve the owner's unrelated work and require current approval before release. The owner also directed the shift from fragmented screens to a single work-first composer. | [Scoped public source and Word replay](https://github.com/kpb-research/outcome-os-a-reviewer/pull/1). Earlier live proposals and independent receivers exposed validation failures; the strict structured-list successor supports a narrower, reproducible journey. |
| Buying decisions | Compare capability for the money; keep qualitative criteria, delivered cost, evidence quality, and purchasing authority distinct. A hard requirement and its selected offer must survive a correction. | [Owner-origin decision map](https://github.com/kpb-research/buyer-constraints-reviewer/blob/main/PROVENANCE.md), [executable correction exercise](https://github.com/kpb-research/buyer-constraints-reviewer/pull/2), [cost and evidence boundaries](https://github.com/kpb-research/buyer-constraints-reviewer/pull/3). |
| Credit preparation | An applicant needs to know how much usable cash is available today and whether scheduled payments fit household cash tomorrow. Keep financing preparation, evidence, persistence and lender decisions distinct. | [Fee-only correction](https://github.com/kpb-research/applicant-cash-reviewer/pull/1) and [engineering chronology](https://github.com/kpb-research/applicant-cash-reviewer/blob/main/PROVENANCE.md). |
| SME financing | Production depends on when eligible funds become available, when commitments fall due and the right to use those funds. Closing cash alone is insufficient. | [Dated cash decision](https://github.com/kpb-research/sme-cash-timing-reviewer/pull/1) and [owner-origin chronology](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/main/PROVENANCE.md). |
| Trading evidence | Separate what the trader knew at the time, the decision and risk judgment, and the later outcome. A profitable breach and a compliant loss are different evidence. Earlier steering sharpened the test by moving one observation across a decision cutoff. | [Staged decision and payoff](https://github.com/kpb-research/trading-process-reviewer/pull/1); editable risk cap, missing fill, deterministic replay. |
| Quantitative Trade Review | Separate booked trading P&L, unexplained balance residuals and documented cash movements. Preserve unknowns instead of filling them with zero. | [Reconciliation case and scope](cases/quant-tear-sheet.md). The [published ledger reviewer](https://github.com/kpb-research/ledger-reconciliation-reviewer/pull/1) demonstrates how known trading P&L survives a cash-classification change; three verifier files remain exact and 22 independent checks passed. |
| Reviewer Web | Give the reviewer useful inputs and the right first artifact. The selected case and its revision must agree with the download, even when state changes or responses arrive out of order. | [Reviewer front door](https://github.com/kpb-research/reviewer-front-door/pull/1) shows the first approved Word/JSON after a statement correction; the first-file path dropped from three to two actions. [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer/pull/1) remains the earlier runnable example. |

## How the engineering process evolved

The buying-decision lineage preserves a dated owner correction from 9 January 2026. The November and December source milestones converted domain questions into repeatable tests, durable revisions, source attribution and actual artifact checks. The provenance documents above preserve the observed sequence without reconstructing private material.

As the projects expanded, I separated the controller, sole implementation writer and independent receiver. Planning defines the outcome and evidence; the writer implements; the receiver challenges a frozen candidate with fresh inputs. Revisions and receipts retain the evidence needed to continue without re-creating context. [Workflow and measured operator observations](WORKFLOW.md) describe the actual handoff controls, including their limits.

An important engineering decision was to retain negative findings. For example, earlier Outcome OS model responses could be useful while the application's own approval contract was inadequate. A later independent receiver found a malformed quantity could reach release. The successor's narrower structured-input boundary was verified without treating those earlier failures as erased. This is how the work gets better: observations determine the next increment.

## Public release chronology

All times below are 26 December 2026, WIB (UTC+7), from GitHub merge records. The release PRs are genuine source-review milestones; original private implementation history remains in its own repositories.

| Time | Public milestone | Verification |
| --- | --- | --- |
| 06:47:31–06:47:39 | Buying decisions: [provenance](https://github.com/kpb-research/buyer-constraints-reviewer/pull/1), [exercise](https://github.com/kpb-research/buyer-constraints-reviewer/pull/2), [additional sources](https://github.com/kpb-research/buyer-constraints-reviewer/pull/3) | [28 tests and desktop/mobile CI](https://github.com/kpb-research/buyer-constraints-reviewer/actions/runs/51875971502) |
| 08:27:33 | [Applicant cash reviewer](https://github.com/kpb-research/applicant-cash-reviewer/pull/1) | [12 tests and browser CI](https://github.com/kpb-research/applicant-cash-reviewer/actions/runs/51877491809) |
| 08:44:57 | [SME cash timing reviewer](https://github.com/kpb-research/sme-cash-timing-reviewer/pull/1) | [12 tests and browser CI](https://github.com/kpb-research/sme-cash-timing-reviewer/actions/runs/51879356458) |
| 09:13:43 | [Trading process reviewer](https://github.com/kpb-research/trading-process-reviewer/pull/1) | [14 tests and browser CI](https://github.com/kpb-research/trading-process-reviewer/actions/runs/51882430505) |
| 09:51:25 | [Continuation receipt reviewer and Field Lab exhibit](https://github.com/kpb-research/continuation-receipt-reviewer/pull/1) | [Eight tests and exhibit CI](https://github.com/kpb-research/continuation-receipt-reviewer/actions/runs/51886496612) |
| 09:52:17 | [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer/pull/1) | [Seven Node tests and browser CI](https://github.com/kpb-research/decision-studio-reviewer/actions/runs/51886586571) |
| 16:58:07 | [Outcome OS A source reviewer](https://github.com/kpb-research/outcome-os-a-reviewer/pull/1) | Exact-byte manifest, independent CLI/Word replay. |
| 22:22:03 | [Outcome OS A browser integrity successor](https://github.com/kpb-research/outcome-os-a-reviewer/pull/2) | Scoped browser and Word replay, intact boundary input, 5→4 correction actions, unchanged calculation kernel. GitHub Actions remains a separate gate. |
| 23:05:24 | [Integrated portfolio reviewer](https://github.com/kpb-research/portfolio-reviewer/pull/1) | Exact eight public trees; 35 harness and 81 upstream tests, 43 fresh-process runs, 141 observations and 47 preserved values. |
| 23:05:29 | [Ledger reconciliation reviewer](https://github.com/kpb-research/ledger-reconciliation-reviewer/pull/1) | Independent 22 tests, three original source blobs, deterministic rebuild and 20 nested members. | 
| 23:24:29 | [Reviewer front door](https://github.com/kpb-research/reviewer-front-door/pull/1) | Exact four-file release, scoped independent browser evidence, fresh mobile-width Word/JSON walkthrough, first file 3→2 actions. |

Each item is a separate, bounded public edition. Selected original source and newly authored reviewer adapters are identified in the respective manifests. Results from private producer tests, independent receivers, public CI and human/native acceptance are distinct evidence levels.

[Start with the portfolio overview](README.md) · [Current engineering status](ENGINEERING-STATUS.md)
