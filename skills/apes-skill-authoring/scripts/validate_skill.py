#!/usr/bin/env python3
"""
APES Skill Validator - Validates skill structure and content for APES conventions

Usage:
    validate_skill.py <skill-path>

Examples:
    validate_skill.py .claude/skills/apes-terraform
    validate_skill.py apes-framework/skills/apes-aws
"""

import sys
import re
from pathlib import Path

try:
    import yaml
except ImportError:
    print("Error: PyYAML required. Install with: pip install pyyaml")
    sys.exit(1)


def validate_skill(skill_path: str) -> tuple[bool, str, list[str]]:
    """
    Validate a skill directory for APES conventions.

    Returns:
        (valid, message, warnings)
    """
    path = Path(skill_path).resolve()
    warnings = []

    # Check directory exists
    if not path.exists():
        return False, f"Path not found: {path}", warnings
    if not path.is_dir():
        return False, f"Not a directory: {path}", warnings

    # Check SKILL.md exists
    skill_md = path / 'SKILL.md'
    if not skill_md.exists():
        return False, "SKILL.md not found", warnings

    # Read content
    try:
        content = skill_md.read_text(encoding='utf-8')
    except Exception as e:
        return False, f"Cannot read SKILL.md: {e}", warnings

    # Check frontmatter exists
    if not content.startswith('---'):
        return False, "Missing YAML frontmatter (must start with ---)", warnings

    # Extract frontmatter
    match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return False, "Invalid frontmatter format (missing closing ---)", warnings

    # Parse YAML
    try:
        frontmatter = yaml.safe_load(match.group(1))
        if not isinstance(frontmatter, dict):
            return False, "Frontmatter must be a YAML dictionary", warnings
    except yaml.YAMLError as e:
        return False, f"Invalid YAML: {e}", warnings

    # APES uses only 'description' in frontmatter (no 'name' field)
    allowed_keys = {'description'}
    unexpected = set(frontmatter.keys()) - allowed_keys
    if unexpected:
        warnings.append(f"Unexpected frontmatter keys (APES only uses 'description'): {', '.join(sorted(unexpected))}")

    # Validate description
    desc = frontmatter.get('description')
    if not desc:
        return False, "Missing 'description' in frontmatter", warnings
    if not isinstance(desc, str):
        return False, f"'description' must be string, got {type(desc).__name__}", warnings

    desc = desc.strip()
    if '<' in desc or '>' in desc:
        return False, "Description cannot contain angle brackets (< or >)", warnings
    if len(desc) > 1024:
        return False, f"Description too long ({len(desc)} chars, max 1024)", warnings

    # Description quality checks
    if '[TODO' in desc or desc.startswith('['):
        warnings.append("Description contains TODO placeholder")
    if len(desc) < 50:
        warnings.append("Description is short - consider adding more trigger context")

    # Check for trigger phrases
    trigger_keywords = ['use when', 'triggers on', 'use for']
    has_triggers = any(kw in desc.lower() for kw in trigger_keywords)
    if not has_triggers:
        warnings.append("Description missing 'Use when...' trigger guidance")

    # Check for disambiguation pattern
    if 'not for' not in desc.lower():
        warnings.append("Consider adding 'NOT for X (that's Y-skill)' disambiguation if overlap possible")

    # Check body content
    body = content[match.end():].strip()
    if not body:
        warnings.append("SKILL.md body is empty")
    elif '[TODO' in body:
        warnings.append("SKILL.md body contains TODO placeholders")

    # APES-specific: Check for self-announcement instruction
    announcement_patterns = [
        'Using skill:',
        '📚',
        'start your response with'
    ]
    has_announcement = any(p in body for p in announcement_patterns)
    if not has_announcement:
        warnings.append("Missing self-announcement instruction (📚 Using skill: pattern)")

    # Check skill name follows APES convention
    skill_name = path.name
    if not re.match(r'^[a-z0-9-]+$', skill_name):
        warnings.append(f"Skill name '{skill_name}' should be hyphen-case (lowercase, digits, hyphens)")

    # Check naming prefix
    if skill_name.startswith('apes-'):
        if 'apes-framework' not in str(path):
            warnings.append(f"'apes-*' prefix reserved for framework Skills (should be in apes-framework/skills/)")
    elif not any(skill_name.startswith(f"{p}-") for p in ['gridpulse', 'debug']):
        # Not apes-*, not project-*, not debug-*
        warnings.append(f"Skill name should use 'apes-*' (framework) or '[project]-*' (project-specific) prefix")

    # Check for common anti-patterns
    if (path / 'README.md').exists():
        warnings.append("README.md found - Skills shouldn't have separate READMEs")

    return True, "Skill is valid!", warnings


def main():
    if len(sys.argv) != 2:
        print("APES Skill Validator")
        print("=" * 40)
        print("\nUsage: validate_skill.py <skill-path>")
        print("\nExamples:")
        print("  validate_skill.py .claude/skills/apes-terraform")
        print("  validate_skill.py apes-framework/skills/apes-aws")
        sys.exit(1)

    skill_path = sys.argv[1]
    print(f"🔍 Validating: {skill_path}\n")

    valid, message, warnings = validate_skill(skill_path)

    if valid:
        print(f"✅ {message}")
    else:
        print(f"❌ {message}")

    if warnings:
        print("\n⚠️  Warnings:")
        for w in warnings:
            print(f"   - {w}")

    if valid and not warnings:
        print("\n🎉 Skill passes all APES conventions!")

    sys.exit(0 if valid else 1)


if __name__ == "__main__":
    main()
