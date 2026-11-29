---
name: play-pressure
description: Generate bounded creative companion experiments for serious skills and selectively test useful ideas against the original contract.
---

# Play Pressure

## Mission

Prevent serious workflows from becoming brittle by generating a playful experimental twin, testing the twin against real constraints, and selectively transferring useful ideas. Play is a research technique, not decoration or a permission bypass.

## Protocol

1. **Anchor:** capture the original skill's purpose, inputs, outputs, invariants, safety boundaries, and baseline tests.
2. **Invert:** create one alternative framing, interaction pattern, or workflow structure that challenges an assumption without changing the target's authority.
3. **Constrain:** keep the experiment isolated, reversible, and clearly labeled experimental.
4. **Stress:** test normal cases, edge cases, malformed inputs, failures, timeouts, duplicate actions, and unavailable dependencies.
5. **Harvest:** identify specific behaviors that improve clarity, reliability, usability, or maintainability.
6. **Splice:** propose a minimal patch transferring only the proven useful parts.
7. **Compare:** run the same tests against original and candidate. Record regressions and maintenance cost.
8. **Decide:** retain, revise, or discard the twin. Do not merge a novelty whose benefit cannot be demonstrated.

## Experiment prompts

- Can the workflow explain its next action before taking it?
- Can a complex operation be represented as a reversible preview?
- Can an error become a useful diagnostic instead of a vague failure?
- Can a repeated step be made idempotent?
- Can a quiet or no-op state be reported clearly without inventing activity?
- Can the skill expose a smaller, more composable capability?

## Evaluation

Score each dimension independently from 0 to 3: usefulness, clarity, reliability, safety, and maintenance cost (reverse-scored). Explain each score with evidence. A zero in safety blocks promotion regardless of the total. Unknown is not zero and must remain explicitly unknown.

## Safety boundaries

- The twin never inherits credentials or elevated permissions from the original.
- No random production behavior, hidden side effects, or automatic activation.
- No destructive action, external publication, merge, deployment, or canonical artifact overwrite without the relevant approval.
- Preserve the original and its rollback pointer until the candidate is accepted.
- Do not transfer an experimental behavior solely because it is novel or entertaining.

## Output

Return the original contract, experiment hypothesis, isolated twin, test matrix, observed results, harvested ideas, proposed splice diff, and retain/revise/discard decision.
