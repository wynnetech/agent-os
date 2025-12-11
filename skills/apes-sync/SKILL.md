---
description: APES FRAMEWORK Skills synchronization (NOT git). Use when syncing Skills files from apes-framework submodule, checking framework sync status, bootstrapping APES in a project. Triggers on "sync skills", "sync from framework", "bootstrap skills", "framework drift". NOT for committing/pushing code to git (that's apes-git-workflow).
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-sync

# APES Framework Sync

Manages synchronization of Skills, roles, and guidance between the apes-framework submodule and the project's `.claude/` and `.apes/` directories.

## Commands

### Sync from Framework

**Trigger:** "sync from framework", "pull skills from framework", "update skills"

**Action:** Copy all `apes-*` prefixed Skills from `apes-framework/skills/` to `.claude/skills/`

**Steps:**
1. Check if `apes-framework/skills/` exists
2. List all `apes-*` directories in framework
3. For each `apes-*` Skill:
   - If not in `.claude/skills/`: copy entire directory
   - If exists: compare and report if different (don't overwrite without confirmation)
4. Report what was synced

**Example output:**
```
Synced from framework:
  ✅ apes-terraform (new)
  ✅ apes-aws (updated)
  ⏭️ apes-sync (unchanged)

Skipped (local modifications):
  ⚠️ apes-react-router (local changes detected, use --force to overwrite)
```

### Check Sync Status

**Trigger:** "check sync status", "what skills need syncing", "framework drift"

**Action:** Compare framework Skills with project Skills and report differences

**Steps:**
1. List Skills in `apes-framework/skills/`
2. List Skills in `.claude/skills/`
3. For each `apes-*` Skill, compare:
   - Missing from project
   - Missing from framework (project-only, should be `[project]-*` prefix)
   - Different content (drift)
4. Report status

**Example output:**
```
Sync Status:

Framework Skills (apes-framework/skills/):
  ✅ apes-terraform - in sync
  ✅ apes-aws - in sync
  ⚠️ apes-spec - out of sync (framework newer)
  ❌ apes-fastapi - missing from project

Project-Only Skills (.claude/skills/):
  ✅ gridpulse-eia930 - project-specific (not synced)
  ⚠️ apes-custom - WARNING: apes-* prefix but not in framework
```

### Bootstrap (First Run)

**Trigger:** "bootstrap skills", "setup apes skills", "initialize skills"

**Action:** Set up a new project with all APES Skills and directory structure

**Steps:**
1. Create `.claude/skills/` if missing
2. Create `.apes/roles/` if missing
3. Create `.apes/guidance/` if missing
4. Copy all `apes-*` Skills from framework
5. Copy role templates from `apes-framework/templates/roles/` (if exists)
6. Report what was created

**Example output:**
```
APES Bootstrap Complete:

Created directories:
  📁 .claude/skills/
  📁 .apes/roles/
  📁 .apes/guidance/

Installed Skills:
  ✅ apes-terraform
  ✅ apes-aws
  ✅ apes-sync
  ✅ apes-spec

Next steps:
  1. Restart Claude Code to load new Skills
  2. Run /start-working [role] to begin
```

### Push to Framework (Advanced)

**Trigger:** "push skill to framework", "contribute skill upstream"

**Action:** Copy a project Skill improvement back to the framework (requires review)

**Steps:**
1. Verify Skill has `apes-*` prefix (project-specific Skills can't be pushed)
2. Show diff between project and framework versions
3. Require explicit confirmation
4. Copy to framework
5. Remind user to commit changes in framework submodule

**Example output:**
```
Push apes-terraform to framework?

Changes:
  + Added GridPulse-specific ECS patterns
  + Updated provider version recommendation
  ~ Modified security group guidance

⚠️ This will modify apes-framework/skills/apes-terraform/
   You'll need to commit and push the framework submodule separately.

Confirm? [y/N]
```

## Naming Convention

| Prefix | Location | Sync Behavior |
|--------|----------|---------------|
| `apes-*` | Framework → Project | Synced from framework |
| `[project]-*` | Project only | Never synced |

## Directory Structure

```
project/
├── apes-framework/           # Submodule (source of truth)
│   └── skills/
│       ├── apes-terraform/
│       ├── apes-aws/
│       └── apes-sync/
│
├── .claude/
│   └── skills/               # Project Skills (synced + local)
│       ├── apes-terraform/   # ← synced from framework
│       ├── apes-aws/         # ← synced from framework
│       ├── apes-sync/        # ← synced from framework
│       └── gridpulse-eia930/ # project-specific
│
└── .apes/
    ├── roles/                # Thin role definitions
    └── guidance/             # Synced guidance docs
```

## Implementation Notes

When executing sync commands:

1. **Use Bash to copy files:**
   ```bash
   cp -r apes-framework/skills/apes-* .claude/skills/
   ```

2. **Check for differences:**
   ```bash
   diff -r apes-framework/skills/apes-terraform .claude/skills/apes-terraform
   ```

3. **List framework Skills:**
   ```bash
   ls -d apes-framework/skills/apes-*/
   ```

4. **List project Skills:**
   ```bash
   ls -d .claude/skills/*/
   ```

## Error Handling

- **Framework not found:** "apes-framework submodule not initialized. Run: git submodule update --init apes-framework"
- **No Skills in framework:** "No apes-* Skills found in apes-framework/skills/"
- **Permission denied:** Check file permissions on .claude/skills/
