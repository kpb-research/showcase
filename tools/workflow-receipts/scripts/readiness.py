#!/usr/bin/env python3
"""Compare supplied observations with the contract for one next operation, offline."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

CONTEXT = ("registry", "runbook")
WRITE = ("role", "source_access", "output_access", "candidate", "sole_writer",
         "checkout", "wip", "successor", "capacity")
ACTIONS = {
    "installation": ("skill",),
    "context": CONTEXT,
    "product_write": CONTEXT + WRITE,
    "runtime_observation": CONTEXT + ("role", "source_access", "output_access",
                                      "candidate", "runtime_access"),
    "independent_review": CONTEXT + ("role", "source_access", "output_access",
                                     "candidate", "reviewer_separation"),
}
ROLES = {"product_write": "writer", "runtime_observation": "observer",
         "independent_review": "independent_reviewer"}
TARGET = ("account", "workspace", "session", "role", "scope", "authority")
KEY = ("subject", "scope", "environment", "version")
UNKNOWN = {"unknown", "unverified", "none", "n/a", "pending", "unavailable"}


def known(value):
    return isinstance(value, str) and bool(value.strip()) and value.strip().lower() not in UNKNOWN


def complete(obj, keys):
    return isinstance(obj, dict) and all(known(obj.get(key)) for key in keys)


def role_matches(request, receipt):
    target = request.get("target", {})
    if not complete(target, TARGET) or target["role"] != ROLES.get(request["action"]):
        return False
    if receipt.get("target") != target or receipt.get("contradiction") is True:
        return False
    if receipt.get("method") == "native":
        return known(receipt.get("assignment_source"))
    policy = request.get("main_policy", {})
    return (receipt.get("method") == "owner_attested"
            and isinstance(policy, dict) and policy.get("status") == "APPROVED"
            and policy.get("issuer") == "Business Main"
            and policy.get("allows") == "owner_attested_binding"
            and known(policy.get("source")) and policy.get("target") == target
            and known(receipt.get("direct_owner_source"))
            and known(receipt.get("limitations")))


def matched(gate, request, current, receipts):
    key, evidence = current.get(gate), receipts.get(gate)
    if not complete(key, KEY) or not isinstance(evidence, dict):
        return False
    if (evidence.get("key") != key or evidence.get("result") != "PASS"
            or not known(evidence.get("source"))):
        return False
    if gate == "role":
        return role_matches(request, evidence)
    if gate in CONTEXT and evidence.get("method") in ("drive_primary", "drive_alternate"):
        return evidence.get("authorized") is True and known(evidence.get("connection"))
    return evidence.get("method") == "observed"


def evaluate(request):
    if not isinstance(request, dict) or not isinstance(request.get("action"), str):
        raise ValueError("Supply an object with a supported action")
    action = request["action"]
    if action not in ACTIONS:
        raise ValueError("Unknown action")
    current, receipts = request.get("current", {}), request.get("receipts", {})
    extras = request.get("additional_gates", [])
    if not isinstance(current, dict) or not isinstance(receipts, dict):
        raise ValueError("current and receipts must be objects")
    if not isinstance(extras, list) or not all(known(item) for item in extras):
        raise ValueError("additional_gates must be a list of named contract gates")
    if not complete(request, ("next_actor", "next_action")):
        raise ValueError("Name the actor and exact unfinished operation")
    required = list(dict.fromkeys((*ACTIONS[action], *extras)))
    checks = {g: matched(g, request, current, receipts)
              for g in dict.fromkeys((*required, "skill", *CONTEXT))}
    missing = [g for g in required if not checks[g]]
    fingerprint_input = [action, request.get("target"), request["next_actor"],
                         request["next_action"], [(g, current.get(g), checks[g]) for g in required]]
    fingerprint = hashlib.sha256(json.dumps(fingerprint_input, sort_keys=True,
                                            separators=(",", ":")).encode()).hexdigest()
    repeated = request.get("prior_fingerprint") == fingerprint
    assignment = action in ROLES
    role_method = receipts["role"]["method"] if assignment and checks.get("role") else None
    skill_state = "READY" if checks["skill"] else "UNVERIFIED"
    context_state = "READY" if all(checks[g] for g in CONTEXT) else "UNVERIFIED"
    actor = request["next_actor"]
    owners = request.get("gate_owners", {})
    if not isinstance(owners, dict):
        raise ValueError("gate_owners must be an object")
    if missing:
        actor = owners.get(missing[0], actor)
        if not known(actor):
            raise ValueError("Supply the actual custodian of the first missing gate")
        next_step = "Obtain current evidence for " + missing[0]
        disposition = "WAIT_FOR_CHANGE" if repeated else "CHECK_DELTA"
    else:
        next_step = request["next_action"]
        disposition = "CLOSE_INSTALLATION" if action == "installation" else "RESUME_RECORDED_UNIT"
    return {
        "SKILL_READY": skill_state, "CONTEXT_READY": context_state,
        "ASSIGNMENT_READY": ("BLOCKED" if missing else "READY") if assignment else "NOT_APPLICABLE",
        "PRODUCTION": ("ELIGIBLE" if not missing else "BLOCKED") if action == "product_write" else "NOT_REQUESTED",
        "role_binding": role_method or ("UNVERIFIED" if assignment else "NOT_APPLICABLE"),
        "disposition": disposition, "reused": [g for g in required if checks[g]],
        "awaiting": missing, "check_now": [] if repeated else missing,
        "next_actor": actor, "next_action": next_step, "fingerprint": fingerprint,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(json.loads(args.request.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return int(bool(report["awaiting"]))


if __name__ == "__main__":
    raise SystemExit(main())
