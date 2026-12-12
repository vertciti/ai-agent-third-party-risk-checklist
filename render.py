#!/usr/bin/env python3
"""Render the three preset tier packs, CSVs and the high-risk view.

Each pack lists core items (always asked at that tier) and conditional
items (asked only when the routing answers switch them on), so a reader
never hand-filters the markdown again.
"""
from __future__ import annotations

import csv
import io
import time
from pathlib import Path

from w1lib import HERE, TIERS, load_checklist, rule_for

PROFILES = {
    "T1": "Assistive — retrieves, drafts or recommends; no credentials of "
          "its own, no write access to systems of record.",
    "T2": "Supervised action — acts in bank systems, a human approves each "
          "consequential action before it takes effect.",
    "T3": "Bounded autonomy — completes consequential actions without "
          "prior human approval, inside pre-set limits.",
}


def split(items, tier):
    core, conditional = [], []
    for item in items:
        rule = rule_for(item, tier)
        if rule is None:
            continue
        (conditional if rule["condition"] else core).append((item, rule))
    return core, conditional


def table(pairs, show_condition=False):
    head = "| # | Owner | Gate | Assessment question | Evidence |"
    if show_condition:
        head += " Asked when |"
    lines = [head, "|" + "---|" * (6 if show_condition else 5)]
    for item, rule in pairs:
        gate = "T3 gate" if item["gating"] else ""
        row = (f"| {item['id']} | {item['owner']} | {gate} | "
               f"{item['question']} | {item['evidence']} |")
        if show_condition:
            row += f" {rule['condition_description']} |"
        lines.append(row)
    return "\n".join(lines)


def main() -> int:
    started = time.perf_counter()
    data = load_checklist()
    items, packs = data["items"], HERE / "packs"
    packs.mkdir(exist_ok=True)
    counts = {}

    for tier in TIERS:
        core, conditional = split(items, tier)
        counts[tier] = {"core": len(core), "conditional": len(conditional),
                        "maximum": len(core) + len(conditional)}
        text = [
            f"# W1 v0.1 preset pack — {tier}",
            "",
            f"**{PROFILES[tier]}**",
            "",
            f"{len(core)} core items, {len(conditional)} conditional, "
            f"{len(core) + len(conditional)} at most, of 55 in the full "
            "checklist. Route first (`route.py`): the conditional items "
            "below are asked only when the screening answers switch them on. "
            "Determinations: met / met_with_conditions / not_met / "
            "not_applicable. Owner is pack metadata (bank/provider/shared); "
            "questions and evidence are verbatim from the draft.",
            "", "## Core items", "", table(core),
        ]
        if conditional:
            text += ["", "## Conditional items", "",
                     table(conditional, show_condition=True)]
        (packs / f"{tier}.md").write_text("\n".join(text) + "\n", encoding="utf-8")

        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["item_id", "section", "applicability", "condition",
                         "owner", "critical", "question", "evidence",
                         "determination", "evidence_refs"])
        for kind, pairs in (("core", core), ("conditional", conditional)):
            for item, rule in pairs:
                writer.writerow([item["id"], item["section"]["title"], kind,
                                 rule["condition"] or "", item["owner"],
                                 "yes" if item["critical"] else "",
                                 item["question"], item["evidence"], "", ""])
        (packs / f"{tier}.csv").write_text(buf.getvalue(), encoding="utf-8")

    gates = [(i, rule_for(i, "T3")) for i in items if i["gating"]]
    (packs / "high-risk.md").write_text(
        "# W1 v0.1 high-risk view — the T3 gating items\n\n"
        "Draft section 3.1: at T3 these should be treated as gating. A bank "
        "that cannot revoke, trace or bound the agent is not ready for "
        "bounded autonomy, whatever the rest of the assessment says. "
        "Items 7.2 and 7.3 gate only where the agent touches payments. "
        "There is deliberately no total score: a score is how a failed "
        "kill switch hides behind forty good answers.\n\n"
        + table(gates, show_condition=True) + "\n", encoding="utf-8")

    elapsed = time.perf_counter() - started
    for tier in TIERS:
        c = counts[tier]
        print(f"{tier}: core {c['core']} + conditional {c['conditional']} "
              f"= {c['maximum']} maximum")
    print(f"high-risk view: {len(gates)} gating items")
    print(f"rendered 7 files in {elapsed:.3f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
