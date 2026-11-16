# Python 30 天训练营

给零基础计算机同学的一套「每天一个小台阶」的编程练习。
30 天，5 个难度级别，每天 2–3 道题，全部带自动判题。

**每天北京时间 04:00 自动解锁新一天的内容**（GitHub Actions 定时任务，见 `.github/workflows/daily.yml`）。

---

## 三个命令就能开始

```bash
git clone <你的仓库地址>
cd python-30days

python daily.py publish      # 解锁今天的内容
cd days/day_001
python -m unittest -v       # 跑测试，绿了就是做对了
```

回到项目根目录后：

```bash
python daily.py check        # 一次跑完所有已解锁的题
python daily.py status       # 看进度条
python daily.py roadmap      # 看 30 天都练什么
```

> 只依赖 Python 标准库（3.9+），不需要 pip 装任何东西。

---

## 目录结构

```
python-30days/
├── daily.py            # 解锁器 / 判题器（唯一要学的工具）
├── plan.json           # 30 天课程表（标题、难度、技能点）
├── progress.json       # 你的进度（自动维护）
├── 今日任务.md          # 今天练什么，每天自动更新
├── days/               # ← 你写代码的地方（每天一个文件夹）
│   └── day_001/
│       ├── README.md          # 概念讲解 + 题目说明
│       ├── exercise.py        # 你要填的 TODO
│       └── test_exercise.py   # 判题测试，别改它
├── content/            # 题库原文（含参考答案，锁在仓库里）
│   └── day_001/
│       ├── README.md / exercise.py / test_exercise.py
│       └── solution.py        # 参考答案（藏起来，别提前看）
└── .github/workflows/
    ├── daily.yml       # 每天 04:00（UTC 20:00）自动解锁并提交
    └── ci.yml          # 每次 push 都用参考答案自检题库
```

`days/` 是给你写的，`content/` 是题库本身。解锁只是把 `content/day_XXX` 里的
`README.md`、`exercise.py`、`test_exercise.py` 三个文件复制到 `days/day_XXX`，
**永远不会覆盖你已经写过的 `exercise.py`**。

---

## 每天的正确打开方式

1. **读** `README.md` 前半部分的概念，把例子在脑子里跑一遍
2. **做** `exercise.py` 里的 `TODO`，一题一题来
3. **跑** `python -m unittest -v`，看哪一个没绿
4. **卡住** 超过 15 分钟，再点开 README 底部的「卡住再看」
5. **全绿** 回根目录 `python daily.py done --day 1`，收工

一天只花 30–60 分钟，宁可慢，不要抄。

---

## 难度曲线

| 天 | 阶段 | 难度 | 你会得到什么 |
|----|------|------|--------------|
| 1–4 | 起步 | ★ | 能读懂、能写出一小段会计算的 Python |
| 5–6 | 逻辑与复习 | ★★ | 会用布尔判断，能把前几天的东西拼起来 |
| 7–11 | 流程控制 | ★★ | 能用循环和字符串处理重复劳动 |
| 12 | 阶段复习 | ★★★ | 能把循环 + 字符串 + 列表组合着用 |
| 13–16 | 数据结构 | ★★★ | 会用推导式、字典、集合组织数据 |
| 17–18 | 函数与异常 | ★★★★ | 会拆函数、会接住错误 |
| 19–24 | 工程 | ★★★★ | 能读写文件、解析 JSON、写命令行工具 |
| 25–30 | 面向对象 | ★★★★★ | 能用类和测试写出一个完整小项目 |

`python daily.py roadmap` 会有更细的表（每天一行）。

---

## 关于「每天 4 点更新」

`.github/workflows/daily.yml` 里写的是：

```yaml
on:
  schedule:
    - cron: "0 20 * * *"   # GitHub 用 UTC：20:00 UTC = 次日 04:00 北京时间
```

UTC 20:00 正好是北京时间次日 04:00，所以不用改。每天这个点它会：

1. `python daily.py verify` —— 用参考答案自检题库，题库有错就直接失败，不推送烂内容
2. `python daily.py publish` —— 把下一天的文件复制进 `days/`
3. 更新 `progress.json` 和 `今日任务.md`
4. 自动 commit + push

### 三个必须知道的坑

- **GitHub 的定时任务可能延迟**，负载高峰时晚几分钟到几十分钟都正常，不会永远精准 04:00。
- **仓库 60 天没任何提交，schedule 会被自动停用**。你每天做题有提交，就不用管。
- **定时任务跑在默认分支上**，所以推完记得 `git pull`。

### 想立刻解锁 / 补做

在仓库 Actions 页面点 **Run workflow**，可以填 `day` 指定解锁第几天；
本地也可以：

```bash
python daily.py publish --day 12
```

---

## 常见问题

**Q：`python` 找不到？**
Windows 上用 `py daily.py status`，或者装 Python 时勾上 "Add to PATH"。

**Q：测试一大堆红？**
正常。`NotImplementedError` 就是"你还没写"。看报错里 `File "...exercise.py", line 12` 那一行。

**Q：能改 `test_exercise.py` 吗？**
别改。改了就是骗自己。真想加用例，复制一份叫 `my_extra_test.py`。

**Q：想提前看后面几天？**
`python daily.py publish --day 20` 可以，但一天一天来效果最好，这套内容是按依赖顺序排的。

**Q：全做完了怎么办？**
`python daily.py roadmap` 看见全绿了，就去把 `days/` 里的 30 天代码重写一遍——不看参考答案。
