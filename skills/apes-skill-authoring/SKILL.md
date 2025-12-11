---
description: Guide for creating Claude Code Skills in APES projects. Use when user says "create a skill", "new skill", "write a skill", "skill template", or asks how to write effective Skill descriptions. NOT for syncing existing skills (that's apes-sync).
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-skill-authoring

# Creating APES Skills

Guide for creating effective Claude Code Skills that activate reliably and integrate with APES framework conventions.

## Quick Start Template

Copy this template to create a new Skill:

```markdown
---
description: [What it does]. Use when [specific triggers]. NOT for [what it's NOT for] (that's [other-skill]).
---

> **When using this Skill, start your response with:** 📚 Using skill: [skill-name]

# [Skill Title]

[1-2 sentence overview]

## [Main Section 1]

[Content with code examples]

## [Main Section 2]

[Content]

## Related Skills

- **[other-skill]** - [brief description]
```

## Description Best Practices

The `description` field is the PRIMARY trigger mechanism. Claude reads it to decide whether to activate the Skill.

### Requirements

- **Max 1024 characters** (hard limit)
- **Third person voice** ("Processes files" not "I process files")
- **No angle brackets** (< or >)

### Must Include

1. **What it does** - Clear statement of purpose
2. **When to use it** - Specific trigger scenarios
3. **Trigger phrases** - Exact words users might say
4. **Disambiguation** - What it's NOT for (critical!)

### Disambiguation Pattern

When your Skill might overlap with another, explicitly state the boundary:

```yaml
# Good - disambiguates from similar skill
description: Git operations for committing and pushing CODE CHANGES. Use when user says "commit", "push", "sync code to git". NOT for framework/Skills syncing (that's apes-sync).

# Bad - overlaps with apes-sync, will cause activation confusion
description: Sync operations for git and framework. Use when syncing anything.
```

### Examples

**Technology Skill:**
```yaml
description: AWS infrastructure patterns and best practices. Use when discussing AWS services, ECS/Fargate, security groups, IAM, or cloud costs. NOT for Terraform syntax (that's apes-terraform).
```

**Workflow Skill:**
```yaml
description: Spec writing standards and EARS acceptance criteria. Use when creating specs, writing user stories, or discussing requirements. Triggers on "create spec", "write spec", "acceptance criteria".
```

**Domain Skill:**
```yaml
description: EIA-930 grid data domain knowledge. Use when discussing balancing authorities, duck curves, demand forecasting, or EIA API quirks. Project-specific, not synced to framework.
```

## APES Naming Convention

| Prefix | Location | Sync Behavior |
|--------|----------|---------------|
| `apes-*` | `apes-framework/skills/` | Synced to projects via apes-sync |
| `[project]-*` | `.claude/skills/` only | Never synced, project-specific |

**Examples:**
- `apes-terraform` - Framework Skill, synced to all projects
- `gridpulse-eia930` - Project Skill, stays in GridPulse only

## Directory Structure

```
.claude/skills/[skill-name]/
├── SKILL.md              # Required: Main instructions
└── scripts/              # Optional: Validation/helper scripts
    └── validate.py
```

Most Skills only need `SKILL.md`. Add `scripts/` only if you need executable code.

## Common Mistakes

### Vague Descriptions
```yaml
# Bad
description: Helps with files and documents.

# Good
description: Create, edit, and analyze .docx files. Use for new documents, track changes, or extracting comments.
```

### Missing Trigger Phrases
```yaml
# Bad - no specific triggers
description: Terraform infrastructure patterns.

# Good - includes what user might say
description: Terraform infrastructure patterns. Use when editing .tf files, discussing infrastructure costs, or planning AWS deployments.
```

### Overlapping Without Disambiguation
```yaml
# Bad - "sync" conflicts with apes-sync
description: Git workflow for syncing code changes.

# Good - explicitly disambiguates
description: Git workflow for committing code changes. NOT for framework sync (that's apes-sync).
```

### First/Second Person Voice
```yaml
# Bad
description: I help you write better code.

# Good
description: Code review patterns and best practices.
```

## Self-Announcement Instruction

Always include this after the YAML frontmatter:

```markdown
> **When using this Skill, start your response with:** 📚 Using skill: [skill-name]
```

This helps users know which Skill activated and aids debugging.

## Testing Your Skill

1. **Start fresh session** - Previous context may affect activation
2. **Use exact trigger phrase** - Say the phrases from your description
3. **Verify emoji appears** - Look for "📚 Using skill: [name]"
4. **Test disambiguation** - Try phrases that might trigger similar Skills
5. **Test negative case** - Ensure unrelated queries don't trigger it

### Validation Script

Run the included validation script to check your Skill:

```bash
python apes-framework/skills/apes-skill-authoring/scripts/validate_skill.py path/to/skill
```

## Content Guidelines

### Keep It Concise
Claude is already knowledgeable. Only add information Claude doesn't have:
- Project-specific patterns
- Non-obvious conventions
- Decision frameworks
- Code examples showing your patterns

### Progressive Structure
- **H1**: Skill title
- **H2**: Major topics (3-7 sections typical)
- **H3**: Subtopics within sections
- **Code blocks**: Real examples from your project
- **Tables**: Quick reference lookups
- **Related Skills**: Links at the end

### What NOT to Include
- Generic tutorials (Claude already knows)
- User-facing documentation
- Setup/installation procedures
- Information available in official docs

## Related Skills

- **apes-sync** - Sync Skills from framework to project
- **apes-spec** - Create specs for new features (including new Skills)
