#!/usr/bin/env python3
"""把 subs/<ID>.*.vtt 转成去时间戳、去重复行的纯文本 txt/<ID>.txt。
用法: vtt2txt.py <ID> [<ID> ...]；不带参数则补齐所有缺失的 txt。"""
import re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
SUBS, TXT = BASE / "subs", BASE / "txt"

def convert(vtt: Path) -> str:
    lines, prev = [], None
    for raw in vtt.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or "-->" in raw or raw.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        line = re.sub(r"<[^>]+>", "", raw).strip()
        # 自动字幕是滚动显示，同一句会在相邻 cue 里重复出现
        if line and line != prev:
            lines.append(line)
            prev = line
    return " ".join(lines)

def main(ids):
    TXT.mkdir(exist_ok=True)
    if not ids:
        ids = sorted({p.name.split(".")[0] for p in SUBS.glob("*.vtt")}
                     - {p.stem for p in TXT.glob("*.txt")})
    for vid in ids:
        vtts = sorted(SUBS.glob(f"{vid}.*.vtt"))
        if not vtts:
            print(f"{vid}: 没有字幕文件", file=sys.stderr)
            continue
        (TXT / f"{vid}.txt").write_text(convert(vtts[0]) + "\n", encoding="utf-8")
        print(f"{vid}: {vtts[0].name} -> txt/{vid}.txt")

if __name__ == "__main__":
    main(sys.argv[1:])
