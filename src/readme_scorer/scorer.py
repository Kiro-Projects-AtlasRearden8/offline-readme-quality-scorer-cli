"""Core scoring logic for README analysis."""

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional


@dataclass
class ScoreResult:
    """Result for a single category."""
    name: str
    passed: bool
    score: float  # 0.0 to 1.0
    explanation: str


@dataclass
class ScoreReport:
    """Complete score report."""
    total_score: float
    results: List[ScoreResult] = field(default_factory=list)
    
    @property
    def categories_passed(self) -> int:
        """Count of categories that passed."""
        return sum(1 for r in self.results if r.passed)
    
    @property
    def categories_total(self) -> int:
        """Total number of categories."""
        return len(self.results)


def read_readme(path: str) -> Optional[str]:
    """Read README file content."""
    try:
        return Path(path).read_text(encoding="utf-8")
    except Exception:
        return None


def has_install_steps(content: str) -> bool:
    """Check if README has clear installation instructions."""
    content_lower = content.lower()
    # Check for headers or code blocks
    if re.search(r"##\s*installation|##\s*install|##\s*setup", content, re.IGNORECASE):
        return True
    if re.search(r"###\s*installation|###\s*install|###\s*setup", content, re.IGNORECASE):
        return True
    if "pip install" in content_lower or "poetry add" in content_lower:
        return True
    return False


def has_usage_examples(content: str) -> bool:
    """Check if README has usage examples."""
    # Check for usage/example headers
    if re.search(r"##\s*usage|##\s*example|##\s*how\s+to", content, re.IGNORECASE):
        return True
    if re.search(r"###\s*usage|###\s*example|###\s*how\s+to", content, re.IGNORECASE):
        return True
    # Check for code blocks (python or bash)
    if "```python" in content or "```py" in content or "```bash" in content:
        return True
    return False


def has_license_declared(content: str) -> bool:
    """Check if README has a license declaration."""
    content_lower = content.lower()
    # Check for license headers
    if re.search(r"##\s*license", content, re.IGNORECASE):
        return True
    if re.search(r"###\s*license", content, re.IGNORECASE):
        return True
    # Check for license mentions
    if "mit license" in content_lower:
        return True
    if "apache" in content_lower:
        return True
    if "gnu general public license" in content_lower:
        return True
    if "bsd license" in content_lower:
        return True
    if "isc license" in content_lower:
        return True
    if "licensed under" in content_lower:
        return True
    return False


def has_examples_section(content: str) -> bool:
    """Check if README has working examples."""
    example_patterns = [
        r"(?i)##\s*(examples?|demos?|screenshots?|how\s+it\s+works)",
        r"(?i)###\s*(examples?|demos?|screenshots?|how\s+it\s+works)",
        r"(?i)##\s*(gallery|demo|showcase)",
        r"(?i)###\s*(gallery|demo|showcase)",
    ]
    return any(re.search(p, content) for p in example_patterns)


def has_badges(content: str) -> bool:
    """Check if README has community badges (CI, coverage, etc.)."""
    badge_patterns = [
        r"!\[.*?\]\(.*?badge.*?\)",
        r"!\[.*?\]\(.*?ci.*\)",
        r"!\[.*?\]\(.*?coverage.*\)",
        r"!\[.*?\]\(.*?pypi.*\)",
        r"!\[.*?\]\(.*?python.*\)",
        r"!\[.*?\]\(.*?license.*\)",
        r"!\[.*?\]\(.*?status.*\)",
    ]
    return any(re.search(p, content) for p in badge_patterns)


def analyze_readme(content: str) -> ScoreReport:
    """Analyze README content and return score report."""
    results = []
    
    # Check install steps
    install_passed = has_install_steps(content)
    results.append(ScoreResult(
        name="install_steps",
        passed=install_passed,
        score=1.0 if install_passed else 0.0,
        explanation="Has clear installation instructions"
        if install_passed
        else "Missing installation steps—add a section explaining how to install and set up the project"
    ))
    
    # Check usage examples
    usage_passed = has_usage_examples(content)
    results.append(ScoreResult(
        name="usage",
        passed=usage_passed,
        score=1.0 if usage_passed else 0.0,
        explanation="Has usage examples with code snippets"
        if usage_passed
        else "Missing usage examples—add a code snippet showing how to run or use the project"
    ))
    
    # Check license
    license_passed = has_license_declared(content)
    results.append(ScoreResult(
        name="license",
        passed=license_passed,
        score=1.0 if license_passed else 0.0,
        explanation="License is declared (e.g., MIT, Apache 2)"
        if license_passed
        else "Missing license declaration—add a section declaring the project license"
    ))
    
    # Check examples section
    examples_passed = has_examples_section(content)
    results.append(ScoreResult(
        name="examples",
        passed=examples_passed,
        score=1.0 if examples_passed else 0.0,
        explanation="Has working examples or demonstrations"
        if examples_passed
        else "No working examples—include 1-2 concrete examples users can copy and run"
    ))
    
    # Check badges
    badges_passed = has_badges(content)
    results.append(ScoreResult(
        name="badges",
        passed=badges_passed,
        score=1.0 if badges_passed else 0.0,
        explanation="Has community badges (CI, coverage, etc.)"
        if badges_passed
        else "No badges—add CI status, coverage, and Python version badges"
    ))
    
    # Calculate total score
    total_score = sum(r.score for r in results) / len(results)
    
    return ScoreReport(
        total_score=total_score,
        results=results
    )


def format_score(score: float) -> str:
    """Format score as percentage string."""
    return f"{int(score * 100)}%"


def generate_text_report(report: ScoreReport, verbose: bool = False) -> str:
    """Generate human-readable text report."""
    lines = []
    
    # Header
    status_emoji = "✓" if report.total_score >= 0.7 else "⚠" if report.total_score >= 0.4 else "✗"
    lines.append(f"README Quality Score: {format_score(report.total_score)} ({report.categories_passed}/{report.categories_total} categories passed)")
    lines.append("")
    
    # Category details
    for result in report.results:
        emoji = "✓" if result.passed else "✗"
        lines.append(f"{result.name:<16} {emoji} {result.explanation}")
    
    if verbose:
        lines.append("")
        lines.append("Detailed analysis:")
        for result in report.results:
            lines.append(f"  - {result.name}: {'PASS' if result.passed else 'FAIL'}")
    
    lines.append("")
    lines.append(f"Total Score: {format_score(report.total_score)} ({report.categories_passed}/{report.categories_total})")
    
    return "\n".join(lines)


def generate_json_report(report: ScoreReport) -> str:
    """Generate JSON report."""
    import json
    
    data = {
        "total_score": report.total_score,
        "categories_passed": report.categories_passed,
        "categories_total": report.categories_total,
        "results": [
            {
                "name": r.name,
                "passed": r.passed,
                "score": r.score,
                "explanation": r.explanation
            }
            for r in report.results
        ]
    }
    return json.dumps(data, indent=2)