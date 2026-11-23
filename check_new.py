#!/usr/bin/env python3
"""precheck：查各订阅频道最新视频，把 seen.txt 里没有的写入 pending.tsv，并记录日志。

退出码（Orca 只要非 0 就跳过本次运行，区别体现在日志里）：
  0  有新视频，已写入 pending.tsv
  1  所有频道查询成功，确实没有新视频
  2  没有发现新视频，但有频道查询失败（结果不可信，见 logs/check_new.log）

用法: check_new.py [--seed]   --seed 只把当前视频标记为已读，不触发总结
环境变量 CHANNELS_FILE / SEEN_FILE / LOG_FILE 仅用于测试。
"""
import os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
CHANNELS = Path(os.environ.get("CHANNELS_FILE", BASE / "channels.txt"))
SEEN = Path(os.environ.get("SEEN_FILE", BASE / "seen.txt"))
PENDING = BASE / "pending.tsv"
LOG = Path(os.environ.get("LOG_FILE", BASE / "logs" / "check_new.log"))
YTDLP = "/Library/Frameworks/Python.framework/Versions/3.12/bin/yt-dlp"

ATTEMPTS = 2          # 每个频道最多尝试次数
ATTEMPT_TIMEOUT = 45  # 单次尝试的整体超时（秒）；yt-dlp 偶尔会卡住不返回
RETRY_SLEEP = 5


def fetch(name, url):
    """返回 (name, [(id, title)], error)；error 为 None 表示成功。"""
    err = None
    for attempt in range(1, ATTEMPTS + 1):
        try:
            p = subprocess.run(
                [YTDLP, "--flat-playlist", "--playlist-end", "8",
                 "--socket-timeout", "15", "--retries", "1",
                 "--print", "%(id)s\t%(title)s", f"{url}/videos"],
                capture_output=True, text=True, timeout=ATTEMPT_TIMEOUT)
        except subprocess.TimeoutExpired:
            err = f"第{attempt}次超时(>{ATTEMPT_TIMEOUT}s)"
        else:
            vids = [tuple(l.split("\t", 1)) for l in p.stdout.splitlines() if "\t" in l]
            if p.returncode == 0 and vids:
                return name, vids, None
            tail = (p.stderr.strip().splitlines() or ["无输出"])[-1][:120]
            err = f"第{attempt}次失败(exit={p.returncode}, {len(vids)}条): {tail}"
        if attempt < ATTEMPTS:
            time.sleep(RETRY_SLEEP)
    return name, [], err


def main():
    seed = "--seed" in sys.argv[1:]
    seen = set(SEEN.read_text().split()) if SEEN.exists() else set()
    channels = [l.split("|", 1) for l in CHANNELS.read_text().splitlines() if "|" in l]

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=len(channels) or 1) as ex:
        results = list(ex.map(lambda c: fetch(*c), channels))

    new, failed, lines = [], [], []
    for name, vids, err in results:
        if err:
            failed.append(name)
            lines.append(f"  {name}: 失败 {err}")
            continue
        fresh = [(i, t) for i, t in vids if i not in seen]
        new += [(i, name, t) for i, t in fresh]
        lines.append(f"  {name}: 取到{len(vids)}条, 新增{len(fresh)}"
                     + "".join(f"\n    + {i} {t}" for i, t in fresh))

    if seed:
        with SEEN.open("a") as f:
            f.writelines(f"{i}\n" for i, _, _ in new)
        new = []
    PENDING.write_text("".join(f"{i}\t{n}\t{t}\n" for i, n, t in new))

    code = 0 if new else (2 if failed else 1)
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] exit={code} 耗时{time.time()-t0:.0f}s "
                f"新视频{len(new)} 失败频道{len(failed)}{' (seed)' if seed else ''}\n"
                + "\n".join(lines) + "\n")
    sys.exit(code)


if __name__ == "__main__":
    main()
