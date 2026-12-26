# Kukuh Pujo Basuki | AI systems that turn decisions into verifiable work

I design AI-assisted products around the way people make real decisions. My background in trading and entrepreneurship informs the questions I ask: what should change when evidence changes, which facts must remain intact, and how can a person trust the final work?

I set the product and domain logic, challenge assumptions, steer implementation and define acceptance tests. AI coding agents implement and test the resulting systems. **Seven runnable reviewer editions, nine merged reviewer PRs and six passing main CI workflows** now make selected parts of that engineering independently inspectable.

## Start here

- [Outcome OS A](https://github.com/kpb-research/outcome-os-a-reviewer): correct a delegated fact, retire an old approval and produce the first editable Word file after restart. Start with the verified Node replay.
- [Buying decisions](https://github.com/kpb-research/buyer-constraints-reviewer): change one buyer requirement and see exactly which offer changes. Try a contradictory proposal in the browser.
- [SME cash timing](https://github.com/kpb-research/sme-cash-timing-reviewer): move one clearing date and change the production decision even when closing cash stays the same.

**[Product direction and engineering milestones](PRODUCT-DIRECTION.md)** · **[Current engineering status](ENGINEERING-STATUS.md)** · **[Receipt-driven workflow](WORKFLOW.md)**

## Engineering contribution in numbers

**70 open draft pull requests and nine merged public reviewer PRs** in the evening 26 December inventory across 18 repositories (71 open drafts in the earlier snapshot). The seven public source reviews are separate from the original private engineering products. The public PRs preserve real release milestones, not one PR per commit.

| Evidence of work | Observed |
| --- | ---: |
| Unique commit SHAs recovered (24 December audit, partial history) | **706** |
| Local commits with inspected diffs in that audit | **630** |
| Source-line additions in recovered history | **207,175** |
| Test-line additions in recovered history | **54,487** |
| Nonblank product source in selected frozen snapshots | **107,727** |
| Nonblank test lines in the same snapshots | **37,729** |
| Nonblank Markdown documentation in the same snapshots | **2,933** |
| Snapshot footprint (source, tests, Markdown) | **148,389** |
| Dashboard-reported generated LOC (partial, separate metric) | **10,043** |
| Work/Codex runs in a measured 29-day period | **3,652** |
| Astra runs within that period | **1,008** |
| Turns in an earlier nine-profile engineering sample (partial) | **2,017** |

The code counts describe recovered AI-assisted repositories, inspected historical additions and selected snapshots. My role is product direction, definition of success and critical steering; implementation and testing use AI coding agents. The snapshots exclude generated dependencies and overlapping donor implementations. Run and turn populations differ and must not be added. The December 16 inventory recorded 35 drafts; the live 26 December inventory supersedes it.

**My contribution:** I defined user outcomes and acceptance gates, corrected interpretations that changed those outcomes, and required verification against the files users actually receive. AI coding agents performed implementation and testing under this steering.

**Public release tracking:** [Project board](https://github.com/users/kpb-research/projects/1) · [Runnable reviewer editions milestone](https://github.com/kpb-research/showcase/milestone/1) · [First implementation task](https://github.com/kpb-research/showcase/issues/1) · [Draft release-plan PR](https://github.com/kpb-research/showcase/pull/2) · [Outcome OS reviewer](https://github.com/kpb-research/outcome-os-a-reviewer) · [Buying decisions reviewer](https://github.com/kpb-research/buyer-constraints-reviewer) · [Applicant cash reviewer](https://github.com/kpb-research/applicant-cash-reviewer) · [SME cash timing reviewer](https://github.com/kpb-research/sme-cash-timing-reviewer) · [Trading process reviewer](https://github.com/kpb-research/trading-process-reviewer) · [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer) · [Continuation receipt reviewer](https://github.com/kpb-research/continuation-receipt-reviewer)

## AI-assisted usage

**Approximately 26.1 billion reported lifetime Work/Codex profile tokens. Astra accounted for 94% of token usage in the measured model-attributed sample.**

Latest available profile snapshots through 26 December 2026, combined displayed totals, not deduplicated. A separate conservative reconciliation estimates around 21 billion Work/Codex tokens.

## Seven work samples

- [Outcome OS](cases/outcome-os.md): A request for information is not approval to apply a price.
- [PoC-1 · Buying decisions](cases/poc-1.md): A correction to one offer must not mutate the other offer or revive a stale revision.
- [PoC-2 · Credit preparation](cases/poc-2.md): A dossier is not ready if persistence failed.
- [PoC-3 · SME financing preparation](cases/poc-3.md): A reserve is not proof of funding in the required period, and cash on hand is not legal permission to use it.
- [PoC-5 · Trading evidence review](cases/poc-5.md): Keep corroboration, conflict and missing evidence distinct.
- [Quant Tear Sheet · Financial reconciliation](cases/quant-tear-sheet.md): Zero, a discrepancy and unknown require different conclusions.
- [Reviewer Web](cases/reviewer-web.md): A selected case and the first downloaded file must match.

[How to review these samples](REVIEW.md) · [Synthetic comparison vectors](synthetic-vectors.csv)

The executable source editions expose authentic, selected product machinery with reproducible fictional inputs. The full applications, private source history and independent receiver material remain in controlled custody. Each case explains the current acceptance boundary and the next engineering milestone.
