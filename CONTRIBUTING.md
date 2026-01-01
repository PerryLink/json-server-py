# Contributing to json-server-py

Thank you for your interest in contributing to `json-server-py`.

This project is community-friendly, but it is currently maintained primarily by a single maintainer. That means reviews may take time, priorities may shift, and not every contribution can be merged immediately. Well-scoped, respectful, and tested contributions are always welcome.

## Current Maintenance Status

- The project is actively maintained.
- The roadmap is still evolving.
- Major architectural changes should be discussed in an Issue before implementation.
- Small bug fixes, test improvements, docs updates, and focused feature proposals are preferred.

## How to Report a Bug

Please open a GitHub Issue and include the following:

- A clear title
- Your OS and Python version
- The command you ran
- The JSON sample used to reproduce the problem
- The expected behavior
- The actual behavior
- Error output or traceback, if available
- Minimal reproduction steps

Recommended Issue template:

```md
## Summary
Short description of the bug.

## Environment
- OS:
- Python:
- Project version:

## Reproduction
1.
2.
3.

## Input JSON
```json
{}
```

## Expected Behavior

## Actual Behavior

## Logs / Errors
```
Paste error output here
```
```

## Local Development Setup

```bash
git clone https://github.com/PerryLink/json-server-py.git
cd json-server-py
pip install -e .[dev]
pytest
```

Run the project locally:

```bash
python -m json_server_py --db ./examples/db.json
```

## Code Style and Quality

Please follow these standards:

- Follow **PEP 8**
- Keep changes focused and minimal
- Add or update tests for behavior changes
- Make sure the test suite passes before submitting
- Prefer readable code over clever abstractions

Before opening a Pull Request, run:

```bash
pytest
```

## Pull Request Process

1. Fork the repository
2. Create a focused branch
3. Make your change
4. Add or update tests
5. Run `pytest`
6. Open a Pull Request with a clear summary

A good Pull Request should include:

- What changed
- Why it changed
- How it was tested
- Any edge cases or limitations

## Contribution Scope

The most welcome contributions right now are:

- Bug fixes
- Test improvements
- CLI UX improvements
- Documentation improvements
- Small, well-defined API enhancements

Please avoid large refactors without prior discussion.

## Communication

Be kind, specific, and practical. If you are unsure whether a change fits the roadmap, open an Issue first.

## Call to Action

If you find this project helpful, please give it a ⭐️ Star!
