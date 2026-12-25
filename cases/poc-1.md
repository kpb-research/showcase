# PoC-1 · Buying decisions

**Decision rule:** A correction to one offer must not mutate the other offer or revive a stale revision.

## What was observed privately

The earlier private candidate exercised offer corrections and export after restart. A later independent synthetic receiver verified the specific correction and recovery path described below.

## 26 December 2026 · Scoped engineering update

A later local independent synthetic check raised the minimum requirement for one offer and moved the next verification step to the other without changing its requirement. Recovery preserved the saved revision chain with a replacement key; uninterrupted original-key continuity and a hosted buyer journey remain unverified. This is decision preparation, not purchase approval or a verified claim about real savings.

## Runnable public source review

[Buyer constraint source review](https://github.com/kpb-research/buyer-constraints-reviewer) contains six unmodified implementation files and twelve fresh synthetic controls. A fresh public clone reproduced all twelve checks without external dependencies. This is a deterministic source slice, not the full browser application or the earlier independent receiver oracle. [Public provenance draft PR](https://github.com/kpb-research/buyer-constraints-reviewer/pull/1) traces owner intent, changes, code and reproduction.

[Try the executable reviewer exercise (draft PR #2)](https://github.com/kpb-research/buyer-constraints-reviewer/pull/2): a new local Python interface calls the unchanged source guards on editable buyer words and typed proposals. It shows an offer-local correction, rejected cross-offer changes, seller attribution, and contradictory values. 17 test methods passed, including an actual HTTP round trip. [GitHub Actions](https://github.com/kpb-research/buyer-constraints-reviewer/actions/runs/51866001873) also passed real Chromium interactions at desktop and mobile widths, including fresh input and no external requests.

[Evidence-boundary source review (draft PR #3)](https://github.com/kpb-research/buyer-constraints-reviewer/pull/3) adds three unchanged source files and eleven new synthetic controls: explicit buyer policy, exact delivered-cost parsing with missing charges kept unknown, and revision-linked compact output. 23/23 test methods passed on this branch. This is a bounded source review, not full product admission or a universal privacy guarantee.

## Additional review specification

Synthetic illustration: case BUY-01 has offer A at 850 and offer B at 550. Update B to 530, save as revision 2, reopen, download once.

**Expected:** BUY-01 revision 2: A=850, B=530. The saved choice and the downloaded revision agree.

**Negative control:** Reopen revision 1 without making an edit; it must still show B=550.

**Evidence to inspect:** The first export, both offer IDs and prices, and the revision number.

This additional specification is illustrative, not a recording, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
