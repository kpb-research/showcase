# Outcome OS

**Decision rule:** A request for information is not approval to apply a price.

## What was observed privately

Historical independent synthetic check on an earlier build (AO-08): a question left the price unset and export locked after restart. An explicit price of USD 59, followed by the required verification and approval, produced an exported USD 263 result. The independent review inspected the downloads. This result does not cover the current integration.

## Public review exercise

Open a synthetic draft with the price unset. Ask what the price is; close and reopen the draft. Then enter and approve a price explicitly.

**Expected:** After the question and reopen: export is locked. After confirmation and approval: first download contains the approved revision and recalculated total.

**Negative control:** Ask the same question without approving anything; reopening must not turn the question into a decision.

**Evidence to inspect:** The actual downloadable file and its revision, not an acknowledgement.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
