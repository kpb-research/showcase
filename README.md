# Kukuh Pujo Basuki | AI systems that finish the job

I design and evaluate AI workflows around one question: **does the final artifact reflect the user's actual decision, even after a correction or restart?** I separate my decision about what the system should do from the evidence of what it did.

**Start with [Outcome OS](cases/outcome-os.md)** for a scoped independent correction-and-release review, including an unresolved semantic acceptance limit. Then read [PoC-3](cases/poc-3.md) for a conditional cash-timing decision and [Reviewer Web](cases/reviewer-web.md) for an earlier failure in which a convincing interface yielded the wrong first download.

**[Latest engineering status across all seven lanes](ENGINEERING-STATUS.md)** · **[Receipt-driven engineering workflow](WORKFLOW.md)**

## Engineering contribution in numbers (historical snapshot)

Snapshot: **16 December 2026, 11:09 WIB**, before this README update. These are repository activity counts, not counts of released products or accepted results.

| Measure | Observed |
| --- | ---: |
| Portfolio workstreams | **7** |
| GitHub repositories in scope | **10** (9 private work repositories, 1 public Showcase) |
| Pull requests | **35** (all open drafts; 0 merged) |
| Pull requests opened in the preceding 7 days | **13** |
| Draft PRs with one commit | **23** |
| Draft PRs changing one file | **17** |
| Commits visible on default branches | **13** |
| Commit entries across draft PRs | **69** (can include repeats across PRs) |
| GitHub issues | **1** (PRs excluded) |

The seven workstreams are portfolio lanes, not a count of GitHub Projects boards. Commits that exist only in local workspaces or private recovery packages are not counted. Commit entries across PRs are not unique commits and should not be added to the default-branch count.

**My contribution:** I defined the user outcomes and acceptance criteria, corrected interpretations that changed those outcomes, and required checks against the files users actually receive. Examples include requiring fresh approval after a material correction, refusing to mark an unsaved dossier ready, and checking that the first download matches the selected revision. I directed the work with AI-assisted implementation and testing.

## AI-assisted usage

**Approximately 25 billion tokens of recorded AI activity, including an estimated 21 billion Work/Codex tokens. Astra accounted for 94% of token usage in the measured model-attributed sample.**

December 26, 2026 reconciliation of dated usage snapshots; not a synchronized meter, new-reasoning token count, or paid bill. Earlier December 16 snapshot: about 15.1 billion reported tokens, not deduplicated.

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
