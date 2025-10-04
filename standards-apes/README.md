# Development Standards

These documents provide universal development methodologies, documentation standards, and technology guidelines that can be applied across any software project.

## Quick Start - Essential Reading Order

1. **[standards/01-spec.md](standards/01-spec.md)** - Start here! Every feature needs a spec before work begins
2. **[process/01-core.md](process/01-core.md)** - Core development principles
3. **[process/03-development.md](process/03-development.md)** - Development workflow

## Standards Organization

### Process Documents (process/)
Core principles that apply throughout development:
- **[process/01-core](process/01-core.md)** - Fundamental development principles
- **[process/02-project](process/02-project.md)** - Project management guidelines
- **[process/03-development](process/03-development.md)** - Development workflow and practices
- **[process/04-operational](process/04-operational.md)** - Operational procedures
- **[process/05-coding](process/05-coding.md)** - Coding standards and practices

### Standards Documents (standards/)
Phase-specific standards for documentation and deliverables:
- **[standards/01-spec](standards/01-spec.md)** - Specification writing (START HERE for new work)
- **[standards/02-user-story](standards/02-user-story.md)** - User story format and acceptance criteria
- **[standards/03-design](standards/03-design.md)** - Technical design documentation
- **[standards/04-task](standards/04-task.md)** - Task breakdown and tracking
- **[standards/05-adr](standards/05-adr.md)** - Architecture Decision Records format
- **[standards/06-architecture](standards/06-architecture.md)** - Architecture documentation

### Technology Guidelines (tech/)
Technology-specific implementation guidelines:
- **[tech/01-terraform](tech/01-terraform.md)** - Terraform best practices and patterns
- **[tech/02-aws](tech/02-aws.md)** - AWS general guidelines and best practices

## Key Principles

1. **Specification-driven development** - Always create a spec first (see standards/01-spec.md)
2. **Feature branch workflow** - All development occurs on feature branches with mandatory PR process
3. **User-focused requirements** - Use the user story format and EARS acceptance criteria
4. **Document architectural decisions** - Record important choices as ADRs
5. **Progressive documentation** - Start with specs, migrate reusable patterns to shared documentation
6. **"Done means done"** - Features complete only after production deployment and validation

## Standards vs Project Documentation

- **Standards** (this directory): Universal methodologies that work across any project
- **Project docs** (`../product/`): {Product}-specific implementation details

This separation allows these standards to be extracted and reused in other projects while keeping project-specific details contained.