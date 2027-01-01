# Phase Advisor

An offline advisory helper for choosing the next step of an AI-assisted engineering task from already-resolved facts. It does not grant authority, launch an agent, access accounts, infer missing evidence or edit a repository.

## Try it

Python 3.9+; standard library only.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B scripts/phase.py <<'JSON'
{"stage":"TERMINAL","review":"FAIL","bound":true,"effect_clear":false,"artifact_bound":true,"review_allowed":true,"writer_granted":true,"successor_granted":false,"within_limits":true,"material":true,"new_evidence":true,"independent_required":false}
JSON
```

Expected: `PRESERVE_FAIL_HOLD_RECONCILE`, with both authority and dispatch false. The existing failure must survive an uncertain effect. Change only `effect_clear` to true; expected `PRESERVE_FAIL` because successor authority is absent.

## Source and evidence

The two original source/test files are byte-identical to the separately preserved January 1 reviewer tooling appendix. They are a narrow extracted component, not a complete production skill or a claim of native orchestration. The seven original test groups cover malformed input, uncertainty, writer continuity, artifact identity, independent acceptance and successor eligibility; run them yourself. Earlier validation is not a substitute for a fresh test.

| File | SHA-256 |
| --- | --- |
| [phase.py](scripts/phase.py) | `723cb929a2808547cfd755202333171320f96ad961bd6e7573dafe24cd147583` |
| [test_phase.py](tests/test_phase.py) | `7a8223cebb6c1d753ba4f67784f4f18261c9eb5bfe775bb11e34ae2753cb3e2d` |

Available for inspection and synthetic reproduction alongside the public reviewer editions. No additional redistribution license is granted here.
