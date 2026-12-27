# Kukuh Pujo Basuki | AI systems that turn decisions into verifiable work

I design AI-assisted products around the way people make real decisions. My background in trading and entrepreneurship informs the questions I ask: what should change when evidence changes, which facts must remain intact, and how can a person trust the final work?

I set the product and domain logic, challenge assumptions, steer implementation and define acceptance tests. AI coding agents implement and test the resulting systems. **Ten runnable reviewer repositories (nine standalone editions and one integrated harness), 23 merged reviewer PRs and all ten repositories with passing hosted CI on exact main revisions** now make selected parts of that engineering independently inspectable.

## Start here

- [Outcome OS A](https://github.com/kpb-research/outcome-os-a-reviewer): a delegated correction moves a print run from 148 of 140 prints to 133 of 140. Earlier approval retires; a fresh process exports the approved editable Word. Clone and run `node replay.cjs` (Node.js 24), or try the [current browser edition](https://github.com/kpb-research/outcome-os-a-reviewer/pull/2) with [hosted reproducibility CI](https://github.com/kpb-research/outcome-os-a-reviewer/pull/3).
- [Applicant cash](https://github.com/kpb-research/applicant-cash-reviewer): change a fee independently of recurring obligations. Funding can be short while monthly cash is sufficient, or the opposite. [PR #3](https://github.com/kpb-research/applicant-cash-reviewer/pull/3) adds six synthetic preparation routes, 46 tests and both sandboxed browser suites; funding sufficiency and monthly affordability can disagree.
- [Buying decisions](https://github.com/kpb-research/buyer-constraints-reviewer): change the selected offer's RAM minimum and hold a conflicting or withdrawn request without changing either row. [PR #5](https://github.com/kpb-research/buyer-constraints-reviewer/pull/5) adds delivered-cost correction, evidence conflict handling and cold-replay coverage; 63 tests and browser CI passed.
- [SME cash timing](https://github.com/kpb-research/sme-cash-timing-reviewer): move a customer receipt from September 29 to October 1. A Rp1.6m funding gap appears on September 30 while closing cash remains Rp12.9m; PLAN becomes DEFER. [Runnable exercise and passing CI](https://github.com/kpb-research/sme-cash-timing-reviewer/pull/1).
- [Reviewer front door](https://github.com/kpb-research/reviewer-front-door): correct a statement, approve and download the actual editable Word or JSON. The first-file journey dropped from three actions to two; the release was rechecked in mobile-width Chrome and [hosted browser CI](https://github.com/kpb-research/reviewer-front-door/pull/2).
- [Trading process](https://github.com/kpb-research/trading-process-reviewer): lock a risk judgment before revealing the payoff. Try a profitable limit breach, a loss despite a valid process, and a missing-fill case. [PR #2](https://github.com/kpb-research/trading-process-reviewer/pull/2) accepts your own fictional timeline with staged evidence, 24 tests and independent synthetic replay.

The [integrated portfolio reviewer](https://github.com/kpb-research/portfolio-reviewer/pull/3) connects eight runnable public exercises across ten exact source pins, including ledger replay and buying/applicant editions from the integration checkpoint. Its hosted CI verifies the pinned snapshot. Newer standalone releases can be exercised directly; their integration is a separate step. The [earlier seven-exercise edition](https://github.com/kpb-research/portfolio-reviewer/pull/1) retains its original reproducible evidence. Start with the direct editions above or use the integrated reviewer to compare journeys.

**[10/10 green public main branches and exact release evidence](RELEASE-EVIDENCE.md)** · **[Product direction and engineering milestones](PRODUCT-DIRECTION.md)** · **[Current engineering status](ENGINEERING-STATUS.md)** · **[Receipt-driven workflow](WORKFLOW.md)**

## Seven work samples

- [Outcome OS](cases/outcome-os.md): A question leaves a decision open; explicit approval binds the price and the final work.
- [PoC-1 · Buying decisions](cases/poc-1.md): Correct the selected offer while preserving the other offer and current revision.
- [PoC-2 · Credit preparation](cases/poc-2.md): Readiness requires a saved, reopenable dossier.
- [PoC-3 · SME financing preparation](cases/poc-3.md): Test funding at the required date and keep permitted use of cash separate.
- [PoC-5 · Trading evidence review](cases/poc-5.md): Keep corroboration, conflict and missing evidence distinct.
- [Quant Tear Sheet · Financial reconciliation](cases/quant-tear-sheet.md): Zero, a discrepancy and unknown require different conclusions.
- [Reviewer Web](cases/reviewer-web.md): A selected case and the first downloaded file must match.

[How to review these samples](REVIEW.md) · [Synthetic comparison vectors](synthetic-vectors.csv)

The executable source editions expose authentic, selected product machinery with reproducible fictional inputs. The full applications, private source history and independent receiver material remain in controlled custody. Each case explains the current acceptance boundary and the next engineering milestone.

## Engineering contribution in numbers

**70 open draft pull requests** in the 26 December evening inventory across 18 repositories (71 in the earlier snapshot); **23 public reviewer PRs** have now merged. The ten public reviewer repositories preserve real release milestones with reproducible tests and scoped receiver summaries. The original private product engineering remains a separate track.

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

**Public release tracking:** [Project board](https://github.com/users/kpb-research/projects/1) · [Runnable reviewer editions milestone](https://github.com/kpb-research/showcase/milestone/1) · [First implementation task](https://github.com/kpb-research/showcase/issues/1) · [Draft release-plan PR](https://github.com/kpb-research/showcase/pull/2) · [Outcome OS reviewer](https://github.com/kpb-research/outcome-os-a-reviewer) · [Buying decisions reviewer](https://github.com/kpb-research/buyer-constraints-reviewer) · [Applicant cash reviewer](https://github.com/kpb-research/applicant-cash-reviewer) · [SME cash timing reviewer](https://github.com/kpb-research/sme-cash-timing-reviewer) · [Trading process reviewer](https://github.com/kpb-research/trading-process-reviewer) · [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer) · [Continuation receipt reviewer](https://github.com/kpb-research/continuation-receipt-reviewer) · [Ledger reconciliation reviewer](https://github.com/kpb-research/ledger-reconciliation-reviewer) · [Integrated portfolio reviewer](https://github.com/kpb-research/portfolio-reviewer) · [Reviewer front door](https://github.com/kpb-research/reviewer-front-door)

## AI-assisted usage

**26.1 billion combined displayed profile tokens** through 26 December 2026, including overlapping snapshots. A separate conservative reconciliation estimates around **21 billion Work/Codex tokens**. Astra accounts for 94% in the measured model-attributed sample. These are different measurement scopes.
