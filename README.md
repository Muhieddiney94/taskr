# taskr

taskr is a command-line task tracker that I'm building.

## How to run

- `uv run taskr add "Buy milk"`: saves a new task.
- `uv run taskr list`: shows all tasks with their id and status (open or done).
- `uv run pytest`: runs the tests.

Tasks are stored in `~/.taskr/tasks.json`.
