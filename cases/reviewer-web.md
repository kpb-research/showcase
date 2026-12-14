# Reviewer Web

**Decision rule:** A selected case and the first downloaded file must match.

## What was observed privately

An earlier independent test found that a click on Corrected could yield a first export for Conflict. A later draft exists, but the earlier verdict does not establish that draft’s result.

## Public review exercise

Start on a synthetic Conflict case. Select Corrected once while an unrelated response is finishing, then download once. Repeat with the response arriving in the opposite order.

**Expected:** In both tests the first downloaded file says case=corrected and revision=1.

**Negative control:** Select Conflict intentionally. Its first download must still say case=conflict and revision=1.

**Evidence to inspect:** Inspect the first JSON itself in every run. A later correct download must not erase the earlier mismatch.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
