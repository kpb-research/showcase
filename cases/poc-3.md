# PoC-3 · SME financing preparation

**Decision rule:** A reserve is not proof of funding in the required period, and cash on hand is not legal permission to use it.

## What was observed privately

Private local synthetic work exercises this distinction and exported dossiers. Live private review and lender validation are not established.

## 26 December 2026 · Scoped engineering update

Private local review of a fictional order showed that changing when the customer's payment clears can reverse a conditional production decision, even when closing cash is unchanged. The other recorded facts remained unchanged. The favourable decision depends on payment clearing before the debit and on permitted use of funds. This is applicant-side preparation, not a credit approval, live lender integration or human acceptance.

## Runnable public source edition

[SME cash timing reviewer](https://github.com/kpb-research/sme-cash-timing-reviewer) · [Engineering lineage](https://github.com/kpb-research/sme-cash-timing-reviewer/blob/main/PROVENANCE.md) · [Merged PR #1](https://github.com/kpb-research/sme-cash-timing-reviewer/pull/1) · [Verified CI](https://github.com/kpb-research/sme-cash-timing-reviewer/actions/runs/51879160735)

In a newly constructed synthetic order, correcting customer clearing from September 29 to October 1 changes a conditional PLAN to DEFER with an IDR 1.6m funding gap despite unchanged closing free cash of IDR 12.9m. Switching opening cash rights to unverified keeps reported cash visible and available cash UNKNOWN. The original same-day receipt-before-debit assumption is explicitly disclosed, not resolved. One original file and ten exact function/class ranges are isolated with a new bounded reviewer adapter. Twelve tests and desktop/mobile Chromium controls passed. It is not the complete production app, original durable record or a lending recommendation.

## Additional public review specification (not the executable slice)

Fictional worksheet (units): May need 60 / eligible reserve 70; June need 90 / eligible reserve 40. Inspecting collateral does not grant a right to pledge it.

**Expected:** May: covered by 10. June: short by 50. Collateral must not be counted as a pledged funding source on these facts.

**Negative control:** Increase May's reserve without changing June availability or legal rights. The June answer and pledge status must not change.

**Evidence to inspect:** The exported period, cash gap and distinct rights status; not the HTTP status.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
