# APES Framework Cleanup - Summary

**Status:** Draft | **Effort:** 3.5-5.5 hours

## Goal

Clean up apes-framework: remove cruft, fix broken references, establish independence from Agent OS.

## Key Actions

### Delete (Phase 1)
- `roles.yml` - deprecated
- `config.yml` - non-functional
- `standards/` directory - upstream cruft
- `standards-apes/tech/` - empty

### Fix (Phase 2)
4 commands reference non-existent `.agent-os/` path:
- `analyze-product.md`, `create-tasks.md`, `execute-tasks.md`, `plan-product.md`

### Evaluate (Phase 3)
Commands that could become Skills:
- `/analyze-product` → maybe `apes-product-analysis`
- `/plan-product` → maybe `apes-product-planning`

### Keep
- `claude-code/agents/` - 6 active agents
- `skills/` - 11 active Skills
- `instructions/` - workflow instructions
- `standards-apes/` - APES standards (minus empty tech/)
- `framework/` - important fork documentation

## Full Spec
See [spec.md](./spec.md) for detailed implementation tasks.
