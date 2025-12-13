# Documentation Standards

## Purpose

This document consolidates all documentation standards for the {Product} project, establishing clear conventions for file naming, content structure, lifecycle management, and quality requirements. Following these standards ensures consistency, discoverability, and maintainability across all modules.

## Distributed Repository Naming Strategy

### The Problem with Sequential Numbering

{Product} uses a distributed repository structure where architectural decisions and documentation are spread across multiple repos (umbrella, {product}-webapp, {product}-data, {product}-infra). Sequential numbering (e.g., `adr-001`, `arch-012`) creates conflicts:

**Example conflict:**
- Umbrella repo has: `2025-09-22-product-adr-microservice-separation.md`
- Infra repo has: `2025-09-17-infra-adr-fck-nat.md`
- Which decision came first? Hard to tell without checking dates inside files
- Moving docs between repos breaks the numbering sequence

### The Solution: Date-Based Naming

**Standard Format:** `yyyy-mm-dd-[component-]doctype-kebab-name[.md|/]`

**Components:**
1. **Date** (`yyyy-mm-dd`): Creation/decision date - provides chronological context
2. **Component** (optional): `infra`, `webapp`, `data`, `product` - shows ownership
3. **Doctype**: `adr`, `arch`, `spec`, `epic`, `research` - document type
4. **Name**: Descriptive kebab-case name

**When to include component prefix:**
- ✅ **Include** for distributed docs: ADRs, Architecture docs (may be referenced cross-repo)
- ❌ **Omit** for repo-specific docs: Specs, Epics (always stay in their repo)

**Benefits:**
- **No conflicts**: Dates are unique identifiers across all repos
- **Chronological ordering**: Natural sort shows evolution of decisions
- **Component ownership**: Prefix clarifies which module owns the doc
- **Migration friendly**: Legacy docs coexist via symlinks

**Examples:**
```
# Distributed docs (include component):
2024-10-03-infra-adr-cloudflare-tunnel.md
2024-09-22-product-arch-microservice-separation.md
2024-09-17-infra-adr-fck-nat-community-solution.md

# Repo-specific docs (omit component):
{product}-webapp/.apes/specs/2024-10-03-ecs-deployment/spec.md
.apes/epics/2025-10-01-daily-pulse/epic.md
```

### Migration Strategy

**Phase 1: Adoption (Current)**
- All new ADRs and Architecture docs use date-based format
- Legacy docs remain as-is with their sequential numbers
- No breaking changes to existing references

**Phase 2: Coexistence**
- Create symlinks when legacy docs need new names
- README indexes list both old and new names
- Example: `adr-008-fck-nat.md` → symlink to `2025-09-17-infra-adr-fck-nat.md`

**Phase 3: Gradual Update**
- Update cross-references opportunistically (when touching files anyway)
- Maintain backward compatibility via symlinks
- No forced migration required

## File Naming Conventions

### Specifications

**Format:** `MODULENAME-###.md`

**Rules:**
- Module prefix identifies which submodule owns the spec
- Three-digit sequential numbering per module
- Descriptive kebab-case title after number (optional but recommended)

**Examples:**
```
WEBAPP-001.md
WEBAPP-042-user-authentication.md
DATA-015-eia-ingestion.md
INFRA-008-cloudflare-tunnel.md
```

**Location:** `{module}/docs/specs/`

**Why:** Spec IDs tied to modules maintain clear ownership after microservice split. Sequential numbering provides unique identifiers without conflicts across modules.

### Research Documents

**Format:** `YYYYMMDD-research-topic-kebab-case.md`

**Rules:**
- Date in YYYYMMDD format (creation date)
- Always include "research" prefix after date
- Topic in kebab-case for clarity
- No spec number required

**Examples:**
```
20250823-research-eia930-data-volume-analysis.md
20251015-research-caching-strategy-evaluation.md
20260201-research-ml-forecasting-feasibility.md
20251120-research-performance-benchmarking-results.md
```

**Location:** `{module}/docs/research/`

**Why:**
- **Chronological sorting**: Files naturally sort by date in file listings
- **Clear purpose**: "research" prefix distinguishes from specs and other docs
- **No spec coupling**: Research can exist independently of specifications
- **Searchable**: Easy to find by date or topic keywords
- **Consistent**: Matches common documentation patterns in tech industry

**When to use:**
- Technical investigations and analysis
- Proof of concepts documentation
- Performance benchmarks
- Technology evaluations
- Data analysis reports
- Market research findings

### Architecture Documents

**Legacy Format (Being Phased Out):** `arch-###-topic-name.md`

**New Format (Preferred):** `yyyy-mm-dd-[component-]arch-topic-name.md`

**Rules:**
- Date in yyyy-mm-dd format (document creation date)
- Optional component prefix for distributed docs (infra, webapp, data, product)
- Descriptive topic in kebab-case
- Focus on system-level concerns

**Examples:**
```
# New format (preferred):
2024-10-03-infra-arch-cloudflare-tunnel.md
2024-09-22-product-arch-microservice-separation.md
2024-10-01-webapp-arch-routing-strategy.md

# Legacy format (existing docs):
2025-10-01-product-arch-overview.md
2025-10-02-infra-arch-cloudflare-tunnel.md
```

**Location:**
- Project-wide: `.apes/2-design/architecture/` (umbrella repo)
- Component-specific: `{module}/docs/architecture/`

**Why:**
- **Date-based ordering**: Shows chronological evolution of architectural decisions
- **No number conflicts**: Each date+component combination is unique across repos
- **Component ownership**: Prefix clarifies which module the architecture document belongs to
- **Sortable**: Natural chronological sort in file listings

**Migration Strategy:**
- All new architecture docs use new format
- Legacy docs remain as-is with symlinks when needed
- README indexes reference both old and new formats

**See also:** [standards-06-architecture.md](./standards-06-architecture.md) for structure and content requirements.

### Architecture Decision Records (ADRs)

**Legacy Format (Being Phased Out):** `adr-###-decision-title.md`

**New Format (Preferred):** `yyyy-mm-dd-[component-]adr-decision-title.md`

**Rules:**
- Date in yyyy-mm-dd format (decision date)
- Optional component prefix for distributed docs (infra, webapp, data, product)
- Decision title in kebab-case
- Captures significant architectural choices

**Examples:**
```
# New format (preferred):
2024-10-03-infra-adr-cloudflare-tunnel.md
2024-09-22-webapp-adr-microservice-separation.md
2024-09-17-infra-adr-fck-nat-community-solution.md

# Legacy format (existing docs):
adr-001-use-postgresql-for-persistence.md
2025-09-22-product-adr-microservice-separation.md
```

**Location:**
- Project-wide: `.apes/2-design/adr/` (umbrella repo)
- Component-specific: `{module}/docs/adr/`

**Why:**
- **Date-based ordering**: Decisions naturally sort by when they were made
- **No number conflicts**: Eliminates sequential numbering issues across distributed repos
- **Component ownership**: Prefix shows which module owns the decision
- **Historical context**: Date provides immediate context for when decision was made

**Migration Strategy:**
- All new ADRs use new format
- Legacy ADRs remain as-is with symlinks when needed
- README indexes maintain both old and new references
- Cross-references gradually updated (low priority)

**See also:** [standards-05-adr.md](./standards-05-adr.md) for ADR format and when to create them.

### Process Documents

**Format:** `process-##-name.md`

**Rules:**
- Two-digit numbering (core process principles)
- Descriptive name in kebab-case
- Apply throughout development lifecycle

**Examples:**
```
process-01-core.md
process-03-development.md
process-06-roles.md
```

**Location:** `{product}-docs/standards/process/`

**Why:** Process docs define HOW we work, applicable across all projects and contexts.

### Standards Documents

**Format:** `standards-##-name.md`

**Rules:**
- Two-digit numbering
- Phase or topic-specific standards
- Apply during specific SDLC phases

**Examples:**
```
standards-01-spec.md
standards-04-task.md
standards-07-documentation.md
```

**Location:** `{product}-docs/standards/development/`

**Why:** Standards docs define phase-specific requirements (spec writing, task breakdown, etc.).

### Technology Guidelines

**Format:** `tech-##-technology-name.md` or `tech-technology-name.md`

**Rules:**
- Optional numbering
- Technology-specific conventions
- Framework and tool guidelines

**Examples:**
```
tech-01-terraform.md
tech-02-aws.md
tech-03-react-router.md
tech-git-submodules.md
```

**Location:** `{product}-docs/standards/tech/`

**Why:** Technology standards are specific to tools and frameworks, separate from general process standards.

### Status Tracking

**Primary Status File:**
- **Name:** `status.md`
- **Location:** `{module}/docs/specs/`
- **Purpose:** Track active and completed specs for the module

**Historical Archive:**
- **Name:** `status-archive.md`
- **Location:** `{module}/docs/specs/`
- **Purpose:** Preserve historical specs that moved to other modules or became obsolete

## Markdown Format Standards

*Consolidated from process-02-project.md*

**Core Principles:**
- Use Markdown (`.md`) for all documentation in this project
- Include practical examples with shell commands
- Explain commands with glob patterns and output flags
- Provide clear usage instructions

**Formatting Guidelines:**
- Use code fences with language identifiers for syntax highlighting
- Include command examples in bash code blocks
- Show expected output when helpful
- Use tables for structured comparisons
- Include links to related documentation

**Example:**
~~~markdown
## Running Tests

Execute the test suite with coverage:

```bash
npm test -- --coverage
```

Expected output:
```
Test Suites: 12 passed, 12 total
Tests:       48 passed, 48 total
Coverage:    85.3% statements
```
~~~

## Documentation Paths

*From process-04-operational.md*

**Rule:** All internal file paths must be relative to project root.

**Why:** Portability across different environments and developer setups.

**Correct:**
```
{product}-webapp/docs/specs/WEBAPP-001.md
{product}-docs/standards/development/standards-01-spec.md
```

**Incorrect:**
```
/home/user/projects/{product}/webapp/docs/...  (absolute path)
../../../docs/specs/...  (too many relative jumps)
```

**Exception:** Command line examples may use `./` for current directory when demonstrating commands.

## Documentation Lifecycle

*From standards-01-spec.md*

Documentation follows a natural lifecycle from planning to operations:

### Phase 1: Research/Planning
- Create research docs using `YYYYMMDD-research-*` format
- Document findings, analysis, and recommendations
- No spec required yet

### Phase 2: Specification
- Create spec using `MODULENAME-###.md` format
- Include Technical Approach section with design details
- Reference research docs as needed

### Phase 3: In Progress
- Update spec with implementation details as you work
- Keep Technical Approach section current
- Document decisions and changes

### Phase 4: Completed
- Mark spec as ✅ Completed
- Migrate documentation to permanent locations:
  - **Architecture decisions** → `{product}-docs/product/architecture/`
  - **Technical standards** → `{product}-docs/standards/tech/`
  - **Module implementation** → `{module}/docs/`
  - **Operational procedures** → `{module}/docs/runbooks/`

### Migration Checklist

When marking a spec as ✅ Completed, ask:
- [ ] Are there architecture decisions that apply project-wide? → Create/update architecture doc
- [ ] Are there reusable patterns/standards? → Create/update tech standard doc
- [ ] Are there module-specific implementations? → Update module docs
- [ ] Are there operational procedures? → Update runbooks
- [ ] Should research docs be archived or kept active?

## Documentation Requirements by Phase

### Requirements Phase

**Documents needed:**
- User stories following standards-02-user-story.md format
- Acceptance criteria in EARS format (Event-Action-Result-State)
- Product requirements in `{product}-docs/product/prd/`

**Example:**
```markdown
**User Story**: As a grid analyst, I want to view duck curve patterns so that I can identify solar integration challenges.

**Acceptance Criteria**:
- WHEN I navigate to Duck Days THEN I SHALL see a gallery of duck curve visualizations
- WHEN I select a balancing authority THEN I SHALL see its historical duck curve patterns
- IF no data is available THEN I SHALL see a clear message indicating data unavailability
```

### Design Phase

**Documents needed:**
- Design documents following standards-03-design.md
- Technical approach section in spec
- UI/UX mockups or wireframes (if applicable)

**Location:** `{module}/docs/` or within spec Technical Approach section

### Architecture Phase

**Documents needed:**
- Architecture documents following standards-06-architecture.md
- ADRs for significant decisions (standards-05-adr.md)
- System diagrams and data flows

**Location:** `{product}-docs/product/architecture/` and `{product}-docs/product/adr/`

### Implementation Phase

**Documents needed:**
- Spec updates during development
- Code comments (only when needed for clarity)
- API documentation (inline or separate)

**Guidelines:**
- Keep spec Technical Approach current
- Document decisions as they're made
- Update acceptance criteria if requirements change
- Minimal code comments - prefer self-documenting code

### Completion Phase

**Documents needed:**
- Migration of docs to permanent locations
- Runbook updates if operational procedures added
- Status tracking updates
- Architecture/standards docs if reusable patterns emerged

**Required actions:**
- Update status.md with completion date
- Create/update architecture docs for project-wide patterns
- Create/update tech standards for reusable patterns
- Update module docs for implementation specifics

## Cross-Team Documentation

*From standards-01-spec.md*

### When Documentation Affects Multiple Teams

The documentation lifecycle ensures knowledge flows between teams without silos. When one team's implementation affects another team's work, documentation migration ensures everyone stays informed.

**Team Coordination Patterns:**

**Build → Deploy Dependencies:**
- Webapp team builds containers → DevOps team deploys them
- Data team builds pipelines → DevOps team schedules them
- Any team defines APIs → Other teams integrate them

**Documentation Flow Example - Container Strategy:**
1. **DevOps** documents container registry approach in infra spec
2. **After completion** → Architecture doc in `{product}-docs/product/architecture/`
3. **Webapp/Data teams** reference this when setting up their container builds
4. **Cross-reference**: Each team's container build workflows link back to architecture doc

### Coordination Checklist

When your spec affects other teams:
- [ ] Identify which teams are impacted by your changes
- [ ] Add "Cross-Team Impact" section to your spec
- [ ] Include affected teams in Documentation Deliverables
- [ ] Create GitHub issues in affected team repos linking to your spec
- [ ] Plan joint documentation review before marking task complete

### Documentation Deliverables

Each task should include:
```markdown
**Documentation Deliverables:**
- **During**: Update spec with implementation details
- **After**: [Module-specific docs as appropriate]
- **After - Cross-Team**: [If impacts other teams] Notify affected teams via GitHub issues
```

**By Role:**

**Full Stack Developer:**
- Component library docs (if reusable components created)
- API integration patterns (if new integrations)
- User workflow documentation (if new features)

**Data Engineer:**
- Data architecture docs (if new models)
- API documentation (if new endpoints)
- Performance benchmarks (if optimization work)

**DevOps Engineer:**
- Architecture docs (if new infrastructure patterns)
- Operational runbooks (if new deployment procedures)
- Technical standards (if reusable infrastructure patterns)

### Cross-Team Triggers

Coordinate documentation across teams when:
1. **API Changes**: Any team changing APIs must update central API docs
2. **Infrastructure Changes**: DevOps changes affecting others need architecture docs
3. **Shared Libraries**: Any team creating reusable code needs standards docs
4. **Security Patterns**: Security implementations need central documentation
5. **Performance Optimizations**: Significant optimizations need benchmarking docs

## Code Naming Conventions

*From process-02-project.md and tech-03-react-router.md*

**General Guidelines:**
- Use consistent naming patterns across the project
- Prefer descriptive names over abbreviated ones
- Follow language-specific conventions

**Language-Specific Standards:**

| Language/Context | Convention | Example |
|------------------|------------|---------|
| Files (general) | kebab-case | `user-authentication.ts` |
| React Components | PascalCase | `UserProfile.tsx` |
| Variables (JS/TS) | camelCase | `userName`, `isAuthenticated` |
| Constants | UPPER_SNAKE_CASE | `MAX_RETRIES`, `API_TIMEOUT` |
| Database Tables | snake_case | `user_preferences`, `cached_responses` |
| Database Columns | snake_case | `created_at`, `user_id` |
| CSS Classes | kebab-case | `.user-profile`, `.nav-button` |
| Environment Variables | UPPER_SNAKE_CASE | `DATABASE_URL`, `NODE_ENV` |

**See also:** [tech-03-react-router.md](../tech/tech-03-react-router.md) for React-specific conventions.

## Quality Standards

### "Done Means Done"

*From process-04-operational.md*

**Rule:** Documentation is not complete until the feature is deployed to production and validated.

**This means:**
- ❌ **Not Done**: Code merged to main branch
- ❌ **Not Done**: Local testing passed
- ❌ **Not Done**: Test environment deployed
- ✅ **Done**: Production deployment successful and validated

**For Documentation:**
- Update spec status to ✅ Completed only after production validation
- Ensure all promised documentation deliverables are complete
- Verify all links work and references are accurate
- Confirm documentation is discoverable by intended audience

### Documentation Testing

Before marking documentation complete:
- [ ] All links work (no 404s or broken references)
- [ ] Code examples are tested and work
- [ ] Commands produce expected output
- [ ] File paths are correct relative to project root
- [ ] Cross-references point to current locations
- [ ] Formatting renders correctly in Markdown viewers
- [ ] Technical accuracy verified by implementation

## Directory Structure

### Standard Module Documentation Layout

```
{module}/
├── docs/
│   ├── README.md              # Entry point, overview
│   ├── specs/
│   │   ├── status.md          # Current specs status
│   │   ├── status-archive.md  # Historical/moved specs
│   │   ├── {MODULE}-001.md    # Spec files
│   │   ├── {MODULE}-002.md
│   │   └── ...
│   ├── research/
│   │   ├── YYYYMMDD-research-*.md  # Research documents
│   │   └── ...
│   ├── architecture/          # Module-specific architecture (if complex)
│   │   └── ...
│   ├── runbooks/              # Operational procedures
│   │   └── ...
│   └── testing/               # Testing documentation
│       └── ...
```

### Project Documentation Layout

```
{product}-docs/
├── product/
│   ├── architecture/          # System architecture
│   │   ├── README.md
│   │   ├── 2025-10-01-product-arch-overview.md
│   │   └── ...
│   ├── adr/                   # Architecture Decision Records
│   │   ├── README.md
│   │   ├── adr-001-*.md
│   │   └── ...
│   ├── prd/                   # Product requirements
│   │   ├── features/
│   │   ├── personas/
│   │   └── requirements/
│   └── ...
└── standards/
    ├── development/           # Development standards
    │   ├── standards-01-spec.md
    │   ├── standards-07-documentation.md
    │   └── ...
    ├── process/               # Process standards
    │   ├── process-01-core.md
    │   └── ...
    ├── tech/                  # Technology standards
    │   ├── tech-01-terraform.md
    │   ├── tech-03-react-router.md
    │   └── ...
    └── security/              # Security standards
        └── ...
```

## Examples

### Example 1: Creating a Research Document

**Scenario:** You completed analysis of caching strategies for the webapp.

**Correct:**
```bash
# Create research doc with current date
touch {product}-webapp/docs/research/20251015-research-caching-strategy-evaluation.md
```

**File content:**
```markdown
# Caching Strategy Evaluation for {Product} Webapp

**Date**: 2025-10-15
**Author**: Development Team
**Status**: Completed

## Executive Summary
Evaluated Redis, in-memory, and database caching strategies...

[Rest of analysis]
```

### Example 2: Spec with Cross-Team Impact

**Scenario:** Webapp team creates new API client that data team needs to support.

**In WEBAPP-045 spec:**
```markdown
## Cross-Team Impact

**Affected Teams:** Data Engineering

**Impact:** This spec defines a new API client that requires corresponding endpoints in the compute service.

**Documentation Deliverables:**
- During: Update WEBAPP-045 with API client implementation
- After: Create API contract doc in {product}-docs/product/architecture/
- After - Cross-Team: Create DATA-023 issue in data repo for compute service implementation
```

### Example 3: Migrating Documentation After Completion

**Scenario:** WEBAPP-048 added reusable authentication patterns.

**Migration actions:**
```markdown
## Documentation Migration (Completion)

- [x] Created arch-018-authentication-flow.md in {product}-docs/product/architecture/
- [x] Created tech-05-authentication-patterns.md in {product}-docs/standards/tech/
- [x] Updated WEBAPP-048 status to ✅ Completed
- [x] Added links from other specs to new architecture doc
```

### Example 4: Before/After GRID Cleanup

**Before (incorrect):**
```markdown
## Dependencies
- GRID-013: EIA Data Ingestion Service
- GRID-014: Redis Caching Layer
```

**After (correct):**
```markdown
## Dependencies
- DATA-015: EIA Data Ingestion Service (in {product}-data module)
- See [2025-10-02-infra-arch-performance.md](../../{product}-docs/product/architecture/2025-10-02-infra-arch-performance.md) for caching architecture
```

## Related Standards

- **[standards-01-spec.md](./standards-01-spec.md)** - Spec writing and structure
- **[standards-02-user-story.md](./standards-02-user-story.md)** - User story format
- **[standards-03-design.md](./standards-03-design.md)** - Design document structure
- **[standards-04-task.md](./standards-04-task.md)** - Task breakdown standards
- **[standards-05-adr.md](./standards-05-adr.md)** - Architecture decision records
- **[standards-06-architecture.md](./standards-06-architecture.md)** - Architecture documentation
- **[process-02-project.md](../process/process-02-project.md)** - Project practices
- **[process-04-operational.md](../process/process-04-operational.md)** - Operational protocols

## Summary

This document consolidates documentation standards from across the {Product} project, providing:

1. **Clear file naming conventions** for all document types
2. **Research document standard** (YYYYMMDD-research-topic-kebab-case.md)
3. **Documentation lifecycle** from planning to completion
4. **Cross-team coordination** guidelines
5. **Quality requirements** ("done means done")
6. **Practical examples** for common scenarios

Following these standards ensures consistent, discoverable, and maintainable documentation across all {Product} modules.