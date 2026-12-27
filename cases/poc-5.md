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

## Earlier public review exercise (specification only)

A synthetic statement lists fees of 11 units; its matched ledger shows 10 units. A second transaction has no matching statement.

**Expected:** First transaction: conflict, unexplained difference +1 (statement minus ledger). Second: unknown, not zero.

**Negative control:** Replace the first statement value with 10 and leave the second missing. Only the first classification changes.

**Evidence to inspect:** A source-linked reconciliation row for each transaction. No genuine trading or broker records are included.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
