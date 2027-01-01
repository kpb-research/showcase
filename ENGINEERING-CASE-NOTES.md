# Product engineering case notes

A passing test matters when it guards a useful result. These are selected, recorded cases from 26–28 December 2026, linking a concrete failure to the correction or remaining blocker. Start with the [runnable reviewer](REVIEW.md); the notes below explain the engineering behind it.

## Earlier independent browser counterexample: one millisecond changed the first file

On 10 December, producer candidate `f876610` passed 214/214 scoped Chromium assertions across 26 scenarios, compared with 181/214 on its predecessor. The independent reviewer froze expectations before inspecting the successor and used a separate real Linux WebKitGTK 2.54.3 environment. The earlier keyboard failure was closed at both mobile widths, but the independent verdict remained **FAIL**.

At 390 CSS pixels, a stationary click beginning on the Corrected control produced the correct revised JSON when release preceded asynchronous settlement at 152 ms. In the recorded paired trial, when the response settled before release at 153 ms, the control moved about 235 CSS pixels: the same intended activation retained the old conflicting record and its first download. The fictional overdue balance in the correct artifact was IDR 0, versus IDR 700,000 in the obsolete one. The pointer failure was reproduced at 320, 390 and 1120 CSS pixels.

The independent receipt retained 34 parsed physical downloads, 34 review traces and 38 screenshots. A high producer assertion count and a repaired keyboard path could not override the failed pointer criterion. This is a historical exact-candidate counterexample, not a claim that the current public reviewer still exhibits this defect or that a later producer-only fix earned independent acceptance. It also does not establish native Safari or hosted acceptance.

## First-file correctness and mobile usability

[Run the reviewer front door](https://github.com/kpb-research/reviewer-front-door/tree/162b91f3a260d91fd93d077c983cbe8e575eb6f2).

A late verification update moved the case selector during a stationary pointer press. The first JSON contained the wrong case. Later investigation found a stale grant, failed-save state and held-Enter path that could trigger an unrequested file.

The writer kept the calculation intact, kept controls mounted, invalidated outdated responses and approval, and required storage readback before producing a file. Independent browser checks compared baseline and successor on locked tasks.

| Observed measure | Before | After |
| --- | ---: | ---: |
| First Word or JSON | 3 activations | 2 activations |
| Both files, same revision | 4 activations | 3 activations |
| Decision top at 390 × 844 | 857 px | 527 px |
| Approval action top at 390 × 844 | 1127 px | 702 px |
| Locked-tab message top at 390 × 844 | 1125 px | 66 px |
| Visible focused Word button | 15 of 48 px | 54 of 54 px |
| Unrequested Word files in the producer held-Enter check | 2 | 0 |

The independent UX reviewer matched 12 Word/JSON pairs, including edits and reload. A separate integrity reviewer matched 12 pairs, including two unchanged after restart. These observations overlap with the previously reported suite; do not add them. At 320 × 640, the primary action still began just below the fold. Counts exclude typing and scrolling; human task time and formal accessibility conformance were not measured.

Both runtime files from the verified historical two-file archive were re-read and matched the pinned public tree byte for byte on 1 January.

## Integrated review: an asynchronous regression

[Run the eight-exercise reviewer](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345).

An earlier local Integration Leap candidate lost its Recent chooser when an outdated asynchronous replay completed during keyboard selection. No stale file escaped. An independent review reproduced the defect. The writer invalidated older responses as soon as the chooser opened; even reverse-order replies then retained the intended selection. The selected first downloads and approved Word reopened byte-identically after restart.

The historical receipt records 41 regression tests, 57 reverse-order reopens, 204 expectations, 81 retained-value comparisons and 103 upstream tests. Four browser widths × eight journeys produced 32 matching primary file pairs and 32 matching portable record pairs. Twelve additional corrupted copies were refused. These are overlapping observations on one historical candidate, not new tests or a claim about the later public tree.

## Keep independent judgments separate

| Exercise | Recorded independent observation | Scope |
| --- | --- | --- |
| [Trading process](https://github.com/kpb-research/trading-process-reviewer/tree/643f9683579ba4a9837cdac092635837a34bb572) | A future observation was refused. Correcting the size cap changed only the risk breach, not the unsupported action or payoff. No fill and no position stayed distinct; four reports replayed byte-exact. | Earlier synthetic CLI receiver and subsequent source custody; browser not tested there. |
| [Applicant preparation](https://github.com/kpb-research/applicant-cash-reviewer/tree/520a9eec000475279990ff29e3695ace2509f9fb) | A cash correction changed funding sufficiency while recurring affordability stayed unchanged. A route counterfactual retained the original filing and did not infer issuer approval. CLI and HTTP bytes reopened exactly; seven CLI and two HTTP refusal controls passed. | Earlier synthetic receiver; independent browser and lender acceptance not established. |

The independent expectations were locked before candidate inspection. Original holdout inputs and expected outputs remain private; the linked public successors use their own runnable synthetic exercises.

## Portfolio evidence: follow a correction to its source

The 31 December local PoC-5 candidate (5995acf) included a bounded synthetic two-book, one-period portfolio evidence desk. Correcting one fee from 45 to 95 fictional SYN cents created a parented new report generation, rather than replacing the earlier report.

| Reconciled field (synthetic cents) | Generation 1 | Generation 2 |
| --- | ---: | ---: |
| Gross realized result | 2,500 | 2,500 |
| Fees | 100 | 150 |
| Net realized result | 2,400 | 2,350 |
| Closing cash/balance | 202,400 | 202,350 |
| Closing NAV / linked TWR | Unknown | Unknown |

The second book lacked a closing mark: cash reconciled, but equity and return could not be certified. Of 53 source-linked claims, 27 were canonically byte-identical; 26 changed in value, support or provenance. Nine cohort JSON files and both portfolio JSON/HTML generation pairs reopened byte-identically after restart. Original report digests were re-read against the recorded reconciliation.

Earlier, a manual trading browser test also caught action buttons behaving like form submissions. The writer corrected button types, made risk visible in the first viewport and preserved the failure. The earlier five plan, decision and outcome artifacts reopened exactly; manual QA was retained rather than repeated.

The private R9 candidate is in the reviewer kit, not a public source release. [Trading process](https://github.com/kpb-research/trading-process-reviewer) and [ledger reconciliation](https://github.com/kpb-research/ledger-reconciliation-reviewer) are separate runnable public exercises. Scope: historical local producer verification only, synthetic books; no broker integration, real performance, production authority or broad independent acceptance.

## Trading process: keep later evidence out of an earlier judgment

A separate 23 December historical local inspector (`1b37d470`) wrapped a frozen trading-process engine with three staged read-only MCP tools: entry, reassessment and outcome. Tests used an actual Python MCP SDK 1.29.0 stdio process on Linux, three packaged synthetic episodes and one receiver archive. It was designed for post-lock inspection, not live execution or blind data access.

The recorded exercise included 22 refusal controls, including early or skipped stages, changed evidence, an old session and cross-episode reuse. In three cross-export controls, two individually valid exports were refused together when the combination was retrospective or inconsistent. A simulated result of +448 synthetic cents did not erase a budget breach: 208 used against a 130 cap, excess 78; the decision retained the breach and unsupported-action flags. The first receiver export reopened byte-identically after restart.

**PASS_LOCAL_MCP** covers this local staged inspector only. A receipt establishes continuity within its scope, not trusted authorship or an access boundary against someone who possesses the underlying files. Native host and human use, live trading performance, and the broader evaluator acceptance were not established. The original private source, test oracles and plugin remain in controlled custody.

## Historical Outcome OS independent approval and import replay

The 1 December AO-08 independent reviewer adjudicated a separate frozen candidate, `142712b`, with no reviewer edits to the product branch. The F02 and F04 cases and required sentinels passed within their stated synthetic scope.

- Selective retention: correcting attendance to 19 produced USD 186 while price, variable cost and fixed-cost source objects retained their histories. Stale exports were refused in four formats.
- Partial correction: fixed cost USD 475 applied while the price amount remained unresolved. Verification, endorsement, approval and export were held across restart and a private import. An explicit USD 59 price with attendance 18 produced USD 263. The original and imported work required separate fresh approvals; accepting the original did not authorize the import. Corresponding TXT, Markdown, DOCX and PPTX downloads matched across records.
- The independent run recorded 454 HTTP exchanges and 17 checked HTTP downloads; a separate Chrome run recorded 23 transitions and five actual downloads matching HTTP equivalents byte-for-byte. Six focused prior regression tests and fresh-store replay of both released cases passed. These are separate observation populations, not an additive test count.

This was exact historical independent technical acceptance for F02/F04, not broad natural-language acceptance, later integrated A acceptance, hosted native integration or human use. Observed approvals used zero provider calls. The public [Outcome OS case](cases/outcome-os.md) remains a separate bounded reviewer edition.

## Historical applicant correction across a local app and MCP

A separate 18 December PoC-2 candidate, `74dcf8b`, exercised one fictional R6 case through an authenticated local application and a private stdio MCP companion (14 tools). Correcting the quoted monthly payment from IDR 880,500 to IDR 846,750 left the payout at IDR 13,512,500 and the funding gap at IDR 37,500. Improved monthly affordability did not cure the upfront cash shortfall.

Eight first exports matched stored bytes. The recorded scoped checks covered separate app and MCP revisions, reload/restart, exact resource replay, refusal of unapproved, stale and cross-profile writes, and an unchanged repeated commit returning ALREADY_SAVED. A read-only specialist independently recomputed the financial expectations and inspected the first files; that was not a separate fresh independent product execution. Native host access, actual applicant acceptance and the overall release gate remained open. This is local credit-preparation evidence, not a credit decision or live lender connection.

## Historical Outcome OS: a no-change instruction must not revoke approval

The independent December AO-04 review of frozen candidate `5a808fc` retained **SCOPED_FAIL** even though many separate controls passed. Two complete cross-sentence clarification replies and one explicit pinned-source clarification remained held (A1). An instruction to retain already approved wording invalidated the prior approval and made the previously approved output unavailable (B1). Genuine missing-value protection and subsequent explicit resolution passed (B2).

The reviewer used normal local Chrome and a separately frozen synthetic oracle; 37 Word and three PowerPoint files were opened, including 14 before/after Word pairs. The actual numeric corrections matched independent arithmetic, and separate restart, authority and selection controls passed. Those positive checks did not override the failed clarification and no-change gates. The candidate remained held.

The engineering lesson is that preserving an approved decision is its own acceptance predicate: a system must distinguish a meaningful edit from an explicit no-op, and distinguish correct safety refusal from failure to complete a valid clarification. This is a separate historical negative result, not a regression demonstrated on the current portfolio or broad proof of native acceptance. No model provider was invoked in that scoped review.

## Independent Cloud reviewer: the same approved Word from browser and MCP

In an isolated synthetic 23 December receiver run on `480440da`, a workshop had 17 attendees, 13 paying participants and four guests. A correction from four guests bringing their own materials to one changed the required kits from 13 to 16. Revenue stayed IDR 1,781,000; cost increased IDR 138,000. The projected IDR 83,000 surplus became an IDR 55,000 deficit.

Only the kit source changed; six of seven source facts and seven of ten document sections remained unchanged, including an owner edit. A contradictory explicit kit count was refused with HTTP 422 without changing the saved record. The stale approval was denied with HTTP 409 after correction and again after a new server process reopened the saved record. The stale MCP actions were also refused.

After renewed approval, the first Word download in managed Chrome (10,669 bytes) matched the local stdio MCP file byte for byte. The receiver verified both DOCX files, 26 paragraphs, seven source versions and ten cited sections. The independently frozen synthetic expectations and exact candidate were retained. This is separate **PASS_SCOPED** acceptance for a historical Cloud receiver, not native ChatGPT Desktop integration, a hosted service, an independent human test or proof that the later flagship contains that implementation. The server process restarted; the browser process and OS did not.

## Historical Desktop bridge: read an approved outcome, do not claim a full native workflow

A distinct local bridge (`5bb0fed3`, 23 December) wrapped the historic guest-subset candidate and recorded one fresh Codex Local conversation inside ChatGPT Desktop. The archived producer receipt and native event evidence show two read-only calls: retrieve the approved WorkRecord and open its Word resource. The observed revision was 3; the returned first Word artifact was 10,779 bytes, its seven source versions and owner edit were preserved, and the store did not change. Eight denial controls were recorded.

The underlying synthetic record had been created, corrected and approved beforehand by the test launcher through the local API. In that separate scenario, a kit correction changed the count from 14 to 17; the resulting IDR 75,000 deficit was reported. The read-only conversation ran after a service restart. Its Word output is distinct from the 10,669-byte independent Cloud receiver output.

The original 32-entry evidence ZIP was re-read with its exact published-in-custody digest and CRC intact. **PRIVATE_DESKTOP_LOCAL_MCP_PASS** is the producer's scoped recorded result. No independent repeat of the native host, human acceptance, native chat creation/edit/approval, manual Finder download, Microsoft Word visual inspection, hosted release or live model generation was established. This is historical native-surface read/open evidence, not proof that the latest Outcome OS is integrated into native ChatGPT.

## Productive financing: verify the decision survives real process restarts

A separate historical 23 December local receiver on `90dd221d` used a new fictional order and independently set its calculation expectations. At the payment date, available cash of IDR 3.15 million faced a debit of IDR 22.22 million, creating a temporary IDR 19.07 million gap and a DEFER recommendation. Changing only the effective settlement date to before the debit made the make-in-house plan conditionally feasible; 28 other facts were retained.

Three browser/server processes reused the same private SQLite store on APFS without restore. Two revisions and receipts remained available, 52 recorded events agreed between HTML and JSON, and four first exports matched the stored state. Two local MCP sessions checked the revised state; stale HTTP and MCP attempts were refused, without creating a third revision.

This earlier independent **PASS_SCOPED_LOCAL_DURABLE_RECEIVER** complements the later SME economic replays. It is evidence of a durable state and dated-cash decision, not a lender decision, hardware reboot/power-loss test, native integration or release of the original private candidate. The original source and protected receiver materials remain in controlled custody.

## Buying decisions: diagnose the test harness, then keep product feedback separate

On 23 December, an independent receiver of historical buying candidate `14eaa8a5` retained a HOLD after its browser harness stopped at case selection following restart. A different fresh synthetic case passed; it did not substitute for the missing gate.

The follow-up independently reproduced a false ambiguity in the receiver harness: a newline changed between two reads of the button label, while the accessible target and case identifier remained unique. The original failed DOM was not retained, so the diagnosis applies to the reproduced failure only. Changing only the receiver selector allowed the two remaining gates to complete on the unchanged product candidate. One offer's 1,000 g measured weight exceeded its 999 g limit by 1 g; the unaffected offer kept its own limit and decision evidence. The first signed revision-24 export had 24 revisions and 23 parent links, UI and MCP replay matched, and an explicit unchanged answer created zero new revisions. The initial HOLD remains in the history.

A later separate candidate, `0416f102`, addressed a real equal-value clarification defect: an explicit answer must consume its pending scoped proposal even when the numeric value does not change. Its recorded independent receiver passed 23/23 decision states, with first signed export and five replays after restart, yet buyer-feedback acceptance remained **HOLD**: the UI falsely described 1,000→1,000 g as a change and omitted the minimum qualifier for a RAM question. The previous candidate's result is not inherited by the successor.

These distinct historical results show why an apparent harness failure, a product state-machine defect, and confusing but arithmetically correct feedback require different dispositions. They are scoped synthetic observations, not human or native ChatGPT acceptance, market acquisition, purchase permission or publication of the private product.

## Applicant preparation: a failed receipt must not publish a half-saved revision

The historical 23 December credit-preparation plugin 0.8.0 (`aa3afe9`) wrapped a frozen engine with two skills and ten tools. Its original producer receipt records 28 local test groups, 63 actual stdio MCP tool calls (26 expected error responses), and 16 real Codex CLI app-server tool calls across the ten tools. Those were explicit local tool calls, without a prompt or model reasoning turn.

The frozen synthetic test deliberately aborted the real database transaction while publishing the revision-B receipt. Only revision A remained; B had no receipt and was not downloadable. Reconciliation then retried the exact B request once. Two revisions were saved, the process restarted, and the first revision-B JSON (32,028 bytes) matched the approved record, the direct MCP file, browser download and Codex app-server file byte for byte.

A later separate Desktop host diagnostic in the register found zero of the ten required tools exposed: **HOST_BINDING_UNAVAILABLE**, no native calls and no acceptance. That blocker was not evidence of an arithmetic defect or a reason to invent a native result. The original local scope was **EXECUTABLE_LOCAL_VERIFIED**; human, native and overall release acceptance remained open. The earlier 14-tool applicant app/MCP receipt is a different candidate. No private plugin source, applicant data, production approval authority or native integration is released by this summary.

## Outcome OS: diagnose the layer before spending again

Ordinary-feasibility language could reach a correct calculation only with manual intervention. On an earlier semantic handoff, the independent receiver exercised 21 of 28 distinct turns; seven remained unreachable. A subsequent admission change let three complete documents and two follow-ups reach the offline proposer, but only one document passed verification and both follow-ups stopped before preview.

A valid single-field amendment and one pointing at the wrong property were both refused with HTTP 422 before preview or mutation. This is a host discrimination failure, not successful recognition of the invalid request. A targeted producer repair still failed independent retest.

The initial live pilot stopped before provider calls until its input budget could be verified. One separately authorized external generation then completed and selected the relevant evidence, but the element names exceeded the host's exact literal-span contract. Local replay returned HTTP 422, with zero durable records and exports. The three remaining dependent operations were not run.

The lesson is to reference host-issued evidence spans, distinguish valid refused proposals from unsupported ones, and keep approval and deterministic calculation outside model discretion. That single generation and its $0.023632 usage-derived estimate are already included in the [recorded API inventory](LONG-HORIZON-EVIDENCE.md#recorded-api-pilot-inventory). The successful later workshop example is separate. This is a diagnosis, not a claim of repaired broad semantic or native acceptance.

---

[Engineering status](ENGINEERING-STATUS.md) · [Long-horizon evidence](LONG-HORIZON-EVIDENCE.md) · [Contribution map](CONTRIBUTIONS.md)

The detailed historical receipts remain in controlled custody. This document does not redistribute private source, independent test oracles, account identifiers or raw prompts. No new execution, provider spend, or deployment is claimed.
