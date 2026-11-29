---
name: module_gardener
description: Review module lifecycle, propose bounded growth or refactoring, and identify obsolete modules for human review.
---

# Module Gardener Skill

## Description
Manages module lifecycle: spawning new agents, mutating structures, and pruning obsolete modules. Maintains the Garden organism ecosystem. Integrates with coherence_regulator for optimal module health.

## Capabilities
- Spawn new modules from seed patterns
- Mutate existing module structures
- Prune obsolete or critical modules
- Optimize module coherence scores
- Maintain Garden organism balance

## Integration
- Imports from: `api.coherence_regulator`, `api.wave*.py`
- Exports: `spawn_module()`, `mutate_module()`, `prune_module()`
- Triggers: growth events, wave transitions
- Dependencies: random, json, pathlib

## Usage
```python
from skills.module_gardener import manage_module
manage_module(action, module_id, parameters)
```

## Safety
All spawn, mutation, and pruning actions are proposal-only by default. Never prune or delete a module based only on age, low activity, or a heuristic score. Require exact module identity, dependency review, a backup, explicit approval, tests, and a rollback plan before applying changes.


## Evidence-led growth

Use the [Organism Evolution Observatory](../../organism-evolution-observatory/SKILL.md) before multi-step lifecycle changes. Use [aliveness-injector](../../aliveness-injector/SKILL.md) to turn reproducible health signals into bounded repair proposals. Use [play-pressure](../../play-pressure/SKILL.md) to explore alternate growth patterns in an isolated twin.

A low vitality score is a diagnostic signal, not authorization to prune. Keep integrity, safety, reliability, usefulness, freshness, novelty, and maintenance cost as separate dimensions. Unknown evidence stays unknown. Any promotion from proposal to mutation follows this skill's existing approval, backup, test, and rollback requirements.
