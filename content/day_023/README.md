# Day 23 · JSON 与配置

**难度** ★★★★☆ ｜ **阶段** 工程 ｜ **技能** `json` / 读写配置 / 递归合并

---

## 一、概念：JSON 就是"长得像 Python 字典的文本"

```python
import json

data = {"name": "Ada", "scores": [98, 92], "active": True}

text = json.dumps(data, ensure_ascii=False, indent=2)
print(text)
```

```json
{
  "name": "Ada",
  "scores": [98, 92],
  "active": true
}
```

读回来：

```python
obj = json.loads(text)
obj["scores"][0]     # 98
```

### 两个参数一定要加

- `ensure_ascii=False` —— 不加的话中文会变成 `"\u4f60\u597d"`，
  文件能读但人看不懂，diff 也没法审。
- `indent=2` —— 格式化成多行，人和 git 都舒服。机器读无所谓，人读差别很大。

### 文件版：dump / load 不带 s

```python
with open("config.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open("config.json", "r", encoding="utf-8") as f:
    data = json.load(f)
```

记忆法：**带 s 的处理字符串（dumps/loads），不带 s 的处理文件（dump/load）。**

### JSON 和 Python 的类型对应

| JSON | Python | 注意 |
|------|--------|------|
| object `{}` | dict | 键一定是**字符串** |
| array `[]` | list | |
| number | int / float | |
| `true` / `false` | True / False | |
| `null` | None | |

**坑**：JSON 的键只能是字符串。把 `{1: "a"}` 存进去，读出来会变成 `{"1": "a"}`。
所以 Day 14 那种整数键的字典，存档前要先想清楚怎么转。

### 配置合并：给用户留后门

真实项目里配置常常分两层：默认配置 + 用户覆盖。合并规则通常是"深度合并"：

```python
base     = {"theme": "dark", "font": {"size": 12, "family": "mono"}}
override = {"font": {"size": 16}}
# 期望：{"theme": "dark", "font": {"size": 16, "family": "mono"}}
```

注意 `override["font"]` 里没有 `family`，直接覆盖会把 `family` 弄丢。
所以要递归下去合，而不是整体替换。

---

## 二、今天的任务

### 任务 1 · `save_json(path, data)`

把 `data` 写进 `path`，要求 **`ensure_ascii=False`**、**`indent=2`**、UTF-8。

```python
save_json("c.json", {"名字": "小明"})
# 文件里能直接看到 名字 和 小明，不是 \uXXXX
```

### 任务 2 · `load_json(path)`

读 `path` 里的 JSON，返回对应的 Python 对象。

```python
load_json("c.json")   # -> {"名字": "小明"}
```

### 任务 3 · `merge_config(base, override)`

深度合并两个字典，返回**新字典**。`override` 优先；两边都是字典的键要递归合；
**不许修改 `base`**。

```python
base = {"theme": "dark", "font": {"size": 12, "family": "mono"}}
merge_config(base, {"font": {"size": 16}})
# -> {"theme": "dark", "font": {"size": 16, "family": "mono"}}
merge_config(base, {"theme": "light"})
# -> {"theme": "light", "font": {...}}
```

---

## 三、自测

```bash
python -m unittest -v
```

测试在 `_tmp_json/` 里读写，跑完自动删除。

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  import json
  with open(path, "w", encoding="utf-8") as f:
      json.dump(data, f, ensure_ascii=False, indent=2)
  ```
- 任务 2：
  ```python
  with open(path, "r", encoding="utf-8") as f:
      return json.load(f)
  ```
- 任务 3：
  ```python
  result = dict(base)              # 先复制，别动 base
  for key, value in override.items():
      if key in result and isinstance(result[key], dict) and isinstance(value, dict):
          result[key] = merge_config(result[key], value)    # 递归
      else:
          result[key] = value
  return result
  ```
  `dict(base)` 是**浅拷贝**，里面的子字典还是共用——所以递归那一步必须造新字典
  （`merge_config` 自己就返回新字典，正好）。测试会检查 `base` 没被改。

</details>
