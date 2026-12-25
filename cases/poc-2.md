# PoC-2 · Credit preparation

**Decision rule:** A dossier is not ready if persistence failed.

## What was observed privately

An earlier negative case exposed a false ready state after a save failure. A later frozen build was independently checked locally; this is not evidence of a native deployment, actual applicant acceptance, or improved lending outcomes.

## 26 December 2026 · Scoped engineering update

A local independent fictional case corrected a deduction in a statement from the same applicant. The short-term cash result changed from sufficient to insufficient while scheduled repayments stayed fixed; both revisions and the revised decision were preserved after reopening. This does not decide credit eligibility, submit an application or demonstrate lender or native acceptance. Distribution of the full product remains on hold.

## Public review exercise

Use a fictional application. Complete the same preparation steps twice from separate copies of one starting state. Let the first save succeed; simulate a reported storage failure in the second.

**Expected:** Only the successful save results in a reopenable dossier and a ready state. The second attempt remains not ready.

**Negative control:** A locally assembled preview that was not saved cannot be treated as a saved dossier.

**Evidence to inspect:** Both status values plus a reopened dossier for the successful attempt.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
