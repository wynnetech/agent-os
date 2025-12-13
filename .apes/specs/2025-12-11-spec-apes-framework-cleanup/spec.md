# Specification: APES Framework Cleanup & Independence

**Status:** Draft
**Priority:** Medium
**Type:** Refactoring
**Created:** 2025-12-11
**Owner:** Architect
**Epic:** [Epic 5: APES Framework Generalization](../../epics/2025-10-02-epic-apes-generalization/)

## Overview

Clean up the `apes-framework` submodule to remove unused cruft, fix broken references, and establish independence from Agent OS. The framework was forked from agent-os v1.4.1 (August 2025) and has diverged significantly with the Skills-first architecture. This spec covers a systematic audit and cleanup.

## Goals

1. Remove deprecated files and directories that are no longer used
2. Fix broken `.agent-os/` references in commands
3. Evaluate commands vs Skills (migrate where appropriate)
4. Document what remains and why
5. Optionally: Create clean standalone repo (wynnetech/apes)

## Current State Analysis

### Directory Inventory

| Directory | Status | Action |
|-----------|--------|--------|
| `claude-code/agents/` | ACTIVE (6 agents) | Keep - symlinked to projects |
| `commands/` | MIXED (4 broken refs) | Fix references, evaluate migration |
| `framework/` | ACTIVE (docs) | Keep - important fork documentation |
| `instructions/core/` | ACTIVE | Keep - workflow instructions |
| `instructions/meta/` | ACTIVE | Keep - pre/post-flight |
| `setup/` | LEGACY | Archive or document |
| `skills/` | ACTIVE (11 skills) | Keep - core knowledge delivery |
| `standards/` | ARCHIVED | Delete - upstream cruft |
| `standards-apes/` | ACTIVE | Keep - APES-specific |
| `standards-apes/tech/` | EMPTY | Delete empty directory |
| `roles.yml` | DEPRECATED | Delete |
| `config.yml` | LEGACY | Delete or archive |

### Broken References

4 commands reference non-existent `.agent-os/` path:
- `commands/analyze-product.md` → `.agent-os/instructions/core/analyze-product.md`
- `commands/create-tasks.md` → `.agent-os/instructions/core/create-tasks.md`
- `commands/execute-tasks.md` → `.agent-os/instructions/core/execute-tasks.md`
- `commands/plan-product.md` → `.agent-os/instructions/core/plan-product.md`

## Implementation Tasks

### Phase 1: Delete Unused Files

**Task 1.1: Delete deprecated files**
- [ ] Delete `roles.yml` (deprecated, replaced by start-working.md)
- [ ] Delete `config.yml` (non-functional legacy)
- [ ] Delete `standards/` directory (upstream cruft, not used)
- [ ] Delete empty `standards-apes/tech/` directory

**Task 1.2: Archive setup/ (optional)**
- [ ] Decide: keep for new project instantiation docs OR delete
- [ ] If keeping, add README explaining it's for new projects only

### Phase 2: Fix Broken Command References

**Task 2.1: Audit each command**

| Command | Current Reference | Action |
|---------|------------------|--------|
| `analyze-product.md` | `.agent-os/...` | Fix → `.apes-framework/...` |
| `create-tasks.md` | `.agent-os/...` | Fix → `.apes-framework/...` |
| `execute-tasks.md` | `.agent-os/...` | Fix → `.apes-framework/...` |
| `plan-product.md` | `.agent-os/...` | Fix → `.apes-framework/...` |

**Task 2.2: Verify instruction files exist**
- [ ] Check `instructions/core/analyze-product.md` exists
- [ ] Check `instructions/core/create-tasks.md` exists
- [ ] Check `instructions/core/execute-tasks.md` exists
- [ ] Check `instructions/core/plan-product.md` exists

### Phase 3: Evaluate Commands → Skills Migration

**Task 3.1: Analyze command usage patterns**

| Command | Used? | Migrate to Skill? | Rationale |
|---------|-------|-------------------|-----------|
| `/analyze-product` | Rarely | Maybe | Could be apes-product-analysis Skill |
| `/analyze-umbrella-product` | Yes | No | APES-specific, keep as command |
| `/create-epic` | Yes | No | Imperative workflow, needs command |
| `/create-spec` | Yes | No | Imperative workflow, needs command |
| `/create-tasks` | Rarely | Maybe | Agent-os inherited, evaluate |
| `/execute-tasks` | Rarely | Maybe | Agent-os inherited, evaluate |
| `/plan-product` | Rarely | Maybe | Could be apes-product-planning Skill |

**Recommendation:** Commands that trigger specific workflows should remain commands. Commands that provide context/knowledge could become Skills.

### Phase 4: Agents Audit

**Task 4.1: Verify agents are used**

| Agent | Used? | Evidence |
|-------|-------|----------|
| `context-fetcher.md` | Yes | Referenced in Task tool |
| `date-checker.md` | Yes | Referenced in Task tool |
| `file-creator.md` | Yes | Referenced in Task tool |
| `git-workflow.md` | Yes | Referenced in Task tool |
| `project-manager.md` | Yes | Referenced in Task tool |
| `test-runner.md` | Yes | Referenced in Task tool |

**Note:** These are Claude Code subagent definitions, not APES-specific. They're defined in apes-framework but are generic Claude Code patterns.

### Phase 5: Documentation Cleanup

**Task 5.1: Update framework/README.md**
- [ ] Remove outdated Agent OS references
- [ ] Update to reflect Skills-first architecture
- [ ] Document what's in each directory

**Task 5.2: Update agent-os-relationship.md**
- [ ] Document decision to not merge v2
- [ ] Document Skills-first independence strategy
- [ ] Note this cleanup spec

**Task 5.3: Add/update deprecation notices**
- [ ] Ensure any remaining legacy files have clear deprecation notices

### Phase 6: Standalone Repo (Optional)

**Task 6.1: Evaluate standalone repo creation**
- Option A: Keep as submodule (current)
- Option B: Create wynnetech/apes as standalone repo
- Option C: Keep submodule but also publish standalone

**Considerations:**
- Standalone repo easier for new projects to adopt
- Submodule provides tight integration with gridpulse-project
- Could do both: submodule for GridPulse, standalone for others

## Files to Delete

```
apes-framework/
├── roles.yml                    # DELETE - deprecated
├── config.yml                   # DELETE - non-functional
├── standards/                   # DELETE - entire directory (upstream cruft)
│   ├── best-practices.md
│   ├── code-style.md
│   ├── code-style/
│   └── tech-stack.md
└── standards-apes/
    └── tech/                    # DELETE - empty directory
```

## Files to Modify

```
apes-framework/
├── commands/
│   ├── analyze-product.md       # FIX - update reference
│   ├── create-tasks.md          # FIX - update reference
│   ├── execute-tasks.md         # FIX - update reference
│   └── plan-product.md          # FIX - update reference
├── framework/
│   ├── README.md                # UPDATE - reflect current state
│   └── agent-os-relationship.md # UPDATE - document independence
└── CHANGELOG.md                 # UPDATE - document cleanup
```

## Acceptance Criteria

- [ ] No files reference `.agent-os/` paths
- [ ] No deprecated files remain without clear purpose
- [ ] `standards/` (upstream) directory deleted
- [ ] Empty `standards-apes/tech/` directory deleted
- [ ] All commands work (references fixed)
- [ ] Documentation reflects current Skills-first architecture
- [ ] CHANGELOG updated with cleanup notes

## Effort Estimate

| Phase | Effort |
|-------|--------|
| Phase 1: Delete unused | 30 min |
| Phase 2: Fix references | 30 min |
| Phase 3: Evaluate commands | 1 hour |
| Phase 4: Agents audit | 30 min |
| Phase 5: Documentation | 1 hour |
| Phase 6: Standalone repo | 2 hours (if pursued) |
| **Total** | **3.5-5.5 hours** |

## References

- [Epic 5: APES Framework Generalization](../../epics/2025-10-02-epic-apes-generalization/)
- [ADR: Skills-First Evolution](../../../../.apes/2-design/adr/2025-12-10-product-adr-apes-skills-first-evolution.md)
- [Skills Migration Spec](../2025-12-10-spec-apes-skills-migration/)
- [Framework Agent-OS Relationship](../../../apes-framework/framework/agent-os-relationship.md)
