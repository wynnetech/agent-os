# Specification: APES Skills Migration

**Status:** ✅ Complete
**Priority:** Medium
**Type:** Implementation
**Created:** 2025-12-10
**Owner:** Architect
**Epic:** [Epic 5: APES Framework Generalization](../../epics/2025-10-02-epic-apes-generalization/)
**ADR:** [2025-12-10-product-adr-apes-skills-first-evolution](../../../../.apes/2-design/adr/2025-12-10-product-adr-apes-skills-first-evolution.md)
**Effort Estimate:** ~23 hours

## Overview

Implement Skills-first architecture for APES framework per the ADR decision. This spec covers migrating technical knowledge from role guidance to Claude Code Skills, creating the sync mechanism between framework and projects, and thinning roles to focus on perspective rather than knowledge.

## User Stories

### 1. Context-Aware Technical Guidance

As a developer, I want technical guidance to auto-activate based on file context, so I don't need to manually load standards or remember which standards apply to my current task.

**Acceptance:** When editing `.tf` files, Terraform patterns automatically available. When editing React Router files, React patterns available. No explicit loading required.

### 2. Framework Skill Sync

As a framework user, I want to sync framework Skills to my project easily, so I get the latest APES patterns without manual file copying.

**Acceptance:** Running "sync from framework" pulls all `apes-*` Skills from apes-framework to project's `.claude/skills/`.

### 3. Thin Roles for Perspective

As an architect, I want roles focused on perspective and judgment, not overloaded with technical knowledge, so sessions start faster and roles provide clearer guidance on priorities.

**Acceptance:** Role guidance files contain only: what to care about, how to make tradeoffs, what to push back on, communication style. All technical patterns live in Skills.

## Scope

### In Scope

- Create 6 framework Skills: `apes-terraform`, `apes-aws`, `apes-react-router`, `apes-fastapi`, `apes-spec`, `apes-sync`
- Create 2 project Skills: `gridpulse-eia930`, `gridpulse-cost-optimization`
- Thin all 5 role guidance files (architect, devops, full-stack, data-engineer, product-owner)
- Create `boundaries.yml` for file/decision boundaries per role
- Update `/start-working` command to read from `.apes/roles/`
- Update `setup-developer.sh` with bootstrap documentation

### Out of Scope

- Agent OS v2 code merge (per ADR decision)
- Rails tech stack Skills (deferred until Rails implementation)
- Automated enforcement of role boundaries (future enhancement)
- Multi-project sync orchestration (single project at a time)
- **CLAUDE.md rules file** - Evaluated and rejected; Skills provide context-specific activation which is more efficient than always-loaded rules. The few "universal" rules (git workflow, test commands) are already covered by Skills that activate when relevant.

## Implementation Phases

### Phase 1: Validation (2 hours) ✅ COMPLETE

**Goal:** Validate that Skills pattern works correctly with existing role system before full migration.

**Tasks:**

1. Create `.claude/skills/apes-terraform/` directory structure
2. Create `SKILL.md` with proper description for activation
3. Migrate content from `tech-01-terraform.md` to Skill
4. Test: Skill activates when editing `.tf` files
5. Test: Skill does NOT activate for unrelated tasks
6. Test: Role + Skill compose correctly together
7. Document validation checklist results

**Skill Structure:**
```
.claude/skills/apes-terraform/
├── SKILL.md           # Description and activation triggers
└── patterns.md        # Terraform patterns content
```

**SKILL.md Format:**
```yaml
---
description: >
  Terraform infrastructure patterns for AWS ECS deployments.
  Use when editing Terraform files (.tf), discussing infrastructure
  costs, or reviewing AWS architecture decisions.
tools:
  - Read
  - Grep
  - Glob
---
```

**Validation Checklist:**
- [ ] Skill activates when editing `.tf` files
- [ ] Skill does NOT activate for Python/TypeScript work
- [ ] Role identity preserved during Skill activation
- [ ] Output quality same or better than JIT standards loading

### Phase 2: Sync Mechanism (3 hours) ✅ COMPLETE

**Goal:** Create `apes-sync` Skill that manages framework-to-project synchronization.

**Tasks:**

1. Create `apes-framework/skills/apes-sync/` in framework
2. Implement bootstrap behavior (first run detection)
3. Implement "sync from framework" command
4. Implement "check sync status" command
5. Implement "push skill to framework" command (optional)
6. Test bootstrap on fresh project simulation
7. Document sync behaviors

**Bootstrap Behavior:**
```
New Project:
1. Create .claude/skills/ if missing
2. Create .apes/roles/ if missing
3. Create .apes/guidance/ if missing
4. Copy all apes-* skills from framework
5. Copy role templates from framework
6. Report what was set up
```

**Sync Commands:**
| Command | Action |
|---------|--------|
| "sync from framework" | Pull all framework content to project |
| "check sync status" | Report drift between framework and project |
| "push skill [name] to framework" | Push skill improvement back (optional) |

### Phase 3: Tech Skills (4 hours) ✅ COMPLETE

**Goal:** Create remaining technical Skills and migrate content from standards.

**Tasks:**

1. Create `apes-aws` Skill (from `tech-02-aws.md`)
2. Create `apes-react-router` Skill (from `tech-03-react-router.md`)
3. Create `apes-fastapi` Skill (from `tech-04-fastapi.md` if exists, or create)
4. Pull all Skills via apes-sync
5. Validate each Skill individually before proceeding to next
6. Update framework README with Skills inventory

**Per-Skill Validation:**
- [ ] Description triggers activation correctly
- [ ] Content is self-contained (no external dependencies)
- [ ] Tool restrictions appropriate (if any)
- [ ] Works with all roles that need it

### Phase 4: Workflow Skills (2 hours) ✅ COMPLETE

**Goal:** Create Skills for development workflows.

**Tasks:**

1. Create `apes-spec` Skill (from `standards-01-spec.md`)
   - Activation: `/create-spec` command, spec discussions
   - Content: Spec structure, phases, acceptance criteria format
2. Test with actual spec creation workflow
3. Validate Skill does not interfere with non-spec work

### Phase 5: Project Skills (4 hours) ✅ COMPLETE

**Goal:** Create GridPulse-specific domain Skills.

**Tasks:**

1. Create `gridpulse-eia930` Skill
   - Activation: EIA-930, grid data, balancing authority terms
   - Content: EIA-930 quirks, BA codes, data quality issues, API patterns
2. Create `gridpulse-cost-optimization` Skill
   - Activation: cost discussions, budget, AWS pricing
   - Content: fck-nat patterns, CloudFlare savings, monitoring costs
3. These remain in `.claude/skills/` only (not in framework)

### Phase 6: Role Refactor (8 hours) ✅ COMPLETE

**Goal:** Thin all role guidance files to perspective-only content.

**Tasks:**

1. Audit current role guidance files for content types:
   - Perspective content (keep in role)
   - Technical knowledge (migrate to Skills)
   - Workflow guidance (migrate to Skills)
2. Create `.apes/roles/` directory structure
3. Create thin role files for each of 5 roles
4. Create `boundaries.yml` for file/decision boundaries
5. Update `/start-working` to load from `.apes/roles/`
6. Full end-to-end validation

**Thin Role Content:**
```markdown
# Architect Role

## What This Role Cares About
- System-wide consistency
- Cross-component boundaries
- Long-term maintainability
- Pattern reuse

## How This Role Makes Tradeoffs
- Simplicity over cleverness
- Consistency over local optimization
- Documentation over tribal knowledge

## What This Role Pushes Back On
- Unnecessary complexity
- Tight coupling between components
- Undocumented architectural decisions

## Communication Style
- Consultative, not directive
- Present alternatives with tradeoffs
- Focus on "why" over "how"
```

**boundaries.yml Format:**
```yaml
architect:
  can_modify:
    - docs/adr/**
    - docs/architecture/**
    - apes-framework/**
    - .apes/epics/**
  cannot_modify:
    - gridpulse-*/app/**
    - gridpulse-*/src/**
  decisions:
    - cross-component APIs
    - technology selection
    - framework evolution
```

### Phase 7: Documentation (2 hours) ✅ COMPLETE

**Goal:** Update all documentation to reflect Skills-first architecture.

**Tasks:**

1. Update `setup-developer.sh` with Skills bootstrap instructions
2. Update framework README with Skills architecture
3. Create `SKILLS.md` inventory document
4. Update `/start-working` command documentation
5. Create migration tracking document

## Acceptance Criteria

### Skills Infrastructure
- [ ] All 6 framework Skills created: `apes-terraform`, `apes-aws`, `apes-react-router`, `apes-fastapi`, `apes-spec`, `apes-sync`
- [ ] All 2 project Skills created: `gridpulse-eia930`, `gridpulse-cost-optimization`
- [ ] `apes-sync` successfully bootstraps Skills to new projects
- [ ] Skills activate based on context without explicit invocation

### Role Refactor
- [ ] All 5 role guidance files thinned to perspective-only
- [ ] `boundaries.yml` defines file/decision boundaries per role
- [ ] `/start-working` loads from `.apes/roles/`
- [ ] Thin roles + Skills provide equivalent quality to heavy roles

### Documentation
- [ ] Framework README updated with Skills architecture
- [ ] `setup-developer.sh` includes Skills bootstrap
- [ ] Migration tracking document created

## Validation Gates

| After Phase | Validate Before Proceeding |
|-------------|---------------------------|
| 1 | Skills activate correctly, compose with roles |
| 2 | apes-sync bootstraps new content correctly |
| 3 | All tech Skills work independently |
| 5 | Project Skills do not sync upstream |
| 6 | Thin roles + Skills = same quality as heavy roles |

## Rollback Plan

If any Skill doesn't work as expected:
1. Keep content in both places temporarily (role AND Skill)
2. Tune Skill description for better activation
3. Re-test activation behavior
4. Only remove from role after validation passes

If role thinning degrades quality:
1. Restore specific knowledge sections to role
2. Mark that content as "role-scoped, not Skill-able"
3. Document why migration didn't work

## File Inventory

### Files to Create

| File | Phase | Purpose |
|------|-------|---------|
| `.claude/skills/apes-terraform/SKILL.md` | 1 | Terraform patterns Skill |
| `apes-framework/skills/apes-sync/SKILL.md` | 2 | Sync mechanism Skill |
| `.claude/skills/apes-aws/SKILL.md` | 3 | AWS patterns Skill |
| `.claude/skills/apes-react-router/SKILL.md` | 3 | React Router Skill |
| `.claude/skills/apes-fastapi/SKILL.md` | 3 | FastAPI Skill |
| `.claude/skills/apes-spec/SKILL.md` | 4 | Spec workflow Skill |
| `.claude/skills/gridpulse-eia930/SKILL.md` | 5 | EIA-930 domain Skill |
| `.claude/skills/gridpulse-cost-optimization/SKILL.md` | 5 | Cost patterns Skill |
| `.apes/roles/architect.md` | 6 | Thin architect role |
| `.apes/roles/devops.md` | 6 | Thin devops role |
| `.apes/roles/full-stack.md` | 6 | Thin full-stack role |
| `.apes/roles/data-engineer.md` | 6 | Thin data-engineer role |
| `.apes/roles/product-owner.md` | 6 | Thin product-owner role |
| `.apes/roles/boundaries.yml` | 6 | Role boundaries |
| `apes-framework/SKILLS.md` | 7 | Skills inventory |

### Files to Modify

| File | Phase | Changes |
|------|-------|---------|
| `apes-framework/commands/start-working.md` | 6 | Load from .apes/roles/ |
| `scripts/setup-developer.sh` | 7 | Add Skills bootstrap docs |
| `apes-framework/framework/README.md` | 7 | Add Skills architecture section |

## Success Metrics

1. **Context Reduction**: Role loading drops from ~300 lines to ~50 lines
2. **Activation Accuracy**: Skills activate correctly >90% of the time
3. **Quality Parity**: Work quality with thin roles + Skills equals heavy roles
4. **Sync Reliability**: Framework Skills sync without errors

## References

- **ADR:** [2025-12-10-product-adr-apes-skills-first-evolution](../../../../.apes/2-design/adr/2025-12-10-product-adr-apes-skills-first-evolution.md)
- **Research:** [2025-12-09-research-apes-upgrade-options](../2025-12-09-research-apes-upgrade-options/)
- **Claude Code Skills Docs:** https://docs.anthropic.com/en/docs/claude-code/skills
- **Epic:** [Epic 5: APES Framework Generalization](../../epics/2025-10-02-epic-apes-generalization/)
