# APES Framework Skills Inventory

Skills are Claude Code's mechanism for context-aware knowledge delivery. They auto-activate based on conversation context, providing technical guidance without explicit loading.

## Architecture

```
Roles = Perspective (what to care about, how to make tradeoffs)
Skills = Knowledge (technical patterns, domain expertise, workflows)
```

**Key Concept:** Roles are loaded explicitly via `/start-working`. Skills activate automatically per-message based on context matching.

## Framework Skills (`apes-*`)

These Skills are synced from `apes-framework/skills/` to projects via `apes-sync`.

| Skill | Activates On | Purpose |
|-------|-------------|---------|
| `apes-define` | "what problem", "define mission", "requirements", "persona" | DEFINE phase: problem discovery, mission, personas |
| `apes-design` | "create epic", "plan feature", "roadmap", "prioritize", "ADR" | DESIGN phase: epics, features, roadmap, ADRs |
| `apes-spec` | "create spec", spec discussions | BUILD phase: spec writing standards, EARS format |
| `apes-status` | "project status", "update status", "sync status", "incident" | STATUS phase: status tracking, incidents |
| `apes-terraform` | `.tf` files, Terraform discussions | IaC patterns, AWS ECS deployment |
| `apes-aws` | AWS services, infrastructure costs | AWS best practices, cost optimization |
| `apes-react-router` | React Router routes, loaders, actions | React Router v7 patterns, Prisma |
| `apes-fastapi` | FastAPI routes, Python APIs | FastAPI patterns, SQLAlchemy Core |
| `apes-sync` | "sync skills", framework sync | Skill synchronization commands |
| `apes-git-workflow` | git commits, submodules | Multi-repo git workflow |
| `apes-service-communication` | API contracts, SSR vs client-side, endpoint notation | Multi-tier service patterns |
| `apes-skill-authoring` | "create a skill", "new skill", "skill template" | Skill creation guide, best practices |
| `apes-onboarding` | "what is APES", "explain APES", bootstrap | Framework education, project setup |

## Project Skills

Project-specific Skills stay in `.claude/skills/` and are NOT synced to framework.

| Skill | Activates On | Purpose |
|-------|-------------|---------|
| `gridpulse-eia930` | EIA-930, duck curve, balancing authority | EIA grid data domain knowledge |
| `gridpulse-cost-optimization` | budget, $40/month, cost reduction | GridPulse cost patterns |

## Utility Skills

| Skill | Activates On | Purpose |
|-------|-------------|---------|
| `debug-skills` | "show skills" | Forces verbose skill announcements |

## Skill Activation

Skills activate based on their `description` field in YAML frontmatter:

```yaml
---
description: Terraform infrastructure patterns. Use when editing .tf files or discussing infrastructure.
---
```

**Trigger types:**
- File extensions: `.tf`, `.tsx`, `.py`
- Keywords: "terraform", "duck curve", "budget"
- Actions: "create spec", "sync skills"

## Creating New Skills

For detailed guidance, use the **apes-skill-authoring** Skill (say "create a skill" to activate it).

### Quick Reference

**Framework Skill** (shared across projects):
1. Create in `apes-framework/skills/[skill-name]/SKILL.md`
2. Add YAML frontmatter with `description`
3. Add self-announcement instruction
4. Sync to projects via `apes-sync`

**Project Skill** (project-specific):
1. Create in `.claude/skills/[skill-name]/SKILL.md`
2. Add YAML frontmatter with `description`
3. Add self-announcement instruction
4. Do NOT sync to framework

**Validate your Skill:**
```bash
python apes-framework/skills/apes-skill-authoring/scripts/validate_skill.py path/to/skill
```

### Skill Template

```markdown
---
description: [What this skill covers]. Use when [activation triggers].
---

**IMPORTANT: When this Skill is activated, you MUST begin your response with exactly:**
```
📚 Using skill: [skill-name]
```

# [Skill Title]

[Content organized by topic with code examples, patterns, and best practices]
```

## Debugging Skills

To see which Skills are active during a conversation:

```
> show skills
```

This activates `debug-skills` which forces verbose announcements for all subsequent messages.

## Sync Commands

| Command | Action |
|---------|--------|
| "sync skills from framework" | Pull all `apes-*` Skills to project |
| "check skill sync status" | Report drift between framework and project |
| "bootstrap skills" | Initial setup for new projects |

## Naming Convention

- `apes-*` = Framework Skills (synced from apes-framework)
- `[project]-*` = Project Skills (local only, never synced upstream)
- `debug-*` = Utility Skills (debugging aids)

## References

- [Claude Code Skills Documentation](https://docs.anthropic.com/en/docs/claude-code/skills)
- [ADR: Skills-First Evolution](../.apes/2-design/adr/2025-12-10-product-adr-apes-skills-first-evolution.md)
- [Implementation Spec](../.apes/specs/2025-12-10-spec-apes-skills-migration/spec.md)
