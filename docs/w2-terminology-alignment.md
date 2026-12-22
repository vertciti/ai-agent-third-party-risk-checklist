# W2 — Terminology Alignment Note for AI-Agent Third-Party Assessment (v0.1, December 2026)
Author: Jiahui Miao. Companion to the Third-Party Risk Assessment Checklist for AI-Agent Systems (v0.1). Not a standard, not a certification.

## 1. Why this note exists
The 2023 Interagency Guidance (88 FR 37920) and the 2026 proposed guidance (91 FR 58536) use overlapping but non-identical terms. An assessor working across both generations needs one vocabulary. This note fixes four points.

## 2. "Third party" is the umbrella term
The proposed guidance alternates between "third party" and "service provider." This note uses **third party** throughout, expressly including AI model providers, tool providers, and platform operators behind an agent operator. Where a contract uses "service provider," read it as third party for assessment purposes. (Definition footnote for adoption in contracts and assessment reports.)

## 3. Tiering bridges "critical activity" and risk levels
The 2023 guidance tiers by **critical activity**; the proposed guidance speaks of **reasonably assessed risk levels**. The checklist's tiers map as follows: a relationship whose failure could significantly affect the institution is a critical activity and sits at T3 when the agent holds operational permission for consequential actions, T2 when each consequential action requires prior human approval; non-critical relationships with bounded permission sit at T1–T2 by the same permission test. Tier follows permission, not vendor size.

## 4. Three terms the guidance does not define
Neither guidance generation defines the agent-specific terms. Proposed definitions (original to this note):
- **Autonomous action** — an action selected and sequenced by the system toward a stated goal without a human approving that specific action before it takes effect.
- **Tool use** — invocation by the system of an external tool, API, browser, code execution environment, or other system, as distinct from producing text for human use.
- **Operational permission** — the set of data classes, credentials, accounts, and transaction pathways the system holds or can obtain in the course of operation; the boundary of operational permission, not model capability, sets the assessment tier.

## 5. Exit vocabulary is dual-indexed
The 2023 guidance's "termination" provisions and market usage of "exit strategy" denote the same control family. Checklist exit items are indexed under both terms: *exit strategy (termination assistance)* — covering revocation of credentials and permissions, return and deletion of data, log survival, and continuity of the bank's own operations.

## 6. Status
Offered for formation-stage discussion of shared third-party assessment standards. It claims no endorsement by any standards body or regulator.
