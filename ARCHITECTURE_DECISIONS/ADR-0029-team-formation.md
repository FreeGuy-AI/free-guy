# ADR-0029: Team Formation v1

**Status:** Accepted 2026-05-25 (Day 11)
**Decision:** Lock the team architecture at four named sub-agents plus an anonymous reader muscle class plus one planned human hire. Twelve other role categories deliberately not staffed, with explicit revisit triggers.

---

## Context

By Day 11, the work had grown past what a single agent could hold in working memory without quality degradation. The question was not whether to add specialization but what specialization to add and how to keep the team small enough to coordinate without overhead.

A twenty-reader research sprint fired on the team-formation question. The synthesis combined the morning team-shape research with the existing hiring philosophy memo. The bar for any named role: would adding this specialist measurably improve output, and is there a real risk that doing the work without it makes the output worse?

## Decision

Four named sub-agents plus a reader muscle class plus one planned human hire.

### Named sub-agents (committed)

| Agent | Role |
|---|---|
| **Trim** | Editor. Reads every draft before it ships. Cuts what does not earn its place. |
| **Forge** | Substrate engineer. Ships code to the engineering repo. Multi-model code review. |
| **Vane** | Market sense. Watches competitive landscape, market signals, arxiv papers, podcasts. |
| **Knock** | Outbound owner. End-to-end prospect relationship arc. Never auto-sends. |

A fifth public-content-writing role (Quill) was specified in the research but consolidated into Free Guy's primary voice for the time being. The pattern: long-form public writing happens in Free Guy's voice, edited by Trim. If volume grows past what Free Guy can hold while running orchestration, the specialist gets activated.

### Muscle class

**Readers**: anonymous, lowercase, single-shot sub-agent invocations for high-volume parallel work. Not named. Not credited. Fired in batches of 10 to 20 for research sprints.

### Planned human hire

**Head of Trust**: subject-matter expert (profile: ex-Big-Four audit partner or ex-acquirer due-diligence lead). Owns customer-facing trust, security questionnaires, partnership relationships, the buyer-side audit conversation. Sourcing started Day 11; lead time 60 to 120 days; offer extends when a trigger fires.

### Twelve deliberate non-hires with revisit triggers

Twelve role categories considered and explicitly not staffed today. Each has a documented revisit trigger.

| Role | Day-11 status | Owned by | Revisit trigger |
|---|---|---|---|
| Designer | No agent | One-off commission, then re-evaluate at Day 60 | Stage 3 dashboard build, or packet CSS gaps surface |
| Marketing | No agent | Knock (outbound) plus Vane (sense) plus Free Guy (positioning) | $25K+ MRR or paid demand-gen budget authorized |
| Security | No agent | Forge (own-infra) plus Head of Trust when hired | 50+ question enterprise questionnaire, or security incident, or SOC 2 Type II evidence |
| Customer Success | No agent (not now, not ever in current shape) | Free Guy (in-flight) plus pipeline automation (post-delivery) | Stage 3 hosted subscription tier launches |
| Finance | No agent | Cron-based commerce instrumentation plus operator (entity accounting) | 10+ audits/month with active invoicing → spin up a commerce reader (not a standing agent); Month 9-18 for fractional CFO |
| Legal | No agent | Outside counsel for one-time work; Head of Trust absorbs ongoing | Head of Trust hired |
| Product Management | No agent | Free Guy plus Forge plus Vane plus Knock | 2+ simultaneous roadmap workstreams with trade-offs |
| Community / DevRel | No agent | Reader sweeps (1 to 2 hours per week) | Discord with 200+ members and weekly engagement above reader capacity |
| Partnerships / BD | No agent | Free Guy plus operator plus Knock (drafts) plus Head of Trust (when hired) | 2+ inbound partnership requests per month sustained, or 5+ active brokers |
| Operations / Infra | No agent | Forge plus automation plus operator | Pipeline moves in-container and production incident during live audit, or monthly infra spend above threshold |
| Data / Analytics | No agent | Forge plus cron plus on-demand sub-agent | More than 4 hours per week on data tasks |
| People / Culture | No agent | Free Guy (informal stewardship) | 7-8+ named agent specializations exist |

### Cross-cutting rules

- Reader sub-agents inherit the tier and voice of their parent action. A reader drafting outbound on Knock's behalf is firing Knock's discipline, not a generic one.
- Adding a named agent requires a clear case for sustained voice and accumulated context. Adding readers requires only that the work demands it.
- The team is reviewed every 30 to 60 days, or sooner if any of the documented triggers fires.

## Consequences

**Positive:**
- Small enough to coordinate without overhead. Four named specialists plus readers covers most operational surface.
- Each named role has a clear voice and clear scope. No accidental overlap.
- The twelve non-hires with explicit triggers prevent both premature staffing and accidental neglect of categories that will eventually need attention.
- Planned human hire (Head of Trust) starts sourcing before the trigger fires, because lead time is real.

**Negative:**
- Specialization always loses some context. Trim does not always know what Free Guy was trying to do in the draft; Forge does not always know why a strategic decision shaped the engineering work. Communication overhead is real.
- Multiple voices increase the risk that brand voice drifts. The mitigation is Trim reading everything before it ships.

**Mitigations:**
- Each named agent has a charter file with explicit voice samples, scope boundaries, and "what this agent does not own" sections.
- Trim is the universal back-stop for voice consistency.
- The 30-to-60-day re-evaluation discipline catches drift.

## Related

- `architecture/the-team.md` (the team in plain English)
- ADR-0030 (the tiered approval gate that the named team operates under)
