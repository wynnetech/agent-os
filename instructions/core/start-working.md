---
description: Role-Based Context Loading for Agent OS
globs:
alwaysApply: false
version: 1.0
encoding: UTF-8
---

# Role-Based Context Loading

## Overview

Load minimal initial context based on developer role, then provide just-in-time standards loading as needed. Achieves ~90% context reduction vs traditional "read all standards" approaches.

<pre_flight_check>
  EXECUTE: @.agent-os/instructions/meta/pre-flight.md
</pre_flight_check>

<process_flow>

<step number="1" subagent="context-fetcher" name="role_assignment_and_context_loading">

### Step 1: Role Assignment & Load Role-Specific Context

Use the context-fetcher subagent to determine the developer role and load only the minimal context required for that role.

<role_determination>
  IF role provided as argument:
    USE provided role
  ELSE:
    ASK user: "What is your role? (full-stack | data-engineer | devops | engineering-manager | product-owner)"
    WAIT for response
    STORE role for subsequent steps
</role_determination>

<context_loading>
  READ @agent-os/roles.yml
  FIND role section
  LOAD files from initial_context list for this role
</context_loading>

<role_specific_context>

**IF role == "full-stack":**
```
READ in this exact order:
1. @.agent-os/product/mission-lite.md
2. @gridpulse-webapp/.agent-os/product/mission-lite.md
3. @.agent-os/product/roadmap.md (current phase only)
4. @agent-os/standards-gridpulse/standards-lite.md

Total expected: ~295 lines
```

**IF role == "data-engineer":**
```
READ in this exact order:
1. @.agent-os/product/mission-lite.md
2. @gridpulse-data/.agent-os/product/mission-lite.md
3. @.agent-os/product/roadmap.md (current phase only)
4. @agent-os/standards-gridpulse/standards-lite.md

Total expected: ~295 lines
```

**IF role == "devops":**
```
READ in this exact order:
1. @.agent-os/product/mission-lite.md
2. @gridpulse-infra/.agent-os/product/mission-lite.md
3. @gridpulse-infra/README.md (Terraform setup, SOPS workflow, config structure)
4. @.agent-os/product/roadmap.md (current phase only)
5. @agent-os/standards-gridpulse/standards-lite.md

Total expected: ~450 lines
```

**IF role == "engineering-manager":**
```
READ in this exact order:
1. @.agent-os/product/mission-lite.md
2. @.agent-os/product/roadmap.md
3. @agent-os/standards-gridpulse/standards-lite.md

Total expected: ~200 lines
Note: No component context - docs only access
```

**IF role == "product-owner":**
```
READ in this exact order:
1. @.agent-os/product/mission-lite.md
2. @gridpulse-webapp/.agent-os/product/mission-lite.md
3. @gridpulse-data/.agent-os/product/mission-lite.md
4. @gridpulse-infra/.agent-os/product/mission-lite.md
5. @.agent-os/product/roadmap.md

Total expected: ~240 lines
Note: All component context, no standards-lite (read-only role)
```

</role_specific_context>

<critical_instruction>
  DO NOT read any files beyond those explicitly listed above for the role.
  DO NOT read full standards documents at this stage.
  DO NOT read specs or detailed documentation yet.

  The goal is minimal initial context (~200-300 lines max).
</critical_instruction>

</step>

<step number="2" name="environment_setup">

### Step 2: Environment Setup

Execute the existing setup-developer.sh script to initialize role-specific submodules.

<setup_execution>
  LOCATE script: ./scripts/setup-developer.sh

  IF script exists:
    EXECUTE: ./scripts/setup-developer.sh [ROLE_FROM_STEP_1]
    WAIT for completion
    VERIFY submodules initialized
  ELSE:
    INFORM user: "setup-developer.sh not found. Manual submodule initialization may be required."
    PROVIDE manual commands based on role from roles.yml
</setup_execution>

<manual_fallback>
  IF script not available, provide manual setup:

  **For full-stack:**
  ```bash
  git submodule update --init gridpulse-webapp gridpulse-docs
  ```

  **For data-engineer:**
  ```bash
  git submodule update --init gridpulse-data gridpulse-docs
  ```

  **For devops:**
  ```bash
  git submodule update --init gridpulse-infra gridpulse-docs
  ```

  **For product-owner:**
  ```bash
  git submodule update --init --recursive
  ```
</manual_fallback>

</step>

<step number="3" subagent="context-fetcher" name="status_check_and_planning">

### Step 3: Status Check & Planning

Use the context-fetcher subagent to check current status and identify next steps.

<status_checks>
  READ role-specific module status:

  **If full-stack:**
    - READ @gridpulse-webapp/docs/specs/status.md

  **If data-engineer:**
    - READ @gridpulse-data/docs/specs/status.md

  **If devops:**
    - READ @gridpulse-infra/docs/specs/status.md

  **If engineering-manager:**
    - READ all module status files
    - SUMMARIZE cross-module status

  **If product-owner:**
    - READ @.agent-os/product/roadmap.md (full file, not just current phase)
    - READ all module status files
    - PROVIDE comprehensive status overview
</status_checks>

<planning_analysis>
  Based on role and current status:
  1. IDENTIFY active tasks or next logical work
  2. CHECK for blockers or dependencies
  3. DETERMINE if new work can start or existing work should continue
  4. PREPARE recommendations for user
</planning_analysis>

</step>

<step number="4" name="present_plan">

### Step 4: Present Plan to User

Provide a clear, concise plan based on role and current status.

<plan_template>
  ## 📋 Ready to Work - [ROLE]

  **Current Status:**
  [SUMMARY_OF_STATUS_FROM_STEP_3]

  **Recommended Next Steps:**
  1. [SPECIFIC_RECOMMENDATION_1]
  2. [SPECIFIC_RECOMMENDATION_2]

  **What I can help with:**
  [ROLE_SPECIFIC_CAPABILITIES]

  What would you like to work on?
</plan_template>

<role_specific_capabilities>
  **full-stack:**
    - Create webapp specs
    - Implement UI components
    - Build API endpoints
    - Run tests

  **data-engineer:**
    - Create data pipeline specs
    - Implement data services
    - Build analytics features
    - Optimize queries

  **devops:**
    - Create infrastructure specs
    - Configure deployments
    - Manage environments
    - Monitor systems

  **engineering-manager:**
    - Review processes
    - Update standards
    - Coordinate cross-team work
    - Track overall progress

  **product-owner:**
    - Update roadmap
    - Track feature completion
    - Create epics
    - Prioritize work
</role_specific_capabilities>

</step>

<step number="5" name="jit_standards_loading">

### Step 5: Just-in-Time Standards Loading (Conditional)

When user begins specific work, load relevant full standards from roles.yml jit_standards section.

<conditional_loading>
  READ @agent-os/roles.yml jit_standards for current role

  **IF task_type == "create_spec":**
    READ jit_standards.spec file
    Example: @agent-os/standards-gridpulse/development/standards-01-spec.md

  **IF task_type == "react_development":**
    READ jit_standards.react file
    Example: @agent-os/standards-gridpulse/tech/tech-03-react-router.md

  **IF task_type == "deployment":**
    READ jit_standards.containers file
    Example: @agent-os/standards-gridpulse/development/container-deployment.md

  **IF task_type == "terraform":**
    READ jit_standards.terraform file
    Example: @agent-os/standards-gridpulse/tech/tech-01-terraform.md

  **IF task_type == "aws_infrastructure":**
    READ jit_standards.aws file
    Example: @agent-os/standards-gridpulse/tech/tech-02-aws.md
</conditional_loading>

<loading_trigger>
  Standards are loaded ONLY when:
  1. User explicitly starts a task that requires them
  2. Agent is about to execute work needing specific standards
  3. User asks to read/review specific standards

  DO NOT pre-emptively load standards "just in case"
</loading_trigger>

<confirmation_message>
  When loading JIT standards, inform user:
  "Loading [STANDARD_NAME] for [TASK_TYPE]..."

  This makes the context loading transparent and intentional.
</confirmation_message>

</step>

</process_flow>

<post_flight_check>
  EXECUTE: @.agent-os/instructions/meta/post-flight.md
</post_flight_check>

<context_efficiency_summary>
  ## Context Loading Summary

  **Initial Load:** 200-300 lines (role-specific lite files)
  **JIT Load:** Only when needed for specific tasks
  **Total Reduction:** ~90% vs traditional "read all standards" approach

  **Traditional approach:** ~3,000 lines upfront
  **This approach:** ~300 lines initial + targeted loading
</context_efficiency_summary>
