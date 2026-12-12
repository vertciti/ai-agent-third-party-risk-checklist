"""Shared routing and applicability logic for the W1 pack. Stdlib only."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
TIERS = ("T1", "T2", "T3")
CONDITIONS = ("customer_facing", "delegation", "transaction_initiation",
              "payment_initiation")


def load_checklist() -> dict:
    return json.loads((HERE / "checklist.json").read_text(encoding="utf-8"))


def load_routing() -> dict:
    return json.loads((HERE / "routing.json").read_text(encoding="utf-8"))


def rule_for(item: dict, tier: str) -> dict | None:
    return next((r for r in item["applicability"] if r["tier"] == tier), None)


def is_applicable(item: dict, tier: str, context: dict) -> bool:
    rule = rule_for(item, tier)
    if rule is None:
        return False
    return rule["condition"] is None or bool(context.get(rule["condition"]))


def applicable_items(items: list[dict], tier: str, context: dict) -> list[dict]:
    return [i for i in items if is_applicable(i, tier, context)]


def route(answers: dict, items: list[dict] | None = None) -> dict:
    """Turn six screening answers into a tier, a scope and an item set."""
    questions = {q["id"]: q for q in load_routing()["questions"]}
    if set(answers) != set(questions):
        raise ValueError(
            f"routing answers must be exactly {sorted(questions)}, "
            f"got {sorted(answers)}")
    for qid, value in answers.items():
        if value not in questions[qid]["options"]:
            raise ValueError(f"{qid}: unknown option {value!r}")

    if answers["autonomy"] == "draft_only_or_deterministic":
        return {"in_scope": False, "tier": None,
                "reasons": ["Draft-only or deterministic systems are "
                            "ordinary software or automation (draft 0.2)."],
                "warnings": [], "context": {c: False for c in CONDITIONS},
                "item_ids": []}

    rank = {"assistive": 1, "supervised_action": 2, "bounded_autonomy": 3}
    level = rank[answers["autonomy"]]
    reasons = [f"autonomy={answers['autonomy']} starts at T{level}"]
    warnings = []

    if answers["credentials"] != "none" and level < 2:
        level = 2
        reasons.append("credentials of its own raise the floor to T2 "
                       "(the T1 profile has none)")
    if answers["credentials"] == "standing_privileged":
        warnings.append("Standing, shared or administrator-grade "
                        "credentials: items 6.4 and 5.1 are likely "
                        "findings, whatever the tier.")

    pay = answers["payments"]
    if pay == "releases_payments_without_prior_approval":
        level = 3
        reasons.append("releasing payments without prior human approval "
                       "is bounded autonomy, T3")
    elif pay != "none" and level < 2:
        level = 2
        reasons.append("transaction or payment preparation raises the "
                       "floor to T2")

    context = {
        "customer_facing": answers["customer_contact"] == "customer_facing",
        "delegation": answers["fourth_parties_and_delegation"] == "delegation",
        "transaction_initiation": pay != "none",
        "payment_initiation": pay in ("prepares_payments",
                                      "releases_payments_without_prior_approval"),
    }
    if (answers["data_classes"] == "systems_of_record_or_transaction_pathways"
            and level == 1):
        warnings.append("T1 with systems of record or transaction pathways "
                        "in reach: re-check the autonomy and credential "
                        "answers before sending a T1 pack.")
    if answers["fourth_parties_and_delegation"] == "operator_only":
        warnings.append("Operator-only is rare for agent systems; items "
                        "2.2 and 2.10 still apply and should evidence it.")

    tier = f"T{level}"
    items = load_checklist()["items"] if items is None else items
    return {"in_scope": True, "tier": tier, "reasons": reasons,
            "warnings": warnings, "context": context,
            "item_ids": [i["id"] for i in applicable_items(items, tier, context)]}
