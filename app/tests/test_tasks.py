def test_task_creation():
    task = {"title": "Test", "completed": False}
    assert task["completed"] is False
