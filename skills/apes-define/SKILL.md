---
description: APES DEFINE phase guide - problem discovery, mission definition, and requirements gathering. Use when starting a new product/feature, defining the problem to solve, writing mission statements, or capturing requirements. Triggers on "what problem", "define mission", "requirements", "who is the user", "why build this", "persona". NOT for creating epics (that's apes-design) or writing specs (that's apes-spec).
---

> **When using this Skill, start your response with:** Using skill: apes-define

# APES Define Phase

The DEFINE phase establishes why we're building something. Before creating epics or writing specs, we need clarity on the problem, users, and value proposition.

## Quick Start

Use this skill when you need to:
- Define the problem you're solving
- Write or update a mission statement
- Create or refine user personas
- Capture requirements (UX, technical, metrics)
- Understand who the user is

**Outputs:** Mission statement, features, personas, requirements

## The DEFINE Phase in the Lifecycle

```
DEFINE (why) → DESIGN (what) → BUILD (how) → OPERATE (run)
```

DEFINE comes first:
- **Input:** Business need, user problem, opportunity
- **Output:** Mission, features, personas, requirements for DESIGN phase

## Directory Structure

```
.apes/1-define/
├── mission.md             # Problem + mission + value prop
├── features.md            # Feature definitions with user stories
├── personas/              # Detailed user personas
│   ├── analyst.md
│   ├── consumer.md
│   └── ...
└── requirements/          # Detailed requirements
    ├── ux.md
    ├── technical.md
    └── metrics.md
```

## Mission Statement

The mission statement is a single paragraph that captures what the product does and why it matters.

### Mission Template

```markdown
# [Product] Mission

[Product name] [verb - transforms/provides/enables] [complex thing] into [simple outcome] for [target users]. [Key capabilities]. [Value delivered].
```

### Example

```markdown
# GridPulse Mission

Tracking the grid transition - transforming complex EIA-930 hourly data into actionable insights for reporters, analysts, consumers, and educators. Enables quick discovery of grid patterns, emissions-conscious load timing, and compelling communication of renewable integration dynamics through automated daily briefs, CO₂ tracking, duck curve analysis, and KPI dashboards.
```

### Mission Checklist

- Is it one paragraph?
- Does it name the target users?
- Does it state the core value proposition?
- Does it hint at key capabilities?
- Is it specific enough to guide decisions?

## Feature Definitions

Features are user-facing capabilities. Define them in `features.md` before creating epics.

### Feature Template

```markdown
## F[N]: [Feature Name]

**User Story**: As a [persona], I want [capability] so that [outcome/value].

**Problem**: [What pain point does this solve?]

**Outcome**: [What does success look like?]

**Success Metrics**:
- [Metric 1]: [Target]
- [Metric 2]: [Target]
```

### Example

```markdown
## F1: Daily Pulse

**User Story**: As a reporter or energy blogger, I want a concise daily brief with an annotated chart for my BA so I can publish or embed a trustworthy update quickly.

**Problem**: Reporters need a fast, accurate daily update they can reuse without hand-curating charts.

**Outcome**: One-click brief with headline, bullets, and annotated chart; embeddable and shareable.

**Success Metrics**:
- >=10% of sessions use "Copy link/Embed"
- 100% headline/annotation accuracy vs computed series in QA
- Median time-to-first-embed <=60s for first-time visitors
```

## User Personas

Personas represent your target users. They guide design decisions and keep the team focused on real user needs.

### Persona Template

```markdown
# Persona: [Name]

**Role:** [Job title/description]
**Goal:** [Primary goal when using product]
**Context:** [When/where they use the product]

## Demographics

- **Tech Level:** [Novice | Intermediate | Expert]
- **Domain Expertise:** [None | Some | Expert]
- **Frequency:** [Daily | Weekly | Monthly]

## Needs

1. [Primary need]
2. [Secondary need]
3. [Tertiary need]

## Pain Points

1. [Current frustration]
2. [Workaround they use]

## Success Criteria

[How does this persona measure success?]

## Quotes

> "[Something this persona might say]"

## Scenarios

### Scenario 1: [Name]
[Brief description of how they'd use the product]
```

### Persona Types to Consider

1. **Primary** - Core users, design for them first
2. **Secondary** - Important but not primary focus
3. **Negative** - Who is this NOT for?

## Requirements

Requirements capture what the product must do. Split into three categories.

### UX Requirements (ux.md)

```markdown
# UX Requirements

## Core Principles

- [Principle 1]
- [Principle 2]

## Navigation

- [Requirement]

## Responsiveness

- [Mobile requirement]
- [Desktop requirement]

## Accessibility

- [A11y requirement]

## Performance (User-Perceived)

- [Loading time requirement]
```

### Technical Requirements (technical.md)

```markdown
# Technical Requirements

## Architecture

- [Architectural requirement]

## Performance

- [Latency requirement]
- [Throughput requirement]

## Security

- [Auth requirement]
- [Data protection requirement]

## Scalability

- [Scaling requirement]

## Integration

- [API requirement]
```

### Success Metrics (metrics.md)

```markdown
# Success Metrics

## User Engagement

| Metric | Target | How Measured |
|--------|--------|--------------|
| [Metric] | [Target] | [Method] |

## Business Outcomes

| Metric | Target | How Measured |
|--------|--------|--------------|
| [Metric] | [Target] | [Method] |

## Operational

| Metric | Target | How Measured |
|--------|--------|--------------|
| [Metric] | [Target] | [Method] |
```

## Validation Checklist

Before moving to DESIGN phase, validate:

### Mission
- [ ] One clear paragraph
- [ ] Target users identified
- [ ] Value proposition clear
- [ ] Guides decision-making

### Features
- [ ] Each has a user story
- [ ] Each has success metrics
- [ ] Features are distinct (no overlap)
- [ ] Features align with mission

### Personas
- [ ] Primary persona defined
- [ ] Persona needs align with features
- [ ] Personas are based on research/evidence

### Requirements
- [ ] UX requirements documented
- [ ] Technical requirements documented
- [ ] Success metrics defined
- [ ] Requirements are testable

## Anti-Patterns to Avoid

1. **Solution before problem** - Define the problem first
2. **Vague audience** - "Users" is not a persona
3. **Unmeasurable success** - Every feature needs metrics
4. **Feature soup** - Too many features, no focus
5. **Technical requirements as features** - Features are user-facing
6. **No persona validation** - Talk to real users

## Workflow: Starting a New Feature/Product

1. **Define the problem** - What pain are we solving?
2. **Identify users** - Who has this problem?
3. **Write mission** - What will we build and why?
4. **Define features** - What capabilities will we provide?
5. **Create personas** - Who specifically will use each feature?
6. **Capture requirements** - What must the solution do?
7. **Validate** - Check with stakeholders/users
8. **Move to DESIGN** - Create epics with `apes-design` skill

## Problem Discovery Questions

When starting DEFINE phase, ask:

1. **Problem:** What problem are we solving?
2. **Evidence:** How do we know this is a real problem?
3. **Users:** Who experiences this problem most acutely?
4. **Current solutions:** How do users solve this today?
5. **Value:** Why would users switch to our solution?
6. **Success:** How will we know we've solved it?

## Related Skills

- **apes-design** - Epic and roadmap creation (DESIGN phase)
- **apes-spec** - Implementation specs (BUILD phase)
- **apes-status** - Status tracking (STATUS phase)
