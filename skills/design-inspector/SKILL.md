# design-inspector

name: design-inspector
description: A skill for inspecting design metadata in the Stitch MCP environment.
category: frontend
version: "1.0.0"

## Purpose

Read a Stitch project and report its observable design metadata: palette,
typography scale, spacing base unit, border radii, and component styles.
Use this skill to turn an existing Stitch design into a structured summary
that downstream skills (for example extract-design-md) can consume.

## When to use

- The user asks what colors, fonts, or spacing a Stitch project uses.
- The user wants a quick audit of a design before generating or extracting
  design documentation.
- A downstream skill needs design tokens and you have only a Stitch project id.

## Prerequisites

- Access to a Stitch project (via the Stitch MCP server or the Stitch web UI).
- The project must be readable by the current credentials. Do not request or
  store credentials in this skill.

## Inputs

- `project_id` (required): the Stitch project identifier.
- `format` (optional, default `json`): `json` or `markdown`.

## Procedure

1. Resolve the project by `project_id`. If the project is not found, stop and
   report the missing id; do not guess.
2. Read the screen list. If there are no screens, report an empty design and stop.
3. For each screen, collect:
   - background color (hex),
   - font families in use and their roles (heading, body) when available,
   - font size scale (e.g. h1/h2/body) when available,
   - spacing base unit when derivable,
   - border radius values,
   - primary/secondary button background and text colors.
4. Merge per-screen values into a single design summary. When screens disagree,
   keep the most frequent value and note the disagreement.
5. Emit the result in the requested format.

## Output

JSON shape:

```json
{
  "project_id": "string",
  "screens": 0,
  "colors": {"primary": "#000000", "background": "#FFFFFF", "text": "#000000"},
  "fonts": [{"family": "string", "role": "heading|body"}],
  "typography": {"h1": "0px", "body": "0px"},
  "spacing": {"baseUnit": 0},
  "radii": ["0px"],
  "components": {"buttonPrimary": {"background": "#000000", "textColor": "#FFFFFF"}}
}
```

## Limitations

- Values are only as complete as what the Stitch project exposes; missing fields
  are omitted, never fabricated.
- This skill reports; it does not modify the project.
