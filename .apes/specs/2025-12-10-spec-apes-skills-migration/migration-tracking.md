# APES Skills Migration - Tracking Document

**Spec:** [spec.md](./spec.md)
**Started:** 2025-12-10
**Status:** ✅ Complete

## Migration Summary

Successfully migrated APES from heavy role-based guidance to Skills-first architecture.

### Key Metrics

| Metric | Before | After | Change |
|--------|--------|-------|--------|
| Role guidance lines | ~430 total | ~338 total | -21% |
| Upfront context load | ~3,000 lines | ~350-1,000 lines | -70-88% |
| Technical patterns in roles | Embedded | Extracted to Skills | Cleaner separation |

## Skills Created

### Framework Skills (synced via apes-framework)

| Skill | Status | Description |
|-------|--------|-------------|
| `apes-terraform` | ✅ Complete | Terraform IaC patterns, Makefile workflow |
| `apes-aws` | ✅ Complete | AWS infrastructure best practices |
| `apes-react-router` | ✅ Complete | React Router v7 patterns, Prisma, shadcn/ui |
| `apes-fastapi` | ✅ Complete | Python FastAPI patterns, SQLAlchemy Core |
| `apes-spec` | ✅ Complete | Spec writing standards, EARS format |
| `apes-sync` | ✅ Complete | Framework sync commands |
| `apes-git-workflow` | ✅ Complete | Git submodule workflow |

### Project Skills (local only)

| Skill | Status | Description |
|-------|--------|-------------|
| `gridpulse-eia930` | ✅ Complete | EIA-930 domain knowledge, duck curves |
| `gridpulse-cost-optimization` | ✅ Complete | Cost patterns, $40/month target |

### Utility Skills

| Skill | Status | Description |
|-------|--------|-------------|
| `debug-skills` | ✅ Complete | Shows active Skills ("show skills") |

## Roles Thinned

| Role | Before | After | Removed Content |
|------|--------|-------|-----------------|
| architect | 104 lines | 78 lines | Git workflow, detailed process |
| devops | 98 lines | 65 lines | Git workflow, Terraform ops, secrets |
| full-stack | 81 lines | 65 lines | Git workflow |
| data-engineer | 81 lines | 65 lines | Git workflow |
| product-owner | 66 lines | 65 lines | Minor cleanup |

## Infrastructure Changes

| File | Change |
|------|--------|
| `.apes/roles/boundaries.yml` | Created - role file/decision boundaries |
| `.claude/commands/start-working.md` | Updated - loads boundaries, documents Skills |
| `scripts/setup-developer.sh` | Updated - syncs Skills on setup |
| `apes-framework/SKILLS.md` | Created - Skills inventory |
| `apes-framework/framework/README.md` | Updated - Skills architecture section |

## Decisions Made

### CLAUDE.md Rules - Rejected

Evaluated using CLAUDE.md for universal rules. Rejected because:
- Skills provide context-specific activation (more efficient)
- Few truly "universal" rules exist that aren't already in Skills
- Documented in spec Out of Scope section

### Skills Announcement Workaround

Claude Code doesn't have built-in Skill activation logging. Workaround:
- Added `debug-skills` Skill activated by "show skills"
- Each Skill has self-announcement instruction (not always followed)
- Limitation documented

## Validation Results

| Check | Result |
|-------|--------|
| Skills activate on context | ✅ Working |
| Skills compose with roles | ✅ Working |
| Thin roles maintain quality | ✅ Equivalent |
| setup-developer.sh syncs Skills | ✅ Working |
| "show skills" debug mode | ✅ Working |

## Phase Completion

| Phase | Description | Status |
|-------|-------------|--------|
| 1 | Validation (apes-terraform) | ✅ Complete |
| 2 | Sync Mechanism (apes-sync) | ✅ Complete |
| 3 | Tech Skills (aws, react-router, fastapi) | ✅ Complete |
| 4 | Workflow Skills (apes-spec) | ✅ Complete |
| 5 | Project Skills (eia930, cost-optimization) | ✅ Complete |
| 6 | Role Refactor | ✅ Complete |
| 7 | Documentation | ✅ Complete |

## Post-Migration Cleanup (2025-12-10)

After completing the main migration, performed cleanup of orphaned tech standard files:

### Tech Files Deleted

All files in `apes-framework/standards-apes/tech/` were evaluated and removed:

| File | Disposition |
|------|-------------|
| `tech-01-terraform.md` | Replaced by `apes-terraform` Skill |
| `tech-02-aws.md` | Replaced by `apes-aws` Skill |
| `tech-03-react-router.md` | Replaced by `apes-react-router` Skill |
| `tech-python-fastapi.md` | Replaced by `apes-fastapi` Skill |
| `tech-git-submodules.md` | Replaced by `apes-git-workflow` Skill |
| `tech-05-service-communication.md` | Migrated to new `apes-service-communication` Skill |
| `tech-docker.md` | Deleted - generic tutorial content |
| `tech-express-ssr.md` | Deleted - generic tutorial content |
| `tech-postgresql.md` | Deleted - generic tutorial content |
| `tech-prisma.md` | Deleted - generic tutorial content |
| `tech-shadcn-ui.md` | Deleted - generic tutorial content |
| `tech-sqlalchemy-core.md` | Deleted - generic tutorial content |
| `tech-tailwindcss.md` | Deleted - generic tutorial content |

### New Skill Created

| Skill | Description |
|-------|-------------|
| `apes-service-communication` | Endpoint notation standard, network topology, SSR vs client-side decision tree |

### Updates to Existing Skills

- `apes-fastapi`: Added schema separation pattern (`public` vs `data` schemas)

### Result

The `standards-apes/tech/` directory is now empty. All project-specific patterns live in Skills; generic tutorial content deferred to official documentation.

## References

- [ADR: Skills-First Evolution](../../../../.apes/2-design/adr/2025-12-10-product-adr-apes-skills-first-evolution.md)
- [Skills Inventory](../../../apes-framework/SKILLS.md)
- [Epic 5: APES Framework Generalization](../../epics/2025-10-02-epic-apes-generalization/epic.md)
