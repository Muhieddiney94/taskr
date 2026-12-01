# taskr

A command-line task tracker. Python 3.12, managed with uv, src layout (code in `src/taskr/`, tests in `tests/`).

## Commands

- Run tests: `uv run pytest`
- Lint: `uv run ruff check .`

## Rules

- Make small commits in Conventional Commits format (`feat:`, `fix:`, `test:`, `docs:`, `refactor:`, `chore:`).
- Every change needs a test.
- Explain every change in plain words.
- Never read `.env` files.
