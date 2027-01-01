"""Black-box CLI checks. Set KPB_PHASE_PATH to compare another checkout."""

import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


DEFAULT = Path(__file__).resolve().parents[1] / "scripts" / "phase.py"
SCRIPT = Path(os.environ.get("KPB_PHASE_PATH", DEFAULT)).resolve()
FACTS = dict(
    stage="TERMINAL", review="NONE", bound=True, effect_clear=True,
    artifact_bound=True, review_allowed=True, writer_granted=False,
    successor_granted=False, within_limits=True, material=False,
    new_evidence=False, independent_required=False,
)


class PhaseCLI(unittest.TestCase):
    def check(self, expected, *, raw=None, **changes):
        if raw is None:
            raw = json.dumps({**FACTS, **changes})
        run = subprocess.run(
            [sys.executable, "-IB", str(SCRIPT)], input=raw,
            text=True, capture_output=True, timeout=10,
        )
        self.assertEqual(run.returncode, 2 if expected == "HOLD_INPUT" else 0, run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(set(result), {"suggested_phase", "grants_authority", "dispatched"})
        self.assertIs(result["grants_authority"], False)
        self.assertIs(result["dispatched"], False)
        self.assertEqual(result["suggested_phase"], expected, raw)

    def test_bound_fail_survives_uncertain_effect(self):
        varying = sorted(FACTS.keys() - {"stage", "review", "bound", "effect_clear"})
        for bits in itertools.product((True, False), repeat=len(varying)):
            self.check("PRESERVE_FAIL_HOLD_RECONCILE", review="FAIL",
                       effect_clear=False, **dict(zip(varying, bits)))

    def test_no_transfer_or_interruption(self):
        self.check("HOLD_RECONCILE", bound=False, review="FAIL", effect_clear=False)
        self.check("HOLD_RECONCILE", bound=False, review="FAIL")
        self.check("HOLD_RECONCILE", effect_clear=False)
        self.check("HOLD_RECONCILE", stage="UNKNOWN", review="FAIL", effect_clear=False)
        self.check("DO_NOT_INTERRUPT", stage="ACTIVE", review="FAIL", effect_clear=False)
        self.check("DO_NOT_INTERRUPT", stage="ACTIVE", artifact_bound=False, effect_clear=False)

    def test_writer_needs_clear_effect_and_grant(self):
        ready = dict(artifact_bound=False, writer_granted=True)
        self.check("SAME_WRITER_START", stage="READY", **ready)
        self.check("SAME_WRITER_RESUME", stage="PAUSED", **ready)
        self.check("HOLD_RECONCILE", stage="PAUSED", effect_clear=False, **ready)
        self.check("HOLD_WRITER", stage="PAUSED", artifact_bound=False)

    def test_bound_output_can_be_wrong(self):
        # The first export is from the tested build but contains revision 1
        # instead of 2. Review supplies FAIL after inspecting it, not the CLI.
        self.check("POST_TERMINAL_REVIEW")
        self.check("HOLD_REVIEW", review_allowed=False)
        self.check("HOLD_ARTIFACT", artifact_bound=False)
        self.check("PRESERVE_FAIL", review="FAIL", material=True, new_evidence=True)
        self.check("PRESERVE_FAIL_HOLD_ARTIFACT", review="FAIL", artifact_bound=False)

    def test_successor_needs_both_grants_evidence_and_budget(self):
        release = dict(writer_granted=True, successor_granted=True,
                       material=True, new_evidence=True, within_limits=True)
        self.check("SEPARATE_SUCCESSOR", review="FAIL", **release)
        for flag in release:
            self.check("PRESERVE_FAIL", review="FAIL", **{**release, flag: False})

    def test_reuse_unchanged_model_pass(self):
        self.check("MODEL_SCOPE_ONLY", review="PASS")
        self.check("MODEL_SCOPE_ONLY_FORMAL_PENDING", review="PASS", independent_required=True)
        self.check("POST_TERMINAL_REVIEW", review="PASS", new_evidence=True)
        self.check("HOLD_CONFLICT", review="PASS", material=True)

    def test_strict_input(self):
        self.check("HOLD_INPUT", raw="{")
        self.check("HOLD_INPUT", raw='{"bound":false,' + json.dumps(FACTS)[1:])
        self.check("HOLD_INPUT", raw=json.dumps({k: v for k, v in FACTS.items() if k != "bound"}))
        self.check("HOLD_INPUT", effect_clear=1)
        self.check("HOLD_INPUT", writer_granted="false")
        self.check("HOLD_INPUT", extra=True)


if __name__ == "__main__":
    unittest.main()
