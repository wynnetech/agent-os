# Directory Structure

Standard APES project layouts for framework and umbrella projects.

## Framework Structure

```
apes-framework/
├── framework/                      # Meta-documentation (this directory)
│   ├── README.md
│   ├── agent-os-relationship.md
│   ├── runtime-integration.md
│   ├── tech-stacks.md
│   ├── directory-structure.md
│   ├── generalization-principles.md
│   ├── upstream-sync.md
│   └── instantiation-guide.md
├── standards-apes/                 # Tech standards
│   ├── development/
│   │   ├── standards-01-spec.md
│   │   ├── standards-02-user-story.md
│   │   ├── standards-04-task.md
│   │   ├── standards-05-adr.md
│   │   ├── standards-06-architecture.md
│   │   ├── standards-07-documentation.md
│   │   ├── container-deployment.md
│   │   ├── container-publishing-checklist.md
│   │   └── naming-examples.md
│   ├── process/
│   │   ├── process-01-core.md
│   │   ├── process-02-project.md
│   │   ├── process-03-development.md
│   │   ├── process-04-operational.md
│   │   ├── process-05-coding.md
│   │   └── process-06-roles.md
│   ├── tech/
│   │   ├── tech-01-terraform.md
│   │   ├── tech-02-aws.md
│   │   ├── tech-03-react-router.md
│   │   └── tech-git-submodules.md
│   ├── security/
│   │   └── secrets-management.md
│   └── standards-lite.md
├── commands/                       # Slash commands
│   ├── create-spec.md
│   ├── create-epic.md
│   ├── create-tasks.md
│   ├── execute-tasks.md
│   ├── analyze-product.md
│   ├── analyze-umbrella-product.md
│   └── plan-product.md
├── claude-code/
│   └── agents/                     # Reusable agents
│       ├── project-manager.md
│       ├── git-workflow.md
│       ├── file-creator.md
│       ├── test-runner.md
│       ├── context-fetcher.md
│       └── date-checker.md
├── instructions/
│   └── core/                       # Workflow instructions
│       ├── create-spec.md
│       ├── create-epic.md
│       ├── create-tasks.md
│       ├── execute-tasks.md
│       └── ...
├── roles.yml
├── README.md
└── CHANGELOG.md
```

## Umbrella Project Structure

```
{project}/                          # e.g., gridpulse-project
├── .apes/                          # Product-specific data
│   ├── product/
│   │   ├── mission-lite.md
│   │   ├── mission.md
│   │   ├── roadmap.md
│   │   └── features-strategic.md
│   └── epics/                      # Cross-component features
│       ├── YYYY-MM-DD-epic-name/
│       │   ├── epic.md
│       │   └── tasks.md
│       └── ...
├── .claude/
│   ├── settings.json               # additionalDirectories config
│   ├── settings.local.json         # Local overrides
│   ├── commands/                   # Project-specific commands
│   │   ├── start-working.md
│   │   └── infra-cost-analysis.md
│   └── agents/                     # Symlinks to framework agents
│       ├── project-manager.md -> ../../apes-framework/claude-code/agents/project-manager.md
│       └── ...
├── docs/
│   ├── architecture/               # Project architecture
│   │   ├── README.md
│   │   ├── YYYY-MM-DD-product-arch-overview.md
│   │   └── ...
│   ├── adr/                        # Architecture Decision Records
│   │   ├── README.md
│   │   ├── YYYY-MM-DD-product-adr-tech-stack.md
│   │   └── ...
│   └── README.md
├── scripts/
│   └── setup-developer.sh          # Initializes submodules + symlinks
├── apes-framework/                 # Git submodule
├── {project}-webapp/               # Git submodule
├── {project}-data/                 # Git submodule
├── {project}-infra/                # Git submodule
├── .gitmodules
└── README.md
```

## Module Structure (Webapp Example)

```
{project}-webapp/                   # e.g., gridpulse-webapp
├── .apes/
│   ├── product/
│   │   └── mission-lite.md         # Component mission
│   └── specs/                      # Component specs
│       ├── status.md
│       ├── status-archive.md
│       ├── WEBAPP-001.md
│       ├── WEBAPP-002.md
│       └── ...
├── src/                            # Application code
│   ├── components/
│   ├── routes/
│   ├── lib/
│   └── ...
├── docs/
│   ├── architecture/               # Module architecture (if complex)
│   ├── research/                   # Research documents
│   └── runbooks/                   # Operational procedures
├── database/
│   ├── migrations/
│   └── seed/
├── package.json
├── Dockerfile
└── README.md
```

## Module Structure (Data Example)

```
{project}-data/                     # e.g., gridpulse-data
├── .apes/
│   ├── product/
│   │   └── mission-lite.md
│   └── specs/
│       ├── status.md
│       ├── DATA-001.md
│       └── ...
├── src/
│   ├── retrieval/                  # Data ingestion service
│   ├── computation/                # Analytics service
│   ├── api/                        # FastAPI endpoints
│   └── shared/
├── docs/
│   ├── api/                        # API documentation
│   └── research/
├── requirements.txt
├── Dockerfile
└── README.md
```

## Module Structure (Infra Example)

```
{project}-infra/                    # e.g., gridpulse-infra
├── .apes/
│   ├── product/
│   │   └── mission-lite.md
│   └── specs/
│       ├── status.md
│       ├── INFRA-001.md
│       └── ...
├── modules/                        # Terraform modules
│   ├── vpc/
│   ├── ecs/
│   ├── monitoring/
│   └── ...
├── environments/
│   ├── prod/
│   │   └── terraform.tfvars
│   └── test/
│       └── terraform.tfvars
├── docs/
│   ├── architecture/
│   ├── runbooks/
│   └── research/
├── scripts/
│   └── setup-state.sh
├── main.tf
├── variables.tf
├── outputs.tf
└── README.md
```

## Key Patterns

**`.apes/` directories**:
- Umbrella: Product-wide data + epics
- Modules: Component mission + specs

**Specs organization**:
- Umbrella epics: `.apes/epics/YYYY-MM-DD-epic-name/`
- Module specs: `{module}/.apes/specs/{MODULE}-NNN.md`

**Documentation**:
- Framework meta: `apes-framework/framework/`
- Standards: `apes-framework/standards-apes/`
- Product arch: `{umbrella}/.apes/2-design/architecture/`
- Product ADRs: `{umbrella}/.apes/2-design/adr/`
- Module docs: `{module}/docs/`

**Runtime resources**:
- Commands: `apes-framework/commands/` + `.claude/commands/`
- Agents: Framework → symlinks in `.claude/agents/`
