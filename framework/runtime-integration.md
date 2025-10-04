# Runtime Integration

How umbrella projects load framework resources without filesystem duplication.

## Why Runtime Loading?

**Benefits**:
- Framework updates propagate automatically to all umbrella projects
- No duplicated files on disk
- Umbrella projects stay lightweight
- Single source of truth in framework submodule

**Constraint**: Claude Code always runs from umbrella project root

## Command Loading (✅ Implemented)

### Configuration

`.claude/settings.json` in umbrella project:
```json
{
  "version": "1.0",
  "additionalDirectories": [
    "apes-framework/commands/"
  ]
}
```

### How It Works

- **Framework commands**: `apes-framework/commands/*.md` loaded automatically (shared across all APES projects)
- **Umbrella commands**: `.claude/commands/*.md` for product-specific functionality
- **Precedence**: Umbrella wins when names conflict (allows product-specific overrides if needed)
- **Primary use**: Add new commands specific to the product (e.g., `/infra-cost-analysis` for GridPulse AWS setup)

### Instruction References

Commands reference shared instructions using `@.apes-framework/` syntax:

```markdown
# Example: apes-framework/commands/create-spec.md
Refer to the instructions located in this file:
@.apes-framework/instructions/core/create-spec.md
```

This works because `additionalDirectories` gives Claude Code access to the framework path.

## Agent Loading (✅ Implemented via Setup Script)

### Claude Code Limitation

Claude Code only discovers agents in:
1. `.claude/agents/` (project-level, highest priority)
2. `~/.claude/agents/` (user-level)

**`additionalDirectories` does NOT affect agent discovery.**

### Solution: Setup Script Symlinks

The `scripts/setup-developer.sh` creates symlinks during role initialization:

```bash
# Function to setup agent symlinks
setup_agents() {
    echo "Setting up framework agents..."
    if [[ -d "apes-framework/claude-code/agents" ]]; then
        mkdir -p .claude/agents

        # Create symlinks for all framework agents
        for agent in apes-framework/claude-code/agents/*.md; do
            if [[ -f "$agent" ]]; then
                agent_name=$(basename "$agent")
                # Only create symlink if direct file doesn't exist (preserve product-specific agents)
                if [[ ! -f ".claude/agents/$agent_name" ]]; then
                    ln -sf "../../$agent" ".claude/agents/$agent_name"
                    echo "  ✓ Linked $agent_name"
                fi
            fi
        done

        echo -e "${GREEN}✅ Framework agents loaded${NC}"
    else
        echo -e "${YELLOW}⚠️  Framework agents directory not found (apes-framework not initialized yet)${NC}"
    fi
    echo ""
}
```

**Called automatically** during setup for all roles:
- `./scripts/setup-developer.sh full-stack` → symlinks created after submodule init
- `./scripts/setup-developer.sh data-engineer` → symlinks created after submodule init
- `./scripts/setup-developer.sh devops` → symlinks created after submodule init
- `./scripts/setup-developer.sh engineering-manager` → symlinks created after submodule init
- `./scripts/setup-developer.sh product-owner` → symlinks created after submodule init

**Result**:
- Framework agents available in umbrella `.claude/agents/`
- Symlinks = no file duplication
- Framework updates reflected immediately
- Direct files in `.claude/agents/` take precedence over symlinked framework agents

### Trade-offs

**Pros**:
- Works within Claude Code constraints
- Automatic after initial setup
- Framework updates propagate

**Cons**:
- Requires running setup script
- Symlinks may confuse some tools
- Must re-run setup when framework adds new agents

### Alternative: Manual Copy

If symlinks cause issues, manually copy agents:
```bash
cp apes-framework/claude-code/agents/* .claude/agents/
```

Must re-copy when framework updates.

## Working Directory

**Always**: Claude Code invoked from umbrella root

**Path references**:
- Framework: `apes-framework/*`
- Product data: `.apes/*`
- Modules: `{project}-webapp/*`, `{project}-data/*`, `{project}-infra/*`

**Example** in commands/instructions:
```markdown
Read `.apes/product/mission-lite.md`
Read `{project}-webapp/.apes/product/mission-lite.md`
Read `apes-framework/standards-apes/standards-lite.md`
```

## Instantiation Pattern

New APES project structure:
```
new-project/
├── .claude/
│   ├── settings.json          ← additionalDirectories config
│   ├── agents/                ← Symlinks to framework agents
│   └── commands/              ← Project-specific overrides
├── .apes/
│   ├── product/               ← Mission, roadmap, features
│   └── epics/                 ← Cross-component features
├── apes-framework/            ← Git submodule
├── {project}-webapp/          ← Git submodule
├── {project}-data/            ← Git submodule
└── {project}-infra/           ← Git submodule
```

**Setup steps**:
1. Clone umbrella repo
2. Init submodules: `git submodule update --init --recursive`
3. Run setup: `./scripts/setup-developer.sh [role]`
4. Symlinks created, commands/agents loaded, ready to work

## Override Behavior

### Commands
- **Primary purpose**: Add product-specific commands in `.claude/commands/` (e.g., `/infra-cost-analysis`)
- **Override capability**: Umbrella `.claude/commands/foo.md` can override `apes-framework/commands/foo.md` if needed
- **Typical pattern**: Framework provides generic commands, umbrella adds product-specific ones

### Agents
- **Primary purpose**: Add product-specific agents in `.claude/agents/` (direct files, not symlinks)
- **Override capability**: Direct file `.claude/agents/bar.md` overrides symlinked framework agent
- **Typical pattern**: Framework provides generic agents (project-manager, git-workflow), umbrella adds product-specific ones
- **Note**: Claude Code prioritizes project-level over user-level agents
