import json
import tempfile
import unittest
from pathlib import Path

import app


class TodoAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "tasks.json"

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_add_task_creates_a_pending_task(self) -> None:
        app.add_task("Write tests", self.file_path)
        tasks = app.load_tasks(self.file_path)
        self.assertEqual(tasks, [{"text": "Write tests", "done": False}])

    def test_complete_task_marks_task_done(self) -> None:
        self.file_path.write_text(
            json.dumps([{"text": "Ship project", "done": False}]),
            encoding="utf-8",
        )
        app.complete_task(1, self.file_path)
        tasks = app.load_tasks(self.file_path)
        self.assertTrue(tasks[0]["done"])

    def test_remove_task_deletes_selected_task(self) -> None:
        self.file_path.write_text(
            json.dumps(
                [
                    {"text": "First task", "done": False},
                    {"text": "Second task", "done": False},
                ]
            ),
            encoding="utf-8",
        )
        app.remove_task(1, self.file_path)
        tasks = app.load_tasks(self.file_path)
        self.assertEqual(tasks, [{"text": "Second task", "done": False}])


if __name__ == "__main__":
    unittest.main()
