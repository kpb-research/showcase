# Reviewer Web

**Decision rule:** A selected case and the first downloaded file must match.

## Try the current reviewer front door

[Open the runnable source edition](https://github.com/kpb-research/reviewer-front-door) · [Merged engineering review](https://github.com/kpb-research/reviewer-front-door/pull/1)

Select Corrected, approve and get Word. The first file records revision 1 and Rp0 overdue. Retain a note, change overdue to Rp25,000, then approve the new revision. The decision becomes **Wait before preparing** and Word and JSON agree on revision 2.

The first file now takes two actions instead of three; both formats take three instead of four. The two runtime files are unchanged from the tested local candidate. Its engineering receipt records 28 browser scenarios, 17 Python tests, two Node tests and independent integrity and UX checks. The release walkthrough verified editable Word and JSON at 390×844 in Chrome touch emulation. Native Word, physical devices, hosted access and human acceptance remain separate milestones.

[CI reproducibility PR #2](https://github.com/kpb-research/reviewer-front-door/pull/2) established hosted checks on this exact public edition; [merged main CI](https://github.com/kpb-research/reviewer-front-door/actions/runs/52124230799) passed.

## What was observed privately

An earlier independent test found that a click on Corrected could yield a first export for Conflict. The later verified front-door edition corrects that failure within the tested local browser scope.

## 26 December 2026 · Scoped engineering update

The later private Web A candidate recorded a scoped local receiver: 17 downloads, including 10 editable Word files, plus stale-event, failed-save, touch and restart controls. The historic wrong first export motivated this verification. The later front-door release and the earlier Decision Studio remain separate revisions; hosted recipient access and human acceptance remain follow-up milestones.

## Runnable source sample from an earlier Web A checkpoint

[Decision Studio](https://github.com/kpb-research/decision-studio-reviewer) provides an independent local browser exercise for expected value and revision integrity, not the latest private front door. It contains seven unchanged original source files, a narrowly adapted standalone page, seven Node tests, and desktop/mobile Chromium checks for the first HTML/JSON download, reload, reopen, tampered evidence and incomplete inputs. The fictional baseline is $48 vs $74; 73% vs 74% changes the decision. It does not resolve the original Reviewer Web wrong-case counterexample or establish hosted recipient access.

## Earlier public review exercise (specification only)

Start on a synthetic Conflict case. Select Corrected once while an unrelated response is finishing, then download once. Repeat with the response arriving in the opposite order.

**Expected:** In both tests the first downloaded file says case=corrected and revision=1.

**Negative control:** Select Conflict intentionally. Its first download must still say case=conflict and revision=1.

**Evidence to inspect:** Inspect the first JSON itself in every run. A later correct download must not erase the earlier mismatch.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.
