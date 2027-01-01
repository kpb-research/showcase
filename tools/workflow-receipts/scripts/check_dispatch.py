#!/usr/bin/env python3
"""Offline consistency guard. Never sends, authenticates or changes state."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ACTIONS = {"DIRECTOR_INITIAL", "DIRECTOR_REVIEW", "DIRECTOR_FINAL", "WORK_PREP", "CODEX_BUILD", "WORK_BUILD", "PACKAGE", "OBSERVATION", "INDEPENDENT_REVIEW", "COORDINATION"}
ROLES = {"DIRECTOR_INITIAL": {"DIRECTOR"}, "DIRECTOR_REVIEW": {"DIRECTOR"}, "DIRECTOR_FINAL": {"DIRECTOR"}, "WORK_PREP": {"PREPARER"}, "CODEX_BUILD": {"WRITER"}, "WORK_BUILD": {"WRITER"}, "PACKAGE": {"PACKAGER"}, "OBSERVATION": {"OBSERVER"}, "INDEPENDENT_REVIEW": {"REVIEWER"}, "COORDINATION": {"COORDINATOR"}}
BASE_GATES = {"authority", "recipient", "access", "capacity", "transport"}
MUTATION_GATES = {"sole_writer", "checkout_wip", "budget", "runtime"}


def concrete(value):
    return isinstance(value, str) and bool(value.strip()) and value.strip().upper() not in {"UNKNOWN", "UNVERIFIED", "NOT_RUN", "BLOCKED", "NONE", "N/A", "NULL", "PENDING", "FAIL"} and not value.startswith('<')


def digest(value):
    return isinstance(value, str) and bool(re.fullmatch(r"[0-9a-f]{64}", value))


def check(record, raw, approved_clause=None):
    errors = []
    if not isinstance(record, dict) or not all(isinstance(record.get(k), dict) for k in ('packet', 'current')):
        return {"status": "HOLD", "errors": ["packet/current must be objects"], "dispatch_key": None}
    p, c = record['packet'], record['current']
    action = p.get('action')
    required = ('assignment_id', 'decision_id', 'decision_revision', 'issuer_role', 'issuer_session', 'candidate', 'destination')
    for field in required:
        if not concrete(p.get(field)) or p.get(field) != c.get(field):
            errors.append('unbound/stale ' + field)
    if not isinstance(action, str) or action not in ACTIONS or action != c.get('next_action'):
        errors.append('action differs from current authorized gate')
        if not isinstance(action, str):
            return {"status": "HOLD", "errors": errors, "dispatch_key": None}
    rec = p.get('recipient')
    if not isinstance(rec, dict) or rec != c.get('recipient') or not all(concrete(rec.get(k)) for k in ('principal', 'workspace', 'session', 'role', 'surface')):
        errors.append('recipient not exact/bound')
        rec = rec if isinstance(rec, dict) else {}
    if rec.get('role') not in ROLES.get(action, set()):
        errors.append('recipient role not permitted for action')
    if p.get('issuer_role') not in {'MAIN', 'DIRECTOR'}:
        errors.append('Coordinator cannot be substantive authority')
    if action in {'WORK_PREP', 'CODEX_BUILD', 'WORK_BUILD', 'PACKAGE', 'OBSERVATION', 'INDEPENDENT_REVIEW'} and p.get('issuer_role') != 'DIRECTOR':
        errors.append('Director-authored production/review prompt required')
    if c.get('scope_status') != 'OPEN' and action not in {'COORDINATION', 'DIRECTOR_REVIEW', 'DIRECTOR_FINAL'}:
        errors.append('scope not open')
    mutation = p.get('may_mutate')
    if not isinstance(mutation, bool) or mutation != (action in {'CODEX_BUILD', 'WORK_BUILD'}):
        errors.append('mutation incompatible with route; isolated Work preparation is non-live')
    if not isinstance(p.get('pro_requested'), bool) or not concrete(p.get('requested_model')):
        errors.append('model request missing')
    model = p.get('requested_model')
    # A Pro label is not proof of selection. Catch inconsistent declared request.
    is_pro_label = isinstance(model, str) and bool(re.search(r'\bpro\b', model, re.I))
    if is_pro_label != (p.get('pro_requested') is True):
        errors.append('inconsistent Pro declaration')
    if p.get('pro_requested') is True and (not concrete(p.get('pro_authority_ref')) or p.get('pro_authority_ref') != c.get('pro_authority_ref')):
        errors.append('missing matching explicit Pro authority')
    gates = c.get('readiness') if isinstance(c.get('readiness'), dict) else {}
    for gate in sorted(BASE_GATES | (MUTATION_GATES if mutation else set()) | ({'runtime'} if action == 'OBSERVATION' else set())):
        if not concrete(gates.get(gate)):
            errors.append('missing readiness evidence locator: ' + gate)
    if mutation and c.get('remaining_mutation_budget') != 'AUTHORIZED_WITHIN_SCOPE':
        errors.append('mutation budget not established')
    last = c.get('last_stopped_engineering_receipt_sha256')
    reviewed = c.get('director_reviewed_receipt_sha256')
    if last is not None and not digest(last):
        errors.append('invalid predecessor receipt digest')
    if last is not None and action in {'WORK_PREP', 'CODEX_BUILD', 'WORK_BUILD', 'INDEPENDENT_REVIEW'} and (reviewed != last or p.get('reviewed_receipt_sha256') != last):
        errors.append('stopped engineering result awaits Director review')
    if action in {'DIRECTOR_REVIEW', 'DIRECTOR_FINAL'} and (not digest(p.get('review_input_sha256')) or p.get('review_input_sha256') != c.get('review_input_sha256')):
        errors.append('exact review input receipt not bound')
    if action == 'INDEPENDENT_REVIEW' and (not concrete(c.get('freeze_ref')) or not concrete(c.get('independent_reviewer_ref'))):
        errors.append('exact freeze/existing independent reviewer not established')
    h = hashlib.sha256(raw).hexdigest()
    if not digest(p.get('prompt_sha256')) or p.get('prompt_sha256') != h or type(p.get('prompt_bytes')) is not int or p.get('prompt_bytes') != len(raw):
        errors.append('prompt bytes/hash mismatch')
    try:
        t = raw.decode('utf-8')
        clause = next(x for x in (ROOT / 'references/telemetry-clause.md').read_text(encoding='utf-8').splitlines() if x.startswith('**Persistence and telemetry:**'))
        if approved_clause is not None:
            # Only use an explicitly pinned new clause from approved current records.
            clause = approved_clause.decode('utf-8').rstrip('\n')
            if not clause.strip() or hashlib.sha256(approved_clause).hexdigest() != c.get('approved_telemetry_clause_sha256'):
                errors.append('alternate telemetry clause not pinned to approved state')
        if clause not in t:
            errors.append('pinned telemetry clause missing; return to Director')
    except UnicodeError:
        errors.append('prompt not valid UTF-8')
    key_parts = [p.get('assignment_id'), p.get('decision_id'), p.get('decision_revision'), rec, p.get('prompt_sha256')]
    key = hashlib.sha256(json.dumps(key_parts, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()
    seen = c.get('seen_dispatch_keys')
    if not isinstance(seen, list):
        errors.append('dedup inventory not supplied')
    elif key in seen:
        errors.append('duplicate dispatch key; reconcile existing event')
    if 'inflight_dispatch_key' not in c or c.get('inflight_dispatch_key') is not None:
        errors.append('unresolved prior delivery or running unit; reconcile before next dispatch')
    if c.get('submission_uncertain') is not False:
        errors.append('uncertain submission; read back before retry')
    return {"status": "HOLD" if errors else "CONSISTENT_FOR_AUTHORIZED_OPERATOR_REVIEW", "errors": errors, "dispatch_key": key, "limitations": "offline consistency only; no native authority, access, execution, dispatch or acceptance verified"}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('packet', type=Path)
    ap.add_argument('prompt', type=Path)
    ap.add_argument('--telemetry-clause', type=Path, help='exact approved successor clause; current snapshot must pin raw SHA-256')
    args = ap.parse_args()
    try:
        result = check(json.loads(args.packet.read_text(encoding='utf-8')), args.prompt.read_bytes(), args.telemetry_clause.read_bytes() if args.telemetry_clause else None)
    except (OSError, ValueError, TypeError) as exc:
        result = {"status": "HOLD", "errors": [str(exc)], "dispatch_key": None}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(result['status'] == 'HOLD')

if __name__ == '__main__':
    raise SystemExit(main())
