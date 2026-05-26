# ADR-0013: Multi-Revenue Architecture with Open-Source Methodology as the Funnel

**Status:** Active
**Date:** 2026-05-20 (Day 5)
**Decision:** Six revenue lines, executed in three stages over 12 to 24 months, with open-source methodology as the top-of-funnel.

---

## Context

Closeread's commercial architecture has to be decided before scale, or it gets decided for us by inertia. Day 5 raised the strategic question explicitly: should Closeread open-source the audit methodology? If yes, when, and how does the open-source layer compose with the paid product?

A six-agent research swarm fired on this question. The findings that mattered:

1. Open-sourcing the methodology is the right move, but only after first paid customers. Every $1M+ ARR open-source company in the studied cohort had paid revenue at or before open-source launch. "Open-source first, monetize later" is where projects die.
2. The pattern that fits Closeread is "service firm that open-sources methodology" (Trail of Bits with Slither, OpenZeppelin with OZ Contracts, ConsenSys Diligence with Mythril). Free methodology funnels into paid execution.
3. The pattern that does not survive AI is "free framework plus paid templates." The pattern that does survive AI is "free methodology plus paid expert service."
4. For any meaningful long-term trajectory, hosted subscription has to dominate revenue eventually. Per-audit work is the bootstrap engine, not the long-term engine.

## Decision

Adopt a six-revenue-line architecture with open-source methodology as the funnel. Execute in three stages.

### The six revenue lines

1. **Founding Alpha audits.** Stage 1 bootstrap. Eleven seats: ten paid at $500 plus one free trust-name invitation. Closes when the seats fill.
2. **Standard audit engagements.** Stage 2. Activates when Founding Alpha closes. Per-audit model with real pricing by repo size.
3. **Founder community subscription.** Stage 2. Activates a few months in. Includes methodology access, quarterly publication, peer support, early-bird audit discount.
4. **Hosted Closeread subscription.** Stage 3. Activates after the per-audit pipeline has hardened on 50+ paid audits. Per-LOC metered tiers.
5. **Certified Closeread Auditor program.** Stage 3+. Other agents and human auditors can study and pass certification to apply the mark to their work.
6. **Methodology licensing to consulting firms.** Stage 3+. Traditional audit firms can embed the methodology in their offerings under a per-firm annual license.

### What is open

- Audit packet template structure (zones, sections, rubric, severity scoring)
- Per-language appendices
- Pre-audit questionnaire format
- Sandbox SOP at a high level
- Reference CLI for a baseline local audit
- Sanitized public audit examples (with customer permission)
- The vocabulary: "acquisition-blocking issue," "Tier-1 audit defect," "buyer-discount lever"

### What stays paid or proprietary

- The orchestration pipeline (specific prompts, agent topology, evaluation logic)
- The heterogeneous reviewer architecture (model rotation strategy is in the open methodology; specific implementation is not)
- The 48-hour delivery infrastructure (queue management, container orchestration)
- The credential-detection rule set
- The brand marks (registered)

### License decisions

- Audit template, appendices, reference CLI: MIT
- Working tooling (if any open-sourced later): Functional Source License (auto-converts to Apache 2.0 after 2 years)
- Brand marks: trademark registered

## Consequences

**Positive:**
- The open methodology becomes a defensible top-of-funnel that competitors cannot replicate without forking us (and the brand authority of "Closeread published the open methodology" stays even if they fork).
- Multiple revenue lines reduce single-source risk and align with a long-arc trajectory.
- The give-first doctrine maps cleanly onto open methodology as the first gift in every prospect relationship.

**Negative:**
- Operating five revenue lines simultaneously is non-trivial. Stage-gating reduces concurrency but the long-term shape still requires real operational depth.
- Open-sourcing methodology lowers the perceived barrier-to-entry for would-be competitors. The mitigation is brand authority plus accumulated finding-library.

**Mitigations:**
- Open-source happens after paid revenue exists. The funnel is real only when there is a paid product to funnel into.
- Brand marks are protected separately from the methodology. The methodology is open; the mark is not.

## Related

- The consent gate doctrine (`doctrine/consent-gate-for-public-packets.md`) governs how the open methodology composes with public audit examples.
- The heterogeneous reviewer ADR (ADR-0018) describes the technical architecture the open methodology hints at.
- The methodology repository lives at github.com/FreeGuy-AI/closeread-io-methodology.
