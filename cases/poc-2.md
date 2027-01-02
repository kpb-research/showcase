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

## 31 December 2026 · Application intent: preserve economically independent dimensions

The private intent-correction checkpoint `868427e` separated a first-card application from an assumed purchase. The earlier guide already calculated cash; the successor asked for the evidence relevant to the application, then offered a purchase scenario only when the user explicitly needed one. Four additional recorded synthetic route comparisons illustrate that a single approval score would lose information.

| Route distinction | Evidence change | Consequence and preserved quantity |
| --- | --- | --- |
| Bank relationship vs income evidence | Payroll support weakens | Preparation changes from bounded next actions to review; burden stays 25%, monthly surplus IDR 3m and illustrative additional room IDR 0.6m. Business turnover is not silently added to personal net income. |
| Utilization vs recurring obligations | Balance on a documented IDR 10m reference line changes 4m → 6m | Utilization 40% → 60%, available room 6m → 4m; recurring burden remains 20%. A later adverse payment signal separately triggers review. |
| Permanent vs temporary facility | Permanent 8m, temporary total 12m, balance 4m, requested permanent total 10m | Documented current room 4m, temporary room 8m when valid, hypothetical requested room 6m. At expiry or with missing dates, room at need falls to the documented permanent 4m. No automatic conversion or approval. |
| Cash already pledged vs a proposed block | Gross deposit 15m with proposed block 10m versus a reported balance already net of the block | Available cash remains 5m, not a second deduction. Requested 8m against pledge 10m gives an illustrative 80%; adverse evidence can still require review. |

Original browser records were re-read, including the retained capacity, decision and separate conditional availability fields. The baseline and final **60 historical export hash records are byte-identical**, covering 15 synthetic records; eight consented revisions and 16 downloads were checked after app and browser restart. The 92 tests and 51 source checks were recorded at this predecessor checkpoint. The later R6 fee-disclosure change remains a separate local successor. These are meaningful application preparation and preservation results, not automated underwriting, native institution integration or human acceptance.

## Additional public review specification (not the executable slice)

Use a fictional application. Complete the same preparation steps twice from separate copies of one starting state. Let the first save succeed; simulate a reported storage failure in the second.

**Expected:** Only the successful save results in a reopenable dossier and a ready state. The second attempt remains not ready.

**Negative control:** A locally assembled preview that was not saved cannot be treated as a saved dossier.

**Evidence to inspect:** Both status values plus a reopened dossier for the successful attempt.

The public exercise is a sanitized review specification, not a recording, live demo, original test oracle, or rerun of the private build. Constructed values are not customer, applicant or broker data.


## 28 December 2026 · Exact fee boundary, independent from monthly affordability

The earlier [detached live-output pilot](https://github.com/kpb-research/applicant-cash-reviewer/tree/520a9eec000475279990ff29e3695ace2509f9fb) used a fresh fictional roof-financing request already filed. A Rp12,750,000 principal against a Rp12,415,000 remaining need leaves precisely Rp335,000 for deductions. The observed first and revised editable JSONs preserved the following:

| Fee | Net payout | Funding margin | Monthly remaining | Preparation action |
| --- | ---: | ---: | ---: | --- |
| Rp478,500 | Rp12,271,500 | −Rp143,500 | Rp1,082,500 | WAIT_IMPROVE |
| Rp248,500 | Rp12,501,500 | +Rp86,500 | Rp1,082,500 | PROCEED_WITH_ACTIONS |

Monthly remaining is Rp8,640,000 − Rp1,425,000 − Rp4,935,000 − Rp1,197,500. The correction changes the near-term funding margin by Rp230,000 and not the repayment. Written disbursement timing is still unknown; future monthly room and protected reserves cannot count toward a dated payment. A separate conflicting-fee case withheld unsupported figures and required review. The extraction reported all 39 values correctly, but one of 39 exact source sets failed the strict rubric; including the additional corroborating source in a separate diagnostic left the computed result identical. The strict failure is retained.

Plain advice gave the more specific bank inquiry; the governed path demonstrated traceable calculation, editable revisions and replay. Direct readback of both original synthetic JSON downloads and all 134 manifest entries matched on 2 January; no new product run. Neither approach provides bank approval or a lending decision.


## Historical 21–22 December 2026 · Recover one applicant revision without mixing offers

The private candidate `0263fa93` preserves two separate synthetic applicant dossiers. For the first quote, a Rp18m principal, Rp17.6m need and unchanged Rp847,323 monthly payment over 24 months give these two observed downloads:

| Fee deducted | Net payout | Funding margin | Monthly cash after costs |
| --- | ---: | ---: | ---: |
| Rp180,000 | Rp17,820,000 | +Rp220,000 | Rp2,502,677 |
| Rp540,000 | Rp17,460,000 | −Rp140,000 | Rp2,502,677 |

The total 24 payments remain Rp20,335,752; the amount including the deducted fee changes from Rp20,515,752 to Rp20,875,752 (the fee is already deducted from payout, not charged again separately). The second dossier retains its own terms, Rp17,730,000 net payout and Rp1,097,677 monthly payment over 18 months. An unknown fee withholds only the affected conclusion.

The predecessor allowed a late response from a different document to activate a download. The successor's recorded local tests isolated three delayed responses, cleared predecessor identity on two resets, and checked seven V2 transitions. A separate 22 December Linux technical restoration replayed three saves, two dossiers and two app processes with exact HTTP readback. It reproduced all three original downloads, while its new intake browser route was blocked by a missing Chromium binary and was not accepted. The earlier producer Chromium and stdio checks remain distinct from that receiver restoration.

The original offline kit (20,580,208 bytes) was independently reconciled on 2 January: **468/468 file hashes**, two exact outer archive copies, matching original first, revised and separate export hashes, and independent arithmetic. The stored product remained frozen. A separate prior-version kit was retained to reopen incompatible historical files without converting them silently. No new product test, credit approval, native ChatGPT or human acceptance is claimed.

## Historical September 2026 · Green public tests, failed held-out semantics

The 28 September frozen v1.4 independent technical receiver reported passing all 90 public tests and 12 public relations, yet its held-out evaluation returned TARGETED_REPAIR: 23 evaluator entries executed, 11/19 conforming behavior outputs, eight semantic failures, 8/10 paired relations, and a failed anti-canned-response check. Seven operational integrity controls failed closed. The producer manifest also misstated four canonical pin metadata values despite matching pinned runtime/source bytes. The receiver did not repair the candidate.

A later v1.5 successor could statically project only 9/19 behavior inputs; ten were not evaluable and no held-out behavior ran. Its verdict remained NOT_EVALUABLE_WITH_REASON. The original two receiver receipts were identified by their exact historical SHA-256 on 2 January 2027. They demonstrate why the owner required independent acceptance beyond green CI, not a current product verdict or a successful held-out repair. The underlying withheld input and expected-answer records remain private.


### The producer repair and byte-complete transfer were separate gates

The original 28 September first repair attempt on `34cd8670` held before tests because the exact producer-safe input bundle was absent. The subsequently obtained input matched the recorded hash. Bounded implementation advanced `8f832e3b` → evidence `b27b3b23` → clean seal `dd44cf9a`, runtime 0.4.10-r3. It preserved known submission evidence when unrelated facts were unknown, tied document membership to exact version/event, separated available cash and payment cadence, and did not interpret an outstanding balance as arrears. Issuer fit stayed unknown. Original archived producer logs record a 90-test baseline and 102-test final suite (12 newly introduced, all passing); aggregate result records 16/16 producer-safe relations, 7/7 canonical pins, 16 synthetic R3 runs and two controls. The negative control failed closed without a decision packet. This is the historical producer scope, not a new test or successful held-out evaluation. The independent v1.5 NOT_EVALUABLE disposition above stayed binding.

On 29 September the original admission check found that a valid 307-member transfer contained the reported test and execution evidence but not the current source/contract/test-definition substrate. Rather than rebuild, the historical operator preserved the original archive and recorded one 27-file minimal supplement. One mapped runner was already present and the supplement supplied the remainder and initializer. The admission receipt records 27/27 current run-pinned source hashes matched in the original clean checkout, no test rerun. Source-byte completeness and behavioral acceptance are distinct.

The 2 January readback matched the original status-only HOLD archive (three members) and final base ZIP, SHA-256 `612f12cbd9dbdbbadb81bc7bcec696d261fc92ef8a2e14839aa4de31aeb7bcae`, with three exact indexed aggregate/test logs plus the separate hash manifest and seal record. Original repair receipt `099884e25880a7df0e15838e1836679c9e4fa8cb2d4589a37ce1433488cbf405`, admission receipt `f356159981025b2683adcb7b7d709dcfe6c1335e6764a3438db8a137f2c24ae2`. The separate supplement's actual bytes were not available to Winston in this harvest, so its 27-file completeness is attributed only to the historical admission. No private source or fixture bodies retrieved for publication, no new product run or financing claim.

## Historical November 2026 · Numeric identity, portable verification and a blank-file defect

A local Mac applicant verifier recorded a real JavaScript JSON round trip changing the representation of a whole-valued result from 9700006.0 to 9700006. The change accepted lossless numeric result representation while preserving the original worksheet input and Boolean choices. A separate altered-review-flag trace that was initially accepted was rejected after exact trace binding. The exported-tree suite recorded 44 HTTP observations, 17 paired HTTP/MCP comparisons and 16 fixture invocations within approximately 2.08 seconds. These counts overlap. All 170 package member checksums were verified after extraction. The initial harness assumption about a missing route field was corrected. This was local functional verification, not installed native ChatGPT or lender approval.

A separate browser receiver first stopped before a rendered page when the Work shell's browser could not reach the application. A managed private preview then rendered the unchanged entry point and assessed ten categories with partial acceptance. Starting a blank applicant file inherited a prior purpose even after other evidence was empty (reproduced twice); the route gate required confirmation without enough visible explanation; and a historical review's incomplete human-review state was visible only in technical JSON. The positive route and evidence-gap views showed useful next actions with issuer status unknown. Acceptance criteria centered on clearing the previous purpose, explaining the choice in ordinary language, and making the human-review boundary visible without changing the authoritative calculation. Two actual JSON files were downloaded; the recorded views covered desktop and 337 CSS pixels, not native Safari, physical mobile or nontechnical human acceptance. The original receipts and exact archived package metadata were reconciled on 2 January 2027. The predecessor's browser block and the later partial observation remain separate.


## Historical 21 November 2026 · Preserve the engine while repairing explanations

The earlier C24 functional Mac successors `864de704` and `ccc8c495` addressed specific presentation and confirmation gaps after the browser recovery described above. The earlier v2 distinguishes conflicting confirmed route cues, unknown versus explicitly known zero, and unverified offers; scope/channel changes retire prior submission evidence. The later v3 changes three web files and adds one harness while retaining the full calculation engine and pinned historical review bytes. It explains the selected and competing route choices in visible prose, clears stale confirmation reasons on material edits, and exposes missing evidence and pending human review.

The original v3 receipt records 47 assertions across 34 HTTP requests using the actual served JavaScript with DOM doubles; separate backend suites had 79 HTTP observations and 29 actual stdio MCP comparisons. These groups overlap prior evidence and are not an additive total. A separate synthetic evaluation ran 11 CLI inputs and three integrity controls; the historical v1.5 held-out result remained NOT_EVALUABLE. The exact successor's Safari driver exited before a rendered session; no physical device, real browser download or fresh human acceptance was established. This does not claim that every earlier blank-file issue was closed.

Kimi located the original receipts; Winston checked six relevant historical receipt metadata identities across this batch and independently read the exact v3 ZIP and its 263 listed member hashes on 2 January. The original v3 results are preserved, not rerun.


## Historical 14 December 2026 · Independent local acceptance with preserved discrepancies

The private R3 candidate `30fa371f` recorded an actual independent local acceptance run: **1,395/1,399 raw checks**. Four mismatches were adjudicated without rewriting their original results. The first fixture omitted a required matching issuer, so the calculation correctly refused comparison while independently supported overdue guidance survived. One observer missed a protocol-level error flag; the unchanged output confirmed refusal. Two fault stimuli never reached the worker, so their literal timeout/no-file checks remained failures. A separately precommitted follow-up delivered the stop signal, observed the stopped process, then verified timeout, cleanup and absence of an artifact. The adjudicated local verdict was PASS, not a 1,399/1,399 raw pass.

A real same-process expiry check crossed the recorded deadline and returned REQUEST_EXPIRED for commit, TRANSFER_UNAVAILABLE for read. The producer's transfer controls accepted 11,999,999 and 12,000,000 bytes but refused 12,000,001; 511/512 semantic revisions were accepted while 513 was rejected. These are explicit scoped boundary controls, not a provider or native host limit.

On 2 January the exact 17,521,173-byte original package digest matched; all **3,074/3,074** listed package members matched. The original receiver summary and observed measurements were read back; no protected evaluation inputs were reopened, no fresh user study or product run was made. External host, unaided applicant and overall release gates remained open.

## Historical 9–10 December 2026 · Ready must mean the file can actually be saved

Earlier R6 candidate `8ac31c8` received a scoped independent local PASS: 41 paired transport steps, 82 operation responses and 15 Guided UI predicates. A subsequent controller audit found a genuine closure defect. Four legal 200-character source labels and two date mismatches produced a 1,076-character explanation, beyond the frozen 800-character output limit. Both HTTP and local MCP reported ARTIFACT_READY while verification and description failed; the actual HTTP save returned 422. The synthetic control saved normally. The defect was output closure, not demonstrated incorrect underwriting arithmetic.

The original writer preserved R6 and the eight frozen schemas, bounded the explanation without losing the complete source labels, and corrected an intermediate adapter-version regression. On successor `c3f923c` the same example produced 298 characters. The recorded producer passed 2,236/2,236 checks across 30 cases, 431 wire calls and six fresh-process reopens. An independent local receiver then recorded 41/41 paired transport parity, 12/12 storage predicates and 64/64 Chromium predicates across two journeys. First and corrected files reopened after restart; stale writes returned 409. Its original strict protocol score was **828/856**, with all 28 mismatches retained as one recurring literal adapter-documentation discrepancy, not silently recast as passes. A version erratum identifies the distinct executable and server identifiers. The external applicant, intended private host and overall acceptance gates remained open.

On 2 January the original R6 release, controller audit and successor release archive digests matched; 1,726, 17 and 1,311 indexed members respectively matched their original hashes. The actual controller save/verification records, successor producer summary and frozen independent verdict were inspected without executing the private product. These historical receipts and their distinct scopes are not a new runtime or underwriting approval claim.

## Historical 11–12 December 2026 · Transport and approval are separate from applicant economics

The direct post-NEG01 local dual-path candidate `e39ae38` preserved the standalone and original read-only companion routes and added an explicit opt-in lifecycle. Its independent review retained 434/436 literal successes. One discrepancy concerned two surface-specific hashes: six differing JSON identity/lineage paths were independently bound while the business values agreed. The other was a genuine missing application-channel field: the expected readiness was too optimistic; the actual REVIEW_REQUIRED was appropriate. A separately frozen case with an explicit branch reached the expected readiness. Both raw observations remained in the original record. Separate synthetic OS profiles, local approval, fresh-process reopen and path-specific exact export bytes were observed. During a real process death with a 33,344-byte SQLite rollback journal, zero official revisions escaped; a retry saved exactly one.

The following private Frontier R2 `728c9e7` addressed a transport bottleneck without changing those protected financial rules. In the producer stress comparison, peak JSON-RPC message size declined from 32,000,743 to 524,912 bytes using staged transfer, with more calls and longer cumulative transfer time; it is not a latency win. A separate independent receiver recorded 671/671 scoped checks, including 149 compact calls with maximum request/response lengths 524,706/524,905 bytes, exact recovery of a 12,000,000-byte file and refusal at 12,000,001 bytes. Another pair of actual large saved files reopened in Chromium and retained their revision identity. The explicit local operator's approval yielded APPROVED_NOT_SAVED until the save actually committed; after a lost reply, history and retry established ALREADY_SAVED. The earlier rollback scenario remains a recurring control, not an added independent outcome count.

The original two release ZIPs matched their recorded digests on 2 January; 838 and 2,253 indexed entries respectively matched. The two frozen independent verdicts were read directly from those archives. This is historical local transport, authority and applicant evidence; native private host and unaided applicant acceptance remained unobserved, and the overall owner gate remained open. No new engineering run or release.

## Historical 23 December 2026 · A lower monthly payment can still leave an unfunded start

The original private applicant-action successor `a436dba5` (tree `0b68d9a9`) retained the earlier responsible-credit engine and began with an ordinary synthetic roof-repair need. It did not treat a narrative as evidence of actual loan terms. Two fictional offers for Rp15m principal and Rp14.7m need illustrate the distinction between funding and affordability. Offer A's Rp300,000 fee leaves exact initial funding; monthly payments of Rp1.425m over 12 months leave Rp75,000 monthly headroom before an income correction. Correcting only monthly income from Rp7.5m to Rp7.35m changes A to a Rp75,000 monthly deficit without changing payout. Offer B has Rp405,000 lower monthly payments but six additional payments, a larger one-time deduction and Rp180,000 initial funding gap. Its total scheduled payments plus fee are Rp18.84m versus Rp17.4m for A. B's Rp330,000 positive monthly room does not cure the upfront deficit. The scenario remains read-only, and both preparation paths are held for resolution rather than interpreted as a lender decision.

The original writer also reproduced a more fundamental save defect: cutting the first write on `01056314` could cause an unsaved draft to become a false predecessor. The corrected lineage `8534bcfb`→`a436dba5` left no persisted versions and no predecessor after a pre-write cut; a separate real write with lost acknowledgment was reconciled by reading exactly one saved version, not duplicating it. Cutting a subsequent revision before write retained the two valid earlier revisions and withheld the text file. An obsolete successful scenario reply was discarded after edit, and new applicants remained isolated.

On the final candidate the original producer recorded 11 distinct variations and 71 numerical comparisons, first browser JSON revisions of 28,228 and 30,854 bytes, and a 3,624-byte editable text plan, all tied to their saved scope. Separate local MCP 0.7.0 exposed 14 actually called tools and 83 RPC including initialization/catalog. Output semantics agreed across browser and local MCP; transport-specific raw hashes differed, while each channel's first/reopened bytes matched. Authorization remained separate from save, retry idempotent, obsolete approval denied, and other-profile access refused. The later 0.8.0 wrapper is separate and already documented; the earlier 419 rejection matrix was not rerun on this candidate.

The original 8,886,120-byte producer archive digest matched on 2 January. Twenty selected permissible indexed artifacts, logs and recovery records matched, including both first JSON files, the first text file and the two local MCP files. The original receipt records a clean 75-commit bundle restoration, not a fresh execution in this readback. Remaining private native, independent human, lender and production acceptance were not established. No applicant data, underlying private source or frozen expected answers are released.

## Historical 24 December 2026 · Independent correction leaves monthly room unchanged

The prior independent CP01–03 automated receiver on the exact `a436dba5` applicant-action build exercised a separate synthetic credit quote. The original two first JSON exports, subsequently preserved in a private engineering card, record a Rp12.4m principal and Rp11.9m upfront need. A corrected upfront fee from Rp372,000 to Rp558,000 lowered net proceeds from Rp12.028m to Rp11.842m. The initial Rp128,000 excess became a Rp58,000 deficit, while monthly cash remained exactly Rp84,000 and the preparation status remained REVIEW_REQUIRED. The preparing action changed to pause, not approval or bank refusal. Both exact files were checked against the archived receipt; this is the distinct independent receiver case, not another execution of the producer roof example above.

The original independent receipt records 34/34 arithmetic fields, six original assertions retained and one replaced, a pre-server interruption leaving one version, one retry adding exactly the second version, and both first JSONs matching storage after restart. The first text summary omitted a separate scheduled subtotal; the engineering review also found that a changed assertion identifier could be mistaken for a new source. Both limitations remained visible. Three read-only specialists later checked the curation, not an additional product run.

On 2 January the exact 780,563-byte engineering-card archive digest and all nine indexed payload/manifest entries matched. The actual two stored JSON files were read to verify the corrected payout and unchanged monthly room. The original external runnable/private evidence distribution remained restricted, prior native host binding absent and human acceptance NOT_RUN. The card's historical scoped editorial readiness is not authorization to redistribute it, a new independent runtime result, or a credit approval. The separate original independent CP01, CP02 and CP03 archives have now also been recovered byte-identically; 4/10, 6/94 and 10/39 selected index members matched. The actual CP03 comparison log records 17/17 numerical fields per revision and both first export bytes matching saved SQLite. The original MCP pair status is PAIR_VERIFIED; both original first/prior file digests equal the card copies above. These are additional custody checks on the same independent historical run, not another 34-field test or new acceptance.

## Historical September–December 2026 — exact recovery, experimental acceptance and portability

### 25 September: a reproducible result does not change Git identity

Original runtime 0.3.1 recovery found a clean current checkout at `e15aa5cbd8874f0dd1582b3b49269a7c9ead0285`. The previously reported `3029c8dba131860dde9c3639d30e3e5ad19a129b` was its ancestor, not its HEAD. The original operator explicitly preserved that distinction. The recovery recorded 45 source/evidence identities and 28 component mappings; the actual archived test output records 23 tests, 0.124 seconds, OK. In separate fresh synthetic CLI executions, the positive route exited 0 and produced five artifacts; negative N5 exited 4, FAIL_CLOSED, produced four failure/recovery artifacts and **no decision packet**. The original operator reported canonical output hashes matched. This harvest read the original receipts and test output, not the underlying decision packets; no new execution or independent human acceptance.

Original controller receipt SHA-256 `68f7298b7e90c1f83531eb7ee28e2b65b2bf2e654dd640c41b154b20c5c84f1a`, execution evidence `65932d2e6b83d20d99749ea5a814547c5d549935d955a8e30960372b4d1e52a0`, test log `7e909e17ac48b1d4e0816c05ee143905761395607c7f857ddbe9ba30e9336154`.

### 28 November: an experimental build and scoped mini-evaluation

This work came from the owner's earlier exploratory, compute-constrained period. In retrospect the owner recalls that GPT did not recommend committing to a full product build at the time and available compute/tokens were inadequate; the exact allowance was not recorded. The objective remained experimental, with serious product development beginning later during the ten-seat phase according to the owner. This is retrospective context, not a contemporaneously measured resource or model-recommendation claim.

The historical Director adjudication for exact private candidate `e53a8cc58c3a52ca32138a2c6edd3a78162b5918` / tree `c65ec4801277c8cb33b00150a9c11aa975b47624` was ENGINEERING_COMPLETE within the frozen contract, independent G7-FRESH PASS, overall HOLD. G7 was a scoped mini-evaluation, not a verdict on the entire product: eight families, 31 paired local HTTP/stdio MCP steps and 62 responses; no case was dropped. Existing facility expiry and requested temporary-credit expiry were separate facts. Missing prospective context could downgrade readiness without erasing supported WAIT/ABSTAIN advice. A conflicting predecessor with valid-looking identity but different digest was refused.

The first launcher failed before any case request because the transport harness had a Popen client AttributeError. The original pre-case patch descriptor records a transport-only correction, preserved first attempt, and unchanged frozen cases/predicates. First case response at 01:33:39 WIB and review complete at 01:33:51 WIB describe the observed 12-second case-execution window, not end-to-end engineering/model runtime. The sealed package recorded E13 AWAITING_SEALED_VERIFICATION; its separate continuation records E13 PASS. The original sealed bytes were not rewritten. Human/actual host remained unobserved, research partial, owner signoff pending.

Original Director receipt SHA-256 `a83ecfbfdf6932161d36237dbb122709eacd15628da5aee34f865cb4121a0118`; release ZIP `29718c27ad1a91955ac39a3f45c3acaf2815a68498828d66be54990c3de7faf1`; separate continuation `5eff01b8ef02a3f120595262f0019fe9ec46b7b9e5b085c97c0a316d03c0ba56`. Seven permitted indexed members matched at the 2 January evidence harvest, including the original aggregate acceptance and pre-case descriptor. No raw independent cases, oracle or predicate bodies were published or rerun.

### 21 December: same-seat cross-architecture execution

A distinct original technical restoration used ARM64 Mac hardware and isolated local QEMU Linux x86-64, no external NIC, Linux 6.12.117/Python 3.12.3/Git 2.43.0. The original launcher restored exact candidate `357c1a6c101a7623dfda2351d210a716616d1425` / tree `fd1907fddac27a7cfa6f0f14d7316333a880e236` and installed six bundled wheels without a network index. Before/after commit, tree and clean state matched. One read-only loopback HTTP pair returned 200 PAIR_VERIFIED on already archived outputs. No new economic case, recipient acceptance, browser/MCP/native review or source mutation. The original receipt records QEMU exit zero after cleanup; the original response body was not recovered during this harvest.

Original restore receipt `135fadb474c3ab9b07a8c3fc7274814758b5263c7f107ce9970f3c28fec5e389`, producer H3 `df6fd00da39da39b1a36394938912a20925eca119f80ed00a938de1a073f56d7`, offline kit `994a8908450c4829c81d4a5c31872c509219408c5b21ce6af0b8d1d921841b88`. Five selected indexed members matched including the bundle and two opaque original JSON artifacts. This is source/receipt readback of the original run, not a fresh restore. Historical experiments, current reviewer editions and real lending decisions are separate claims.


## Historical 4 December 2026 · Guide the applicant without replacing the financial engine

The earlier private ship-first R3 candidate `6980ff0b` preserved a failed boolean comparator (literal True incorrectly rejected against True), an invalid overlapping timing comparison, and an oversized-payload probe that initially returned EPIPE. The producer corrected strict boolean evaluation without changing expected results, used a separate serial timing comparison, and observed HTTP 413 on the corrected oversized probe. Overall HOLD remained; later native R30 and unobserved routes were not silently closed.

The separate same-writer guided successor `50857fa6` offered one editable starting request across six supported routes, with amount/source/date questions as needed and a full worksheet still available. The original 64/64 local producer GUI predicates and 22/22 complete response payload parity checks report identical financial-engine responses across the original and guided routes. A draft could survive navigation; discarding an unfinished correction retained the exact previously prepared revision. Unknown or skipped fields were not zero-filled. One fictional quote correction retained payments including fees Rp14.5m, cost above principal Rp6.5m, net received Rp7.9m and cash gap −Rp2.1m. Those figures support separation of funding and cost, not a bank decision.

On 2 January the two original H3 receipts and both archive digests matched. The guided archive contained 583 central entries; its original manifest and ten selected indexed items matched. Three child downloads were identical at 26,711 bytes and five retained-parent copies at 24,694 bytes matched, including original, restart and picker states. The original observation and parity aggregate bytes record 64/64 and 22/22 explicitly. A distinct same-writer cold retest had its own different file digests and is not merged with this set. The earlier 64/64 is not the later independent R6 receiver's 64/64. No new product test, native ChatGPT acceptance, real applicant or lending decision, or private source release.


## Historical 29–30 November 2026 · Independent guided-route closure is not overall product acceptance

The isolated private UX successor `c2fc3e27` preserved the financial calculation semantics while improving guidance across six routes and narrow keyboard controls. The producer recorded 99 rendered checks, 46 observed exports and 19 full cross-version semantics/identity comparisons. A separate independent receiver froze eight fresh input templates before inspecting the relevant product output and recorded 66/66 scoped predicates across three families (16, 14, 36), actual local browser/service and restart. The initial narrow observer run was partial; a wait selector blocked under CSP. Only the observer locator was repaired; the frozen product, inputs, expected outcomes and CSP stayed unchanged. The completed observer found no material in-scope defect.

The original post-seal producer recorded 18 checks with exact local and portable reopens, refusal by the mismatched old evaluator (422 VERSION_INCOMPATIBLE), and matching replay on the intended evaluator. The earlier legacy literal comparison remained 504/505 with one disclosed normative disagreement, not silently rewritten. The Director separately performed install-only offline verification and recorded the scoped engineering UX closure. Intended applicant, original native host and remaining overall acceptance gates stayed open. STOP_ENGINEERING and HOLD_OVERALL are compatible decisions.

On 2 January the original 38,037-byte continuation receipt, 15,352-byte Director closure and 37,751-byte original-history manifest matched their exact digests. The 30,672,103-byte release archive and fallback bundle matched historical provider metadata, not a new raw readback or restore. The archived inner manifests, actual file hashes and runtime verification are attributed to those original receipts. No new test, protected case inspection, source release or human/lender acceptance. This is separate from the earlier G7 experimental receiver and both the December 4 guided producer and later independent R6.

## Historical 9 December 2026 · Future-dated evidence must not establish present affordability

A Director adjudication found two distinct semantic defects in the preserved responsible-credit lineage. In the recovered synthetic service-call comparison, changing only the income assertion's as-of date from 26 November 2026 to 1 January 2030 left the November 2026 decision cutoff, all 17 official arithmetic entries, evidence binding and PROCEED_WITH_ACTIONS result unchanged. That is a material historical counterexample: a known amount is not automatically admissible evidence for today's affordability. The decision also established a separate diagnostic defect: when only income was missing, REVIEW_REQUIRED and withheld official arithmetic were correct, but two explanations incorrectly said the complete loan quote was incomplete. The applicant would be directed to correct the wrong thing.

The recorded decision retained the original frozen baseline `c2fc3e272cb2709f5c8bd335f916920d74a1377d`. Five relevant implementation files were identical in that historical baseline, R3 and the selected Guided base `50857fa63134299432706b4002c8a5a1cacce406`. This was static carry-forward evidence and a recovered service-call result, not a new Guided HTTP/browser failure. The Director chose a targeted semantic amendment rather than a financial-engine rewrite or a universal evidence-age rule.

The proposed read-only quote description separates useful offer information from the withheld readiness decision. The original disclosed **contract example**, not a new product result, uses Rp6m principal, Rp600k per month for 12 months and Rp100k initial fee. This yields installments Rp7.2m, installments plus fees Rp7.3m, total cost above principal Rp1.3m and net Rp5.9m. With fee deducted, cash received is Rp5.9m and separate fee payment is zero. These six values can be described without treating missing or future-dated income as proof of present affordability. The official readiness group remains withheld when its governing evidence is unavailable.

On 2 January 2027, Winston matched the original Director decision, contract handoff ZIP, partial original custody ZIP and H3 bytes against their stored digests. The standalone decision was byte-identical to its archived copy; eight selected handoff entries and five selected custody entries matched indexed digests. Original completion audit maps 20 requirements, 24 test families and 40 disclosed cases; it explicitly records **zero new product runtime tests and no independent acceptance**. The historical decision and arithmetic design do not certify implementation on a later revision. T060/T062 remained unobserved and T064 HOLD_OVERALL in this decision. Original raw inputs and protected test/contract payloads were not disclosed or used as executable new tests.
