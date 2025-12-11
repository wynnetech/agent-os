---
description: APES framework onboarding and education. Use when someone asks "what is APES", "how does APES work", "explain APES", "APES files", "bootstrap new project", "create APES project", or wants to understand the framework structure.
---

**IMPORTANT: When this Skill is activated, you MUST begin your response with exactly:**
```
📚 Using skill: apes-onboarding
```

# APES Framework Onboarding

**APES = AI-first Product Engineering, with Specs**

APES accelerates the product development and build process using AI at every step of the process. From a technical perspective, APES is an opinionated product engineering methodology and microservices architecture for spec-driven development with Claude Code.

## What is APES?

APES provides:
- **Spec-Driven Development (SDD)** - No code without a spec first
- **Role-Based Context Loading** - 90% context reduction via targeted loading
- **Skills-First Architecture** - Technical knowledge auto-activates when needed
- **Umbrella + Submodules** - Multi-repo microservices in one workspace

### Core Principles

1. **Spec First** - Every feature needs a spec before implementation
2. **Roles = Perspective** - Roles define what you care about, not technical details
3. **Skills = Knowledge** - Technical patterns activate based on context
4. **Opinionated** - Fixed choices (Terraform, containers, microservices) reduce decisions

## APES File Structure

```
your-project/                    # Umbrella repo
├── .apes/                       # Project-level APES config
│   ├── product/
│   │   ├── mission.md          # Full product mission
│   │   ├── mission-lite.md     # Condensed mission (loaded by roles)
│   │   └── roadmap.md          # Product roadmap
│   ├── epics/                   # Cross-component features
│   │   └── YYYY-MM-DD-epic-name/
│   │       └── epic.md
│   ├── specs/                   # Specifications
│   │   └── YYYY-MM-DD-spec-name/
│   │       ├── spec.md
│   │       └── spec-lite.md
│   └── roles/
│       └── boundaries.yml       # Role file/decision boundaries
│
├── .claude/                     # Claude Code config
│   ├── commands/                # Slash commands
│   │   └── start-working.md    # Role loading command
│   └── skills/                  # Skills (synced + project-specific)
│       ├── apes-*/             # Framework Skills (synced)
│       └── [project]-*/        # Project Skills (local only)
│
├── apes-framework/              # Framework submodule
│   ├── skills/                  # Source for apes-* Skills
│   ├── standards-apes/
│   │   ├── process/
│   │   │   └── role-guidance/  # Role identity files
│   │   └── tech/               # Tech standards (legacy, moving to Skills)
│   └── framework/
│       └── README.md           # Framework documentation
│
├── [project]-webapp/            # Web application submodule
├── [project]-data/              # Data services submodule
├── [project]-infra/             # Infrastructure submodule
│
├── docs/
│   ├── adr/                    # Architecture Decision Records
│   └── architecture/           # Architecture documentation
│
└── scripts/
    ├── setup-developer.sh      # Role-based setup
    ├── git-safety-check.sh     # Submodule safety
    └── git-sync-submodule.sh   # Commit workflow
```

## Roles

APES defines 5 roles, each with a specific perspective:

| Role | Focus | Primary Module |
|------|-------|----------------|
| **architect** | System-wide design, ADRs, cross-cutting concerns | All |
| **devops** | Infrastructure, deployment, monitoring, costs | [project]-infra |
| **full-stack** | Web UI, frontend, user experience | [project]-webapp |
| **data-engineer** | Data pipelines, APIs, analytics | [project]-data |
| **product-owner** | Roadmap, priorities, acceptance criteria | All (read-focused) |

**Start a role:** `/start-working [role]`

## Skills

Skills provide context-aware technical knowledge:

### Framework Skills (apes-*)
Synced from `apes-framework/skills/` to `.claude/skills/`:

| Skill | Activates On |
|-------|-------------|
| `apes-terraform` | `.tf` files, infrastructure |
| `apes-aws` | AWS services, costs |
| `apes-react-router` | React Router, `.tsx` files |
| `apes-fastapi` | FastAPI, Python APIs |
| `apes-spec` | Spec writing, "create spec" |
| `apes-git-workflow` | Git commits, submodules |
| `apes-sync` | "sync skills", framework sync |
| `apes-onboarding` | "what is APES", onboarding |

### Project Skills ([project]-*)
Stay local, never synced upstream:
- Domain knowledge specific to your project
- Project-specific patterns and quirks

**Debug Skills:** Say `show skills` to see what's active.

## What apes-sync Syncs

The `apes-sync` Skill manages synchronization between framework and project:

**Synced (framework → project):**
- All `apes-framework/skills/apes-*` → `.claude/skills/apes-*`

**NOT synced (stays local):**
- `.claude/skills/[project]-*` (project-specific Skills)
- `.apes/roles/boundaries.yml` (project-specific boundaries)
- `.apes/product/` (project mission, roadmap)
- `.apes/epics/` and `.apes/specs/` (project work)

## Bootstrapping a New APES Project

### Step 1: Create Umbrella Repo
```bash
mkdir my-project && cd my-project
git init
```

### Step 2: Add apes-framework Submodule
```bash
git submodule add https://github.com/your-org/apes-framework.git apes-framework
```

### Step 3: Create Initial Structure
```bash
# Create directories
mkdir -p .apes/product .apes/epics .apes/specs .apes/roles
mkdir -p .claude/commands .claude/skills
mkdir -p docs/adr docs/architecture
mkdir -p scripts

# Copy setup script
cp apes-framework/scripts/setup-developer.sh scripts/
```

### Step 4: Bootstrap Skills (Manual First Time)
```bash
# Copy apes-sync Skill first (enables future syncing)
cp -r apes-framework/skills/apes-sync .claude/skills/

# Copy remaining framework Skills
cp -r apes-framework/skills/apes-* .claude/skills/
```

### Step 5: Create Project Config Files

**`.apes/product/mission-lite.md`:**
```markdown
# [Project Name]
One-line description of what this project does.

## Core Value
Why this project exists.
```

**`.apes/roles/boundaries.yml`:**
```yaml
roles:
  devops:
    file_access:
      write:
        - "[project]-infra/**"
      read_only:
        - "docs/**"
  # ... other roles
```

**`.claude/commands/start-working.md`:**
Copy from apes-framework and customize module names.

### Step 6: Add Component Submodules
```bash
git submodule add https://github.com/your-org/my-project-webapp.git
git submodule add https://github.com/your-org/my-project-data.git
git submodule add https://github.com/your-org/my-project-infra.git
```

### Step 7: Initial Commit
```bash
git add .
git commit -m "chore: Bootstrap APES project structure"
```

## Knowledge Check

Test your APES understanding:

### Basics
- [ ] Can you explain the difference between Roles and Skills?
- [ ] Do you know how to start a role session?
- [ ] Do you know where specs live?

### File Locations
- [ ] Where is the product roadmap?
- [ ] Where are role boundaries defined?
- [ ] Where do framework Skills come from?

### Workflow
- [ ] What must exist before you write code?
- [ ] How do you sync Skills from the framework?
- [ ] How do you commit changes in a submodule?

### Answers
<details>
<summary>Click to reveal</summary>

**Roles vs Skills:**
- Roles = Perspective (what to care about) - loaded via `/start-working`
- Skills = Knowledge (technical patterns) - auto-activate on context

**Start a role:** `/start-working [role]`

**Specs location:** `.apes/specs/YYYY-MM-DD-spec-name/`

**Roadmap:** `.apes/product/roadmap.md`

**Role boundaries:** `.apes/roles/boundaries.yml`

**Framework Skills source:** `apes-framework/skills/`

**Before code:** A spec must exist

**Sync Skills:** Say "sync skills from framework" or run `setup-developer.sh`

**Commit submodule:** `./scripts/git-sync-submodule.sh <submodule> "message"`
</details>

## Quick Reference

| Task | Command/Location |
|------|------------------|
| Start role session | `/start-working [role]` |
| See active Skills | `show skills` |
| Sync framework Skills | "sync skills from framework" |
| Create a spec | Ask to "create spec for [feature]" |
| Commit submodule changes | `./scripts/git-sync-submodule.sh` |
| Check git safety | `./scripts/git-safety-check.sh --fix` |

## References

- [Framework README](apes-framework/framework/README.md)
- [Skills Inventory](apes-framework/SKILLS.md)
- [Standards Lite](apes-framework/standards-apes/standards-lite.md)
