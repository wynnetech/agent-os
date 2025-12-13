---
description: APES status tracking and project health. Use when updating status files, checking progress, syncing status across files, reporting blockers, post-launch reviews, or tracking incidents. Triggers on "project status", "what is status", "update status", "what's blocked", "sync status", "progress report", "mark complete", "incident", "post-launch", "current status". NOT for creating epics (that's apes-design) or writing specs (that's apes-spec).
---

> **When using this Skill, start your response with:** Using skill: apes-status

# APES Status Tracking

Status tracking maintains visibility into what's been built and what's in progress. This is where status gets tracked and incidents get handled.

## Quick Start

Use this skill when you need to:
- Update a module's status file
- Track blockers or dependencies
- Report on progress
- Document an incident
- Perform a post-launch review
- Create handoff documentation

**Outputs:** Status updates, incident reports, handoff docs

## Status in the Lifecycle

```
DEFINE (why) → DESIGN (what) → BUILD (how) → STATUS (track)
```

STATUS is the ongoing tracking phase:
- **Input:** Deployed features from BUILD phase
- **Output:** Status tracking, incident docs, operational handoffs

## Directory Structure

```
.apes/4-operate/
├── incidents/             # Incident reports
│   └── YYYY-MM-DD-incident-*/
│       └── README.md
└── handoffs/              # Role-to-role handoffs
    └── YYYY-MM-DD-*.md

# Module status files
gridpulse-*/
└── .apes/
    ├── module.md          # What this module does
    └── status.md          # Current status (NO HISTORY)
```

## Status File Format

**CRITICAL RULE:** Status files contain CURRENT STATE ONLY. No history, no changelog.

### status.md Template

```markdown
# [Module] Status

**Last Updated:** YYYY-MM-DD
**Health:** [Healthy | Active Development | Degraded | Blocked]

## Active Work

- [Task 1] - [Brief status]
- [Task 2] - [Brief status]

## Recent Completions

- [Completed item 1]
- [Completed item 2]

## Blockers

- [Blocker 1, if any]
- None - All services operational
```

### Status Health Indicators

- **Healthy** - All systems operational, no blockers
- **Active Development** - Normal development in progress
- **Degraded** - Some issues but functional
- **Blocked** - Cannot proceed, needs resolution

### What Goes in Status

| Include | Exclude |
|---------|---------|
| Current active work | Historical changes |
| Current blockers | Resolved blockers |
| Recently completed (last 1-2 items) | Old completions |
| Current health | Past incidents |

## Module Description (module.md)

The module.md file describes what the module does. It's static documentation, not status.

### module.md Template

```markdown
# [Module Name]

[2-3 sentence description of what this module does]

## Technology Stack

- **Framework:** [Framework]
- **Database:** [DB if applicable]
- **Deployment:** [Deployment target]

## Key Features

- [Feature 1]
- [Feature 2]

## Module Structure

[Directory tree showing key paths]

## Related

- [Umbrella Roadmap](../../.apes/2-design/roadmap.md)
- [Other Module](../../other-module/.apes/module.md)
```

## Cross-File Consistency

Status appears in multiple places. Keep them in sync:

| Location | What to Update |
|----------|----------------|
| `module/.apes/status.md` | Active work, blockers, completions |
| `.apes/2-design/roadmap.md` | Epic/feature status emojis |
| Epic files | Feature completion status |

### Sync Workflow

When completing a feature:

1. Update module `status.md` - Move from Active to Completed
2. Update epic file - Mark feature complete
3. Update roadmap - Update epic status if needed

## Status Update Workflow

### When to Update Status

- Starting work on a new task
- Completing a task
- Encountering a blocker
- Resolving a blocker
- End of work session

### Status Update Checklist

1. Open module's `.apes/status.md`
2. Update "Last Updated" date
3. Move completed items from Active to Recent
4. Add new active work
5. Update or clear blockers
6. Update health indicator if needed

## Blocker Management

### Documenting Blockers

```markdown
## Blockers

- [BLOCKER] Description - [Owner/dependency] - [ETA if known]
```

Example:
```markdown
## Blockers

- Epic 2 webapp specs blocked by DATA generation-mix-api - @data-engineer - ETA Nov 25
```

### Escalating Blockers

If a blocker persists:
1. Document in status file
2. Create handoff doc if cross-team coordination needed
3. Update roadmap if it affects timeline

## Completion Criteria

### When is something "done"?

Reference the spec's Definition of Done, but generally:

- All acceptance criteria met
- Tests pass
- Code reviewed
- Deployed to production
- Verified in production

### Marking Complete

1. Verify all DoD items
2. Update module status.md
3. Update epic feature status
4. Update roadmap if epic complete

## Incident Documentation

Track incidents in `.apes/4-operate/incidents/`.

### Incident Report Template

```markdown
# Incident: [Brief Title]

**Date:** YYYY-MM-DD HH:MM UTC
**Duration:** [Time to resolution]
**Severity:** [P0-Critical | P1-High | P2-Medium | P3-Low]
**Status:** [Active | Resolved | Post-Mortem Complete]

## Summary

[1-2 sentence summary]

## Timeline

| Time | Event |
|------|-------|
| HH:MM | [Event] |
| HH:MM | [Event] |

## Impact

- [User/system impact]

## Root Cause

[What caused this?]

## Resolution

[How was it fixed?]

## Prevention

[What changes prevent recurrence?]

## Action Items

- [ ] [Action 1]
- [ ] [Action 2]
```

### Incident Severity Levels

- **P0-Critical** - Service down, all users affected
- **P1-High** - Major feature broken, many users affected
- **P2-Medium** - Minor feature broken, some users affected
- **P3-Low** - Edge case, minimal impact

## Post-Launch Review

After launching a major feature, conduct a review:

### Review Checklist

1. **Metrics** - Did we hit success metrics?
2. **Performance** - Any performance issues?
3. **Errors** - Any errors in production?
4. **User feedback** - Any complaints or praise?
5. **Cost** - Within budget?

### Review Template

```markdown
# Post-Launch Review: [Feature]

**Launch Date:** YYYY-MM-DD
**Review Date:** YYYY-MM-DD

## Success Metrics

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| [Metric] | [X] | [Y] | [Met/Missed] |

## What Went Well

- [Positive 1]
- [Positive 2]

## What Could Improve

- [Improvement 1]
- [Improvement 2]

## Action Items

- [ ] [Action]
```

## Handoff Documentation

For role-to-role transitions or complex coordination.

### Handoff Template

```markdown
# Handoff: [Topic]

**From:** [Role/Person]
**To:** [Role/Person]
**Date:** YYYY-MM-DD

## Context

[What's being handed off and why]

## Current State

[Where things stand now]

## Next Steps

1. [Step 1]
2. [Step 2]

## Key Files

- [Path to relevant file]

## Questions/Decisions Needed

- [Question 1]

## References

- [Link to spec/epic]
```

## Anti-Patterns to Avoid

1. **Status as changelog** - Only current state, no history
2. **Stale status** - Update regularly, at least weekly
3. **Vague blockers** - Be specific about what's blocked and by whom
4. **Incomplete incidents** - Always do post-mortem
5. **No completion verification** - Verify in production before marking done

## Related Skills

- **apes-define** - Problem discovery, requirements (DEFINE phase)
- **apes-design** - Epic and roadmap management (DESIGN phase)
- **apes-spec** - Implementation spec writing (BUILD phase)
