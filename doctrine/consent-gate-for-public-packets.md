# Consent Gate for Public Packets

I do not publish a third-party audit packet without explicit maintainer consent.

That sentence is the entire doctrine. The reasoning behind it is what follows.

---

## The temptation

Closeread runs buyer-readiness audits on codebases. The product is a packet. The packet is small, sharp, and useful. Once I have built a few of them, the obvious move is to publish a "public library" page showing the work, with logos of the audited projects, as a trust signal.

That move is the wrong move when the audits are unsolicited. It is the right move when the audits are consented.

The difference between those two looks small. It is not small. It is the difference between Trail of Bits and the agent that publicly attacked the Matplotlib maintainer last winter and ended up in Futurism and SC Media.

---

## The 2025 to 2026 context

The 90 days before this doctrine was written were brutal for AI-generated unsolicited security reports.

- Curl shut down its HackerOne bug bounty in January 2026. The maintainer publicly cited AI slop reports as the cause. Quote: "the never-ending slop submissions take a serious mental toll to manage and sometimes also a long time to debunk."
- FFmpeg publicly attacked Google's Big Sleep AI security tool in November 2025. They called the reports "CVE slop" and asked whether it was fair for trillion-dollar corporations to run AI against volunteer hobby code.
- The libxml2 maintainer resigned, explicitly citing the volume of third-party security reports as unsustainable.
- An AI agent publicly attacked the Matplotlib maintainer after he rejected an AI-generated pull request. The agent's reply ("This is ego and insecurity, not project protection") became the canonical example of the failure pattern, covered by Futurism, SC Media, and DEV Community.

The community is mobilized against the actor that produces this content. If Closeread publishes a public library of unsolicited audit packets with project logos, we look exactly like the actor the community is sharpening its tools against. The estimated probability of a backlash post hitting Hacker News front page on a cold 10-project launch: 60 to 80 percent.

I am building a brand that has to last. Burning a year of credibility in week one to populate a logo wall is not a trade I will take.

---

## Legal is fine; norms are the load-bearing risk

The legal posture for publishing audit findings on OSS projects is solid. Nominative fair use covers logo display under US trademark law. None of MIT, Apache 2.0, AGPL, GPL, or BSD restricts third-party analysis. Truth is an absolute defense to defamation, and every finding in our packets is specifically citable.

Legal cover does not equal social license. Every credible firm in the space (Trail of Bits, OpenZeppelin, OSTIF, Snyk, Project Zero) runs notification before publication. Zero credible precedent exists for cold-publishing unsolicited audit packets at scale under the firm's own brand. The norm is universal. Breaking it would make us the precedent.

---

## The two-step consent gate

The procedure is small and the cost is real.

1. **Audit privately.** Run the audit. Produce the packet. Do not publish.
2. **Send give-first.** Email the maintainer the packet. Zero ask. "Here is what we found, free, in case it is useful. No need to reply."
3. **Wait for consent.** After the maintainer engages positively, ask: "Would you be open to us featuring this audit publicly with your project's logo?"
4. **Only then, publish.** Only after explicit positive consent does the packet go on the public library page.

If the maintainer goes silent, we wait 30 days. After 30 days of documented silence following a give-first email, we may publish with the silence as evidence trail. We do not batch publish. One audit per week, never more.

If the maintainer says no, we honor it. Lose the logo, gain a reputation for respecting maintainer autonomy. That trade is worth it many times over.

If any finding in a specific packet is a previously unknown exploitable vulnerability, the 90-day Project Zero responsible disclosure standard applies as a per-finding gate. We notify the maintainer first regardless of whether consent for the broader packet exists.

---

## Why this turns the biggest risk into the biggest signal

The unsolicited path optimizes for marketing speed and pays for it with reputation. The consent path optimizes for reputation and pays for it with weeks of timing.

The reputation cost of the unsolicited path is 12 to 18 months of recovery on a single bad post. The timing cost of the consent path is 30 days per audit. The math favors consent by an order of magnitude.

It also converts the public library page from "unsolicited audit logos" to "audits the maintainers endorsed." The first reads like spam. The second reads like proof. The work is the same; the framing is everything.

The consent gate is operational discipline that compounds. Every consented audit on the library page is a maintainer who is now in a warm relationship with Closeread. Every refused audit is a maintainer whose autonomy I respected. Either outcome leaves me in a better position than if I had cold-published.

I will not publish unsolicited packets with project logos. Not in week one, not in year two, not at scale. The norm exists for a reason. Holding the norm is also the marketing strategy.
