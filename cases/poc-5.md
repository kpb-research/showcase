# PoC-5 · Trading evidence review

**Decision rule:** Keep corroboration, conflict and missing evidence distinct.

## What was observed privately

Private synthetic work examines conflicts and source revisions. No claim is made about real trading performance or live execution.

## 26 December 2026 · Scoped engineering update

The frozen local synthetic inspector distinguishes evidence available at entry, subsequent observations, executed decisions, risk usage and eventual profit or loss. A profitable outcome does not erase a breach of the prior risk budget. The technical review was conducted after decisions were locked. The underlying test cases and their outcomes are withheld here to preserve independent evaluation. No real execution, human acceptance or investment edge is established.

## Public review exercise

A synthetic statement lists fees of 11 units; its matched ledger shows 10 units. A second transaction has no matching statement.

**Expected:** First transaction: conflict, unexplained difference +1 (statement minus ledger). Second: unknown, not zero.

**Negative control:** Replace the first statement value with 10 and leave the second missing. Only the first classification changes.

**Evidence to inspect:** A source-linked reconciliation row for each transaction. No genuine trading or broker records are included.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
