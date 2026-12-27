# PoC-2 · Credit preparation

**Decision rule:** A dossier is not ready if persistence failed.

## What was observed privately

An earlier negative case exposed a false ready state after a save failure. A later frozen build was independently checked locally; this is not evidence of a native deployment, actual applicant acceptance, or improved lending outcomes.

## 26 December 2026 · Scoped engineering update

A local independent fictional case corrected a deduction in a statement from the same applicant. The short-term cash result changed from sufficient to insufficient while scheduled repayments stayed fixed; both revisions and the revised decision were preserved after reopening. This does not decide credit eligibility, submit an application or demonstrate lender or native acceptance. Distribution of the full product remains on hold.

## Runnable public source edition

[Applicant cash reviewer](https://github.com/kpb-research/applicant-cash-reviewer) · [Engineering lineage](https://github.com/kpb-research/applicant-cash-reviewer/blob/main/PROVENANCE.md) · [Merged PR #1](https://github.com/kpb-research/applicant-cash-reviewer/pull/1) · [Verified CI](https://github.com/kpb-research/applicant-cash-reviewer/actions/runs/51877348877)

The new synthetic exercise calls selected original calculation and source-applicability functions. A fee changes from IDR 180,000 to 350,000: the cash result flips from a 70,000 surplus to a 100,000 shortfall, while fixed monthly payment and 450,000 monthly cash remaining do not change. Test a fee of 250,000 for the exact boundary. Two original files and four exact source-function ranges are mapped in the manifest; the stateless browser interface and controls are newly written. Twelve tests and desktop/mobile Chromium controls passed, including rejected input, no non-loopback browser requests and no viewport overflow. The exercise does not reproduce the full original durable store or grant lending approval.

## 27 December · Public adapter refinement

[Merged PR #2](https://github.com/kpb-research/applicant-cash-reviewer/pull/2) repairs the cleared-field-to-zero defect, gives the fee and monthly obligations independent controls, withdraws the current assessment when inputs are edited and refuses obsolete responses. The original quote, repayment, calculation functions and source map remain unchanged.

An independent Local browser receiver locked fresh inputs: a fee of Rp467,500 left a funding shortfall of Rp217,500 while monthly cash remained Rp245,000 positive. Entering confirmed zero fee changed funding to a Rp250,000 surplus without changing monthly cash. Raising recurring obligations then produced a Rp112,500 monthly gap while funding remained sufficient. Eleven browser checks, including late success/error and blank/invalid refusals, passed; the receiver was separate from the current producer in a historical session. All 18 unit tests and [GitHub Actions](https://github.com/kpb-research/applicant-cash-reviewer/actions/runs/52015245757) passed with sandboxed Chromium. The public adapter is stateless, and does not save a dossier or decide loan approval.

## 27 December · Six-route preparation worksheet

[Merged PR #3](https://github.com/kpb-research/applicant-cash-reviewer/pull/3) adds six synthetic routes, including plain-bank applicant preparation where monthly surplus can coexist with a funding shortfall. Correction preserves unrelated facts and UNKNOWN issuer visibility. 46 tests and [both hosted browser suites on merged main](https://github.com/kpb-research/applicant-cash-reviewer/actions/runs/52125451907) passed. The earlier cash reviewer remains intact; this is not an issuer approval or application.

## Additional public review specification (not the executable slice)

Use a fictional application. Complete the same preparation steps twice from separate copies of one starting state. Let the first save succeed; simulate a reported storage failure in the second.

**Expected:** Only the successful save results in a reopenable dossier and a ready state. The second attempt remains not ready.

**Negative control:** A locally assembled preview that was not saved cannot be treated as a saved dossier.

**Evidence to inspect:** Both status values plus a reopened dossier for the successful attempt.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
