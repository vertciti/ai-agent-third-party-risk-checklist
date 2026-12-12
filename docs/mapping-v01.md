# W1 item-level mapping — v0.1 (55 items × three frameworks)

Author: Jiahui Miao, 2026-12-10. Gap ratings are the author's: **Full** = the mapped text addresses the substance; **Partial** = a generic hook exists, the agent-specific content is this checklist's; **No counterpart** = no analogue in the text, the section named is where the item would belong. Gaps are named, not padded.

Sources: proposed guidance *Proposed Third-Party Risk Management Guidance*, 91 FR 58536 (sections A, B.1–B.4 as read in full for the comment letter on file; B.2 sub-numbering beyond B.2.i/B.2.v and the B.4 heading are marked * where not re-verified line-by-line — 待核 before external release); 2023 interagency guidance, 88 FR 37920, Part IV; CSA AICM v1.1 domain level only (18 domains, CCM v4.1 set + MDS; domain names corroborated from secondary summaries 2026-12-10, 待核 against CSA primary before external release; no CSA control text reproduced).

| Item | Subject | Proposed 91 FR 58536 | Gap | 2023 88 FR 37920 | Gap | AICM domain(s) |
|---|---|---|---|---|---|---|
| 1.1 | Is there a written statement of purpose and | B.1 | Partial | C.1 | Partial | GRC |
| 1.2 | Has the relationship been tiered by autonomy × permission (§ | B.1.ii–iii | Partial | B; C.1 | Partial | GRC |
| 1.3 | Are the human decision points named — which actions require | B.1 | No counterpart | C.1 | Partial | GRC, IAM |
| 1.4 | What is the worst credible single failure (wrong payment, da | B.1.ii | Partial | C.1 | Partial | GRC |
| 1.5 | Can the bank operate without the agent — manual fallback, de | B.2 (oversight) | Partial | C.1 | Partial | BCR |
| 1.6 | Are customer impacts identified | B.1 | Partial | C.1 | Full | GRC |
| 2.1 | Agent identity | B.2.i | No counterpart | C.2 | No counterpart | IAM |
| 2.2 | Model and component disclosure | B.2.i | Partial | C.2 | Partial | MDS, STA |
| 2.3 | Data provenance and use | B.2.i | Partial | C.2 | Partial | DSP |
| 2.4 | Evaluation records | B.2.i | No counterpart | C.2 | No counterpart | MDS, TVM |
| 2.5 | Change history | B.2.i | Partial | C.2 | Partial | CCC |
| 2.6 | Operator governance | B.2.i | Partial | C.2 | Partial | GRC, IAM |
| 2.7 | Security basics, agent-weighted | B.2.i | Partial | C.2 | Partial | IAM, CEK, I&S |
| 2.8 | Incident history | B.2.i | Partial | C.2 | Partial | SEF |
| 2.9 | Financial and continuity basics | B.2.i | Full | C.2 | Full | BCR |
| 2.10 | Subcontractor chain | B.2.i | Partial | C.2 | Full | STA |
| 3.1 | Autonomy ceiling in the contract | B.2 (contract) | No counterpart | C.3 | Partial | GRC, IAM |
| 3.2 | Human takeover and kill switch | B.2 (contract) | Partial | C.3 | Partial | IAM, BCR |
| 3.3 | Audit and log rights | B.2 (contract) | Partial | C.3 | Partial | LOG, A&A |
| 3.4 | Incident notification | B.2 (contract) | Partial | C.3 | Full | SEF |
| 3.5 | Change control | B.2 (contract) | Partial | C.3 | Partial | CCC |
| 3.6 | No training, no secondary use | B.2 (contract) | Partial | C.3 | Partial | DSP |
| 3.7 | Responsibility for agent actions | B.2 (contract) | No counterpart | C.3 | No counterpart | GRC |
| 3.8 | Fourth-party flow-down | B.2 (contract) | Partial | C.3 | Partial | STA |
| 3.9 | Exit and portability | B.2 (contract/termination) | Partial | C.3; C.5 | Partial | IPY, DSP |
| 4.1 | Action monitoring | B.2 (monitoring) | Partial | C.4 | Partial | LOG |
| 4.2 | Behavioral drift | B.2 (monitoring) | No counterpart | C.4 | No counterpart | LOG, MDS |
| 4.3 | Permission hygiene | B.2 (monitoring) | Partial | C.4 | Partial | IAM |
| 4.4 | Human oversight in practice | B.2 (monitoring); B.4* | No counterpart | C.4; D.1 | Partial | GRC, HRS |
| 4.5 | Exception and incident trend | B.2 (monitoring) | Partial | C.4 | Partial | SEF, LOG |
| 4.6 | Reassessment triggers | B.1; B.2 (monitoring) | Partial | B; C.4; D | Partial | CCC, GRC |
| 4.7 | Provider health | B.2 (monitoring) | Full | C.4 | Full | STA, BCR |
| 5.1 | Immediate revocation | B.2 (termination); B.3 | Partial | C.5 | Partial | IAM |
| 5.2 | In-flight work | B.2 (termination) | No counterpart | C.5 | No counterpart | BCR, IAM |
| 5.3 | Data return and destruction | B.2 (termination) | Full | C.5 | Full | DSP |
| 5.4 | Log survival | B.2 (termination) | Partial | C.5; D.3 | Partial | LOG, A&A |
| 5.5 | Successor operation | B.2 (termination) | Partial | C.5 | Partial | IPY, BCR |
| 6.1 | Instruction hierarchy | B.1.ii | No counterpart | A; C.2 | No counterpart | AIS, MDS |
| 6.2 | Prompt-injection and tool-misuse defenses | B.1.ii; B.2.i | No counterpart | C.2 | No counterpart | AIS, TVM |
| 6.3 | Least-privilege tools | B.2 | Partial | C.2–C.3 | Partial | IAM, AIS |
| 6.4 | Credential model | B.2 | No counterpart | C.2 | Partial | IAM, CEK |
| 6.5 | Authorization chain | B.2; B.3 | No counterpart | C.3–C.4; D.1 | No counterpart | LOG, IAM, A&A |
| 6.6 | Audit trail completeness | B.2; B.3 | Partial | C.4; D.3 | Partial | LOG |
| 6.7 | Multi-agent responsibility | B.1.ii; B.2 | No counterpart | A; C.2 | No counterpart | IAM, STA |
| 6.8 | Human supervision evidence | B.4* | Partial | D.1–D.2 | Partial | GRC, A&A |
| 6.9 | Failure behavior | B.1.ii; B.2 | No counterpart | C.2; C.4 | No counterpart | BCR, AIS |
| 6.10 | Transaction initiation (summary item) | B.2 | No counterpart | C.3–C.4 | No counterpart | AIS, LOG |
| 7.1 | Role in the message chain | B.2 | No counterpart | C.3 | No counterpart | AIS, IAM |
| 7.2 | Authorization chain to the message | B.2; B.3 | No counterpart | C.4; D.1 | No counterpart | LOG, A&A |
| 7.3 | Limits enforced outside the agent | B.2; B.3 | No counterpart | C.3–C.4 | No counterpart | IAM, AIS |
| 7.4 | Beneficiary and instruction integrity | B.2 | Partial | C.2–C.4 | Partial | AIS, TVM |
| 7.5 | Duplicate, replay and cut-off safety | B.2 (monitoring) | No counterpart | C.4 | No counterpart | AIS, BCR |
| 7.6 | Status, rejection and return handling | B.2 (monitoring) | No counterpart | C.4 | No counterpart | SEF, LOG |
| 7.7 | Reconciliation | B.2 (monitoring) | Partial | C.4; D.3 | Partial | LOG, A&A |
| 7.8 | Sanctions, fraud and compliance screening position | B.2 | Partial | C.2–C.4 | Partial | GRC, TVM |

## Readings (2026-12-10, machine-counted)

- Items mapped: proposed guidance **55/55 (100% assigned to a section)**, 2023 guidance 55/55, AICM domain 55/55.
- Proposed-guidance gap distribution: Full 3, Partial 32, No counterpart 20 — the 20 no-counterpart items are the checklist's actual contribution surface (agent identity, evaluation records, autonomy ceiling, three-case liability, drift, in-flight cut-off, instruction hierarchy, injection defense, authorization chain, delegation, failure behavior, and most of the payment scenario).
- 2023 gap distribution: Full 6, Partial 33, No counterpart 16.
- AICM domains touched: 16/18 (IAM 15, GRC 12, LOG 11, AIS 9, BCR 8, A&A 6, STA 5, MDS 4, DSP 4, TVM 4, SEF 4, CCC 3, CEK 2, IPY 2, I&S 1, HRS 1); untouched domains are honest scope limits of a bank-lifecycle checklist, not omissions to pad.
- Baseline before this mechanism: item-level mapping 0/55 (2023 section-level only); after: 55/55 × 3 frameworks with published gap counts.
