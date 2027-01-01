"""Advisory only. Read resolved facts on stdin. Never authorize work or contact a service."""
import json
import sys

STAGES = {"ACTIVE", "PAUSED", "READY", "TERMINAL", "UNKNOWN"}
REVIEWS = {"NONE", "PASS", "FAIL", "HOLD", "NOT_RUN"}
FLAGS = set("bound effect_clear artifact_bound review_allowed writer_granted successor_granted within_limits material new_evidence independent_required".split())


def decide(d):
    if type(d) is not dict or set(d) - (FLAGS | {"stage", "review"}):
        return "HOLD_INPUT"
    if any(type(d.get(k)) is not bool for k in FLAGS):
        return "HOLD_INPUT"
    stage, review = d.get("stage"), d.get("review")
    if type(stage) is not str or stage not in STAGES or type(review) is not str or review not in REVIEWS:
        return "HOLD_INPUT"
    if stage == "ACTIVE":
        return "DO_NOT_INTERRUPT"
    if not d["bound"] or stage == "UNKNOWN":
        return "HOLD_RECONCILE"
    if not d["effect_clear"]:
        return "PRESERVE_FAIL_HOLD_RECONCILE" if stage == "TERMINAL" and review == "FAIL" else "HOLD_RECONCILE"
    if stage in ("PAUSED", "READY"):
        if review != "NONE" or d["artifact_bound"]:
            return "HOLD_RECONCILE"
        if not (d["writer_granted"] and d["within_limits"]):
            return "HOLD_WRITER"
        return "SAME_WRITER_RESUME" if stage == "PAUSED" else "SAME_WRITER_START"
    if not d["artifact_bound"]:
        return "PRESERVE_FAIL_HOLD_ARTIFACT" if review == "FAIL" else "HOLD_ARTIFACT"
    if review == "FAIL":
        if all(d[k] for k in ("material", "new_evidence", "successor_granted", "writer_granted", "within_limits")):
            return "SEPARATE_SUCCESSOR"
        return "PRESERVE_FAIL"
    if review == "PASS":
        if d["material"]:
            return "HOLD_CONFLICT"
        if not d["new_evidence"]:
            return "MODEL_SCOPE_ONLY_FORMAL_PENDING" if d["independent_required"] else "MODEL_SCOPE_ONLY"
    if review in ("HOLD", "NOT_RUN") and not d["new_evidence"]:
        return "HOLD_MISSING_WITNESS"
    if not d["review_allowed"] or not d["within_limits"]:
        return "HOLD_REVIEW"
    return "POST_TERMINAL_REVIEW"


def unique_pairs(items):
    if len(dict(items)) != len(items):
        raise ValueError("duplicate key")
    return dict(items)


if __name__ == "__main__":
    try:
        data = json.load(sys.stdin, object_pairs_hook=unique_pairs)
        phase = decide(data)
    except (ValueError, TypeError, RecursionError):
        phase = "HOLD_INPUT"
    print(json.dumps({"suggested_phase": phase, "grants_authority": False, "dispatched": False}))
    sys.exit(2 if phase == "HOLD_INPUT" else 0)
