# APES Relationship with agent-os

## Fork Origin

**Upstream**: [buildermethods/agent-os](https://github.com/buildermethods/agent-os)
**Forked version**: v1.4.1 (August 2025)
**Fork date**: September 2025 (commit 3d76e33)
**Branch**: `umbrella-epic-support` (not `main`)

## What We Kept

**Core agent-os philosophy**:
- SDD (Spec-Driven Development) workflow
- `/create-spec`, `/create-tasks`, `/execute-tasks` commands
- Spec → Task → Implementation → Validation cycle
- Standards-based development (tech stack, code style, best practices)
- Product documentation (`mission.md`, `roadmap.md`)

## What We Extended

**Umbrella Architecture Support**:
- **Epic system** - Cross-component features at umbrella level
- **Git submodules** - Multi-repo microservices (webapp, data, infra)
- **Role-based context loading** - 90% context reduction (architect loads 9 files vs ~30)
- **Runtime resource loading** - Commands and agents from framework submodule
- **Two-level structure** - Umbrella product + component modules

**Microservices-first**:
- Opinionated stack: Terraform + Docker + Python data services
- Two web framework choices: React Router 7 | Rails 8
- Component isolation with schema separation
- Infrastructure as code (Terraform)

**Directory renaming**:
- `.agent-os/` → `.apes/` (product data, epics)
- `agent-os/` → `apes-framework/` (framework submodule)

**Framework as submodule** (major architectural change):
- agent-os: Copies all instructions/standards/commands into each project
- APES: Framework as git submodule, shared across umbrella + all component repos
- Result: Commands/agents loaded from framework via runtime integration
- Benefit: Single source of truth, updates propagate automatically

**Standards organization**:
- `standards/` - Upstream agent-os standards (untouched for clean merges)
- `standards-apes/` - APES-specific extensions (isolated namespace)

## What We Changed

**Branding**:
- APES = "AI-first Product Engineering, with Specs"
- Not just specs, but architecture-aware from the start

**Workflow additions**:
- `/create-epic` for umbrella-level features
- `/start-working [role]` for role-based initialization
- Component-specific spec creation with parent epic links

**Instant

iation model**:
- agent-os: Single repo installation
- APES: Umbrella + submodules instantiation

## Upstream Relationship

**Strategy**: Adaptive integration (not just merging)
- **Evaluate first**: Understand what agent-os brings before deciding approach
- **Cherry-pick when appropriate**: Bug fixes, workflow improvements that align with APES
- **Adopt if aligned**: If 2.0 includes Epic/submodules concepts, integrate deeply
- **Diverge if necessary**: If fundamentally incompatible, maintain fork independently
- **Test rigorously**: All changes in `upstream-merge-test` branch first

**Current safe merges** (v1.4.x):
- Core SDD process improvements
- Standards template updates
- Command instruction refinements

**Current do NOT merge** (v1.4.x):
- Single-repo assumptions
- `.agent-os/` directory references (we use `.apes/`)
- Installation scripts (copy-based pattern vs our submodule pattern)

**See**: [upstream-sync.md](./upstream-sync.md) for detailed sync process

## Version Tracking & 2.0 Preparation

**Current upstream**: v1.4.1 (August 2025)
**agent-os 2.0**: Expected release ~Q1 2025 (likely next week)
**Watch**: https://github.com/buildermethods/agent-os/releases

**Why we need to be ready**:
- Ensure our architectural choices (submodule, runtime loading, Epic system) are documented
- Clear separation of APES innovations vs upstream features
- Deliberate decisions about 2.0 integration (not accidental conflicts)
- May need to adapt our integration approach based on what 2.0 brings

**Possible 2.0 scenarios**:
1. **Aligned**: They add Epic/submodule support → Deep integration opportunity
2. **Complementary**: Different features → Cherry-pick what fits APES
3. **Divergent**: Incompatible direction → Maintain independent fork
4. **Superior**: Better solution than ours → Adopt and migrate

**Our preparation** (this documentation):
- Clear record of what APES does differently
- Documented integration points (runtime loading, submodules)
- Testing strategy for evaluating 2.0
- Decision framework for integration approach
