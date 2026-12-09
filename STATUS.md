# Status: README Quality Scorer CLI

## What Was Built

A Python CLI tool (`readme-score`) that scores README.md files on five key categories:
- **Install Steps**: Clear installation instructions
- **Usage**: Usage examples with code snippets  
- **License**: License declaration
- **Examples**: Working examples or demonstrations
- **Badges**: Community badges (CI, coverage, etc.)

The tool outputs:
- A percentage score (0-100%)
- Plain-English explanations for each missing item
- Text, verbose, and JSON output modes

## How to Run

```bash
# Basic usage (finds README.md in current directory)
readme-score

# Specify a path
readme-score path/to/README.md

# Verbose mode
readme-score README.md --verbose

# JSON output for CI/CD
readme-score README.md --json
```

## Verification Results

| Check | Status |
|-------|--------|
| Package builds with `pip install -e .` | ✓ Pass |
| All 22 tests pass | ✓ Pass |
| CLI help works | ✓ Pass |
| Scoring logic accurate (tested with real README) | ✓ Pass |
| JSON output valid | ✓ Pass |
| Tests run offline (no network required) | ✓ Pass |
| No stubs, TODOs, or placeholders | ✓ Pass |

## Known Gaps

- No auto-fix capability (scores only, doesn't edit READMEs)
- No support for other README filenames (README.rst, etc.)
- No multi-README directory scanning
- No web interface (CLI-only)
- License detection is basic (checks for common licenses by name/mention)

## Dependencies

- Python 3.8+
- click (for CLI argument parsing)
- pytest (for tests)
- hatchling (build system)

## License

MIT License - Copyright (c) 2026 Asdale Dynamics, LLC