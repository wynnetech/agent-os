---
description: Analyze Umbrella Repository & Generate Agent OS Structure
globs:
alwaysApply: false
version: 1.0
encoding: UTF-8
---

# Analyze Umbrella Repository & Generate Agent OS Structure

## Overview

Analyze an existing umbrella repository with submodules, extract product information, and generate Agent OS structure including epics from existing feature documentation.

<pre_flight_check>
  EXECUTE: @.agent-os/instructions/meta/pre-flight.md
</pre_flight_check>

<process_flow>

<step number="1" subagent="context-fetcher" name="scan_umbrella_repository">

### Step 1: Scan Umbrella Repository

Use the context-fetcher subagent to analyze the umbrella repository structure and identify key components.

<repository_analysis>
  READ umbrella README.md to understand:
  - Project name and purpose
  - Repository structure
  - Submodule organization
  - Technology stack overview
  - Development approach

  IDENTIFY submodules by reading .gitmodules:
  - List all submodule paths
  - Determine submodule purposes (webapp, data, infra, docs, etc.)
  - Note which are code modules vs documentation modules
</repository_analysis>

<critical_checks>
  VERIFY umbrella structure:
  - Confirm this is an umbrella/parent repository
  - Identify all submodule directories
  - Check for existing documentation structure
  - Look for existing feature definitions

  IF not umbrella repository:
    INFORM user this instruction is for umbrella repos only
    SUGGEST using @.agent-os/instructions/core/plan-product.md instead
    EXIT
</critical_checks>

</step>

<step number="2" subagent="context-fetcher" name="scan_all_submodules">

### Step 2: Scan All Submodules

Use the context-fetcher subagent to analyze each submodule for implementation status and capabilities.

<submodule_analysis>
  FOR EACH code submodule (not docs):
    READ submodule README.md
    CHECK for existing specs in docs/specs/ directory
    READ docs/specs/status.md if exists
    IDENTIFY:
      - Submodule purpose and responsibilities
      - Current implementation status
      - Completed features
      - In-progress work
      - Tech stack specific to this module
</submodule_analysis>

<status_aggregation>
  CREATE summary of implementation across all modules:
  - Completed features per module
  - Active development per module
  - Planned features per module
  - Overall product maturity
</status_aggregation>

</step>

<step number="3" subagent="context-fetcher" name="read_existing_documentation">

### Step 3: Read Existing Documentation

Use the context-fetcher subagent to gather existing product documentation and feature definitions.

<documentation_sources>
  LOOK FOR documentation in typical locations:
  - [project-name]-docs/product/prd/
  - [project-name]-docs/product/requirements/
  - [project-name]-docs/product/architecture/
  - [project-name]-docs/standards/
  - docs/ directory in umbrella
  - Any README files

  SPECIFICALLY READ:
  - Feature definitions (often in prd/features/ or similar)
  - Product requirements documents
  - Architecture documentation
  - Technical standards
  - Process documentation
</documentation_sources>

<feature_identification>
  IDENTIFY existing features/epics:
  - Look for feature-*.md files
  - Look for PRD documents describing major features
  - Look for roadmap items
  - Compile list of features to convert to epics
</feature_identification>

</step>

<step number="4" subagent="file-creator" name="create_product_structure">

### Step 4: Create .agent-os/product/ Structure

Use the file-creator subagent to create the Agent OS product directory in the umbrella repository.

<directory_creation>
  CREATE directory structure:
  .agent-os/
  └── product/

  Location: Root of umbrella repository
  Purpose: Product-level documentation for entire system
</directory_creation>

</step>

<step number="5" subagent="file-creator" name="generate_mission_files">

### Step 5: Generate mission.md + mission-lite.md

Use the file-creator subagent to create product mission files from existing documentation.

<mission_file_template>
  CREATE .agent-os/product/mission.md:

  Extract from existing docs:
  - Product name and pitch
  - Target users
  - Problems solved
  - Key differentiators
  - Core features/capabilities

  Format as:
  # Product Mission

  ## Pitch
  [PRODUCT_NAME] is a [TYPE] that helps [USERS] [SOLVE_PROBLEM] by providing [VALUE_PROP].

  ## Users
  [TARGET_USER_DESCRIPTIONS]

  ## The Problem
  [PROBLEMS_BEING_SOLVED]

  ## Differentiators
  [WHAT_MAKES_THIS_UNIQUE]

  ## Key Features
  [CORE_CAPABILITIES]
</mission_file_template>

<mission_lite_template>
  CREATE .agent-os/product/mission-lite.md:

  Condense mission.md to 50 lines max:
  - 1-2 sentence pitch
  - 2-3 sentence value summary
  - Link to full mission.md

  Example:
  [PRODUCT_NAME] is a [BRIEF_DESCRIPTION].

  [VALUE_PROPOSITION_AND_TARGET_USERS]

  **Full Mission:** See [@mission.md](./mission.md)
</mission_lite_template>

</step>

<step number="6" subagent="file-creator" name="generate_tech_stack">

### Step 6: Generate tech-stack.md

Use the file-creator subagent to create consolidated tech stack documentation.

<tech_stack_extraction>
  GATHER tech stack from:
  - Umbrella README.md
  - Each submodule's tech stack
  - Architecture documentation
  - Package.json, requirements.txt, etc.

  CREATE .agent-os/product/tech-stack.md:

  # Technical Stack

  ## Architecture Overview
  [HIGH_LEVEL_ARCHITECTURE_DESCRIPTION]

  ## Components
  ### [COMPONENT_NAME] ([SUBMODULE_NAME])
  - **Framework:** [FRAMEWORK]
  - **Language:** [LANGUAGE]
  - **Key Libraries:** [LIBRARIES]
  - **Database:** [IF_APPLICABLE]

  ## Infrastructure
  [DEPLOYMENT_AND_INFRASTRUCTURE_DETAILS]

  ## Development
  [DEV_TOOLS_AND_PROCESSES]
</tech_stack_extraction>

</step>

<step number="7" subagent="file-creator" name="generate_roadmap">

### Step 7: Generate roadmap.md (Consolidated)

Use the file-creator subagent to create umbrella-level roadmap consolidating all module status.

<roadmap_generation>
  CREATE .agent-os/product/roadmap.md:

  Aggregate from all modules:
  - Phase 0: Completed (from all module status.md completed sections)
  - Phase 1: In Progress (from all module status.md active sections)
  - Phase 2+: Planned (from roadmap docs and epic backlog)

  Format:
  # Product Roadmap

  ## Phase 0: Completed

  ### [MODULE_NAME] Completions
  - [x] [COMPLETED_FEATURE_1] ([SPEC_ID])
  - [x] [COMPLETED_FEATURE_2] ([SPEC_ID])

  ### [ANOTHER_MODULE] Completions
  - [x] [COMPLETED_FEATURE_3] ([SPEC_ID])

  ## Phase 1: In Progress

  ### [MODULE_NAME] Active Work
  - [ ] [IN_PROGRESS_FEATURE] ([SPEC_ID])

  ## Phase 2: Planned

  ### Upcoming Epics
  - [ ] [PLANNED_EPIC_1]
  - [ ] [PLANNED_EPIC_2]
</roadmap_generation>

<consolidation_logic>
  For each module's status.md:
  - Extract completed specs → Phase 0
  - Extract in-progress specs → Phase 1
  - Extract backlog specs → Phase 2

  For existing feature docs:
  - Determine implementation status
  - Place in appropriate phase
  - Link to epic if created
</consolidation_logic>

</step>

<step number="8" subagent="file-creator" name="create_epic_stubs">

### Step 8: Create Epic Stubs from Existing Features

Use the file-creator subagent to create epic stubs for each existing feature.

<epic_stub_creation>
  FOR EACH feature found in step 3:
    CREATE .agent-os/epics/[DATE]-[FEATURE_NAME]/epic.md

    Base content on existing feature documentation:
    - Copy user stories from feature doc
    - Extract scope and requirements
    - Identify which components implement this feature
    - Add Component Specs section with links

    FORMAT:
    # Epic: [FEATURE_NAME]

    > Created: [TODAY]
    > Status: [New | In Progress | Completed based on implementation]
    > Source: Migrated from [ORIGINAL_FEATURE_DOC_PATH]

    ## Overview
    [FROM_EXISTING_FEATURE_DOC]

    ## User Stories
    [FROM_EXISTING_FEATURE_DOC]

    ## Epic Scope
    [FROM_EXISTING_FEATURE_DOC]

    ## Component Specs
    - [x] **[module-name]**: @../../../[module-name]/.agent-os/specs/[SPEC_ID]/ (if exists)
    - [ ] **[module-name]**: (pending spec creation)

    [REST_OF_TEMPLATE_FROM_CREATE_EPIC]
</epic_stub_creation>

<spec_linking>
  For each epic:
    CHECK if related specs exist in submodules
    IF spec exists:
      LINK it in Component Specs section with [x]
    ELSE:
      MARK as [ ] pending
</spec_linking>

</step>

<step number="9" name="user_review">

### Step 9: User Review

Present created structure and request user review.

<review_request>
  I've analyzed the umbrella repository and created Agent OS structure:

  **Created in umbrella repository:**
  - Product Mission: @.agent-os/product/mission.md
  - Mission Summary: @.agent-os/product/mission-lite.md
  - Tech Stack: @.agent-os/product/tech-stack.md
  - Consolidated Roadmap: @.agent-os/product/roadmap.md

  **Epics created:**
  [LIST_EACH_EPIC_WITH_PATH]

  **Status:**
  - [X] modules analyzed
  - [Y] features converted to epics
  - [Z] existing specs linked

  **Next steps:**
  1. Review generated files for accuracy
  2. Update epic Component Specs sections as needed
  3. Create missing component specs using /create-spec
  4. Consider deprecating original feature documentation once migrated

  Please review and let me know if adjustments are needed.
</review_request>

<migration_notes>
  Provide guidance on completing migration:

  **To complete Agent OS migration:**
  1. ✓ Umbrella .agent-os/product/ created
  2. ✓ Epics created from features
  3. ⏭ Create component .agent-os/ structures (if not exists)
  4. ⏭ Link all existing specs to parent epics
  5. ⏭ Migrate standards to agent-os repository
  6. ⏭ Deprecate original docs repository

  **Original documentation:**
  - Can be archived after verification
  - Keep as reference during transition
  - Links preserved in epic "Source:" field
</migration_notes>

</step>

</process_flow>

<post_flight_check>
  EXECUTE: @.agent-os/instructions/meta/post-flight.md
</post_flight_check>

<analysis_summary>
  ## Analysis Approach

  This instruction analyzes existing umbrella repositories and:
  1. Preserves existing work (doesn't overwrite)
  2. Consolidates scattered documentation
  3. Creates bidirectional epic ↔ spec links
  4. Provides migration path from old structure to Agent OS

  **Context Efficiency:**
  - Generates lite files for minimal context
  - Consolidates roadmap for single status view
  - Enables role-based context loading after setup
</analysis_summary>
