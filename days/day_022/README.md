# Day 22 · 命令行参数

**难度** ★★★★☆ ｜ **阶段** 工程 ｜ **技能** `argparse` / `main(argv)`

---

## 一、概念：让脚本能"带参数"

```bash
python greet.py Ada
python greet.py Ada --times 2 --shout
```

手写 `sys.argv` 也能做，但用户输错时你得自己报错、自己写帮助。`argparse` 全帮你做了：

```python
import argparse

def build_parser():
    parser = argparse.ArgumentParser(prog="greet", description="打招呼")
    parser.add_argument("name", help="要打招呼的人")            # 位置参数，必填
    parser.add_argument("-n", "--times", type=int, default=1)   # 可选，带默认值
    parser.add_argument("--shout", action="store_true")         # 开关，不写就是 False
    return parser

args = build_parser().parse_args()
print(args.name, args.times, args.shout)
```

几件事值得注意：

- `type=int` 会自动帮你转换和校验，`--times abc` 直接报错退出。
- `action="store_true"` 是布尔开关：**出现**就是 True，不出现就是 False。
- `-n` 和 `--times` 是同一个参数的短写和长写。
- 帮助信息：`python greet.py -h`，免费的。
- 参数不合法时 argparse 会打印用法并抛 `SystemExit`（退出码 2），不是普通异常。

### 为什么要把逻辑写进 `main(argv)`

```python
def main(argv=None):
    args = build_parser().parse_args(argv)
    ...

if __name__ == "__main__":
    main()
```

- `if __name__ == "__main__":` 让"被 import 时"不执行，只有直接运行才跑。
- `main(argv)` 接受参数列表，测试就能传 `main(["Ada"])` 而不碰真正的命令行。

**这是可测试脚本的标准骨架，背下来。**

---

## 二、今天的任务

写一个打招呼的小工具，`main(argv)` **返回要打印的行组成的列表**（不真的 print，
这样测试才好检查）。

### 任务 1 · `build_parser()`

返回配置好的 `ArgumentParser`，要求：

| 参数 | 说明 |
|------|------|
| `name` | 位置参数，必填 |
| `-n`, `--times` | 整数，默认 1 |
| `--shout` | 开关，默认 False |

### 任务 2 · `main(argv)`

按参数生成若干行问候语：基础是 `Hello, <name>!`；`--shout` 时全大写；
重复 `--times` 次。

```python
main(["Ada"])                  # -> ["Hello, Ada!"]
main(["Ada", "-n", "2"])       # -> ["Hello, Ada!", "Hello, Ada!"]
main(["Bob", "--shout"])       # -> ["HELLO, BOB!"]
main(["Ada", "--times", "0"])  # -> []
```

### 任务 3 · 让缺参数时正确地失败

`main([])` 应该抛 `SystemExit`（argparse 自动做的，你只要**别**把 `name`
设成有默认值就行）。

```python
main([])   # -> SystemExit（并打印用法提示）
```

---

## 三、自测

```bash
python -m unittest -v
```

也可以用真命令行试：`python exercise.py Ada --shout`（如果你的文件里加了
`if __name__ == "__main__": main()`）。

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  parser = argparse.ArgumentParser(prog="greet")
  parser.add_argument("name")
  parser.add_argument("-n", "--times", type=int, default=1)
  parser.add_argument("--shout", action="store_true")
  return parser
  ```
- 任务 2：
  ```python
  args = build_parser().parse_args(argv)
  text = f"Hello, {args.name}!"
  if args.shout:
      text = text.upper()
  return [text] * args.times
  ```
  `--times 0` 时 `[text] * 0` 是 `[]`，天然正确。
- 任务 3：不用写任何代码。只要 `name` 是位置参数且没有默认值，不传就会
  `SystemExit`。如果你给它加了 `default=""`，测试就挂了——**这就是在教你
  "必填"和"有默认值"的区别**。
- 测试里用 `contextlib.redirect_stderr` 把用法信息藏掉了，不然输出会很难看。

</details>
