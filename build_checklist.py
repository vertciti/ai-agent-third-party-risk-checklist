#!/usr/bin/env python3
"""Extract checklist.json from the W1 v0.1 full draft.

Question, evidence and the printed tier marking are copied verbatim from the
markdown tables.  Owner, machine applicability, gating and the section-level
2023-guidance mapping are derived metadata and are labelled as such in the
output; they do not rewrite the source text.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_SOURCE = HERE.parent / "w1-v01-fulldraft-2026-12-10.md"

# CSA-SSRM-style responsibility column, assigned by the pack builder.
# bank = the banking organization must do/decide it; provider = the agent
# operator must supply or operate it; shared = neither side can close it alone.
OWNERS = {
    "1.1": "bank", "1.2": "bank", "1.3": "shared", "1.4": "shared",
    "1.5": "bank", "1.6": "bank",
    "2.1": "provider", "2.2": "provider", "2.3": "provider",
    "2.4": "provider", "2.5": "provider", "2.6": "provider",
    "2.7": "provider", "2.8": "provider", "2.9": "provider",
    "2.10": "provider",
    "3.1": "shared", "3.2": "shared", "3.3": "shared", "3.4": "shared",
    "3.5": "shared", "3.6": "shared", "3.7": "shared", "3.8": "shared",
    "3.9": "shared",
    "4.1": "shared", "4.2": "shared", "4.3": "bank", "4.4": "bank",
    "4.5": "shared", "4.6": "bank", "4.7": "bank",
    "5.1": "shared", "5.2": "shared", "5.3": "provider",
    "5.4": "provider", "5.5": "provider",
    "6.1": "provider", "6.2": "provider", "6.3": "shared",
    "6.4": "provider", "6.5": "shared", "6.6": "provider",
    "6.7": "provider", "6.8": "shared", "6.9": "provider",
    "6.10": "shared",
    "7.1": "shared", "7.2": "shared", "7.3": "bank", "7.4": "shared",
    "7.5": "shared", "7.6": "bank", "7.7": "bank", "7.8": "bank",
}

# Section 3.1 of the draft, verbatim in substance: at T3 these are gating.
GATING_T3 = {"5.1", "6.5", "6.6", "7.2", "7.3"}

MAPPING_2023 = {
    "1": "Part IV C.1 Planning",
    "2": "Part IV C.2 Due Diligence and Third-Party Selection",
    "3": "Part IV C.3 Contract Negotiation",
    "4": "Part IV C.4 Ongoing Monitoring",
    "5": "Part IV C.5 Termination",
    "6": "Cross-cutting: Part IV A; C.2-C.4; D.1 Oversight and Accountability",
    # 1.7 is an expansion of item 6.10; the draft's mapping table has no
    # separate 1.7 row, so this is inherited, not quoted.
    "7": "Cross-cutting (expansion of item 6.10): Part IV A; C.2-C.4; D.1",
}

CONDITIONS = {
    "customer_facing": "The agent is customer-facing.",
    "delegation": "Agents delegate to other agents or services.",
    "transaction_initiation": (
        "The agent prepares or initiates payments or account movements."
    ),
    "payment_initiation": "The agent prepares, initiates, or releases payments.",
}


def rules(*pairs):
    return [
        {"tier": tier, "condition": cond,
         "condition_description": CONDITIONS.get(cond)}
        for tier, cond in pairs
    ]


def applicability(item_id: str, printed: str) -> list[dict]:
    """Translate the printed tier cell into machine rules.

    Section 1.7 items print only "T2-T3", but the section itself is the
    payment scenario expanding item 6.10, so they carry the payment
    condition.  That inference is recorded in the output notes.
    """
    if item_id == "1.6":
        return rules(("T1", "customer_facing"), ("T2", "customer_facing"),
                     ("T3", "customer_facing"))
    if item_id == "6.7":
        return rules(("T2", "delegation"), ("T3", None))
    if item_id == "6.10":
        return rules(("T2", "transaction_initiation"),
                     ("T3", "transaction_initiation"))
    if item_id.startswith("7."):
        return rules(("T2", "payment_initiation"),
                     ("T3", "payment_initiation"))
    if printed == "T1–T3":
        return rules(("T1", None), ("T2", None), ("T3", None))
    if printed == "T2–T3":
        return rules(("T2", None), ("T3", None))
    if printed == "T2":
        return rules(("T2", None))
    raise ValueError(f"unrecognised tier marking for {item_id}: {printed!r}")


def build(source: Path) -> dict:
    text = source.read_text(encoding="utf-8")
    section = None
    items = []
    for line in text.splitlines():
        head = re.match(r"^### (1\.[1-7]) (.+)$", line)
        if head:
            section = {"id": head.group(1), "title": head.group(2).strip()}
            continue
        row = re.match(r"^\| (\d+\.\d+) \| (.+) \| (.+) \| (.+) \|$", line)
        if not row or section is None:
            continue
        item_id, question, evidence, printed = (g.strip() for g in row.groups())
        items.append({
            "id": item_id,
            "section": dict(section),
            "question": question,
            "evidence": evidence,
            "tiers_as_printed": printed,
            "applicability": applicability(item_id, printed),
            "critical": item_id in GATING_T3,
            "gating": ({"tiers": ["T3"],
                        "source": "Draft section 3.1, item 4"}
                       if item_id in GATING_T3 else None),
            "owner": OWNERS[item_id],
            "mapping": {
                "interagency_guidance_2023": MAPPING_2023[item_id.split(".")[0]],
                "basis": "section-level, from draft section 2"
                         + ("; 1.7 inherited via item 6.10"
                            if item_id.startswith("7.") else ""),
            },
        })
    ids = [i["id"] for i in items]
    if len(items) != 55 or len(set(ids)) != 55:
        raise ValueError(f"expected 55 unique items, got {len(items)}/{len(set(ids))}")
    if set(ids) != set(OWNERS):
        raise ValueError(f"owner table mismatch: {set(ids) ^ set(OWNERS)}")
    return {
        "schema_version": "1.0",
        "checklist": {
            "title": "Third-Party Risk Assessment Checklist for AI-Agent Systems",
            "version": "0.1",
            "author": "Jiahui Miao",
            "status": "public discussion draft; not a standard or certification",
            "source_file": source.name,
            "source_md5": hashlib.md5(source.read_bytes()).hexdigest(),
            "item_count": len(items),
            "determinations": ["met", "met_with_conditions", "not_met",
                               "not_applicable"],
            "derived_fields_note": (
                "question, evidence and tiers_as_printed are verbatim from "
                "the draft tables. owner (bank/provider/shared), machine "
                "applicability, critical/gating and section-level mapping "
                "are pack metadata. Items 7.1-7.8 print T2-T3 and carry "
                "the payment_initiation condition because draft section "
                "1.7 is the payment scenario expanding item 6.10."
            ),
        },
        "items": items,
    }


def main() -> int:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    data = build(source)
    out = HERE / "checklist.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8")
    print(f"{out.name}: {data['checklist']['item_count']} items, "
          f"source_md5={data['checklist']['source_md5']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
