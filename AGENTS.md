# Repository Guidelines (AvivOps Sandbox)

## Tech Stack & Style
- Python 3.12+; follow PEP 8 and keep functions focused and under 30 lines.
- Require explicit type annotations on all function parameters and return types.
- Add concise docstrings to all public functions and classes.

## Error Handling & Security
- Never hardcode secrets, API keys, or tokens; load sensitive values from environment variables.
- Validate external inputs at boundaries and raise specific exceptions rather than bare `Exception`.
- Avoid mutating global state inside helper functions.

## Testing & PR Expectations
- Every new function or behavior change should include unit tests under `tests/`.
- Keep pull requests small, self-contained, and focused on a single concern.
