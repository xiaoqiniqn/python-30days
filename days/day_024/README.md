# Day 24 · 阶段复习（19–23 天）

**难度** ★★★★☆ ｜ **阶段** 工程 ｜ **技能** 综合运用

今天做一件真实的小事：**解析日志**。这是运维、安全、数据分析里最常见的入门活。

---

## 一、素材长这样

```
2026-11-17 04:00:12 ERROR 磁盘空间不足
2026-11-17 04:01:30 INFO 服务启动
2026-11-17 04:02:00 WARNING 内存占用 85%
```

一行的结构是：`日期 级别 消息`，消息里可能有空格，也可能有逗号。

## 二、今天的任务

### 任务 1 · `parse_log_line(line)`

把一行解析成字典 `{"date": ..., "level": ..., "msg": ...}`。
**字段不足 3 个时返回 `None`**（坏数据不要让它炸掉整个程序）。
`msg` 里可能有空格，要整段保留。

```python
parse_log_line("2026-11-17 ERROR 磁盘空间不足")
# -> {"date": "2026-11-17", "level": "ERROR", "msg": "磁盘空间不足"}

parse_log_line("2026-11-17 ERROR 内存 占用 85%")
# -> {"date": "2026-11-17", "level": "ERROR", "msg": "内存 占用 85%"}

parse_log_line("坏数据")      # -> None
parse_log_line("")            # -> None
```

### 任务 2 · `summarize(records)`

统计：总数、每级别的条数、最早日期。

```python
records = [
    {"date": "2026-11-17", "level": "ERROR", "msg": "a"},
    {"date": "2026-11-16", "level": "INFO", "msg": "b"},
    {"date": "2026-11-17", "level": "ERROR", "msg": "c"},
]
summarize(records)
# -> {"total": 3, "by_level": {"ERROR": 2, "INFO": 1}, "first_date": "2026-11-16"}

summarize([])
# -> {"total": 0, "by_level": {}, "first_date": None}
```

### 任务 3 · `to_csv(records)`

转成 CSV 文本。表头固定 `date,level,msg`，每条记录一行，行与行之间用 `\n`。

**`msg` 里如果有逗号，要用双引号把整个字段包起来**（CSV 标准），否则列会错位。

```python
to_csv([{"date": "2026-01-01", "level": "INFO", "msg": "ok"}])
# -> "date,level,msg\n2026-01-01,INFO,ok"

to_csv([{"date": "2026-01-01", "level": "INFO", "msg": "a,b"}])
# -> 'date,level,msg\n2026-01-01,INFO,"a,b"'

to_csv([])
# -> "date,level,msg"
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  parts = line.split(maxsplit=2)
  if len(parts) < 3:
      return None
  date, level, msg = parts
  return {"date": date, "level": level, "msg": msg}
  ```
  `maxsplit=2` 表示"最多切两刀"，所以第三段会带上剩下的全部空格。这就是它的全部意义。
- 任务 2：
  ```python
  by_level = {}
  for r in records:
      by_level[r["level"]] = by_level.get(r["level"], 0) + 1
  first = min((r["date"] for r in records), default=None)
  return {"total": len(records), "by_level": by_level, "first_date": first}
  ```
  `min(..., default=None)` 在空序列时返回 None，不用单独判空。
- 任务 3：
  ```python
  lines = ["date,level,msg"]
  for r in records:
      msg = r["msg"]
      if "," in msg:
          msg = f'"{msg}"'
      lines.append(f'{r["date"]},{r["level"]},{msg}')
  return "\n".join(lines)
  ```
  注意外面用单引号、里面用双引号包字段，别把自己绕晕了。
- 三题连起来就是一条完整流水线：`读取 → 逐行 parse（跳过 None）→ summarize → to_csv → 写文件`。
  有余力就把这个流水线写成一个 `analyze(path)` 函数，自测一下。

</details>
