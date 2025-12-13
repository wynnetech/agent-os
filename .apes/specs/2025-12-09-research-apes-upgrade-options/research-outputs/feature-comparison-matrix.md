# Agent OS v2 vs APES Feature Comparison Matrix

**Status:** Complete
**Task:** Task 1 - Agent OS v2 Feature Analysis
**Completed:** 2025-12-09

---

## Executive Summary

Agent OS v2.1.1 introduces significant architectural changes from v1.4.1 (APES fork point). The most impactful are:
1. **Skills Integration** - Model-invoked standards (HIGH opportunity for APES)
2. **6-Phase Workflow** - Expanded from 4 phases (MEDIUM opportunity)
3. **Retired Roles System** - v2 dropped roles, APES kept them (CONFLICT)
4. **Compilation Model** - Base install vs APES submodule approach (INCOMPATIBLE)

**Overall Assessment:** Cherry-pick approach recommended. Full merge not feasible due to architectural incompatibilities, but Skills and workflow phases offer significant value.

---

## Detailed Feature Comparison

### Core Architecture

| Agent OS v2 Feature | Description | APES Equivalent | Compatibility | Migration Complexity | Assessment |
|---------------------|-------------|-----------------|---------------|---------------------|------------|
| **Skills Integration (v2.1)** | Standards auto-converted to model-invoked Skills with `standards_as_claude_code_skills` config | Standards-lite + manual JIT loading via `/start-working` | **Compatible** | Low | **HIGH VALUE** - Could dramatically improve context loading |
| **6-Phase Workflow** | plan-product → shape-spec → write-spec → create-tasks → implement-tasks → orchestrate-tasks | 4-phase: create-spec → create-tasks → execute-tasks → validate | **Compatible** | Medium | Add shape-spec and orchestrate-tasks phases |
| **Profiles System** | Replaces project types, supports inheritance and switching | Role-based loading (5 roles in roles.yml) | **Partial** | High | APES roles are more granular; profiles are project-type focused |
| **Standards Injections** | Dynamic context injection into commands based on profile | Manual JIT loading pointers in standards-lite.md | **Compatible** | Medium | Skills approach better than injections |
| **Compilation Model** | Base install at `~/agent-os` + project compilation | Framework as git submodule, runtime loading | **Incompatible** | Very High | Fundamental architecture difference - DO NOT ADOPT |
| **Retired "Roles" System** | v2.1 eliminated Roles, uses standard subagent tooling | Active role system with 5 roles + guidance docs | **Conflict** | N/A | APES diverges - roles are a key differentiator |

### Workflow & Commands

| Agent OS v2 Feature | Description | APES Equivalent | Compatibility | Migration Complexity | Assessment |
|---------------------|-------------|-----------------|---------------|---------------------|------------|
| **`/improve-skills` command** | Enhance Skill descriptions for better discovery | None | **Compatible** | Low | Useful if adopting Skills |
| **shape-spec workflow** | Refine rough ideas into formal requirements (new phase) | Combined in create-spec | **Compatible** | Low | **VALUABLE** - Separates ideation from spec writing |
| **write-spec workflow** | Formalize requirements into specs | create-spec | **Compatible** | Low | Already have equivalent |
| **orchestrate-tasks** | Multi-agent task orchestration with fine-grain control | execute-tasks (single-agent focus) | **Compatible** | Medium | **VALUABLE** - Better for complex epics |
| **implement-tasks** | Single-agent task execution | execute-tasks | **Compatible** | Low | Rename/minor adjustment |

### Configuration

| Agent OS v2 Feature | Description | APES Equivalent | Compatibility | Migration Complexity | Assessment |
|---------------------|-------------|-----------------|---------------|---------------------|------------|
| **`claude_code_commands`** | Enable/disable Claude Code slash commands | Enabled via additionalDirectories | **Compatible** | Low | Already using similar approach |
| **`use_claude_code_subagents`** | Enable/disable Claude Code subagents | Subagents in claude-code/agents/ | **Compatible** | Low | Already have 6 subagents |
| **`agent_os_commands`** | Enable/disable Agent OS commands | Commands in apes-framework/commands/ | **Compatible** | Low | Already using |
| **`standards_as_claude_code_skills`** | Convert standards to Skills | None | **Compatible** | Medium | **KEY ADOPTION OPPORTUNITY** |

### Epic System (APES-only)

| APES Feature | Agent OS v2 Equivalent | Notes |
|--------------|------------------------|-------|
| **Epic System** | None | APES innovation - cross-component features at umbrella level |
| **`/create-epic` command** | None | No multi-repo coordination in Agent OS |
| **Epic-to-spec linking** | None | APES tracks which specs implement which epics |
| **Decision gates** | None | APES innovation for phased feature rollout |

---

## Breaking Changes Analysis

| Change | v1.4.1 (APES fork) | v2.x | Impact on APES | Recommendation |
|--------|-------------------|------|----------------|----------------|
| **Directory naming** | `.agent-os/` | `agent-os/` (no dot) | APES uses `.apes/` already | No impact - already diverged |
| **Instructions → Workflows** | `instructions/` | `workflows/` | APES has `instructions/core/` | Rename if adopting v2 patterns |
| **Recap files location** | In spec folder | Implementation reports | APES tracks in status.md | Minor - can adopt if useful |
| **Decisions log** | Separate file | Embedded in specs | APES uses ADRs | Keep ADR pattern |
| **Commands location** | Project root | `.claude/commands/agent-os/` | APES uses `.claude/commands/` + `apes-framework/commands/` | Similar approach |
| **Roles system** | Active | **RETIRED** in v2.1 | APES relies heavily on roles | **CONFLICT - Keep APES approach** |

---

## Compatibility Assessment Summary

### Can Adopt (Low Risk)
- Skills Integration (`standards_as_claude_code_skills`)
- `/improve-skills` command
- shape-spec workflow phase
- orchestrate-tasks for multi-agent work
- Configuration boolean options

### Can Adapt (Medium Risk)
- 6-phase workflow expansion
- Standards injections pattern (if not using Skills)
- Implementation reports pattern

### Cannot Adopt (Incompatible)
- Compilation model (base install + project compilation)
- Retired Roles system (APES needs roles)
- Directory structure changes (already diverged with `.apes/`)

### APES Advantages Over v2
- **Epic System** - Cross-component feature management
- **Role-Based Loading** - More granular than Profiles
- **Git Submodule Architecture** - Single source of truth, auto-updates
- **Multi-repo Support** - Umbrella + component modules

---

## Migration Complexity Ratings

| Rating | Meaning | Examples |
|--------|---------|----------|
| **Low** | Drop-in adoption, minimal changes | Skills config, improve-skills command |
| **Medium** | Requires refactoring, 1-2 days work | 6-phase workflow, orchestrate-tasks |
| **High** | Significant restructuring, 1+ week | Profiles system integration |
| **Very High** | Architecture change, not recommended | Compilation model |
| **N/A** | Incompatible or conflicting | Retired Roles |

---

## Recommendations

### Immediate Opportunities (Next Sprint)

1. **Adopt Skills Pattern** - Convert standards to Claude Code Skills
   - Start with role guidance docs → Role Skills
   - Convert tech standards → Tech Stack Skills
   - Use `standards_as_claude_code_skills` pattern

2. **Add shape-spec Phase** - Separate ideation from spec writing
   - Insert between product planning and create-spec
   - Helps refine rough ideas before formal specification

### Near-Term Opportunities (Q1 2026)

3. **Add orchestrate-tasks** - Multi-agent coordination
   - Useful for complex epics spanning multiple components
   - Complements existing execute-tasks for single-agent work

4. **Implement `/improve-skills`** - If adopting Skills
   - Helps tune Skill descriptions for better discovery

### Do Not Adopt

- Compilation model (keep submodule architecture)
- Retired Roles (keep APES role system)
- Directory renaming (already using `.apes/`)

---

## Key Insight

**Agent OS v2 retired the Roles system that APES extended.** This is a fundamental divergence:
- v2 simplified to Profiles (project-type focused)
- APES doubled-down on Roles (developer-role focused)

This means APES should:
1. NOT merge v2 wholesale
2. Cherry-pick Skills and workflow improvements
3. Continue evolving role-based approach independently
4. Consider Skills as the modern replacement for both v2's Profiles AND APES's manual JIT loading

---

**Research Notes:**
- v2 documentation: https://buildermethods.com/agent-os/version-2
- Changelog: https://github.com/buildermethods/agent-os/blob/main/CHANGELOG.md
- v2.1.1 released: 2025-10-29
- APES fork point: v1.4.1 (August 2025)
