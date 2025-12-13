# Specification: Fix APES Framework Slash Commands Not Loading

**Spec ID:** UMBRELLA-003
**Status:** Draft
**Priority:** P2 - Medium
**Type:** Bug Fix
**Component:** APES Framework Integration
**Created:** 2025-10-14
**Owner:** @architect

## Problem Statement

The APES framework slash commands (`/create-epic`, `/create-spec`, `/create-tasks`, etc.) are not available in Claude Code despite being properly configured in `.claude/settings.json` with `additionalDirectories: ["apes-framework/commands/"]`.

### Current Behavior
- Framework commands exist in `apes-framework/commands/` (7 command files)
- `.claude/settings.json` specifies `apes-framework/commands/` in `additionalDirectories`
- Commands are NOT appearing in Claude Code's available slash commands
- Only local commands (`/infra-cost-analysis`, `/start-working`) are available

### Expected Behavior
- All framework commands should be available as slash commands:
  - `/create-epic` - Create cross-component epics
  - `/create-spec` - Create detailed specifications
  - `/create-tasks` - Break down work into tasks
  - `/execute-tasks` - Execute planned tasks
  - `/analyze-product` - Analyze product status
  - `/analyze-umbrella-product` - Analyze umbrella project
  - `/plan-product` - Plan product development

### Historical Context
This was working previously. The configuration approach using `additionalDirectories` was the established pattern for loading framework commands.

## Root Cause Analysis (To Be Investigated)

Possible causes to investigate:
1. **Claude Code version change** - `additionalDirectories` feature may have changed
2. **Settings file priority** - `settings.local.json` may be overriding `settings.json`
3. **Path resolution** - Relative path `apes-framework/commands/` may not resolve correctly
4. **Submodule timing** - Commands directory may not be available when Claude Code loads
5. **Configuration syntax** - Settings format may have changed

## Investigation Tasks

1. **Check Claude Code documentation**
   - Review current documentation for `additionalDirectories` feature
   - Check if feature was deprecated or syntax changed
   - Verify if there's a new mechanism for loading additional commands

2. **Test settings configurations**
   - Check if `settings.local.json` is overriding `settings.json`
   - Try absolute path instead of relative path
   - Test with symlinks in `.claude/commands/` as alternative

3. **Verify submodule state**
   - Confirm `apes-framework/commands/` exists and is accessible
   - Check file permissions on command files
   - Verify command file format matches Claude Code requirements

4. **Test alternative approaches**
   - Create symlinks: `ln -s ../../apes-framework/commands/*.md .claude/commands/`
   - Copy files: `cp apes-framework/commands/*.md .claude/commands/`
   - Update `setup-developer.sh` to handle commands (like it does for agents)

## Proposed Solutions

### Option A: Add Command Setup to setup-developer.sh (Recommended)
Mirror the `setup_agents()` function pattern:

```bash
setup_commands() {
    echo "Setting up framework commands..."
    if [[ -d "apes-framework/commands" ]]; then
        mkdir -p .claude/commands

        # Create symlinks for all framework commands
        for command in apes-framework/commands/*.md; do
            if [[ -f "$command" ]]; then
                command_name=$(basename "$command")
                # Only create symlink if direct file doesn't exist (preserve product-specific commands)
                if [[ ! -f ".claude/commands/$command_name" ]]; then
                    ln -sf "../../$command" ".claude/commands/$command_name"
                    echo "  ✓ Linked $command_name"
                fi
            fi
        done

        echo -e "${GREEN}✅ Framework commands loaded${NC}"
    else
        echo -e "${YELLOW}⚠️  Framework commands directory not found${NC}"
    fi
    echo ""
}
```

**Pros:**
- Consistent with existing agent setup pattern
- Reliable and explicit
- Works regardless of `additionalDirectories` feature

**Cons:**
- Requires running setup script
- Creates symlinks that need management

### Option B: Fix additionalDirectories Configuration
If the feature still exists but syntax changed:

1. Check Claude Code docs for current syntax
2. Update `.claude/settings.json` with correct configuration
3. Possibly need to use absolute paths or different structure

**Pros:**
- Cleaner if it works
- No symlinks to manage

**Cons:**
- Depends on Claude Code feature availability
- May be deprecated

### Option C: Copy Commands During Setup
Similar to Option A but copy files instead of symlink:

**Pros:**
- No symlink management
- Files are always available

**Cons:**
- Must manually sync when framework commands change
- Divergence between framework and local copies

## Acceptance Criteria

- [ ] All 7 APES framework commands are available as slash commands
- [ ] `/create-epic` works when invoked
- [ ] `/create-spec` works when invoked
- [ ] Commands persist across sessions
- [ ] Solution is documented in setup script or settings
- [ ] Other developers can get commands working by running setup

## Testing Plan

1. **Verify current state**
   - Run `/create-epic` and confirm it fails
   - Check SlashCommand tool's Available Commands list

2. **Implement solution**
   - Apply chosen fix (likely Option A)
   - Run setup script or apply configuration

3. **Verify fix**
   - Check `/create-epic` appears in SlashCommand tool output
   - Successfully invoke `/create-epic test epic`
   - Verify command expands to full instructions
   - Test all 7 framework commands

4. **Test persistence**
   - Close and reopen Claude Code session
   - Verify commands still available

## Success Metrics

- All framework slash commands functional
- Zero manual intervention needed after running `/start-working`
- Documentation updated for future reference

## Dependencies

- Access to Claude Code documentation
- APES framework submodule initialized
- `.claude/` directory structure

## Timeline Estimate

- Investigation: 1 hour
- Implementation: 1 hour
- Testing: 30 minutes
- Documentation: 30 minutes
- **Total: 3 hours**

## Notes

- This is blocking productivity for creating new epics and specs
- Consider this P2 because workaround exists (manually create files)
- Should be fixed before next major epic creation
- May affect other APES framework users if common issue

## Related Files

- `.claude/settings.json` - Current configuration
- `.claude/settings.local.json` - Local overrides
- `scripts/setup-developer.sh` - Setup script (agents only currently)
- `apes-framework/commands/*.md` - Framework command definitions

## References

- APES Framework: `apes-framework/standards-apes/README.md`
- Claude Code Settings: `.claude/settings.json`
- Agent Setup Pattern: `scripts/setup-developer.sh` lines 100-123
