
import task_manager


def test_add_task(monkeypatch, tmp_path):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    task_id = task_manager.add_task("Complete OS project")

    tasks = task_manager.load_tasks()

    assert task_id == 1
    assert tasks[0]["title"] == "Complete OS project"
    assert tasks[0]["completed"] is False


def test_complete_task(monkeypatch, tmp_path):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    task_manager.add_task("Study Linux")
    result = task_manager.complete_task(1)

    assert result is True
    assert task_manager.load_tasks()[0]["completed"] is True


def test_delete_task(monkeypatch, tmp_path):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    task_manager.add_task("Practice Git")
    result = task_manager.delete_task(1)

    assert result is True
    assert task_manager.load_tasks() == []


def test_complete_invalid_task(monkeypatch, tmp_path):
    monkeypatch.setattr(
        task_manager, "DATA_FILE", tmp_path / "tasks.json"
    )

    result = task_manager.complete_task(999)

    assert result is False

