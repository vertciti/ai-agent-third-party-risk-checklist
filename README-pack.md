# W1 pack — the checklist as data

Machine-readable companion to Jiahui Miao, *Third-Party Risk Assessment
Checklist for AI-Agent Systems*, v0.1 (December 2026). Python standard
library only; nothing here phones home, and a response file holds pointers
to evidence, never credentials or customer data.

Borrowed, with credit where it is due: routing questions and a high-risk
view from EDUCAUSE HECVAT, a responsibility column from CSA's SSRM, preset
tier packs from Shared Assessments. Not borrowed: a total score. A score
is how a failed kill switch hides behind forty good answers.

## Use it

```bash
python3 route.py answers.json      # six screening answers -> tier + item set
python3 render.py                  # packs/T1..T3 (.md + .csv) and high-risk.md
python3 validate.py response.json  # exit 0 pass, 2 errors, 1 malformed
python3 run_readings.py            # reproduce READINGS.md and the samples
python3 build_checklist.py         # rebuild checklist.json from the draft
```

1. Answer the six questions in `routing.json`. Autonomy, credentials and
   payments set the tier; customer contact, data classes and delegation
   switch conditional items on. A drafting tool routes out of scope, which
   is the point: scope first, questionnaire second.
2. Assess only the items returned. `response.schema.json` describes the
   file; `samples/clean-t3.json` is a synthetic example that passes.
3. Validate before anyone relies on it. The validator refuses Met without
   evidence at T2/T3, a missing or failed T3 gating item (5.1, 6.5, 6.6,
   and 7.2/7.3 where payments are in scope), items outside the tier,
   conditions without a gap, owner and date, and silent tier drift — it
   re-routes your answers and compares.

## Honesty notes

- Questions, evidence and printed tier markings are extracted verbatim
  from the draft tables (55/55 checked against the source). Owner
  (bank/provider/shared), machine applicability and the section-level 2023
  guidance mapping are pack metadata, labelled in `checklist.json`.
- Items 7.1–7.8 print "T2–T3" in the draft; the pack treats them as
  conditional on payment initiation because section 1.7 is the payment
  scenario expanding item 6.10. If you disagree, that is a one-line change
  in `build_checklist.py`, and a good argument to have in the open.
- Item 4.4 is T2-only in the draft, so a full-scope T3 assessment is 54
  items and a full-scope T2 is 55. That is the draft's logic — approval
  queues exist where humans approve — not a bug.
- This pack assesses nothing by itself. It makes an assessment exact,
  reusable and hard to fudge; the judgment stays with the bank.
