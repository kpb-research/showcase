#!/usr/bin/env python3
"""Synthetic offline regression tests; no external access or dispatch."""
import copy
import hashlib
from pathlib import Path
import unittest
from check_dispatch import check

CLAUSE = next(x for x in (Path(__file__).resolve().parents[1]/'references/telemetry-clause.md').read_text().splitlines() if x.startswith('**Persistence and telemetry:**'))
RAW = ('Synthetic fixture: complete instruction.\n\n'+CLAUSE+'\n').encode()
H = hashlib.sha256(RAW).hexdigest()
RECEIPT = 'a'*64


def fixture(action='CODEX_BUILD', role='WRITER', issuer='DIRECTOR'):
    recipient={'principal':'synthetic-account','workspace':'synthetic-workspace','session':'synthetic-task','role':role,'surface':'CODEX' if role=='WRITER' else 'CHAT'}
    common={'assignment_id':'TEST/SCOPE','decision_id':'D1','decision_revision':'1','issuer_role':issuer,'issuer_session':'synthetic-director','recipient':recipient,'candidate':'test-candidate','destination':'test-folder'}
    packet={**copy.deepcopy(common),'action':action,'reviewed_receipt_sha256':None,'review_input_sha256':None,'prompt_sha256':H,'prompt_bytes':len(RAW),'requested_model':'model-standard','pro_requested':False,'pro_authority_ref':None,'may_mutate':action in {'CODEX_BUILD','WORK_BUILD'}}
    current={**copy.deepcopy(common),'scope_status':'OPEN','next_action':action,'last_stopped_engineering_receipt_sha256':None,'director_reviewed_receipt_sha256':None,'review_input_sha256':None,'readiness':{k:'fixture:'+k for k in ['authority','recipient','access','capacity','transport','sole_writer','checkout_wip','budget','runtime']},'remaining_mutation_budget':'AUTHORIZED_WITHIN_SCOPE','freeze_ref':None,'independent_reviewer_ref':None,'pro_authority_ref':None,'seen_dispatch_keys':[],'submission_uncertain':False,'inflight_dispatch_key':None}
    return {'packet':packet,'current':current}

class DispatchTest(unittest.TestCase):
    def assertOK(self, rec, raw=RAW, approved_clause=None):
        result=check(rec,raw,approved_clause)
        self.assertEqual(result['status'],'CONSISTENT_FOR_AUTHORIZED_OPERATOR_REVIEW',result)
        return result
    def assertHold(self, rec, needle, raw=RAW, approved_clause=None):
        result=check(rec,raw,approved_clause)
        self.assertEqual(result['status'],'HOLD',result)
        self.assertTrue(any(needle in e for e in result['errors']),result)
    def test_direct_codex(self): self.assertOK(fixture())
    def test_initial_main_to_director(self): self.assertOK(fixture('DIRECTOR_INITIAL','DIRECTOR','MAIN'))
    def test_work_prep(self): self.assertOK(fixture('WORK_PREP','PREPARER'))
    def test_existing_work_writer(self): self.assertOK(fixture('WORK_BUILD','WRITER'))
    def test_isolated_packaging(self): self.assertOK(fixture('PACKAGE','PACKAGER'))
    def test_observation_runtime_missing(self):
        r=fixture('OBSERVATION','OBSERVER'); r['current']['readiness']['runtime']='UNKNOWN'; self.assertHold(r,'runtime')
    def test_prompt_exact(self): self.assertHold(fixture(),'prompt bytes/hash',RAW+b'changed')
    def test_telemetry_required_even_if_rehashed(self):
        r=fixture(); raw=b'No telemetry'; r['packet'].update(prompt_bytes=len(raw),prompt_sha256=hashlib.sha256(raw).hexdigest()); self.assertHold(r,'telemetry clause',raw)
    def test_approved_new_clause(self):
        r=fixture(); clause=b'Approved successor telemetry clause'; raw=b'Instruction\n'+clause+b'\n'; r['current']['approved_telemetry_clause_sha256']=hashlib.sha256(clause).hexdigest(); r['packet'].update(prompt_bytes=len(raw),prompt_sha256=hashlib.sha256(raw).hexdigest()); self.assertOK(r,raw,clause)
    def test_unapproved_new_clause(self):
        r=fixture(); self.assertHold(r,'alternate telemetry clause',approved_clause=b'changed')
    def test_recipient_mismatch(self):
        r=fixture(); r['packet']['recipient']['session']='other'; self.assertHold(r,'recipient not exact')
    def test_unknown_capacity(self):
        r=fixture(); r['current']['readiness']['capacity']='UNKNOWN'; self.assertHold(r,'capacity')
    def test_coordinator_not_director(self): self.assertHold(fixture(issuer='COORDINATOR'),'Coordinator cannot')
    def test_work_prep_no_live_mutation(self):
        r=fixture('WORK_PREP','PREPARER');r['packet']['may_mutate']=True;self.assertHold(r,'mutation incompatible')
    def test_budget_exhausted(self):
        r=fixture();r['current']['remaining_mutation_budget']='EXHAUSTED';self.assertHold(r,'budget not established')
    def test_stop_scope(self):
        r=fixture();r['current']['scope_status']='STOP';self.assertHold(r,'scope not open')
    def test_after_stopped_turn_requires_director(self):
        r=fixture();r['current']['last_stopped_engineering_receipt_sha256']=RECEIPT;self.assertHold(r,'awaits Director review')
    def test_after_director_exact_review(self):
        r=fixture();r['current'].update(last_stopped_engineering_receipt_sha256=RECEIPT,director_reviewed_receipt_sha256=RECEIPT);r['packet']['reviewed_receipt_sha256']=RECEIPT;self.assertOK(r)
    def test_director_review_missing_receipt(self): self.assertHold(fixture('DIRECTOR_REVIEW','DIRECTOR'),'review input')
    def test_director_review_exact_receipt(self):
        r=fixture('DIRECTOR_REVIEW','DIRECTOR');r['current'].update(last_stopped_engineering_receipt_sha256=RECEIPT,review_input_sha256=RECEIPT);r['packet']['review_input_sha256']=RECEIPT;self.assertOK(r)
    def test_independent_requires_freeze_reviewer(self): self.assertHold(fixture('INDEPENDENT_REVIEW','REVIEWER'),'freeze/existing')
    def test_independent_frozen(self):
        r=fixture('INDEPENDENT_REVIEW','REVIEWER');r['current'].update(freeze_ref='fixture:freeze',independent_reviewer_ref='fixture:reviewer');self.assertOK(r)
    def test_pro_needs_authority(self):
        r=fixture('DIRECTOR_INITIAL','DIRECTOR','MAIN');r['packet'].update(requested_model='GPT-6 Pro',pro_requested=True);self.assertHold(r,'explicit Pro authority')
    def test_pro_authorized(self):
        r=fixture('DIRECTOR_INITIAL','DIRECTOR','MAIN');r['packet'].update(requested_model='GPT-6 Pro',pro_requested=True,pro_authority_ref='fixture:owner-authority');r['current']['pro_authority_ref']='fixture:owner-authority';self.assertOK(r)
    def test_false_pro_declaration(self):
        r=fixture();r['packet']['requested_model']='GPT-6 Pro';self.assertHold(r,'inconsistent Pro')
    def test_stale_decision_revision(self):
        r=fixture();r['current']['decision_revision']='2';self.assertHold(r,'stale decision_revision')
    def test_duplicate(self):
        r=fixture();key=self.assertOK(r)['dispatch_key'];r['current']['seen_dispatch_keys']=[key];self.assertHold(r,'duplicate dispatch')
    def test_inflight(self):
        r=fixture();r['current']['inflight_dispatch_key']='old';self.assertHold(r,'unresolved prior')
    def test_uncertain_submission(self):
        r=fixture();r['current']['submission_uncertain']=True;self.assertHold(r,'uncertain submission')
    def test_unknown_wip(self):
        r=fixture();r['current']['readiness']['checkout_wip']='UNKNOWN';self.assertHold(r,'checkout_wip')
    def test_wrong_gate(self):
        r=fixture();r['current']['next_action']='DIRECTOR_REVIEW';self.assertHold(r,'authorized gate')
    def test_malformed(self): self.assertHold({},'packet/current')

if __name__=='__main__': unittest.main(verbosity=2)
