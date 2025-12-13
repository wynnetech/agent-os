# Spec Writing Standards

## Purpose
Every feature or task needs a spec before work begins. Specs prevent scope creep, ensure quality, and provide a clear plan. Each spec combines user needs, technical approach, and architectural alignment in one document.

## File Location
Create specs in `module-docs/modules/02-infra/specs/` using this naming pattern:
- reponame-001.md
- reponame-002.md
- reponame-003.md (and so on)

## Required Structure

Every spec must include these sections in order:

### 1. Title
`### reponame-XXX: [Clear Feature Name]`

### 2. Metadata Block
```markdown
**GitHub Issues**: #123, #456, #789 (list all related issues, plus workplan issues when created)
**Spec Purpose**: Brief description of what this spec covers
**Status**: 📋 Research (see status options below)
**Priority**: High | Medium | Low
**Created**: YYYY-MM-DD
**Updated**: YYYY-MM-DD
**Owner**: @username
```

### 3. User Story
`**User Story**: As a [role], I want [feature] so that [benefit/value].`

Follow the standard format:
- **As a** {specific persona, not generic "user"}
- **I want to** {action or goal}
- **so that** {measurable benefit or value}

Example:
> As a grid operator, I want real-time alerts so that I can respond to outages within 5 minutes.

📚 *See [standards-02-user-story.md](standards-02-user-story.md) for detailed persona guidelines and examples*

### 4. Technical Approach

#### 4.1 Overview
Brief explanation of the solution approach and how it fits within existing architecture.

#### 4.2 Technical Design
High-level design including:
- New components/services and their responsibilities
- Integration with existing systems
- Data flow and interactions
- Include diagrams when helpful

#### 4.3 API Contracts

**Use endpoint notation**: `[component:visibility] METHOD /path`

Any new or modified endpoints must specify:

```markdown
**Endpoint**: [data-api:internal] POST /api/v1/alerts

**Access Pattern**: [webapp:ssr-loader] alerts.tsx loader
OR
**Access Pattern**: Browser → [webapp:public] → [data-api:internal]

**Security**:
- Internal-only / Public (if public: validation, rate limiting required)

**Performance**:
- Target latency: <500ms
- Timeout: 10s
- Caching: [strategy]

**Request**:
{ "type": "outage", "severity": "high" }

**Response**:
{ "id": "123", "status": "created" }

**Rationale**:
[Why this pattern was chosen - SSR vs client-side]
```

**Notation Guide**:
- `[data-api:internal]` - FastAPI endpoint, private subnet, VPC-only
- `[webapp:public]` - React Router route, CloudFlare-accessible
- `[webapp:ssr-loader]` - Server-side code, not a public endpoint

📚 *See [tech-05-service-communication.md](../../tech/tech-05-service-communication.md) for full patterns, examples, and decision tree*

#### 4.4 Data Models
New or modified schemas:
```markdown
Table: alerts
- id: UUID
- type: VARCHAR(50)
- created_at: TIMESTAMP
```

📚 *See [standards-03-design.md](standards-03-design.md) for detailed design principles and guidelines*

### 5. Acceptance Criteria
User-focused outcomes using EARS format:
- **WHEN** [user action] **THEN** [user] **SHALL** [experience/achieve]
- Focus on observable outcomes, not implementation

Example:
- WHEN I view the dashboard THEN I SHALL see alerts within 2 seconds
- IF an outage occurs THEN I SHALL receive a notification within 30 seconds

📚 *See [standards-02-user-story.md](standards-02-user-story.md#ears-format-for-acceptance-criteria) for EARS format details and examples*

### 6. Technical Requirements
Specific implementation checklist:
```markdown
- [ ] Create alert service with rate limiting
- [ ] Implement database schema migrations
- [ ] Add WebSocket connection for real-time updates
- [ ] Configure monitoring and alerting
- [ ] Write unit and integration tests
```

📚 *See [standards-04-task.md](standards-04-task.md) for task breakdown and tracking guidelines*

### 7. Architecture & Design Decisions

> **Note on Document Migration**: Initially, architecture decisions and ADRs may be documented within individual specs. However, as these decisions often apply to the broader project, they should migrate to `.apes/2-design/architecture/` and `.apes/2-design/adr/` respectively when they become part of the overall project architecture. This ensures consistency and reusability across the codebase.

#### Related ADRs
List Architecture Decision Records that impact this spec:
- ADR-001: Use PostgreSQL for persistence
- ADR-005: WebSocket protocol for real-time communication

📚 *See [standards-05-adr.md](standards-05-adr.md) for ADR format and [standards-06-architecture.md](standards-06-architecture.md) for architecture guidelines*

#### Alternatives Considered
Brief summary of other approaches and why this design was chosen.

#### Out of Scope
What this spec does NOT address:
- Historical data analysis
- Third-party integrations
- Mobile app support

### 8. Success Metrics
Measurable criteria for success:
- **Primary Metric**: Alert delivery time < 30 seconds
- **Secondary Metrics**:
  - 99.9% uptime for alert service
  - < 5% false positive rate

### 9. Definition of Done
Clear completion criteria:
```markdown
- [ ] All acceptance criteria met
- [ ] All technical requirements completed
- [ ] Tests pass with >80% coverage
- [ ] Code reviewed and approved
- [ ] Documentation updated
- [ ] Deployed to production
- [ ] Metrics dashboard configured
```

### 10. Workplan
Break down implementation into high-level tasks with GitHub issue tracking:
```markdown
## Workplan

### Implementation Tasks

- [ ] **[#1](link)**: Task Name
  - **Dependencies**: None or [#N](link)
  - **Scope**: Brief description of what's included
  - **Key Deliverables**:
    - Specific deliverable 1
    - Specific deliverable 2
  - **Acceptance Criteria**: Clear completion definition

- [ ] **[#2](link)**: Task Name
  - **Dependencies**: [#1](link)
  - **Scope**: Brief description
  - **Key Deliverables**:
    - Specific deliverable 1
    - Specific deliverable 2
  - **Acceptance Criteria**: Clear completion definition

### Summary
- **Total Tasks**: N implementation tasks
- **GitHub Issues**: [#1](link) → [#2](link) → [#N](link)
- **Critical Path**: Task1 → Task2 → TaskN
```

**Workplan Guidelines**:
- Keep tasks at a high level (5-10 tasks typical, not 50+ subtasks)
- Each task should be a meaningful milestone
- Create GitHub issues for each task with the full details
- Link tasks to their GitHub issues for tracking
- Dependencies should reference actual issue numbers
- Don't include time estimates (they're often wrong and create pressure)
- Focus on deliverables and acceptance criteria, not effort

## Status Options
- 📋 **Research** - Gathering information, spec created
- 🔄 **In Progress** - Feature branch created, actively developing
- 👀 **Review** - Pull request created, awaiting external review and approval
- 🚀 **Ready for Test** - PR approved and merged by reviewer, ready for test environment deployment
- 🧪 **Testing** - Deployed to test environment, undergoing validation
- 🎯 **Ready for Prod** - Test validation passed, ready for production deployment
- ✅ **Completed** - Successfully deployed and validated in production
- ❌ **Cancelled** - No longer needed
- 🔴 **Blocked** - Can't proceed due to dependencies

**Important**: Only ✅ **Completed** means "done" - all other statuses indicate work in progress.

## Documentation Lifecycle

### Documentation Migration Path
Documentation follows a natural lifecycle from planning to operations:

1. **📋 Research/Planning Phase** → Spec Technical Approach section
2. **🔄 In Progress Phase** → Keep updating spec with implementation details
3. **✅ Completed Phase** → Migrate documentation to appropriate locations:
   - Architecture decisions → `{product}-docs/product/architecture/`
   - Technical standards → `{product}-docs/standards/tech/`
   - Module implementation → `{module}/docs/`
   - Operational procedures → `{module}/docs/runbooks/`

### Migration Checklist
When marking a spec task as ✅ Completed, ask:
- [ ] Are there architecture decisions that apply project-wide? → Create architecture doc
- [ ] Are there reusable patterns/standards? → Create tech standard doc
- [ ] Are there module-specific implementations? → Create module doc
- [ ] Are there operational procedures? → Update runbooks

### Documentation Deliverables in Tasks
Each task in the workplan should include a "Documentation Deliverables" section:
```markdown
- **Documentation Deliverables**:
  - During: [What docs are updated during implementation]
  - After: [What docs need to be created/updated upon completion]
```

### Documentation Status Tracking
Add to each completed task:
```markdown
**Documentation Status**:
- [ ] Technical approach documented in spec
- [ ] Architecture decisions identified for migration
- [ ] Module documentation created/updated
- [ ] Runbooks updated (if applicable)
- [ ] Standards documented (if applicable)
```

## Cross-Team Documentation Coordination

### Why This Matters for All Teams

The documentation lifecycle ensures that knowledge flows properly between teams and doesn't get siloed in individual modules. When one team's implementation affects another team's work, the documentation migration process ensures everyone stays informed.

### Team Coordination Patterns

**Build → Deploy Dependencies:**
- **Webapp team** builds containers → **DevOps team** deploys them
- **Data team** builds pipelines → **DevOps team** schedules them
- **Any team** defines APIs → **Full stack team** integrates them

**Documentation Flow Examples:**

#### Container Strategy (Current Example)
1. **DevOps** documents container registry approach in infra spec
2. **After completion** → Architecture doc in `{product}-docs/product/architecture/`
3. **Webapp/Data teams** reference this when setting up their container builds
4. **Cross-reference**: Each team's container build workflows link back to architecture doc

#### API Integration Example
1. **Data team** designs new analytics API in data spec
2. **After completion** → API standard in `{product}-docs/standards/tech/`
3. **Webapp team** references standard when implementing frontend integration
4. **Cross-reference**: Frontend implementation spec links to API standard

#### Database Schema Changes Example
1. **Data team** adds new tables in data spec
2. **After completion** → Schema documentation in `{product}-docs/product/architecture/`
3. **Webapp team** updates application models referencing architecture doc
4. **DevOps team** updates backup procedures referencing schema docs

### Documentation Deliverables by Team

#### Full Stack Developer ({product}-webapp)
```markdown
- **Documentation Deliverables**:
  - During: Update webapp spec with UI/API implementation details
  - After: Component library docs (if reusable components created)
  - After: API integration patterns (if new API integrations)
  - After: User workflow documentation (if new user-facing features)
```

#### Data Engineer ({product}-data)
```markdown
- **Documentation Deliverables**:
  - During: Update data spec with pipeline implementation details
  - After: Data architecture docs (if new data models)
  - After: API documentation (if new endpoints created)
  - After: Performance benchmarks (if optimization work)
```

#### DevOps Engineer ({product}-infra)
```markdown
- **Documentation Deliverables**:
  - During: Update infra spec with deployment details
  - After: Architecture docs (if new infrastructure patterns)
  - After: Operational runbooks (if new deployment procedures)
  - After: Technical standards (if reusable infrastructure patterns)
```

### Cross-Team Triggers

**When to coordinate documentation across teams:**

1. **API Changes**: Any team changing APIs must update central API docs
2. **Infrastructure Changes**: DevOps changes affecting other teams need architecture docs
3. **Shared Libraries**: Any team creating reusable code needs standards docs
4. **Security Patterns**: Security implementations need central documentation
5. **Performance Optimizations**: Significant optimizations need benchmarking docs

### Coordination Checklist

When your spec affects other teams:
- [ ] Identify which teams are impacted by your changes
- [ ] Add "Cross-Team Impact" section to your spec
- [ ] Include affected teams in Documentation Deliverables
- [ ] Create GitHub issues in affected team repos linking to your spec
- [ ] Plan joint documentation review before marking task complete

### Example Cross-Team Documentation Deliverables
```markdown
- **Documentation Deliverables**:
  - During: Update spec with implementation details
  - After: [Standard module docs]
  - After: **Cross-Team**: Container build guide ({product}-docs/standards/tech/tech-04-containers.md)
  - After: **Cross-Team**: Notify webapp/data teams via GitHub issues about new container requirements
```

This ensures all teams can discover, understand, and build upon each other's work through properly migrated documentation.

## Complete Example

```markdown
### reponame-001: User Login System

**GitHub Issues**: #45, #47, #52
**Spec Purpose**: Add email-based authentication to the platform
**Status**: 📋 Research
**Priority**: High
**Created**: 2025-01-13
**Updated**: 2025-01-13
**Owner**: @johndoe

**User Story**: As a data analyst, I want to log in with my corporate email so that I can access my personalized dashboard within 3 seconds.

## Technical Approach

### Overview
Implement secure email/password authentication using the existing auth framework with JWT tokens and Redis session store.

### Technical Design
- Authentication service validates credentials against PostgreSQL
- JWT tokens issued with 24-hour expiration
- Redis stores active sessions for quick validation
- Rate limiting through middleware

### API Contracts
```
POST /api/v1/auth/login
Request: { "email": "user@example.com", "password": "****" }
Response: { "token": "jwt...", "expiresIn": 86400 }
```

### Data Models
```
Table: users
- id: UUID
- email: VARCHAR(255) UNIQUE
- password_hash: VARCHAR(255)
- created_at: TIMESTAMP
```

## Acceptance Criteria
- WHEN I enter valid credentials THEN I SHALL see my dashboard within 3 seconds
- IF I enter invalid credentials THEN I SHALL see a clear error message
- WHEN I'm inactive for 24 hours THEN I SHALL be logged out automatically

## Technical Requirements
- [ ] Create login form with email/password validation
- [ ] Implement JWT token generation and validation
- [ ] Set up Redis for session management
- [ ] Add rate limiting (5 attempts per minute per IP)
- [ ] Create password reset flow
- [ ] Add audit logging for login attempts

## Architecture & Design Decisions

### Related ADRs
- ADR-003: Use JWT for authentication
- ADR-007: Redis for session storage

### Alternatives Considered
- OAuth2: Rejected due to complexity for MVP
- Session cookies: Rejected for API-first architecture

### Out of Scope
- Social login providers
- Two-factor authentication
- LDAP/Active Directory integration

## Success Metrics
- **Primary Metric**: Login success rate > 95%
- **Secondary Metrics**:
  - Average login time < 3 seconds
  - Password reset completion rate > 80%

## Definition of Done
- [ ] All acceptance criteria met
- [ ] All technical requirements completed
- [ ] Unit tests with 85% coverage
- [ ] Integration tests passing
- [ ] Security review completed
- [ ] Documentation updated
- [ ] Deployed to production
- [ ] Monitoring dashboard configured

## Workplan

### Implementation Tasks

- [ ] **[#15](https://github.com/repo/project/issues/15)**: Authentication Infrastructure
  - **Dependencies**: None
  - **Scope**: Core authentication setup and database schema
  - **Key Deliverables**:
    - User table schema with password hashing
    - JWT token generation and validation service
    - Rate limiting middleware implementation
  - **Acceptance Criteria**: Basic auth endpoints functional with proper security

- [ ] **[#16](https://github.com/repo/project/issues/16)**: Login UI and Integration
  - **Dependencies**: [#15](https://github.com/repo/project/issues/15)
  - **Scope**: Frontend components and API integration
  - **Key Deliverables**:
    - Login form with validation
    - Session management integration
    - Error handling and user feedback
  - **Acceptance Criteria**: Users can log in successfully via UI

- [ ] **[#17](https://github.com/repo/project/issues/17)**: Password Reset and Security
  - **Dependencies**: [#15](https://github.com/repo/project/issues/15)
  - **Scope**: Password reset flow and security hardening
  - **Key Deliverables**:
    - Password reset email flow
    - Audit logging implementation
    - Security review and testing
  - **Acceptance Criteria**: Complete authentication system with security measures

### Summary
- **Total Tasks**: 3 implementation tasks
- **GitHub Issues**: [#15](link) → [#16](link) → [#17](link)
- **Critical Path**: Infrastructure → UI → Security
```

## Rules

1. **No work without a spec** - Create the spec file first, always
2. **Keep it simple** - Use clear, plain language
3. **Be specific** - Vague requirements lead to wrong implementations
4. **Update status** - Keep the status current as work progresses
5. **Link all issues** - Connect to all related GitHub issues
6. **One source of truth** - The spec is the definitive reference
7. **Include workplan** - Break down implementation into trackable GitHub issues
8. **High-level tasks only** - 5-10 meaningful milestones, not 50+ subtasks
9. **Feature branch required** - Create feature/reponame-XXX-description branch before development
10. **"Done means done"** - Only mark ✅ Completed after production deployment and validation

## Spec-First Development Enforcement

When someone asks you to do work without a spec or GitHub issue, push back confidently and politely:

**✅ Recommended Responses:**
- *"I'd be happy to help with that. Let me create a spec first to document the requirements and approach."*
- *"This sounds important. Can we create a GitHub issue and spec so we can track it properly and ensure we build the right thing?"*
- *"Before I start, I need to create a spec to clarify the requirements. This will help us avoid scope creep and ensure quality."*
- *"Our process requires a spec for all development work. I can create reponame-XXX for this - it'll take 10 minutes and save us hours later."*

**Why This Matters:**
- Prevents scope creep with clear requirements upfront
- Ensures quality through proper planning and acceptance criteria
- Maintains consistency as all work follows same documentation standards
- Enables tracking with progress visibility and audit trail
- Reduces rework by clarifying requirements before implementation
- Supports feature branch workflow with proper documentation

## Feature Branch Integration

**Mandatory Pre-Flight Check:**
Before starting any development, confirm these three artifacts exist:
1. A spec file (`module-docs/modules/02-infra/specs/reponame-XXX.md`)
2. A corresponding GitHub Issue
3. A local feature branch named `feature/reponame-XXX-description`

**Development must not proceed without all three items in place.**

## When to Write a Spec

Write a spec for:
- Any new feature (no matter how small)
- Bug fixes that change behavior
- Technical improvements
- Infrastructure changes
- Refactoring efforts

Even "quick" tasks need specs. They prevent scope creep and ensure alignment.

## Tips for Good Specs

- Use specific personas, not generic "user"
- Write acceptance criteria from the user's perspective
- Include measurable success metrics
- Reference relevant architecture decisions
- Define what's out of scope to prevent feature creep
- Keep technical details high-level in the design section
- Update the spec as requirements evolve