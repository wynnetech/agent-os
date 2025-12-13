# Skills Opportunity Matrix

**Status:** Complete (Revised)
**Task:** Task 5 - Skills Opportunity Assessment
**Completed:** 2025-12-09 (Updated after Role Effectiveness Analysis)

---

## Executive Summary

Claude Code Skills offer a **transformative opportunity** for APES:
- Replace manual JIT loading with **model-invoked context injection** for tech standards
- Enable **domain learning** through project-specific Skills
- **NOTE:** Skills **cannot replace roles** due to lack of session persistence

**IMPORTANT FINDING:** Skills activate per-message, not per-session. This means:
- ❌ Role Skills will NOT work as originally proposed
- ✅ Tech Stack Skills and Domain Skills are valid use cases
- ✅ Roles should be enhanced separately (see role-effectiveness-analysis.md)

**Revised Priority:**
1. ~~**P1:** Role Skills~~ - **REMOVED** - Skills lack session persistence
2. **P1:** Tech Stack Skills - Context-aware guidance for Terraform, React Router, etc.
3. **P2:** Domain Skills - Project-specific knowledge capture
4. **P3:** Workflow Skills - Enhanced spec/epic creation

**Estimated Total Effort:** 10-15 hours to implement domain Skills infrastructure

---

## Claude Code Skills Overview

### What Skills Are
- **Model-invoked capabilities** - Claude decides when to use based on context
- **Directory-based** - SKILL.md + supporting files
- **Discoverable** - Description field critical for automatic invocation
- **Composable** - Multiple Skills can activate for complex tasks

### How Skills Differ from Current APES Patterns

| Current APES | With Skills |
|--------------|-------------|
| `/start-working [role]` loads role guidance | **Keep as-is** - Skills can't maintain session identity |
| Manual JIT loading via pointers in standards-lite.md | Skills discovered and loaded automatically |
| Static markdown read into context | Context-aware guidance based on task |
| Tech standards read manually | Tech Skills auto-invoke when editing relevant files |

### Skills Limitations (Discovered)

| Capability | Roles | Skills |
|------------|-------|--------|
| Session persistence | ✅ Yes (via /start-working) | ❌ No - per-message only |
| Explicit invocation | ✅ Yes | ❌ No - model-decided |
| Guaranteed activation | ✅ Yes | ❌ No - based on description match |
| Identity maintenance | ✅ Yes | ❌ No - fresh each message |

### Skills Locations
- **Personal:** `~/.claude/skills/` (user-specific)
- **Project:** `.claude/skills/` (team-shared via git)
- **Plugin:** Bundled with Claude Code plugins

---

## Candidate Skills

### ~~Priority 1: Role Skills~~ - **REMOVED**

> **⚠️ IMPORTANT:** After deeper research into Claude Code Skills, we discovered that Skills **cannot replace roles**. Skills activate per-message based on description matching - there is no session persistence mechanism.
>
> **Why Role Skills Won't Work:**
> - Skills are discovered fresh each message
> - No guarantee the same Skill activates throughout a session
> - Role identity could drift mid-session
> - "You cannot force a Skill to stay active"
>
> **Recommendation:** Keep roles as session-scoped identity via `/start-working`. Enhance roles with persistence mechanisms, boundary enforcement, and handoff protocols instead. See [role-effectiveness-analysis.md](./role-effectiveness-analysis.md) for details.

~~Role Skills convert the current role-guidance markdown files into model-invoked expertise. Claude will automatically apply role-appropriate guidance without explicit `/start-working`.~~

| Skill | Current Pattern | Use Case | Effort | Impact | Status |
|-------|-----------------|----------|--------|--------|--------|
| ~~`apes-architect`~~ | `role-guidance/architect.md` | ~~System design~~ | ~~2h~~ | ~~HIGH~~ | **REMOVED** |
| ~~`apes-devops`~~ | `role-guidance/devops.md` | ~~Infrastructure~~ | ~~2h~~ | ~~HIGH~~ | **REMOVED** |
| ~~`apes-full-stack`~~ | `role-guidance/full-stack.md` | ~~UI/UX~~ | ~~2h~~ | ~~HIGH~~ | **REMOVED** |
| ~~`apes-data-engineer`~~ | `role-guidance/data-engineer.md` | ~~Data pipelines~~ | ~~2h~~ | ~~HIGH~~ | **REMOVED** |
| ~~`apes-product-owner`~~ | `role-guidance/product-owner.md` | ~~Roadmap~~ | ~~1h~~ | ~~MEDIUM~~ | **REMOVED** |

---

### Priority 1: Tech Stack Skills (NEW P1)

Tech Skills provide context-aware guidance for specific technologies. Claude invokes these when working with relevant files or discussing technology choices.

| Skill | Current Pattern | Use Case | Effort | Impact |
|-------|-----------------|----------|--------|--------|
| **`apes-terraform`** | `tech-01-terraform.md` | Writing/reviewing Terraform code | 2h | **HIGH** |
| **`apes-aws`** | `tech-02-aws.md` | AWS service configuration, cost optimization | 2h | **HIGH** |
| **`apes-react-router`** | `tech-03-react-router.md` | React Router 7 SSR patterns, loaders, actions | 2h | **HIGH** |
| **`apes-fastapi`** | `tech-python-fastapi.md` | Python API development patterns | 1.5h | MEDIUM |
| **`apes-postgresql`** | `tech-postgresql.md` | Database patterns, schema design | 1.5h | MEDIUM |
| **`apes-docker`** | `tech-docker.md` | Container patterns, multi-arch builds | 1h | MEDIUM |

**Example: `apes-terraform` SKILL.md**
```yaml
---
name: apes-terraform
description: >
  Terraform infrastructure-as-code patterns for AWS ECS Fargate deployments.
  Use when writing Terraform code, reviewing infrastructure changes, or
  discussing AWS resource configuration. Includes cost optimization guidance.
allowed-tools: Read, Grep, Glob, Write, Edit, Bash
---

# APES Terraform Standards

## Module Structure
[Content from tech-01-terraform.md]

## Cost Optimization Patterns
[Content from tech-02-aws.md cost sections]
```

**Benefits:**
- Terraform guidance auto-invokes when editing `.tf` files
- AWS best practices applied during infrastructure discussions
- React Router patterns available during frontend work

### Priority 3: Workflow Skills

Workflow Skills enhance the existing slash commands with richer context and automation.

| Skill | Current Pattern | Use Case | Effort | Impact |
|-------|-----------------|----------|--------|--------|
| **`apes-spec-creation`** | `/create-spec` + standards-01-spec.md | Creating well-structured specs | 2h | MEDIUM |
| **`apes-epic-management`** | `/create-epic` + create-epic.md | Cross-component epic planning | 2h | MEDIUM |
| **`apes-task-breakdown`** | `/create-tasks` + standards-04-task.md | Breaking specs into actionable tasks | 1.5h | MEDIUM |
| **`apes-adr-creation`** | standards-05-adr.md | Creating Architecture Decision Records | 1h | LOW |

**Note:** These complement rather than replace slash commands. The Skill provides context-aware guidance while the command provides the explicit workflow trigger.

### Priority 2: Domain Skills (Project-Specific) - Elevated from P4

Domain Skills capture project-specific knowledge that Claude can apply automatically. These are **highly valuable for domain learning**.

| Skill | Current Pattern | Use Case | Effort | Impact |
|-------|-----------------|----------|--------|--------|
| **`gridpulse-eia930`** | Scattered in specs/docs | EIA-930 API patterns, data structures, BA codes | 3h | **HIGH** for GridPulse |
| **`gridpulse-grid-data`** | Scattered in specs/docs | Balancing authorities, demand metrics, duck curve | 2h | **HIGH** for GridPulse |
| **`gridpulse-cost-optimization`** | Epic 8 learnings | AWS cost patterns specific to GridPulse | 1.5h | MEDIUM |

**Example: `gridpulse-eia930` SKILL.md**
```yaml
---
name: gridpulse-eia930
description: >
  EIA-930 API patterns and grid data structures for GridPulse.
  Use when working with EIA data retrieval, balancing authority codes,
  demand/generation data, or understanding grid metrics like duck curve.
---

# EIA-930 API Knowledge

## Balancing Authorities
- CAISO: California ISO (Pacific time)
- PJM: PJM Interconnection (Eastern time)
- MISO: Midcontinent ISO (Central time)
- ERCOT: Electric Reliability Council of Texas (Central time)
- SPP: Southwest Power Pool (Central time)

## API Patterns
- Hour-ending convention: timestamp "16:00" = data for 15:00-16:00
- Timezone handling: Store UTC, convert to BA local time in API layer
...

## Known Issues
- SPP data quality: EIA returns static values (known source issue)
```

**Benefits:**
- Domain expertise preserved and auto-applied
- New team members get context automatically
- Reduces re-learning from retrospectives

---

## Implementation Approach (REVISED)

> **Note:** Original plan proposed Role Skills in Phase 1. After discovering Skills lack session persistence, we now recommend enhancing roles separately and using Skills only for tech/domain knowledge.

### Phase 1: Tech Stack Skills (Week 1-2) - 8 hours

1. **Create Skills directory structure**
   ```
   .claude/skills/
   ├── apes-terraform/SKILL.md
   ├── apes-aws/SKILL.md
   ├── apes-react-router/SKILL.md
   └── apes-fastapi/SKILL.md
   ```

2. **Create tech stack Skills**
   - Start with highest-impact: Terraform, AWS, React Router
   - Convert standards-apes/tech/*.md to SKILL.md format

3. **Add file-type triggers**
   - Terraform: "Use when editing .tf files"
   - React: "Use when working with .tsx files in routes/"

4. **Test discovery and invocation**
   - Verify Skills activate during relevant tasks
   - Tune descriptions for better discovery
   - Document patterns that work

### Phase 2: Domain Skills (Week 2-3) - 6 hours

1. **Create domain Skills**
   - GridPulse-specific: EIA-930, grid data
   - Extract from retrospectives and specs

2. **Test alongside tech Skills**
   - Verify composition (terraform + domain knowledge)
   - Check for conflicts or redundancy

3. **Document Skills patterns**
   - Update standards-lite.md to reference Skills
   - Create Skills maintenance guide

### Phase 3: Workflow Skills (Week 4) - 6.5 hours

1. **Create workflow Skills**
   - Complement existing slash commands
   - Focus on spec and epic guidance

2. **Test workflow Skills**
   - Ensure they complement, not replace, slash commands

---

## Expected Benefits

| Benefit | Current State | With Skills | Improvement |
|---------|--------------|-------------|-------------|
| **Role loading** | Manual via `/start-working` | **Keep manual** - needs session persistence | N/A - enhance separately |
| **Tech guidance** | JIT loading pointers | File-type triggered | Automatic relevance |
| **Domain knowledge** | Scattered in docs | Structured Skills | Preserved and reusable |
| **Workflow guidance** | Manual standard reading | Auto-invoked with commands | Context-aware |
| **Onboarding** | Read multiple docs | Tech/Domain Skills auto-apply | Faster ramp-up |

---

## Priority Ranking Summary (REVISED)

| Priority | Skills | Total Effort | Expected Impact | Status |
|----------|--------|-------------|-----------------|--------|
| ~~P1~~ | ~~5 Role Skills~~ | ~~9 hours~~ | ~~Very High~~ | **REMOVED** |
| **P1** | 6 Tech Stack Skills | 10 hours | **High** - Context-aware tech guidance | ✅ Valid |
| **P2** | 3 Domain Skills | 6.5 hours | **High** for GridPulse - Domain learning | ✅ Valid |
| **P3** | 4 Workflow Skills | 6.5 hours | **Medium** - Enhanced workflows | ✅ Valid |

**Recommended Start:** Tech Stack Skills (Terraform, React Router) - validates Skills pattern without session persistence concerns

**Parallel Work:** Role enhancement (see [role-effectiveness-analysis.md](./role-effectiveness-analysis.md))

---

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Skills don't activate as expected | Medium | Tune descriptions, test thoroughly |
| Too many Skills cause confusion | Low | Start with Tech Stack, expand gradually |
| Skills conflict with each other | Low | Clear scope in descriptions |
| Maintenance overhead | Medium | Single source of truth per domain |
| **NEW:** Assuming Skills can maintain session state | **High** | **Never use Skills for role identity** |

---

## Relationship to Agent OS v2

Agent OS v2.1 introduced `standards_as_claude_code_skills` config option. APES can:
1. **Adopt the concept** without merging v2
2. **Build Skills independently** using Claude Code native features
3. **Potentially share Skills** with Agent OS community later

This approach gives APES the benefits of Skills without the incompatibilities of full v2 merge.

---

## Success Metrics

| Metric | Current | Target | How to Measure |
|--------|---------|--------|----------------|
| Role loading | 100% via /start-working | **100% via /start-working** | Keep role loading explicit |
| Tech standard compliance | Manual checking | Automatic via Skills | Reduced standards violations |
| Domain knowledge reuse | Low (retrospectives) | High (Skills) | Time to context for new features |
| Tech Skills activation | N/A | >80% when relevant | Monitor Skill invocations |

---

**Research Notes:**
- Skills documentation: https://docs.anthropic.com/en/docs/claude-code/skills
- Agent OS v2.1 Skills feature: `standards_as_claude_code_skills` config
- GridPulse retrospectives: `.apes/epics/*/retrospective.md`
- **Critical learning:** Skills are per-message, not per-session - cannot replace roles
