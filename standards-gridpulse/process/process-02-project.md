# Project Practices

General project practices that apply across all languages and technologies.

## Documentation Standards

### Clear Documentation and Usage Examples

Provide comprehensive documentation for configurations, including evaluation instructions and common use cases.

- **Principle**: Use Markdown (`.md`) for documentation in this project
- **Principle**: Include practical examples with shell commands
- **Principle**: Explain commands with glob patterns and output flags
- **Principle**: Provide clear usage instructions

## File Organization Standards

### Directory Structure

- Use clear, descriptive directory names that reflect business domains
- Keep related files grouped together
- Separate concerns (tests, documentation, configuration)

### Cross-Module Communication

- **Direct Communication**: Output task specifications and documentation to stdout for copying to other teams
- **Task Handoffs**: Format team handoffs as markdown output rather than creating files
- **Collaboration**: This avoids push/pull overhead and enables immediate communication between infrastructure, full-stack, and other development teams

### Naming Conventions

- Use consistent naming patterns across the project
- Prefer descriptive names over abbreviated ones
- Follow language-specific conventions (kebab-case for files, camelCase for variables, etc.)

## Testing Practices

### File I/O in Tests

For simple file input/output operations, prefer creating temporary files directly within tests rather than extensive mocking. This approach enhances test clarity and realism. Mocking should be reserved for complex interactions with external libraries or systems where setting up realistic test data is overly cumbersome or introduces unnecessary dependencies.

## Guildines Workflow

### Guidlines File Organization

- **Process docs**: Core principles that apply throughout development. Named process-nn-processname.md.
- **Standards docs**: Phase-specific standards that apply during a specific phase of the SDLC.  Named standards-standardname.md
- **Technology guidelines**: Technology-specific guidelines based on file patterns. Named tech-technologyname.md

### Context Efficiency

- Keep guildeline context lean by using appropriate inclusion strategies
- Only load standards when they're actually needed for the current work
- Use manual inclusion for specialized or phase-specific guidance

### Phase Reminders

When working on specific phases, remember to include relevant standards or remind the coder to include them:

- Requirements phase: Use [`standards-02-user-story.md`](../standards/standards-02-user-story.md)
- Design phase: Use [`standards-03-design.md`](../standards/standards-03-design.md)
- Task creation: Use [`standards-04-task.md`](../standards/standards-04-task.md)
- Architecture: Use [`standards-06-architecture.md`](../standards/standards-06-architecture.md)
- Decisions: Use [`standards-05-adr.md`](../standards/standards-05-adr.md)
- Spec writing: Use [`standards-01-spec.md`](../standards/standards-01-spec.md)
