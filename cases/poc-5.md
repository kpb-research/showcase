# PoC-5 · Trading evidence review

**Decision rule:** Keep corroboration, conflict and missing evidence distinct.

## What was observed privately

Private synthetic work examines conflicts and source revisions. No claim is made about real trading performance or live execution.

## 26 December 2026 · Scoped engineering update

The frozen local synthetic inspector distinguishes evidence available at entry, subsequent observations, executed decisions, risk usage and eventual profit or loss. A profitable outcome does not erase a breach of the prior risk budget. The technical review was conducted after decisions were locked. The underlying test cases and their outcomes are withheld here to preserve independent evaluation. No real execution, human acceptance or investment edge is established.

## Runnable source reviewer

[Open the trading process reviewer](https://github.com/kpb-research/trading-process-reviewer). It uses original manual evaluator functions plus a new English adapter. Lock a decision and risk assessment before revealing the simulated closing fill. Rill breaches the risk limit yet earns 210 synthetic cents; Slate stays within the rules yet loses 80; Cinder has no closing fill and remains UNKNOWN. Changing only the unit cap from 5 to 7 changes the risk verdict while payoff stays +210 cents. The release has 14 passing focused tests and deterministic replay; the original producer reported 81/81 stage records matching the frozen verifier. This is a local synthetic workflow, not evidence of investment edge or real execution.

## 27 December · Reviewer-authored timelines

[Merged PR #2](https://github.com/kpb-research/trading-process-reviewer/pull/2) admits new fictional price/context timelines in stages. Separate reading, proposed action and size before revealing the closing fill. Late context is unavailable before its knowledge tick, and a missing fill stays UNKNOWN. 24 tests, exact replay and an independent fresh synthetic CLI receiver passed. The original evaluator/helper files remain byte-identical. [Hosted main CI](https://github.com/kpb-research/trading-process-reviewer/actions/runs/52133734298) passed checksum, deterministic and packaged desktop/mobile browser tests. No real execution or trading skill claim.

## 31 December 2026 · Regime attribution: identical standardized PF can conceal opposing changes

The private frozen research checkpoint `5995acf` adds source-bound regime comparison and revision history. Additional original synthetic exports were reconciled on 2 January 2027; this is archival arithmetic verification, not a new trading run. The fixed-mix measure weights mean gains and mean absolute losses separately before dividing, rather than averaging two profit factors.

| Synthetic comparison | Cohort A | Cohort B |
| --- | ---: | ---: |
| H/L observation counts | 8 / 2 | 2 / 8 |
| Raw profit factor | 3/2 | 461/600 |
| H regime PF | 2 | 339/200 |
| L regime PF | 1/2 | 261/400 |
| Fixed equal-weight gain/loss PF | 1 | 1 |

A standardized score of 1 in both cohorts hides an H deterioration and L improvement. Reporting only the fixed metric would miss the opposing movements. The engine retains both attribution sequences because a ratio is path-dependent:

| Order | Intermediate PF | Mix contribution | Within-regime contribution | Total change |
| --- | ---: | ---: | ---: | ---: |
| Mix first | 2/3 | −5/6 | +61/600 | −439/600 |
| Within first | 539/400 | −139/240 | −61/400 | −439/600 |

The sum equals the same change in raw PF, but the components differ with the choice of counterfactual. This is arithmetic decomposition, not causal attribution or proof that an economic edge changed. An independent fraction readback of the archived observed rows reproduced both bridges and both totals.

**Source revision and cutoff controls.** In another recorded cohort, changing only one row's gain from 315 to 405 synthetic cents creates revision 2; raw B PF changes from 14/23 to 59/92 and fixed B PF from 1 to 35/32. The entire A comparison and B's L regime remain identical. The child retains the exact SHA-256 of the parent file. A late observation one millisecond after the cutoff or a missing observation withholds L, pooled and fixed PF; an unaffected H value (or its zero-loss status) remains visible. The system does not substitute a different regime weight to make an answer appear complete.

Producer browser/restart evidence and 54 scoped regression tests were already recorded for the same private candidate. These added numerical witnesses do not increase that denominator. They demonstrate controlled synthetic ratio analysis and source preservation, not predictive performance, real fills or live investment advice. The public trading reviewer release remains separate.

## Earlier public review exercise (specification only)

A synthetic statement lists fees of 11 units; its matched ledger shows 10 units. A second transaction has no matching statement.

**Expected:** First transaction: conflict, unexplained difference +1 (statement minus ledger). Second: unknown, not zero.

**Negative control:** Replace the first statement value with 10 and leave the second missing. Only the first classification changes.

**Evidence to inspect:** A source-linked reconciliation row for each transaction. No genuine trading or broker records are included.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
