# APES Skills Migration - Spec Lite

**Status:** Ready | **Effort:** ~23h | **Epic:** 5 (APES Generalization)

## What

Implement Skills-first architecture: migrate technical knowledge from roles to Claude Code Skills, create sync mechanism, thin roles to perspective-only.

## Why

- Skills auto-activate based on context (no manual loading)
- Roles become lightweight "job descriptions" (faster startup)
- Framework Skills shared across projects (consistency)
- Independence from Agent OS v2 (less maintenance)

## Deliverables

| Phase | Deliverable | Hours |
|-------|-------------|-------|
| 1 | `apes-terraform` Skill + validation | 2h |
| 2 | `apes-sync` Skill (bootstrap/sync) | 3h |
| 3 | `apes-aws`, `apes-react-router`, `apes-fastapi` | 4h |
| 4 | `apes-spec` Skill | 2h |
| 5 | `gridpulse-eia930`, `gridpulse-cost-optimization` | 4h |
| 6 | Thin all 5 roles + boundaries.yml | 8h |
| 7 | Documentation updates | 2h |

## Key Files

**Create:**
- `.claude/skills/apes-*/SKILL.md` (6 framework Skills)
- `.claude/skills/gridpulse-*/SKILL.md` (2 project Skills)
- `.apes/roles/*.md` (5 thin role files)
- `.apes/roles/boundaries.yml`

**Modify:**
- `apes-framework/commands/start-working.md`
- `scripts/setup-developer.sh`

## Validation Gates

1. After Phase 1: Skills activate + compose with roles
2. After Phase 3: All tech Skills work independently
3. After Phase 6: Thin roles + Skills = same quality

## Links

- [Full Spec](spec.md)
- [ADR](../../../../.apes/2-design/adr/2025-12-10-product-adr-apes-skills-first-evolution.md)
- [Research](../2025-12-09-research-apes-upgrade-options/)
