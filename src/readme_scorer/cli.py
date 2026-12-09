"""Command-line interface for README Quality Scorer."""

import argparse
import sys
from pathlib import Path

from .scorer import (
    analyze_readme,
    generate_json_report,
    generate_text_report,
    read_readme,
)


def find_readme_in_dir(directory: str) -> Path:
    """Find README.md in the given directory."""
    path = Path(directory) / "README.md"
    if path.exists():
        return path
    raise FileNotFoundError(f"No README.md found in {directory}")


def main(args=None):
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="readme-score",
        description="Score README.md files on install steps, usage, license, examples, and badges."
    )
    parser.add_argument(
        "readme_path",
        nargs="?",
        default=None,
        help="Path to README.md file (defaults to README.md in current directory)"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show detailed analysis"
    )
    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="Output results as JSON"
    )
    
    parsed_args = parser.parse_args(args)
    
    # Determine README path
    if parsed_args.readme_path:
        readme_path = Path(parsed_args.readme_path)
        if not readme_path.exists():
            print(f"Error: README file not found: {readme_path}", file=sys.stderr)
            sys.exit(1)
    else:
        try:
            readme_path = find_readme_in_dir(".")
        except FileNotFoundError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    
    # Read and analyze
    content = read_readme(str(readme_path))
    if content is None:
        print(f"Error: Could not read README file: {readme_path}", file=sys.stderr)
        sys.exit(1)
    
    report = analyze_readme(content)
    
    # Output
    if parsed_args.json:
        print(generate_json_report(report))
    else:
        print(generate_text_report(report, verbose=parsed_args.verbose))
    
    # Exit with non-zero if score is low
    if report.total_score < 0.5:
        sys.exit(1)


if __name__ == "__main__":
    main()