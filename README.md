# README Quality Scorer CLI

A Python CLI tool that scores README.md files on install steps, usage, license, examples, and badges—with plain-English explanations for each missing item. Works completely offline.

Created by [Dylan Asdale](https://dylanasdale.github.io) for [ASDALE DYNAMICS, LLC](https://github.com/dylanasdale).

## Why This Tool?

Many open-source projects have incomplete README files. This tool gives you a quick, automated assessment of what's missing so you can fix it before publishing.

## Installation

```bash
pip install readme-quality-scorer
```

## Usage

### Basic usage

```bash
readme-score
```

This scans for `README.md` in the current directory and outputs a score with explanations.

### Specify a README file

```bash
readme-score path/to/README.md
```

### Verbose output

```bash
readme-score --verbose
```

Shows detailed analysis of each section.

### JSON output

```bash
readme-score --json
```

Outputs results as JSON for CI/CD integration.

## Scoring Criteria

| Category | Description |
|----------|-------------|
| Install Steps | Clear instructions to install and set up the project |
| Usage | Examples showing how to use the project |
| License | Clear license declaration |
| Examples | Working code examples or demonstrations |
| Badges | Visual indicators (CI, coverage, etc.) |

Each category is scored 0-1, and the total score is the average.

## Example Output

```
README Quality Score: 60% (3/5 categories passed)

install_steps      ✓ Has clear installation instructions
usage              ✗ Missing usage examples—add a code snippet showing how to run the project
license            ✓ License is declared (MIT)
examples           ✗ No working examples—include 1-2 concrete examples users can copy
badges             ✗ No badges—add CI status, coverage, and Python version badges

Total Score: 60% (3/5)
```

## Contributing

Issues and pull requests welcome! See `CONTRIBUTING.md` (to be created).

## License

This project is licensed under the MIT License—see the [LICENSE](LICENSE) file for details.

---

**Copyright (c) 2026 Asdale Dynamics, LLC**