"""Tests for the core scoring logic."""

import pytest

from readme_scorer.scorer import (
    analyze_readme,
    has_badges,
    has_examples_section,
    has_install_steps,
    has_license_declared,
    has_usage_examples,
)


def test_has_install_steps_with_header():
    """Detects install steps when there's a ## Installation header."""
    content = "# My Project\n\n## Installation\n```bash\npip install myproject\n```"
    assert has_install_steps(content) is True


def test_has_install_steps_with_code():
    """Detects install steps from code blocks."""
    content = "# My Project\n\nInstall with `pip install myproject`."
    assert has_install_steps(content) is True


def test_has_install_steps_missing():
    """Returns False when no install instructions."""
    content = "# My Project\n\nThis is a cool project."
    assert has_install_steps(content) is False


def test_has_usage_examples_with_header():
    """Detects usage when there's a ## Usage header."""
    content = "# My Project\n\n## Usage\n```python\nprint('hello')\n```"
    assert has_usage_examples(content) is True


def test_has_usage_examples_with_code():
    """Detects usage from code snippets."""
    content = "# My Project\n\nTo use it, run:\n```python\nfrom myproject import main\n```"
    assert has_usage_examples(content) is True


def test_has_usage_examples_missing():
    """Returns False when no usage examples."""
    content = "# My Project\n\nThis is a cool project."
    assert has_usage_examples(content) is False


def test_has_license_declared_with_header():
    """Detects license when there's a ## License header."""
    content = "# My Project\n\n## License\nThis project is licensed under MIT."
    assert has_license_declared(content) is True


def test_has_license_declared_from_text():
    """Detects license from mention of MIT/Apache/etc."""
    content = "# My Project\n\nLicensed under the MIT License."
    assert has_license_declared(content) is True


def test_has_license_declared_missing():
    """Returns False when no license mentioned."""
    content = "# My Project\n\nThis is a cool project."
    assert has_license_declared(content) is False


def test_has_examples_section_with_header():
    """Detects examples when there's a header."""
    content = "# My Project\n\n## Examples\nHere are some examples."
    assert has_examples_section(content) is True


def test_has_examples_section_missing():
    """Returns False when no examples section."""
    content = "# My Project\n\nThis is a cool project."
    assert has_examples_section(content) is False


def test_has_badges_with_image():
    """Detects badges from image references."""
    content = "# My Project\n\n[![CI](https://ci.example.com/badge)](https://ci.example.com)"
    assert has_badges(content) is True


def test_has_badges_missing():
    """Returns False when no badges."""
    content = "# My Project\n\nThis is a cool project."
    assert has_badges(content) is False


def test_analyze_readme_all_pass():
    """Scores 100% when all criteria met."""
    content = """
# My Project

## Installation
```bash
pip install myproject
```

## Usage
```python
from myproject import main
main()
```

## License
MIT License

## Examples
Here is an example.

[![CI](https://ci.example.com/badge)](https://ci.example.com)
"""
    report = analyze_readme(content)
    assert report.total_score == 1.0
    assert report.categories_passed == 5
    assert len(report.results) == 5


def test_analyze_readme_all_fail():
    """Scores 0% when nothing present."""
    content = "# My Project\n\nJust a simple project."
    report = analyze_readme(content)
    assert report.total_score == 0.0
    assert report.categories_passed == 0


def test_analyze_readme_partial():
    """Scores correctly when some pass, some fail."""
    content = """
# My Project

## Installation
pip install myproject

## License
MIT

Some text here.
"""
    report = analyze_readme(content)
    assert report.total_score == 0.4  # 2/5
    assert report.categories_passed == 2