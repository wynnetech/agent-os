# Role Effectiveness Analysis

**Status:** Complete
**Task:** Task 7 - Role Effectiveness Analysis
**Completed:** 2025-12-09

---

## Executive Summary

APES roles are **partially effective** but have gaps in persistence, enforcement, and boundary protection. The current implementation provides good initial context loading but lacks mechanisms to:
1. **Maintain role context** throughout a session
2. **Enforce role boundaries** to prevent scope creep
3. **Protect against role infringement** when tasks cross boundaries

**Key Finding:** Roles need to be **session-scoped with enforcement**, not just initial context loading. Skills cannot replace roles because Skills lack session persistence.

---

## Current Role Implementation

### Where Roles Are Defined

| Location | Purpose | Content |
|----------|---------|---------|
| `apes-framework/roles.yml` | Operational config | Submodules, initial_context, jit_standards |
| `apes-framework/standards-apes/process/role-guidance/*.md` | Behavioral guidance | Identity, authority, communication, red flags |
| `.claude/commands/start-working.md` | Loading workflow | Step-by-step context loading |

### How Roles Are Currently Loaded

The `/start-working [role]` command:

```
Step 1: Determine role from argument
Step 2: Load role-specific context files (4-9 files)
Step 3: Initialize submodules via setup-developer.sh
Step 4: Read role-specific status file
Step 4.5: Load role guidance (authority, communication style, red flags)
Step 5: Present plan to user
Step 6: STOP - don't load more until needed
```

### What Each Role Guidance Contains

| Section | Purpose | Example (Architect) |
|---------|---------|---------------------|
| **Role Identity** | What the role focuses on | System-wide design, cross-cutting concerns |
| **Decision Authority** | What role can decide alone | Create ADRs, define tech standards |
| **Coordinate With** | When to involve others | Implementation → full-stack, Ops → devops |
| **Communication Style** | How to present information | Consultative, trade-offs, high-level |
| **Key Questions** | Decision framework | Does this maintain consistency? |
| **Red Flags** | What to watch for | Inconsistent patterns, tight coupling |
| **Success Metrics** | What "good" looks like | Developers understand "why" |

---

## Effectiveness Analysis

### What's Working Well

| Aspect | Assessment | Evidence |
|--------|------------|----------|
| **Initial context loading** | ✅ Effective | 85-90% context reduction achieved |
| **Role-specific files** | ✅ Effective | Each role loads only relevant modules |
| **Submodule isolation** | ✅ Effective | full-stack doesn't init gridpulse-infra |
| **Guidance clarity** | ✅ Effective | Clear authority and coordination rules |
| **JIT standards pointers** | ✅ Effective | Standards loaded only when needed |

### What's NOT Working

| Issue | Assessment | Impact |
|-------|------------|--------|
| **No session persistence** | ❌ Gap | Role identity may drift mid-session |
| **No boundary enforcement** | ❌ Gap | Nothing prevents full-stack from editing .tf files |
| **No cross-role handoff** | ❌ Gap | No protocol for when work crosses boundaries |
| **No role verification** | ❌ Gap | No check that actions match role authority |
| **Stale roles.yml** | ❌ Bug | References `.agent-os/` instead of `.apes/` |

---

## Role Persistence Problem

### The Core Issue

Roles are loaded **once at session start** but there's no mechanism to:
1. Remind Claude of role identity during long sessions
2. Check if an action is within role authority
3. Flag when work is drifting outside role scope

### Evidence of Drift

In a typical session:
```
/start-working architect           # Role loaded
[...50 messages later...]
"Can you fix this CSS bug?"        # Task outside architect scope
Claude: "Sure, I'll fix the CSS"   # No role check, just does it
```

The architect role guidance says to "coordinate with full-stack" for implementation work, but there's no enforcement.

### Why Skills Can't Solve This

From our research on Skills:
- Skills activate **per-message** based on description match
- There's **no session persistence** - each message is a fresh decision
- You "cannot force a Skill to stay active"

This means:
- A "role Skill" might not activate on every message
- Role identity could be inconsistent across a session
- User would need to re-invoke role context manually

**Roles need explicit persistence that Skills cannot provide.**

---

## Role Boundary Problem

### Current Boundary Definition

Each role guidance file defines:
- **Authority:** What the role CAN decide
- **Coordinate with:** When to involve other roles

But this is **advisory only**. Example from `full-stack.md`:

```markdown
**You should coordinate with other roles for:**
- Backend data APIs (coordinate with data-engineer)
- Deployment configurations (coordinate with devops)
- Architectural patterns (consult with architect)
```

### No Enforcement Mechanism

| Scenario | Expected | Actual |
|----------|----------|--------|
| Full-stack asked to edit Terraform | "I should coordinate with devops" | Often just edits the file |
| Data-engineer asked about UI layout | "I should coordinate with full-stack" | Often just answers |
| DevOps asked to change API contract | "I should consult architect" | Often just changes it |

### Risk: Role Infringement

Without enforcement, roles can "infringe" on each other:
- **Scope creep:** Role does work outside authority
- **Inconsistent patterns:** Different roles make conflicting decisions
- **Lost coordination:** Changes made without cross-role review

---

## Recommendations for Improving Role Effectiveness

### 1. Add Role Persistence Mechanism

**Problem:** Role identity drifts during long sessions

**Solution:** Add role reminder at key decision points

**Implementation Options:**

| Option | Description | Effort | Effectiveness |
|--------|-------------|--------|---------------|
| **A: Periodic reminder** | Re-read role guidance every N messages | Low | Medium |
| **B: Decision checkpoint** | Before major actions, check role authority | Medium | High |
| **C: CLAUDE.md role context** | Add role to persistent project memory | Low | Medium |
| **D: Role assertion in prompts** | User includes role in each request | None | Low |

**Recommended:** Option B (Decision checkpoint) + Option C (CLAUDE.md)

**Example Decision Checkpoint:**
```markdown
Before executing this action, verify:
1. Is this within my role's decision authority?
2. Should I coordinate with another role first?
3. Does this align with my role's red flags to watch?
```

### 2. Add Role Boundary Enforcement

**Problem:** Roles can work outside their authority without warning

**Solution:** File-based and action-based boundary checks

**Implementation:**

| Boundary Type | Check | Example |
|---------------|-------|---------|
| **File boundaries** | Role → allowed paths | full-stack → `gridpulse-webapp/**` only |
| **Action boundaries** | Role → allowed operations | architect → Read, Write ADRs, not Bash terraform |
| **Decision boundaries** | Role → decision types | devops → infra decisions, not API contracts |

**Example File Boundary Definition:**
```yaml
# In roles.yml
roles:
  full-stack:
    allowed_paths:
      - gridpulse-webapp/**
      - docs/webapp/**
    forbidden_paths:
      - gridpulse-infra/**
      - gridpulse-data/src/compute/**
    boundary_action: warn  # warn | block | coordinate
```

**Boundary Violation Response:**
```
⚠️ This file is outside your role's scope.

You're operating as **full-stack** but editing `gridpulse-infra/main.tf`.

Options:
1. Coordinate with **devops** for this change
2. Switch roles with `/start-working devops`
3. Continue anyway (not recommended)
```

### 3. Add Cross-Role Handoff Protocol

**Problem:** No clear protocol when work crosses role boundaries

**Solution:** Explicit handoff workflow

**Handoff Scenarios:**

| From | To | Trigger | Handoff Action |
|------|-----|---------|----------------|
| Architect | Full-stack | Spec approved | Create implementation tasks |
| Full-stack | Data-engineer | Need backend API | Document API contract, create spec |
| Data-engineer | DevOps | Need infra change | Create infra spec with requirements |
| DevOps | Architect | Significant infra decision | Create ADR for review |

**Handoff Template:**
```markdown
## Role Handoff: [FROM_ROLE] → [TO_ROLE]

**Context:** [What was being worked on]
**Handoff Reason:** [Why this needs another role]
**Required Action:** [What the receiving role should do]
**Dependencies:** [What's blocking or needed]
**Coordination Notes:** [Any decisions that need alignment]
```

### 4. Add Role Verification Prompts

**Problem:** No verification that actions match role

**Solution:** Add verification to critical operations

**Critical Operations by Role:**

| Role | Critical Operations | Verification Needed |
|------|---------------------|---------------------|
| Architect | Create ADR, Define standard | "Is this a system-wide concern?" |
| Full-stack | Create API endpoint | "Does this need data-engineer coordination?" |
| Data-engineer | Change schema | "Does this affect webapp?" |
| DevOps | Modify Terraform | "Is this within budget constraints?" |
| Product-owner | Prioritize feature | "Are dependencies satisfied?" |

### 5. Fix Stale Configuration

**Problem:** `roles.yml` references old paths

**Solution:** Update or deprecate roles.yml

**Current (stale):**
```yaml
initial_context:
  - .agent-os/product/mission-lite.md
  - agent-os/standards-apes/standards-lite.md
```

**Should be:**
```yaml
initial_context:
  - .apes/product/mission-lite.md
  - apes-framework/standards-apes/standards-lite.md
```

**Note:** The actual `/start-working` command has correct paths hardcoded. Either:
- Update `roles.yml` to match reality, OR
- Remove `roles.yml` and keep paths in command only

---

## Skills vs Roles: Clarified Distinction

Based on our research, here's the proper separation:

| Aspect | Roles | Skills |
|--------|-------|--------|
| **Scope** | Session-long identity | Task-specific capability |
| **Persistence** | Loaded once, should persist | Per-message decision |
| **Invocation** | Explicit via `/start-working` | Model-invoked based on context |
| **Purpose** | WHO you are | WHAT you can do |
| **Authority** | Decision-making boundaries | Domain knowledge |
| **Examples** | architect, devops, full-stack | terraform, react-router, eia-930 |

### What Should Be Roles (Session-Scoped)

- Architect, DevOps, Full-stack, Data-engineer, Product-owner
- Identity, authority, communication style
- Red flags and success metrics

### What Should Be Skills (Task-Scoped)

- Tech domains: terraform, aws, react-router, fastapi
- Domain knowledge: eia-930, grid-data, cost-optimization
- Workflows: architecture-review, spec-creation

### How They Work Together

```
Session Start:
  /start-working architect        # Load role (session-scoped)

During Session:
  "Review this Terraform code"    # terraform Skill activates (task-scoped)

  Claude operates as:
  - Architect (identity, authority, communication)
  - + Terraform Skill (domain patterns, best practices)
```

---

## Revised Recommendation Summary

### The Paradigm Shift: Thin Roles

**Key Insight:** Roles should become job descriptions, not knowledge bases.

| Before | After |
|--------|-------|
| Role = identity + standards + tech knowledge + project context | Role = identity + priorities + judgment heuristics |
| Heavy, lots of loaded context | Light, focused on "how to think" |

**What stays in roles (perspective):**
- What this role cares about
- How this role prioritizes tradeoffs
- What this role pushes back on
- Communication style and deliverables

**What migrates to Skills (knowledge):**
- Tech standards (Terraform, React Router, AWS)
- Project domain knowledge (EIA-930, grid data)
- Workflow patterns (spec creation, PR process)

### Keep Roles Explicit But Make Them Thin

1. **Keep `/start-working`** for explicit role loading (session persistence)
2. **Thin roles to perspective-only** (remove knowledge, keep judgment)
3. **Add boundary enforcement** (file paths, action types)
4. **Move knowledge to Skills** (auto-invoked when relevant)

### Use apes-sync for Framework Updates

1. **Create apes-sync Skill** as bootstrap entry point
2. **Sync framework Skills** bidirectionally
3. **Sync role templates** with protection for customizations

### Implementation Priority (Revised)

| Phase | Item | Effort | Impact |
|-------|------|--------|--------|
| 1 | Create `apes-terraform` Skill (validate pattern) | 2h | High |
| 2 | Create `apes-sync` Skill (bootstrap) | 3h | High |
| 3 | Create remaining tech/domain Skills | 8h | High |
| 4 | Thin roles to perspective-only | 4h | High |
| 4 | Create boundaries.yml | 2h | Medium |
| 4 | Update /start-working for new structure | 2h | Medium |

---

## Success Metrics for Role Improvement

| Metric | Current | Target | Measurement |
|--------|---------|--------|-------------|
| Role drift incidents | Unknown | <5% of sessions | Track role violations |
| Cross-role coordination | Ad-hoc | Documented handoffs | Count handoff uses |
| Boundary violations | Undetected | Warned/blocked | Count boundary triggers |
| Role switching | Manual only | Prompted when needed | Count prompted switches |

---

**Research Notes:**
- Skills cannot provide session persistence
- Roles need explicit enforcement, not just guidance
- Current implementation is ~70% effective
- Main gaps: persistence, boundaries, handoffs
- **Paradigm shift:** Roles = Perspective, Skills = Knowledge
- apes-sync provides bootstrap and ongoing framework sync
