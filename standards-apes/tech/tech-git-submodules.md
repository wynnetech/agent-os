# Git Submodules Technology Guide

## Role-Based Development with Submodules

### Quick Start by Role

The {Product} project uses role-based module initialization. Most developers should NOT clone all submodules.

```bash
# Step 1: Clone the umbrella project (without submodules)
git clone https://github.com/awynne/{product}-project.git
cd {product}-project

# Step 2: Run the setup script with your role
./scripts/setup-developer.sh [role]
# This will prompt you to select your role and initialize only needed modules
```

### Why Role-Based Setup?

1. **Faster setup** - Only download what you need
2. **Cleaner workspace** - No unnecessary code
3. **Clear boundaries** - Focus on your domain
4. **Always includes docs** - Standards and requirements are always available

### Manual Role-Based Setup

If you prefer manual setup over the script:

```bash
# Full Stack Developer
git submodule update --init {product}-webapp {product}-docs

# Data Engineer/Scientist
git submodule update --init {product}-data {product}-docs

# DevOps Engineer
git submodule update --init {product}-infra {product}-docs

# Engineering Manager
git submodule update --init {product}-docs

# Product Owner
git submodule update --init --recursive  # All modules
```

## What Are Git Submodules?

Git submodules allow you to include one Git repository as a subdirectory of another. Think of them as "bookmarks" that point to specific commits in external repositories.

**Key concept**: The main repository doesn't contain the submodule's files—it contains a reference to a specific commit in the submodule repository.

## Typical Project Structure with Submodules

```
main-project/                (main repository)
├── README.md
├── .gitmodules
├── project-docs/            (submodule: documentation)
├── project-infra/           (submodule: infrastructure code)
└── project-webapp/          (submodule: web application)
```

## Basic Workflow

### 1. Cloning a Project with Submodules

```bash
# Option A: Clone with all submodules
git clone --recurse-submodules https://github.com/YOUR_USERNAME/main-project.git

# Option B: Clone then initialize submodules
git clone https://github.com/YOUR_USERNAME/main-project.git
cd main-project
git submodule update --init --recursive

# Option C: Clone only specific submodules you need
git clone https://github.com/YOUR_USERNAME/main-project.git
cd main-project
git submodule update --init project-webapp  # Only webapp
git submodule update --init project-docs    # Add docs
```

### 2. Making Changes to Submodules

**Always follow this pattern:**

```bash
# Example: Working on documentation
cd project-docs

# IMPORTANT: Check out a branch (avoid detached HEAD)
git checkout main
git pull origin main

# Make your changes
echo "# New Documentation" >> new-guide.md

# Commit and push changes
git add .
git commit -m "Add new documentation guide"
git push origin main

# Return to main project directory
cd ..

# Update main repository to point to new commit
git add project-docs
git commit -m "Update project-docs with new guide"
git push origin main
```

## Understanding Submodule States

### Reading `git status` Output

```bash
modified:   submodule-name (new commits)     # Submodule has new commits
modified:   submodule-name (modified content) # Uncommitted changes in submodule
modified:   submodule-name (untracked content) # New untracked files in submodule
```

### What Each State Means

- **`(new commits)`**: The submodule has moved forward, but main repo still points to old commit
- **`(modified content)`**: There are uncommitted changes in the submodule
- **`(untracked content)`**: New files exist but aren't tracked by Git

## Common Workflows

### Working on Documentation Only

```bash
# Clone and set up for docs work
git clone https://github.com/YOUR_USERNAME/main-project.git
cd main-project
git submodule update --init project-docs

# Work on docs
cd project-docs
git checkout main && git pull origin main
# Make changes, commit, push
git add . && git commit -m "Update docs" && git push origin main

# Update main project
cd ..
git add project-docs
git commit -m "Update documentation"
git push origin main
```

### Working on Web Application

```bash
# Clone and set up for webapp development
git clone https://github.com/YOUR_USERNAME/main-project.git
cd main-project
git submodule update --init project-webapp
git submodule update --init project-docs  # Often need docs for reference

# Work on webapp
cd project-webapp
git checkout main && git pull origin main
# Develop features, commit, push
git add . && git commit -m "Add new feature" && git push origin main

# Update main project
cd ..
git add project-webapp
git commit -m "Update webapp with new feature"
git push origin main
```

### Working on Infrastructure

```bash
# Clone and set up for infrastructure work
git clone https://github.com/YOUR_USERNAME/main-project.git
cd main-project
git submodule update --init project-infra

# Work on infrastructure
cd project-infra
git checkout main && git pull origin main
# Update configs, commit, push
git add . && git commit -m "Update infrastructure" && git push origin main

# Update main project
cd ..
git add project-infra
git commit -m "Update infrastructure configuration"
git push origin main
```

### Full Development Setup

```bash
# Clone everything for full development
git clone --recurse-submodules https://github.com/YOUR_USERNAME/main-project.git
cd main-project

# Ensure all submodules are on main branch
git submodule foreach 'git checkout main && git pull origin main'
```

## Troubleshooting Common Issues

### Problem: Detached HEAD State

**Symptoms:**
```bash
cd project-docs  # or any submodule
git status
# HEAD detached from abc1234
```

**Solution:**
```bash
# Check out a branch before making changes
git checkout main
git pull origin main
```

### Problem: Uncommitted Changes

**Symptoms:**
```bash
# From main project directory
git status
# modified: project-webapp (modified content)
```

**Solution:**
```bash
cd project-webapp
git status  # See what changed
git add .
git commit -m "Update webapp components"
git push origin main
cd ..
git add project-webapp
git commit -m "Update project-webapp submodule"
git push origin main
```

### Problem: Submodule Out of Sync

**Symptoms:**
```bash
git status
# modified: project-docs (new commits)
# modified: project-infra (new commits)
```

**Solution:**
```bash
# Option A: Update main repo to use latest submodule commits
git add project-docs project-infra
git commit -m "Update docs and infra submodules"
git push origin main

# Option B: Reset submodules to main repo's expected commits
git submodule update --force project-docs
git submodule update --force project-infra
```

## Best Practices

### 1. Always Work on Branches in Submodules

```bash
# Before making changes
cd submodule
git checkout main  # or your target branch
git pull origin main
```

### 2. Keep Submodules Simple

- Use submodules for distinct project components (docs, webapp, infra)
- Avoid complex dependencies between webapp and infra submodules
- Keep documentation submodules independent and reference-only

### 3. Document Submodule Workflow

Include this in your main project README:

```markdown
## Working with Project Submodules

### First-time setup
```bash
git clone --recurse-submodules https://github.com/YOUR_USERNAME/main-project.git
```

### Working on specific components
```bash
# For documentation work
git submodule update --init project-docs

# For web development
git submodule update --init project-webapp project-docs

# For infrastructure work
git submodule update --init project-infra
```

### Before making changes to any submodule
```bash
cd project-docs  # or project-webapp, project-infra
git checkout main
git pull origin main
```

### After making changes
```bash
git add . && git commit -m "changes" && git push
cd ..
git add project-docs  # or whichever submodule you modified
git commit -m "Update project submodule"
git push
```
```

### 4. Use Automation Scripts

Create helper scripts for common submodule operations:

```bash
#!/bin/bash
# update-submodules.sh

echo "Updating all project submodules..."
for submodule in project-docs project-webapp project-infra; do
    if [ -d "$submodule" ]; then
        echo "Updating $submodule..."
        cd "$submodule"
        git checkout main && git pull origin main
        cd ..
    fi
done

git add .
git commit -m "Update all project submodules to latest"
git push
echo "Project submodules updated!"
```

## Safety Scripts (Recommended)

GridPulse provides helper scripts to prevent common submodule issues:

### git-status-all.sh - Status Dashboard
Shows comprehensive status of umbrella + all submodules with color-coded warnings.

```bash
./scripts/git-status-all.sh
```

### git-safety-check.sh - Prevent Detached HEAD
Validates all repos are on branches, warns about detached HEAD states.

```bash
# Check status
./scripts/git-safety-check.sh

# Auto-fix by checking out branches
./scripts/git-safety-check.sh --fix
```

### git-sync-submodule.sh - Safe Commit & Sync
Automates the full workflow: commit submodule → push → update umbrella → push umbrella.

```bash
./scripts/git-sync-submodule.sh gridpulse-data "feat: Add timezone handling"
```

**Why use this?** Prevents the most common cause of lost work - forgetting to update umbrella reference after submodule commits.

## Quick Reference Commands

```bash
# Clone project with all submodules
git clone --recurse-submodules https://github.com/YOUR_USERNAME/main-project.git

# Clone project then add specific submodules
git clone https://github.com/YOUR_USERNAME/main-project.git
cd main-project
git submodule update --init project-webapp  # Add webapp only

# Initialize all submodules after clone
git submodule update --init --recursive

# Update submodules to latest
git submodule update --remote

# Check submodule status
git submodule status

# Work safely in submodule
cd project-docs && git checkout main && git pull

# Update main repo after submodule changes
git add project-docs && git commit -m "Update docs submodule"

# Check what's happening in all submodules
git submodule foreach 'echo "=== $name ===" && git status'
```

## When NOT to Use Submodules

Consider alternatives if:

- You need frequent cross-repository changes
- Your team is unfamiliar with Git submodules
- You need simple inclusion of external code (use Git subtree instead)
- The external repository changes frequently

## Alternative: Git Subtree

For simpler cases, consider Git subtree:

```bash
# Add external repo as subtree (copies files into your repo)
git subtree add --prefix=vendor/library https://github.com/user/library.git main --squash

# Update subtree
git subtree pull --prefix=vendor/library https://github.com/user/library.git main --squash
```

Subtrees are simpler but create larger repositories since they copy all files rather than just referencing them.

## Summary

Git submodules are powerful for multi-repository project structures but require discipline:

1. **Always checkout a branch** before making changes in any submodule
2. **Commit submodule changes first**, then update the main repository
3. **Use consistent workflows** across your team
4. **Clone only what you need** - docs team doesn't need infra, etc.

Remember: submodules are like bookmarks that point to specific commits. When you move the bookmark (make new commits), you need to update the main repository to point to the new location.

**Quick workflow reminder:**
```bash
# Work in submodule
cd project-webapp
git checkout main && git pull origin main
# make changes
git add . && git commit -m "changes" && git push origin main

# Update main project
cd ..
git add project-webapp
git commit -m "Update webapp"
git push origin main
```