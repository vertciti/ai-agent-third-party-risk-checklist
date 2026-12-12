#!/usr/bin/env python3
"""Validate a W1 response file against checklist.json. Stdlib only.

Catches, among others: Met without evidence at T2/T3, a missing or failed
T3 gating item, items that do not belong to the declared tier or scope,
silent tier drift against the routing answers, and conditions without a
gap, an owner and a date.

Usage: validate.py [--json] response.json
Exit codes: 0 pass, 2 validation errors, 1 unreadable or malformed input.
"""
from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

from w1lib import CONDITIONS, TIERS, is_applicable, load_checklist, route

DETERMINATIONS = ("met", "met_with_conditions", "not_met", "not_applicable")


def validate(data: dict) -> dict:
    errors, warnings = [], []

    def err(code, item_id, message):
        errors.append({"code": code, "item_id": item_id, "message": message})

    if not isinstance(data, dict):
        raise ValueError("response file must be a JSON object")
    tier = data.get("tier")
    if tier not in TIERS:
        raise ValueError(f"tier must be one of {TIERS}, got {tier!r}")
    responses = data.get("responses")
    if not isinstance(responses, list):
        raise ValueError("responses must be a list")
    context = {c: bool((data.get("context") or {}).get(c)) for c in CONDITIONS}

    if data.get("routing_answers"):
        routed = route(data["routing_answers"])
        if not routed["in_scope"]:
            err("OUT_OF_SCOPE", None,
                "routing answers describe ordinary software or automation")
        elif routed["tier"] != tier:
            err("TIER_DRIFT", None,
                f"declared {tier} but the routing answers give "
                f"{routed['tier']} ({'; '.join(routed['reasons'])}). "
                "Re-tier before assessing; no silent tier drift.")
            tier = routed["tier"]  # judge the items against the real tier
        if routed["in_scope"]:
            if data.get("context") and context != routed["context"]:
                err("CONTEXT_MISMATCH", None,
                    f"declared context {context} differs from routing "
                    f"{routed['context']}")
            context = routed["context"]
            warnings.extend({"code": "ROUTING", "item_id": None, "message": w}
                            for w in routed["warnings"])

    items = load_checklist()["items"]
    by_id = {i["id"]: i for i in items}
    applicable = {i["id"] for i in items if is_applicable(i, tier, context)}
    seen = {}

    for entry in responses:
        if not isinstance(entry, dict):
            err("MALFORMED_ENTRY", None, f"not an object: {entry!r}")
            continue
        item_id, det = entry.get("item_id"), entry.get("determination")
        if item_id not in by_id:
            err("UNKNOWN_ITEM", item_id, "no such checklist item")
            continue
        if item_id in seen:
            err("DUPLICATE_ITEM", item_id, "answered more than once")
            continue
        seen[item_id] = entry
        if det not in DETERMINATIONS:
            err("BAD_DETERMINATION", item_id, f"{det!r} is not one of {DETERMINATIONS}")
            continue

        item = by_id[item_id]
        gating = bool(item["gating"]) and tier in item["gating"]["tiers"]
        evidence = entry.get("evidence_refs") or []
        if not isinstance(evidence, list) or not all(
                isinstance(e, str) and e.strip() for e in evidence):
            err("BAD_EVIDENCE_REFS", item_id,
                "evidence_refs must be a list of non-empty pointers")
            evidence = []

        if item_id not in applicable:
            if det != "not_applicable":
                err("TIER_ITEM_MISMATCH", item_id,
                    f"item is {item['tiers_as_printed']} and not applicable "
                    f"to {tier} in this scope, yet graded {det}")
            continue
        if det == "not_applicable":
            if gating:
                err("GATE_NOT_APPLICABLE", item_id,
                    "a T3 gating item cannot be graded not applicable")
            elif not (entry.get("na_reason") or "").strip():
                err("NA_WITHOUT_REASON", item_id,
                    "not applicable needs a tier or scope reason (draft 0.4)")
        elif det == "met" and not evidence:
            if tier in ("T2", "T3"):
                err("MET_WITHOUT_EVIDENCE", item_id,
                    "'provider states that...' without evidence is not Met "
                    f"at {tier} (draft 0.4)")
            else:
                warnings.append({"code": "MET_WITHOUT_EVIDENCE",
                                 "item_id": item_id,
                                 "message": "T1 allows self-attestation, "
                                            "but sample evidence is expected"})
        elif det == "met_with_conditions":
            missing = [f for f in ("gap", "condition_owner", "due_date")
                       if not (entry.get(f) or "").strip()]
            if missing:
                err("CONDITION_INCOMPLETE", item_id,
                    "met with conditions needs a named gap, owner and date; "
                    f"missing {', '.join(missing)}")
            elif True:
                try:
                    datetime.date.fromisoformat(entry["due_date"])
                except ValueError:
                    err("CONDITION_INCOMPLETE", item_id,
                        f"due_date {entry['due_date']!r} is not an ISO date")
            if gating:
                warnings.append({"code": "GATE_CONDITIONAL", "item_id": item_id,
                                 "message": "gating item met only with "
                                            "conditions; bounded autonomy "
                                            "should wait for the date"})
        elif det == "not_met" and gating:
            err("GATE_NOT_MET", item_id,
                "gating item not met: a bank that cannot revoke, trace or "
                "bound the agent is not ready for bounded autonomy (draft 3.1)")

    for item_id in sorted(applicable - set(seen),
                          key=lambda s: [int(p) for p in s.split(".")]):
        item = by_id[item_id]
        if item["gating"] and tier in item["gating"]["tiers"]:
            err("GATE_MISSING", item_id,
                "T3 gating item absent from the response (draft 3.1)")
        else:
            err("ITEM_MISSING", item_id, "applicable item not answered")

    return {"tier": tier, "context": context,
            "applicable_items": len(applicable),
            "answered": len(seen), "errors": errors, "warnings": warnings,
            "ok": not errors}


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--json"]
    if len(args) != 1:
        print(__doc__, file=sys.stderr)
        return 1
    try:
        result = validate(json.loads(Path(args[0]).read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"validate: {exc}", file=sys.stderr)
        return 1
    if "--json" in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{args[0]}: tier {result['tier']}, "
              f"{result['applicable_items']} applicable, "
              f"{result['answered']} answered")
        for e in result["errors"]:
            print(f"  ERROR {e['code']} {e['item_id'] or '-'}: {e['message']}")
        for w in result["warnings"]:
            print(f"  warn  {w['code']} {w['item_id'] or '-'}: {w['message']}")
        print("  PASS" if result["ok"] else f"  FAIL ({len(result['errors'])} errors)")
    return 0 if result["ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
