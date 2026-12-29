"""核心逻辑单元测试：python -m unittest -v"""

import tempfile
import unittest
from pathlib import Path

from todo import (
    add_todo,
    delete_todo,
    format_todos,
    load_todos,
    mark_done,
    save_todos,
)


class TodoTestCase(unittest.TestCase):
    def setUp(self):
        self.items = []

    def test_add_todo(self):
        item = add_todo(self.items, "  完成作业2  ")
        self.assertEqual(item["task"], "完成作业2")
        self.assertFalse(item["done"])
        self.assertEqual(len(self.items), 1)

    def test_add_empty_raises(self):
        with self.assertRaises(ValueError):
            add_todo(self.items, "   ")

    def test_mark_done(self):
        add_todo(self.items, "写 README")
        add_todo(self.items, "提交代码")
        mark_done(self.items, 2)
        self.assertFalse(self.items[0]["done"])
        self.assertTrue(self.items[1]["done"])

    def test_delete_todo(self):
        add_todo(self.items, "A")
        add_todo(self.items, "B")
        removed = delete_todo(self.items, 1)
        self.assertEqual(removed["task"], "A")
        self.assertEqual(len(self.items), 1)

    def test_invalid_index_raises(self):
        with self.assertRaises(IndexError):
            mark_done(self.items, 1)

    def test_save_and_load(self):
        add_todo(self.items, "持久化测试")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "todos.json"
            save_todos(self.items, path)
            loaded = load_todos(path)
            self.assertEqual(loaded, self.items)

    def test_format_todos(self):
        self.assertIn("暂无待办", format_todos([]))
        add_todo(self.items, "测试输出")
        mark_done(self.items, 1)
        output = format_todos(self.items)
        self.assertIn("[x] 测试输出", output)
        self.assertIn("已完成 1 条", output)


if __name__ == "__main__":
    unittest.main()
