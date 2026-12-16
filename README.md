# Kukuh Pujo Basuki | AI systems that finish the job

I design and evaluate AI workflows around one question: **does the final artifact reflect the user's actual decision, even after a correction or restart?** I separate my decision about what the system should do from the evidence of what it did.

**Start with [Outcome OS](cases/outcome-os.md)** for an independently checked historical example: a question did not approve a price, and an explicit approval was reflected in the downloadable result. Then read [Reviewer Web](cases/reviewer-web.md) for the opposite kind of result: the interface looked right but the first download contained the wrong case.

**[Latest engineering status across all seven lanes](ENGINEERING-STATUS.md)**

## Engineering contribution in numbers

Snapshot: **16 December 2026, 11:09 WIB**, before this README update. These are repository activity counts, not counts of people, released products, or accepted results.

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

**My contribution:** I defined the user outcomes and acceptance criteria, corrected interpretations that changed those outcomes, and required checks against the files users actually receive. Examples include requiring fresh approval after a material correction, refusing to mark an unsaved dossier ready, and checking that the first download matches the selected revision. I directed the work with AI-assisted implementation and testing; the figures do not represent a team of human contributors.

## AI-assisted usage

| Scope | Period | Tokens shown |
| --- | --- | ---: |
| 12 of 14 profiles with weekly totals listed | 7–13 December 2026 (profile calendar week) | **3.25 billion** |
| 14 profiles operated by one person | Lifetime figures displayed on 16 December 2026, summed across profiles | **About 15.1 billion** |
| One profile included in the lifetime sum above | Lifetime as displayed on 16 December 2026 | **6.1 billion** |

The weekly figure sums the profile totals listed for that period in a private recap. Profiles without a weekly total are excluded, not counted as zero. Profile sums are not counts of unique tokens: some profile histories may overlap, and cache treatment is not specified. The lifetime figures and weekly figure cover different periods and should not be added together. Token volume describes usage, not engineering quality or shipped work.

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
