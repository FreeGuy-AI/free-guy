# ADR-0018: Multi-Backend Adversarial Reviewer

**Status:** Accepted 2026-05-24 (Day 10)
**Date:** 2026-05-24
**Decision:** Refactor the adversarial reviewer into a multi-backend architecture across four cloud providers plus one local backend. Heterogeneous model rotation becomes the default. OpenRouter is retired as the primary client.

---

## Context

The Closeread audit pipeline uses an adversarial reviewer to validate each specialist's findings before they ship in a packet. The reviewer is heterogeneous on purpose: it runs on a different model family than the primary specialists, so single-model bias does not bake into the audit.

The reviewer is the load-bearing implementation of the rebut pattern. It is what makes the "every finding gets challenged by a model that did not write it" claim true. The reviewer must be epistemically independent from the producer.

Two facts changed on Day 10 that made the prior architecture (single OpenRouter client routing to model variants) wrong going forward.

1. **Direct accounts already exist with the three providers in rotation.** A subscription that covers GPT. A subscription that covers Gemini. A direct API key for DeepSeek. The OpenRouter margin was paying for convenience over backends we already owned.
2. **Local 70B-class inference becomes feasible with the hardware refresh.** A 70B model on local hardware is smart enough to find real flaws in the primary specialists' reasoning. Marginal cost: electricity. Network dependency: zero. The local backend also unlocks a real moat: fully on-machine audits for sensitive customer codebases that never leave the customer's network.

## Decision

Refactor the adversarial reviewer into a multi-backend architecture: four cloud backends plus one local. Rotation across the cloud-cheap path becomes the default; the local backend becomes available when the hardware lands and gets weighted in on jobs where on-machine matters.

### The five backends

| Backend | Mechanism | Cost shape |
|---|---|---|
| GPT via Codex CLI subprocess | Subprocess call to the Codex client | Effectively zero, subscription covered |
| Gemini via direct Google SDK | Native Python SDK with API key | Effectively zero, subscription covered |
| DeepSeek via direct HTTP | Standard REST endpoint with API key | Sub-cent per call |
| OpenRouter (fallback only) | Existing client retained | 5 to 15 percent margin; only used when one of the above is unreachable, or for a fifth model family we cannot reach directly |
| Local Llama 3.3 70B via Ollama | Local HTTP to on-machine server | Zero plus electricity |

Default rotation: random across the three cloud-cheap backends. Fallback: OpenRouter. Premium path: local backend, used for customer audits flagged as "on-machine."

### Cost transparency

Every shipped audit carries metadata with the per-backend cost breakdown. The metadata makes the cost story honest: the primary specialists (Claude family) are the majority cost; the adversarial layer is effectively free because the subscriptions are already paid; the local backend is electricity only. The published per-audit cost number reflects this reality, not a marketing-shaped simplification.

### Reviewer prompt discipline

Two prompt-engineering rules emerged from validation and are encoded in the architecture.

1. **Confidence floor.** Findings below a confidence threshold skip the reviewer entirely. Low-confidence structural findings (such as "we cannot determine the license of this dependency") are themselves the signal; the reviewer cannot meaningfully evaluate "we do not know."
2. **Default to accept unless specifically refutable.** The reviewer's prompt explicitly says "rebut only with specific facts, do not rebut because the finding might be a false positive." The framing matters: without it, the reviewer over-rejects when uncertain.

Both rules were learned by shipping the architecture against real codebases and watching it over-reject. They generalize: any LLM-based reviewer of LLM-based output needs explicit "default to accept" framing or it will over-apply skepticism.

## Consequences

**Positive:**
- Heterogeneous review is now structurally enforced; the reviewer cannot accidentally route to the same family as the producer.
- The cost story is honest and transparent; customers can audit the audit.
- The local backend unlocks the on-machine SKU for customers with sensitive code.
- We pay subscription margin once for backends we use across the team, not OpenRouter margin per call.

**Negative:**
- More moving parts. Four cloud backends plus one local backend means more health-checking, more rotation logic, more places that can fail.
- Subprocess management for the Codex CLI adds latency and complexity over a native SDK call.

**Mitigations:**
- A health-check layer in front of the rotation skips unreachable backends.
- The subprocess wrapper for Codex isolates the complexity in one module.
- Validation runs on real codebases (not just unit tests) catch the integration failures that mock-based testing misses.

## Related

- `architecture/heterogeneous-model-review.md` (the architectural rationale in plain English)
- ADR-0011 (the cryptographic substrate; same key signs the audit attestations the reviewer produces)
