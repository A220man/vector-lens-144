"""Test the design-inspector skill Python module."""

import sys
from pathlib import Path

# Add skills directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "skills" / "design-inspector"))

from skill import inspect_design, _empty_design_summary, _resolve_screens


def test_inspect_design_raises_on_empty_project_id():
    """inspect_design should raise ValueError on empty project_id."""
    try:
        inspect_design("")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "project_id must not be empty" in str(e)


def test_inspect_design_returns_empty_summary():
    """inspect_design with no screens should return empty design summary."""
    result = inspect_design("nonexistent-project")
    expected = _empty_design_summary()
    assert result == expected, f"Expected {expected}, got {result}"


def test_empty_design_summary_structure():
    """Empty design summary should have the expected structure."""
    summary = _empty_design_summary()
    assert "project_id" in summary
    assert "screens" in summary
    assert "colors" in summary
    assert "fonts" in summary
    assert "typography" in summary
    assert "spacing" in summary
    assert "radii" in summary
    assert "components" in summary


def test_inspect_design_with_valid_project_id_returns_dict():
    """inspect_design should always return a dict."""
    result = inspect_design("test-project")
    assert isinstance(result, dict)


if __name__ == "__main__":
    test_inspect_design_raises_on_empty_project_id()
    print("PASS: test_inspect_design_raises_on_empty_project_id")
    test_inspect_design_returns_empty_summary()
    print("PASS: test_inspect_design_returns_empty_summary")
    test_empty_design_summary_structure()
    print("PASS: test_empty_design_summary_structure")
    test_inspect_design_with_valid_project_id_returns_dict()
    print("PASS: test_inspect_design_with_valid_project_id_returns_dict")
    print("\nAll tests passed!")
