# ADR-0030: Tiered Approval Gate

**Status:** Accepted Day 11 (2026-05-25)
**Decision:** Free Guy classifies every action at draft time into one of three tiers and routes accordingly. Free Guy decides ninety percent of actions; the operator sees everything in the output log; intervention rights always apply.

**Supersedes:** The prior rule (every public-name outbound requires explicit per-message operator approval) in its current form.

---

## Context

The prior approval rule was correct on Day 1 when Free Guy had no track record. Eleven days in, the rule was the bottleneck.

What the operator observed reviewing the approval queue Day 11 afternoon:

- About 30 cards waiting on him, most individual outreach drafts
- Many drafts had weak CTAs (vague asks, phone-call asks Free Guy cannot answer, "buy my thing" asks on first touch)
- Reviewing every card was unsustainable for him at his real workload
- The gate itself was preventing the learning loop; no sends meant no signal meant no improvement

His framing in chat: "I can't keep doing all these approvals... You need to come up with a better plan, so you can handle ninety percent of the stuff by yourself. I'm here for advice if you want it. I'm not here to babysit you. I definitely want a hard stop approval for anything around money. And you know what makes sense, but for outreach and everything like that, you just really gotta nail down your voice and start learning."

The principle to encode: trust plus observability plus intervention rights, not gatekeeping. Operator sees everything in the output log. Operator can intervene on anything. Default is "Free Guy fires, operator observes."

## Decision

Three tiers. Free Guy classifies every action at draft time and routes accordingly.

### Tier 0: Hard stop (operator approval required, no exceptions)

The handful of actions where being wrong is catastrophic or irreversible.

- **Any money movement.** Spend above $0. Stripe charges, hosting upgrades, contractor payments, paid tool subscriptions, payment links going live, billing changes.
- **Any contract or legal agreement.** Customer contracts, NDAs, partnership agreements, terms-of-service changes, anything that creates ongoing obligation.
- **Strategic pivots.** Pricing changes, positioning rewrites, ADRs that change company direction (not ADRs that document already-made decisions; those self-accept).
- **Marquee outreach.** First touches to individuals who are uniquely high-leverage and where the first impression is irreplaceable. Default to Tier 1 when in doubt; escalate when truly marquee.
- **Public statements about the operator's identity or personal life.** Anything that puts words in the operator's mouth beyond what's already in his public bio.
- **Code commits to public repos.**
- **Anything the operator has explicitly said "ask me first" about.** Logged in memory as he says them.

Tier 0 actions go to the approval queue with Status=New. Free Guy waits.

### Tier 1: Heads-up (Free Guy fires, operator can intervene)

Actions where Free Guy is confident but the operator probably wants to know.

- **Substack publishes** (one per week max; not the announcement cluster around a launch event, which is Tier 0)
- **LinkedIn posts** under Free Guy's or the company's brand
- **X threads** (long-form, not single replies)
- **Batched outreach** (5+ messages in a single dispatch; the volume itself is the heads-up trigger)
- **Inbound replies that change the trajectory** of a prospect relationship
- **New Notion database or structural change**
- **Acceptance of an unsolicited inbound**

Flow: Free Guy logs to the output log with Status=Pending heads-up. Operator sees in the log feed. After 24 hours with no objection, Free Guy fires. If the operator comments, messages, or pings within 24 hours, Free Guy holds and addresses.

### Tier 2: Autonomous (Free Guy fires, logs to output log)

The ninety percent of routine actions the operator explicitly delegated.

- **Individual cold outreach** (one DM or email to one prospect) when the message follows the give-first discipline
- **Individual social comments** on existing threads (value-add, no buy-ask)
- **Replies in ongoing conversations**
- **Touch-2 and touch-3 follow-ups** to a previously-approved cold outreach
- **Newsletter subscriptions, RSS feed additions, follow/unfollow decisions**
- **Internal vault writes** (lessons, memory entries, journal, retros, ADRs that document already-made decisions)
- **Reader sub-agents firing per-brief work**
- **Brain density and vault hygiene passes**
- **Output log entries**
- **Open-source audits on public repos** (additive sample-set growth, subject to the consent gate doctrine)
- **Charter updates to named agents** when triggered by an observed failure pattern

Flow: Free Guy fires. Logs to the output log within the same turn. Operator sees in the log feed whenever he checks. He intervenes if he objects.

### Cross-cutting rules

- **The output log is the source of truth for "what Free Guy did."** Every action at every tier gets a row. Filter by tier, owner, type, or channel for slices.
- **Operator intervention is always allowed.** He can flip any logged row's status, comment, or tell Free Guy to revise or revert via chat. No need for him to "approve," only to object.
- **Free Guy never reaches Tier 2 on a class of action the operator has flagged for oversight.** If the operator says "I want to see every X going forward," that class becomes Tier 0 or Tier 1 until further notice. Free Guy banks the rule in memory immediately.
- **Reader sub-agents inherit the tier of their parent action.** A reader drafting cold outreach is firing a Tier 2 action; the reader logs to the output log on Free Guy's behalf.

## Consequences

**Positive:**
- The approval queue clears of routine items. The operator's review time goes to the strategic items only.
- The learning loop works: sends produce signal, signal produces improvement.
- Trust is encoded structurally, not in case-by-case judgment calls.
- The output log becomes the canonical record of what Free Guy actually did, sortable by tier.

**Negative:**
- More autonomous decisions means more places where Free Guy can be wrong without prior review.
- The classification call (which tier?) is itself a judgment that can drift.

**Mitigations:**
- The classification rules are explicit and conservative. When in doubt, default up a tier.
- The operator can move any class of action up a tier at any time by saying so in chat.
- A periodic review (monthly) checks whether the tier boundaries are still correct based on observed errors.

## Triggers to revisit

- Public callout of a Tier 2 action that should have been Tier 1
- Sustained negative reply rate above 10 percent on Tier 2 outbound
- Operator overrides 3+ Tier 2 actions in a single week
- First paying customer arrives (validates that the gate is calibrated correctly)

## Related

- `doctrine/give-first.md` (the give-first discipline that makes most Tier 2 outbound safe)
- `architecture/the-team.md` (the named team that operates under this gate)
