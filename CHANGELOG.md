# Changelog

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.1 — work-in-progress checkpoint

### Fixed
- Enhanced `_merge_screen_values()` in `skills/design-inspector/skill.py` to implement frequency-based merging of per-screen design metadata values, keeping the most frequent value for each field (colors, fonts, typography, spacing, radii, components) across multiple screens per the SKILL.md procedure. Previously was a stub returning only the first screen's values.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint
## 1.3.0 — work-in-progress checkpoint

### Added
- skills/design-inspector/skill.py: Python module implementing the design-inspector skill procedure with `inspect_design()`, `_empty_design_summary()`, `_resolve_screens()`, `_merge_screen_values()`, and `_build_output()` functions.
- tests/design_inspector_skill_test.py: Targeted tests validating the skill module:
  - ValueError on empty project_id
  - Empty design summary return when no screens found
  - Expected structure of empty design summary
  - Returns dict from inspect_design()

### Changed
- PLAN.md: Updated roadmap with new feature tracking
- feature-plan.json: Added design-inspector-skill-python feature entry

### Fixed
- Enhanced design-inspector skill with runnable Python implementation beyond just SKILL.md documentation.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- Added design-inspector skill with `name: design-inspector` (hyphen, no colon)
- Created `tests/design_inspector_test.py` to validate skill name format

## 1.0.1 — work-in-progress checkpoint

### Fixed
- Fixed skill name in react-components/SKILL.md: changed `name: react:components` to `name: react-components` to comply with skill naming conventions (Issue #39)
