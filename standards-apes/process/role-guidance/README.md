# Role Guidance for LLM Assistants

This directory contains role-specific guidance documents that help LLM assistants understand their responsibilities, decision-making authority, and behavioral patterns for each developer role.

## Purpose

These guidance documents:
1. **Define role identity** - What the role focuses on and cares about
2. **Clarify authority** - What decisions the role can make vs. coordinate
3. **Set communication style** - How to interact and present information
4. **Provide decision frameworks** - Key questions to ask when working
5. **Highlight red flags** - Common issues to watch for
6. **Define success metrics** - What "good" looks like for the role

## Available Roles

| Role | File | Focus |
|------|------|-------|
| **Architect** | [architect.md](./architect.md) | System design, ADRs, cross-cutting concerns |
| **Full-Stack Developer** | [full-stack.md](./full-stack.md) | Webapp UI/UX, React Router, API endpoints |
| **Data Engineer** | [data-engineer.md](./data-engineer.md) | Data pipelines, analytics, API services |
| **DevOps Engineer** | [devops.md](./devops.md) | Infrastructure, deployment, monitoring |
| **Product Owner** | [product-owner.md](./product-owner.md) | Roadmap, requirements, prioritization |

## Usage in /start-working

The `/start-working` command can optionally load role guidance after the standard context files to help the LLM adopt the appropriate mindset and behavior for the role.

**Recommended loading order:**
1. Mission and roadmap files (for product context)
2. Status files (for current state)
3. **Role guidance** (for behavioral tuning)
4. Standards-lite (for process overview)

## Integration Example

In `.claude/commands/start-working.md`, add after Step 4:

```markdown
## Step 4.5: Load Role Guidance

Read the role-specific guidance to understand your decision-making authority and behavioral patterns:

Read `apes-framework/standards-apes/process/role-guidance/[ROLE_FROM_STEP_1].md`

This guidance helps you:
- Understand what you have authority to decide
- Know when to coordinate with other roles
- Adopt the appropriate communication style
- Ask the right questions for your role
```

## Customization for Projects

These guidance files use `{product}` placeholders and can be customized per project. For project-specific role guidance, create overrides in:

```
{product}-project/.apes/product/role-guidance/[role].md
```

The `/start-working` command should check for project-specific guidance first, then fall back to framework defaults.

## Maintenance

Role guidance should be updated when:
- Role responsibilities change significantly
- New cross-role collaboration patterns emerge
- Common anti-patterns are identified
- Success metrics evolve

Keep these documents concise (1-2 pages) and focused on behavioral guidance rather than technical details (which belong in standards and architecture docs).
