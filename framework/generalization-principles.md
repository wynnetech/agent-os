# Generalization Principles

What belongs in the framework vs umbrella projects, and how to keep the framework reusable.

## Core Principle

**apes-framework = Pure & Generalized**

No project-specific references. The framework should work for any microservices project using APES patterns.

## Framework Contains

**Process & Methodology**:
- SDD (Spec-Driven Development) workflow
- Epic/Spec/Task hierarchy
- Role-based context loading
- Git submodule workflows

**Architecture Patterns**:
- Microservices structure (webapp + data + infra)
- Umbrella + component organization
- Epic system for cross-component features
- Schema separation patterns

**Tech Standards** (HOW to use tech):
- Terraform patterns
- AWS deployment patterns
- Docker containerization
- Python/FastAPI API structure
- React Router SSR patterns
- Rails conventions
- PostgreSQL schema design
- Git submodule management

**Workflow Tools**:
- Commands (`/create-spec`, `/create-epic`, etc.)
- Agents (project-manager, git-workflow, etc.)
- Instructions (step-by-step workflows)

## Umbrella Project Contains

**Product-Specific Data**:
- `.apes/product/` - Mission, roadmap, features
- `.apes/epics/` - Cross-component features for THIS product
- Domain logic and business rules

**Architecture Decisions** (WHY choices made):
- ADRs explaining tech stack selection
- ADRs documenting architecture patterns
- Project-specific design decisions

**Project Commands**:
- `.claude/commands/` - Overrides or additions to framework commands
- Example: `infra-cost-analysis.md` specific to GridPulse AWS setup

**Module Implementations**:
- `{project}-webapp/` - Actual webapp code
- `{project}-data/` - Actual data services
- `{project}-infra/` - Actual infrastructure

## Placeholder Usage

**In framework files, use**:
- `{product}` for product name (preferred going forward)
- `{Product}` for capitalized product name
- `{product}-webapp` for webapp module
- `{product}-data` for data module
- `{product}-infra` for infra module
- `{MODULE}-NNN` for spec IDs in examples

**Note**: Some existing docs use `{project}` - migrate to `{product}` over time for clarity.

**Example**:
```markdown
# Bad (product-specific)
Read gridpulse-webapp/.apes/product/mission-lite.md

# Good (generalized)
Read {product}-webapp/.apes/product/mission-lite.md
```

**Add note where helpful**:
> Examples use `{product}` placeholder - replace with your product name

## Example Marking

**When showing real implementations**:

```markdown
## Example: GridPulse Implementation

The GridPulse project chose React Router 7 for SSR requirements...
[example showing real code/config]
```

Mark clearly as "Example:" so users understand it's illustrative, not prescriptive.

## Tech Standards Format

**HOW, not WHY**:

```markdown
# tech-react-router.md

## Route Definition
[Code example with {project} placeholders]

## Data Loading
[Code example with generic component names]
```

**WHY goes in umbrella ADRs**:

```markdown
# .apes/2-design/adr/YYYY-MM-DD-product-adr-react-router-choice.md

Context: We needed SSR + client routing...
Decision: React Router 7...
Consequences: ...
```

## What Stays Generalized

**Architecture patterns** (not implementations):
- Microservices structure ✅
- Schema separation ✅
- Epic coordination ✅
- Role-based loading ✅

**Tech choices** (with options):
- Web framework: React Router | Rails ✅
- Data services: Python/FastAPI ✅ (fixed)
- Infrastructure: Terraform + AWS ✅ (fixed)

**Workflows** (methodology):
- Spec creation process ✅
- Task breakdown ✅
- Epic planning ✅
- Git workflows ✅

## What Moves to Umbrella

**Domain-specific logic** ❌:
- Grid data processing
- EIA-930 API integration
- Duck curve algorithms
- Balancing authority lookup

**Product decisions** ❌:
- Why we chose React over Rails
- Why we chose ECS over Kubernetes
- Why we use Supabase
- Cost optimization targets

**Project tools** ❌:
- Cost analysis commands
- Project-specific agents
- Deployment scripts with hardcoded values

## Refactoring Check

When adding/updating framework files, ask:

1. **Is this reusable** for other microservices projects?
2. **Does it reference a specific product** (GridPulse, etc.)?
3. **Is it a HOW** (standard) or WHY (decision)?
4. **Could another project** use this without modification?

If answers are: Yes, No, HOW, Yes → Framework ✅
If answers include: No, Yes, WHY → Umbrella ❌

## Instantiation Model

```
APES Framework (generalized)
    ↓
+ Tech Stack Choice (React vs Rails ADR)
    ↓
+ Domain Logic (product-specific code)
    ↓
= Specific Product Implementation
```

**Framework provides**: Structure, patterns, standards
**Product provides**: Decisions, domain logic, implementations
