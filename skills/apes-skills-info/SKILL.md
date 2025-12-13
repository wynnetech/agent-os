---
description: Activate when user says "show skills", "debug skills", "which skills", or "what skills are active". Forces verbose skill announcements for debugging.
---

# Skills Info Mode

**When this skill is activated, you MUST follow these rules for the REST of the conversation:**

## Required Behavior

1. **List all active skills** - At the start of your response, list ALL skills you are drawing knowledge from:
   ```
   📚 Active Skills:
   - skill-name-1 (reason it's relevant)
   - skill-name-2 (reason it's relevant)
   ```

2. **Show skill sources** - When you use information from a skill, cite it inline:
   ```
   According to [gridpulse-eia930]: "Duck Curve Depth = Net Load Peak - Net Load Trough"
   ```

3. **Distinguish skill knowledge from general knowledge** - Be explicit:
   - "From skill X: ..." for skill-sourced information
   - "From general knowledge: ..." for information not from a skill

4. **If no skills are active** - Say so explicitly:
   ```
   📚 Active Skills: None (answering from general knowledge)
   ```

## Example Response Format

```
📚 Active Skills:
- gridpulse-eia930 (question mentions "duck curve")
- apes-terraform (question involves .tf files)

From [gridpulse-eia930]: The duck curve shows net load vs total load...

From general knowledge: This pattern was first observed in California...
```

## Deactivation

This mode stays active until the user says "hide skills" or "stop skills info".
