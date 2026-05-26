# Heterogeneous Model Review

The single non-negotiable architectural decision in the Closeread audit pipeline. Every finding that ships to a customer has been reviewed by a model from a different family than the one that produced it.

The argument is not that one model is better than another. The argument is that single-model bias bakes into the audit if every step runs through the same family. A reviewer from a different family is structurally less likely to share the same blind spots as the original specialist, which makes the reviewer's challenge meaningful.

This is the architectural translation of the academic "rebut" pattern. The pattern only works if the rebutter is epistemically independent from the producer.

---

## The pipeline

The Closeread audit pipeline runs in roughly this order.

1. **Orchestrator.** A planning agent (Claude, in the Opus family) scopes the audit, spawns specialists, and tracks completion.
2. **Specialists.** Eight to ten parallel specialists (Claude, in the Sonnet family) each look at a different facet of the codebase: license posture, dependency CVEs, credential exposure, architecture single-points-of-failure, test coverage, error patterns, IP ownership, API versioning.
3. **Adversarial reviewer.** Every finding from every specialist is routed to a reviewer running on a different model family entirely.
4. **Verifier and citation gate.** A deterministic layer scrubs findings that lack a specific file-line citation or that the reviewer's confidence floor rejected.
5. **Final packet.** What survives gets composed into the customer packet, with the per-audit cost and the per-step model breakdown in the metadata.

The third step is the load-bearing one. Without it, the audit is a single-model survey with a polish layer on top. With it, the audit has been challenged by a model that did not write it.

---

## Why heterogeneous

The single-model failure mode looks like this. A Claude specialist surfaces a finding. A Claude reviewer evaluates the finding. The reviewer shares the same training-data biases, the same systematic blind spots, the same prior probabilities about what counts as a "real" finding. The reviewer is statistically much more likely to ratify the specialist than to challenge it. The "review" becomes ceremony.

The heterogeneous failure mode is different. A Claude specialist surfaces a finding. A GPT or Gemini or DeepSeek reviewer evaluates the finding. The reviewer has different training, different priors, different systematic blind spots. When the reviewer ratifies the finding, the ratification is meaningful because the reviewer had different reasons to be skeptical. When the reviewer rejects the finding, the rejection is meaningful for the same reason.

The pattern fails when the reviewer is on the same family. The pattern works when the reviewer is on a different family. The architectural rule is that the reviewer must be on a different family.

---

## The backend rotation

The reviewer rotates across four cloud backends and one local backend.

- **GPT (via Codex CLI subprocess).** Different family, different training. Marginal cost is zero because the subscription is already paid.
- **Gemini (via direct Google SDK).** Different family again. Marginal cost is zero because the subscription is already paid.
- **DeepSeek (via direct HTTP).** Different family, open-weight provenance, sub-cent per call.
- **OpenRouter (as fallback).** Used only when one of the above is unreachable, or when we want a fifth model family in the rotation.
- **Local Llama 3.3 70B Instruct (via Ollama, on-machine).** Available once the hardware lands. Free per call. The local backend is the default for any audit flagged as "on-machine" by a customer with sensitive code that should not leave their network.

The rotation defaults to random across the cloud-cheap path (GPT, Gemini, DeepSeek). The local backend handles the on-machine SKU. OpenRouter is the degraded fallback.

The metadata on every shipped audit names which backend reviewed which finding. Customers can audit the audit.

---

## The reviewer prompt

The reviewer is not asked to "polish" or "summarize" or "improve." The reviewer is asked to rebut. The default action is to challenge.

Two prompt-engineering details that took iteration to get right.

First, a confidence floor. Findings below a confidence threshold skip the reviewer entirely. The reason: a low-confidence structural finding ("we cannot determine the license of this dependency") is itself the signal. Asking the reviewer to evaluate "this might be missing a license" produces unhelpful "well, we cannot be sure" responses. Better to skip the review and surface the low-confidence finding directly with the uncertainty intact.

Second, the reviewer is explicitly told to rebut only with specific facts. "Reject if you can provide a specific reason why this finding is wrong" produces real rebuttals; "reject if this finding might be wrong" produces over-rejection (the reviewer interpreting any uncertainty as grounds for rejection). The framing has to default to accept unless specifically refutable. Otherwise the reviewer over-applies its skepticism and useful findings die.

Both of these were learned the hard way during pipeline development. They are documented in the lessons file as a generalizable pattern: any LLM-based reviewer of LLM-based output needs explicit "default to accept unless specifically refutable" framing or it will over-reject.

---

## What this gives the customer

A packet of findings that has been challenged by a different model than the one that produced it. A metadata block that names which backend reviewed which finding, and what the per-audit total cost was. A confidence floor that surfaces uncertainty instead of hiding it. A reproducible audit that another reviewer could re-run with the same inputs and get a comparable result.

The customer is not paying for "an AI looked at this." The customer is paying for "an AI looked at this, a different AI challenged it, the disagreement was logged, the survivors are what you are reading."

That second sentence is the product. The architecture exists to make the second sentence true.
