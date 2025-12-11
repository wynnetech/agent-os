---
description: Git operations for committing and pushing CODE CHANGES to remote repositories. MUST USE when user mentions "commit", "push", "sync code to git", "sync all code", "save changes to git", "git commit", "git push", or any request to commit/push code. Also handles submodule commits, detached HEAD, and multi-repo coordination. NOT for framework/Skills syncing (that's apes-sync).
---

**IMPORTANT: When this Skill is activated, you MUST begin your response with exactly:**
```
📚 Using skill: apes-git-workflow
```

# Git Multi-Repo Workflow

Workflow patterns for projects using git submodules (umbrella repo + component repos).

## Session Start

**Always run safety check before making changes:**
```bash
./scripts/git-safety-check.sh --fix
```

This prevents detached HEAD states that cause lost commits.

## Check Status

**See all repo states at once:**
```bash
./scripts/git-status-all.sh
```

Shows status of umbrella and all submodules in one view.

## Committing Changes

### For Submodule Changes
When committing to a submodule (gridpulse-data, gridpulse-infra, gridpulse-webapp):

```bash
./scripts/git-sync-submodule.sh <submodule-path> "commit message"
```

**Examples:**
```bash
./scripts/git-sync-submodule.sh gridpulse-infra "fix: Update ECS task memory"
./scripts/git-sync-submodule.sh gridpulse-webapp "feat: Add dashboard component"
./scripts/git-sync-submodule.sh gridpulse-data "fix: Handle API timeout"
```

This automates: commit → push submodule → update umbrella → push umbrella

### For Umbrella-Only Changes
When committing to the umbrella repo only (docs, ADRs, scripts in project root):

```bash
./scripts/git-sync-submodule.sh umbrella "commit message"
```

## The Rule

**Always commit submodule changes FIRST, then umbrella.**

The sync script enforces this - it will error if submodules have uncommitted changes when you try to commit umbrella-only changes.

## Why This Matters

Submodules can enter "detached HEAD" state, causing:
- Lost commits
- Confusion about which version is checked out
- Failed pushes

The safety scripts prevent these issues by:
1. Detecting detached HEAD states
2. Auto-fixing when possible
3. Warning before risky operations

## Common Issues

### Detached HEAD
**Symptom:** `git status` shows "HEAD detached at..."

**Fix:**
```bash
./scripts/git-safety-check.sh --fix
```

### Submodule Out of Sync
**Symptom:** Umbrella shows submodule as modified but no actual changes

**Fix:**
```bash
cd <submodule>
git checkout main
git pull
cd ..
git add <submodule>
git commit -m "chore: Update submodule reference"
```

### Forgot to Push Submodule First
**Symptom:** Umbrella references a commit that doesn't exist on remote

**Fix:**
```bash
cd <submodule>
git push
cd ..
git push
```

## Framework Submodule

The `apes-framework` submodule requires special handling:

```bash
# Update framework reference
./scripts/git-sync-submodule.sh apes-framework "chore: Update framework"
```

## References

- This Skill replaces the former `tech-git-submodules.md` standard
