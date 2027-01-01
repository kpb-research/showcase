#!/usr/bin/env python3
"""Offline consistency / byte verification. Does not authenticate a live issuer or grant a role."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
import math
from pathlib import Path, PurePosixPath
import re
import sys

SCHEMA = 'workflow.run-receipt/1'
STATES = set('PREPARED BOUND SENT ACKNOWLEDGED RUNNING_OBSERVED CHECKPOINTED BLOCKED PRODUCER_RESULT INDEPENDENT_VERDICT OWNER_ACCEPTANCE STOP'.split())
STATUSES = set('UNKNOWN NOT_APPLICABLE REQUESTED OBSERVED OWNER_REPORTED DERIVED ESTIMATED'.split())
SETTINGS = 'model_requested advisor_requested effort_requested fast_requested model_selector effort_selector fast_selector execution_model execution_effort execution_provider backend_configuration surface os_runtime input_size allowance_before allowance_after'.split()
NUMBERS = 'elapsed_seconds active_seconds wait_seconds rework_seconds owner_active_seconds ready_to_accepted_seconds freeze_to_review_seconds input_tokens output_tokens reasoning_tokens cached_input_tokens cache_hit_ratio provider_cost other_cost estimated_cost tool_calls tool_failures model_calls iterations correction_batches retries owner_interventions context_transfers material_findings_before material_findings_after'.split()
FIELDS = SETTINGS + NUMBERS
COUNT_FIELDS = set('input_tokens output_tokens reasoning_tokens cached_input_tokens tool_calls tool_failures model_calls iterations correction_batches retries owner_interventions context_transfers material_findings_before material_findings_after'.split())
OBSERVATION_FIELDS = {'model_selector','effort_selector','fast_selector','execution_model','execution_effort','execution_provider','backend_configuration','surface','os_runtime'}
REQUEST_FIELDS = {'model_requested','advisor_requested','effort_requested','fast_requested'}
TERMINAL = {'BLOCKED','PRODUCER_RESULT','INDEPENDENT_VERDICT','OWNER_ACCEPTANCE','STOP'}
HASH = re.compile(r'^[0-9a-f]{64}$')


def digest(b):
    return sha256(b).hexdigest()


def nonempty(v):
    return isinstance(v,str) and bool(v.strip())


def time(v):
    try:
        d=datetime.fromisoformat(v.replace('Z','+00:00'))
        return d if d.utcoffset() is not None else None
    except (ValueError, AttributeError, TypeError):
        return None


def safe_relative(p):
    if not nonempty(p) or p=='.' or '\\' in p or '\x00' in p:
        return False
    a=PurePosixPath(p)
    return not a.is_absolute() and all(x not in ('..','.') for x in a.parts) and str(a)==p


def is_num(v):
    return type(v) in (int,float) and math.isfinite(v) and v>=0


def load(path):
    raw=Path(path).read_bytes()
    return raw,json.loads(raw)


def check(r, readback_dir=None):
    errors=[]; warnings=[]; verified=[]
    def need(ok,msg):
        if not ok: errors.append(msg)
    if not isinstance(r,dict):
        return ['receipt must be object'],[],[]
    need(r.get('schema')==SCHEMA,'schema')
    for k in ('lane','task_id','assignment_id','run_id','receipt_id','destination','scope','authority_locator','candidate_identity','registry_revision','runbook_revision'):
        need(nonempty(r.get(k)),k+' required')
    seq=r.get('sequence'); prev=r.get('previous_receipt_sha256')
    need(type(seq)==int and seq>=1,'sequence positive integer')
    if seq==1: need(prev is None,'initial receipt has no predecessor digest')
    elif type(seq)==int and seq>1: need(isinstance(prev,str) and bool(HASH.fullmatch(prev)),'later receipt needs exact predecessor SHA256')
    state=r.get('state'); need(state in STATES,'state invalid')
    stamp=time(r.get('recorded_at')); start=time(r.get('started_at')); end=time(r.get('ended_at'))
    need(stamp is not None,'recorded_at timezone required')
    for k,t in [('started_at',start),('ended_at',end)]:
        if r.get(k) is not None: need(t is not None,k+' invalid timezone')
    if start and stamp: need(start<=stamp,'start after receipt')
    if end and stamp: need(end<=stamp,'end after receipt')
    if end and start: need(end>=start,'end before start')
    if end: need(start is not None,'end without start')
    actor=r.get('actor'); need(isinstance(actor,dict),'actor object'); actor=actor if isinstance(actor,dict) else {}
    for k in ('account','workspace','session','role','surface','binding_status','binding_source','drive_principal'):
        need(nonempty(actor.get(k)),'actor.'+k+' required (UNKNOWN if unavailable)')
    if state in ('BOUND','RUNNING_OBSERVED','INDEPENDENT_VERDICT','OWNER_ACCEPTANCE'):
        need(actor.get('binding_status') in ('NATIVE_VERIFIED','OWNER_ATTESTED_AUTHORIZED','CONTRACT_BOUND'),'binding evidence required for '+str(state))
        need(actor.get('binding_source') not in (None,'UNKNOWN','NOT_APPLICABLE'),'binding source required')
    if actor.get('binding_status')=='OWNER_ATTESTED_AUTHORIZED':
        need(nonempty(actor.get('approved_attestation_policy')) and actor.get('approved_attestation_policy')!='UNKNOWN','attestation policy required')
    for group,keys in {'recovery':('baseline','commit','tree','branch','checkout','wip','rollback','last_operation','previous_writer','budget_consumed'), 'result':('completed','remaining','limitations','tests','corrections','next_actor','next_action','next_gate','next_instruction','skill_plugin_obligations')}.items():
        obj=r.get(group); need(isinstance(obj,dict),group+' object');obj=obj if isinstance(obj,dict) else {}
        for k in keys: need(k in obj and obj[k] is not None and obj[k]!='',group+'.'+k+' required')
    if state=='BLOCKED': need(nonempty(r.get('blocker')),'blocked requires exact blocker')
    tel=r.get('telemetry'); need(isinstance(tel,dict),'telemetry object'); tel=tel if isinstance(tel,dict) else {}
    for k in FIELDS:
        v=tel.get(k); need(isinstance(v,dict),'telemetry.'+k+' required');
        if not isinstance(v,dict): continue
        st=v.get('status'); val=v.get('value')
        need(st in STATUSES,k+' invalid measurement status')
        need(all(x in v for x in ('status','value','unit','source','reason')),k+' missing measurement fields')
        if st in ('UNKNOWN','NOT_APPLICABLE'):
            need(val is None,k+' unknown/N/A must be null');need(nonempty(v.get('reason')),k+' unknown/N/A reason required');continue
        need(val is not None,k+' known value missing')
        need(nonempty(v.get('source')) and v.get('source')!='UNKNOWN',k+' source required')
        if k in REQUEST_FIELDS: need(st=='REQUESTED',k+' must be REQUESTED')
        elif k in OBSERVATION_FIELDS: need(st in ('OBSERVED','OWNER_REPORTED'),k+' must distinguish actual observation and owner report')
        elif k!='estimated_cost': need(st not in ('REQUESTED','ESTIMATED'),k+' cannot use requested/estimate as actual')
        if k=='estimated_cost': need(st=='ESTIMATED',k+' estimate must be labeled')
        if st in ('DERIVED','ESTIMATED'): need(nonempty(v.get('basis')),k+' basis required')
        if k in NUMBERS:
            need(is_num(val),k+' finite nonnegative number required');need(nonempty(v.get('unit')),k+' unit required')
            if k in COUNT_FIELDS: need(type(val)==int,k+' integer counter required')
            if k=='cache_hit_ratio':
                need(is_num(val) and val<=1 and v.get('unit')=='ratio_0_1',k+' ratio [0,1] required');need(nonempty(v.get('basis')),k+' denominator required')
            if k.endswith('_cost'): need(v.get('unit') not in ('tokens','percent','seconds'),k+' currency required')
        if k in ('allowance_before','allowance_after'):
            need(st in ('OBSERVED','OWNER_REPORTED'),k+' observed or owner reported only')
            need(isinstance(val,dict),k+' structured snapshot required')
            if isinstance(val,dict):
                need(time(val.get('as_of')) is not None,k+' snapshot timestamp required')
                need(nonempty(val.get('account')),k+' account required')
                need(isinstance(val.get('windows'),list) and len(val['windows'])>0,k+' named windows required')
                for w in val.get('windows',[]) if isinstance(val.get('windows'),list) else []:
                    need(isinstance(w,dict) and nonempty(w.get('window')) and nonempty(w.get('unit')) and 'value' in w,k+' window/unit/value required')
    if start and end and isinstance(tel.get('elapsed_seconds'),dict) and tel['elapsed_seconds'].get('status')=='DERIVED':
        v=tel['elapsed_seconds'].get('value');need(is_num(v) and abs(v-(end-start).total_seconds())<=1,'derived elapsed time disagrees with timestamps')
    delivery=r.get('delivery');need(isinstance(delivery,dict),'delivery object');delivery=delivery if isinstance(delivery,dict) else {}
    ds=delivery.get('state');need(ds in ('NONE','PARTIAL','ARTIFACTS_READ_BACK'),'delivery state')
    missing=delivery.get('missing');need(isinstance(missing,list),'delivery.missing array')
    if isinstance(missing,list): need(all(safe_relative(x) for x in missing),'unsafe missing path')
    if ds=='ARTIFACTS_READ_BACK': need(missing==[],'complete delivery cannot have missing files')
    if ds=='PARTIAL': need(isinstance(missing,list) and bool(missing),'partial delivery needs explicit missing items')
    artifacts=r.get('artifacts');need(isinstance(artifacts,list),'artifacts array');artifacts=artifacts if isinstance(artifacts,list) else []
    seen=set(); kinds=set(); root=Path(readback_dir).resolve() if readback_dir else None
    for a in artifacts:
        if not isinstance(a,dict): errors.append('artifact object required');continue
        p=a.get('path');kind=a.get('kind');kinds.add(kind) if isinstance(kind,str) else None
        need(nonempty(kind),'artifact kind required');need(safe_relative(p),'unsafe artifact path')
        if not safe_relative(p): continue
        need(p not in seen,'duplicate artifact path '+p);seen.add(p)
        need(type(a.get('bytes'))==int and a['bytes']>=0,'bad bytes '+p)
        need(isinstance(a.get('sha256'),str) and bool(HASH.fullmatch(a['sha256'])),'bad sha '+p)
        need(a.get('state') in ('READ_BACK','LOCAL_ONLY','PARTIAL'),'artifact state '+p)
        if ds=='ARTIFACTS_READ_BACK': need(a.get('state')=='READ_BACK','complete delivery requires readback '+p)
        if a.get('state')=='READ_BACK':
            need(nonempty(a.get('locator')) and a.get('locator')!='UNKNOWN' and nonempty(a.get('readback_source')) and a.get('readback_source')!='UNKNOWN','remote readback evidence fields '+p)
            if root:
                f=root.joinpath(*PurePosixPath(p).parts); resolved=f.resolve()
                if not resolved.is_relative_to(root) or not f.is_file() or f.is_symlink(): errors.append('missing or unsafe readback '+p)
                else:
                    b=f.read_bytes()
                    if len(b)!=a.get('bytes') or digest(b)!=a.get('sha256'): errors.append('readback mismatch '+p)
                    else: verified.append(p)
    if ds=='ARTIFACTS_READ_BACK' and state in TERMINAL:
        need({'FINAL_RESPONSE','MANIFEST','NEXT_ACTION'}.issubset(kinds),'complete terminal delivery needs final response, manifest, next action')
    if ds=='ARTIFACTS_READ_BACK' and not root: warnings.append('Readback bytes not provided; only structural consistency checked')
    if not isinstance(r.get('evidence'),list): errors.append('evidence list required')
    warnings.append('No live issuer, role, remote service, runtime, or acceptance is authenticated by this validator; check actual authority and source requirements.')
    return errors,warnings,verified


def plan(index, items):
    """Classify receipts using a TEMPORARY index derived from canonical state. Never mutates index."""
    assignments=index.get('assignments',{}); heads=index.get('run_heads',{}); prior=index.get('receipts',{})
    out=[]; groups={}; id_hashes={}
    for raw,r,path in items:
        errors,_,_=check(r); h=digest(raw)
        if errors: out.append({'path':path,'status':'INVALID','errors':errors});continue
        rid=r['receipt_id']; key=(r['assignment_id'],r['run_id']); id_hashes.setdefault(rid,set()).add(h)
        groups.setdefault(key,[]).append((r,h,path))
    for (aid,run),rows in groups.items():
        a=assignments.get(aid); head=heads.get(aid+'|'+run,{}); seq=head.get('sequence',0); last=head.get('sha256'); run_blocked=False
        by_seq={}
        for r,h,path in rows: by_seq.setdefault(r['sequence'],set()).add(h)
        seen=set()
        for r,h,path in sorted(rows,key=lambda x:(x[0]['sequence'],x[2])):
            rid=r['receipt_id']; rec={'path':path,'receipt_id':rid,'sha256':h}; status='PROPOSED_INTAKE_ONLY'
            if len(id_hashes[rid])>1 or (rid in prior and prior[rid]!=h): status='CONFLICT_RECEIPT_ID';run_blocked=True
            elif len(by_seq[r['sequence']])>1: status='CONFLICT_SEQUENCE';run_blocked=True
            elif h in seen or prior.get(rid)==h: status='DUPLICATE'
            elif not a: status='UNBOUND_ASSIGNMENT';run_blocked=True
            elif any(r[k]!=a.get(k) for k in ('lane','task_id','destination','scope','candidate_identity')): status='STALE_OR_SCOPE_MISMATCH';run_blocked=True
            elif r['sequence']<=seq: status='DUPLICATE' if r['sequence']==seq and h==last else 'STALE_SEQUENCE'
            elif run_blocked: status='HOLD_PRIOR_CONFLICT'
            elif r['sequence']!=seq+1 or r.get('previous_receipt_sha256')!=last: status='GAP_OR_FORK';run_blocked=True
            else: seq=r['sequence'];last=h;seen.add(h)
            rec['status']=status;out.append(rec)
    return {'schema':'workflow.intake-plan/1','proposed':out,'authority':'READ_ONLY_PROPOSALS_NO_REGISTRY_MUTATION_NO_DISPATCH','note':'Verify actual remote bytes, current authority, operational gates and the latest canonical revision before applying any delta.'}


def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='command',required=True)
    v=sub.add_parser('validate');v.add_argument('receipt');v.add_argument('--readback-dir')
    q=sub.add_parser('plan');q.add_argument('index');q.add_argument('receipts',nargs='+')
    args=p.parse_args()
    try:
        if args.command=='validate':
            raw,r=load(args.receipt);errors,warnings,verified=check(r,args.readback_dir);print(json.dumps({'consistent':not errors,'receipt_sha256':digest(raw),'local_readback_matches':verified,'errors':errors,'warnings':warnings},indent=2));return int(bool(errors))
        _,index=load(args.index); items=[(*load(path),path) for path in args.receipts];print(json.dumps(plan(index,items),indent=2));return 0
    except (OSError,ValueError,TypeError,AttributeError,KeyError) as e:
        print(json.dumps({'consistent':False,'error':str(e)}));return 2

if __name__=='__main__': sys.exit(main())
