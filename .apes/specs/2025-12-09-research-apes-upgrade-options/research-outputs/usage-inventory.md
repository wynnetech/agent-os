# Agent OS Usage Inventory in APES

**Status:** Complete
**Task:** Task 2 - Current Agent OS Usage Audit
**Completed:** 2025-12-09

---

## Executive Summary

APES inherits **core SDD workflow** from Agent OS v1.4.1 but has significantly extended it with:
- Epic system for multi-repo coordination
- Role-based context loading (5 roles)
- Microservices-specific standards (32 files in standards-apes/)
- Git submodule architecture

**Key Finding:** APES uses ~40% of Agent OS patterns but has replaced/extended most with APES-specific implementations. The primary value from Agent OS is the **SDD philosophy and command structure**, not the actual file contents.

---

## File Categories

| Category | Description | Count |
|----------|-------------|-------|
| **Used as-is** | Inherited from Agent OS, no modifications | 7 files |
| **Extended** | Agent OS base with APES additions | 12 files |
| **APES-only** | Created by APES, no Agent OS equivalent | 69 files |
| **Unused** | Exists in Agent OS but not in APES | ~10 features |

---

## Inventory by Directory

### `apes-framework/commands/` (7 files)

| File | Category | Agent OS Origin | APES Changes |
|------|----------|-----------------|--------------|
| `analyze-product.md` | **Used as-is** | v1.4.1 | None |
| `analyze-umbrella-product.md` | **APES-only** | None | Multi-repo analysis |
| `create-epic.md` | **APES-only** | None | Epic system |
| `create-spec.md` | **Extended** | v1.4.1 | Epic linking |
| `create-tasks.md` | **Used as-is** | v1.4.1 | Minor |
| `execute-tasks.md` | **Used as-is** | v1.4.1 | None |
| `plan-product.md` | **Used as-is** | v1.4.1 | None |

**Summary:** 4 used as-is, 1 extended, 2 APES-only

### `apes-framework/instructions/core/` (10 files)

| File | Category | Agent OS Origin | APES Changes |
|------|----------|-----------------|--------------|
| `analyze-product.md` | **Used as-is** | v1.4.1 | None |
| `analyze-umbrella-product.md` | **APES-only** | None | Multi-repo analysis |
| `create-epic.md` | **APES-only** | None | Epic creation workflow |
| `create-spec.md` | **Extended** | v1.4.1 | Epic linking, component detection |
| `create-tasks.md` | **Extended** | v1.4.1 | Epic-aware task creation |
| `execute-task.md` | **Used as-is** | v1.4.1 | None |
| `execute-tasks.md` | **Extended** | v1.4.1 | Multi-component coordination |
| `plan-product.md` | **Used as-is** | v1.4.1 | None |
| `post-execution-tasks.md` | **APES-only** | None | Post-implementation validation |
| `start-working.md` | **APES-only** | None | Role-based context loading |

**Summary:** 4 used as-is, 3 extended, 3 APES-only

### `apes-framework/instructions/meta/` (2 files)

| File | Category | Agent OS Origin | APES Changes |
|------|----------|-----------------|--------------|
| `pre-flight.md` | **Extended** | v1.4.1 | Added role checks |
| `post-flight.md` | **Extended** | v1.4.1 | Added submodule sync |

**Summary:** 0 used as-is, 2 extended, 0 APES-only

### `apes-framework/standards/` (5 files - upstream namespace)

| File | Category | Agent OS Origin | APES Changes |
|------|----------|-----------------|--------------|
| `best-practices.md` | **Used as-is** | v1.4.1 | None |
| `code-style.md` | **Used as-is** | v1.4.1 | None |
| `tech-stack.md` | **Used as-is** | v1.4.1 | None (APES uses standards-apes/) |
| `code-style/css-style.md` | **Used as-is** | v1.4.1 | None |
| `code-style/html-style.md` | **Used as-is** | v1.4.1 | None |
| `code-style/javascript-style.md` | **Used as-is** | v1.4.1 | None |

**Summary:** 6 used as-is, 0 extended, 0 APES-only
**Note:** Preserved for potential upstream merges, but APES uses `standards-apes/` for actual standards

### `apes-framework/standards-apes/` (32 files - APES namespace)

**All APES-only** - No Agent OS equivalent

| Subdirectory | Files | Purpose |
|--------------|-------|---------|
| `development/` | 10 | Spec, user story, task, ADR, architecture, documentation |
| `tech/` | 14 | Terraform, AWS, React Router, FastAPI, PostgreSQL, Docker, etc. |
| `process/` | 7 | Core principles, development workflow, roles |
| `security/` | 1 | Secrets management |

**Key File:** `standards-lite.md` - JIT loading index for all standards

### `apes-framework/claude-code/agents/` (6 files)

| File | Category | Agent OS Origin | APES Changes |
|------|----------|-----------------|--------------|
| `context-fetcher.md` | **Extended** | v1.4.1 | Added umbrella awareness |
| `date-checker.md` | **Used as-is** | v1.4.1 | None |
| `file-creator.md` | **Extended** | v1.4.1 | Epic templates |
| `git-workflow.md` | **Extended** | v1.4.1 | Submodule support |
| `project-manager.md` | **Extended** | v1.4.1 | Epic coordination |
| `test-runner.md` | **Used as-is** | v1.4.1 | None |

**Summary:** 2 used as-is, 4 extended, 0 APES-only

### `apes-framework/framework/` (7 files - APES-only meta-documentation)

| File | Purpose |
|------|---------|
| `README.md` | Framework overview |
| `agent-os-relationship.md` | Fork documentation |
| `upstream-sync.md` | Merge strategy |
| `directory-structure.md` | Project layout |
| `generalization-principles.md` | Template patterns |
| `runtime-integration.md` | Command/agent loading |
| `tech-stacks.md` | React Router vs Rails options |

### Config Files

| File | Category | Purpose |
|------|----------|---------|
| `config.yml` | **Extended** | Agent OS version, disabled agents (APES uses different approach) |
| `roles.yml` | **APES-only** | Role definitions for context loading |
| `CHANGELOG.md` | **Extended** | Version history with APES additions |
| `README.md` | **Extended** | Framework overview |

---

## APES-Specific Additions (Not in Agent OS)

### 1. Epic System
- `/create-epic` command
- `instructions/core/create-epic.md` workflow
- Epic templates in `file-creator.md`
- Epic-to-spec linking in `create-spec.md`

### 2. Role-Based Context Loading
- `roles.yml` with 5 role definitions
- `/start-working` command
- `instructions/core/start-working.md` workflow
- Role guidance docs in `process/role-guidance/`

### 3. Umbrella Architecture Support
- `analyze-umbrella-product.md` command
- Submodule-aware git-workflow agent
- Multi-repo coordination in execute-tasks

### 4. Microservices Standards
- 32 files in `standards-apes/`
- Tech standards for Terraform, AWS, Docker, FastAPI
- Process standards for development workflow
- Security standards for secrets management

### 5. Framework Meta-Documentation
- 7 files in `framework/` documenting APES design
- Upstream sync strategy
- Generalization principles

---

## Unused Agent OS Features

| Feature | In Agent OS | Why APES Doesn't Use |
|---------|-------------|---------------------|
| **Project Types** | `config.yml` project_types | Replaced by roles.yml |
| **Default Tech Stack** | `standards/tech-stack.md` (Rails/Digital Ocean) | APES uses standards-apes with React/AWS |
| **Single-repo Installation** | Copy-based installation | Replaced by submodule architecture |
| **Cursor Configuration** | `config.yml` cursor.enabled | Focus on Claude Code only |
| **Verification System** | Multi-step verification | Simplified in APES |
| **Decisions Log** | Separate file | Replaced by ADR system |
| **`~/.agent-os/` Base** | Global installation | Replaced by project submodule |

---

## Extension Points Used

| Extension Point | How APES Extends |
|-----------------|------------------|
| **Commands** | Added 2 commands (create-epic, analyze-umbrella-product) |
| **Instructions** | Added 4 instructions (create-epic, analyze-umbrella, start-working, post-execution) |
| **Agents** | Extended 4 of 6 agents with APES functionality |
| **Standards** | Created parallel namespace (standards-apes/) |
| **Config** | Added roles.yml, extended config.yml |

---

## Value Analysis Preview

### What APES Gets from Agent OS

1. **SDD Workflow Philosophy** - Spec-driven development approach
2. **Command Structure** - `/create-spec`, `/create-tasks`, `/execute-tasks` pattern
3. **Instruction Format** - Step-by-step workflow documentation
4. **Agent Patterns** - Subagent delegation model
5. **Standards Organization** - Category-based standards structure
6. **Pre/Post Flight** - Validation check patterns

### What APES Has Replaced

1. **Project Types** → Roles
2. **Tech Stack** → standards-apes with microservices focus
3. **Installation Model** → Submodule architecture
4. **Single-repo Focus** → Multi-repo umbrella support
5. **Global Config** → Project-specific configuration

---

## File Count Summary

| Category | Count | Percentage |
|----------|-------|------------|
| **Used as-is** | 14 | 16% |
| **Extended** | 12 | 14% |
| **APES-only** | 62 | 70% |
| **Total** | 88 | 100% |

**Conclusion:** APES has significantly diverged from Agent OS, with 70% of files being APES-specific innovations. The remaining 30% from Agent OS provides foundational patterns but could be recreated independently if needed.

---

**Research Notes:**
- APES fork point: Agent OS v1.4.1 (August 2025)
- Total APES files: 88 (.md and .yml)
- Upstream standards/ directory preserved for potential merges
