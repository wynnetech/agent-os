# Spec: APES Lifecycle Directory Structure + Skills

**Status:** Ready for Implementation
**Created:** 2025-12-12
**Module:** apes-framework

## Problem

The current `.apes/` directory structure doesn't reflect the product lifecycle (DEFINE → DESIGN → BUILD → OPERATE). Files are organized by type rather than by lifecycle phase, making it harder to understand where artifacts belong and how they flow through the development process.

## Solution

Reorganize `.apes/` with numbered lifecycle directories and create 3 new skills to guide each phase.

---

## Part 1: Directory Structure

### Umbrella Project Structure

```
.apes/
├── README.md                   # APES Structure Guide (source of truth)
│
├── 1-define/                   # DEFINE: Why we're building
│   ├── mission.md             # Problem + mission + value prop
│   ├── features.md            # Feature definitions with user stories
│   ├── personas/              # Detailed user personas
│   │   ├── analyst.md
│   │   ├── consumer.md
│   │   ├── reporter.md
│   │   └── executive.md
│   └── requirements/          # Detailed requirements
│       ├── ux.md
│       ├── technical.md
│       └── metrics.md
│
├── 2-design/                   # DESIGN: What we're building
│   ├── roadmap.md             # Phases, priorities, timeline
│   ├── epics/                 # Epic definitions (contain features)
│   │   └── YYYY-MM-DD-epic-name/
│   │       ├── epic.md
│   │       └── epic-lite.md
│   └── adr/                   # Product-level Architecture Decision Records
│       └── YYYY-MM-DD-adr-*.md
│
├── 3-build/                    # BUILD: Implementation (pointer to modules)
│   └── README.md              # Links to module specs and status
│
├── 4-operate/                  # OPERATE: Operational artifacts
│   ├── incidents/             # Incident reports
│   └── handoffs/              # Role-to-role handoffs
│
└── roles/                      # Cross-cutting: Role definitions
    └── boundaries.yml
```

### Submodule Structure

```
gridpulse-webapp/.apes/
├── module.md                   # Component description (what this module does)
├── specs/                      # Module-specific implementation specs
│   └── YYYY-MM-DD-spec-*/
└── status.md                   # Module status (current state only)
```

### Key Principles

1. **Numbered directories** - Ensures correct sort order, explicit lifecycle sequence
2. **DEFINE/DESIGN at umbrella** - Product-level artifacts centralized
3. **BUILD in modules** - Specs always in modules, umbrella just has pointer
4. **SPECS always in a module** - No umbrella specs (framework specs go in apes-framework/)
5. **STATUS in submodules** - Updated by devs working in that module
6. **ADRs in 2-design/** - Product-level architecture decisions (module ADRs stay in module)

---

## Part 2: GridPulse Migration

### File Moves (Umbrella)

| Current | New |
|---------|-----|
| `.apes/product/mission-lite.md` | `.apes/1-define/mission.md` |
| `.apes/product/features-strategic.md` | `.apes/1-define/features.md` |
| `.apes/product/spec-sheet.md` | Delete (or merge into mission.md) |
| `.apes/product/roadmap.md` | `.apes/2-design/roadmap.md` |
| `.apes/epics/*` | `.apes/2-design/epics/*` |
| `docs/adr/*` (product ADRs) | `.apes/2-design/adr/*` |
| `.apes/product/DECISION-*.md` | `.apes/2-design/adr/` (rename to ADR format) |
| `.apes/product/handoffs/*` | `.apes/4-operate/handoffs/` |
| `.apes/incidents/*` | `.apes/4-operate/incidents/` |
| `docs/prd/personas/*` | `.apes/1-define/personas/*` |
| `docs/prd/requirements/*` | `.apes/1-define/requirements/*` |
| `.apes/specs/*` | Move to appropriate module or apes-framework/ |

### File Moves (Submodules)

| Current | New |
|---------|-----|
| `gridpulse-webapp/.apes/product/mission-lite.md` | `gridpulse-webapp/.apes/module.md` |
| `gridpulse-webapp/.apes/specs/status.md` | `gridpulse-webapp/.apes/status.md` |
| `gridpulse-data/.apes/product/mission-lite.md` | `gridpulse-data/.apes/module.md` |
| `gridpulse-data/.apes/specs/status.md` | `gridpulse-data/.apes/status.md` |
| `gridpulse-infra/.apes/product/mission-lite.md` | `gridpulse-infra/.apes/module.md` |
| `gridpulse-infra/.apes/specs/status.md` | `gridpulse-infra/.apes/status.md` |

### New Files to Create

| File | Content |
|------|---------|
| `.apes/README.md` | APES Structure Guide (lifecycle overview, directory layout) |
| `.apes/3-build/README.md` | Links to module specs and status |

### Directories to Delete After Migration

```
.apes/product/                  # Contents moved to 1-define/, 2-design/, 4-operate/
.apes/epics/                    # Moved to 2-design/epics/
.apes/specs/                    # Moved to modules or apes-framework/
docs/prd/                       # Contents moved to .apes/1-define/
docs/adr/                       # Product ADRs moved to .apes/2-design/adr/
gridpulse-*/.apes/product/      # Contents moved to module.md
```

### /start-working Updates Required

| Role | Current Path | New Path |
|------|--------------|----------|
| All | `.apes/product/mission-lite.md` | `.apes/1-define/mission.md` |
| All | `.apes/product/roadmap.md` | `.apes/2-design/roadmap.md` |
| product-owner | `.apes/product/features-strategic.md` | `.apes/1-define/features.md` |
| devops | `gridpulse-infra/.apes/product/mission-lite.md` | `gridpulse-infra/.apes/module.md` |
| devops | `gridpulse-infra/.apes/specs/status.md` | `gridpulse-infra/.apes/status.md` |
| full-stack | `gridpulse-webapp/.apes/product/mission-lite.md` | `gridpulse-webapp/.apes/module.md` |
| full-stack | `gridpulse-webapp/.apes/specs/status.md` | `gridpulse-webapp/.apes/status.md` |
| data-engineer | `gridpulse-data/.apes/product/mission-lite.md` | `gridpulse-data/.apes/module.md` |
| data-engineer | `gridpulse-data/.apes/specs/status.md` | `gridpulse-data/.apes/status.md` |
| architect | All submodule paths | Updated accordingly |
| product-owner | All submodule paths | Updated accordingly |

---

## Part 3: Lifecycle Skills

### Skill Architecture

```
APES Product Lifecycle
├── apes-define     NEW    - Problem → Mission → Requirements (1-define/)
├── apes-design     NEW    - Epics → Features → ADRs (2-design/)
├── apes-spec       EXISTS - Features → Specs (module .apes/specs/)
├── [tech skills]   EXISTS - Specs → Code
├── apes-git        EXISTS - Code → Deploy
└── apes-operate    NEW    - Status → Incidents → Handoffs (4-operate/ + module status)
```

Note: No skill for BUILD phase specifically - it's covered by `apes-spec` + tech skills.

### 1. `apes-define` (~120 lines)

**Path:** `apes-framework/skills/apes-define/SKILL.md`

**Description:**
```
Guide for APES DEFINE phase - problem discovery, mission definition, and requirements gathering. Use when starting a new product/feature, defining the problem to solve, writing mission statements, or capturing requirements. Triggers on "what problem", "define mission", "requirements", "who is the user", "why build this". NOT for creating epics (that's apes-design) or writing specs (that's apes-spec).
```

**Sections:**
1. Quick Start - When to use, outputs expected
2. The DEFINE Phase - Where it fits in lifecycle
3. Directory Structure - `.apes/1-define/` layout
4. Mission Template - mission.md format
5. Features Template - features.md format
6. Personas Guidance - When/how to create detailed personas
7. Requirements Templates - ux.md, technical.md, metrics.md
8. Validation Checklist - How to know DEFINE is complete
9. Anti-Patterns - Solution before problem, vague audience
10. Growth Path - Future enhancements
11. Related Skills - apes-design, apes-spec

### 2. `apes-design` (~180 lines)

**Path:** `apes-framework/skills/apes-design/SKILL.md`

**Description:**
```
Guide for APES DESIGN phase - creating epics, defining features, planning roadmap, and architecture decisions. Use when creating epics, planning features, updating roadmap, prioritizing work, or making architecture decisions. Triggers on "create epic", "plan feature", "roadmap", "prioritize", "architecture decision", "ADR", "what to build next". NOT for problem discovery (that's apes-define) or writing implementation specs (that's apes-spec).
```

**Sections:**
1. Quick Start - When to use, relationship to DEFINE and BUILD
2. The DESIGN Phase - Transforms requirements into plans
3. Directory Structure - `.apes/2-design/` layout
4. Roadmap Management - roadmap.md format, phase planning
5. Epic Structure Template - epic.md with all sections
6. Epic-Lite Template - Summary format
7. Feature Definition - How to define features within epics
8. ADR Guidance - When/how to write Architecture Decision Records
9. Prioritization Framework - Deciding what to build next
10. Success Metrics - Defining measurable outcomes
11. Decision Gates - Go/no-go checkpoints
12. Anti-Patterns - Epic without user stories, no metrics
13. Growth Path - Future enhancements
14. Related Skills - apes-define, apes-spec, apes-operate

### 3. `apes-operate` (~150 lines)

**Path:** `apes-framework/skills/apes-operate/SKILL.md`

**Description:**
```
Guide for APES OPERATE phase - status tracking, monitoring, and maintenance. Use when updating status files, checking progress, syncing status across files, reporting blockers, post-launch reviews, or tracking incidents. Triggers on "update status", "what's blocked", "sync status", "progress report", "mark complete", "incident", "post-launch". NOT for creating epics (that's apes-design) or writing specs (that's apes-spec).
```

**Sections:**
1. Quick Start - When to use, what OPERATE covers
2. The OPERATE Phase - Maintaining what's built
3. Directory Structure - `.apes/4-operate/` and submodule status
4. Status File Format - status.md (NO HISTORY rule)
5. Module Description - module.md format
6. Cross-File Consistency - Keeping status ↔ epic ↔ roadmap in sync
7. Status Update Workflow - When and how to update
8. Blocker Management - Document, escalate, resolve
9. Completion Criteria - When is something "done"
10. Incident Documentation - `.apes/4-operate/incidents/`
11. Post-Launch Review - What to measure, when, how
12. Anti-Patterns - Status as changelog, stale status
13. Growth Path - Future enhancements
14. Related Skills - apes-design, gridpulse-cost-optimization

---

## Implementation Order

### Phase 1: Directory Structure (Do First)
1. Create new directory structure in umbrella
2. Move/rename files in umbrella
3. Update submodule structures (module.md, status.md location)
4. Update `/start-working` paths
5. Delete old directories
6. Test `/start-working` for all 5 roles

### Phase 2: Skills (Do Second)
1. Create `apes-design` (highest immediate value)
2. Create `apes-operate` (needed for status guidance)
3. Create `apes-define` (completes lifecycle)
4. Update `apes-framework/SKILLS.md` inventory
5. Sync skills to `.claude/skills/`
6. Test skill activation

---

## Files to Create

```
# Directory structure
.apes/README.md                 # APES Structure Guide
.apes/1-define/mission.md
.apes/1-define/features.md
.apes/1-define/personas/        # Move from docs/prd/personas/
.apes/1-define/requirements/    # Move from docs/prd/requirements/
.apes/2-design/roadmap.md
.apes/2-design/epics/           # Move from .apes/epics/
.apes/2-design/adr/             # Product-level ADRs
.apes/3-build/README.md         # Links to module specs
.apes/4-operate/incidents/
.apes/4-operate/handoffs/

# Submodule updates
gridpulse-webapp/.apes/module.md
gridpulse-webapp/.apes/status.md
gridpulse-data/.apes/module.md
gridpulse-data/.apes/status.md
gridpulse-infra/.apes/module.md
gridpulse-infra/.apes/status.md

# Skills
apes-framework/skills/apes-define/SKILL.md
apes-framework/skills/apes-design/SKILL.md
apes-framework/skills/apes-operate/SKILL.md
```

## Files to Modify

```
.claude/commands/start-working.md    # Update all file paths
apes-framework/SKILLS.md             # Add 3 new skills
```

## Files/Directories to Delete

```
.apes/product/                       # After migration to 1-define/, 2-design/, 4-operate/
.apes/epics/                         # After move to 2-design/epics/
.apes/specs/                         # After move to modules or apes-framework/
docs/prd/                            # After migration to 1-define/
docs/adr/                            # Product ADRs moved to 2-design/adr/
gridpulse-*/.apes/product/           # After creating module.md
```

---

## Acceptance Criteria

### Directory Structure
- [x] `.apes/README.md` documents the lifecycle structure
- [x] `.apes/1-define/` contains mission, features, personas, requirements
- [x] `.apes/2-design/` contains roadmap, epics, and adr/
- [x] `.apes/3-build/README.md` links to module specs
- [x] `.apes/4-operate/` contains incidents, handoffs
- [x] Each submodule has `module.md` and `status.md` at `.apes/` root
- [x] `/start-working` works for all 5 roles with new paths
- [x] Old directories deleted

### Skills
- [x] All 3 skills created with proper YAML frontmatter
- [x] Each skill documents relevant directory structure
- [x] Each skill has templates for its artifacts
- [x] Cross-references between skills are correct
- [x] Skills synced to `.claude/skills/`
- [ ] Test: "create an epic" activates apes-design
- [ ] Test: "update status" activates apes-operate
- [ ] Test: "define the problem" activates apes-define
