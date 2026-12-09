"""Tests for the CLI."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path


def create_temp_readme(content: str) -> Path:
    """Create a temporary README file."""
    fd, path = tempfile.mkstemp(suffix=".md")
    with open(fd, "w") as f:
        f.write(content)
    return Path(path)


def run_readme_score(readme_path: str, extra_args=None):
    """Run the readme-score CLI command."""
    cmd = [sys.executable, "-m", "readme_scorer", readme_path]
    if extra_args:
        cmd.extend(extra_args)
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result


def test_cli_find_readme_in_current_dir():
    """CLI finds README.md in current directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        readme_path = Path(tmpdir) / "README.md"
        readme_path.write_text("# Test\n\n## Installation\n```bash\npip install test\n```")
        
        result = run_readme_score(str(readme_path))
        assert "Score:" in result.stdout
        # Exit code 1 because score is < 0.5 (missing license, examples, badges)
        assert result.returncode == 1


def test_cli_specify_readme_path():
    """CLI accepts explicit README path."""
    readme_content = """
# Test

## Installation
```bash
pip install test
```

## Usage
```python
print('hello')
```

## License
MIT

## Examples
Example here.

[![CI](https://ci.badge)](https://ci.badge)
"""
    readme_path = create_temp_readme(readme_content)
    try:
        result = run_readme_score(str(readme_path))
        assert result.returncode == 0
        assert "Score:" in result.stdout
    finally:
        readme_path.unlink()


def test_cli_json_output():
    """CLI outputs JSON when --json flag is used."""
    readme_content = """
# Test

## Installation
pip install test
"""
    readme_path = create_temp_readme(readme_content)
    try:
        result = run_readme_score(str(readme_path), ["--json"])
        assert result.returncode == 1  # Low score exits with 1
        
        # Verify it's valid JSON
        data = json.loads(result.stdout)
        assert "total_score" in data
        assert "results" in data
    finally:
        readme_path.unlink()


def test_cli_verbose_output():
    """CLI shows detailed analysis when --verbose is used."""
    readme_content = "# Test"
    readme_path = create_temp_readme(readme_content)
    try:
        result = run_readme_score(str(readme_path), ["--verbose"])
        assert result.returncode == 1  # Low score should exit with 1
        assert "Detailed analysis:" in result.stdout
    finally:
        readme_path.unlink()


def test_cli_missing_readme():
    """CLI exits with error when README not found."""
    result = run_readme_score("/nonexistent/readme.md")
    assert result.returncode != 0


def test_cli_no_readme_in_directory():
    """CLI finds README when path provided."""
    with tempfile.TemporaryDirectory() as tmpdir:
        readme_path = Path(tmpdir) / "README.md"
        readme_path.write_text("# Test\n\n## Installation\n```bash\npip install test\n```")
        
        result = run_readme_score(str(readme_path))
        # Should succeed even with low score
        assert "Score:" in result.stdout