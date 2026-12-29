# Public reviewer release evidence

Snapshot: **28 December 2026 WIB**. All ten public reviewer repositories had a successful hosted GitHub Actions push workflow on the exact main revision below. The 24 merged reviewer PRs exclude Showcase documentation and private branches. They are milestones, not 24 independent products.

| Reviewer repository | Exact main | Merged reviewer PRs | Hosted main CI |
| --- | --- | ---: | --- |
| [outcome-os-a-reviewer](https://github.com/kpb-research/outcome-os-a-reviewer) | [`2c71b591ef16`](https://github.com/kpb-research/outcome-os-a-reviewer/commit/2c71b591ef1683b299934b2e84e45a4e52477535) | 3 | [PASS](https://github.com/kpb-research/outcome-os-a-reviewer/actions/runs/52124200082) |
| [applicant-cash-reviewer](https://github.com/kpb-research/applicant-cash-reviewer) | [`520a9eec0004`](https://github.com/kpb-research/applicant-cash-reviewer/commit/520a9eec000475279990ff29e3695ace2509f9fb) | 3 | [PASS](https://github.com/kpb-research/applicant-cash-reviewer/actions/runs/52125451907) |
| [buyer-constraints-reviewer](https://github.com/kpb-research/buyer-constraints-reviewer) | [`a60e306dd715`](https://github.com/kpb-research/buyer-constraints-reviewer/commit/a60e306dd715bb038a0c7d984c5153ee7d7a6614) | 5 | [PASS](https://github.com/kpb-research/buyer-constraints-reviewer/actions/runs/52124308043) |
| [sme-cash-timing-reviewer](https://github.com/kpb-research/sme-cash-timing-reviewer) | [`f704080d7092`](https://github.com/kpb-research/sme-cash-timing-reviewer/commit/f704080d7092ff0f7a023df4069a03c0ba141ebb) | 1 | [PASS](https://github.com/kpb-research/sme-cash-timing-reviewer/actions/runs/51879356458) |
| [reviewer-front-door](https://github.com/kpb-research/reviewer-front-door) | [`b25d2b713efd`](https://github.com/kpb-research/reviewer-front-door/commit/b25d2b713efd1895b8d83cccb5e3629cf5117654) | 2 | [PASS](https://github.com/kpb-research/reviewer-front-door/actions/runs/52124230799) |
| [trading-process-reviewer](https://github.com/kpb-research/trading-process-reviewer) | [`643f9683579b`](https://github.com/kpb-research/trading-process-reviewer/commit/643f9683579ba4a9837cdac092635837a34bb572) | 2 | [PASS](https://github.com/kpb-research/trading-process-reviewer/actions/runs/52133734298) |
| [portfolio-reviewer](https://github.com/kpb-research/portfolio-reviewer) | [`c31386c60b93`](https://github.com/kpb-research/portfolio-reviewer/commit/c31386c60b93a615cfc5b4fcf93e09535bbf46bb) | 4 | [PASS](https://github.com/kpb-research/portfolio-reviewer/actions/runs/52162637828) |
| [ledger-reconciliation-reviewer](https://github.com/kpb-research/ledger-reconciliation-reviewer) | [`372ccd45faf7`](https://github.com/kpb-research/ledger-reconciliation-reviewer/commit/372ccd45faf7de1124b536b6847324be05022ba4) | 2 | [PASS](https://github.com/kpb-research/ledger-reconciliation-reviewer/actions/runs/52124214889) |
| [decision-studio-reviewer](https://github.com/kpb-research/decision-studio-reviewer) | [`a9332d27fea0`](https://github.com/kpb-research/decision-studio-reviewer/commit/a9332d27fea0f34ad369442986d23edd08aa09ab) | 1 | [PASS](https://github.com/kpb-research/decision-studio-reviewer/actions/runs/51886586571) |
| [continuation-receipt-reviewer](https://github.com/kpb-research/continuation-receipt-reviewer) | [`0ff1ef61c1cf`](https://github.com/kpb-research/continuation-receipt-reviewer/commit/0ff1ef61c1cf9d433b237b8fa453e02a43176254) | 1 | [PASS](https://github.com/kpb-research/continuation-receipt-reviewer/actions/runs/51886496612) |

## Release policy

For new public reviewer updates, the release gate requires a passing hosted CI run on the exact PR head, a verified target and unchanged expected head at merge, followed by readback of the merged main tree and a passing main workflow. The eight latest reviewer PRs followed this gate. No historical claim is made that every earlier PR had a CI workflow configured. The CI runs prove only their documented synthetic tests, not live product, native integration or human acceptance.

[Machine-readable snapshot](RELEASES-20261228.json) · [Portfolio overview](README.md)
