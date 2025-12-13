# RESEARCH: APES Upgrade Options

**Status:** 📋 Research
**Priority:** High
**Type:** Research (Documentation Output)
**Created:** 2025-12-09
**Owner:** Architect
**Research Duration:** 4-8 hours (1-2 sessions)
**Decision Required:** Strategic direction for APES framework evolution

## Purpose

Evaluate Agent OS v2 features, Skills integration opportunities, and determine whether APES should merge upstream, adopt Skills, or build independent capabilities. Produce recommendations aligned with wynnetech development process (define, design, implement, operate).

### Scope & Timeline
- **Scope:** Both GridPulse project needs AND APES as generalizable consulting framework (Epic 5)
- **Timeline:** Immediate - findings should inform work in next sprint (1-2 weeks)
- **Decision Required:** Strategic direction for APES evolution with actionable next steps

---

## Context

### Current State: APES Framework

APES (AI-first Product Engineering, with Specs) is forked from Agent OS v1.4.1 (August 2025). Key APES innovations:

1. **Epic System** - Cross-component feature tracking at umbrella level
2. **Role-Based Context Loading** - 90% reduction via 5 roles (full-stack, data-engineer, devops, architect, product-owner)
3. **Git Submodule Architecture** - Framework as shared submodule, multi-repo microservices
4. **Runtime Resource Loading** - Commands/agents loaded from framework, not copied
5. **Standards Organization** - `standards/` (upstream) + `standards-apes/` (extensions)
6. **Two Tech Stack Options** - React Router 7 or Rails 8

**Fork Details:**
- Upstream: [buildermethods/agent-os](https://github.com/buildermethods/agent-os)
- Forked version: v1.4.1 (August 2025)
- Fork date: September 2025 (commit 3d76e33)
- Branch: `umbrella-epic-support` (not `main`)

### Agent OS v2 Features (Released October 2025)

Major changes from v1.4.1 that require evaluation:

| Feature | Description | APES Impact |
|---------|-------------|-------------|
| **Skills Integration (v2.1)** | Standards converted to Skills for intelligent, model-invoked application | High opportunity - could replace JIT loading |
| **6-Phase Workflow** | plan-product, shape-spec, write-spec, create-tasks, implement-tasks, orchestrate-tasks | Evaluate additions (shape-spec, orchestrate-tasks) |
| **Profiles System** | Replaces project types with inheritance model | Compare to APES role-based loading |
| **Standards Injections** | Dynamic context injection into commands | Potential improvement over manual JIT |
| **Compilation Model** | Base install at ~/agent-os + project compilation | Likely incompatible with submodule architecture |
| **Retired "Roles"** | Subagent management through standard tooling | APES diverges (active role system) |
| **Breaking Changes** | `.agent-os` → `agent-os`, `instructions/` → `workflows/` | Migration required if merging |

### Claude Code Skills

Skills are a modern Claude Code feature that could enhance or replace APES patterns:

- **Model-invoked:** Claude decides when to use Skills based on context (vs explicit slash commands)
- **Directory-based:** SKILL.md + supporting files in `.claude/skills/` or `~/.claude/skills/`
- **Tool restrictions:** Can limit which tools a Skill can use (read-only Skills, etc.)
- **Discoverable:** Description field critical for Claude to find and invoke Skills

### Known Pain Points in Current APES

1. Framework slash commands not loading (P1 bug - `additionalDirectories` not working)
2. Endpoint communication patterns unclear (mitigated with tech-05 standard)
3. Integration testing not a formal spec phase
4. Decision gates lack unified dashboard
5. Epic-to-spec traceability unclear
6. Novel patterns learned through retrospectives instead of documented upfront
7. Role boundaries not enforced (guidance exists, no mechanism)

---

## Research Goals

### Goal 1: Evaluate Agent OS v2 Features

**Questions to Answer:**
- Which v2 features align with APES architecture?
- Which v2 features conflict with APES innovations?
- What's the migration complexity for compatible features?
- Are there v2 features that would replace our custom solutions?

**Specific Comparisons:**

| APES Feature | v2 Equivalent | Compatibility |
|--------------|---------------|---------------|
| Epic System | None (single-repo focus) | TBD |
| Role-Based Loading | Retired Roles / Profiles | TBD |
| Submodule Architecture | Compilation Model | TBD |
| standards-apes/ | Standards Injections | TBD |
| Runtime Loading | Skills Integration | TBD |

### Goal 2: Evaluate Current Agent OS Usage in APES

**Questions to Answer:**
- What Agent OS v1.4.1 features does APES actively use?
- What Agent OS v1.4.1 features exist but APES ignores?
- Are there unused v1.4.1 features that would benefit APES?

**Audit Areas:**
- Commands: /create-spec, /create-tasks, /execute-tasks (used)
- Standards: standards/ directory (preserved but not modified)
- Instructions: instructions/core/* (extended with Epic support)
- Agents: claude-code/agents/* (extended)

### Goal 3: Quantify Agent OS Value

**Questions to Answer:**
- What specific value does APES derive from Agent OS foundation?
- What would be lost if APES diverged completely?
- What's the maintenance cost of tracking upstream?

**Value Categories:**
- Foundational Workflow (SDD process)
- Standards Templates
- Command Infrastructure
- Community/Documentation
- Update Stream

### Goal 4: Build vs. Merge Decision

**Questions to Answer:**
- What are the true dependencies on upstream?
- What's the maintenance burden of fork vs. independent framework?
- How do modern Claude Code features (Skills) change the calculus?
- Is APES sufficiently differentiated to justify independent evolution?

**Decision Framework:**

| Scenario | Description | Criteria |
|----------|-------------|----------|
| **Merge** | Full v2 integration | v2 aligns with APES architecture |
| **Cherry-pick** | Adopt specific v2 features | Some v2 features valuable, others incompatible |
| **Diverge** | Maintain independent fork | Architectures fundamentally incompatible |
| **Skills-first** | Replace Agent OS patterns with Skills | Skills can provide equivalent value with less complexity |

### Goal 5: Skills Opportunity Assessment

**Questions to Answer:**
- Where could Skills replace current APES patterns?
- Which areas would benefit most from Skills introduction?
- What's the implementation priority for Skills adoption?

**Candidate Areas:**

| Candidate Skill | Current Pattern | Potential Benefit |
|-----------------|-----------------|-------------------|
| Role Skills (architect, devops, etc.) | Role guidance markdown | Auto-invoked domain expertise |
| Tech Stack Skills (terraform, react-router) | tech-*.md standards | Context-aware guidance |
| Workflow Skills (spec-creation, epic-management) | Slash commands | Enhanced automation |
| Domain Skills (eia-930, grid-data) | Project-specific knowledge | Learned domain patterns |

### Goal 6: Produce Actionable Recommendations

Align with wynnetech development process:

- **Define:** What problems are we solving? (context, automation, clarity)
- **Design:** What's the recommended approach? (merge/diverge/skills)
- **Implement:** What are the next steps? (prioritized actions)
- **Operate:** How do we measure success? (KPIs for framework improvement)

---

## Research Tasks

### Task 1: Agent OS v2 Feature Analysis (1-2 hours)

**Owner:** Architect
**Dependencies:** None

**Activities:**
1. Review Agent OS v2 documentation at https://buildermethods.com/agent-os/version-2
2. Review changelog at https://github.com/buildermethods/agent-os/blob/main/CHANGELOG.md
3. Catalog all v2 features with descriptions
4. Map each v2 feature to APES equivalent or gap
5. Assess compatibility: Compatible / Conflicting / N/A
6. Rate migration complexity: Low / Medium / High
7. Note breaking changes and migration requirements

**Deliverable:** `research-outputs/feature-comparison-matrix.md`

**Acceptance Criteria:**
- [ ] All v2 features documented (Skills, Profiles, 6-phase workflow, etc.)
- [ ] Compatibility assessment for each feature
- [ ] Migration complexity rated
- [ ] Breaking changes identified with impact analysis

### Task 2: Current Agent OS Usage Audit (1 hour)

**Owner:** Architect
**Dependencies:** None (can run parallel to Task 1)

**Activities:**
1. Inventory all files inherited from Agent OS v1.4.1 in apes-framework/
2. Categorize each file: Used as-is / Extended / Unused / Removed
3. Document APES-specific extensions in standards-apes/, instructions/, commands/
4. Identify unused features that could benefit APES
5. Document customization points and extension mechanisms

**Deliverable:** `research-outputs/usage-inventory.md`

**Acceptance Criteria:**
- [ ] Complete file inventory with categories
- [ ] Extension points documented
- [ ] Unused features identified with benefit assessment
- [ ] Clear separation of upstream vs APES additions

### Task 3: Value Analysis (1 hour)

**Owner:** Architect
**Dependencies:** Task 2

**Activities:**
1. List all value APES derives from Agent OS foundation
2. Estimate "rebuild cost" if diverging completely (effort in hours/days)
3. Document upstream tracking costs (time spent on merges, testing)
4. Calculate net value of upstream relationship
5. Identify which value could be replaced by Skills

**Deliverable:** `research-outputs/value-analysis.md`

**Acceptance Criteria:**
- [ ] Value items listed and described
- [ ] Rebuild cost estimated with rationale
- [ ] Upstream tracking cost estimated
- [ ] Net value statement
- [ ] Skills replacement opportunities identified

### Task 4: Build vs. Merge Analysis (1 hour)

**Owner:** Architect
**Dependencies:** Tasks 1, 2, 3

**Activities:**
1. Synthesize findings from Tasks 1-3
2. Evaluate four scenarios with pros/cons:
   - Merge v2 fully
   - Cherry-pick specific v2 features
   - Diverge completely
   - Skills-first approach
3. Consider maintenance burden for each scenario
4. Factor in team capacity and roadmap priorities
5. Draft preliminary recommendation with rationale

**Deliverable:** Section in final report

**Acceptance Criteria:**
- [ ] All four scenarios evaluated with pros/cons
- [ ] Maintenance burden estimated for each
- [ ] Recommendation with clear rationale
- [ ] Risks and mitigations identified

### Task 5: Skills Opportunity Assessment (1-2 hours)

**Owner:** Architect
**Dependencies:** None (can run parallel)

**Activities:**
1. Review Claude Code Skills documentation (SKILL.md format, discovery, invocation)
2. Identify APES patterns that map to Skills model:
   - Role guidance → Role Skills
   - Tech standards → Domain Skills
   - Slash commands → Workflow Skills
3. Design 3-5 candidate Skills with:
   - Name and description
   - Use case and trigger conditions
   - Files/content to include
   - Tool restrictions (if any)
4. Prioritize Skills by impact (context reduction, automation) and feasibility
5. Outline implementation approach

**Deliverable:** `research-outputs/skills-opportunity-matrix.md`

**Acceptance Criteria:**
- [ ] Skills model understood and documented
- [ ] 3-5 candidate Skills designed with use cases
- [ ] Priority ranking with rationale
- [ ] Implementation approach outlined
- [ ] Effort estimates for each Skill

### Task 6: Final Report and Recommendations (1 hour)

**Owner:** Architect
**Dependencies:** Tasks 1-5

**Activities:**
1. Compile all research findings into executive summary
2. Synthesize key insights across all research areas
3. Finalize strategic recommendation with rationale
4. Align with wynnetech development process (define/design/implement/operate)
5. Define next steps if recommendation accepted
6. Identify decision-maker and approval process

**Deliverable:** `research-outputs/RECOMMENDATION-REPORT.md`

**Acceptance Criteria:**
- [ ] Executive summary (1 page max)
- [ ] Key findings summarized
- [ ] Feature comparison matrix included/linked
- [ ] Value analysis included/linked
- [ ] Skills assessment included/linked
- [ ] Clear recommendation with rationale
- [ ] Next steps defined with owners and timeline
- [ ] Success metrics for measuring improvement

---

## Deliverables

### Output Directory Structure

```
.apes/specs/2025-12-09-research-apes-upgrade-options/
├── spec.md                                    # This specification
├── research-outputs/
│   ├── feature-comparison-matrix.md          # Task 1 output
│   ├── usage-inventory.md                    # Task 2 output
│   ├── value-analysis.md                     # Task 3 output
│   ├── skills-opportunity-matrix.md          # Task 5 output
│   └── RECOMMENDATION-REPORT.md              # Task 6 output (final)
└── notes/
    └── session-notes.md                       # Working notes during research
```

### Deliverable Descriptions

| Deliverable | Format | Purpose |
|-------------|--------|---------|
| Feature Comparison Matrix | Markdown table | v2 vs APES features with compatibility |
| Usage Inventory | Markdown + tables | What APES uses from Agent OS |
| Value Analysis | Markdown document | Quantified value of upstream relationship |
| Skills Opportunity Matrix | Markdown table | Candidate Skills with priorities |
| Recommendation Report | Markdown document | Executive summary + recommendations |

---

## Success Criteria

### Research Quality
- [ ] All six research goals addressed with evidence
- [ ] Findings based on actual documentation review, not assumptions
- [ ] Recommendations supported by analysis

### Decision Support
- [ ] Clear GO/NO-GO framework for each strategic option
- [ ] Quantified costs and benefits where possible
- [ ] Actionable next steps defined

### Alignment
- [ ] Recommendations align with wynnetech development process
- [ ] Considers architect role responsibilities
- [ ] Addresses known pain points
- [ ] Considers Epic 5 (APES as consulting framework)

---

## Definition of Done

- [ ] All acceptance criteria met for Tasks 1-6
- [ ] All five deliverables completed
- [ ] Feature comparison matrix validated against v2 docs
- [ ] Value analysis reviewed for reasonableness
- [ ] Skills opportunity matrix prioritized
- [ ] Final recommendation report complete
- [ ] Recommendation reviewed with stakeholder (optional)
- [ ] If major direction change: ADR drafted for approval

---

## Workplan

### Session 1 (4 hours)

| Task | Duration | Output |
|------|----------|--------|
| Task 1: v2 Feature Analysis | 1.5 hours | feature-comparison-matrix.md |
| Task 2: Usage Audit | 1 hour | usage-inventory.md |
| Task 5: Skills Assessment | 1.5 hours | skills-opportunity-matrix.md |

### Session 2 (4 hours)

| Task | Duration | Output |
|------|----------|--------|
| Task 3: Value Analysis | 1 hour | value-analysis.md |
| Task 4: Build vs. Merge Analysis | 1.5 hours | Section in final report |
| Task 6: Final Report | 1.5 hours | RECOMMENDATION-REPORT.md |

### Critical Path

```
Task 1 (v2 Features) ──┐
                       ├──> Task 3 (Value) ──> Task 4 (Decision) ──> Task 6 (Report)
Task 2 (Usage Audit) ──┘

Task 5 (Skills) ──────────────────────────────────────────────────> Task 6 (Report)
```

---

## Reference Files

| File | Purpose |
|------|---------|
| `apes-framework/framework/agent-os-relationship.md` | Current fork documentation |
| `apes-framework/framework/upstream-sync.md` | Merge strategy and testing checklist |
| `docs/adr/2025-10-04-product-adr-apes-framework-strategy.md` | APES architectural decisions |
| `apes-framework/instructions/core/start-working.md` | Role-based loading implementation |
| `apes-framework/framework/runtime-integration.md` | Command/agent loading architecture |
| `apes-framework/roles.yml` | Role definitions |
| `apes-framework/standards-apes/standards-lite.md` | JIT loading pattern |
| `.apes/epics/2025-10-02-epic-apes-generalization/epic.md` | Epic 5 - APES as consulting framework |

## External References

- [Agent OS v2 What's New](https://buildermethods.com/agent-os/version-2)
- [Agent OS GitHub](https://github.com/buildermethods/agent-os)
- [Agent OS Changelog](https://github.com/buildermethods/agent-os/blob/main/CHANGELOG.md)
- [Claude Code Skills Documentation](https://docs.anthropic.com/en/docs/claude-code/skills)

---

## Key Questions This Research Will Answer

1. **What value do we get from Agent OS right now?**
   - SDD workflow foundation
   - Command/instruction patterns
   - Standards organization
   - Subagent infrastructure

2. **Do we need Agent OS or can we build our own framework?**
   - Depends on: rebuild cost, maintenance burden, Skills capabilities
   - Skills may provide path to independence with lower effort

3. **Where should we introduce Skills?**
   - Priority candidates: Role-based expertise, tech stack guidance, workflow automation
   - Goal: Reduce context, increase automation, improve domain learning

4. **How do we improve APES?**
   - Align with define/design/implement/operate process
   - Increase automation via Skills
   - Improve context management
   - Capture domain knowledge systematically

---

**Last Updated:** 2025-12-09
**Status:** Research Complete - Findings Expanded

---

## Research Findings: Paradigm Shift (Added During Research)

### The New Mental Model: Roles = Perspective, Skills = Knowledge

Research revealed a fundamental insight about how roles and Skills should work together:

| Before | After |
|--------|-------|
| Role = identity + standards + tech knowledge + project context | Role = identity + priorities + judgment heuristics |
| Heavy, lots of loaded context | Light, focused on "how to think" |

**Roles become job descriptions, not knowledge bases.** This mirrors how humans work - a senior architect doesn't carry every framework's docs in their head, they carry judgment and know when to look things up.

### What Stays in Roles (Thin)

- **What this role cares about** (product owner: user value; architect: system boundaries)
- **How this role prioritizes tradeoffs** (devops: reliability over velocity)
- **What this role pushes back on** (architect: unnecessary complexity)
- **Communication style and deliverables** this role produces

### What Migrates to Skills

| Content Type | Destination | Trigger |
|--------------|-------------|---------|
| Tech standards (Terraform, React, API design) | Skills | File type / task context |
| Framework guidance (internal patterns) | Skills | Working in that codebase |
| Architecture patterns (specific, not principles) | Skills | Domain terms in conversation |
| Development workflow (PR process, testing) | Skills | Relevant task detected |
| Project domain knowledge (EIA-930, SPP quirks) | Skills | Domain terms in conversation |

### Critical Discovery: Skills Cannot Replace Roles

Skills activate **per-message** based on description matching. There is no session persistence. This means:
- ❌ Role Skills will NOT work - identity would drift mid-session
- ✅ Tech/Domain Skills work perfectly - per-message activation is appropriate
- ✅ Roles must stay as explicit session-scoped identity via `/start-working`

---

## Skill Conversion Checklist

Before converting any content to a Skill, verify it passes these tests:

### Test 1: Clear Trigger
**Question:** "When would Claude know to use this?"
- Clear answer (file type, command, domain terms) → ✅ Skill-able
- "Always" or "it depends on judgment" → ❌ Keep in Role

### Test 2: Self-Contained
**Question:** "Does this require knowing the session history?"
- No, standalone knowledge → ✅ Skill-able
- Yes, needs prior context → ❌ Keep in Role

### Test 3: Task-Scoped
**Question:** "Is this about what to do, or how to think?"
- What to do (patterns, syntax, process) → ✅ Skill-able
- How to think (judgment, priorities) → ❌ Keep in Role

### Conversion Examples

| Content | Trigger? | Self-contained? | Task-scoped? | Skill-able? |
|---------|----------|-----------------|--------------|-------------|
| Terraform patterns | ✅ `.tf` files | ✅ Yes | ✅ Yes | ✅ Yes |
| React Router patterns | ✅ route files | ✅ Yes | ✅ Yes | ✅ Yes |
| EIA-930 quirks | ✅ grid data terms | ✅ Yes | ✅ Yes | ✅ Yes |
| "Favor simplicity over cleverness" | ❌ Always | ✅ Yes | ❌ Ongoing | ❌ Role |
| "Push back on scope creep" | ❌ When? | ❌ Needs context | ❌ Ongoing | ❌ Role |
| PR process | ✅ PR creation | ✅ Yes | ✅ Yes | ✅ Yes |

### Skill Description Quality

When converting, ensure the description answers "when to activate":

**Bad:**
```yaml
description: AWS best practices and patterns
```

**Good:**
```yaml
description: >
  AWS infrastructure patterns for ECS Fargate deployments.
  Use when editing Terraform for AWS resources, discussing
  infrastructure costs, or reviewing AWS architecture decisions.
```

---

## Phased Migration Strategy

### Phase 0: Baseline (Before Any Migration)
- Document current role loading time / context size
- Note effectiveness of current guidance (subjective baseline)
- Create full inventory of content currently in roles

### Phase 1: First Skill - Validation
**Candidate:** `apes-terraform` (clearest trigger: `.tf` files)

**Steps:**
1. Create `.claude/skills/apes-terraform/SKILL.md`
2. Copy content from `tech-01-terraform.md`
3. Remove Terraform content from role loading / standards-lite pointers
4. Validate (see checklist below)

**Validation Checklist:**
- [ ] Skill activates when editing `.tf` files
- [ ] Skill does NOT activate for unrelated tasks
- [ ] Role still works without Terraform knowledge
- [ ] Role + Skill compose correctly together
- [ ] Output quality same or better than before

### Phase 2: Expand Tech Skills
After Phase 1 validated, add one at a time:
- `apes-react-router` (trigger: route files)
- `apes-aws` (trigger: infra discussions)
- `apes-fastapi` (trigger: Python API files)

**Validate each before proceeding to next.**

### Phase 3: Workflow Skills
- `apes-spec` (trigger: `/create-spec`)
- `apes-epic` (trigger: `/create-epic`)
- `apes-pr-workflow` (trigger: PR creation)

### Phase 4: Domain Skills
- `gridpulse-eia930` (trigger: grid data terms)
- `gridpulse-cost-optimization` (trigger: cost discussions)

### Phase 5: Thin the Roles
After all Skills validated:
1. Audit what remains in role guidance
2. Remove all migrated knowledge
3. Refine to perspective-only content (see "What Stays in Roles")
4. Test full role + Skills composition end-to-end

### Rollback Plan
If any Skill doesn't work:
1. Keep content in both places temporarily
2. Tune Skill description for better activation
3. Re-test
4. Only remove from role after validation passes

### Migration Tracking

| Content | Source | Skill | Status | Validated |
|---------|--------|-------|--------|-----------|
| Terraform patterns | tech-01-terraform.md | apes-terraform | Not Started | - |
| React Router | tech-03-react-router.md | apes-react-router | Not Started | - |
| AWS patterns | tech-02-aws.md | apes-aws | Not Started | - |
| Spec creation | standards-01-spec.md | apes-spec | Not Started | - |
| EIA-930 | scattered | gridpulse-eia930 | Not Started | - |

---

## APES Architecture Refactor

### New Project Structure

```
gridpulse-project/
├── apes-framework/                    # Submodule (source of truth)
│   ├── skills/                        # Framework skill templates
│   │   ├── apes-terraform/
│   │   ├── apes-aws/
│   │   ├── apes-spec/
│   │   └── apes-sync/                 # Meta-skill for sync
│   ├── templates/
│   │   ├── roles/                     # Role templates
│   │   └── guidance/                  # General guidance templates
│   └── docs/                          # APES methodology (humans)
│
├── .claude/
│   ├── commands/                      # Slash commands
│   │   └── start-working.md           # Loads from .apes/roles/
│   └── skills/                        # Synced + project-specific
│       ├── apes-terraform/            # ← synced from framework
│       ├── apes-aws/                  # ← synced from framework
│       ├── apes-sync/                 # ← synced from framework
│       └── gridpulse-eia930/          # project-specific
│
├── .apes/
│   ├── product/                       # Mission, roadmap
│   ├── epics/                         # Epic tracking
│   ├── specs/                         # Specifications
│   ├── roles/                         # Project role configuration
│   │   ├── architect.md               # Thin: perspective only
│   │   ├── devops.md
│   │   ├── full-stack.md
│   │   ├── data-engineer.md
│   │   ├── product-owner.md
│   │   └── boundaries.yml             # File/decision boundaries
│   └── guidance/                      # Synced from framework
│       └── standards-lite.md
│
├── CLAUDE.md
└── roles.yml                          # Role → submodule mapping
```

### The `apes-sync` Skill

A meta-skill that manages synchronization between framework and project. **This is the bootstrap entry point for APES adoption.**

#### Bootstrap Behavior (New Project Setup)

```
New Project Setup:

1. Create umbrella repo
2. Add apes-framework as submodule
3. Copy apes-sync skill manually (one-time bootstrap):
   mkdir -p .claude/skills
   cp -r apes-framework/skills/apes-sync .claude/skills/
4. Run "sync from framework"
   → apes-sync pulls everything else
5. Customize roles for project
6. Create project-specific skills ([project]-*)
```

**apes-sync is the one thing you copy manually**, then it handles everything else.

#### First Run (Bootstrap) Behavior

```
User: "sync from framework"

apes-sync detects new project and:
1. Creates .claude/skills/ if missing
2. Creates .apes/roles/ if missing
3. Creates .apes/guidance/ if missing
4. Copies all apes-* skills from apes-framework/skills/
5. Copies role templates from apes-framework/templates/roles/
6. Copies guidance from apes-framework/templates/guidance/
7. Reports what was set up
```

#### Ongoing Sync Capabilities

- **Pull:** Framework → Project (skills, role templates, guidance)
- **Push:** Project → Framework (skill improvements only)
- **Status:** Report drift between framework and project

#### Naming Convention

- `apes-*` prefixed content: synced from framework
- `[project]-*` prefixed content: project-specific, never synced

#### Sync Behaviors

| Content | Direction | Behavior |
|---------|-----------|----------|
| Skills (apes-*) | Bidirectional | Framework ↔ Project |
| Role templates | Pull with protection | Don't overwrite customizations |
| Guidance | Pull only | Framework is authoritative |

#### Commands

| Command | Action |
|---------|--------|
| "sync from framework" | Pull all framework content to project |
| "push skill [name] to framework" | Push skill improvement back to framework |
| "check sync status" | Report drift between framework and project |

---

## Updated Implementation Estimate

### Implementation Order

| Phase | Action | Purpose | Effort |
|-------|--------|---------|--------|
| **1** | Create `apes-terraform` manually | Validate Skills pattern works | 2h |
| **2** | Create `apes-sync` | Bootstrap mechanism | 3h |
| **3** | Create remaining tech Skills in framework | Use apes-sync to pull | 4h |
| **4** | Create project-specific Skills | Domain knowledge | 4h |
| **5** | Thin the roles | Complete paradigm shift | 4h |
| **6** | Create boundaries.yml | File/decision boundaries | 2h |
| **7** | Update /start-working | Read from `.apes/roles/` | 2h |
| **8** | Update setup-developer.sh | Document bootstrap process | 1h |

### Effort Breakdown

| Category | Items | Effort |
|----------|-------|--------|
| **Skills Infrastructure** | apes-terraform, apes-sync | 5h |
| **Tech Skills** | apes-aws, apes-react-router, apes-fastapi, apes-spec | 4h |
| **Project Skills** | gridpulse-eia930, gridpulse-grid-data | 4h |
| **Role Refactor** | Thin roles, boundaries.yml, /start-working | 8h |
| **Documentation** | setup-developer.sh, migration tracking | 2h |

**Total: ~23 hours**

### Validation Gates

| After Phase | Validate |
|-------------|----------|
| 1 | Skills activate correctly, compose with roles |
| 2 | apes-sync bootstraps new content correctly |
| 3 | Framework → Project sync works |
| 5 | Thin roles + Skills provide same quality as heavy roles |
