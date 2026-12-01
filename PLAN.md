# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

continue-implementation

## Roadmap

### continue-implementation — Continue implementation and resolve known failures

Status: in_progress

Acceptance:
- Run checks, fix failures, and implement the next planned feature

### add-design-inspector-skill — Add design-inspector skill to Agent Skills library

Status: done

Acceptance:
- skills/design-inspector/SKILL.md exists with proper name field
- Skill name uses hyphen not colon
- Targeted test validates skill name format

Implementation: `skills/design-inspector/SKILL.md created with name: design-inspector and full procedure/output body`, `tests/design_inspector_test.py created and passing`

Tests: `tests/design_inspector_test.py`

