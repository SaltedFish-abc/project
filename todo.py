"""命令行待办清单的核心逻辑。"""

import json
from pathlib import Path


DEFAULT_DATA_FILE = Path(__file__).with_name("todos.json")


def load_todos(path=DEFAULT_DATA_FILE):
    """读取待办列表，文件不存在时返回空列表。"""
    path = Path(path)
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_todos(items, path=DEFAULT_DATA_FILE):
    """将待办列表写入 JSON 文件。"""
    path = Path(path)
    with path.open("w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


def add_todo(items, text):
    """追加一条待办，返回新条目。"""
    text = text.strip()
    if not text:
        raise ValueError("待办内容不能为空")
    item = {"task": text, "done": False}
    items.append(item)
    return item


def mark_done(items, index):
    """按 1 开始的序号标记完成。"""
    if not 1 <= index <= len(items):
        raise IndexError(f"序号 {index} 超出范围（共 {len(items)} 条）")
    items[index - 1]["done"] = True
    return items[index - 1]


def delete_todo(items, index):
    """按 1 开始的序号删除待办。"""
    if not 1 <= index <= len(items):
        raise IndexError(f"序号 {index} 超出范围（共 {len(items)} 条）")
    return items.pop(index - 1)


def format_todos(items):
    """把待办列表格式化成终端输出文本。"""
    if not items:
        return "暂无待办，使用 add 添加一条吧。"
    lines = []
    for i, item in enumerate(items, 1):
        mark = "x" if item.get("done") else " "
        lines.append(f"{i}. [{mark}] {item.get('task', '')}")
    done_count = sum(1 for item in items if item.get("done"))
    lines.append(f"\n共 {len(items)} 条，已完成 {done_count} 条")
    return "\n".join(lines)
