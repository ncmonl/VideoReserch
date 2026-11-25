#!/usr/bin/env python3
"""precheck：查各订阅频道最新视频，把 seen.txt 里没有的写入 pending.tsv，并记录日志。

channels.txt 每行 "频道名|频道URL" 或 "频道名|频道URL|最短分钟数"。
短于最短分钟数的视频不进 pending，而是追加到 skipped.tsv（之后不再重复检查）；
时长未知（直播/首映）的视频不过滤。

退出码（Orca 只要非 0 就跳过本次运行，区别体现在日志里）：
  0  有新视频，已写入 pending.tsv
  1  所有频道查询成功，确实没有新视频
  2  没有发现新视频，但有频道查询失败（结果不可信，见 logs/check_new.log）

用法: check_new.py [--seed]   --seed 只把当前视频标记为已读，不触发总结
环境变量 CHANNELS_FILE / SEEN_FILE / SKIPPED_FILE / LOG_FILE 仅用于测试。
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
CHANNELS = Path(os.environ.get("CHANNELS_FILE", BASE / "channels.txt"))
SEEN = Path(os.environ.get("SEEN_FILE", BASE / "seen.txt"))
SKIPPED = Path(os.environ.get("SKIPPED_FILE", BASE / "skipped.tsv"))
PENDING = BASE / "pending.tsv"
LOG = Path(os.environ.get("LOG_FILE", BASE / "logs" / "check_new.log"))
YTDLP = "/Library/Frameworks/Python.framework/Versions/3.12/bin/yt-dlp"

ATTEMPTS = 2          # 每个频道最多尝试次数
ATTEMPT_TIMEOUT = 45  # 单次尝试的整体超时（秒）；yt-dlp 偶尔会卡住不返回
RETRY_SLEEP = 5


def fetch(name, url):
    """返回 (name, [(id, duration秒或None, title)], error)；error 为 None 表示成功。"""
    err = None
    for attempt in range(1, ATTEMPTS + 1):
        try:
            p = subprocess.run(
                [YTDLP, "--flat-playlist", "--playlist-end", "8",
                 "--socket-timeout", "15", "--retries", "1",
                 "--print", "%(id)s\t%(duration)s\t%(title)s", f"{url}/videos"],
                capture_output=True, text=True, timeout=ATTEMPT_TIMEOUT)
        except subprocess.TimeoutExpired:
            err = f"第{attempt}次超时(>{ATTEMPT_TIMEOUT}s)"
        else:
            vids = [parse(l) for l in p.stdout.splitlines() if l.count("\t") >= 2]
            if p.returncode == 0 and vids:
                return name, vids, None
            tail = (p.stderr.strip().splitlines() or ["无输出"])[-1][:120]
            err = f"第{attempt}次失败(exit={p.returncode}, {len(vids)}条): {tail}"
        if attempt < ATTEMPTS:
            time.sleep(RETRY_SLEEP)
    return name, [], err


def parse(line):
    vid, dur, title = line.split("\t", 2)
    try:
        return vid, float(dur), title
    except ValueError:  # NA：直播、首映等拿不到时长
        return vid, None, title


def fmt(sec):
    return "?" if sec is None else f"{int(sec) // 60}:{int(sec) % 60:02d}"


def main():
    seed = "--seed" in sys.argv[1:]
    seen = set(SEEN.read_text().split()) if SEEN.exists() else set()
    if SKIPPED.exists():
        seen |= {l.split("\t", 1)[0] for l in SKIPPED.read_text().splitlines() if l}
    channels, min_sec = [], {}
    for l in CHANNELS.read_text().splitlines():
        parts = l.strip().split("|")
        if len(parts) < 2:
            continue
        channels.append((parts[0], parts[1]))
        if len(parts) > 2 and parts[2].strip():
            min_sec[parts[0]] = float(parts[2]) * 60

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=len(channels) or 1) as ex:
        results = list(ex.map(lambda c: fetch(*c), channels))

    new, skipped, failed, lines = [], [], [], []
    for name, vids, err in results:
        if err:
            failed.append(name)
            lines.append(f"  {name}: 失败 {err}")
            continue
        limit = min_sec.get(name, 0)
        fresh, short = [], []
        for i, d, t in vids:
            if i in seen:
                continue
            (short if d is not None and d < limit else fresh).append((i, d, t))
        new += [(i, name, t) for i, _, t in fresh]
        skipped += [(i, name, d, t) for i, d, t in short]
        lines.append(f"  {name}: 取到{len(vids)}条, 新增{len(fresh)}"
                     + (f", 过短跳过{len(short)}" if short else "")
                     + "".join(f"\n    + {i} {fmt(d)} {t}" for i, d, t in fresh)
                     + "".join(f"\n    - {i} {fmt(d)} {t}" for i, d, t in short))

    if seed:
        with SEEN.open("a") as f:
            f.writelines(f"{i}\n" for i, _, _ in new)
        new = []
    if skipped:
        today = f"{datetime.now():%Y-%m-%d}"
        with SKIPPED.open("a", encoding="utf-8") as f:
            f.writelines(f"{i}\t{n}\t{fmt(d)}\t{today}\t{t}\n" for i, n, d, t in skipped)
    PENDING.write_text("".join(f"{i}\t{n}\t{t}\n" for i, n, t in new))

    code = 0 if new else (2 if failed else 1)
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] exit={code} 耗时{time.time()-t0:.0f}s "
                f"新视频{len(new)} 跳过{len(skipped)} 失败频道{len(failed)}{' (seed)' if seed else ''}\n"
                + "\n".join(lines) + "\n")
    sys.exit(code)


if __name__ == "__main__":
    main()
