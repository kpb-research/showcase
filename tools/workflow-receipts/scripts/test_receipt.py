"""Synthetic receipt consistency and chained intake checks."""
import copy
import hashlib
import json
from pathlib import Path
import unittest

from validate_run_receipt import check, plan


class ReceiptTest(unittest.TestCase):
    def setUp(self):
        self.path = Path(__file__).resolve().parents[1] / 'fixtures' / 'example-run.json'
        self.raw = self.path.read_bytes()
        self.receipt = json.loads(self.raw)
        fields = ('lane', 'task_id', 'destination', 'scope', 'candidate_identity')
        self.index = {'assignments': {self.receipt['assignment_id']: {k: self.receipt[k] for k in fields}}}

    def test_synthetic_receipt(self):
        errors, _, _ = check(self.receipt)
        self.assertEqual(errors, [])

    def test_unknown_cannot_claim_numeric_usage(self):
        self.receipt['telemetry']['input_tokens']['value'] = 123
        errors, _, _ = check(self.receipt)
        self.assertIn('input_tokens unknown/N/A must be null', errors)

    def test_parent_link_checked(self):
        second = copy.deepcopy(self.receipt)
        second.update(receipt_id='sample-receipt-2', sequence=2,
                      previous_receipt_sha256=hashlib.sha256(self.raw).hexdigest())
        items = [(self.raw, self.receipt, 'first'), (json.dumps(second).encode(), second, 'second')]
        self.assertEqual([x['status'] for x in plan(self.index, items)['proposed']], ['PROPOSED_INTAKE_ONLY'] * 2)
        second['previous_receipt_sha256'] = 'a' * 64
        items[1] = (json.dumps(second).encode(), second, 'second')
        self.assertEqual(plan(self.index, items)['proposed'][1]['status'], 'GAP_OR_FORK')
