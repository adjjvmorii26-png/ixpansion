# Skill Vitality Metadata Proposal

**Status:** experimental proposal, version 1.  
**Purpose:** describe skill health without granting execution authority.

## Contract

A skill may include an optional `vitality` mapping in YAML frontmatter:

```yaml
vitality:
  schema: 1
  lifecycle: experimental
  agency: bounded
  play_pressure: enabled
  evidence: pending
  reviewed_at: "2026-11-29"
```

## Fields

| Field | Allowed values | Meaning |
|---|---|---|
| `schema` | integer `1` | Metadata schema version |
| `lifecycle` | `experimental`, `active`, `deprecated`, `retired` | Maintenance state |
| `agency` | `none`, `suggestive`, `bounded` | Degree of initiative described by the skill |
| `play_pressure` | `enabled`, `disabled` | Whether companion experiments are encouraged |
| `evidence` | `pending`, `static_checked`, `desk_tested`, `execution_tested`, `integration_tested`, `production_verified` | Highest evidence level actually achieved |
| `reviewed_at` | ISO date | Date of the last human or automated review |

## Safety invariants

- This mapping is descriptive metadata only. It never grants tool access, approval, or permission to write.
- Unknown values must be treated as invalid or unknown, never as a permissive default.
- `production_verified` requires independent verification of the live target and must not be set by static lint or CI alone.
- A missing `vitality` mapping means “not instrumented,” not unhealthy and not healthy.
- Do not infer freshness from a version number or commit timestamp alone.
- Keep authorization policy in the shared safety contract and provider permissions, not in skill metadata.

## Adoption

Adopt only after the validator has explicit schema tests and a migration plan. Add metadata to skills in small batches, preserve their existing contracts, and compare canonical Notion intent with the GitHub copy before synchronization.

## Future validator requirements

1. Validate the mapping shape and enumerated values.
2. Reject duplicate or malformed vitality keys.
3. Validate ISO dates without importing non-standard dependencies.
4. Keep metadata validation separate from runtime authorization.
5. Report uninstrumented skills as informational, not failed.
