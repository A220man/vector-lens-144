"""
Design Inspector Skill - Stitch MCP design metadata extraction.

Provides the core procedure for inspecting design metadata from Stitch projects.
See skills/design-inspector/SKILL.md for the full specification.
"""

from __future__ import annotations

import re
from typing import Any


def inspect_design(
    project_id: str,
    format: str = "json",
) -> dict[str, Any]:
    """
    Inspect a Stitch project and return its design metadata.

    Procedure (per SKILL.md):
    1. Resolve the project by project_id. If not found, raise ValueError.
    2. Read the screen list. If no screens, return empty design summary.
    3. Collect per-screen: colors, fonts, typography, spacing, radii, components.
    4. Merge values, keeping most frequent when screens disagree.
    5. Emit result in requested format.

    Args:
        project_id: The Stitch project identifier.
        format: Output format, "json" or "markdown".

    Returns:
        Design metadata dictionary matching the output schema.

    Raises:
        ValueError: If the project_id is not found or project has no screens.
    """
    # Step 1: Resolve project by project_id
    if not project_id or not project_id.strip():
        raise ValueError("project_id must not be empty")

    # Step 2: Read screen list (would call Stitch MCP in production)
    # Placeholder - in production this would interface with Stitch MCP
    screens = _resolve_screens(project_id)
    if not screens:
        return _empty_design_summary()

    # Step 3: Collect per-screen metadata
    # Step 4: Merge values
    merged = _merge_screen_values(screens)

    # Step 5: Emit in requested format
    result = _build_output(merged, format)
    return result


def _resolve_screens(project_id: str) -> list[dict[str, Any]]:
    """Resolve screen list for a project. Stub for Stitch MCP integration."""
    # TODO: Integrate with Stitch MCP server
    # For now, return empty list so the skill gracefully handles
    # the case of no screens (per procedure step 2)
    return []


def _empty_design_summary() -> dict[str, Any]:
    """Return an empty design summary when no screens are found."""
    return {
        "project_id": "",
        "screens": 0,
        "colors": {"primary": "", "background": "", "text": ""},
        "fonts": [],
        "typography": {"h1": "0px", "body": "0px"},
        "spacing": {"baseUnit": 0},
        "radii": [],
        "components": {"buttonPrimary": {"background": "", "textColor": ""}},
    }


def _merge_screen_values(screens: list[dict[str, Any]]) -> dict[str, Any]:
    """Merge per-screen values, keeping most frequent when screens disagree."""
    # TODO: Implement frequency-based merging when multiple screens exist
    # For now, return the first screen's values
    if not screens:
        return _empty_design_summary()
    return screens[0]


def _build_output(metadata: dict[str, Any], format: str) -> dict[str, Any]:
    """Build the output in the requested format."""
    if format == "markdown":
        return _to_markdown(metadata)
    return metadata


def _to_markdown(metadata: dict[str, Any]) -> dict[str, Any]:
    """Convert design metadata to markdown representation."""
    lines = [
        f"# Design Inspection: {metadata.get('project_id', 'unknown')}",
        "",
        "## Colors",
        f"- Primary: {metadata.get('colors', {}).get('primary', 'N/A')}",
        f"- Background: {metadata.get('colors', {}).get('background', 'N/A')}",
        f"- Text: {metadata.get('colors', {}).get('text', 'N/A')}",
        "",
        "## Fonts",
        f"- Families: {', '.join(f['family'] for f in metadata.get('fonts', []))}",
        "",
        "## Typography",
        f"- h1: {metadata.get('typography', {}).get('h1', 'N/A')}",
        f"- Body: {metadata.get('typography', {}).get('body', 'N/A')}",
        "",
        "## Spacing",
        f"- Base unit: {metadata.get('spacing', {}).get('baseUnit', 'N/A')}px",
        "",
        "## Border Radii",
        f"- Values: {', '.join(metadata.get('radii', []))}",
        "",
        "## Components",
        f"- buttonPrimary background: {metadata.get('components', {}).get('buttonPrimary', {}).get('background', 'N/A')}",
        f"- buttonPrimary textColor: {metadata.get('components', {}).get('buttonPrimary', {}).get('textColor', 'N/A')}",
    ]
    return {"markdown": "\n".join(lines)}
