# Workflow handoff and receipt tooling

A sanitized, offline source subset derived from the Continuity H3 v1.3.0 and Dispatch v1.0.0 candidate packages. This is a reusable code and documentation snapshot, **not** either exact original package, a deployable agent, an installation, or an authorization. Production bindings, account and workspace identifiers, live sources, private operational rules, distribution metadata, and actual run evidence are deliberately absent. The schema namespace and fallback telemetry clause are generic; existing receipts must not be treated as compatible or edited in place.

## Run without credentials or network

Requires Python 3.10 or newer, standard library only.

```sh
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 -B scripts/validate_handoff.py fixtures/example-contract.json fixtures/example-receipt.json --readback-dir fixtures
python3 -B scripts/validate_run_receipt.py validate fixtures/example-run.json
```

The two templates are not finished dispatch or receipt records. Populate a copy with synthetic local data or use the supplied test fixtures. Keep operational receipts and values in their authorized store, not in this repository.

## What the checkers establish

- **Readiness and handoff:** compare a declared contract, actor/role and result record, and any supplied local readback. They do not validate live identity or access.
- **Dispatch consistency:** compare an immutable UTF-8 prompt and its SHA-256 to the current assignment, role, gate and exact receipt. Duplicate or uncertain sends are held. It does not send anything.
- **Run receipt and intake:** distinguish proposed activity, observed execution and acceptance. Match declared local file bytes and propose duplicate, conflicting or missing sequence dispositions without editing a registry.
- **Package and source checks:** verify declared bundle members without extraction; slice explicit UTF-8 inputs against an expected hash. Use only paths and content you are authorized to read. A display does not attest that a person read the source.

A tool reporting consistency has not authenticated authority, identity, remote bytes, a test run, or release. The operator must establish those separately before acting.
