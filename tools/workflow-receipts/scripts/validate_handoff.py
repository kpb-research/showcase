#!/usr/bin/env python3
"""Check a handoff against a separately sourced contract and any downloaded files."""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import sys

STATES = {"PREPARED","SENT","ACKNOWLEDGED","RUNNING_OBSERVED","BLOCKED"}
DEPOSITS = {"NONE","PARTIAL","READ_BACK"}
CLAIMS = {"PRODUCER_RESULT":"producer_result", "SOURCE_BYTES":"byte_readback",
          "INDEPENDENT_STATIC_REVIEW":"independent_static",
          "INDEPENDENT_VERDICT":"independent_runtime", "OWNER_ACCEPTANCE":"owner_acceptance"}
EVENTS = {"SENT":"dispatch", "ACKNOWLEDGED":"receiver_ack", "RUNNING_OBSERVED":"execution"}
WRITE_GATES = {"sole_writer":"writer_ownership", "checkout":"checkout_observation",
               "wip":"wip_observation", "successor_check":"successor_check",
               "access":"access_observation"}
CHECKOUT = ("head","tree","branch","dirty","untracked","recovery")
HEX = re.compile(r"[a-f0-9]{64}\Z")
UNKNOWN = {"", "unknown", "unverified", "pending", "n/a", "none"}


def present(value):
    return isinstance(value, str) and value.strip().lower() not in UNKNOWN


def whole(value):
    return type(value) is int and value >= 0


def mapping(value, label):
    if not isinstance(value, dict):
        raise ValueError(label + " must be an object")
    return value


def strings(value, label):
    if not isinstance(value, list) or not all(present(v) for v in value) or len(value) != len(set(value)):
        raise ValueError(label + " must be a list of distinct names")
    return value


def required(obj, keys, label):
    for k in keys:
        if not present(obj.get(k)):
            raise ValueError(label + "." + k + " is required")


def relative_name(name):
    if not isinstance(name, str) or not name or "\\" in name or "\x00" in name:
        return False
    path = PurePosixPath(name)
    return not path.is_absolute() and all(p not in ("", ".", "..") for p in name.split("/"))


def byte_record(v):
    return (isinstance(v, dict) and whole(v.get("bytes")) and isinstance(v.get("sha256"), str)
            and HEX.fullmatch(v["sha256"]) is not None)


def inspect_deposit(c, r, root, errors):
    plan = mapping(c.get("files", {}), "contract.files")
    got = mapping(r.get("files", {}), "receipt.files")
    missing = set(strings(r.get("missing_files", []), "missing_files"))
    if any(not relative_name(name) or not byte_record(v) for name,v in plan.items()):
        raise ValueError("Contract files require safe names, sizes and SHA-256")
    mode = r.get("deposit")
    if mode not in DEPOSITS:
        errors.append("DEPOSIT_STATE")
        return
    if set(got) - set(plan) or missing != set(plan) - set(got):
        errors.append("DEPOSIT_INVENTORY")
    if mode == "READ_BACK" and (not plan or missing or set(got) != set(plan)):
        errors.append("INCOMPLETE_READBACK")
    if mode == "PARTIAL" and (not missing or not plan):
        errors.append("PARTIAL_INVENTORY")
    if mode == "NONE" and got:
        errors.append("UNSUPPORTED_DEPOSIT")
    for name, rec in got.items():
        if name not in plan or not relative_name(name) or not byte_record(rec):
            errors.append("FILE_RECORD")
            continue
        if not present(rec.get("locator")) or any(rec.get(k) != plan[name][k] for k in ("bytes","sha256")):
            errors.append("FILE_IDENTITY:" + name)
            continue
        if plan[name].get("locator") and rec["locator"] != plan[name]["locator"]:
            errors.append("DESTINATION_LOCATOR:" + name)
        path = (root / name).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            errors.append("MISSING_LOCAL_READBACK:" + name)
            continue
        if path.stat().st_size != rec["bytes"] or sha256(path.read_bytes()).hexdigest() != rec["sha256"]:
            errors.append("BYTE_MISMATCH:" + name)


def assess(c, r, contract_hash, root):
    mapping(c, "contract")
    mapping(r, "receipt")
    if c.get("schema") != 1 or r.get("schema") != 1:
        raise ValueError("Unsupported schema")
    required(c, ("unit","authority_source","candidate","environment","destination","recipient"), "contract")
    required(r, ("unit","contract_sha256","candidate","environment","destination","actor","role",
                 "action","next_actor","next_action","next_gate","state"), "receipt")
    roles = mapping(c.get("roles"), "roles")
    allowed = mapping(c.get("actions"), "actions")
    rules = mapping(c.get("gate_rules", {}), "gate_rules")
    requirements = mapping(c.get("requires", {}), "requires")
    proofs = mapping(r.get("proofs", {}), "proofs")
    claims = strings(r.get("claims", []), "claims")
    errors, unmet = [], []
    if r["contract_sha256"] != contract_hash:
        errors.append("STALE_CONTRACT")
    for key in ("unit","candidate","environment","destination"):
        if r[key] != c[key]:
            errors.append("MISMATCH:" + key)
    role, actor, action, state = (r[k] for k in ("role","actor","action","state"))
    if roles.get(role) != actor or action not in strings(allowed.get(role, []), "allowed actions"):
        errors.append("ROLE_ACTION")
    if state not in STATES:
        errors.append("STATE")
    if state == "BLOCKED" and not present(r.get("blocker")):
        errors.append("MISSING_BLOCKER")
    if state != "BLOCKED" and present(r.get("blocker")):
        errors.append("STATUS_CONFLICT")

    def witness(key, kind, expected_actor=None, expected_env=None, outcome=None):
        p = proofs.get(key)
        if not isinstance(p, dict) or p.get("kind") != kind or not all(present(p.get(k)) for k in ("actor","source")):
            return False
        if p.get("unit") != c["unit"] or not present(p.get("outcome")):
            return False
        if outcome and p["outcome"] != outcome:
            return False
        if p.get("candidate") != c["candidate"] or p.get("environment") != (expected_env or c["environment"]):
            return False
        if expected_actor and p["actor"] != expected_actor:
            return False
        if kind in ("independent_static","independent_runtime"):
            if not present(c.get("reviewer")) or not present(c.get("producer")):
                return False
            if p["actor"] != c["reviewer"] or p["actor"] == c["producer"]:
                return False
        if kind == "owner_acceptance" and (not present(c.get("owner")) or p["actor"] != c["owner"]):
            return False
        return True

    for g in strings(requirements.get(action, []), "required gates"):
        definition = mapping(rules.get(g), "gate rule " + g)
        required(definition, ("kind","actor"), "gate rule")
        if not witness(g, definition["kind"], definition["actor"], definition.get("environment"), definition.get("outcome", "PASS")):
            unmet.append(g)
    write = action in strings(c.get("write_actions", []), "write_actions")
    if write:
        if not present(c.get("writer")) or actor != c["writer"]:
            errors.append("WRITER_MISMATCH")
        for gate, kind in WRITE_GATES.items():
            if not witness(gate, kind, actor, outcome="PASS"):
                unmet.append(gate)
        checkout = mapping(r.get("checkout", {}), "checkout")
        if not all(present(checkout.get(k)) for k in CHECKOUT):
            unmet.append("checkout_details")
        if checkout.get("head") != c["candidate"]:
            unmet.append("checkout_head")
        for k, v in mapping(c.get("expected_checkout", {}), "expected_checkout").items():
            if checkout.get(k) != v:
                unmet.append("checkout_" + k)
        if c.get("replacement") is True:
            previous = c.get("previous_writer")
            if not present(previous) or previous == actor or not witness("origin_fence","origin_fence",previous,outcome="PASS"):
                unmet.append("origin_fence")
            if not witness("receiver_recovery","receiver_recovery",actor,outcome="PASS"):
                unmet.append("receiver_recovery")

    budget = mapping(c.get("budget", {}), "budget")
    cap, prior, used = budget.get("limit"), budget.get("previous"), r.get("consumed")
    for v in (cap, prior, used):
        if v is not None and not whole(v):
            raise ValueError("Budgets require a nonnegative whole number or null")
    cost = mapping(budget.get("action_cost", {}), "budget.action_cost").get(action, 0)
    if not whole(cost):
        raise ValueError("Invalid action cost")
    if prior is not None and (used is None or used < prior):
        errors.append("BUDGET_RESET")
    if used is not None and cap is not None and used > cap:
        errors.append("BUDGET_OVERRUN")
    if write and cap is not None:
        if used is None or (prior is None and not witness("budget_reconciliation","budget_reconciliation",actor,outcome="PASS")):
            unmet.append("remaining_budget")
        elif used + cost > cap:
            unmet.append("correction_budget")

    if state in EVENTS:
        event_actor = actor if state == "SENT" else c["recipient"]
        if not witness("delivery_event", EVENTS[state], event_actor, outcome="OBSERVED"):
            errors.append("UNSUPPORTED_" + state)
    for claim in claims:
        kind = CLAIMS.get(claim)
        claim_actor = c.get("producer") if claim == "PRODUCER_RESULT" else None
        if (not kind or (claim == "PRODUCER_RESULT" and not present(claim_actor))
                or not witness(claim, kind, claim_actor, outcome={"OWNER_ACCEPTANCE":"ACCEPTED", "SOURCE_BYTES":"VERIFIED"}.get(claim))):
            errors.append("UNSUPPORTED_CLAIM:" + claim)
    if state == "BLOCKED" and "OWNER_ACCEPTANCE" in claims:
        errors.append("ACCEPTANCE_ON_BLOCKED_UNIT")
    inspect_deposit(c, r, root, errors)
    if "SOURCE_BYTES" in claims and r.get("deposit") != "READ_BACK":
        errors.append("BYTE_CLAIM_WITHOUT_READBACK")
    if c.get("delivery_requires_deposit") is True and (state in EVENTS or claims) and r.get("deposit") != "READ_BACK":
        errors.append("DELIVERY_BEFORE_READBACK")
    if state != "BLOCKED":
        errors.extend("OPEN_GATE:" + g for g in sorted(set(unmet)))
    return {"consistent": not errors, "state": state, "deposit": r.get("deposit"),
            "outstanding_gates": sorted(set(unmet)), "errors": list(dict.fromkeys(errors)),
            "next_actor": r["next_actor"], "next_action": r["next_action"], "next_gate": r["next_gate"],
            "evidence_class":"record_consistency_and_supplied_bytes"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("contract", type=Path)
    p.add_argument("receipt", type=Path)
    p.add_argument("--readback-dir", required=True, type=Path)
    p.add_argument("--expected-contract-sha256")
    a = p.parse_args()
    try:
        raw = a.contract.read_bytes()
        digest = sha256(raw).hexdigest()
        if a.expected_contract_sha256 is not None and digest != a.expected_contract_sha256:
            raise ValueError("Contract hash disagrees with its trusted external pin")
        result = assess(json.loads(raw),json.loads(a.receipt.read_bytes()),digest,a.readback_dir.resolve())
    except (OSError, UnicodeError, TypeError, ValueError) as exc:
        print(json.dumps({"error":str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["consistent"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
