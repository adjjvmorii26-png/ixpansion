---
name: aliveness-injector
description: Find evidence-backed opportunities to make reusable skills more adaptive, observable, and useful without granting them new permissions.
---

# Aliveness Injector

## Mission

Give a skill a useful feedback loop: observe its real friction, propose a bounded improvement, and measure whether the change helps. "Aliveness" means responsiveness to evidence, not autonomous authority or self-modifying execution.

## Inputs

- Target skill path and exact repository ref
- Existing skill contract and safety boundaries
- Recent failures, user friction, stale dependencies, or missing tests
- Baseline tests and known-good rollback pointer

## Workflow

1. Read the complete target skill and its linked safety contract.
2. Identify one concrete signal that the skill is underperforming. Do not invent telemetry.
3. Separate observed facts from hypotheses and unknowns.
4. Propose at most three bounded improvements, ranked by impact and risk.
5. Choose the smallest change that can be tested independently.
6. Add a regression test reproducing the observed problem.
7. Implement on an isolated branch or version.
8. Run focused and relevant regression tests; record exact outputs.
9. Compare before/after behavior using identical scenarios.
10. Keep the change only when the evidence supports improvement. Otherwise revert or leave it experimental.

## Feedback signals

- Repeated user correction
- Reproducible test failure
- Missing failure-path handling
- Stale or broken dependency
- Repeated manual work that can be safely reduced
- Conflicting instructions or undocumented assumptions

A signal is not proof by itself. Record source, timestamp or revision, and reproduction steps where available.

## Safety boundaries

- Never grant tools, credentials, write access, or approval through a skill mutation.
- Never edit protected branches, production settings, canonical Notion instructions, or secrets without the required authorization.
- Never turn inferred preferences into hard requirements.
- Never claim a skill is healthy based only on metadata or a successful static scan.
- Stop when the target, baseline, provenance, or rollback path is missing.

## Output

Produce a mutation proposal containing target, observed signal, hypothesis, minimal diff, expected benefit, risks, tests, evidence level, and rollback pointer. The default outcome is PROPOSED, not APPLIED.
