# APES Framework Meta-Documentation

**APES = AI-first Product Engineering, with Specs**

Opinionated microservices framework for spec-driven development with Claude Code.

## What is APES?

APES extends agent-os with umbrella architecture support, enabling multi-repo microservices development through:
- **Epic system** for cross-component features
- **Role-based context loading** (90% context reduction)
- **Runtime resource loading** (commands, agents)
- **SDD (Spec-Driven Development)** workflow

## Tech Stack Options

### Stack 1: React Router 7 SSR
- **Webapp**: React 18 + React Router 7 + Express.js + Prisma + TailwindCSS + shadcn/ui
- **Data**: Python + FastAPI + SQLAlchemy (core)
- **Infra**: Terraform + AWS ECS Fargate + Docker

### Stack 2: Ruby on Rails 8
- **Webapp**: Rails 8 + Hotwire + Turbo + ActiveRecord
- **Data**: Python + FastAPI + SQLAlchemy (core)
- **Infra**: Terraform + AWS ECS Fargate + Docker

**Shared**: Microservices architecture, PostgreSQL, umbrella + git submodules

## Skills-First Architecture

APES uses Claude Code Skills for context-aware knowledge delivery:

```
Roles = Perspective (what to care about, how to make tradeoffs)
Skills = Knowledge (technical patterns, domain expertise, workflows)
```

**How it works:**
- Roles are loaded explicitly via `/start-working [role]`
- Skills auto-activate based on conversation context
- No upfront standards loading required

**Framework Skills** (`apes-*`): Synced from `apes-framework/skills/` to projects
**Project Skills** (`[project]-*`): Stay local, never synced upstream

See [SKILLS.md](../SKILLS.md) for full inventory and documentation.

## Quick Navigation

**Framework Structure**:
- [agent-os-relationship.md](./agent-os-relationship.md) - Fork origin and evolution
- [runtime-integration.md](./runtime-integration.md) - Command/agent loading
- [tech-stacks.md](./tech-stacks.md) - Choosing React vs Rails
- [directory-structure.md](./directory-structure.md) - Project layout
- [generalization-principles.md](./generalization-principles.md) - Framework vs project
- [upstream-sync.md](./upstream-sync.md) - agent-os merge strategy
- [instantiation-guide.md](./instantiation-guide.md) - Create new APES project (coming soon)
- [SKILLS.md](../SKILLS.md) - Skills inventory and creation guide

**Standards** (`../standards-apes/`):
- Development: Spec, user story, task, ADR, architecture, documentation
- Process: Core principles, development workflow, roles
- Tech: Terraform, AWS, React Router, Rails, Python/FastAPI, Docker, PostgreSQL
- Security: Secrets management, authentication patterns

## For Architects

This framework meta-documentation is loaded automatically when you run `/start-working architect`.

**Your responsibilities**:
- Maintain fork relationship with agent-os
- Sync upstream improvements
- Ensure framework stays generalized
- Guide tech stack decisions
- Support new project instantiation

## Framework Principles

1. **Generalized** - No project-specific references (use `{project}` placeholders)
2. **Opinionated** - Microservices + Terraform + Containers (fixed)
3. **Choice** - Two web stacks (React Router vs Rails)
4. **SDD-first** - Spec-Driven Development workflow
5. **Reusable** - Instantiate for any microservices project
