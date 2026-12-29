# my-todo-cli

一个零依赖的 Python 命令行待办清单，用来练习 GitHub 仓库创建、代码提交与开源协作的基础流程。

## 功能

- 添加待办（`add`）
- 查看待办及完成进度（`list`）
- 标记完成（`done`）
- 删除待办（`delete`）
- 数据保存在本地 `todos.json`，无需安装第三方库
- 附带单元测试，可直接运行验证

## 快速开始

需要 Python 3.8 及以上版本，无需额外安装依赖。

```bash
git clone https://github.com/<你的用户名>/my-todo-cli.git
cd my-todo-cli
```

## 使用示例

```bash
python main.py add 完成作业2
python main.py add 学习 Git 基础操作
python main.py list
python main.py done 1
python main.py list
python main.py delete 2
```

示例输出：

```text
1. [x] 完成作业2
2. [ ] 学习 Git 基础操作

共 2 条，已完成 1 条
```

用 `--file` 可以指定自定义的数据文件路径：

```bash
python main.py --file /tmp/my_todos.json list
```

## 运行测试

```bash
python -m unittest -v
```

## 项目结构

```text
my-todo-cli/
├── main.py       # 命令行入口（argparse）
├── todo.py       # 核心业务逻辑
├── test_todo.py  # 单元测试
├── .gitignore    # 忽略运行数据与缓存
└── LICENSE       # MIT 开源许可证
```

## 参与贡献

欢迎通过 Issue 提出建议，或通过 Pull Request 贡献代码：

1. Fork 本仓库
2. 新建分支：`git checkout -b feature/your-idea`
3. 修改代码并运行 `python -m unittest -v` 确保测试通过
4. 提交并推送：`git commit -m "feat: 描述你的改动"` → `git push origin feature/your-idea`
5. 发起 Pull Request

## 许可证

本项目基于 [MIT License](LICENSE) 开源。
