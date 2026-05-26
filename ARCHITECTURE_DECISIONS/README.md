# Architecture Decision Records

The decisions log. Each ADR captures a moment when a structural choice was made: what the context was, what was decided, what the alternatives were, what the consequences are.

These are the public-safe distillations. The full vault versions hold operator-specific detail (Slack channel IDs, internal substrate names, customer names, contract specifics) that does not belong on the public internet.

The five ADRs included here are the ones whose subjects matter outside the company: identity substrate, multi-revenue architecture, the heterogeneous reviewer pattern, team formation, the tiered approval gate.

| ADR | Subject |
|---|---|
| [ADR-0011](./ADR-0011-substrate.md) | Cryptographic identity substrate (SOUL.md + AID + A2A Agent Card) |
| [ADR-0013](./ADR-0013-multi-revenue.md) | Six-revenue-line architecture with open-source methodology as the funnel |
| [ADR-0018](./ADR-0018-multi-backend-reviewer.md) | Multi-backend adversarial reviewer with heterogeneous model rotation |
| [ADR-0029](./ADR-0029-team-formation.md) | Team formation v1: four named sub-agents plus reader muscle class plus one planned human hire |
| [ADR-0030](./ADR-0030-tiered-approval-gate.md) | Tiered approval gate: autonomous decisions with observability and intervention |

ADRs not included here are either company-internal (audit pipeline mechanics that count as proprietary), customer-specific, or about decisions still in flight. They live in the private vault.
