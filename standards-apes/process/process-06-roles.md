# Developer Roles and Responsibilities

## Overview

The {Product} project uses a role-based development model where developers work only with the modules relevant to their responsibilities plus the documentation module. This approach:
- Reduces workspace complexity
- Improves focus and productivity
- Maintains clear boundaries between domains
- Ensures all team members have access to necessary documentation

## Setup Process

All developers follow the same initial process:
1. Clone the {product}-project repository (see main README)
2. Run `./scripts/setup-developer.sh [role]` with their role identifier
3. Work within their initialized modules

## Developer Roles

### Full Stack Developer
**Role Identifier:** `full-stack`
**Primary Modules:** `{product}-webapp`, `{product}-docs`

**Responsibilities:**
- React Router v7 application development
- UI/UX implementation with TailwindCSS and Radix UI
- API endpoint development and integration
- Database schema management with Prisma
- Frontend feature development and user interactions

**Key Documentation:**
- `{product}-docs/standards/tech/tech-03-react-router.md` - React Router v7 patterns
- `{product}-docs/standards/development/` - Coding standards and specifications
- `{product}-docs/product/prd/` - Product requirements and features
- `{product}-webapp/docs/specs/` - Technical implementation specifications

**Technologies:**
- TypeScript, React, React Router v7
- Prisma ORM, PostgreSQL
- TailwindCSS, Radix UI, Lucide icons
- Node.js, Express
- Vite, ESLint, Prettier

**Typical Tasks:**
- Implement user interfaces for data visualization
- Build API routes for data access
- Create interactive components for grid analytics
- Manage database schema changes
- Optimize frontend performance

### Data Engineer/Scientist
**Role Identifier:** `data-engineer`
**Primary Modules:** `{product}-data`, `{product}-docs`

**Responsibilities:**
- EIA data retrieval services and API integration
- Metrics computation pipelines for grid analytics
- Data quality validation and error handling
- Time-series data processing and aggregation
- Performance optimization of data operations

**Key Documentation:**
- `{product}-docs/standards/development/` - Development standards
- `{product}-docs/product/architecture/architecture.md` - System architecture
- `{product}-docs/product/prd/` - Data requirements and specifications
- `{product}-data/docs/specs/` - Data pipeline specifications

**Technologies:**
- Python, AsyncIO, FastAPI
- SQLAlchemy Core, Pandas, NumPy
- PostgreSQL/TimescaleDB
- EIA API, HTTP clients
- Docker containerization

**Typical Tasks:**
- Implement data retrieval from EIA APIs
- Build computation services for daily metrics
- Optimize database queries and indexing
- Create data validation and quality checks
- Monitor and troubleshoot data pipelines

### DevOps Engineer
**Role Identifier:** `devops`
**Primary Modules:** `{product}-infra`, `{product}-docs`

**Responsibilities:**
- AWS infrastructure management and automation
- Terraform configuration and state management
- CI/CD pipeline development and maintenance
- Container orchestration with ECS Fargate
- Monitoring, logging, and alerting systems

**Key Documentation:**
- `{product}-docs/standards/tech/tech-01-terraform.md` - Infrastructure as code standards
- `{product}-docs/standards/tech/tech-02-aws.md` - AWS service guidelines
- `{product}-docs/product/devops/` - Deployment and operations procedures
- `{product}-infra/docs/specs/` - Infrastructure specifications

**Technologies:**
- Terraform, AWS CLI
- AWS services (ECS, VPC, RDS, CloudWatch, ECR)
- CloudFlare Tunnel and DNS management
- Docker, GitHub Actions
- Monitoring and observability tools

**Typical Tasks:**
- Manage ECS Fargate service deployments
- Configure CloudFlare Tunnel routing
- Implement infrastructure monitoring
- Optimize resource usage and costs
- Maintain security and compliance standards

### Architect
**Role Identifier:** `architect`
**Primary Modules:** All modules (read access), `{product}-docs` (write access)

**Responsibilities:**
- System architecture design and evolution
- Cross-cutting technical decisions and consistency
- Architecture Decision Records (ADRs) creation and maintenance
- Technology stack evaluation and recommendations
- Framework design and generalization patterns
- Technical standards definition across all components

**Key Documentation:**
- `{product}-docs/product/architecture/` - Architecture documentation (all files)
- `{product}-docs/product/adr/` - Architecture Decision Records
- `{product}-docs/standards/tech/` - Technology standards across stack
- `apes-framework/framework/` - Framework meta-documentation
- Module `docs/specs/` and `docs/status.md` files - All modules
- All mission-lite.md files from component modules

**Technologies:**
- Cross-stack: Understanding of all technologies used (React Router, Python/FastAPI, Terraform, AWS)
- Architecture: Microservices patterns, API design, database design
- Infrastructure: Container orchestration, cloud architecture, cost optimization
- Framework: APES framework patterns, SDD workflow, umbrella architecture

**Typical Tasks:**
- Review and create ADRs for significant technical decisions
- Design cross-component integration patterns and APIs
- Ensure architectural consistency across modules
- Guide technical direction and technology choices
- Maintain framework documentation and standards
- Resolve technical conflicts and trade-offs
- Support teams with architectural guidance

**Note:** Architects have read access to all modules to understand the full system but focus documentation changes in the docs module. Code changes should be coordinated through the appropriate developer roles.

### Product Owner
**Role Identifier:** `product-owner`
**Primary Modules:** All modules (read-only for code)

**Responsibilities:**
- Product roadmap management and prioritization
- Feature requirement definition and refinement
- Stakeholder communication and status reporting
- Release planning and coordination
- User feedback integration and product iteration

**Key Documentation:**
- `{product}-docs/product/requirements/` - PRDs and feature requirements
- `{product}-docs/product/roadmap/` - Product roadmap and release planning
- All module `docs/status.md` files - Implementation progress tracking
- All module `docs/specs/` - Technical specifications for features
- `{product}-docs/product/architecture/` - System capabilities and limitations

**Activities:**
- Update product roadmap based on development progress
- Track feature completion across all modules
- Gather and document new product requirements
- Coordinate release planning with engineering teams
- Communicate progress to stakeholders
- Analyze user feedback and market requirements

**Access Guidelines:**
Product Owners have read access to all modules for comprehensive status assessment. However, code changes should be coordinated through the appropriate developer roles rather than direct modification. Submit change requests via GitHub issues or work with the relevant developer to implement updates.

## Cross-Role Collaboration

### Temporary Module Access
Occasionally, developers may need to reference another module:
```bash
# Temporarily add another module
git submodule update --init {product}-webapp

# After you're done, you can deinitialize if desired
git submodule deinit {product}-webapp
```

### Communication Patterns
- **Full Stack ↔ Data Engineer**: API contracts, data formats, performance requirements
- **DevOps ↔ All Developers**: Deployment requirements, environment configs, monitoring needs
- **Engineering Manager**: Cross-module coordination, technical decisions, process improvements
- **Product Owner**: Requirements clarification, feature prioritization, timeline coordination

## For LLM/AI Assistants

When an LLM is assigned a role, it should:

1. **Verify setup**: Ensure the correct modules are initialized for the role
2. **Read role documentation**: Review this file and understand responsibilities
3. **Check module status**: Review current progress in relevant `docs/status.md` files
4. **Review specifications**: Read technical specs in module `docs/specs/` directories
5. **Assess current state**: Provide a summary of module status and health
6. **Suggest next steps**: Recommend logical next actions based on role and current progress

### LLM Role-Specific Actions

**As full-stack:**
- Check webapp build status and test results
- Review UI components and identify missing features
- Assess API endpoint completeness
- Suggest frontend improvements or bug fixes

**As data-engineer:**
- Verify data pipeline health and recent runs
- Check computation accuracy and performance
- Review data quality metrics
- Suggest pipeline optimizations or new analytics

**As devops:**
- Monitor infrastructure health and costs
- Check deployment pipeline status
- Review resource utilization and scaling needs
- Suggest infrastructure improvements or optimizations

**As architect:**
- Review architectural decisions across all modules
- Identify inconsistencies or technical debt in design
- Assess cross-component integration patterns
- Suggest architectural improvements or ADR updates
- Ensure framework standards are followed

**As product-owner:**
- Track feature completion against roadmap
- Assess user-facing functionality readiness
- Review module status for release planning
- Suggest prioritization changes based on progress

## Best Practices

1. **Stay within your role's scope** - Focus on your assigned modules and responsibilities
2. **Always include {product}-docs** - Reference standards and requirements regularly
3. **Communicate dependencies early** - Flag cross-module needs to appropriate roles
4. **Update status regularly** - Keep your module's `docs/status.md` current
5. **Follow established patterns** - Reference existing code and documentation standards
6. **Seek clarification when needed** - Use GitHub issues for cross-team questions

This role-based approach ensures focused, efficient development while maintaining project coherence through clear communication channels and shared documentation standards.