#!/usr/bin/env python3
"""生成 summaries/<频道>/index.md（各频道索引）和 summaries/index.md（总索引），均按发布日期倒序。可重复运行。"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "summaries"

def parse(p: Path):
    t = p.read_text(encoding="utf-8")
    title = (re.search(r"^# (.+)$", t, re.M) or [None, p.stem])[1].strip()
    url = (re.search(r"视频链接：(\S+)", t) or [None, ""])[1]
    date = (re.search(r"发布日期：(\d{4}-\d{2}-\d{2})", t) or [None, "未知"])[1]
    m = re.search(r"## 一句话概述\s*\n+(.+)", t)
    return title, url, date, (m.group(1).strip() if m else "")

def enc(path: str):
    return path.replace(" ", "%20").replace("(", "%28").replace(")", "%29")

def collect(chan_dir: Path):
    rows = []
    for p in chan_dir.glob("*.md"):
        if p.name == "index.md":
            continue
        title, url, date, overview = parse(p)
        rows.append((date, title, url, overview, p.name))
    rows.sort(reverse=True)
    return rows

def build(chan_dir: Path, rows):
    out = [f"# {chan_dir.name} 视频总结索引", "",
           f"共 {len(rows)} 篇，按发布日期倒序。[返回总索引](../index.md)", "",
           "| 发布日期 | 标题 | 简介 |", "|---|---|---|"]
    for date, title, url, overview, fname in rows:
        o = overview.replace("|", "\\|")
        out.append(f"| {date} | [{title}]({enc(fname)}) · [原视频]({url}) | {o} |")
    (chan_dir / "index.md").write_text("\n".join(out) + "\n", encoding="utf-8")

def build_master(channels):
    total = sum(len(r) for _, r in channels)
    out = ["# 订阅频道视频总结总索引", "",
           f"共 {len(channels)} 个频道、{total} 篇总结。", "",
           "## 频道", "",
           "| 频道 | 篇数 | 最新发布 | 频道索引 |", "|---|---|---|---|"]
    for d, rows in channels:
        latest = rows[0][0] if rows else "-"
        out.append(f"| {d.name} | {len(rows)} | {latest} | [index]({enc(d.name)}/index.md) |")
    out += ["", "## 全部视频（按发布日期倒序）", "",
            "| 发布日期 | 频道 | 标题 | 简介 |", "|---|---|---|---|"]
    allrows = sorted(((r, d.name) for d, rows in channels for r in rows), reverse=True)
    for (date, title, url, overview, fname), chan in allrows:
        o = overview.replace("|", "\\|")
        out.append(f"| {date} | {chan} | [{title}]({enc(chan)}/{enc(fname)}) · [原视频]({url}) | {o} |")
    (ROOT / "index.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    return total

if __name__ == "__main__":
    channels = []
    for d in sorted(ROOT.iterdir()):
        if d.is_dir():
            rows = collect(d)
            build(d, rows)
            channels.append((d, rows))
            print(d.name, len(rows))
    print("总索引", build_master(channels))
