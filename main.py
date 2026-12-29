"""my-todo-cli：一个零依赖的命令行待办清单。"""

import argparse
import sys

from todo import (
    DEFAULT_DATA_FILE,
    add_todo,
    delete_todo,
    format_todos,
    load_todos,
    mark_done,
    save_todos,
)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="my-todo-cli",
        description="一个简单好用的命令行待办清单",
    )
    parser.add_argument("--file", default=str(DEFAULT_DATA_FILE), help="数据文件路径")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="添加一条待办")
    p_add.add_argument("text", nargs="+", help="待办内容")

    sub.add_parser("list", help="查看所有待办")

    p_done = sub.add_parser("done", help="标记某条待办已完成")
    p_done.add_argument("index", type=int, help="待办序号（从 1 开始）")

    p_delete = sub.add_parser("delete", help="删除某条待办")
    p_delete.add_argument("index", type=int, help="待办序号（从 1 开始）")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    items = load_todos(args.file)

    try:
        if args.command == "add":
            item = add_todo(items, " ".join(args.text))
            save_todos(items, args.file)
            print(f"已添加：{item['task']}")
        elif args.command == "list":
            print(format_todos(items))
        elif args.command == "done":
            item = mark_done(items, args.index)
            save_todos(items, args.file)
            print(f"已完成：{item['task']}")
        elif args.command == "delete":
            item = delete_todo(items, args.index)
            save_todos(items, args.file)
            print(f"已删除：{item['task']}")
    except (ValueError, IndexError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
