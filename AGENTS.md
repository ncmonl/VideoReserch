# videoResearch

自动追踪订阅的 YouTube 频道，为新视频下载字幕并生成中文总结。由 Orca 自动化每天 09:00 触发（automation id `9a438e04-2d94-443a-b5fc-a0438f45e7a0`）。

## 数据保护（最重要）

以下目录和文件是不可再生或重新获取代价很高的数据，**禁止删除、清空、移动或批量覆盖**：

| 路径 | 内容 | 为什么不能删 |
|---|---|---|
| `subs/` | 原始字幕 `<视频ID>.en-orig.vtt`（带时间戳） | 用户追问细节和时间点要用；重新下载会触发 YouTube 429 限流，且视频可能被下架 |
| `txt/` | 纯文本文字稿 `<视频ID>.txt` | 回答追问时读取的原文；总结文件头链接到这里 |
| `summaries/` | 各频道总结、`index.md` 索引 | 最终成果 |
| `seen.txt` | 已处理的视频 ID | 删除或清空会导致所有视频被重新总结 |

规则：

- 不要执行 `rm -rf subs`、`rm -rf txt`、`rm subs/*`、`rm txt/*` 这类命令，也不要以"清理缓存/临时文件"为由删除它们。`subs/` 和 `txt/` 不是缓存。
- 只允许**新增**文件，或覆盖**当前正在处理的那个视频**自己的文件。
- 需要重新生成某个视频的文字稿时，用 `python3 -I vtt2txt.py <视频ID>` 单独处理，不要整体重建。
- `seen.txt` 只能追加处理成功的视频 ID；需要重跑某个视频时，只删除它对应的那一行。
- 确实需要删除上述数据时，先停下来向用户确认，说明要删什么、为什么。
- Claude Code 下另有硬拦截：`.claude/hooks/protect_data.py`（PreToolUse hook，配置在 `.claude/settings.json`）会拦截涉及上述路径的 rm/mv/find -delete、`> seen.txt`、`git clean`、`git reset --hard` 等命令。被拦截时不要尝试换写法绕过，应向用户说明。

## 目录结构

```
channels.txt     订阅频道列表，每行 "频道名|频道URL" 或 "频道名|频道URL|最短分钟数"（短于该时长的视频自动跳过，不填则不限）
check_new.sh     precheck 入口，实际逻辑在 check_new.py（并发查询、45 秒超时、失败重试）
check_new.py     查各频道最新 8 个视频，把未见过的写入 pending.tsv。exit 0=有新视频，1=确实没有新视频，2=没发现新视频但有频道查询失败（不可信）
logs/            check_new.log：每次检查的各频道结果和失败原因（不入库）。排查"为什么没处理"先看这里
seen.txt         已处理的视频 ID
skipped.tsv      因过短被 precheck 跳过的视频，每行 "视频ID<TAB>频道<TAB>时长<TAB>跳过日期<TAB>标题"；check_new.py 把它和 seen.txt 一起当作已检查
pending.tsv      待处理队列，每行 "视频ID<TAB>频道名<TAB>标题"；处理完清空
vtt2txt.py       subs/ 的 vtt 转成 txt/ 的纯文本；不带参数时补齐所有缺失的 txt
build_index.py   生成 summaries/<频道>/index.md 和总索引 summaries/index.md
subs/  txt/  summaries/   见上方"数据保护"
```

## 处理约定

- **字幕**：只取原语言轨道（英文是 `en-orig`）。不要请求 `en`、通配符或翻译轨道，自动翻译字幕会触发 HTTP 429。yt-dlp 和 youtube-transcript-api 都可以用。
- **不要使用浏览器 cookie 或登录状态**，所有请求都匿名进行。
- **发布日期**：用 `yt-dlp --skip-download --print upload_date <URL>` 获取真实发布日期，不要用处理日期。
- **总结文件**：保存为 `summaries/<频道名>/<YYYY-MM-DD>-<标题>.md`，文件头格式：

  ```
  # 标题

  - 视频链接：URL
  - 频道：频道名
  - 发布日期：YYYY-MM-DD
  - 字幕：来源说明
  - 文字稿：[txt/<视频ID>.txt](../../txt/<视频ID>.txt)

  ## 一句话概述
  ## 核心要点
  ## 提到的工具/链接
  ```

- **被跳过的视频**：用户想看 `skipped.tsv` 里的某个视频时，按正常流程手动处理（下载字幕、总结、追加到 `seen.txt`），不需要改 `skipped.tsv`。
- **索引**：不要手写或手改 `index.md`，修改总结后运行 `python3 -I build_index.py` 重新生成。
- yt-dlp 路径：`/Library/Frameworks/Python.framework/Versions/3.12/bin/yt-dlp`

## 回答用户追问

用户询问某个视频的细节时：先在 `summaries/index.md` 或各频道 `index.md` 中定位视频，再读取 `txt/<视频ID>.txt` 全文回答；问到具体时间点时查 `subs/<视频ID>.en-orig.vtt` 的时间戳。
