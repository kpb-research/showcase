# Reviewer Web

**Decision rule:** A selected case and the first downloaded file must match.

## What was observed privately

An earlier independent test found that a click on Corrected could yield a first export for Conflict. A later draft exists, but the earlier verdict does not establish that draft’s result.

## 26 December 2026 · Scoped engineering update

The later private Web A candidate recorded a scoped local receiver: 17 downloads, including 10 editable Word files, plus stale-event, failed-save, touch and restart controls. The historic wrong first export motivated this verification. The latest private result and the earlier public Decision Studio are separate revisions; hosted recipient access and human acceptance remain follow-up milestones.

## Runnable source sample from an earlier Web A checkpoint

[Decision Studio](https://github.com/kpb-research/decision-studio-reviewer) provides an independent local browser exercise for expected value and revision integrity, not the latest private front door. It contains seven unchanged original source files, a narrowly adapted standalone page, seven Node tests, and desktop/mobile Chromium checks for the first HTML/JSON download, reload, reopen, tampered evidence and incomplete inputs. The fictional baseline is $48 vs $74; 73% vs 74% changes the decision. It does not resolve the original Reviewer Web wrong-case counterexample or establish hosted recipient access.

## Earlier public review exercise (specification only)

Start on a synthetic Conflict case. Select Corrected once while an unrelated response is finishing, then download once. Repeat with the response arriving in the opposite order.

**Expected:** In both tests the first downloaded file says case=corrected and revision=1.

**Negative control:** Select Conflict intentionally. Its first download must still say case=conflict and revision=1.

**Evidence to inspect:** Inspect the first JSON itself in every run. A later correct download must not erase the earlier mismatch.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
