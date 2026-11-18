#!/bin/bash
# 检查各频道最新视频；有未处理的新视频写入 pending.tsv 并 exit 0，否则 exit 1。
# 用法: check_new.sh [--seed]   --seed 只把当前视频标记为已读，不触发总结
DIR="$(cd "$(dirname "$0")" && pwd)"
YTDLP=/Library/Frameworks/Python.framework/Versions/3.12/bin/yt-dlp
touch "$DIR/seen.txt"
: > "$DIR/pending.tsv"
while IFS='|' read -r name url; do
  [ -z "$url" ] && continue
  "$YTDLP" --flat-playlist --playlist-end 8 \
    --print "%(id)s	$name	%(title)s" "$url/videos" 2>/dev/null
done < "$DIR/channels.txt" | while IFS=$'\t' read -r id name title; do
  grep -qx "$id" "$DIR/seen.txt" && continue
  if [ "$1" = "--seed" ]; then echo "$id" >> "$DIR/seen.txt"
  else printf '%s\t%s\t%s\n' "$id" "$name" "$title" >> "$DIR/pending.tsv"; fi
done
[ -s "$DIR/pending.tsv" ]
