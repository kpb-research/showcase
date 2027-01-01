# Public reviewer release evidence

Snapshot: **30 December 2026 WIB**. All ten public reviewer repositories have a successful hosted GitHub Actions push workflow on the exact main revision below. The 30 merged reviewer PRs exclude Showcase documentation and private branches. They represent real release milestones, not independent products.

| Reviewer repository | Exact main | Merged reviewer PRs | Hosted main CI |
| --- | --- | ---: | --- |
| [outcome-os-a-reviewer](https://github.com/kpb-research/outcome-os-a-reviewer) | [`bc4e5df99b6f`](https://github.com/kpb-research/outcome-os-a-reviewer/commit/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b) | 4 | [PASS](https://github.com/kpb-research/outcome-os-a-reviewer/actions/runs/52636106481) |
| [applicant-cash-reviewer](https://github.com/kpb-research/applicant-cash-reviewer) | [`520a9eec0004`](https://github.com/kpb-research/applicant-cash-reviewer/commit/520a9eec000475279990ff29e3695ace2509f9fb) | 3 | [PASS](https://github.com/kpb-research/applicant-cash-reviewer/actions/runs/52125451907) |
| [buyer-constraints-reviewer](https://github.com/kpb-research/buyer-constraints-reviewer) | [`a60e306dd715`](https://github.com/kpb-research/buyer-constraints-reviewer/commit/a60e306dd715bb038a0c7d984c5153ee7d7a6614) | 5 | [PASS](https://github.com/kpb-research/buyer-constraints-reviewer/actions/runs/52124308043) |
| [sme-cash-timing-reviewer](https://github.com/kpb-research/sme-cash-timing-reviewer) | [`f704080d7092`](https://github.com/kpb-research/sme-cash-timing-reviewer/commit/f704080d7092ff0f7a023df4069a03c0ba141ebb) | 1 | [PASS](https://github.com/kpb-research/sme-cash-timing-reviewer/actions/runs/51879356458) |
| [reviewer-front-door](https://github.com/kpb-research/reviewer-front-door) | [`162b91f3a260`](https://github.com/kpb-research/reviewer-front-door/commit/162b91f3a260d91fd93d077c983cbe8e575eb6f2) | 3 | [PASS](https://github.com/kpb-research/reviewer-front-door/actions/runs/52636385213) |
| [trading-process-reviewer](https://github.com/kpb-research/trading-process-reviewer) | [`643f9683579b`](https://github.com/kpb-research/trading-process-reviewer/commit/643f9683579ba4a9837cdac092635837a34bb572) | 2 | [PASS](https://github.com/kpb-research/trading-process-reviewer/actions/runs/52133734298) |
| [portfolio-reviewer](https://github.com/kpb-research/portfolio-reviewer) | [`ff25fd773b0a`](https://github.com/kpb-research/portfolio-reviewer/commit/ff25fd773b0af1c08ef6966166bed097d1801345) | 6 | [PASS](https://github.com/kpb-research/portfolio-reviewer/actions/runs/52636866316) |
| [ledger-reconciliation-reviewer](https://github.com/kpb-research/ledger-reconciliation-reviewer) | [`48c5e621a3a2`](https://github.com/kpb-research/ledger-reconciliation-reviewer/commit/48c5e621a3a24ea609f6e698d6e02cdc23507c49) | 3 | [PASS](https://github.com/kpb-research/ledger-reconciliation-reviewer/actions/runs/52636134284) |
| [decision-studio-reviewer](https://github.com/kpb-research/decision-studio-reviewer) | [`a9332d27fea0`](https://github.com/kpb-research/decision-studio-reviewer/commit/a9332d27fea0f34ad369442986d23edd08aa09ab) | 1 | [PASS](https://github.com/kpb-research/decision-studio-reviewer/actions/runs/51886586571) |
| [continuation-receipt-reviewer](https://github.com/kpb-research/continuation-receipt-reviewer) | [`848b472f79b9`](https://github.com/kpb-research/continuation-receipt-reviewer/commit/848b472f79b967087c010a4a3cfe2c1509abbee8) | 2 | [PASS](https://github.com/kpb-research/continuation-receipt-reviewer/actions/runs/52636121789) |

## What the hosted checks establish

The workflow definitions at the exact released revisions are public. The PASS column above means those configured checks completed successfully on the pinned main commit; it is not a claim that every historical PR had a successful hosted check before merge, or that every real-world input has been covered.

| Reviewer | Pinned workflow | Scope of the configured check |
| --- | --- | --- |
| Outcome OS A | [Reproducibility](https://github.com/kpb-research/outcome-os-a-reviewer/blob/bc4e5df99b6f2328a9452c62b5414e275fdfcb8b/.github/workflows/reproducibility.yml) | Exact inventory, count-boundary replay, newly approved Word, fresh reopen, tamper refusal and unchanged tracked files. |
| Applicant cash | [Reviewer checks](https://github.com/kpb-research/applicant-cash-reviewer/blob/520a9eec000475279990ff29e3695ace2509f9fb/.github/workflows/reviewer-checks.yml) | Integrity and deterministic cash controls; browser correction, missing input, stale response and restart checks. |
| Buying decisions | [Reviewer checks](https://github.com/kpb-research/buyer-constraints-reviewer/blob/a60e306dd715bb038a0c7d984c5153ee7d7a6614/.github/workflows/reviewer-checks.yml) | Evidence boundaries, cost and capability controls; browser interactions, signed replay and independent offer state. |
| SME cash timing | [Reviewer checks](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/f704080d7092ff0f7a023df4069a03c0ba141ebb/.github/workflows/reviewer-checks.yml) | Source integrity, deterministic cash ordering and refusal controls, local browser journey. |
| Reviewer front door | [Reviewer checks](https://github.com/kpb-research/reviewer-front-door/blob/162b91f3a260d91fd93d077c983cbe8e575eb6f2/.github/workflows/reviewer-checks.yml) | Source inventory, launcher and offline browser; first Word/JSON, approval revision, restart and revocation. |
| Trading process | [Synthetic execution reviewer](https://github.com/kpb-research/trading-process-reviewer/blob/643f9683579ba4a9837cdac092635837a34bb572/.github/workflows/review.yml) | Timeline and risk controls, desktop and mobile exercises; decision versus payoff and exact replay. |
| Integrated portfolio reviewer | [Reproducibility](https://github.com/kpb-research/portfolio-reviewer/blob/ff25fd773b0af1c08ef6966166bed097d1801345/.github/workflows/reproducibility.yml) | Fetch ten exact source trees from scratch; verify eight exercises, release inventory, first Word and browser/server restart. |
| Ledger reconciliation | [Reproducibility](https://github.com/kpb-research/ledger-reconciliation-reviewer/blob/48c5e621a3a24ea609f6e698d6e02cdc23507c49/.github/workflows/reproducibility.yml) | Ledger tests and refusal controls, byte-identical rebuilt ZIP, separate fictional tear-sheet tests. |
| Decision Studio | [Portable studio checks](https://github.com/kpb-research/decision-studio-reviewer/blob/a9332d27fea0f34ad369442986d23edd08aa09ab/.github/workflows/review.yml) | Integrity, economic comparison and local browser correction, reopen and incomplete-input handling. |
| Continuation receipt | [Receipt proposal checks](https://github.com/kpb-research/continuation-receipt-reviewer/blob/848b472f79b967087c010a4a3cfe2c1509abbee8/.github/workflows/review.yml) | Integrity, guarded receipt updates, CLI behavior and field-lab exhibit checks. |

For the underlying functions and test files, see [Source map](SOURCE-MAP.md). The [review guide](REVIEW.md) explains how to inspect the actual decision or first file. Live API, independent review, human usability and production acceptance remain separate evidence levels.

## Release policy

The six successor PRs preserved the cleared candidate trees in public commits without publishing original local author metadata. Cases and Quick Launch were independently checked and then tested together before merge. The final integrated main passed as well. The original portable reviewer kit retains its tested component source tree pins; this combined public tree is a separately verified successor. The checks prove their documented synthetic tests, not hosted app operation, native integration or human acceptance. Earlier release checkpoints remain dated rather than overwritten.

[Machine-readable snapshot](RELEASES.json) · [28 December baseline](RELEASE-EVIDENCE-20261228.md) · [Portfolio overview](README.md)
