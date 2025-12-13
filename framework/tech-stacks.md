# Tech Stack Options

APES supports two web framework stacks with shared microservices foundation.

## Stack 1: React Router 7 SSR

**Webapp**:
- React 18 + React Router 7 (server-side rendering)
- Express.js (SSR server via @react-router/express)
- Prisma (ORM for webapp schema)
- TailwindCSS (styling)
- shadcn/ui (component library)

**Data Services** (shared):
- Python + FastAPI
- SQLAlchemy (core, no ORM)
- PostgreSQL

**Infrastructure** (shared):
- Terraform
- AWS ECS Fargate
- Docker containers

**When to choose**:
- Prefer React ecosystem and component-based architecture
- Want rich component library (shadcn/ui)
- Team expertise in JavaScript/TypeScript
- Need fine-grained client-side interactivity
- Prefer explicit routing and data loading patterns

## Stack 2: Ruby on Rails 8

**Webapp**:
- Ruby on Rails 8
- Hotwire + Turbo (progressive enhancement)
- ActiveRecord (ORM for webapp schema)
- TailwindCSS or Rails asset pipeline

**Data Services** (shared):
- Python + FastAPI
- SQLAlchemy (core, no ORM)
- PostgreSQL

**Infrastructure** (shared):
- Terraform
- AWS ECS Fargate
- Docker containers

**When to choose**:
- Prefer full-stack framework with conventions
- Want rapid development with less configuration
- Server-rendered with progressive enhancement (Hotwire/Turbo)
- Team expertise in Ruby
- Prefer integrated approach (ORM, routing, views in one framework)

## Shared Components

**Both stacks use identical**:
- **Microservices architecture**: webapp + data + infra modules
- **Data services**: Python/FastAPI for analytics, computation, API
- **Database**: PostgreSQL
- **Infrastructure**: Terraform + AWS ECS Fargate
- **Deployment**: Docker containers
- **Structure**: Umbrella + git submodules

**Why Python data services in both**:
- Analytics and computation workloads
- Rich data science ecosystem
- Independent from webapp technology choice
- Team can specialize (webapp vs data)

## Making the Decision

**Document in ADR**:
- Stack choice = architecture decision
- Create ADR in umbrella project: `.apes/2-design/adr/YYYY-MM-DD-product-adr-web-framework-choice.md`
- Explain why chosen stack fits product requirements

**Consider**:
- Team skills and preferences
- Product requirements (interactive vs server-rendered)
- Development velocity needs
- Library ecosystem requirements
- Long-term maintenance

**No wrong choice**: Both stacks are production-ready and fully supported by APES standards.

## Tech Standards by Stack

**Common** (both):
- `tech-01-terraform.md`
- `tech-02-aws.md`
- `tech-docker.md`
- `tech-python-fastapi.md`
- `tech-sqlalchemy-core.md`
- `tech-postgresql.md`
- `tech-git-submodules.md`

**Stack 1** (React):
- `tech-03-react-router.md`
- `tech-express-ssr.md`
- `tech-prisma.md`
- `tech-tailwindcss.md`
- `tech-shadcn-ui.md`

**Stack 2** (Rails):
- `tech-rails.md`
- `tech-hotwire-turbo.md`
- `tech-activerecord.md`

All in `apes-framework/standards-apes/tech/`
