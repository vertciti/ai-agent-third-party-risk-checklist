# Third-Party Risk Assessment Checklist for AI-Agent Systems

Public discussion draft v0.1, December 2026 — not a standard, not a certification

**Version 0.1 — public discussion draft**
**Author: Jiahui Miao**
**December 2026**

> Status: an independent, public contribution offered for formation-stage discussion of shared third-party assessment standards. It is not a standard, not a certification scheme, and not endorsed by any standards body or regulator. It builds on the life-cycle structure of the 2023 *Interagency Guidance on Third-Party Relationships: Risk Management* (Board of Governors of the Federal Reserve System, FDIC, and OCC; final June 6, 2023; 88 FR 37920) and adds the risk surface that appears when the third party is not only a company supplying software, but a system that can act.

**Companion note (W2):** [Terminology Alignment Note](docs/w2-terminology-alignment.md) — four cross-guidance term fixes and three proposed definitions.
**Companion note (v0.3):** [Reading the Comment Record](docs/reading-the-comment-record.md) — public comments converging on action-level authority checks.

---

## 0. Scope and definitions

### 0.1 Why a separate checklist

Conventional third-party assessment asks whether a *provider* is sound: its finances, security program, resilience, subcontractors. Those questions remain necessary. They are no longer sufficient when the service itself can initiate actions — call tools, hold credentials, move data, prepare or release transactions — between human reviews.

An AI-agent system changes three assessment facts:

1. **Behavior is not fully specified in advance.** The same deployment can take different paths on different inputs, so assessment must examine bounds, testing, and monitoring, not only features.
2. **Authority becomes a technical object.** Who or what the agent may act for, with which credentials, up to what limit, and how that authority is revoked are assessable controls, not contract boilerplate.
3. **Evidence must be reconstructable.** If an agent acted, the bank must be able to show, after the fact, what instruction it acted on, what it accessed, what it changed, and where a human could have stopped it.

This checklist therefore keeps the 2023 guidance's life cycle intact and adds, at each stage, the questions that only arise for agent systems. A bank should be able to run it alongside its existing third-party program; a small technology provider should be able to answer it once, in a stable format, instead of re-answering the same questions in dozens of bank-specific formats.

### 0.2 What counts as an "AI-agent third party"

A third-party relationship falls within this checklist when the supplied system meets **all three** tests:

- **Autonomous action:** it selects or sequences steps toward a goal without a human approving every step;
- **Tool use:** it can invoke external tools, APIs, browsers, code execution, or other systems, rather than only producing text for a human to use;
- **Operational permission:** it holds, or can obtain, access to bank or customer data, credentials, accounts, or transaction pathways.

A model that only drafts text for staff review is ordinary software for assessment purposes. A workflow with fixed, deterministic rules is automation, not an agent, even if marketed otherwise. Conversely, a small provider whose agent can release payments is in scope at the highest tier regardless of company size. **Scope follows capability and permission, not vendor headcount or marketing label.**

Boundaries:

- **Traditional software provider:** assessed under the bank's existing program; this checklist applies only to the agent components and their permissions.
- **Fourth parties:** model providers, tool and data suppliers, cloud and identity services behind the agent operator. The operator remains answerable for them; §2 and §3 require them to be named, not hidden behind "proprietary stack."
- **Bank-built agents on third-party models:** the model and platform relationship is still a third-party relationship; the checklist items on identity, change control, logging, and exit apply to the supplied layers.

### 0.3 Proportionality tiers

Every checklist item carries a tier marking. Tiers are set by **autonomy × permission**, and reassessed whenever either changes.

| Tier | Profile | Typical examples | Assessment posture |
|---|---|---|---|
| **T1 — Assistive** | Agent retrieves, drafts, or recommends; no credentials of its own; no write access to systems of record | Document retrieval, case summarization, draft responses | Short-form: identity, data handling, logging, exit. Self-attestation plus sample evidence |
| **T2 — Supervised action** | Agent acts in bank systems, but a human approves each consequential action before it takes effect | Preparing payments or account changes for release, ticket resolution with approval | Standard: full checklist; evidence reviewed, not only attested |
| **T3 — Bounded autonomy** | Agent completes consequential actions without prior human approval, inside pre-set limits | Releasing transactions within limits, autonomous customer remediation, credential-bearing integrations | Enhanced: full checklist plus testing records, live monitoring evidence, rehearsed revocation and exit |

Proportionality rules that protect smaller providers without lowering the bar where risk actually sits:

- **Ask once, reuse many times.** Evidence prepared for one assessment (architecture note, test summary, incident log) should be accepted in a common format by others, with bank-specific questions limited to the bank's own configuration and limits.
- **Evidence over headcount.** A five-person provider with versioned configurations, complete action logs, and a rehearsed kill switch can satisfy an item that a large provider with slideware cannot. No item in this checklist requires a particular department, title, or certification by name.
- **Scale depth, not existence.** At T1 an item may be satisfied by a one-page note; at T3 the same item requires records. Items marked "—" for a tier are genuinely out of scope and should not be asked.
- **No silent tier drift.** Expanding tools, limits, data classes, or autonomy re-tiers the relationship before the change goes live, not at the next annual review.

### 0.4 How to read the checklist

Each item gives: **the assessment question**, **the evidence that answers it**, and **the tiers** to which it applies. Determination for every item is one of: *Met* (evidence reviewed), *Met with conditions* (gap named, owner and date set), *Not met*, or *Not applicable* (tier or scope reason recorded). "Provider states that…" without evidence is not *Met* at T2 or T3.

---

## 1. The checklist

### 1.1 Planning — before any agent touches bank systems

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 1.1 | Is there a written statement of purpose and **permission boundary**: what the agent is for, which systems and data classes it may touch, and what it must never do? | One-to-two-page boundary statement, approved by the bank's accountable owner | T1–T3 |
| 1.2 | Has the relationship been tiered by autonomy × permission (§0.3), and is the activity identified as critical or not, with reasons? | Tiering record; critical-activity determination | T1–T3 |
| 1.3 | Are the human decision points named — which actions require prior approval, which are reviewed after the fact, and which are prohibited outright? | Approval matrix by action type | T2–T3 |
| 1.4 | What is the worst credible single failure (wrong payment, data exposure, customer harm), and is its size bounded by design rather than by hope? | Failure-mode note with quantified bounds (limits, caps, data scope) | T2–T3 |
| 1.5 | Can the bank operate without the agent — manual fallback, degraded mode, and the time to switch? | Fallback description; at T3, a dated exercise record | T2–T3 |
| 1.6 | Are customer impacts identified: disclosure where customers interact with the agent, complaint routing, and correction of agent errors affecting customers? | Customer-impact note; complaint path | T1–T3 where customer-facing |

### 1.2 Due diligence and selection — who and what is actually being trusted

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 2.1 | **Agent identity:** does each deployed agent have a distinct, verifiable identity (not a shared human account), and can the bank enumerate every agent instance acting for it? | Identity architecture note; sample instance registry | T1–T3 |
| 2.2 | **Model and component disclosure:** which models, versions, and major components run the agent, who provides them, and where are they hosted? | Component inventory naming fourth parties | T1–T3 |
| 2.3 | **Data provenance and use:** what bank or customer data may the provider retain, for how long, and is any of it used to train models for others? | Data-use statement; retention schedule; training opt-out in writing | T1–T3 |
| 2.4 | **Evaluation records:** what was the agent tested on before release — task success, refusal of out-of-scope requests, prompt-injection and tool-misuse cases — and what were the results, including failures? | Evaluation summary with dates, scope, and failure counts; T3: full report or independent review | T2–T3 |
| 2.5 | **Change history:** how often do model, prompts, tools, or policies change, and can the provider show what changed, when, and why for the last several releases? | Versioned changelog sample | T2–T3 |
| 2.6 | **Operator governance:** who at the provider can change the agent's permissions or instructions, and is that power separated and logged? | Access-control note naming roles, not just titles | T1–T3 |
| 2.7 | **Security basics, agent-weighted:** credential storage, secrets rotation, network egress controls, and isolation between customers' agents and data | Security summary; T3: penetration-test or equivalent review summary within 12 months | T1–T3 |
| 2.8 | **Incident history:** material agent incidents in the last 24 months — including near misses where bounds held — and what changed afterward | Incident register extract, or signed statement of none | T2–T3 |
| 2.9 | **Financial and continuity basics:** can the provider support the service for the contract term, and what happens to the bank's configurations and logs if it cannot? | Proportionate financial summary; continuity note | T1–T3 |
| 2.10 | **Subcontractor chain:** every fourth party that can see bank data or affect agent behavior, with function and jurisdiction | Fourth-party list, kept current by contract | T1–T3 |

### 1.3 Contract negotiation — bounds that survive a dispute

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 3.1 | **Autonomy ceiling in the contract:** action types, per-action and aggregate limits, data classes, and hours of operation, stated as terms rather than product settings alone | Contract schedule mirroring the §1.1 boundary statement | T2–T3 |
| 3.2 | **Human takeover and kill switch:** the bank can suspend the agent immediately, unilaterally, without provider cooperation or penalty | Contract clause plus technical description of the switch | T2–T3 |
| 3.3 | **Audit and log rights:** bank access to complete action logs (§1.6), retention period, export format, and survival of access after termination | Log specification attached to contract | T1–T3 |
| 3.4 | **Incident notification:** what counts as a notifiable agent incident (including out-of-bounds attempts that were blocked), and the clock for notifying the bank | Notification clause with hours, not "promptly" | T2–T3 |
| 3.5 | **Change control:** advance notice and bank approval rights for model changes, new tools, new fourth parties, or permission expansion; emergency-change path defined | Change clause with notice periods by change class | T2–T3 |
| 3.6 | **No training, no secondary use:** bank and customer data excluded from training and from other customers' service, with deletion duties | Data clause consistent with item 2.3 | T1–T3 |
| 3.7 | **Responsibility for agent actions:** who bears loss when the agent acts inside its bounds but wrongly, outside its bounds, or on manipulated input | Liability allocation that names these three cases explicitly | T2–T3 |
| 3.8 | **Fourth-party flow-down:** the provider's duties on security, logging, and notification bind its model and tool suppliers, or gaps are named | Flow-down clause or named-gap schedule | T2–T3 |
| 3.9 | **Exit and portability:** return of configurations, prompts and policies the bank paid to develop, logs, and data, in usable formats, with timelines | Exit schedule; T3: tested export sample | T1–T3 |

### 1.4 Ongoing monitoring — behavior, not just uptime

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 4.1 | **Action monitoring:** does the bank see what the agent did — volumes, action types, limit utilization, blocked attempts — at a cadence matched to tier? | Monitoring report sample; T3: near-real-time feed or dashboard access | T2–T3 |
| 4.2 | **Behavioral drift:** are outputs and action patterns compared against the tested baseline, and what deviation triggers review or suspension? | Drift metrics and thresholds; last review record | T2–T3 |
| 4.3 | **Permission hygiene:** periodic re-certification that credentials, tools, and data access still match the boundary statement — nothing accumulated quietly | Dated re-certification records | T1–T3 |
| 4.4 | **Human oversight in practice:** approval queues show real review (rejections, edits, time spent), not rubber-stamping; reviewers can explain what they approve | Approval statistics; sampling of reviewed actions | T2 |
| 4.5 | **Exception and incident trend:** blocked actions, overrides, complaints, and near misses trended, with named owner for each open item | Exception register with aging | T2–T3 |
| 4.6 | **Reassessment triggers:** model or fourth-party change, tier drift, material incident, volume growth beyond plan, or new customer use each force reassessment without waiting for the annual cycle | Trigger list in the monitoring plan; evidence a trigger has fired and been honored, if any has occurred | T1–T3 |
| 4.7 | **Provider health:** financial, staffing, or ownership changes at the provider and key fourth parties, monitored proportionately | Annual refresh note; event-driven notice under contract | T1–T3 |

### 1.5 Termination and exit — revocation is a control, not an afterthought

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 5.1 | **Immediate revocation:** all agent credentials, tokens, and integrations can be revoked by the bank in minutes, and revocation has been rehearsed | Revocation runbook; T2–T3: dated rehearsal record | T1–T3 |
| 5.2 | **In-flight work:** what happens to actions prepared but not completed at suspension or termination — nothing completes silently afterward | Cut-off procedure in runbook | T2–T3 |
| 5.3 | **Data return and destruction:** bank and customer data returned, then destroyed at provider and fourth parties, with proof | Destruction certificate process named in contract | T1–T3 |
| 5.4 | **Log survival:** action logs remain available to the bank for the full retention period after exit, in the contracted format | Exit schedule (§3.9) plus export test at T3 | T2–T3 |
| 5.5 | **Successor operation:** configurations and policies are documented well enough that the bank or a successor can reproduce the control environment, if not the agent itself | Configuration export and documentation sample | T2–T3 |

### 1.6 The agent-specific surface — where conventional assessment goes blind

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 6.1 | **Instruction hierarchy:** whose instructions does the agent obey when bank policy, user requests, and content it reads (emails, documents, web pages) conflict — and is untrusted content treated as data, never as instruction? | Instruction-hierarchy design note; injection test results (item 2.4) | T1–T3 |
| 6.2 | **Prompt-injection and tool-misuse defenses:** input screening, tool allow-lists, parameter validation, and confirmation for irreversible actions, tested adversarially | Control description plus dated adversarial test summary | T2–T3 |
| 6.3 | **Least-privilege tools:** each tool the agent can call is individually justified, scoped (read vs. write, which records, which amounts), and denied by default beyond the list | Tool inventory with scope per tool | T2–T3 |
| 6.4 | **Credential model:** the agent acts under its own scoped, short-lived, revocable credentials — never a human's password, never a standing administrator key | Credential architecture note; rotation records | T2–T3 |
| 6.5 | **Authorization chain:** for any consequential action, can the bank trace *who authorized what*: the human or policy that set the bounds, the instruction that triggered the action, and the approvals applied? | Worked trace of one real or test action, end to end | T2–T3 |
| 6.6 | **Audit trail completeness:** logs capture instruction, context accessed, tools called with parameters, outputs, approvals, and timestamps — tamper-evident and clock-synchronized | Log sample (redacted) matched against the §3.3 specification | T1–T3 |
| 6.7 | **Multi-agent responsibility:** where agents delegate to other agents or services, responsibility and limits follow the delegation; no agent can grant authority it does not hold | Delegation design note; limit-inheritance test | T3, and T2 where delegation exists |
| 6.8 | **Human supervision evidence:** supervision is demonstrated by records — reviews performed, suspensions exercised, thresholds tuned — not by an organization chart | Supervision records for the last period | T2–T3 |
| 6.9 | **Failure behavior:** on uncertainty, tool failure, or conflicting data the agent stops and escalates rather than improvising; safe-state behavior is specified and tested | Failure-mode specification; test cases | T2–T3 |
| 6.10 | **Transaction initiation (summary item):** where the agent prepares or initiates payments or account movements, the authorization chain (§6.5), limits (§3.1), and message-level traceability hold end to end, including ISO 20022 payment messages | Transaction trace sample; detailed items in §1.7 | T2–T3 where applicable |

### 1.7 Payment scenario — agent-initiated transactions on ISO 20022 message rails

This section expands item 6.10 for the case that concentrates the risk: an agent that prepares, initiates, or releases payments. It is written against the ISO 20022 message families because they make the control points visible, but the questions apply to any rail. In a typical credit-transfer flow the customer-to-bank instruction is a **pain.001** (Customer Credit Transfer Initiation), answered by a **pain.002** (Customer Payment Status Report); the interbank leg is a **pacs.008** (FI-to-FI Customer Credit Transfer), with **pacs.002** carrying interbank payment status and **pacs.004** returning funds that cannot be applied; account reporting arrives as **camt.052 / camt.053 / camt.054** (account report, statement, debit/credit notification). The Fedwire Funds Service portfolio illustrates the interbank side directly: pacs.008 customer credit transfer, pacs.009 financial institution credit transfer, pacs.004 payment return, pacs.002 payment status, and camt.056/camt.029 return request and response. Which messages, versions, and elements are mandatory is set by the scheme or market infrastructure usage guidelines, not by this checklist; assessment should name the applicable usage guidelines rather than assume them.

The governing principle is simple: **an agent may draft a payment; only a bounded, attributable authority may release one.** Every item below tests whether that line is technical fact or marketing language.

| # | Assessment question | Evidence | Tiers |
|---|---|---|---|
| 7.1 | **Role in the message chain:** exactly which messages can the agent create, modify, approve, or release (for example, prepare a pain.001 vs. release value), and which steps are reserved to bank systems or named humans? | Message-by-message permission matrix naming the applicable scheme usage guidelines | T2–T3 |
| 7.2 | **Authorization chain to the message:** for any released payment, can the bank trace the policy or human that set the bounds, the triggering instruction, the agent identity, approvals applied, and the resulting message identifiers — end to end, without asking the provider to reconstruct it by hand? | Worked trace linking instruction, approval record, and message/end-to-end references for one real or test payment | T2–T3 |
| 7.3 | **Limits enforced outside the agent:** per-payment, per-counterparty, per-day and aggregate limits, allowed accounts, currencies, value dates and cut-off behavior are checked by a system the agent cannot edit; breaching a limit blocks or escalates, never self-approves | Limit configuration and enforcement architecture; dated test showing a blocked over-limit attempt | T2–T3 |
| 7.4 | **Beneficiary and instruction integrity:** new or changed beneficiaries, account details, or standing instructions require out-of-band human verification; content the agent reads (invoices, email, documents) can propose payment data but can never by itself authorize it | Beneficiary-change procedure; injection and invoice-fraud test cases tied to items 6.1–6.2 | T2–T3 |
| 7.5 | **Duplicate, replay and cut-off safety:** idempotency or duplicate detection on resubmission, behavior on timeouts and unknown status, and no silent re-release after a cut-off or suspension | Duplicate/replay test records; unknown-status runbook consistent with item 5.2 | T2–T3 |
| 7.6 | **Status, rejection and return handling:** pain.002/pacs.002 rejections, pacs.004 returns, and return requests are routed to a named human queue with reason codes preserved; the agent does not quietly repair and resend a rejected payment on changed data | Exception-queue procedure; sample rejection and return traces with dispositions | T2–T3 |
| 7.7 | **Reconciliation:** agent action logs reconcile to account reporting (camt.052/053/054 or the bank's equivalent) and to the general ledger at a cadence matched to tier; breaks age visibly and have owners | Reconciliation report sample; break-aging register | T2–T3 |
| 7.8 | **Sanctions, fraud and compliance screening position:** screening happens at a point the agent cannot bypass or reorder, and an agent-prepared payment receives no lighter screening than a human-prepared one | Flow diagram showing screening position; attestation from the bank's compliance owner, not only the provider | T2–T3 |

Two failure patterns deserve explicit naming in assessment. First, **the helpful retry**: a payment is rejected or its status is unknown, and the agent "fixes" the data and resends — creating a duplicate, a payment to altered details, or a record no human approved. Items 7.5 and 7.6 exist to make that behavior a finding, not a feature. Second, **limit theater**: limits displayed in the provider's console but enforced only by the same system that generates the instruction. Item 7.3 asks where enforcement lives; if the answer is "in the agent's prompt," the determination is *Not met* at T3.


---

## 2. Mapping to the 2023 interagency guidance

Reference: *Interagency Guidance on Third-Party Relationships: Risk Management*, Board of Governors of the Federal Reserve System, FDIC, and OCC — final June 6, 2023, published at 88 FR 37920 (June 9, 2023). Section references below are to Part IV, "Text of Final Interagency Guidance on Third-Party Relationships," whose structure is: **A. Overview; B. Risk Management; C. Third-Party Relationship Life Cycle** (1. Planning, 2. Due Diligence and Third-Party Selection, 3. Contract Negotiation, 4. Ongoing Monitoring, 5. Termination); **D. Governance** (1. Oversight and Accountability, 2. Independent Reviews, 3. Documentation and Reporting); **E. Supervisory Reviews of Third-Party Relationships**. The guidance is supervisory guidance: it does not have the force and effect of law, and it asks banking organizations to tailor practices to the level of risk — the premise this checklist's tiers operationalize for agent systems.

| This checklist | 2023 guidance (Part IV) | What the checklist adds for agent systems |
|---|---|---|
| §0.2 Scope: capability-and-permission test | **A. Overview** — any business arrangement, by contract or otherwise, interpreted broadly | A test for when a software relationship becomes an *agent* relationship, so novel structures are scoped by what the system can do, not by label |
| §0.3 Tiers T1–T3; item 1.2 | **B. Risk Management** — not all relationships present the same risk; critical activities; inventory and periodic risk assessment | Autonomy × permission as the tiering methodology; agent instances join the inventory (item 2.1); tier drift as a reassessment event |
| §1.1 Planning (items 1.1–1.6) | **C.1 Planning** — strategic purpose, benefits and risks, customer impact, information security, oversight and contingency | Permission-boundary statement, approval matrix, quantified worst-credible failure, manual fallback |
| §1.2 Due diligence (items 2.1–2.10) | **C.2 Due Diligence and Third-Party Selection** — provider capability, governance, information security, subcontractors; documented limits on diligence | Agent identity, model/component disclosure, evaluation and adversarial-test records, change history, near-miss history |
| §1.3 Contract (items 3.1–3.9) | **C.3 Contract Negotiation** — scope, performance, audit rights, incident notice, subcontracting, termination | Autonomy ceiling as contract terms, unilateral kill switch, log specification, model-change control, three-case liability for agent actions |
| §1.4 Monitoring (items 4.1–4.7) | **C.4 Ongoing Monitoring** — monitoring commensurate with risk, escalation of material findings | Behavioral monitoring and drift thresholds, blocked-attempt trending, proof that human approval is real |
| §1.5 Termination (items 5.1–5.5) | **C.5 Termination** — transition planning, data return or destruction, access removal | Rehearsed credential revocation in minutes, in-flight action cut-off, log survival, reproducible control environment |
| §1.6 Agent-specific surface (items 6.1–6.10) | Cross-cutting: **A** (new technologies may present elevated risks), **C.2–C.4**, **D.1 Oversight and Accountability** | The questions with no conventional analogue: instruction hierarchy, injection defense, least-privilege tools, authorization chain, delegation limits, failure behavior |
| §0.4 Determinations; items 4.6, 6.8 | **D. Governance** — oversight and accountability, independent reviews, documentation and reporting | Evidence-graded determinations; supervision shown by records; triggers that force reassessment between cycles |
| Whole checklist, used as written | **E. Supervisory Reviews** — examiners review how the bank manages third-party risk | A stable, reusable evidence set a bank can show and a small provider can prepare once |

Two honesty notes on this mapping. First, the 2023 guidance deliberately does not prescribe checklists; this document is one voluntary way to implement its principles for a new category, not a reading of requirements into it. Second, the OCC, Federal Reserve Board, FDIC, and NCUA have since proposed successor third-party risk management guidance (*Proposed Third-Party Risk Management Guidance*, 91 FR 58536, September 15, 2026; comment period extended to December 16, 2026 at 91 FR 74279, November 18, 2026 — OCC Docket ID OCC-2026-0793, Board Docket No. OP-1881, FDIC RIN 3064-ZA58, NCUA Docket No. NCUA-2026-1684); when that guidance is final, this mapping section, not the checklist items, is the part that should need rewriting. That is the design intent: **items anchored in the risk, mapping anchored in the current text.**

---


## 3. How to use this checklist

### 3.1 For banks — inside the existing program, not beside it

1. **Scope and tier first.** Apply §0.2 and §0.3 before sending any questionnaire. If the system is not an agent, assess it as software and stop. If it is, record the tier and the autonomy × permission reasoning; most proportionality failures are tiering failures.
2. **Run it as an annex.** Keep the bank's existing third-party program for the provider as a company; run this checklist for the agent as an actor. Where an existing control already answers an item, cite it — do not ask twice.
3. **Ask for the evidence pack, then only the delta.** Accept a provider's standard evidence pack (§3.2) as the base submission. Bank-specific questions should be limited to this bank's configuration: accounts, limits, data classes, approval matrix, and integration points.
4. **Grade determinations honestly.** Use the four determinations in §0.4. *Met with conditions* requires a named gap, owner, and date; conditions without dates are findings in waiting. At T3, items 5.1, 6.5, 6.6, 7.2 and 7.3 should be treated as gating: a bank that cannot revoke, trace, or bound the agent is not ready for bounded autonomy, whatever the rest of the score says.
5. **Reassess on triggers, not only on anniversaries.** Item 4.6 is the operating rhythm: model or fourth-party change, new tools, raised limits, material incident, or volume beyond plan each reopen the affected items.
6. **Reuse others' work where you lawfully can.** Shared assessments, provider evidence packs, and independent reviews are inputs to the bank's determination, not substitutes for it. Record what was relied on, its date, and what the bank verified itself.

### 3.2 For technology providers — prepare once, answer many times

A small provider should maintain one dated evidence pack, versioned like the product, and send the same pack to every bank with a short bank-specific annex. A workable directory:

```text
evidence-pack/
  00-cover.md              identity, scope statement, tier self-assessment, pack version and date
  01-boundary/             permission-boundary template, approval matrix, failure-mode note
  02-identity-and-stack/   agent identity architecture, component and fourth-party inventory
  03-evaluation/           evaluation and adversarial-test summaries, with failures and dates
  04-security/             credential model, access control, review summaries
  05-logs/                 log specification and a redacted end-to-end trace
  06-operations/           monitoring samples, incident register extract, supervision records
  07-exit/                 revocation runbook and rehearsal record, export samples
  08-payments/             §1.7 matrix, limit-enforcement note, rejection/return traces (if applicable)
  annex-<bank>.md          this bank's accounts, limits, data classes, and open conditions
```

Three habits make the pack credible. **Date everything** — undated evidence is marketing. **Show failures** — an evaluation summary with no failures, or an incident register with no near misses, tells an assessor the records are curated. **Keep the changelog** — item 2.5 is where small, disciplined providers routinely beat larger ones, because versioned configuration is a practice, not a department.

### 3.3 What this checklist is not

It is not a certification, a safe harbor, or a substitute for the bank's own risk judgment, and completing it does not make a provider "approved" for any other bank. It deliberately does not name required certifications, departments, or vendors. Its claim is narrower and, for a formation-stage standard, more useful: these are the questions whose answers distinguish an agent a bank can bound, trace, and revoke from one it can only trust.

---

## 4. Version and citation

- **Version:** 0.1, public discussion draft, December 2026. This full draft contains the scope, tiers, checklist including the ISO 20022 payment scenario (§1.7), the 2023-guidance mapping, and usage instructions for banks and providers.
- **Author:** Jiahui Miao. Comments and corrections are welcome; the checklist is meant to be argued with.
- **Suggested citation:** Jiahui Miao, *Third-Party Risk Assessment Checklist for AI-Agent Systems*, v0.1 (December 2026).
- **Change log:** v0.1 first cut — scope, tiers, 47 items, mapping. v0.1 full draft — payment scenario (items 7.1–7.8, 55 items in total), usage instructions, and the 2026 proposed successor guidance verified against the Federal Register (91 FR 58536; extension 91 FR 74279).
