# Product engineering case notes

A passing test matters when it guards a useful result. These are selected, recorded cases from 26–28 December 2026, linking a concrete failure to the correction or remaining blocker. Start with the [runnable reviewer](REVIEW.md); the notes below explain the engineering behind it.

## First-file correctness and mobile usability

[Run the reviewer front door](https://github.com/kpb-research/reviewer-front-door/tree/162b91f3a260d91fd93d077c983cbe8e575eb6f2).

A late verification update moved the case selector during a stationary pointer press. The first JSON contained the wrong case. Later investigation found a stale grant, failed-save state and held-Enter path that could trigger an unrequested file.

The writer kept the calculation intact, kept controls mounted, invalidated outdated responses and approval, and required storage readback before producing a file. Independent browser checks compared baseline and successor on locked tasks.

| Observed measure | Before | After |
| --- | ---: | ---: |
| First Word or JSON | 3 activations | 2 activations |
| Both files, same revision | 4 activations | 3 activations |
| Decision top at 390 × 844 | 857 px | 527 px |
| Approval action top at 390 × 844 | 1127 px | 702 px |
| Locked-tab message top at 390 × 844 | 1125 px | 66 px |
| Visible focused Word button | 15 of 48 px | 54 of 54 px |
| Unrequested Word files in the producer held-Enter check | 2 | 0 |

The independent UX reviewer matched 12 Word/JSON pairs, including edits and reload. A separate integrity reviewer matched 12 pairs, including two unchanged after restart. These observations overlap with the previously reported suite; do not add them. At 320 × 640, the primary action still began just below the fold. Counts exclude typing and scrolling; human task time and formal accessibility conformance were not measured.

Both runtime files from the verified historical two-file archive were re-read and matched the pinned public tree byte for byte on 1 January.

## Integrated review: an asynchronous regression

[Run the eight-exercise reviewer](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345).

An earlier local Integration Leap candidate lost its Recent chooser when an outdated asynchronous replay completed during keyboard selection. No stale file escaped. An independent review reproduced the defect. The writer invalidated older responses as soon as the chooser opened; even reverse-order replies then retained the intended selection. The selected first downloads and approved Word reopened byte-identically after restart.

The historical receipt records 41 regression tests, 57 reverse-order reopens, 204 expectations, 81 retained-value comparisons and 103 upstream tests. Four browser widths × eight journeys produced 32 matching primary file pairs and 32 matching portable record pairs. Twelve additional corrupted copies were refused. These are overlapping observations on one historical candidate, not new tests or a claim about the later public tree.

## Keep independent judgments separate

| Exercise | Recorded independent observation | Scope |
| --- | --- | --- |
| [Trading process](https://github.com/kpb-research/trading-process-reviewer/tree/643f9683579ba4a9837cdac092635837a34bb572) | A future observation was refused. Correcting the size cap changed only the risk breach, not the unsupported action or payoff. No fill and no position stayed distinct; four reports replayed byte-exact. | Earlier synthetic CLI receiver and subsequent source custody; browser not tested there. |
| [Applicant preparation](https://github.com/kpb-research/applicant-cash-reviewer/tree/520a9eec000475279990ff29e3695ace2509f9fb) | A cash correction changed funding sufficiency while recurring affordability stayed unchanged. A route counterfactual retained the original filing and did not infer issuer approval. CLI and HTTP bytes reopened exactly; seven CLI and two HTTP refusal controls passed. | Earlier synthetic receiver; independent browser and lender acceptance not established. |

The independent expectations were locked before candidate inspection. Original holdout inputs and expected outputs remain private; the linked public successors use their own runnable synthetic exercises.

## Outcome OS: diagnose the layer before spending again

Ordinary-feasibility language could reach a correct calculation only with manual intervention. On an earlier semantic handoff, the independent receiver exercised 21 of 28 distinct turns; seven remained unreachable. A subsequent admission change let three complete documents and two follow-ups reach the offline proposer, but only one document passed verification and both follow-ups stopped before preview.

A valid single-field amendment and one pointing at the wrong property were both refused with HTTP 422 before preview or mutation. This is a host discrimination failure, not successful recognition of the invalid request. A targeted producer repair still failed independent retest.

The initial live pilot stopped before provider calls until its input budget could be verified. One separately authorized external generation then completed and selected the relevant evidence, but the element names exceeded the host's exact literal-span contract. Local replay returned HTTP 422, with zero durable records and exports. The three remaining dependent operations were not run.

The lesson is to reference host-issued evidence spans, distinguish valid refused proposals from unsupported ones, and keep approval and deterministic calculation outside model discretion. That single generation and its $0.023632 usage-derived estimate are already included in the [recorded API inventory](LONG-HORIZON-EVIDENCE.md#recorded-api-pilot-inventory). The successful later workshop example is separate. This is a diagnosis, not a claim of repaired broad semantic or native acceptance.

---

[Engineering status](ENGINEERING-STATUS.md) · [Long-horizon evidence](LONG-HORIZON-EVIDENCE.md) · [Contribution map](CONTRIBUTIONS.md)

The detailed historical receipts remain in controlled custody. This document does not redistribute private source, independent test oracles, account identifiers or raw prompts. No new execution, provider spend, or deployment is claimed.
