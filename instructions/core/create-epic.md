---
description: Epic Creation Rules for Agent OS
globs:
alwaysApply: false
version: 1.0
encoding: UTF-8
---

# Epic Creation Rules

## Overview

Generate detailed cross-component epic specifications for umbrella-level features aligned with product roadmap and mission.

<pre_flight_check>
  EXECUTE: @.agent-os/instructions/meta/pre-flight.md
</pre_flight_check>

<process_flow>

<step number="1" subagent="context-fetcher" name="epic_initiation">

### Step 1: Epic Initiation

Use the context-fetcher subagent to identify epic initiation method by either finding the next uncompleted roadmap item when user asks "what's next?" or accepting a specific epic idea from the user.

<option_a_flow>
  <trigger_phrases>
    - "what's next?"
  </trigger_phrases>
  <actions>
    1. CHECK @.agent-os/product/roadmap.md
    2. FIND next uncompleted epic or cross-component feature
    3. SUGGEST item to user
    4. WAIT for approval
  </actions>
</option_a_flow>

<option_b_flow>
  <trigger>user describes specific epic idea</trigger>
  <accept>any format, length, or detail level</accept>
  <proceed>to context gathering</proceed>
</option_b_flow>

</step>

<step number="2" subagent="context-fetcher" name="context_gathering">

### Step 2: Context Gathering (Conditional)

Use the context-fetcher subagent to read @.agent-os/product/mission-lite.md and @.agent-os/product/tech-stack.md only if not already in context to ensure minimal context for epic alignment.

<conditional_logic>
  IF both mission-lite.md AND tech-stack.md already read in current context:
    SKIP this entire step
    PROCEED to step 3
  ELSE:
    READ only files not already in context:
      - mission-lite.md (if not in context)
      - tech-stack.md (if not in context)
    CONTINUE with context analysis
</conditional_logic>

<context_analysis>
  <mission_lite>core product purpose and value</mission_lite>
  <tech_stack>technical requirements and architecture</tech_stack>
</context_analysis>

</step>

<step number="3" subagent="context-fetcher" name="requirements_clarification">

### Step 3: Requirements Clarification

Use the context-fetcher subagent to clarify epic scope, component mapping, and cross-component considerations by asking numbered questions as needed.

<clarification_areas>
  <scope>
    - epic_scope: what is included at epic level
    - out_of_scope: what is excluded (optional)
    - cross_component_impact: which components are affected
  </scope>
  <component_mapping>
    - webapp_responsibilities: what webapp implements
    - data_responsibilities: what data implements
    - infra_responsibilities: what infra implements
  </component_mapping>
  <user_stories>
    - primary_workflows: 1-3 key user workflows
    - user_problems: problems being solved
    - expected_outcomes: measurable outcomes
  </user_stories>
</clarification_areas>

<decision_tree>
  IF clarification_needed:
    ASK numbered_questions
    WAIT for_user_response
  ELSE:
    PROCEED to_date_determination
</decision_tree>

</step>

<step number="4" subagent="date-checker" name="date_determination">

### Step 4: Date Determination

Use the date-checker subagent to determine the current date in YYYY-MM-DD format for folder naming. The subagent will output today's date which will be used in subsequent steps.

<subagent_output>
  The date-checker subagent will provide the current date in YYYY-MM-DD format at the end of its response. Store this date for use in folder naming in step 5.
</subagent_output>

</step>

<step number="5" subagent="file-creator" name="epic_folder_creation">

### Step 5: Epic Folder Creation

Use the file-creator subagent to create directory: .agent-os/epics/YYYY-MM-DD-epic-name/ using the date from step 4.

Use kebab-case for epic name. Maximum 5 words in name.

<folder_naming>
  <format>YYYY-MM-DD-epic-name</format>
  <date>use stored date from step 4</date>
  <name_constraints>
    - max_words: 5
    - style: kebab-case
    - descriptive: true
  </name_constraints>
</folder_naming>

<example_names>
  - 2025-09-30-user-authentication
  - 2025-10-01-data-visualization-dashboard
  - 2025-10-02-api-rate-limiting
</example_names>

</step>

<step number="6" subagent="file-creator" name="create_epic_md">

### Step 6: Create epic.md

Use the file-creator subagent to create the file: .agent-os/epics/YYYY-MM-DD-epic-name/epic.md using this template:

<file_template>
  <header>
    # Epic: [EPIC_NAME]

    > Created: [CURRENT_DATE]
    > Status: New
  </header>
  <required_sections>
    - Overview
    - User Stories
    - Epic Scope
    - Out of Scope
    - Success Metrics
    - Functional Requirements
    - Acceptance Criteria
    - Component Specs
    - Dependencies
    - Implementation Status
  </required_sections>
</file_template>

<section name="overview">
  <template>
    ## Overview

    [1-2_SENTENCE_EPIC_GOAL_AND_OBJECTIVE]
  </template>
  <constraints>
    - length: 1-2 sentences
    - content: cross-component feature goal
    - perspective: product-level, not component-level
  </constraints>
  <example>
    Implement a comprehensive user authentication system across all GridPulse components to enable secure access control and personalized experiences. This epic delivers login, password reset, and session management capabilities spanning webapp UI, data services, and infrastructure.
  </example>
</section>

<section name="user_stories">
  <template>
    ## User Stories

    ### [STORY_TITLE]

    As a [USER_TYPE], I want to [ACTION], so that [BENEFIT].

    [DETAILED_WORKFLOW_DESCRIPTION]

    **Maps to components:**
    - [COMPONENT_NAME]: [WHAT_THIS_COMPONENT_IMPLEMENTS]
    - [COMPONENT_NAME]: [WHAT_THIS_COMPONENT_IMPLEMENTS]
  </template>
  <constraints>
    - count: 1-3 stories
    - include: workflow and problem solved
    - format: title + story + details + component mapping
    - component_mapping: required for each story
  </constraints>
  <example>
    ### User Login Story

    As a GridPulse user, I want to log in with my credentials, so that I can access my personalized dashboard and settings.

    Users navigate to the login page, enter their email and password, and click "Sign In". The system validates credentials, creates a session, and redirects to their dashboard. Failed attempts show clear error messages.

    **Maps to components:**
    - gridpulse-webapp: Login form UI, session state management, protected routes
    - gridpulse-data: Authentication service, credential validation, session storage
    - gridpulse-infra: Authentication infrastructure, session store, security policies
  </example>
</section>

<section name="epic_scope">
  <template>
    ## Epic Scope

    What this epic includes:
    1. [SCOPE_ITEM_1]
    2. [SCOPE_ITEM_2]
    3. [SCOPE_ITEM_3]
  </template>
  <constraints>
    - count: 3-7 scope items
    - format: numbered list
    - description: one sentence each
    - level: high-level capabilities, not implementation details
  </constraints>
  <example>
    What this epic includes:
    1. User login with email and password
    2. Password reset via email verification
    3. Session management across components
    4. Protected route access control
    5. Logout functionality
  </example>
</section>

<section name="out_of_scope">
  <template>
    ## Out of Scope

    - [EXCLUDED_FUNCTIONALITY_1]
    - [EXCLUDED_FUNCTIONALITY_2]
  </template>
  <purpose>explicitly exclude functionalities that might be assumed but are not included</purpose>
  <example>
    - Social media login (OAuth)
    - Two-factor authentication
    - Role-based access control (separate epic)
    - User registration (separate epic)
  </example>
</section>

<section name="success_metrics">
  <template>
    ## Success Metrics

    - [MEASURABLE_METRIC_1]
    - [MEASURABLE_METRIC_2]
    - [MEASURABLE_METRIC_3]
  </template>
  <constraints>
    - count: 2-5 metrics
    - format: bulleted list
    - content: quantifiable, measurable outcomes
  </constraints>
  <example>
    - ≥95% successful login rate
    - Password reset completion ≤60 seconds
    - Zero credential exposure incidents
    - Session persistence across browser restarts
  </example>
</section>

<section name="functional_requirements">
  <template>
    ## Functional Requirements

    **[REQUIREMENT_CATEGORY]:**
    - [SPECIFIC_REQUIREMENT]
    - [SPECIFIC_REQUIREMENT]

    **[REQUIREMENT_CATEGORY]:**
    - [SPECIFIC_REQUIREMENT]
  </template>
  <purpose>technical and functional details of epic implementation</purpose>
  <example>
    **Authentication Flow:**
    - Email/password credential validation
    - Secure password hashing (bcrypt or equivalent)
    - Session token generation and validation
    - Failed login attempt tracking

    **Password Reset:**
    - Time-limited reset tokens (1 hour expiration)
    - Email delivery confirmation
    - Password strength validation
  </example>
</section>

<section name="acceptance_criteria">
  <template>
    ## Acceptance Criteria

    - [TESTABLE_CRITERION_1]
    - [TESTABLE_CRITERION_2]
    - [TESTABLE_CRITERION_3]
  </template>
  <constraints>
    - count: 3-8 criteria
    - format: bulleted list
    - content: testable, verifiable conditions
  </constraints>
  <example>
    - Users can log in with valid credentials
    - Invalid credentials show appropriate error messages
    - Sessions persist across browser refreshes
    - Password reset emails arrive within 2 minutes
    - Reset links expire after 1 hour
    - Protected routes redirect unauthenticated users to login
  </example>
</section>

<section name="component_specs">
  <template>
    ## Component Specs

    - [ ] **[component-name]**: @../../../[component-name]/.agent-os/specs/YYYY-MM-DD-spec-name/
    - [ ] **[component-name]**: @../../../[component-name]/.agent-os/specs/YYYY-MM-DD-spec-name/
  </template>
  <purpose>track component-level spec creation and completion with bidirectional links</purpose>
  <constraints>
    - format: checkboxes with component name and relative path
    - initial_state: unchecked (specs created later)
    - update: check off as component specs are created and completed
  </constraints>
  <example>
    ## Component Specs

    - [ ] **gridpulse-webapp**: @../../../gridpulse-webapp/.agent-os/specs/2025-09-30-auth-ui/
    - [ ] **gridpulse-data**: @../../../gridpulse-data/.agent-os/specs/2025-09-30-auth-service/
    - [ ] **gridpulse-infra**: @../../../gridpulse-infra/.agent-os/specs/2025-09-30-auth-infrastructure/
  </example>
</section>

<section name="dependencies">
  <template>
    ## Dependencies

    - [DEPENDENCY_DESCRIPTION]
    - [DEPENDENCY_DESCRIPTION]
  </template>
  <purpose>list other epics, external systems, or prerequisites</purpose>
  <example>
    - Database infrastructure must be operational
    - Email service configured for password reset notifications
    - Session storage (Redis or equivalent) available
  </example>
</section>

<section name="implementation_status">
  <template>
    ## Implementation Status

    [GITHUB_ISSUES_LINK or PROJECT_TRACKING_INFO]
  </template>
  <purpose>link to external tracking system or provide status summary</purpose>
  <example>
    [Track on GitHub](https://github.com/wynnetech/gridpulse-project/issues?q=label%3Aepic%3Aauth)
  </example>
</section>

</step>

<step number="7" subagent="file-creator" name="create_epic_lite_md">

### Step 7: Create epic-lite.md

Use the file-creator subagent to create the file: .agent-os/epics/YYYY-MM-DD-epic-name/epic-lite.md for efficient AI context usage.

<file_template>
  <header>
    # Epic Summary (Lite)
  </header>
</file_template>

<content_structure>
  <epic_summary>
    - source: Step 6 epic.md overview section
    - length: 1-3 sentences (max 50 lines total)
    - content: core goal and cross-component impact
    - includes: link to full epic.md
  </epic_summary>
</content_structure>

<content_template>
  [1-3_SENTENCES_SUMMARIZING_EPIC_GOAL_AND_COMPONENTS]

  **Full Epic:** See [@epic.md](./epic.md)
</content_template>

<example>
  Implement comprehensive user authentication system across GridPulse components for secure access control and personalized experiences. Delivers login, password reset, and session management spanning webapp UI (login forms, protected routes), data services (auth API, credential validation), and infrastructure (session store, security policies).

  **Full Epic:** See [@epic.md](./epic.md)
</example>

</step>

<step number="8" subagent="file-creator" name="create_sub_specs_conditional">

### Step 8: Create Sub-Specs (Conditional)

Use the file-creator subagent to create sub-specs directory and files ONLY IF needed for additional technical details.

<decision_tree>
  IF epic_requires_detailed_technical_specs:
    CREATE sub-specs/technical-spec.md
  IF epic_requires_api_design:
    CREATE sub-specs/api-spec.md
  IF epic_requires_database_changes:
    CREATE sub-specs/database-schema.md
  ELSE:
    SKIP this_step
</decision_tree>

<file_template>
  <header>
    # [SUB_SPEC_TYPE]

    This is additional technical detail for the epic defined in @.agent-os/epics/YYYY-MM-DD-epic-name/epic.md
  </header>
</file_template>

<purpose>
  Provide cross-component technical specifications that don't belong in component-level specs
</purpose>

</step>

<step number="9" name="user_review">

### Step 9: User Review

Request user review of epic.md, epic-lite.md, and all sub-specs files, waiting for approval or revision requests.

<review_request>
  I've created the epic documentation:

  - Epic Requirements: @.agent-os/epics/YYYY-MM-DD-epic-name/epic.md
  - Epic Summary: @.agent-os/epics/YYYY-MM-DD-epic-name/epic-lite.md
  [LIST_OTHER_CREATED_SPECS]

  Please review and let me know if any changes are needed.

  When you're ready, you can:
  1. Create component specs using /create-spec (reference this epic as parent)
  2. Update the Component Specs section in epic.md with links to created specs
</review_request>

</step>

</process_flow>

<post_flight_check>
  EXECUTE: @.agent-os/instructions/meta/post-flight.md
</post_flight_check>
