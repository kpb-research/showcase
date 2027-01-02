# Receipt-driven AI-assisted engineering

I started with manual steering: describe an intended outcome, test the implementation, correct misunderstandings and check the actual result. As the portfolio grew, repeated context reconstruction and handoffs became a bottleneck.

The current workflow separates three steps:

1. **Plan and bind evidence.** Specify the intended user outcome, exact relevant sources and acceptance gate before implementation.
2. **Route by task complexity.** Decompose work at meaningful boundaries. Use smaller reasoning efforts for well-defined changes and greater effort for difficult integration and ambiguity. Reuse the same checkout and relevant context where possible; avoid parallel writers.
3. **Execute and read back.** Use an operator to select the correct project and session, dispatch once, and return a checkpoint. The controller reviews the receipt before the next increment. The receipt records observed identity, results, limitations and recovery state. Independent receivers evaluate frozen candidates when the acceptance question warrants it.

In the late-stage portfolio sprint, I estimate roughly 80–90% of project-run decisions were directed through Dots, with Codex carrying out the engineering. Chat and Work were used when they added value. This is an operational estimate, separate from the measured Work/Codex profile and run totals.

Different assistant conversations can act as controller and engineering reviewer. Scheduled receipt checks and a shared queue reduce copy/paste and allow handoffs between authorized environments. Responses have sometimes been delayed or absent. The queue therefore uses an explicit checkpoint and verifies delivery rather than assuming native agent-to-agent coordination. Dispatch, recipient-readable receipt custody and candidate acceptance are separate checks. When a controller cannot reach a cleared receipt, an authorized decision-critical summary and the missing locator preserve continuity without inventing an acceptance result. Before closing a lane, the controller asks one concrete question: what fresh counterexample or user-facing defect could still change the decision? A useful answer becomes a bounded next increment; otherwise the existing evidence supports stopping.

## Choose the next engineering move

These are working patterns, not slash commands or an automatically installed mode. Choose the smallest one that can change the decision.

| Situation | First move | Finish when |
| --- | --- | --- |
| User-facing behavior is wrong | Reproduce the actual first result; separate domain arithmetic, model interpretation, host verification and presentation. | A focused regression reaches the expected result without changing unrelated behavior. |
| A product decision is not yet clear | Bind source facts, compare alternatives and identify the one missing fact that could change the recommendation. | The owner can decide, or the uncertainty remains explicitly withheld. |
| A long-running task is interrupted | Read the exact candidate, last checkpoint and receipt. Keep the same writer and verified state. | One authorized continuation is established without recreating accepted work. |
| An independent reviewer disagrees | Retain the failure; test the discriminating condition before another repair. | The reviewer can distinguish success from the original failure on the relevant candidate. |
| The next increment is complete | Verify the exposed artifact/source, record scope and publish only the cleared release. | Exact evidence and the stated release gate agree. |

Kimi coordinates the product and presentation; Winston challenges engineering and evidence; Codex carries out the bounded implementation. The owner sets material outcomes and release authority. Parallelize genuinely separate questions, not competing changes to one candidate. The [runnable tool guide](tools/README.md) shows the checks a reviewer can try, and the [chronology](HISTORY.md) records how this workflow developed.

## Public release gate

For new public reviewer releases I require hosted CI PASS on the exact PR head before merge, verify the intended target and expected-head guard, then read back the merged tree and confirm hosted main CI. Eight latest reviewer PRs followed this process. [Current exact release evidence](RELEASE-EVIDENCE.md) records ten green public main revisions; earlier milestones without hosted CI remain accurately labeled. A green build is a reproducibility gate, not human or native product acceptance.

## Bounded operator observations

Three Sky Dive-assisted operator trials on December 26 reached their intended local curation or advisory outputs. Operator-reported setup through verified dispatch was approximately 19–51 seconds; the corresponding Codex turns completed in 81–88 seconds. The trials had different setup requirements and included human intervention. These are descriptive observations, not a controlled speed or reliability benchmark. The owner initiated these operator handoffs. [Sky Dive and Dot adjudication protocol](SKYDIVE.md) shows the compact operator instruction, stop conditions and receipt used to keep the next step verifiable.

Stable context and focused receipts may also reduce costly repeated source discovery. A recorded receiver run reported 98.3% input cache reuse. A separate measured sample of nine execution profiles reported 97.2% weighted input cache reuse. Neither figure is a portfolio-wide current cache ratio, and the causal savings from the receipt workflow have not been isolated in a controlled experiment.

The goal is useful, verifiable work per unit of time and compute, not artificially increasing token, commit or task counts. [Selected long-horizon run measurements and failure-to-repair evidence](LONG-HORIZON-EVIDENCE.md) explain the measured scope and remaining first-pass convergence gap. Private source records, account details and test oracles remain excluded.

## Runnable supporting evidence

[Continuation receipt reviewer](https://github.com/kpb-research/continuation-receipt-reviewer) publishes the original offline proposal helper and seven original unit tests, a fictional lane index, one fresh-process CLI test covering replay and rejection controls, and the static AI Field Lab exhibit. The helper checks a receipt predecessor and exact candidate IDs, rejects changed duplicate receipts, and prevents a review-stage proposal from naming a different candidate. It does not dispatch agents, authenticate evidence, inspect actual Git objects, persist state or establish native collaboration. The Field Lab appendix uses illustrative examples and has no measured telemetry or external resources.

## Documentation references

The public guide uses the concise entry and reproduction-focused reporting of [OpenAI Codex](https://github.com/openai/codex) as an editorial reference, and Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack) as an example of organizing methods by the task they solve. The KPB workflow and tools here are original; no third-party skill or implementation was copied, imported or presented as native. Their comparison reinforces the existing emphasis on a concrete defect, bounded repair, independent verification and clear remaining limits. The [failure-to-regression map](CONTRIBUTIONS.md#failure-to-regression-current-delta) identifies what this portfolio actually implements and what still needs evidence.


## Historical recovery packaging · Verify storage before claiming persistence

On 21 December 2026, the SME producer's original Cloud workspace, workspace root and temporary directory all failed a write probe with a read-only filesystem error. Rather than count another view of the same disk as an independent receiver, the producer prepared a private single-package launcher for the unchanged `5e88bde7` prototype. The archived verification ran the existing checker against 14 previously downloaded synthetic files in recorded order; altered export, replaced input and duplicate-save controls were refused. A received-kit smoke correctly refused an unverified temporary filesystem. The Linux dependency dry-run resolved locked tools without installing them.

On 2 January the original outer archive digest matched the dated receipt and all seven manifest entries inside matched; launcher, verifier and active inner archive were retained. This is historical packaging and failure-diagnosis evidence: receiver storage, device reboot, physical macOS/Windows execution and human acceptance remained NOT_RUN. A prepared recovery kit and an independent durable outcome are different claims. The original product was not changed for this handoff.

## Historical 7 December 2026 · Passing automation can still be unnecessary

The original optional preparation helper was deliberately tested against missing sealed inputs: before the targeted repair it returned a replacement preparation instead of withholding; the patched historical rc.1 recorded 26/26 frozen tests and 9/9 supplementary controls. An independent reviewer reproduced those tests yet found three unclosed cases: known failure diagnosis lost at zero cap; required predicates omitted while the helper still returned PREPARED; and a stale sealed instruction accepted after consistent relabeling. Passing the original suite did not make the extra orchestration useful.

The judgment-led successor removed the problematic helper from the installable package instead of adding another self-attestation layer. Across nine frozen ordinary-language preparation requests, the baseline, rc.1 and initial successor each obtained eight PASS and one effort-only PARTIAL; the extra mechanism did not establish substantive uplift. A separate final three-case copyability check passed. The terminal historical package `e85199cf` was ready for adoption but not installed or invoked; no rollout or measured cost advantage is claimed. The original frozen independent verdict and 23,301-byte final package hashes were matched in archival custody on 2 January. Direct same-writer continuation remains the default when a separate handoff adds no demonstrated value.

## Historical 9 December 2026 · A concurrent register edit is not a lost update

An original guarded register append encountered a concurrent revision mismatch. A fresh read revealed an unrelated SME entry, so the operator wrote the one authorized Web pointer against the new revision and verified that the concurrent entry remained intact. A separate attempted change to an interim checkpoint was refused; a terminal receipt preserved the prior checkpoint digest. The original readback record explicitly shows a single pointer and preservation of the preceding addition, with recipient acknowledgment still unknown. This is a historical coordination readback, not a software run, actual recipient acceptance, or a claim that every concurrent write is safe.

## Historical 7–8 December 2026 · Installation is not behavioral acceptance

A recorded native team plugin v0.2.1 pilot ran two separate ordinary chats with the same UI plugin mention. The positive path passed 7/7; the negative path passed only 2/3. Although it recognized missing authority, it still returned ready-to-copy implementation instructions and a permission-granting template that the input did not authorize. A HOLD label did not neutralize the actionable output. No actual dispatch was observed. This is a distinct native product surface observation, not the earlier static optional-preparation helper evaluation.

The subsequent private admin deployment of v0.2.3 recorded an in-place update, enabled/default installed state and four displayed skills. The separate v0.3.0 rollout recorded five displayed skills, the same existing plugin identity per workspace and matching 77/77 downloaded source files in the historical receipts. The preserved rollback was not activated. The candidate declares adaptive effort and fallback rules; these are source rules, not evidence that a backend model selector changed reasoning effort or achieved savings. The prior negative pilot was not retroactively converted into PASS merely because installation succeeded.

On 2 January the original 395,423-byte delivery ZIP and all 11 indexed entries matched; its embedded 182,456-byte candidate matched the archived digest. Original separate test logs recorded 35, five and 50 passing checks in 2.068, 0.004 and 0.012 seconds respectively. The original negative pilot and deployment text were read back. This is historical package/distribution evidence and a behavioral safety counterexample. Per-seat invocation, current account configuration, autonomous dispatch, and general native behavior of the newer package remain separate unverified claims. No customer identities, account identifiers or private source are released.

## Historical 4–5 December 2026 — verify the delivered object before claiming success

Before the later production-rule experiments, the owner directed a separate evidence-gate research stage: 33 recorded cases, 24 candidate mechanisms across 11 lanes. The original Stage 01 receipt records 5/5 archive checks and 24/24 recomputed **rubric scores**, not 24 successful software tests. A subsequent frozen comparison reconciled the 24 candidates against 82 comparison rows, with 16 non-blind baseline checks covering 10 lanes. One mechanism was selected for a possible pilot; four synthetic fixtures and a protocol were frozen. No experimental arms had run and no causal uplift was measured.

The decision was informed by observed distinctions: a successful response after failed case selection could return the wrong entity; a corrected document could retain unrelated paragraphs; and a written economic correction could leave the operative export values stale. Acknowledgment, no-op and approval therefore needed separate checks tied to an exact object, revision, output body and authorized scope, rather than a success label alone.

On 2 January 2027, Winston re-read the two original private receipts byte-for-byte; their SHA-256 digests match the retained record: Stage 01 `047fa9e4a8dba07454a38960fc41b673ed3c5206fcf548f58893a177eee188c0`; Stage 02B `9a4def47c535429e751f7c18c7348cf7b33955611780998cd21eaf5d622fae70`. These are historical research dispositions, not a new test or an accepted production-rule installation. Actual model/effort and workspace portability were not verified. The private rubric, fixtures, oracle and source remain unpublished.

### 5–7 December — planned comparison declined before execution

The original 5 December controller preflight records an **INCOMPARABLE** earlier attempt: shared coordinator filesystem meant isolation of the experimental arms had not been established. The recorded denominator was 0/8 assignments, 0/4 paired comparisons and 0/5 scored units. A subsequent runner-side preflight was explicitly NOT_RUN; no attempt ID, new launch, measured token consumption or arm-level result existed. Design limits do not establish enforcement or measured compute. The team preserved the frozen experiment rather than report an uplift from an incomparable run.

The later docs-only 7 December playbook archive was independently retrieved on 2 January 2027 (6,637 bytes, SHA-256 `2a05fce0d1e1050d303dd1c051ce8653828af5ffd06a4d53cdbb95d89c997b9b`); both Markdown member hashes matched its internal manifest and ZIP CRC passed. The 5 December native document was separately read and exported to DOCX, confirming the recorded statuses and denominators. The planned experimental conditions and underlying private protocol remain controlled. No new experiment or runtime comparison occurred in this evidence harvest.

## Historical 1 December 2026 — missing installed validator, verified archive recovery

An early standalone Controller Continuity v1.3.0 candidate extended the sealed v1.2.0 package without replacing the existing contract. The original release receipt records 14 of 16 upstream files preserved, two changed and five added: an explicit terminal receipt, evidence/telemetry obligations, checkpoint readback and read-only duplicate/conflict planning. The original archived logs record 13/13 H1 tests, 11 completed H2 methods in an interrupted suite plus three targeted remaining methods (14 distinct in the original receipt), and 25/25 synthetic H3 methods. These are packaging and offline validation, not native platform acceptance.

The actual historical maintainer encountered an installed-path ENOENT: the old helper was available, but the installed H2 version did not contain the required H3 validator. Instead of pretending the new version was installed or writing to that slot, the maintainer used the exact pinned member from the already sealed H3 candidate archive. The original maintainer receipt records a read-only consistency check of the terminal receipt against six independently downloaded raw evidence artifacts: exit 0, consistent true, six matching, zero errors. The intended host's installed-path gate stayed blocked. A standalone package check is not evidence of a cross-workspace install, native invocation or automatic ingestion.

On 2 January 2027, the exact original candidate, validation, upstream and maintainer response archive hashes matched; their ZIP central directories contained 21, 10, 16 and four members respectively. The original release and maintainer receipt hashes and four archived test logs were also read. Original SHA-256: candidate `c1fd9ca86b2b36b5b6ff13307506e78ed588c600c873c2e2fbfb980f5d684da6`, validation `032c41cf71ff11a5572df641472a0b0e26beccca54a64dada366999db01c8986`, upstream `3fe48e2ee7188b6fcf4555b4d5cb26c018af04cb6a1d1c8e924a499892b5fdc0`, response `c9330c36ef55ad7af3b85e5a72a23f6d9ba93d1ad2d0a124e52a72d6ec27efa1`. No new invocation or installation occurred. The public [offline receipt tooling](tools/workflow-receipts/README.md) is a sanitized subset, not these private archives or a native deployment.


## Historical 4–5 December 2026 · Local skill behavior, installed catalog and native invocation are separate gates

The production-standards pilot `aabe6567` was authorized as one reversible receiver trial. Its local source runtime selected between two synthetic paused work units tied at impact 8, choosing the one with an estimated effort of three rather than four minutes. These were input effort estimates, not measured savings. Six negative controls held: acknowledgment without a result, applicable STOP, duplicate-operation formatting change, stale authority, unknown effect and wrong origin. The saved checkpoint reopened; a second local write matched the existing one. No remote transport trial or duplicate dispatch occurred.

The subsequent receiver record reports that one exact package was uploaded and shown installed in the native catalog, while the other retained its older version because the upload chooser could not accept the required package. Neither native skill invocation was tested. Disposition remained SOURCE_RUNTIME_ONLY and PILOT_BLOCKED, not a native or multiplayer pass. This preceded the separately documented later administrative rollout.

On 2 January the original owner adoption, H3, successor receipt and both original intake/receiver archive digests matched. All seven and five respective archive members decoded with valid CRC; six and four indexed payloads matched their original hashes and lengths. The local ranking/sort check remains bounded evidence; neither installation UI nor this archive readback proves automatic backend model selection, a cross-account trigger, a human result or a native dispatch.
