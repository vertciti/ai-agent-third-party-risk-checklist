# Versioning policy — Third-Party Risk Assessment Checklist for AI-Agent Systems

Author: Jiahui Miao. Adopted 2026-12-10, adapted at this document's scale from the
release disciplines of Shared Assessments (annual release with published version
delta) and CSA (transition tables, dual-version acceptance, archived withdrawals).

## Cadence
- **Annual major version** (v1.0, v2.0 …): scope, tiers, or item structure may change.
- **Quarterly minor version** (v0.1, v0.2 … / v1.1 …): items added, clarified, or
  retired; mapping sections updated when the mapped text changes.
- **Errata** (v0.1.1): corrections that change no assessment outcome; issued as needed.
- A mapping-only update (e.g., when proposed guidance is finalized) is a minor
  version and must say so: items are anchored in the risk, mapping in the current text.

## Stable item IDs
- Item IDs (1.1, 6.5, 7.3 …) are **never reused**. A retired item keeps its ID in the
  changelog as withdrawn, with the reason and any successor item named.
- Rewording that changes what evidence satisfies an item is a *changed* item in the
  delta, not a silent edit. Editorial fixes are listed as errata.

## Delta publication
- Every release ships a machine-generated delta against the previous release
  (`delta.py`): items added / removed / changed, by stable ID, with counts.
- The delta is part of the release, not an afterthought: a provider who answered
  v0.1 should be able to see in one page what v0.2 asks that v0.1 did not.

## Transition
- **Dual acceptance for six months**: evidence packs prepared against the previous
  minor version remain usable for six months after a new minor version; banks ask
  only for the delta items. Major versions carry a twelve-month transition note
  stating which items moved, merged, or were withdrawn.
- Withdrawn versions stay archived and citable by version number and date; nothing
  is silently overwritten.

## Changelog format
`CHANGELOG.md`, newest first, one block per release:
`## vX.Y — YYYY-MM-DD` then `Added / Changed / Withdrawn / Mapping / Errata`,
each entry naming item IDs. Counts in the block must match the generated delta.

## Mapping discipline
- Item-level mappings name the mapped text's section and a gap rating:
  **Full** (the text addresses the substance), **Partial** (a generic hook exists;
  the agent-specific content is this checklist's), **No counterpart** (the item has
  no analogue in the text; the section named is where it would belong).
- Domain-level mappings to other frameworks do not reproduce their control text.
- Coverage and gap counts are published with the mapping; gaps are named, not padded.
