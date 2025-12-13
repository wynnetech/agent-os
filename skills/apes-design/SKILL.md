---
description: APES DESIGN phase guide - creating epics, defining features, planning roadmap, and architecture decisions. Use when creating epics, planning features, updating roadmap, prioritizing work, or making architecture decisions. Triggers on "create epic", "plan feature", "roadmap", "prioritize", "architecture decision", "ADR", "what to build next". NOT for problem discovery (that's apes-define) or writing implementation specs (that's apes-spec).
---

> **When using this Skill, start your response with:** Using skill: apes-design

# APES Design Phase

The DESIGN phase transforms requirements into actionable plans. This is where "why we're building" becomes "what we're building."

## Quick Start

Use this skill when you need to:
- Create a new epic
- Define features within an epic
- Update the roadmap
- Make architecture decisions (ADRs)
- Prioritize work across epics

**Outputs:** Epics, features, roadmap updates, ADRs

## The DESIGN Phase in the Lifecycle

```
DEFINE (why) → DESIGN (what) → BUILD (how) → OPERATE (run)
```

DESIGN sits between DEFINE and BUILD:
- **Input:** Mission, requirements, personas from DEFINE phase (`.apes/1-define/`)
- **Output:** Epics, roadmap, ADRs for BUILD phase (module specs)

## Directory Structure

```
.apes/2-design/
├── roadmap.md             # Phases, priorities, current status
├── epics/                 # Epic definitions
│   └── YYYY-MM-DD-epic-name/
│       ├── epic.md        # Full epic specification
│       └── epic-lite.md   # Quick reference summary
└── adr/                   # Architecture Decision Records
    └── YYYY-MM-DD-*-adr-*.md
```

## Roadmap Management

The roadmap (`roadmap.md`) is the single source of truth for project priorities.

### Roadmap Structure

```markdown
# Project Roadmap

## Phase N: [Phase Name]

**Goal:** [1-2 sentence phase goal]

**Success Criteria:**
- [Measurable outcome 1]
- [Measurable outcome 2]

### Epics in Phase
- Epic N: [Name] - [Status emoji] [Brief status]

### Roadmap Dependencies
[Dependency diagram showing epic relationships]

---

**Last Updated:** YYYY-MM-DD
**Current Phase:** Phase N
```

### Status Emojis

- ✅ Complete
- 🔄 In Progress
- 🆕 Ready to Start
- ⏳ Pending (waiting on dependency)
- ⏸️ Paused/Deferred

## Epic Structure

### epic.md Template

```markdown
# Epic N: [Epic Name]

**Status:** [Status]
**Priority:** [HIGH | MEDIUM | LOW]
**Timeline:** [Duration estimate]
**Started:** YYYY-MM-DD
**Owner:** [Role]

## Overview

[2-3 sentence description of what this epic delivers]

## User Story

As a [persona],
I want [capability],
so that [outcome/value].

## Problem

[What problem does this solve? Reference DEFINE phase if needed]

## Features

### Feature N.1: [Feature Name]
**Effort:** [Xh or X days]

[Brief description]

**Acceptance Criteria:**
- WHEN [action] THEN [outcome]
- IF [condition] THEN [result]

### Feature N.2: [Feature Name]
...

## Success Metrics

- [Metric 1]: [Target]
- [Metric 2]: [Target]

## Dependencies

- [Dependency 1]
- [Dependency 2]

## Out of Scope

- [What this epic does NOT include]

## Implementation Notes

[High-level technical approach, links to ADRs if relevant]

## Specs

| Module | Spec | Status |
|--------|------|--------|
| webapp | [spec-name](../../../gridpulse-webapp/.apes/specs/...) | [Status] |
| data | [spec-name](../../../gridpulse-data/.apes/specs/...) | [Status] |
| infra | [spec-name](../../../gridpulse-infra/.apes/specs/...) | [Status] |
```

### epic-lite.md Template

```markdown
# Epic N: [Name] - Lite

**Status:** [Status] | **Priority:** [P] | **Phase:** [N]

## What
[1 sentence description]

## Why
[1 sentence value proposition]

## Features
| # | Feature | Effort | Status |
|---|---------|--------|--------|
| 1 | Feature name | Xh | [Status] |
| 2 | Feature name | Xh | [Status] |

## Success Metrics
- [Key metric]: [Target]

## Links
- [Full Epic](epic.md)
- [Roadmap](../../roadmap.md)
```

## Architecture Decision Records (ADRs)

Write an ADR when making significant technical decisions that affect multiple modules or have long-term implications.

### ADR Template

```markdown
# ADR: [Title]

**Status:** [Proposed | Accepted | Deprecated | Superseded]
**Date:** YYYY-MM-DD
**Deciders:** [Roles involved]

## Context

[What is the issue? Why does this decision matter?]

## Decision

[What did we decide?]

## Consequences

### Positive
- [Benefit 1]
- [Benefit 2]

### Negative
- [Tradeoff 1]
- [Tradeoff 2]

### Neutral
- [Observation]

## Alternatives Considered

### Option A: [Name]
- Pros: ...
- Cons: ...

### Option B: [Name]
- Pros: ...
- Cons: ...

## References

- [Link to relevant docs/specs]
```

### When to Write an ADR

- Technology selection (frameworks, databases, cloud services)
- Architecture patterns (microservices split, API design)
- Integration approaches (how services communicate)
- Security decisions (auth strategy, encryption)
- Cost tradeoffs (build vs buy, scaling approach)

## Prioritization Framework

When deciding what to build next:

### MoSCoW Method

- **Must Have:** Core functionality, non-negotiable
- **Should Have:** Important but can wait
- **Could Have:** Nice to have
- **Won't Have:** Explicitly out of scope

### Prioritization Questions

1. Does this unblock other work?
2. What's the user impact?
3. What's the effort/value ratio?
4. Are dependencies ready?
5. Does this align with current phase goals?

## Decision Gates

Epics may have decision gates - points where you validate before proceeding.

```markdown
## Decision Gate 1: [Name]

**Trigger:** [When to evaluate]
**Metrics to Evaluate:**
- [Metric 1]: Target [X], Actual [Y]
- [Metric 2]: Target [X], Actual [Y]

**Possible Outcomes:**
- GO: Proceed to next feature
- PIVOT: Adjust approach
- STOP: Defer or cancel remaining features
```

## Anti-Patterns to Avoid

1. **Epic without user stories** - Always tie to user value
2. **No success metrics** - How will you know it worked?
3. **Scope creep** - Define "Out of Scope" explicitly
4. **Missing dependencies** - Document what needs to be ready first
5. **ADR without alternatives** - Always consider at least 2 options
6. **Roadmap without phases** - Group work into coherent phases

## Workflow: Creating an Epic

1. **Check DEFINE phase** - Read mission, features, personas
2. **Create epic directory** - `.apes/2-design/epics/YYYY-MM-DD-epic-name/`
3. **Write epic.md** - Full specification
4. **Write epic-lite.md** - Quick reference
5. **Update roadmap.md** - Add to appropriate phase
6. **Create specs** - Use `apes-spec` skill for implementation specs in modules

## Related Skills

- **apes-define** - Problem discovery, requirements (DEFINE phase)
- **apes-spec** - Implementation specs (BUILD phase)
- **apes-status** - Status tracking, incidents (STATUS phase)
