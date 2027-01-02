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

### The reviewer's own time has an economic cost

At the pinned [Decision Studio revision](https://github.com/kpb-research/decision-studio-reviewer/tree/a9332d27fea0f34ad369442986d23edd08aa09ab), the published original model values a usable result at $120 and reviewer time at $24/hour. Draft costs $12 plus 90 minutes and has 80% usability, giving 96 − 12 − 36 = $48 expected net. Checked costs $32 plus 20 minutes with 95% usability, giving 114 − 32 − 8 = $74. The $26 advantage is an assumption-driven comparison, not a measured productivity premium.

Two useful independent controls: at 73% checked usability, draft leads by $0.40; at 74%, checked leads by $0.80. Keep usability at 95% and raise checked review time to 85 minutes for an exact tie; at 86 minutes draft leads by $0.40. The original seven test definitions include both crossovers, blank-versus-zero, exact first saved link/JSON, tampered arithmetic rejection, and a scriptless report tied to the revision digest. These are the existing published tests, not new runs. The controller recomputed these small arithmetic examples from the pinned model. This offers a reproducible decision exercise without a model key, paid inference, or private data.

## Earlier public review exercise (specification only)

Start on a synthetic Conflict case. Select Corrected once while an unrelated response is finishing, then download once. Repeat with the response arriving in the opposite order.

**Expected:** In both tests the first downloaded file says case=corrected and revision=1.

**Negative control:** Select Conflict intentionally. Its first download must still say case=conflict and revision=1.

**Evidence to inspect:** Inspect the first JSON itself in every run. A later correct download must not erase the earlier mismatch.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.

## Historical December 2026 · A reviewer must be able to return to the exact edition

The preserved private Web B checkpoint CP04 `1c97b10b` (tree `449d1577`) continued the earlier `54fbd7e0` pointer/selection repair. The original Git ancestry verifies exactly one intervening commit spanning 18 implementation/test/documentation files. The previous catalog and all ten admitted synthetic records are unchanged, including file modes. The design separates selected package, case, numeric edition and view in an authoritative URL; there is no implicit latest edition. Bookmarks, reload, Back/Forward and the keyboard-accessible record directory use that identity. The browser must verify both digest and identity before displaying/downloading; a pending or failed selection retires the old download. The earlier independent pointer defect motivates these rules, not a claim that this later private candidate received independent runtime acceptance.

The retained source also defines content-addressed admission: a new annotation changes its permitted note and predecessor/edition relationship, not the old work; an exact normalized retry reuses the digest. A local snapshot is explicitly reloaded after admission. Scoped withdrawal excludes the affected records from subsequent serving and admission while leaving historic bytes on disk; it cannot recall already downloaded files or other copies. Malformed withdrawal information must fail closed; the original documentation distinguishes a cooperating local lock from power-loss/durable multi-host guarantees. These are inspectable source contracts, not a new assertion that every path passed.

The December 23 historical custody closure recovered the source ZIP, exact Git bundle and patch. On 2 January these three original digests matched again (93,837, 115,001 and 235,179 bytes respectively). An isolated bare restoration passed Git fsck strict, recovered all eight reachable commits and the exact tree; all 30 paths and Git blob hashes matched the source ZIP, and CRC passed. The separate original December 30 UX readback archive also matched all four indexed files and described eight load-bearing feature/acceptance rows. This is genuine source recoverability and static inspection, not a product rerun. The missing later CP05/E1 original archives remained origin-only; no reconstructed successor was passed off as those exact artifacts. The original private candidate, public reviewer pins, native/hosted and human acceptance remain separate.


## Historical 6 November 2026 · A surgical evidence edit must preserve the existing browser workflow

The private R14 RC1 was a narrowly authorized evidence/documentation revision, not a new website or an economic engine rebuild. Three explicit replacements changed the evidence navigation and clarified local versus hosted scope. The original producer recorded three diff hunks, exact forward and reverse patch restoration, four unchanged decoded embedded page payloads and unchanged surrounding scripts, styles and controls.

On the original loopback browser, all eight index links and the new header route opened; four embedded panels were visible. At desktop 1365×900 and mobile 390×844 and 320×760, the recorded baseline and revision had no outer horizontal overflow. The candidate refused a stale Deliver after a material change and case switch; explicit None exported JSON null. The recorded browser saved a real synthetic 1,932-byte JSON. A separate instrumented temporary browser page supplied those same bytes to the unchanged file-input handler, restored the correction, cleared the prior review and accepted a new local review. The instrumentation was not part of the release candidate.

Critical distinction: the native picker timed out in both Chrome and the in-app browser. The instrumented import-handler result did not close the ordinary native picker or hosted saved-file round trip. Historical hosted acceptance remained PARTIAL_ENVIRONMENT_BLOCKED. Source selection and scope were decided by the controller, the scoped patch and verification were executed by the coding agent.

On 2 January the 6,935-byte original controller receipt and both exact private HTML editions matched their recorded SHA-256 values (205,057 bytes rollback; 205,045 bytes candidate). The private HTML was hashed as opaque bytes, not opened or released. The original JSON download and browser/patch test results are receipt-attributed, not newly replayed. The historical disclosure HOLD applied to the private candidate; this technical summary does not release it, its source quotation, or any private case identifiers.
