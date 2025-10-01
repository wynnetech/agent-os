# GridPulse Development Standards (Lite)

Quick reference for GridPulse development standards. Load full standards JIT as needed.

## Core Principles

1. **Specification-driven development** - Always create a spec first
2. **Feature branch workflow** - All development on feature branches with PR process
3. **User-focused requirements** - Use user story format with EARS acceptance criteria
4. **Document architectural decisions** - Record important choices as ADRs
5. **"Done means done"** - Features complete after production deployment and validation

## Essential Standards

- **Specs** - Every feature needs a spec before work begins (JIT: `standards-gridpulse/development/standards-01-spec.md`)
- **User Stories** - Format and acceptance criteria (JIT: `standards-gridpulse/development/standards-02-user-story.md`)
- **Tasks** - Breakdown and tracking (JIT: `standards-gridpulse/development/standards-04-task.md`)
- **ADRs** - Architecture Decision Records (JIT: `standards-gridpulse/development/standards-05-adr.md`)

## Technology Stack

- **React Router** - Frontend routing (JIT: `standards-gridpulse/tech/tech-03-react-router.md`)
- **Terraform** - Infrastructure as code (JIT: `standards-gridpulse/tech/tech-01-terraform.md`)
- **AWS** - Cloud infrastructure (JIT: `standards-gridpulse/tech/tech-02-aws.md`)
- **Git Submodules** - Multi-repo management (JIT: `standards-gridpulse/tech/tech-git-submodules.md`)

## Process Workflows

- **Core Principles** - Fundamental development (JIT: `standards-gridpulse/process/process-01-core.md`)
- **Development Workflow** - Standard practices (JIT: `standards-gridpulse/process/process-03-development.md`)
- **Coding Standards** - Code quality (JIT: `standards-gridpulse/process/process-05-coding.md`)
- **Roles** - Team responsibilities (JIT: `standards-gridpulse/process/process-06-roles.md`)

## Standards vs Project Documentation

- **Standards** (`agent-os/standards-gridpulse/`): Universal methodologies across any project
- **Product** (`.agent-os/product/`): GridPulse-specific implementation details

Full standards README: `agent-os/standards-gridpulse/README.md`
