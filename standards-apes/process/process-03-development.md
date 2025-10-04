---
inclusion: always
---

# Development Process Standards

All implementation must follow Test-Driven Development (TDD), "Tidy First" methodology, and mandatory feature branch workflow.

## TDD Methodology

- **Red → Green → Refactor Cycle**
  Always follow this sequence: write a failing test, implement minimal code to pass, then refactor
- **Start with Failing Tests**
  Write the simplest failing test that defines a small increment of functionality
- **Minimal Implementation**
  Write just enough code to make the test pass - no more
- **Meaningful Test Names**
  Use descriptive test names that describe behavior (e.g., "shouldSumTwoPositiveNumbers")
- **Clear Test Failures**
  Make test failures informative and actionable

## Tidy First Approach

Separate all changes into two distinct types:

- **Structural Changes**
  Rearranging code without changing behavior (renaming, extracting methods, moving code)
- **Behavioral Changes**
  Adding or modifying actual functionality

**Critical Rules:**

- Never mix structural and behavioral changes in the same commit
- Always make structural changes first when both types are needed
- Validate structural changes don't alter behavior by running tests before and after

## Feature Branch Workflow

### Mandatory Development Process
**Context**: This is the required, non-negotiable workflow for all development. It is designed to be followed precisely by human developers and AI agents. Deviation is not permitted.

#### Pre-Flight Check: Do Not Start Work
Before writing any code, you must confirm the following three artifacts exist:
1. A `module-docs/modules/02-infra/specs/reponame-XXX.md` file
2. A corresponding GitHub Issue
3. A local feature branch named `feature/reponame-XXX-description`

**An agent must not proceed to development if these three items are not in place.**

#### The 10-Step Development Cycle

**Step 1: Spec Creation**
- **Action**: Create the spec file following standards-01-spec.md format
- **Rule**: No work may begin until this spec is created and outlines the technical requirements

**Step 2: Issue Creation**
- **Action**: Create a corresponding GitHub issue for public tracking
- **Rule**: The issue must link to the spec file

**Step 3: Feature Branch Creation**
- **Action**: Create a feature branch from `main`
- **Command**: `git checkout -b feature/reponame-XXX-description`
- **Rule**: You **must not** commit directly to the `main` branch

**Step 4: Development**
- **Action**: Perform all development work on the feature branch
- **Rule**: Commit frequently with messages that reference the spec and issue IDs

**Step 5: Pull Request Creation**
- **Action**: When development is complete, create a Pull Request (PR)
- **Rule**: The PR description **must** link to the spec and the issue. This is not optional.

**Step 6: Review Process**
- **Action**: Request review from designated reviewer (architect, tech lead, or senior developer)
- **Rule**: External review and approval required before merge - no self-merging allowed

**Step 7: Address Review Feedback**
- **Action**: Make requested changes and push additional commits to the feature branch
- **Rule**: All review comments must be addressed before approval

**Step 8: Merge and Clean Up**
- **Action**: Reviewer performs squash merge after approval, then delete the feature branch
- **Rule**: Only the reviewer can merge the PR - original author cannot self-merge

**Step 9: Deployment Pipeline (Post-Merge)**
- **Action**: Deploy to test environment and validate, then deploy to production
- **Rule**: **"Done means done"** - Features are not complete until running in production

**Step 10: Final Status Updates (Completion Confirmation)**
- **Action**: Update spec status to ✅ Completed only after successful production deployment
- **Rule**: Work is not considered "done" until deployed and validated in production. **No exceptions.**

## Commit Discipline

Only commit when:

- **All** tests are passing
- **All** compiler/linter warnings are resolved
- The change represents a single logical unit of work
- Commit messages clearly state whether the commit contains structural or behavioral changes
- Use small, frequent commits rather than large, infrequent ones
- **Working on a feature branch** - Never commit directly to main

### Enhanced Commit Message Format

Include spec ID and GitHub issue number for traceability:

```bash
# ✅ Include reponame-XXX, GitHub issue number, and context when applicable
git commit -m "feat(dashboard): add real-time data display (reponame-123, #45)"
git commit -m "fix(auth): resolve loading race condition (reponame-456, #78)"
git commit -m "docs(api): update integration guide (reponame-202, #91)"

# For structural changes (Tidy First)
git commit -m "refactor(auth): extract validation logic (reponame-456, #78)"

# For behavioral changes
git commit -m "feat(auth): add password reset flow (reponame-456, #78)"
```

## Code Quality Standards

- Remove duplication ruthlessly
- Express intent clearly through naming and structure
- Make dependencies explicit
- Keep methods small and focused on a single responsibility
- Minimize state and side effects
- Use the simplest solution that could possibly work

## Refactoring Guidelines

- Refactor only when tests are passing (in the "Green" phase)
- Use established refactoring patterns with their proper names
- Make one refactoring change at a time
- Run tests after each refactoring step
- Prioritize refactorings that remove duplication or improve clarity

## Development Quality Gates

Use this checklist before requesting PR review:

**Spec Compliance:**
- [ ] All spec requirements satisfied
- [ ] Definition of done criteria met
- [ ] Implementation matches technical overview

**Code Quality:**
- [ ] No breaking changes introduced
- [ ] Code follows established patterns and conventions
- [ ] Error handling appropriate for scope
- [ ] Performance considerations addressed

**Documentation & Integration:**
- [ ] Documentation updated as needed
- [ ] Cross-references and links functional
- [ ] Commit messages follow conventional format
- [ ] PR description comprehensive and clear

**Testing & Validation:**
- [ ] Tests pass (when applicable)
- [ ] Manual validation completed
- [ ] No obvious regressions introduced
- [ ] Feature works as specified

**Repository Standards:**
- [ ] Branch naming follows convention (feature/reponame-XXX-description)
- [ ] No direct commits to main
- [ ] GitHub issue properly linked
- [ ] PR ready for external review
- [ ] Reviewer assigned to PR

## Review Process Requirements

**For Reviewers:**
- [ ] All code quality standards met
- [ ] Security considerations addressed
- [ ] Performance impact assessed
- [ ] Breaking changes identified and documented
- [ ] Tests provide adequate coverage
- [ ] Documentation updated appropriately

## Post-Merge Deployment Validation

**Deployment & Production Readiness:**
- [ ] Test environment deployment successful
- [ ] Test environment validation passed
- [ ] Production deployment successful
- [ ] Production environment validation passed
- [ ] Health checks responding correctly
- [ ] Performance meets production requirements

**"Done Means Done" Confirmation:**
- [ ] Feature accessible and functional in production
- [ ] No rollback required after deployment
- [ ] Monitoring confirms stable operation
- [ ] Spec marked ✅ Completed only after production validation
