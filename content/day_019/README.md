# Day 19 · 文件读写

**难度** ★★★★☆ ｜ **阶段** 工程 ｜ **技能** `open` / `with` / 逐行处理

---

## 一、概念：和磁盘打交道

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")
```

三件事必须做到：

1. **`encoding="utf-8"`** —— 不写就用系统默认编码，Windows 上是 GBK，
   写中文会乱码、读中文会 `UnicodeDecodeError`。永远写 UTF-8。
2. **`with`** —— 离开代码块自动关文件，异常时也关。手写 `f.close()` 迟早会漏。
3. **写换行要自己加 `\n`**，`write()` 不帮你加。

### 模式

| 模式 | 含义 | 文件已存在时 |
|------|------|-------------|
| `"r"` | 读（默认） | 从头读 |
| `"w"` | 写 | **清空**再写 |
| `"a"` | 追加 | 从末尾接着写 |

`"w"` 会清空文件，这一点每年都有人靠这个丢数据。

### 三种读法

```python
text = f.read()            # 整个文件读成一个字符串
lines = f.readlines()      # 读成列表，每行带 \n
for line in f:             # 逐行迭代，大文件也不吃内存
    print(line.rstrip())
```

`rstrip()` 去掉行尾的 `\n`（和空格）。`strip()` 会连前面的缩进一起干掉，
读配置文件时可能不是你要的。

### 路径

```python
from pathlib import Path

p = Path("data") / "notes.txt"     # 用 / 拼路径，跨平台
p.exists()
p.parent.mkdir(parents=True, exist_ok=True)
p.read_text(encoding="utf-8")
p.write_text("内容", encoding="utf-8")
```

`Path` 比字符串拼路径安全得多，今天是配角，Day 23 会当主力。

---

## 二、今天的任务

三个函数都接收 `path`（字符串或 `Path` 都行）。

### 任务 1 · `write_lines(path, lines)`

把 `lines` 里的字符串逐行写入文件（覆盖原内容），**每行结尾加 `\n`**，返回写入的行数。

```python
write_lines("a.txt", ["x", "y"])   # 文件内容是 "x\ny\n"，返回 2
write_lines("a.txt", [])           # 文件变成空的，返回 0
```

### 任务 2 · `read_lines(path)`

读出来，返回列表，**每个元素不带行尾换行符**。

```python
read_lines("a.txt")   # -> ["x", "y"]
```

### 任务 3 · `append_line(path, text)`

在文件末尾追加一行（`text` + `\n`），文件不存在就创建。没有返回值。

```python
append_line("a.txt", "z")
read_lines("a.txt")   # -> ["x", "y", "z"]
```

---

## 三、自测

```bash
python -m unittest -v
```

测试会在当前目录下建一个临时文件夹，跑完自动删掉，不会弄脏你的项目。

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  with open(path, "w", encoding="utf-8") as f:
      for line in lines:
          f.write(line + "\n")
  return len(lines)
  ```
- 任务 2：
  ```python
  with open(path, "r", encoding="utf-8") as f:
      return [line.rstrip("\n") for line in f]
  ```
  用 `rstrip("\n")` 而不是 `strip()`，这样行首的空格会保留下来。
  也可以 `[line.rstrip() for line in f]`，测试数据里没有行尾空格，两种都过。
- 任务 3：`open(path, "a", encoding="utf-8")`，然后 `f.write(text + "\n")`。
  模式是 `"a"` 不是 `"w"`，写错了会把前面写的东西清空。
- 如果报 `UnicodeDecodeError`，检查是不是漏了 `encoding="utf-8"`。

</details>
