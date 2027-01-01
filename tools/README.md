# Engineering tools

These are small original tools and source-available excerpts used to make reviews and handoffs more explicit. They are not one installed plugin, and they cannot grant authority or automatically dispatch a coding agent.

## Choose a tool

| When you need to… | Use | What you can verify |
| --- | --- | --- |
| Decide whether a failed or uncertain phase can move forward | [Phase Advisor](phase-advisor/README.md) | A fictional failure remains held when effect or successor authority is unresolved. |
| Check a handoff, immutable prompt or a receipt against its local evidence | [Workflow receipt tooling](workflow-receipts/README.md) | Candidate binding, duplicate and conflict checks, and local file consistency. |
| See whether a previously positive claim still matches a corrected revision | [Bukti Kerja](bukti-kerja/README.md) | A prior matching claim becomes unproven when its target revision changes, while the earlier evidence survives. |
| Reproduce a stale or changed duplicate receipt with real source | [Continuation receipt reviewer](https://github.com/kpb-research/continuation-receipt-reviewer) | Bounded replay and predecessor consistency in a fresh process. |

Start with a single failure, not the entire stack. Each tool has separate instructions and documented limits.

## Try one from a Showcase checkout

To check the decision or receipt contracts, use Python (no credentials or network required by these commands):

```sh
cd tools/phase-advisor
python3 -B -m unittest discover -s tests -v
```

Or, from the repository root:

```sh
cd tools/workflow-receipts
python3 -B scripts/validate_handoff.py fixtures/example-contract.json fixtures/example-receipt.json --readback-dir fixtures
```

For a visible revision exercise, open the [Bukti Kerja guide](bukti-kerja/README.md) and use its fictional sample. No API key is required.

## Method and boundaries

[The workflow](../WORKFLOW.md) explains when these checks are useful, and [engineering case notes](../ENGINEERING-CASE-NOTES.md) show the observed defects behind the method. A successful validator does not establish live identity, permission, dispatch, actual task execution, a native integration or human acceptance. Public source remains subject to the existing inspection and reproduction terms; no new redistribution license is granted.
