<img width="1280" height="640" alt="agent-os-og" src="https://github.com/user-attachments/assets/f70671a2-66e8-4c80-8998-d4318af55d10" />

## Your system for spec-driven agentic development.

[Agent OS](https://buildermethods.com/agent-os) transforms AI coding agents from confused interns into productive developers. With structured workflows that capture your standards, your stack, and the unique details of your codebase, Agent OS gives your agents the specs they need to ship quality code on the first try—not the fifth.

Use it with:

✅ Claude Code, Cursor, or any other AI coding tool.

✅ New products or established codebases.

✅ Big features, small fixes, or anything in between.

✅ Any language or framework.

✅ Single repos or multi-repo umbrella architectures with git submodules.

---

### Key Concepts

**Work Item Hierarchy:**
- **Epic** - Cross-component umbrella-level features (lives in `.agent-os/epics/`)
- **User Stories** - High-level user needs within epics
- **Spec** - Component-level implementation details (lives in `[component]/.agent-os/specs/`)
- **Task** - Granular implementation step from `/create-tasks`
- **Subtask** - Individual file or function-level change

**Umbrella Architecture Support:**
- Role-based context loading for 90% context reduction
- Epics coordinate cross-component features
- Specs remain component-level only
- Bidirectional linking between epics and component specs
- Just-in-time standards loading based on task requirements

---

### Documentation & Installation

Docs, installation, useage, & best practices 👉 [It's all here](https://buildermethods.com/agent-os)

---

### Created by Brian Casel @ Builder Methods

Created by Brian Casel, the creator of [Builder Methods](https://buildermethods.com), where Brian helps professional software developers and teams build with AI.

Get Brian's free resources on building with AI:
- [Builder Briefing newsletter](https://buildermethods.com)
- [YouTube](https://youtube.com/@briancasel)

