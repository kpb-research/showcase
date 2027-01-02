# Engineering contribution in Git — 1 January 2027

**10 runnable reviewer repositories · 30 merged product-review PRs · 10 exact release CI passes.**

The public history also records the work behind those releases: 217 distinct default-branch commit identities and 47 merged pull requests across 12 public repositories at the dated snapshot below. The original product development is broader; 1,072 unique recovered commit SHAs were recorded in the separate [engineering reconciliation](EVIDENCE-20270101.md). These are overlapping populations, not an additive contribution count.

I defined the economic problems and product decisions, directed the implementation, challenged failures, and set the acceptance boundaries. AI coding agents implemented and tested the software. The value of the history is what changed and how it was checked, not a claim of manually authored code or the number of commits alone.

## Public Git footprint

Snapshot: 1 January 2027, approximately 09:32 WIB. Each public repository's main history and all pull requests were read through GitHub's public API; commit SHAs were deduplicated across repositories. Showcase snapshot [`560ddf2`](https://github.com/kpb-research/showcase/commit/560ddf247d98fda2653d2dc0fb0c4fe609d206ea). This document's own commit and later changes are excluded.

| Public work | Main commits | All PRs | Merged PRs |
| --- | ---: | ---: | ---: |
| [Outcome OS A](https://github.com/kpb-research/outcome-os-a-reviewer) | 9 | 4 | 4 |
| [Value-based buying](https://github.com/kpb-research/buyer-constraints-reviewer) | 16 | 5 | 5 |
| [Applicant cash](https://github.com/kpb-research/applicant-cash-reviewer) | 15 | 3 | 3 |
| [SME cash timing](https://github.com/kpb-research/sme-cash-timing-reviewer) | 4 | 1 | 1 |
| [Trading process](https://github.com/kpb-research/trading-process-reviewer) | 6 | 2 | 2 |
| [Ledger reconciliation](https://github.com/kpb-research/ledger-reconciliation-reviewer) | 7 | 3 | 3 |
| [Decision Studio](https://github.com/kpb-research/decision-studio-reviewer) | 3 | 1 | 1 |
| [Continuation receipt](https://github.com/kpb-research/continuation-receipt-reviewer) | 5 | 2 | 2 |
| [Reviewer front door](https://github.com/kpb-research/reviewer-front-door) | 7 | 3 | 3 |
| [Integrated portfolio reviewer](https://github.com/kpb-research/portfolio-reviewer) | 14 | 6 | 6 |
| **Runnable reviewer subtotal** | **86** | **30** | **30** |
| [Showcase: evidence, tools and navigation](https://github.com/kpb-research/showcase) | 94 | 12 | 11 |
| [Public profile and project navigation](https://github.com/kpb-research/kpb-research) | 37 | 6 | 6 |
| **Total (12 public repositories)** | **217** | **48** | **47** |

One open draft PR; zero closed-unmerged PRs in this public snapshot. Main history includes merge commits and direct commits. PR totals are separate and not added to commits. [Exact product pins, release CI and scope](RELEASE-EVIDENCE.md). Git history and the accompanying evidence identify individual changes; no historical activity has been reconstructed for display.

## What materially changed after the 30 December release

The [actual Git comparison](https://github.com/kpb-research/showcase/compare/de19ed6ff2752fd9b432b240f36ce9531198ea4d...560ddf247d98fda2653d2dc0fb0c4fe609d206ea) shows **31 additional Showcase commits, zero behind, 56 changed files**. The ten public product pins remained unchanged. The following groups identify the actual additions, not 31 new products or PRs.

### Product logic and real outputs

| Commit | Change made inspectable |
| --- | --- |
| [ed66d613](https://github.com/kpb-research/showcase/commit/ed66d613e9ee065ca81a98f27ef93e6ec7dd0302) | Live API evidence: workshop rent correction reversed profit; buying source correction changed weighted capability ranking without another search. |
| [c195ec9c](https://github.com/kpb-research/showcase/commit/c195ec9c2e6b85a1820edb970be5f5551696c034) | Earlier Word, Excel and PowerPoint delivery with revision and approval evidence. |
| [dd6a2987](https://github.com/kpb-research/showcase/commit/dd6a29879aeb5a00febeccb6081c3734ac702b1c) | Trading regime mix, quantitative cohort cutoff and historical portable report evidence. |
| [5c7d2de0](https://github.com/kpb-research/showcase/commit/5c7d2de02c254ab18a6b56b95943bdf427d40698) | Buying controls: capability/price comparison, abstention, historical productivity break-even. |
| [2dac82e8](https://github.com/kpb-research/showcase/commit/2dac82e8b7850fa1b660310a8ff1209424b4249e) | Separate loan fee, actual payout and effective economic net; preserve other routes. |
| [36428122](https://github.com/kpb-research/showcase/commit/364281225c235fd8c89cffb00cc88ff079c38d49) | SME capacity and dated cash rights change finance feasibility without inventing receipts. |
| [a70f174e](https://github.com/kpb-research/showcase/commit/a70f174e48f6ff17d74ca524c319289e8884a0ff) | Portfolio fee correction creates a new report generation; unsupported NAV stays unknown. |
| [07d78d53](https://github.com/kpb-research/showcase/commit/07d78d531f19004cd1a74ddb7de83af051b2c173) | Local credit app and MCP replay: better affordability did not cure a funding gap. |

### Working tools, integration and independent verification

| Commit | Change made inspectable |
| --- | --- |
| [8c186c8b](https://github.com/kpb-research/showcase/commit/8c186c8b37c2ca1a1450e0258c6289a63bc0f0b3) | Publish bounded Phase Advisor and workflow receipt tools; navigation regressions. |
| [d9550f9](https://github.com/kpb-research/showcase/commit/d9550f9ff073ea5052ab8a74f3f5871ca9ae1fe7) | Original Bukti Kerja offline app and independent SME replay evidence. |
| [7015ae84](https://github.com/kpb-research/showcase/commit/7015ae84b1cf7156b5dba235db986db3663f49da) | Historical Codex app-server tool discovery, scoped authority, execution and replay. |
| [b70a0714](https://github.com/kpb-research/showcase/commit/b70a0714faf73bb203b3e6112b045f57d1d370d7) | Independent AO-08 correction, stale file denial, import and separate approvals. |
| [15ff8526](https://github.com/kpb-research/showcase/commit/15ff8526489e3eabc6973dcb776aadd9dac5be72) | Keep the independent AO-04 failure visible: ordinary clarification and no-change approval. |

### Efficiency, recovery, source integrity and stop-loss

| Commit | Change made inspectable |
| --- | --- |
| [f43929eb](https://github.com/kpb-research/showcase/commit/f43929ebaae2e2e20703a7e88fe94041d446fc91) | Measured long-horizon request reuse, bounded failure-to-repair evidence. |
| [fefc7773](https://github.com/kpb-research/showcase/commit/fefc77733b0a9d6333b7f06922d6e4d1a9ca55a7) | Paired offline allocation tests and scoped recorded API inventory. |
| [cef69212](https://github.com/kpb-research/showcase/commit/cef6921283ba27754a97f72221dd09cd9892b740) | Independent checker overturned a producer PASS; separate repair and readback. |
| [471c45b3](https://github.com/kpb-research/showcase/commit/471c45b399fb68993fc400b8d20934db38991b67) | August privacy gate held release despite a high aggregate pass count. |
| [cb1546ea](https://github.com/kpb-research/showcase/commit/cb1546ea8fd10f579b8b56fb022ee10306e9d366) | Isolated Outcome B donor, recovery evidence, no unproven integration. |
| [dbd0370e](https://github.com/kpb-research/showcase/commit/dbd0370e32b27caac0f682325732015a43e2577e) | Cross-seat source custody reconciliation and explicit unverified classifications. |
| [2932c0e6](https://github.com/kpb-research/showcase/commit/2932c0e683d1f64da2a2456ea84b79417a76b753) | Field Lab D02: freeze exact source membership before evaluation replay. |
| [ddfe50c7](https://github.com/kpb-research/showcase/commit/ddfe50c7e693292e6d0017cf5a76407f036b343a) | Field Lab D01: preserve message-body inputs as durable evidence. |

### Reviewer usability, reproducibility and transparent measurement

| Commit | Change made inspectable |
| --- | --- |
| [982688a8](https://github.com/kpb-research/showcase/commit/982688a823ea88009207ac484371b0cc14b79303) | Product-first reviewer entry, prior dated README retained. |
| [c4c2f593](https://github.com/kpb-research/showcase/commit/c4c2f593578147c67cc05663d713f51c6f5f4279) | Dated profile activity snapshot, not engineering quality metric. |
| [961bd8e3](https://github.com/kpb-research/showcase/commit/961bd8e35aa56de65810d53c443ed7814b166776) | Dated engineering reconciliation, skill and activity scope. |
| [9ae229a3](https://github.com/kpb-research/showcase/commit/9ae229a33fbe74f60511bfbe869628a9382494dc) | First-file and mobile UX, asynchronous regression and independent checks. |
| [78ef3bf8](https://github.com/kpb-research/showcase/commit/78ef3bf8e91f2433fe9f2c7a54e892082f864c9a) | Organize reader paths, preserve dated evidence and add changelog. |
| [e3e9eb00](https://github.com/kpb-research/showcase/commit/e3e9eb007b92352cc5580f8096cd02246d6e1a10) | Task-oriented engineering guide and chronology. |
| [0dcaff4a](https://github.com/kpb-research/showcase/commit/0dcaff4a7c0775681d0dff8013cec51c8ecd7fc3) | Setup and first-file walkthrough. |
| [be1c39dd](https://github.com/kpb-research/showcase/commit/be1c39dd6737cb7f5c2db10000637f76a31a8b64) | Pinned source/function map and standard reviewer feedback. |
| [3230cf50](https://github.com/kpb-research/showcase/commit/3230cf50a3c6855625cb785a07536613a8fda890) | Logical reading tree and scoped maintenance checklist. |
| [560ddf24](https://github.com/kpb-research/showcase/commit/560ddf247d98fda2653d2dc0fb0c4fe609d206ea) | Clarified recorded versus runnable example and integrated source pins. |

Start with the [five-minute review](REVIEW.md), then use the [engineering cases](ENGINEERING-CASE-NOTES.md), [detailed evidence](EVIDENCE-20270101.md) and [long-horizon observations](LONG-HORIZON-EVIDENCE.md). The recorded public changes and private historic evidence have distinct custody and acceptance boundaries. There is no claim of production deployment, human acceptance, or native integration where it was not demonstrated.


## 2 January 2027 — Separate the engineering and publication ledgers

**Dated readback: 2 January 2027, approximately 23:05 WIB, before this clarification.** The original 1 January 09:32 WIB public snapshot above is preserved, not overwritten. The Showcase revision is [`f4f516b`](https://github.com/kpb-research/showcase/commit/f4f516ba392afa34888554a0280a290a2e749320).

| Public scope | 1 Jan snapshot | 2 Jan readback |
| --- | ---: | ---: |
| Runnable reviewer repositories | 10 | 10 |
| Merged PRs in those repositories | 30 | 30 |
| Merged public profile/navigation PRs | 6 | 6 |
| Merged Showcase PRs | 11 | 93 |
| All public merged PRs | 47 | 129 |
| All public PRs (including open drafts) | 48 | 130 |
| Open public drafts | 1 | 1 |
| Distinct public default-branch commit identities | 217 | 402 |

The 2 January counts come from the twelve public repositories: GitHub PR results, and distinct Git objects reachable from their main branches. The same readback has 403 distinct commit identities across all public branch refs, including the one extra off-main object; that is a different metric. PRs and Git objects are not additive. The 130 merge objects reachable from main are not the same count as 129 merged PRs. Private draft PRs and recovered historical SHAs are excluded from these public counts.

**Evidence publication, not new product throughput.** The [comparison from PR #17 to PR #95](https://github.com/kpb-research/showcase/compare/2f94294...f4f516ba392afa34888554a0280a290a2e749320) contains 78 first-parent merges (PRs #18–95), 156 Git objects and changes to 15 Markdown files (+1,598/−12 lines). Reviewed historical records and separately dated private engineering checkpoints became visible in January, without modifying runnable public product code or release pins. These are publication dates, not retroactively assigned implementation dates, additional apps, or 78 independent new product runs. The original dates, observed changes and limitations remain in [History](HISTORY.md) and the [Changelog](CHANGELOG.md). The one open public draft is the [original release-gating roadmap](https://github.com/kpb-research/showcase/pull/2), not a new backlog created by the evidence work.

The implementation sprint took place across working sessions before the reviewer package was delivered. Preserving original source and receipts as workspaces closed took priority over publishing each experiment immediately. The later recovery and evidence reconciliation are deliberately visible as such. For future changes, Git evidence belongs with engineering: meaningful product changes receive scoped tests and release evidence; historical discoveries are grouped by subject and published only where they materially strengthen or correct the record. Prior branches and failed or held results are preserved until their provenance and disposition are established. Passing Showcase checks verifies its documented consistency, not independent acceptance of every product candidate; the [flagship blind failure](cases/outcome-os.md#2-january-2027--independent-blind-first-pass-fail) remains explicit.
