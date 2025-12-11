# APES Development Standards (Lite)

Quick reference for APES development standards. Load full standards JIT as needed.

## Core Principles

1. **Specification-driven development** - Always create a spec first
2. **Feature branch workflow** - All development on feature branches with PR process
3. **User-focused requirements** - Use user story format with EARS acceptance criteria
4. **Document architectural decisions** - Record important choices as ADRs
5. **"Done means done"** - Features complete after production deployment and validation

## Essential Standards

- **Specs** - Every feature needs a spec before work begins (JIT: `standards-apes/development/standards-01-spec.md`)
- **User Stories** - Format and acceptance criteria (JIT: `standards-apes/development/standards-02-user-story.md`)
- **Tasks** - Breakdown and tracking (JIT: `standards-apes/development/standards-04-task.md`)
- **ADRs** - Architecture Decision Records (JIT: `standards-apes/development/standards-05-adr.md`)

## Technology Stack

Technical patterns are delivered via **Skills** that auto-activate based on context:

- **React Router** - `apes-react-router` Skill (activates when editing routes/loaders)
- **Terraform** - `apes-terraform` Skill (activates when editing .tf files)
- **AWS** - `apes-aws` Skill (activates when discussing infrastructure)
- **FastAPI** - `apes-fastapi` Skill (activates when editing Python APIs)
- **Git Submodules** - `apes-git-workflow` Skill (activates when committing)

Use `show skills` to see which Skills are active.

## Process Workflows

- **Core Principles** - Fundamental development (JIT: `standards-apes/process/process-01-core.md`)
- **Development Workflow** - Standard practices (JIT: `standards-apes/process/process-03-development.md`)
- **Coding Standards** - Code quality (JIT: `standards-apes/process/process-05-coding.md`)
- **Roles** - Team responsibilities (JIT: `standards-apes/process/process-06-roles.md`)

## Standards vs Product Documentation

- **Standards** (`apes-framework/standards-apes/`): Universal methodologies across any product
- **Product** (`.apes/product/`): Product-specific implementation details

Full standards README: `apes-framework/standards-apes/README.md`
