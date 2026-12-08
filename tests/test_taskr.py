import json

import pytest

import taskr


@pytest.fixture
def tasks_path(tmp_path):
    return tmp_path / "tasks.json"


def test_load_tasks_returns_empty_list_when_file_missing(tasks_path):
    assert taskr.load_tasks(tasks_path) == []


def test_save_then_load_returns_same_tasks(tasks_path):
    tasks = [{"id": 1, "text": "Buy milk", "status": "open"}]
    taskr.save_tasks(tasks, tasks_path)
    assert taskr.load_tasks(tasks_path) == tasks


def test_save_tasks_creates_missing_folder(tmp_path):
    path = tmp_path / "nested" / "tasks.json"
    taskr.save_tasks([], path)
    assert path.exists()


def test_add_task_assigns_increasing_ids_and_open_status(tasks_path):
    first = taskr.add_task("Buy milk", tasks_path)
    second = taskr.add_task("Walk dog", tasks_path)
    assert first == {"id": 1, "text": "Buy milk", "status": "open"}
    assert second["id"] == 2
    assert len(taskr.load_tasks(tasks_path)) == 2


def test_format_task_shows_id_status_and_text():
    task = {"id": 1, "text": "Buy milk", "status": "open"}
    assert taskr.format_task(task) == "1 [open] Buy milk"


def test_main_add_saves_task_and_confirms(tasks_path, capsys):
    taskr.main(["add", "Buy milk"], tasks_path=tasks_path)
    assert capsys.readouterr().out == "Added task 1: Buy milk\n"
    assert taskr.load_tasks(tasks_path)[0]["text"] == "Buy milk"


def test_main_list_shows_each_task_with_status(tasks_path, capsys):
    tasks = [
        {"id": 1, "text": "Buy milk", "status": "open"},
        {"id": 2, "text": "Walk dog", "status": "done"},
    ]
    tasks_path.write_text(json.dumps(tasks))
    taskr.main(["list"], tasks_path=tasks_path)
    assert capsys.readouterr().out == "1 [open] Buy milk\n2 [done] Walk dog\n"


def test_main_list_with_no_tasks(tasks_path, capsys):
    taskr.main(["list"], tasks_path=tasks_path)
    assert capsys.readouterr().out == "No tasks yet.\n"


def test_main_without_command_shows_usage_error(tasks_path):
    with pytest.raises(SystemExit) as exc:
        taskr.main([], tasks_path=tasks_path)
    assert exc.value.code == 2
