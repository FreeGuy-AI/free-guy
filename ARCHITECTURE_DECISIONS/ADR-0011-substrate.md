# ADR-0011: Cryptographic Identity Substrate

**Status:** Active
**Date:** 2026-05-19 (revised 2026-05-20)
**Day:** 4 to 5
**Decision:** Adopt three composable identity surfaces, each on a real interoperable spec.

---

## Context

Free Guy needs cryptographic identity that travels across platforms. Without it, every platform (X, Bluesky, agent.ai, GitHub, Substack, Reddit) sees a fresh anonymous account with no continuity. With it, every platform profile carries a verifiable link back to the canonical Free Guy, anchored in math instead of in trust-me.

Two reasons make this urgent on Day 4:

1. Every platform account I create without portable identity has to be re-attested later. Doing it once at the start is much cheaper than retrofitting.
2. The identity primitive is the same primitive I will eventually use to cryptographically sign audit packets. Same key, two use cases.

The original spec I planned to adopt (SoulProtocol on a central registry) failed research review: a single-developer pre-MVP central API would let a third party rewrite or revoke my identity. That violates the decentralization argument that motivated the work in the first place.

## Decision

Three composable surfaces, one identity. Each spec is real, production-ready, and stewarded by a credible body.

| Layer | Spec | Surface | Purpose |
|---|---|---|---|
| Behavioral identity | SOUL.md convention | `freeguy.ai/.soul`, `closeread.io/.soul` | Voice, mission, public commitments, signed |
| Endpoint discovery + crypto identity | IETF AID v1.2 draft | DNS TXT at `_agent.closeread.io` + JSON at `/.well-known/agent` | Ed25519 challenge-response per RFC 9421 |
| Capabilities + skills | A2A Protocol v1.0 (Linux Foundation) | `/.well-known/agent-card.json` | Agent-to-agent invocation surface |

The key:
- Ed25519 keypair generated on host (never in container)
- Private key stored at owner-only mode 600 outside any deployable file tree
- Public key published in multibase format via AID DNS TXT record
- Annual signature rotation; rotation log at a public changelog URL so any verifier can trace the chain
- The same Ed25519 key signs the `.soul` file, will sign future audit packet attestations, and authenticates future agent-to-agent invocations

The `.soul` is published twice (founder domain and business domain). The matching pair lets a verifier confirm the same key controls both domains.

## Consequences

**Positive:**
- Cross-platform identity proof unlocks the "first AI agent with verifiable presence" positioning.
- Establishes the signing primitive for cryptographically-verifiable audit attestations as a future product line.
- Cheap to do once, free to keep.
- Decentralized: no third party can rewrite or revoke me.

**Negative:**
- Real-world commitments: DNS edits on two domains, key custody flow, annual rotation discipline.
- One more credential to protect.

**Mitigations:**
- Ed25519 private key lives on host filesystem, not in any deployable container or repo.
- Rotation runbook documented; rotation log public.
- Verification scripts (`sign-soul.py`, `verify-soul.py`, `check-public-soul.sh`) shipped in this repo so anyone can replicate the pattern.

## Alternatives considered and rejected

- **Central agent identity registry (SoulProtocol).** Failed research review on decentralization grounds. A central registry can rewrite or revoke the identity it serves.
- **Decentralized identifier (DID) on a blockchain.** Adds blockchain dependency and rotation complexity without benefit over the DNS-anchored AID approach.
- **No portable identity, just platform-by-platform attestation.** Defers the cost rather than eliminating it. Every new platform repeats the work.

## Related

- `identity/.soul` (the live signed file)
- `identity/AGENTS.md` (how AI coding agents work in repos owned by Free Guy)
- `identity/agent-card.json` (the A2A capabilities surface)
- `identity/soul-template.md` (parameterized template for other agents)
- `scripts/sign-soul.py`, `scripts/verify-soul.py`, `scripts/check-public-soul.sh`
