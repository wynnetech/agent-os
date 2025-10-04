# Upstream Sync Strategy

How to safely merge improvements from agent-os upstream.

## Monitor Upstream

**Repository**: https://github.com/buildermethods/agent-os
**Current**: v1.4.1 (August 2025)
**Watch**: Releases, Issues, Discussions

**Subscribe to notifications**:
- GitHub: Watch → Custom → Releases only
- Builder Methods newsletter: https://buildermethods.com

**Pay special attention to**:
- **Major version changes** (e.g., v1.x → v2.x): May introduce completely new concepts, architectural shifts, or breaking changes that require careful evaluation
- **Minor/patch releases** (e.g., v1.4.x → v1.5.x): Typically safe for cherry-picking bug fixes and improvements

## Merge Strategy

### When to Merge

**Good candidates**:
- Bug fixes in core workflows
- Improvements to SDD process
- Command/instruction refinements
- Standards template updates
- Documentation improvements

**Avoid merging**:
- Changes assuming single-repo structure
- Breaking changes to Epic system
- `.agent-os/` directory references
- Installation script changes (we use umbrella pattern)

### Testing Process

**1. Create test branch**:
```bash
cd apes-framework
git checkout umbrella-epic-support
git checkout -b upstream-merge-test
```

**2. Fetch upstream**:
```bash
git remote add upstream https://github.com/buildermethods/agent-os.git
git fetch upstream
```

**3. Cherry-pick or merge**:
```bash
# Option A: Cherry-pick specific commits
git cherry-pick <commit-hash>

# Option B: Merge release tag
git merge upstream/v1.4.2 --no-ff
```

**4. Resolve conflicts**:
- **Safe zones** (likely no conflicts):
  - `standards/` - We don't modify upstream standards
  - `standards-apes/` - Separate namespace

- **Conflict zones** (review carefully):
  - `instructions/core/` - We added Epic support
  - `commands/` - We added umbrella commands
  - Root configs - We use different structure

**5. Test thoroughly**:
```bash
# In umbrella project
cd /path/to/umbrella-project
git submodule update --remote apes-framework

# Test all roles
/start-working architect
/start-working full-stack
/start-working data-engineer
/start-working devops
/start-working product-owner

# Test core workflows
/create-epic
/create-spec
/create-tasks
/execute-tasks
```

**6. Verify agent loading still works**:
```bash
ls -la .claude/agents/  # Symlinks intact?
claude # List agents, ensure framework agents discovered
```

**7. If tests pass, merge to umbrella-epic-support**:
```bash
cd apes-framework
git checkout umbrella-epic-support
git merge upstream-merge-test --no-ff
git push origin umbrella-epic-support
```

### Rollback Plan

**If issues found**:
```bash
git revert <merge-commit-hash>
# OR
git reset --hard HEAD~1  # If not pushed yet
```

**Communicate to team**: Document what broke, why we reverted

## Conflict Resolution Examples

### Example 1: .agent-os references

**Conflict**:
```diff
<<<<<<< HEAD (ours)
Read `.apes/product/mission-lite.md`
=======
Read `.agent-os/product/mission-lite.md`
>>>>>>> upstream/v1.4.2
```

**Resolution**: Keep ours (`.apes/`)

### Example 2: Epic support in create-spec

**Conflict** in `instructions/core/create-spec.md`:
```diff
<<<<<<< HEAD (ours)
## Step 0.5: Determine Parent Epic
IF umbrella project:
  PROMPT: Which epic does this spec belong to?
=======
## Step 1: Gather Requirements
>>>>>>> upstream/v1.4.2
```

**Resolution**: Keep our Epic step, integrate their improvements to Step 1

### Example 3: Installation scripts

**Conflict** in setup scripts:

**Resolution**: Don't merge their changes - our umbrella installation pattern is fundamentally different

## Testing Checklist

After any upstream merge:

- [ ] `/start-working architect` loads 9 files correctly
- [ ] `/start-working` works for all 5 roles
- [ ] `/create-epic` creates epic in `.apes/epics/`
- [ ] `/create-spec` creates spec in `{module}/.apes/specs/`
- [ ] `/create-tasks` works with both epics and specs
- [ ] `/execute-tasks` workflow completes
- [ ] Agent loading works (symlinks intact)
- [ ] Framework commands discovered
- [ ] Role-based context loading still reduces context by 90%
- [ ] Both tech stacks (React/Rails) standards intact
- [ ] Git submodule workflows documented

## agent-os 2.0 Preparation

**When announced**:

1. **Read release notes carefully** - Breaking changes?
2. **Create evaluation branch**: `agent-os-v2-evaluation`
3. **Test in isolated environment** - Don't risk production umbrella
4. **Compare features**: What's new? What changed?
5. **Assess compatibility**:
   - Epic system still works?
   - Umbrella structure supported?
   - Role-based loading compatible?
   - Runtime integration patterns preserved?

**Decision points**:
- **If compatible**: Merge and update framework
- **If partially compatible**: Adapt our extensions
- **If incompatible**: Stay on v1.4.1 fork, document decision

**Document decision** in ADR: `framework-adr-agent-os-v2-migration.md`

## Communication

**After successful merge**:
- Update CHANGELOG.md in apes-framework
- Note upstream version synced to
- Highlight any behavior changes
- Update this document if process improved
