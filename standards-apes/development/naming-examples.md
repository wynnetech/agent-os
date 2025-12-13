# Document Naming Examples

This document provides concrete examples of the date-based naming standard for all document types in the {Product} project.

## Standard Format

```
yyyy-mm-dd-[component-]doctype-kebab-name[.md|/]
```

**Components:**
- `yyyy-mm-dd`: Creation/decision date
- `[component-]`: Optional prefix (infra, webapp, data, product)
- `doctype`: Document type (adr, arch, spec, epic, research)
- `kebab-name`: Descriptive name in kebab-case
- `.md` or `/`: File or directory

## Examples by Document Type

### Architecture Decision Records (ADRs)

**Format:** `yyyy-mm-dd-component-adr-decision-title.md` (file)

**Include component prefix** - ADRs may be referenced across repos

```
# Infrastructure decisions:
2024-10-03-infra-adr-cloudflare-tunnel.md
2024-09-17-infra-adr-fck-nat-community-solution.md
2024-01-16-infra-adr-ecs-fargate-orchestration.md

# Webapp decisions:
2024-09-22-webapp-adr-microservice-separation.md
2024-08-15-webapp-adr-react-router-v7.md

# Product-wide decisions:
2024-09-24-product-adr-infrastructure-schema-management.md
2024-01-16-product-adr-supabase-postgresql.md

# Data decisions:
2024-08-22-data-adr-timescaledb-partitioning.md
```

**Location:**
- Project-wide: `.apes/2-design/adr/`
- Component-specific: `{module}/docs/adr/`

### Architecture Documents

**Format:** `yyyy-mm-dd-component-arch-topic-name.md` (file)

**Include component prefix** - Architecture docs may be referenced cross-repo

```
# Infrastructure architecture:
2024-10-03-infra-arch-cloudflare-tunnel.md
2024-09-23-infra-arch-network-design.md
2024-09-17-infra-arch-fck-nat-implementation.md
2024-01-16-infra-arch-ecs-deployment.md

# Webapp architecture:
2024-09-22-webapp-arch-microservice-separation.md
2024-08-20-webapp-arch-routing-strategy.md

# Product-wide architecture:
2024-09-24-product-arch-database-schema-management.md
2024-09-15-product-arch-data-flow.md
2024-01-20-product-arch-system-overview.md

# Data architecture:
2024-08-25-data-arch-analytics-pipeline.md
```

**Location:**
- Project-wide: `.apes/2-design/architecture/`
- Component-specific: `{module}/docs/architecture/`

### Specifications

**Format:** `yyyy-mm-dd-spec-descriptive-name/` (directory containing spec.md)

**Omit component prefix** - Specs always stay in their repo

```
# Infrastructure specs:
{product}-infra/.apes/specs/
  2024-10-03-spec-ecs-fargate/
    spec.md
    spec-lite.md
  2024-09-23-spec-compute-service/
    spec.md
    spec-lite.md

# Webapp specs:
{product}-webapp/.apes/specs/
  2024-09-22-spec-microservice-separation/
    spec.md
    spec-lite.md
  2024-09-24-spec-mock-data-implementation/
    spec.md
    spec-lite.md

# Data specs:
{product}-data/.apes/specs/
  2024-08-22-spec-eia-data-ingestion/
    spec.md
    spec-lite.md
  2024-08-22-spec-rest-api-design/
    spec.md
    spec-lite.md
```

**Location:** `{module}/.apes/specs/`

### Epics

**Format:** `yyyy-mm-dd-epic-name/` (directory containing epic.md)

**Omit component prefix** - Epics are product-level and stay in umbrella repo

```
.apes/epics/
  2025-10-01-daily-pulse/
    epic.md
  2025-10-01-whats-powering-me/
    epic.md
  2025-10-01-duck-days/
    epic.md
  2025-10-01-what-changed/
    epic.md
  2025-10-01-shared-shell-freshness/
    epic.md
  2025-10-02-apes-framework-generalization/
    epic.md
```

**Location:** `.apes/epics/` (umbrella repo only)

### Research Documents

**Format:** `yyyy-mm-dd-research-topic-name.md` (file for simple) or `yyyy-mm-dd-research-topic-name/` (directory for complex)

**Omit component prefix** - Research stays in the repo where it was conducted

```
# Simple research (single file):
{product}-webapp/docs/research/
  2024-08-23-research-eia930-data-volume-analysis.md
  2024-08-22-research-python-migration-analysis.md
  2024-10-15-research-caching-strategy-evaluation.md

# Complex research (directory with multiple files):
{product}-infra/docs/research/
  2024-09-17-research-nat-solutions/
    research.md
    benchmarks.md
    cost-analysis.md
  2024-10-05-research-performance-optimization/
    research.md
    test-results/
    diagrams/

# Data research:
{product}-data/docs/research/
  2024-08-25-research-analytics-pipeline-design.md
  2024-09-01-research-timescaledb-performance.md
```

**Location:** `{module}/docs/research/`

## Component Prefix Guide

### When to Include Component Prefix

✅ **Include** for docs that may be referenced across repos:
- ADRs (architectural decisions affect multiple components)
- Architecture docs (system design shared across modules)

### When to Omit Component Prefix

❌ **Omit** for docs that stay in their repo:
- Specs (implementation details specific to one module)
- Epics (product-level, always in umbrella repo)
- Research (conducted within and relevant to specific module)

## Legacy Naming Examples

**Before date-based naming:**
```
# ADRs (sequential numbers):
2025-01-16-infra-adr-ecs-fargate.md
2025-09-17-infra-adr-fck-nat.md
2025-09-22-product-adr-microservice-separation.md

# Architecture (sequential numbers):
2025-10-01-product-arch-overview.md
2025-10-02-infra-arch-cloudflare-tunnel.md
2025-09-22-product-arch-microservice-separation.md

# Specs (module prefix + number):
WEBAPP-001.md
WEBAPP-042-user-authentication.md
DATA-015-eia-ingestion.md
INFRA-008-cloudflare-tunnel.md

# Research (date but no dash separators):
20250823-research-eia930-data-volume-analysis.md
```

**After date-based naming:**
```
# ADRs (date + component):
2024-01-16-infra-adr-ecs-fargate-orchestration.md
2024-09-17-infra-adr-fck-nat-community-solution.md
2024-09-22-webapp-adr-microservice-data-separation.md

# Architecture (date + component):
2024-01-20-product-arch-overview.md
2024-10-03-infra-arch-cloudflare-tunnel.md
2024-09-22-product-arch-microservice-data-separation.md

# Specs (date only, in directories):
{product}-webapp/.apes/specs/2024-09-22-spec-user-authentication/
{product}-data/.apes/specs/2024-08-22-spec-eia-ingestion/
{product}-infra/.apes/specs/2024-10-03-spec-cloudflare-tunnel/

# Research (date with dashes):
2024-08-23-research-eia930-data-volume-analysis.md
```

## Migration Strategy

### Phase 1: Adoption (Current)
- **New docs:** Use date-based naming
- **Existing docs:** Keep legacy names
- **No breaking changes**

### Phase 2: Coexistence
- Create symlinks for frequently referenced legacy docs
- Example: `adr-008-fck-nat.md` → `2024-09-17-infra-adr-fck-nat.md`
- README indexes show both formats

### Phase 3: Gradual Update
- Update cross-references opportunistically
- Maintain backward compatibility via symlinks
- No forced migration deadline

## Complete Directory Tree Example

```
{product}-project/
├── .apes/
│   └── epics/
│       ├── 2025-10-01-daily-pulse/
│       │   └── epic.md
│       └── 2025-10-02-apes-framework-generalization/
│           └── epic.md
├── docs/
│   ├── adr/
│   │   ├── 2024-10-03-product-adr-infrastructure-schema.md
│   │   ├── 2024-09-22-webapp-adr-microservice-separation.md
│   │   └── adr-001-ecs-fargate.md (legacy)
│   └── architecture/
│       ├── 2024-10-03-product-arch-system-overview.md
│       ├── 2024-09-15-product-arch-data-flow.md
│       └── 2025-10-01-product-arch-overview.md (legacy)
├── {product}-infra/
│   ├── .apes/
│   │   └── specs/
│   │       ├── 2024-10-03-spec-ecs-fargate/
│   │       │   ├── spec.md
│   │       │   └── spec-lite.md
│   │       └── 2024-09-23-spec-compute-service/
│   │           ├── spec.md
│   │           └── spec-lite.md
│   └── docs/
│       ├── adr/
│       │   ├── 2024-10-03-infra-adr-cloudflare-tunnel.md
│       │   └── 2024-09-17-infra-adr-fck-nat-solution.md
│       ├── architecture/
│       │   ├── 2024-10-03-infra-arch-cloudflare-tunnel.md
│       │   └── 2024-09-23-infra-arch-network-design.md
│       └── research/
│           ├── 2024-09-17-research-nat-solutions.md
│           └── 2024-10-05-research-performance-optimization/
│               ├── research.md
│               └── benchmarks.md
├── {product}-webapp/
│   ├── .apes/
│   │   └── specs/
│   │       ├── 2024-09-22-spec-microservice-separation/
│   │       │   └── spec.md
│   │       └── 2024-09-24-spec-mock-data/
│   │           └── spec.md
│   └── docs/
│       └── research/
│           ├── 2024-08-23-research-eia930-data-volume.md
│           └── 2024-08-22-research-python-migration.md
└── {product}-data/
    ├── .apes/
    │   └── specs/
    │       ├── 2024-08-22-spec-eia-ingestion/
    │       │   └── spec.md
    │       └── 2024-08-22-spec-rest-api-design/
    │           └── spec.md
    └── docs/
        └── research/
            └── 2024-08-25-research-analytics-pipeline.md
```

## Quick Reference

| Doc Type | Format | Component Prefix? | File/Dir | Location |
|----------|--------|-------------------|----------|----------|
| ADR | `yyyy-mm-dd-component-adr-name.md` | ✅ Yes | File | `.apes/2-design/adr/` or `{module}/docs/adr/` |
| Architecture | `yyyy-mm-dd-component-arch-name.md` | ✅ Yes | File | `.apes/2-design/architecture/` or `{module}/docs/architecture/` |
| Spec | `yyyy-mm-dd-spec-name/` | ❌ No | Directory | `{module}/.apes/specs/` |
| Epic | `yyyy-mm-dd-epic-name/` | ❌ No | Directory | `.apes/2-design/epics/` |
| Research | `yyyy-mm-dd-research-name[.md\|/]` | ❌ No | File or Dir | `{module}/docs/research/` |

## Related Documents

- [standards-07-documentation.md](./standards-07-documentation.md) - Complete documentation standards
- [standards-05-adr.md](./standards-05-adr.md) - ADR format and content
- [standards-06-architecture.md](./standards-06-architecture.md) - Architecture documentation structure
