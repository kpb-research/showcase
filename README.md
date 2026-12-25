# Kukuh Pujo Basuki | AI systems that finish the job

I design and evaluate AI workflows around one question: **does the final artifact reflect the user's actual decision, even after a correction or restart?** I separate my decision about what the system should do from the evidence of what it did.

**Start with [Outcome OS](cases/outcome-os.md)** for a scoped independent correction-and-release review, including an unresolved semantic acceptance limit. Then read [PoC-3](cases/poc-3.md) for a conditional cash-timing decision and [Reviewer Web](cases/reviewer-web.md) for an earlier failure in which a convincing interface yielded the wrong first download.

**[Latest engineering status across all seven lanes](ENGINEERING-STATUS.md)** · **[Receipt-driven engineering workflow](WORKFLOW.md)**

## Engineering contribution in numbers

**71 open draft pull requests** across the portfolio, including two public review PRs; none merged in the observed inventory (26 December 2026). These are proposed changes, not 70 released products.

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

The code counts describe AI-assisted repositories and inspected historical additions, not lines personally typed by me or an exhaustive current code count. The snapshots exclude generated dependencies and overlapping donor implementations. Run and turn populations differ and must not be added. The December 16 inventory recorded 35 drafts; the live 26 December inventory supersedes it.

**My contribution:** I defined user outcomes and acceptance gates, corrected interpretations that changed those outcomes, and required verification against the files users actually receive. AI coding agents performed implementation and testing under this steering.

**Public release tracking:** [Project board](https://github.com/users/kpb-research/projects/1) · [Runnable reviewer editions milestone](https://github.com/kpb-research/showcase/milestone/1) · [First implementation task](https://github.com/kpb-research/showcase/issues/1) · [Draft release-plan PR](https://github.com/kpb-research/showcase/pull/2) · [Runnable source review](https://github.com/kpb-research/buyer-constraints-reviewer) · [Source provenance PR](https://github.com/kpb-research/buyer-constraints-reviewer/pull/1)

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

These are evidence summaries and review exercises, not live product access. Private source, revision history, source records, and internal links are excluded.
