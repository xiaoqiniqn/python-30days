"""Day 24 · 参考答案（先自己做完再看）"""


def parse_log_line(line: str):
    parts = line.split(maxsplit=2)
    if len(parts) < 3:
        return None
    date, level, msg = parts
    return {"date": date, "level": level, "msg": msg}


def summarize(records: list[dict]) -> dict:
    by_level = {}
    for r in records:
        by_level[r["level"]] = by_level.get(r["level"], 0) + 1
    first = min((r["date"] for r in records), default=None)
    return {"total": len(records), "by_level": by_level, "first_date": first}


def to_csv(records: list[dict]) -> str:
    lines = ["date,level,msg"]
    for r in records:
        msg = r["msg"]
        if "," in msg:
            msg = f'"{msg}"'
        lines.append(f'{r["date"]},{r["level"]},{msg}')
    return "\n".join(lines)
