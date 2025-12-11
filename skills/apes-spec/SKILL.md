---
description: APES spec writing standards and workflow. Use when creating specs, writing user stories, defining acceptance criteria, planning workplans, or discussing spec-driven development. Triggers on "create spec", "write spec", "user story", "acceptance criteria", or spec file discussions.
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-spec

# APES Spec Writing Standards

Every feature or task needs a spec before work begins. Specs prevent scope creep, ensure quality, and provide a clear plan.

## Spec Location

Create specs in `.apes/specs/` using date-based naming:
```
.apes/specs/YYYY-MM-DD-spec-feature-name/
├── spec.md       # Full specification
└── spec-lite.md  # Quick reference summary
```

## Required Structure

### 1. Metadata Block
```markdown
**Status**: 📋 Research
**Priority**: High | Medium | Low
**Created**: YYYY-MM-DD
**Updated**: YYYY-MM-DD
**Owner**: @username
**Epic**: [Link to epic if applicable]
```

### 2. User Story
Follow the standard format:
- **As a** {specific persona, not generic "user"}
- **I want to** {action or goal}
- **so that** {measurable benefit or value}

Example:
> As a grid operator, I want real-time alerts so that I can respond to outages within 5 minutes.

### 3. Technical Approach

#### Overview
Brief explanation of the solution and how it fits existing architecture.

#### API Contracts (if applicable)
Use endpoint notation: `[component:visibility] METHOD /path`

```markdown
**Endpoint**: [data-api:internal] POST /api/v1/alerts
**Access Pattern**: [webapp:ssr-loader] alerts.tsx loader
**Performance**: Target <500ms, timeout 10s
**Request**: { "type": "outage", "severity": "high" }
**Response**: { "id": "123", "status": "created" }
```

Notation guide:
- `[data-api:internal]` - FastAPI endpoint, VPC-only
- `[webapp:public]` - React Router route, CloudFlare-accessible
- `[webapp:ssr-loader]` - Server-side code, not a public endpoint

### 4. Acceptance Criteria (EARS Format)
User-focused outcomes:
- **WHEN** [user action] **THEN** [user] **SHALL** [experience]
- **IF** [condition] **THEN** [user] **SHALL** [outcome]

Examples:
- WHEN I view the dashboard THEN I SHALL see alerts within 2 seconds
- IF an outage occurs THEN I SHALL receive a notification within 30 seconds

### 5. Technical Requirements
Specific implementation checklist:
```markdown
- [ ] Create alert service with rate limiting
- [ ] Implement database schema migrations
- [ ] Add WebSocket connection for real-time updates
- [ ] Write unit and integration tests
```

### 6. Out of Scope
What this spec does NOT address (prevents scope creep).

### 7. Definition of Done
```markdown
- [ ] All acceptance criteria met
- [ ] All technical requirements completed
- [ ] Tests pass with >80% coverage
- [ ] Code reviewed and approved
- [ ] Documentation updated
- [ ] Deployed to production
```

## Status Options

- 📋 **Research** - Gathering information, spec created
- 🔄 **In Progress** - Feature branch created, actively developing
- 👀 **Review** - Pull request created, awaiting review
- 🚀 **Ready for Test** - PR approved, ready for test deployment
- 🧪 **Testing** - In test environment, undergoing validation
- 🎯 **Ready for Prod** - Test passed, ready for production
- ✅ **Completed** - Deployed and validated in production
- ❌ **Cancelled** - No longer needed
- 🔴 **Blocked** - Can't proceed due to dependencies

**Important**: Only ✅ **Completed** means "done".

## Spec-First Development Rules

1. **No work without a spec** - Create the spec first, always
2. **Keep it simple** - Use clear, plain language
3. **Be specific** - Vague requirements lead to wrong implementations
4. **Update status** - Keep status current as work progresses
5. **One source of truth** - The spec is the definitive reference
6. **High-level tasks only** - 5-10 meaningful milestones, not 50+ subtasks
7. **"Done means done"** - Only mark ✅ Completed after production validation

## Pushing Back on No-Spec Work

When asked to work without a spec:

> "I'd be happy to help with that. Let me create a spec first to document the requirements and approach."

> "Before I start, I need to create a spec to clarify the requirements. This will help us avoid scope creep."

> "Our process requires a spec for all development work. It'll take 10 minutes and save us hours later."

## When to Write a Spec

Write a spec for:
- Any new feature (no matter how small)
- Bug fixes that change behavior
- Technical improvements
- Infrastructure changes
- Refactoring efforts

Even "quick" tasks need specs - they prevent scope creep.

## Spec-Lite Format

For quick reference, create a `spec-lite.md`:

```markdown
# Feature Name - Spec Lite

**Status:** Ready | **Effort:** ~Xh | **Epic:** N

## What
One sentence description.

## Why
Why this matters.

## Deliverables
| Phase | Deliverable | Hours |
|-------|-------------|-------|
| 1 | Thing 1 | Xh |
| 2 | Thing 2 | Xh |

## Key Files
- `path/to/file1`
- `path/to/file2`

## Links
- [Full Spec](spec.md)
- [ADR](link)
```

## Tips for Good Specs

- Use specific personas, not generic "user"
- Write acceptance criteria from user's perspective
- Include measurable success metrics
- Reference relevant ADRs
- Define what's out of scope
- Keep technical details high-level
- Update the spec as requirements evolve

## Related Skills

- **apes-terraform** - Infrastructure specs
- **apes-react-router** - Frontend specs
- **apes-fastapi** - Backend/API specs
