#!/usr/bin/env python3
"""用法: python scripts/checkin.py 1"""
import sys
from datetime import date

day = int(sys.argv[1]) if len(sys.argv) > 1 else 1
today = date.today()

template = f"""# Day {day:02d} - {today}

## 产出
-

## 卡点
-

## 明天第一件事
-

## 代码提交
-

## 面试弹药
-
"""

path = f"logs/day-{day:02d}.md"
with open(path, "w") as f:
    f.write(template)
print(f"Created {path}")